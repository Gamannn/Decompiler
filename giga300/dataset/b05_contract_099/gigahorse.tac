// ---- Gigahorse recovered facts ----
// Contract: b05_contract_099
// Public functions (48):
//   END_DATE()  [0x545599ff]
//   FUNDING_PERIOD()  [0xf90c3f27]
//   KYC_ETH_LMT()  [0x9c70b899]
//   KYC_USD_LMT()  [0xd399354b]
//   MAX_ETH_FUND()  [0x43dbb2de]
//   MAX_TOKENS()  [0xf47c84c5]
//   MAX_USD_FUND()  [0x79099e15]
//   MIN_ETH_FUND()  [0x71140942]
//   MIN_USD_FUND()  [0xb4495b7d]
//   START_DATE()  [0x372c6533]
//   TOKENS_PER_ETH()  [0xbc6e6604]
//   TOKENS_PER_USD()  [0xd5356b7d]
//   USD_PER_ETH()  [0xb9408373]
//   __abortFuse()  [0x6eabcd69]
//   abort()  [0x35a063b4]
//   acceptOwnership()  [0x79ba5097]
//   addKycAddress(address,bool)  [0x4449307b]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   changeOwner(address)  [0xa6f9dae1]
//   changedeposito(address)  [0x63981b33]
//   decimals()  [0x313ce567]
//   deposito()  [0x7af327a0]
//   destroy()  [0x83197ef0]
//   ethToTokens(uint256)  [0xa4c89322]
//   ethToUsd(uint256)  [0x946d1480]
//   etherContributed(address)  [0xa82776dd]
//   etherRaised()  [0xcd72ab69]
//   fallback()  [0x00000000]
//   finaliseICO()  [0x39f95e63]
//   fundFailed()  [0x6e62de19]
//   fundSucceeded()  [0x67de81e8]
//   fundWallet()  [0x664a1ad6]
//   icoSuccessful()  [0x835fa3ac]
//   kycAddresses(address)  [0x8bace235]
//   name()  [0x6fdde03]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   proxyPurchase(address)  [0x4a5dddd2]
//   refund(address)  [0xfa89401a]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferAnyERC20Token(address,uint256)  [0xdc39d06d]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   usdRaised()  [0xeadd94ec]
//   usdToEth(uint256)  [0xbcecf667]
// Storage (16 entries):
//   slot 0x0, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x0_0_0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x3, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x5, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x5_0_0]
//   slot 0x5, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x5_1_1]
//   slot 0x5, bytes 2-21, width 20 bytes (address-sized)   [stor0x5_2_21]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, type: string   [from StorageOffset_Type]
//   slot 0xb, type: string   [from StorageOffset_Type]
//   slot 0xc, bytes 0-19, width 20 bytes (address-sized)   [stor0xc_0_19]
//   slot 0xd, bytes 0-19, width 20 bytes (address-sized)   [stor0xd_0_19]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
// Access-guarded functions (7):
//   abort() guarded by stor0xc_0_19 [owner/access-guarded]
//   acceptOwnership() guarded by stor0x5_2_21
//   addKycAddress(address,bool) guarded by stor0xc_0_19 [owner/access-guarded]
//   changeOwner(address) guarded by stor0xc_0_19 [owner/access-guarded]
//   changedeposito(address) guarded by stor0xc_0_19 [owner/access-guarded]
//   destroy() guarded by stor0xc_0_19 [owner/access-guarded]
//   finaliseICO() guarded by stor0xc_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x493fe]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2b3fe: v2b3fe(0x493fe) = CONST 
    0x2b41e: JUMPI v2b3fe(0x493fe), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x49dfe]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x6fdde03) = CONST 
    0x22: v22 = EQ v1b, v1c(0x6fdde03)
    0x2bdfe: v2bdfe(0x49dfe) = CONST 
    0x2be1e: JUMPI v2bdfe(0x49dfe), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x4a7fe]
    =================================
    0x28: v28(0x95ea7b3) = CONST 
    0x2d: v2d = EQ v28(0x95ea7b3), v1b
    0x2c7fe: v2c7fe(0x4a7fe) = CONST 
    0x2c81e: JUMPI v2c7fe(0x4a7fe), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x4b1fe]
    =================================
    0x33: v33(0x18160ddd) = CONST 
    0x38: v38 = EQ v33(0x18160ddd), v1b
    0x2d1fe: v2d1fe(0x4b1fe) = CONST 
    0x2d21e: JUMPI v2d1fe(0x4b1fe), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x4bbfe]
    =================================
    0x3e: v3e(0x23b872dd) = CONST 
    0x43: v43 = EQ v3e(0x23b872dd), v1b
    0x2dbfe: v2dbfe(0x4bbfe) = CONST 
    0x2dc1e: JUMPI v2dbfe(0x4bbfe), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x4c5fe]
    =================================
    0x49: v49(0x313ce567) = CONST 
    0x4e: v4e = EQ v49(0x313ce567), v1b
    0x2e5fe: v2e5fe(0x4c5fe) = CONST 
    0x2e61e: JUMPI v2e5fe(0x4c5fe), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x4cffe]
    =================================
    0x54: v54(0x35a063b4) = CONST 
    0x59: v59 = EQ v54(0x35a063b4), v1b
    0x2effe: v2effe(0x4cffe) = CONST 
    0x2f01e: JUMPI v2effe(0x4cffe), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x4d9fe]
    =================================
    0x5f: v5f(0x372c6533) = CONST 
    0x64: v64 = EQ v5f(0x372c6533), v1b
    0x2f9fe: v2f9fe(0x4d9fe) = CONST 
    0x2fa1e: JUMPI v2f9fe(0x4d9fe), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x4e3fe]
    =================================
    0x6a: v6a(0x39f95e63) = CONST 
    0x6f: v6f = EQ v6a(0x39f95e63), v1b
    0x303fe: v303fe(0x4e3fe) = CONST 
    0x3041e: JUMPI v303fe(0x4e3fe), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x4edfe]
    =================================
    0x75: v75(0x43dbb2de) = CONST 
    0x7a: v7a = EQ v75(0x43dbb2de), v1b
    0x30dfe: v30dfe(0x4edfe) = CONST 
    0x30e1e: JUMPI v30dfe(0x4edfe), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x4f7fe]
    =================================
    0x80: v80(0x4449307b) = CONST 
    0x85: v85 = EQ v80(0x4449307b), v1b
    0x317fe: v317fe(0x4f7fe) = CONST 
    0x3181e: JUMPI v317fe(0x4f7fe), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x501fe]
    =================================
    0x8b: v8b(0x4a5dddd2) = CONST 
    0x90: v90 = EQ v8b(0x4a5dddd2), v1b
    0x321fe: v321fe(0x501fe) = CONST 
    0x3221e: JUMPI v321fe(0x501fe), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x50bfe]
    =================================
    0x96: v96(0x545599ff) = CONST 
    0x9b: v9b = EQ v96(0x545599ff), v1b
    0x32bfe: v32bfe(0x50bfe) = CONST 
    0x32c1e: JUMPI v32bfe(0x50bfe), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x515fe]
    =================================
    0xa1: va1(0x63981b33) = CONST 
    0xa6: va6 = EQ va1(0x63981b33), v1b
    0x335fe: v335fe(0x515fe) = CONST 
    0x3361e: JUMPI v335fe(0x515fe), va6

    Begin block 0xab
    prev=[0xa0], succ=[0xb6, 0x51ffe]
    =================================
    0xac: vac(0x664a1ad6) = CONST 
    0xb1: vb1 = EQ vac(0x664a1ad6), v1b
    0x33ffe: v33ffe(0x51ffe) = CONST 
    0x3401e: JUMPI v33ffe(0x51ffe), vb1

    Begin block 0xb6
    prev=[0xab], succ=[0xc1, 0x529fe]
    =================================
    0xb7: vb7(0x67de81e8) = CONST 
    0xbc: vbc = EQ vb7(0x67de81e8), v1b
    0x349fe: v349fe(0x529fe) = CONST 
    0x34a1e: JUMPI v349fe(0x529fe), vbc

    Begin block 0xc1
    prev=[0xb6], succ=[0xcc, 0x533fe]
    =================================
    0xc2: vc2(0x6e62de19) = CONST 
    0xc7: vc7 = EQ vc2(0x6e62de19), v1b
    0x353fe: v353fe(0x533fe) = CONST 
    0x3541e: JUMPI v353fe(0x533fe), vc7

    Begin block 0xcc
    prev=[0xc1], succ=[0xd7, 0x53dfe]
    =================================
    0xcd: vcd(0x6eabcd69) = CONST 
    0xd2: vd2 = EQ vcd(0x6eabcd69), v1b
    0x35dfe: v35dfe(0x53dfe) = CONST 
    0x35e1e: JUMPI v35dfe(0x53dfe), vd2

    Begin block 0xd7
    prev=[0xcc], succ=[0xe2, 0x547fe]
    =================================
    0xd8: vd8(0x70a08231) = CONST 
    0xdd: vdd = EQ vd8(0x70a08231), v1b
    0x367fe: v367fe(0x547fe) = CONST 
    0x3681e: JUMPI v367fe(0x547fe), vdd

    Begin block 0xe2
    prev=[0xd7], succ=[0xed, 0x551fe]
    =================================
    0xe3: ve3(0x71140942) = CONST 
    0xe8: ve8 = EQ ve3(0x71140942), v1b
    0x371fe: v371fe(0x551fe) = CONST 
    0x3721e: JUMPI v371fe(0x551fe), ve8

    Begin block 0xed
    prev=[0xe2], succ=[0xf8, 0x55bfe]
    =================================
    0xee: vee(0x79099e15) = CONST 
    0xf3: vf3 = EQ vee(0x79099e15), v1b
    0x37bfe: v37bfe(0x55bfe) = CONST 
    0x37c1e: JUMPI v37bfe(0x55bfe), vf3

    Begin block 0xf8
    prev=[0xed], succ=[0x103, 0x565fe]
    =================================
    0xf9: vf9(0x79ba5097) = CONST 
    0xfe: vfe = EQ vf9(0x79ba5097), v1b
    0x385fe: v385fe(0x565fe) = CONST 
    0x3861e: JUMPI v385fe(0x565fe), vfe

    Begin block 0x103
    prev=[0xf8], succ=[0x10e, 0x56ffe]
    =================================
    0x104: v104(0x7af327a0) = CONST 
    0x109: v109 = EQ v104(0x7af327a0), v1b
    0x38ffe: v38ffe(0x56ffe) = CONST 
    0x3901e: JUMPI v38ffe(0x56ffe), v109

    Begin block 0x10e
    prev=[0x103], succ=[0x119, 0x579fe]
    =================================
    0x10f: v10f(0x83197ef0) = CONST 
    0x114: v114 = EQ v10f(0x83197ef0), v1b
    0x399fe: v399fe(0x579fe) = CONST 
    0x39a1e: JUMPI v399fe(0x579fe), v114

    Begin block 0x119
    prev=[0x10e], succ=[0x124, 0x583fe]
    =================================
    0x11a: v11a(0x835fa3ac) = CONST 
    0x11f: v11f = EQ v11a(0x835fa3ac), v1b
    0x3a3fe: v3a3fe(0x583fe) = CONST 
    0x3a41e: JUMPI v3a3fe(0x583fe), v11f

    Begin block 0x124
    prev=[0x119], succ=[0x12f, 0x58dfe]
    =================================
    0x125: v125(0x8bace235) = CONST 
    0x12a: v12a = EQ v125(0x8bace235), v1b
    0x3adfe: v3adfe(0x58dfe) = CONST 
    0x3ae1e: JUMPI v3adfe(0x58dfe), v12a

    Begin block 0x12f
    prev=[0x124], succ=[0x13a, 0x597fe]
    =================================
    0x130: v130(0x8da5cb5b) = CONST 
    0x135: v135 = EQ v130(0x8da5cb5b), v1b
    0x3b7fe: v3b7fe(0x597fe) = CONST 
    0x3b81e: JUMPI v3b7fe(0x597fe), v135

    Begin block 0x13a
    prev=[0x12f], succ=[0x145, 0x5a1fe]
    =================================
    0x13b: v13b(0x946d1480) = CONST 
    0x140: v140 = EQ v13b(0x946d1480), v1b
    0x3c1fe: v3c1fe(0x5a1fe) = CONST 
    0x3c21e: JUMPI v3c1fe(0x5a1fe), v140

    Begin block 0x145
    prev=[0x13a], succ=[0x150, 0x5abfe]
    =================================
    0x146: v146(0x95d89b41) = CONST 
    0x14b: v14b = EQ v146(0x95d89b41), v1b
    0x3cbfe: v3cbfe(0x5abfe) = CONST 
    0x3cc1e: JUMPI v3cbfe(0x5abfe), v14b

    Begin block 0x150
    prev=[0x145], succ=[0x15b, 0x5b5fe]
    =================================
    0x151: v151(0x9c70b899) = CONST 
    0x156: v156 = EQ v151(0x9c70b899), v1b
    0x3d5fe: v3d5fe(0x5b5fe) = CONST 
    0x3d61e: JUMPI v3d5fe(0x5b5fe), v156

    Begin block 0x15b
    prev=[0x150], succ=[0x166, 0x5bffe]
    =================================
    0x15c: v15c(0xa4c89322) = CONST 
    0x161: v161 = EQ v15c(0xa4c89322), v1b
    0x3dffe: v3dffe(0x5bffe) = CONST 
    0x3e01e: JUMPI v3dffe(0x5bffe), v161

    Begin block 0x166
    prev=[0x15b], succ=[0x171, 0x5c9fe]
    =================================
    0x167: v167(0xa6f9dae1) = CONST 
    0x16c: v16c = EQ v167(0xa6f9dae1), v1b
    0x3e9fe: v3e9fe(0x5c9fe) = CONST 
    0x3ea1e: JUMPI v3e9fe(0x5c9fe), v16c

    Begin block 0x171
    prev=[0x166], succ=[0x17c, 0x5d3fe]
    =================================
    0x172: v172(0xa82776dd) = CONST 
    0x177: v177 = EQ v172(0xa82776dd), v1b
    0x3f3fe: v3f3fe(0x5d3fe) = CONST 
    0x3f41e: JUMPI v3f3fe(0x5d3fe), v177

    Begin block 0x17c
    prev=[0x171], succ=[0x187, 0x5ddfe]
    =================================
    0x17d: v17d(0xa9059cbb) = CONST 
    0x182: v182 = EQ v17d(0xa9059cbb), v1b
    0x3fdfe: v3fdfe(0x5ddfe) = CONST 
    0x3fe1e: JUMPI v3fdfe(0x5ddfe), v182

    Begin block 0x187
    prev=[0x17c], succ=[0x192, 0x5e7fe]
    =================================
    0x188: v188(0xb4495b7d) = CONST 
    0x18d: v18d = EQ v188(0xb4495b7d), v1b
    0x407fe: v407fe(0x5e7fe) = CONST 
    0x4081e: JUMPI v407fe(0x5e7fe), v18d

    Begin block 0x192
    prev=[0x187], succ=[0x19d, 0x5f1fe]
    =================================
    0x193: v193(0xb9408373) = CONST 
    0x198: v198 = EQ v193(0xb9408373), v1b
    0x411fe: v411fe(0x5f1fe) = CONST 
    0x4121e: JUMPI v411fe(0x5f1fe), v198

    Begin block 0x19d
    prev=[0x192], succ=[0x1a8, 0x5fbfe]
    =================================
    0x19e: v19e(0xbc6e6604) = CONST 
    0x1a3: v1a3 = EQ v19e(0xbc6e6604), v1b
    0x41bfe: v41bfe(0x5fbfe) = CONST 
    0x41c1e: JUMPI v41bfe(0x5fbfe), v1a3

    Begin block 0x1a8
    prev=[0x19d], succ=[0x1b3, 0x605fe]
    =================================
    0x1a9: v1a9(0xbcecf667) = CONST 
    0x1ae: v1ae = EQ v1a9(0xbcecf667), v1b
    0x425fe: v425fe(0x605fe) = CONST 
    0x4261e: JUMPI v425fe(0x605fe), v1ae

    Begin block 0x1b3
    prev=[0x1a8], succ=[0x1be, 0x60ffe]
    =================================
    0x1b4: v1b4(0xcd72ab69) = CONST 
    0x1b9: v1b9 = EQ v1b4(0xcd72ab69), v1b
    0x42ffe: v42ffe(0x60ffe) = CONST 
    0x4301e: JUMPI v42ffe(0x60ffe), v1b9

    Begin block 0x1be
    prev=[0x1b3], succ=[0x1c9, 0x619fe]
    =================================
    0x1bf: v1bf(0xd399354b) = CONST 
    0x1c4: v1c4 = EQ v1bf(0xd399354b), v1b
    0x439fe: v439fe(0x619fe) = CONST 
    0x43a1e: JUMPI v439fe(0x619fe), v1c4

    Begin block 0x1c9
    prev=[0x1be], succ=[0x1d4, 0x623fe]
    =================================
    0x1ca: v1ca(0xd4ee1d90) = CONST 
    0x1cf: v1cf = EQ v1ca(0xd4ee1d90), v1b
    0x443fe: v443fe(0x623fe) = CONST 
    0x4441e: JUMPI v443fe(0x623fe), v1cf

    Begin block 0x1d4
    prev=[0x1c9], succ=[0x1df, 0x62dfe]
    =================================
    0x1d5: v1d5(0xd5356b7d) = CONST 
    0x1da: v1da = EQ v1d5(0xd5356b7d), v1b
    0x44dfe: v44dfe(0x62dfe) = CONST 
    0x44e1e: JUMPI v44dfe(0x62dfe), v1da

    Begin block 0x1df
    prev=[0x1d4], succ=[0x1ea, 0x637fe]
    =================================
    0x1e0: v1e0(0xdc39d06d) = CONST 
    0x1e5: v1e5 = EQ v1e0(0xdc39d06d), v1b
    0x457fe: v457fe(0x637fe) = CONST 
    0x4581e: JUMPI v457fe(0x637fe), v1e5

    Begin block 0x1ea
    prev=[0x1df], succ=[0x1f5, 0x641fe]
    =================================
    0x1eb: v1eb(0xdd62ed3e) = CONST 
    0x1f0: v1f0 = EQ v1eb(0xdd62ed3e), v1b
    0x461fe: v461fe(0x641fe) = CONST 
    0x4621e: JUMPI v461fe(0x641fe), v1f0

    Begin block 0x1f5
    prev=[0x1ea], succ=[0x200, 0x64bfe]
    =================================
    0x1f6: v1f6(0xeadd94ec) = CONST 
    0x1fb: v1fb = EQ v1f6(0xeadd94ec), v1b
    0x46bfe: v46bfe(0x64bfe) = CONST 
    0x46c1e: JUMPI v46bfe(0x64bfe), v1fb

    Begin block 0x200
    prev=[0x1f5], succ=[0x20b, 0x655fe]
    =================================
    0x201: v201(0xf47c84c5) = CONST 
    0x206: v206 = EQ v201(0xf47c84c5), v1b
    0x475fe: v475fe(0x655fe) = CONST 
    0x4761e: JUMPI v475fe(0x655fe), v206

    Begin block 0x20b
    prev=[0x200], succ=[0x216, 0x65ffe]
    =================================
    0x20c: v20c(0xf90c3f27) = CONST 
    0x211: v211 = EQ v20c(0xf90c3f27), v1b
    0x47ffe: v47ffe(0x65ffe) = CONST 
    0x4801e: JUMPI v47ffe(0x65ffe), v211

    Begin block 0x216
    prev=[0x20b], succ=[0x493fe, 0x669fe]
    =================================
    0x217: v217(0xfa89401a) = CONST 
    0x21c: v21c = EQ v217(0xfa89401a), v1b
    0x489fe: v489fe(0x669fe) = CONST 
    0x48a1e: JUMPI v489fe(0x669fe), v21c

    Begin block 0x493fe
    prev=[0x0, 0x216], succ=[]
    =================================
    0x4941e: v4941e(0x221) = CONST 
    0x4943e: CALLPRIVATE v4941e(0x221)

    Begin block 0x669fe
    prev=[0x216], succ=[]
    =================================
    0x66a1e: v66a1e(0x713) = CONST 
    0x66a3e: CALLPRIVATE v66a1e(0x713)

    Begin block 0x65ffe
    prev=[0x20b], succ=[]
    =================================
    0x6601e: v6601e(0x700) = CONST 
    0x6603e: CALLPRIVATE v6601e(0x700)

    Begin block 0x655fe
    prev=[0x200], succ=[]
    =================================
    0x6561e: v6561e(0x6ed) = CONST 
    0x6563e: CALLPRIVATE v6561e(0x6ed)

    Begin block 0x64bfe
    prev=[0x1f5], succ=[]
    =================================
    0x64c1e: v64c1e(0x6da) = CONST 
    0x64c3e: CALLPRIVATE v64c1e(0x6da)

    Begin block 0x641fe
    prev=[0x1ea], succ=[]
    =================================
    0x6421e: v6421e(0x6b5) = CONST 
    0x6423e: CALLPRIVATE v6421e(0x6b5)

    Begin block 0x637fe
    prev=[0x1df], succ=[]
    =================================
    0x6381e: v6381e(0x693) = CONST 
    0x6383e: CALLPRIVATE v6381e(0x693)

    Begin block 0x62dfe
    prev=[0x1d4], succ=[]
    =================================
    0x62e1e: v62e1e(0x680) = CONST 
    0x62e3e: CALLPRIVATE v62e1e(0x680)

    Begin block 0x623fe
    prev=[0x1c9], succ=[]
    =================================
    0x6241e: v6241e(0x66d) = CONST 
    0x6243e: CALLPRIVATE v6241e(0x66d)

    Begin block 0x619fe
    prev=[0x1be], succ=[]
    =================================
    0x61a1e: v61a1e(0x65a) = CONST 
    0x61a3e: CALLPRIVATE v61a1e(0x65a)

    Begin block 0x60ffe
    prev=[0x1b3], succ=[]
    =================================
    0x6101e: v6101e(0x647) = CONST 
    0x6103e: CALLPRIVATE v6101e(0x647)

    Begin block 0x605fe
    prev=[0x1a8], succ=[]
    =================================
    0x6061e: v6061e(0x631) = CONST 
    0x6063e: CALLPRIVATE v6061e(0x631)

    Begin block 0x5fbfe
    prev=[0x19d], succ=[]
    =================================
    0x5fc1e: v5fc1e(0x61e) = CONST 
    0x5fc3e: CALLPRIVATE v5fc1e(0x61e)

    Begin block 0x5f1fe
    prev=[0x192], succ=[]
    =================================
    0x5f21e: v5f21e(0x60b) = CONST 
    0x5f23e: CALLPRIVATE v5f21e(0x60b)

    Begin block 0x5e7fe
    prev=[0x187], succ=[]
    =================================
    0x5e81e: v5e81e(0x5f8) = CONST 
    0x5e83e: CALLPRIVATE v5e81e(0x5f8)

    Begin block 0x5ddfe
    prev=[0x17c], succ=[]
    =================================
    0x5de1e: v5de1e(0x5d6) = CONST 
    0x5de3e: CALLPRIVATE v5de1e(0x5d6)

    Begin block 0x5d3fe
    prev=[0x171], succ=[]
    =================================
    0x5d41e: v5d41e(0x5b7) = CONST 
    0x5d43e: CALLPRIVATE v5d41e(0x5b7)

    Begin block 0x5c9fe
    prev=[0x166], succ=[]
    =================================
    0x5ca1e: v5ca1e(0x598) = CONST 
    0x5ca3e: CALLPRIVATE v5ca1e(0x598)

    Begin block 0x5bffe
    prev=[0x15b], succ=[]
    =================================
    0x5c01e: v5c01e(0x582) = CONST 
    0x5c03e: CALLPRIVATE v5c01e(0x582)

    Begin block 0x5b5fe
    prev=[0x150], succ=[]
    =================================
    0x5b61e: v5b61e(0x56f) = CONST 
    0x5b63e: CALLPRIVATE v5b61e(0x56f)

    Begin block 0x5abfe
    prev=[0x145], succ=[]
    =================================
    0x5ac1e: v5ac1e(0x55c) = CONST 
    0x5ac3e: CALLPRIVATE v5ac1e(0x55c)

    Begin block 0x5a1fe
    prev=[0x13a], succ=[]
    =================================
    0x5a21e: v5a21e(0x546) = CONST 
    0x5a23e: CALLPRIVATE v5a21e(0x546)

    Begin block 0x597fe
    prev=[0x12f], succ=[]
    =================================
    0x5981e: v5981e(0x533) = CONST 
    0x5983e: CALLPRIVATE v5981e(0x533)

    Begin block 0x58dfe
    prev=[0x124], succ=[]
    =================================
    0x58e1e: v58e1e(0x514) = CONST 
    0x58e3e: CALLPRIVATE v58e1e(0x514)

    Begin block 0x583fe
    prev=[0x119], succ=[]
    =================================
    0x5841e: v5841e(0x501) = CONST 
    0x5843e: CALLPRIVATE v5841e(0x501)

    Begin block 0x579fe
    prev=[0x10e], succ=[]
    =================================
    0x57a1e: v57a1e(0x4ec) = CONST 
    0x57a3e: CALLPRIVATE v57a1e(0x4ec)

    Begin block 0x56ffe
    prev=[0x103], succ=[]
    =================================
    0x5701e: v5701e(0x4d9) = CONST 
    0x5703e: CALLPRIVATE v5701e(0x4d9)

    Begin block 0x565fe
    prev=[0xf8], succ=[]
    =================================
    0x5661e: v5661e(0x4c6) = CONST 
    0x5663e: CALLPRIVATE v5661e(0x4c6)

    Begin block 0x55bfe
    prev=[0xed], succ=[]
    =================================
    0x55c1e: v55c1e(0x4b3) = CONST 
    0x55c3e: CALLPRIVATE v55c1e(0x4b3)

    Begin block 0x551fe
    prev=[0xe2], succ=[]
    =================================
    0x5521e: v5521e(0x4a0) = CONST 
    0x5523e: CALLPRIVATE v5521e(0x4a0)

    Begin block 0x547fe
    prev=[0xd7], succ=[]
    =================================
    0x5481e: v5481e(0x481) = CONST 
    0x5483e: CALLPRIVATE v5481e(0x481)

    Begin block 0x53dfe
    prev=[0xcc], succ=[]
    =================================
    0x53e1e: v53e1e(0x46e) = CONST 
    0x53e3e: CALLPRIVATE v53e1e(0x46e)

    Begin block 0x533fe
    prev=[0xc1], succ=[]
    =================================
    0x5341e: v5341e(0x45b) = CONST 
    0x5343e: CALLPRIVATE v5341e(0x45b)

    Begin block 0x529fe
    prev=[0xb6], succ=[]
    =================================
    0x52a1e: v52a1e(0x448) = CONST 
    0x52a3e: CALLPRIVATE v52a1e(0x448)

    Begin block 0x51ffe
    prev=[0xab], succ=[]
    =================================
    0x5201e: v5201e(0x419) = CONST 
    0x5203e: CALLPRIVATE v5201e(0x419)

    Begin block 0x515fe
    prev=[0xa0], succ=[]
    =================================
    0x5161e: v5161e(0x3fa) = CONST 
    0x5163e: CALLPRIVATE v5161e(0x3fa)

    Begin block 0x50bfe
    prev=[0x95], succ=[]
    =================================
    0x50c1e: v50c1e(0x3e7) = CONST 
    0x50c3e: CALLPRIVATE v50c1e(0x3e7)

    Begin block 0x501fe
    prev=[0x8a], succ=[]
    =================================
    0x5021e: v5021e(0x3d3) = CONST 
    0x5023e: CALLPRIVATE v5021e(0x3d3)

    Begin block 0x4f7fe
    prev=[0x7f], succ=[]
    =================================
    0x4f81e: v4f81e(0x3af) = CONST 
    0x4f83e: CALLPRIVATE v4f81e(0x3af)

    Begin block 0x4edfe
    prev=[0x74], succ=[]
    =================================
    0x4ee1e: v4ee1e(0x39c) = CONST 
    0x4ee3e: CALLPRIVATE v4ee1e(0x39c)

    Begin block 0x4e3fe
    prev=[0x69], succ=[]
    =================================
    0x4e41e: v4e41e(0x389) = CONST 
    0x4e43e: CALLPRIVATE v4e41e(0x389)

    Begin block 0x4d9fe
    prev=[0x5e], succ=[]
    =================================
    0x4da1e: v4da1e(0x376) = CONST 
    0x4da3e: CALLPRIVATE v4da1e(0x376)

    Begin block 0x4cffe
    prev=[0x53], succ=[]
    =================================
    0x4d01e: v4d01e(0x363) = CONST 
    0x4d03e: CALLPRIVATE v4d01e(0x363)

    Begin block 0x4c5fe
    prev=[0x48], succ=[]
    =================================
    0x4c61e: v4c61e(0x33a) = CONST 
    0x4c63e: CALLPRIVATE v4c61e(0x33a)

    Begin block 0x4bbfe
    prev=[0x3d], succ=[]
    =================================
    0x4bc1e: v4bc1e(0x312) = CONST 
    0x4bc3e: CALLPRIVATE v4bc1e(0x312)

    Begin block 0x4b1fe
    prev=[0x32], succ=[]
    =================================
    0x4b21e: v4b21e(0x2ed) = CONST 
    0x4b23e: CALLPRIVATE v4b21e(0x2ed)

    Begin block 0x4a7fe
    prev=[0x27], succ=[]
    =================================
    0x4a81e: v4a81e(0x2b7) = CONST 
    0x4a83e: CALLPRIVATE v4a81e(0x2b7)

    Begin block 0x49dfe
    prev=[0xd], succ=[]
    =================================
    0x49e1e: v49e1e(0x22d) = CONST 
    0x49e3e: CALLPRIVATE v49e1e(0x22d)

}

function 0x1042(v1042arg0, v1042arg1, v1042arg2) private {
    Begin block 0x1042
    prev=[], succ=[0x104f, 0x1053]
    =================================
    0x1043: v1043(0x0) = CONST 
    0x1046: v1046 = SLOAD v1043(0x0)
    0x1047: v1047(0xff) = CONST 
    0x1049: v1049 = AND v1047(0xff), v1046
    0x104a: v104a = ISZERO v1049
    0x104b: v104b(0x1053) = CONST 
    0x104e: JUMPI v104b(0x1053), v104a

    Begin block 0x104f
    prev=[0x1042], succ=[]
    =================================
    0x104f: v104f(0x0) = CONST 
    0x1052: REVERT v104f(0x0), v104f(0x0)

    Begin block 0x1053
    prev=[0x1042], succ=[0x1072, 0x1076]
    =================================
    0x1054: v1054(0x0) = CONST 
    0x1057: v1057 = SLOAD v1054(0x0)
    0x1058: v1058(0xff) = CONST 
    0x105a: v105a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1058(0xff)
    0x105b: v105b = AND v105a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1057
    0x105c: v105c(0x1) = CONST 
    0x105e: v105e = OR v105c(0x1), v105b
    0x1060: SSTORE v1054(0x0), v105e
    0x1061: v1061(0x5) = CONST 
    0x1063: v1063 = SLOAD v1061(0x5)
    0x1064: v1064(0x100) = CONST 
    0x1068: v1068 = DIV v1063, v1064(0x100)
    0x1069: v1069(0xff) = CONST 
    0x106b: v106b = AND v1069(0xff), v1068
    0x106c: v106c = ISZERO v106b
    0x106d: v106d = ISZERO v106c
    0x106e: v106e(0x1076) = CONST 
    0x1071: JUMPI v106e(0x1076), v106d

    Begin block 0x1072
    prev=[0x1053], succ=[]
    =================================
    0x1072: v1072(0x0) = CONST 
    0x1075: REVERT v1072(0x0), v1072(0x0)

    Begin block 0x1076
    prev=[0x1053], succ=[0x1080]
    =================================
    0x1077: v1077(0x1080) = CONST 
    0x107c: v107c(0x15cd) = CONST 
    0x107f: v107f_0 = CALLPRIVATE v107c(0x15cd), v1042arg0, v1042arg1, v1077(0x1080)

    Begin block 0x1080
    prev=[0x1076], succ=[0x1098, 0x111c0x1042]
    =================================
    0x1082: v1082(0x6) = CONST 
    0x1084: v1084 = SLOAD v1082(0x6)
    0x1085: v1085(0x1) = CONST 
    0x1087: v1087(0xa0) = CONST 
    0x1089: v1089(0x2) = CONST 
    0x108b: v108b(0x10000000000000000000000000000000000000000) = EXP v1089(0x2), v1087(0xa0)
    0x108c: v108c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v108b(0x10000000000000000000000000000000000000000), v1085(0x1)
    0x108f: v108f = AND v108c(0xffffffffffffffffffffffffffffffffffffffff), v1042arg1
    0x1091: v1091 = AND v1084, v108c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1092: v1092 = EQ v1091, v108f
    0x1093: v1093 = ISZERO v1092
    0x1094: v1094(0x111c) = CONST 
    0x1097: JUMPI v1094(0x111c), v1093

    Begin block 0x1098
    prev=[0x1080], succ=[0x10f2, 0x10f60x1042]
    =================================
    0x1098: v1098(0x6) = CONST 
    0x109a: v109a = SLOAD v1098(0x6)
    0x109b: v109b(0x1) = CONST 
    0x109d: v109d(0xa0) = CONST 
    0x109f: v109f(0x2) = CONST 
    0x10a1: v10a1(0x10000000000000000000000000000000000000000) = EXP v109f(0x2), v109d(0xa0)
    0x10a2: v10a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10a1(0x10000000000000000000000000000000000000000), v109b(0x1)
    0x10a3: v10a3 = AND v10a2(0xffffffffffffffffffffffffffffffffffffffff), v109a
    0x10a4: v10a4(0x25fda176) = CONST 
    0x10a9: v10a9 = CALLER 
    0x10ab: v10ab(0x0) = CONST 
    0x10ad: v10ad(0x40) = CONST 
    0x10af: v10af = MLOAD v10ad(0x40)
    0x10b0: v10b0(0x20) = CONST 
    0x10b2: v10b2 = ADD v10b0(0x20), v10af
    0x10b3: MSTORE v10b2, v10ab(0x0)
    0x10b4: v10b4(0x40) = CONST 
    0x10b6: v10b6 = MLOAD v10b4(0x40)
    0x10b7: v10b7(0xe0) = CONST 
    0x10b9: v10b9(0x2) = CONST 
    0x10bb: v10bb(0x100000000000000000000000000000000000000000000000000000000) = EXP v10b9(0x2), v10b7(0xe0)
    0x10bc: v10bc(0xffffffff) = CONST 
    0x10c2: v10c2(0x25fda176) = AND v10a4(0x25fda176), v10bc(0xffffffff)
    0x10c3: v10c3(0x25fda17600000000000000000000000000000000000000000000000000000000) = MUL v10c2(0x25fda176), v10bb(0x100000000000000000000000000000000000000000000000000000000)
    0x10c5: MSTORE v10b6, v10c3(0x25fda17600000000000000000000000000000000000000000000000000000000)
    0x10c6: v10c6(0x1) = CONST 
    0x10c8: v10c8(0xa0) = CONST 
    0x10ca: v10ca(0x2) = CONST 
    0x10cc: v10cc(0x10000000000000000000000000000000000000000) = EXP v10ca(0x2), v10c8(0xa0)
    0x10cd: v10cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10cc(0x10000000000000000000000000000000000000000), v10c6(0x1)
    0x10d0: v10d0 = AND v10a9, v10cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x10d1: v10d1(0x4) = CONST 
    0x10d4: v10d4 = ADD v10b6, v10d1(0x4)
    0x10d5: MSTORE v10d4, v10d0
    0x10d6: v10d6(0x24) = CONST 
    0x10d9: v10d9 = ADD v10b6, v10d6(0x24)
    0x10da: MSTORE v10d9, v1042arg0
    0x10db: v10db(0x44) = CONST 
    0x10dd: v10dd = ADD v10db(0x44), v10b6
    0x10de: v10de(0x20) = CONST 
    0x10e0: v10e0(0x40) = CONST 
    0x10e2: v10e2 = MLOAD v10e0(0x40)
    0x10e5: v10e5 = SUB v10dd, v10e2
    0x10e7: v10e7(0x0) = CONST 
    0x10eb: v10eb = EXTCODESIZE v10a3
    0x10ec: v10ec = ISZERO v10eb
    0x10ed: v10ed = ISZERO v10ec
    0x10ee: v10ee(0x10f6) = CONST 
    0x10f1: JUMPI v10ee(0x10f6), v10ed

    Begin block 0x10f2
    prev=[0x1098], succ=[]
    =================================
    0x10f2: v10f2(0x0) = CONST 
    0x10f5: REVERT v10f2(0x0), v10f2(0x0)

    Begin block 0x10f60x1042
    prev=[0x1098], succ=[0x11030x1042, 0x11070x1042]
    =================================
    0x10f70x1042: v104210f7(0x2c6) = CONST 
    0x10fa0x1042: v104210fa = GAS 
    0x10fb0x1042: v104210fb = SUB v104210fa, v104210f7(0x2c6)
    0x10fc0x1042: v104210fc = CALL v104210fb, v10a3, v10e7(0x0), v10e2, v10e5, v10e2, v10de(0x20)
    0x10fd0x1042: v104210fd = ISZERO v104210fc
    0x10fe0x1042: v104210fe = ISZERO v104210fd
    0x10ff0x1042: v104210ff(0x1107) = CONST 
    0x11020x1042: JUMPI v104210ff(0x1107), v104210fe

    Begin block 0x11030x1042
    prev=[0x10f60x1042], succ=[]
    =================================
    0x11030x1042: v10421103(0x0) = CONST 
    0x11060x1042: REVERT v10421103(0x0), v10421103(0x0)

    Begin block 0x11070x1042
    prev=[0x10f60x1042], succ=[0x11180x1042, 0x111c0x1042]
    =================================
    0x110b0x1042: v1042110b(0x40) = CONST 
    0x110d0x1042: v1042110d = MLOAD v1042110b(0x40)
    0x110f0x1042: v1042110f = MLOAD v1042110d
    0x11120x1042: v10421112 = ISZERO v1042110f
    0x11130x1042: v10421113 = ISZERO v10421112
    0x11140x1042: v10421114(0x111c) = CONST 
    0x11170x1042: JUMPI v10421114(0x111c), v10421113

    Begin block 0x11180x1042
    prev=[0x11070x1042], succ=[]
    =================================
    0x11180x1042: v10421118(0x0) = CONST 
    0x111b0x1042: REVERT v10421118(0x0), v10421118(0x0)

    Begin block 0x111c0x1042
    prev=[0x1080, 0x11070x1042], succ=[]
    =================================
    0x111f0x1042: v1042111f(0x0) = CONST 
    0x11220x1042: v10421122 = SLOAD v1042111f(0x0)
    0x11230x1042: v10421123(0xff) = CONST 
    0x11250x1042: v10421125(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v10421123(0xff)
    0x11260x1042: v10421126 = AND v10421125(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v10421122
    0x11280x1042: SSTORE v1042111f(0x0), v10421126
    0x112a0x1042: v1042112a(0x1) = CONST 
    0x112d0x1042: RETURNPRIVATE v1042arg2, v1042112a(0x1)

}

function 0x113f(v113farg0, v113farg1) private {
    Begin block 0x113f
    prev=[], succ=[0x1584a]
    =================================
    0x1140: v1140(0x0) = CONST 
    0x1142: v1142(0x15825) = CONST 
    0x1145: v1145(0x17c) = CONST 
    0x1148: v1148(0x1584a) = CONST 
    0x114c: v114c(0xde0b6b3a7640000) = CONST 
    0x1155: v1155(0xffffffff) = CONST 
    0x115a: v115a(0x1587) = CONST 
    0x115d: v115d(0x1587) = AND v115a(0x1587), v1155(0xffffffff)
    0x115e: v115e_0 = CALLPRIVATE v115d(0x1587), v114c(0xde0b6b3a7640000), v113farg0, v1148(0x1584a)

    Begin block 0x1584a
    prev=[0x113f], succ=[0x15825]
    =================================
    0x1584c: v1584c(0xffffffff) = CONST 
    0x15851: v15851(0x15ac) = CONST 
    0x15854: v15854(0x15ac) = AND v15851(0x15ac), v1584c(0xffffffff)
    0x15855: v15855_0 = CALLPRIVATE v15854(0x15ac), v1145(0x17c), v115e_0, v1142(0x15825)

    Begin block 0x15825
    prev=[0x1584a], succ=[]
    =================================
    0x1582a: RETURNPRIVATE v113farg1, v15855_0

}

function 0x1185(v1185arg0, v1185arg1, v1185arg2) private {
    Begin block 0x1185
    prev=[], succ=[0x119f, 0x11a3]
    =================================
    0x1186: v1186(0xc) = CONST 
    0x1188: v1188 = SLOAD v1186(0xc)
    0x1189: v1189(0x0) = CONST 
    0x118c: v118c = CALLER 
    0x118d: v118d(0x1) = CONST 
    0x118f: v118f(0xa0) = CONST 
    0x1191: v1191(0x2) = CONST 
    0x1193: v1193(0x10000000000000000000000000000000000000000) = EXP v1191(0x2), v118f(0xa0)
    0x1194: v1194(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1193(0x10000000000000000000000000000000000000000), v118d(0x1)
    0x1197: v1197 = AND v1194(0xffffffffffffffffffffffffffffffffffffffff), v118c
    0x1199: v1199 = AND v1188, v1194(0xffffffffffffffffffffffffffffffffffffffff)
    0x119a: v119a = EQ v1199, v1197
    0x119b: v119b(0x11a3) = CONST 
    0x119e: JUMPI v119b(0x11a3), v119a

    Begin block 0x119f
    prev=[0x1185], succ=[]
    =================================
    0x119f: v119f(0x0) = CONST 
    0x11a2: REVERT v119f(0x0), v119f(0x0)

    Begin block 0x11a3
    prev=[0x1185], succ=[0x11af, 0x11b3]
    =================================
    0x11a4: v11a4(0x0) = CONST 
    0x11a6: v11a6 = SLOAD v11a4(0x0)
    0x11a7: v11a7(0xff) = CONST 
    0x11a9: v11a9 = AND v11a7(0xff), v11a6
    0x11aa: v11aa = ISZERO v11a9
    0x11ab: v11ab(0x11b3) = CONST 
    0x11ae: JUMPI v11ab(0x11b3), v11aa

    Begin block 0x11af
    prev=[0x11a3], succ=[]
    =================================
    0x11af: v11af(0x0) = CONST 
    0x11b2: REVERT v11af(0x0), v11af(0x0)

    Begin block 0x11b3
    prev=[0x11a3], succ=[0x1221, 0x10f60x1185]
    =================================
    0x11b4: v11b4(0x0) = CONST 
    0x11b7: v11b7 = SLOAD v11b4(0x0)
    0x11b8: v11b8(0xff) = CONST 
    0x11ba: v11ba(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v11b8(0xff)
    0x11bb: v11bb = AND v11ba(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v11b7
    0x11bc: v11bc(0x1) = CONST 
    0x11be: v11be = OR v11bc(0x1), v11bb
    0x11c0: SSTORE v11b4(0x0), v11be
    0x11c1: v11c1(0xc) = CONST 
    0x11c3: v11c3 = SLOAD v11c1(0xc)
    0x11c4: v11c4(0x1) = CONST 
    0x11c6: v11c6(0xa0) = CONST 
    0x11c8: v11c8(0x2) = CONST 
    0x11ca: v11ca(0x10000000000000000000000000000000000000000) = EXP v11c8(0x2), v11c6(0xa0)
    0x11cb: v11cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11ca(0x10000000000000000000000000000000000000000), v11c4(0x1)
    0x11ce: v11ce = AND v1185arg1, v11cb(0xffffffffffffffffffffffffffffffffffffffff)
    0x11d0: v11d0(0xa9059cbb) = CONST 
    0x11d8: v11d8 = AND v11cb(0xffffffffffffffffffffffffffffffffffffffff), v11c3
    0x11dc: v11dc(0x40) = CONST 
    0x11de: v11de = MLOAD v11dc(0x40)
    0x11df: v11df(0x20) = CONST 
    0x11e1: v11e1 = ADD v11df(0x20), v11de
    0x11e2: MSTORE v11e1, v11b4(0x0)
    0x11e3: v11e3(0x40) = CONST 
    0x11e5: v11e5 = MLOAD v11e3(0x40)
    0x11e6: v11e6(0xe0) = CONST 
    0x11e8: v11e8(0x2) = CONST 
    0x11ea: v11ea(0x100000000000000000000000000000000000000000000000000000000) = EXP v11e8(0x2), v11e6(0xe0)
    0x11eb: v11eb(0xffffffff) = CONST 
    0x11f1: v11f1(0xa9059cbb) = AND v11d0(0xa9059cbb), v11eb(0xffffffff)
    0x11f2: v11f2(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v11f1(0xa9059cbb), v11ea(0x100000000000000000000000000000000000000000000000000000000)
    0x11f4: MSTORE v11e5, v11f2(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x11f5: v11f5(0x1) = CONST 
    0x11f7: v11f7(0xa0) = CONST 
    0x11f9: v11f9(0x2) = CONST 
    0x11fb: v11fb(0x10000000000000000000000000000000000000000) = EXP v11f9(0x2), v11f7(0xa0)
    0x11fc: v11fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11fb(0x10000000000000000000000000000000000000000), v11f5(0x1)
    0x11ff: v11ff = AND v11d8, v11fc(0xffffffffffffffffffffffffffffffffffffffff)
    0x1200: v1200(0x4) = CONST 
    0x1203: v1203 = ADD v11e5, v1200(0x4)
    0x1204: MSTORE v1203, v11ff
    0x1205: v1205(0x24) = CONST 
    0x1208: v1208 = ADD v11e5, v1205(0x24)
    0x1209: MSTORE v1208, v1185arg0
    0x120a: v120a(0x44) = CONST 
    0x120c: v120c = ADD v120a(0x44), v11e5
    0x120d: v120d(0x20) = CONST 
    0x120f: v120f(0x40) = CONST 
    0x1211: v1211 = MLOAD v120f(0x40)
    0x1214: v1214 = SUB v120c, v1211
    0x1216: v1216(0x0) = CONST 
    0x121a: v121a = EXTCODESIZE v11ce
    0x121b: v121b = ISZERO v121a
    0x121c: v121c = ISZERO v121b
    0x121d: v121d(0x10f6) = CONST 
    0x1220: JUMPI v121d(0x10f6), v121c

    Begin block 0x1221
    prev=[0x11b3], succ=[]
    =================================
    0x1221: v1221(0x0) = CONST 
    0x1224: REVERT v1221(0x0), v1221(0x0)

    Begin block 0x10f60x1185
    prev=[0x11b3], succ=[0x11070x1185, 0x11030x1185]
    =================================
    0x10f70x1185: v118510f7(0x2c6) = CONST 
    0x10fa0x1185: v118510fa = GAS 
    0x10fb0x1185: v118510fb = SUB v118510fa, v118510f7(0x2c6)
    0x10fc0x1185: v118510fc = CALL v118510fb, v11ce, v1216(0x0), v1211, v1214, v1211, v120d(0x20)
    0x10fd0x1185: v118510fd = ISZERO v118510fc
    0x10fe0x1185: v118510fe = ISZERO v118510fd
    0x10ff0x1185: v118510ff(0x1107) = CONST 
    0x11020x1185: JUMPI v118510ff(0x1107), v118510fe

    Begin block 0x11070x1185
    prev=[0x10f60x1185], succ=[0x111c0x1185, 0x11180x1185]
    =================================
    0x110b0x1185: v1185110b(0x40) = CONST 
    0x110d0x1185: v1185110d = MLOAD v1185110b(0x40)
    0x110f0x1185: v1185110f = MLOAD v1185110d
    0x11120x1185: v11851112 = ISZERO v1185110f
    0x11130x1185: v11851113 = ISZERO v11851112
    0x11140x1185: v11851114(0x111c) = CONST 
    0x11170x1185: JUMPI v11851114(0x111c), v11851113

    Begin block 0x111c0x1185
    prev=[0x11070x1185], succ=[]
    =================================
    0x111f0x1185: v1185111f(0x0) = CONST 
    0x11220x1185: v11851122 = SLOAD v1185111f(0x0)
    0x11230x1185: v11851123(0xff) = CONST 
    0x11250x1185: v11851125(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v11851123(0xff)
    0x11260x1185: v11851126 = AND v11851125(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v11851122
    0x11280x1185: SSTORE v1185111f(0x0), v11851126
    0x112a0x1185: v1185112a(0x1) = CONST 
    0x112d0x1185: RETURNPRIVATE v1185arg2, v1185112a(0x1)

    Begin block 0x11180x1185
    prev=[0x11070x1185], succ=[]
    =================================
    0x11180x1185: v11851118(0x0) = CONST 
    0x111b0x1185: REVERT v11851118(0x0), v11851118(0x0)

    Begin block 0x11030x1185
    prev=[0x10f60x1185], succ=[]
    =================================
    0x11030x1185: v11851103(0x0) = CONST 
    0x11060x1185: REVERT v11851103(0x0), v11851103(0x0)

}

function 0x1250(v1250arg0) private {
    Begin block 0x1250
    prev=[], succ=[0x15875]
    =================================
    0x1251: v1251(0x0) = CONST 
    0x1253: v1253(0x15875) = CONST 
    0x1256: v1256(0x7) = CONST 
    0x1258: v1258 = SLOAD v1256(0x7)
    0x1259: v1259(0xea8) = CONST 
    0x125c: v125c_0 = CALLPRIVATE v1259(0xea8), v1258, v1253(0x15875)

    Begin block 0x15875
    prev=[0x1250], succ=[]
    =================================
    0x15879: RETURNPRIVATE v1250arg0, v125c_0

}

function 0x126b(v126barg0, v126barg1) private {
    Begin block 0x126b
    prev=[], succ=[0x127a, 0x127e]
    =================================
    0x126c: v126c(0x0) = CONST 
    0x126f: v126f = SLOAD v126c(0x0)
    0x1272: v1272(0xff) = CONST 
    0x1274: v1274 = AND v1272(0xff), v126f
    0x1275: v1275 = ISZERO v1274
    0x1276: v1276(0x127e) = CONST 
    0x1279: JUMPI v1276(0x127e), v1275

    Begin block 0x127a
    prev=[0x126b], succ=[]
    =================================
    0x127a: v127a(0x0) = CONST 
    0x127d: REVERT v127a(0x0), v127a(0x0)

    Begin block 0x127e
    prev=[0x126b], succ=[0x1293]
    =================================
    0x127f: v127f(0x0) = CONST 
    0x1282: v1282 = SLOAD v127f(0x0)
    0x1283: v1283(0xff) = CONST 
    0x1285: v1285(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1283(0xff)
    0x1286: v1286 = AND v1285(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1282
    0x1287: v1287(0x1) = CONST 
    0x1289: v1289 = OR v1287(0x1), v1286
    0x128b: SSTORE v127f(0x0), v1289
    0x128c: v128c(0x1293) = CONST 
    0x128f: v128f(0xced) = CONST 
    0x1292: v1292_0 = CALLPRIVATE v128f(0xced), v128c(0x1293)

    Begin block 0x1293
    prev=[0x127e], succ=[0x129a, 0x129e]
    =================================
    0x1294: v1294 = ISZERO v1292_0
    0x1295: v1295 = ISZERO v1294
    0x1296: v1296(0x129e) = CONST 
    0x1299: JUMPI v1296(0x129e), v1295

    Begin block 0x129a
    prev=[0x1293], succ=[]
    =================================
    0x129a: v129a(0x0) = CONST 
    0x129d: REVERT v129a(0x0), v129a(0x0)

    Begin block 0x129e
    prev=[0x1293], succ=[0x12d8]
    =================================
    0x12a0: v12a0(0x1) = CONST 
    0x12a2: v12a2(0xa0) = CONST 
    0x12a4: v12a4(0x2) = CONST 
    0x12a6: v12a6(0x10000000000000000000000000000000000000000) = EXP v12a4(0x2), v12a2(0xa0)
    0x12a7: v12a7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12a6(0x10000000000000000000000000000000000000000), v12a0(0x1)
    0x12aa: v12aa = AND v126barg0, v12a7(0xffffffffffffffffffffffffffffffffffffffff)
    0x12ab: v12ab(0x0) = CONST 
    0x12af: MSTORE v12ab(0x0), v12aa
    0x12b0: v12b0(0x9) = CONST 
    0x12b2: v12b2(0x20) = CONST 
    0x12b6: MSTORE v12b2(0x20), v12b0(0x9)
    0x12b7: v12b7(0x40) = CONST 
    0x12bb: v12bb = SHA3 v12ab(0x0), v12b7(0x40)
    0x12bc: v12bc = SLOAD v12bb
    0x12bd: v12bd(0xd) = CONST 
    0x12bf: v12bf = SLOAD v12bd(0xd)
    0x12c0: v12c0(0x3) = CONST 
    0x12c4: MSTORE v12b2(0x20), v12c0(0x3)
    0x12c6: v12c6 = SHA3 v12ab(0x0), v12b7(0x40)
    0x12c7: v12c7 = SLOAD v12c6
    0x12ca: v12ca(0x12d8) = CONST 
    0x12d2: v12d2 = AND v12a7(0xffffffffffffffffffffffffffffffffffffffff), v12bf
    0x12d4: v12d4(0x1380) = CONST 
    0x12d7: v12d7_0 = CALLPRIVATE v12d4(0x1380), v12c7, v12d2, v126barg0, v12ca(0x12d8)

    Begin block 0x12d8
    prev=[0x129e], succ=[0x1340, 0x111c0x126b]
    =================================
    0x12da: v12da(0x1) = CONST 
    0x12dc: v12dc(0xa0) = CONST 
    0x12de: v12de(0x2) = CONST 
    0x12e0: v12e0(0x10000000000000000000000000000000000000000) = EXP v12de(0x2), v12dc(0xa0)
    0x12e1: v12e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12e0(0x10000000000000000000000000000000000000000), v12da(0x1)
    0x12e3: v12e3 = AND v126barg0, v12e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x12e4: v12e4(0x0) = CONST 
    0x12e8: MSTORE v12e4(0x0), v12e3
    0x12e9: v12e9(0x9) = CONST 
    0x12eb: v12eb(0x20) = CONST 
    0x12ef: MSTORE v12eb(0x20), v12e9(0x9)
    0x12f0: v12f0(0x40) = CONST 
    0x12f4: v12f4 = SHA3 v12e4(0x0), v12f0(0x40)
    0x12f7: SSTORE v12f4, v12e4(0x0)
    0x12f8: v12f8(0x8) = CONST 
    0x12fc: MSTORE v12eb(0x20), v12f8(0x8)
    0x1300: v1300 = SHA3 v12e4(0x0), v12f0(0x40)
    0x1302: v1302 = SLOAD v1300
    0x1303: v1303(0xff) = CONST 
    0x1305: v1305(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1303(0xff)
    0x1306: v1306 = AND v1305(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1302
    0x1308: SSTORE v1300, v1306
    0x130c: v130c(0xd7dee2702d63ad89917b6a4da9981c90c4d24f8c2bdfd64c604ecae57d8d0651) = CONST 
    0x132e: v132e = MLOAD v12f0(0x40)
    0x132f: v132f(0x40) = CONST 
    0x1331: v1331 = MLOAD v132f(0x40)
    0x1334: v1334 = SUB v132e, v1331
    0x1336: LOG3 v1331, v1334, v130c(0xd7dee2702d63ad89917b6a4da9981c90c4d24f8c2bdfd64c604ecae57d8d0651), v12e3, v12bc
    0x1337: v1337(0x0) = CONST 
    0x133a: v133a = GT v12bc, v1337(0x0)
    0x133b: v133b = ISZERO v133a
    0x133c: v133c(0x111c) = CONST 
    0x133f: JUMPI v133c(0x111c), v133b

    Begin block 0x1340
    prev=[0x12d8], succ=[0x136c, 0x111c0x126b]
    =================================
    0x1340: v1340(0x1) = CONST 
    0x1342: v1342(0xa0) = CONST 
    0x1344: v1344(0x2) = CONST 
    0x1346: v1346(0x10000000000000000000000000000000000000000) = EXP v1344(0x2), v1342(0xa0)
    0x1347: v1347(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1346(0x10000000000000000000000000000000000000000), v1340(0x1)
    0x1349: v1349 = AND v126barg0, v1347(0xffffffffffffffffffffffffffffffffffffffff)
    0x134b: v134b = ISZERO v12bc
    0x134c: v134c(0x8fc) = CONST 
    0x134f: v134f = MUL v134c(0x8fc), v134b
    0x1351: v1351(0x40) = CONST 
    0x1353: v1353 = MLOAD v1351(0x40)
    0x1354: v1354(0x0) = CONST 
    0x1356: v1356(0x40) = CONST 
    0x1358: v1358 = MLOAD v1356(0x40)
    0x135b: v135b = SUB v1353, v1358
    0x1360: v1360 = CALL v134f, v1349, v12bc, v1358, v135b, v1358, v1354(0x0)
    0x1366: v1366 = ISZERO v1360
    0x1367: v1367 = ISZERO v1366
    0x1368: v1368(0x111c) = CONST 
    0x136b: JUMPI v1368(0x111c), v1367

    Begin block 0x136c
    prev=[0x1340], succ=[]
    =================================
    0x136c: v136c(0x0) = CONST 
    0x136f: REVERT v136c(0x0), v136c(0x0)

    Begin block 0x111c0x126b
    prev=[0x12d8, 0x1340], succ=[]
    =================================
    0x111f0x126b: v126b111f(0x0) = CONST 
    0x11220x126b: v126b1122 = SLOAD v126b111f(0x0)
    0x11230x126b: v126b1123(0xff) = CONST 
    0x11250x126b: v126b1125(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v126b1123(0xff)
    0x11260x126b: v126b1126 = AND v126b1125(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v126b1122
    0x11280x126b: SSTORE v126b111f(0x0), v126b1126
    0x112a0x126b: v126b112a(0x1) = CONST 
    0x112d0x126b: RETURNPRIVATE v126barg1, v126b112a(0x1)

}

function 0x1370(v1370arg0, v1370arg1, v1370arg2) private {
    Begin block 0x1370
    prev=[], succ=[0x137c, 0x15899]
    =================================
    0x1373: v1373 = ADD v1370arg0, v1370arg1
    0x1376: v1376 = LT v1373, v1370arg1
    0x1377: v1377 = ISZERO v1376
    0x1378: v1378(0x15899) = CONST 
    0x137b: JUMPI v1378(0x15899), v1377

    Begin block 0x137c
    prev=[0x1370], succ=[]
    =================================
    0x137c: v137c(0x0) = CONST 
    0x137f: REVERT v137c(0x0), v137c(0x0)

    Begin block 0x15899
    prev=[0x1370], succ=[]
    =================================
    0x1589e: RETURNPRIVATE v1370arg2, v1373

}

function 0x1380(v1380arg0, v1380arg1, v1380arg2, v1380arg3) private {
    Begin block 0x1380
    prev=[], succ=[0x13a1, 0x13a5]
    =================================
    0x1381: v1381(0x1) = CONST 
    0x1383: v1383(0xa0) = CONST 
    0x1385: v1385(0x2) = CONST 
    0x1387: v1387(0x10000000000000000000000000000000000000000) = EXP v1385(0x2), v1383(0xa0)
    0x1388: v1388(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1387(0x10000000000000000000000000000000000000000), v1381(0x1)
    0x138a: v138a = AND v1380arg2, v1388(0xffffffffffffffffffffffffffffffffffffffff)
    0x138b: v138b(0x0) = CONST 
    0x138f: MSTORE v138b(0x0), v138a
    0x1390: v1390(0x3) = CONST 
    0x1392: v1392(0x20) = CONST 
    0x1394: MSTORE v1392(0x20), v1390(0x3)
    0x1395: v1395(0x40) = CONST 
    0x1398: v1398 = SHA3 v138b(0x0), v1395(0x40)
    0x1399: v1399 = SLOAD v1398
    0x139b: v139b = GT v1380arg0, v1399
    0x139c: v139c = ISZERO v139b
    0x139d: v139d(0x13a5) = CONST 
    0x13a0: JUMPI v139d(0x13a5), v139c

    Begin block 0x13a1
    prev=[0x1380], succ=[]
    =================================
    0x13a1: v13a1(0x0) = CONST 
    0x13a4: REVERT v13a1(0x0), v13a1(0x0)

    Begin block 0x13a5
    prev=[0x1380], succ=[0x13f4, 0x13fb]
    =================================
    0x13a7: v13a7(0x1) = CONST 
    0x13a9: v13a9(0xa0) = CONST 
    0x13ab: v13ab(0x2) = CONST 
    0x13ad: v13ad(0x10000000000000000000000000000000000000000) = EXP v13ab(0x2), v13a9(0xa0)
    0x13ae: v13ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13ad(0x10000000000000000000000000000000000000000), v13a7(0x1)
    0x13af: v13af = AND v13ae(0xffffffffffffffffffffffffffffffffffffffff), v1380arg1
    0x13b1: v13b1(0x1) = CONST 
    0x13b3: v13b3(0xa0) = CONST 
    0x13b5: v13b5(0x2) = CONST 
    0x13b7: v13b7(0x10000000000000000000000000000000000000000) = EXP v13b5(0x2), v13b3(0xa0)
    0x13b8: v13b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13b7(0x10000000000000000000000000000000000000000), v13b1(0x1)
    0x13b9: v13b9 = AND v13b8(0xffffffffffffffffffffffffffffffffffffffff), v1380arg2
    0x13ba: v13ba(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x13dc: v13dc(0x40) = CONST 
    0x13de: v13de = MLOAD v13dc(0x40)
    0x13e1: MSTORE v13de, v1380arg0
    0x13e2: v13e2(0x20) = CONST 
    0x13e4: v13e4 = ADD v13e2(0x20), v13de
    0x13e5: v13e5(0x40) = CONST 
    0x13e7: v13e7 = MLOAD v13e5(0x40)
    0x13ea: v13ea = SUB v13e4, v13e7
    0x13ec: LOG3 v13e7, v13ea, v13ba(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v13b9, v13af
    0x13ee: v13ee = ISZERO v1380arg0
    0x13ef: v13ef = ISZERO v13ee
    0x13f0: v13f0(0x13fb) = CONST 
    0x13f3: JUMPI v13f0(0x13fb), v13ef

    Begin block 0x13f4
    prev=[0x13a5], succ=[0x158be]
    =================================
    0x13f5: v13f5(0x1) = CONST 
    0x13f7: v13f7(0x158be) = CONST 
    0x13fa: JUMP v13f7(0x158be)

    Begin block 0x158be
    prev=[0x13f4], succ=[]
    =================================
    0x158c4: RETURNPRIVATE v1380arg3, v13f5(0x1)

    Begin block 0x13fb
    prev=[0x13a5], succ=[0x1424]
    =================================
    0x13fc: v13fc(0x1) = CONST 
    0x13fe: v13fe(0xa0) = CONST 
    0x1400: v1400(0x2) = CONST 
    0x1402: v1402(0x10000000000000000000000000000000000000000) = EXP v1400(0x2), v13fe(0xa0)
    0x1403: v1403(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1402(0x10000000000000000000000000000000000000000), v13fc(0x1)
    0x1405: v1405 = AND v1380arg2, v1403(0xffffffffffffffffffffffffffffffffffffffff)
    0x1406: v1406(0x0) = CONST 
    0x140a: MSTORE v1406(0x0), v1405
    0x140b: v140b(0x3) = CONST 
    0x140d: v140d(0x20) = CONST 
    0x140f: MSTORE v140d(0x20), v140b(0x3)
    0x1410: v1410(0x40) = CONST 
    0x1413: v1413 = SHA3 v1406(0x0), v1410(0x40)
    0x1414: v1414 = SLOAD v1413
    0x1415: v1415(0x1424) = CONST 
    0x141a: v141a(0xffffffff) = CONST 
    0x141f: v141f(0x15da) = CONST 
    0x1422: v1422(0x15da) = AND v141f(0x15da), v141a(0xffffffff)
    0x1423: v1423_0 = CALLPRIVATE v1422(0x15da), v1380arg0, v1414, v1415(0x1424)

    Begin block 0x1424
    prev=[0x13fb], succ=[0x1459]
    =================================
    0x1425: v1425(0x1) = CONST 
    0x1427: v1427(0xa0) = CONST 
    0x1429: v1429(0x2) = CONST 
    0x142b: v142b(0x10000000000000000000000000000000000000000) = EXP v1429(0x2), v1427(0xa0)
    0x142c: v142c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v142b(0x10000000000000000000000000000000000000000), v1425(0x1)
    0x142f: v142f = AND v1380arg2, v142c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1430: v1430(0x0) = CONST 
    0x1434: MSTORE v1430(0x0), v142f
    0x1435: v1435(0x3) = CONST 
    0x1437: v1437(0x20) = CONST 
    0x1439: MSTORE v1437(0x20), v1435(0x3)
    0x143a: v143a(0x40) = CONST 
    0x143e: v143e = SHA3 v1430(0x0), v143a(0x40)
    0x1442: SSTORE v143e, v1423_0
    0x1445: v1445 = AND v1380arg1, v142c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1447: MSTORE v1430(0x0), v1445
    0x1448: v1448 = SHA3 v1430(0x0), v143a(0x40)
    0x1449: v1449 = SLOAD v1448
    0x144a: v144a(0x1459) = CONST 
    0x144f: v144f(0xffffffff) = CONST 
    0x1454: v1454(0x1370) = CONST 
    0x1457: v1457(0x1370) = AND v1454(0x1370), v144f(0xffffffff)
    0x1458: v1458_0 = CALLPRIVATE v1457(0x1370), v1380arg0, v1449, v144a(0x1459)

    Begin block 0x1459
    prev=[0x1424], succ=[0x159e9]
    =================================
    0x145a: v145a(0x1) = CONST 
    0x145c: v145c(0xa0) = CONST 
    0x145e: v145e(0x2) = CONST 
    0x1460: v1460(0x10000000000000000000000000000000000000000) = EXP v145e(0x2), v145c(0xa0)
    0x1461: v1461(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1460(0x10000000000000000000000000000000000000000), v145a(0x1)
    0x1463: v1463 = AND v1380arg1, v1461(0xffffffffffffffffffffffffffffffffffffffff)
    0x1464: v1464(0x0) = CONST 
    0x1468: MSTORE v1464(0x0), v1463
    0x1469: v1469(0x3) = CONST 
    0x146b: v146b(0x20) = CONST 
    0x146d: MSTORE v146b(0x20), v1469(0x3)
    0x146e: v146e(0x40) = CONST 
    0x1471: v1471 = SHA3 v1464(0x0), v146e(0x40)
    0x1472: SSTORE v1471, v1458_0
    0x1474: v1474(0x1) = CONST 
    0x7254: v7254(0x159e9) = CONST 
    0x7274: JUMP v7254(0x159e9)

    Begin block 0x159e9
    prev=[0x1459], succ=[]
    =================================
    0x159ef: RETURNPRIVATE v1380arg3, v1474(0x1)

}

function 0x14e9(v14e9arg0, v14e9arg1, v14e9arg2, v14e9arg3) private {
    Begin block 0x14e9
    prev=[], succ=[0x151a, 0x151e]
    =================================
    0x14ea: v14ea(0x1) = CONST 
    0x14ec: v14ec(0xa0) = CONST 
    0x14ee: v14ee(0x2) = CONST 
    0x14f0: v14f0(0x10000000000000000000000000000000000000000) = EXP v14ee(0x2), v14ec(0xa0)
    0x14f1: v14f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14f0(0x10000000000000000000000000000000000000000), v14ea(0x1)
    0x14f4: v14f4 = AND v14e9arg2, v14f1(0xffffffffffffffffffffffffffffffffffffffff)
    0x14f5: v14f5(0x0) = CONST 
    0x14f9: MSTORE v14f5(0x0), v14f4
    0x14fa: v14fa(0x4) = CONST 
    0x14fc: v14fc(0x20) = CONST 
    0x1500: MSTORE v14fc(0x20), v14fa(0x4)
    0x1501: v1501(0x40) = CONST 
    0x1505: v1505 = SHA3 v14f5(0x0), v1501(0x40)
    0x1506: v1506 = CALLER 
    0x1509: v1509 = AND v14f1(0xffffffffffffffffffffffffffffffffffffffff), v1506
    0x150b: MSTORE v14f5(0x0), v1509
    0x150e: MSTORE v14fc(0x20), v1505
    0x1511: v1511 = SHA3 v14f5(0x0), v1501(0x40)
    0x1512: v1512 = SLOAD v1511
    0x1514: v1514 = GT v14e9arg0, v1512
    0x1515: v1515 = ISZERO v1514
    0x1516: v1516(0x151e) = CONST 
    0x1519: JUMPI v1516(0x151e), v1515

    Begin block 0x151a
    prev=[0x14e9], succ=[]
    =================================
    0x151a: v151a(0x0) = CONST 
    0x151d: REVERT v151a(0x0), v151a(0x0)

    Begin block 0x151e
    prev=[0x14e9], succ=[0x1555]
    =================================
    0x151f: v151f(0x1) = CONST 
    0x1521: v1521(0xa0) = CONST 
    0x1523: v1523(0x2) = CONST 
    0x1525: v1525(0x10000000000000000000000000000000000000000) = EXP v1523(0x2), v1521(0xa0)
    0x1526: v1526(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1525(0x10000000000000000000000000000000000000000), v151f(0x1)
    0x1529: v1529 = AND v14e9arg2, v1526(0xffffffffffffffffffffffffffffffffffffffff)
    0x152a: v152a(0x0) = CONST 
    0x152e: MSTORE v152a(0x0), v1529
    0x152f: v152f(0x4) = CONST 
    0x1531: v1531(0x20) = CONST 
    0x1535: MSTORE v1531(0x20), v152f(0x4)
    0x1536: v1536(0x40) = CONST 
    0x153a: v153a = SHA3 v152a(0x0), v1536(0x40)
    0x153b: v153b = CALLER 
    0x153e: v153e = AND v1526(0xffffffffffffffffffffffffffffffffffffffff), v153b
    0x1540: MSTORE v152a(0x0), v153e
    0x1543: MSTORE v1531(0x20), v153a
    0x1544: v1544 = SHA3 v152a(0x0), v1536(0x40)
    0x1545: v1545 = SLOAD v1544
    0x1546: v1546(0x1555) = CONST 
    0x154b: v154b(0xffffffff) = CONST 
    0x1550: v1550(0x15da) = CONST 
    0x1553: v1553(0x15da) = AND v1550(0x15da), v154b(0xffffffff)
    0x1554: v1554_0 = CALLPRIVATE v1553(0x15da), v14e9arg0, v1545, v1546(0x1555)

    Begin block 0x1555
    prev=[0x151e], succ=[0x158e4]
    =================================
    0x1556: v1556(0x1) = CONST 
    0x1558: v1558(0xa0) = CONST 
    0x155a: v155a(0x2) = CONST 
    0x155c: v155c(0x10000000000000000000000000000000000000000) = EXP v155a(0x2), v1558(0xa0)
    0x155d: v155d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v155c(0x10000000000000000000000000000000000000000), v1556(0x1)
    0x1560: v1560 = AND v14e9arg2, v155d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1561: v1561(0x0) = CONST 
    0x1565: MSTORE v1561(0x0), v1560
    0x1566: v1566(0x4) = CONST 
    0x1568: v1568(0x20) = CONST 
    0x156c: MSTORE v1568(0x20), v1566(0x4)
    0x156d: v156d(0x40) = CONST 
    0x1571: v1571 = SHA3 v1561(0x0), v156d(0x40)
    0x1572: v1572 = CALLER 
    0x1575: v1575 = AND v155d(0xffffffffffffffffffffffffffffffffffffffff), v1572
    0x1577: MSTORE v1561(0x0), v1575
    0x157a: MSTORE v1568(0x20), v1571
    0x157b: v157b = SHA3 v1561(0x0), v156d(0x40)
    0x157c: SSTORE v157b, v1554_0
    0x157d: v157d(0x158e4) = CONST 
    0x1583: v1583(0x1380) = CONST 
    0x1586: v1586_0 = CALLPRIVATE v1583(0x1380), v14e9arg0, v14e9arg1, v14e9arg2, v157d(0x158e4)

    Begin block 0x158e4
    prev=[0x1555], succ=[]
    =================================
    0x158eb: RETURNPRIVATE v14e9arg3, v1586_0

}

function 0x1587(v1587arg0, v1587arg1, v1587arg2) private {
    Begin block 0x1587
    prev=[], succ=[0x1592, 0x15a1]
    =================================
    0x158a: v158a = MUL v1587arg0, v1587arg1
    0x158c: v158c = ISZERO v1587arg1
    0x158e: v158e(0x15a1) = CONST 
    0x1591: JUMPI v158e(0x15a1), v158c

    Begin block 0x1592
    prev=[0x1587], succ=[0x159d, 0x159e]
    =================================
    0x1597: v1597 = ISZERO v1587arg1
    0x1598: v1598 = ISZERO v1597
    0x1599: v1599(0x159e) = CONST 
    0x159c: JUMPI v1599(0x159e), v1598

    Begin block 0x159d
    prev=[0x1592], succ=[]
    =================================
    0x159d: THROW 

    Begin block 0x159e
    prev=[0x1592], succ=[0x15a1]
    =================================
    0x159f: v159f = DIV v158a, v1587arg1
    0x15a0: v15a0 = EQ v159f, v1587arg0
    0x7c54: v7c54(0x15a1) = CONST 
    0x7c74: JUMP v7c54(0x15a1)

    Begin block 0x15a1
    prev=[0x1587, 0x159e], succ=[0x15a8, 0x1590b]
    =================================
    0x15a1_0x0: v15a1_0 = PHI v158c, v15a0
    0x15a2: v15a2 = ISZERO v15a1_0
    0x15a3: v15a3 = ISZERO v15a2
    0x15a4: v15a4(0x1590b) = CONST 
    0x15a7: JUMPI v15a4(0x1590b), v15a3

    Begin block 0x15a8
    prev=[0x15a1], succ=[]
    =================================
    0x15a8: v15a8(0x0) = CONST 
    0x15ab: REVERT v15a8(0x0), v15a8(0x0)

    Begin block 0x1590b
    prev=[0x15a1], succ=[]
    =================================
    0x15910: RETURNPRIVATE v1587arg2, v158a

}

function 0x15ac(v15acarg0, v15acarg1, v15acarg2) private {
    Begin block 0x15ac
    prev=[], succ=[0x15b6, 0x15ba]
    =================================
    0x15ad: v15ad(0x0) = CONST 
    0x15b1: v15b1 = GT v15acarg0, v15ad(0x0)
    0x15b2: v15b2(0x15ba) = CONST 
    0x15b5: JUMPI v15b2(0x15ba), v15b1

    Begin block 0x15b6
    prev=[0x15ac], succ=[]
    =================================
    0x15b6: v15b6(0x0) = CONST 
    0x15b9: REVERT v15b6(0x0), v15b6(0x0)

    Begin block 0x15ba
    prev=[0x15ac], succ=[0x15c4, 0x15c5]
    =================================
    0x15be: v15be = ISZERO v15acarg0
    0x15bf: v15bf = ISZERO v15be
    0x15c0: v15c0(0x15c5) = CONST 
    0x15c3: JUMPI v15c0(0x15c5), v15bf

    Begin block 0x15c4
    prev=[0x15ba], succ=[]
    =================================
    0x15c4: THROW 

    Begin block 0x15c5
    prev=[0x15ba], succ=[]
    =================================
    0x15c6: v15c6 = DIV v15acarg1, v15acarg0
    0x15cc: RETURNPRIVATE v15acarg2, v15c6

}

function 0x15cd(v15cdarg0, v15cdarg1, v15cdarg2) private {
    Begin block 0x15cd
    prev=[], succ=[0x15930]
    =================================
    0x15ce: v15ce(0x0) = CONST 
    0x15d0: v15d0(0x15930) = CONST 
    0x15d3: v15d3 = CALLER 
    0x15d6: v15d6(0x1380) = CONST 
    0x15d9: v15d9_0 = CALLPRIVATE v15d6(0x1380), v15cdarg0, v15cdarg1, v15d3, v15d0(0x15930)

    Begin block 0x15930
    prev=[0x15cd], succ=[]
    =================================
    0x15936: RETURNPRIVATE v15cdarg2, v15d9_0

}

function 0x15da(v15daarg0, v15daarg1, v15daarg2) private {
    Begin block 0x15da
    prev=[], succ=[0x15e5, 0x15e9]
    =================================
    0x15db: v15db(0x0) = CONST 
    0x15df: v15df = GT v15daarg0, v15daarg1
    0x15e0: v15e0 = ISZERO v15df
    0x15e1: v15e1(0x15e9) = CONST 
    0x15e4: JUMPI v15e1(0x15e9), v15e0

    Begin block 0x15e5
    prev=[0x15da], succ=[]
    =================================
    0x15e5: v15e5(0x0) = CONST 
    0x15e8: REVERT v15e5(0x0), v15e5(0x0)

    Begin block 0x15e9
    prev=[0x15da], succ=[]
    =================================
    0x15ec: v15ec = SUB v15daarg1, v15daarg0
    0x15ee: RETURNPRIVATE v15daarg2, v15ec

}

function fallback()() public {
    Begin block 0x221
    prev=[], succ=[0x22a]
    =================================
    0x222: v222(0x22a) = CONST 
    0x225: v225 = CALLER 
    0x226: v226(0x732) = CONST 
    0x229: v229_0 = CALLPRIVATE v226(0x732), v225, v222(0x22a)

    Begin block 0x22a
    prev=[0x221], succ=[]
    =================================
    0x22c: STOP 

}

function name()() public {
    Begin block 0x22d
    prev=[], succ=[0x234, 0x238]
    =================================
    0x22e: v22e = CALLVALUE 
    0x22f: v22f = ISZERO v22e
    0x230: v230(0x238) = CONST 
    0x233: JUMPI v230(0x238), v22f

    Begin block 0x234
    prev=[0x22d], succ=[]
    =================================
    0x234: v234(0x0) = CONST 
    0x237: REVERT v234(0x0), v234(0x0)

    Begin block 0x238
    prev=[0x22d], succ=[0xf908]
    =================================
    0x239: v239(0xf908) = CONST 
    0x23c: v23c(0x892) = CONST 
    0x23f: v23f_0, v23f_1 = CALLPRIVATE v23c(0x892), v239(0xf908)

    Begin block 0xf908
    prev=[0x238], succ=[0x2640x22d]
    =================================
    0xf909: vf909(0x40) = CONST 
    0xf90b: vf90b = MLOAD vf909(0x40)
    0xf90c: vf90c(0x20) = CONST 
    0xf910: MSTORE vf90b, vf90c(0x20)
    0xf914: vf914 = ADD vf90b, vf90c(0x20)
    0xf918: vf918 = MLOAD v23f_0
    0xf91a: MSTORE vf914, vf918
    0xf91b: vf91b(0x20) = CONST 
    0xf91d: vf91d = ADD vf91b(0x20), vf914
    0xf921: vf921 = MLOAD v23f_0
    0xf923: vf923(0x20) = CONST 
    0xf925: vf925 = ADD vf923(0x20), v23f_0
    0xf92a: vf92a(0x0) = CONST 
    0x1231c: v1231c(0x264) = CONST 
    0x1233c: JUMP v1231c(0x264)

    Begin block 0x2640x22d
    prev=[0xf908, 0x26d0x22d], succ=[0x27c0x22d, 0x26d0x22d]
    =================================
    0x2640x22d_0x0: v26422d_0 = PHI vf92a(0x0), v22d277
    0x2670x22d: v22d267 = LT v26422d_0, vf921
    0x2680x22d: v22d268 = ISZERO v22d267
    0x2690x22d: v22d269(0x27c) = CONST 
    0x26c0x22d: JUMPI v22d269(0x27c), v22d268

    Begin block 0x27c0x22d
    prev=[0x2640x22d], succ=[0x2a90x22d, 0x2900x22d]
    =================================
    0x2850x22d: v22d285 = ADD vf921, vf91d
    0x2870x22d: v22d287(0x1f) = CONST 
    0x2890x22d: v22d289 = AND v22d287(0x1f), vf921
    0x28b0x22d: v22d28b = ISZERO v22d289
    0x28c0x22d: v22d28c(0x2a9) = CONST 
    0x28f0x22d: JUMPI v22d28c(0x2a9), v22d28b

    Begin block 0x2a90x22d
    prev=[0x27c0x22d, 0x2900x22d], succ=[]
    =================================
    0x2a90x22d_0x1: v2a922d_1 = PHI v22d285, v22d2a6
    0x2af0x22d: v22d2af(0x40) = CONST 
    0x2b10x22d: v22d2b1 = MLOAD v22d2af(0x40)
    0x2b40x22d: v22d2b4 = SUB v2a922d_1, v22d2b1
    0x2b60x22d: RETURN v22d2b1, v22d2b4

    Begin block 0x2900x22d
    prev=[0x27c0x22d], succ=[0x2a90x22d]
    =================================
    0x2920x22d: v22d292 = SUB v22d285, v22d289
    0x2940x22d: v22d294 = MLOAD v22d292
    0x2950x22d: v22d295(0x1) = CONST 
    0x2980x22d: v22d298(0x20) = CONST 
    0x29a0x22d: v22d29a = SUB v22d298(0x20), v22d289
    0x29b0x22d: v22d29b(0x100) = CONST 
    0x29e0x22d: v22d29e = EXP v22d29b(0x100), v22d29a
    0x29f0x22d: v22d29f = SUB v22d29e, v22d295(0x1)
    0x2a00x22d: v22d2a0 = NOT v22d29f
    0x2a10x22d: v22d2a1 = AND v22d2a0, v22d294
    0x2a30x22d: MSTORE v22d292, v22d2a1
    0x2a40x22d: v22d2a4(0x20) = CONST 
    0x2a60x22d: v22d2a6 = ADD v22d2a4(0x20), v22d292
    0x36540x22d: v22d3654(0x2a9) = CONST 
    0x36740x22d: JUMP v22d3654(0x2a9)

    Begin block 0x26d0x22d
    prev=[0x2640x22d], succ=[0x2640x22d]
    =================================
    0x26d0x22d_0x0: v26d22d_0 = PHI vf92a(0x0), v22d277
    0x26f0x22d: v22d26f = ADD vf925, v26d22d_0
    0x2700x22d: v22d270 = MLOAD v22d26f
    0x2730x22d: v22d273 = ADD v26d22d_0, vf91d
    0x2740x22d: MSTORE v22d273, v22d270
    0x2750x22d: v22d275(0x20) = CONST 
    0x2770x22d: v22d277 = ADD v22d275(0x20), v26d22d_0
    0x2780x22d: v22d278(0x264) = CONST 
    0x27b0x22d: JUMP v22d278(0x264)

}

function approve(address,uint256)() public {
    Begin block 0x2b7
    prev=[], succ=[0x2be, 0x2c2]
    =================================
    0x2b8: v2b8 = CALLVALUE 
    0x2b9: v2b9 = ISZERO v2b8
    0x2ba: v2ba(0x2c2) = CONST 
    0x2bd: JUMPI v2ba(0x2c2), v2b9

    Begin block 0x2be
    prev=[0x2b7], succ=[]
    =================================
    0x2be: v2be(0x0) = CONST 
    0x2c1: REVERT v2be(0x0), v2be(0x0)

    Begin block 0x2c2
    prev=[0x2b7], succ=[0x1235c]
    =================================
    0x2c3: v2c3(0x1235c) = CONST 
    0x2c6: v2c6(0x1) = CONST 
    0x2c8: v2c8(0xa0) = CONST 
    0x2ca: v2ca(0x2) = CONST 
    0x2cc: v2cc(0x10000000000000000000000000000000000000000) = EXP v2ca(0x2), v2c8(0xa0)
    0x2cd: v2cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2cc(0x10000000000000000000000000000000000000000), v2c6(0x1)
    0x2ce: v2ce(0x4) = CONST 
    0x2d0: v2d0 = CALLDATALOAD v2ce(0x4)
    0x2d1: v2d1 = AND v2d0, v2cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d2: v2d2(0x24) = CONST 
    0x2d4: v2d4 = CALLDATALOAD v2d2(0x24)
    0x2d5: v2d5(0x930) = CONST 
    0x2d8: v2d8_0 = CALLPRIVATE v2d5(0x930), v2d4, v2d1, v2c3(0x1235c)

    Begin block 0x1235c
    prev=[0x2c2], succ=[]
    =================================
    0x1235d: v1235d(0x40) = CONST 
    0x1235f: v1235f = MLOAD v1235d(0x40)
    0x12361: v12361 = ISZERO v2d8_0
    0x12362: v12362 = ISZERO v12361
    0x12364: MSTORE v1235f, v12362
    0x12365: v12365(0x20) = CONST 
    0x12367: v12367 = ADD v12365(0x20), v1235f
    0x12368: v12368(0x40) = CONST 
    0x1236a: v1236a = MLOAD v12368(0x40)
    0x1236d: v1236d = SUB v12367, v1236a
    0x1236f: RETURN v1236a, v1236d

}

function totalSupply()() public {
    Begin block 0x2ed
    prev=[], succ=[0x2f4, 0x2f8]
    =================================
    0x2ee: v2ee = CALLVALUE 
    0x2ef: v2ef = ISZERO v2ee
    0x2f0: v2f0(0x2f8) = CONST 
    0x2f3: JUMPI v2f0(0x2f8), v2ef

    Begin block 0x2f4
    prev=[0x2ed], succ=[]
    =================================
    0x2f4: v2f4(0x0) = CONST 
    0x2f7: REVERT v2f4(0x0), v2f4(0x0)

    Begin block 0x2f8
    prev=[0x2ed], succ=[0x96d]
    =================================
    0x2f9: v2f9(0x1238f) = CONST 
    0x2fc: v2fc(0x96d) = CONST 
    0x2ff: JUMP v2fc(0x96d)

    Begin block 0x96d
    prev=[0x2f8], succ=[0x1238f]
    =================================
    0x96e: v96e(0x1) = CONST 
    0x970: v970 = SLOAD v96e(0x1)
    0x972: JUMP v2f9(0x1238f)

    Begin block 0x1238f
    prev=[0x96d], succ=[]
    =================================
    0x12390: v12390(0x40) = CONST 
    0x12392: v12392 = MLOAD v12390(0x40)
    0x12395: MSTORE v12392, v970
    0x12396: v12396(0x20) = CONST 
    0x12398: v12398 = ADD v12396(0x20), v12392
    0x12399: v12399(0x40) = CONST 
    0x1239b: v1239b = MLOAD v12399(0x40)
    0x1239e: v1239e = SUB v12398, v1239b
    0x123a0: RETURN v1239b, v1239e

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x312
    prev=[], succ=[0x319, 0x31d]
    =================================
    0x313: v313 = CALLVALUE 
    0x314: v314 = ISZERO v313
    0x315: v315(0x31d) = CONST 
    0x318: JUMPI v315(0x31d), v314

    Begin block 0x319
    prev=[0x312], succ=[]
    =================================
    0x319: v319(0x0) = CONST 
    0x31c: REVERT v319(0x0), v319(0x0)

    Begin block 0x31d
    prev=[0x312], succ=[0x973]
    =================================
    0x31e: v31e(0x123c0) = CONST 
    0x321: v321(0x1) = CONST 
    0x323: v323(0xa0) = CONST 
    0x325: v325(0x2) = CONST 
    0x327: v327(0x10000000000000000000000000000000000000000) = EXP v325(0x2), v323(0xa0)
    0x328: v328(0xffffffffffffffffffffffffffffffffffffffff) = SUB v327(0x10000000000000000000000000000000000000000), v321(0x1)
    0x329: v329(0x4) = CONST 
    0x32b: v32b = CALLDATALOAD v329(0x4)
    0x32d: v32d = AND v328(0xffffffffffffffffffffffffffffffffffffffff), v32b
    0x32f: v32f(0x24) = CONST 
    0x331: v331 = CALLDATALOAD v32f(0x24)
    0x332: v332 = AND v331, v328(0xffffffffffffffffffffffffffffffffffffffff)
    0x333: v333(0x44) = CONST 
    0x335: v335 = CALLDATALOAD v333(0x44)
    0x336: v336(0x973) = CONST 
    0x339: JUMP v336(0x973)

    Begin block 0x973
    prev=[0x31d], succ=[0x980, 0x984]
    =================================
    0x974: v974(0x0) = CONST 
    0x977: v977 = SLOAD v974(0x0)
    0x978: v978(0xff) = CONST 
    0x97a: v97a = AND v978(0xff), v977
    0x97b: v97b = ISZERO v97a
    0x97c: v97c(0x984) = CONST 
    0x97f: JUMPI v97c(0x984), v97b

    Begin block 0x980
    prev=[0x973], succ=[]
    =================================
    0x980: v980(0x0) = CONST 
    0x983: REVERT v980(0x0), v980(0x0)

    Begin block 0x984
    prev=[0x973], succ=[0x9a3, 0x9a7]
    =================================
    0x985: v985(0x0) = CONST 
    0x988: v988 = SLOAD v985(0x0)
    0x989: v989(0xff) = CONST 
    0x98b: v98b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v989(0xff)
    0x98c: v98c = AND v98b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v988
    0x98d: v98d(0x1) = CONST 
    0x98f: v98f = OR v98d(0x1), v98c
    0x991: SSTORE v985(0x0), v98f
    0x992: v992(0x5) = CONST 
    0x994: v994 = SLOAD v992(0x5)
    0x995: v995(0x100) = CONST 
    0x999: v999 = DIV v994, v995(0x100)
    0x99a: v99a(0xff) = CONST 
    0x99c: v99c = AND v99a(0xff), v999
    0x99d: v99d = ISZERO v99c
    0x99e: v99e = ISZERO v99d
    0x99f: v99f(0x9a7) = CONST 
    0x9a2: JUMPI v99f(0x9a7), v99e

    Begin block 0x9a3
    prev=[0x984], succ=[]
    =================================
    0x9a3: v9a3(0x0) = CONST 
    0x9a6: REVERT v9a3(0x0), v9a3(0x0)

    Begin block 0x9a7
    prev=[0x984], succ=[0x9b2]
    =================================
    0x9a8: v9a8(0x9b2) = CONST 
    0x9ae: v9ae(0x14e9) = CONST 
    0x9b1: v9b1_0 = CALLPRIVATE v9ae(0x14e9), v335, v332, v32d, v9a8(0x9b2)

    Begin block 0x9b2
    prev=[0x9a7], succ=[0x9ca, 0xa4e]
    =================================
    0x9b4: v9b4(0x6) = CONST 
    0x9b6: v9b6 = SLOAD v9b4(0x6)
    0x9b7: v9b7(0x1) = CONST 
    0x9b9: v9b9(0xa0) = CONST 
    0x9bb: v9bb(0x2) = CONST 
    0x9bd: v9bd(0x10000000000000000000000000000000000000000) = EXP v9bb(0x2), v9b9(0xa0)
    0x9be: v9be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9bd(0x10000000000000000000000000000000000000000), v9b7(0x1)
    0x9c1: v9c1 = AND v9be(0xffffffffffffffffffffffffffffffffffffffff), v332
    0x9c3: v9c3 = AND v9b6, v9be(0xffffffffffffffffffffffffffffffffffffffff)
    0x9c4: v9c4 = EQ v9c3, v9c1
    0x9c5: v9c5 = ISZERO v9c4
    0x9c6: v9c6(0xa4e) = CONST 
    0x9c9: JUMPI v9c6(0xa4e), v9c5

    Begin block 0x9ca
    prev=[0x9b2], succ=[0xa24, 0xa28]
    =================================
    0x9ca: v9ca(0x6) = CONST 
    0x9cc: v9cc = SLOAD v9ca(0x6)
    0x9cd: v9cd(0x1) = CONST 
    0x9cf: v9cf(0xa0) = CONST 
    0x9d1: v9d1(0x2) = CONST 
    0x9d3: v9d3(0x10000000000000000000000000000000000000000) = EXP v9d1(0x2), v9cf(0xa0)
    0x9d4: v9d4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9d3(0x10000000000000000000000000000000000000000), v9cd(0x1)
    0x9d5: v9d5 = AND v9d4(0xffffffffffffffffffffffffffffffffffffffff), v9cc
    0x9d6: v9d6(0x25fda176) = CONST 
    0x9db: v9db = CALLER 
    0x9dd: v9dd(0x0) = CONST 
    0x9df: v9df(0x40) = CONST 
    0x9e1: v9e1 = MLOAD v9df(0x40)
    0x9e2: v9e2(0x20) = CONST 
    0x9e4: v9e4 = ADD v9e2(0x20), v9e1
    0x9e5: MSTORE v9e4, v9dd(0x0)
    0x9e6: v9e6(0x40) = CONST 
    0x9e8: v9e8 = MLOAD v9e6(0x40)
    0x9e9: v9e9(0xe0) = CONST 
    0x9eb: v9eb(0x2) = CONST 
    0x9ed: v9ed(0x100000000000000000000000000000000000000000000000000000000) = EXP v9eb(0x2), v9e9(0xe0)
    0x9ee: v9ee(0xffffffff) = CONST 
    0x9f4: v9f4(0x25fda176) = AND v9d6(0x25fda176), v9ee(0xffffffff)
    0x9f5: v9f5(0x25fda17600000000000000000000000000000000000000000000000000000000) = MUL v9f4(0x25fda176), v9ed(0x100000000000000000000000000000000000000000000000000000000)
    0x9f7: MSTORE v9e8, v9f5(0x25fda17600000000000000000000000000000000000000000000000000000000)
    0x9f8: v9f8(0x1) = CONST 
    0x9fa: v9fa(0xa0) = CONST 
    0x9fc: v9fc(0x2) = CONST 
    0x9fe: v9fe(0x10000000000000000000000000000000000000000) = EXP v9fc(0x2), v9fa(0xa0)
    0x9ff: v9ff(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9fe(0x10000000000000000000000000000000000000000), v9f8(0x1)
    0xa02: va02 = AND v9db, v9ff(0xffffffffffffffffffffffffffffffffffffffff)
    0xa03: va03(0x4) = CONST 
    0xa06: va06 = ADD v9e8, va03(0x4)
    0xa07: MSTORE va06, va02
    0xa08: va08(0x24) = CONST 
    0xa0b: va0b = ADD v9e8, va08(0x24)
    0xa0c: MSTORE va0b, v335
    0xa0d: va0d(0x44) = CONST 
    0xa0f: va0f = ADD va0d(0x44), v9e8
    0xa10: va10(0x20) = CONST 
    0xa12: va12(0x40) = CONST 
    0xa14: va14 = MLOAD va12(0x40)
    0xa17: va17 = SUB va0f, va14
    0xa19: va19(0x0) = CONST 
    0xa1d: va1d = EXTCODESIZE v9d5
    0xa1e: va1e = ISZERO va1d
    0xa1f: va1f = ISZERO va1e
    0xa20: va20(0xa28) = CONST 
    0xa23: JUMPI va20(0xa28), va1f

    Begin block 0xa24
    prev=[0x9ca], succ=[]
    =================================
    0xa24: va24(0x0) = CONST 
    0xa27: REVERT va24(0x0), va24(0x0)

    Begin block 0xa28
    prev=[0x9ca], succ=[0xa35, 0xa39]
    =================================
    0xa29: va29(0x2c6) = CONST 
    0xa2c: va2c = GAS 
    0xa2d: va2d = SUB va2c, va29(0x2c6)
    0xa2e: va2e = CALL va2d, v9d5, va19(0x0), va14, va17, va14, va10(0x20)
    0xa2f: va2f = ISZERO va2e
    0xa30: va30 = ISZERO va2f
    0xa31: va31(0xa39) = CONST 
    0xa34: JUMPI va31(0xa39), va30

    Begin block 0xa35
    prev=[0xa28], succ=[]
    =================================
    0xa35: va35(0x0) = CONST 
    0xa38: REVERT va35(0x0), va35(0x0)

    Begin block 0xa39
    prev=[0xa28], succ=[0xa4a, 0xa4e]
    =================================
    0xa3d: va3d(0x40) = CONST 
    0xa3f: va3f = MLOAD va3d(0x40)
    0xa41: va41 = MLOAD va3f
    0xa44: va44 = ISZERO va41
    0xa45: va45 = ISZERO va44
    0xa46: va46(0xa4e) = CONST 
    0xa49: JUMPI va46(0xa4e), va45

    Begin block 0xa4a
    prev=[0xa39], succ=[]
    =================================
    0xa4a: va4a(0x0) = CONST 
    0xa4d: REVERT va4a(0x0), va4a(0x0)

    Begin block 0xa4e
    prev=[0x9b2, 0xa39], succ=[0x123c0]
    =================================
    0xa50: va50(0x1) = CONST 
    0xa52: va52(0x0) = CONST 
    0xa55: va55 = SLOAD va52(0x0)
    0xa56: va56(0xff) = CONST 
    0xa58: va58(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va56(0xff)
    0xa59: va59 = AND va58(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va55
    0xa5b: SSTORE va52(0x0), va59
    0xa61: JUMP v31e(0x123c0)

    Begin block 0x123c0
    prev=[0xa4e], succ=[]
    =================================
    0x123c1: v123c1(0x40) = CONST 
    0x123c3: v123c3 = MLOAD v123c1(0x40)
    0x123c5: v123c5 = ISZERO va50(0x1)
    0x123c6: v123c6 = ISZERO v123c5
    0x123c8: MSTORE v123c3, v123c6
    0x123c9: v123c9(0x20) = CONST 
    0x123cb: v123cb = ADD v123c9(0x20), v123c3
    0x123cc: v123cc(0x40) = CONST 
    0x123ce: v123ce = MLOAD v123cc(0x40)
    0x123d1: v123d1 = SUB v123cb, v123ce
    0x123d3: RETURN v123ce, v123d1

}

function decimals()() public {
    Begin block 0x33a
    prev=[], succ=[0x341, 0x345]
    =================================
    0x33b: v33b = CALLVALUE 
    0x33c: v33c = ISZERO v33b
    0x33d: v33d(0x345) = CONST 
    0x340: JUMPI v33d(0x345), v33c

    Begin block 0x341
    prev=[0x33a], succ=[]
    =================================
    0x341: v341(0x0) = CONST 
    0x344: REVERT v341(0x0), v341(0x0)

    Begin block 0x345
    prev=[0x33a], succ=[0xa62]
    =================================
    0x346: v346(0x34d) = CONST 
    0x349: v349(0xa62) = CONST 
    0x34c: JUMP v349(0xa62)

    Begin block 0xa62
    prev=[0x345], succ=[0x34d]
    =================================
    0xa63: va63(0x12) = CONST 
    0xa66: JUMP v346(0x34d)

    Begin block 0x34d
    prev=[0xa62], succ=[]
    =================================
    0x34e: v34e(0x40) = CONST 
    0x350: v350 = MLOAD v34e(0x40)
    0x351: v351(0xff) = CONST 
    0x355: v355 = AND va63(0x12), v351(0xff)
    0x357: MSTORE v350, v355
    0x358: v358(0x20) = CONST 
    0x35a: v35a = ADD v358(0x20), v350
    0x35b: v35b(0x40) = CONST 
    0x35d: v35d = MLOAD v35b(0x40)
    0x360: v360 = SUB v35a, v35d
    0x362: RETURN v35d, v360

}

function abort()() public {
    Begin block 0x363
    prev=[], succ=[0x36a, 0x36e]
    =================================
    0x364: v364 = CALLVALUE 
    0x365: v365 = ISZERO v364
    0x366: v366(0x36e) = CONST 
    0x369: JUMPI v366(0x36e), v365

    Begin block 0x36a
    prev=[0x363], succ=[]
    =================================
    0x36a: v36a(0x0) = CONST 
    0x36d: REVERT v36a(0x0), v36a(0x0)

    Begin block 0x36e
    prev=[0x363], succ=[0xa67]
    =================================
    0x36f: v36f(0x123f3) = CONST 
    0x372: v372(0xa67) = CONST 
    0x375: JUMP v372(0xa67)

    Begin block 0xa67
    prev=[0x36e], succ=[0xa74, 0xa78]
    =================================
    0xa68: va68(0x0) = CONST 
    0xa6b: va6b = SLOAD va68(0x0)
    0xa6c: va6c(0xff) = CONST 
    0xa6e: va6e = AND va6c(0xff), va6b
    0xa6f: va6f = ISZERO va6e
    0xa70: va70(0xa78) = CONST 
    0xa73: JUMPI va70(0xa78), va6f

    Begin block 0xa74
    prev=[0xa67], succ=[]
    =================================
    0xa74: va74(0x0) = CONST 
    0xa77: REVERT va74(0x0), va74(0x0)

    Begin block 0xa78
    prev=[0xa67], succ=[0xa8f, 0xa93]
    =================================
    0xa79: va79(0xc) = CONST 
    0xa7b: va7b = SLOAD va79(0xc)
    0xa7c: va7c = CALLER 
    0xa7d: va7d(0x1) = CONST 
    0xa7f: va7f(0xa0) = CONST 
    0xa81: va81(0x2) = CONST 
    0xa83: va83(0x10000000000000000000000000000000000000000) = EXP va81(0x2), va7f(0xa0)
    0xa84: va84(0xffffffffffffffffffffffffffffffffffffffff) = SUB va83(0x10000000000000000000000000000000000000000), va7d(0x1)
    0xa87: va87 = AND va84(0xffffffffffffffffffffffffffffffffffffffff), va7c
    0xa89: va89 = AND va7b, va84(0xffffffffffffffffffffffffffffffffffffffff)
    0xa8a: va8a = EQ va89, va87
    0xa8b: va8b(0xa93) = CONST 
    0xa8e: JUMPI va8b(0xa93), va8a

    Begin block 0xa8f
    prev=[0xa78], succ=[]
    =================================
    0xa8f: va8f(0x0) = CONST 
    0xa92: REVERT va8f(0x0), va8f(0x0)

    Begin block 0xa93
    prev=[0xa78], succ=[0xaa4, 0xaa8]
    =================================
    0xa94: va94(0x5) = CONST 
    0xa96: va96 = SLOAD va94(0x5)
    0xa97: va97(0x100) = CONST 
    0xa9b: va9b = DIV va96, va97(0x100)
    0xa9c: va9c(0xff) = CONST 
    0xa9e: va9e = AND va9c(0xff), va9b
    0xa9f: va9f = ISZERO va9e
    0xaa0: vaa0(0xaa8) = CONST 
    0xaa3: JUMPI vaa0(0xaa8), va9f

    Begin block 0xaa4
    prev=[0xa93], succ=[]
    =================================
    0xaa4: vaa4(0x0) = CONST 
    0xaa7: REVERT vaa4(0x0), vaa4(0x0)

    Begin block 0xaa8
    prev=[0xa93], succ=[0x123f3]
    =================================
    0xaaa: vaaa(0x5) = CONST 
    0xaad: vaad = SLOAD vaaa(0x5)
    0xaae: vaae(0xff) = CONST 
    0xab0: vab0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vaae(0xff)
    0xab1: vab1 = AND vab0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vaad
    0xab3: SSTORE vaaa(0x5), vab1
    0xab4: vab4(0x1) = CONST 
    0xab7: JUMP v36f(0x123f3)

    Begin block 0x123f3
    prev=[0xaa8], succ=[]
    =================================
    0x123f4: v123f4(0x40) = CONST 
    0x123f6: v123f6 = MLOAD v123f4(0x40)
    0x123f8: v123f8 = ISZERO vab4(0x1)
    0x123f9: v123f9 = ISZERO v123f8
    0x123fb: MSTORE v123f6, v123f9
    0x123fc: v123fc(0x20) = CONST 
    0x123fe: v123fe = ADD v123fc(0x20), v123f6
    0x123ff: v123ff(0x40) = CONST 
    0x12401: v12401 = MLOAD v123ff(0x40)
    0x12404: v12404 = SUB v123fe, v12401
    0x12406: RETURN v12401, v12404

}

function START_DATE()() public {
    Begin block 0x376
    prev=[], succ=[0x37d, 0x381]
    =================================
    0x377: v377 = CALLVALUE 
    0x378: v378 = ISZERO v377
    0x379: v379(0x381) = CONST 
    0x37c: JUMPI v379(0x381), v378

    Begin block 0x37d
    prev=[0x376], succ=[]
    =================================
    0x37d: v37d(0x0) = CONST 
    0x380: REVERT v37d(0x0), v37d(0x0)

    Begin block 0x381
    prev=[0x376], succ=[0xab8]
    =================================
    0x382: v382(0x12426) = CONST 
    0x385: v385(0xab8) = CONST 
    0x388: JUMP v385(0xab8)

    Begin block 0xab8
    prev=[0x381], succ=[0x12426]
    =================================
    0xab9: vab9(0x5aa53491) = CONST 
    0xabf: JUMP v382(0x12426)

    Begin block 0x12426
    prev=[0xab8], succ=[]
    =================================
    0x12427: v12427(0x40) = CONST 
    0x12429: v12429 = MLOAD v12427(0x40)
    0x1242c: MSTORE v12429, vab9(0x5aa53491)
    0x1242d: v1242d(0x20) = CONST 
    0x1242f: v1242f = ADD v1242d(0x20), v12429
    0x12430: v12430(0x40) = CONST 
    0x12432: v12432 = MLOAD v12430(0x40)
    0x12435: v12435 = SUB v1242f, v12432
    0x12437: RETURN v12432, v12435

}

function finaliseICO()() public {
    Begin block 0x389
    prev=[], succ=[0x390, 0x394]
    =================================
    0x38a: v38a = CALLVALUE 
    0x38b: v38b = ISZERO v38a
    0x38c: v38c(0x394) = CONST 
    0x38f: JUMPI v38c(0x394), v38b

    Begin block 0x390
    prev=[0x389], succ=[]
    =================================
    0x390: v390(0x0) = CONST 
    0x393: REVERT v390(0x0), v390(0x0)

    Begin block 0x394
    prev=[0x389], succ=[0xac0]
    =================================
    0x395: v395(0x12457) = CONST 
    0x398: v398(0xac0) = CONST 
    0x39b: JUMP v398(0xac0)

    Begin block 0xac0
    prev=[0x394], succ=[0xada, 0xade]
    =================================
    0xac1: vac1(0xc) = CONST 
    0xac3: vac3 = SLOAD vac1(0xc)
    0xac4: vac4(0x0) = CONST 
    0xac7: vac7 = CALLER 
    0xac8: vac8(0x1) = CONST 
    0xaca: vaca(0xa0) = CONST 
    0xacc: vacc(0x2) = CONST 
    0xace: vace(0x10000000000000000000000000000000000000000) = EXP vacc(0x2), vaca(0xa0)
    0xacf: vacf(0xffffffffffffffffffffffffffffffffffffffff) = SUB vace(0x10000000000000000000000000000000000000000), vac8(0x1)
    0xad2: vad2 = AND vacf(0xffffffffffffffffffffffffffffffffffffffff), vac7
    0xad4: vad4 = AND vac3, vacf(0xffffffffffffffffffffffffffffffffffffffff)
    0xad5: vad5 = EQ vad4, vad2
    0xad6: vad6(0xade) = CONST 
    0xad9: JUMPI vad6(0xade), vad5

    Begin block 0xada
    prev=[0xac0], succ=[]
    =================================
    0xada: vada(0x0) = CONST 
    0xadd: REVERT vada(0x0), vada(0x0)

    Begin block 0xade
    prev=[0xac0], succ=[0xaea, 0xaee]
    =================================
    0xadf: vadf(0x0) = CONST 
    0xae1: vae1 = SLOAD vadf(0x0)
    0xae2: vae2(0xff) = CONST 
    0xae4: vae4 = AND vae2(0xff), vae1
    0xae5: vae5 = ISZERO vae4
    0xae6: vae6(0xaee) = CONST 
    0xae9: JUMPI vae6(0xaee), vae5

    Begin block 0xaea
    prev=[0xade], succ=[]
    =================================
    0xaea: vaea(0x0) = CONST 
    0xaed: REVERT vaea(0x0), vaea(0x0)

    Begin block 0xaee
    prev=[0xade], succ=[0xb03]
    =================================
    0xaef: vaef(0x0) = CONST 
    0xaf2: vaf2 = SLOAD vaef(0x0)
    0xaf3: vaf3(0xff) = CONST 
    0xaf5: vaf5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vaf3(0xff)
    0xaf6: vaf6 = AND vaf5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vaf2
    0xaf7: vaf7(0x1) = CONST 
    0xaf9: vaf9 = OR vaf7(0x1), vaf6
    0xafb: SSTORE vaef(0x0), vaf9
    0xafc: vafc(0xb03) = CONST 
    0xaff: vaff(0xcc7) = CONST 
    0xb02: vb02_0 = CALLPRIVATE vaff(0xcc7), vafc(0xb03)

    Begin block 0xb03
    prev=[0xaee], succ=[0xb0a, 0xb0e]
    =================================
    0xb04: vb04 = ISZERO vb02_0
    0xb05: vb05 = ISZERO vb04
    0xb06: vb06(0xb0e) = CONST 
    0xb09: JUMPI vb06(0xb0e), vb05

    Begin block 0xb0a
    prev=[0xb03], succ=[]
    =================================
    0xb0a: vb0a(0x0) = CONST 
    0xb0d: REVERT vb0a(0x0), vb0a(0x0)

    Begin block 0xb0e
    prev=[0xb03], succ=[0xb8f, 0xb93]
    =================================
    0xb0f: vb0f(0x5) = CONST 
    0xb12: vb12 = SLOAD vb0f(0x5)
    0xb13: vb13(0xff00) = CONST 
    0xb16: vb16(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT vb13(0xff00)
    0xb17: vb17 = AND vb16(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), vb12
    0xb18: vb18(0x100) = CONST 
    0xb1b: vb1b = OR vb18(0x100), vb17
    0xb1d: SSTORE vb0f(0x5), vb1b
    0xb1e: vb1e(0xd) = CONST 
    0xb20: vb20 = SLOAD vb1e(0xd)
    0xb21: vb21(0x1) = CONST 
    0xb23: vb23(0xa0) = CONST 
    0xb25: vb25(0x2) = CONST 
    0xb27: vb27(0x10000000000000000000000000000000000000000) = EXP vb25(0x2), vb23(0xa0)
    0xb28: vb28(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb27(0x10000000000000000000000000000000000000000), vb21(0x1)
    0xb29: vb29 = ADDRESS 
    0xb2b: vb2b = AND vb28(0xffffffffffffffffffffffffffffffffffffffff), vb29
    0xb2c: vb2c = BALANCE vb2b
    0xb2e: vb2e = AND vb20, vb28(0xffffffffffffffffffffffffffffffffffffffff)
    0xb2f: vb2f(0x8c9a4f13b67cb64d7c6aa1ae0c9bf07694af521a28b93e7060020810ab4bc59f) = CONST 
    0xb50: vb50(0x40) = CONST 
    0xb52: vb52 = MLOAD vb50(0x40)
    0xb53: vb53(0x40) = CONST 
    0xb55: vb55 = MLOAD vb53(0x40)
    0xb58: vb58 = SUB vb52, vb55
    0xb5a: LOG3 vb55, vb58, vb2f(0x8c9a4f13b67cb64d7c6aa1ae0c9bf07694af521a28b93e7060020810ab4bc59f), vb2e, vb2c
    0xb5b: vb5b(0xd) = CONST 
    0xb5d: vb5d = SLOAD vb5b(0xd)
    0xb5e: vb5e(0x1) = CONST 
    0xb60: vb60(0xa0) = CONST 
    0xb62: vb62(0x2) = CONST 
    0xb64: vb64(0x10000000000000000000000000000000000000000) = EXP vb62(0x2), vb60(0xa0)
    0xb65: vb65(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb64(0x10000000000000000000000000000000000000000), vb5e(0x1)
    0xb68: vb68 = AND vb65(0xffffffffffffffffffffffffffffffffffffffff), vb5d
    0xb6a: vb6a = ADDRESS 
    0xb6b: vb6b = AND vb6a, vb65(0xffffffffffffffffffffffffffffffffffffffff)
    0xb6c: vb6c = BALANCE vb6b
    0xb6e: vb6e = ISZERO vb6c
    0xb6f: vb6f(0x8fc) = CONST 
    0xb72: vb72 = MUL vb6f(0x8fc), vb6e
    0xb74: vb74(0x40) = CONST 
    0xb76: vb76 = MLOAD vb74(0x40)
    0xb77: vb77(0x0) = CONST 
    0xb79: vb79(0x40) = CONST 
    0xb7b: vb7b = MLOAD vb79(0x40)
    0xb7e: vb7e = SUB vb76, vb7b
    0xb83: vb83 = CALL vb72, vb68, vb6c, vb7b, vb7e, vb7b, vb77(0x0)
    0xb89: vb89 = ISZERO vb83
    0xb8a: vb8a = ISZERO vb89
    0xb8b: vb8b(0xb93) = CONST 
    0xb8e: JUMPI vb8b(0xb93), vb8a

    Begin block 0xb8f
    prev=[0xb0e], succ=[]
    =================================
    0xb8f: vb8f(0x0) = CONST 
    0xb92: REVERT vb8f(0x0), vb8f(0x0)

    Begin block 0xb93
    prev=[0xb0e], succ=[0x12457]
    =================================
    0xb95: vb95(0x1) = CONST 
    0xb97: vb97(0x0) = CONST 
    0xb9a: vb9a = SLOAD vb97(0x0)
    0xb9b: vb9b(0xff) = CONST 
    0xb9d: vb9d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vb9b(0xff)
    0xb9e: vb9e = AND vb9d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vb9a
    0xba0: SSTORE vb97(0x0), vb9e
    0xba2: JUMP v395(0x12457)

    Begin block 0x12457
    prev=[0xb93], succ=[]
    =================================
    0x12458: v12458(0x40) = CONST 
    0x1245a: v1245a = MLOAD v12458(0x40)
    0x1245c: v1245c = ISZERO vb95(0x1)
    0x1245d: v1245d = ISZERO v1245c
    0x1245f: MSTORE v1245a, v1245d
    0x12460: v12460(0x20) = CONST 
    0x12462: v12462 = ADD v12460(0x20), v1245a
    0x12463: v12463(0x40) = CONST 
    0x12465: v12465 = MLOAD v12463(0x40)
    0x12468: v12468 = SUB v12462, v12465
    0x1246a: RETURN v12465, v12468

}

function MAX_ETH_FUND()() public {
    Begin block 0x39c
    prev=[], succ=[0x3a3, 0x3a7]
    =================================
    0x39d: v39d = CALLVALUE 
    0x39e: v39e = ISZERO v39d
    0x39f: v39f(0x3a7) = CONST 
    0x3a2: JUMPI v39f(0x3a7), v39e

    Begin block 0x3a3
    prev=[0x39c], succ=[]
    =================================
    0x3a3: v3a3(0x0) = CONST 
    0x3a6: REVERT v3a3(0x0), v3a3(0x0)

    Begin block 0x3a7
    prev=[0x39c], succ=[0xba3]
    =================================
    0x3a8: v3a8(0x1248a) = CONST 
    0x3ab: v3ab(0xba3) = CONST 
    0x3ae: JUMP v3ab(0xba3)

    Begin block 0xba3
    prev=[0x3a7], succ=[0x15956]
    =================================
    0xba4: vba4(0x17c) = CONST 
    0xba7: vba7(0x1a784379d99db42000000) = CONST 
    0x5e54: v5e54(0x15956) = CONST 
    0x5e74: JUMP v5e54(0x15956)

    Begin block 0x15956
    prev=[0xba3], succ=[0x1248a]
    =================================
    0x15957: v15957 = DIV vba7(0x1a784379d99db42000000), vba4(0x17c)
    0x15959: JUMP v3a8(0x1248a)

    Begin block 0x1248a
    prev=[0x15956], succ=[]
    =================================
    0x1248b: v1248b(0x40) = CONST 
    0x1248d: v1248d = MLOAD v1248b(0x40)
    0x12490: MSTORE v1248d, v15957
    0x12491: v12491(0x20) = CONST 
    0x12493: v12493 = ADD v12491(0x20), v1248d
    0x12494: v12494(0x40) = CONST 
    0x12496: v12496 = MLOAD v12494(0x40)
    0x12499: v12499 = SUB v12493, v12496
    0x1249b: RETURN v12496, v12499

}

function addKycAddress(address,bool)() public {
    Begin block 0x3af
    prev=[], succ=[0x3b6, 0x3ba]
    =================================
    0x3b0: v3b0 = CALLVALUE 
    0x3b1: v3b1 = ISZERO v3b0
    0x3b2: v3b2(0x3ba) = CONST 
    0x3b5: JUMPI v3b2(0x3ba), v3b1

    Begin block 0x3b6
    prev=[0x3af], succ=[]
    =================================
    0x3b6: v3b6(0x0) = CONST 
    0x3b9: REVERT v3b6(0x0), v3b6(0x0)

    Begin block 0x3ba
    prev=[0x3af], succ=[0xbb7]
    =================================
    0x3bb: v3bb(0x124bb) = CONST 
    0x3be: v3be(0x1) = CONST 
    0x3c0: v3c0(0xa0) = CONST 
    0x3c2: v3c2(0x2) = CONST 
    0x3c4: v3c4(0x10000000000000000000000000000000000000000) = EXP v3c2(0x2), v3c0(0xa0)
    0x3c5: v3c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c4(0x10000000000000000000000000000000000000000), v3be(0x1)
    0x3c6: v3c6(0x4) = CONST 
    0x3c8: v3c8 = CALLDATALOAD v3c6(0x4)
    0x3c9: v3c9 = AND v3c8, v3c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x3ca: v3ca(0x24) = CONST 
    0x3cc: v3cc = CALLDATALOAD v3ca(0x24)
    0x3cd: v3cd = ISZERO v3cc
    0x3ce: v3ce = ISZERO v3cd
    0x3cf: v3cf(0xbb7) = CONST 
    0x3d2: JUMP v3cf(0xbb7)

    Begin block 0xbb7
    prev=[0x3ba], succ=[0xbc4, 0xbc8]
    =================================
    0xbb8: vbb8(0x0) = CONST 
    0xbbb: vbbb = SLOAD vbb8(0x0)
    0xbbc: vbbc(0xff) = CONST 
    0xbbe: vbbe = AND vbbc(0xff), vbbb
    0xbbf: vbbf = ISZERO vbbe
    0xbc0: vbc0(0xbc8) = CONST 
    0xbc3: JUMPI vbc0(0xbc8), vbbf

    Begin block 0xbc4
    prev=[0xbb7], succ=[]
    =================================
    0xbc4: vbc4(0x0) = CONST 
    0xbc7: REVERT vbc4(0x0), vbc4(0x0)

    Begin block 0xbc8
    prev=[0xbb7], succ=[0xbdf, 0xbe3]
    =================================
    0xbc9: vbc9(0xc) = CONST 
    0xbcb: vbcb = SLOAD vbc9(0xc)
    0xbcc: vbcc = CALLER 
    0xbcd: vbcd(0x1) = CONST 
    0xbcf: vbcf(0xa0) = CONST 
    0xbd1: vbd1(0x2) = CONST 
    0xbd3: vbd3(0x10000000000000000000000000000000000000000) = EXP vbd1(0x2), vbcf(0xa0)
    0xbd4: vbd4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbd3(0x10000000000000000000000000000000000000000), vbcd(0x1)
    0xbd7: vbd7 = AND vbd4(0xffffffffffffffffffffffffffffffffffffffff), vbcc
    0xbd9: vbd9 = AND vbcb, vbd4(0xffffffffffffffffffffffffffffffffffffffff)
    0xbda: vbda = EQ vbd9, vbd7
    0xbdb: vbdb(0xbe3) = CONST 
    0xbde: JUMPI vbdb(0xbe3), vbda

    Begin block 0xbdf
    prev=[0xbc8], succ=[]
    =================================
    0xbdf: vbdf(0x0) = CONST 
    0xbe2: REVERT vbdf(0x0), vbdf(0x0)

    Begin block 0xbe3
    prev=[0xbc8], succ=[0xbeb]
    =================================
    0xbe4: vbe4(0xbeb) = CONST 
    0xbe7: vbe7(0xced) = CONST 
    0xbea: vbea_0 = CALLPRIVATE vbe7(0xced), vbe4(0xbeb)

    Begin block 0xbeb
    prev=[0xbe3], succ=[0xbf1, 0xbf5]
    =================================
    0xbec: vbec = ISZERO vbea_0
    0xbed: vbed(0xbf5) = CONST 
    0xbf0: JUMPI vbed(0xbf5), vbec

    Begin block 0xbf1
    prev=[0xbeb], succ=[]
    =================================
    0xbf1: vbf1(0x0) = CONST 
    0xbf4: REVERT vbf1(0x0), vbf1(0x0)

    Begin block 0xbf5
    prev=[0xbeb], succ=[0x124bb]
    =================================
    0xbf6: vbf6(0x1) = CONST 
    0xbf8: vbf8(0xa0) = CONST 
    0xbfa: vbfa(0x2) = CONST 
    0xbfc: vbfc(0x10000000000000000000000000000000000000000) = EXP vbfa(0x2), vbf8(0xa0)
    0xbfd: vbfd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbfc(0x10000000000000000000000000000000000000000), vbf6(0x1)
    0xbff: vbff = AND v3c9, vbfd(0xffffffffffffffffffffffffffffffffffffffff)
    0xc00: vc00(0x0) = CONST 
    0xc04: MSTORE vc00(0x0), vbff
    0xc05: vc05(0x8) = CONST 
    0xc07: vc07(0x20) = CONST 
    0xc09: MSTORE vc07(0x20), vc05(0x8)
    0xc0a: vc0a(0x40) = CONST 
    0xc0f: vc0f = SHA3 vc00(0x0), vc0a(0x40)
    0xc11: vc11 = SLOAD vc0f
    0xc12: vc12(0xff) = CONST 
    0xc14: vc14(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vc12(0xff)
    0xc15: vc15 = AND vc14(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vc11
    0xc17: vc17 = ISZERO v3ce
    0xc18: vc18 = ISZERO vc17
    0xc1b: vc1b = OR vc18, vc15
    0xc1e: SSTORE vc0f, vc1b
    0xc21: vc21(0xccc39d7dc7461a69d6b86c0867c4cc1879b70e7239ed223f1ae0eec7036bfdad) = CONST 
    0xc43: vc43 = MLOAD vc0a(0x40)
    0xc44: vc44(0x40) = CONST 
    0xc46: vc46 = MLOAD vc44(0x40)
    0xc49: vc49 = SUB vc43, vc46
    0xc4b: LOG3 vc46, vc49, vc21(0xccc39d7dc7461a69d6b86c0867c4cc1879b70e7239ed223f1ae0eec7036bfdad), vbff, vc18
    0xc4d: vc4d(0x1) = CONST 
    0xc53: JUMP v3bb(0x124bb)

    Begin block 0x124bb
    prev=[0xbf5], succ=[]
    =================================
    0x124bc: v124bc(0x40) = CONST 
    0x124be: v124be = MLOAD v124bc(0x40)
    0x124c0: v124c0 = ISZERO vc4d(0x1)
    0x124c1: v124c1 = ISZERO v124c0
    0x124c3: MSTORE v124be, v124c1
    0x124c4: v124c4(0x20) = CONST 
    0x124c6: v124c6 = ADD v124c4(0x20), v124be
    0x124c7: v124c7(0x40) = CONST 
    0x124c9: v124c9 = MLOAD v124c7(0x40)
    0x124cc: v124cc = SUB v124c6, v124c9
    0x124ce: RETURN v124c9, v124cc

}

function proxyPurchase(address)() public {
    Begin block 0x3d3
    prev=[], succ=[0x124ee]
    =================================
    0x3d4: v3d4(0x124ee) = CONST 
    0x3d7: v3d7(0x1) = CONST 
    0x3d9: v3d9(0xa0) = CONST 
    0x3db: v3db(0x2) = CONST 
    0x3dd: v3dd(0x10000000000000000000000000000000000000000) = EXP v3db(0x2), v3d9(0xa0)
    0x3de: v3de(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3dd(0x10000000000000000000000000000000000000000), v3d7(0x1)
    0x3df: v3df(0x4) = CONST 
    0x3e1: v3e1 = CALLDATALOAD v3df(0x4)
    0x3e2: v3e2 = AND v3e1, v3de(0xffffffffffffffffffffffffffffffffffffffff)
    0x3e3: v3e3(0x732) = CONST 
    0x3e6: v3e6_0 = CALLPRIVATE v3e3(0x732), v3e2, v3d4(0x124ee)

    Begin block 0x124ee
    prev=[0x3d3], succ=[]
    =================================
    0x124ef: v124ef(0x40) = CONST 
    0x124f1: v124f1 = MLOAD v124ef(0x40)
    0x124f3: v124f3 = ISZERO v3e6_0
    0x124f4: v124f4 = ISZERO v124f3
    0x124f6: MSTORE v124f1, v124f4
    0x124f7: v124f7(0x20) = CONST 
    0x124f9: v124f9 = ADD v124f7(0x20), v124f1
    0x124fa: v124fa(0x40) = CONST 
    0x124fc: v124fc = MLOAD v124fa(0x40)
    0x124ff: v124ff = SUB v124f9, v124fc
    0x12501: RETURN v124fc, v124ff

}

function END_DATE()() public {
    Begin block 0x3e7
    prev=[], succ=[0x3ee, 0x3f2]
    =================================
    0x3e8: v3e8 = CALLVALUE 
    0x3e9: v3e9 = ISZERO v3e8
    0x3ea: v3ea(0x3f2) = CONST 
    0x3ed: JUMPI v3ea(0x3f2), v3e9

    Begin block 0x3ee
    prev=[0x3e7], succ=[]
    =================================
    0x3ee: v3ee(0x0) = CONST 
    0x3f1: REVERT v3ee(0x0), v3ee(0x0)

    Begin block 0x3f2
    prev=[0x3e7], succ=[0xc54]
    =================================
    0x3f3: v3f3(0x12521) = CONST 
    0x3f6: v3f6(0xc54) = CONST 
    0x3f9: JUMP v3f6(0xc54)

    Begin block 0xc54
    prev=[0x3f2], succ=[0x12521]
    =================================
    0xc55: vc55(0xe) = CONST 
    0xc57: vc57 = SLOAD vc55(0xe)
    0xc59: JUMP v3f3(0x12521)

    Begin block 0x12521
    prev=[0xc54], succ=[]
    =================================
    0x12522: v12522(0x40) = CONST 
    0x12524: v12524 = MLOAD v12522(0x40)
    0x12527: MSTORE v12524, vc57
    0x12528: v12528(0x20) = CONST 
    0x1252a: v1252a = ADD v12528(0x20), v12524
    0x1252b: v1252b(0x40) = CONST 
    0x1252d: v1252d = MLOAD v1252b(0x40)
    0x12530: v12530 = SUB v1252a, v1252d
    0x12532: RETURN v1252d, v12530

}

function changedeposito(address)() public {
    Begin block 0x3fa
    prev=[], succ=[0x401, 0x405]
    =================================
    0x3fb: v3fb = CALLVALUE 
    0x3fc: v3fc = ISZERO v3fb
    0x3fd: v3fd(0x405) = CONST 
    0x400: JUMPI v3fd(0x405), v3fc

    Begin block 0x401
    prev=[0x3fa], succ=[]
    =================================
    0x401: v401(0x0) = CONST 
    0x404: REVERT v401(0x0), v401(0x0)

    Begin block 0x405
    prev=[0x3fa], succ=[0xc5a]
    =================================
    0x406: v406(0x12552) = CONST 
    0x409: v409(0x1) = CONST 
    0x40b: v40b(0xa0) = CONST 
    0x40d: v40d(0x2) = CONST 
    0x40f: v40f(0x10000000000000000000000000000000000000000) = EXP v40d(0x2), v40b(0xa0)
    0x410: v410(0xffffffffffffffffffffffffffffffffffffffff) = SUB v40f(0x10000000000000000000000000000000000000000), v409(0x1)
    0x411: v411(0x4) = CONST 
    0x413: v413 = CALLDATALOAD v411(0x4)
    0x414: v414 = AND v413, v410(0xffffffffffffffffffffffffffffffffffffffff)
    0x415: v415(0xc5a) = CONST 
    0x418: JUMP v415(0xc5a)

    Begin block 0xc5a
    prev=[0x405], succ=[0xc67, 0xc6b]
    =================================
    0xc5b: vc5b(0x0) = CONST 
    0xc5e: vc5e = SLOAD vc5b(0x0)
    0xc5f: vc5f(0xff) = CONST 
    0xc61: vc61 = AND vc5f(0xff), vc5e
    0xc62: vc62 = ISZERO vc61
    0xc63: vc63(0xc6b) = CONST 
    0xc66: JUMPI vc63(0xc6b), vc62

    Begin block 0xc67
    prev=[0xc5a], succ=[]
    =================================
    0xc67: vc67(0x0) = CONST 
    0xc6a: REVERT vc67(0x0), vc67(0x0)

    Begin block 0xc6b
    prev=[0xc5a], succ=[0xc82, 0xc86]
    =================================
    0xc6c: vc6c(0xc) = CONST 
    0xc6e: vc6e = SLOAD vc6c(0xc)
    0xc6f: vc6f = CALLER 
    0xc70: vc70(0x1) = CONST 
    0xc72: vc72(0xa0) = CONST 
    0xc74: vc74(0x2) = CONST 
    0xc76: vc76(0x10000000000000000000000000000000000000000) = EXP vc74(0x2), vc72(0xa0)
    0xc77: vc77(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc76(0x10000000000000000000000000000000000000000), vc70(0x1)
    0xc7a: vc7a = AND vc77(0xffffffffffffffffffffffffffffffffffffffff), vc6f
    0xc7c: vc7c = AND vc6e, vc77(0xffffffffffffffffffffffffffffffffffffffff)
    0xc7d: vc7d = EQ vc7c, vc7a
    0xc7e: vc7e(0xc86) = CONST 
    0xc81: JUMPI vc7e(0xc86), vc7d

    Begin block 0xc82
    prev=[0xc6b], succ=[]
    =================================
    0xc82: vc82(0x0) = CONST 
    0xc85: REVERT vc82(0x0), vc82(0x0)

    Begin block 0xc86
    prev=[0xc6b], succ=[0x12552]
    =================================
    0xc88: vc88(0x6) = CONST 
    0xc8b: vc8b = SLOAD vc88(0x6)
    0xc8c: vc8c(0x1) = CONST 
    0xc8e: vc8e(0xa0) = CONST 
    0xc90: vc90(0x2) = CONST 
    0xc92: vc92(0x10000000000000000000000000000000000000000) = EXP vc90(0x2), vc8e(0xa0)
    0xc93: vc93(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc92(0x10000000000000000000000000000000000000000), vc8c(0x1)
    0xc95: vc95 = AND v414, vc93(0xffffffffffffffffffffffffffffffffffffffff)
    0xc96: vc96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcab: vcab(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc96(0xffffffffffffffffffffffffffffffffffffffff)
    0xcae: vcae = AND vc8b, vcab(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xcaf: vcaf = OR vcae, vc95
    0xcb1: SSTORE vc88(0x6), vcaf
    0xcb2: vcb2(0x1) = CONST 
    0xcb7: JUMP v406(0x12552)

    Begin block 0x12552
    prev=[0xc86], succ=[]
    =================================
    0x12553: v12553(0x40) = CONST 
    0x12555: v12555 = MLOAD v12553(0x40)
    0x12557: v12557 = ISZERO vcb2(0x1)
    0x12558: v12558 = ISZERO v12557
    0x1255a: MSTORE v12555, v12558
    0x1255b: v1255b(0x20) = CONST 
    0x1255d: v1255d = ADD v1255b(0x20), v12555
    0x1255e: v1255e(0x40) = CONST 
    0x12560: v12560 = MLOAD v1255e(0x40)
    0x12563: v12563 = SUB v1255d, v12560
    0x12565: RETURN v12560, v12563

}

function fundWallet()() public {
    Begin block 0x419
    prev=[], succ=[0x420, 0x424]
    =================================
    0x41a: v41a = CALLVALUE 
    0x41b: v41b = ISZERO v41a
    0x41c: v41c(0x424) = CONST 
    0x41f: JUMPI v41c(0x424), v41b

    Begin block 0x420
    prev=[0x419], succ=[]
    =================================
    0x420: v420(0x0) = CONST 
    0x423: REVERT v420(0x0), v420(0x0)

    Begin block 0x424
    prev=[0x419], succ=[0xcb8]
    =================================
    0x425: v425(0x12585) = CONST 
    0x428: v428(0xcb8) = CONST 
    0x42b: JUMP v428(0xcb8)

    Begin block 0xcb8
    prev=[0x424], succ=[0x12585]
    =================================
    0xcb9: vcb9(0xd) = CONST 
    0xcbb: vcbb = SLOAD vcb9(0xd)
    0xcbc: vcbc(0x1) = CONST 
    0xcbe: vcbe(0xa0) = CONST 
    0xcc0: vcc0(0x2) = CONST 
    0xcc2: vcc2(0x10000000000000000000000000000000000000000) = EXP vcc0(0x2), vcbe(0xa0)
    0xcc3: vcc3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcc2(0x10000000000000000000000000000000000000000), vcbc(0x1)
    0xcc4: vcc4 = AND vcc3(0xffffffffffffffffffffffffffffffffffffffff), vcbb
    0xcc6: JUMP v425(0x12585)

    Begin block 0x12585
    prev=[0xcb8], succ=[]
    =================================
    0x12586: v12586(0x40) = CONST 
    0x12588: v12588 = MLOAD v12586(0x40)
    0x12589: v12589(0x1) = CONST 
    0x1258b: v1258b(0xa0) = CONST 
    0x1258d: v1258d(0x2) = CONST 
    0x1258f: v1258f(0x10000000000000000000000000000000000000000) = EXP v1258d(0x2), v1258b(0xa0)
    0x12590: v12590(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1258f(0x10000000000000000000000000000000000000000), v12589(0x1)
    0x12593: v12593 = AND vcc4, v12590(0xffffffffffffffffffffffffffffffffffffffff)
    0x12595: MSTORE v12588, v12593
    0x12596: v12596(0x20) = CONST 
    0x12598: v12598 = ADD v12596(0x20), v12588
    0x12599: v12599(0x40) = CONST 
    0x1259b: v1259b = MLOAD v12599(0x40)
    0x1259e: v1259e = SUB v12598, v1259b
    0x125a0: RETURN v1259b, v1259e

}

function fundSucceeded()() public {
    Begin block 0x448
    prev=[], succ=[0x44f, 0x453]
    =================================
    0x449: v449 = CALLVALUE 
    0x44a: v44a = ISZERO v449
    0x44b: v44b(0x453) = CONST 
    0x44e: JUMPI v44b(0x453), v44a

    Begin block 0x44f
    prev=[0x448], succ=[]
    =================================
    0x44f: v44f(0x0) = CONST 
    0x452: REVERT v44f(0x0), v44f(0x0)

    Begin block 0x453
    prev=[0x448], succ=[0x125c0]
    =================================
    0x454: v454(0x125c0) = CONST 
    0x457: v457(0xcc7) = CONST 
    0x45a: v45a_0 = CALLPRIVATE v457(0xcc7), v454(0x125c0)

    Begin block 0x125c0
    prev=[0x453], succ=[]
    =================================
    0x125c1: v125c1(0x40) = CONST 
    0x125c3: v125c3 = MLOAD v125c1(0x40)
    0x125c5: v125c5 = ISZERO v45a_0
    0x125c6: v125c6 = ISZERO v125c5
    0x125c8: MSTORE v125c3, v125c6
    0x125c9: v125c9(0x20) = CONST 
    0x125cb: v125cb = ADD v125c9(0x20), v125c3
    0x125cc: v125cc(0x40) = CONST 
    0x125ce: v125ce = MLOAD v125cc(0x40)
    0x125d1: v125d1 = SUB v125cb, v125ce
    0x125d3: RETURN v125ce, v125d1

}

function fundFailed()() public {
    Begin block 0x45b
    prev=[], succ=[0x462, 0x466]
    =================================
    0x45c: v45c = CALLVALUE 
    0x45d: v45d = ISZERO v45c
    0x45e: v45e(0x466) = CONST 
    0x461: JUMPI v45e(0x466), v45d

    Begin block 0x462
    prev=[0x45b], succ=[]
    =================================
    0x462: v462(0x0) = CONST 
    0x465: REVERT v462(0x0), v462(0x0)

    Begin block 0x466
    prev=[0x45b], succ=[0x125f3]
    =================================
    0x467: v467(0x125f3) = CONST 
    0x46a: v46a(0xced) = CONST 
    0x46d: v46d_0 = CALLPRIVATE v46a(0xced), v467(0x125f3)

    Begin block 0x125f3
    prev=[0x466], succ=[]
    =================================
    0x125f4: v125f4(0x40) = CONST 
    0x125f6: v125f6 = MLOAD v125f4(0x40)
    0x125f8: v125f8 = ISZERO v46d_0
    0x125f9: v125f9 = ISZERO v125f8
    0x125fb: MSTORE v125f6, v125f9
    0x125fc: v125fc(0x20) = CONST 
    0x125fe: v125fe = ADD v125fc(0x20), v125f6
    0x125ff: v125ff(0x40) = CONST 
    0x12601: v12601 = MLOAD v125ff(0x40)
    0x12604: v12604 = SUB v125fe, v12601
    0x12606: RETURN v12601, v12604

}

function __abortFuse()() public {
    Begin block 0x46e
    prev=[], succ=[0x475, 0x479]
    =================================
    0x46f: v46f = CALLVALUE 
    0x470: v470 = ISZERO v46f
    0x471: v471(0x479) = CONST 
    0x474: JUMPI v471(0x479), v470

    Begin block 0x475
    prev=[0x46e], succ=[]
    =================================
    0x475: v475(0x0) = CONST 
    0x478: REVERT v475(0x0), v475(0x0)

    Begin block 0x479
    prev=[0x46e], succ=[0xd1a]
    =================================
    0x47a: v47a(0x12626) = CONST 
    0x47d: v47d(0xd1a) = CONST 
    0x480: JUMP v47d(0xd1a)

    Begin block 0xd1a
    prev=[0x479], succ=[0x12626]
    =================================
    0xd1b: vd1b(0x5) = CONST 
    0xd1d: vd1d = SLOAD vd1b(0x5)
    0xd1e: vd1e(0xff) = CONST 
    0xd20: vd20 = AND vd1e(0xff), vd1d
    0xd22: JUMP v47a(0x12626)

    Begin block 0x12626
    prev=[0xd1a], succ=[]
    =================================
    0x12627: v12627(0x40) = CONST 
    0x12629: v12629 = MLOAD v12627(0x40)
    0x1262b: v1262b = ISZERO vd20
    0x1262c: v1262c = ISZERO v1262b
    0x1262e: MSTORE v12629, v1262c
    0x1262f: v1262f(0x20) = CONST 
    0x12631: v12631 = ADD v1262f(0x20), v12629
    0x12632: v12632(0x40) = CONST 
    0x12634: v12634 = MLOAD v12632(0x40)
    0x12637: v12637 = SUB v12631, v12634
    0x12639: RETURN v12634, v12637

}

function balanceOf(address)() public {
    Begin block 0x481
    prev=[], succ=[0x488, 0x48c]
    =================================
    0x482: v482 = CALLVALUE 
    0x483: v483 = ISZERO v482
    0x484: v484(0x48c) = CONST 
    0x487: JUMPI v484(0x48c), v483

    Begin block 0x488
    prev=[0x481], succ=[]
    =================================
    0x488: v488(0x0) = CONST 
    0x48b: REVERT v488(0x0), v488(0x0)

    Begin block 0x48c
    prev=[0x481], succ=[0xd23]
    =================================
    0x48d: v48d(0x12659) = CONST 
    0x490: v490(0x1) = CONST 
    0x492: v492(0xa0) = CONST 
    0x494: v494(0x2) = CONST 
    0x496: v496(0x10000000000000000000000000000000000000000) = EXP v494(0x2), v492(0xa0)
    0x497: v497(0xffffffffffffffffffffffffffffffffffffffff) = SUB v496(0x10000000000000000000000000000000000000000), v490(0x1)
    0x498: v498(0x4) = CONST 
    0x49a: v49a = CALLDATALOAD v498(0x4)
    0x49b: v49b = AND v49a, v497(0xffffffffffffffffffffffffffffffffffffffff)
    0x49c: v49c(0xd23) = CONST 
    0x49f: JUMP v49c(0xd23)

    Begin block 0xd23
    prev=[0x48c], succ=[0x12659]
    =================================
    0xd24: vd24(0x1) = CONST 
    0xd26: vd26(0xa0) = CONST 
    0xd28: vd28(0x2) = CONST 
    0xd2a: vd2a(0x10000000000000000000000000000000000000000) = EXP vd28(0x2), vd26(0xa0)
    0xd2b: vd2b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd2a(0x10000000000000000000000000000000000000000), vd24(0x1)
    0xd2c: vd2c = AND vd2b(0xffffffffffffffffffffffffffffffffffffffff), v49b
    0xd2d: vd2d(0x0) = CONST 
    0xd31: MSTORE vd2d(0x0), vd2c
    0xd32: vd32(0x3) = CONST 
    0xd34: vd34(0x20) = CONST 
    0xd36: MSTORE vd34(0x20), vd32(0x3)
    0xd37: vd37(0x40) = CONST 
    0xd3a: vd3a = SHA3 vd2d(0x0), vd37(0x40)
    0xd3b: vd3b = SLOAD vd3a
    0xd3d: JUMP v48d(0x12659)

    Begin block 0x12659
    prev=[0xd23], succ=[]
    =================================
    0x1265a: v1265a(0x40) = CONST 
    0x1265c: v1265c = MLOAD v1265a(0x40)
    0x1265f: MSTORE v1265c, vd3b
    0x12660: v12660(0x20) = CONST 
    0x12662: v12662 = ADD v12660(0x20), v1265c
    0x12663: v12663(0x40) = CONST 
    0x12665: v12665 = MLOAD v12663(0x40)
    0x12668: v12668 = SUB v12662, v12665
    0x1266a: RETURN v12665, v12668

}

function MIN_ETH_FUND()() public {
    Begin block 0x4a0
    prev=[], succ=[0x4a7, 0x4ab]
    =================================
    0x4a1: v4a1 = CALLVALUE 
    0x4a2: v4a2 = ISZERO v4a1
    0x4a3: v4a3(0x4ab) = CONST 
    0x4a6: JUMPI v4a3(0x4ab), v4a2

    Begin block 0x4a7
    prev=[0x4a0], succ=[]
    =================================
    0x4a7: v4a7(0x0) = CONST 
    0x4aa: REVERT v4a7(0x0), v4a7(0x0)

    Begin block 0x4ab
    prev=[0x4a0], succ=[0xd3e]
    =================================
    0x4ac: v4ac(0x1268a) = CONST 
    0x4af: v4af(0xd3e) = CONST 
    0x4b2: JUMP v4af(0xd3e)

    Begin block 0xd3e
    prev=[0x4ab], succ=[0x156ef]
    =================================
    0xd3f: vd3f(0x17c) = CONST 
    0xd42: vd42(0xde0b6b3a7640000) = CONST 
    0xd4b: vd4b(0x156ef) = CONST 
    0xd4e: JUMP vd4b(0x156ef)

    Begin block 0x156ef
    prev=[0xd3e], succ=[0x1268a]
    =================================
    0x156f0: v156f0 = DIV vd42(0xde0b6b3a7640000), vd3f(0x17c)
    0x156f2: JUMP v4ac(0x1268a)

    Begin block 0x1268a
    prev=[0x156ef], succ=[]
    =================================
    0x1268b: v1268b(0x40) = CONST 
    0x1268d: v1268d = MLOAD v1268b(0x40)
    0x12690: MSTORE v1268d, v156f0
    0x12691: v12691(0x20) = CONST 
    0x12693: v12693 = ADD v12691(0x20), v1268d
    0x12694: v12694(0x40) = CONST 
    0x12696: v12696 = MLOAD v12694(0x40)
    0x12699: v12699 = SUB v12693, v12696
    0x1269b: RETURN v12696, v12699

}

function MAX_USD_FUND()() public {
    Begin block 0x4b3
    prev=[], succ=[0x4ba, 0x4be]
    =================================
    0x4b4: v4b4 = CALLVALUE 
    0x4b5: v4b5 = ISZERO v4b4
    0x4b6: v4b6(0x4be) = CONST 
    0x4b9: JUMPI v4b6(0x4be), v4b5

    Begin block 0x4ba
    prev=[0x4b3], succ=[]
    =================================
    0x4ba: v4ba(0x0) = CONST 
    0x4bd: REVERT v4ba(0x0), v4ba(0x0)

    Begin block 0x4be
    prev=[0x4b3], succ=[0xd4f]
    =================================
    0x4bf: v4bf(0x126bb) = CONST 
    0x4c2: v4c2(0xd4f) = CONST 
    0x4c5: JUMP v4c2(0xd4f)

    Begin block 0xd4f
    prev=[0x4be], succ=[0x126bb]
    =================================
    0xd50: vd50(0x1e8480) = CONST 
    0xd55: JUMP v4bf(0x126bb)

    Begin block 0x126bb
    prev=[0xd4f], succ=[]
    =================================
    0x126bc: v126bc(0x40) = CONST 
    0x126be: v126be = MLOAD v126bc(0x40)
    0x126c1: MSTORE v126be, vd50(0x1e8480)
    0x126c2: v126c2(0x20) = CONST 
    0x126c4: v126c4 = ADD v126c2(0x20), v126be
    0x126c5: v126c5(0x40) = CONST 
    0x126c7: v126c7 = MLOAD v126c5(0x40)
    0x126ca: v126ca = SUB v126c4, v126c7
    0x126cc: RETURN v126c7, v126ca

}

function acceptOwnership()() public {
    Begin block 0x4c6
    prev=[], succ=[0x4cd, 0x4d1]
    =================================
    0x4c7: v4c7 = CALLVALUE 
    0x4c8: v4c8 = ISZERO v4c7
    0x4c9: v4c9(0x4d1) = CONST 
    0x4cc: JUMPI v4c9(0x4d1), v4c8

    Begin block 0x4cd
    prev=[0x4c6], succ=[]
    =================================
    0x4cd: v4cd(0x0) = CONST 
    0x4d0: REVERT v4cd(0x0), v4cd(0x0)

    Begin block 0x4d1
    prev=[0x4c6], succ=[0xd56]
    =================================
    0x4d2: v4d2(0x126ec) = CONST 
    0x4d5: v4d5(0xd56) = CONST 
    0x4d8: JUMP v4d5(0xd56)

    Begin block 0xd56
    prev=[0x4d1], succ=[0xd63, 0xd67]
    =================================
    0xd57: vd57(0x0) = CONST 
    0xd5a: vd5a = SLOAD vd57(0x0)
    0xd5b: vd5b(0xff) = CONST 
    0xd5d: vd5d = AND vd5b(0xff), vd5a
    0xd5e: vd5e = ISZERO vd5d
    0xd5f: vd5f(0xd67) = CONST 
    0xd62: JUMPI vd5f(0xd67), vd5e

    Begin block 0xd63
    prev=[0xd56], succ=[]
    =================================
    0xd63: vd63(0x0) = CONST 
    0xd66: REVERT vd63(0x0), vd63(0x0)

    Begin block 0xd67
    prev=[0xd56], succ=[0xd84, 0xd88]
    =================================
    0xd68: vd68(0x5) = CONST 
    0xd6a: vd6a = SLOAD vd68(0x5)
    0xd6b: vd6b = CALLER 
    0xd6c: vd6c(0x1) = CONST 
    0xd6e: vd6e(0xa0) = CONST 
    0xd70: vd70(0x2) = CONST 
    0xd72: vd72(0x10000000000000000000000000000000000000000) = EXP vd70(0x2), vd6e(0xa0)
    0xd73: vd73(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd72(0x10000000000000000000000000000000000000000), vd6c(0x1)
    0xd76: vd76 = AND vd73(0xffffffffffffffffffffffffffffffffffffffff), vd6b
    0xd77: vd77(0x10000) = CONST 
    0xd7d: vd7d = DIV vd6a, vd77(0x10000)
    0xd7e: vd7e = AND vd7d, vd73(0xffffffffffffffffffffffffffffffffffffffff)
    0xd7f: vd7f = EQ vd7e, vd76
    0xd80: vd80(0xd88) = CONST 
    0xd83: JUMPI vd80(0xd88), vd7f

    Begin block 0xd84
    prev=[0xd67], succ=[]
    =================================
    0xd84: vd84(0x0) = CONST 
    0xd87: REVERT vd84(0x0), vd84(0x0)

    Begin block 0xd88
    prev=[0xd67], succ=[0x126ec]
    =================================
    0xd89: vd89(0x5) = CONST 
    0xd8b: vd8b = SLOAD vd89(0x5)
    0xd8c: vd8c(0xc) = CONST 
    0xd8e: vd8e = SLOAD vd8c(0xc)
    0xd8f: vd8f(0x1) = CONST 
    0xd91: vd91(0xa0) = CONST 
    0xd93: vd93(0x2) = CONST 
    0xd95: vd95(0x10000000000000000000000000000000000000000) = EXP vd93(0x2), vd91(0xa0)
    0xd96: vd96(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd95(0x10000000000000000000000000000000000000000), vd8f(0x1)
    0xd97: vd97(0x10000) = CONST 
    0xd9d: vd9d = DIV vd8b, vd97(0x10000)
    0xd9f: vd9f = AND vd96(0xffffffffffffffffffffffffffffffffffffffff), vd9d
    0xda1: vda1 = AND vd96(0xffffffffffffffffffffffffffffffffffffffff), vd8e
    0xda2: vda2(0x2748503f8f31d8071821d1d5144384ba6a465036cda17fa1629a8a2509ccee0e) = CONST 
    0xdc3: vdc3(0x40) = CONST 
    0xdc5: vdc5 = MLOAD vdc3(0x40)
    0xdc6: vdc6(0x40) = CONST 
    0xdc8: vdc8 = MLOAD vdc6(0x40)
    0xdcb: vdcb = SUB vdc5, vdc8
    0xdcd: LOG3 vdc8, vdcb, vda2(0x2748503f8f31d8071821d1d5144384ba6a465036cda17fa1629a8a2509ccee0e), vda1, vd9f
    0xdcf: vdcf(0x5) = CONST 
    0xdd1: vdd1 = SLOAD vdcf(0x5)
    0xdd2: vdd2(0xc) = CONST 
    0xdd5: vdd5 = SLOAD vdd2(0xc)
    0xdd6: vdd6(0x10000) = CONST 
    0xddc: vddc = DIV vdd1, vdd6(0x10000)
    0xddd: vddd(0x1) = CONST 
    0xddf: vddf(0xa0) = CONST 
    0xde1: vde1(0x2) = CONST 
    0xde3: vde3(0x10000000000000000000000000000000000000000) = EXP vde1(0x2), vddf(0xa0)
    0xde4: vde4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vde3(0x10000000000000000000000000000000000000000), vddd(0x1)
    0xde5: vde5 = AND vde4(0xffffffffffffffffffffffffffffffffffffffff), vddc
    0xde6: vde6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdfb: vdfb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vde6(0xffffffffffffffffffffffffffffffffffffffff)
    0xdfe: vdfe = AND vdd5, vdfb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xe02: ve02 = OR vdfe, vde5
    0xe04: SSTORE vdd2(0xc), ve02
    0xe05: ve05(0x1) = CONST 
    0xe08: JUMP v4d2(0x126ec)

    Begin block 0x126ec
    prev=[0xd88], succ=[]
    =================================
    0x126ed: v126ed(0x40) = CONST 
    0x126ef: v126ef = MLOAD v126ed(0x40)
    0x126f1: v126f1 = ISZERO ve05(0x1)
    0x126f2: v126f2 = ISZERO v126f1
    0x126f4: MSTORE v126ef, v126f2
    0x126f5: v126f5(0x20) = CONST 
    0x126f7: v126f7 = ADD v126f5(0x20), v126ef
    0x126f8: v126f8(0x40) = CONST 
    0x126fa: v126fa = MLOAD v126f8(0x40)
    0x126fd: v126fd = SUB v126f7, v126fa
    0x126ff: RETURN v126fa, v126fd

}

function deposito()() public {
    Begin block 0x4d9
    prev=[], succ=[0x4e0, 0x4e4]
    =================================
    0x4da: v4da = CALLVALUE 
    0x4db: v4db = ISZERO v4da
    0x4dc: v4dc(0x4e4) = CONST 
    0x4df: JUMPI v4dc(0x4e4), v4db

    Begin block 0x4e0
    prev=[0x4d9], succ=[]
    =================================
    0x4e0: v4e0(0x0) = CONST 
    0x4e3: REVERT v4e0(0x0), v4e0(0x0)

    Begin block 0x4e4
    prev=[0x4d9], succ=[0xe09]
    =================================
    0x4e5: v4e5(0x1271f) = CONST 
    0x4e8: v4e8(0xe09) = CONST 
    0x4eb: JUMP v4e8(0xe09)

    Begin block 0xe09
    prev=[0x4e4], succ=[0x1271f]
    =================================
    0xe0a: ve0a(0x6) = CONST 
    0xe0c: ve0c = SLOAD ve0a(0x6)
    0xe0d: ve0d(0x1) = CONST 
    0xe0f: ve0f(0xa0) = CONST 
    0xe11: ve11(0x2) = CONST 
    0xe13: ve13(0x10000000000000000000000000000000000000000) = EXP ve11(0x2), ve0f(0xa0)
    0xe14: ve14(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve13(0x10000000000000000000000000000000000000000), ve0d(0x1)
    0xe15: ve15 = AND ve14(0xffffffffffffffffffffffffffffffffffffffff), ve0c
    0xe17: JUMP v4e5(0x1271f)

    Begin block 0x1271f
    prev=[0xe09], succ=[]
    =================================
    0x12720: v12720(0x40) = CONST 
    0x12722: v12722 = MLOAD v12720(0x40)
    0x12723: v12723(0x1) = CONST 
    0x12725: v12725(0xa0) = CONST 
    0x12727: v12727(0x2) = CONST 
    0x12729: v12729(0x10000000000000000000000000000000000000000) = EXP v12727(0x2), v12725(0xa0)
    0x1272a: v1272a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12729(0x10000000000000000000000000000000000000000), v12723(0x1)
    0x1272d: v1272d = AND ve15, v1272a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1272f: MSTORE v12722, v1272d
    0x12730: v12730(0x20) = CONST 
    0x12732: v12732 = ADD v12730(0x20), v12722
    0x12733: v12733(0x40) = CONST 
    0x12735: v12735 = MLOAD v12733(0x40)
    0x12738: v12738 = SUB v12732, v12735
    0x1273a: RETURN v12735, v12738

}

function destroy()() public {
    Begin block 0x4ec
    prev=[], succ=[0x4f3, 0x4f7]
    =================================
    0x4ed: v4ed = CALLVALUE 
    0x4ee: v4ee = ISZERO v4ed
    0x4ef: v4ef(0x4f7) = CONST 
    0x4f2: JUMPI v4ef(0x4f7), v4ee

    Begin block 0x4f3
    prev=[0x4ec], succ=[]
    =================================
    0x4f3: v4f3(0x0) = CONST 
    0x4f6: REVERT v4f3(0x0), v4f3(0x0)

    Begin block 0x4f7
    prev=[0x4ec], succ=[0xe18]
    =================================
    0x4f8: v4f8(0x4ff) = CONST 
    0x4fb: v4fb(0xe18) = CONST 
    0x4fe: JUMP v4fb(0xe18)

    Begin block 0xe18
    prev=[0x4f7], succ=[0xe24, 0xe28]
    =================================
    0xe19: ve19(0x0) = CONST 
    0xe1b: ve1b = SLOAD ve19(0x0)
    0xe1c: ve1c(0xff) = CONST 
    0xe1e: ve1e = AND ve1c(0xff), ve1b
    0xe1f: ve1f = ISZERO ve1e
    0xe20: ve20(0xe28) = CONST 
    0xe23: JUMPI ve20(0xe28), ve1f

    Begin block 0xe24
    prev=[0xe18], succ=[]
    =================================
    0xe24: ve24(0x0) = CONST 
    0xe27: REVERT ve24(0x0), ve24(0x0)

    Begin block 0xe28
    prev=[0xe18], succ=[0xe3f, 0xe43]
    =================================
    0xe29: ve29(0xc) = CONST 
    0xe2b: ve2b = SLOAD ve29(0xc)
    0xe2c: ve2c = CALLER 
    0xe2d: ve2d(0x1) = CONST 
    0xe2f: ve2f(0xa0) = CONST 
    0xe31: ve31(0x2) = CONST 
    0xe33: ve33(0x10000000000000000000000000000000000000000) = EXP ve31(0x2), ve2f(0xa0)
    0xe34: ve34(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve33(0x10000000000000000000000000000000000000000), ve2d(0x1)
    0xe37: ve37 = AND ve34(0xffffffffffffffffffffffffffffffffffffffff), ve2c
    0xe39: ve39 = AND ve2b, ve34(0xffffffffffffffffffffffffffffffffffffffff)
    0xe3a: ve3a = EQ ve39, ve37
    0xe3b: ve3b(0xe43) = CONST 
    0xe3e: JUMPI ve3b(0xe43), ve3a

    Begin block 0xe3f
    prev=[0xe28], succ=[]
    =================================
    0xe3f: ve3f(0x0) = CONST 
    0xe42: REVERT ve3f(0x0), ve3f(0x0)

    Begin block 0xe43
    prev=[0xe28], succ=[0xe4f, 0xe53]
    =================================
    0xe44: ve44(0x5) = CONST 
    0xe46: ve46 = SLOAD ve44(0x5)
    0xe47: ve47(0xff) = CONST 
    0xe49: ve49 = AND ve47(0xff), ve46
    0xe4a: ve4a = ISZERO ve49
    0xe4b: ve4b(0xe53) = CONST 
    0xe4e: JUMPI ve4b(0xe53), ve4a

    Begin block 0xe4f
    prev=[0xe43], succ=[]
    =================================
    0xe4f: ve4f(0x0) = CONST 
    0xe52: REVERT ve4f(0x0), ve4f(0x0)

    Begin block 0xe53
    prev=[0xe43], succ=[0xe64, 0xe68]
    =================================
    0xe54: ve54(0x1) = CONST 
    0xe56: ve56(0xa0) = CONST 
    0xe58: ve58(0x2) = CONST 
    0xe5a: ve5a(0x10000000000000000000000000000000000000000) = EXP ve58(0x2), ve56(0xa0)
    0xe5b: ve5b(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve5a(0x10000000000000000000000000000000000000000), ve54(0x1)
    0xe5c: ve5c = ADDRESS 
    0xe5d: ve5d = AND ve5c, ve5b(0xffffffffffffffffffffffffffffffffffffffff)
    0xe5e: ve5e = BALANCE ve5d
    0xe5f: ve5f = ISZERO ve5e
    0xe60: ve60(0xe68) = CONST 
    0xe63: JUMPI ve60(0xe68), ve5f

    Begin block 0xe64
    prev=[0xe53], succ=[]
    =================================
    0xe64: ve64(0x0) = CONST 
    0xe67: REVERT ve64(0x0), ve64(0x0)

    Begin block 0xe68
    prev=[0xe53], succ=[]
    =================================
    0xe69: ve69(0xc) = CONST 
    0xe6b: ve6b = SLOAD ve69(0xc)
    0xe6c: ve6c(0x1) = CONST 
    0xe6e: ve6e(0xa0) = CONST 
    0xe70: ve70(0x2) = CONST 
    0xe72: ve72(0x10000000000000000000000000000000000000000) = EXP ve70(0x2), ve6e(0xa0)
    0xe73: ve73(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve72(0x10000000000000000000000000000000000000000), ve6c(0x1)
    0xe74: ve74 = AND ve73(0xffffffffffffffffffffffffffffffffffffffff), ve6b
    0xe75: SELFDESTRUCT ve74

}

function icoSuccessful()() public {
    Begin block 0x501
    prev=[], succ=[0x508, 0x50c]
    =================================
    0x502: v502 = CALLVALUE 
    0x503: v503 = ISZERO v502
    0x504: v504(0x50c) = CONST 
    0x507: JUMPI v504(0x50c), v503

    Begin block 0x508
    prev=[0x501], succ=[]
    =================================
    0x508: v508(0x0) = CONST 
    0x50b: REVERT v508(0x0), v508(0x0)

    Begin block 0x50c
    prev=[0x501], succ=[0xe76]
    =================================
    0x50d: v50d(0x1275a) = CONST 
    0x510: v510(0xe76) = CONST 
    0x513: JUMP v510(0xe76)

    Begin block 0xe76
    prev=[0x50c], succ=[0x1275a]
    =================================
    0xe77: ve77(0x5) = CONST 
    0xe79: ve79 = SLOAD ve77(0x5)
    0xe7a: ve7a(0x100) = CONST 
    0xe7e: ve7e = DIV ve79, ve7a(0x100)
    0xe7f: ve7f(0xff) = CONST 
    0xe81: ve81 = AND ve7f(0xff), ve7e
    0xe83: JUMP v50d(0x1275a)

    Begin block 0x1275a
    prev=[0xe76], succ=[]
    =================================
    0x1275b: v1275b(0x40) = CONST 
    0x1275d: v1275d = MLOAD v1275b(0x40)
    0x1275f: v1275f = ISZERO ve81
    0x12760: v12760 = ISZERO v1275f
    0x12762: MSTORE v1275d, v12760
    0x12763: v12763(0x20) = CONST 
    0x12765: v12765 = ADD v12763(0x20), v1275d
    0x12766: v12766(0x40) = CONST 
    0x12768: v12768 = MLOAD v12766(0x40)
    0x1276b: v1276b = SUB v12765, v12768
    0x1276d: RETURN v12768, v1276b

}

function kycAddresses(address)() public {
    Begin block 0x514
    prev=[], succ=[0x51b, 0x51f]
    =================================
    0x515: v515 = CALLVALUE 
    0x516: v516 = ISZERO v515
    0x517: v517(0x51f) = CONST 
    0x51a: JUMPI v517(0x51f), v516

    Begin block 0x51b
    prev=[0x514], succ=[]
    =================================
    0x51b: v51b(0x0) = CONST 
    0x51e: REVERT v51b(0x0), v51b(0x0)

    Begin block 0x51f
    prev=[0x514], succ=[0xe84]
    =================================
    0x520: v520(0x1278d) = CONST 
    0x523: v523(0x1) = CONST 
    0x525: v525(0xa0) = CONST 
    0x527: v527(0x2) = CONST 
    0x529: v529(0x10000000000000000000000000000000000000000) = EXP v527(0x2), v525(0xa0)
    0x52a: v52a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v529(0x10000000000000000000000000000000000000000), v523(0x1)
    0x52b: v52b(0x4) = CONST 
    0x52d: v52d = CALLDATALOAD v52b(0x4)
    0x52e: v52e = AND v52d, v52a(0xffffffffffffffffffffffffffffffffffffffff)
    0x52f: v52f(0xe84) = CONST 
    0x532: JUMP v52f(0xe84)

    Begin block 0xe84
    prev=[0x51f], succ=[0x1278d]
    =================================
    0xe85: ve85(0x8) = CONST 
    0xe87: ve87(0x20) = CONST 
    0xe89: MSTORE ve87(0x20), ve85(0x8)
    0xe8a: ve8a(0x0) = CONST 
    0xe8e: MSTORE ve8a(0x0), v52e
    0xe8f: ve8f(0x40) = CONST 
    0xe92: ve92 = SHA3 ve8a(0x0), ve8f(0x40)
    0xe93: ve93 = SLOAD ve92
    0xe94: ve94(0xff) = CONST 
    0xe96: ve96 = AND ve94(0xff), ve93
    0xe98: JUMP v520(0x1278d)

    Begin block 0x1278d
    prev=[0xe84], succ=[]
    =================================
    0x1278e: v1278e(0x40) = CONST 
    0x12790: v12790 = MLOAD v1278e(0x40)
    0x12792: v12792 = ISZERO ve96
    0x12793: v12793 = ISZERO v12792
    0x12795: MSTORE v12790, v12793
    0x12796: v12796(0x20) = CONST 
    0x12798: v12798 = ADD v12796(0x20), v12790
    0x12799: v12799(0x40) = CONST 
    0x1279b: v1279b = MLOAD v12799(0x40)
    0x1279e: v1279e = SUB v12798, v1279b
    0x127a0: RETURN v1279b, v1279e

}

function owner()() public {
    Begin block 0x533
    prev=[], succ=[0x53a, 0x53e]
    =================================
    0x534: v534 = CALLVALUE 
    0x535: v535 = ISZERO v534
    0x536: v536(0x53e) = CONST 
    0x539: JUMPI v536(0x53e), v535

    Begin block 0x53a
    prev=[0x533], succ=[]
    =================================
    0x53a: v53a(0x0) = CONST 
    0x53d: REVERT v53a(0x0), v53a(0x0)

    Begin block 0x53e
    prev=[0x533], succ=[0xe99]
    =================================
    0x53f: v53f(0x127c0) = CONST 
    0x542: v542(0xe99) = CONST 
    0x545: JUMP v542(0xe99)

    Begin block 0xe99
    prev=[0x53e], succ=[0x127c0]
    =================================
    0xe9a: ve9a(0xc) = CONST 
    0xe9c: ve9c = SLOAD ve9a(0xc)
    0xe9d: ve9d(0x1) = CONST 
    0xe9f: ve9f(0xa0) = CONST 
    0xea1: vea1(0x2) = CONST 
    0xea3: vea3(0x10000000000000000000000000000000000000000) = EXP vea1(0x2), ve9f(0xa0)
    0xea4: vea4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vea3(0x10000000000000000000000000000000000000000), ve9d(0x1)
    0xea5: vea5 = AND vea4(0xffffffffffffffffffffffffffffffffffffffff), ve9c
    0xea7: JUMP v53f(0x127c0)

    Begin block 0x127c0
    prev=[0xe99], succ=[]
    =================================
    0x127c1: v127c1(0x40) = CONST 
    0x127c3: v127c3 = MLOAD v127c1(0x40)
    0x127c4: v127c4(0x1) = CONST 
    0x127c6: v127c6(0xa0) = CONST 
    0x127c8: v127c8(0x2) = CONST 
    0x127ca: v127ca(0x10000000000000000000000000000000000000000) = EXP v127c8(0x2), v127c6(0xa0)
    0x127cb: v127cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v127ca(0x10000000000000000000000000000000000000000), v127c4(0x1)
    0x127ce: v127ce = AND vea5, v127cb(0xffffffffffffffffffffffffffffffffffffffff)
    0x127d0: MSTORE v127c3, v127ce
    0x127d1: v127d1(0x20) = CONST 
    0x127d3: v127d3 = ADD v127d1(0x20), v127c3
    0x127d4: v127d4(0x40) = CONST 
    0x127d6: v127d6 = MLOAD v127d4(0x40)
    0x127d9: v127d9 = SUB v127d3, v127d6
    0x127db: RETURN v127d6, v127d9

}

function ethToUsd(uint256)() public {
    Begin block 0x546
    prev=[], succ=[0x54d, 0x551]
    =================================
    0x547: v547 = CALLVALUE 
    0x548: v548 = ISZERO v547
    0x549: v549(0x551) = CONST 
    0x54c: JUMPI v549(0x551), v548

    Begin block 0x54d
    prev=[0x546], succ=[]
    =================================
    0x54d: v54d(0x0) = CONST 
    0x550: REVERT v54d(0x0), v54d(0x0)

    Begin block 0x551
    prev=[0x546], succ=[0x127fb]
    =================================
    0x552: v552(0x127fb) = CONST 
    0x555: v555(0x4) = CONST 
    0x557: v557 = CALLDATALOAD v555(0x4)
    0x558: v558(0xea8) = CONST 
    0x55b: v55b_0 = CALLPRIVATE v558(0xea8), v557, v552(0x127fb)

    Begin block 0x127fb
    prev=[0x551], succ=[]
    =================================
    0x127fc: v127fc(0x40) = CONST 
    0x127fe: v127fe = MLOAD v127fc(0x40)
    0x12801: MSTORE v127fe, v55b_0
    0x12802: v12802(0x20) = CONST 
    0x12804: v12804 = ADD v12802(0x20), v127fe
    0x12805: v12805(0x40) = CONST 
    0x12807: v12807 = MLOAD v12805(0x40)
    0x1280a: v1280a = SUB v12804, v12807
    0x1280c: RETURN v12807, v1280a

}

function symbol()() public {
    Begin block 0x55c
    prev=[], succ=[0x563, 0x567]
    =================================
    0x55d: v55d = CALLVALUE 
    0x55e: v55e = ISZERO v55d
    0x55f: v55f(0x567) = CONST 
    0x562: JUMPI v55f(0x567), v55e

    Begin block 0x563
    prev=[0x55c], succ=[]
    =================================
    0x563: v563(0x0) = CONST 
    0x566: REVERT v563(0x0), v563(0x0)

    Begin block 0x567
    prev=[0x55c], succ=[0x1282c]
    =================================
    0x568: v568(0x1282c) = CONST 
    0x56b: v56b(0xed4) = CONST 
    0x56e: v56e_0, v56e_1 = CALLPRIVATE v56b(0xed4), v568(0x1282c)

    Begin block 0x1282c
    prev=[0x567], succ=[0x2640x55c]
    =================================
    0x1282d: v1282d(0x40) = CONST 
    0x1282f: v1282f = MLOAD v1282d(0x40)
    0x12830: v12830(0x20) = CONST 
    0x12834: MSTORE v1282f, v12830(0x20)
    0x12838: v12838 = ADD v1282f, v12830(0x20)
    0x1283c: v1283c = MLOAD v56e_0
    0x1283e: MSTORE v12838, v1283c
    0x1283f: v1283f(0x20) = CONST 
    0x12841: v12841 = ADD v1283f(0x20), v12838
    0x12845: v12845 = MLOAD v56e_0
    0x12847: v12847(0x20) = CONST 
    0x12849: v12849 = ADD v12847(0x20), v56e_0
    0x1284e: v1284e(0x0) = CONST 
    0x15240: v15240(0x264) = CONST 
    0x15260: JUMP v15240(0x264)

    Begin block 0x2640x55c
    prev=[0x1282c, 0x26d0x55c], succ=[0x26d0x55c, 0x27c0x55c]
    =================================
    0x2640x55c_0x0: v26455c_0 = PHI v1284e(0x0), v55c277
    0x2670x55c: v55c267 = LT v26455c_0, v12845
    0x2680x55c: v55c268 = ISZERO v55c267
    0x2690x55c: v55c269(0x27c) = CONST 
    0x26c0x55c: JUMPI v55c269(0x27c), v55c268

    Begin block 0x26d0x55c
    prev=[0x2640x55c], succ=[0x2640x55c]
    =================================
    0x26d0x55c_0x0: v26d55c_0 = PHI v1284e(0x0), v55c277
    0x26f0x55c: v55c26f = ADD v12849, v26d55c_0
    0x2700x55c: v55c270 = MLOAD v55c26f
    0x2730x55c: v55c273 = ADD v26d55c_0, v12841
    0x2740x55c: MSTORE v55c273, v55c270
    0x2750x55c: v55c275(0x20) = CONST 
    0x2770x55c: v55c277 = ADD v55c275(0x20), v26d55c_0
    0x2780x55c: v55c278(0x264) = CONST 
    0x27b0x55c: JUMP v55c278(0x264)

    Begin block 0x27c0x55c
    prev=[0x2640x55c], succ=[0x2900x55c, 0x2a90x55c]
    =================================
    0x2850x55c: v55c285 = ADD v12845, v12841
    0x2870x55c: v55c287(0x1f) = CONST 
    0x2890x55c: v55c289 = AND v55c287(0x1f), v12845
    0x28b0x55c: v55c28b = ISZERO v55c289
    0x28c0x55c: v55c28c(0x2a9) = CONST 
    0x28f0x55c: JUMPI v55c28c(0x2a9), v55c28b

    Begin block 0x2900x55c
    prev=[0x27c0x55c], succ=[0x2a90x55c]
    =================================
    0x2920x55c: v55c292 = SUB v55c285, v55c289
    0x2940x55c: v55c294 = MLOAD v55c292
    0x2950x55c: v55c295(0x1) = CONST 
    0x2980x55c: v55c298(0x20) = CONST 
    0x29a0x55c: v55c29a = SUB v55c298(0x20), v55c289
    0x29b0x55c: v55c29b(0x100) = CONST 
    0x29e0x55c: v55c29e = EXP v55c29b(0x100), v55c29a
    0x29f0x55c: v55c29f = SUB v55c29e, v55c295(0x1)
    0x2a00x55c: v55c2a0 = NOT v55c29f
    0x2a10x55c: v55c2a1 = AND v55c2a0, v55c294
    0x2a30x55c: MSTORE v55c292, v55c2a1
    0x2a40x55c: v55c2a4(0x20) = CONST 
    0x2a60x55c: v55c2a6 = ADD v55c2a4(0x20), v55c292
    0x36540x55c: v55c3654(0x2a9) = CONST 
    0x36740x55c: JUMP v55c3654(0x2a9)

    Begin block 0x2a90x55c
    prev=[0x27c0x55c, 0x2900x55c], succ=[]
    =================================
    0x2a90x55c_0x1: v2a955c_1 = PHI v55c2a6, v55c285
    0x2af0x55c: v55c2af(0x40) = CONST 
    0x2b10x55c: v55c2b1 = MLOAD v55c2af(0x40)
    0x2b40x55c: v55c2b4 = SUB v2a955c_1, v55c2b1
    0x2b60x55c: RETURN v55c2b1, v55c2b4

}

function KYC_ETH_LMT()() public {
    Begin block 0x56f
    prev=[], succ=[0x576, 0x57a]
    =================================
    0x570: v570 = CALLVALUE 
    0x571: v571 = ISZERO v570
    0x572: v572(0x57a) = CONST 
    0x575: JUMPI v572(0x57a), v571

    Begin block 0x576
    prev=[0x56f], succ=[]
    =================================
    0x576: v576(0x0) = CONST 
    0x579: REVERT v576(0x0), v576(0x0)

    Begin block 0x57a
    prev=[0x56f], succ=[0xf3f]
    =================================
    0x57b: v57b(0x15280) = CONST 
    0x57e: v57e(0xf3f) = CONST 
    0x581: JUMP v57e(0xf3f)

    Begin block 0xf3f
    prev=[0x57a], succ=[0x157b0]
    =================================
    0xf40: vf40(0x17c) = CONST 
    0xf43: vf43(0xa968163f0a57b400000) = CONST 
    0xf4e: vf4e(0x157b0) = CONST 
    0xf51: JUMP vf4e(0x157b0)

    Begin block 0x157b0
    prev=[0xf3f], succ=[0x15280]
    =================================
    0x157b1: v157b1 = DIV vf43(0xa968163f0a57b400000), vf40(0x17c)
    0x157b3: JUMP v57b(0x15280)

    Begin block 0x15280
    prev=[0x157b0], succ=[]
    =================================
    0x15281: v15281(0x40) = CONST 
    0x15283: v15283 = MLOAD v15281(0x40)
    0x15286: MSTORE v15283, v157b1
    0x15287: v15287(0x20) = CONST 
    0x15289: v15289 = ADD v15287(0x20), v15283
    0x1528a: v1528a(0x40) = CONST 
    0x1528c: v1528c = MLOAD v1528a(0x40)
    0x1528f: v1528f = SUB v15289, v1528c
    0x15291: RETURN v1528c, v1528f

}

function ethToTokens(uint256)() public {
    Begin block 0x582
    prev=[], succ=[0x589, 0x58d]
    =================================
    0x583: v583 = CALLVALUE 
    0x584: v584 = ISZERO v583
    0x585: v585(0x58d) = CONST 
    0x588: JUMPI v585(0x58d), v584

    Begin block 0x589
    prev=[0x582], succ=[]
    =================================
    0x589: v589(0x0) = CONST 
    0x58c: REVERT v589(0x0), v589(0x0)

    Begin block 0x58d
    prev=[0x582], succ=[0x152b1]
    =================================
    0x58e: v58e(0x152b1) = CONST 
    0x591: v591(0x4) = CONST 
    0x593: v593 = CALLDATALOAD v591(0x4)
    0x594: v594(0xf52) = CONST 
    0x597: v597_0 = CALLPRIVATE v594(0xf52), v593, v58e(0x152b1)

    Begin block 0x152b1
    prev=[0x58d], succ=[]
    =================================
    0x152b2: v152b2(0x40) = CONST 
    0x152b4: v152b4 = MLOAD v152b2(0x40)
    0x152b7: MSTORE v152b4, v597_0
    0x152b8: v152b8(0x20) = CONST 
    0x152ba: v152ba = ADD v152b8(0x20), v152b4
    0x152bb: v152bb(0x40) = CONST 
    0x152bd: v152bd = MLOAD v152bb(0x40)
    0x152c0: v152c0 = SUB v152ba, v152bd
    0x152c2: RETURN v152bd, v152c0

}

function changeOwner(address)() public {
    Begin block 0x598
    prev=[], succ=[0x59f, 0x5a3]
    =================================
    0x599: v599 = CALLVALUE 
    0x59a: v59a = ISZERO v599
    0x59b: v59b(0x5a3) = CONST 
    0x59e: JUMPI v59b(0x5a3), v59a

    Begin block 0x59f
    prev=[0x598], succ=[]
    =================================
    0x59f: v59f(0x0) = CONST 
    0x5a2: REVERT v59f(0x0), v59f(0x0)

    Begin block 0x5a3
    prev=[0x598], succ=[0xf95]
    =================================
    0x5a4: v5a4(0x152e2) = CONST 
    0x5a7: v5a7(0x1) = CONST 
    0x5a9: v5a9(0xa0) = CONST 
    0x5ab: v5ab(0x2) = CONST 
    0x5ad: v5ad(0x10000000000000000000000000000000000000000) = EXP v5ab(0x2), v5a9(0xa0)
    0x5ae: v5ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ad(0x10000000000000000000000000000000000000000), v5a7(0x1)
    0x5af: v5af(0x4) = CONST 
    0x5b1: v5b1 = CALLDATALOAD v5af(0x4)
    0x5b2: v5b2 = AND v5b1, v5ae(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b3: v5b3(0xf95) = CONST 
    0x5b6: JUMP v5b3(0xf95)

    Begin block 0xf95
    prev=[0x5a3], succ=[0xfa2, 0xfa6]
    =================================
    0xf96: vf96(0x0) = CONST 
    0xf99: vf99 = SLOAD vf96(0x0)
    0xf9a: vf9a(0xff) = CONST 
    0xf9c: vf9c = AND vf9a(0xff), vf99
    0xf9d: vf9d = ISZERO vf9c
    0xf9e: vf9e(0xfa6) = CONST 
    0xfa1: JUMPI vf9e(0xfa6), vf9d

    Begin block 0xfa2
    prev=[0xf95], succ=[]
    =================================
    0xfa2: vfa2(0x0) = CONST 
    0xfa5: REVERT vfa2(0x0), vfa2(0x0)

    Begin block 0xfa6
    prev=[0xf95], succ=[0xfbd, 0xfc1]
    =================================
    0xfa7: vfa7(0xc) = CONST 
    0xfa9: vfa9 = SLOAD vfa7(0xc)
    0xfaa: vfaa = CALLER 
    0xfab: vfab(0x1) = CONST 
    0xfad: vfad(0xa0) = CONST 
    0xfaf: vfaf(0x2) = CONST 
    0xfb1: vfb1(0x10000000000000000000000000000000000000000) = EXP vfaf(0x2), vfad(0xa0)
    0xfb2: vfb2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfb1(0x10000000000000000000000000000000000000000), vfab(0x1)
    0xfb5: vfb5 = AND vfb2(0xffffffffffffffffffffffffffffffffffffffff), vfaa
    0xfb7: vfb7 = AND vfa9, vfb2(0xffffffffffffffffffffffffffffffffffffffff)
    0xfb8: vfb8 = EQ vfb7, vfb5
    0xfb9: vfb9(0xfc1) = CONST 
    0xfbc: JUMPI vfb9(0xfc1), vfb8

    Begin block 0xfbd
    prev=[0xfa6], succ=[]
    =================================
    0xfbd: vfbd(0x0) = CONST 
    0xfc0: REVERT vfbd(0x0), vfbd(0x0)

    Begin block 0xfc1
    prev=[0xfa6], succ=[0x152e2]
    =================================
    0xfc3: vfc3(0x1) = CONST 
    0xfc5: vfc5(0xa0) = CONST 
    0xfc7: vfc7(0x2) = CONST 
    0xfc9: vfc9(0x10000000000000000000000000000000000000000) = EXP vfc7(0x2), vfc5(0xa0)
    0xfca: vfca(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfc9(0x10000000000000000000000000000000000000000), vfc3(0x1)
    0xfcb: vfcb = AND vfca(0xffffffffffffffffffffffffffffffffffffffff), v5b2
    0xfcc: vfcc(0xbc48fdaddfcfb54d36a0ac4d7e52f46cdf854784b9c0978d385a35e8383262d4) = CONST 
    0xfed: vfed(0x40) = CONST 
    0xfef: vfef = MLOAD vfed(0x40)
    0xff0: vff0(0x40) = CONST 
    0xff2: vff2 = MLOAD vff0(0x40)
    0xff5: vff5 = SUB vfef, vff2
    0xff7: LOG2 vff2, vff5, vfcc(0xbc48fdaddfcfb54d36a0ac4d7e52f46cdf854784b9c0978d385a35e8383262d4), vfcb
    0xff9: vff9(0x5) = CONST 
    0xffc: vffc = SLOAD vff9(0x5)
    0xffd: vffd(0x1) = CONST 
    0xfff: vfff(0xa0) = CONST 
    0x1001: v1001(0x2) = CONST 
    0x1003: v1003(0x10000000000000000000000000000000000000000) = EXP v1001(0x2), vfff(0xa0)
    0x1004: v1004(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1003(0x10000000000000000000000000000000000000000), vffd(0x1)
    0x1006: v1006 = AND v5b2, v1004(0xffffffffffffffffffffffffffffffffffffffff)
    0x1007: v1007(0x10000) = CONST 
    0x100b: v100b = MUL v1007(0x10000), v1006
    0x100c: v100c(0xffffffffffffffffffffffffffffffffffffffff0000) = CONST 
    0x1023: v1023(0xffffffffffffffffffff0000000000000000000000000000000000000000ffff) = NOT v100c(0xffffffffffffffffffffffffffffffffffffffff0000)
    0x1026: v1026 = AND vffc, v1023(0xffffffffffffffffffff0000000000000000000000000000000000000000ffff)
    0x1027: v1027 = OR v1026, v100b
    0x1029: SSTORE vff9(0x5), v1027
    0x102a: v102a(0x1) = CONST 
    0x102f: JUMP v5a4(0x152e2)

    Begin block 0x152e2
    prev=[0xfc1], succ=[]
    =================================
    0x152e3: v152e3(0x40) = CONST 
    0x152e5: v152e5 = MLOAD v152e3(0x40)
    0x152e7: v152e7 = ISZERO v102a(0x1)
    0x152e8: v152e8 = ISZERO v152e7
    0x152ea: MSTORE v152e5, v152e8
    0x152eb: v152eb(0x20) = CONST 
    0x152ed: v152ed = ADD v152eb(0x20), v152e5
    0x152ee: v152ee(0x40) = CONST 
    0x152f0: v152f0 = MLOAD v152ee(0x40)
    0x152f3: v152f3 = SUB v152ed, v152f0
    0x152f5: RETURN v152f0, v152f3

}

function etherContributed(address)() public {
    Begin block 0x5b7
    prev=[], succ=[0x5be, 0x5c2]
    =================================
    0x5b8: v5b8 = CALLVALUE 
    0x5b9: v5b9 = ISZERO v5b8
    0x5ba: v5ba(0x5c2) = CONST 
    0x5bd: JUMPI v5ba(0x5c2), v5b9

    Begin block 0x5be
    prev=[0x5b7], succ=[]
    =================================
    0x5be: v5be(0x0) = CONST 
    0x5c1: REVERT v5be(0x0), v5be(0x0)

    Begin block 0x5c2
    prev=[0x5b7], succ=[0x1030]
    =================================
    0x5c3: v5c3(0x15315) = CONST 
    0x5c6: v5c6(0x1) = CONST 
    0x5c8: v5c8(0xa0) = CONST 
    0x5ca: v5ca(0x2) = CONST 
    0x5cc: v5cc(0x10000000000000000000000000000000000000000) = EXP v5ca(0x2), v5c8(0xa0)
    0x5cd: v5cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5cc(0x10000000000000000000000000000000000000000), v5c6(0x1)
    0x5ce: v5ce(0x4) = CONST 
    0x5d0: v5d0 = CALLDATALOAD v5ce(0x4)
    0x5d1: v5d1 = AND v5d0, v5cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d2: v5d2(0x1030) = CONST 
    0x5d5: JUMP v5d2(0x1030)

    Begin block 0x1030
    prev=[0x5c2], succ=[0x15315]
    =================================
    0x1031: v1031(0x9) = CONST 
    0x1033: v1033(0x20) = CONST 
    0x1035: MSTORE v1033(0x20), v1031(0x9)
    0x1036: v1036(0x0) = CONST 
    0x103a: MSTORE v1036(0x0), v5d1
    0x103b: v103b(0x40) = CONST 
    0x103e: v103e = SHA3 v1036(0x0), v103b(0x40)
    0x103f: v103f = SLOAD v103e
    0x1041: JUMP v5c3(0x15315)

    Begin block 0x15315
    prev=[0x1030], succ=[]
    =================================
    0x15316: v15316(0x40) = CONST 
    0x15318: v15318 = MLOAD v15316(0x40)
    0x1531b: MSTORE v15318, v103f
    0x1531c: v1531c(0x20) = CONST 
    0x1531e: v1531e = ADD v1531c(0x20), v15318
    0x1531f: v1531f(0x40) = CONST 
    0x15321: v15321 = MLOAD v1531f(0x40)
    0x15324: v15324 = SUB v1531e, v15321
    0x15326: RETURN v15321, v15324

}

function transfer(address,uint256)() public {
    Begin block 0x5d6
    prev=[], succ=[0x5dd, 0x5e1]
    =================================
    0x5d7: v5d7 = CALLVALUE 
    0x5d8: v5d8 = ISZERO v5d7
    0x5d9: v5d9(0x5e1) = CONST 
    0x5dc: JUMPI v5d9(0x5e1), v5d8

    Begin block 0x5dd
    prev=[0x5d6], succ=[]
    =================================
    0x5dd: v5dd(0x0) = CONST 
    0x5e0: REVERT v5dd(0x0), v5dd(0x0)

    Begin block 0x5e1
    prev=[0x5d6], succ=[0x15346]
    =================================
    0x5e2: v5e2(0x15346) = CONST 
    0x5e5: v5e5(0x1) = CONST 
    0x5e7: v5e7(0xa0) = CONST 
    0x5e9: v5e9(0x2) = CONST 
    0x5eb: v5eb(0x10000000000000000000000000000000000000000) = EXP v5e9(0x2), v5e7(0xa0)
    0x5ec: v5ec(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5eb(0x10000000000000000000000000000000000000000), v5e5(0x1)
    0x5ed: v5ed(0x4) = CONST 
    0x5ef: v5ef = CALLDATALOAD v5ed(0x4)
    0x5f0: v5f0 = AND v5ef, v5ec(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f1: v5f1(0x24) = CONST 
    0x5f3: v5f3 = CALLDATALOAD v5f1(0x24)
    0x5f4: v5f4(0x1042) = CONST 
    0x5f7: v5f7_0 = CALLPRIVATE v5f4(0x1042), v5f3, v5f0, v5e2(0x15346)

    Begin block 0x15346
    prev=[0x5e1], succ=[]
    =================================
    0x15347: v15347(0x40) = CONST 
    0x15349: v15349 = MLOAD v15347(0x40)
    0x1534b: v1534b = ISZERO v5f7_0
    0x1534c: v1534c = ISZERO v1534b
    0x1534e: MSTORE v15349, v1534c
    0x1534f: v1534f(0x20) = CONST 
    0x15351: v15351 = ADD v1534f(0x20), v15349
    0x15352: v15352(0x40) = CONST 
    0x15354: v15354 = MLOAD v15352(0x40)
    0x15357: v15357 = SUB v15351, v15354
    0x15359: RETURN v15354, v15357

}

function MIN_USD_FUND()() public {
    Begin block 0x5f8
    prev=[], succ=[0x5ff, 0x603]
    =================================
    0x5f9: v5f9 = CALLVALUE 
    0x5fa: v5fa = ISZERO v5f9
    0x5fb: v5fb(0x603) = CONST 
    0x5fe: JUMPI v5fb(0x603), v5fa

    Begin block 0x5ff
    prev=[0x5f8], succ=[]
    =================================
    0x5ff: v5ff(0x0) = CONST 
    0x602: REVERT v5ff(0x0), v5ff(0x0)

    Begin block 0x603
    prev=[0x5f8], succ=[0x112e]
    =================================
    0x604: v604(0x15379) = CONST 
    0x607: v607(0x112e) = CONST 
    0x60a: JUMP v607(0x112e)

    Begin block 0x112e
    prev=[0x603], succ=[0x15379]
    =================================
    0x112f: v112f(0x1) = CONST 
    0x1132: JUMP v604(0x15379)

    Begin block 0x15379
    prev=[0x112e], succ=[]
    =================================
    0x1537a: v1537a(0x40) = CONST 
    0x1537c: v1537c = MLOAD v1537a(0x40)
    0x1537f: MSTORE v1537c, v112f(0x1)
    0x15380: v15380(0x20) = CONST 
    0x15382: v15382 = ADD v15380(0x20), v1537c
    0x15383: v15383(0x40) = CONST 
    0x15385: v15385 = MLOAD v15383(0x40)
    0x15388: v15388 = SUB v15382, v15385
    0x1538a: RETURN v15385, v15388

}

function USD_PER_ETH()() public {
    Begin block 0x60b
    prev=[], succ=[0x612, 0x616]
    =================================
    0x60c: v60c = CALLVALUE 
    0x60d: v60d = ISZERO v60c
    0x60e: v60e(0x616) = CONST 
    0x611: JUMPI v60e(0x616), v60d

    Begin block 0x612
    prev=[0x60b], succ=[]
    =================================
    0x612: v612(0x0) = CONST 
    0x615: REVERT v612(0x0), v612(0x0)

    Begin block 0x616
    prev=[0x60b], succ=[0x1133]
    =================================
    0x617: v617(0x153aa) = CONST 
    0x61a: v61a(0x1133) = CONST 
    0x61d: JUMP v61a(0x1133)

    Begin block 0x1133
    prev=[0x616], succ=[0x153aa]
    =================================
    0x1134: v1134(0x17c) = CONST 
    0x1138: JUMP v617(0x153aa)

    Begin block 0x153aa
    prev=[0x1133], succ=[]
    =================================
    0x153ab: v153ab(0x40) = CONST 
    0x153ad: v153ad = MLOAD v153ab(0x40)
    0x153b0: MSTORE v153ad, v1134(0x17c)
    0x153b1: v153b1(0x20) = CONST 
    0x153b3: v153b3 = ADD v153b1(0x20), v153ad
    0x153b4: v153b4(0x40) = CONST 
    0x153b6: v153b6 = MLOAD v153b4(0x40)
    0x153b9: v153b9 = SUB v153b3, v153b6
    0x153bb: RETURN v153b6, v153b9

}

function TOKENS_PER_ETH()() public {
    Begin block 0x61e
    prev=[], succ=[0x625, 0x629]
    =================================
    0x61f: v61f = CALLVALUE 
    0x620: v620 = ISZERO v61f
    0x621: v621(0x629) = CONST 
    0x624: JUMPI v621(0x629), v620

    Begin block 0x625
    prev=[0x61e], succ=[]
    =================================
    0x625: v625(0x0) = CONST 
    0x628: REVERT v625(0x0), v625(0x0)

    Begin block 0x629
    prev=[0x61e], succ=[0x1139]
    =================================
    0x62a: v62a(0x153db) = CONST 
    0x62d: v62d(0x1139) = CONST 
    0x630: JUMP v62d(0x1139)

    Begin block 0x1139
    prev=[0x629], succ=[0x153db]
    =================================
    0x113a: v113a(0x2f8) = CONST 
    0x113e: JUMP v62a(0x153db)

    Begin block 0x153db
    prev=[0x1139], succ=[]
    =================================
    0x153dc: v153dc(0x40) = CONST 
    0x153de: v153de = MLOAD v153dc(0x40)
    0x153e1: MSTORE v153de, v113a(0x2f8)
    0x153e2: v153e2(0x20) = CONST 
    0x153e4: v153e4 = ADD v153e2(0x20), v153de
    0x153e5: v153e5(0x40) = CONST 
    0x153e7: v153e7 = MLOAD v153e5(0x40)
    0x153ea: v153ea = SUB v153e4, v153e7
    0x153ec: RETURN v153e7, v153ea

}

function usdToEth(uint256)() public {
    Begin block 0x631
    prev=[], succ=[0x638, 0x63c]
    =================================
    0x632: v632 = CALLVALUE 
    0x633: v633 = ISZERO v632
    0x634: v634(0x63c) = CONST 
    0x637: JUMPI v634(0x63c), v633

    Begin block 0x638
    prev=[0x631], succ=[]
    =================================
    0x638: v638(0x0) = CONST 
    0x63b: REVERT v638(0x0), v638(0x0)

    Begin block 0x63c
    prev=[0x631], succ=[0x1540c]
    =================================
    0x63d: v63d(0x1540c) = CONST 
    0x640: v640(0x4) = CONST 
    0x642: v642 = CALLDATALOAD v640(0x4)
    0x643: v643(0x113f) = CONST 
    0x646: v646_0 = CALLPRIVATE v643(0x113f), v642, v63d(0x1540c)

    Begin block 0x1540c
    prev=[0x63c], succ=[]
    =================================
    0x1540d: v1540d(0x40) = CONST 
    0x1540f: v1540f = MLOAD v1540d(0x40)
    0x15412: MSTORE v1540f, v646_0
    0x15413: v15413(0x20) = CONST 
    0x15415: v15415 = ADD v15413(0x20), v1540f
    0x15416: v15416(0x40) = CONST 
    0x15418: v15418 = MLOAD v15416(0x40)
    0x1541b: v1541b = SUB v15415, v15418
    0x1541d: RETURN v15418, v1541b

}

function etherRaised()() public {
    Begin block 0x647
    prev=[], succ=[0x64e, 0x652]
    =================================
    0x648: v648 = CALLVALUE 
    0x649: v649 = ISZERO v648
    0x64a: v64a(0x652) = CONST 
    0x64d: JUMPI v64a(0x652), v649

    Begin block 0x64e
    prev=[0x647], succ=[]
    =================================
    0x64e: v64e(0x0) = CONST 
    0x651: REVERT v64e(0x0), v64e(0x0)

    Begin block 0x652
    prev=[0x647], succ=[0x115f]
    =================================
    0x653: v653(0x1543d) = CONST 
    0x656: v656(0x115f) = CONST 
    0x659: JUMP v656(0x115f)

    Begin block 0x115f
    prev=[0x652], succ=[0x1543d]
    =================================
    0x1160: v1160(0x7) = CONST 
    0x1162: v1162 = SLOAD v1160(0x7)
    0x1164: JUMP v653(0x1543d)

    Begin block 0x1543d
    prev=[0x115f], succ=[]
    =================================
    0x1543e: v1543e(0x40) = CONST 
    0x15440: v15440 = MLOAD v1543e(0x40)
    0x15443: MSTORE v15440, v1162
    0x15444: v15444(0x20) = CONST 
    0x15446: v15446 = ADD v15444(0x20), v15440
    0x15447: v15447(0x40) = CONST 
    0x15449: v15449 = MLOAD v15447(0x40)
    0x1544c: v1544c = SUB v15446, v15449
    0x1544e: RETURN v15449, v1544c

}

function KYC_USD_LMT()() public {
    Begin block 0x65a
    prev=[], succ=[0x661, 0x665]
    =================================
    0x65b: v65b = CALLVALUE 
    0x65c: v65c = ISZERO v65b
    0x65d: v65d(0x665) = CONST 
    0x660: JUMPI v65d(0x665), v65c

    Begin block 0x661
    prev=[0x65a], succ=[]
    =================================
    0x661: v661(0x0) = CONST 
    0x664: REVERT v661(0x0), v661(0x0)

    Begin block 0x665
    prev=[0x65a], succ=[0x1165]
    =================================
    0x666: v666(0x1546e) = CONST 
    0x669: v669(0x1165) = CONST 
    0x66c: JUMP v669(0x1165)

    Begin block 0x1165
    prev=[0x665], succ=[0x1546e]
    =================================
    0x1166: v1166(0xc350) = CONST 
    0x116a: JUMP v666(0x1546e)

    Begin block 0x1546e
    prev=[0x1165], succ=[]
    =================================
    0x1546f: v1546f(0x40) = CONST 
    0x15471: v15471 = MLOAD v1546f(0x40)
    0x15474: MSTORE v15471, v1166(0xc350)
    0x15475: v15475(0x20) = CONST 
    0x15477: v15477 = ADD v15475(0x20), v15471
    0x15478: v15478(0x40) = CONST 
    0x1547a: v1547a = MLOAD v15478(0x40)
    0x1547d: v1547d = SUB v15477, v1547a
    0x1547f: RETURN v1547a, v1547d

}

function newOwner()() public {
    Begin block 0x66d
    prev=[], succ=[0x674, 0x678]
    =================================
    0x66e: v66e = CALLVALUE 
    0x66f: v66f = ISZERO v66e
    0x670: v670(0x678) = CONST 
    0x673: JUMPI v670(0x678), v66f

    Begin block 0x674
    prev=[0x66d], succ=[]
    =================================
    0x674: v674(0x0) = CONST 
    0x677: REVERT v674(0x0), v674(0x0)

    Begin block 0x678
    prev=[0x66d], succ=[0x116b]
    =================================
    0x679: v679(0x1549f) = CONST 
    0x67c: v67c(0x116b) = CONST 
    0x67f: JUMP v67c(0x116b)

    Begin block 0x116b
    prev=[0x678], succ=[0x1549f]
    =================================
    0x116c: v116c(0x5) = CONST 
    0x116e: v116e = SLOAD v116c(0x5)
    0x116f: v116f(0x10000) = CONST 
    0x1174: v1174 = DIV v116e, v116f(0x10000)
    0x1175: v1175(0x1) = CONST 
    0x1177: v1177(0xa0) = CONST 
    0x1179: v1179(0x2) = CONST 
    0x117b: v117b(0x10000000000000000000000000000000000000000) = EXP v1179(0x2), v1177(0xa0)
    0x117c: v117c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v117b(0x10000000000000000000000000000000000000000), v1175(0x1)
    0x117d: v117d = AND v117c(0xffffffffffffffffffffffffffffffffffffffff), v1174
    0x117f: JUMP v679(0x1549f)

    Begin block 0x1549f
    prev=[0x116b], succ=[]
    =================================
    0x154a0: v154a0(0x40) = CONST 
    0x154a2: v154a2 = MLOAD v154a0(0x40)
    0x154a3: v154a3(0x1) = CONST 
    0x154a5: v154a5(0xa0) = CONST 
    0x154a7: v154a7(0x2) = CONST 
    0x154a9: v154a9(0x10000000000000000000000000000000000000000) = EXP v154a7(0x2), v154a5(0xa0)
    0x154aa: v154aa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v154a9(0x10000000000000000000000000000000000000000), v154a3(0x1)
    0x154ad: v154ad = AND v117d, v154aa(0xffffffffffffffffffffffffffffffffffffffff)
    0x154af: MSTORE v154a2, v154ad
    0x154b0: v154b0(0x20) = CONST 
    0x154b2: v154b2 = ADD v154b0(0x20), v154a2
    0x154b3: v154b3(0x40) = CONST 
    0x154b5: v154b5 = MLOAD v154b3(0x40)
    0x154b8: v154b8 = SUB v154b2, v154b5
    0x154ba: RETURN v154b5, v154b8

}

function TOKENS_PER_USD()() public {
    Begin block 0x680
    prev=[], succ=[0x687, 0x68b]
    =================================
    0x681: v681 = CALLVALUE 
    0x682: v682 = ISZERO v681
    0x683: v683(0x68b) = CONST 
    0x686: JUMPI v683(0x68b), v682

    Begin block 0x687
    prev=[0x680], succ=[]
    =================================
    0x687: v687(0x0) = CONST 
    0x68a: REVERT v687(0x0), v687(0x0)

    Begin block 0x68b
    prev=[0x680], succ=[0x1180]
    =================================
    0x68c: v68c(0x154da) = CONST 
    0x68f: v68f(0x1180) = CONST 
    0x692: JUMP v68f(0x1180)

    Begin block 0x1180
    prev=[0x68b], succ=[0x154da]
    =================================
    0x1181: v1181(0x2) = CONST 
    0x1184: JUMP v68c(0x154da)

    Begin block 0x154da
    prev=[0x1180], succ=[]
    =================================
    0x154db: v154db(0x40) = CONST 
    0x154dd: v154dd = MLOAD v154db(0x40)
    0x154e0: MSTORE v154dd, v1181(0x2)
    0x154e1: v154e1(0x20) = CONST 
    0x154e3: v154e3 = ADD v154e1(0x20), v154dd
    0x154e4: v154e4(0x40) = CONST 
    0x154e6: v154e6 = MLOAD v154e4(0x40)
    0x154e9: v154e9 = SUB v154e3, v154e6
    0x154eb: RETURN v154e6, v154e9

}

function transferAnyERC20Token(address,uint256)() public {
    Begin block 0x693
    prev=[], succ=[0x69a, 0x69e]
    =================================
    0x694: v694 = CALLVALUE 
    0x695: v695 = ISZERO v694
    0x696: v696(0x69e) = CONST 
    0x699: JUMPI v696(0x69e), v695

    Begin block 0x69a
    prev=[0x693], succ=[]
    =================================
    0x69a: v69a(0x0) = CONST 
    0x69d: REVERT v69a(0x0), v69a(0x0)

    Begin block 0x69e
    prev=[0x693], succ=[0x1550b]
    =================================
    0x69f: v69f(0x1550b) = CONST 
    0x6a2: v6a2(0x1) = CONST 
    0x6a4: v6a4(0xa0) = CONST 
    0x6a6: v6a6(0x2) = CONST 
    0x6a8: v6a8(0x10000000000000000000000000000000000000000) = EXP v6a6(0x2), v6a4(0xa0)
    0x6a9: v6a9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a8(0x10000000000000000000000000000000000000000), v6a2(0x1)
    0x6aa: v6aa(0x4) = CONST 
    0x6ac: v6ac = CALLDATALOAD v6aa(0x4)
    0x6ad: v6ad = AND v6ac, v6a9(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ae: v6ae(0x24) = CONST 
    0x6b0: v6b0 = CALLDATALOAD v6ae(0x24)
    0x6b1: v6b1(0x1185) = CONST 
    0x6b4: v6b4_0 = CALLPRIVATE v6b1(0x1185), v6b0, v6ad, v69f(0x1550b)

    Begin block 0x1550b
    prev=[0x69e], succ=[]
    =================================
    0x1550c: v1550c(0x40) = CONST 
    0x1550e: v1550e = MLOAD v1550c(0x40)
    0x15510: v15510 = ISZERO v6b4_0
    0x15511: v15511 = ISZERO v15510
    0x15513: MSTORE v1550e, v15511
    0x15514: v15514(0x20) = CONST 
    0x15516: v15516 = ADD v15514(0x20), v1550e
    0x15517: v15517(0x40) = CONST 
    0x15519: v15519 = MLOAD v15517(0x40)
    0x1551c: v1551c = SUB v15516, v15519
    0x1551e: RETURN v15519, v1551c

}

function allowance(address,address)() public {
    Begin block 0x6b5
    prev=[], succ=[0x6bc, 0x6c0]
    =================================
    0x6b6: v6b6 = CALLVALUE 
    0x6b7: v6b7 = ISZERO v6b6
    0x6b8: v6b8(0x6c0) = CONST 
    0x6bb: JUMPI v6b8(0x6c0), v6b7

    Begin block 0x6bc
    prev=[0x6b5], succ=[]
    =================================
    0x6bc: v6bc(0x0) = CONST 
    0x6bf: REVERT v6bc(0x0), v6bc(0x0)

    Begin block 0x6c0
    prev=[0x6b5], succ=[0x1225]
    =================================
    0x6c1: v6c1(0x1553e) = CONST 
    0x6c4: v6c4(0x1) = CONST 
    0x6c6: v6c6(0xa0) = CONST 
    0x6c8: v6c8(0x2) = CONST 
    0x6ca: v6ca(0x10000000000000000000000000000000000000000) = EXP v6c8(0x2), v6c6(0xa0)
    0x6cb: v6cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ca(0x10000000000000000000000000000000000000000), v6c4(0x1)
    0x6cc: v6cc(0x4) = CONST 
    0x6ce: v6ce = CALLDATALOAD v6cc(0x4)
    0x6d0: v6d0 = AND v6cb(0xffffffffffffffffffffffffffffffffffffffff), v6ce
    0x6d2: v6d2(0x24) = CONST 
    0x6d4: v6d4 = CALLDATALOAD v6d2(0x24)
    0x6d5: v6d5 = AND v6d4, v6cb(0xffffffffffffffffffffffffffffffffffffffff)
    0x6d6: v6d6(0x1225) = CONST 
    0x6d9: JUMP v6d6(0x1225)

    Begin block 0x1225
    prev=[0x6c0], succ=[0x1553e]
    =================================
    0x1226: v1226(0x1) = CONST 
    0x1228: v1228(0xa0) = CONST 
    0x122a: v122a(0x2) = CONST 
    0x122c: v122c(0x10000000000000000000000000000000000000000) = EXP v122a(0x2), v1228(0xa0)
    0x122d: v122d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v122c(0x10000000000000000000000000000000000000000), v1226(0x1)
    0x1230: v1230 = AND v122d(0xffffffffffffffffffffffffffffffffffffffff), v6d0
    0x1231: v1231(0x0) = CONST 
    0x1235: MSTORE v1231(0x0), v1230
    0x1236: v1236(0x4) = CONST 
    0x1238: v1238(0x20) = CONST 
    0x123c: MSTORE v1238(0x20), v1236(0x4)
    0x123d: v123d(0x40) = CONST 
    0x1241: v1241 = SHA3 v1231(0x0), v123d(0x40)
    0x1245: v1245 = AND v122d(0xffffffffffffffffffffffffffffffffffffffff), v6d5
    0x1247: MSTORE v1231(0x0), v1245
    0x124b: MSTORE v1238(0x20), v1241
    0x124c: v124c = SHA3 v1231(0x0), v123d(0x40)
    0x124d: v124d = SLOAD v124c
    0x124f: JUMP v6c1(0x1553e)

    Begin block 0x1553e
    prev=[0x1225], succ=[]
    =================================
    0x1553f: v1553f(0x40) = CONST 
    0x15541: v15541 = MLOAD v1553f(0x40)
    0x15544: MSTORE v15541, v124d
    0x15545: v15545(0x20) = CONST 
    0x15547: v15547 = ADD v15545(0x20), v15541
    0x15548: v15548(0x40) = CONST 
    0x1554a: v1554a = MLOAD v15548(0x40)
    0x1554d: v1554d = SUB v15547, v1554a
    0x1554f: RETURN v1554a, v1554d

}

function usdRaised()() public {
    Begin block 0x6da
    prev=[], succ=[0x6e1, 0x6e5]
    =================================
    0x6db: v6db = CALLVALUE 
    0x6dc: v6dc = ISZERO v6db
    0x6dd: v6dd(0x6e5) = CONST 
    0x6e0: JUMPI v6dd(0x6e5), v6dc

    Begin block 0x6e1
    prev=[0x6da], succ=[]
    =================================
    0x6e1: v6e1(0x0) = CONST 
    0x6e4: REVERT v6e1(0x0), v6e1(0x0)

    Begin block 0x6e5
    prev=[0x6da], succ=[0x1556f]
    =================================
    0x6e6: v6e6(0x1556f) = CONST 
    0x6e9: v6e9(0x1250) = CONST 
    0x6ec: v6ec_0 = CALLPRIVATE v6e9(0x1250), v6e6(0x1556f)

    Begin block 0x1556f
    prev=[0x6e5], succ=[]
    =================================
    0x15570: v15570(0x40) = CONST 
    0x15572: v15572 = MLOAD v15570(0x40)
    0x15575: MSTORE v15572, v6ec_0
    0x15576: v15576(0x20) = CONST 
    0x15578: v15578 = ADD v15576(0x20), v15572
    0x15579: v15579(0x40) = CONST 
    0x1557b: v1557b = MLOAD v15579(0x40)
    0x1557e: v1557e = SUB v15578, v1557b
    0x15580: RETURN v1557b, v1557e

}

function MAX_TOKENS()() public {
    Begin block 0x6ed
    prev=[], succ=[0x6f4, 0x6f8]
    =================================
    0x6ee: v6ee = CALLVALUE 
    0x6ef: v6ef = ISZERO v6ee
    0x6f0: v6f0(0x6f8) = CONST 
    0x6f3: JUMPI v6f0(0x6f8), v6ef

    Begin block 0x6f4
    prev=[0x6ed], succ=[]
    =================================
    0x6f4: v6f4(0x0) = CONST 
    0x6f7: REVERT v6f4(0x0), v6f4(0x0)

    Begin block 0x6f8
    prev=[0x6ed], succ=[0x125d]
    =================================
    0x6f9: v6f9(0x155a0) = CONST 
    0x6fc: v6fc(0x125d) = CONST 
    0x6ff: JUMP v6fc(0x125d)

    Begin block 0x125d
    prev=[0x6f8], succ=[0x155a0]
    =================================
    0x125e: v125e(0x3d0900) = CONST 
    0x1263: JUMP v6f9(0x155a0)

    Begin block 0x155a0
    prev=[0x125d], succ=[]
    =================================
    0x155a1: v155a1(0x40) = CONST 
    0x155a3: v155a3 = MLOAD v155a1(0x40)
    0x155a6: MSTORE v155a3, v125e(0x3d0900)
    0x155a7: v155a7(0x20) = CONST 
    0x155a9: v155a9 = ADD v155a7(0x20), v155a3
    0x155aa: v155aa(0x40) = CONST 
    0x155ac: v155ac = MLOAD v155aa(0x40)
    0x155af: v155af = SUB v155a9, v155ac
    0x155b1: RETURN v155ac, v155af

}

function FUNDING_PERIOD()() public {
    Begin block 0x700
    prev=[], succ=[0x707, 0x70b]
    =================================
    0x701: v701 = CALLVALUE 
    0x702: v702 = ISZERO v701
    0x703: v703(0x70b) = CONST 
    0x706: JUMPI v703(0x70b), v702

    Begin block 0x707
    prev=[0x700], succ=[]
    =================================
    0x707: v707(0x0) = CONST 
    0x70a: REVERT v707(0x0), v707(0x0)

    Begin block 0x70b
    prev=[0x700], succ=[0x1264]
    =================================
    0x70c: v70c(0x155d1) = CONST 
    0x70f: v70f(0x1264) = CONST 
    0x712: JUMP v70f(0x1264)

    Begin block 0x1264
    prev=[0x70b], succ=[0x155d1]
    =================================
    0x1265: v1265(0xed4e00) = CONST 
    0x126a: JUMP v70c(0x155d1)

    Begin block 0x155d1
    prev=[0x1264], succ=[]
    =================================
    0x155d2: v155d2(0x40) = CONST 
    0x155d4: v155d4 = MLOAD v155d2(0x40)
    0x155d7: MSTORE v155d4, v1265(0xed4e00)
    0x155d8: v155d8(0x20) = CONST 
    0x155da: v155da = ADD v155d8(0x20), v155d4
    0x155db: v155db(0x40) = CONST 
    0x155dd: v155dd = MLOAD v155db(0x40)
    0x155e0: v155e0 = SUB v155da, v155dd
    0x155e2: RETURN v155dd, v155e0

}

function refund(address)() public {
    Begin block 0x713
    prev=[], succ=[0x71a, 0x71e]
    =================================
    0x714: v714 = CALLVALUE 
    0x715: v715 = ISZERO v714
    0x716: v716(0x71e) = CONST 
    0x719: JUMPI v716(0x71e), v715

    Begin block 0x71a
    prev=[0x713], succ=[]
    =================================
    0x71a: v71a(0x0) = CONST 
    0x71d: REVERT v71a(0x0), v71a(0x0)

    Begin block 0x71e
    prev=[0x713], succ=[0x15602]
    =================================
    0x71f: v71f(0x15602) = CONST 
    0x722: v722(0x1) = CONST 
    0x724: v724(0xa0) = CONST 
    0x726: v726(0x2) = CONST 
    0x728: v728(0x10000000000000000000000000000000000000000) = EXP v726(0x2), v724(0xa0)
    0x729: v729(0xffffffffffffffffffffffffffffffffffffffff) = SUB v728(0x10000000000000000000000000000000000000000), v722(0x1)
    0x72a: v72a(0x4) = CONST 
    0x72c: v72c = CALLDATALOAD v72a(0x4)
    0x72d: v72d = AND v72c, v729(0xffffffffffffffffffffffffffffffffffffffff)
    0x72e: v72e(0x126b) = CONST 
    0x731: v731_0 = CALLPRIVATE v72e(0x126b), v72d, v71f(0x15602)

    Begin block 0x15602
    prev=[0x71e], succ=[]
    =================================
    0x15603: v15603(0x40) = CONST 
    0x15605: v15605 = MLOAD v15603(0x40)
    0x15607: v15607 = ISZERO v731_0
    0x15608: v15608 = ISZERO v15607
    0x1560a: MSTORE v15605, v15608
    0x1560b: v1560b(0x20) = CONST 
    0x1560d: v1560d = ADD v1560b(0x20), v15605
    0x1560e: v1560e(0x40) = CONST 
    0x15610: v15610 = MLOAD v1560e(0x40)
    0x15613: v15613 = SUB v1560d, v15610
    0x15615: RETURN v15610, v15613

}

function 0x732(v732arg0, v732arg1) private {
    Begin block 0x732
    prev=[], succ=[0x741, 0x745]
    =================================
    0x733: v733(0x0) = CONST 
    0x736: v736 = SLOAD v733(0x0)
    0x739: v739(0xff) = CONST 
    0x73b: v73b = AND v739(0xff), v736
    0x73c: v73c = ISZERO v73b
    0x73d: v73d(0x745) = CONST 
    0x740: JUMPI v73d(0x745), v73c

    Begin block 0x741
    prev=[0x732], succ=[]
    =================================
    0x741: v741(0x0) = CONST 
    0x744: REVERT v741(0x0), v741(0x0)

    Begin block 0x745
    prev=[0x732], succ=[0x74d]
    =================================
    0x746: v746(0x74d) = CONST 
    0x749: v749(0xced) = CONST 
    0x74c: v74c_0 = CALLPRIVATE v749(0xced), v746(0x74d)

    Begin block 0x74d
    prev=[0x745], succ=[0x753, 0x757]
    =================================
    0x74e: v74e = ISZERO v74c_0
    0x74f: v74f(0x757) = CONST 
    0x752: JUMPI v74f(0x757), v74e

    Begin block 0x753
    prev=[0x74d], succ=[]
    =================================
    0x753: v753(0x0) = CONST 
    0x756: REVERT v753(0x0), v753(0x0)

    Begin block 0x757
    prev=[0x74d], succ=[0x768, 0x76c]
    =================================
    0x758: v758(0x5) = CONST 
    0x75a: v75a = SLOAD v758(0x5)
    0x75b: v75b(0x100) = CONST 
    0x75f: v75f = DIV v75a, v75b(0x100)
    0x760: v760(0xff) = CONST 
    0x762: v762 = AND v760(0xff), v75f
    0x763: v763 = ISZERO v762
    0x764: v764(0x76c) = CONST 
    0x767: JUMPI v764(0x76c), v763

    Begin block 0x768
    prev=[0x757], succ=[]
    =================================
    0x768: v768(0x0) = CONST 
    0x76b: REVERT v768(0x0), v768(0x0)

    Begin block 0x76c
    prev=[0x757], succ=[0x777, 0x77b]
    =================================
    0x76d: v76d(0xe) = CONST 
    0x76f: v76f = SLOAD v76d(0xe)
    0x770: v770 = TIMESTAMP 
    0x771: v771 = GT v770, v76f
    0x772: v772 = ISZERO v771
    0x773: v773(0x77b) = CONST 
    0x776: JUMPI v773(0x77b), v772

    Begin block 0x777
    prev=[0x76c], succ=[]
    =================================
    0x777: v777(0x0) = CONST 
    0x77a: REVERT v777(0x0), v777(0x0)

    Begin block 0x77b
    prev=[0x76c], succ=[0x784, 0x788]
    =================================
    0x77c: v77c(0x0) = CONST 
    0x77e: v77e = CALLVALUE 
    0x77f: v77f = GT v77e, v77c(0x0)
    0x780: v780(0x788) = CONST 
    0x783: JUMPI v780(0x788), v77f

    Begin block 0x784
    prev=[0x77b], succ=[]
    =================================
    0x784: v784(0x0) = CONST 
    0x787: REVERT v784(0x0), v784(0x0)

    Begin block 0x788
    prev=[0x77b], succ=[0x7ab, 0x7f4]
    =================================
    0x789: v789(0x1) = CONST 
    0x78b: v78b(0xa0) = CONST 
    0x78d: v78d(0x2) = CONST 
    0x78f: v78f(0x10000000000000000000000000000000000000000) = EXP v78d(0x2), v78b(0xa0)
    0x790: v790(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78f(0x10000000000000000000000000000000000000000), v789(0x1)
    0x792: v792 = AND v732arg0, v790(0xffffffffffffffffffffffffffffffffffffffff)
    0x793: v793(0x0) = CONST 
    0x797: MSTORE v793(0x0), v792
    0x798: v798(0x8) = CONST 
    0x79a: v79a(0x20) = CONST 
    0x79c: MSTORE v79a(0x20), v798(0x8)
    0x79d: v79d(0x40) = CONST 
    0x7a0: v7a0 = SHA3 v793(0x0), v79d(0x40)
    0x7a1: v7a1 = SLOAD v7a0
    0x7a2: v7a2(0xff) = CONST 
    0x7a4: v7a4 = AND v7a2(0xff), v7a1
    0x7a5: v7a5 = ISZERO v7a4
    0x7a6: v7a6 = ISZERO v7a5
    0x7a7: v7a7(0x7f4) = CONST 
    0x7aa: JUMPI v7a7(0x7f4), v7a6

    Begin block 0x7ab
    prev=[0x788], succ=[0x7b7, 0x7bb]
    =================================
    0x7ab: v7ab(0x5aa53491) = CONST 
    0x7b0: v7b0 = TIMESTAMP 
    0x7b1: v7b1 = LT v7b0, v7ab(0x5aa53491)
    0x7b2: v7b2 = ISZERO v7b1
    0x7b3: v7b3(0x7bb) = CONST 
    0x7b6: JUMPI v7b3(0x7bb), v7b2

    Begin block 0x7b7
    prev=[0x7ab], succ=[]
    =================================
    0x7b7: v7b7(0x0) = CONST 
    0x7ba: REVERT v7b7(0x0), v7b7(0x0)

    Begin block 0x7bb
    prev=[0x7ab], succ=[0x7e9]
    =================================
    0x7bc: v7bc(0x1) = CONST 
    0x7be: v7be(0xa0) = CONST 
    0x7c0: v7c0(0x2) = CONST 
    0x7c2: v7c2(0x10000000000000000000000000000000000000000) = EXP v7c0(0x2), v7be(0xa0)
    0x7c3: v7c3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7c2(0x10000000000000000000000000000000000000000), v7bc(0x1)
    0x7c5: v7c5 = AND v732arg0, v7c3(0xffffffffffffffffffffffffffffffffffffffff)
    0x7c6: v7c6(0x0) = CONST 
    0x7ca: MSTORE v7c6(0x0), v7c5
    0x7cb: v7cb(0x9) = CONST 
    0x7cd: v7cd(0x20) = CONST 
    0x7cf: MSTORE v7cd(0x20), v7cb(0x9)
    0x7d0: v7d0(0x40) = CONST 
    0x7d3: v7d3 = SHA3 v7c6(0x0), v7d0(0x40)
    0x7d4: v7d4 = SLOAD v7d3
    0x7d5: v7d5(0x72206537f168e50d7) = CONST 
    0x7e0: v7e0(0x7e9) = CONST 
    0x7e4: v7e4 = CALLVALUE 
    0x7e5: v7e5(0x1370) = CONST 
    0x7e8: v7e8_0 = CALLPRIVATE v7e5(0x1370), v7e4, v7d4, v7e0(0x7e9)

    Begin block 0x7e9
    prev=[0x7bb], succ=[0x7f0, 0x7f4]
    =================================
    0x7ea: v7ea = GT v7e8_0, v7d5(0x72206537f168e50d7)
    0x7eb: v7eb = ISZERO v7ea
    0x7ec: v7ec(0x7f4) = CONST 
    0x7ef: JUMPI v7ec(0x7f4), v7eb

    Begin block 0x7f0
    prev=[0x7e9], succ=[]
    =================================
    0x7f0: v7f0(0x0) = CONST 
    0x7f3: REVERT v7f0(0x0), v7f0(0x0)

    Begin block 0x7f4
    prev=[0x788, 0x7e9], succ=[0x7fd]
    =================================
    0x7f5: v7f5(0x7fd) = CONST 
    0x7f8: v7f8 = CALLVALUE 
    0x7f9: v7f9(0xf52) = CONST 
    0x7fc: v7fc_0 = CALLPRIVATE v7f9(0xf52), v7f8, v7f5(0x7fd)

    Begin block 0x7fd
    prev=[0x7f4], succ=[0x817]
    =================================
    0x7fe: v7fe(0xd) = CONST 
    0x800: v800 = SLOAD v7fe(0xd)
    0x804: v804(0x817) = CONST 
    0x808: v808(0x1) = CONST 
    0x80a: v80a(0xa0) = CONST 
    0x80c: v80c(0x2) = CONST 
    0x80e: v80e(0x10000000000000000000000000000000000000000) = EXP v80c(0x2), v80a(0xa0)
    0x80f: v80f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v80e(0x10000000000000000000000000000000000000000), v808(0x1)
    0x810: v810 = AND v80f(0xffffffffffffffffffffffffffffffffffffffff), v800
    0x813: v813(0x1380) = CONST 
    0x816: v816_0 = CALLPRIVATE v813(0x1380), v7fc_0, v732arg0, v810, v804(0x817)

    Begin block 0x817
    prev=[0x7fd], succ=[0x841]
    =================================
    0x819: v819(0x1) = CONST 
    0x81b: v81b(0xa0) = CONST 
    0x81d: v81d(0x2) = CONST 
    0x81f: v81f(0x10000000000000000000000000000000000000000) = EXP v81d(0x2), v81b(0xa0)
    0x820: v820(0xffffffffffffffffffffffffffffffffffffffff) = SUB v81f(0x10000000000000000000000000000000000000000), v819(0x1)
    0x822: v822 = AND v732arg0, v820(0xffffffffffffffffffffffffffffffffffffffff)
    0x823: v823(0x0) = CONST 
    0x827: MSTORE v823(0x0), v822
    0x828: v828(0x9) = CONST 
    0x82a: v82a(0x20) = CONST 
    0x82c: MSTORE v82a(0x20), v828(0x9)
    0x82d: v82d(0x40) = CONST 
    0x830: v830 = SHA3 v823(0x0), v82d(0x40)
    0x831: v831 = SLOAD v830
    0x832: v832(0x841) = CONST 
    0x836: v836 = CALLVALUE 
    0x837: v837(0xffffffff) = CONST 
    0x83c: v83c(0x1370) = CONST 
    0x83f: v83f(0x1370) = AND v83c(0x1370), v837(0xffffffff)
    0x840: v840_0 = CALLPRIVATE v83f(0x1370), v836, v831, v832(0x841)

    Begin block 0x841
    prev=[0x817], succ=[0x86d]
    =================================
    0x842: v842(0x1) = CONST 
    0x844: v844(0xa0) = CONST 
    0x846: v846(0x2) = CONST 
    0x848: v848(0x10000000000000000000000000000000000000000) = EXP v846(0x2), v844(0xa0)
    0x849: v849(0xffffffffffffffffffffffffffffffffffffffff) = SUB v848(0x10000000000000000000000000000000000000000), v842(0x1)
    0x84b: v84b = AND v732arg0, v849(0xffffffffffffffffffffffffffffffffffffffff)
    0x84c: v84c(0x0) = CONST 
    0x850: MSTORE v84c(0x0), v84b
    0x851: v851(0x9) = CONST 
    0x853: v853(0x20) = CONST 
    0x855: MSTORE v853(0x20), v851(0x9)
    0x856: v856(0x40) = CONST 
    0x859: v859 = SHA3 v84c(0x0), v856(0x40)
    0x85a: SSTORE v859, v840_0
    0x85b: v85b(0x7) = CONST 
    0x85d: v85d = SLOAD v85b(0x7)
    0x85e: v85e(0x86d) = CONST 
    0x862: v862 = CALLVALUE 
    0x863: v863(0xffffffff) = CONST 
    0x868: v868(0x1370) = CONST 
    0x86b: v86b(0x1370) = AND v868(0x1370), v863(0xffffffff)
    0x86c: v86c_0 = CALLPRIVATE v86b(0x1370), v862, v85d, v85e(0x86d)

    Begin block 0x86d
    prev=[0x841], succ=[0x885, 0x889]
    =================================
    0x86e: v86e(0x7) = CONST 
    0x872: SSTORE v86e(0x7), v86c_0
    0x873: v873(0x11d50fd0bdb863ca1af) = CONST 
    0x87f: v87f = GT v86c_0, v873(0x11d50fd0bdb863ca1af)
    0x880: v880 = ISZERO v87f
    0x881: v881(0x889) = CONST 
    0x884: JUMPI v881(0x889), v880

    Begin block 0x885
    prev=[0x86d], succ=[]
    =================================
    0x885: v885(0x0) = CONST 
    0x888: REVERT v885(0x0), v885(0x0)

    Begin block 0x889
    prev=[0x86d], succ=[]
    =================================
    0x88b: v88b(0x1) = CONST 
    0x891: RETURNPRIVATE v732arg1, v88b(0x1)

}

function 0x892(v892arg0) private {
    Begin block 0x892
    prev=[], succ=[0x8e2, 0x15635]
    =================================
    0x893: v893(0xa) = CONST 
    0x896: v896 = SLOAD v893(0xa)
    0x897: v897(0x1) = CONST 
    0x89a: v89a(0x1) = CONST 
    0x89c: v89c = AND v89a(0x1), v896
    0x89d: v89d = ISZERO v89c
    0x89e: v89e(0x100) = CONST 
    0x8a1: v8a1 = MUL v89e(0x100), v89d
    0x8a2: v8a2 = SUB v8a1, v897(0x1)
    0x8a3: v8a3 = AND v8a2, v896
    0x8a4: v8a4(0x2) = CONST 
    0x8a7: v8a7 = DIV v8a3, v8a4(0x2)
    0x8a9: v8a9(0x1f) = CONST 
    0x8ab: v8ab = ADD v8a9(0x1f), v8a7
    0x8ac: v8ac(0x20) = CONST 
    0x8b0: v8b0 = DIV v8ab, v8ac(0x20)
    0x8b1: v8b1 = MUL v8b0, v8ac(0x20)
    0x8b2: v8b2(0x20) = CONST 
    0x8b4: v8b4 = ADD v8b2(0x20), v8b1
    0x8b5: v8b5(0x40) = CONST 
    0x8b7: v8b7 = MLOAD v8b5(0x40)
    0x8ba: v8ba = ADD v8b7, v8b4
    0x8bb: v8bb(0x40) = CONST 
    0x8bd: MSTORE v8bb(0x40), v8ba
    0x8c4: MSTORE v8b7, v8a7
    0x8c5: v8c5(0x20) = CONST 
    0x8c7: v8c7 = ADD v8c5(0x20), v8b7
    0x8ca: v8ca = SLOAD v893(0xa)
    0x8cb: v8cb(0x1) = CONST 
    0x8ce: v8ce(0x1) = CONST 
    0x8d0: v8d0 = AND v8ce(0x1), v8ca
    0x8d1: v8d1 = ISZERO v8d0
    0x8d2: v8d2(0x100) = CONST 
    0x8d5: v8d5 = MUL v8d2(0x100), v8d1
    0x8d6: v8d6 = SUB v8d5, v8cb(0x1)
    0x8d7: v8d7 = AND v8d6, v8ca
    0x8d8: v8d8(0x2) = CONST 
    0x8db: v8db = DIV v8d7, v8d8(0x2)
    0x8dd: v8dd = ISZERO v8db
    0x8de: v8de(0x15635) = CONST 
    0x8e1: JUMPI v8de(0x15635), v8dd

    Begin block 0x8e2
    prev=[0x892], succ=[0x8ea, 0x8fd0x892]
    =================================
    0x8e3: v8e3(0x1f) = CONST 
    0x8e5: v8e5 = LT v8e3(0x1f), v8db
    0x8e6: v8e6(0x8fd) = CONST 
    0x8e9: JUMPI v8e6(0x8fd), v8e5

    Begin block 0x8ea
    prev=[0x8e2], succ=[0x1565c]
    =================================
    0x8ea: v8ea(0x100) = CONST 
    0x8ef: v8ef = SLOAD v893(0xa)
    0x8f0: v8f0 = DIV v8ef, v8ea(0x100)
    0x8f1: v8f1 = MUL v8f0, v8ea(0x100)
    0x8f3: MSTORE v8c7, v8f1
    0x8f5: v8f5(0x20) = CONST 
    0x8f7: v8f7 = ADD v8f5(0x20), v8c7
    0x8f9: v8f9(0x1565c) = CONST 
    0x8fc: JUMP v8f9(0x1565c)

    Begin block 0x1565c
    prev=[0x8ea], succ=[]
    =================================
    0x15663: RETURNPRIVATE v892arg0, v8b7, v892arg0

    Begin block 0x8fd0x892
    prev=[0x8e2], succ=[0x90b0x892]
    =================================
    0x8ff0x892: v8928ff = ADD v8c7, v8db
    0x9020x892: v892902(0x0) = CONST 
    0x9040x892: MSTORE v892902(0x0), v893(0xa)
    0x9050x892: v892905(0x20) = CONST 
    0x9070x892: v892907(0x0) = CONST 
    0x9090x892: v892909 = SHA3 v892907(0x0), v892905(0x20)
    0x40540x892: v8924054(0x90b) = CONST 
    0x40740x892: JUMP v8924054(0x90b)

    Begin block 0x90b0x892
    prev=[0x8fd0x892, 0x90b0x892], succ=[0x90b0x892, 0x91f0x892]
    =================================
    0x90b0x892_0x0: v90b892_0 = PHI v8c7, v892917
    0x90b0x892_0x1: v90b892_1 = PHI v892913, v892909
    0x90d0x892: v89290d = SLOAD v90b892_1
    0x90f0x892: MSTORE v90b892_0, v89290d
    0x9110x892: v892911(0x1) = CONST 
    0x9130x892: v892913 = ADD v892911(0x1), v90b892_1
    0x9150x892: v892915(0x20) = CONST 
    0x9170x892: v892917 = ADD v892915(0x20), v90b892_0
    0x91a0x892: v89291a = GT v8928ff, v892917
    0x91b0x892: v89291b(0x90b) = CONST 
    0x91e0x892: JUMPI v89291b(0x90b), v89291a

    Begin block 0x91f0x892
    prev=[0x90b0x892], succ=[0x159790x892]
    =================================
    0x9210x892: v892921 = SUB v892917, v8928ff
    0x9220x892: v892922(0x1f) = CONST 
    0x9240x892: v892924 = AND v892922(0x1f), v892921
    0x9260x892: v892926 = ADD v8928ff, v892924
    0x4a540x892: v8924a54(0x15979) = CONST 
    0x4a740x892: JUMP v8924a54(0x15979)

    Begin block 0x159790x892
    prev=[0x91f0x892], succ=[]
    =================================
    0x159800x892: RETURNPRIVATE v892arg0, v8b7, v892arg0

    Begin block 0x15635
    prev=[0x892], succ=[]
    =================================
    0x1563c: RETURNPRIVATE v892arg0, v8b7, v892arg0

}

function 0x930(v930arg0, v930arg1, v930arg2) private {
    Begin block 0x930
    prev=[], succ=[0x93d, 0x941]
    =================================
    0x931: v931(0x0) = CONST 
    0x934: v934 = SLOAD v931(0x0)
    0x935: v935(0xff) = CONST 
    0x937: v937 = AND v935(0xff), v934
    0x938: v938 = ISZERO v937
    0x939: v939(0x941) = CONST 
    0x93c: JUMPI v939(0x941), v938

    Begin block 0x93d
    prev=[0x930], succ=[]
    =================================
    0x93d: v93d(0x0) = CONST 
    0x940: REVERT v93d(0x0), v93d(0x0)

    Begin block 0x941
    prev=[0x930], succ=[0x953, 0x957]
    =================================
    0x942: v942(0x5) = CONST 
    0x944: v944 = SLOAD v942(0x5)
    0x945: v945(0x100) = CONST 
    0x949: v949 = DIV v944, v945(0x100)
    0x94a: v94a(0xff) = CONST 
    0x94c: v94c = AND v94a(0xff), v949
    0x94d: v94d = ISZERO v94c
    0x94e: v94e = ISZERO v94d
    0x94f: v94f(0x957) = CONST 
    0x952: JUMPI v94f(0x957), v94e

    Begin block 0x953
    prev=[0x941], succ=[]
    =================================
    0x953: v953(0x0) = CONST 
    0x956: REVERT v953(0x0), v953(0x0)

    Begin block 0x957
    prev=[0x941], succ=[0x147d]
    =================================
    0x958: v958(0x961) = CONST 
    0x95d: v95d(0x147d) = CONST 
    0x960: JUMP v95d(0x147d)

    Begin block 0x147d
    prev=[0x957], succ=[0x961]
    =================================
    0x147e: v147e(0x1) = CONST 
    0x1480: v1480(0xa0) = CONST 
    0x1482: v1482(0x2) = CONST 
    0x1484: v1484(0x10000000000000000000000000000000000000000) = EXP v1482(0x2), v1480(0xa0)
    0x1485: v1485(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1484(0x10000000000000000000000000000000000000000), v147e(0x1)
    0x1486: v1486 = CALLER 
    0x1488: v1488 = AND v1485(0xffffffffffffffffffffffffffffffffffffffff), v1486
    0x1489: v1489(0x0) = CONST 
    0x148d: MSTORE v1489(0x0), v1488
    0x148e: v148e(0x4) = CONST 
    0x1490: v1490(0x20) = CONST 
    0x1494: MSTORE v1490(0x20), v148e(0x4)
    0x1495: v1495(0x40) = CONST 
    0x1499: v1499 = SHA3 v1489(0x0), v1495(0x40)
    0x149c: v149c = AND v930arg1, v1485(0xffffffffffffffffffffffffffffffffffffffff)
    0x149f: MSTORE v1489(0x0), v149c
    0x14a3: MSTORE v1490(0x20), v1499
    0x14a6: v14a6 = SHA3 v1489(0x0), v1495(0x40)
    0x14a9: SSTORE v14a6, v930arg0
    0x14ae: v14ae(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x14d2: v14d2 = MLOAD v1495(0x40)
    0x14d5: MSTORE v14d2, v930arg0
    0x14d6: v14d6(0x20) = CONST 
    0x14d8: v14d8 = ADD v14d6(0x20), v14d2
    0x14d9: v14d9(0x40) = CONST 
    0x14db: v14db = MLOAD v14d9(0x40)
    0x14de: v14de = SUB v14d8, v14db
    0x14e0: LOG3 v14db, v14de, v14ae(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1488, v149c
    0x14e2: v14e2(0x1) = CONST 
    0x14e8: JUMP v958(0x961)

    Begin block 0x961
    prev=[0x147d], succ=[0x159a0]
    =================================
    0x963: v963(0x1) = CONST 
    0x5454: v5454(0x159a0) = CONST 
    0x5474: JUMP v5454(0x159a0)

    Begin block 0x159a0
    prev=[0x961], succ=[]
    =================================
    0x159a5: RETURNPRIVATE v930arg2, v963(0x1)

}

function 0xcc7(vcc7arg0) private {
    Begin block 0xcc7
    prev=[], succ=[0xcd1]
    =================================
    0xcc8: vcc8(0x0) = CONST 
    0xcca: vcca(0xcd1) = CONST 
    0xccd: vccd(0xced) = CONST 
    0xcd0: vcd0_0 = CALLPRIVATE vccd(0xced), vcca(0xcd1)

    Begin block 0xcd1
    prev=[0xcc7], succ=[0xcd9, 0x15683]
    =================================
    0xcd2: vcd2 = ISZERO vcd0_0
    0xcd4: vcd4 = ISZERO vcd2
    0xcd5: vcd5(0x15683) = CONST 
    0xcd8: JUMPI vcd5(0x15683), vcd4

    Begin block 0xcd9
    prev=[0xcd1], succ=[0x159c5]
    =================================
    0xcda: vcda(0x7) = CONST 
    0xcdc: vcdc = SLOAD vcda(0x7)
    0xcdd: vcdd(0x95968385b35e5) = CONST 
    0xce6: vce6 = LT vcdc, vcdd(0x95968385b35e5)
    0xce7: vce7 = ISZERO vce6
    0x6854: v6854(0x159c5) = CONST 
    0x6874: JUMP v6854(0x159c5)

    Begin block 0x159c5
    prev=[0xcd9], succ=[]
    =================================
    0x159c9: RETURNPRIVATE vcc7arg0, vce7

    Begin block 0x15683
    prev=[0xcd1], succ=[]
    =================================
    0x15687: RETURNPRIVATE vcc7arg0, vcd2

}

function 0xced(vcedarg0) private {
    Begin block 0xced
    prev=[], succ=[0xcfd, 0x156a7]
    =================================
    0xcee: vcee(0x5) = CONST 
    0xcf0: vcf0 = SLOAD vcee(0x5)
    0xcf1: vcf1(0x0) = CONST 
    0xcf4: vcf4(0xff) = CONST 
    0xcf6: vcf6 = AND vcf4(0xff), vcf0
    0xcf7: vcf7 = ISZERO vcf6
    0xcf9: vcf9(0x156a7) = CONST 
    0xcfc: JUMPI vcf9(0x156a7), vcf7

    Begin block 0xcfd
    prev=[0xced], succ=[0xd09, 0x156cb]
    =================================
    0xcfe: vcfe(0xe) = CONST 
    0xd00: vd00 = SLOAD vcfe(0xe)
    0xd01: vd01 = TIMESTAMP 
    0xd02: vd02 = GT vd01, vd00
    0xd04: vd04 = ISZERO vd02
    0xd05: vd05(0x156cb) = CONST 
    0xd08: JUMPI vd05(0x156cb), vd04

    Begin block 0xd09
    prev=[0xcfd], succ=[]
    =================================
    0xd0b: vd0b(0x7) = CONST 
    0xd0d: vd0d = SLOAD vd0b(0x7)
    0xd0e: vd0e(0x95968385b35e5) = CONST 
    0xd17: vd17 = LT vd0d, vd0e(0x95968385b35e5)
    0xd19: RETURNPRIVATE vcedarg0, vd17

    Begin block 0x156cb
    prev=[0xcfd], succ=[]
    =================================
    0x156cf: RETURNPRIVATE vcedarg0, vd02

    Begin block 0x156a7
    prev=[0xced], succ=[]
    =================================
    0x156ab: RETURNPRIVATE vcedarg0, vcf7

}

function 0xea8(vea8arg0, vea8arg1) private {
    Begin block 0xea8
    prev=[], succ=[0x15737]
    =================================
    0xea9: vea9(0x0) = CONST 
    0xeab: veab(0x15712) = CONST 
    0xeae: veae(0xde0b6b3a7640000) = CONST 
    0xeb7: veb7(0x15737) = CONST 
    0xeba: veba(0x17c) = CONST 
    0xebe: vebe(0xffffffff) = CONST 
    0xec3: vec3(0x1587) = CONST 
    0xec6: vec6(0x1587) = AND vec3(0x1587), vebe(0xffffffff)
    0xec7: vec7_0 = CALLPRIVATE vec6(0x1587), vea8arg0, veba(0x17c), veb7(0x15737)

    Begin block 0x15737
    prev=[0xea8], succ=[0x15712]
    =================================
    0x15739: v15739(0xffffffff) = CONST 
    0x1573e: v1573e(0x15ac) = CONST 
    0x15741: v15741(0x15ac) = AND v1573e(0x15ac), v15739(0xffffffff)
    0x15742: v15742_0 = CALLPRIVATE v15741(0x15ac), veae(0xde0b6b3a7640000), vec7_0, veab(0x15712)

    Begin block 0x15712
    prev=[0x15737], succ=[]
    =================================
    0x15717: RETURNPRIVATE vea8arg1, v15742_0

}

function 0xed4(ved4arg0) private {
    Begin block 0xed4
    prev=[], succ=[0xf24, 0x15762]
    =================================
    0xed5: ved5(0xb) = CONST 
    0xed8: ved8 = SLOAD ved5(0xb)
    0xed9: ved9(0x1) = CONST 
    0xedc: vedc(0x1) = CONST 
    0xede: vede = AND vedc(0x1), ved8
    0xedf: vedf = ISZERO vede
    0xee0: vee0(0x100) = CONST 
    0xee3: vee3 = MUL vee0(0x100), vedf
    0xee4: vee4 = SUB vee3, ved9(0x1)
    0xee5: vee5 = AND vee4, ved8
    0xee6: vee6(0x2) = CONST 
    0xee9: vee9 = DIV vee5, vee6(0x2)
    0xeeb: veeb(0x1f) = CONST 
    0xeed: veed = ADD veeb(0x1f), vee9
    0xeee: veee(0x20) = CONST 
    0xef2: vef2 = DIV veed, veee(0x20)
    0xef3: vef3 = MUL vef2, veee(0x20)
    0xef4: vef4(0x20) = CONST 
    0xef6: vef6 = ADD vef4(0x20), vef3
    0xef7: vef7(0x40) = CONST 
    0xef9: vef9 = MLOAD vef7(0x40)
    0xefc: vefc = ADD vef9, vef6
    0xefd: vefd(0x40) = CONST 
    0xeff: MSTORE vefd(0x40), vefc
    0xf06: MSTORE vef9, vee9
    0xf07: vf07(0x20) = CONST 
    0xf09: vf09 = ADD vf07(0x20), vef9
    0xf0c: vf0c = SLOAD ved5(0xb)
    0xf0d: vf0d(0x1) = CONST 
    0xf10: vf10(0x1) = CONST 
    0xf12: vf12 = AND vf10(0x1), vf0c
    0xf13: vf13 = ISZERO vf12
    0xf14: vf14(0x100) = CONST 
    0xf17: vf17 = MUL vf14(0x100), vf13
    0xf18: vf18 = SUB vf17, vf0d(0x1)
    0xf19: vf19 = AND vf18, vf0c
    0xf1a: vf1a(0x2) = CONST 
    0xf1d: vf1d = DIV vf19, vf1a(0x2)
    0xf1f: vf1f = ISZERO vf1d
    0xf20: vf20(0x15762) = CONST 
    0xf23: JUMPI vf20(0x15762), vf1f

    Begin block 0xf24
    prev=[0xed4], succ=[0xf2c, 0x8fd0xed4]
    =================================
    0xf25: vf25(0x1f) = CONST 
    0xf27: vf27 = LT vf25(0x1f), vf1d
    0xf28: vf28(0x8fd) = CONST 
    0xf2b: JUMPI vf28(0x8fd), vf27

    Begin block 0xf2c
    prev=[0xf24], succ=[0x15789]
    =================================
    0xf2c: vf2c(0x100) = CONST 
    0xf31: vf31 = SLOAD ved5(0xb)
    0xf32: vf32 = DIV vf31, vf2c(0x100)
    0xf33: vf33 = MUL vf32, vf2c(0x100)
    0xf35: MSTORE vf09, vf33
    0xf37: vf37(0x20) = CONST 
    0xf39: vf39 = ADD vf37(0x20), vf09
    0xf3b: vf3b(0x15789) = CONST 
    0xf3e: JUMP vf3b(0x15789)

    Begin block 0x15789
    prev=[0xf2c], succ=[]
    =================================
    0x15790: RETURNPRIVATE ved4arg0, vef9, ved4arg0

    Begin block 0x8fd0xed4
    prev=[0xf24], succ=[0x90b0xed4]
    =================================
    0x8ff0xed4: ved48ff = ADD vf09, vf1d
    0x9020xed4: ved4902(0x0) = CONST 
    0x9040xed4: MSTORE ved4902(0x0), ved5(0xb)
    0x9050xed4: ved4905(0x20) = CONST 
    0x9070xed4: ved4907(0x0) = CONST 
    0x9090xed4: ved4909 = SHA3 ved4907(0x0), ved4905(0x20)
    0x40540xed4: ved44054(0x90b) = CONST 
    0x40740xed4: JUMP ved44054(0x90b)

    Begin block 0x90b0xed4
    prev=[0x90b0xed4, 0x8fd0xed4], succ=[0x91f0xed4, 0x90b0xed4]
    =================================
    0x90b0xed4_0x0: v90bed4_0 = PHI vf09, ved4917
    0x90b0xed4_0x1: v90bed4_1 = PHI ved4913, ved4909
    0x90d0xed4: ved490d = SLOAD v90bed4_1
    0x90f0xed4: MSTORE v90bed4_0, ved490d
    0x9110xed4: ved4911(0x1) = CONST 
    0x9130xed4: ved4913 = ADD ved4911(0x1), v90bed4_1
    0x9150xed4: ved4915(0x20) = CONST 
    0x9170xed4: ved4917 = ADD ved4915(0x20), v90bed4_0
    0x91a0xed4: ved491a = GT ved48ff, ved4917
    0x91b0xed4: ved491b(0x90b) = CONST 
    0x91e0xed4: JUMPI ved491b(0x90b), ved491a

    Begin block 0x91f0xed4
    prev=[0x90b0xed4], succ=[0x159790xed4]
    =================================
    0x9210xed4: ved4921 = SUB ved4917, ved48ff
    0x9220xed4: ved4922(0x1f) = CONST 
    0x9240xed4: ved4924 = AND ved4922(0x1f), ved4921
    0x9260xed4: ved4926 = ADD ved48ff, ved4924
    0x4a540xed4: ved44a54(0x15979) = CONST 
    0x4a740xed4: JUMP ved44a54(0x15979)

    Begin block 0x159790xed4
    prev=[0x91f0xed4], succ=[]
    =================================
    0x159800xed4: RETURNPRIVATE ved4arg0, vef9, ved4arg0

    Begin block 0x15762
    prev=[0xed4], succ=[]
    =================================
    0x15769: RETURNPRIVATE ved4arg0, vef9, ved4arg0

}

function 0xf52(vf52arg0, vf52arg1) private {
    Begin block 0xf52
    prev=[], succ=[0xf60]
    =================================
    0xf53: vf53(0x0) = CONST 
    0xf56: vf56(0x0) = CONST 
    0xf58: vf58(0xf60) = CONST 
    0xf5c: vf5c(0xea8) = CONST 
    0xf5f: vf5f_0 = CALLPRIVATE vf5c(0xea8), vf52arg0, vf58(0xf60)

    Begin block 0xf60
    prev=[0xf52], succ=[0xf81]
    =================================
    0xf63: vf63(0x0) = CONST 
    0xf67: vf67(0x157d3) = CONST 
    0xf6a: vf6a(0x64) = CONST 
    0xf6c: vf6c(0x157fa) = CONST 
    0xf70: vf70(0xf81) = CONST 
    0xf74: vf74(0x2f8) = CONST 
    0xf77: vf77(0xffffffff) = CONST 
    0xf7c: vf7c(0x1587) = CONST 
    0xf7f: vf7f(0x1587) = AND vf7c(0x1587), vf77(0xffffffff)
    0xf80: vf80_0 = CALLPRIVATE vf7f(0x1587), vf74(0x2f8), vf52arg0, vf70(0xf81)

    Begin block 0xf81
    prev=[0xf60], succ=[0x157fa]
    =================================
    0xf83: vf83(0xffffffff) = CONST 
    0xf88: vf88(0x1587) = CONST 
    0xf8b: vf8b(0x1587) = AND vf88(0x1587), vf83(0xffffffff)
    0xf8c: vf8c_0 = CALLPRIVATE vf8b(0x1587), vf6a(0x64), vf80_0, vf6c(0x157fa)

    Begin block 0x157fa
    prev=[0xf81], succ=[0x157d3]
    =================================
    0x157fc: v157fc(0xffffffff) = CONST 
    0x15801: v15801(0x15ac) = CONST 
    0x15804: v15804(0x15ac) = AND v15801(0x15ac), v157fc(0xffffffff)
    0x15805: v15805_0 = CALLPRIVATE v15804(0x15ac), vf6a(0x64), vf8c_0, vf67(0x157d3)

    Begin block 0x157d3
    prev=[0x157fa], succ=[]
    =================================
    0x157da: RETURNPRIVATE vf52arg1, v15805_0

}

