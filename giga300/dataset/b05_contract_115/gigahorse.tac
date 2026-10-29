// ---- Gigahorse recovered facts ----
// Contract: b05_contract_115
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
    prev=[], succ=[0xd, 0x5b49e]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x3d49e: v3d49e(0x5b49e) = CONST 
    0x3d4be: JUMPI v3d49e(0x5b49e), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x5be9e]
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
    0x3de9e: v3de9e(0x5be9e) = CONST 
    0x3debe: JUMPI v3de9e(0x5be9e), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x5c89e]
    =================================
    0x28: v28(0x95ea7b3) = CONST 
    0x2d: v2d = EQ v28(0x95ea7b3), v1b
    0x3e89e: v3e89e(0x5c89e) = CONST 
    0x3e8be: JUMPI v3e89e(0x5c89e), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x5d29e]
    =================================
    0x33: v33(0x18160ddd) = CONST 
    0x38: v38 = EQ v33(0x18160ddd), v1b
    0x3f29e: v3f29e(0x5d29e) = CONST 
    0x3f2be: JUMPI v3f29e(0x5d29e), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x5dc9e]
    =================================
    0x3e: v3e(0x23b872dd) = CONST 
    0x43: v43 = EQ v3e(0x23b872dd), v1b
    0x3fc9e: v3fc9e(0x5dc9e) = CONST 
    0x3fcbe: JUMPI v3fc9e(0x5dc9e), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x5e69e]
    =================================
    0x49: v49(0x313ce567) = CONST 
    0x4e: v4e = EQ v49(0x313ce567), v1b
    0x4069e: v4069e(0x5e69e) = CONST 
    0x406be: JUMPI v4069e(0x5e69e), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x5f09e]
    =================================
    0x54: v54(0x35a063b4) = CONST 
    0x59: v59 = EQ v54(0x35a063b4), v1b
    0x4109e: v4109e(0x5f09e) = CONST 
    0x410be: JUMPI v4109e(0x5f09e), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x5fa9e]
    =================================
    0x5f: v5f(0x372c6533) = CONST 
    0x64: v64 = EQ v5f(0x372c6533), v1b
    0x41a9e: v41a9e(0x5fa9e) = CONST 
    0x41abe: JUMPI v41a9e(0x5fa9e), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x6049e]
    =================================
    0x6a: v6a(0x39f95e63) = CONST 
    0x6f: v6f = EQ v6a(0x39f95e63), v1b
    0x4249e: v4249e(0x6049e) = CONST 
    0x424be: JUMPI v4249e(0x6049e), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x60e9e]
    =================================
    0x75: v75(0x43dbb2de) = CONST 
    0x7a: v7a = EQ v75(0x43dbb2de), v1b
    0x42e9e: v42e9e(0x60e9e) = CONST 
    0x42ebe: JUMPI v42e9e(0x60e9e), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x6189e]
    =================================
    0x80: v80(0x4449307b) = CONST 
    0x85: v85 = EQ v80(0x4449307b), v1b
    0x4389e: v4389e(0x6189e) = CONST 
    0x438be: JUMPI v4389e(0x6189e), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x6229e]
    =================================
    0x8b: v8b(0x4a5dddd2) = CONST 
    0x90: v90 = EQ v8b(0x4a5dddd2), v1b
    0x4429e: v4429e(0x6229e) = CONST 
    0x442be: JUMPI v4429e(0x6229e), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x62c9e]
    =================================
    0x96: v96(0x545599ff) = CONST 
    0x9b: v9b = EQ v96(0x545599ff), v1b
    0x44c9e: v44c9e(0x62c9e) = CONST 
    0x44cbe: JUMPI v44c9e(0x62c9e), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x6369e]
    =================================
    0xa1: va1(0x63981b33) = CONST 
    0xa6: va6 = EQ va1(0x63981b33), v1b
    0x4569e: v4569e(0x6369e) = CONST 
    0x456be: JUMPI v4569e(0x6369e), va6

    Begin block 0xab
    prev=[0xa0], succ=[0xb6, 0x6409e]
    =================================
    0xac: vac(0x664a1ad6) = CONST 
    0xb1: vb1 = EQ vac(0x664a1ad6), v1b
    0x4609e: v4609e(0x6409e) = CONST 
    0x460be: JUMPI v4609e(0x6409e), vb1

    Begin block 0xb6
    prev=[0xab], succ=[0xc1, 0x64a9e]
    =================================
    0xb7: vb7(0x67de81e8) = CONST 
    0xbc: vbc = EQ vb7(0x67de81e8), v1b
    0x46a9e: v46a9e(0x64a9e) = CONST 
    0x46abe: JUMPI v46a9e(0x64a9e), vbc

    Begin block 0xc1
    prev=[0xb6], succ=[0xcc, 0x6549e]
    =================================
    0xc2: vc2(0x6e62de19) = CONST 
    0xc7: vc7 = EQ vc2(0x6e62de19), v1b
    0x4749e: v4749e(0x6549e) = CONST 
    0x474be: JUMPI v4749e(0x6549e), vc7

    Begin block 0xcc
    prev=[0xc1], succ=[0xd7, 0x65e9e]
    =================================
    0xcd: vcd(0x6eabcd69) = CONST 
    0xd2: vd2 = EQ vcd(0x6eabcd69), v1b
    0x47e9e: v47e9e(0x65e9e) = CONST 
    0x47ebe: JUMPI v47e9e(0x65e9e), vd2

    Begin block 0xd7
    prev=[0xcc], succ=[0xe2, 0x6689e]
    =================================
    0xd8: vd8(0x70a08231) = CONST 
    0xdd: vdd = EQ vd8(0x70a08231), v1b
    0x4889e: v4889e(0x6689e) = CONST 
    0x488be: JUMPI v4889e(0x6689e), vdd

    Begin block 0xe2
    prev=[0xd7], succ=[0xed, 0x6729e]
    =================================
    0xe3: ve3(0x71140942) = CONST 
    0xe8: ve8 = EQ ve3(0x71140942), v1b
    0x4929e: v4929e(0x6729e) = CONST 
    0x492be: JUMPI v4929e(0x6729e), ve8

    Begin block 0xed
    prev=[0xe2], succ=[0xf8, 0x67c9e]
    =================================
    0xee: vee(0x79099e15) = CONST 
    0xf3: vf3 = EQ vee(0x79099e15), v1b
    0x49c9e: v49c9e(0x67c9e) = CONST 
    0x49cbe: JUMPI v49c9e(0x67c9e), vf3

    Begin block 0xf8
    prev=[0xed], succ=[0x103, 0x6869e]
    =================================
    0xf9: vf9(0x79ba5097) = CONST 
    0xfe: vfe = EQ vf9(0x79ba5097), v1b
    0x4a69e: v4a69e(0x6869e) = CONST 
    0x4a6be: JUMPI v4a69e(0x6869e), vfe

    Begin block 0x103
    prev=[0xf8], succ=[0x10e, 0x6909e]
    =================================
    0x104: v104(0x7af327a0) = CONST 
    0x109: v109 = EQ v104(0x7af327a0), v1b
    0x4b09e: v4b09e(0x6909e) = CONST 
    0x4b0be: JUMPI v4b09e(0x6909e), v109

    Begin block 0x10e
    prev=[0x103], succ=[0x119, 0x69a9e]
    =================================
    0x10f: v10f(0x83197ef0) = CONST 
    0x114: v114 = EQ v10f(0x83197ef0), v1b
    0x4ba9e: v4ba9e(0x69a9e) = CONST 
    0x4babe: JUMPI v4ba9e(0x69a9e), v114

    Begin block 0x119
    prev=[0x10e], succ=[0x124, 0x6a49e]
    =================================
    0x11a: v11a(0x835fa3ac) = CONST 
    0x11f: v11f = EQ v11a(0x835fa3ac), v1b
    0x4c49e: v4c49e(0x6a49e) = CONST 
    0x4c4be: JUMPI v4c49e(0x6a49e), v11f

    Begin block 0x124
    prev=[0x119], succ=[0x12f, 0x6ae9e]
    =================================
    0x125: v125(0x8bace235) = CONST 
    0x12a: v12a = EQ v125(0x8bace235), v1b
    0x4ce9e: v4ce9e(0x6ae9e) = CONST 
    0x4cebe: JUMPI v4ce9e(0x6ae9e), v12a

    Begin block 0x12f
    prev=[0x124], succ=[0x13a, 0x6b89e]
    =================================
    0x130: v130(0x8da5cb5b) = CONST 
    0x135: v135 = EQ v130(0x8da5cb5b), v1b
    0x4d89e: v4d89e(0x6b89e) = CONST 
    0x4d8be: JUMPI v4d89e(0x6b89e), v135

    Begin block 0x13a
    prev=[0x12f], succ=[0x145, 0x6c29e]
    =================================
    0x13b: v13b(0x946d1480) = CONST 
    0x140: v140 = EQ v13b(0x946d1480), v1b
    0x4e29e: v4e29e(0x6c29e) = CONST 
    0x4e2be: JUMPI v4e29e(0x6c29e), v140

    Begin block 0x145
    prev=[0x13a], succ=[0x150, 0x6cc9e]
    =================================
    0x146: v146(0x95d89b41) = CONST 
    0x14b: v14b = EQ v146(0x95d89b41), v1b
    0x4ec9e: v4ec9e(0x6cc9e) = CONST 
    0x4ecbe: JUMPI v4ec9e(0x6cc9e), v14b

    Begin block 0x150
    prev=[0x145], succ=[0x15b, 0x6d69e]
    =================================
    0x151: v151(0x9c70b899) = CONST 
    0x156: v156 = EQ v151(0x9c70b899), v1b
    0x4f69e: v4f69e(0x6d69e) = CONST 
    0x4f6be: JUMPI v4f69e(0x6d69e), v156

    Begin block 0x15b
    prev=[0x150], succ=[0x166, 0x6e09e]
    =================================
    0x15c: v15c(0xa4c89322) = CONST 
    0x161: v161 = EQ v15c(0xa4c89322), v1b
    0x5009e: v5009e(0x6e09e) = CONST 
    0x500be: JUMPI v5009e(0x6e09e), v161

    Begin block 0x166
    prev=[0x15b], succ=[0x171, 0x6ea9e]
    =================================
    0x167: v167(0xa6f9dae1) = CONST 
    0x16c: v16c = EQ v167(0xa6f9dae1), v1b
    0x50a9e: v50a9e(0x6ea9e) = CONST 
    0x50abe: JUMPI v50a9e(0x6ea9e), v16c

    Begin block 0x171
    prev=[0x166], succ=[0x17c, 0x6f49e]
    =================================
    0x172: v172(0xa82776dd) = CONST 
    0x177: v177 = EQ v172(0xa82776dd), v1b
    0x5149e: v5149e(0x6f49e) = CONST 
    0x514be: JUMPI v5149e(0x6f49e), v177

    Begin block 0x17c
    prev=[0x171], succ=[0x187, 0x6fe9e]
    =================================
    0x17d: v17d(0xa9059cbb) = CONST 
    0x182: v182 = EQ v17d(0xa9059cbb), v1b
    0x51e9e: v51e9e(0x6fe9e) = CONST 
    0x51ebe: JUMPI v51e9e(0x6fe9e), v182

    Begin block 0x187
    prev=[0x17c], succ=[0x192, 0x7089e]
    =================================
    0x188: v188(0xb4495b7d) = CONST 
    0x18d: v18d = EQ v188(0xb4495b7d), v1b
    0x5289e: v5289e(0x7089e) = CONST 
    0x528be: JUMPI v5289e(0x7089e), v18d

    Begin block 0x192
    prev=[0x187], succ=[0x19d, 0x7129e]
    =================================
    0x193: v193(0xb9408373) = CONST 
    0x198: v198 = EQ v193(0xb9408373), v1b
    0x5329e: v5329e(0x7129e) = CONST 
    0x532be: JUMPI v5329e(0x7129e), v198

    Begin block 0x19d
    prev=[0x192], succ=[0x1a8, 0x71c9e]
    =================================
    0x19e: v19e(0xbc6e6604) = CONST 
    0x1a3: v1a3 = EQ v19e(0xbc6e6604), v1b
    0x53c9e: v53c9e(0x71c9e) = CONST 
    0x53cbe: JUMPI v53c9e(0x71c9e), v1a3

    Begin block 0x1a8
    prev=[0x19d], succ=[0x1b3, 0x7269e]
    =================================
    0x1a9: v1a9(0xbcecf667) = CONST 
    0x1ae: v1ae = EQ v1a9(0xbcecf667), v1b
    0x5469e: v5469e(0x7269e) = CONST 
    0x546be: JUMPI v5469e(0x7269e), v1ae

    Begin block 0x1b3
    prev=[0x1a8], succ=[0x1be, 0x7309e]
    =================================
    0x1b4: v1b4(0xcd72ab69) = CONST 
    0x1b9: v1b9 = EQ v1b4(0xcd72ab69), v1b
    0x5509e: v5509e(0x7309e) = CONST 
    0x550be: JUMPI v5509e(0x7309e), v1b9

    Begin block 0x1be
    prev=[0x1b3], succ=[0x1c9, 0x73a9e]
    =================================
    0x1bf: v1bf(0xd399354b) = CONST 
    0x1c4: v1c4 = EQ v1bf(0xd399354b), v1b
    0x55a9e: v55a9e(0x73a9e) = CONST 
    0x55abe: JUMPI v55a9e(0x73a9e), v1c4

    Begin block 0x1c9
    prev=[0x1be], succ=[0x1d4, 0x7449e]
    =================================
    0x1ca: v1ca(0xd4ee1d90) = CONST 
    0x1cf: v1cf = EQ v1ca(0xd4ee1d90), v1b
    0x5649e: v5649e(0x7449e) = CONST 
    0x564be: JUMPI v5649e(0x7449e), v1cf

    Begin block 0x1d4
    prev=[0x1c9], succ=[0x1df, 0x74e9e]
    =================================
    0x1d5: v1d5(0xd5356b7d) = CONST 
    0x1da: v1da = EQ v1d5(0xd5356b7d), v1b
    0x56e9e: v56e9e(0x74e9e) = CONST 
    0x56ebe: JUMPI v56e9e(0x74e9e), v1da

    Begin block 0x1df
    prev=[0x1d4], succ=[0x1ea, 0x7589e]
    =================================
    0x1e0: v1e0(0xdc39d06d) = CONST 
    0x1e5: v1e5 = EQ v1e0(0xdc39d06d), v1b
    0x5789e: v5789e(0x7589e) = CONST 
    0x578be: JUMPI v5789e(0x7589e), v1e5

    Begin block 0x1ea
    prev=[0x1df], succ=[0x1f5, 0x7629e]
    =================================
    0x1eb: v1eb(0xdd62ed3e) = CONST 
    0x1f0: v1f0 = EQ v1eb(0xdd62ed3e), v1b
    0x5829e: v5829e(0x7629e) = CONST 
    0x582be: JUMPI v5829e(0x7629e), v1f0

    Begin block 0x1f5
    prev=[0x1ea], succ=[0x200, 0x76c9e]
    =================================
    0x1f6: v1f6(0xeadd94ec) = CONST 
    0x1fb: v1fb = EQ v1f6(0xeadd94ec), v1b
    0x58c9e: v58c9e(0x76c9e) = CONST 
    0x58cbe: JUMPI v58c9e(0x76c9e), v1fb

    Begin block 0x200
    prev=[0x1f5], succ=[0x20b, 0x7769e]
    =================================
    0x201: v201(0xf47c84c5) = CONST 
    0x206: v206 = EQ v201(0xf47c84c5), v1b
    0x5969e: v5969e(0x7769e) = CONST 
    0x596be: JUMPI v5969e(0x7769e), v206

    Begin block 0x20b
    prev=[0x200], succ=[0x216, 0x7809e]
    =================================
    0x20c: v20c(0xf90c3f27) = CONST 
    0x211: v211 = EQ v20c(0xf90c3f27), v1b
    0x5a09e: v5a09e(0x7809e) = CONST 
    0x5a0be: JUMPI v5a09e(0x7809e), v211

    Begin block 0x216
    prev=[0x20b], succ=[0x5b49e, 0x78a9e]
    =================================
    0x217: v217(0xfa89401a) = CONST 
    0x21c: v21c = EQ v217(0xfa89401a), v1b
    0x5aa9e: v5aa9e(0x78a9e) = CONST 
    0x5aabe: JUMPI v5aa9e(0x78a9e), v21c

    Begin block 0x5b49e
    prev=[0x0, 0x216], succ=[]
    =================================
    0x5b4be: v5b4be(0x221) = CONST 
    0x5b4de: CALLPRIVATE v5b4be(0x221)

    Begin block 0x78a9e
    prev=[0x216], succ=[]
    =================================
    0x78abe: v78abe(0x713) = CONST 
    0x78ade: CALLPRIVATE v78abe(0x713)

    Begin block 0x7809e
    prev=[0x20b], succ=[]
    =================================
    0x780be: v780be(0x700) = CONST 
    0x780de: CALLPRIVATE v780be(0x700)

    Begin block 0x7769e
    prev=[0x200], succ=[]
    =================================
    0x776be: v776be(0x6ed) = CONST 
    0x776de: CALLPRIVATE v776be(0x6ed)

    Begin block 0x76c9e
    prev=[0x1f5], succ=[]
    =================================
    0x76cbe: v76cbe(0x6da) = CONST 
    0x76cde: CALLPRIVATE v76cbe(0x6da)

    Begin block 0x7629e
    prev=[0x1ea], succ=[]
    =================================
    0x762be: v762be(0x6b5) = CONST 
    0x762de: CALLPRIVATE v762be(0x6b5)

    Begin block 0x7589e
    prev=[0x1df], succ=[]
    =================================
    0x758be: v758be(0x693) = CONST 
    0x758de: CALLPRIVATE v758be(0x693)

    Begin block 0x74e9e
    prev=[0x1d4], succ=[]
    =================================
    0x74ebe: v74ebe(0x680) = CONST 
    0x74ede: CALLPRIVATE v74ebe(0x680)

    Begin block 0x7449e
    prev=[0x1c9], succ=[]
    =================================
    0x744be: v744be(0x66d) = CONST 
    0x744de: CALLPRIVATE v744be(0x66d)

    Begin block 0x73a9e
    prev=[0x1be], succ=[]
    =================================
    0x73abe: v73abe(0x65a) = CONST 
    0x73ade: CALLPRIVATE v73abe(0x65a)

    Begin block 0x7309e
    prev=[0x1b3], succ=[]
    =================================
    0x730be: v730be(0x647) = CONST 
    0x730de: CALLPRIVATE v730be(0x647)

    Begin block 0x7269e
    prev=[0x1a8], succ=[]
    =================================
    0x726be: v726be(0x631) = CONST 
    0x726de: CALLPRIVATE v726be(0x631)

    Begin block 0x71c9e
    prev=[0x19d], succ=[]
    =================================
    0x71cbe: v71cbe(0x61e) = CONST 
    0x71cde: CALLPRIVATE v71cbe(0x61e)

    Begin block 0x7129e
    prev=[0x192], succ=[]
    =================================
    0x712be: v712be(0x60b) = CONST 
    0x712de: CALLPRIVATE v712be(0x60b)

    Begin block 0x7089e
    prev=[0x187], succ=[]
    =================================
    0x708be: v708be(0x5f8) = CONST 
    0x708de: CALLPRIVATE v708be(0x5f8)

    Begin block 0x6fe9e
    prev=[0x17c], succ=[]
    =================================
    0x6febe: v6febe(0x5d6) = CONST 
    0x6fede: CALLPRIVATE v6febe(0x5d6)

    Begin block 0x6f49e
    prev=[0x171], succ=[]
    =================================
    0x6f4be: v6f4be(0x5b7) = CONST 
    0x6f4de: CALLPRIVATE v6f4be(0x5b7)

    Begin block 0x6ea9e
    prev=[0x166], succ=[]
    =================================
    0x6eabe: v6eabe(0x598) = CONST 
    0x6eade: CALLPRIVATE v6eabe(0x598)

    Begin block 0x6e09e
    prev=[0x15b], succ=[]
    =================================
    0x6e0be: v6e0be(0x582) = CONST 
    0x6e0de: CALLPRIVATE v6e0be(0x582)

    Begin block 0x6d69e
    prev=[0x150], succ=[]
    =================================
    0x6d6be: v6d6be(0x56f) = CONST 
    0x6d6de: CALLPRIVATE v6d6be(0x56f)

    Begin block 0x6cc9e
    prev=[0x145], succ=[]
    =================================
    0x6ccbe: v6ccbe(0x55c) = CONST 
    0x6ccde: CALLPRIVATE v6ccbe(0x55c)

    Begin block 0x6c29e
    prev=[0x13a], succ=[]
    =================================
    0x6c2be: v6c2be(0x546) = CONST 
    0x6c2de: CALLPRIVATE v6c2be(0x546)

    Begin block 0x6b89e
    prev=[0x12f], succ=[]
    =================================
    0x6b8be: v6b8be(0x533) = CONST 
    0x6b8de: CALLPRIVATE v6b8be(0x533)

    Begin block 0x6ae9e
    prev=[0x124], succ=[]
    =================================
    0x6aebe: v6aebe(0x514) = CONST 
    0x6aede: CALLPRIVATE v6aebe(0x514)

    Begin block 0x6a49e
    prev=[0x119], succ=[]
    =================================
    0x6a4be: v6a4be(0x501) = CONST 
    0x6a4de: CALLPRIVATE v6a4be(0x501)

    Begin block 0x69a9e
    prev=[0x10e], succ=[]
    =================================
    0x69abe: v69abe(0x4ec) = CONST 
    0x69ade: CALLPRIVATE v69abe(0x4ec)

    Begin block 0x6909e
    prev=[0x103], succ=[]
    =================================
    0x690be: v690be(0x4d9) = CONST 
    0x690de: CALLPRIVATE v690be(0x4d9)

    Begin block 0x6869e
    prev=[0xf8], succ=[]
    =================================
    0x686be: v686be(0x4c6) = CONST 
    0x686de: CALLPRIVATE v686be(0x4c6)

    Begin block 0x67c9e
    prev=[0xed], succ=[]
    =================================
    0x67cbe: v67cbe(0x4b3) = CONST 
    0x67cde: CALLPRIVATE v67cbe(0x4b3)

    Begin block 0x6729e
    prev=[0xe2], succ=[]
    =================================
    0x672be: v672be(0x4a0) = CONST 
    0x672de: CALLPRIVATE v672be(0x4a0)

    Begin block 0x6689e
    prev=[0xd7], succ=[]
    =================================
    0x668be: v668be(0x481) = CONST 
    0x668de: CALLPRIVATE v668be(0x481)

    Begin block 0x65e9e
    prev=[0xcc], succ=[]
    =================================
    0x65ebe: v65ebe(0x46e) = CONST 
    0x65ede: CALLPRIVATE v65ebe(0x46e)

    Begin block 0x6549e
    prev=[0xc1], succ=[]
    =================================
    0x654be: v654be(0x45b) = CONST 
    0x654de: CALLPRIVATE v654be(0x45b)

    Begin block 0x64a9e
    prev=[0xb6], succ=[]
    =================================
    0x64abe: v64abe(0x448) = CONST 
    0x64ade: CALLPRIVATE v64abe(0x448)

    Begin block 0x6409e
    prev=[0xab], succ=[]
    =================================
    0x640be: v640be(0x419) = CONST 
    0x640de: CALLPRIVATE v640be(0x419)

    Begin block 0x6369e
    prev=[0xa0], succ=[]
    =================================
    0x636be: v636be(0x3fa) = CONST 
    0x636de: CALLPRIVATE v636be(0x3fa)

    Begin block 0x62c9e
    prev=[0x95], succ=[]
    =================================
    0x62cbe: v62cbe(0x3e7) = CONST 
    0x62cde: CALLPRIVATE v62cbe(0x3e7)

    Begin block 0x6229e
    prev=[0x8a], succ=[]
    =================================
    0x622be: v622be(0x3d3) = CONST 
    0x622de: CALLPRIVATE v622be(0x3d3)

    Begin block 0x6189e
    prev=[0x7f], succ=[]
    =================================
    0x618be: v618be(0x3af) = CONST 
    0x618de: CALLPRIVATE v618be(0x3af)

    Begin block 0x60e9e
    prev=[0x74], succ=[]
    =================================
    0x60ebe: v60ebe(0x39c) = CONST 
    0x60ede: CALLPRIVATE v60ebe(0x39c)

    Begin block 0x6049e
    prev=[0x69], succ=[]
    =================================
    0x604be: v604be(0x389) = CONST 
    0x604de: CALLPRIVATE v604be(0x389)

    Begin block 0x5fa9e
    prev=[0x5e], succ=[]
    =================================
    0x5fabe: v5fabe(0x376) = CONST 
    0x5fade: CALLPRIVATE v5fabe(0x376)

    Begin block 0x5f09e
    prev=[0x53], succ=[]
    =================================
    0x5f0be: v5f0be(0x363) = CONST 
    0x5f0de: CALLPRIVATE v5f0be(0x363)

    Begin block 0x5e69e
    prev=[0x48], succ=[]
    =================================
    0x5e6be: v5e6be(0x33a) = CONST 
    0x5e6de: CALLPRIVATE v5e6be(0x33a)

    Begin block 0x5dc9e
    prev=[0x3d], succ=[]
    =================================
    0x5dcbe: v5dcbe(0x312) = CONST 
    0x5dcde: CALLPRIVATE v5dcbe(0x312)

    Begin block 0x5d29e
    prev=[0x32], succ=[]
    =================================
    0x5d2be: v5d2be(0x2ed) = CONST 
    0x5d2de: CALLPRIVATE v5d2be(0x2ed)

    Begin block 0x5c89e
    prev=[0x27], succ=[]
    =================================
    0x5c8be: v5c8be(0x2b7) = CONST 
    0x5c8de: CALLPRIVATE v5c8be(0x2b7)

    Begin block 0x5be9e
    prev=[0xd], succ=[]
    =================================
    0x5bebe: v5bebe(0x22d) = CONST 
    0x5bede: CALLPRIVATE v5bebe(0x22d)

}

function 0x10ce(v10cearg0, v10cearg1, v10cearg2) private {
    Begin block 0x10ce
    prev=[], succ=[0x10db, 0x10df]
    =================================
    0x10cf: v10cf(0x0) = CONST 
    0x10d2: v10d2 = SLOAD v10cf(0x0)
    0x10d3: v10d3(0xff) = CONST 
    0x10d5: v10d5 = AND v10d3(0xff), v10d2
    0x10d6: v10d6 = ISZERO v10d5
    0x10d7: v10d7(0x10df) = CONST 
    0x10da: JUMPI v10d7(0x10df), v10d6

    Begin block 0x10db
    prev=[0x10ce], succ=[]
    =================================
    0x10db: v10db(0x0) = CONST 
    0x10de: REVERT v10db(0x0), v10db(0x0)

    Begin block 0x10df
    prev=[0x10ce], succ=[0x10fe, 0x1102]
    =================================
    0x10e0: v10e0(0x0) = CONST 
    0x10e3: v10e3 = SLOAD v10e0(0x0)
    0x10e4: v10e4(0xff) = CONST 
    0x10e6: v10e6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v10e4(0xff)
    0x10e7: v10e7 = AND v10e6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v10e3
    0x10e8: v10e8(0x1) = CONST 
    0x10ea: v10ea = OR v10e8(0x1), v10e7
    0x10ec: SSTORE v10e0(0x0), v10ea
    0x10ed: v10ed(0x5) = CONST 
    0x10ef: v10ef = SLOAD v10ed(0x5)
    0x10f0: v10f0(0x100) = CONST 
    0x10f4: v10f4 = DIV v10ef, v10f0(0x100)
    0x10f5: v10f5(0xff) = CONST 
    0x10f7: v10f7 = AND v10f5(0xff), v10f4
    0x10f8: v10f8 = ISZERO v10f7
    0x10f9: v10f9 = ISZERO v10f8
    0x10fa: v10fa(0x1102) = CONST 
    0x10fd: JUMPI v10fa(0x1102), v10f9

    Begin block 0x10fe
    prev=[0x10df], succ=[]
    =================================
    0x10fe: v10fe(0x0) = CONST 
    0x1101: REVERT v10fe(0x0), v10fe(0x0)

    Begin block 0x1102
    prev=[0x10df], succ=[0x110c]
    =================================
    0x1103: v1103(0x110c) = CONST 
    0x1108: v1108(0x165b) = CONST 
    0x110b: v110b_0 = CALLPRIVATE v1108(0x165b), v10cearg0, v10cearg1, v1103(0x110c)

    Begin block 0x110c
    prev=[0x1102], succ=[0x1124, 0x11a80x10ce]
    =================================
    0x110e: v110e(0x6) = CONST 
    0x1110: v1110 = SLOAD v110e(0x6)
    0x1111: v1111(0x1) = CONST 
    0x1113: v1113(0xa0) = CONST 
    0x1115: v1115(0x2) = CONST 
    0x1117: v1117(0x10000000000000000000000000000000000000000) = EXP v1115(0x2), v1113(0xa0)
    0x1118: v1118(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1117(0x10000000000000000000000000000000000000000), v1111(0x1)
    0x111b: v111b = AND v1118(0xffffffffffffffffffffffffffffffffffffffff), v10cearg1
    0x111d: v111d = AND v1110, v1118(0xffffffffffffffffffffffffffffffffffffffff)
    0x111e: v111e = EQ v111d, v111b
    0x111f: v111f = ISZERO v111e
    0x1120: v1120(0x11a8) = CONST 
    0x1123: JUMPI v1120(0x11a8), v111f

    Begin block 0x1124
    prev=[0x110c], succ=[0x117e, 0x11820x10ce]
    =================================
    0x1124: v1124(0x6) = CONST 
    0x1126: v1126 = SLOAD v1124(0x6)
    0x1127: v1127(0x1) = CONST 
    0x1129: v1129(0xa0) = CONST 
    0x112b: v112b(0x2) = CONST 
    0x112d: v112d(0x10000000000000000000000000000000000000000) = EXP v112b(0x2), v1129(0xa0)
    0x112e: v112e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v112d(0x10000000000000000000000000000000000000000), v1127(0x1)
    0x112f: v112f = AND v112e(0xffffffffffffffffffffffffffffffffffffffff), v1126
    0x1130: v1130(0x25fda176) = CONST 
    0x1135: v1135 = CALLER 
    0x1137: v1137(0x0) = CONST 
    0x1139: v1139(0x40) = CONST 
    0x113b: v113b = MLOAD v1139(0x40)
    0x113c: v113c(0x20) = CONST 
    0x113e: v113e = ADD v113c(0x20), v113b
    0x113f: MSTORE v113e, v1137(0x0)
    0x1140: v1140(0x40) = CONST 
    0x1142: v1142 = MLOAD v1140(0x40)
    0x1143: v1143(0xe0) = CONST 
    0x1145: v1145(0x2) = CONST 
    0x1147: v1147(0x100000000000000000000000000000000000000000000000000000000) = EXP v1145(0x2), v1143(0xe0)
    0x1148: v1148(0xffffffff) = CONST 
    0x114e: v114e(0x25fda176) = AND v1130(0x25fda176), v1148(0xffffffff)
    0x114f: v114f(0x25fda17600000000000000000000000000000000000000000000000000000000) = MUL v114e(0x25fda176), v1147(0x100000000000000000000000000000000000000000000000000000000)
    0x1151: MSTORE v1142, v114f(0x25fda17600000000000000000000000000000000000000000000000000000000)
    0x1152: v1152(0x1) = CONST 
    0x1154: v1154(0xa0) = CONST 
    0x1156: v1156(0x2) = CONST 
    0x1158: v1158(0x10000000000000000000000000000000000000000) = EXP v1156(0x2), v1154(0xa0)
    0x1159: v1159(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1158(0x10000000000000000000000000000000000000000), v1152(0x1)
    0x115c: v115c = AND v1135, v1159(0xffffffffffffffffffffffffffffffffffffffff)
    0x115d: v115d(0x4) = CONST 
    0x1160: v1160 = ADD v1142, v115d(0x4)
    0x1161: MSTORE v1160, v115c
    0x1162: v1162(0x24) = CONST 
    0x1165: v1165 = ADD v1142, v1162(0x24)
    0x1166: MSTORE v1165, v10cearg0
    0x1167: v1167(0x44) = CONST 
    0x1169: v1169 = ADD v1167(0x44), v1142
    0x116a: v116a(0x20) = CONST 
    0x116c: v116c(0x40) = CONST 
    0x116e: v116e = MLOAD v116c(0x40)
    0x1171: v1171 = SUB v1169, v116e
    0x1173: v1173(0x0) = CONST 
    0x1177: v1177 = EXTCODESIZE v112f
    0x1178: v1178 = ISZERO v1177
    0x1179: v1179 = ISZERO v1178
    0x117a: v117a(0x1182) = CONST 
    0x117d: JUMPI v117a(0x1182), v1179

    Begin block 0x117e
    prev=[0x1124], succ=[]
    =================================
    0x117e: v117e(0x0) = CONST 
    0x1181: REVERT v117e(0x0), v117e(0x0)

    Begin block 0x11820x10ce
    prev=[0x1124], succ=[0x118f0x10ce, 0x11930x10ce]
    =================================
    0x11830x10ce: v10ce1183(0x2c6) = CONST 
    0x11860x10ce: v10ce1186 = GAS 
    0x11870x10ce: v10ce1187 = SUB v10ce1186, v10ce1183(0x2c6)
    0x11880x10ce: v10ce1188 = CALL v10ce1187, v112f, v1173(0x0), v116e, v1171, v116e, v116a(0x20)
    0x11890x10ce: v10ce1189 = ISZERO v10ce1188
    0x118a0x10ce: v10ce118a = ISZERO v10ce1189
    0x118b0x10ce: v10ce118b(0x1193) = CONST 
    0x118e0x10ce: JUMPI v10ce118b(0x1193), v10ce118a

    Begin block 0x118f0x10ce
    prev=[0x11820x10ce], succ=[]
    =================================
    0x118f0x10ce: v10ce118f(0x0) = CONST 
    0x11920x10ce: REVERT v10ce118f(0x0), v10ce118f(0x0)

    Begin block 0x11930x10ce
    prev=[0x11820x10ce], succ=[0x11a40x10ce, 0x11a80x10ce]
    =================================
    0x11970x10ce: v10ce1197(0x40) = CONST 
    0x11990x10ce: v10ce1199 = MLOAD v10ce1197(0x40)
    0x119b0x10ce: v10ce119b = MLOAD v10ce1199
    0x119e0x10ce: v10ce119e = ISZERO v10ce119b
    0x119f0x10ce: v10ce119f = ISZERO v10ce119e
    0x11a00x10ce: v10ce11a0(0x11a8) = CONST 
    0x11a30x10ce: JUMPI v10ce11a0(0x11a8), v10ce119f

    Begin block 0x11a40x10ce
    prev=[0x11930x10ce], succ=[]
    =================================
    0x11a40x10ce: v10ce11a4(0x0) = CONST 
    0x11a70x10ce: REVERT v10ce11a4(0x0), v10ce11a4(0x0)

    Begin block 0x11a80x10ce
    prev=[0x110c, 0x11930x10ce], succ=[]
    =================================
    0x11ab0x10ce: v10ce11ab(0x0) = CONST 
    0x11ae0x10ce: v10ce11ae = SLOAD v10ce11ab(0x0)
    0x11af0x10ce: v10ce11af(0xff) = CONST 
    0x11b10x10ce: v10ce11b1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v10ce11af(0xff)
    0x11b20x10ce: v10ce11b2 = AND v10ce11b1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v10ce11ae
    0x11b40x10ce: SSTORE v10ce11ab(0x0), v10ce11b2
    0x11b60x10ce: v10ce11b6(0x1) = CONST 
    0x11b90x10ce: RETURNPRIVATE v10cearg2, v10ce11b6(0x1)

}

function 0x11cd(v11cdarg0, v11cdarg1) private {
    Begin block 0x11cd
    prev=[], succ=[0x1e89a]
    =================================
    0x11ce: v11ce(0x0) = CONST 
    0x11d0: v11d0(0x1e875) = CONST 
    0x11d3: v11d3(0x1f4) = CONST 
    0x11d6: v11d6(0x1e89a) = CONST 
    0x11da: v11da(0xde0b6b3a7640000) = CONST 
    0x11e3: v11e3(0xffffffff) = CONST 
    0x11e8: v11e8(0x1615) = CONST 
    0x11eb: v11eb(0x1615) = AND v11e8(0x1615), v11e3(0xffffffff)
    0x11ec: v11ec_0 = CALLPRIVATE v11eb(0x1615), v11da(0xde0b6b3a7640000), v11cdarg0, v11d6(0x1e89a)

    Begin block 0x1e89a
    prev=[0x11cd], succ=[0x1e875]
    =================================
    0x1e89c: v1e89c(0xffffffff) = CONST 
    0x1e8a1: v1e8a1(0x163a) = CONST 
    0x1e8a4: v1e8a4(0x163a) = AND v1e8a1(0x163a), v1e89c(0xffffffff)
    0x1e8a5: v1e8a5_0 = CALLPRIVATE v1e8a4(0x163a), v11d3(0x1f4), v11ec_0, v11d0(0x1e875)

    Begin block 0x1e875
    prev=[0x1e89a], succ=[]
    =================================
    0x1e87a: RETURNPRIVATE v11cdarg1, v1e8a5_0

}

function 0x1213(v1213arg0, v1213arg1, v1213arg2) private {
    Begin block 0x1213
    prev=[], succ=[0x122d, 0x1231]
    =================================
    0x1214: v1214(0xc) = CONST 
    0x1216: v1216 = SLOAD v1214(0xc)
    0x1217: v1217(0x0) = CONST 
    0x121a: v121a = CALLER 
    0x121b: v121b(0x1) = CONST 
    0x121d: v121d(0xa0) = CONST 
    0x121f: v121f(0x2) = CONST 
    0x1221: v1221(0x10000000000000000000000000000000000000000) = EXP v121f(0x2), v121d(0xa0)
    0x1222: v1222(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1221(0x10000000000000000000000000000000000000000), v121b(0x1)
    0x1225: v1225 = AND v1222(0xffffffffffffffffffffffffffffffffffffffff), v121a
    0x1227: v1227 = AND v1216, v1222(0xffffffffffffffffffffffffffffffffffffffff)
    0x1228: v1228 = EQ v1227, v1225
    0x1229: v1229(0x1231) = CONST 
    0x122c: JUMPI v1229(0x1231), v1228

    Begin block 0x122d
    prev=[0x1213], succ=[]
    =================================
    0x122d: v122d(0x0) = CONST 
    0x1230: REVERT v122d(0x0), v122d(0x0)

    Begin block 0x1231
    prev=[0x1213], succ=[0x123d, 0x1241]
    =================================
    0x1232: v1232(0x0) = CONST 
    0x1234: v1234 = SLOAD v1232(0x0)
    0x1235: v1235(0xff) = CONST 
    0x1237: v1237 = AND v1235(0xff), v1234
    0x1238: v1238 = ISZERO v1237
    0x1239: v1239(0x1241) = CONST 
    0x123c: JUMPI v1239(0x1241), v1238

    Begin block 0x123d
    prev=[0x1231], succ=[]
    =================================
    0x123d: v123d(0x0) = CONST 
    0x1240: REVERT v123d(0x0), v123d(0x0)

    Begin block 0x1241
    prev=[0x1231], succ=[0x12af, 0x11820x1213]
    =================================
    0x1242: v1242(0x0) = CONST 
    0x1245: v1245 = SLOAD v1242(0x0)
    0x1246: v1246(0xff) = CONST 
    0x1248: v1248(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1246(0xff)
    0x1249: v1249 = AND v1248(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1245
    0x124a: v124a(0x1) = CONST 
    0x124c: v124c = OR v124a(0x1), v1249
    0x124e: SSTORE v1242(0x0), v124c
    0x124f: v124f(0xc) = CONST 
    0x1251: v1251 = SLOAD v124f(0xc)
    0x1252: v1252(0x1) = CONST 
    0x1254: v1254(0xa0) = CONST 
    0x1256: v1256(0x2) = CONST 
    0x1258: v1258(0x10000000000000000000000000000000000000000) = EXP v1256(0x2), v1254(0xa0)
    0x1259: v1259(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1258(0x10000000000000000000000000000000000000000), v1252(0x1)
    0x125c: v125c = AND v1213arg1, v1259(0xffffffffffffffffffffffffffffffffffffffff)
    0x125e: v125e(0xa9059cbb) = CONST 
    0x1266: v1266 = AND v1259(0xffffffffffffffffffffffffffffffffffffffff), v1251
    0x126a: v126a(0x40) = CONST 
    0x126c: v126c = MLOAD v126a(0x40)
    0x126d: v126d(0x20) = CONST 
    0x126f: v126f = ADD v126d(0x20), v126c
    0x1270: MSTORE v126f, v1242(0x0)
    0x1271: v1271(0x40) = CONST 
    0x1273: v1273 = MLOAD v1271(0x40)
    0x1274: v1274(0xe0) = CONST 
    0x1276: v1276(0x2) = CONST 
    0x1278: v1278(0x100000000000000000000000000000000000000000000000000000000) = EXP v1276(0x2), v1274(0xe0)
    0x1279: v1279(0xffffffff) = CONST 
    0x127f: v127f(0xa9059cbb) = AND v125e(0xa9059cbb), v1279(0xffffffff)
    0x1280: v1280(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v127f(0xa9059cbb), v1278(0x100000000000000000000000000000000000000000000000000000000)
    0x1282: MSTORE v1273, v1280(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1283: v1283(0x1) = CONST 
    0x1285: v1285(0xa0) = CONST 
    0x1287: v1287(0x2) = CONST 
    0x1289: v1289(0x10000000000000000000000000000000000000000) = EXP v1287(0x2), v1285(0xa0)
    0x128a: v128a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1289(0x10000000000000000000000000000000000000000), v1283(0x1)
    0x128d: v128d = AND v1266, v128a(0xffffffffffffffffffffffffffffffffffffffff)
    0x128e: v128e(0x4) = CONST 
    0x1291: v1291 = ADD v1273, v128e(0x4)
    0x1292: MSTORE v1291, v128d
    0x1293: v1293(0x24) = CONST 
    0x1296: v1296 = ADD v1273, v1293(0x24)
    0x1297: MSTORE v1296, v1213arg0
    0x1298: v1298(0x44) = CONST 
    0x129a: v129a = ADD v1298(0x44), v1273
    0x129b: v129b(0x20) = CONST 
    0x129d: v129d(0x40) = CONST 
    0x129f: v129f = MLOAD v129d(0x40)
    0x12a2: v12a2 = SUB v129a, v129f
    0x12a4: v12a4(0x0) = CONST 
    0x12a8: v12a8 = EXTCODESIZE v125c
    0x12a9: v12a9 = ISZERO v12a8
    0x12aa: v12aa = ISZERO v12a9
    0x12ab: v12ab(0x1182) = CONST 
    0x12ae: JUMPI v12ab(0x1182), v12aa

    Begin block 0x12af
    prev=[0x1241], succ=[]
    =================================
    0x12af: v12af(0x0) = CONST 
    0x12b2: REVERT v12af(0x0), v12af(0x0)

    Begin block 0x11820x1213
    prev=[0x1241], succ=[0x11930x1213, 0x118f0x1213]
    =================================
    0x11830x1213: v12131183(0x2c6) = CONST 
    0x11860x1213: v12131186 = GAS 
    0x11870x1213: v12131187 = SUB v12131186, v12131183(0x2c6)
    0x11880x1213: v12131188 = CALL v12131187, v125c, v12a4(0x0), v129f, v12a2, v129f, v129b(0x20)
    0x11890x1213: v12131189 = ISZERO v12131188
    0x118a0x1213: v1213118a = ISZERO v12131189
    0x118b0x1213: v1213118b(0x1193) = CONST 
    0x118e0x1213: JUMPI v1213118b(0x1193), v1213118a

    Begin block 0x11930x1213
    prev=[0x11820x1213], succ=[0x11a80x1213, 0x11a40x1213]
    =================================
    0x11970x1213: v12131197(0x40) = CONST 
    0x11990x1213: v12131199 = MLOAD v12131197(0x40)
    0x119b0x1213: v1213119b = MLOAD v12131199
    0x119e0x1213: v1213119e = ISZERO v1213119b
    0x119f0x1213: v1213119f = ISZERO v1213119e
    0x11a00x1213: v121311a0(0x11a8) = CONST 
    0x11a30x1213: JUMPI v121311a0(0x11a8), v1213119f

    Begin block 0x11a80x1213
    prev=[0x11930x1213], succ=[]
    =================================
    0x11ab0x1213: v121311ab(0x0) = CONST 
    0x11ae0x1213: v121311ae = SLOAD v121311ab(0x0)
    0x11af0x1213: v121311af(0xff) = CONST 
    0x11b10x1213: v121311b1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v121311af(0xff)
    0x11b20x1213: v121311b2 = AND v121311b1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v121311ae
    0x11b40x1213: SSTORE v121311ab(0x0), v121311b2
    0x11b60x1213: v121311b6(0x1) = CONST 
    0x11b90x1213: RETURNPRIVATE v1213arg2, v121311b6(0x1)

    Begin block 0x11a40x1213
    prev=[0x11930x1213], succ=[]
    =================================
    0x11a40x1213: v121311a4(0x0) = CONST 
    0x11a70x1213: REVERT v121311a4(0x0), v121311a4(0x0)

    Begin block 0x118f0x1213
    prev=[0x11820x1213], succ=[]
    =================================
    0x118f0x1213: v1213118f(0x0) = CONST 
    0x11920x1213: REVERT v1213118f(0x0), v1213118f(0x0)

}

function 0x12de(v12dearg0) private {
    Begin block 0x12de
    prev=[], succ=[0x1e8c5]
    =================================
    0x12df: v12df(0x0) = CONST 
    0x12e1: v12e1(0x1e8c5) = CONST 
    0x12e4: v12e4(0x7) = CONST 
    0x12e6: v12e6 = SLOAD v12e4(0x7)
    0x12e7: v12e7(0xeae) = CONST 
    0x12ea: v12ea_0 = CALLPRIVATE v12e7(0xeae), v12e6, v12e1(0x1e8c5)

    Begin block 0x1e8c5
    prev=[0x12de], succ=[]
    =================================
    0x1e8c9: RETURNPRIVATE v12dearg0, v12ea_0

}

function 0x12f9(v12f9arg0, v12f9arg1) private {
    Begin block 0x12f9
    prev=[], succ=[0x1308, 0x130c]
    =================================
    0x12fa: v12fa(0x0) = CONST 
    0x12fd: v12fd = SLOAD v12fa(0x0)
    0x1300: v1300(0xff) = CONST 
    0x1302: v1302 = AND v1300(0xff), v12fd
    0x1303: v1303 = ISZERO v1302
    0x1304: v1304(0x130c) = CONST 
    0x1307: JUMPI v1304(0x130c), v1303

    Begin block 0x1308
    prev=[0x12f9], succ=[]
    =================================
    0x1308: v1308(0x0) = CONST 
    0x130b: REVERT v1308(0x0), v1308(0x0)

    Begin block 0x130c
    prev=[0x12f9], succ=[0x1321]
    =================================
    0x130d: v130d(0x0) = CONST 
    0x1310: v1310 = SLOAD v130d(0x0)
    0x1311: v1311(0xff) = CONST 
    0x1313: v1313(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1311(0xff)
    0x1314: v1314 = AND v1313(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1310
    0x1315: v1315(0x1) = CONST 
    0x1317: v1317 = OR v1315(0x1), v1314
    0x1319: SSTORE v130d(0x0), v1317
    0x131a: v131a(0x1321) = CONST 
    0x131d: v131d(0xcef) = CONST 
    0x1320: v1320_0 = CALLPRIVATE v131d(0xcef), v131a(0x1321)

    Begin block 0x1321
    prev=[0x130c], succ=[0x1328, 0x132c]
    =================================
    0x1322: v1322 = ISZERO v1320_0
    0x1323: v1323 = ISZERO v1322
    0x1324: v1324(0x132c) = CONST 
    0x1327: JUMPI v1324(0x132c), v1323

    Begin block 0x1328
    prev=[0x1321], succ=[]
    =================================
    0x1328: v1328(0x0) = CONST 
    0x132b: REVERT v1328(0x0), v1328(0x0)

    Begin block 0x132c
    prev=[0x1321], succ=[0x1366]
    =================================
    0x132e: v132e(0x1) = CONST 
    0x1330: v1330(0xa0) = CONST 
    0x1332: v1332(0x2) = CONST 
    0x1334: v1334(0x10000000000000000000000000000000000000000) = EXP v1332(0x2), v1330(0xa0)
    0x1335: v1335(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1334(0x10000000000000000000000000000000000000000), v132e(0x1)
    0x1338: v1338 = AND v12f9arg0, v1335(0xffffffffffffffffffffffffffffffffffffffff)
    0x1339: v1339(0x0) = CONST 
    0x133d: MSTORE v1339(0x0), v1338
    0x133e: v133e(0x9) = CONST 
    0x1340: v1340(0x20) = CONST 
    0x1344: MSTORE v1340(0x20), v133e(0x9)
    0x1345: v1345(0x40) = CONST 
    0x1349: v1349 = SHA3 v1339(0x0), v1345(0x40)
    0x134a: v134a = SLOAD v1349
    0x134b: v134b(0xd) = CONST 
    0x134d: v134d = SLOAD v134b(0xd)
    0x134e: v134e(0x3) = CONST 
    0x1352: MSTORE v1340(0x20), v134e(0x3)
    0x1354: v1354 = SHA3 v1339(0x0), v1345(0x40)
    0x1355: v1355 = SLOAD v1354
    0x1358: v1358(0x1366) = CONST 
    0x1360: v1360 = AND v1335(0xffffffffffffffffffffffffffffffffffffffff), v134d
    0x1362: v1362(0x140e) = CONST 
    0x1365: v1365_0 = CALLPRIVATE v1362(0x140e), v1355, v1360, v12f9arg0, v1358(0x1366)

    Begin block 0x1366
    prev=[0x132c], succ=[0x13ce, 0x11a80x12f9]
    =================================
    0x1368: v1368(0x1) = CONST 
    0x136a: v136a(0xa0) = CONST 
    0x136c: v136c(0x2) = CONST 
    0x136e: v136e(0x10000000000000000000000000000000000000000) = EXP v136c(0x2), v136a(0xa0)
    0x136f: v136f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v136e(0x10000000000000000000000000000000000000000), v1368(0x1)
    0x1371: v1371 = AND v12f9arg0, v136f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1372: v1372(0x0) = CONST 
    0x1376: MSTORE v1372(0x0), v1371
    0x1377: v1377(0x9) = CONST 
    0x1379: v1379(0x20) = CONST 
    0x137d: MSTORE v1379(0x20), v1377(0x9)
    0x137e: v137e(0x40) = CONST 
    0x1382: v1382 = SHA3 v1372(0x0), v137e(0x40)
    0x1385: SSTORE v1382, v1372(0x0)
    0x1386: v1386(0x8) = CONST 
    0x138a: MSTORE v1379(0x20), v1386(0x8)
    0x138e: v138e = SHA3 v1372(0x0), v137e(0x40)
    0x1390: v1390 = SLOAD v138e
    0x1391: v1391(0xff) = CONST 
    0x1393: v1393(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1391(0xff)
    0x1394: v1394 = AND v1393(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1390
    0x1396: SSTORE v138e, v1394
    0x139a: v139a(0xd7dee2702d63ad89917b6a4da9981c90c4d24f8c2bdfd64c604ecae57d8d0651) = CONST 
    0x13bc: v13bc = MLOAD v137e(0x40)
    0x13bd: v13bd(0x40) = CONST 
    0x13bf: v13bf = MLOAD v13bd(0x40)
    0x13c2: v13c2 = SUB v13bc, v13bf
    0x13c4: LOG3 v13bf, v13c2, v139a(0xd7dee2702d63ad89917b6a4da9981c90c4d24f8c2bdfd64c604ecae57d8d0651), v1371, v134a
    0x13c5: v13c5(0x0) = CONST 
    0x13c8: v13c8 = GT v134a, v13c5(0x0)
    0x13c9: v13c9 = ISZERO v13c8
    0x13ca: v13ca(0x11a8) = CONST 
    0x13cd: JUMPI v13ca(0x11a8), v13c9

    Begin block 0x13ce
    prev=[0x1366], succ=[0x13fa, 0x11a80x12f9]
    =================================
    0x13ce: v13ce(0x1) = CONST 
    0x13d0: v13d0(0xa0) = CONST 
    0x13d2: v13d2(0x2) = CONST 
    0x13d4: v13d4(0x10000000000000000000000000000000000000000) = EXP v13d2(0x2), v13d0(0xa0)
    0x13d5: v13d5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13d4(0x10000000000000000000000000000000000000000), v13ce(0x1)
    0x13d7: v13d7 = AND v12f9arg0, v13d5(0xffffffffffffffffffffffffffffffffffffffff)
    0x13d9: v13d9 = ISZERO v134a
    0x13da: v13da(0x8fc) = CONST 
    0x13dd: v13dd = MUL v13da(0x8fc), v13d9
    0x13df: v13df(0x40) = CONST 
    0x13e1: v13e1 = MLOAD v13df(0x40)
    0x13e2: v13e2(0x0) = CONST 
    0x13e4: v13e4(0x40) = CONST 
    0x13e6: v13e6 = MLOAD v13e4(0x40)
    0x13e9: v13e9 = SUB v13e1, v13e6
    0x13ee: v13ee = CALL v13dd, v13d7, v134a, v13e6, v13e9, v13e6, v13e2(0x0)
    0x13f4: v13f4 = ISZERO v13ee
    0x13f5: v13f5 = ISZERO v13f4
    0x13f6: v13f6(0x11a8) = CONST 
    0x13f9: JUMPI v13f6(0x11a8), v13f5

    Begin block 0x13fa
    prev=[0x13ce], succ=[]
    =================================
    0x13fa: v13fa(0x0) = CONST 
    0x13fd: REVERT v13fa(0x0), v13fa(0x0)

    Begin block 0x11a80x12f9
    prev=[0x1366, 0x13ce], succ=[]
    =================================
    0x11ab0x12f9: v12f911ab(0x0) = CONST 
    0x11ae0x12f9: v12f911ae = SLOAD v12f911ab(0x0)
    0x11af0x12f9: v12f911af(0xff) = CONST 
    0x11b10x12f9: v12f911b1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v12f911af(0xff)
    0x11b20x12f9: v12f911b2 = AND v12f911b1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v12f911ae
    0x11b40x12f9: SSTORE v12f911ab(0x0), v12f911b2
    0x11b60x12f9: v12f911b6(0x1) = CONST 
    0x11b90x12f9: RETURNPRIVATE v12f9arg1, v12f911b6(0x1)

}

function 0x13fe(v13fearg0, v13fearg1, v13fearg2) private {
    Begin block 0x13fe
    prev=[], succ=[0x140a, 0x1e8e9]
    =================================
    0x1401: v1401 = ADD v13fearg0, v13fearg1
    0x1404: v1404 = LT v1401, v13fearg1
    0x1405: v1405 = ISZERO v1404
    0x1406: v1406(0x1e8e9) = CONST 
    0x1409: JUMPI v1406(0x1e8e9), v1405

    Begin block 0x140a
    prev=[0x13fe], succ=[]
    =================================
    0x140a: v140a(0x0) = CONST 
    0x140d: REVERT v140a(0x0), v140a(0x0)

    Begin block 0x1e8e9
    prev=[0x13fe], succ=[]
    =================================
    0x1e8ee: RETURNPRIVATE v13fearg2, v1401

}

function 0x140e(v140earg0, v140earg1, v140earg2, v140earg3) private {
    Begin block 0x140e
    prev=[], succ=[0x142f, 0x1433]
    =================================
    0x140f: v140f(0x1) = CONST 
    0x1411: v1411(0xa0) = CONST 
    0x1413: v1413(0x2) = CONST 
    0x1415: v1415(0x10000000000000000000000000000000000000000) = EXP v1413(0x2), v1411(0xa0)
    0x1416: v1416(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1415(0x10000000000000000000000000000000000000000), v140f(0x1)
    0x1418: v1418 = AND v140earg2, v1416(0xffffffffffffffffffffffffffffffffffffffff)
    0x1419: v1419(0x0) = CONST 
    0x141d: MSTORE v1419(0x0), v1418
    0x141e: v141e(0x3) = CONST 
    0x1420: v1420(0x20) = CONST 
    0x1422: MSTORE v1420(0x20), v141e(0x3)
    0x1423: v1423(0x40) = CONST 
    0x1426: v1426 = SHA3 v1419(0x0), v1423(0x40)
    0x1427: v1427 = SLOAD v1426
    0x1429: v1429 = GT v140earg0, v1427
    0x142a: v142a = ISZERO v1429
    0x142b: v142b(0x1433) = CONST 
    0x142e: JUMPI v142b(0x1433), v142a

    Begin block 0x142f
    prev=[0x140e], succ=[]
    =================================
    0x142f: v142f(0x0) = CONST 
    0x1432: REVERT v142f(0x0), v142f(0x0)

    Begin block 0x1433
    prev=[0x140e], succ=[0x1482, 0x1489]
    =================================
    0x1435: v1435(0x1) = CONST 
    0x1437: v1437(0xa0) = CONST 
    0x1439: v1439(0x2) = CONST 
    0x143b: v143b(0x10000000000000000000000000000000000000000) = EXP v1439(0x2), v1437(0xa0)
    0x143c: v143c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v143b(0x10000000000000000000000000000000000000000), v1435(0x1)
    0x143d: v143d = AND v143c(0xffffffffffffffffffffffffffffffffffffffff), v140earg1
    0x143f: v143f(0x1) = CONST 
    0x1441: v1441(0xa0) = CONST 
    0x1443: v1443(0x2) = CONST 
    0x1445: v1445(0x10000000000000000000000000000000000000000) = EXP v1443(0x2), v1441(0xa0)
    0x1446: v1446(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1445(0x10000000000000000000000000000000000000000), v143f(0x1)
    0x1447: v1447 = AND v1446(0xffffffffffffffffffffffffffffffffffffffff), v140earg2
    0x1448: v1448(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x146a: v146a(0x40) = CONST 
    0x146c: v146c = MLOAD v146a(0x40)
    0x146f: MSTORE v146c, v140earg0
    0x1470: v1470(0x20) = CONST 
    0x1472: v1472 = ADD v1470(0x20), v146c
    0x1473: v1473(0x40) = CONST 
    0x1475: v1475 = MLOAD v1473(0x40)
    0x1478: v1478 = SUB v1472, v1475
    0x147a: LOG3 v1475, v1478, v1448(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1447, v143d
    0x147c: v147c = ISZERO v140earg0
    0x147d: v147d = ISZERO v147c
    0x147e: v147e(0x1489) = CONST 
    0x1481: JUMPI v147e(0x1489), v147d

    Begin block 0x1482
    prev=[0x1433], succ=[0x1e90e]
    =================================
    0x1483: v1483(0x1) = CONST 
    0x1485: v1485(0x1e90e) = CONST 
    0x1488: JUMP v1485(0x1e90e)

    Begin block 0x1e90e
    prev=[0x1482], succ=[]
    =================================
    0x1e914: RETURNPRIVATE v140earg3, v1483(0x1)

    Begin block 0x1489
    prev=[0x1433], succ=[0x14b2]
    =================================
    0x148a: v148a(0x1) = CONST 
    0x148c: v148c(0xa0) = CONST 
    0x148e: v148e(0x2) = CONST 
    0x1490: v1490(0x10000000000000000000000000000000000000000) = EXP v148e(0x2), v148c(0xa0)
    0x1491: v1491(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1490(0x10000000000000000000000000000000000000000), v148a(0x1)
    0x1493: v1493 = AND v140earg2, v1491(0xffffffffffffffffffffffffffffffffffffffff)
    0x1494: v1494(0x0) = CONST 
    0x1498: MSTORE v1494(0x0), v1493
    0x1499: v1499(0x3) = CONST 
    0x149b: v149b(0x20) = CONST 
    0x149d: MSTORE v149b(0x20), v1499(0x3)
    0x149e: v149e(0x40) = CONST 
    0x14a1: v14a1 = SHA3 v1494(0x0), v149e(0x40)
    0x14a2: v14a2 = SLOAD v14a1
    0x14a3: v14a3(0x14b2) = CONST 
    0x14a8: v14a8(0xffffffff) = CONST 
    0x14ad: v14ad(0x1668) = CONST 
    0x14b0: v14b0(0x1668) = AND v14ad(0x1668), v14a8(0xffffffff)
    0x14b1: v14b1_0 = CALLPRIVATE v14b0(0x1668), v140earg0, v14a2, v14a3(0x14b2)

    Begin block 0x14b2
    prev=[0x1489], succ=[0x14e7]
    =================================
    0x14b3: v14b3(0x1) = CONST 
    0x14b5: v14b5(0xa0) = CONST 
    0x14b7: v14b7(0x2) = CONST 
    0x14b9: v14b9(0x10000000000000000000000000000000000000000) = EXP v14b7(0x2), v14b5(0xa0)
    0x14ba: v14ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14b9(0x10000000000000000000000000000000000000000), v14b3(0x1)
    0x14bd: v14bd = AND v140earg2, v14ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x14be: v14be(0x0) = CONST 
    0x14c2: MSTORE v14be(0x0), v14bd
    0x14c3: v14c3(0x3) = CONST 
    0x14c5: v14c5(0x20) = CONST 
    0x14c7: MSTORE v14c5(0x20), v14c3(0x3)
    0x14c8: v14c8(0x40) = CONST 
    0x14cc: v14cc = SHA3 v14be(0x0), v14c8(0x40)
    0x14d0: SSTORE v14cc, v14b1_0
    0x14d3: v14d3 = AND v140earg1, v14ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x14d5: MSTORE v14be(0x0), v14d3
    0x14d6: v14d6 = SHA3 v14be(0x0), v14c8(0x40)
    0x14d7: v14d7 = SLOAD v14d6
    0x14d8: v14d8(0x14e7) = CONST 
    0x14dd: v14dd(0xffffffff) = CONST 
    0x14e2: v14e2(0x13fe) = CONST 
    0x14e5: v14e5(0x13fe) = AND v14e2(0x13fe), v14dd(0xffffffff)
    0x14e6: v14e6_0 = CALLPRIVATE v14e5(0x13fe), v140earg0, v14d7, v14d8(0x14e7)

    Begin block 0x14e7
    prev=[0x14b2], succ=[0x1ea39]
    =================================
    0x14e8: v14e8(0x1) = CONST 
    0x14ea: v14ea(0xa0) = CONST 
    0x14ec: v14ec(0x2) = CONST 
    0x14ee: v14ee(0x10000000000000000000000000000000000000000) = EXP v14ec(0x2), v14ea(0xa0)
    0x14ef: v14ef(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14ee(0x10000000000000000000000000000000000000000), v14e8(0x1)
    0x14f1: v14f1 = AND v140earg1, v14ef(0xffffffffffffffffffffffffffffffffffffffff)
    0x14f2: v14f2(0x0) = CONST 
    0x14f6: MSTORE v14f2(0x0), v14f1
    0x14f7: v14f7(0x3) = CONST 
    0x14f9: v14f9(0x20) = CONST 
    0x14fb: MSTORE v14f9(0x20), v14f7(0x3)
    0x14fc: v14fc(0x40) = CONST 
    0x14ff: v14ff = SHA3 v14f2(0x0), v14fc(0x40)
    0x1500: SSTORE v14ff, v14e6_0
    0x1502: v1502(0x1) = CONST 
    0xb968: vb968(0x1ea39) = CONST 
    0xb988: JUMP vb968(0x1ea39)

    Begin block 0x1ea39
    prev=[0x14e7], succ=[]
    =================================
    0x1ea3f: RETURNPRIVATE v140earg3, v1502(0x1)

}

function 0x1577(v1577arg0, v1577arg1, v1577arg2, v1577arg3) private {
    Begin block 0x1577
    prev=[], succ=[0x15a8, 0x15ac]
    =================================
    0x1578: v1578(0x1) = CONST 
    0x157a: v157a(0xa0) = CONST 
    0x157c: v157c(0x2) = CONST 
    0x157e: v157e(0x10000000000000000000000000000000000000000) = EXP v157c(0x2), v157a(0xa0)
    0x157f: v157f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v157e(0x10000000000000000000000000000000000000000), v1578(0x1)
    0x1582: v1582 = AND v1577arg2, v157f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1583: v1583(0x0) = CONST 
    0x1587: MSTORE v1583(0x0), v1582
    0x1588: v1588(0x4) = CONST 
    0x158a: v158a(0x20) = CONST 
    0x158e: MSTORE v158a(0x20), v1588(0x4)
    0x158f: v158f(0x40) = CONST 
    0x1593: v1593 = SHA3 v1583(0x0), v158f(0x40)
    0x1594: v1594 = CALLER 
    0x1597: v1597 = AND v157f(0xffffffffffffffffffffffffffffffffffffffff), v1594
    0x1599: MSTORE v1583(0x0), v1597
    0x159c: MSTORE v158a(0x20), v1593
    0x159f: v159f = SHA3 v1583(0x0), v158f(0x40)
    0x15a0: v15a0 = SLOAD v159f
    0x15a2: v15a2 = GT v1577arg0, v15a0
    0x15a3: v15a3 = ISZERO v15a2
    0x15a4: v15a4(0x15ac) = CONST 
    0x15a7: JUMPI v15a4(0x15ac), v15a3

    Begin block 0x15a8
    prev=[0x1577], succ=[]
    =================================
    0x15a8: v15a8(0x0) = CONST 
    0x15ab: REVERT v15a8(0x0), v15a8(0x0)

    Begin block 0x15ac
    prev=[0x1577], succ=[0x15e3]
    =================================
    0x15ad: v15ad(0x1) = CONST 
    0x15af: v15af(0xa0) = CONST 
    0x15b1: v15b1(0x2) = CONST 
    0x15b3: v15b3(0x10000000000000000000000000000000000000000) = EXP v15b1(0x2), v15af(0xa0)
    0x15b4: v15b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15b3(0x10000000000000000000000000000000000000000), v15ad(0x1)
    0x15b7: v15b7 = AND v1577arg2, v15b4(0xffffffffffffffffffffffffffffffffffffffff)
    0x15b8: v15b8(0x0) = CONST 
    0x15bc: MSTORE v15b8(0x0), v15b7
    0x15bd: v15bd(0x4) = CONST 
    0x15bf: v15bf(0x20) = CONST 
    0x15c3: MSTORE v15bf(0x20), v15bd(0x4)
    0x15c4: v15c4(0x40) = CONST 
    0x15c8: v15c8 = SHA3 v15b8(0x0), v15c4(0x40)
    0x15c9: v15c9 = CALLER 
    0x15cc: v15cc = AND v15b4(0xffffffffffffffffffffffffffffffffffffffff), v15c9
    0x15ce: MSTORE v15b8(0x0), v15cc
    0x15d1: MSTORE v15bf(0x20), v15c8
    0x15d2: v15d2 = SHA3 v15b8(0x0), v15c4(0x40)
    0x15d3: v15d3 = SLOAD v15d2
    0x15d4: v15d4(0x15e3) = CONST 
    0x15d9: v15d9(0xffffffff) = CONST 
    0x15de: v15de(0x1668) = CONST 
    0x15e1: v15e1(0x1668) = AND v15de(0x1668), v15d9(0xffffffff)
    0x15e2: v15e2_0 = CALLPRIVATE v15e1(0x1668), v1577arg0, v15d3, v15d4(0x15e3)

    Begin block 0x15e3
    prev=[0x15ac], succ=[0x1e934]
    =================================
    0x15e4: v15e4(0x1) = CONST 
    0x15e6: v15e6(0xa0) = CONST 
    0x15e8: v15e8(0x2) = CONST 
    0x15ea: v15ea(0x10000000000000000000000000000000000000000) = EXP v15e8(0x2), v15e6(0xa0)
    0x15eb: v15eb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15ea(0x10000000000000000000000000000000000000000), v15e4(0x1)
    0x15ee: v15ee = AND v1577arg2, v15eb(0xffffffffffffffffffffffffffffffffffffffff)
    0x15ef: v15ef(0x0) = CONST 
    0x15f3: MSTORE v15ef(0x0), v15ee
    0x15f4: v15f4(0x4) = CONST 
    0x15f6: v15f6(0x20) = CONST 
    0x15fa: MSTORE v15f6(0x20), v15f4(0x4)
    0x15fb: v15fb(0x40) = CONST 
    0x15ff: v15ff = SHA3 v15ef(0x0), v15fb(0x40)
    0x1600: v1600 = CALLER 
    0x1603: v1603 = AND v15eb(0xffffffffffffffffffffffffffffffffffffffff), v1600
    0x1605: MSTORE v15ef(0x0), v1603
    0x1608: MSTORE v15f6(0x20), v15ff
    0x1609: v1609 = SHA3 v15ef(0x0), v15fb(0x40)
    0x160a: SSTORE v1609, v15e2_0
    0x160b: v160b(0x1e934) = CONST 
    0x1611: v1611(0x140e) = CONST 
    0x1614: v1614_0 = CALLPRIVATE v1611(0x140e), v1577arg0, v1577arg1, v1577arg2, v160b(0x1e934)

    Begin block 0x1e934
    prev=[0x15e3], succ=[]
    =================================
    0x1e93b: RETURNPRIVATE v1577arg3, v1614_0

}

function 0x1615(v1615arg0, v1615arg1, v1615arg2) private {
    Begin block 0x1615
    prev=[], succ=[0x1620, 0x162f]
    =================================
    0x1618: v1618 = MUL v1615arg0, v1615arg1
    0x161a: v161a = ISZERO v1615arg1
    0x161c: v161c(0x162f) = CONST 
    0x161f: JUMPI v161c(0x162f), v161a

    Begin block 0x1620
    prev=[0x1615], succ=[0x162b, 0x162c]
    =================================
    0x1625: v1625 = ISZERO v1615arg1
    0x1626: v1626 = ISZERO v1625
    0x1627: v1627(0x162c) = CONST 
    0x162a: JUMPI v1627(0x162c), v1626

    Begin block 0x162b
    prev=[0x1620], succ=[]
    =================================
    0x162b: THROW 

    Begin block 0x162c
    prev=[0x1620], succ=[0x162f]
    =================================
    0x162d: v162d = DIV v1618, v1615arg1
    0x162e: v162e = EQ v162d, v1615arg0
    0xc368: vc368(0x162f) = CONST 
    0xc388: JUMP vc368(0x162f)

    Begin block 0x162f
    prev=[0x1615, 0x162c], succ=[0x1636, 0x1e95b]
    =================================
    0x162f_0x0: v162f_0 = PHI v161a, v162e
    0x1630: v1630 = ISZERO v162f_0
    0x1631: v1631 = ISZERO v1630
    0x1632: v1632(0x1e95b) = CONST 
    0x1635: JUMPI v1632(0x1e95b), v1631

    Begin block 0x1636
    prev=[0x162f], succ=[]
    =================================
    0x1636: v1636(0x0) = CONST 
    0x1639: REVERT v1636(0x0), v1636(0x0)

    Begin block 0x1e95b
    prev=[0x162f], succ=[]
    =================================
    0x1e960: RETURNPRIVATE v1615arg2, v1618

}

function 0x163a(v163aarg0, v163aarg1, v163aarg2) private {
    Begin block 0x163a
    prev=[], succ=[0x1644, 0x1648]
    =================================
    0x163b: v163b(0x0) = CONST 
    0x163f: v163f = GT v163aarg0, v163b(0x0)
    0x1640: v1640(0x1648) = CONST 
    0x1643: JUMPI v1640(0x1648), v163f

    Begin block 0x1644
    prev=[0x163a], succ=[]
    =================================
    0x1644: v1644(0x0) = CONST 
    0x1647: REVERT v1644(0x0), v1644(0x0)

    Begin block 0x1648
    prev=[0x163a], succ=[0x1652, 0x1653]
    =================================
    0x164c: v164c = ISZERO v163aarg0
    0x164d: v164d = ISZERO v164c
    0x164e: v164e(0x1653) = CONST 
    0x1651: JUMPI v164e(0x1653), v164d

    Begin block 0x1652
    prev=[0x1648], succ=[]
    =================================
    0x1652: THROW 

    Begin block 0x1653
    prev=[0x1648], succ=[]
    =================================
    0x1654: v1654 = DIV v163aarg1, v163aarg0
    0x165a: RETURNPRIVATE v163aarg2, v1654

}

function 0x165b(v165barg0, v165barg1, v165barg2) private {
    Begin block 0x165b
    prev=[], succ=[0x1e980]
    =================================
    0x165c: v165c(0x0) = CONST 
    0x165e: v165e(0x1e980) = CONST 
    0x1661: v1661 = CALLER 
    0x1664: v1664(0x140e) = CONST 
    0x1667: v1667_0 = CALLPRIVATE v1664(0x140e), v165barg0, v165barg1, v1661, v165e(0x1e980)

    Begin block 0x1e980
    prev=[0x165b], succ=[]
    =================================
    0x1e986: RETURNPRIVATE v165barg2, v1667_0

}

function 0x1668(v1668arg0, v1668arg1, v1668arg2) private {
    Begin block 0x1668
    prev=[], succ=[0x1673, 0x1677]
    =================================
    0x1669: v1669(0x0) = CONST 
    0x166d: v166d = GT v1668arg0, v1668arg1
    0x166e: v166e = ISZERO v166d
    0x166f: v166f(0x1677) = CONST 
    0x1672: JUMPI v166f(0x1677), v166e

    Begin block 0x1673
    prev=[0x1668], succ=[]
    =================================
    0x1673: v1673(0x0) = CONST 
    0x1676: REVERT v1673(0x0), v1673(0x0)

    Begin block 0x1677
    prev=[0x1668], succ=[]
    =================================
    0x167a: v167a = SUB v1668arg1, v1668arg0
    0x167c: RETURNPRIVATE v1668arg2, v167a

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
    prev=[0x22d], succ=[0x18730]
    =================================
    0x239: v239(0x18730) = CONST 
    0x23c: v23c(0x892) = CONST 
    0x23f: v23f_0, v23f_1 = CALLPRIVATE v23c(0x892), v239(0x18730)

    Begin block 0x18730
    prev=[0x238], succ=[0x2640x22d]
    =================================
    0x18731: v18731(0x40) = CONST 
    0x18733: v18733 = MLOAD v18731(0x40)
    0x18734: v18734(0x20) = CONST 
    0x18738: MSTORE v18733, v18734(0x20)
    0x1873c: v1873c = ADD v18733, v18734(0x20)
    0x18740: v18740 = MLOAD v23f_0
    0x18742: MSTORE v1873c, v18740
    0x18743: v18743(0x20) = CONST 
    0x18745: v18745 = ADD v18743(0x20), v1873c
    0x18749: v18749 = MLOAD v23f_0
    0x1874b: v1874b(0x20) = CONST 
    0x1874d: v1874d = ADD v1874b(0x20), v23f_0
    0x18752: v18752(0x0) = CONST 
    0x1b258: v1b258(0x264) = CONST 
    0x1b278: JUMP v1b258(0x264)

    Begin block 0x2640x22d
    prev=[0x18730, 0x26d0x22d], succ=[0x26d0x22d, 0x27c0x22d]
    =================================
    0x2640x22d_0x0: v26422d_0 = PHI v18752(0x0), v22d277
    0x2670x22d: v22d267 = LT v26422d_0, v18749
    0x2680x22d: v22d268 = ISZERO v22d267
    0x2690x22d: v22d269(0x27c) = CONST 
    0x26c0x22d: JUMPI v22d269(0x27c), v22d268

    Begin block 0x26d0x22d
    prev=[0x2640x22d], succ=[0x2640x22d]
    =================================
    0x26d0x22d_0x0: v26d22d_0 = PHI v18752(0x0), v22d277
    0x26f0x22d: v22d26f = ADD v1874d, v26d22d_0
    0x2700x22d: v22d270 = MLOAD v22d26f
    0x2730x22d: v22d273 = ADD v26d22d_0, v18745
    0x2740x22d: MSTORE v22d273, v22d270
    0x2750x22d: v22d275(0x20) = CONST 
    0x2770x22d: v22d277 = ADD v22d275(0x20), v26d22d_0
    0x2780x22d: v22d278(0x264) = CONST 
    0x27b0x22d: JUMP v22d278(0x264)

    Begin block 0x27c0x22d
    prev=[0x2640x22d], succ=[0x2a90x22d, 0x2900x22d]
    =================================
    0x2850x22d: v22d285 = ADD v18749, v18745
    0x2870x22d: v22d287(0x1f) = CONST 
    0x2890x22d: v22d289 = AND v22d287(0x1f), v18749
    0x28b0x22d: v22d28b = ISZERO v22d289
    0x28c0x22d: v22d28c(0x2a9) = CONST 
    0x28f0x22d: JUMPI v22d28c(0x2a9), v22d28b

    Begin block 0x2a90x22d
    prev=[0x27c0x22d, 0x2900x22d], succ=[]
    =================================
    0x2a90x22d_0x1: v2a922d_1 = PHI v22d2a6, v22d285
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
    0x37680x22d: v22d3768(0x2a9) = CONST 
    0x37880x22d: JUMP v22d3768(0x2a9)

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
    prev=[0x2b7], succ=[0x1b298]
    =================================
    0x2c3: v2c3(0x1b298) = CONST 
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
    0x2d8: v2d8_0 = CALLPRIVATE v2d5(0x930), v2d4, v2d1, v2c3(0x1b298)

    Begin block 0x1b298
    prev=[0x2c2], succ=[]
    =================================
    0x1b299: v1b299(0x40) = CONST 
    0x1b29b: v1b29b = MLOAD v1b299(0x40)
    0x1b29d: v1b29d = ISZERO v2d8_0
    0x1b29e: v1b29e = ISZERO v1b29d
    0x1b2a0: MSTORE v1b29b, v1b29e
    0x1b2a1: v1b2a1(0x20) = CONST 
    0x1b2a3: v1b2a3 = ADD v1b2a1(0x20), v1b29b
    0x1b2a4: v1b2a4(0x40) = CONST 
    0x1b2a6: v1b2a6 = MLOAD v1b2a4(0x40)
    0x1b2a9: v1b2a9 = SUB v1b2a3, v1b2a6
    0x1b2ab: RETURN v1b2a6, v1b2a9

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
    0x2f9: v2f9(0x1b2cb) = CONST 
    0x2fc: v2fc(0x96d) = CONST 
    0x2ff: JUMP v2fc(0x96d)

    Begin block 0x96d
    prev=[0x2f8], succ=[0x1b2cb]
    =================================
    0x96e: v96e(0x1) = CONST 
    0x970: v970 = SLOAD v96e(0x1)
    0x972: JUMP v2f9(0x1b2cb)

    Begin block 0x1b2cb
    prev=[0x96d], succ=[]
    =================================
    0x1b2cc: v1b2cc(0x40) = CONST 
    0x1b2ce: v1b2ce = MLOAD v1b2cc(0x40)
    0x1b2d1: MSTORE v1b2ce, v970
    0x1b2d2: v1b2d2(0x20) = CONST 
    0x1b2d4: v1b2d4 = ADD v1b2d2(0x20), v1b2ce
    0x1b2d5: v1b2d5(0x40) = CONST 
    0x1b2d7: v1b2d7 = MLOAD v1b2d5(0x40)
    0x1b2da: v1b2da = SUB v1b2d4, v1b2d7
    0x1b2dc: RETURN v1b2d7, v1b2da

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
    0x31e: v31e(0x1b2fc) = CONST 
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
    0x9ae: v9ae(0x1577) = CONST 
    0x9b1: v9b1_0 = CALLPRIVATE v9ae(0x1577), v335, v332, v32d, v9a8(0x9b2)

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
    prev=[0x9b2, 0xa39], succ=[0x1b2fc]
    =================================
    0xa50: va50(0x1) = CONST 
    0xa52: va52(0x0) = CONST 
    0xa55: va55 = SLOAD va52(0x0)
    0xa56: va56(0xff) = CONST 
    0xa58: va58(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va56(0xff)
    0xa59: va59 = AND va58(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va55
    0xa5b: SSTORE va52(0x0), va59
    0xa61: JUMP v31e(0x1b2fc)

    Begin block 0x1b2fc
    prev=[0xa4e], succ=[]
    =================================
    0x1b2fd: v1b2fd(0x40) = CONST 
    0x1b2ff: v1b2ff = MLOAD v1b2fd(0x40)
    0x1b301: v1b301 = ISZERO va50(0x1)
    0x1b302: v1b302 = ISZERO v1b301
    0x1b304: MSTORE v1b2ff, v1b302
    0x1b305: v1b305(0x20) = CONST 
    0x1b307: v1b307 = ADD v1b305(0x20), v1b2ff
    0x1b308: v1b308(0x40) = CONST 
    0x1b30a: v1b30a = MLOAD v1b308(0x40)
    0x1b30d: v1b30d = SUB v1b307, v1b30a
    0x1b30f: RETURN v1b30a, v1b30d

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
    0x36f: v36f(0x1b32f) = CONST 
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
    prev=[0xa93], succ=[0x1b32f]
    =================================
    0xaaa: vaaa(0x5) = CONST 
    0xaad: vaad = SLOAD vaaa(0x5)
    0xaae: vaae(0xff) = CONST 
    0xab0: vab0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vaae(0xff)
    0xab1: vab1 = AND vab0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vaad
    0xab3: SSTORE vaaa(0x5), vab1
    0xab4: vab4(0x1) = CONST 
    0xab7: JUMP v36f(0x1b32f)

    Begin block 0x1b32f
    prev=[0xaa8], succ=[]
    =================================
    0x1b330: v1b330(0x40) = CONST 
    0x1b332: v1b332 = MLOAD v1b330(0x40)
    0x1b334: v1b334 = ISZERO vab4(0x1)
    0x1b335: v1b335 = ISZERO v1b334
    0x1b337: MSTORE v1b332, v1b335
    0x1b338: v1b338(0x20) = CONST 
    0x1b33a: v1b33a = ADD v1b338(0x20), v1b332
    0x1b33b: v1b33b(0x40) = CONST 
    0x1b33d: v1b33d = MLOAD v1b33b(0x40)
    0x1b340: v1b340 = SUB v1b33a, v1b33d
    0x1b342: RETURN v1b33d, v1b340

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
    0x382: v382(0x1b362) = CONST 
    0x385: v385(0xab8) = CONST 
    0x388: JUMP v385(0xab8)

    Begin block 0xab8
    prev=[0x381], succ=[0x1b362]
    =================================
    0xab9: vab9(0x5ace3dce) = CONST 
    0xabf: JUMP v382(0x1b362)

    Begin block 0x1b362
    prev=[0xab8], succ=[]
    =================================
    0x1b363: v1b363(0x40) = CONST 
    0x1b365: v1b365 = MLOAD v1b363(0x40)
    0x1b368: MSTORE v1b365, vab9(0x5ace3dce)
    0x1b369: v1b369(0x20) = CONST 
    0x1b36b: v1b36b = ADD v1b369(0x20), v1b365
    0x1b36c: v1b36c(0x40) = CONST 
    0x1b36e: v1b36e = MLOAD v1b36c(0x40)
    0x1b371: v1b371 = SUB v1b36b, v1b36e
    0x1b373: RETURN v1b36e, v1b371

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
    0x395: v395(0x1b393) = CONST 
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
    prev=[0xb0e], succ=[0x1b393]
    =================================
    0xb95: vb95(0x1) = CONST 
    0xb97: vb97(0x0) = CONST 
    0xb9a: vb9a = SLOAD vb97(0x0)
    0xb9b: vb9b(0xff) = CONST 
    0xb9d: vb9d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vb9b(0xff)
    0xb9e: vb9e = AND vb9d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vb9a
    0xba0: SSTORE vb97(0x0), vb9e
    0xba2: JUMP v395(0x1b393)

    Begin block 0x1b393
    prev=[0xb93], succ=[]
    =================================
    0x1b394: v1b394(0x40) = CONST 
    0x1b396: v1b396 = MLOAD v1b394(0x40)
    0x1b398: v1b398 = ISZERO vb95(0x1)
    0x1b399: v1b399 = ISZERO v1b398
    0x1b39b: MSTORE v1b396, v1b399
    0x1b39c: v1b39c(0x20) = CONST 
    0x1b39e: v1b39e = ADD v1b39c(0x20), v1b396
    0x1b39f: v1b39f(0x40) = CONST 
    0x1b3a1: v1b3a1 = MLOAD v1b39f(0x40)
    0x1b3a4: v1b3a4 = SUB v1b39e, v1b3a1
    0x1b3a6: RETURN v1b3a1, v1b3a4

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
    0x3a8: v3a8(0x1b3c6) = CONST 
    0x3ab: v3ab(0xba3) = CONST 
    0x3ae: JUMP v3ab(0xba3)

    Begin block 0xba3
    prev=[0x3a7], succ=[0x1ea16]
    =================================
    0xba4: vba4(0x1f4) = CONST 
    0xba7: vba7(0x422ca8b0a00a425000000) = CONST 
    0x5f68: v5f68(0x1ea16) = CONST 
    0x5f88: JUMP v5f68(0x1ea16)

    Begin block 0x1ea16
    prev=[0xba3], succ=[0x1b3c6]
    =================================
    0x1ea17: v1ea17 = DIV vba7(0x422ca8b0a00a425000000), vba4(0x1f4)
    0x1ea19: JUMP v3a8(0x1b3c6)

    Begin block 0x1b3c6
    prev=[0x1ea16], succ=[]
    =================================
    0x1b3c7: v1b3c7(0x40) = CONST 
    0x1b3c9: v1b3c9 = MLOAD v1b3c7(0x40)
    0x1b3cc: MSTORE v1b3c9, v1ea17
    0x1b3cd: v1b3cd(0x20) = CONST 
    0x1b3cf: v1b3cf = ADD v1b3cd(0x20), v1b3c9
    0x1b3d0: v1b3d0(0x40) = CONST 
    0x1b3d2: v1b3d2 = MLOAD v1b3d0(0x40)
    0x1b3d5: v1b3d5 = SUB v1b3cf, v1b3d2
    0x1b3d7: RETURN v1b3d2, v1b3d5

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
    0x3bb: v3bb(0x1b3f7) = CONST 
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
    0xbe7: vbe7(0xcef) = CONST 
    0xbea: vbea_0 = CALLPRIVATE vbe7(0xcef), vbe4(0xbeb)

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
    prev=[0xbeb], succ=[0x1b3f7]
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
    0xc53: JUMP v3bb(0x1b3f7)

    Begin block 0x1b3f7
    prev=[0xbf5], succ=[]
    =================================
    0x1b3f8: v1b3f8(0x40) = CONST 
    0x1b3fa: v1b3fa = MLOAD v1b3f8(0x40)
    0x1b3fc: v1b3fc = ISZERO vc4d(0x1)
    0x1b3fd: v1b3fd = ISZERO v1b3fc
    0x1b3ff: MSTORE v1b3fa, v1b3fd
    0x1b400: v1b400(0x20) = CONST 
    0x1b402: v1b402 = ADD v1b400(0x20), v1b3fa
    0x1b403: v1b403(0x40) = CONST 
    0x1b405: v1b405 = MLOAD v1b403(0x40)
    0x1b408: v1b408 = SUB v1b402, v1b405
    0x1b40a: RETURN v1b405, v1b408

}

function proxyPurchase(address)() public {
    Begin block 0x3d3
    prev=[], succ=[0x1b42a]
    =================================
    0x3d4: v3d4(0x1b42a) = CONST 
    0x3d7: v3d7(0x1) = CONST 
    0x3d9: v3d9(0xa0) = CONST 
    0x3db: v3db(0x2) = CONST 
    0x3dd: v3dd(0x10000000000000000000000000000000000000000) = EXP v3db(0x2), v3d9(0xa0)
    0x3de: v3de(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3dd(0x10000000000000000000000000000000000000000), v3d7(0x1)
    0x3df: v3df(0x4) = CONST 
    0x3e1: v3e1 = CALLDATALOAD v3df(0x4)
    0x3e2: v3e2 = AND v3e1, v3de(0xffffffffffffffffffffffffffffffffffffffff)
    0x3e3: v3e3(0x732) = CONST 
    0x3e6: v3e6_0 = CALLPRIVATE v3e3(0x732), v3e2, v3d4(0x1b42a)

    Begin block 0x1b42a
    prev=[0x3d3], succ=[]
    =================================
    0x1b42b: v1b42b(0x40) = CONST 
    0x1b42d: v1b42d = MLOAD v1b42b(0x40)
    0x1b42f: v1b42f = ISZERO v3e6_0
    0x1b430: v1b430 = ISZERO v1b42f
    0x1b432: MSTORE v1b42d, v1b430
    0x1b433: v1b433(0x20) = CONST 
    0x1b435: v1b435 = ADD v1b433(0x20), v1b42d
    0x1b436: v1b436(0x40) = CONST 
    0x1b438: v1b438 = MLOAD v1b436(0x40)
    0x1b43b: v1b43b = SUB v1b435, v1b438
    0x1b43d: RETURN v1b438, v1b43b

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
    0x3f3: v3f3(0x1b45d) = CONST 
    0x3f6: v3f6(0xc54) = CONST 
    0x3f9: JUMP v3f6(0xc54)

    Begin block 0xc54
    prev=[0x3f2], succ=[0x1b45d]
    =================================
    0xc55: vc55(0xe) = CONST 
    0xc57: vc57 = SLOAD vc55(0xe)
    0xc59: JUMP v3f3(0x1b45d)

    Begin block 0x1b45d
    prev=[0xc54], succ=[]
    =================================
    0x1b45e: v1b45e(0x40) = CONST 
    0x1b460: v1b460 = MLOAD v1b45e(0x40)
    0x1b463: MSTORE v1b460, vc57
    0x1b464: v1b464(0x20) = CONST 
    0x1b466: v1b466 = ADD v1b464(0x20), v1b460
    0x1b467: v1b467(0x40) = CONST 
    0x1b469: v1b469 = MLOAD v1b467(0x40)
    0x1b46c: v1b46c = SUB v1b466, v1b469
    0x1b46e: RETURN v1b469, v1b46c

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
    0x406: v406(0x1b48e) = CONST 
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
    prev=[0xc6b], succ=[0x1b48e]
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
    0xcb7: JUMP v406(0x1b48e)

    Begin block 0x1b48e
    prev=[0xc86], succ=[]
    =================================
    0x1b48f: v1b48f(0x40) = CONST 
    0x1b491: v1b491 = MLOAD v1b48f(0x40)
    0x1b493: v1b493 = ISZERO vcb2(0x1)
    0x1b494: v1b494 = ISZERO v1b493
    0x1b496: MSTORE v1b491, v1b494
    0x1b497: v1b497(0x20) = CONST 
    0x1b499: v1b499 = ADD v1b497(0x20), v1b491
    0x1b49a: v1b49a(0x40) = CONST 
    0x1b49c: v1b49c = MLOAD v1b49a(0x40)
    0x1b49f: v1b49f = SUB v1b499, v1b49c
    0x1b4a1: RETURN v1b49c, v1b49f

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
    0x425: v425(0x1b4c1) = CONST 
    0x428: v428(0xcb8) = CONST 
    0x42b: JUMP v428(0xcb8)

    Begin block 0xcb8
    prev=[0x424], succ=[0x1b4c1]
    =================================
    0xcb9: vcb9(0xd) = CONST 
    0xcbb: vcbb = SLOAD vcb9(0xd)
    0xcbc: vcbc(0x1) = CONST 
    0xcbe: vcbe(0xa0) = CONST 
    0xcc0: vcc0(0x2) = CONST 
    0xcc2: vcc2(0x10000000000000000000000000000000000000000) = EXP vcc0(0x2), vcbe(0xa0)
    0xcc3: vcc3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcc2(0x10000000000000000000000000000000000000000), vcbc(0x1)
    0xcc4: vcc4 = AND vcc3(0xffffffffffffffffffffffffffffffffffffffff), vcbb
    0xcc6: JUMP v425(0x1b4c1)

    Begin block 0x1b4c1
    prev=[0xcb8], succ=[]
    =================================
    0x1b4c2: v1b4c2(0x40) = CONST 
    0x1b4c4: v1b4c4 = MLOAD v1b4c2(0x40)
    0x1b4c5: v1b4c5(0x1) = CONST 
    0x1b4c7: v1b4c7(0xa0) = CONST 
    0x1b4c9: v1b4c9(0x2) = CONST 
    0x1b4cb: v1b4cb(0x10000000000000000000000000000000000000000) = EXP v1b4c9(0x2), v1b4c7(0xa0)
    0x1b4cc: v1b4cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b4cb(0x10000000000000000000000000000000000000000), v1b4c5(0x1)
    0x1b4cf: v1b4cf = AND vcc4, v1b4cc(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b4d1: MSTORE v1b4c4, v1b4cf
    0x1b4d2: v1b4d2(0x20) = CONST 
    0x1b4d4: v1b4d4 = ADD v1b4d2(0x20), v1b4c4
    0x1b4d5: v1b4d5(0x40) = CONST 
    0x1b4d7: v1b4d7 = MLOAD v1b4d5(0x40)
    0x1b4da: v1b4da = SUB v1b4d4, v1b4d7
    0x1b4dc: RETURN v1b4d7, v1b4da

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
    prev=[0x448], succ=[0x1b4fc]
    =================================
    0x454: v454(0x1b4fc) = CONST 
    0x457: v457(0xcc7) = CONST 
    0x45a: v45a_0 = CALLPRIVATE v457(0xcc7), v454(0x1b4fc)

    Begin block 0x1b4fc
    prev=[0x453], succ=[]
    =================================
    0x1b4fd: v1b4fd(0x40) = CONST 
    0x1b4ff: v1b4ff = MLOAD v1b4fd(0x40)
    0x1b501: v1b501 = ISZERO v45a_0
    0x1b502: v1b502 = ISZERO v1b501
    0x1b504: MSTORE v1b4ff, v1b502
    0x1b505: v1b505(0x20) = CONST 
    0x1b507: v1b507 = ADD v1b505(0x20), v1b4ff
    0x1b508: v1b508(0x40) = CONST 
    0x1b50a: v1b50a = MLOAD v1b508(0x40)
    0x1b50d: v1b50d = SUB v1b507, v1b50a
    0x1b50f: RETURN v1b50a, v1b50d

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
    prev=[0x45b], succ=[0x1b52f]
    =================================
    0x467: v467(0x1b52f) = CONST 
    0x46a: v46a(0xcef) = CONST 
    0x46d: v46d_0 = CALLPRIVATE v46a(0xcef), v467(0x1b52f)

    Begin block 0x1b52f
    prev=[0x466], succ=[]
    =================================
    0x1b530: v1b530(0x40) = CONST 
    0x1b532: v1b532 = MLOAD v1b530(0x40)
    0x1b534: v1b534 = ISZERO v46d_0
    0x1b535: v1b535 = ISZERO v1b534
    0x1b537: MSTORE v1b532, v1b535
    0x1b538: v1b538(0x20) = CONST 
    0x1b53a: v1b53a = ADD v1b538(0x20), v1b532
    0x1b53b: v1b53b(0x40) = CONST 
    0x1b53d: v1b53d = MLOAD v1b53b(0x40)
    0x1b540: v1b540 = SUB v1b53a, v1b53d
    0x1b542: RETURN v1b53d, v1b540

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
    prev=[0x46e], succ=[0xd1e]
    =================================
    0x47a: v47a(0x1b562) = CONST 
    0x47d: v47d(0xd1e) = CONST 
    0x480: JUMP v47d(0xd1e)

    Begin block 0xd1e
    prev=[0x479], succ=[0x1b562]
    =================================
    0xd1f: vd1f(0x5) = CONST 
    0xd21: vd21 = SLOAD vd1f(0x5)
    0xd22: vd22(0xff) = CONST 
    0xd24: vd24 = AND vd22(0xff), vd21
    0xd26: JUMP v47a(0x1b562)

    Begin block 0x1b562
    prev=[0xd1e], succ=[]
    =================================
    0x1b563: v1b563(0x40) = CONST 
    0x1b565: v1b565 = MLOAD v1b563(0x40)
    0x1b567: v1b567 = ISZERO vd24
    0x1b568: v1b568 = ISZERO v1b567
    0x1b56a: MSTORE v1b565, v1b568
    0x1b56b: v1b56b(0x20) = CONST 
    0x1b56d: v1b56d = ADD v1b56b(0x20), v1b565
    0x1b56e: v1b56e(0x40) = CONST 
    0x1b570: v1b570 = MLOAD v1b56e(0x40)
    0x1b573: v1b573 = SUB v1b56d, v1b570
    0x1b575: RETURN v1b570, v1b573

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
    prev=[0x481], succ=[0xd27]
    =================================
    0x48d: v48d(0x1b595) = CONST 
    0x490: v490(0x1) = CONST 
    0x492: v492(0xa0) = CONST 
    0x494: v494(0x2) = CONST 
    0x496: v496(0x10000000000000000000000000000000000000000) = EXP v494(0x2), v492(0xa0)
    0x497: v497(0xffffffffffffffffffffffffffffffffffffffff) = SUB v496(0x10000000000000000000000000000000000000000), v490(0x1)
    0x498: v498(0x4) = CONST 
    0x49a: v49a = CALLDATALOAD v498(0x4)
    0x49b: v49b = AND v49a, v497(0xffffffffffffffffffffffffffffffffffffffff)
    0x49c: v49c(0xd27) = CONST 
    0x49f: JUMP v49c(0xd27)

    Begin block 0xd27
    prev=[0x48c], succ=[0x1b595]
    =================================
    0xd28: vd28(0x1) = CONST 
    0xd2a: vd2a(0xa0) = CONST 
    0xd2c: vd2c(0x2) = CONST 
    0xd2e: vd2e(0x10000000000000000000000000000000000000000) = EXP vd2c(0x2), vd2a(0xa0)
    0xd2f: vd2f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd2e(0x10000000000000000000000000000000000000000), vd28(0x1)
    0xd30: vd30 = AND vd2f(0xffffffffffffffffffffffffffffffffffffffff), v49b
    0xd31: vd31(0x0) = CONST 
    0xd35: MSTORE vd31(0x0), vd30
    0xd36: vd36(0x3) = CONST 
    0xd38: vd38(0x20) = CONST 
    0xd3a: MSTORE vd38(0x20), vd36(0x3)
    0xd3b: vd3b(0x40) = CONST 
    0xd3e: vd3e = SHA3 vd31(0x0), vd3b(0x40)
    0xd3f: vd3f = SLOAD vd3e
    0xd41: JUMP v48d(0x1b595)

    Begin block 0x1b595
    prev=[0xd27], succ=[]
    =================================
    0x1b596: v1b596(0x40) = CONST 
    0x1b598: v1b598 = MLOAD v1b596(0x40)
    0x1b59b: MSTORE v1b598, vd3f
    0x1b59c: v1b59c(0x20) = CONST 
    0x1b59e: v1b59e = ADD v1b59c(0x20), v1b598
    0x1b59f: v1b59f(0x40) = CONST 
    0x1b5a1: v1b5a1 = MLOAD v1b59f(0x40)
    0x1b5a4: v1b5a4 = SUB v1b59e, v1b5a1
    0x1b5a6: RETURN v1b5a1, v1b5a4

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
    prev=[0x4a0], succ=[0xd42]
    =================================
    0x4ac: v4ac(0x1b5c6) = CONST 
    0x4af: v4af(0xd42) = CONST 
    0x4b2: JUMP v4af(0xd42)

    Begin block 0xd42
    prev=[0x4ab], succ=[0x1e73f]
    =================================
    0xd43: vd43(0x1f4) = CONST 
    0xd46: vd46(0x152d02c7e14af6800000) = CONST 
    0xd51: vd51(0x1e73f) = CONST 
    0xd54: JUMP vd51(0x1e73f)

    Begin block 0x1e73f
    prev=[0xd42], succ=[0x1b5c6]
    =================================
    0x1e740: v1e740 = DIV vd46(0x152d02c7e14af6800000), vd43(0x1f4)
    0x1e742: JUMP v4ac(0x1b5c6)

    Begin block 0x1b5c6
    prev=[0x1e73f], succ=[]
    =================================
    0x1b5c7: v1b5c7(0x40) = CONST 
    0x1b5c9: v1b5c9 = MLOAD v1b5c7(0x40)
    0x1b5cc: MSTORE v1b5c9, v1e740
    0x1b5cd: v1b5cd(0x20) = CONST 
    0x1b5cf: v1b5cf = ADD v1b5cd(0x20), v1b5c9
    0x1b5d0: v1b5d0(0x40) = CONST 
    0x1b5d2: v1b5d2 = MLOAD v1b5d0(0x40)
    0x1b5d5: v1b5d5 = SUB v1b5cf, v1b5d2
    0x1b5d7: RETURN v1b5d2, v1b5d5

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
    prev=[0x4b3], succ=[0xd55]
    =================================
    0x4bf: v4bf(0x1b5f7) = CONST 
    0x4c2: v4c2(0xd55) = CONST 
    0x4c5: JUMP v4c2(0xd55)

    Begin block 0xd55
    prev=[0x4be], succ=[0x1b5f7]
    =================================
    0xd56: vd56(0x4c4b40) = CONST 
    0xd5b: JUMP v4bf(0x1b5f7)

    Begin block 0x1b5f7
    prev=[0xd55], succ=[]
    =================================
    0x1b5f8: v1b5f8(0x40) = CONST 
    0x1b5fa: v1b5fa = MLOAD v1b5f8(0x40)
    0x1b5fd: MSTORE v1b5fa, vd56(0x4c4b40)
    0x1b5fe: v1b5fe(0x20) = CONST 
    0x1b600: v1b600 = ADD v1b5fe(0x20), v1b5fa
    0x1b601: v1b601(0x40) = CONST 
    0x1b603: v1b603 = MLOAD v1b601(0x40)
    0x1b606: v1b606 = SUB v1b600, v1b603
    0x1b608: RETURN v1b603, v1b606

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
    prev=[0x4c6], succ=[0xd5c]
    =================================
    0x4d2: v4d2(0x1b628) = CONST 
    0x4d5: v4d5(0xd5c) = CONST 
    0x4d8: JUMP v4d5(0xd5c)

    Begin block 0xd5c
    prev=[0x4d1], succ=[0xd69, 0xd6d]
    =================================
    0xd5d: vd5d(0x0) = CONST 
    0xd60: vd60 = SLOAD vd5d(0x0)
    0xd61: vd61(0xff) = CONST 
    0xd63: vd63 = AND vd61(0xff), vd60
    0xd64: vd64 = ISZERO vd63
    0xd65: vd65(0xd6d) = CONST 
    0xd68: JUMPI vd65(0xd6d), vd64

    Begin block 0xd69
    prev=[0xd5c], succ=[]
    =================================
    0xd69: vd69(0x0) = CONST 
    0xd6c: REVERT vd69(0x0), vd69(0x0)

    Begin block 0xd6d
    prev=[0xd5c], succ=[0xd8a, 0xd8e]
    =================================
    0xd6e: vd6e(0x5) = CONST 
    0xd70: vd70 = SLOAD vd6e(0x5)
    0xd71: vd71 = CALLER 
    0xd72: vd72(0x1) = CONST 
    0xd74: vd74(0xa0) = CONST 
    0xd76: vd76(0x2) = CONST 
    0xd78: vd78(0x10000000000000000000000000000000000000000) = EXP vd76(0x2), vd74(0xa0)
    0xd79: vd79(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd78(0x10000000000000000000000000000000000000000), vd72(0x1)
    0xd7c: vd7c = AND vd79(0xffffffffffffffffffffffffffffffffffffffff), vd71
    0xd7d: vd7d(0x10000) = CONST 
    0xd83: vd83 = DIV vd70, vd7d(0x10000)
    0xd84: vd84 = AND vd83, vd79(0xffffffffffffffffffffffffffffffffffffffff)
    0xd85: vd85 = EQ vd84, vd7c
    0xd86: vd86(0xd8e) = CONST 
    0xd89: JUMPI vd86(0xd8e), vd85

    Begin block 0xd8a
    prev=[0xd6d], succ=[]
    =================================
    0xd8a: vd8a(0x0) = CONST 
    0xd8d: REVERT vd8a(0x0), vd8a(0x0)

    Begin block 0xd8e
    prev=[0xd6d], succ=[0x1b628]
    =================================
    0xd8f: vd8f(0x5) = CONST 
    0xd91: vd91 = SLOAD vd8f(0x5)
    0xd92: vd92(0xc) = CONST 
    0xd94: vd94 = SLOAD vd92(0xc)
    0xd95: vd95(0x1) = CONST 
    0xd97: vd97(0xa0) = CONST 
    0xd99: vd99(0x2) = CONST 
    0xd9b: vd9b(0x10000000000000000000000000000000000000000) = EXP vd99(0x2), vd97(0xa0)
    0xd9c: vd9c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd9b(0x10000000000000000000000000000000000000000), vd95(0x1)
    0xd9d: vd9d(0x10000) = CONST 
    0xda3: vda3 = DIV vd91, vd9d(0x10000)
    0xda5: vda5 = AND vd9c(0xffffffffffffffffffffffffffffffffffffffff), vda3
    0xda7: vda7 = AND vd9c(0xffffffffffffffffffffffffffffffffffffffff), vd94
    0xda8: vda8(0x2748503f8f31d8071821d1d5144384ba6a465036cda17fa1629a8a2509ccee0e) = CONST 
    0xdc9: vdc9(0x40) = CONST 
    0xdcb: vdcb = MLOAD vdc9(0x40)
    0xdcc: vdcc(0x40) = CONST 
    0xdce: vdce = MLOAD vdcc(0x40)
    0xdd1: vdd1 = SUB vdcb, vdce
    0xdd3: LOG3 vdce, vdd1, vda8(0x2748503f8f31d8071821d1d5144384ba6a465036cda17fa1629a8a2509ccee0e), vda7, vda5
    0xdd5: vdd5(0x5) = CONST 
    0xdd7: vdd7 = SLOAD vdd5(0x5)
    0xdd8: vdd8(0xc) = CONST 
    0xddb: vddb = SLOAD vdd8(0xc)
    0xddc: vddc(0x10000) = CONST 
    0xde2: vde2 = DIV vdd7, vddc(0x10000)
    0xde3: vde3(0x1) = CONST 
    0xde5: vde5(0xa0) = CONST 
    0xde7: vde7(0x2) = CONST 
    0xde9: vde9(0x10000000000000000000000000000000000000000) = EXP vde7(0x2), vde5(0xa0)
    0xdea: vdea(0xffffffffffffffffffffffffffffffffffffffff) = SUB vde9(0x10000000000000000000000000000000000000000), vde3(0x1)
    0xdeb: vdeb = AND vdea(0xffffffffffffffffffffffffffffffffffffffff), vde2
    0xdec: vdec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe01: ve01(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vdec(0xffffffffffffffffffffffffffffffffffffffff)
    0xe04: ve04 = AND vddb, ve01(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xe08: ve08 = OR ve04, vdeb
    0xe0a: SSTORE vdd8(0xc), ve08
    0xe0b: ve0b(0x1) = CONST 
    0xe0e: JUMP v4d2(0x1b628)

    Begin block 0x1b628
    prev=[0xd8e], succ=[]
    =================================
    0x1b629: v1b629(0x40) = CONST 
    0x1b62b: v1b62b = MLOAD v1b629(0x40)
    0x1b62d: v1b62d = ISZERO ve0b(0x1)
    0x1b62e: v1b62e = ISZERO v1b62d
    0x1b630: MSTORE v1b62b, v1b62e
    0x1b631: v1b631(0x20) = CONST 
    0x1b633: v1b633 = ADD v1b631(0x20), v1b62b
    0x1b634: v1b634(0x40) = CONST 
    0x1b636: v1b636 = MLOAD v1b634(0x40)
    0x1b639: v1b639 = SUB v1b633, v1b636
    0x1b63b: RETURN v1b636, v1b639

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
    prev=[0x4d9], succ=[0xe0f]
    =================================
    0x4e5: v4e5(0x1b65b) = CONST 
    0x4e8: v4e8(0xe0f) = CONST 
    0x4eb: JUMP v4e8(0xe0f)

    Begin block 0xe0f
    prev=[0x4e4], succ=[0x1b65b]
    =================================
    0xe10: ve10(0x6) = CONST 
    0xe12: ve12 = SLOAD ve10(0x6)
    0xe13: ve13(0x1) = CONST 
    0xe15: ve15(0xa0) = CONST 
    0xe17: ve17(0x2) = CONST 
    0xe19: ve19(0x10000000000000000000000000000000000000000) = EXP ve17(0x2), ve15(0xa0)
    0xe1a: ve1a(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve19(0x10000000000000000000000000000000000000000), ve13(0x1)
    0xe1b: ve1b = AND ve1a(0xffffffffffffffffffffffffffffffffffffffff), ve12
    0xe1d: JUMP v4e5(0x1b65b)

    Begin block 0x1b65b
    prev=[0xe0f], succ=[]
    =================================
    0x1b65c: v1b65c(0x40) = CONST 
    0x1b65e: v1b65e = MLOAD v1b65c(0x40)
    0x1b65f: v1b65f(0x1) = CONST 
    0x1b661: v1b661(0xa0) = CONST 
    0x1b663: v1b663(0x2) = CONST 
    0x1b665: v1b665(0x10000000000000000000000000000000000000000) = EXP v1b663(0x2), v1b661(0xa0)
    0x1b666: v1b666(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b665(0x10000000000000000000000000000000000000000), v1b65f(0x1)
    0x1b669: v1b669 = AND ve1b, v1b666(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b66b: MSTORE v1b65e, v1b669
    0x1b66c: v1b66c(0x20) = CONST 
    0x1b66e: v1b66e = ADD v1b66c(0x20), v1b65e
    0x1b66f: v1b66f(0x40) = CONST 
    0x1b671: v1b671 = MLOAD v1b66f(0x40)
    0x1b674: v1b674 = SUB v1b66e, v1b671
    0x1b676: RETURN v1b671, v1b674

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
    prev=[0x4ec], succ=[0xe1e]
    =================================
    0x4f8: v4f8(0x4ff) = CONST 
    0x4fb: v4fb(0xe1e) = CONST 
    0x4fe: JUMP v4fb(0xe1e)

    Begin block 0xe1e
    prev=[0x4f7], succ=[0xe2a, 0xe2e]
    =================================
    0xe1f: ve1f(0x0) = CONST 
    0xe21: ve21 = SLOAD ve1f(0x0)
    0xe22: ve22(0xff) = CONST 
    0xe24: ve24 = AND ve22(0xff), ve21
    0xe25: ve25 = ISZERO ve24
    0xe26: ve26(0xe2e) = CONST 
    0xe29: JUMPI ve26(0xe2e), ve25

    Begin block 0xe2a
    prev=[0xe1e], succ=[]
    =================================
    0xe2a: ve2a(0x0) = CONST 
    0xe2d: REVERT ve2a(0x0), ve2a(0x0)

    Begin block 0xe2e
    prev=[0xe1e], succ=[0xe45, 0xe49]
    =================================
    0xe2f: ve2f(0xc) = CONST 
    0xe31: ve31 = SLOAD ve2f(0xc)
    0xe32: ve32 = CALLER 
    0xe33: ve33(0x1) = CONST 
    0xe35: ve35(0xa0) = CONST 
    0xe37: ve37(0x2) = CONST 
    0xe39: ve39(0x10000000000000000000000000000000000000000) = EXP ve37(0x2), ve35(0xa0)
    0xe3a: ve3a(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve39(0x10000000000000000000000000000000000000000), ve33(0x1)
    0xe3d: ve3d = AND ve3a(0xffffffffffffffffffffffffffffffffffffffff), ve32
    0xe3f: ve3f = AND ve31, ve3a(0xffffffffffffffffffffffffffffffffffffffff)
    0xe40: ve40 = EQ ve3f, ve3d
    0xe41: ve41(0xe49) = CONST 
    0xe44: JUMPI ve41(0xe49), ve40

    Begin block 0xe45
    prev=[0xe2e], succ=[]
    =================================
    0xe45: ve45(0x0) = CONST 
    0xe48: REVERT ve45(0x0), ve45(0x0)

    Begin block 0xe49
    prev=[0xe2e], succ=[0xe55, 0xe59]
    =================================
    0xe4a: ve4a(0x5) = CONST 
    0xe4c: ve4c = SLOAD ve4a(0x5)
    0xe4d: ve4d(0xff) = CONST 
    0xe4f: ve4f = AND ve4d(0xff), ve4c
    0xe50: ve50 = ISZERO ve4f
    0xe51: ve51(0xe59) = CONST 
    0xe54: JUMPI ve51(0xe59), ve50

    Begin block 0xe55
    prev=[0xe49], succ=[]
    =================================
    0xe55: ve55(0x0) = CONST 
    0xe58: REVERT ve55(0x0), ve55(0x0)

    Begin block 0xe59
    prev=[0xe49], succ=[0xe6a, 0xe6e]
    =================================
    0xe5a: ve5a(0x1) = CONST 
    0xe5c: ve5c(0xa0) = CONST 
    0xe5e: ve5e(0x2) = CONST 
    0xe60: ve60(0x10000000000000000000000000000000000000000) = EXP ve5e(0x2), ve5c(0xa0)
    0xe61: ve61(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve60(0x10000000000000000000000000000000000000000), ve5a(0x1)
    0xe62: ve62 = ADDRESS 
    0xe63: ve63 = AND ve62, ve61(0xffffffffffffffffffffffffffffffffffffffff)
    0xe64: ve64 = BALANCE ve63
    0xe65: ve65 = ISZERO ve64
    0xe66: ve66(0xe6e) = CONST 
    0xe69: JUMPI ve66(0xe6e), ve65

    Begin block 0xe6a
    prev=[0xe59], succ=[]
    =================================
    0xe6a: ve6a(0x0) = CONST 
    0xe6d: REVERT ve6a(0x0), ve6a(0x0)

    Begin block 0xe6e
    prev=[0xe59], succ=[]
    =================================
    0xe6f: ve6f(0xc) = CONST 
    0xe71: ve71 = SLOAD ve6f(0xc)
    0xe72: ve72(0x1) = CONST 
    0xe74: ve74(0xa0) = CONST 
    0xe76: ve76(0x2) = CONST 
    0xe78: ve78(0x10000000000000000000000000000000000000000) = EXP ve76(0x2), ve74(0xa0)
    0xe79: ve79(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve78(0x10000000000000000000000000000000000000000), ve72(0x1)
    0xe7a: ve7a = AND ve79(0xffffffffffffffffffffffffffffffffffffffff), ve71
    0xe7b: SELFDESTRUCT ve7a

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
    prev=[0x501], succ=[0xe7c]
    =================================
    0x50d: v50d(0x1b696) = CONST 
    0x510: v510(0xe7c) = CONST 
    0x513: JUMP v510(0xe7c)

    Begin block 0xe7c
    prev=[0x50c], succ=[0x1b696]
    =================================
    0xe7d: ve7d(0x5) = CONST 
    0xe7f: ve7f = SLOAD ve7d(0x5)
    0xe80: ve80(0x100) = CONST 
    0xe84: ve84 = DIV ve7f, ve80(0x100)
    0xe85: ve85(0xff) = CONST 
    0xe87: ve87 = AND ve85(0xff), ve84
    0xe89: JUMP v50d(0x1b696)

    Begin block 0x1b696
    prev=[0xe7c], succ=[]
    =================================
    0x1b697: v1b697(0x40) = CONST 
    0x1b699: v1b699 = MLOAD v1b697(0x40)
    0x1b69b: v1b69b = ISZERO ve87
    0x1b69c: v1b69c = ISZERO v1b69b
    0x1b69e: MSTORE v1b699, v1b69c
    0x1b69f: v1b69f(0x20) = CONST 
    0x1b6a1: v1b6a1 = ADD v1b69f(0x20), v1b699
    0x1b6a2: v1b6a2(0x40) = CONST 
    0x1b6a4: v1b6a4 = MLOAD v1b6a2(0x40)
    0x1b6a7: v1b6a7 = SUB v1b6a1, v1b6a4
    0x1b6a9: RETURN v1b6a4, v1b6a7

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
    prev=[0x514], succ=[0xe8a]
    =================================
    0x520: v520(0x1b6c9) = CONST 
    0x523: v523(0x1) = CONST 
    0x525: v525(0xa0) = CONST 
    0x527: v527(0x2) = CONST 
    0x529: v529(0x10000000000000000000000000000000000000000) = EXP v527(0x2), v525(0xa0)
    0x52a: v52a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v529(0x10000000000000000000000000000000000000000), v523(0x1)
    0x52b: v52b(0x4) = CONST 
    0x52d: v52d = CALLDATALOAD v52b(0x4)
    0x52e: v52e = AND v52d, v52a(0xffffffffffffffffffffffffffffffffffffffff)
    0x52f: v52f(0xe8a) = CONST 
    0x532: JUMP v52f(0xe8a)

    Begin block 0xe8a
    prev=[0x51f], succ=[0x1b6c9]
    =================================
    0xe8b: ve8b(0x8) = CONST 
    0xe8d: ve8d(0x20) = CONST 
    0xe8f: MSTORE ve8d(0x20), ve8b(0x8)
    0xe90: ve90(0x0) = CONST 
    0xe94: MSTORE ve90(0x0), v52e
    0xe95: ve95(0x40) = CONST 
    0xe98: ve98 = SHA3 ve90(0x0), ve95(0x40)
    0xe99: ve99 = SLOAD ve98
    0xe9a: ve9a(0xff) = CONST 
    0xe9c: ve9c = AND ve9a(0xff), ve99
    0xe9e: JUMP v520(0x1b6c9)

    Begin block 0x1b6c9
    prev=[0xe8a], succ=[]
    =================================
    0x1b6ca: v1b6ca(0x40) = CONST 
    0x1b6cc: v1b6cc = MLOAD v1b6ca(0x40)
    0x1b6ce: v1b6ce = ISZERO ve9c
    0x1b6cf: v1b6cf = ISZERO v1b6ce
    0x1b6d1: MSTORE v1b6cc, v1b6cf
    0x1b6d2: v1b6d2(0x20) = CONST 
    0x1b6d4: v1b6d4 = ADD v1b6d2(0x20), v1b6cc
    0x1b6d5: v1b6d5(0x40) = CONST 
    0x1b6d7: v1b6d7 = MLOAD v1b6d5(0x40)
    0x1b6da: v1b6da = SUB v1b6d4, v1b6d7
    0x1b6dc: RETURN v1b6d7, v1b6da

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
    prev=[0x533], succ=[0xe9f]
    =================================
    0x53f: v53f(0x1b6fc) = CONST 
    0x542: v542(0xe9f) = CONST 
    0x545: JUMP v542(0xe9f)

    Begin block 0xe9f
    prev=[0x53e], succ=[0x1b6fc]
    =================================
    0xea0: vea0(0xc) = CONST 
    0xea2: vea2 = SLOAD vea0(0xc)
    0xea3: vea3(0x1) = CONST 
    0xea5: vea5(0xa0) = CONST 
    0xea7: vea7(0x2) = CONST 
    0xea9: vea9(0x10000000000000000000000000000000000000000) = EXP vea7(0x2), vea5(0xa0)
    0xeaa: veaa(0xffffffffffffffffffffffffffffffffffffffff) = SUB vea9(0x10000000000000000000000000000000000000000), vea3(0x1)
    0xeab: veab = AND veaa(0xffffffffffffffffffffffffffffffffffffffff), vea2
    0xead: JUMP v53f(0x1b6fc)

    Begin block 0x1b6fc
    prev=[0xe9f], succ=[]
    =================================
    0x1b6fd: v1b6fd(0x40) = CONST 
    0x1b6ff: v1b6ff = MLOAD v1b6fd(0x40)
    0x1b700: v1b700(0x1) = CONST 
    0x1b702: v1b702(0xa0) = CONST 
    0x1b704: v1b704(0x2) = CONST 
    0x1b706: v1b706(0x10000000000000000000000000000000000000000) = EXP v1b704(0x2), v1b702(0xa0)
    0x1b707: v1b707(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b706(0x10000000000000000000000000000000000000000), v1b700(0x1)
    0x1b70a: v1b70a = AND veab, v1b707(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b70c: MSTORE v1b6ff, v1b70a
    0x1b70d: v1b70d(0x20) = CONST 
    0x1b70f: v1b70f = ADD v1b70d(0x20), v1b6ff
    0x1b710: v1b710(0x40) = CONST 
    0x1b712: v1b712 = MLOAD v1b710(0x40)
    0x1b715: v1b715 = SUB v1b70f, v1b712
    0x1b717: RETURN v1b712, v1b715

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
    prev=[0x546], succ=[0x1b737]
    =================================
    0x552: v552(0x1b737) = CONST 
    0x555: v555(0x4) = CONST 
    0x557: v557 = CALLDATALOAD v555(0x4)
    0x558: v558(0xeae) = CONST 
    0x55b: v55b_0 = CALLPRIVATE v558(0xeae), v557, v552(0x1b737)

    Begin block 0x1b737
    prev=[0x551], succ=[]
    =================================
    0x1b738: v1b738(0x40) = CONST 
    0x1b73a: v1b73a = MLOAD v1b738(0x40)
    0x1b73d: MSTORE v1b73a, v55b_0
    0x1b73e: v1b73e(0x20) = CONST 
    0x1b740: v1b740 = ADD v1b73e(0x20), v1b73a
    0x1b741: v1b741(0x40) = CONST 
    0x1b743: v1b743 = MLOAD v1b741(0x40)
    0x1b746: v1b746 = SUB v1b740, v1b743
    0x1b748: RETURN v1b743, v1b746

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
    prev=[0x55c], succ=[0x1b768]
    =================================
    0x568: v568(0x1b768) = CONST 
    0x56b: v56b(0xeda) = CONST 
    0x56e: v56e_0, v56e_1 = CALLPRIVATE v56b(0xeda), v568(0x1b768)

    Begin block 0x1b768
    prev=[0x567], succ=[0x2640x55c]
    =================================
    0x1b769: v1b769(0x40) = CONST 
    0x1b76b: v1b76b = MLOAD v1b769(0x40)
    0x1b76c: v1b76c(0x20) = CONST 
    0x1b770: MSTORE v1b76b, v1b76c(0x20)
    0x1b774: v1b774 = ADD v1b76b, v1b76c(0x20)
    0x1b778: v1b778 = MLOAD v56e_0
    0x1b77a: MSTORE v1b774, v1b778
    0x1b77b: v1b77b(0x20) = CONST 
    0x1b77d: v1b77d = ADD v1b77b(0x20), v1b774
    0x1b781: v1b781 = MLOAD v56e_0
    0x1b783: v1b783(0x20) = CONST 
    0x1b785: v1b785 = ADD v1b783(0x20), v56e_0
    0x1b78a: v1b78a(0x0) = CONST 
    0x1e290: v1e290(0x264) = CONST 
    0x1e2b0: JUMP v1e290(0x264)

    Begin block 0x2640x55c
    prev=[0x1b768, 0x26d0x55c], succ=[0x26d0x55c, 0x27c0x55c]
    =================================
    0x2640x55c_0x0: v26455c_0 = PHI v1b78a(0x0), v55c277
    0x2670x55c: v55c267 = LT v26455c_0, v1b781
    0x2680x55c: v55c268 = ISZERO v55c267
    0x2690x55c: v55c269(0x27c) = CONST 
    0x26c0x55c: JUMPI v55c269(0x27c), v55c268

    Begin block 0x26d0x55c
    prev=[0x2640x55c], succ=[0x2640x55c]
    =================================
    0x26d0x55c_0x0: v26d55c_0 = PHI v1b78a(0x0), v55c277
    0x26f0x55c: v55c26f = ADD v1b785, v26d55c_0
    0x2700x55c: v55c270 = MLOAD v55c26f
    0x2730x55c: v55c273 = ADD v26d55c_0, v1b77d
    0x2740x55c: MSTORE v55c273, v55c270
    0x2750x55c: v55c275(0x20) = CONST 
    0x2770x55c: v55c277 = ADD v55c275(0x20), v26d55c_0
    0x2780x55c: v55c278(0x264) = CONST 
    0x27b0x55c: JUMP v55c278(0x264)

    Begin block 0x27c0x55c
    prev=[0x2640x55c], succ=[0x2a90x55c, 0x2900x55c]
    =================================
    0x2850x55c: v55c285 = ADD v1b781, v1b77d
    0x2870x55c: v55c287(0x1f) = CONST 
    0x2890x55c: v55c289 = AND v55c287(0x1f), v1b781
    0x28b0x55c: v55c28b = ISZERO v55c289
    0x28c0x55c: v55c28c(0x2a9) = CONST 
    0x28f0x55c: JUMPI v55c28c(0x2a9), v55c28b

    Begin block 0x2a90x55c
    prev=[0x2900x55c, 0x27c0x55c], succ=[]
    =================================
    0x2a90x55c_0x1: v2a955c_1 = PHI v55c2a6, v55c285
    0x2af0x55c: v55c2af(0x40) = CONST 
    0x2b10x55c: v55c2b1 = MLOAD v55c2af(0x40)
    0x2b40x55c: v55c2b4 = SUB v2a955c_1, v55c2b1
    0x2b60x55c: RETURN v55c2b1, v55c2b4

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
    0x37680x55c: v55c3768(0x2a9) = CONST 
    0x37880x55c: JUMP v55c3768(0x2a9)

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
    prev=[0x56f], succ=[0xf45]
    =================================
    0x57b: v57b(0x1e2d0) = CONST 
    0x57e: v57e(0xf45) = CONST 
    0x581: JUMP v57e(0xf45)

    Begin block 0xf45
    prev=[0x57a], succ=[0x1e800]
    =================================
    0xf46: vf46(0x1f4) = CONST 
    0xf49: vf49(0x32d26d12e980b600000) = CONST 
    0xf54: vf54(0x1e800) = CONST 
    0xf57: JUMP vf54(0x1e800)

    Begin block 0x1e800
    prev=[0xf45], succ=[0x1e2d0]
    =================================
    0x1e801: v1e801 = DIV vf49(0x32d26d12e980b600000), vf46(0x1f4)
    0x1e803: JUMP v57b(0x1e2d0)

    Begin block 0x1e2d0
    prev=[0x1e800], succ=[]
    =================================
    0x1e2d1: v1e2d1(0x40) = CONST 
    0x1e2d3: v1e2d3 = MLOAD v1e2d1(0x40)
    0x1e2d6: MSTORE v1e2d3, v1e801
    0x1e2d7: v1e2d7(0x20) = CONST 
    0x1e2d9: v1e2d9 = ADD v1e2d7(0x20), v1e2d3
    0x1e2da: v1e2da(0x40) = CONST 
    0x1e2dc: v1e2dc = MLOAD v1e2da(0x40)
    0x1e2df: v1e2df = SUB v1e2d9, v1e2dc
    0x1e2e1: RETURN v1e2dc, v1e2df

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
    prev=[0x582], succ=[0x1e301]
    =================================
    0x58e: v58e(0x1e301) = CONST 
    0x591: v591(0x4) = CONST 
    0x593: v593 = CALLDATALOAD v591(0x4)
    0x594: v594(0xf58) = CONST 
    0x597: v597_0 = CALLPRIVATE v594(0xf58), v593, v58e(0x1e301)

    Begin block 0x1e301
    prev=[0x58d], succ=[]
    =================================
    0x1e302: v1e302(0x40) = CONST 
    0x1e304: v1e304 = MLOAD v1e302(0x40)
    0x1e307: MSTORE v1e304, v597_0
    0x1e308: v1e308(0x20) = CONST 
    0x1e30a: v1e30a = ADD v1e308(0x20), v1e304
    0x1e30b: v1e30b(0x40) = CONST 
    0x1e30d: v1e30d = MLOAD v1e30b(0x40)
    0x1e310: v1e310 = SUB v1e30a, v1e30d
    0x1e312: RETURN v1e30d, v1e310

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
    prev=[0x598], succ=[0x1021]
    =================================
    0x5a4: v5a4(0x1e332) = CONST 
    0x5a7: v5a7(0x1) = CONST 
    0x5a9: v5a9(0xa0) = CONST 
    0x5ab: v5ab(0x2) = CONST 
    0x5ad: v5ad(0x10000000000000000000000000000000000000000) = EXP v5ab(0x2), v5a9(0xa0)
    0x5ae: v5ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ad(0x10000000000000000000000000000000000000000), v5a7(0x1)
    0x5af: v5af(0x4) = CONST 
    0x5b1: v5b1 = CALLDATALOAD v5af(0x4)
    0x5b2: v5b2 = AND v5b1, v5ae(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b3: v5b3(0x1021) = CONST 
    0x5b6: JUMP v5b3(0x1021)

    Begin block 0x1021
    prev=[0x5a3], succ=[0x102e, 0x1032]
    =================================
    0x1022: v1022(0x0) = CONST 
    0x1025: v1025 = SLOAD v1022(0x0)
    0x1026: v1026(0xff) = CONST 
    0x1028: v1028 = AND v1026(0xff), v1025
    0x1029: v1029 = ISZERO v1028
    0x102a: v102a(0x1032) = CONST 
    0x102d: JUMPI v102a(0x1032), v1029

    Begin block 0x102e
    prev=[0x1021], succ=[]
    =================================
    0x102e: v102e(0x0) = CONST 
    0x1031: REVERT v102e(0x0), v102e(0x0)

    Begin block 0x1032
    prev=[0x1021], succ=[0x1049, 0x104d]
    =================================
    0x1033: v1033(0xc) = CONST 
    0x1035: v1035 = SLOAD v1033(0xc)
    0x1036: v1036 = CALLER 
    0x1037: v1037(0x1) = CONST 
    0x1039: v1039(0xa0) = CONST 
    0x103b: v103b(0x2) = CONST 
    0x103d: v103d(0x10000000000000000000000000000000000000000) = EXP v103b(0x2), v1039(0xa0)
    0x103e: v103e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v103d(0x10000000000000000000000000000000000000000), v1037(0x1)
    0x1041: v1041 = AND v103e(0xffffffffffffffffffffffffffffffffffffffff), v1036
    0x1043: v1043 = AND v1035, v103e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1044: v1044 = EQ v1043, v1041
    0x1045: v1045(0x104d) = CONST 
    0x1048: JUMPI v1045(0x104d), v1044

    Begin block 0x1049
    prev=[0x1032], succ=[]
    =================================
    0x1049: v1049(0x0) = CONST 
    0x104c: REVERT v1049(0x0), v1049(0x0)

    Begin block 0x104d
    prev=[0x1032], succ=[0x1e332]
    =================================
    0x104f: v104f(0x1) = CONST 
    0x1051: v1051(0xa0) = CONST 
    0x1053: v1053(0x2) = CONST 
    0x1055: v1055(0x10000000000000000000000000000000000000000) = EXP v1053(0x2), v1051(0xa0)
    0x1056: v1056(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1055(0x10000000000000000000000000000000000000000), v104f(0x1)
    0x1057: v1057 = AND v1056(0xffffffffffffffffffffffffffffffffffffffff), v5b2
    0x1058: v1058(0xbc48fdaddfcfb54d36a0ac4d7e52f46cdf854784b9c0978d385a35e8383262d4) = CONST 
    0x1079: v1079(0x40) = CONST 
    0x107b: v107b = MLOAD v1079(0x40)
    0x107c: v107c(0x40) = CONST 
    0x107e: v107e = MLOAD v107c(0x40)
    0x1081: v1081 = SUB v107b, v107e
    0x1083: LOG2 v107e, v1081, v1058(0xbc48fdaddfcfb54d36a0ac4d7e52f46cdf854784b9c0978d385a35e8383262d4), v1057
    0x1085: v1085(0x5) = CONST 
    0x1088: v1088 = SLOAD v1085(0x5)
    0x1089: v1089(0x1) = CONST 
    0x108b: v108b(0xa0) = CONST 
    0x108d: v108d(0x2) = CONST 
    0x108f: v108f(0x10000000000000000000000000000000000000000) = EXP v108d(0x2), v108b(0xa0)
    0x1090: v1090(0xffffffffffffffffffffffffffffffffffffffff) = SUB v108f(0x10000000000000000000000000000000000000000), v1089(0x1)
    0x1092: v1092 = AND v5b2, v1090(0xffffffffffffffffffffffffffffffffffffffff)
    0x1093: v1093(0x10000) = CONST 
    0x1097: v1097 = MUL v1093(0x10000), v1092
    0x1098: v1098(0xffffffffffffffffffffffffffffffffffffffff0000) = CONST 
    0x10af: v10af(0xffffffffffffffffffff0000000000000000000000000000000000000000ffff) = NOT v1098(0xffffffffffffffffffffffffffffffffffffffff0000)
    0x10b2: v10b2 = AND v1088, v10af(0xffffffffffffffffffff0000000000000000000000000000000000000000ffff)
    0x10b3: v10b3 = OR v10b2, v1097
    0x10b5: SSTORE v1085(0x5), v10b3
    0x10b6: v10b6(0x1) = CONST 
    0x10bb: JUMP v5a4(0x1e332)

    Begin block 0x1e332
    prev=[0x104d], succ=[]
    =================================
    0x1e333: v1e333(0x40) = CONST 
    0x1e335: v1e335 = MLOAD v1e333(0x40)
    0x1e337: v1e337 = ISZERO v10b6(0x1)
    0x1e338: v1e338 = ISZERO v1e337
    0x1e33a: MSTORE v1e335, v1e338
    0x1e33b: v1e33b(0x20) = CONST 
    0x1e33d: v1e33d = ADD v1e33b(0x20), v1e335
    0x1e33e: v1e33e(0x40) = CONST 
    0x1e340: v1e340 = MLOAD v1e33e(0x40)
    0x1e343: v1e343 = SUB v1e33d, v1e340
    0x1e345: RETURN v1e340, v1e343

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
    prev=[0x5b7], succ=[0x10bc]
    =================================
    0x5c3: v5c3(0x1e365) = CONST 
    0x5c6: v5c6(0x1) = CONST 
    0x5c8: v5c8(0xa0) = CONST 
    0x5ca: v5ca(0x2) = CONST 
    0x5cc: v5cc(0x10000000000000000000000000000000000000000) = EXP v5ca(0x2), v5c8(0xa0)
    0x5cd: v5cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5cc(0x10000000000000000000000000000000000000000), v5c6(0x1)
    0x5ce: v5ce(0x4) = CONST 
    0x5d0: v5d0 = CALLDATALOAD v5ce(0x4)
    0x5d1: v5d1 = AND v5d0, v5cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d2: v5d2(0x10bc) = CONST 
    0x5d5: JUMP v5d2(0x10bc)

    Begin block 0x10bc
    prev=[0x5c2], succ=[0x1e365]
    =================================
    0x10bd: v10bd(0x9) = CONST 
    0x10bf: v10bf(0x20) = CONST 
    0x10c1: MSTORE v10bf(0x20), v10bd(0x9)
    0x10c2: v10c2(0x0) = CONST 
    0x10c6: MSTORE v10c2(0x0), v5d1
    0x10c7: v10c7(0x40) = CONST 
    0x10ca: v10ca = SHA3 v10c2(0x0), v10c7(0x40)
    0x10cb: v10cb = SLOAD v10ca
    0x10cd: JUMP v5c3(0x1e365)

    Begin block 0x1e365
    prev=[0x10bc], succ=[]
    =================================
    0x1e366: v1e366(0x40) = CONST 
    0x1e368: v1e368 = MLOAD v1e366(0x40)
    0x1e36b: MSTORE v1e368, v10cb
    0x1e36c: v1e36c(0x20) = CONST 
    0x1e36e: v1e36e = ADD v1e36c(0x20), v1e368
    0x1e36f: v1e36f(0x40) = CONST 
    0x1e371: v1e371 = MLOAD v1e36f(0x40)
    0x1e374: v1e374 = SUB v1e36e, v1e371
    0x1e376: RETURN v1e371, v1e374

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
    prev=[0x5d6], succ=[0x1e396]
    =================================
    0x5e2: v5e2(0x1e396) = CONST 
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
    0x5f4: v5f4(0x10ce) = CONST 
    0x5f7: v5f7_0 = CALLPRIVATE v5f4(0x10ce), v5f3, v5f0, v5e2(0x1e396)

    Begin block 0x1e396
    prev=[0x5e1], succ=[]
    =================================
    0x1e397: v1e397(0x40) = CONST 
    0x1e399: v1e399 = MLOAD v1e397(0x40)
    0x1e39b: v1e39b = ISZERO v5f7_0
    0x1e39c: v1e39c = ISZERO v1e39b
    0x1e39e: MSTORE v1e399, v1e39c
    0x1e39f: v1e39f(0x20) = CONST 
    0x1e3a1: v1e3a1 = ADD v1e39f(0x20), v1e399
    0x1e3a2: v1e3a2(0x40) = CONST 
    0x1e3a4: v1e3a4 = MLOAD v1e3a2(0x40)
    0x1e3a7: v1e3a7 = SUB v1e3a1, v1e3a4
    0x1e3a9: RETURN v1e3a4, v1e3a7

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
    prev=[0x5f8], succ=[0x11ba]
    =================================
    0x604: v604(0x1e3c9) = CONST 
    0x607: v607(0x11ba) = CONST 
    0x60a: JUMP v607(0x11ba)

    Begin block 0x11ba
    prev=[0x603], succ=[0x1e3c9]
    =================================
    0x11bb: v11bb(0x186a0) = CONST 
    0x11c0: JUMP v604(0x1e3c9)

    Begin block 0x1e3c9
    prev=[0x11ba], succ=[]
    =================================
    0x1e3ca: v1e3ca(0x40) = CONST 
    0x1e3cc: v1e3cc = MLOAD v1e3ca(0x40)
    0x1e3cf: MSTORE v1e3cc, v11bb(0x186a0)
    0x1e3d0: v1e3d0(0x20) = CONST 
    0x1e3d2: v1e3d2 = ADD v1e3d0(0x20), v1e3cc
    0x1e3d3: v1e3d3(0x40) = CONST 
    0x1e3d5: v1e3d5 = MLOAD v1e3d3(0x40)
    0x1e3d8: v1e3d8 = SUB v1e3d2, v1e3d5
    0x1e3da: RETURN v1e3d5, v1e3d8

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
    prev=[0x60b], succ=[0x11c1]
    =================================
    0x617: v617(0x1e3fa) = CONST 
    0x61a: v61a(0x11c1) = CONST 
    0x61d: JUMP v61a(0x11c1)

    Begin block 0x11c1
    prev=[0x616], succ=[0x1e3fa]
    =================================
    0x11c2: v11c2(0x1f4) = CONST 
    0x11c6: JUMP v617(0x1e3fa)

    Begin block 0x1e3fa
    prev=[0x11c1], succ=[]
    =================================
    0x1e3fb: v1e3fb(0x40) = CONST 
    0x1e3fd: v1e3fd = MLOAD v1e3fb(0x40)
    0x1e400: MSTORE v1e3fd, v11c2(0x1f4)
    0x1e401: v1e401(0x20) = CONST 
    0x1e403: v1e403 = ADD v1e401(0x20), v1e3fd
    0x1e404: v1e404(0x40) = CONST 
    0x1e406: v1e406 = MLOAD v1e404(0x40)
    0x1e409: v1e409 = SUB v1e403, v1e406
    0x1e40b: RETURN v1e406, v1e409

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
    prev=[0x61e], succ=[0x11c7]
    =================================
    0x62a: v62a(0x1e42b) = CONST 
    0x62d: v62d(0x11c7) = CONST 
    0x630: JUMP v62d(0x11c7)

    Begin block 0x11c7
    prev=[0x629], succ=[0x1e42b]
    =================================
    0x11c8: v11c8(0x3e8) = CONST 
    0x11cc: JUMP v62a(0x1e42b)

    Begin block 0x1e42b
    prev=[0x11c7], succ=[]
    =================================
    0x1e42c: v1e42c(0x40) = CONST 
    0x1e42e: v1e42e = MLOAD v1e42c(0x40)
    0x1e431: MSTORE v1e42e, v11c8(0x3e8)
    0x1e432: v1e432(0x20) = CONST 
    0x1e434: v1e434 = ADD v1e432(0x20), v1e42e
    0x1e435: v1e435(0x40) = CONST 
    0x1e437: v1e437 = MLOAD v1e435(0x40)
    0x1e43a: v1e43a = SUB v1e434, v1e437
    0x1e43c: RETURN v1e437, v1e43a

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
    prev=[0x631], succ=[0x1e45c]
    =================================
    0x63d: v63d(0x1e45c) = CONST 
    0x640: v640(0x4) = CONST 
    0x642: v642 = CALLDATALOAD v640(0x4)
    0x643: v643(0x11cd) = CONST 
    0x646: v646_0 = CALLPRIVATE v643(0x11cd), v642, v63d(0x1e45c)

    Begin block 0x1e45c
    prev=[0x63c], succ=[]
    =================================
    0x1e45d: v1e45d(0x40) = CONST 
    0x1e45f: v1e45f = MLOAD v1e45d(0x40)
    0x1e462: MSTORE v1e45f, v646_0
    0x1e463: v1e463(0x20) = CONST 
    0x1e465: v1e465 = ADD v1e463(0x20), v1e45f
    0x1e466: v1e466(0x40) = CONST 
    0x1e468: v1e468 = MLOAD v1e466(0x40)
    0x1e46b: v1e46b = SUB v1e465, v1e468
    0x1e46d: RETURN v1e468, v1e46b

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
    prev=[0x647], succ=[0x11ed]
    =================================
    0x653: v653(0x1e48d) = CONST 
    0x656: v656(0x11ed) = CONST 
    0x659: JUMP v656(0x11ed)

    Begin block 0x11ed
    prev=[0x652], succ=[0x1e48d]
    =================================
    0x11ee: v11ee(0x7) = CONST 
    0x11f0: v11f0 = SLOAD v11ee(0x7)
    0x11f2: JUMP v653(0x1e48d)

    Begin block 0x1e48d
    prev=[0x11ed], succ=[]
    =================================
    0x1e48e: v1e48e(0x40) = CONST 
    0x1e490: v1e490 = MLOAD v1e48e(0x40)
    0x1e493: MSTORE v1e490, v11f0
    0x1e494: v1e494(0x20) = CONST 
    0x1e496: v1e496 = ADD v1e494(0x20), v1e490
    0x1e497: v1e497(0x40) = CONST 
    0x1e499: v1e499 = MLOAD v1e497(0x40)
    0x1e49c: v1e49c = SUB v1e496, v1e499
    0x1e49e: RETURN v1e499, v1e49c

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
    prev=[0x65a], succ=[0x11f3]
    =================================
    0x666: v666(0x1e4be) = CONST 
    0x669: v669(0x11f3) = CONST 
    0x66c: JUMP v669(0x11f3)

    Begin block 0x11f3
    prev=[0x665], succ=[0x1e4be]
    =================================
    0x11f4: v11f4(0x3a98) = CONST 
    0x11f8: JUMP v666(0x1e4be)

    Begin block 0x1e4be
    prev=[0x11f3], succ=[]
    =================================
    0x1e4bf: v1e4bf(0x40) = CONST 
    0x1e4c1: v1e4c1 = MLOAD v1e4bf(0x40)
    0x1e4c4: MSTORE v1e4c1, v11f4(0x3a98)
    0x1e4c5: v1e4c5(0x20) = CONST 
    0x1e4c7: v1e4c7 = ADD v1e4c5(0x20), v1e4c1
    0x1e4c8: v1e4c8(0x40) = CONST 
    0x1e4ca: v1e4ca = MLOAD v1e4c8(0x40)
    0x1e4cd: v1e4cd = SUB v1e4c7, v1e4ca
    0x1e4cf: RETURN v1e4ca, v1e4cd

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
    prev=[0x66d], succ=[0x11f9]
    =================================
    0x679: v679(0x1e4ef) = CONST 
    0x67c: v67c(0x11f9) = CONST 
    0x67f: JUMP v67c(0x11f9)

    Begin block 0x11f9
    prev=[0x678], succ=[0x1e4ef]
    =================================
    0x11fa: v11fa(0x5) = CONST 
    0x11fc: v11fc = SLOAD v11fa(0x5)
    0x11fd: v11fd(0x10000) = CONST 
    0x1202: v1202 = DIV v11fc, v11fd(0x10000)
    0x1203: v1203(0x1) = CONST 
    0x1205: v1205(0xa0) = CONST 
    0x1207: v1207(0x2) = CONST 
    0x1209: v1209(0x10000000000000000000000000000000000000000) = EXP v1207(0x2), v1205(0xa0)
    0x120a: v120a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1209(0x10000000000000000000000000000000000000000), v1203(0x1)
    0x120b: v120b = AND v120a(0xffffffffffffffffffffffffffffffffffffffff), v1202
    0x120d: JUMP v679(0x1e4ef)

    Begin block 0x1e4ef
    prev=[0x11f9], succ=[]
    =================================
    0x1e4f0: v1e4f0(0x40) = CONST 
    0x1e4f2: v1e4f2 = MLOAD v1e4f0(0x40)
    0x1e4f3: v1e4f3(0x1) = CONST 
    0x1e4f5: v1e4f5(0xa0) = CONST 
    0x1e4f7: v1e4f7(0x2) = CONST 
    0x1e4f9: v1e4f9(0x10000000000000000000000000000000000000000) = EXP v1e4f7(0x2), v1e4f5(0xa0)
    0x1e4fa: v1e4fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e4f9(0x10000000000000000000000000000000000000000), v1e4f3(0x1)
    0x1e4fd: v1e4fd = AND v120b, v1e4fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e4ff: MSTORE v1e4f2, v1e4fd
    0x1e500: v1e500(0x20) = CONST 
    0x1e502: v1e502 = ADD v1e500(0x20), v1e4f2
    0x1e503: v1e503(0x40) = CONST 
    0x1e505: v1e505 = MLOAD v1e503(0x40)
    0x1e508: v1e508 = SUB v1e502, v1e505
    0x1e50a: RETURN v1e505, v1e508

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
    prev=[0x680], succ=[0x120e]
    =================================
    0x68c: v68c(0x1e52a) = CONST 
    0x68f: v68f(0x120e) = CONST 
    0x692: JUMP v68f(0x120e)

    Begin block 0x120e
    prev=[0x68b], succ=[0x1e52a]
    =================================
    0x120f: v120f(0x2) = CONST 
    0x1212: JUMP v68c(0x1e52a)

    Begin block 0x1e52a
    prev=[0x120e], succ=[]
    =================================
    0x1e52b: v1e52b(0x40) = CONST 
    0x1e52d: v1e52d = MLOAD v1e52b(0x40)
    0x1e530: MSTORE v1e52d, v120f(0x2)
    0x1e531: v1e531(0x20) = CONST 
    0x1e533: v1e533 = ADD v1e531(0x20), v1e52d
    0x1e534: v1e534(0x40) = CONST 
    0x1e536: v1e536 = MLOAD v1e534(0x40)
    0x1e539: v1e539 = SUB v1e533, v1e536
    0x1e53b: RETURN v1e536, v1e539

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
    prev=[0x693], succ=[0x1e55b]
    =================================
    0x69f: v69f(0x1e55b) = CONST 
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
    0x6b1: v6b1(0x1213) = CONST 
    0x6b4: v6b4_0 = CALLPRIVATE v6b1(0x1213), v6b0, v6ad, v69f(0x1e55b)

    Begin block 0x1e55b
    prev=[0x69e], succ=[]
    =================================
    0x1e55c: v1e55c(0x40) = CONST 
    0x1e55e: v1e55e = MLOAD v1e55c(0x40)
    0x1e560: v1e560 = ISZERO v6b4_0
    0x1e561: v1e561 = ISZERO v1e560
    0x1e563: MSTORE v1e55e, v1e561
    0x1e564: v1e564(0x20) = CONST 
    0x1e566: v1e566 = ADD v1e564(0x20), v1e55e
    0x1e567: v1e567(0x40) = CONST 
    0x1e569: v1e569 = MLOAD v1e567(0x40)
    0x1e56c: v1e56c = SUB v1e566, v1e569
    0x1e56e: RETURN v1e569, v1e56c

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
    prev=[0x6b5], succ=[0x12b3]
    =================================
    0x6c1: v6c1(0x1e58e) = CONST 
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
    0x6d6: v6d6(0x12b3) = CONST 
    0x6d9: JUMP v6d6(0x12b3)

    Begin block 0x12b3
    prev=[0x6c0], succ=[0x1e58e]
    =================================
    0x12b4: v12b4(0x1) = CONST 
    0x12b6: v12b6(0xa0) = CONST 
    0x12b8: v12b8(0x2) = CONST 
    0x12ba: v12ba(0x10000000000000000000000000000000000000000) = EXP v12b8(0x2), v12b6(0xa0)
    0x12bb: v12bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12ba(0x10000000000000000000000000000000000000000), v12b4(0x1)
    0x12be: v12be = AND v12bb(0xffffffffffffffffffffffffffffffffffffffff), v6d0
    0x12bf: v12bf(0x0) = CONST 
    0x12c3: MSTORE v12bf(0x0), v12be
    0x12c4: v12c4(0x4) = CONST 
    0x12c6: v12c6(0x20) = CONST 
    0x12ca: MSTORE v12c6(0x20), v12c4(0x4)
    0x12cb: v12cb(0x40) = CONST 
    0x12cf: v12cf = SHA3 v12bf(0x0), v12cb(0x40)
    0x12d3: v12d3 = AND v12bb(0xffffffffffffffffffffffffffffffffffffffff), v6d5
    0x12d5: MSTORE v12bf(0x0), v12d3
    0x12d9: MSTORE v12c6(0x20), v12cf
    0x12da: v12da = SHA3 v12bf(0x0), v12cb(0x40)
    0x12db: v12db = SLOAD v12da
    0x12dd: JUMP v6c1(0x1e58e)

    Begin block 0x1e58e
    prev=[0x12b3], succ=[]
    =================================
    0x1e58f: v1e58f(0x40) = CONST 
    0x1e591: v1e591 = MLOAD v1e58f(0x40)
    0x1e594: MSTORE v1e591, v12db
    0x1e595: v1e595(0x20) = CONST 
    0x1e597: v1e597 = ADD v1e595(0x20), v1e591
    0x1e598: v1e598(0x40) = CONST 
    0x1e59a: v1e59a = MLOAD v1e598(0x40)
    0x1e59d: v1e59d = SUB v1e597, v1e59a
    0x1e59f: RETURN v1e59a, v1e59d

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
    prev=[0x6da], succ=[0x1e5bf]
    =================================
    0x6e6: v6e6(0x1e5bf) = CONST 
    0x6e9: v6e9(0x12de) = CONST 
    0x6ec: v6ec_0 = CALLPRIVATE v6e9(0x12de), v6e6(0x1e5bf)

    Begin block 0x1e5bf
    prev=[0x6e5], succ=[]
    =================================
    0x1e5c0: v1e5c0(0x40) = CONST 
    0x1e5c2: v1e5c2 = MLOAD v1e5c0(0x40)
    0x1e5c5: MSTORE v1e5c2, v6ec_0
    0x1e5c6: v1e5c6(0x20) = CONST 
    0x1e5c8: v1e5c8 = ADD v1e5c6(0x20), v1e5c2
    0x1e5c9: v1e5c9(0x40) = CONST 
    0x1e5cb: v1e5cb = MLOAD v1e5c9(0x40)
    0x1e5ce: v1e5ce = SUB v1e5c8, v1e5cb
    0x1e5d0: RETURN v1e5cb, v1e5ce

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
    prev=[0x6ed], succ=[0x12eb]
    =================================
    0x6f9: v6f9(0x1e5f0) = CONST 
    0x6fc: v6fc(0x12eb) = CONST 
    0x6ff: JUMP v6fc(0x12eb)

    Begin block 0x12eb
    prev=[0x6f8], succ=[0x1e5f0]
    =================================
    0x12ec: v12ec(0x989680) = CONST 
    0x12f1: JUMP v6f9(0x1e5f0)

    Begin block 0x1e5f0
    prev=[0x12eb], succ=[]
    =================================
    0x1e5f1: v1e5f1(0x40) = CONST 
    0x1e5f3: v1e5f3 = MLOAD v1e5f1(0x40)
    0x1e5f6: MSTORE v1e5f3, v12ec(0x989680)
    0x1e5f7: v1e5f7(0x20) = CONST 
    0x1e5f9: v1e5f9 = ADD v1e5f7(0x20), v1e5f3
    0x1e5fa: v1e5fa(0x40) = CONST 
    0x1e5fc: v1e5fc = MLOAD v1e5fa(0x40)
    0x1e5ff: v1e5ff = SUB v1e5f9, v1e5fc
    0x1e601: RETURN v1e5fc, v1e5ff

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
    prev=[0x700], succ=[0x12f2]
    =================================
    0x70c: v70c(0x1e621) = CONST 
    0x70f: v70f(0x12f2) = CONST 
    0x712: JUMP v70f(0x12f2)

    Begin block 0x12f2
    prev=[0x70b], succ=[0x1e621]
    =================================
    0x12f3: v12f3(0xed4e00) = CONST 
    0x12f8: JUMP v70c(0x1e621)

    Begin block 0x1e621
    prev=[0x12f2], succ=[]
    =================================
    0x1e622: v1e622(0x40) = CONST 
    0x1e624: v1e624 = MLOAD v1e622(0x40)
    0x1e627: MSTORE v1e624, v12f3(0xed4e00)
    0x1e628: v1e628(0x20) = CONST 
    0x1e62a: v1e62a = ADD v1e628(0x20), v1e624
    0x1e62b: v1e62b(0x40) = CONST 
    0x1e62d: v1e62d = MLOAD v1e62b(0x40)
    0x1e630: v1e630 = SUB v1e62a, v1e62d
    0x1e632: RETURN v1e62d, v1e630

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
    prev=[0x713], succ=[0x1e652]
    =================================
    0x71f: v71f(0x1e652) = CONST 
    0x722: v722(0x1) = CONST 
    0x724: v724(0xa0) = CONST 
    0x726: v726(0x2) = CONST 
    0x728: v728(0x10000000000000000000000000000000000000000) = EXP v726(0x2), v724(0xa0)
    0x729: v729(0xffffffffffffffffffffffffffffffffffffffff) = SUB v728(0x10000000000000000000000000000000000000000), v722(0x1)
    0x72a: v72a(0x4) = CONST 
    0x72c: v72c = CALLDATALOAD v72a(0x4)
    0x72d: v72d = AND v72c, v729(0xffffffffffffffffffffffffffffffffffffffff)
    0x72e: v72e(0x12f9) = CONST 
    0x731: v731_0 = CALLPRIVATE v72e(0x12f9), v72d, v71f(0x1e652)

    Begin block 0x1e652
    prev=[0x71e], succ=[]
    =================================
    0x1e653: v1e653(0x40) = CONST 
    0x1e655: v1e655 = MLOAD v1e653(0x40)
    0x1e657: v1e657 = ISZERO v731_0
    0x1e658: v1e658 = ISZERO v1e657
    0x1e65a: MSTORE v1e655, v1e658
    0x1e65b: v1e65b(0x20) = CONST 
    0x1e65d: v1e65d = ADD v1e65b(0x20), v1e655
    0x1e65e: v1e65e(0x40) = CONST 
    0x1e660: v1e660 = MLOAD v1e65e(0x40)
    0x1e663: v1e663 = SUB v1e65d, v1e660
    0x1e665: RETURN v1e660, v1e663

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
    0x749: v749(0xcef) = CONST 
    0x74c: v74c_0 = CALLPRIVATE v749(0xcef), v746(0x74d)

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
    0x7ab: v7ab(0x5ace3dce) = CONST 
    0x7b0: v7b0 = TIMESTAMP 
    0x7b1: v7b1 = LT v7b0, v7ab(0x5ace3dce)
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
    0x7d5: v7d5(0x1a055690d9db80000) = CONST 
    0x7e0: v7e0(0x7e9) = CONST 
    0x7e4: v7e4 = CALLVALUE 
    0x7e5: v7e5(0x13fe) = CONST 
    0x7e8: v7e8_0 = CALLPRIVATE v7e5(0x13fe), v7e4, v7d4, v7e0(0x7e9)

    Begin block 0x7e9
    prev=[0x7bb], succ=[0x7f0, 0x7f4]
    =================================
    0x7ea: v7ea = GT v7e8_0, v7d5(0x1a055690d9db80000)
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
    0x7f9: v7f9(0xf58) = CONST 
    0x7fc: v7fc_0 = CALLPRIVATE v7f9(0xf58), v7f8, v7f5(0x7fd)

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
    0x813: v813(0x140e) = CONST 
    0x816: v816_0 = CALLPRIVATE v813(0x140e), v7fc_0, v732arg0, v810, v804(0x817)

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
    0x83c: v83c(0x13fe) = CONST 
    0x83f: v83f(0x13fe) = AND v83c(0x13fe), v837(0xffffffff)
    0x840: v840_0 = CALLPRIVATE v83f(0x13fe), v836, v831, v832(0x841)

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
    0x868: v868(0x13fe) = CONST 
    0x86b: v86b(0x13fe) = AND v868(0x13fe), v863(0xffffffff)
    0x86c: v86c_0 = CALLPRIVATE v86b(0x13fe), v862, v85d, v85e(0x86d)

    Begin block 0x86d
    prev=[0x841], succ=[0x885, 0x889]
    =================================
    0x86e: v86e(0x7) = CONST 
    0x872: SSTORE v86e(0x7), v86c_0
    0x873: v873(0x21e19e0c9bab2400000) = CONST 
    0x87f: v87f = GT v86c_0, v873(0x21e19e0c9bab2400000)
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
    prev=[], succ=[0x8e2, 0x1e685]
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
    0x8de: v8de(0x1e685) = CONST 
    0x8e1: JUMPI v8de(0x1e685), v8dd

    Begin block 0x8e2
    prev=[0x892], succ=[0x8ea, 0x8fd0x892]
    =================================
    0x8e3: v8e3(0x1f) = CONST 
    0x8e5: v8e5 = LT v8e3(0x1f), v8db
    0x8e6: v8e6(0x8fd) = CONST 
    0x8e9: JUMPI v8e6(0x8fd), v8e5

    Begin block 0x8ea
    prev=[0x8e2], succ=[0x1e6ac]
    =================================
    0x8ea: v8ea(0x100) = CONST 
    0x8ef: v8ef = SLOAD v893(0xa)
    0x8f0: v8f0 = DIV v8ef, v8ea(0x100)
    0x8f1: v8f1 = MUL v8f0, v8ea(0x100)
    0x8f3: MSTORE v8c7, v8f1
    0x8f5: v8f5(0x20) = CONST 
    0x8f7: v8f7 = ADD v8f5(0x20), v8c7
    0x8f9: v8f9(0x1e6ac) = CONST 
    0x8fc: JUMP v8f9(0x1e6ac)

    Begin block 0x1e6ac
    prev=[0x8ea], succ=[]
    =================================
    0x1e6b3: RETURNPRIVATE v892arg0, v8b7, v892arg0

    Begin block 0x8fd0x892
    prev=[0x8e2], succ=[0x90b0x892]
    =================================
    0x8ff0x892: v8928ff = ADD v8c7, v8db
    0x9020x892: v892902(0x0) = CONST 
    0x9040x892: MSTORE v892902(0x0), v893(0xa)
    0x9050x892: v892905(0x20) = CONST 
    0x9070x892: v892907(0x0) = CONST 
    0x9090x892: v892909 = SHA3 v892907(0x0), v892905(0x20)
    0x41680x892: v8924168(0x90b) = CONST 
    0x41880x892: JUMP v8924168(0x90b)

    Begin block 0x90b0x892
    prev=[0x90b0x892, 0x8fd0x892], succ=[0x91f0x892, 0x90b0x892]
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
    prev=[0x90b0x892], succ=[0x1e9a60x892]
    =================================
    0x9210x892: v892921 = SUB v892917, v8928ff
    0x9220x892: v892922(0x1f) = CONST 
    0x9240x892: v892924 = AND v892922(0x1f), v892921
    0x9260x892: v892926 = ADD v8928ff, v892924
    0x4b680x892: v8924b68(0x1e9a6) = CONST 
    0x4b880x892: JUMP v8924b68(0x1e9a6)

    Begin block 0x1e9a60x892
    prev=[0x91f0x892], succ=[]
    =================================
    0x1e9ad0x892: RETURNPRIVATE v892arg0, v8b7, v892arg0

    Begin block 0x1e685
    prev=[0x892], succ=[]
    =================================
    0x1e68c: RETURNPRIVATE v892arg0, v8b7, v892arg0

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
    prev=[0x941], succ=[0x150b]
    =================================
    0x958: v958(0x961) = CONST 
    0x95d: v95d(0x150b) = CONST 
    0x960: JUMP v95d(0x150b)

    Begin block 0x150b
    prev=[0x957], succ=[0x961]
    =================================
    0x150c: v150c(0x1) = CONST 
    0x150e: v150e(0xa0) = CONST 
    0x1510: v1510(0x2) = CONST 
    0x1512: v1512(0x10000000000000000000000000000000000000000) = EXP v1510(0x2), v150e(0xa0)
    0x1513: v1513(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1512(0x10000000000000000000000000000000000000000), v150c(0x1)
    0x1514: v1514 = CALLER 
    0x1516: v1516 = AND v1513(0xffffffffffffffffffffffffffffffffffffffff), v1514
    0x1517: v1517(0x0) = CONST 
    0x151b: MSTORE v1517(0x0), v1516
    0x151c: v151c(0x4) = CONST 
    0x151e: v151e(0x20) = CONST 
    0x1522: MSTORE v151e(0x20), v151c(0x4)
    0x1523: v1523(0x40) = CONST 
    0x1527: v1527 = SHA3 v1517(0x0), v1523(0x40)
    0x152a: v152a = AND v930arg1, v1513(0xffffffffffffffffffffffffffffffffffffffff)
    0x152d: MSTORE v1517(0x0), v152a
    0x1531: MSTORE v151e(0x20), v1527
    0x1534: v1534 = SHA3 v1517(0x0), v1523(0x40)
    0x1537: SSTORE v1534, v930arg0
    0x153c: v153c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1560: v1560 = MLOAD v1523(0x40)
    0x1563: MSTORE v1560, v930arg0
    0x1564: v1564(0x20) = CONST 
    0x1566: v1566 = ADD v1564(0x20), v1560
    0x1567: v1567(0x40) = CONST 
    0x1569: v1569 = MLOAD v1567(0x40)
    0x156c: v156c = SUB v1566, v1569
    0x156e: LOG3 v1569, v156c, v153c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1516, v152a
    0x1570: v1570(0x1) = CONST 
    0x1576: JUMP v958(0x961)

    Begin block 0x961
    prev=[0x150b], succ=[0x1e9cd]
    =================================
    0x963: v963(0x1) = CONST 
    0x5568: v5568(0x1e9cd) = CONST 
    0x5588: JUMP v5568(0x1e9cd)

    Begin block 0x1e9cd
    prev=[0x961], succ=[]
    =================================
    0x1e9d2: RETURNPRIVATE v930arg2, v963(0x1)

}

function 0xcc7(vcc7arg0) private {
    Begin block 0xcc7
    prev=[], succ=[0xcd1]
    =================================
    0xcc8: vcc8(0x0) = CONST 
    0xcca: vcca(0xcd1) = CONST 
    0xccd: vccd(0xcef) = CONST 
    0xcd0: vcd0_0 = CALLPRIVATE vccd(0xcef), vcca(0xcd1)

    Begin block 0xcd1
    prev=[0xcc7], succ=[0xcd9, 0x1e6d3]
    =================================
    0xcd2: vcd2 = ISZERO vcd0_0
    0xcd4: vcd4 = ISZERO vcd2
    0xcd5: vcd5(0x1e6d3) = CONST 
    0xcd8: JUMPI vcd5(0x1e6d3), vcd4

    Begin block 0xcd9
    prev=[0xcd1], succ=[0x1e9f2]
    =================================
    0xcda: vcda(0x7) = CONST 
    0xcdc: vcdc = SLOAD vcda(0x7)
    0xcdd: vcdd(0xad78ebc5ac6200000) = CONST 
    0xce8: vce8 = LT vcdc, vcdd(0xad78ebc5ac6200000)
    0xce9: vce9 = ISZERO vce8
    0x6968: v6968(0x1e9f2) = CONST 
    0x6988: JUMP v6968(0x1e9f2)

    Begin block 0x1e9f2
    prev=[0xcd9], succ=[]
    =================================
    0x1e9f6: RETURNPRIVATE vcc7arg0, vce9

    Begin block 0x1e6d3
    prev=[0xcd1], succ=[]
    =================================
    0x1e6d7: RETURNPRIVATE vcc7arg0, vcd2

}

function 0xcef(vcefarg0) private {
    Begin block 0xcef
    prev=[], succ=[0xcff, 0x1e6f7]
    =================================
    0xcf0: vcf0(0x5) = CONST 
    0xcf2: vcf2 = SLOAD vcf0(0x5)
    0xcf3: vcf3(0x0) = CONST 
    0xcf6: vcf6(0xff) = CONST 
    0xcf8: vcf8 = AND vcf6(0xff), vcf2
    0xcf9: vcf9 = ISZERO vcf8
    0xcfb: vcfb(0x1e6f7) = CONST 
    0xcfe: JUMPI vcfb(0x1e6f7), vcf9

    Begin block 0xcff
    prev=[0xcef], succ=[0xd0b, 0x1e71b]
    =================================
    0xd00: vd00(0xe) = CONST 
    0xd02: vd02 = SLOAD vd00(0xe)
    0xd03: vd03 = TIMESTAMP 
    0xd04: vd04 = GT vd03, vd02
    0xd06: vd06 = ISZERO vd04
    0xd07: vd07(0x1e71b) = CONST 
    0xd0a: JUMPI vd07(0x1e71b), vd06

    Begin block 0xd0b
    prev=[0xcff], succ=[]
    =================================
    0xd0d: vd0d(0x7) = CONST 
    0xd0f: vd0f = SLOAD vd0d(0x7)
    0xd10: vd10(0xad78ebc5ac6200000) = CONST 
    0xd1b: vd1b = LT vd0f, vd10(0xad78ebc5ac6200000)
    0xd1d: RETURNPRIVATE vcefarg0, vd1b

    Begin block 0x1e71b
    prev=[0xcff], succ=[]
    =================================
    0x1e71f: RETURNPRIVATE vcefarg0, vd04

    Begin block 0x1e6f7
    prev=[0xcef], succ=[]
    =================================
    0x1e6fb: RETURNPRIVATE vcefarg0, vcf9

}

function 0xeae(veaearg0, veaearg1) private {
    Begin block 0xeae
    prev=[], succ=[0x1e787]
    =================================
    0xeaf: veaf(0x0) = CONST 
    0xeb1: veb1(0x1e762) = CONST 
    0xeb4: veb4(0xde0b6b3a7640000) = CONST 
    0xebd: vebd(0x1e787) = CONST 
    0xec0: vec0(0x1f4) = CONST 
    0xec4: vec4(0xffffffff) = CONST 
    0xec9: vec9(0x1615) = CONST 
    0xecc: vecc(0x1615) = AND vec9(0x1615), vec4(0xffffffff)
    0xecd: vecd_0 = CALLPRIVATE vecc(0x1615), veaearg0, vec0(0x1f4), vebd(0x1e787)

    Begin block 0x1e787
    prev=[0xeae], succ=[0x1e762]
    =================================
    0x1e789: v1e789(0xffffffff) = CONST 
    0x1e78e: v1e78e(0x163a) = CONST 
    0x1e791: v1e791(0x163a) = AND v1e78e(0x163a), v1e789(0xffffffff)
    0x1e792: v1e792_0 = CALLPRIVATE v1e791(0x163a), veb4(0xde0b6b3a7640000), vecd_0, veb1(0x1e762)

    Begin block 0x1e762
    prev=[0x1e787], succ=[]
    =================================
    0x1e767: RETURNPRIVATE veaearg1, v1e792_0

}

function 0xeda(vedaarg0) private {
    Begin block 0xeda
    prev=[], succ=[0xf2a, 0x1e7b2]
    =================================
    0xedb: vedb(0xb) = CONST 
    0xede: vede = SLOAD vedb(0xb)
    0xedf: vedf(0x1) = CONST 
    0xee2: vee2(0x1) = CONST 
    0xee4: vee4 = AND vee2(0x1), vede
    0xee5: vee5 = ISZERO vee4
    0xee6: vee6(0x100) = CONST 
    0xee9: vee9 = MUL vee6(0x100), vee5
    0xeea: veea = SUB vee9, vedf(0x1)
    0xeeb: veeb = AND veea, vede
    0xeec: veec(0x2) = CONST 
    0xeef: veef = DIV veeb, veec(0x2)
    0xef1: vef1(0x1f) = CONST 
    0xef3: vef3 = ADD vef1(0x1f), veef
    0xef4: vef4(0x20) = CONST 
    0xef8: vef8 = DIV vef3, vef4(0x20)
    0xef9: vef9 = MUL vef8, vef4(0x20)
    0xefa: vefa(0x20) = CONST 
    0xefc: vefc = ADD vefa(0x20), vef9
    0xefd: vefd(0x40) = CONST 
    0xeff: veff = MLOAD vefd(0x40)
    0xf02: vf02 = ADD veff, vefc
    0xf03: vf03(0x40) = CONST 
    0xf05: MSTORE vf03(0x40), vf02
    0xf0c: MSTORE veff, veef
    0xf0d: vf0d(0x20) = CONST 
    0xf0f: vf0f = ADD vf0d(0x20), veff
    0xf12: vf12 = SLOAD vedb(0xb)
    0xf13: vf13(0x1) = CONST 
    0xf16: vf16(0x1) = CONST 
    0xf18: vf18 = AND vf16(0x1), vf12
    0xf19: vf19 = ISZERO vf18
    0xf1a: vf1a(0x100) = CONST 
    0xf1d: vf1d = MUL vf1a(0x100), vf19
    0xf1e: vf1e = SUB vf1d, vf13(0x1)
    0xf1f: vf1f = AND vf1e, vf12
    0xf20: vf20(0x2) = CONST 
    0xf23: vf23 = DIV vf1f, vf20(0x2)
    0xf25: vf25 = ISZERO vf23
    0xf26: vf26(0x1e7b2) = CONST 
    0xf29: JUMPI vf26(0x1e7b2), vf25

    Begin block 0xf2a
    prev=[0xeda], succ=[0xf32, 0x8fd0xeda]
    =================================
    0xf2b: vf2b(0x1f) = CONST 
    0xf2d: vf2d = LT vf2b(0x1f), vf23
    0xf2e: vf2e(0x8fd) = CONST 
    0xf31: JUMPI vf2e(0x8fd), vf2d

    Begin block 0xf32
    prev=[0xf2a], succ=[0x1e7d9]
    =================================
    0xf32: vf32(0x100) = CONST 
    0xf37: vf37 = SLOAD vedb(0xb)
    0xf38: vf38 = DIV vf37, vf32(0x100)
    0xf39: vf39 = MUL vf38, vf32(0x100)
    0xf3b: MSTORE vf0f, vf39
    0xf3d: vf3d(0x20) = CONST 
    0xf3f: vf3f = ADD vf3d(0x20), vf0f
    0xf41: vf41(0x1e7d9) = CONST 
    0xf44: JUMP vf41(0x1e7d9)

    Begin block 0x1e7d9
    prev=[0xf32], succ=[]
    =================================
    0x1e7e0: RETURNPRIVATE vedaarg0, veff, vedaarg0

    Begin block 0x8fd0xeda
    prev=[0xf2a], succ=[0x90b0xeda]
    =================================
    0x8ff0xeda: veda8ff = ADD vf0f, vf23
    0x9020xeda: veda902(0x0) = CONST 
    0x9040xeda: MSTORE veda902(0x0), vedb(0xb)
    0x9050xeda: veda905(0x20) = CONST 
    0x9070xeda: veda907(0x0) = CONST 
    0x9090xeda: veda909 = SHA3 veda907(0x0), veda905(0x20)
    0x41680xeda: veda4168(0x90b) = CONST 
    0x41880xeda: JUMP veda4168(0x90b)

    Begin block 0x90b0xeda
    prev=[0x90b0xeda, 0x8fd0xeda], succ=[0x91f0xeda, 0x90b0xeda]
    =================================
    0x90b0xeda_0x0: v90beda_0 = PHI vf0f, veda917
    0x90b0xeda_0x1: v90beda_1 = PHI veda909, veda913
    0x90d0xeda: veda90d = SLOAD v90beda_1
    0x90f0xeda: MSTORE v90beda_0, veda90d
    0x9110xeda: veda911(0x1) = CONST 
    0x9130xeda: veda913 = ADD veda911(0x1), v90beda_1
    0x9150xeda: veda915(0x20) = CONST 
    0x9170xeda: veda917 = ADD veda915(0x20), v90beda_0
    0x91a0xeda: veda91a = GT veda8ff, veda917
    0x91b0xeda: veda91b(0x90b) = CONST 
    0x91e0xeda: JUMPI veda91b(0x90b), veda91a

    Begin block 0x91f0xeda
    prev=[0x90b0xeda], succ=[0x1e9a60xeda]
    =================================
    0x9210xeda: veda921 = SUB veda917, veda8ff
    0x9220xeda: veda922(0x1f) = CONST 
    0x9240xeda: veda924 = AND veda922(0x1f), veda921
    0x9260xeda: veda926 = ADD veda8ff, veda924
    0x4b680xeda: veda4b68(0x1e9a6) = CONST 
    0x4b880xeda: JUMP veda4b68(0x1e9a6)

    Begin block 0x1e9a60xeda
    prev=[0x91f0xeda], succ=[]
    =================================
    0x1e9ad0xeda: RETURNPRIVATE vedaarg0, veff, vedaarg0

    Begin block 0x1e7b2
    prev=[0xeda], succ=[]
    =================================
    0x1e7b9: RETURNPRIVATE vedaarg0, veff, vedaarg0

}

function 0xf58(vf58arg0, vf58arg1) private {
    Begin block 0xf58
    prev=[], succ=[0xf66]
    =================================
    0xf59: vf59(0x0) = CONST 
    0xf5c: vf5c(0x0) = CONST 
    0xf5e: vf5e(0xf66) = CONST 
    0xf62: vf62(0xeae) = CONST 
    0xf65: vf65_0 = CALLPRIVATE vf62(0xeae), vf58arg0, vf5e(0xf66)

    Begin block 0xf66
    prev=[0xf58], succ=[0xf74, 0xfe8]
    =================================
    0xf69: vf69(0x1e8480) = CONST 
    0xf6e: vf6e = LT vf65_0, vf69(0x1e8480)
    0xf6f: vf6f = ISZERO vf6e
    0xf70: vf70(0xfe8) = CONST 
    0xf73: JUMPI vf70(0xfe8), vf6f

    Begin block 0xf74
    prev=[0xf66], succ=[0xf7f, 0xfe0]
    =================================
    0xf74: vf74(0x7a120) = CONST 
    0xf79: vf79 = LT vf65_0, vf74(0x7a120)
    0xf7a: vf7a = ISZERO vf79
    0xf7b: vf7b(0xfe0) = CONST 
    0xf7e: JUMPI vf7b(0xfe0), vf7a

    Begin block 0xf7f
    prev=[0xf74], succ=[0xf8a, 0xfd8]
    =================================
    0xf7f: vf7f(0x186a0) = CONST 
    0xf84: vf84 = LT vf65_0, vf7f(0x186a0)
    0xf85: vf85 = ISZERO vf84
    0xf86: vf86(0xfd8) = CONST 
    0xf89: JUMPI vf86(0xfd8), vf85

    Begin block 0xf8a
    prev=[0xf7f], succ=[0xf94, 0xfd0]
    =================================
    0xf8a: vf8a(0x61a8) = CONST 
    0xf8e: vf8e = LT vf65_0, vf8a(0x61a8)
    0xf8f: vf8f = ISZERO vf8e
    0xf90: vf90(0xfd0) = CONST 
    0xf93: JUMPI vf90(0xfd0), vf8f

    Begin block 0xf94
    prev=[0xf8a], succ=[0xf9e, 0xfc8]
    =================================
    0xf94: vf94(0x2710) = CONST 
    0xf98: vf98 = LT vf65_0, vf94(0x2710)
    0xf99: vf99 = ISZERO vf98
    0xf9a: vf9a(0xfc8) = CONST 
    0xf9d: JUMPI vf9a(0xfc8), vf99

    Begin block 0xf9e
    prev=[0xf94], succ=[0xfa8, 0xfc0]
    =================================
    0xf9e: vf9e(0x1388) = CONST 
    0xfa2: vfa2 = LT vf65_0, vf9e(0x1388)
    0xfa3: vfa3 = ISZERO vfa2
    0xfa4: vfa4(0xfc0) = CONST 
    0xfa7: JUMPI vfa4(0xfc0), vfa3

    Begin block 0xfa8
    prev=[0xf9e], succ=[0xfb2, 0xfb8]
    =================================
    0xfa8: vfa8(0x3e8) = CONST 
    0xfac: vfac = LT vf65_0, vfa8(0x3e8)
    0xfad: vfad = ISZERO vfac
    0xfae: vfae(0xfb8) = CONST 
    0xfb1: JUMPI vfae(0xfb8), vfad

    Begin block 0xfb2
    prev=[0xfa8], succ=[0xfbb]
    =================================
    0xfb2: vfb2(0x0) = CONST 
    0xfb4: vfb4(0xfbb) = CONST 
    0xfb7: JUMP vfb4(0xfbb)

    Begin block 0xfbb
    prev=[0xfb2, 0xfb8], succ=[0xfc3]
    =================================
    0xfbc: vfbc(0xfc3) = CONST 
    0xfbf: JUMP vfbc(0xfc3)

    Begin block 0xfc3
    prev=[0xfbb, 0xfc0], succ=[0xfcb]
    =================================
    0xfc4: vfc4(0xfcb) = CONST 
    0xfc7: JUMP vfc4(0xfcb)

    Begin block 0xfcb
    prev=[0xfc3, 0xfc8], succ=[0xfd3]
    =================================
    0xfcc: vfcc(0xfd3) = CONST 
    0xfcf: JUMP vfcc(0xfd3)

    Begin block 0xfd3
    prev=[0xfcb, 0xfd0], succ=[0xfdb]
    =================================
    0xfd4: vfd4(0xfdb) = CONST 
    0xfd7: JUMP vfd4(0xfdb)

    Begin block 0xfdb
    prev=[0xfd3, 0xfd8], succ=[0xfe3]
    =================================
    0xfdc: vfdc(0xfe3) = CONST 
    0xfdf: JUMP vfdc(0xfe3)

    Begin block 0xfe3
    prev=[0xfdb, 0xfe0], succ=[0xfeb]
    =================================
    0xfe4: vfe4(0xfeb) = CONST 
    0xfe7: JUMP vfe4(0xfeb)

    Begin block 0xfeb
    prev=[0xfe3, 0xfe8], succ=[0x100d]
    =================================
    0xfeb_0x0: vfeb_0 = PHI vfb2(0x0), vfb9(0x1), vfc1(0x5), vfc9(0xa), vfd1(0xf), vfd9(0x14), vfe1(0x1e), vfe9(0x23)
    0xfec: vfec(0xff) = CONST 
    0xfee: vfee = AND vfec(0xff), vfeb_0
    0xff1: vff1(0x1e823) = CONST 
    0xff4: vff4(0x64) = CONST 
    0xff6: vff6(0x1e84a) = CONST 
    0xffb: vffb = ADD vfee, vff4(0x64)
    0xffc: vffc(0x100d) = CONST 
    0x1000: v1000(0x3e8) = CONST 
    0x1003: v1003(0xffffffff) = CONST 
    0x1008: v1008(0x1615) = CONST 
    0x100b: v100b(0x1615) = AND v1008(0x1615), v1003(0xffffffff)
    0x100c: v100c_0 = CALLPRIVATE v100b(0x1615), v1000(0x3e8), vf58arg0, vffc(0x100d)

    Begin block 0x100d
    prev=[0xfeb], succ=[0x1e84a]
    =================================
    0x100f: v100f(0xffffffff) = CONST 
    0x1014: v1014(0x1615) = CONST 
    0x1017: v1017(0x1615) = AND v1014(0x1615), v100f(0xffffffff)
    0x1018: v1018_0 = CALLPRIVATE v1017(0x1615), vffb, v100c_0, vff6(0x1e84a)

    Begin block 0x1e84a
    prev=[0x100d], succ=[0x1e823]
    =================================
    0x1e84c: v1e84c(0xffffffff) = CONST 
    0x1e851: v1e851(0x163a) = CONST 
    0x1e854: v1e854(0x163a) = AND v1e851(0x163a), v1e84c(0xffffffff)
    0x1e855: v1e855_0 = CALLPRIVATE v1e854(0x163a), vff4(0x64), v1018_0, vff1(0x1e823)

    Begin block 0x1e823
    prev=[0x1e84a], succ=[]
    =================================
    0x1e82a: RETURNPRIVATE vf58arg1, v1e855_0

    Begin block 0xfb8
    prev=[0xfa8], succ=[0xfbb]
    =================================
    0xfb9: vfb9(0x1) = CONST 
    0x7368: v7368(0xfbb) = CONST 
    0x7388: JUMP v7368(0xfbb)

    Begin block 0xfc0
    prev=[0xf9e], succ=[0xfc3]
    =================================
    0xfc1: vfc1(0x5) = CONST 
    0x7d68: v7d68(0xfc3) = CONST 
    0x7d88: JUMP v7d68(0xfc3)

    Begin block 0xfc8
    prev=[0xf94], succ=[0xfcb]
    =================================
    0xfc9: vfc9(0xa) = CONST 
    0x8768: v8768(0xfcb) = CONST 
    0x8788: JUMP v8768(0xfcb)

    Begin block 0xfd0
    prev=[0xf8a], succ=[0xfd3]
    =================================
    0xfd1: vfd1(0xf) = CONST 
    0x9168: v9168(0xfd3) = CONST 
    0x9188: JUMP v9168(0xfd3)

    Begin block 0xfd8
    prev=[0xf7f], succ=[0xfdb]
    =================================
    0xfd9: vfd9(0x14) = CONST 
    0x9b68: v9b68(0xfdb) = CONST 
    0x9b88: JUMP v9b68(0xfdb)

    Begin block 0xfe0
    prev=[0xf74], succ=[0xfe3]
    =================================
    0xfe1: vfe1(0x1e) = CONST 
    0xa568: va568(0xfe3) = CONST 
    0xa588: JUMP va568(0xfe3)

    Begin block 0xfe8
    prev=[0xf66], succ=[0xfeb]
    =================================
    0xfe9: vfe9(0x23) = CONST 
    0xaf68: vaf68(0xfeb) = CONST 
    0xaf88: JUMP vaf68(0xfeb)

}

