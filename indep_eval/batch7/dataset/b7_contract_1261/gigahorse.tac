// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1261
// Public functions (18):
//   allowance(address,address)  [0xdd62ed3e]
//   allowed(address,address)  [0x5c658165]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   changeOwner(address)  [0xa6f9dae1]
//   claimTokens(address)  [0xdf8de3e7]
//   decimals()  [0x313ce567]
//   enableTransfers(bool)  [0xf41e60c5]
//   fallback()  [0x00000000]
//   issuingTokenOwner()  [0xadbd9753]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   swapProxyTokens()  [0x1fb59f9d]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transfersEnabled()  [0xbef97c87]
// Storage (5 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
// Access-guarded functions (2):
//   changeOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   enableTransfers(bool) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x28aa2]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1d6a2: v1d6a2(0x28aa2) = CONST 
    0x1d6c2: JUMPI v1d6a2(0x28aa2), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x294a2]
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
    0x1e0a2: v1e0a2(0x294a2) = CONST 
    0x1e0c2: JUMPI v1e0a2(0x294a2), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x29ea2]
    =================================
    0x28: v28(0x95ea7b3) = CONST 
    0x2d: v2d = EQ v28(0x95ea7b3), v1b
    0x1eaa2: v1eaa2(0x29ea2) = CONST 
    0x1eac2: JUMPI v1eaa2(0x29ea2), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x2a8a2]
    =================================
    0x33: v33(0x18160ddd) = CONST 
    0x38: v38 = EQ v33(0x18160ddd), v1b
    0x1f4a2: v1f4a2(0x2a8a2) = CONST 
    0x1f4c2: JUMPI v1f4a2(0x2a8a2), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x2b2a2]
    =================================
    0x3e: v3e(0x1fb59f9d) = CONST 
    0x43: v43 = EQ v3e(0x1fb59f9d), v1b
    0x1fea2: v1fea2(0x2b2a2) = CONST 
    0x1fec2: JUMPI v1fea2(0x2b2a2), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x2bca2]
    =================================
    0x49: v49(0x23b872dd) = CONST 
    0x4e: v4e = EQ v49(0x23b872dd), v1b
    0x208a2: v208a2(0x2bca2) = CONST 
    0x208c2: JUMPI v208a2(0x2bca2), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x2c6a2]
    =================================
    0x54: v54(0x313ce567) = CONST 
    0x59: v59 = EQ v54(0x313ce567), v1b
    0x212a2: v212a2(0x2c6a2) = CONST 
    0x212c2: JUMPI v212a2(0x2c6a2), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x2d0a2]
    =================================
    0x5f: v5f(0x5c658165) = CONST 
    0x64: v64 = EQ v5f(0x5c658165), v1b
    0x21ca2: v21ca2(0x2d0a2) = CONST 
    0x21cc2: JUMPI v21ca2(0x2d0a2), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x2daa2]
    =================================
    0x6a: v6a(0x70a08231) = CONST 
    0x6f: v6f = EQ v6a(0x70a08231), v1b
    0x226a2: v226a2(0x2daa2) = CONST 
    0x226c2: JUMPI v226a2(0x2daa2), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x2e4a2]
    =================================
    0x75: v75(0x8da5cb5b) = CONST 
    0x7a: v7a = EQ v75(0x8da5cb5b), v1b
    0x230a2: v230a2(0x2e4a2) = CONST 
    0x230c2: JUMPI v230a2(0x2e4a2), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x2eea2]
    =================================
    0x80: v80(0x95d89b41) = CONST 
    0x85: v85 = EQ v80(0x95d89b41), v1b
    0x23aa2: v23aa2(0x2eea2) = CONST 
    0x23ac2: JUMPI v23aa2(0x2eea2), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x2f8a2]
    =================================
    0x8b: v8b(0xa6f9dae1) = CONST 
    0x90: v90 = EQ v8b(0xa6f9dae1), v1b
    0x244a2: v244a2(0x2f8a2) = CONST 
    0x244c2: JUMPI v244a2(0x2f8a2), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x302a2]
    =================================
    0x96: v96(0xa9059cbb) = CONST 
    0x9b: v9b = EQ v96(0xa9059cbb), v1b
    0x24ea2: v24ea2(0x302a2) = CONST 
    0x24ec2: JUMPI v24ea2(0x302a2), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x30ca2]
    =================================
    0xa1: va1(0xadbd9753) = CONST 
    0xa6: va6 = EQ va1(0xadbd9753), v1b
    0x258a2: v258a2(0x30ca2) = CONST 
    0x258c2: JUMPI v258a2(0x30ca2), va6

    Begin block 0xab
    prev=[0xa0], succ=[0xb6, 0x316a2]
    =================================
    0xac: vac(0xbef97c87) = CONST 
    0xb1: vb1 = EQ vac(0xbef97c87), v1b
    0x262a2: v262a2(0x316a2) = CONST 
    0x262c2: JUMPI v262a2(0x316a2), vb1

    Begin block 0xb6
    prev=[0xab], succ=[0xc1, 0x320a2]
    =================================
    0xb7: vb7(0xdd62ed3e) = CONST 
    0xbc: vbc = EQ vb7(0xdd62ed3e), v1b
    0x26ca2: v26ca2(0x320a2) = CONST 
    0x26cc2: JUMPI v26ca2(0x320a2), vbc

    Begin block 0xc1
    prev=[0xb6], succ=[0xcc, 0x32aa2]
    =================================
    0xc2: vc2(0xdf8de3e7) = CONST 
    0xc7: vc7 = EQ vc2(0xdf8de3e7), v1b
    0x276a2: v276a2(0x32aa2) = CONST 
    0x276c2: JUMPI v276a2(0x32aa2), vc7

    Begin block 0xcc
    prev=[0xc1], succ=[0x28aa2, 0x334a2]
    =================================
    0xcd: vcd(0xf41e60c5) = CONST 
    0xd2: vd2 = EQ vcd(0xf41e60c5), v1b
    0x280a2: v280a2(0x334a2) = CONST 
    0x280c2: JUMPI v280a2(0x334a2), vd2

    Begin block 0x28aa2
    prev=[0x0, 0xcc], succ=[]
    =================================
    0x28ac2: v28ac2(0xd7) = CONST 
    0x28ae2: CALLPRIVATE v28ac2(0xd7)

    Begin block 0x334a2
    prev=[0xcc], succ=[]
    =================================
    0x334c2: v334c2(0x358) = CONST 
    0x334e2: CALLPRIVATE v334c2(0x358)

    Begin block 0x32aa2
    prev=[0xc1], succ=[]
    =================================
    0x32ac2: v32ac2(0x339) = CONST 
    0x32ae2: CALLPRIVATE v32ac2(0x339)

    Begin block 0x320a2
    prev=[0xb6], succ=[]
    =================================
    0x320c2: v320c2(0x314) = CONST 
    0x320e2: CALLPRIVATE v320c2(0x314)

    Begin block 0x316a2
    prev=[0xab], succ=[]
    =================================
    0x316c2: v316c2(0x301) = CONST 
    0x316e2: CALLPRIVATE v316c2(0x301)

    Begin block 0x30ca2
    prev=[0xa0], succ=[]
    =================================
    0x30cc2: v30cc2(0x2ee) = CONST 
    0x30ce2: CALLPRIVATE v30cc2(0x2ee)

    Begin block 0x302a2
    prev=[0x95], succ=[]
    =================================
    0x302c2: v302c2(0x2cc) = CONST 
    0x302e2: CALLPRIVATE v302c2(0x2cc)

    Begin block 0x2f8a2
    prev=[0x8a], succ=[]
    =================================
    0x2f8c2: v2f8c2(0x2ad) = CONST 
    0x2f8e2: CALLPRIVATE v2f8c2(0x2ad)

    Begin block 0x2eea2
    prev=[0x7f], succ=[]
    =================================
    0x2eec2: v2eec2(0x29a) = CONST 
    0x2eee2: CALLPRIVATE v2eec2(0x29a)

    Begin block 0x2e4a2
    prev=[0x74], succ=[]
    =================================
    0x2e4c2: v2e4c2(0x26b) = CONST 
    0x2e4e2: CALLPRIVATE v2e4c2(0x26b)

    Begin block 0x2daa2
    prev=[0x69], succ=[]
    =================================
    0x2dac2: v2dac2(0x24c) = CONST 
    0x2dae2: CALLPRIVATE v2dac2(0x24c)

    Begin block 0x2d0a2
    prev=[0x5e], succ=[]
    =================================
    0x2d0c2: v2d0c2(0x227) = CONST 
    0x2d0e2: CALLPRIVATE v2d0c2(0x227)

    Begin block 0x2c6a2
    prev=[0x53], succ=[]
    =================================
    0x2c6c2: v2c6c2(0x1fe) = CONST 
    0x2c6e2: CALLPRIVATE v2c6c2(0x1fe)

    Begin block 0x2bca2
    prev=[0x48], succ=[]
    =================================
    0x2bcc2: v2bcc2(0x1d6) = CONST 
    0x2bce2: CALLPRIVATE v2bcc2(0x1d6)

    Begin block 0x2b2a2
    prev=[0x3d], succ=[]
    =================================
    0x2b2c2: v2b2c2(0x1c1) = CONST 
    0x2b2e2: CALLPRIVATE v2b2c2(0x1c1)

    Begin block 0x2a8a2
    prev=[0x32], succ=[]
    =================================
    0x2a8c2: v2a8c2(0x19c) = CONST 
    0x2a8e2: CALLPRIVATE v2a8c2(0x19c)

    Begin block 0x29ea2
    prev=[0x27], succ=[]
    =================================
    0x29ec2: v29ec2(0x166) = CONST 
    0x29ee2: CALLPRIVATE v29ec2(0x166)

    Begin block 0x294a2
    prev=[0xd], succ=[]
    =================================
    0x294c2: v294c2(0xdc) = CONST 
    0x294e2: CALLPRIVATE v294c2(0xdc)

}

function approve(address,uint256)() public {
    Begin block 0x166
    prev=[], succ=[0x16d, 0x171]
    =================================
    0x167: v167 = CALLVALUE 
    0x168: v168 = ISZERO v167
    0x169: v169(0x171) = CONST 
    0x16c: JUMPI v169(0x171), v168

    Begin block 0x16d
    prev=[0x166], succ=[]
    =================================
    0x16d: v16d(0x0) = CONST 
    0x170: REVERT v16d(0x0), v16d(0x0)

    Begin block 0x171
    prev=[0x166], succ=[0xd117]
    =================================
    0x172: v172(0xd117) = CONST 
    0x175: v175(0x1) = CONST 
    0x177: v177(0xa0) = CONST 
    0x179: v179(0x2) = CONST 
    0x17b: v17b(0x10000000000000000000000000000000000000000) = EXP v179(0x2), v177(0xa0)
    0x17c: v17c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17b(0x10000000000000000000000000000000000000000), v175(0x1)
    0x17d: v17d(0x4) = CONST 
    0x17f: v17f = CALLDATALOAD v17d(0x4)
    0x180: v180 = AND v17f, v17c(0xffffffffffffffffffffffffffffffffffffffff)
    0x181: v181(0x24) = CONST 
    0x183: v183 = CALLDATALOAD v181(0x24)
    0x184: v184(0x3a7) = CONST 
    0x187: v187_0 = CALLPRIVATE v184(0x3a7), v183, v180, v172(0xd117)

    Begin block 0xd117
    prev=[0x171], succ=[]
    =================================
    0xd118: vd118(0x40) = CONST 
    0xd11a: vd11a = MLOAD vd118(0x40)
    0xd11c: vd11c = ISZERO v187_0
    0xd11d: vd11d = ISZERO vd11c
    0xd11f: MSTORE vd11a, vd11d
    0xd120: vd120(0x20) = CONST 
    0xd122: vd122 = ADD vd120(0x20), vd11a
    0xd123: vd123(0x40) = CONST 
    0xd125: vd125 = MLOAD vd123(0x40)
    0xd128: vd128 = SUB vd122, vd125
    0xd12a: RETURN vd125, vd128

}

function totalSupply()() public {
    Begin block 0x19c
    prev=[], succ=[0x1a3, 0x1a7]
    =================================
    0x19d: v19d = CALLVALUE 
    0x19e: v19e = ISZERO v19d
    0x19f: v19f(0x1a7) = CONST 
    0x1a2: JUMPI v19f(0x1a7), v19e

    Begin block 0x1a3
    prev=[0x19c], succ=[]
    =================================
    0x1a3: v1a3(0x0) = CONST 
    0x1a6: REVERT v1a3(0x0), v1a3(0x0)

    Begin block 0x1a7
    prev=[0x19c], succ=[0x475]
    =================================
    0x1a8: v1a8(0xd14a) = CONST 
    0x1ab: v1ab(0x475) = CONST 
    0x1ae: JUMP v1ab(0x475)

    Begin block 0x475
    prev=[0x1a7], succ=[0xd14a]
    =================================
    0x476: v476(0x11c37937e08000) = CONST 
    0x47f: JUMP v1a8(0xd14a)

    Begin block 0xd14a
    prev=[0x475], succ=[]
    =================================
    0xd14b: vd14b(0x40) = CONST 
    0xd14d: vd14d = MLOAD vd14b(0x40)
    0xd150: MSTORE vd14d, v476(0x11c37937e08000)
    0xd151: vd151(0x20) = CONST 
    0xd153: vd153 = ADD vd151(0x20), vd14d
    0xd154: vd154(0x40) = CONST 
    0xd156: vd156 = MLOAD vd154(0x40)
    0xd159: vd159 = SUB vd153, vd156
    0xd15b: RETURN vd156, vd159

}

function swapProxyTokens()() public {
    Begin block 0x1c1
    prev=[], succ=[0x1c8, 0x1cc]
    =================================
    0x1c2: v1c2 = CALLVALUE 
    0x1c3: v1c3 = ISZERO v1c2
    0x1c4: v1c4(0x1cc) = CONST 
    0x1c7: JUMPI v1c4(0x1cc), v1c3

    Begin block 0x1c8
    prev=[0x1c1], succ=[]
    =================================
    0x1c8: v1c8(0x0) = CONST 
    0x1cb: REVERT v1c8(0x0), v1c8(0x0)

    Begin block 0x1cc
    prev=[0x1c1], succ=[0xd17b]
    =================================
    0x1cd: v1cd(0xd17b) = CONST 
    0x1d0: v1d0(0x480) = CONST 
    0x1d3: CALLPRIVATE v1d0(0x480), v1cd(0xd17b)

    Begin block 0xd17b
    prev=[0x1cc], succ=[]
    =================================
    0xd17c: STOP 

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1d6
    prev=[], succ=[0x1dd, 0x1e1]
    =================================
    0x1d7: v1d7 = CALLVALUE 
    0x1d8: v1d8 = ISZERO v1d7
    0x1d9: v1d9(0x1e1) = CONST 
    0x1dc: JUMPI v1d9(0x1e1), v1d8

    Begin block 0x1dd
    prev=[0x1d6], succ=[]
    =================================
    0x1dd: v1dd(0x0) = CONST 
    0x1e0: REVERT v1dd(0x0), v1dd(0x0)

    Begin block 0x1e1
    prev=[0x1d6], succ=[0xd19c]
    =================================
    0x1e2: v1e2(0xd19c) = CONST 
    0x1e5: v1e5(0x1) = CONST 
    0x1e7: v1e7(0xa0) = CONST 
    0x1e9: v1e9(0x2) = CONST 
    0x1eb: v1eb(0x10000000000000000000000000000000000000000) = EXP v1e9(0x2), v1e7(0xa0)
    0x1ec: v1ec(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1eb(0x10000000000000000000000000000000000000000), v1e5(0x1)
    0x1ed: v1ed(0x4) = CONST 
    0x1ef: v1ef = CALLDATALOAD v1ed(0x4)
    0x1f1: v1f1 = AND v1ec(0xffffffffffffffffffffffffffffffffffffffff), v1ef
    0x1f3: v1f3(0x24) = CONST 
    0x1f5: v1f5 = CALLDATALOAD v1f3(0x24)
    0x1f6: v1f6 = AND v1f5, v1ec(0xffffffffffffffffffffffffffffffffffffffff)
    0x1f7: v1f7(0x44) = CONST 
    0x1f9: v1f9 = CALLDATALOAD v1f7(0x44)
    0x1fa: v1fa(0x683) = CONST 
    0x1fd: v1fd_0 = CALLPRIVATE v1fa(0x683), v1f9, v1f6, v1f1, v1e2(0xd19c)

    Begin block 0xd19c
    prev=[0x1e1], succ=[]
    =================================
    0xd19d: vd19d(0x40) = CONST 
    0xd19f: vd19f = MLOAD vd19d(0x40)
    0xd1a1: vd1a1 = ISZERO v1fd_0
    0xd1a2: vd1a2 = ISZERO vd1a1
    0xd1a4: MSTORE vd19f, vd1a2
    0xd1a5: vd1a5(0x20) = CONST 
    0xd1a7: vd1a7 = ADD vd1a5(0x20), vd19f
    0xd1a8: vd1a8(0x40) = CONST 
    0xd1aa: vd1aa = MLOAD vd1a8(0x40)
    0xd1ad: vd1ad = SUB vd1a7, vd1aa
    0xd1af: RETURN vd1aa, vd1ad

}

function decimals()() public {
    Begin block 0x1fe
    prev=[], succ=[0x205, 0x209]
    =================================
    0x1ff: v1ff = CALLVALUE 
    0x200: v200 = ISZERO v1ff
    0x201: v201(0x209) = CONST 
    0x204: JUMPI v201(0x209), v200

    Begin block 0x205
    prev=[0x1fe], succ=[]
    =================================
    0x205: v205(0x0) = CONST 
    0x208: REVERT v205(0x0), v205(0x0)

    Begin block 0x209
    prev=[0x1fe], succ=[0x71f]
    =================================
    0x20a: v20a(0x211) = CONST 
    0x20d: v20d(0x71f) = CONST 
    0x210: JUMP v20d(0x71f)

    Begin block 0x71f
    prev=[0x209], succ=[0x211]
    =================================
    0x720: v720(0x8) = CONST 
    0x723: JUMP v20a(0x211)

    Begin block 0x211
    prev=[0x71f], succ=[]
    =================================
    0x212: v212(0x40) = CONST 
    0x214: v214 = MLOAD v212(0x40)
    0x215: v215(0xff) = CONST 
    0x219: v219 = AND v720(0x8), v215(0xff)
    0x21b: MSTORE v214, v219
    0x21c: v21c(0x20) = CONST 
    0x21e: v21e = ADD v21c(0x20), v214
    0x21f: v21f(0x40) = CONST 
    0x221: v221 = MLOAD v21f(0x40)
    0x224: v224 = SUB v21e, v221
    0x226: RETURN v221, v224

}

function allowed(address,address)() public {
    Begin block 0x227
    prev=[], succ=[0x22e, 0x232]
    =================================
    0x228: v228 = CALLVALUE 
    0x229: v229 = ISZERO v228
    0x22a: v22a(0x232) = CONST 
    0x22d: JUMPI v22a(0x232), v229

    Begin block 0x22e
    prev=[0x227], succ=[]
    =================================
    0x22e: v22e(0x0) = CONST 
    0x231: REVERT v22e(0x0), v22e(0x0)

    Begin block 0x232
    prev=[0x227], succ=[0x724]
    =================================
    0x233: v233(0xd1cf) = CONST 
    0x236: v236(0x1) = CONST 
    0x238: v238(0xa0) = CONST 
    0x23a: v23a(0x2) = CONST 
    0x23c: v23c(0x10000000000000000000000000000000000000000) = EXP v23a(0x2), v238(0xa0)
    0x23d: v23d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23c(0x10000000000000000000000000000000000000000), v236(0x1)
    0x23e: v23e(0x4) = CONST 
    0x240: v240 = CALLDATALOAD v23e(0x4)
    0x242: v242 = AND v23d(0xffffffffffffffffffffffffffffffffffffffff), v240
    0x244: v244(0x24) = CONST 
    0x246: v246 = CALLDATALOAD v244(0x24)
    0x247: v247 = AND v246, v23d(0xffffffffffffffffffffffffffffffffffffffff)
    0x248: v248(0x724) = CONST 
    0x24b: JUMP v248(0x724)

    Begin block 0x724
    prev=[0x232], succ=[0xd1cf]
    =================================
    0x725: v725(0x3) = CONST 
    0x727: v727(0x20) = CONST 
    0x72b: MSTORE v727(0x20), v725(0x3)
    0x72c: v72c(0x0) = CONST 
    0x730: MSTORE v72c(0x0), v242
    0x731: v731(0x40) = CONST 
    0x735: v735 = SHA3 v72c(0x0), v731(0x40)
    0x738: MSTORE v727(0x20), v735
    0x73b: MSTORE v72c(0x0), v247
    0x73d: v73d = SHA3 v72c(0x0), v731(0x40)
    0x73e: v73e = SLOAD v73d
    0x740: JUMP v233(0xd1cf)

    Begin block 0xd1cf
    prev=[0x724], succ=[]
    =================================
    0xd1d0: vd1d0(0x40) = CONST 
    0xd1d2: vd1d2 = MLOAD vd1d0(0x40)
    0xd1d5: MSTORE vd1d2, v73e
    0xd1d6: vd1d6(0x20) = CONST 
    0xd1d8: vd1d8 = ADD vd1d6(0x20), vd1d2
    0xd1d9: vd1d9(0x40) = CONST 
    0xd1db: vd1db = MLOAD vd1d9(0x40)
    0xd1de: vd1de = SUB vd1d8, vd1db
    0xd1e0: RETURN vd1db, vd1de

}

function balanceOf(address)() public {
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
    prev=[0x24c], succ=[0x741]
    =================================
    0x258: v258(0xd200) = CONST 
    0x25b: v25b(0x1) = CONST 
    0x25d: v25d(0xa0) = CONST 
    0x25f: v25f(0x2) = CONST 
    0x261: v261(0x10000000000000000000000000000000000000000) = EXP v25f(0x2), v25d(0xa0)
    0x262: v262(0xffffffffffffffffffffffffffffffffffffffff) = SUB v261(0x10000000000000000000000000000000000000000), v25b(0x1)
    0x263: v263(0x4) = CONST 
    0x265: v265 = CALLDATALOAD v263(0x4)
    0x266: v266 = AND v265, v262(0xffffffffffffffffffffffffffffffffffffffff)
    0x267: v267(0x741) = CONST 
    0x26a: JUMP v267(0x741)

    Begin block 0x741
    prev=[0x257], succ=[0xd200]
    =================================
    0x742: v742(0x1) = CONST 
    0x744: v744(0xa0) = CONST 
    0x746: v746(0x2) = CONST 
    0x748: v748(0x10000000000000000000000000000000000000000) = EXP v746(0x2), v744(0xa0)
    0x749: v749(0xffffffffffffffffffffffffffffffffffffffff) = SUB v748(0x10000000000000000000000000000000000000000), v742(0x1)
    0x74a: v74a = AND v749(0xffffffffffffffffffffffffffffffffffffffff), v266
    0x74b: v74b(0x0) = CONST 
    0x74f: MSTORE v74b(0x0), v74a
    0x750: v750(0x2) = CONST 
    0x752: v752(0x20) = CONST 
    0x754: MSTORE v752(0x20), v750(0x2)
    0x755: v755(0x40) = CONST 
    0x758: v758 = SHA3 v74b(0x0), v755(0x40)
    0x759: v759 = SLOAD v758
    0x75b: JUMP v258(0xd200)

    Begin block 0xd200
    prev=[0x741], succ=[]
    =================================
    0xd201: vd201(0x40) = CONST 
    0xd203: vd203 = MLOAD vd201(0x40)
    0xd206: MSTORE vd203, v759
    0xd207: vd207(0x20) = CONST 
    0xd209: vd209 = ADD vd207(0x20), vd203
    0xd20a: vd20a(0x40) = CONST 
    0xd20c: vd20c = MLOAD vd20a(0x40)
    0xd20f: vd20f = SUB vd209, vd20c
    0xd211: RETURN vd20c, vd20f

}

function owner()() public {
    Begin block 0x26b
    prev=[], succ=[0x272, 0x276]
    =================================
    0x26c: v26c = CALLVALUE 
    0x26d: v26d = ISZERO v26c
    0x26e: v26e(0x276) = CONST 
    0x271: JUMPI v26e(0x276), v26d

    Begin block 0x272
    prev=[0x26b], succ=[]
    =================================
    0x272: v272(0x0) = CONST 
    0x275: REVERT v272(0x0), v272(0x0)

    Begin block 0x276
    prev=[0x26b], succ=[0x75c]
    =================================
    0x277: v277(0xd231) = CONST 
    0x27a: v27a(0x75c) = CONST 
    0x27d: JUMP v27a(0x75c)

    Begin block 0x75c
    prev=[0x276], succ=[0xd231]
    =================================
    0x75d: v75d(0x0) = CONST 
    0x75f: v75f = SLOAD v75d(0x0)
    0x760: v760(0x1) = CONST 
    0x762: v762(0xa0) = CONST 
    0x764: v764(0x2) = CONST 
    0x766: v766(0x10000000000000000000000000000000000000000) = EXP v764(0x2), v762(0xa0)
    0x767: v767(0xffffffffffffffffffffffffffffffffffffffff) = SUB v766(0x10000000000000000000000000000000000000000), v760(0x1)
    0x768: v768 = AND v767(0xffffffffffffffffffffffffffffffffffffffff), v75f
    0x76a: JUMP v277(0xd231)

    Begin block 0xd231
    prev=[0x75c], succ=[]
    =================================
    0xd232: vd232(0x40) = CONST 
    0xd234: vd234 = MLOAD vd232(0x40)
    0xd235: vd235(0x1) = CONST 
    0xd237: vd237(0xa0) = CONST 
    0xd239: vd239(0x2) = CONST 
    0xd23b: vd23b(0x10000000000000000000000000000000000000000) = EXP vd239(0x2), vd237(0xa0)
    0xd23c: vd23c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd23b(0x10000000000000000000000000000000000000000), vd235(0x1)
    0xd23f: vd23f = AND v768, vd23c(0xffffffffffffffffffffffffffffffffffffffff)
    0xd241: MSTORE vd234, vd23f
    0xd242: vd242(0x20) = CONST 
    0xd244: vd244 = ADD vd242(0x20), vd234
    0xd245: vd245(0x40) = CONST 
    0xd247: vd247 = MLOAD vd245(0x40)
    0xd24a: vd24a = SUB vd244, vd247
    0xd24c: RETURN vd247, vd24a

}

function symbol()() public {
    Begin block 0x29a
    prev=[], succ=[0x2a1, 0x2a5]
    =================================
    0x29b: v29b = CALLVALUE 
    0x29c: v29c = ISZERO v29b
    0x29d: v29d(0x2a5) = CONST 
    0x2a0: JUMPI v29d(0x2a5), v29c

    Begin block 0x2a1
    prev=[0x29a], succ=[]
    =================================
    0x2a1: v2a1(0x0) = CONST 
    0x2a4: REVERT v2a1(0x0), v2a1(0x0)

    Begin block 0x2a5
    prev=[0x29a], succ=[0x76b]
    =================================
    0x2a6: v2a6(0xd26c) = CONST 
    0x2a9: v2a9(0x76b) = CONST 
    0x2ac: JUMP v2a9(0x76b)

    Begin block 0x76b
    prev=[0x2a5], succ=[0xd26c]
    =================================
    0x76c: v76c(0x40) = CONST 
    0x76f: v76f = MLOAD v76c(0x40)
    0x772: v772 = ADD v76f, v76c(0x40)
    0x773: v773(0x40) = CONST 
    0x775: MSTORE v773(0x40), v772
    0x776: v776(0x4) = CONST 
    0x779: MSTORE v76f, v776(0x4)
    0x77a: v77a(0x6550525800000000000000000000000000000000000000000000000000000000) = CONST 
    0x79b: v79b(0x20) = CONST 
    0x79e: v79e = ADD v76f, v79b(0x20)
    0x79f: MSTORE v79e, v77a(0x6550525800000000000000000000000000000000000000000000000000000000)
    0x7a1: JUMP v2a6(0xd26c)

    Begin block 0xd26c
    prev=[0x76b], succ=[0x1130x29a]
    =================================
    0xd26d: vd26d(0x40) = CONST 
    0xd26f: vd26f = MLOAD vd26d(0x40)
    0xd270: vd270(0x20) = CONST 
    0xd274: MSTORE vd26f, vd270(0x20)
    0xd278: vd278 = ADD vd26f, vd270(0x20)
    0xd27c: vd27c = MLOAD v76f
    0xd27e: MSTORE vd278, vd27c
    0xd27f: vd27f(0x20) = CONST 
    0xd281: vd281 = ADD vd27f(0x20), vd278
    0xd285: vd285 = MLOAD v76f
    0xd287: vd287(0x20) = CONST 
    0xd289: vd289 = ADD vd287(0x20), v76f
    0xd28e: vd28e(0x0) = CONST 
    0xe89f: ve89f(0x113) = CONST 
    0xe8bf: JUMP ve89f(0x113)

    Begin block 0x1130x29a
    prev=[0xd26c, 0x11c0x29a], succ=[0x11c0x29a, 0x12b0x29a]
    =================================
    0x1130x29a_0x0: v11329a_0 = PHI vd28e(0x0), v29a126
    0x1160x29a: v29a116 = LT v11329a_0, vd285
    0x1170x29a: v29a117 = ISZERO v29a116
    0x1180x29a: v29a118(0x12b) = CONST 
    0x11b0x29a: JUMPI v29a118(0x12b), v29a117

    Begin block 0x11c0x29a
    prev=[0x1130x29a], succ=[0x1130x29a]
    =================================
    0x11c0x29a_0x0: v11c29a_0 = PHI vd28e(0x0), v29a126
    0x11e0x29a: v29a11e = ADD vd289, v11c29a_0
    0x11f0x29a: v29a11f = MLOAD v29a11e
    0x1220x29a: v29a122 = ADD v11c29a_0, vd281
    0x1230x29a: MSTORE v29a122, v29a11f
    0x1240x29a: v29a124(0x20) = CONST 
    0x1260x29a: v29a126 = ADD v29a124(0x20), v11c29a_0
    0x1270x29a: v29a127(0x113) = CONST 
    0x12a0x29a: JUMP v29a127(0x113)

    Begin block 0x12b0x29a
    prev=[0x1130x29a], succ=[0x13f0x29a, 0x1580x29a]
    =================================
    0x1340x29a: v29a134 = ADD vd285, vd281
    0x1360x29a: v29a136(0x1f) = CONST 
    0x1380x29a: v29a138 = AND v29a136(0x1f), vd285
    0x13a0x29a: v29a13a = ISZERO v29a138
    0x13b0x29a: v29a13b(0x158) = CONST 
    0x13e0x29a: JUMPI v29a13b(0x158), v29a13a

    Begin block 0x13f0x29a
    prev=[0x12b0x29a], succ=[0x1580x29a]
    =================================
    0x1410x29a: v29a141 = SUB v29a134, v29a138
    0x1430x29a: v29a143 = MLOAD v29a141
    0x1440x29a: v29a144(0x1) = CONST 
    0x1470x29a: v29a147(0x20) = CONST 
    0x1490x29a: v29a149 = SUB v29a147(0x20), v29a138
    0x14a0x29a: v29a14a(0x100) = CONST 
    0x14d0x29a: v29a14d = EXP v29a14a(0x100), v29a149
    0x14e0x29a: v29a14e = SUB v29a14d, v29a144(0x1)
    0x14f0x29a: v29a14f = NOT v29a14e
    0x1500x29a: v29a150 = AND v29a14f, v29a143
    0x1520x29a: MSTORE v29a141, v29a150
    0x1530x29a: v29a153(0x20) = CONST 
    0x1550x29a: v29a155 = ADD v29a153(0x20), v29a141
    0x21220x29a: v29a2122(0x158) = CONST 
    0x21420x29a: JUMP v29a2122(0x158)

    Begin block 0x1580x29a
    prev=[0x12b0x29a, 0x13f0x29a], succ=[]
    =================================
    0x1580x29a_0x1: v15829a_1 = PHI v29a155, v29a134
    0x15e0x29a: v29a15e(0x40) = CONST 
    0x1600x29a: v29a160 = MLOAD v29a15e(0x40)
    0x1630x29a: v29a163 = SUB v15829a_1, v29a160
    0x1650x29a: RETURN v29a160, v29a163

}

function changeOwner(address)() public {
    Begin block 0x2ad
    prev=[], succ=[0x2b4, 0x2b8]
    =================================
    0x2ae: v2ae = CALLVALUE 
    0x2af: v2af = ISZERO v2ae
    0x2b0: v2b0(0x2b8) = CONST 
    0x2b3: JUMPI v2b0(0x2b8), v2af

    Begin block 0x2b4
    prev=[0x2ad], succ=[]
    =================================
    0x2b4: v2b4(0x0) = CONST 
    0x2b7: REVERT v2b4(0x0), v2b4(0x0)

    Begin block 0x2b8
    prev=[0x2ad], succ=[0x7a2]
    =================================
    0x2b9: v2b9(0xe8df) = CONST 
    0x2bc: v2bc(0x1) = CONST 
    0x2be: v2be(0xa0) = CONST 
    0x2c0: v2c0(0x2) = CONST 
    0x2c2: v2c2(0x10000000000000000000000000000000000000000) = EXP v2c0(0x2), v2be(0xa0)
    0x2c3: v2c3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c2(0x10000000000000000000000000000000000000000), v2bc(0x1)
    0x2c4: v2c4(0x4) = CONST 
    0x2c6: v2c6 = CALLDATALOAD v2c4(0x4)
    0x2c7: v2c7 = AND v2c6, v2c3(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c8: v2c8(0x7a2) = CONST 
    0x2cb: JUMP v2c8(0x7a2)

    Begin block 0x7a2
    prev=[0x2b8], succ=[0x7b9, 0x7bd]
    =================================
    0x7a3: v7a3(0x0) = CONST 
    0x7a5: v7a5 = SLOAD v7a3(0x0)
    0x7a6: v7a6 = CALLER 
    0x7a7: v7a7(0x1) = CONST 
    0x7a9: v7a9(0xa0) = CONST 
    0x7ab: v7ab(0x2) = CONST 
    0x7ad: v7ad(0x10000000000000000000000000000000000000000) = EXP v7ab(0x2), v7a9(0xa0)
    0x7ae: v7ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ad(0x10000000000000000000000000000000000000000), v7a7(0x1)
    0x7b1: v7b1 = AND v7ae(0xffffffffffffffffffffffffffffffffffffffff), v7a6
    0x7b3: v7b3 = AND v7a5, v7ae(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b4: v7b4 = EQ v7b3, v7b1
    0x7b5: v7b5(0x7bd) = CONST 
    0x7b8: JUMPI v7b5(0x7bd), v7b4

    Begin block 0x7b9
    prev=[0x7a2], succ=[]
    =================================
    0x7b9: v7b9(0x0) = CONST 
    0x7bc: REVERT v7b9(0x0), v7b9(0x0)

    Begin block 0x7bd
    prev=[0x7a2], succ=[0xe8df]
    =================================
    0x7be: v7be(0x0) = CONST 
    0x7c1: v7c1 = SLOAD v7be(0x0)
    0x7c2: v7c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d7: v7d7(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v7c2(0xffffffffffffffffffffffffffffffffffffffff)
    0x7d8: v7d8 = AND v7d7(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v7c1
    0x7d9: v7d9(0x1) = CONST 
    0x7db: v7db(0xa0) = CONST 
    0x7dd: v7dd(0x2) = CONST 
    0x7df: v7df(0x10000000000000000000000000000000000000000) = EXP v7dd(0x2), v7db(0xa0)
    0x7e0: v7e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7df(0x10000000000000000000000000000000000000000), v7d9(0x1)
    0x7e4: v7e4 = AND v7e0(0xffffffffffffffffffffffffffffffffffffffff), v2c7
    0x7e8: v7e8 = OR v7e4, v7d8
    0x7ea: SSTORE v7be(0x0), v7e8
    0x7eb: JUMP v2b9(0xe8df)

    Begin block 0xe8df
    prev=[0x7bd], succ=[]
    =================================
    0xe8e0: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x2cc
    prev=[], succ=[0x2d3, 0x2d7]
    =================================
    0x2cd: v2cd = CALLVALUE 
    0x2ce: v2ce = ISZERO v2cd
    0x2cf: v2cf(0x2d7) = CONST 
    0x2d2: JUMPI v2cf(0x2d7), v2ce

    Begin block 0x2d3
    prev=[0x2cc], succ=[]
    =================================
    0x2d3: v2d3(0x0) = CONST 
    0x2d6: REVERT v2d3(0x0), v2d3(0x0)

    Begin block 0x2d7
    prev=[0x2cc], succ=[0xe900]
    =================================
    0x2d8: v2d8(0xe900) = CONST 
    0x2db: v2db(0x1) = CONST 
    0x2dd: v2dd(0xa0) = CONST 
    0x2df: v2df(0x2) = CONST 
    0x2e1: v2e1(0x10000000000000000000000000000000000000000) = EXP v2df(0x2), v2dd(0xa0)
    0x2e2: v2e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e1(0x10000000000000000000000000000000000000000), v2db(0x1)
    0x2e3: v2e3(0x4) = CONST 
    0x2e5: v2e5 = CALLDATALOAD v2e3(0x4)
    0x2e6: v2e6 = AND v2e5, v2e2(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e7: v2e7(0x24) = CONST 
    0x2e9: v2e9 = CALLDATALOAD v2e7(0x24)
    0x2ea: v2ea(0x7ec) = CONST 
    0x2ed: v2ed_0 = CALLPRIVATE v2ea(0x7ec), v2e9, v2e6, v2d8(0xe900)

    Begin block 0xe900
    prev=[0x2d7], succ=[]
    =================================
    0xe901: ve901(0x40) = CONST 
    0xe903: ve903 = MLOAD ve901(0x40)
    0xe905: ve905 = ISZERO v2ed_0
    0xe906: ve906 = ISZERO ve905
    0xe908: MSTORE ve903, ve906
    0xe909: ve909(0x20) = CONST 
    0xe90b: ve90b = ADD ve909(0x20), ve903
    0xe90c: ve90c(0x40) = CONST 
    0xe90e: ve90e = MLOAD ve90c(0x40)
    0xe911: ve911 = SUB ve90b, ve90e
    0xe913: RETURN ve90e, ve911

}

function issuingTokenOwner()() public {
    Begin block 0x2ee
    prev=[], succ=[0x2f5, 0x2f9]
    =================================
    0x2ef: v2ef = CALLVALUE 
    0x2f0: v2f0 = ISZERO v2ef
    0x2f1: v2f1(0x2f9) = CONST 
    0x2f4: JUMPI v2f1(0x2f9), v2f0

    Begin block 0x2f5
    prev=[0x2ee], succ=[]
    =================================
    0x2f5: v2f5(0x0) = CONST 
    0x2f8: REVERT v2f5(0x0), v2f5(0x0)

    Begin block 0x2f9
    prev=[0x2ee], succ=[0x81f]
    =================================
    0x2fa: v2fa(0xe933) = CONST 
    0x2fd: v2fd(0x81f) = CONST 
    0x300: JUMP v2fd(0x81f)

    Begin block 0x81f
    prev=[0x2f9], succ=[0xe933]
    =================================
    0x820: v820(0x1) = CONST 
    0x822: v822 = SLOAD v820(0x1)
    0x823: v823(0x1) = CONST 
    0x825: v825(0xa0) = CONST 
    0x827: v827(0x2) = CONST 
    0x829: v829(0x10000000000000000000000000000000000000000) = EXP v827(0x2), v825(0xa0)
    0x82a: v82a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v829(0x10000000000000000000000000000000000000000), v823(0x1)
    0x82b: v82b = AND v82a(0xffffffffffffffffffffffffffffffffffffffff), v822
    0x82d: JUMP v2fa(0xe933)

    Begin block 0xe933
    prev=[0x81f], succ=[]
    =================================
    0xe934: ve934(0x40) = CONST 
    0xe936: ve936 = MLOAD ve934(0x40)
    0xe937: ve937(0x1) = CONST 
    0xe939: ve939(0xa0) = CONST 
    0xe93b: ve93b(0x2) = CONST 
    0xe93d: ve93d(0x10000000000000000000000000000000000000000) = EXP ve93b(0x2), ve939(0xa0)
    0xe93e: ve93e(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve93d(0x10000000000000000000000000000000000000000), ve937(0x1)
    0xe941: ve941 = AND v82b, ve93e(0xffffffffffffffffffffffffffffffffffffffff)
    0xe943: MSTORE ve936, ve941
    0xe944: ve944(0x20) = CONST 
    0xe946: ve946 = ADD ve944(0x20), ve936
    0xe947: ve947(0x40) = CONST 
    0xe949: ve949 = MLOAD ve947(0x40)
    0xe94c: ve94c = SUB ve946, ve949
    0xe94e: RETURN ve949, ve94c

}

function transfersEnabled()() public {
    Begin block 0x301
    prev=[], succ=[0x308, 0x30c]
    =================================
    0x302: v302 = CALLVALUE 
    0x303: v303 = ISZERO v302
    0x304: v304(0x30c) = CONST 
    0x307: JUMPI v304(0x30c), v303

    Begin block 0x308
    prev=[0x301], succ=[]
    =================================
    0x308: v308(0x0) = CONST 
    0x30b: REVERT v308(0x0), v308(0x0)

    Begin block 0x30c
    prev=[0x301], succ=[0x82e]
    =================================
    0x30d: v30d(0xe96e) = CONST 
    0x310: v310(0x82e) = CONST 
    0x313: JUMP v310(0x82e)

    Begin block 0x82e
    prev=[0x30c], succ=[0xe96e]
    =================================
    0x82f: v82f(0x4) = CONST 
    0x831: v831 = SLOAD v82f(0x4)
    0x832: v832(0xff) = CONST 
    0x834: v834 = AND v832(0xff), v831
    0x836: JUMP v30d(0xe96e)

    Begin block 0xe96e
    prev=[0x82e], succ=[]
    =================================
    0xe96f: ve96f(0x40) = CONST 
    0xe971: ve971 = MLOAD ve96f(0x40)
    0xe973: ve973 = ISZERO v834
    0xe974: ve974 = ISZERO ve973
    0xe976: MSTORE ve971, ve974
    0xe977: ve977(0x20) = CONST 
    0xe979: ve979 = ADD ve977(0x20), ve971
    0xe97a: ve97a(0x40) = CONST 
    0xe97c: ve97c = MLOAD ve97a(0x40)
    0xe97f: ve97f = SUB ve979, ve97c
    0xe981: RETURN ve97c, ve97f

}

function allowance(address,address)() public {
    Begin block 0x314
    prev=[], succ=[0x31b, 0x31f]
    =================================
    0x315: v315 = CALLVALUE 
    0x316: v316 = ISZERO v315
    0x317: v317(0x31f) = CONST 
    0x31a: JUMPI v317(0x31f), v316

    Begin block 0x31b
    prev=[0x314], succ=[]
    =================================
    0x31b: v31b(0x0) = CONST 
    0x31e: REVERT v31b(0x0), v31b(0x0)

    Begin block 0x31f
    prev=[0x314], succ=[0x837]
    =================================
    0x320: v320(0xe9a1) = CONST 
    0x323: v323(0x1) = CONST 
    0x325: v325(0xa0) = CONST 
    0x327: v327(0x2) = CONST 
    0x329: v329(0x10000000000000000000000000000000000000000) = EXP v327(0x2), v325(0xa0)
    0x32a: v32a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v329(0x10000000000000000000000000000000000000000), v323(0x1)
    0x32b: v32b(0x4) = CONST 
    0x32d: v32d = CALLDATALOAD v32b(0x4)
    0x32f: v32f = AND v32a(0xffffffffffffffffffffffffffffffffffffffff), v32d
    0x331: v331(0x24) = CONST 
    0x333: v333 = CALLDATALOAD v331(0x24)
    0x334: v334 = AND v333, v32a(0xffffffffffffffffffffffffffffffffffffffff)
    0x335: v335(0x837) = CONST 
    0x338: JUMP v335(0x837)

    Begin block 0x837
    prev=[0x31f], succ=[0xe9a1]
    =================================
    0x838: v838(0x1) = CONST 
    0x83a: v83a(0xa0) = CONST 
    0x83c: v83c(0x2) = CONST 
    0x83e: v83e(0x10000000000000000000000000000000000000000) = EXP v83c(0x2), v83a(0xa0)
    0x83f: v83f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v83e(0x10000000000000000000000000000000000000000), v838(0x1)
    0x842: v842 = AND v83f(0xffffffffffffffffffffffffffffffffffffffff), v32f
    0x843: v843(0x0) = CONST 
    0x847: MSTORE v843(0x0), v842
    0x848: v848(0x3) = CONST 
    0x84a: v84a(0x20) = CONST 
    0x84e: MSTORE v84a(0x20), v848(0x3)
    0x84f: v84f(0x40) = CONST 
    0x853: v853 = SHA3 v843(0x0), v84f(0x40)
    0x857: v857 = AND v83f(0xffffffffffffffffffffffffffffffffffffffff), v334
    0x859: MSTORE v843(0x0), v857
    0x85d: MSTORE v84a(0x20), v853
    0x85e: v85e = SHA3 v843(0x0), v84f(0x40)
    0x85f: v85f = SLOAD v85e
    0x861: JUMP v320(0xe9a1)

    Begin block 0xe9a1
    prev=[0x837], succ=[]
    =================================
    0xe9a2: ve9a2(0x40) = CONST 
    0xe9a4: ve9a4 = MLOAD ve9a2(0x40)
    0xe9a7: MSTORE ve9a4, v85f
    0xe9a8: ve9a8(0x20) = CONST 
    0xe9aa: ve9aa = ADD ve9a8(0x20), ve9a4
    0xe9ab: ve9ab(0x40) = CONST 
    0xe9ad: ve9ad = MLOAD ve9ab(0x40)
    0xe9b0: ve9b0 = SUB ve9aa, ve9ad
    0xe9b2: RETURN ve9ad, ve9b0

}

function claimTokens(address)() public {
    Begin block 0x339
    prev=[], succ=[0x340, 0x344]
    =================================
    0x33a: v33a = CALLVALUE 
    0x33b: v33b = ISZERO v33a
    0x33c: v33c(0x344) = CONST 
    0x33f: JUMPI v33c(0x344), v33b

    Begin block 0x340
    prev=[0x339], succ=[]
    =================================
    0x340: v340(0x0) = CONST 
    0x343: REVERT v340(0x0), v340(0x0)

    Begin block 0x344
    prev=[0x339], succ=[0xe9d2]
    =================================
    0x345: v345(0xe9d2) = CONST 
    0x348: v348(0x1) = CONST 
    0x34a: v34a(0xa0) = CONST 
    0x34c: v34c(0x2) = CONST 
    0x34e: v34e(0x10000000000000000000000000000000000000000) = EXP v34c(0x2), v34a(0xa0)
    0x34f: v34f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34e(0x10000000000000000000000000000000000000000), v348(0x1)
    0x350: v350(0x4) = CONST 
    0x352: v352 = CALLDATALOAD v350(0x4)
    0x353: v353 = AND v352, v34f(0xffffffffffffffffffffffffffffffffffffffff)
    0x354: v354(0x862) = CONST 
    0x357: CALLPRIVATE v354(0x862), v353, v345(0xe9d2)

    Begin block 0xe9d2
    prev=[0x344], succ=[]
    =================================
    0xe9d3: STOP 

}

function enableTransfers(bool)() public {
    Begin block 0x358
    prev=[], succ=[0x35f, 0x363]
    =================================
    0x359: v359 = CALLVALUE 
    0x35a: v35a = ISZERO v359
    0x35b: v35b(0x363) = CONST 
    0x35e: JUMPI v35b(0x363), v35a

    Begin block 0x35f
    prev=[0x358], succ=[]
    =================================
    0x35f: v35f(0x0) = CONST 
    0x362: REVERT v35f(0x0), v35f(0x0)

    Begin block 0x363
    prev=[0x358], succ=[0xa0d]
    =================================
    0x364: v364(0xe9f3) = CONST 
    0x367: v367(0x4) = CONST 
    0x369: v369 = CALLDATALOAD v367(0x4)
    0x36a: v36a = ISZERO v369
    0x36b: v36b = ISZERO v36a
    0x36c: v36c(0xa0d) = CONST 
    0x36f: JUMP v36c(0xa0d)

    Begin block 0xa0d
    prev=[0x363], succ=[0xa24, 0xa28]
    =================================
    0xa0e: va0e(0x0) = CONST 
    0xa10: va10 = SLOAD va0e(0x0)
    0xa11: va11 = CALLER 
    0xa12: va12(0x1) = CONST 
    0xa14: va14(0xa0) = CONST 
    0xa16: va16(0x2) = CONST 
    0xa18: va18(0x10000000000000000000000000000000000000000) = EXP va16(0x2), va14(0xa0)
    0xa19: va19(0xffffffffffffffffffffffffffffffffffffffff) = SUB va18(0x10000000000000000000000000000000000000000), va12(0x1)
    0xa1c: va1c = AND va19(0xffffffffffffffffffffffffffffffffffffffff), va11
    0xa1e: va1e = AND va10, va19(0xffffffffffffffffffffffffffffffffffffffff)
    0xa1f: va1f = EQ va1e, va1c
    0xa20: va20(0xa28) = CONST 
    0xa23: JUMPI va20(0xa28), va1f

    Begin block 0xa24
    prev=[0xa0d], succ=[]
    =================================
    0xa24: va24(0x0) = CONST 
    0xa27: REVERT va24(0x0), va24(0x0)

    Begin block 0xa28
    prev=[0xa0d], succ=[0xe9f3]
    =================================
    0xa29: va29(0x4) = CONST 
    0xa2c: va2c = SLOAD va29(0x4)
    0xa2d: va2d(0xff) = CONST 
    0xa2f: va2f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va2d(0xff)
    0xa30: va30 = AND va2f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va2c
    0xa32: va32 = ISZERO v36b
    0xa33: va33 = ISZERO va32
    0xa37: va37 = OR va33, va30
    0xa39: SSTORE va29(0x4), va37
    0xa3a: JUMP v364(0xe9f3)

    Begin block 0xe9f3
    prev=[0xa28], succ=[]
    =================================
    0xe9f4: STOP 

}

function 0x3a7(v3a7arg0, v3a7arg1, v3a7arg2) private {
    Begin block 0x3a7
    prev=[], succ=[0x3b7, 0x3bb]
    =================================
    0x3a8: v3a8(0x4) = CONST 
    0x3aa: v3aa = SLOAD v3a8(0x4)
    0x3ab: v3ab(0x0) = CONST 
    0x3ae: v3ae(0xff) = CONST 
    0x3b0: v3b0 = AND v3ae(0xff), v3aa
    0x3b1: v3b1 = ISZERO v3b0
    0x3b2: v3b2 = ISZERO v3b1
    0x3b3: v3b3(0x3bb) = CONST 
    0x3b6: JUMPI v3b3(0x3bb), v3b2

    Begin block 0x3b7
    prev=[0x3a7], succ=[]
    =================================
    0x3b7: v3b7(0x0) = CONST 
    0x3ba: REVERT v3b7(0x0), v3b7(0x0)

    Begin block 0x3bb
    prev=[0x3a7], succ=[0x3cc, 0x3d0]
    =================================
    0x3bc: v3bc(0x1) = CONST 
    0x3be: v3be(0xa0) = CONST 
    0x3c0: v3c0(0x2) = CONST 
    0x3c2: v3c2(0x10000000000000000000000000000000000000000) = EXP v3c0(0x2), v3be(0xa0)
    0x3c3: v3c3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c2(0x10000000000000000000000000000000000000000), v3bc(0x1)
    0x3c5: v3c5 = AND v3a7arg1, v3c3(0xffffffffffffffffffffffffffffffffffffffff)
    0x3c6: v3c6 = ISZERO v3c5
    0x3c7: v3c7 = ISZERO v3c6
    0x3c8: v3c8(0x3d0) = CONST 
    0x3cb: JUMPI v3c8(0x3d0), v3c7

    Begin block 0x3cc
    prev=[0x3bb], succ=[]
    =================================
    0x3cc: v3cc(0x0) = CONST 
    0x3cf: REVERT v3cc(0x0), v3cc(0x0)

    Begin block 0x3d0
    prev=[0x3bb], succ=[0x3d8, 0x400]
    =================================
    0x3d2: v3d2 = ISZERO v3a7arg0
    0x3d4: v3d4(0x400) = CONST 
    0x3d7: JUMPI v3d4(0x400), v3d2

    Begin block 0x3d8
    prev=[0x3d0], succ=[0x400]
    =================================
    0x3d9: v3d9(0x1) = CONST 
    0x3db: v3db(0xa0) = CONST 
    0x3dd: v3dd(0x2) = CONST 
    0x3df: v3df(0x10000000000000000000000000000000000000000) = EXP v3dd(0x2), v3db(0xa0)
    0x3e0: v3e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3df(0x10000000000000000000000000000000000000000), v3d9(0x1)
    0x3e1: v3e1 = CALLER 
    0x3e3: v3e3 = AND v3e0(0xffffffffffffffffffffffffffffffffffffffff), v3e1
    0x3e4: v3e4(0x0) = CONST 
    0x3e8: MSTORE v3e4(0x0), v3e3
    0x3e9: v3e9(0x3) = CONST 
    0x3eb: v3eb(0x20) = CONST 
    0x3ef: MSTORE v3eb(0x20), v3e9(0x3)
    0x3f0: v3f0(0x40) = CONST 
    0x3f4: v3f4 = SHA3 v3e4(0x0), v3f0(0x40)
    0x3f7: v3f7 = AND v3a7arg1, v3e0(0xffffffffffffffffffffffffffffffffffffffff)
    0x3f9: MSTORE v3e4(0x0), v3f7
    0x3fc: MSTORE v3eb(0x20), v3f4
    0x3fd: v3fd = SHA3 v3e4(0x0), v3f0(0x40)
    0x3fe: v3fe = SLOAD v3fd
    0x3ff: v3ff = ISZERO v3fe
    0x2b22: v2b22(0x400) = CONST 
    0x2b42: JUMP v2b22(0x400)

    Begin block 0x400
    prev=[0x3d0, 0x3d8], succ=[0x407, 0x40b]
    =================================
    0x400_0x0: v400_0 = PHI v3d2, v3ff
    0x401: v401 = ISZERO v400_0
    0x402: v402 = ISZERO v401
    0x403: v403(0x40b) = CONST 
    0x406: JUMPI v403(0x40b), v402

    Begin block 0x407
    prev=[0x400], succ=[]
    =================================
    0x407: v407(0x0) = CONST 
    0x40a: REVERT v407(0x0), v407(0x0)

    Begin block 0x40b
    prev=[0x400], succ=[0xeb3c]
    =================================
    0x40c: v40c(0x1) = CONST 
    0x40e: v40e(0xa0) = CONST 
    0x410: v410(0x2) = CONST 
    0x412: v412(0x10000000000000000000000000000000000000000) = EXP v410(0x2), v40e(0xa0)
    0x413: v413(0xffffffffffffffffffffffffffffffffffffffff) = SUB v412(0x10000000000000000000000000000000000000000), v40c(0x1)
    0x414: v414 = CALLER 
    0x416: v416 = AND v413(0xffffffffffffffffffffffffffffffffffffffff), v414
    0x417: v417(0x0) = CONST 
    0x41b: MSTORE v417(0x0), v416
    0x41c: v41c(0x3) = CONST 
    0x41e: v41e(0x20) = CONST 
    0x422: MSTORE v41e(0x20), v41c(0x3)
    0x423: v423(0x40) = CONST 
    0x427: v427 = SHA3 v417(0x0), v423(0x40)
    0x42a: v42a = AND v3a7arg1, v413(0xffffffffffffffffffffffffffffffffffffffff)
    0x42d: MSTORE v417(0x0), v42a
    0x431: MSTORE v41e(0x20), v427
    0x435: v435 = SHA3 v417(0x0), v423(0x40)
    0x438: SSTORE v435, v3a7arg0
    0x439: v439(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x45d: v45d = MLOAD v423(0x40)
    0x460: MSTORE v45d, v3a7arg0
    0x461: v461(0x20) = CONST 
    0x463: v463 = ADD v461(0x20), v45d
    0x464: v464(0x40) = CONST 
    0x466: v466 = MLOAD v464(0x40)
    0x469: v469 = SUB v463, v466
    0x46b: LOG3 v466, v469, v439(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v416, v42a
    0x46d: v46d(0x1) = CONST 
    0x3522: v3522(0xeb3c) = CONST 
    0x3542: JUMP v3522(0xeb3c)

    Begin block 0xeb3c
    prev=[0x40b], succ=[]
    =================================
    0xeb41: RETURNPRIVATE v3a7arg2, v46d(0x1)

}

function 0x480(v480arg0) private {
    Begin block 0x480
    prev=[], succ=[0x4e1, 0x4e5]
    =================================
    0x481: v481(0x81be91c7e74ad0957b4156f782263e7b0b88cf7b) = CONST 
    0x496: v496(0x0) = CONST 
    0x49a: v49a(0x70a08231) = CONST 
    0x49f: v49f = CALLER 
    0x4a1: v4a1(0x40) = CONST 
    0x4a3: v4a3 = MLOAD v4a1(0x40)
    0x4a4: v4a4(0x20) = CONST 
    0x4a6: v4a6 = ADD v4a4(0x20), v4a3
    0x4a7: MSTORE v4a6, v496(0x0)
    0x4a8: v4a8(0x40) = CONST 
    0x4aa: v4aa = MLOAD v4a8(0x40)
    0x4ab: v4ab(0xe0) = CONST 
    0x4ad: v4ad(0x2) = CONST 
    0x4af: v4af(0x100000000000000000000000000000000000000000000000000000000) = EXP v4ad(0x2), v4ab(0xe0)
    0x4b0: v4b0(0xffffffff) = CONST 
    0x4b6: v4b6(0x70a08231) = AND v49a(0x70a08231), v4b0(0xffffffff)
    0x4b7: v4b7(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v4b6(0x70a08231), v4af(0x100000000000000000000000000000000000000000000000000000000)
    0x4b9: MSTORE v4aa, v4b7(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x4ba: v4ba(0x1) = CONST 
    0x4bc: v4bc(0xa0) = CONST 
    0x4be: v4be(0x2) = CONST 
    0x4c0: v4c0(0x10000000000000000000000000000000000000000) = EXP v4be(0x2), v4bc(0xa0)
    0x4c1: v4c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4c0(0x10000000000000000000000000000000000000000), v4ba(0x1)
    0x4c4: v4c4 = AND v49f, v4c1(0xffffffffffffffffffffffffffffffffffffffff)
    0x4c5: v4c5(0x4) = CONST 
    0x4c8: v4c8 = ADD v4aa, v4c5(0x4)
    0x4c9: MSTORE v4c8, v4c4
    0x4ca: v4ca(0x24) = CONST 
    0x4cc: v4cc = ADD v4ca(0x24), v4aa
    0x4cd: v4cd(0x20) = CONST 
    0x4cf: v4cf(0x40) = CONST 
    0x4d1: v4d1 = MLOAD v4cf(0x40)
    0x4d4: v4d4 = SUB v4cc, v4d1
    0x4d6: v4d6(0x0) = CONST 
    0x4da: v4da = EXTCODESIZE v481(0x81be91c7e74ad0957b4156f782263e7b0b88cf7b)
    0x4db: v4db = ISZERO v4da
    0x4dc: v4dc = ISZERO v4db
    0x4dd: v4dd(0x4e5) = CONST 
    0x4e0: JUMPI v4dd(0x4e5), v4dc

    Begin block 0x4e1
    prev=[0x480], succ=[]
    =================================
    0x4e1: v4e1(0x0) = CONST 
    0x4e4: REVERT v4e1(0x0), v4e1(0x0)

    Begin block 0x4e5
    prev=[0x480], succ=[0x4f2, 0x4f6]
    =================================
    0x4e6: v4e6(0x2c6) = CONST 
    0x4e9: v4e9 = GAS 
    0x4ea: v4ea = SUB v4e9, v4e6(0x2c6)
    0x4eb: v4eb = CALL v4ea, v481(0x81be91c7e74ad0957b4156f782263e7b0b88cf7b), v4d6(0x0), v4d1, v4d4, v4d1, v4cd(0x20)
    0x4ec: v4ec = ISZERO v4eb
    0x4ed: v4ed = ISZERO v4ec
    0x4ee: v4ee(0x4f6) = CONST 
    0x4f1: JUMPI v4ee(0x4f6), v4ed

    Begin block 0x4f2
    prev=[0x4e5], succ=[]
    =================================
    0x4f2: v4f2(0x0) = CONST 
    0x4f5: REVERT v4f2(0x0), v4f2(0x0)

    Begin block 0x4f6
    prev=[0x4e5], succ=[0x50a, 0x50e]
    =================================
    0x4fa: v4fa(0x40) = CONST 
    0x4fc: v4fc = MLOAD v4fa(0x40)
    0x4fe: v4fe = MLOAD v4fc
    0x502: v502(0x0) = CONST 
    0x505: v505 = GT v4fe, v502(0x0)
    0x506: v506(0x50e) = CONST 
    0x509: JUMPI v506(0x50e), v505

    Begin block 0x50a
    prev=[0x4f6], succ=[]
    =================================
    0x50a: v50a(0x0) = CONST 
    0x50d: REVERT v50a(0x0), v50a(0x0)

    Begin block 0x50e
    prev=[0x4f6], succ=[0x57b, 0x57f]
    =================================
    0x50f: v50f(0x1) = CONST 
    0x511: v511 = SLOAD v50f(0x1)
    0x512: v512(0x1) = CONST 
    0x514: v514(0xa0) = CONST 
    0x516: v516(0x2) = CONST 
    0x518: v518(0x10000000000000000000000000000000000000000) = EXP v516(0x2), v514(0xa0)
    0x519: v519(0xffffffffffffffffffffffffffffffffffffffff) = SUB v518(0x10000000000000000000000000000000000000000), v512(0x1)
    0x51c: v51c = AND v481(0x81be91c7e74ad0957b4156f782263e7b0b88cf7b), v519(0xffffffffffffffffffffffffffffffffffffffff)
    0x51e: v51e(0x23b872dd) = CONST 
    0x524: v524 = CALLER 
    0x526: v526 = AND v511, v519(0xffffffffffffffffffffffffffffffffffffffff)
    0x528: v528(0x0) = CONST 
    0x52a: v52a(0x40) = CONST 
    0x52c: v52c = MLOAD v52a(0x40)
    0x52d: v52d(0x20) = CONST 
    0x52f: v52f = ADD v52d(0x20), v52c
    0x530: MSTORE v52f, v528(0x0)
    0x531: v531(0x40) = CONST 
    0x533: v533 = MLOAD v531(0x40)
    0x534: v534(0xe0) = CONST 
    0x536: v536(0x2) = CONST 
    0x538: v538(0x100000000000000000000000000000000000000000000000000000000) = EXP v536(0x2), v534(0xe0)
    0x539: v539(0xffffffff) = CONST 
    0x53f: v53f(0x23b872dd) = AND v51e(0x23b872dd), v539(0xffffffff)
    0x540: v540(0x23b872dd00000000000000000000000000000000000000000000000000000000) = MUL v53f(0x23b872dd), v538(0x100000000000000000000000000000000000000000000000000000000)
    0x542: MSTORE v533, v540(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x543: v543(0x1) = CONST 
    0x545: v545(0xa0) = CONST 
    0x547: v547(0x2) = CONST 
    0x549: v549(0x10000000000000000000000000000000000000000) = EXP v547(0x2), v545(0xa0)
    0x54a: v54a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v549(0x10000000000000000000000000000000000000000), v543(0x1)
    0x54d: v54d = AND v54a(0xffffffffffffffffffffffffffffffffffffffff), v524
    0x54e: v54e(0x4) = CONST 
    0x551: v551 = ADD v533, v54e(0x4)
    0x552: MSTORE v551, v54d
    0x556: v556 = AND v54a(0xffffffffffffffffffffffffffffffffffffffff), v526
    0x557: v557(0x24) = CONST 
    0x55a: v55a = ADD v533, v557(0x24)
    0x55b: MSTORE v55a, v556
    0x55c: v55c(0x44) = CONST 
    0x55f: v55f = ADD v533, v55c(0x44)
    0x563: MSTORE v55f, v4fe
    0x564: v564(0x64) = CONST 
    0x566: v566 = ADD v564(0x64), v533
    0x567: v567(0x20) = CONST 
    0x569: v569(0x40) = CONST 
    0x56b: v56b = MLOAD v569(0x40)
    0x56e: v56e = SUB v566, v56b
    0x570: v570(0x0) = CONST 
    0x574: v574 = EXTCODESIZE v51c
    0x575: v575 = ISZERO v574
    0x576: v576 = ISZERO v575
    0x577: v577(0x57f) = CONST 
    0x57a: JUMPI v577(0x57f), v576

    Begin block 0x57b
    prev=[0x50e], succ=[]
    =================================
    0x57b: v57b(0x0) = CONST 
    0x57e: REVERT v57b(0x0), v57b(0x0)

    Begin block 0x57f
    prev=[0x50e], succ=[0x58c, 0x590]
    =================================
    0x580: v580(0x2c6) = CONST 
    0x583: v583 = GAS 
    0x584: v584 = SUB v583, v580(0x2c6)
    0x585: v585 = CALL v584, v51c, v570(0x0), v56b, v56e, v56b, v567(0x20)
    0x586: v586 = ISZERO v585
    0x587: v587 = ISZERO v586
    0x588: v588(0x590) = CONST 
    0x58b: JUMPI v588(0x590), v587

    Begin block 0x58c
    prev=[0x57f], succ=[]
    =================================
    0x58c: v58c(0x0) = CONST 
    0x58f: REVERT v58c(0x0), v58c(0x0)

    Begin block 0x590
    prev=[0x57f], succ=[0x5a0, 0xea14]
    =================================
    0x594: v594(0x40) = CONST 
    0x596: v596 = MLOAD v594(0x40)
    0x598: v598 = MLOAD v596
    0x59b: v59b = ISZERO v598
    0x59c: v59c(0xea14) = CONST 
    0x59f: JUMPI v59c(0xea14), v59b

    Begin block 0x5a0
    prev=[0x590], succ=[0x5f2, 0x5f6]
    =================================
    0x5a1: v5a1(0x1) = CONST 
    0x5a3: v5a3(0xa0) = CONST 
    0x5a5: v5a5(0x2) = CONST 
    0x5a7: v5a7(0x10000000000000000000000000000000000000000) = EXP v5a5(0x2), v5a3(0xa0)
    0x5a8: v5a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5a7(0x10000000000000000000000000000000000000000), v5a1(0x1)
    0x5a9: v5a9 = AND v5a8(0xffffffffffffffffffffffffffffffffffffffff), v481(0x81be91c7e74ad0957b4156f782263e7b0b88cf7b)
    0x5aa: v5aa(0x70a08231) = CONST 
    0x5af: v5af = CALLER 
    0x5b0: v5b0(0x0) = CONST 
    0x5b2: v5b2(0x40) = CONST 
    0x5b4: v5b4 = MLOAD v5b2(0x40)
    0x5b5: v5b5(0x20) = CONST 
    0x5b7: v5b7 = ADD v5b5(0x20), v5b4
    0x5b8: MSTORE v5b7, v5b0(0x0)
    0x5b9: v5b9(0x40) = CONST 
    0x5bb: v5bb = MLOAD v5b9(0x40)
    0x5bc: v5bc(0xe0) = CONST 
    0x5be: v5be(0x2) = CONST 
    0x5c0: v5c0(0x100000000000000000000000000000000000000000000000000000000) = EXP v5be(0x2), v5bc(0xe0)
    0x5c1: v5c1(0xffffffff) = CONST 
    0x5c7: v5c7(0x70a08231) = AND v5aa(0x70a08231), v5c1(0xffffffff)
    0x5c8: v5c8(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v5c7(0x70a08231), v5c0(0x100000000000000000000000000000000000000000000000000000000)
    0x5ca: MSTORE v5bb, v5c8(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x5cb: v5cb(0x1) = CONST 
    0x5cd: v5cd(0xa0) = CONST 
    0x5cf: v5cf(0x2) = CONST 
    0x5d1: v5d1(0x10000000000000000000000000000000000000000) = EXP v5cf(0x2), v5cd(0xa0)
    0x5d2: v5d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d1(0x10000000000000000000000000000000000000000), v5cb(0x1)
    0x5d5: v5d5 = AND v5af, v5d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d6: v5d6(0x4) = CONST 
    0x5d9: v5d9 = ADD v5bb, v5d6(0x4)
    0x5da: MSTORE v5d9, v5d5
    0x5db: v5db(0x24) = CONST 
    0x5dd: v5dd = ADD v5db(0x24), v5bb
    0x5de: v5de(0x20) = CONST 
    0x5e0: v5e0(0x40) = CONST 
    0x5e2: v5e2 = MLOAD v5e0(0x40)
    0x5e5: v5e5 = SUB v5dd, v5e2
    0x5e7: v5e7(0x0) = CONST 
    0x5eb: v5eb = EXTCODESIZE v5a9
    0x5ec: v5ec = ISZERO v5eb
    0x5ed: v5ed = ISZERO v5ec
    0x5ee: v5ee(0x5f6) = CONST 
    0x5f1: JUMPI v5ee(0x5f6), v5ed

    Begin block 0x5f2
    prev=[0x5a0], succ=[]
    =================================
    0x5f2: v5f2(0x0) = CONST 
    0x5f5: REVERT v5f2(0x0), v5f2(0x0)

    Begin block 0x5f6
    prev=[0x5a0], succ=[0x603, 0x607]
    =================================
    0x5f7: v5f7(0x2c6) = CONST 
    0x5fa: v5fa = GAS 
    0x5fb: v5fb = SUB v5fa, v5f7(0x2c6)
    0x5fc: v5fc = CALL v5fb, v5a9, v5e7(0x0), v5e2, v5e5, v5e2, v5de(0x20)
    0x5fd: v5fd = ISZERO v5fc
    0x5fe: v5fe = ISZERO v5fd
    0x5ff: v5ff(0x607) = CONST 
    0x602: JUMPI v5ff(0x607), v5fe

    Begin block 0x603
    prev=[0x5f6], succ=[]
    =================================
    0x603: v603(0x0) = CONST 
    0x606: REVERT v603(0x0), v603(0x0)

    Begin block 0x607
    prev=[0x5f6], succ=[0x617, 0x61b]
    =================================
    0x60b: v60b(0x40) = CONST 
    0x60d: v60d = MLOAD v60b(0x40)
    0x60f: v60f = MLOAD v60d
    0x610: v610 = ISZERO v60f
    0x613: v613(0x61b) = CONST 
    0x616: JUMPI v613(0x61b), v610

    Begin block 0x617
    prev=[0x607], succ=[]
    =================================
    0x617: v617(0x0) = CONST 
    0x61a: REVERT v617(0x0), v617(0x0)

    Begin block 0x61b
    prev=[0x607], succ=[0x638]
    =================================
    0x61d: v61d(0x1) = CONST 
    0x61f: v61f = SLOAD v61d(0x1)
    0x620: v620(0xc8) = CONST 
    0x623: v623 = MUL v4fe, v620(0xc8)
    0x625: v625(0x638) = CONST 
    0x629: v629(0x1) = CONST 
    0x62b: v62b(0xa0) = CONST 
    0x62d: v62d(0x2) = CONST 
    0x62f: v62f(0x10000000000000000000000000000000000000000) = EXP v62d(0x2), v62b(0xa0)
    0x630: v630(0xffffffffffffffffffffffffffffffffffffffff) = SUB v62f(0x10000000000000000000000000000000000000000), v629(0x1)
    0x631: v631 = AND v630(0xffffffffffffffffffffffffffffffffffffffff), v61f
    0x632: v632 = CALLER 
    0x634: v634(0xa3b) = CONST 
    0x637: v637_0 = CALLPRIVATE v634(0xa3b), v623, v632, v631, v625(0x638)

    Begin block 0x638
    prev=[0x61b], succ=[0xeaf2]
    =================================
    0x63a: v63a = CALLER 
    0x63b: v63b(0x1) = CONST 
    0x63d: v63d(0xa0) = CONST 
    0x63f: v63f(0x2) = CONST 
    0x641: v641(0x10000000000000000000000000000000000000000) = EXP v63f(0x2), v63d(0xa0)
    0x642: v642(0xffffffffffffffffffffffffffffffffffffffff) = SUB v641(0x10000000000000000000000000000000000000000), v63b(0x1)
    0x643: v643 = AND v642(0xffffffffffffffffffffffffffffffffffffffff), v63a
    0x644: v644(0x616b829dfc1235ec41250d76ecd790bef347a77a56d1ada63f6c8a4d7d381c7a) = CONST 
    0x667: v667(0x40) = CONST 
    0x669: v669 = MLOAD v667(0x40)
    0x66c: MSTORE v669, v4fe
    0x66d: v66d(0x20) = CONST 
    0x670: v670 = ADD v669, v66d(0x20)
    0x671: MSTORE v670, v623
    0x672: v672(0x40) = CONST 
    0x676: v676 = ADD v672(0x40), v669
    0x678: v678 = MLOAD v672(0x40)
    0x67b: v67b = SUB v676, v678
    0x67d: LOG2 v678, v67b, v644(0x616b829dfc1235ec41250d76ecd790bef347a77a56d1ada63f6c8a4d7d381c7a), v643
    0x3f22: v3f22(0xeaf2) = CONST 
    0x3f42: JUMP v3f22(0xeaf2)

    Begin block 0xeaf2
    prev=[0x638], succ=[]
    =================================
    0xeaf6: RETURNPRIVATE v480arg0

    Begin block 0xea14
    prev=[0x590], succ=[]
    =================================
    0xea18: RETURNPRIVATE v480arg0

}

function 0x683(v683arg0, v683arg1, v683arg2, v683arg3) private {
    Begin block 0x683
    prev=[], succ=[0x69b, 0x70a]
    =================================
    0x684: v684(0x0) = CONST 
    0x687: v687 = SLOAD v684(0x0)
    0x688: v688 = CALLER 
    0x689: v689(0x1) = CONST 
    0x68b: v68b(0xa0) = CONST 
    0x68d: v68d(0x2) = CONST 
    0x68f: v68f(0x10000000000000000000000000000000000000000) = EXP v68d(0x2), v68b(0xa0)
    0x690: v690(0xffffffffffffffffffffffffffffffffffffffff) = SUB v68f(0x10000000000000000000000000000000000000000), v689(0x1)
    0x693: v693 = AND v690(0xffffffffffffffffffffffffffffffffffffffff), v688
    0x695: v695 = AND v687, v690(0xffffffffffffffffffffffffffffffffffffffff)
    0x696: v696 = EQ v695, v693
    0x697: v697(0x70a) = CONST 
    0x69a: JUMPI v697(0x70a), v696

    Begin block 0x69b
    prev=[0x683], succ=[0x6a7, 0x6ab]
    =================================
    0x69b: v69b(0x4) = CONST 
    0x69d: v69d = SLOAD v69b(0x4)
    0x69e: v69e(0xff) = CONST 
    0x6a0: v6a0 = AND v69e(0xff), v69d
    0x6a1: v6a1 = ISZERO v6a0
    0x6a2: v6a2 = ISZERO v6a1
    0x6a3: v6a3(0x6ab) = CONST 
    0x6a6: JUMPI v6a3(0x6ab), v6a2

    Begin block 0x6a7
    prev=[0x69b], succ=[]
    =================================
    0x6a7: v6a7(0x0) = CONST 
    0x6aa: REVERT v6a7(0x0), v6a7(0x0)

    Begin block 0x6ab
    prev=[0x69b], succ=[0x6e2]
    =================================
    0x6ac: v6ac(0x1) = CONST 
    0x6ae: v6ae(0xa0) = CONST 
    0x6b0: v6b0(0x2) = CONST 
    0x6b2: v6b2(0x10000000000000000000000000000000000000000) = EXP v6b0(0x2), v6ae(0xa0)
    0x6b3: v6b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b2(0x10000000000000000000000000000000000000000), v6ac(0x1)
    0x6b6: v6b6 = AND v683arg2, v6b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x6b7: v6b7(0x0) = CONST 
    0x6bb: MSTORE v6b7(0x0), v6b6
    0x6bc: v6bc(0x3) = CONST 
    0x6be: v6be(0x20) = CONST 
    0x6c2: MSTORE v6be(0x20), v6bc(0x3)
    0x6c3: v6c3(0x40) = CONST 
    0x6c7: v6c7 = SHA3 v6b7(0x0), v6c3(0x40)
    0x6c8: v6c8 = CALLER 
    0x6cb: v6cb = AND v6b3(0xffffffffffffffffffffffffffffffffffffffff), v6c8
    0x6cd: MSTORE v6b7(0x0), v6cb
    0x6d0: MSTORE v6be(0x20), v6c7
    0x6d1: v6d1 = SHA3 v6b7(0x0), v6c3(0x40)
    0x6d2: v6d2 = SLOAD v6d1
    0x6d3: v6d3(0x6e2) = CONST 
    0x6d8: v6d8(0xffffffff) = CONST 
    0x6dd: v6dd(0xb40) = CONST 
    0x6e0: v6e0(0xb40) = AND v6dd(0xb40), v6d8(0xffffffff)
    0x6e1: v6e1_0 = CALLPRIVATE v6e0(0xb40), v683arg0, v6d2, v6d3(0x6e2)

    Begin block 0x6e2
    prev=[0x6ab], succ=[0x70a]
    =================================
    0x6e3: v6e3(0x1) = CONST 
    0x6e5: v6e5(0xa0) = CONST 
    0x6e7: v6e7(0x2) = CONST 
    0x6e9: v6e9(0x10000000000000000000000000000000000000000) = EXP v6e7(0x2), v6e5(0xa0)
    0x6ea: v6ea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6e9(0x10000000000000000000000000000000000000000), v6e3(0x1)
    0x6ed: v6ed = AND v683arg2, v6ea(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ee: v6ee(0x0) = CONST 
    0x6f2: MSTORE v6ee(0x0), v6ed
    0x6f3: v6f3(0x3) = CONST 
    0x6f5: v6f5(0x20) = CONST 
    0x6f9: MSTORE v6f5(0x20), v6f3(0x3)
    0x6fa: v6fa(0x40) = CONST 
    0x6fe: v6fe = SHA3 v6ee(0x0), v6fa(0x40)
    0x6ff: v6ff = CALLER 
    0x702: v702 = AND v6ea(0xffffffffffffffffffffffffffffffffffffffff), v6ff
    0x704: MSTORE v6ee(0x0), v702
    0x707: MSTORE v6f5(0x20), v6fe
    0x708: v708 = SHA3 v6ee(0x0), v6fa(0x40)
    0x709: SSTORE v708, v6e1_0
    0x4922: v4922(0x70a) = CONST 
    0x4942: JUMP v4922(0x70a)

    Begin block 0x70a
    prev=[0x683, 0x6e2], succ=[0x715]
    =================================
    0x70b: v70b(0x715) = CONST 
    0x711: v711(0xa3b) = CONST 
    0x714: v714_0 = CALLPRIVATE v711(0xa3b), v683arg0, v683arg1, v683arg2, v70b(0x715)

    Begin block 0x715
    prev=[0x70a], succ=[0xeb16]
    =================================
    0x5322: v5322(0xeb16) = CONST 
    0x5342: JUMP v5322(0xeb16)

    Begin block 0xeb16
    prev=[0x715], succ=[]
    =================================
    0xeb1c: RETURNPRIVATE v683arg3, v714_0

}

function 0x7ec(v7ecarg0, v7ecarg1, v7ecarg2) private {
    Begin block 0x7ec
    prev=[], succ=[0x804, 0x814]
    =================================
    0x7ed: v7ed(0x0) = CONST 
    0x7f0: v7f0 = SLOAD v7ed(0x0)
    0x7f1: v7f1 = CALLER 
    0x7f2: v7f2(0x1) = CONST 
    0x7f4: v7f4(0xa0) = CONST 
    0x7f6: v7f6(0x2) = CONST 
    0x7f8: v7f8(0x10000000000000000000000000000000000000000) = EXP v7f6(0x2), v7f4(0xa0)
    0x7f9: v7f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7f8(0x10000000000000000000000000000000000000000), v7f2(0x1)
    0x7fc: v7fc = AND v7f9(0xffffffffffffffffffffffffffffffffffffffff), v7f1
    0x7fe: v7fe = AND v7f0, v7f9(0xffffffffffffffffffffffffffffffffffffffff)
    0x7ff: v7ff = EQ v7fe, v7fc
    0x800: v800(0x814) = CONST 
    0x803: JUMPI v800(0x814), v7ff

    Begin block 0x804
    prev=[0x7ec], succ=[0x810, 0x814]
    =================================
    0x804: v804(0x4) = CONST 
    0x806: v806 = SLOAD v804(0x4)
    0x807: v807(0xff) = CONST 
    0x809: v809 = AND v807(0xff), v806
    0x80a: v80a = ISZERO v809
    0x80b: v80b = ISZERO v80a
    0x80c: v80c(0x814) = CONST 
    0x80f: JUMPI v80c(0x814), v80b

    Begin block 0x810
    prev=[0x804], succ=[]
    =================================
    0x810: v810(0x0) = CONST 
    0x813: REVERT v810(0x0), v810(0x0)

    Begin block 0x814
    prev=[0x7ec, 0x804], succ=[0xea38]
    =================================
    0x815: v815(0xea38) = CONST 
    0x818: v818 = CALLER 
    0x81b: v81b(0xa3b) = CONST 
    0x81e: v81e_0 = CALLPRIVATE v81b(0xa3b), v7ecarg0, v7ecarg1, v818, v815(0xea38)

    Begin block 0xea38
    prev=[0x814], succ=[]
    =================================
    0xea3e: RETURNPRIVATE v7ecarg2, v81e_0

}

function 0x862(v862arg0, v862arg1) private {
    Begin block 0x862
    prev=[], succ=[0x87c, 0x880]
    =================================
    0x863: v863(0x0) = CONST 
    0x866: v866 = SLOAD v863(0x0)
    0x869: v869 = CALLER 
    0x86a: v86a(0x1) = CONST 
    0x86c: v86c(0xa0) = CONST 
    0x86e: v86e(0x2) = CONST 
    0x870: v870(0x10000000000000000000000000000000000000000) = EXP v86e(0x2), v86c(0xa0)
    0x871: v871(0xffffffffffffffffffffffffffffffffffffffff) = SUB v870(0x10000000000000000000000000000000000000000), v86a(0x1)
    0x874: v874 = AND v871(0xffffffffffffffffffffffffffffffffffffffff), v869
    0x876: v876 = AND v866, v871(0xffffffffffffffffffffffffffffffffffffffff)
    0x877: v877 = EQ v876, v874
    0x878: v878(0x880) = CONST 
    0x87b: JUMPI v878(0x880), v877

    Begin block 0x87c
    prev=[0x862], succ=[]
    =================================
    0x87c: v87c(0x0) = CONST 
    0x87f: REVERT v87c(0x0), v87c(0x0)

    Begin block 0x880
    prev=[0x862], succ=[0x891, 0x8ce]
    =================================
    0x881: v881(0x1) = CONST 
    0x883: v883(0xa0) = CONST 
    0x885: v885(0x2) = CONST 
    0x887: v887(0x10000000000000000000000000000000000000000) = EXP v885(0x2), v883(0xa0)
    0x888: v888(0xffffffffffffffffffffffffffffffffffffffff) = SUB v887(0x10000000000000000000000000000000000000000), v881(0x1)
    0x88a: v88a = AND v862arg0, v888(0xffffffffffffffffffffffffffffffffffffffff)
    0x88b: v88b = ISZERO v88a
    0x88c: v88c = ISZERO v88b
    0x88d: v88d(0x8ce) = CONST 
    0x890: JUMPI v88d(0x8ce), v88c

    Begin block 0x891
    prev=[0x880], succ=[0x8c5, 0x8c9]
    =================================
    0x891: v891(0x0) = CONST 
    0x893: v893 = SLOAD v891(0x0)
    0x894: v894(0x1) = CONST 
    0x896: v896(0xa0) = CONST 
    0x898: v898(0x2) = CONST 
    0x89a: v89a(0x10000000000000000000000000000000000000000) = EXP v898(0x2), v896(0xa0)
    0x89b: v89b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v89a(0x10000000000000000000000000000000000000000), v894(0x1)
    0x89e: v89e = AND v89b(0xffffffffffffffffffffffffffffffffffffffff), v893
    0x8a0: v8a0 = ADDRESS 
    0x8a1: v8a1 = AND v8a0, v89b(0xffffffffffffffffffffffffffffffffffffffff)
    0x8a2: v8a2 = BALANCE v8a1
    0x8a4: v8a4 = ISZERO v8a2
    0x8a5: v8a5(0x8fc) = CONST 
    0x8a8: v8a8 = MUL v8a5(0x8fc), v8a4
    0x8aa: v8aa(0x40) = CONST 
    0x8ac: v8ac = MLOAD v8aa(0x40)
    0x8ad: v8ad(0x0) = CONST 
    0x8af: v8af(0x40) = CONST 
    0x8b1: v8b1 = MLOAD v8af(0x40)
    0x8b4: v8b4 = SUB v8ac, v8b1
    0x8b9: v8b9 = CALL v8a8, v89e, v8a2, v8b1, v8b4, v8b1, v8ad(0x0)
    0x8bf: v8bf = ISZERO v8b9
    0x8c0: v8c0 = ISZERO v8bf
    0x8c1: v8c1(0x8c9) = CONST 
    0x8c4: JUMPI v8c1(0x8c9), v8c0

    Begin block 0x8c5
    prev=[0x891], succ=[]
    =================================
    0x8c5: v8c5(0x0) = CONST 
    0x8c8: REVERT v8c5(0x0), v8c5(0x0)

    Begin block 0x8c9
    prev=[0x891], succ=[0xea5e]
    =================================
    0x8ca: v8ca(0xea5e) = CONST 
    0x8cd: JUMP v8ca(0xea5e)

    Begin block 0xea5e
    prev=[0x8c9], succ=[]
    =================================
    0xea62: RETURNPRIVATE v862arg1

    Begin block 0x8ce
    prev=[0x880], succ=[0x924, 0x928]
    =================================
    0x8d3: v8d3(0x1) = CONST 
    0x8d5: v8d5(0xa0) = CONST 
    0x8d7: v8d7(0x2) = CONST 
    0x8d9: v8d9(0x10000000000000000000000000000000000000000) = EXP v8d7(0x2), v8d5(0xa0)
    0x8da: v8da(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8d9(0x10000000000000000000000000000000000000000), v8d3(0x1)
    0x8db: v8db = AND v8da(0xffffffffffffffffffffffffffffffffffffffff), v862arg0
    0x8dc: v8dc(0x70a08231) = CONST 
    0x8e1: v8e1 = ADDRESS 
    0x8e2: v8e2(0x0) = CONST 
    0x8e4: v8e4(0x40) = CONST 
    0x8e6: v8e6 = MLOAD v8e4(0x40)
    0x8e7: v8e7(0x20) = CONST 
    0x8e9: v8e9 = ADD v8e7(0x20), v8e6
    0x8ea: MSTORE v8e9, v8e2(0x0)
    0x8eb: v8eb(0x40) = CONST 
    0x8ed: v8ed = MLOAD v8eb(0x40)
    0x8ee: v8ee(0xe0) = CONST 
    0x8f0: v8f0(0x2) = CONST 
    0x8f2: v8f2(0x100000000000000000000000000000000000000000000000000000000) = EXP v8f0(0x2), v8ee(0xe0)
    0x8f3: v8f3(0xffffffff) = CONST 
    0x8f9: v8f9(0x70a08231) = AND v8dc(0x70a08231), v8f3(0xffffffff)
    0x8fa: v8fa(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v8f9(0x70a08231), v8f2(0x100000000000000000000000000000000000000000000000000000000)
    0x8fc: MSTORE v8ed, v8fa(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x8fd: v8fd(0x1) = CONST 
    0x8ff: v8ff(0xa0) = CONST 
    0x901: v901(0x2) = CONST 
    0x903: v903(0x10000000000000000000000000000000000000000) = EXP v901(0x2), v8ff(0xa0)
    0x904: v904(0xffffffffffffffffffffffffffffffffffffffff) = SUB v903(0x10000000000000000000000000000000000000000), v8fd(0x1)
    0x907: v907 = AND v8e1, v904(0xffffffffffffffffffffffffffffffffffffffff)
    0x908: v908(0x4) = CONST 
    0x90b: v90b = ADD v8ed, v908(0x4)
    0x90c: MSTORE v90b, v907
    0x90d: v90d(0x24) = CONST 
    0x90f: v90f = ADD v90d(0x24), v8ed
    0x910: v910(0x20) = CONST 
    0x912: v912(0x40) = CONST 
    0x914: v914 = MLOAD v912(0x40)
    0x917: v917 = SUB v90f, v914
    0x919: v919(0x0) = CONST 
    0x91d: v91d = EXTCODESIZE v8db
    0x91e: v91e = ISZERO v91d
    0x91f: v91f = ISZERO v91e
    0x920: v920(0x928) = CONST 
    0x923: JUMPI v920(0x928), v91f

    Begin block 0x924
    prev=[0x8ce], succ=[]
    =================================
    0x924: v924(0x0) = CONST 
    0x927: REVERT v924(0x0), v924(0x0)

    Begin block 0x928
    prev=[0x8ce], succ=[0x935, 0x939]
    =================================
    0x929: v929(0x2c6) = CONST 
    0x92c: v92c = GAS 
    0x92d: v92d = SUB v92c, v929(0x2c6)
    0x92e: v92e = CALL v92d, v8db, v919(0x0), v914, v917, v914, v910(0x20)
    0x92f: v92f = ISZERO v92e
    0x930: v930 = ISZERO v92f
    0x931: v931(0x939) = CONST 
    0x934: JUMPI v931(0x939), v930

    Begin block 0x935
    prev=[0x928], succ=[]
    =================================
    0x935: v935(0x0) = CONST 
    0x938: REVERT v935(0x0), v935(0x0)

    Begin block 0x939
    prev=[0x928], succ=[0x9a5, 0x9a9]
    =================================
    0x93d: v93d(0x40) = CONST 
    0x93f: v93f = MLOAD v93d(0x40)
    0x941: v941 = MLOAD v93f
    0x942: v942(0x0) = CONST 
    0x945: v945 = SLOAD v942(0x0)
    0x949: v949(0x1) = CONST 
    0x94b: v94b(0xa0) = CONST 
    0x94d: v94d(0x2) = CONST 
    0x94f: v94f(0x10000000000000000000000000000000000000000) = EXP v94d(0x2), v94b(0xa0)
    0x950: v950(0xffffffffffffffffffffffffffffffffffffffff) = SUB v94f(0x10000000000000000000000000000000000000000), v949(0x1)
    0x953: v953 = AND v862arg0, v950(0xffffffffffffffffffffffffffffffffffffffff)
    0x956: v956(0xa9059cbb) = CONST 
    0x95c: v95c = AND v945, v950(0xffffffffffffffffffffffffffffffffffffffff)
    0x960: v960(0x40) = CONST 
    0x962: v962 = MLOAD v960(0x40)
    0x963: v963(0x20) = CONST 
    0x965: v965 = ADD v963(0x20), v962
    0x966: MSTORE v965, v942(0x0)
    0x967: v967(0x40) = CONST 
    0x969: v969 = MLOAD v967(0x40)
    0x96a: v96a(0xe0) = CONST 
    0x96c: v96c(0x2) = CONST 
    0x96e: v96e(0x100000000000000000000000000000000000000000000000000000000) = EXP v96c(0x2), v96a(0xe0)
    0x96f: v96f(0xffffffff) = CONST 
    0x975: v975(0xa9059cbb) = AND v956(0xa9059cbb), v96f(0xffffffff)
    0x976: v976(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v975(0xa9059cbb), v96e(0x100000000000000000000000000000000000000000000000000000000)
    0x978: MSTORE v969, v976(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x979: v979(0x1) = CONST 
    0x97b: v97b(0xa0) = CONST 
    0x97d: v97d(0x2) = CONST 
    0x97f: v97f(0x10000000000000000000000000000000000000000) = EXP v97d(0x2), v97b(0xa0)
    0x980: v980(0xffffffffffffffffffffffffffffffffffffffff) = SUB v97f(0x10000000000000000000000000000000000000000), v979(0x1)
    0x983: v983 = AND v95c, v980(0xffffffffffffffffffffffffffffffffffffffff)
    0x984: v984(0x4) = CONST 
    0x987: v987 = ADD v969, v984(0x4)
    0x988: MSTORE v987, v983
    0x989: v989(0x24) = CONST 
    0x98c: v98c = ADD v969, v989(0x24)
    0x98d: MSTORE v98c, v941
    0x98e: v98e(0x44) = CONST 
    0x990: v990 = ADD v98e(0x44), v969
    0x991: v991(0x20) = CONST 
    0x993: v993(0x40) = CONST 
    0x995: v995 = MLOAD v993(0x40)
    0x998: v998 = SUB v990, v995
    0x99a: v99a(0x0) = CONST 
    0x99e: v99e = EXTCODESIZE v953
    0x99f: v99f = ISZERO v99e
    0x9a0: v9a0 = ISZERO v99f
    0x9a1: v9a1(0x9a9) = CONST 
    0x9a4: JUMPI v9a1(0x9a9), v9a0

    Begin block 0x9a5
    prev=[0x939], succ=[]
    =================================
    0x9a5: v9a5(0x0) = CONST 
    0x9a8: REVERT v9a5(0x0), v9a5(0x0)

    Begin block 0x9a9
    prev=[0x939], succ=[0x9b6, 0x9ba]
    =================================
    0x9aa: v9aa(0x2c6) = CONST 
    0x9ad: v9ad = GAS 
    0x9ae: v9ae = SUB v9ad, v9aa(0x2c6)
    0x9af: v9af = CALL v9ae, v953, v99a(0x0), v995, v998, v995, v991(0x20)
    0x9b0: v9b0 = ISZERO v9af
    0x9b1: v9b1 = ISZERO v9b0
    0x9b2: v9b2(0x9ba) = CONST 
    0x9b5: JUMPI v9b2(0x9ba), v9b1

    Begin block 0x9b6
    prev=[0x9a9], succ=[]
    =================================
    0x9b6: v9b6(0x0) = CONST 
    0x9b9: REVERT v9b6(0x0), v9b6(0x0)

    Begin block 0x9ba
    prev=[0x9a9], succ=[]
    =================================
    0x9be: v9be(0x40) = CONST 
    0x9c0: v9c0 = MLOAD v9be(0x40)
    0x9c2: v9c2 = MLOAD v9c0
    0x9c5: v9c5(0x0) = CONST 
    0x9c7: v9c7 = SLOAD v9c5(0x0)
    0x9c8: v9c8(0x1) = CONST 
    0x9ca: v9ca(0xa0) = CONST 
    0x9cc: v9cc(0x2) = CONST 
    0x9ce: v9ce(0x10000000000000000000000000000000000000000) = EXP v9cc(0x2), v9ca(0xa0)
    0x9cf: v9cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9ce(0x10000000000000000000000000000000000000000), v9c8(0x1)
    0x9d2: v9d2 = AND v9cf(0xffffffffffffffffffffffffffffffffffffffff), v9c7
    0x9d5: v9d5 = AND v862arg0, v9cf(0xffffffffffffffffffffffffffffffffffffffff)
    0x9d6: v9d6(0xf931edb47c50b4b4104c187b5814a9aef5f709e17e2ecf9617e860cacade929c) = CONST 
    0x9f8: v9f8(0x40) = CONST 
    0x9fa: v9fa = MLOAD v9f8(0x40)
    0x9fd: MSTORE v9fa, v941
    0x9fe: v9fe(0x20) = CONST 
    0xa00: va00 = ADD v9fe(0x20), v9fa
    0xa01: va01(0x40) = CONST 
    0xa03: va03 = MLOAD va01(0x40)
    0xa06: va06 = SUB va00, va03
    0xa08: LOG3 va03, va06, v9d6(0xf931edb47c50b4b4104c187b5814a9aef5f709e17e2ecf9617e860cacade929c), v9d5, v9d2
    0xa0c: RETURNPRIVATE v862arg1

}

function 0xa3b(va3barg0, va3barg1, va3barg2, va3barg3) private {
    Begin block 0xa3b
    prev=[], succ=[0xa45, 0xa4c]
    =================================
    0xa3c: va3c(0x0) = CONST 
    0xa3f: va3f = ISZERO va3barg0
    0xa40: va40 = ISZERO va3f
    0xa41: va41(0xa4c) = CONST 
    0xa44: JUMPI va41(0xa4c), va40

    Begin block 0xa45
    prev=[0xa3b], succ=[0xea82]
    =================================
    0xa46: va46(0x1) = CONST 
    0xa48: va48(0xea82) = CONST 
    0xa4b: JUMP va48(0xea82)

    Begin block 0xea82
    prev=[0xa45], succ=[]
    =================================
    0xea88: RETURNPRIVATE va3barg3, va46(0x1)

    Begin block 0xa4c
    prev=[0xa3b], succ=[0xa5f, 0xa76]
    =================================
    0xa4d: va4d(0x1) = CONST 
    0xa4f: va4f(0xa0) = CONST 
    0xa51: va51(0x2) = CONST 
    0xa53: va53(0x10000000000000000000000000000000000000000) = EXP va51(0x2), va4f(0xa0)
    0xa54: va54(0xffffffffffffffffffffffffffffffffffffffff) = SUB va53(0x10000000000000000000000000000000000000000), va4d(0x1)
    0xa56: va56 = AND va3barg1, va54(0xffffffffffffffffffffffffffffffffffffffff)
    0xa57: va57 = ISZERO va56
    0xa59: va59 = ISZERO va57
    0xa5b: va5b(0xa76) = CONST 
    0xa5e: JUMPI va5b(0xa76), va57

    Begin block 0xa5f
    prev=[0xa4c], succ=[0xa76]
    =================================
    0xa60: va60 = ADDRESS 
    0xa61: va61(0x1) = CONST 
    0xa63: va63(0xa0) = CONST 
    0xa65: va65(0x2) = CONST 
    0xa67: va67(0x10000000000000000000000000000000000000000) = EXP va65(0x2), va63(0xa0)
    0xa68: va68(0xffffffffffffffffffffffffffffffffffffffff) = SUB va67(0x10000000000000000000000000000000000000000), va61(0x1)
    0xa69: va69 = AND va68(0xffffffffffffffffffffffffffffffffffffffff), va60
    0xa6b: va6b(0x1) = CONST 
    0xa6d: va6d(0xa0) = CONST 
    0xa6f: va6f(0x2) = CONST 
    0xa71: va71(0x10000000000000000000000000000000000000000) = EXP va6f(0x2), va6d(0xa0)
    0xa72: va72(0xffffffffffffffffffffffffffffffffffffffff) = SUB va71(0x10000000000000000000000000000000000000000), va6b(0x1)
    0xa73: va73 = AND va72(0xffffffffffffffffffffffffffffffffffffffff), va3barg1
    0xa74: va74 = EQ va73, va69
    0xa75: va75 = ISZERO va74
    0x5d22: v5d22(0xa76) = CONST 
    0x5d42: JUMP v5d22(0xa76)

    Begin block 0xa76
    prev=[0xa4c, 0xa5f], succ=[0xa7d, 0xa81]
    =================================
    0xa76_0x0: va76_0 = PHI va59, va75
    0xa77: va77 = ISZERO va76_0
    0xa78: va78 = ISZERO va77
    0xa79: va79(0xa81) = CONST 
    0xa7c: JUMPI va79(0xa81), va78

    Begin block 0xa7d
    prev=[0xa76], succ=[]
    =================================
    0xa7d: va7d(0x0) = CONST 
    0xa80: REVERT va7d(0x0), va7d(0x0)

    Begin block 0xa81
    prev=[0xa76], succ=[0xaaa]
    =================================
    0xa82: va82(0x1) = CONST 
    0xa84: va84(0xa0) = CONST 
    0xa86: va86(0x2) = CONST 
    0xa88: va88(0x10000000000000000000000000000000000000000) = EXP va86(0x2), va84(0xa0)
    0xa89: va89(0xffffffffffffffffffffffffffffffffffffffff) = SUB va88(0x10000000000000000000000000000000000000000), va82(0x1)
    0xa8b: va8b = AND va3barg2, va89(0xffffffffffffffffffffffffffffffffffffffff)
    0xa8c: va8c(0x0) = CONST 
    0xa90: MSTORE va8c(0x0), va8b
    0xa91: va91(0x2) = CONST 
    0xa93: va93(0x20) = CONST 
    0xa95: MSTORE va93(0x20), va91(0x2)
    0xa96: va96(0x40) = CONST 
    0xa99: va99 = SHA3 va8c(0x0), va96(0x40)
    0xa9a: va9a = SLOAD va99
    0xa9b: va9b(0xaaa) = CONST 
    0xaa0: vaa0(0xffffffff) = CONST 
    0xaa5: vaa5(0xb40) = CONST 
    0xaa8: vaa8(0xb40) = AND vaa5(0xb40), vaa0(0xffffffff)
    0xaa9: vaa9_0 = CALLPRIVATE vaa8(0xb40), va3barg0, va9a, va9b(0xaaa)

    Begin block 0xaaa
    prev=[0xa81], succ=[0xadf]
    =================================
    0xaab: vaab(0x1) = CONST 
    0xaad: vaad(0xa0) = CONST 
    0xaaf: vaaf(0x2) = CONST 
    0xab1: vab1(0x10000000000000000000000000000000000000000) = EXP vaaf(0x2), vaad(0xa0)
    0xab2: vab2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vab1(0x10000000000000000000000000000000000000000), vaab(0x1)
    0xab5: vab5 = AND va3barg2, vab2(0xffffffffffffffffffffffffffffffffffffffff)
    0xab6: vab6(0x0) = CONST 
    0xaba: MSTORE vab6(0x0), vab5
    0xabb: vabb(0x2) = CONST 
    0xabd: vabd(0x20) = CONST 
    0xabf: MSTORE vabd(0x20), vabb(0x2)
    0xac0: vac0(0x40) = CONST 
    0xac4: vac4 = SHA3 vab6(0x0), vac0(0x40)
    0xac8: SSTORE vac4, vaa9_0
    0xacb: vacb = AND va3barg1, vab2(0xffffffffffffffffffffffffffffffffffffffff)
    0xacd: MSTORE vab6(0x0), vacb
    0xace: vace = SHA3 vab6(0x0), vac0(0x40)
    0xacf: vacf = SLOAD vace
    0xad0: vad0(0xadf) = CONST 
    0xad5: vad5(0xffffffff) = CONST 
    0xada: vada(0xb4f) = CONST 
    0xadd: vadd(0xb4f) = AND vada(0xb4f), vad5(0xffffffff)
    0xade: vade_0 = CALLPRIVATE vadd(0xb4f), va3barg0, vacf, vad0(0xadf)

    Begin block 0xadf
    prev=[0xaaa], succ=[]
    =================================
    0xae0: vae0(0x1) = CONST 
    0xae2: vae2(0xa0) = CONST 
    0xae4: vae4(0x2) = CONST 
    0xae6: vae6(0x10000000000000000000000000000000000000000) = EXP vae4(0x2), vae2(0xa0)
    0xae7: vae7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vae6(0x10000000000000000000000000000000000000000), vae0(0x1)
    0xaea: vaea = AND va3barg1, vae7(0xffffffffffffffffffffffffffffffffffffffff)
    0xaeb: vaeb(0x0) = CONST 
    0xaef: MSTORE vaeb(0x0), vaea
    0xaf0: vaf0(0x2) = CONST 
    0xaf2: vaf2(0x20) = CONST 
    0xaf4: MSTORE vaf2(0x20), vaf0(0x2)
    0xaf5: vaf5(0x40) = CONST 
    0xafa: vafa = SHA3 vaeb(0x0), vaf5(0x40)
    0xafe: SSTORE vafa, vade_0
    0xb02: vb02 = AND va3barg2, vae7(0xffffffffffffffffffffffffffffffffffffffff)
    0xb04: vb04(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xb28: vb28 = MLOAD vaf5(0x40)
    0xb2b: MSTORE vb28, va3barg0
    0xb2c: vb2c(0x20) = CONST 
    0xb2e: vb2e = ADD vb2c(0x20), vb28
    0xb2f: vb2f(0x40) = CONST 
    0xb31: vb31 = MLOAD vb2f(0x40)
    0xb34: vb34 = SUB vb2e, vb31
    0xb36: LOG3 vb31, vb34, vb04(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vb02, vaea
    0xb38: vb38(0x1) = CONST 
    0xb3f: RETURNPRIVATE va3barg3, vb38(0x1)

}

function 0xb40(vb40arg0, vb40arg1, vb40arg2) private {
    Begin block 0xb40
    prev=[], succ=[0xb4b, 0xeaa8]
    =================================
    0xb43: vb43 = SUB vb40arg1, vb40arg0
    0xb46: vb46 = LT vb43, vb40arg1
    0xb47: vb47(0xeaa8) = CONST 
    0xb4a: JUMPI vb47(0xeaa8), vb46

    Begin block 0xb4b
    prev=[0xb40], succ=[]
    =================================
    0xb4b: vb4b(0x0) = CONST 
    0xb4e: REVERT vb4b(0x0), vb4b(0x0)

    Begin block 0xeaa8
    prev=[0xb40], succ=[]
    =================================
    0xeaad: RETURNPRIVATE vb40arg2, vb43

}

function 0xb4f(vb4farg0, vb4farg1, vb4farg2) private {
    Begin block 0xb4f
    prev=[], succ=[0xb5a, 0xeacd]
    =================================
    0xb52: vb52 = ADD vb4farg1, vb4farg0
    0xb55: vb55 = GT vb52, vb4farg1
    0xb56: vb56(0xeacd) = CONST 
    0xb59: JUMPI vb56(0xeacd), vb55

    Begin block 0xb5a
    prev=[0xb4f], succ=[]
    =================================
    0xb5a: vb5a(0x0) = CONST 
    0xb5d: REVERT vb5a(0x0), vb5a(0x0)

    Begin block 0xeacd
    prev=[0xb4f], succ=[]
    =================================
    0xead2: RETURNPRIVATE vb4farg2, vb52

}

function fallback()() public {
    Begin block 0xd7
    prev=[], succ=[]
    =================================
    0xd8: vd8(0x0) = CONST 
    0xdb: REVERT vd8(0x0), vd8(0x0)

}

function name()() public {
    Begin block 0xdc
    prev=[], succ=[0xe3, 0xe7]
    =================================
    0xdd: vdd = CALLVALUE 
    0xde: vde = ISZERO vdd
    0xdf: vdf(0xe7) = CONST 
    0xe2: JUMPI vdf(0xe7), vde

    Begin block 0xe3
    prev=[0xdc], succ=[]
    =================================
    0xe3: ve3(0x0) = CONST 
    0xe6: REVERT ve3(0x0), ve3(0x0)

    Begin block 0xe7
    prev=[0xdc], succ=[0x370]
    =================================
    0xe8: ve8(0xbaa4) = CONST 
    0xeb: veb(0x370) = CONST 
    0xee: JUMP veb(0x370)

    Begin block 0x370
    prev=[0xe7], succ=[0xbaa4]
    =================================
    0x371: v371(0x40) = CONST 
    0x374: v374 = MLOAD v371(0x40)
    0x377: v377 = ADD v374, v371(0x40)
    0x378: v378(0x40) = CONST 
    0x37a: MSTORE v378(0x40), v377
    0x37b: v37b(0x6) = CONST 
    0x37e: MSTORE v374, v37b(0x6)
    0x37f: v37f(0x6550726f78790000000000000000000000000000000000000000000000000000) = CONST 
    0x3a0: v3a0(0x20) = CONST 
    0x3a3: v3a3 = ADD v374, v3a0(0x20)
    0x3a4: MSTORE v3a3, v37f(0x6550726f78790000000000000000000000000000000000000000000000000000)
    0x3a6: JUMP ve8(0xbaa4)

    Begin block 0xbaa4
    prev=[0x370], succ=[0x1130xdc]
    =================================
    0xbaa5: vbaa5(0x40) = CONST 
    0xbaa7: vbaa7 = MLOAD vbaa5(0x40)
    0xbaa8: vbaa8(0x20) = CONST 
    0xbaac: MSTORE vbaa7, vbaa8(0x20)
    0xbab0: vbab0 = ADD vbaa7, vbaa8(0x20)
    0xbab4: vbab4 = MLOAD v374
    0xbab6: MSTORE vbab0, vbab4
    0xbab7: vbab7(0x20) = CONST 
    0xbab9: vbab9 = ADD vbab7(0x20), vbab0
    0xbabd: vbabd = MLOAD v374
    0xbabf: vbabf(0x20) = CONST 
    0xbac1: vbac1 = ADD vbabf(0x20), v374
    0xbac6: vbac6(0x0) = CONST 
    0xd0d7: vd0d7(0x113) = CONST 
    0xd0f7: JUMP vd0d7(0x113)

    Begin block 0x1130xdc
    prev=[0xbaa4, 0x11c0xdc], succ=[0x12b0xdc, 0x11c0xdc]
    =================================
    0x1130xdc_0x0: v113dc_0 = PHI vbac6(0x0), vdc126
    0x1160xdc: vdc116 = LT v113dc_0, vbabd
    0x1170xdc: vdc117 = ISZERO vdc116
    0x1180xdc: vdc118(0x12b) = CONST 
    0x11b0xdc: JUMPI vdc118(0x12b), vdc117

    Begin block 0x12b0xdc
    prev=[0x1130xdc], succ=[0x1580xdc, 0x13f0xdc]
    =================================
    0x1340xdc: vdc134 = ADD vbabd, vbab9
    0x1360xdc: vdc136(0x1f) = CONST 
    0x1380xdc: vdc138 = AND vdc136(0x1f), vbabd
    0x13a0xdc: vdc13a = ISZERO vdc138
    0x13b0xdc: vdc13b(0x158) = CONST 
    0x13e0xdc: JUMPI vdc13b(0x158), vdc13a

    Begin block 0x1580xdc
    prev=[0x12b0xdc, 0x13f0xdc], succ=[]
    =================================
    0x1580xdc_0x1: v158dc_1 = PHI vdc155, vdc134
    0x15e0xdc: vdc15e(0x40) = CONST 
    0x1600xdc: vdc160 = MLOAD vdc15e(0x40)
    0x1630xdc: vdc163 = SUB v158dc_1, vdc160
    0x1650xdc: RETURN vdc160, vdc163

    Begin block 0x13f0xdc
    prev=[0x12b0xdc], succ=[0x1580xdc]
    =================================
    0x1410xdc: vdc141 = SUB vdc134, vdc138
    0x1430xdc: vdc143 = MLOAD vdc141
    0x1440xdc: vdc144(0x1) = CONST 
    0x1470xdc: vdc147(0x20) = CONST 
    0x1490xdc: vdc149 = SUB vdc147(0x20), vdc138
    0x14a0xdc: vdc14a(0x100) = CONST 
    0x14d0xdc: vdc14d = EXP vdc14a(0x100), vdc149
    0x14e0xdc: vdc14e = SUB vdc14d, vdc144(0x1)
    0x14f0xdc: vdc14f = NOT vdc14e
    0x1500xdc: vdc150 = AND vdc14f, vdc143
    0x1520xdc: MSTORE vdc141, vdc150
    0x1530xdc: vdc153(0x20) = CONST 
    0x1550xdc: vdc155 = ADD vdc153(0x20), vdc141
    0x21220xdc: vdc2122(0x158) = CONST 
    0x21420xdc: JUMP vdc2122(0x158)

    Begin block 0x11c0xdc
    prev=[0x1130xdc], succ=[0x1130xdc]
    =================================
    0x11c0xdc_0x0: v11cdc_0 = PHI vbac6(0x0), vdc126
    0x11e0xdc: vdc11e = ADD vbac1, v11cdc_0
    0x11f0xdc: vdc11f = MLOAD vdc11e
    0x1220xdc: vdc122 = ADD v11cdc_0, vbab9
    0x1230xdc: MSTORE vdc122, vdc11f
    0x1240xdc: vdc124(0x20) = CONST 
    0x1260xdc: vdc126 = ADD vdc124(0x20), v11cdc_0
    0x1270xdc: vdc127(0x113) = CONST 
    0x12a0xdc: JUMP vdc127(0x113)

}

