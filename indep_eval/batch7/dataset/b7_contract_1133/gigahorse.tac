// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1133
// Public functions (45):
//   ACTIVE_STATE()  [0x8786e095]
//   MAX_ADJUSTMENT_PERCENT()  [0x1beddf1c]
//   MAX_REWARD_ERA()  [0x46eed3f3]
//   MINING_RATE_FACTOR()  [0x3426e5f5]
//   QUOTIENT_LIMIT()  [0xad1dfe3b]
//   TARGET_DIVISOR()  [0x95b6d4c]
//   VoteModifierContract(address)  [0xecf4253]
//   _MAXIMUM_TARGET()  [0x87a2a9d6]
//   _MINIMUM_TARGET()  [0xdc6e9cf9]
//   _contract_masternode()  [0xaad5b4ae]
//   _contract_miner()  [0xde33210]
//   _contract_token()  [0xbe550be4]
//   _contract_voting()  [0x81ae8d86]
//   _internalMod()  [0xc28b2947]
//   balanceOf(address)  [0x70a08231]
//   baseMiningReward()  [0x54bcb164]
//   blocksPerReadjustment()  [0xd87b8fcb]
//   challengeNumber()  [0x8ae0368b]
//   checkMintSolution(uint256,bytes32,bytes32,uint256)  [0x81269a56]
//   contractProgress()  [0x7558d81e]
//   difficulty()  [0x19cae462]
//   epochCount()  [0x829965cc]
//   fallback()  [0x00000000]
//   gasPriceLimit()  [0x961a929c]
//   getChallengeNumber()  [0x4ef37628]
//   getDataFromContract(address)  [0x29a7922d]
//   getMiningDifficulty()  [0x17da485f]
//   getMiningReward()  [0x490203a7]
//   getMiningRewardForPool()  [0xb2cb8a3]
//   getMiningTarget()  [0x32e99708]
//   getMintDigest(uint256,bytes32,bytes32)  [0x97566aa0]
//   latestDifficultyPeriodStarted()  [0xcb9ae707]
//   masternodeInterface()  [0xe7b2f31]
//   maxSupplyForEra()  [0x4fa972e1]
//   mint(uint256,bytes32)  [0x1801fbe5]
//   owner()  [0x8da5cb5b]
//   renounceOwnership()  [0x715018a6]
//   rewardEra()  [0x2d38bf7a]
//   setGasPriceLimit(uint8)  [0xf72c28a1]
//   setModifierContract(address)  [0x1dfb396f]
//   statistics()  [0x95e272bd]
//   tokenInterface()  [0xf343d683]
//   tokensMinted()  [0x6de9f32b]
//   totalSupply()  [0x18160ddd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (29 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
//   slot 0xf, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xf]
//   slot 0x10, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x10]
//   slot 0x11, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x11]
//   slot 0x12, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x12]
//   slot 0x13, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x13]
//   slot 0x14, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x14]
//   slot 0x15, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x15]
//   slot 0x16, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x16]
//   slot 0x17, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x19, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x19]
//   slot 0x1a, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1a]
//   slot 0x1b, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1b]
//   slot 0x1c, bytes 0-19, width 20 bytes (address-sized)   [stor0x1c_0_19]
//   slot 0x1d, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1d]
//   slot 0x1e, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1e]
//   slot 0x1f, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1f]
//   slot 0x20, bytes 0-19, width 20 bytes (address-sized)   [stor0x20_0_19]
//   slot 0x21, bytes 0-19, width 20 bytes (address-sized)   [stor0x21_0_19]
//   slot 0x21, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x21_20_20]
//   slot 0x22, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x22]
//   slot 0x23, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x23]
// Access-guarded functions (3):
//   getDataFromContract(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   renounceOwnership() guarded by stor0x0_0_19 [owner/access-guarded]
//   setGasPriceLimit(uint8) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x3fb72]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x23972: v23972(0x3fb72) = CONST 
    0x23992: JUMPI v23972(0x3fb72), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x40572]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x95b6d4c) = CONST 
    0x22: v22 = EQ v1b, v1c(0x95b6d4c)
    0x24372: v24372(0x40572) = CONST 
    0x24392: JUMPI v24372(0x40572), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x40f72]
    =================================
    0x28: v28(0xb2cb8a3) = CONST 
    0x2d: v2d = EQ v28(0xb2cb8a3), v1b
    0x24d72: v24d72(0x40f72) = CONST 
    0x24d92: JUMPI v24d72(0x40f72), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x41972]
    =================================
    0x33: v33(0xde33210) = CONST 
    0x38: v38 = EQ v33(0xde33210), v1b
    0x25772: v25772(0x41972) = CONST 
    0x25792: JUMPI v25772(0x41972), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x42372]
    =================================
    0x3e: v3e(0xe7b2f31) = CONST 
    0x43: v43 = EQ v3e(0xe7b2f31), v1b
    0x26172: v26172(0x42372) = CONST 
    0x26192: JUMPI v26172(0x42372), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x42d72]
    =================================
    0x49: v49(0xecf4253) = CONST 
    0x4e: v4e = EQ v49(0xecf4253), v1b
    0x26b72: v26b72(0x42d72) = CONST 
    0x26b92: JUMPI v26b72(0x42d72), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x43772]
    =================================
    0x54: v54(0x17da485f) = CONST 
    0x59: v59 = EQ v54(0x17da485f), v1b
    0x27572: v27572(0x43772) = CONST 
    0x27592: JUMPI v27572(0x43772), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x44172]
    =================================
    0x5f: v5f(0x1801fbe5) = CONST 
    0x64: v64 = EQ v5f(0x1801fbe5), v1b
    0x27f72: v27f72(0x44172) = CONST 
    0x27f92: JUMPI v27f72(0x44172), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x44b72]
    =================================
    0x6a: v6a(0x18160ddd) = CONST 
    0x6f: v6f = EQ v6a(0x18160ddd), v1b
    0x28972: v28972(0x44b72) = CONST 
    0x28992: JUMPI v28972(0x44b72), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x45572]
    =================================
    0x75: v75(0x19cae462) = CONST 
    0x7a: v7a = EQ v75(0x19cae462), v1b
    0x29372: v29372(0x45572) = CONST 
    0x29392: JUMPI v29372(0x45572), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x45f72]
    =================================
    0x80: v80(0x1beddf1c) = CONST 
    0x85: v85 = EQ v80(0x1beddf1c), v1b
    0x29d72: v29d72(0x45f72) = CONST 
    0x29d92: JUMPI v29d72(0x45f72), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x46972]
    =================================
    0x8b: v8b(0x1dfb396f) = CONST 
    0x90: v90 = EQ v8b(0x1dfb396f), v1b
    0x2a772: v2a772(0x46972) = CONST 
    0x2a792: JUMPI v2a772(0x46972), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x47372]
    =================================
    0x96: v96(0x29a7922d) = CONST 
    0x9b: v9b = EQ v96(0x29a7922d), v1b
    0x2b172: v2b172(0x47372) = CONST 
    0x2b192: JUMPI v2b172(0x47372), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x47d72]
    =================================
    0xa1: va1(0x2d38bf7a) = CONST 
    0xa6: va6 = EQ va1(0x2d38bf7a), v1b
    0x2bb72: v2bb72(0x47d72) = CONST 
    0x2bb92: JUMPI v2bb72(0x47d72), va6

    Begin block 0xab
    prev=[0xa0], succ=[0xb6, 0x48772]
    =================================
    0xac: vac(0x32e99708) = CONST 
    0xb1: vb1 = EQ vac(0x32e99708), v1b
    0x2c572: v2c572(0x48772) = CONST 
    0x2c592: JUMPI v2c572(0x48772), vb1

    Begin block 0xb6
    prev=[0xab], succ=[0xc1, 0x49172]
    =================================
    0xb7: vb7(0x3426e5f5) = CONST 
    0xbc: vbc = EQ vb7(0x3426e5f5), v1b
    0x2cf72: v2cf72(0x49172) = CONST 
    0x2cf92: JUMPI v2cf72(0x49172), vbc

    Begin block 0xc1
    prev=[0xb6], succ=[0xcc, 0x49b72]
    =================================
    0xc2: vc2(0x46eed3f3) = CONST 
    0xc7: vc7 = EQ vc2(0x46eed3f3), v1b
    0x2d972: v2d972(0x49b72) = CONST 
    0x2d992: JUMPI v2d972(0x49b72), vc7

    Begin block 0xcc
    prev=[0xc1], succ=[0xd7, 0x4a572]
    =================================
    0xcd: vcd(0x490203a7) = CONST 
    0xd2: vd2 = EQ vcd(0x490203a7), v1b
    0x2e372: v2e372(0x4a572) = CONST 
    0x2e392: JUMPI v2e372(0x4a572), vd2

    Begin block 0xd7
    prev=[0xcc], succ=[0xe2, 0x4af72]
    =================================
    0xd8: vd8(0x4ef37628) = CONST 
    0xdd: vdd = EQ vd8(0x4ef37628), v1b
    0x2ed72: v2ed72(0x4af72) = CONST 
    0x2ed92: JUMPI v2ed72(0x4af72), vdd

    Begin block 0xe2
    prev=[0xd7], succ=[0xed, 0x4b972]
    =================================
    0xe3: ve3(0x4fa972e1) = CONST 
    0xe8: ve8 = EQ ve3(0x4fa972e1), v1b
    0x2f772: v2f772(0x4b972) = CONST 
    0x2f792: JUMPI v2f772(0x4b972), ve8

    Begin block 0xed
    prev=[0xe2], succ=[0xf8, 0x4c372]
    =================================
    0xee: vee(0x54bcb164) = CONST 
    0xf3: vf3 = EQ vee(0x54bcb164), v1b
    0x30172: v30172(0x4c372) = CONST 
    0x30192: JUMPI v30172(0x4c372), vf3

    Begin block 0xf8
    prev=[0xed], succ=[0x103, 0x4cd72]
    =================================
    0xf9: vf9(0x6de9f32b) = CONST 
    0xfe: vfe = EQ vf9(0x6de9f32b), v1b
    0x30b72: v30b72(0x4cd72) = CONST 
    0x30b92: JUMPI v30b72(0x4cd72), vfe

    Begin block 0x103
    prev=[0xf8], succ=[0x10e, 0x4d772]
    =================================
    0x104: v104(0x70a08231) = CONST 
    0x109: v109 = EQ v104(0x70a08231), v1b
    0x31572: v31572(0x4d772) = CONST 
    0x31592: JUMPI v31572(0x4d772), v109

    Begin block 0x10e
    prev=[0x103], succ=[0x119, 0x4e172]
    =================================
    0x10f: v10f(0x715018a6) = CONST 
    0x114: v114 = EQ v10f(0x715018a6), v1b
    0x31f72: v31f72(0x4e172) = CONST 
    0x31f92: JUMPI v31f72(0x4e172), v114

    Begin block 0x119
    prev=[0x10e], succ=[0x124, 0x4eb72]
    =================================
    0x11a: v11a(0x7558d81e) = CONST 
    0x11f: v11f = EQ v11a(0x7558d81e), v1b
    0x32972: v32972(0x4eb72) = CONST 
    0x32992: JUMPI v32972(0x4eb72), v11f

    Begin block 0x124
    prev=[0x119], succ=[0x12f, 0x4f572]
    =================================
    0x125: v125(0x81269a56) = CONST 
    0x12a: v12a = EQ v125(0x81269a56), v1b
    0x33372: v33372(0x4f572) = CONST 
    0x33392: JUMPI v33372(0x4f572), v12a

    Begin block 0x12f
    prev=[0x124], succ=[0x13a, 0x4ff72]
    =================================
    0x130: v130(0x81ae8d86) = CONST 
    0x135: v135 = EQ v130(0x81ae8d86), v1b
    0x33d72: v33d72(0x4ff72) = CONST 
    0x33d92: JUMPI v33d72(0x4ff72), v135

    Begin block 0x13a
    prev=[0x12f], succ=[0x145, 0x50972]
    =================================
    0x13b: v13b(0x829965cc) = CONST 
    0x140: v140 = EQ v13b(0x829965cc), v1b
    0x34772: v34772(0x50972) = CONST 
    0x34792: JUMPI v34772(0x50972), v140

    Begin block 0x145
    prev=[0x13a], succ=[0x150, 0x51372]
    =================================
    0x146: v146(0x8786e095) = CONST 
    0x14b: v14b = EQ v146(0x8786e095), v1b
    0x35172: v35172(0x51372) = CONST 
    0x35192: JUMPI v35172(0x51372), v14b

    Begin block 0x150
    prev=[0x145], succ=[0x15b, 0x51d72]
    =================================
    0x151: v151(0x87a2a9d6) = CONST 
    0x156: v156 = EQ v151(0x87a2a9d6), v1b
    0x35b72: v35b72(0x51d72) = CONST 
    0x35b92: JUMPI v35b72(0x51d72), v156

    Begin block 0x15b
    prev=[0x150], succ=[0x166, 0x52772]
    =================================
    0x15c: v15c(0x8ae0368b) = CONST 
    0x161: v161 = EQ v15c(0x8ae0368b), v1b
    0x36572: v36572(0x52772) = CONST 
    0x36592: JUMPI v36572(0x52772), v161

    Begin block 0x166
    prev=[0x15b], succ=[0x171, 0x53172]
    =================================
    0x167: v167(0x8da5cb5b) = CONST 
    0x16c: v16c = EQ v167(0x8da5cb5b), v1b
    0x36f72: v36f72(0x53172) = CONST 
    0x36f92: JUMPI v36f72(0x53172), v16c

    Begin block 0x171
    prev=[0x166], succ=[0x17c, 0x53b72]
    =================================
    0x172: v172(0x95e272bd) = CONST 
    0x177: v177 = EQ v172(0x95e272bd), v1b
    0x37972: v37972(0x53b72) = CONST 
    0x37992: JUMPI v37972(0x53b72), v177

    Begin block 0x17c
    prev=[0x171], succ=[0x187, 0x54572]
    =================================
    0x17d: v17d(0x961a929c) = CONST 
    0x182: v182 = EQ v17d(0x961a929c), v1b
    0x38372: v38372(0x54572) = CONST 
    0x38392: JUMPI v38372(0x54572), v182

    Begin block 0x187
    prev=[0x17c], succ=[0x192, 0x54f72]
    =================================
    0x188: v188(0x97566aa0) = CONST 
    0x18d: v18d = EQ v188(0x97566aa0), v1b
    0x38d72: v38d72(0x54f72) = CONST 
    0x38d92: JUMPI v38d72(0x54f72), v18d

    Begin block 0x192
    prev=[0x187], succ=[0x19d, 0x55972]
    =================================
    0x193: v193(0xaad5b4ae) = CONST 
    0x198: v198 = EQ v193(0xaad5b4ae), v1b
    0x39772: v39772(0x55972) = CONST 
    0x39792: JUMPI v39772(0x55972), v198

    Begin block 0x19d
    prev=[0x192], succ=[0x1a8, 0x56372]
    =================================
    0x19e: v19e(0xad1dfe3b) = CONST 
    0x1a3: v1a3 = EQ v19e(0xad1dfe3b), v1b
    0x3a172: v3a172(0x56372) = CONST 
    0x3a192: JUMPI v3a172(0x56372), v1a3

    Begin block 0x1a8
    prev=[0x19d], succ=[0x1b3, 0x56d72]
    =================================
    0x1a9: v1a9(0xbe550be4) = CONST 
    0x1ae: v1ae = EQ v1a9(0xbe550be4), v1b
    0x3ab72: v3ab72(0x56d72) = CONST 
    0x3ab92: JUMPI v3ab72(0x56d72), v1ae

    Begin block 0x1b3
    prev=[0x1a8], succ=[0x1be, 0x57772]
    =================================
    0x1b4: v1b4(0xc28b2947) = CONST 
    0x1b9: v1b9 = EQ v1b4(0xc28b2947), v1b
    0x3b572: v3b572(0x57772) = CONST 
    0x3b592: JUMPI v3b572(0x57772), v1b9

    Begin block 0x1be
    prev=[0x1b3], succ=[0x1c9, 0x58172]
    =================================
    0x1bf: v1bf(0xcb9ae707) = CONST 
    0x1c4: v1c4 = EQ v1bf(0xcb9ae707), v1b
    0x3bf72: v3bf72(0x58172) = CONST 
    0x3bf92: JUMPI v3bf72(0x58172), v1c4

    Begin block 0x1c9
    prev=[0x1be], succ=[0x1d4, 0x58b72]
    =================================
    0x1ca: v1ca(0xd87b8fcb) = CONST 
    0x1cf: v1cf = EQ v1ca(0xd87b8fcb), v1b
    0x3c972: v3c972(0x58b72) = CONST 
    0x3c992: JUMPI v3c972(0x58b72), v1cf

    Begin block 0x1d4
    prev=[0x1c9], succ=[0x1df, 0x59572]
    =================================
    0x1d5: v1d5(0xdc6e9cf9) = CONST 
    0x1da: v1da = EQ v1d5(0xdc6e9cf9), v1b
    0x3d372: v3d372(0x59572) = CONST 
    0x3d392: JUMPI v3d372(0x59572), v1da

    Begin block 0x1df
    prev=[0x1d4], succ=[0x1ea, 0x59f72]
    =================================
    0x1e0: v1e0(0xf2fde38b) = CONST 
    0x1e5: v1e5 = EQ v1e0(0xf2fde38b), v1b
    0x3dd72: v3dd72(0x59f72) = CONST 
    0x3dd92: JUMPI v3dd72(0x59f72), v1e5

    Begin block 0x1ea
    prev=[0x1df], succ=[0x1f5, 0x5a972]
    =================================
    0x1eb: v1eb(0xf343d683) = CONST 
    0x1f0: v1f0 = EQ v1eb(0xf343d683), v1b
    0x3e772: v3e772(0x5a972) = CONST 
    0x3e792: JUMPI v3e772(0x5a972), v1f0

    Begin block 0x1f5
    prev=[0x1ea], succ=[0x3fb72, 0x5b372]
    =================================
    0x1f6: v1f6(0xf72c28a1) = CONST 
    0x1fb: v1fb = EQ v1f6(0xf72c28a1), v1b
    0x3f172: v3f172(0x5b372) = CONST 
    0x3f192: JUMPI v3f172(0x5b372), v1fb

    Begin block 0x3fb72
    prev=[0x0, 0x1f5], succ=[]
    =================================
    0x3fb92: v3fb92(0x200) = CONST 
    0x3fbb2: CALLPRIVATE v3fb92(0x200)

    Begin block 0x5b372
    prev=[0x1f5], succ=[]
    =================================
    0x5b392: v5b392(0x698) = CONST 
    0x5b3b2: CALLPRIVATE v5b392(0x698)

    Begin block 0x5a972
    prev=[0x1ea], succ=[]
    =================================
    0x5a992: v5a992(0x683) = CONST 
    0x5a9b2: CALLPRIVATE v5a992(0x683)

    Begin block 0x59f72
    prev=[0x1df], succ=[]
    =================================
    0x59f92: v59f92(0x662) = CONST 
    0x59fb2: CALLPRIVATE v59f92(0x662)

    Begin block 0x59572
    prev=[0x1d4], succ=[]
    =================================
    0x59592: v59592(0x64d) = CONST 
    0x595b2: CALLPRIVATE v59592(0x64d)

    Begin block 0x58b72
    prev=[0x1c9], succ=[]
    =================================
    0x58b92: v58b92(0x638) = CONST 
    0x58bb2: CALLPRIVATE v58b92(0x638)

    Begin block 0x58172
    prev=[0x1be], succ=[]
    =================================
    0x58192: v58192(0x623) = CONST 
    0x581b2: CALLPRIVATE v58192(0x623)

    Begin block 0x57772
    prev=[0x1b3], succ=[]
    =================================
    0x57792: v57792(0x60e) = CONST 
    0x577b2: CALLPRIVATE v57792(0x60e)

    Begin block 0x56d72
    prev=[0x1a8], succ=[]
    =================================
    0x56d92: v56d92(0x5f9) = CONST 
    0x56db2: CALLPRIVATE v56d92(0x5f9)

    Begin block 0x56372
    prev=[0x19d], succ=[]
    =================================
    0x56392: v56392(0x5e4) = CONST 
    0x563b2: CALLPRIVATE v56392(0x5e4)

    Begin block 0x55972
    prev=[0x192], succ=[]
    =================================
    0x55992: v55992(0x5cf) = CONST 
    0x559b2: CALLPRIVATE v55992(0x5cf)

    Begin block 0x54f72
    prev=[0x187], succ=[]
    =================================
    0x54f92: v54f92(0x5b1) = CONST 
    0x54fb2: CALLPRIVATE v54f92(0x5b1)

    Begin block 0x54572
    prev=[0x17c], succ=[]
    =================================
    0x54592: v54592(0x59c) = CONST 
    0x545b2: CALLPRIVATE v54592(0x59c)

    Begin block 0x53b72
    prev=[0x171], succ=[]
    =================================
    0x53b92: v53b92(0x557) = CONST 
    0x53bb2: CALLPRIVATE v53b92(0x557)

    Begin block 0x53172
    prev=[0x166], succ=[]
    =================================
    0x53192: v53192(0x542) = CONST 
    0x531b2: CALLPRIVATE v53192(0x542)

    Begin block 0x52772
    prev=[0x15b], succ=[]
    =================================
    0x52792: v52792(0x52d) = CONST 
    0x527b2: CALLPRIVATE v52792(0x52d)

    Begin block 0x51d72
    prev=[0x150], succ=[]
    =================================
    0x51d92: v51d92(0x518) = CONST 
    0x51db2: CALLPRIVATE v51d92(0x518)

    Begin block 0x51372
    prev=[0x145], succ=[]
    =================================
    0x51392: v51392(0x503) = CONST 
    0x513b2: CALLPRIVATE v51392(0x503)

    Begin block 0x50972
    prev=[0x13a], succ=[]
    =================================
    0x50992: v50992(0x4ee) = CONST 
    0x509b2: CALLPRIVATE v50992(0x4ee)

    Begin block 0x4ff72
    prev=[0x12f], succ=[]
    =================================
    0x4ff92: v4ff92(0x4d9) = CONST 
    0x4ffb2: CALLPRIVATE v4ff92(0x4d9)

    Begin block 0x4f572
    prev=[0x124], succ=[]
    =================================
    0x4f592: v4f592(0x4b8) = CONST 
    0x4f5b2: CALLPRIVATE v4f592(0x4b8)

    Begin block 0x4eb72
    prev=[0x119], succ=[]
    =================================
    0x4eb92: v4eb92(0x462) = CONST 
    0x4ebb2: CALLPRIVATE v4eb92(0x462)

    Begin block 0x4e172
    prev=[0x10e], succ=[]
    =================================
    0x4e192: v4e192(0x44d) = CONST 
    0x4e1b2: CALLPRIVATE v4e192(0x44d)

    Begin block 0x4d772
    prev=[0x103], succ=[]
    =================================
    0x4d792: v4d792(0x42c) = CONST 
    0x4d7b2: CALLPRIVATE v4d792(0x42c)

    Begin block 0x4cd72
    prev=[0xf8], succ=[]
    =================================
    0x4cd92: v4cd92(0x417) = CONST 
    0x4cdb2: CALLPRIVATE v4cd92(0x417)

    Begin block 0x4c372
    prev=[0xed], succ=[]
    =================================
    0x4c392: v4c392(0x402) = CONST 
    0x4c3b2: CALLPRIVATE v4c392(0x402)

    Begin block 0x4b972
    prev=[0xe2], succ=[]
    =================================
    0x4b992: v4b992(0x3ed) = CONST 
    0x4b9b2: CALLPRIVATE v4b992(0x3ed)

    Begin block 0x4af72
    prev=[0xd7], succ=[]
    =================================
    0x4af92: v4af92(0x3d8) = CONST 
    0x4afb2: CALLPRIVATE v4af92(0x3d8)

    Begin block 0x4a572
    prev=[0xcc], succ=[]
    =================================
    0x4a592: v4a592(0x3c3) = CONST 
    0x4a5b2: CALLPRIVATE v4a592(0x3c3)

    Begin block 0x49b72
    prev=[0xc1], succ=[]
    =================================
    0x49b92: v49b92(0x3ae) = CONST 
    0x49bb2: CALLPRIVATE v49b92(0x3ae)

    Begin block 0x49172
    prev=[0xb6], succ=[]
    =================================
    0x49192: v49192(0x399) = CONST 
    0x491b2: CALLPRIVATE v49192(0x399)

    Begin block 0x48772
    prev=[0xab], succ=[]
    =================================
    0x48792: v48792(0x384) = CONST 
    0x487b2: CALLPRIVATE v48792(0x384)

    Begin block 0x47d72
    prev=[0xa0], succ=[]
    =================================
    0x47d92: v47d92(0x36f) = CONST 
    0x47db2: CALLPRIVATE v47d92(0x36f)

    Begin block 0x47372
    prev=[0x95], succ=[]
    =================================
    0x47392: v47392(0x34e) = CONST 
    0x473b2: CALLPRIVATE v47392(0x34e)

    Begin block 0x46972
    prev=[0x8a], succ=[]
    =================================
    0x46992: v46992(0x32d) = CONST 
    0x469b2: CALLPRIVATE v46992(0x32d)

    Begin block 0x45f72
    prev=[0x7f], succ=[]
    =================================
    0x45f92: v45f92(0x318) = CONST 
    0x45fb2: CALLPRIVATE v45f92(0x318)

    Begin block 0x45572
    prev=[0x74], succ=[]
    =================================
    0x45592: v45592(0x303) = CONST 
    0x455b2: CALLPRIVATE v45592(0x303)

    Begin block 0x44b72
    prev=[0x69], succ=[]
    =================================
    0x44b92: v44b92(0x2ee) = CONST 
    0x44bb2: CALLPRIVATE v44b92(0x2ee)

    Begin block 0x44172
    prev=[0x5e], succ=[]
    =================================
    0x44192: v44192(0x2bf) = CONST 
    0x441b2: CALLPRIVATE v44192(0x2bf)

    Begin block 0x43772
    prev=[0x53], succ=[]
    =================================
    0x43792: v43792(0x2aa) = CONST 
    0x437b2: CALLPRIVATE v43792(0x2aa)

    Begin block 0x42d72
    prev=[0x48], succ=[]
    =================================
    0x42d92: v42d92(0x287) = CONST 
    0x42db2: CALLPRIVATE v42d92(0x287)

    Begin block 0x42372
    prev=[0x3d], succ=[]
    =================================
    0x42392: v42392(0x272) = CONST 
    0x423b2: CALLPRIVATE v42392(0x272)

    Begin block 0x41972
    prev=[0x32], succ=[]
    =================================
    0x41992: v41992(0x241) = CONST 
    0x419b2: CALLPRIVATE v41992(0x241)

    Begin block 0x40f72
    prev=[0x27], succ=[]
    =================================
    0x40f92: v40f92(0x22c) = CONST 
    0x40fb2: CALLPRIVATE v40f92(0x22c)

    Begin block 0x40572
    prev=[0xd], succ=[]
    =================================
    0x40592: v40592(0x205) = CONST 
    0x405b2: CALLPRIVATE v40592(0x205)

}

function 0x118a(v118aarg0) private {
    Begin block 0x118a
    prev=[], succ=[0x11e5, 0x7180x118a]
    =================================
    0x118b: v118b(0x1) = CONST 
    0x118d: v118d = SLOAD v118b(0x1)
    0x118e: v118e(0x40) = CONST 
    0x1191: v1191 = MLOAD v118e(0x40)
    0x1192: v1192(0x81ae8d8600000000000000000000000000000000000000000000000000000000) = CONST 
    0x11b4: MSTORE v1191, v1192(0x81ae8d8600000000000000000000000000000000000000000000000000000000)
    0x11b6: v11b6 = MLOAD v118e(0x40)
    0x11b7: v11b7(0x0) = CONST 
    0x11ba: v11ba(0x1) = CONST 
    0x11bc: v11bc(0xa0) = CONST 
    0x11be: v11be(0x2) = CONST 
    0x11c0: v11c0(0x10000000000000000000000000000000000000000) = EXP v11be(0x2), v11bc(0xa0)
    0x11c1: v11c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11c0(0x10000000000000000000000000000000000000000), v11ba(0x1)
    0x11c2: v11c2 = AND v11c1(0xffffffffffffffffffffffffffffffffffffffff), v118d
    0x11c4: v11c4(0x81ae8d86) = CONST 
    0x11ca: v11ca(0x4) = CONST 
    0x11ce: v11ce = ADD v1191, v11ca(0x4)
    0x11d0: v11d0(0x20) = CONST 
    0x11d7: v11d7 = SUB v1191, v11b6
    0x11d8: v11d8 = ADD v11d7, v11ca(0x4)
    0x11dd: v11dd = EXTCODESIZE v11c2
    0x11de: v11de = ISZERO v11dd
    0x11e0: v11e0 = ISZERO v11de
    0x11e1: v11e1(0x718) = CONST 
    0x11e4: JUMPI v11e1(0x718), v11e0

    Begin block 0x11e5
    prev=[0x118a], succ=[]
    =================================
    0x11e5: v11e5(0x0) = CONST 
    0x11e8: REVERT v11e5(0x0), v11e5(0x0)

    Begin block 0x7180x118a
    prev=[0x118a], succ=[0x7230x118a, 0x72c0x118a]
    =================================
    0x71a0x118a: v118a71a = GAS 
    0x71b0x118a: v118a71b = CALL v118a71a, v11c2, v11b7(0x0), v11b6, v11d8, v11b6, v11d0(0x20)
    0x71c0x118a: v118a71c = ISZERO v118a71b
    0x71e0x118a: v118a71e = ISZERO v118a71c
    0x71f0x118a: v118a71f(0x72c) = CONST 
    0x7220x118a: JUMPI v118a71f(0x72c), v118a71e

    Begin block 0x7230x118a
    prev=[0x7180x118a], succ=[]
    =================================
    0x7230x118a: v118a723 = RETURNDATASIZE 
    0x7240x118a: v118a724(0x0) = CONST 
    0x7270x118a: RETURNDATACOPY v118a724(0x0), v118a724(0x0), v118a723
    0x7280x118a: v118a728 = RETURNDATASIZE 
    0x7290x118a: v118a729(0x0) = CONST 
    0x72b0x118a: REVERT v118a729(0x0), v118a728

    Begin block 0x72c0x118a
    prev=[0x7180x118a], succ=[0x73e0x118a, 0x7420x118a]
    =================================
    0x7310x118a: v118a731(0x40) = CONST 
    0x7330x118a: v118a733 = MLOAD v118a731(0x40)
    0x7340x118a: v118a734 = RETURNDATASIZE 
    0x7350x118a: v118a735(0x20) = CONST 
    0x7380x118a: v118a738 = LT v118a734, v118a735(0x20)
    0x7390x118a: v118a739 = ISZERO v118a738
    0x73a0x118a: v118a73a(0x742) = CONST 
    0x73d0x118a: JUMPI v118a73a(0x742), v118a739

    Begin block 0x73e0x118a
    prev=[0x72c0x118a], succ=[]
    =================================
    0x73e0x118a: v118a73e(0x0) = CONST 
    0x7410x118a: REVERT v118a73e(0x0), v118a73e(0x0)

    Begin block 0x7420x118a
    prev=[0x72c0x118a], succ=[]
    =================================
    0x7440x118a: v118a744 = MLOAD v118a733
    0x7480x118a: RETURNPRIVATE v118aarg0, v118a744

}

function 0x1281(v1281arg0) private {
    Begin block 0x1281
    prev=[], succ=[0x12dc, 0x7180x1281]
    =================================
    0x1282: v1282(0x1) = CONST 
    0x1284: v1284 = SLOAD v1282(0x1)
    0x1285: v1285(0x40) = CONST 
    0x1288: v1288 = MLOAD v1285(0x40)
    0x1289: v1289(0xaad5b4ae00000000000000000000000000000000000000000000000000000000) = CONST 
    0x12ab: MSTORE v1288, v1289(0xaad5b4ae00000000000000000000000000000000000000000000000000000000)
    0x12ad: v12ad = MLOAD v1285(0x40)
    0x12ae: v12ae(0x0) = CONST 
    0x12b1: v12b1(0x1) = CONST 
    0x12b3: v12b3(0xa0) = CONST 
    0x12b5: v12b5(0x2) = CONST 
    0x12b7: v12b7(0x10000000000000000000000000000000000000000) = EXP v12b5(0x2), v12b3(0xa0)
    0x12b8: v12b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12b7(0x10000000000000000000000000000000000000000), v12b1(0x1)
    0x12b9: v12b9 = AND v12b8(0xffffffffffffffffffffffffffffffffffffffff), v1284
    0x12bb: v12bb(0xaad5b4ae) = CONST 
    0x12c1: v12c1(0x4) = CONST 
    0x12c5: v12c5 = ADD v1288, v12c1(0x4)
    0x12c7: v12c7(0x20) = CONST 
    0x12ce: v12ce = SUB v1288, v12ad
    0x12cf: v12cf = ADD v12ce, v12c1(0x4)
    0x12d4: v12d4 = EXTCODESIZE v12b9
    0x12d5: v12d5 = ISZERO v12d4
    0x12d7: v12d7 = ISZERO v12d5
    0x12d8: v12d8(0x718) = CONST 
    0x12db: JUMPI v12d8(0x718), v12d7

    Begin block 0x12dc
    prev=[0x1281], succ=[]
    =================================
    0x12dc: v12dc(0x0) = CONST 
    0x12df: REVERT v12dc(0x0), v12dc(0x0)

    Begin block 0x7180x1281
    prev=[0x1281], succ=[0x7230x1281, 0x72c0x1281]
    =================================
    0x71a0x1281: v128171a = GAS 
    0x71b0x1281: v128171b = CALL v128171a, v12b9, v12ae(0x0), v12ad, v12cf, v12ad, v12c7(0x20)
    0x71c0x1281: v128171c = ISZERO v128171b
    0x71e0x1281: v128171e = ISZERO v128171c
    0x71f0x1281: v128171f(0x72c) = CONST 
    0x7220x1281: JUMPI v128171f(0x72c), v128171e

    Begin block 0x7230x1281
    prev=[0x7180x1281], succ=[]
    =================================
    0x7230x1281: v1281723 = RETURNDATASIZE 
    0x7240x1281: v1281724(0x0) = CONST 
    0x7270x1281: RETURNDATACOPY v1281724(0x0), v1281724(0x0), v1281723
    0x7280x1281: v1281728 = RETURNDATASIZE 
    0x7290x1281: v1281729(0x0) = CONST 
    0x72b0x1281: REVERT v1281729(0x0), v1281728

    Begin block 0x72c0x1281
    prev=[0x7180x1281], succ=[0x73e0x1281, 0x7420x1281]
    =================================
    0x7310x1281: v1281731(0x40) = CONST 
    0x7330x1281: v1281733 = MLOAD v1281731(0x40)
    0x7340x1281: v1281734 = RETURNDATASIZE 
    0x7350x1281: v1281735(0x20) = CONST 
    0x7380x1281: v1281738 = LT v1281734, v1281735(0x20)
    0x7390x1281: v1281739 = ISZERO v1281738
    0x73a0x1281: v128173a(0x742) = CONST 
    0x73d0x1281: JUMPI v128173a(0x742), v1281739

    Begin block 0x73e0x1281
    prev=[0x72c0x1281], succ=[]
    =================================
    0x73e0x1281: v128173e(0x0) = CONST 
    0x7410x1281: REVERT v128173e(0x0), v128173e(0x0)

    Begin block 0x7420x1281
    prev=[0x72c0x1281], succ=[]
    =================================
    0x7440x1281: v1281744 = MLOAD v1281733
    0x7480x1281: RETURNPRIVATE v1281arg0, v1281744

}

function 0x12e6(v12e6arg0) private {
    Begin block 0x12e6
    prev=[], succ=[0x1341, 0x7180x12e6]
    =================================
    0x12e7: v12e7(0x1) = CONST 
    0x12e9: v12e9 = SLOAD v12e7(0x1)
    0x12ea: v12ea(0x40) = CONST 
    0x12ed: v12ed = MLOAD v12ea(0x40)
    0x12ee: v12ee(0xbe550be400000000000000000000000000000000000000000000000000000000) = CONST 
    0x1310: MSTORE v12ed, v12ee(0xbe550be400000000000000000000000000000000000000000000000000000000)
    0x1312: v1312 = MLOAD v12ea(0x40)
    0x1313: v1313(0x0) = CONST 
    0x1316: v1316(0x1) = CONST 
    0x1318: v1318(0xa0) = CONST 
    0x131a: v131a(0x2) = CONST 
    0x131c: v131c(0x10000000000000000000000000000000000000000) = EXP v131a(0x2), v1318(0xa0)
    0x131d: v131d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v131c(0x10000000000000000000000000000000000000000), v1316(0x1)
    0x131e: v131e = AND v131d(0xffffffffffffffffffffffffffffffffffffffff), v12e9
    0x1320: v1320(0xbe550be4) = CONST 
    0x1326: v1326(0x4) = CONST 
    0x132a: v132a = ADD v12ed, v1326(0x4)
    0x132c: v132c(0x20) = CONST 
    0x1333: v1333 = SUB v12ed, v1312
    0x1334: v1334 = ADD v1333, v1326(0x4)
    0x1339: v1339 = EXTCODESIZE v131e
    0x133a: v133a = ISZERO v1339
    0x133c: v133c = ISZERO v133a
    0x133d: v133d(0x718) = CONST 
    0x1340: JUMPI v133d(0x718), v133c

    Begin block 0x1341
    prev=[0x12e6], succ=[]
    =================================
    0x1341: v1341(0x0) = CONST 
    0x1344: REVERT v1341(0x0), v1341(0x0)

    Begin block 0x7180x12e6
    prev=[0x12e6], succ=[0x72c0x12e6, 0x7230x12e6]
    =================================
    0x71a0x12e6: v12e671a = GAS 
    0x71b0x12e6: v12e671b = CALL v12e671a, v131e, v1313(0x0), v1312, v1334, v1312, v132c(0x20)
    0x71c0x12e6: v12e671c = ISZERO v12e671b
    0x71e0x12e6: v12e671e = ISZERO v12e671c
    0x71f0x12e6: v12e671f(0x72c) = CONST 
    0x7220x12e6: JUMPI v12e671f(0x72c), v12e671e

    Begin block 0x72c0x12e6
    prev=[0x7180x12e6], succ=[0x73e0x12e6, 0x7420x12e6]
    =================================
    0x7310x12e6: v12e6731(0x40) = CONST 
    0x7330x12e6: v12e6733 = MLOAD v12e6731(0x40)
    0x7340x12e6: v12e6734 = RETURNDATASIZE 
    0x7350x12e6: v12e6735(0x20) = CONST 
    0x7380x12e6: v12e6738 = LT v12e6734, v12e6735(0x20)
    0x7390x12e6: v12e6739 = ISZERO v12e6738
    0x73a0x12e6: v12e673a(0x742) = CONST 
    0x73d0x12e6: JUMPI v12e673a(0x742), v12e6739

    Begin block 0x73e0x12e6
    prev=[0x72c0x12e6], succ=[]
    =================================
    0x73e0x12e6: v12e673e(0x0) = CONST 
    0x7410x12e6: REVERT v12e673e(0x0), v12e673e(0x0)

    Begin block 0x7420x12e6
    prev=[0x72c0x12e6], succ=[]
    =================================
    0x7440x12e6: v12e6744 = MLOAD v12e6733
    0x7480x12e6: RETURNPRIVATE v12e6arg0, v12e6744

    Begin block 0x7230x12e6
    prev=[0x7180x12e6], succ=[]
    =================================
    0x7230x12e6: v12e6723 = RETURNDATASIZE 
    0x7240x12e6: v12e6724(0x0) = CONST 
    0x7270x12e6: RETURNDATACOPY v12e6724(0x0), v12e6724(0x0), v12e6723
    0x7280x12e6: v12e6728 = RETURNDATASIZE 
    0x7290x12e6: v12e6729(0x0) = CONST 
    0x72b0x12e6: REVERT v12e6729(0x0), v12e6728

}

function 0x1366(v1366arg0, v1366arg1) private {
    Begin block 0x1366
    prev=[], succ=[0x1379, 0x137d]
    =================================
    0x1367: v1367(0x0) = CONST 
    0x1369: v1369 = SLOAD v1367(0x0)
    0x136a: v136a(0x1) = CONST 
    0x136c: v136c(0xa0) = CONST 
    0x136e: v136e(0x2) = CONST 
    0x1370: v1370(0x10000000000000000000000000000000000000000) = EXP v136e(0x2), v136c(0xa0)
    0x1371: v1371(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1370(0x10000000000000000000000000000000000000000), v136a(0x1)
    0x1372: v1372 = AND v1371(0xffffffffffffffffffffffffffffffffffffffff), v1369
    0x1373: v1373 = CALLER 
    0x1374: v1374 = EQ v1373, v1372
    0x1375: v1375(0x137d) = CONST 
    0x1378: JUMPI v1375(0x137d), v1374

    Begin block 0x1379
    prev=[0x1366], succ=[]
    =================================
    0x1379: v1379(0x0) = CONST 
    0x137c: REVERT v1379(0x0), v1379(0x0)

    Begin block 0x137d
    prev=[0x1366], succ=[0x1b2d]
    =================================
    0x137e: v137e(0x119b6) = CONST 
    0x1382: v1382(0x1b2d) = CONST 
    0x1385: JUMP v1382(0x1b2d)

    Begin block 0x1b2d
    prev=[0x137d], succ=[0x1b3e, 0x1b42]
    =================================
    0x1b2e: v1b2e(0x1) = CONST 
    0x1b30: v1b30(0xa0) = CONST 
    0x1b32: v1b32(0x2) = CONST 
    0x1b34: v1b34(0x10000000000000000000000000000000000000000) = EXP v1b32(0x2), v1b30(0xa0)
    0x1b35: v1b35(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b34(0x10000000000000000000000000000000000000000), v1b2e(0x1)
    0x1b37: v1b37 = AND v1366arg0, v1b35(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b38: v1b38 = ISZERO v1b37
    0x1b39: v1b39 = ISZERO v1b38
    0x1b3a: v1b3a(0x1b42) = CONST 
    0x1b3d: JUMPI v1b3a(0x1b42), v1b39

    Begin block 0x1b3e
    prev=[0x1b2d], succ=[]
    =================================
    0x1b3e: v1b3e(0x0) = CONST 
    0x1b41: REVERT v1b3e(0x0), v1b3e(0x0)

    Begin block 0x1b42
    prev=[0x1b2d], succ=[0x119b6]
    =================================
    0x1b43: v1b43(0x0) = CONST 
    0x1b46: v1b46 = SLOAD v1b43(0x0)
    0x1b47: v1b47(0x40) = CONST 
    0x1b49: v1b49 = MLOAD v1b47(0x40)
    0x1b4a: v1b4a(0x1) = CONST 
    0x1b4c: v1b4c(0xa0) = CONST 
    0x1b4e: v1b4e(0x2) = CONST 
    0x1b50: v1b50(0x10000000000000000000000000000000000000000) = EXP v1b4e(0x2), v1b4c(0xa0)
    0x1b51: v1b51(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b50(0x10000000000000000000000000000000000000000), v1b4a(0x1)
    0x1b54: v1b54 = AND v1366arg0, v1b51(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b57: v1b57 = AND v1b46, v1b51(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b59: v1b59(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x1b7b: LOG3 v1b49, v1b43(0x0), v1b59(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v1b57, v1b54
    0x1b7c: v1b7c(0x0) = CONST 
    0x1b7f: v1b7f = SLOAD v1b7c(0x0)
    0x1b80: v1b80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b95: v1b95(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1b80(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b96: v1b96 = AND v1b95(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1b7f
    0x1b97: v1b97(0x1) = CONST 
    0x1b99: v1b99(0xa0) = CONST 
    0x1b9b: v1b9b(0x2) = CONST 
    0x1b9d: v1b9d(0x10000000000000000000000000000000000000000) = EXP v1b9b(0x2), v1b99(0xa0)
    0x1b9e: v1b9e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b9d(0x10000000000000000000000000000000000000000), v1b97(0x1)
    0x1ba2: v1ba2 = AND v1b9e(0xffffffffffffffffffffffffffffffffffffffff), v1366arg0
    0x1ba6: v1ba6 = OR v1ba2, v1b96
    0x1ba8: SSTORE v1b7c(0x0), v1ba6
    0x1ba9: JUMP v137e(0x119b6)

    Begin block 0x119b6
    prev=[0x1b42], succ=[]
    =================================
    0x119b8: RETURNPRIVATE v1366arg1

}

function 0x1468(v1468arg0, v1468arg1, v1468arg2) private {
    Begin block 0x1468
    prev=[], succ=[0x1473, 0x1477]
    =================================
    0x1469: v1469(0x0) = CONST 
    0x146e: v146e = GT v1468arg0, v1469(0x0)
    0x146f: v146f(0x1477) = CONST 
    0x1472: JUMPI v146f(0x1477), v146e

    Begin block 0x1473
    prev=[0x1468], succ=[]
    =================================
    0x1473: v1473(0x0) = CONST 
    0x1476: REVERT v1473(0x0), v1473(0x0)

    Begin block 0x1477
    prev=[0x1468], succ=[0x1481, 0x1482]
    =================================
    0x147b: v147b = ISZERO v1468arg0
    0x147c: v147c = ISZERO v147b
    0x147d: v147d(0x1482) = CONST 
    0x1480: JUMPI v147d(0x1482), v147c

    Begin block 0x1481
    prev=[0x1477], succ=[]
    =================================
    0x1481: THROW 

    Begin block 0x1482
    prev=[0x1477], succ=[0x11c55]
    =================================
    0x1483: v1483 = DIV v1468arg1, v1468arg0
    0x4276: v4276(0x11c55) = CONST 
    0x4296: JUMP v4276(0x11c55)

    Begin block 0x11c55
    prev=[0x1482], succ=[]
    =================================
    0x11c5b: RETURNPRIVATE v1468arg2, v1483

}

function 0x1490(v1490arg0, v1490arg1, v1490arg2) private {
    Begin block 0x1490
    prev=[], succ=[0x14ca, 0x14ce]
    =================================
    0x1491: v1491(0x19) = CONST 
    0x1493: v1493 = SLOAD v1491(0x19)
    0x1494: v1494(0x40) = CONST 
    0x1497: v1497 = MLOAD v1494(0x40)
    0x149a: MSTORE v1497, v1493
    0x149b: v149b(0x1000000000000000000000000) = CONST 
    0x14a9: v14a9 = CALLER 
    0x14aa: v14aa = MUL v14a9, v149b(0x1000000000000000000000000)
    0x14ab: v14ab(0x20) = CONST 
    0x14ae: v14ae = ADD v1497, v14ab(0x20)
    0x14af: MSTORE v14ae, v14aa
    0x14b0: v14b0(0x34) = CONST 
    0x14b3: v14b3 = ADD v1497, v14b0(0x34)
    0x14b6: MSTORE v14b3, v1490arg1
    0x14b7: v14b7 = MLOAD v1494(0x40)
    0x14bb: v14bb = SUB v1497, v14b7
    0x14bc: v14bc(0x54) = CONST 
    0x14be: v14be = ADD v14bc(0x54), v14bb
    0x14c0: v14c0 = SHA3 v14b7, v14be
    0x14c1: v14c1(0x0) = CONST 
    0x14c5: v14c5 = EQ v14c0, v1490arg0
    0x14c6: v14c6(0x14ce) = CONST 
    0x14c9: JUMPI v14c6(0x14ce), v14c5

    Begin block 0x14ca
    prev=[0x1490], succ=[]
    =================================
    0x14ca: v14ca(0x0) = CONST 
    0x14cd: REVERT v14ca(0x0), v14ca(0x0)

    Begin block 0x14ce
    prev=[0x1490], succ=[0x14d9, 0x14dd]
    =================================
    0x14cf: v14cf(0x1a) = CONST 
    0x14d1: v14d1 = SLOAD v14cf(0x1a)
    0x14d3: v14d3 = GT v14c0, v14d1
    0x14d4: v14d4 = ISZERO v14d3
    0x14d5: v14d5(0x14dd) = CONST 
    0x14d8: JUMPI v14d5(0x14dd), v14d4

    Begin block 0x14d9
    prev=[0x14ce], succ=[]
    =================================
    0x14d9: v14d9(0x0) = CONST 
    0x14dc: REVERT v14d9(0x0), v14d9(0x0)

    Begin block 0x14dd
    prev=[0x14ce], succ=[0x14fc, 0x119d8]
    =================================
    0x14df: v14df(0x19) = CONST 
    0x14e1: v14e1 = SLOAD v14df(0x19)
    0x14e2: v14e2(0x0) = CONST 
    0x14e6: MSTORE v14e2(0x0), v14e1
    0x14e7: v14e7(0x17) = CONST 
    0x14e9: v14e9(0x20) = CONST 
    0x14eb: MSTORE v14e9(0x20), v14e7(0x17)
    0x14ec: v14ec(0x40) = CONST 
    0x14ef: v14ef = SHA3 v14e2(0x0), v14ec(0x40)
    0x14f1: v14f1 = SLOAD v14ef
    0x14f5: SSTORE v14ef, v14c0
    0x14f7: v14f7 = ISZERO v14f1
    0x14f8: v14f8(0x119d8) = CONST 
    0x14fb: JUMPI v14f8(0x119d8), v14f7

    Begin block 0x14fc
    prev=[0x14dd], succ=[]
    =================================
    0x14fc: v14fc(0x0) = CONST 
    0x14ff: REVERT v14fc(0x0), v14fc(0x0)

    Begin block 0x119d8
    prev=[0x14dd], succ=[]
    =================================
    0x119de: RETURNPRIVATE v1490arg2, v14c0

}

function 0x1500(v1500arg0) private {
    Begin block 0x1500
    prev=[], succ=[0x1552, 0x1556]
    =================================
    0x1501: v1501(0x0) = CONST 
    0x1504: v1504(0x21) = CONST 
    0x1506: v1506(0x0) = CONST 
    0x1509: v1509 = SLOAD v1504(0x21)
    0x150b: v150b(0x100) = CONST 
    0x150e: v150e(0x1) = EXP v150b(0x100), v1506(0x0)
    0x1510: v1510 = DIV v1509, v150e(0x1)
    0x1511: v1511(0x1) = CONST 
    0x1513: v1513(0xa0) = CONST 
    0x1515: v1515(0x2) = CONST 
    0x1517: v1517(0x10000000000000000000000000000000000000000) = EXP v1515(0x2), v1513(0xa0)
    0x1518: v1518(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1517(0x10000000000000000000000000000000000000000), v1511(0x1)
    0x1519: v1519 = AND v1518(0xffffffffffffffffffffffffffffffffffffffff), v1510
    0x151a: v151a(0x1) = CONST 
    0x151c: v151c(0xa0) = CONST 
    0x151e: v151e(0x2) = CONST 
    0x1520: v1520(0x10000000000000000000000000000000000000000) = EXP v151e(0x2), v151c(0xa0)
    0x1521: v1521(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1520(0x10000000000000000000000000000000000000000), v151a(0x1)
    0x1522: v1522 = AND v1521(0xffffffffffffffffffffffffffffffffffffffff), v1519
    0x1523: v1523(0x1ad93a9b) = CONST 
    0x1528: v1528(0x40) = CONST 
    0x152a: v152a = MLOAD v1528(0x40)
    0x152c: v152c(0xffffffff) = CONST 
    0x1531: v1531(0x1ad93a9b) = AND v152c(0xffffffff), v1523(0x1ad93a9b)
    0x1532: v1532(0xe0) = CONST 
    0x1534: v1534(0x2) = CONST 
    0x1536: v1536(0x100000000000000000000000000000000000000000000000000000000) = EXP v1534(0x2), v1532(0xe0)
    0x1537: v1537(0x1ad93a9b00000000000000000000000000000000000000000000000000000000) = MUL v1536(0x100000000000000000000000000000000000000000000000000000000), v1531(0x1ad93a9b)
    0x1539: MSTORE v152a, v1537(0x1ad93a9b00000000000000000000000000000000000000000000000000000000)
    0x153a: v153a(0x4) = CONST 
    0x153c: v153c = ADD v153a(0x4), v152a
    0x153d: v153d(0x20) = CONST 
    0x153f: v153f(0x40) = CONST 
    0x1541: v1541 = MLOAD v153f(0x40)
    0x1544: v1544 = SUB v153c, v1541
    0x1546: v1546(0x0) = CONST 
    0x154a: v154a = EXTCODESIZE v1522
    0x154b: v154b = ISZERO v154a
    0x154d: v154d = ISZERO v154b
    0x154e: v154e(0x1556) = CONST 
    0x1551: JUMPI v154e(0x1556), v154d

    Begin block 0x1552
    prev=[0x1500], succ=[]
    =================================
    0x1552: v1552(0x0) = CONST 
    0x1555: REVERT v1552(0x0), v1552(0x0)

    Begin block 0x1556
    prev=[0x1500], succ=[0x1561, 0x156a]
    =================================
    0x1558: v1558 = GAS 
    0x1559: v1559 = CALL v1558, v1522, v1546(0x0), v1541, v1544, v1541, v153d(0x20)
    0x155a: v155a = ISZERO v1559
    0x155c: v155c = ISZERO v155a
    0x155d: v155d(0x156a) = CONST 
    0x1560: JUMPI v155d(0x156a), v155c

    Begin block 0x1561
    prev=[0x1556], succ=[]
    =================================
    0x1561: v1561 = RETURNDATASIZE 
    0x1562: v1562(0x0) = CONST 
    0x1565: RETURNDATACOPY v1562(0x0), v1562(0x0), v1561
    0x1566: v1566 = RETURNDATASIZE 
    0x1567: v1567(0x0) = CONST 
    0x1569: REVERT v1567(0x0), v1566

    Begin block 0x156a
    prev=[0x1556], succ=[0x157c, 0x1580]
    =================================
    0x156f: v156f(0x40) = CONST 
    0x1571: v1571 = MLOAD v156f(0x40)
    0x1572: v1572 = RETURNDATASIZE 
    0x1573: v1573(0x20) = CONST 
    0x1576: v1576 = LT v1572, v1573(0x20)
    0x1577: v1577 = ISZERO v1576
    0x1578: v1578(0x1580) = CONST 
    0x157b: JUMPI v1578(0x1580), v1577

    Begin block 0x157c
    prev=[0x156a], succ=[]
    =================================
    0x157c: v157c(0x0) = CONST 
    0x157f: REVERT v157c(0x0), v157c(0x0)

    Begin block 0x1580
    prev=[0x156a], succ=[0x15ed, 0x15f1]
    =================================
    0x1582: v1582 = MLOAD v1571
    0x1583: v1583(0x20) = CONST 
    0x1585: v1585 = SLOAD v1583(0x20)
    0x1586: v1586(0x40) = CONST 
    0x1589: v1589 = MLOAD v1586(0x40)
    0x158a: v158a(0x680d576200000000000000000000000000000000000000000000000000000000) = CONST 
    0x15ac: MSTORE v1589, v158a(0x680d576200000000000000000000000000000000000000000000000000000000)
    0x15ad: v15ad = CALLER 
    0x15ae: v15ae(0x4) = CONST 
    0x15b1: v15b1 = ADD v1589, v15ae(0x4)
    0x15b2: MSTORE v15b1, v15ad
    0x15b3: v15b3(0x24) = CONST 
    0x15b6: v15b6 = ADD v1589, v15b3(0x24)
    0x15b9: MSTORE v15b6, v1582
    0x15bb: v15bb = MLOAD v1586(0x40)
    0x15bf: v15bf(0x1) = CONST 
    0x15c1: v15c1(0xa0) = CONST 
    0x15c3: v15c3(0x2) = CONST 
    0x15c5: v15c5(0x10000000000000000000000000000000000000000) = EXP v15c3(0x2), v15c1(0xa0)
    0x15c6: v15c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15c5(0x10000000000000000000000000000000000000000), v15bf(0x1)
    0x15c9: v15c9 = AND v1585, v15c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x15cb: v15cb(0x680d5762) = CONST 
    0x15d1: v15d1(0x44) = CONST 
    0x15d5: v15d5 = ADD v1589, v15d1(0x44)
    0x15d7: v15d7(0x0) = CONST 
    0x15df: v15df = SUB v1589, v15bb
    0x15e0: v15e0 = ADD v15df, v15d1(0x44)
    0x15e5: v15e5 = EXTCODESIZE v15c9
    0x15e6: v15e6 = ISZERO v15e5
    0x15e8: v15e8 = ISZERO v15e6
    0x15e9: v15e9(0x15f1) = CONST 
    0x15ec: JUMPI v15e9(0x15f1), v15e8

    Begin block 0x15ed
    prev=[0x1580], succ=[]
    =================================
    0x15ed: v15ed(0x0) = CONST 
    0x15f0: REVERT v15ed(0x0), v15ed(0x0)

    Begin block 0x15f1
    prev=[0x1580], succ=[0x15fc, 0x1605]
    =================================
    0x15f3: v15f3 = GAS 
    0x15f4: v15f4 = CALL v15f3, v15c9, v15d7(0x0), v15bb, v15e0, v15bb, v15d7(0x0)
    0x15f5: v15f5 = ISZERO v15f4
    0x15f7: v15f7 = ISZERO v15f5
    0x15f8: v15f8(0x1605) = CONST 
    0x15fb: JUMPI v15f8(0x1605), v15f7

    Begin block 0x15fc
    prev=[0x15f1], succ=[]
    =================================
    0x15fc: v15fc = RETURNDATASIZE 
    0x15fd: v15fd(0x0) = CONST 
    0x1600: RETURNDATACOPY v15fd(0x0), v15fd(0x0), v15fc
    0x1601: v1601 = RETURNDATASIZE 
    0x1602: v1602(0x0) = CONST 
    0x1604: REVERT v1602(0x0), v1601

    Begin block 0x1605
    prev=[0x15f1], succ=[]
    =================================
    0x160e: RETURNPRIVATE v1500arg0, v1582

}

function 0x160f(v160farg0) private {
    Begin block 0x160f
    prev=[], succ=[0x1663, 0x1667]
    =================================
    0x1610: v1610(0x0) = CONST 
    0x1613: v1613(0x0) = CONST 
    0x1615: v1615(0x21) = CONST 
    0x1617: v1617(0x0) = CONST 
    0x161a: v161a = SLOAD v1615(0x21)
    0x161c: v161c(0x100) = CONST 
    0x161f: v161f(0x1) = EXP v161c(0x100), v1617(0x0)
    0x1621: v1621 = DIV v161a, v161f(0x1)
    0x1622: v1622(0x1) = CONST 
    0x1624: v1624(0xa0) = CONST 
    0x1626: v1626(0x2) = CONST 
    0x1628: v1628(0x10000000000000000000000000000000000000000) = EXP v1626(0x2), v1624(0xa0)
    0x1629: v1629(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1628(0x10000000000000000000000000000000000000000), v1622(0x1)
    0x162a: v162a = AND v1629(0xffffffffffffffffffffffffffffffffffffffff), v1621
    0x162b: v162b(0x1) = CONST 
    0x162d: v162d(0xa0) = CONST 
    0x162f: v162f(0x2) = CONST 
    0x1631: v1631(0x10000000000000000000000000000000000000000) = EXP v162f(0x2), v162d(0xa0)
    0x1632: v1632(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1631(0x10000000000000000000000000000000000000000), v162b(0x1)
    0x1633: v1633 = AND v1632(0xffffffffffffffffffffffffffffffffffffffff), v162a
    0x1634: v1634(0xe1eca327) = CONST 
    0x1639: v1639(0x40) = CONST 
    0x163b: v163b = MLOAD v1639(0x40)
    0x163d: v163d(0xffffffff) = CONST 
    0x1642: v1642(0xe1eca327) = AND v163d(0xffffffff), v1634(0xe1eca327)
    0x1643: v1643(0xe0) = CONST 
    0x1645: v1645(0x2) = CONST 
    0x1647: v1647(0x100000000000000000000000000000000000000000000000000000000) = EXP v1645(0x2), v1643(0xe0)
    0x1648: v1648(0xe1eca32700000000000000000000000000000000000000000000000000000000) = MUL v1647(0x100000000000000000000000000000000000000000000000000000000), v1642(0xe1eca327)
    0x164a: MSTORE v163b, v1648(0xe1eca32700000000000000000000000000000000000000000000000000000000)
    0x164b: v164b(0x4) = CONST 
    0x164d: v164d = ADD v164b(0x4), v163b
    0x164e: v164e(0x20) = CONST 
    0x1650: v1650(0x40) = CONST 
    0x1652: v1652 = MLOAD v1650(0x40)
    0x1655: v1655 = SUB v164d, v1652
    0x1657: v1657(0x0) = CONST 
    0x165b: v165b = EXTCODESIZE v1633
    0x165c: v165c = ISZERO v165b
    0x165e: v165e = ISZERO v165c
    0x165f: v165f(0x1667) = CONST 
    0x1662: JUMPI v165f(0x1667), v165e

    Begin block 0x1663
    prev=[0x160f], succ=[]
    =================================
    0x1663: v1663(0x0) = CONST 
    0x1666: REVERT v1663(0x0), v1663(0x0)

    Begin block 0x1667
    prev=[0x160f], succ=[0x1672, 0x167b]
    =================================
    0x1669: v1669 = GAS 
    0x166a: v166a = CALL v1669, v1633, v1657(0x0), v1652, v1655, v1652, v164e(0x20)
    0x166b: v166b = ISZERO v166a
    0x166d: v166d = ISZERO v166b
    0x166e: v166e(0x167b) = CONST 
    0x1671: JUMPI v166e(0x167b), v166d

    Begin block 0x1672
    prev=[0x1667], succ=[]
    =================================
    0x1672: v1672 = RETURNDATASIZE 
    0x1673: v1673(0x0) = CONST 
    0x1676: RETURNDATACOPY v1673(0x0), v1673(0x0), v1672
    0x1677: v1677 = RETURNDATASIZE 
    0x1678: v1678(0x0) = CONST 
    0x167a: REVERT v1678(0x0), v1677

    Begin block 0x167b
    prev=[0x1667], succ=[0x168d, 0x1691]
    =================================
    0x1680: v1680(0x40) = CONST 
    0x1682: v1682 = MLOAD v1680(0x40)
    0x1683: v1683 = RETURNDATASIZE 
    0x1684: v1684(0x20) = CONST 
    0x1687: v1687 = LT v1683, v1684(0x20)
    0x1688: v1688 = ISZERO v1687
    0x1689: v1689(0x1691) = CONST 
    0x168c: JUMPI v1689(0x1691), v1688

    Begin block 0x168d
    prev=[0x167b], succ=[]
    =================================
    0x168d: v168d(0x0) = CONST 
    0x1690: REVERT v168d(0x0), v168d(0x0)

    Begin block 0x1691
    prev=[0x167b], succ=[0x16f2, 0x16f6]
    =================================
    0x1693: v1693 = MLOAD v1682
    0x1694: v1694(0x21) = CONST 
    0x1696: v1696 = SLOAD v1694(0x21)
    0x1697: v1697(0x40) = CONST 
    0x169a: v169a = MLOAD v1697(0x40)
    0x169b: v169b(0xe6f76fe800000000000000000000000000000000000000000000000000000000) = CONST 
    0x16bd: MSTORE v169a, v169b(0xe6f76fe800000000000000000000000000000000000000000000000000000000)
    0x16bf: v16bf = MLOAD v1697(0x40)
    0x16c3: v16c3(0x1) = CONST 
    0x16c5: v16c5(0xa0) = CONST 
    0x16c7: v16c7(0x2) = CONST 
    0x16c9: v16c9(0x10000000000000000000000000000000000000000) = EXP v16c7(0x2), v16c5(0xa0)
    0x16ca: v16ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16c9(0x10000000000000000000000000000000000000000), v16c3(0x1)
    0x16cd: v16cd = AND v1696, v16ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x16cf: v16cf(0xe6f76fe8) = CONST 
    0x16d5: v16d5(0x4) = CONST 
    0x16d9: v16d9 = ADD v169a, v16d5(0x4)
    0x16db: v16db(0x20) = CONST 
    0x16e3: v16e3 = SUB v169a, v16bf
    0x16e4: v16e4 = ADD v16e3, v16d5(0x4)
    0x16e6: v16e6(0x0) = CONST 
    0x16ea: v16ea = EXTCODESIZE v16cd
    0x16eb: v16eb = ISZERO v16ea
    0x16ed: v16ed = ISZERO v16eb
    0x16ee: v16ee(0x16f6) = CONST 
    0x16f1: JUMPI v16ee(0x16f6), v16ed

    Begin block 0x16f2
    prev=[0x1691], succ=[]
    =================================
    0x16f2: v16f2(0x0) = CONST 
    0x16f5: REVERT v16f2(0x0), v16f2(0x0)

    Begin block 0x16f6
    prev=[0x1691], succ=[0x1701, 0x170a]
    =================================
    0x16f8: v16f8 = GAS 
    0x16f9: v16f9 = CALL v16f8, v16cd, v16e6(0x0), v16bf, v16e4, v16bf, v16db(0x20)
    0x16fa: v16fa = ISZERO v16f9
    0x16fc: v16fc = ISZERO v16fa
    0x16fd: v16fd(0x170a) = CONST 
    0x1700: JUMPI v16fd(0x170a), v16fc

    Begin block 0x1701
    prev=[0x16f6], succ=[]
    =================================
    0x1701: v1701 = RETURNDATASIZE 
    0x1702: v1702(0x0) = CONST 
    0x1705: RETURNDATACOPY v1702(0x0), v1702(0x0), v1701
    0x1706: v1706 = RETURNDATASIZE 
    0x1707: v1707(0x0) = CONST 
    0x1709: REVERT v1707(0x0), v1706

    Begin block 0x170a
    prev=[0x16f6], succ=[0x171c, 0x1720]
    =================================
    0x170f: v170f(0x40) = CONST 
    0x1711: v1711 = MLOAD v170f(0x40)
    0x1712: v1712 = RETURNDATASIZE 
    0x1713: v1713(0x20) = CONST 
    0x1716: v1716 = LT v1712, v1713(0x20)
    0x1717: v1717 = ISZERO v1716
    0x1718: v1718(0x1720) = CONST 
    0x171b: JUMPI v1718(0x1720), v1717

    Begin block 0x171c
    prev=[0x170a], succ=[]
    =================================
    0x171c: v171c(0x0) = CONST 
    0x171f: REVERT v171c(0x0), v171c(0x0)

    Begin block 0x1720
    prev=[0x170a], succ=[0x1729, 0x1731]
    =================================
    0x1722: v1722 = MLOAD v1711
    0x1723: v1723 = ISZERO v1722
    0x1724: v1724 = ISZERO v1723
    0x1725: v1725(0x1731) = CONST 
    0x1728: JUMPI v1725(0x1731), v1724

    Begin block 0x1729
    prev=[0x1720], succ=[0x119fe]
    =================================
    0x1729: v1729(0x0) = CONST 
    0x172d: v172d(0x119fe) = CONST 
    0x1730: JUMP v172d(0x119fe)

    Begin block 0x119fe
    prev=[0x1729], succ=[]
    =================================
    0x11a02: RETURNPRIVATE v160farg0, v1729(0x0)

    Begin block 0x1731
    prev=[0x1720], succ=[0x1795, 0x1799]
    =================================
    0x1732: v1732(0x21) = CONST 
    0x1734: v1734 = SLOAD v1732(0x21)
    0x1735: v1735(0x40) = CONST 
    0x1738: v1738 = MLOAD v1735(0x40)
    0x1739: v1739(0x448a001700000000000000000000000000000000000000000000000000000000) = CONST 
    0x175b: MSTORE v1738, v1739(0x448a001700000000000000000000000000000000000000000000000000000000)
    0x175d: v175d = MLOAD v1735(0x40)
    0x175e: v175e(0x1) = CONST 
    0x1760: v1760(0xa0) = CONST 
    0x1762: v1762(0x2) = CONST 
    0x1764: v1764(0x10000000000000000000000000000000000000000) = EXP v1762(0x2), v1760(0xa0)
    0x1765: v1765(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1764(0x10000000000000000000000000000000000000000), v175e(0x1)
    0x1768: v1768 = AND v1734, v1765(0xffffffffffffffffffffffffffffffffffffffff)
    0x176a: v176a(0x2debc549) = CONST 
    0x1772: v1772(0x448a0017) = CONST 
    0x1778: v1778(0x4) = CONST 
    0x177c: v177c = ADD v1738, v1778(0x4)
    0x177e: v177e(0x20) = CONST 
    0x1786: v1786 = SUB v1738, v175d
    0x1787: v1787 = ADD v1786, v1778(0x4)
    0x1789: v1789(0x0) = CONST 
    0x178d: v178d = EXTCODESIZE v1768
    0x178e: v178e = ISZERO v178d
    0x1790: v1790 = ISZERO v178e
    0x1791: v1791(0x1799) = CONST 
    0x1794: JUMPI v1791(0x1799), v1790

    Begin block 0x1795
    prev=[0x1731], succ=[]
    =================================
    0x1795: v1795(0x0) = CONST 
    0x1798: REVERT v1795(0x0), v1795(0x0)

    Begin block 0x1799
    prev=[0x1731], succ=[0x17a4, 0x17ad]
    =================================
    0x179b: v179b = GAS 
    0x179c: v179c = CALL v179b, v1768, v1789(0x0), v175d, v1787, v175d, v177e(0x20)
    0x179d: v179d = ISZERO v179c
    0x179f: v179f = ISZERO v179d
    0x17a0: v17a0(0x17ad) = CONST 
    0x17a3: JUMPI v17a0(0x17ad), v179f

    Begin block 0x17a4
    prev=[0x1799], succ=[]
    =================================
    0x17a4: v17a4 = RETURNDATASIZE 
    0x17a5: v17a5(0x0) = CONST 
    0x17a8: RETURNDATACOPY v17a5(0x0), v17a5(0x0), v17a4
    0x17a9: v17a9 = RETURNDATASIZE 
    0x17aa: v17aa(0x0) = CONST 
    0x17ac: REVERT v17aa(0x0), v17a9

    Begin block 0x17ad
    prev=[0x1799], succ=[0x17bf, 0x17c3]
    =================================
    0x17b2: v17b2(0x40) = CONST 
    0x17b4: v17b4 = MLOAD v17b2(0x40)
    0x17b5: v17b5 = RETURNDATASIZE 
    0x17b6: v17b6(0x20) = CONST 
    0x17b9: v17b9 = LT v17b5, v17b6(0x20)
    0x17ba: v17ba = ISZERO v17b9
    0x17bb: v17bb(0x17c3) = CONST 
    0x17be: JUMPI v17bb(0x17c3), v17ba

    Begin block 0x17bf
    prev=[0x17ad], succ=[]
    =================================
    0x17bf: v17bf(0x0) = CONST 
    0x17c2: REVERT v17bf(0x0), v17bf(0x0)

    Begin block 0x17c3
    prev=[0x17ad], succ=[0x17fe, 0x1802]
    =================================
    0x17c5: v17c5 = MLOAD v17b4
    0x17c6: v17c6(0x40) = CONST 
    0x17c9: v17c9 = MLOAD v17c6(0x40)
    0x17ca: v17ca(0xe0) = CONST 
    0x17cc: v17cc(0x2) = CONST 
    0x17ce: v17ce(0x100000000000000000000000000000000000000000000000000000000) = EXP v17cc(0x2), v17ca(0xe0)
    0x17cf: v17cf(0xffffffff) = CONST 
    0x17d5: v17d5 = AND v176a(0x2debc549), v17cf(0xffffffff)
    0x17d6: v17d6 = MUL v17d5, v17ce(0x100000000000000000000000000000000000000000000000000000000)
    0x17d8: MSTORE v17c9, v17d6
    0x17d9: v17d9(0x4) = CONST 
    0x17dc: v17dc = ADD v17c9, v17d9(0x4)
    0x17e0: MSTORE v17dc, v17c5
    0x17e1: v17e1 = MLOAD v17c6(0x40)
    0x17e2: v17e2(0x24) = CONST 
    0x17e6: v17e6 = ADD v17c9, v17e2(0x24)
    0x17e8: v17e8(0x20) = CONST 
    0x17ef: v17ef = SUB v17c9, v17e1
    0x17f0: v17f0 = ADD v17ef, v17e2(0x24)
    0x17f2: v17f2(0x0) = CONST 
    0x17f6: v17f6 = EXTCODESIZE v1768
    0x17f7: v17f7 = ISZERO v17f6
    0x17f9: v17f9 = ISZERO v17f7
    0x17fa: v17fa(0x1802) = CONST 
    0x17fd: JUMPI v17fa(0x1802), v17f9

    Begin block 0x17fe
    prev=[0x17c3], succ=[]
    =================================
    0x17fe: v17fe(0x0) = CONST 
    0x1801: REVERT v17fe(0x0), v17fe(0x0)

    Begin block 0x1802
    prev=[0x17c3], succ=[0x180d, 0x1816]
    =================================
    0x1804: v1804 = GAS 
    0x1805: v1805 = CALL v1804, v1768, v17f2(0x0), v17e1, v17f0, v17e1, v17e8(0x20)
    0x1806: v1806 = ISZERO v1805
    0x1808: v1808 = ISZERO v1806
    0x1809: v1809(0x1816) = CONST 
    0x180c: JUMPI v1809(0x1816), v1808

    Begin block 0x180d
    prev=[0x1802], succ=[]
    =================================
    0x180d: v180d = RETURNDATASIZE 
    0x180e: v180e(0x0) = CONST 
    0x1811: RETURNDATACOPY v180e(0x0), v180e(0x0), v180d
    0x1812: v1812 = RETURNDATASIZE 
    0x1813: v1813(0x0) = CONST 
    0x1815: REVERT v1813(0x0), v1812

    Begin block 0x1816
    prev=[0x1802], succ=[0x1828, 0x182c]
    =================================
    0x181b: v181b(0x40) = CONST 
    0x181d: v181d = MLOAD v181b(0x40)
    0x181e: v181e = RETURNDATASIZE 
    0x181f: v181f(0x20) = CONST 
    0x1822: v1822 = LT v181e, v181f(0x20)
    0x1823: v1823 = ISZERO v1822
    0x1824: v1824(0x182c) = CONST 
    0x1827: JUMPI v1824(0x182c), v1823

    Begin block 0x1828
    prev=[0x1816], succ=[]
    =================================
    0x1828: v1828(0x0) = CONST 
    0x182b: REVERT v1828(0x0), v1828(0x0)

    Begin block 0x182c
    prev=[0x1816], succ=[0x1841, 0x1849]
    =================================
    0x182e: v182e = MLOAD v181d
    0x1831: v1831(0x1) = CONST 
    0x1833: v1833(0xa0) = CONST 
    0x1835: v1835(0x2) = CONST 
    0x1837: v1837(0x10000000000000000000000000000000000000000) = EXP v1835(0x2), v1833(0xa0)
    0x1838: v1838(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1837(0x10000000000000000000000000000000000000000), v1831(0x1)
    0x183a: v183a = AND v182e, v1838(0xffffffffffffffffffffffffffffffffffffffff)
    0x183b: v183b = ISZERO v183a
    0x183c: v183c = ISZERO v183b
    0x183d: v183d(0x1849) = CONST 
    0x1840: JUMPI v183d(0x1849), v183c

    Begin block 0x1841
    prev=[0x182c], succ=[0x11a22]
    =================================
    0x1841: v1841(0x0) = CONST 
    0x1845: v1845(0x11a22) = CONST 
    0x1848: JUMP v1845(0x11a22)

    Begin block 0x11a22
    prev=[0x1841], succ=[]
    =================================
    0x11a26: RETURNPRIVATE v160farg0, v1841(0x0)

    Begin block 0x1849
    prev=[0x182c], succ=[0x18b3, 0x18b7]
    =================================
    0x184a: v184a(0x20) = CONST 
    0x184c: v184c = SLOAD v184a(0x20)
    0x184d: v184d(0x40) = CONST 
    0x1850: v1850 = MLOAD v184d(0x40)
    0x1851: v1851(0x680d576200000000000000000000000000000000000000000000000000000000) = CONST 
    0x1873: MSTORE v1850, v1851(0x680d576200000000000000000000000000000000000000000000000000000000)
    0x1874: v1874(0x1) = CONST 
    0x1876: v1876(0xa0) = CONST 
    0x1878: v1878(0x2) = CONST 
    0x187a: v187a(0x10000000000000000000000000000000000000000) = EXP v1878(0x2), v1876(0xa0)
    0x187b: v187b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v187a(0x10000000000000000000000000000000000000000), v1874(0x1)
    0x187e: v187e = AND v187b(0xffffffffffffffffffffffffffffffffffffffff), v182e
    0x187f: v187f(0x4) = CONST 
    0x1882: v1882 = ADD v1850, v187f(0x4)
    0x1883: MSTORE v1882, v187e
    0x1884: v1884(0x24) = CONST 
    0x1887: v1887 = ADD v1850, v1884(0x24)
    0x188a: MSTORE v1887, v1693
    0x188c: v188c = MLOAD v184d(0x40)
    0x1890: v1890 = AND v184c, v187b(0xffffffffffffffffffffffffffffffffffffffff)
    0x1892: v1892(0x680d5762) = CONST 
    0x1898: v1898(0x44) = CONST 
    0x189c: v189c = ADD v1850, v1898(0x44)
    0x189e: v189e(0x0) = CONST 
    0x18a5: v18a5 = SUB v1850, v188c
    0x18a6: v18a6 = ADD v18a5, v1898(0x44)
    0x18ab: v18ab = EXTCODESIZE v1890
    0x18ac: v18ac = ISZERO v18ab
    0x18ae: v18ae = ISZERO v18ac
    0x18af: v18af(0x18b7) = CONST 
    0x18b2: JUMPI v18af(0x18b7), v18ae

    Begin block 0x18b3
    prev=[0x1849], succ=[]
    =================================
    0x18b3: v18b3(0x0) = CONST 
    0x18b6: REVERT v18b3(0x0), v18b3(0x0)

    Begin block 0x18b7
    prev=[0x1849], succ=[0x18c2, 0x18cb]
    =================================
    0x18b9: v18b9 = GAS 
    0x18ba: v18ba = CALL v18b9, v1890, v189e(0x0), v188c, v18a6, v188c, v189e(0x0)
    0x18bb: v18bb = ISZERO v18ba
    0x18bd: v18bd = ISZERO v18bb
    0x18be: v18be(0x18cb) = CONST 
    0x18c1: JUMPI v18be(0x18cb), v18bd

    Begin block 0x18c2
    prev=[0x18b7], succ=[]
    =================================
    0x18c2: v18c2 = RETURNDATASIZE 
    0x18c3: v18c3(0x0) = CONST 
    0x18c6: RETURNDATACOPY v18c3(0x0), v18c3(0x0), v18c2
    0x18c7: v18c7 = RETURNDATASIZE 
    0x18c8: v18c8(0x0) = CONST 
    0x18ca: REVERT v18c8(0x0), v18c7

    Begin block 0x18cb
    prev=[0x18b7], succ=[0x11c31]
    =================================
    0x18ce: v18ce(0x40) = CONST 
    0x18d1: v18d1 = MLOAD v18ce(0x40)
    0x18d2: v18d2(0x1) = CONST 
    0x18d4: v18d4(0xa0) = CONST 
    0x18d6: v18d6(0x2) = CONST 
    0x18d8: v18d8(0x10000000000000000000000000000000000000000) = EXP v18d6(0x2), v18d4(0xa0)
    0x18d9: v18d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18d8(0x10000000000000000000000000000000000000000), v18d2(0x1)
    0x18db: v18db = AND v182e, v18d9(0xffffffffffffffffffffffffffffffffffffffff)
    0x18dd: MSTORE v18d1, v18db
    0x18de: v18de(0x20) = CONST 
    0x18e1: v18e1 = ADD v18d1, v18de(0x20)
    0x18e4: MSTORE v18e1, v1693
    0x18e6: v18e6 = MLOAD v18ce(0x40)
    0x18e7: v18e7(0x8f9a423c71e43ad001bebf147d969f424a8fac4e5970a367c5e53abb17cbe710) = CONST 
    0x190d: v190d = SUB v18d1, v18e6
    0x1910: v1910 = ADD v18ce(0x40), v190d
    0x1913: LOG1 v18e6, v1910, v18e7(0x8f9a423c71e43ad001bebf147d969f424a8fac4e5970a367c5e53abb17cbe710)
    0x4c76: v4c76(0x11c31) = CONST 
    0x4c96: JUMP v4c76(0x11c31)

    Begin block 0x11c31
    prev=[0x18cb], succ=[]
    =================================
    0x11c35: RETURNPRIVATE v160farg0, v1693

}

function 0x191c(v191carg0, v191carg1, v191carg2) private {
    Begin block 0x191c
    prev=[], succ=[0x192a, 0x11a46]
    =================================
    0x191d: v191d(0x0) = CONST 
    0x1921: v1921 = ADD v191carg0, v191carg1
    0x1924: v1924 = LT v1921, v191carg1
    0x1925: v1925 = ISZERO v1924
    0x1926: v1926(0x11a46) = CONST 
    0x1929: JUMPI v1926(0x11a46), v1925

    Begin block 0x192a
    prev=[0x191c], succ=[]
    =================================
    0x192a: v192a(0x0) = CONST 
    0x192d: REVERT v192a(0x0), v192a(0x0)

    Begin block 0x11a46
    prev=[0x191c], succ=[]
    =================================
    0x11a4c: RETURNPRIVATE v191carg2, v1921

}

function 0x19bd(v19bdarg0) private {
    Begin block 0x19bd
    prev=[], succ=[0x19d7, 0x19d8]
    =================================
    0x19be: v19be(0x0) = CONST 
    0x19c1: v19c1(0x0) = CONST 
    0x19c4: v19c4(0x0) = CONST 
    0x19c7: v19c7(0x0) = CONST 
    0x19ca: v19ca(0xd) = CONST 
    0x19cc: v19cc = SLOAD v19ca(0xd)
    0x19cd: v19cd(0xb) = CONST 
    0x19cf: v19cf = SLOAD v19cd(0xb)
    0x19d1: v19d1 = ISZERO v19cc
    0x19d2: v19d2 = ISZERO v19d1
    0x19d3: v19d3(0x19d8) = CONST 
    0x19d6: JUMPI v19d3(0x19d8), v19d2

    Begin block 0x19d7
    prev=[0x19bd], succ=[]
    =================================
    0x19d7: THROW 

    Begin block 0x19d8
    prev=[0x19bd], succ=[0x19df, 0x19e8]
    =================================
    0x19d9: v19d9 = MOD v19cf, v19cc
    0x19da: v19da = ISZERO v19d9
    0x19db: v19db(0x19e8) = CONST 
    0x19de: JUMPI v19db(0x19e8), v19da

    Begin block 0x19df
    prev=[0x19d8], succ=[0x11a6c]
    =================================
    0x19df: v19df(0x1a) = CONST 
    0x19e1: v19e1 = SLOAD v19df(0x1a)
    0x19e4: v19e4(0x11a6c) = CONST 
    0x19e7: JUMP v19e4(0x11a6c)

    Begin block 0x11a6c
    prev=[0x19df], succ=[]
    =================================
    0x11a75: RETURNPRIVATE v19bdarg0, v19e1

    Begin block 0x19e8
    prev=[0x19d8], succ=[0x1a04, 0x1a92]
    =================================
    0x19e9: v19e9(0xa) = CONST 
    0x19eb: v19eb = SLOAD v19e9(0xa)
    0x19ec: v19ec = NUMBER 
    0x19ed: v19ed = SUB v19ec, v19eb
    0x19f0: v19f0(0xd) = CONST 
    0x19f2: v19f2 = SLOAD v19f0(0xd)
    0x19f5: v19f5(0x13) = CONST 
    0x19f7: v19f7 = SLOAD v19f5(0x13)
    0x19f9: v19f9 = MUL v19f2, v19f7
    0x19fe: v19fe = LT v19ed, v19f9
    0x19ff: v19ff = ISZERO v19fe
    0x1a00: v1a00(0x1a92) = CONST 
    0x1a03: JUMPI v1a00(0x1a92), v19ff

    Begin block 0x1a04
    prev=[0x19e8], succ=[0x11a95]
    =================================
    0x1a04: v1a04(0x1a28) = CONST 
    0x1a08: v1a08(0x11a95) = CONST 
    0x1a0b: v1a0b(0x14) = CONST 
    0x1a0d: v1a0d = SLOAD v1a0b(0x14)
    0x1a0f: v1a0f(0x1baa) = CONST 
    0x1a15: v1a15(0xffffffff) = CONST 
    0x1a1a: v1a1a(0x1baa) = AND v1a15(0xffffffff), v1a0f(0x1baa)
    0x1a1b: v1a1b_0 = CALLPRIVATE v1a1a(0x1baa), v1a0d, v19f9, v1a08(0x11a95)

    Begin block 0x11a95
    prev=[0x1a04], succ=[0x1a28]
    =================================
    0x11a97: v11a97(0xffffffff) = CONST 
    0x11a9c: v11a9c(0x1468) = CONST 
    0x11a9f: v11a9f(0x1468) = AND v11a9c(0x1468), v11a97(0xffffffff)
    0x11aa0: v11aa0_0 = CALLPRIVATE v11a9f(0x1468), v19ed, v1a1b_0, v1a04(0x1a28)

    Begin block 0x1a28
    prev=[0x11a95], succ=[0x11ac0]
    =================================
    0x1a29: v1a29(0x16) = CONST 
    0x1a2b: v1a2b = SLOAD v1a29(0x16)
    0x1a2f: v1a2f(0x1a4f) = CONST 
    0x1a33: v1a33(0x11ac0) = CONST 
    0x1a37: v1a37(0x64) = CONST 
    0x1a39: v1a39(0xffffffff) = CONST 
    0x1a3e: v1a3e(0x1bd8) = CONST 
    0x1a41: v1a41(0x1bd8) = AND v1a3e(0x1bd8), v1a39(0xffffffff)
    0x1a42: v1a42_0 = CALLPRIVATE v1a41(0x1bd8), v1a37(0x64), v11aa0_0, v1a33(0x11ac0)

    Begin block 0x11ac0
    prev=[0x1a28], succ=[0x1a4f]
    =================================
    0x11ac2: v11ac2(0xffffffff) = CONST 
    0x11ac7: v11ac7(0x1bef) = CONST 
    0x11aca: v11aca(0x1bef) = AND v11ac7(0x1bef), v11ac2(0xffffffff)
    0x11acb: v11acb_0 = CALLPRIVATE v11aca(0x1bef), v1a2b, v1a42_0, v1a2f(0x1a4f)

    Begin block 0x1a4f
    prev=[0x11ac0], succ=[0x11aeb]
    =================================
    0x1a52: v1a52(0x1a8a) = CONST 
    0x1a55: v1a55(0x1a7b) = CONST 
    0x1a59: v1a59(0x11aeb) = CONST 
    0x1a5c: v1a5c(0x15) = CONST 
    0x1a5e: v1a5e = SLOAD v1a5c(0x15)
    0x1a5f: v1a5f(0x1a) = CONST 
    0x1a61: v1a61 = SLOAD v1a5f(0x1a)
    0x1a62: v1a62(0x1468) = CONST 
    0x1a68: v1a68(0xffffffff) = CONST 
    0x1a6d: v1a6d(0x1468) = AND v1a68(0xffffffff), v1a62(0x1468)
    0x1a6e: v1a6e_0 = CALLPRIVATE v1a6d(0x1468), v1a5e, v1a61, v1a59(0x11aeb)

    Begin block 0x11aeb
    prev=[0x1a4f], succ=[0x1a7b]
    =================================
    0x11aed: v11aed(0xffffffff) = CONST 
    0x11af2: v11af2(0x1baa) = CONST 
    0x11af5: v11af5(0x1baa) = AND v11af2(0x1baa), v11aed(0xffffffff)
    0x11af6: v11af6_0 = CALLPRIVATE v11af5(0x1baa), v11acb_0, v1a6e_0, v1a55(0x1a7b)

    Begin block 0x1a7b
    prev=[0x11aeb], succ=[0x1a8a]
    =================================
    0x1a7c: v1a7c(0x1a) = CONST 
    0x1a7e: v1a7e = SLOAD v1a7c(0x1a)
    0x1a80: v1a80(0xffffffff) = CONST 
    0x1a85: v1a85(0x1bd8) = CONST 
    0x1a88: v1a88(0x1bd8) = AND v1a85(0x1bd8), v1a80(0xffffffff)
    0x1a89: v1a89_0 = CALLPRIVATE v1a88(0x1bd8), v11af6_0, v1a7e, v1a52(0x1a8a)

    Begin block 0x1a8a
    prev=[0x1a7b], succ=[0x1af9]
    =================================
    0x1a8b: v1a8b(0x1a) = CONST 
    0x1a8d: SSTORE v1a8b(0x1a), v1a89_0
    0x1a8e: v1a8e(0x1af9) = CONST 
    0x1a91: JUMP v1a8e(0x1af9)

    Begin block 0x1af9
    prev=[0x1a8a, 0x1af5], succ=[0x1b0a, 0x1b10]
    =================================
    0x1afa: v1afa = NUMBER 
    0x1afb: v1afb(0xa) = CONST 
    0x1afd: SSTORE v1afb(0xa), v1afa
    0x1afe: v1afe(0xe) = CONST 
    0x1b00: v1b00 = SLOAD v1afe(0xe)
    0x1b01: v1b01(0x1a) = CONST 
    0x1b03: v1b03 = SLOAD v1b01(0x1a)
    0x1b04: v1b04 = LT v1b03, v1b00
    0x1b05: v1b05 = ISZERO v1b04
    0x1b06: v1b06(0x1b10) = CONST 
    0x1b09: JUMPI v1b06(0x1b10), v1b05

    Begin block 0x1b0a
    prev=[0x1af9], succ=[0x1b10]
    =================================
    0x1b0a: v1b0a(0xe) = CONST 
    0x1b0c: v1b0c = SLOAD v1b0a(0xe)
    0x1b0d: v1b0d(0x1a) = CONST 
    0x1b0f: SSTORE v1b0d(0x1a), v1b0c
    0x7476: v7476(0x1b10) = CONST 
    0x7496: JUMP v7476(0x1b10)

    Begin block 0x1b10
    prev=[0x1af9, 0x1b0a], succ=[0x1b1d, 0x11b97]
    =================================
    0x1b11: v1b11(0xf) = CONST 
    0x1b13: v1b13 = SLOAD v1b11(0xf)
    0x1b14: v1b14(0x1a) = CONST 
    0x1b16: v1b16 = SLOAD v1b14(0x1a)
    0x1b17: v1b17 = GT v1b16, v1b13
    0x1b18: v1b18 = ISZERO v1b17
    0x1b19: v1b19(0x11b97) = CONST 
    0x1b1c: JUMPI v1b19(0x11b97), v1b18

    Begin block 0x1b1d
    prev=[0x1b10], succ=[0x11c7b]
    =================================
    0x1b1d: v1b1d(0xf) = CONST 
    0x1b1f: v1b1f = SLOAD v1b1d(0xf)
    0x1b20: v1b20(0x1a) = CONST 
    0x1b22: SSTORE v1b20(0x1a), v1b1f
    0x7e76: v7e76(0x11c7b) = CONST 
    0x7e96: JUMP v7e76(0x11c7b)

    Begin block 0x11c7b
    prev=[0x1b1d], succ=[]
    =================================
    0x11c84: RETURNPRIVATE v19bdarg0, v19be(0x0)

    Begin block 0x11b97
    prev=[0x1b10], succ=[]
    =================================
    0x11ba0: RETURNPRIVATE v19bdarg0, v19be(0x0)

    Begin block 0x1a92
    prev=[0x19e8], succ=[0x11b16]
    =================================
    0x1a93: v1a93(0x1aab) = CONST 
    0x1a97: v1a97(0x11b16) = CONST 
    0x1a9a: v1a9a(0x14) = CONST 
    0x1a9c: v1a9c = SLOAD v1a9a(0x14)
    0x1a9e: v1a9e(0x1baa) = CONST 
    0x1aa4: v1aa4(0xffffffff) = CONST 
    0x1aa9: v1aa9(0x1baa) = AND v1aa4(0xffffffff), v1a9e(0x1baa)
    0x1aaa: v1aaa_0 = CALLPRIVATE v1aa9(0x1baa), v1a9c, v19ed, v1a97(0x11b16)

    Begin block 0x11b16
    prev=[0x1a92], succ=[0x1aab]
    =================================
    0x11b18: v11b18(0xffffffff) = CONST 
    0x11b1d: v11b1d(0x1468) = CONST 
    0x11b20: v11b20(0x1468) = AND v11b1d(0x1468), v11b18(0xffffffff)
    0x11b21: v11b21_0 = CALLPRIVATE v11b20(0x1468), v19f9, v1aaa_0, v1a93(0x1aab)

    Begin block 0x1aab
    prev=[0x11b16], succ=[0x11b41]
    =================================
    0x1aac: v1aac(0x16) = CONST 
    0x1aae: v1aae = SLOAD v1aac(0x16)
    0x1ab2: v1ab2(0x1ac6) = CONST 
    0x1ab6: v1ab6(0x11b41) = CONST 
    0x1aba: v1aba(0x64) = CONST 
    0x1abc: v1abc(0xffffffff) = CONST 
    0x1ac1: v1ac1(0x1bd8) = CONST 
    0x1ac4: v1ac4(0x1bd8) = AND v1ac1(0x1bd8), v1abc(0xffffffff)
    0x1ac5: v1ac5_0 = CALLPRIVATE v1ac4(0x1bd8), v1aba(0x64), v11b21_0, v1ab6(0x11b41)

    Begin block 0x11b41
    prev=[0x1aab], succ=[0x1ac6]
    =================================
    0x11b43: v11b43(0xffffffff) = CONST 
    0x11b48: v11b48(0x1bef) = CONST 
    0x11b4b: v11b4b(0x1bef) = AND v11b48(0x1bef), v11b43(0xffffffff)
    0x11b4c: v11b4c_0 = CALLPRIVATE v11b4b(0x1bef), v1aae, v1ac5_0, v1ab2(0x1ac6)

    Begin block 0x1ac6
    prev=[0x11b41], succ=[0x11b6c]
    =================================
    0x1ac9: v1ac9(0x1af5) = CONST 
    0x1acc: v1acc(0x1ae6) = CONST 
    0x1ad0: v1ad0(0x11b6c) = CONST 
    0x1ad3: v1ad3(0x15) = CONST 
    0x1ad5: v1ad5 = SLOAD v1ad3(0x15)
    0x1ad6: v1ad6(0x1a) = CONST 
    0x1ad8: v1ad8 = SLOAD v1ad6(0x1a)
    0x1ad9: v1ad9(0x1468) = CONST 
    0x1adf: v1adf(0xffffffff) = CONST 
    0x1ae4: v1ae4(0x1468) = AND v1adf(0xffffffff), v1ad9(0x1468)
    0x1ae5: v1ae5_0 = CALLPRIVATE v1ae4(0x1468), v1ad5, v1ad8, v1ad0(0x11b6c)

    Begin block 0x11b6c
    prev=[0x1ac6], succ=[0x1ae6]
    =================================
    0x11b6e: v11b6e(0xffffffff) = CONST 
    0x11b73: v11b73(0x1baa) = CONST 
    0x11b76: v11b76(0x1baa) = AND v11b73(0x1baa), v11b6e(0xffffffff)
    0x11b77: v11b77_0 = CALLPRIVATE v11b76(0x1baa), v11b4c_0, v1ae5_0, v1acc(0x1ae6)

    Begin block 0x1ae6
    prev=[0x11b6c], succ=[0x1af5]
    =================================
    0x1ae7: v1ae7(0x1a) = CONST 
    0x1ae9: v1ae9 = SLOAD v1ae7(0x1a)
    0x1aeb: v1aeb(0xffffffff) = CONST 
    0x1af0: v1af0(0x191c) = CONST 
    0x1af3: v1af3(0x191c) = AND v1af0(0x191c), v1aeb(0xffffffff)
    0x1af4: v1af4_0 = CALLPRIVATE v1af3(0x191c), v11b77_0, v1ae9, v1ac9(0x1af5)

    Begin block 0x1af5
    prev=[0x1ae6], succ=[0x1af9]
    =================================
    0x1af6: v1af6(0x1a) = CONST 
    0x1af8: SSTORE v1af6(0x1a), v1af4_0
    0x6a76: v6a76(0x1af9) = CONST 
    0x6a96: JUMP v6a76(0x1af9)

}

function 0x1baa(v1baaarg0, v1baaarg1, v1baaarg2) private {
    Begin block 0x1baa
    prev=[], succ=[0x1bb5, 0x1bbd]
    =================================
    0x1bab: v1bab(0x0) = CONST 
    0x1baf: v1baf = ISZERO v1baaarg1
    0x1bb0: v1bb0 = ISZERO v1baf
    0x1bb1: v1bb1(0x1bbd) = CONST 
    0x1bb4: JUMPI v1bb1(0x1bbd), v1bb0

    Begin block 0x1bb5
    prev=[0x1baa], succ=[0x11bc0]
    =================================
    0x1bb5: v1bb5(0x0) = CONST 
    0x1bb9: v1bb9(0x11bc0) = CONST 
    0x1bbc: JUMP v1bb9(0x11bc0)

    Begin block 0x11bc0
    prev=[0x1bb5], succ=[]
    =================================
    0x11bc6: RETURNPRIVATE v1baaarg2, v1bb5(0x0)

    Begin block 0x1bbd
    prev=[0x1baa], succ=[0x1bcc, 0x1bcd]
    =================================
    0x1bc1: v1bc1 = MUL v1baaarg0, v1baaarg1
    0x1bc6: v1bc6 = ISZERO v1baaarg1
    0x1bc7: v1bc7 = ISZERO v1bc6
    0x1bc8: v1bc8(0x1bcd) = CONST 
    0x1bcb: JUMPI v1bc8(0x1bcd), v1bc7

    Begin block 0x1bcc
    prev=[0x1bbd], succ=[]
    =================================
    0x1bcc: THROW 

    Begin block 0x1bcd
    prev=[0x1bbd], succ=[0x1bd4, 0x11be6]
    =================================
    0x1bce: v1bce = DIV v1bc1, v1baaarg1
    0x1bcf: v1bcf = EQ v1bce, v1baaarg0
    0x1bd0: v1bd0(0x11be6) = CONST 
    0x1bd3: JUMPI v1bd0(0x11be6), v1bcf

    Begin block 0x1bd4
    prev=[0x1bcd], succ=[]
    =================================
    0x1bd4: v1bd4(0x0) = CONST 
    0x1bd7: REVERT v1bd4(0x0), v1bd4(0x0)

    Begin block 0x11be6
    prev=[0x1bcd], succ=[]
    =================================
    0x11bec: RETURNPRIVATE v1baaarg2, v1bc1

}

function 0x1bd8(v1bd8arg0, v1bd8arg1, v1bd8arg2) private {
    Begin block 0x1bd8
    prev=[], succ=[0x1be4, 0x1be8]
    =================================
    0x1bd9: v1bd9(0x0) = CONST 
    0x1bde: v1bde = GT v1bd8arg0, v1bd8arg1
    0x1bdf: v1bdf = ISZERO v1bde
    0x1be0: v1be0(0x1be8) = CONST 
    0x1be3: JUMPI v1be0(0x1be8), v1bdf

    Begin block 0x1be4
    prev=[0x1bd8], succ=[]
    =================================
    0x1be4: v1be4(0x0) = CONST 
    0x1be7: REVERT v1be4(0x0), v1be4(0x0)

    Begin block 0x1be8
    prev=[0x1bd8], succ=[]
    =================================
    0x1bec: v1bec = SUB v1bd8arg1, v1bd8arg0
    0x1bee: RETURNPRIVATE v1bd8arg2, v1bec

}

function 0x1bef(v1befarg0, v1befarg1, v1befarg2) private {
    Begin block 0x1bef
    prev=[], succ=[0x1bfa, 0x1c00]
    =================================
    0x1bf0: v1bf0(0x0) = CONST 
    0x1bf4: v1bf4 = GT v1befarg1, v1befarg0
    0x1bf5: v1bf5 = ISZERO v1bf4
    0x1bf6: v1bf6(0x1c00) = CONST 
    0x1bf9: JUMPI v1bf6(0x1c00), v1bf5

    Begin block 0x1bfa
    prev=[0x1bef], succ=[0x11c0c]
    =================================
    0x1bfc: v1bfc(0x11c0c) = CONST 
    0x1bff: JUMP v1bfc(0x11c0c)

    Begin block 0x11c0c
    prev=[0x1bfa], succ=[]
    =================================
    0x11c11: RETURNPRIVATE v1befarg2, v1befarg0

    Begin block 0x1c00
    prev=[0x1bef], succ=[0x11ca4]
    =================================
    0x8876: v8876(0x11ca4) = CONST 
    0x8896: JUMP v8876(0x11ca4)

    Begin block 0x11ca4
    prev=[0x1c00], succ=[]
    =================================
    0x11ca9: RETURNPRIVATE v1befarg2, v1befarg1

}

function fallback()() public {
    Begin block 0x200
    prev=[], succ=[]
    =================================
    0x201: v201(0x0) = CONST 
    0x204: REVERT v201(0x0), v201(0x0)

}

function TARGET_DIVISOR()() public {
    Begin block 0x205
    prev=[], succ=[0x20d, 0x211]
    =================================
    0x206: v206 = CALLVALUE 
    0x208: v208 = ISZERO v206
    0x209: v209(0x211) = CONST 
    0x20c: JUMPI v209(0x211), v208

    Begin block 0x20d
    prev=[0x205], succ=[]
    =================================
    0x20d: v20d(0x0) = CONST 
    0x210: REVERT v20d(0x0), v20d(0x0)

    Begin block 0x211
    prev=[0x205], succ=[0x6b3]
    =================================
    0x213: v213(0x1114c) = CONST 
    0x216: v216(0x6b3) = CONST 
    0x219: JUMP v216(0x6b3)

    Begin block 0x6b3
    prev=[0x211], succ=[0x1114c]
    =================================
    0x6b4: v6b4(0x15) = CONST 
    0x6b6: v6b6 = SLOAD v6b4(0x15)
    0x6b8: JUMP v213(0x1114c)

    Begin block 0x1114c
    prev=[0x6b3], succ=[]
    =================================
    0x1114d: v1114d(0x40) = CONST 
    0x11150: v11150 = MLOAD v1114d(0x40)
    0x11153: MSTORE v11150, v6b6
    0x11154: v11154 = MLOAD v1114d(0x40)
    0x11158: v11158 = SUB v11150, v11154
    0x11159: v11159(0x20) = CONST 
    0x1115b: v1115b = ADD v11159(0x20), v11158
    0x1115d: RETURN v11154, v1115b

}

function getMiningRewardForPool()() public {
    Begin block 0x22c
    prev=[], succ=[0x234, 0x238]
    =================================
    0x22d: v22d = CALLVALUE 
    0x22f: v22f = ISZERO v22d
    0x230: v230(0x238) = CONST 
    0x233: JUMPI v230(0x238), v22f

    Begin block 0x234
    prev=[0x22c], succ=[]
    =================================
    0x234: v234(0x0) = CONST 
    0x237: REVERT v234(0x0), v234(0x0)

    Begin block 0x238
    prev=[0x22c], succ=[0x1117d]
    =================================
    0x23a: v23a(0x1117d) = CONST 
    0x23d: v23d(0x6b9) = CONST 
    0x240: v240_0 = CALLPRIVATE v23d(0x6b9), v23a(0x1117d)

    Begin block 0x1117d
    prev=[0x238], succ=[]
    =================================
    0x1117e: v1117e(0x40) = CONST 
    0x11181: v11181 = MLOAD v1117e(0x40)
    0x11184: MSTORE v11181, v240_0
    0x11185: v11185 = MLOAD v1117e(0x40)
    0x11189: v11189 = SUB v11181, v11185
    0x1118a: v1118a(0x20) = CONST 
    0x1118c: v1118c = ADD v1118a(0x20), v11189
    0x1118e: RETURN v11185, v1118c

}

function _contract_miner()() public {
    Begin block 0x241
    prev=[], succ=[0x249, 0x24d]
    =================================
    0x242: v242 = CALLVALUE 
    0x244: v244 = ISZERO v242
    0x245: v245(0x24d) = CONST 
    0x248: JUMPI v245(0x24d), v244

    Begin block 0x249
    prev=[0x241], succ=[]
    =================================
    0x249: v249(0x0) = CONST 
    0x24c: REVERT v249(0x0), v249(0x0)

    Begin block 0x24d
    prev=[0x241], succ=[0x111ae]
    =================================
    0x24f: v24f(0x111ae) = CONST 
    0x252: v252(0x749) = CONST 
    0x255: v255_0 = CALLPRIVATE v252(0x749), v24f(0x111ae)

    Begin block 0x111ae
    prev=[0x24d], succ=[]
    =================================
    0x111af: v111af(0x40) = CONST 
    0x111b2: v111b2 = MLOAD v111af(0x40)
    0x111b3: v111b3(0x1) = CONST 
    0x111b5: v111b5(0xa0) = CONST 
    0x111b7: v111b7(0x2) = CONST 
    0x111b9: v111b9(0x10000000000000000000000000000000000000000) = EXP v111b7(0x2), v111b5(0xa0)
    0x111ba: v111ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v111b9(0x10000000000000000000000000000000000000000), v111b3(0x1)
    0x111bd: v111bd = AND v255_0, v111ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x111bf: MSTORE v111b2, v111bd
    0x111c0: v111c0 = MLOAD v111af(0x40)
    0x111c4: v111c4 = SUB v111b2, v111c0
    0x111c5: v111c5(0x20) = CONST 
    0x111c7: v111c7 = ADD v111c5(0x20), v111c4
    0x111c9: RETURN v111c0, v111c7

}

function masternodeInterface()() public {
    Begin block 0x272
    prev=[], succ=[0x27a, 0x27e]
    =================================
    0x273: v273 = CALLVALUE 
    0x275: v275 = ISZERO v273
    0x276: v276(0x27e) = CONST 
    0x279: JUMPI v276(0x27e), v275

    Begin block 0x27a
    prev=[0x272], succ=[]
    =================================
    0x27a: v27a(0x0) = CONST 
    0x27d: REVERT v27a(0x0), v27a(0x0)

    Begin block 0x27e
    prev=[0x272], succ=[0x7a8]
    =================================
    0x280: v280(0x111e9) = CONST 
    0x283: v283(0x7a8) = CONST 
    0x286: JUMP v283(0x7a8)

    Begin block 0x7a8
    prev=[0x27e], succ=[0x111e9]
    =================================
    0x7a9: v7a9(0x21) = CONST 
    0x7ab: v7ab = SLOAD v7a9(0x21)
    0x7ac: v7ac(0x1) = CONST 
    0x7ae: v7ae(0xa0) = CONST 
    0x7b0: v7b0(0x2) = CONST 
    0x7b2: v7b2(0x10000000000000000000000000000000000000000) = EXP v7b0(0x2), v7ae(0xa0)
    0x7b3: v7b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b2(0x10000000000000000000000000000000000000000), v7ac(0x1)
    0x7b4: v7b4 = AND v7b3(0xffffffffffffffffffffffffffffffffffffffff), v7ab
    0x7b6: JUMP v280(0x111e9)

    Begin block 0x111e9
    prev=[0x7a8], succ=[]
    =================================
    0x111ea: v111ea(0x40) = CONST 
    0x111ed: v111ed = MLOAD v111ea(0x40)
    0x111ee: v111ee(0x1) = CONST 
    0x111f0: v111f0(0xa0) = CONST 
    0x111f2: v111f2(0x2) = CONST 
    0x111f4: v111f4(0x10000000000000000000000000000000000000000) = EXP v111f2(0x2), v111f0(0xa0)
    0x111f5: v111f5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v111f4(0x10000000000000000000000000000000000000000), v111ee(0x1)
    0x111f8: v111f8 = AND v7b4, v111f5(0xffffffffffffffffffffffffffffffffffffffff)
    0x111fa: MSTORE v111ed, v111f8
    0x111fb: v111fb = MLOAD v111ea(0x40)
    0x111ff: v111ff = SUB v111ed, v111fb
    0x11200: v11200(0x20) = CONST 
    0x11202: v11202 = ADD v11200(0x20), v111ff
    0x11204: RETURN v111fb, v11202

}

function VoteModifierContract(address)() public {
    Begin block 0x287
    prev=[], succ=[0x28f, 0x293]
    =================================
    0x288: v288 = CALLVALUE 
    0x28a: v28a = ISZERO v288
    0x28b: v28b(0x293) = CONST 
    0x28e: JUMPI v28b(0x293), v28a

    Begin block 0x28f
    prev=[0x287], succ=[]
    =================================
    0x28f: v28f(0x0) = CONST 
    0x292: REVERT v28f(0x0), v28f(0x0)

    Begin block 0x293
    prev=[0x287], succ=[0x11224]
    =================================
    0x295: v295(0x11224) = CONST 
    0x298: v298(0x1) = CONST 
    0x29a: v29a(0xa0) = CONST 
    0x29c: v29c(0x2) = CONST 
    0x29e: v29e(0x10000000000000000000000000000000000000000) = EXP v29c(0x2), v29a(0xa0)
    0x29f: v29f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v29e(0x10000000000000000000000000000000000000000), v298(0x1)
    0x2a0: v2a0(0x4) = CONST 
    0x2a2: v2a2 = CALLDATALOAD v2a0(0x4)
    0x2a3: v2a3 = AND v2a2, v29f(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a4: v2a4(0x7b7) = CONST 
    0x2a7: CALLPRIVATE v2a4(0x7b7), v2a3, v295(0x11224)

    Begin block 0x11224
    prev=[0x293], succ=[]
    =================================
    0x11225: STOP 

}

function getMiningDifficulty()() public {
    Begin block 0x2aa
    prev=[], succ=[0x2b2, 0x2b6]
    =================================
    0x2ab: v2ab = CALLVALUE 
    0x2ad: v2ad = ISZERO v2ab
    0x2ae: v2ae(0x2b6) = CONST 
    0x2b1: JUMPI v2ae(0x2b6), v2ad

    Begin block 0x2b2
    prev=[0x2aa], succ=[]
    =================================
    0x2b2: v2b2(0x0) = CONST 
    0x2b5: REVERT v2b2(0x0), v2b2(0x0)

    Begin block 0x2b6
    prev=[0x2aa], succ=[0x11245]
    =================================
    0x2b8: v2b8(0x11245) = CONST 
    0x2bb: v2bb(0x8fe) = CONST 
    0x2be: v2be_0 = CALLPRIVATE v2bb(0x8fe), v2b8(0x11245)

    Begin block 0x11245
    prev=[0x2b6], succ=[]
    =================================
    0x11246: v11246(0x40) = CONST 
    0x11249: v11249 = MLOAD v11246(0x40)
    0x1124c: MSTORE v11249, v2be_0
    0x1124d: v1124d = MLOAD v11246(0x40)
    0x11251: v11251 = SUB v11249, v1124d
    0x11252: v11252(0x20) = CONST 
    0x11254: v11254 = ADD v11252(0x20), v11251
    0x11256: RETURN v1124d, v11254

}

function mint(uint256,bytes32)() public {
    Begin block 0x2bf
    prev=[], succ=[0x2c7, 0x2cb]
    =================================
    0x2c0: v2c0 = CALLVALUE 
    0x2c2: v2c2 = ISZERO v2c0
    0x2c3: v2c3(0x2cb) = CONST 
    0x2c6: JUMPI v2c3(0x2cb), v2c2

    Begin block 0x2c7
    prev=[0x2bf], succ=[]
    =================================
    0x2c7: v2c7(0x0) = CONST 
    0x2ca: REVERT v2c7(0x0), v2c7(0x0)

    Begin block 0x2cb
    prev=[0x2bf], succ=[0x91c]
    =================================
    0x2cd: v2cd(0x11276) = CONST 
    0x2d0: v2d0(0x4) = CONST 
    0x2d2: v2d2 = CALLDATALOAD v2d0(0x4)
    0x2d3: v2d3(0x24) = CONST 
    0x2d5: v2d5 = CALLDATALOAD v2d3(0x24)
    0x2d6: v2d6(0x91c) = CONST 
    0x2d9: JUMP v2d6(0x91c)

    Begin block 0x91c
    prev=[0x2cb], succ=[0x936, 0x99c]
    =================================
    0x91d: v91d(0x0) = CONST 
    0x920: v920(0x0) = CONST 
    0x923: v923 = GASPRICE 
    0x924: v924(0x23) = CONST 
    0x926: v926 = SLOAD v924(0x23)
    0x927: v927(0x3b9aca00) = CONST 
    0x92c: v92c = MUL v927(0x3b9aca00), v926
    0x92e: v92e = GT v923, v92c
    0x92f: v92f = ISZERO v92e
    0x930: v930 = ISZERO v92f
    0x931: v931 = ISZERO v930
    0x932: v932(0x99c) = CONST 
    0x935: JUMPI v932(0x99c), v931

    Begin block 0x936
    prev=[0x91c], succ=[]
    =================================
    0x936: v936(0x40) = CONST 
    0x939: v939 = MLOAD v936(0x40)
    0x93a: v93a(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x95c: MSTORE v939, v93a(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x95d: v95d(0x20) = CONST 
    0x95f: v95f(0x4) = CONST 
    0x962: v962 = ADD v939, v95f(0x4)
    0x963: MSTORE v962, v95d(0x20)
    0x964: v964(0x15) = CONST 
    0x966: v966(0x24) = CONST 
    0x969: v969 = ADD v939, v966(0x24)
    0x96a: MSTORE v969, v964(0x15)
    0x96b: v96b(0x4761732061626f76652067776569206c696d6974210000000000000000000000) = CONST 
    0x98c: v98c(0x44) = CONST 
    0x98f: v98f = ADD v939, v98c(0x44)
    0x990: MSTORE v98f, v96b(0x4761732061626f76652067776569206c696d6974210000000000000000000000)
    0x992: v992 = MLOAD v936(0x40)
    0x996: v996 = SUB v939, v992
    0x997: v997(0x64) = CONST 
    0x999: v999 = ADD v997(0x64), v996
    0x99b: REVERT v992, v999

    Begin block 0x99c
    prev=[0x91c], succ=[0x9c1, 0x9c5]
    =================================
    0x99d: v99d(0x21) = CONST 
    0x99f: v99f = SLOAD v99d(0x21)
    0x9a0: v9a0(0x10000000000000000000000000000000000000000) = CONST 
    0x9b7: v9b7 = DIV v99f, v9a0(0x10000000000000000000000000000000000000000)
    0x9b8: v9b8(0xff) = CONST 
    0x9ba: v9ba = AND v9b8(0xff), v9b7
    0x9bb: v9bb = ISZERO v9ba
    0x9bc: v9bc = ISZERO v9bb
    0x9bd: v9bd(0x9c5) = CONST 
    0x9c0: JUMPI v9bd(0x9c5), v9bc

    Begin block 0x9c1
    prev=[0x99c], succ=[]
    =================================
    0x9c1: v9c1(0x0) = CONST 
    0x9c4: REVERT v9c1(0x0), v9c1(0x0)

    Begin block 0x9c5
    prev=[0x99c], succ=[0x9cf]
    =================================
    0x9c6: v9c6(0x9cf) = CONST 
    0x9cb: v9cb(0x1490) = CONST 
    0x9ce: v9ce_0 = CALLPRIVATE v9cb(0x1490), v2d5, v2d2, v9c6(0x9cf)

    Begin block 0x9cf
    prev=[0x9c5], succ=[0xa1f, 0xa23]
    =================================
    0x9d1: v9d1(0x21) = CONST 
    0x9d3: v9d3(0x0) = CONST 
    0x9d6: v9d6 = SLOAD v9d1(0x21)
    0x9d8: v9d8(0x100) = CONST 
    0x9db: v9db(0x1) = EXP v9d8(0x100), v9d3(0x0)
    0x9dd: v9dd = DIV v9d6, v9db(0x1)
    0x9de: v9de(0x1) = CONST 
    0x9e0: v9e0(0xa0) = CONST 
    0x9e2: v9e2(0x2) = CONST 
    0x9e4: v9e4(0x10000000000000000000000000000000000000000) = EXP v9e2(0x2), v9e0(0xa0)
    0x9e5: v9e5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9e4(0x10000000000000000000000000000000000000000), v9de(0x1)
    0x9e6: v9e6 = AND v9e5(0xffffffffffffffffffffffffffffffffffffffff), v9dd
    0x9e7: v9e7(0x1) = CONST 
    0x9e9: v9e9(0xa0) = CONST 
    0x9eb: v9eb(0x2) = CONST 
    0x9ed: v9ed(0x10000000000000000000000000000000000000000) = EXP v9eb(0x2), v9e9(0xa0)
    0x9ee: v9ee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9ed(0x10000000000000000000000000000000000000000), v9e7(0x1)
    0x9ef: v9ef = AND v9ee(0xffffffffffffffffffffffffffffffffffffffff), v9e6
    0x9f0: v9f0(0xa042d43e) = CONST 
    0x9f5: v9f5(0x40) = CONST 
    0x9f7: v9f7 = MLOAD v9f5(0x40)
    0x9f9: v9f9(0xffffffff) = CONST 
    0x9fe: v9fe(0xa042d43e) = AND v9f9(0xffffffff), v9f0(0xa042d43e)
    0x9ff: v9ff(0xe0) = CONST 
    0xa01: va01(0x2) = CONST 
    0xa03: va03(0x100000000000000000000000000000000000000000000000000000000) = EXP va01(0x2), v9ff(0xe0)
    0xa04: va04(0xa042d43e00000000000000000000000000000000000000000000000000000000) = MUL va03(0x100000000000000000000000000000000000000000000000000000000), v9fe(0xa042d43e)
    0xa06: MSTORE v9f7, va04(0xa042d43e00000000000000000000000000000000000000000000000000000000)
    0xa07: va07(0x4) = CONST 
    0xa09: va09 = ADD va07(0x4), v9f7
    0xa0a: va0a(0x0) = CONST 
    0xa0c: va0c(0x40) = CONST 
    0xa0e: va0e = MLOAD va0c(0x40)
    0xa11: va11 = SUB va09, va0e
    0xa13: va13(0x0) = CONST 
    0xa17: va17 = EXTCODESIZE v9ef
    0xa18: va18 = ISZERO va17
    0xa1a: va1a = ISZERO va18
    0xa1b: va1b(0xa23) = CONST 
    0xa1e: JUMPI va1b(0xa23), va1a

    Begin block 0xa1f
    prev=[0x9cf], succ=[]
    =================================
    0xa1f: va1f(0x0) = CONST 
    0xa22: REVERT va1f(0x0), va1f(0x0)

    Begin block 0xa23
    prev=[0x9cf], succ=[0xa2e, 0xa37]
    =================================
    0xa25: va25 = GAS 
    0xa26: va26 = CALL va25, v9ef, va13(0x0), va0e, va11, va0e, va0a(0x0)
    0xa27: va27 = ISZERO va26
    0xa29: va29 = ISZERO va27
    0xa2a: va2a(0xa37) = CONST 
    0xa2d: JUMPI va2a(0xa37), va29

    Begin block 0xa2e
    prev=[0xa23], succ=[]
    =================================
    0xa2e: va2e = RETURNDATASIZE 
    0xa2f: va2f(0x0) = CONST 
    0xa32: RETURNDATACOPY va2f(0x0), va2f(0x0), va2e
    0xa33: va33 = RETURNDATASIZE 
    0xa34: va34(0x0) = CONST 
    0xa36: REVERT va34(0x0), va33

    Begin block 0xa37
    prev=[0xa23], succ=[0xa43]
    =================================
    0xa3c: va3c(0xa43) = CONST 
    0xa3f: va3f(0x1500) = CONST 
    0xa42: va42_0 = CALLPRIVATE va3f(0x1500), va3c(0xa43)

    Begin block 0xa43
    prev=[0xa37], succ=[0xa4d]
    =================================
    0xa46: va46(0xa4d) = CONST 
    0xa49: va49(0x160f) = CONST 
    0xa4c: va4c_0 = CALLPRIVATE va49(0x160f), va46(0xa4d)

    Begin block 0xa4d
    prev=[0xa43], succ=[0xa5f]
    =================================
    0xa50: va50(0xa5f) = CONST 
    0xa55: va55(0xffffffff) = CONST 
    0xa5a: va5a(0x191c) = CONST 
    0xa5d: va5d(0x191c) = AND va5a(0x191c), va55(0xffffffff)
    0xa5e: va5e_0 = CALLPRIVATE va5d(0x191c), va4c_0, va42_0, va50(0xa5f)

    Begin block 0xa5f
    prev=[0xa4d], succ=[0x1935]
    =================================
    0xa60: va60(0x1b) = CONST 
    0xa63: va63 = SLOAD va60(0x1b)
    0xa66: va66 = ADD va5e_0, va63
    0xa68: SSTORE va60(0x1b), va66
    0xa69: va69(0xa71) = CONST 
    0xa6d: va6d(0x1935) = CONST 
    0xa70: JUMP va6d(0x1935)

    Begin block 0x1935
    prev=[0xa5f], succ=[0x1945]
    =================================
    0x1936: v1936(0x0) = CONST 
    0x1938: v1938(0x11) = CONST 
    0x193a: v193a = SLOAD v1938(0x11)
    0x193b: v193b(0x1954) = CONST 
    0x193e: v193e(0x1945) = CONST 
    0x1941: v1941(0xf43) = CONST 
    0x1944: v1944_0 = CALLPRIVATE v1941(0xf43), v193e(0x1945)

    Begin block 0x1945
    prev=[0x1935], succ=[0x1954]
    =================================
    0x1946: v1946(0x1b) = CONST 
    0x1948: v1948 = SLOAD v1946(0x1b)
    0x194a: v194a(0xffffffff) = CONST 
    0x194f: v194f(0x191c) = CONST 
    0x1952: v1952(0x191c) = AND v194f(0x191c), v194a(0xffffffff)
    0x1953: v1953_0 = CALLPRIVATE v1952(0x191c), v1944_0, v1948, v193b(0x1954)

    Begin block 0x1954
    prev=[0x1945], succ=[0x195c, 0x1964]
    =================================
    0x1955: v1955 = GT v1953_0, v193a
    0x1957: v1957 = ISZERO v1955
    0x1958: v1958(0x1964) = CONST 
    0x195b: JUMPI v1958(0x1964), v1957

    Begin block 0x195c
    prev=[0x1954], succ=[0x1964]
    =================================
    0x195d: v195d(0x12) = CONST 
    0x195f: v195f = SLOAD v195d(0x12)
    0x1960: v1960(0x10) = CONST 
    0x1962: v1962 = SLOAD v1960(0x10)
    0x1963: v1963 = LT v1962, v195f
    0x5676: v5676(0x1964) = CONST 
    0x5696: JUMP v5676(0x1964)

    Begin block 0x1964
    prev=[0x1954, 0x195c], succ=[0x196a, 0x1973]
    =================================
    0x1964_0x0: v1964_0 = PHI v1955, v1963
    0x1965: v1965 = ISZERO v1964_0
    0x1966: v1966(0x1973) = CONST 
    0x1969: JUMPI v1966(0x1973), v1965

    Begin block 0x196a
    prev=[0x1964], succ=[0x1973]
    =================================
    0x196a: v196a(0x10) = CONST 
    0x196d: v196d = SLOAD v196a(0x10)
    0x196e: v196e(0x1) = CONST 
    0x1970: v1970 = ADD v196e(0x1), v196d
    0x1972: SSTORE v196a(0x10), v1970
    0x6076: v6076(0x1973) = CONST 
    0x6096: JUMP v6076(0x1973)

    Begin block 0x1973
    prev=[0x1964, 0x196a], succ=[0x198e]
    =================================
    0x1974: v1974(0x10) = CONST 
    0x1976: v1976 = SLOAD v1974(0x10)
    0x1977: v1977(0x9) = CONST 
    0x1979: v1979 = SLOAD v1977(0x9)
    0x197a: v197a(0x198e) = CONST 
    0x197e: v197e(0x1) = CONST 
    0x1980: v1980 = ADD v197e(0x1), v1976
    0x1981: v1981(0x2) = CONST 
    0x1983: v1983 = EXP v1981(0x2), v1980
    0x1984: v1984(0xffffffff) = CONST 
    0x1989: v1989(0x1468) = CONST 
    0x198c: v198c(0x1468) = AND v1989(0x1468), v1984(0xffffffff)
    0x198d: v198d_0 = CALLPRIVATE v198c(0x1468), v1983, v1979, v197a(0x198e)

    Begin block 0x198e
    prev=[0x1973], succ=[0x19a9]
    =================================
    0x198f: v198f(0x9) = CONST 
    0x1991: v1991 = SLOAD v198f(0x9)
    0x1992: v1992 = SUB v1991, v198d_0
    0x1993: v1993(0x11) = CONST 
    0x1995: SSTORE v1993(0x11), v1992
    0x1996: v1996(0xb) = CONST 
    0x1998: v1998 = SLOAD v1996(0xb)
    0x1999: v1999(0x19a9) = CONST 
    0x199d: v199d(0x1) = CONST 
    0x199f: v199f(0xffffffff) = CONST 
    0x19a4: v19a4(0x191c) = CONST 
    0x19a7: v19a7(0x191c) = AND v19a4(0x191c), v199f(0xffffffff)
    0x19a8: v19a8_0 = CALLPRIVATE v19a7(0x191c), v199d(0x1), v1998, v1999(0x19a9)

    Begin block 0x19a9
    prev=[0x198e], succ=[0xa71]
    =================================
    0x19aa: v19aa(0xb) = CONST 
    0x19ae: SSTORE v19aa(0xb), v19a8_0
    0x19af: v19af = NUMBER 
    0x19b0: v19b0(0x0) = CONST 
    0x19b2: v19b2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v19b0(0x0)
    0x19b3: v19b3 = ADD v19b2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v19af
    0x19b4: v19b4 = BLOCKHASH v19b3
    0x19b5: v19b5(0x19) = CONST 
    0x19b7: SSTORE v19b5(0x19), v19b4
    0x19bc: JUMP va69(0xa71)

    Begin block 0xa71
    prev=[0x19a9], succ=[0xa7b]
    =================================
    0xa74: va74(0xa7b) = CONST 
    0xa77: va77(0x19bd) = CONST 
    0xa7a: va7a_0 = CALLPRIVATE va77(0x19bd), va74(0xa7b)

    Begin block 0xa7b
    prev=[0xa71], succ=[0x11276]
    =================================
    0xa7d: va7d(0x40) = CONST 
    0xa80: va80 = MLOAD va7d(0x40)
    0xa81: va81(0x80) = CONST 
    0xa84: va84 = ADD va80, va81(0x80)
    0xa86: MSTORE va7d(0x40), va84
    0xa87: va87 = CALLER 
    0xa8a: MSTORE va80, va87
    0xa8b: va8b(0x20) = CONST 
    0xa8f: va8f = ADD va80, va8b(0x20)
    0xa92: MSTORE va8f, va42_0
    0xa93: va93 = NUMBER 
    0xa96: va96 = ADD va7d(0x40), va80
    0xa99: MSTORE va96, va93
    0xa9a: va9a = TIMESTAMP 
    0xa9b: va9b(0x60) = CONST 
    0xa9f: va9f = ADD va9b(0x60), va80
    0xaa2: MSTORE va9f, va9a
    0xaa3: vaa3(0x1c) = CONST 
    0xaa6: vaa6 = SLOAD vaa3(0x1c)
    0xaa7: vaa7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabc: vabc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vaa7(0xffffffffffffffffffffffffffffffffffffffff)
    0xabd: vabd = AND vabc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vaa6
    0xabf: vabf = OR va87, vabd
    0xac1: SSTORE vaa3(0x1c), vabf
    0xac2: vac2(0x1d) = CONST 
    0xac6: SSTORE vac2(0x1d), va42_0
    0xac7: vac7(0x1e) = CONST 
    0xacc: SSTORE vac7(0x1e), va93
    0xacd: vacd(0x1f) = CONST 
    0xacf: SSTORE vacd(0x1f), va9a
    0xad0: vad0(0x19) = CONST 
    0xad2: vad2 = SLOAD vad0(0x19)
    0xad4: vad4 = MLOAD va7d(0x40)
    0xad7: MSTORE vad4, va42_0
    0xada: vada = ADD vad4, va8b(0x20)
    0xadd: MSTORE vada, v19a8_0
    0xae0: vae0 = ADD va7d(0x40), vad4
    0xae1: MSTORE vae0, vad2
    0xae3: vae3 = MLOAD va7d(0x40)
    0xae6: vae6(0xcf6fbb9dcea7d07263ab4f5c3a92f53af33dffc421d9d121e1c74b307e68189d) = CONST 
    0xb0b: vb0b = SUB vad4, vae3
    0xb0c: vb0c = ADD vb0b, va9b(0x60)
    0xb0e: LOG2 vae3, vb0c, vae6(0xcf6fbb9dcea7d07263ab4f5c3a92f53af33dffc421d9d121e1c74b307e68189d), va87
    0xb10: vb10(0x1) = CONST 
    0xb1a: JUMP v2cd(0x11276)

    Begin block 0x11276
    prev=[0xa7b], succ=[]
    =================================
    0x11277: v11277(0x40) = CONST 
    0x1127a: v1127a = MLOAD v11277(0x40)
    0x1127c: v1127c = ISZERO vb10(0x1)
    0x1127d: v1127d = ISZERO v1127c
    0x1127f: MSTORE v1127a, v1127d
    0x11280: v11280 = MLOAD v11277(0x40)
    0x11284: v11284 = SUB v1127a, v11280
    0x11285: v11285(0x20) = CONST 
    0x11287: v11287 = ADD v11285(0x20), v11284
    0x11289: RETURN v11280, v11287

}

function totalSupply()() public {
    Begin block 0x2ee
    prev=[], succ=[0x2f6, 0x2fa]
    =================================
    0x2ef: v2ef = CALLVALUE 
    0x2f1: v2f1 = ISZERO v2ef
    0x2f2: v2f2(0x2fa) = CONST 
    0x2f5: JUMPI v2f2(0x2fa), v2f1

    Begin block 0x2f6
    prev=[0x2ee], succ=[]
    =================================
    0x2f6: v2f6(0x0) = CONST 
    0x2f9: REVERT v2f6(0x0), v2f6(0x0)

    Begin block 0x2fa
    prev=[0x2ee], succ=[0xb1b]
    =================================
    0x2fc: v2fc(0x112a9) = CONST 
    0x2ff: v2ff(0xb1b) = CONST 
    0x302: JUMP v2ff(0xb1b)

    Begin block 0xb1b
    prev=[0x2fa], succ=[0x112a9]
    =================================
    0xb1c: vb1c(0x9) = CONST 
    0xb1e: vb1e = SLOAD vb1c(0x9)
    0xb20: JUMP v2fc(0x112a9)

    Begin block 0x112a9
    prev=[0xb1b], succ=[]
    =================================
    0x112aa: v112aa(0x40) = CONST 
    0x112ad: v112ad = MLOAD v112aa(0x40)
    0x112b0: MSTORE v112ad, vb1e
    0x112b1: v112b1 = MLOAD v112aa(0x40)
    0x112b5: v112b5 = SUB v112ad, v112b1
    0x112b6: v112b6(0x20) = CONST 
    0x112b8: v112b8 = ADD v112b6(0x20), v112b5
    0x112ba: RETURN v112b1, v112b8

}

function difficulty()() public {
    Begin block 0x303
    prev=[], succ=[0x30b, 0x30f]
    =================================
    0x304: v304 = CALLVALUE 
    0x306: v306 = ISZERO v304
    0x307: v307(0x30f) = CONST 
    0x30a: JUMPI v307(0x30f), v306

    Begin block 0x30b
    prev=[0x303], succ=[]
    =================================
    0x30b: v30b(0x0) = CONST 
    0x30e: REVERT v30b(0x0), v30b(0x0)

    Begin block 0x30f
    prev=[0x303], succ=[0xb21]
    =================================
    0x311: v311(0x112da) = CONST 
    0x314: v314(0xb21) = CONST 
    0x317: JUMP v314(0xb21)

    Begin block 0xb21
    prev=[0x30f], succ=[0x112da]
    =================================
    0xb22: vb22(0x1a) = CONST 
    0xb24: vb24 = SLOAD vb22(0x1a)
    0xb26: JUMP v311(0x112da)

    Begin block 0x112da
    prev=[0xb21], succ=[]
    =================================
    0x112db: v112db(0x40) = CONST 
    0x112de: v112de = MLOAD v112db(0x40)
    0x112e1: MSTORE v112de, vb24
    0x112e2: v112e2 = MLOAD v112db(0x40)
    0x112e6: v112e6 = SUB v112de, v112e2
    0x112e7: v112e7(0x20) = CONST 
    0x112e9: v112e9 = ADD v112e7(0x20), v112e6
    0x112eb: RETURN v112e2, v112e9

}

function MAX_ADJUSTMENT_PERCENT()() public {
    Begin block 0x318
    prev=[], succ=[0x320, 0x324]
    =================================
    0x319: v319 = CALLVALUE 
    0x31b: v31b = ISZERO v319
    0x31c: v31c(0x324) = CONST 
    0x31f: JUMPI v31c(0x324), v31b

    Begin block 0x320
    prev=[0x318], succ=[]
    =================================
    0x320: v320(0x0) = CONST 
    0x323: REVERT v320(0x0), v320(0x0)

    Begin block 0x324
    prev=[0x318], succ=[0xb27]
    =================================
    0x326: v326(0x1130b) = CONST 
    0x329: v329(0xb27) = CONST 
    0x32c: JUMP v329(0xb27)

    Begin block 0xb27
    prev=[0x324], succ=[0x1130b]
    =================================
    0xb28: vb28(0x14) = CONST 
    0xb2a: vb2a = SLOAD vb28(0x14)
    0xb2c: JUMP v326(0x1130b)

    Begin block 0x1130b
    prev=[0xb27], succ=[]
    =================================
    0x1130c: v1130c(0x40) = CONST 
    0x1130f: v1130f = MLOAD v1130c(0x40)
    0x11312: MSTORE v1130f, vb2a
    0x11313: v11313 = MLOAD v1130c(0x40)
    0x11317: v11317 = SUB v1130f, v11313
    0x11318: v11318(0x20) = CONST 
    0x1131a: v1131a = ADD v11318(0x20), v11317
    0x1131c: RETURN v11313, v1131a

}

function setModifierContract(address)() public {
    Begin block 0x32d
    prev=[], succ=[0x335, 0x339]
    =================================
    0x32e: v32e = CALLVALUE 
    0x330: v330 = ISZERO v32e
    0x331: v331(0x339) = CONST 
    0x334: JUMPI v331(0x339), v330

    Begin block 0x335
    prev=[0x32d], succ=[]
    =================================
    0x335: v335(0x0) = CONST 
    0x338: REVERT v335(0x0), v335(0x0)

    Begin block 0x339
    prev=[0x32d], succ=[0x1133c]
    =================================
    0x33b: v33b(0x1133c) = CONST 
    0x33e: v33e(0x1) = CONST 
    0x340: v340(0xa0) = CONST 
    0x342: v342(0x2) = CONST 
    0x344: v344(0x10000000000000000000000000000000000000000) = EXP v342(0x2), v340(0xa0)
    0x345: v345(0xffffffffffffffffffffffffffffffffffffffff) = SUB v344(0x10000000000000000000000000000000000000000), v33e(0x1)
    0x346: v346(0x4) = CONST 
    0x348: v348 = CALLDATALOAD v346(0x4)
    0x349: v349 = AND v348, v345(0xffffffffffffffffffffffffffffffffffffffff)
    0x34a: v34a(0xb2d) = CONST 
    0x34d: CALLPRIVATE v34a(0xb2d), v349, v33b(0x1133c)

    Begin block 0x1133c
    prev=[0x339], succ=[]
    =================================
    0x1133d: STOP 

}

function getDataFromContract(address)() public {
    Begin block 0x34e
    prev=[], succ=[0x356, 0x35a]
    =================================
    0x34f: v34f = CALLVALUE 
    0x351: v351 = ISZERO v34f
    0x352: v352(0x35a) = CONST 
    0x355: JUMPI v352(0x35a), v351

    Begin block 0x356
    prev=[0x34e], succ=[]
    =================================
    0x356: v356(0x0) = CONST 
    0x359: REVERT v356(0x0), v356(0x0)

    Begin block 0x35a
    prev=[0x34e], succ=[0xb58]
    =================================
    0x35c: v35c(0x1135d) = CONST 
    0x35f: v35f(0x1) = CONST 
    0x361: v361(0xa0) = CONST 
    0x363: v363(0x2) = CONST 
    0x365: v365(0x10000000000000000000000000000000000000000) = EXP v363(0x2), v361(0xa0)
    0x366: v366(0xffffffffffffffffffffffffffffffffffffffff) = SUB v365(0x10000000000000000000000000000000000000000), v35f(0x1)
    0x367: v367(0x4) = CONST 
    0x369: v369 = CALLDATALOAD v367(0x4)
    0x36a: v36a = AND v369, v366(0xffffffffffffffffffffffffffffffffffffffff)
    0x36b: v36b(0xb58) = CONST 
    0x36e: JUMP v36b(0xb58)

    Begin block 0xb58
    prev=[0x35a], succ=[0xb6c, 0xb70]
    =================================
    0xb59: vb59(0x0) = CONST 
    0xb5c: vb5c = SLOAD vb59(0x0)
    0xb5d: vb5d(0x1) = CONST 
    0xb5f: vb5f(0xa0) = CONST 
    0xb61: vb61(0x2) = CONST 
    0xb63: vb63(0x10000000000000000000000000000000000000000) = EXP vb61(0x2), vb5f(0xa0)
    0xb64: vb64(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb63(0x10000000000000000000000000000000000000000), vb5d(0x1)
    0xb65: vb65 = AND vb64(0xffffffffffffffffffffffffffffffffffffffff), vb5c
    0xb66: vb66 = CALLER 
    0xb67: vb67 = EQ vb66, vb65
    0xb68: vb68(0xb70) = CONST 
    0xb6b: JUMPI vb68(0xb70), vb67

    Begin block 0xb6c
    prev=[0xb58], succ=[]
    =================================
    0xb6c: vb6c(0x0) = CONST 
    0xb6f: REVERT vb6c(0x0), vb6c(0x0)

    Begin block 0xb70
    prev=[0xb58], succ=[0xb94, 0xb98]
    =================================
    0xb71: vb71(0x21) = CONST 
    0xb73: vb73 = SLOAD vb71(0x21)
    0xb74: vb74(0x10000000000000000000000000000000000000000) = CONST 
    0xb8b: vb8b = DIV vb73, vb74(0x10000000000000000000000000000000000000000)
    0xb8c: vb8c(0xff) = CONST 
    0xb8e: vb8e = AND vb8c(0xff), vb8b
    0xb8f: vb8f = ISZERO vb8e
    0xb90: vb90(0xb98) = CONST 
    0xb93: JUMPI vb90(0xb98), vb8f

    Begin block 0xb94
    prev=[0xb70], succ=[]
    =================================
    0xb94: vb94(0x0) = CONST 
    0xb97: REVERT vb94(0x0), vb94(0x0)

    Begin block 0xb98
    prev=[0xb70], succ=[0xba0]
    =================================
    0xb99: vb99(0xba0) = CONST 
    0xb9c: vb9c(0x12e6) = CONST 
    0xb9f: vb9f_0 = CALLPRIVATE vb9c(0x12e6), vb99(0xba0)

    Begin block 0xba0
    prev=[0xb98], succ=[0xbb0, 0xbb4]
    =================================
    0xba1: vba1(0x1) = CONST 
    0xba3: vba3(0xa0) = CONST 
    0xba5: vba5(0x2) = CONST 
    0xba7: vba7(0x10000000000000000000000000000000000000000) = EXP vba5(0x2), vba3(0xa0)
    0xba8: vba8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vba7(0x10000000000000000000000000000000000000000), vba1(0x1)
    0xba9: vba9 = AND vba8(0xffffffffffffffffffffffffffffffffffffffff), vb9f_0
    0xbaa: vbaa = ISZERO vba9
    0xbab: vbab = ISZERO vbaa
    0xbac: vbac(0xbb4) = CONST 
    0xbaf: JUMPI vbac(0xbb4), vbab

    Begin block 0xbb0
    prev=[0xba0], succ=[]
    =================================
    0xbb0: vbb0(0x0) = CONST 
    0xbb3: REVERT vbb0(0x0), vbb0(0x0)

    Begin block 0xbb4
    prev=[0xba0], succ=[0xbbc]
    =================================
    0xbb5: vbb5(0xbbc) = CONST 
    0xbb8: vbb8(0x1281) = CONST 
    0xbbb: vbbb_0 = CALLPRIVATE vbb8(0x1281), vbb5(0xbbc)

    Begin block 0xbbc
    prev=[0xbb4], succ=[0xbcc, 0xbd0]
    =================================
    0xbbd: vbbd(0x1) = CONST 
    0xbbf: vbbf(0xa0) = CONST 
    0xbc1: vbc1(0x2) = CONST 
    0xbc3: vbc3(0x10000000000000000000000000000000000000000) = EXP vbc1(0x2), vbbf(0xa0)
    0xbc4: vbc4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbc3(0x10000000000000000000000000000000000000000), vbbd(0x1)
    0xbc5: vbc5 = AND vbc4(0xffffffffffffffffffffffffffffffffffffffff), vbbb_0
    0xbc6: vbc6 = ISZERO vbc5
    0xbc7: vbc7 = ISZERO vbc6
    0xbc8: vbc8(0xbd0) = CONST 
    0xbcb: JUMPI vbc8(0xbd0), vbc7

    Begin block 0xbcc
    prev=[0xbbc], succ=[]
    =================================
    0xbcc: vbcc(0x0) = CONST 
    0xbcf: REVERT vbcc(0x0), vbcc(0x0)

    Begin block 0xbd0
    prev=[0xbbc], succ=[0xc0d, 0xc11]
    =================================
    0xbd5: vbd5(0x1) = CONST 
    0xbd7: vbd7(0xa0) = CONST 
    0xbd9: vbd9(0x2) = CONST 
    0xbdb: vbdb(0x10000000000000000000000000000000000000000) = EXP vbd9(0x2), vbd7(0xa0)
    0xbdc: vbdc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbdb(0x10000000000000000000000000000000000000000), vbd5(0x1)
    0xbdd: vbdd = AND vbdc(0xffffffffffffffffffffffffffffffffffffffff), v36a
    0xbde: vbde(0x19cae462) = CONST 
    0xbe3: vbe3(0x40) = CONST 
    0xbe5: vbe5 = MLOAD vbe3(0x40)
    0xbe7: vbe7(0xffffffff) = CONST 
    0xbec: vbec(0x19cae462) = AND vbe7(0xffffffff), vbde(0x19cae462)
    0xbed: vbed(0xe0) = CONST 
    0xbef: vbef(0x2) = CONST 
    0xbf1: vbf1(0x100000000000000000000000000000000000000000000000000000000) = EXP vbef(0x2), vbed(0xe0)
    0xbf2: vbf2(0x19cae46200000000000000000000000000000000000000000000000000000000) = MUL vbf1(0x100000000000000000000000000000000000000000000000000000000), vbec(0x19cae462)
    0xbf4: MSTORE vbe5, vbf2(0x19cae46200000000000000000000000000000000000000000000000000000000)
    0xbf5: vbf5(0x4) = CONST 
    0xbf7: vbf7 = ADD vbf5(0x4), vbe5
    0xbf8: vbf8(0x20) = CONST 
    0xbfa: vbfa(0x40) = CONST 
    0xbfc: vbfc = MLOAD vbfa(0x40)
    0xbff: vbff = SUB vbf7, vbfc
    0xc01: vc01(0x0) = CONST 
    0xc05: vc05 = EXTCODESIZE vbdd
    0xc06: vc06 = ISZERO vc05
    0xc08: vc08 = ISZERO vc06
    0xc09: vc09(0xc11) = CONST 
    0xc0c: JUMPI vc09(0xc11), vc08

    Begin block 0xc0d
    prev=[0xbd0], succ=[]
    =================================
    0xc0d: vc0d(0x0) = CONST 
    0xc10: REVERT vc0d(0x0), vc0d(0x0)

    Begin block 0xc11
    prev=[0xbd0], succ=[0xc1c, 0xc25]
    =================================
    0xc13: vc13 = GAS 
    0xc14: vc14 = CALL vc13, vbdd, vc01(0x0), vbfc, vbff, vbfc, vbf8(0x20)
    0xc15: vc15 = ISZERO vc14
    0xc17: vc17 = ISZERO vc15
    0xc18: vc18(0xc25) = CONST 
    0xc1b: JUMPI vc18(0xc25), vc17

    Begin block 0xc1c
    prev=[0xc11], succ=[]
    =================================
    0xc1c: vc1c = RETURNDATASIZE 
    0xc1d: vc1d(0x0) = CONST 
    0xc20: RETURNDATACOPY vc1d(0x0), vc1d(0x0), vc1c
    0xc21: vc21 = RETURNDATASIZE 
    0xc22: vc22(0x0) = CONST 
    0xc24: REVERT vc22(0x0), vc21

    Begin block 0xc25
    prev=[0xc11], succ=[0xc37, 0xc3b]
    =================================
    0xc2a: vc2a(0x40) = CONST 
    0xc2c: vc2c = MLOAD vc2a(0x40)
    0xc2d: vc2d = RETURNDATASIZE 
    0xc2e: vc2e(0x20) = CONST 
    0xc31: vc31 = LT vc2d, vc2e(0x20)
    0xc32: vc32 = ISZERO vc31
    0xc33: vc33(0xc3b) = CONST 
    0xc36: JUMPI vc33(0xc3b), vc32

    Begin block 0xc37
    prev=[0xc25], succ=[]
    =================================
    0xc37: vc37(0x0) = CONST 
    0xc3a: REVERT vc37(0x0), vc37(0x0)

    Begin block 0xc3b
    prev=[0xc25], succ=[0xc97, 0xc9b]
    =================================
    0xc3d: vc3d = MLOAD vc2c
    0xc3e: vc3e(0x1a) = CONST 
    0xc40: SSTORE vc3e(0x1a), vc3d
    0xc41: vc41(0x40) = CONST 
    0xc44: vc44 = MLOAD vc41(0x40)
    0xc45: vc45(0x2d38bf7a00000000000000000000000000000000000000000000000000000000) = CONST 
    0xc67: MSTORE vc44, vc45(0x2d38bf7a00000000000000000000000000000000000000000000000000000000)
    0xc69: vc69 = MLOAD vc41(0x40)
    0xc6a: vc6a(0x1) = CONST 
    0xc6c: vc6c(0xa0) = CONST 
    0xc6e: vc6e(0x2) = CONST 
    0xc70: vc70(0x10000000000000000000000000000000000000000) = EXP vc6e(0x2), vc6c(0xa0)
    0xc71: vc71(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc70(0x10000000000000000000000000000000000000000), vc6a(0x1)
    0xc73: vc73 = AND v36a, vc71(0xffffffffffffffffffffffffffffffffffffffff)
    0xc75: vc75(0x2d38bf7a) = CONST 
    0xc7b: vc7b(0x4) = CONST 
    0xc7f: vc7f = ADD vc44, vc7b(0x4)
    0xc81: vc81(0x20) = CONST 
    0xc88: vc88 = SUB vc44, vc69
    0xc89: vc89 = ADD vc88, vc7b(0x4)
    0xc8b: vc8b(0x0) = CONST 
    0xc8f: vc8f = EXTCODESIZE vc73
    0xc90: vc90 = ISZERO vc8f
    0xc92: vc92 = ISZERO vc90
    0xc93: vc93(0xc9b) = CONST 
    0xc96: JUMPI vc93(0xc9b), vc92

    Begin block 0xc97
    prev=[0xc3b], succ=[]
    =================================
    0xc97: vc97(0x0) = CONST 
    0xc9a: REVERT vc97(0x0), vc97(0x0)

    Begin block 0xc9b
    prev=[0xc3b], succ=[0xca6, 0xcaf]
    =================================
    0xc9d: vc9d = GAS 
    0xc9e: vc9e = CALL vc9d, vc73, vc8b(0x0), vc69, vc89, vc69, vc81(0x20)
    0xc9f: vc9f = ISZERO vc9e
    0xca1: vca1 = ISZERO vc9f
    0xca2: vca2(0xcaf) = CONST 
    0xca5: JUMPI vca2(0xcaf), vca1

    Begin block 0xca6
    prev=[0xc9b], succ=[]
    =================================
    0xca6: vca6 = RETURNDATASIZE 
    0xca7: vca7(0x0) = CONST 
    0xcaa: RETURNDATACOPY vca7(0x0), vca7(0x0), vca6
    0xcab: vcab = RETURNDATASIZE 
    0xcac: vcac(0x0) = CONST 
    0xcae: REVERT vcac(0x0), vcab

    Begin block 0xcaf
    prev=[0xc9b], succ=[0xcc1, 0xcc5]
    =================================
    0xcb4: vcb4(0x40) = CONST 
    0xcb6: vcb6 = MLOAD vcb4(0x40)
    0xcb7: vcb7 = RETURNDATASIZE 
    0xcb8: vcb8(0x20) = CONST 
    0xcbb: vcbb = LT vcb7, vcb8(0x20)
    0xcbc: vcbc = ISZERO vcbb
    0xcbd: vcbd(0xcc5) = CONST 
    0xcc0: JUMPI vcbd(0xcc5), vcbc

    Begin block 0xcc1
    prev=[0xcaf], succ=[]
    =================================
    0xcc1: vcc1(0x0) = CONST 
    0xcc4: REVERT vcc1(0x0), vcc1(0x0)

    Begin block 0xcc5
    prev=[0xcaf], succ=[0xd21, 0xd25]
    =================================
    0xcc7: vcc7 = MLOAD vcb6
    0xcc8: vcc8(0x10) = CONST 
    0xcca: SSTORE vcc8(0x10), vcc7
    0xccb: vccb(0x40) = CONST 
    0xcce: vcce = MLOAD vccb(0x40)
    0xccf: vccf(0x3426e5f500000000000000000000000000000000000000000000000000000000) = CONST 
    0xcf1: MSTORE vcce, vccf(0x3426e5f500000000000000000000000000000000000000000000000000000000)
    0xcf3: vcf3 = MLOAD vccb(0x40)
    0xcf4: vcf4(0x1) = CONST 
    0xcf6: vcf6(0xa0) = CONST 
    0xcf8: vcf8(0x2) = CONST 
    0xcfa: vcfa(0x10000000000000000000000000000000000000000) = EXP vcf8(0x2), vcf6(0xa0)
    0xcfb: vcfb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcfa(0x10000000000000000000000000000000000000000), vcf4(0x1)
    0xcfd: vcfd = AND v36a, vcfb(0xffffffffffffffffffffffffffffffffffffffff)
    0xcff: vcff(0x3426e5f5) = CONST 
    0xd05: vd05(0x4) = CONST 
    0xd09: vd09 = ADD vcce, vd05(0x4)
    0xd0b: vd0b(0x20) = CONST 
    0xd12: vd12 = SUB vcce, vcf3
    0xd13: vd13 = ADD vd12, vd05(0x4)
    0xd15: vd15(0x0) = CONST 
    0xd19: vd19 = EXTCODESIZE vcfd
    0xd1a: vd1a = ISZERO vd19
    0xd1c: vd1c = ISZERO vd1a
    0xd1d: vd1d(0xd25) = CONST 
    0xd20: JUMPI vd1d(0xd25), vd1c

    Begin block 0xd21
    prev=[0xcc5], succ=[]
    =================================
    0xd21: vd21(0x0) = CONST 
    0xd24: REVERT vd21(0x0), vd21(0x0)

    Begin block 0xd25
    prev=[0xcc5], succ=[0xd30, 0xd39]
    =================================
    0xd27: vd27 = GAS 
    0xd28: vd28 = CALL vd27, vcfd, vd15(0x0), vcf3, vd13, vcf3, vd0b(0x20)
    0xd29: vd29 = ISZERO vd28
    0xd2b: vd2b = ISZERO vd29
    0xd2c: vd2c(0xd39) = CONST 
    0xd2f: JUMPI vd2c(0xd39), vd2b

    Begin block 0xd30
    prev=[0xd25], succ=[]
    =================================
    0xd30: vd30 = RETURNDATASIZE 
    0xd31: vd31(0x0) = CONST 
    0xd34: RETURNDATACOPY vd31(0x0), vd31(0x0), vd30
    0xd35: vd35 = RETURNDATASIZE 
    0xd36: vd36(0x0) = CONST 
    0xd38: REVERT vd36(0x0), vd35

    Begin block 0xd39
    prev=[0xd25], succ=[0xd4b, 0xd4f]
    =================================
    0xd3e: vd3e(0x40) = CONST 
    0xd40: vd40 = MLOAD vd3e(0x40)
    0xd41: vd41 = RETURNDATASIZE 
    0xd42: vd42(0x20) = CONST 
    0xd45: vd45 = LT vd41, vd42(0x20)
    0xd46: vd46 = ISZERO vd45
    0xd47: vd47(0xd4f) = CONST 
    0xd4a: JUMPI vd47(0xd4f), vd46

    Begin block 0xd4b
    prev=[0xd39], succ=[]
    =================================
    0xd4b: vd4b(0x0) = CONST 
    0xd4e: REVERT vd4b(0x0), vd4b(0x0)

    Begin block 0xd4f
    prev=[0xd39], succ=[0xdab, 0xdaf]
    =================================
    0xd51: vd51 = MLOAD vd40
    0xd52: vd52(0x13) = CONST 
    0xd54: SSTORE vd52(0x13), vd51
    0xd55: vd55(0x40) = CONST 
    0xd58: vd58 = MLOAD vd55(0x40)
    0xd59: vd59(0x4fa972e100000000000000000000000000000000000000000000000000000000) = CONST 
    0xd7b: MSTORE vd58, vd59(0x4fa972e100000000000000000000000000000000000000000000000000000000)
    0xd7d: vd7d = MLOAD vd55(0x40)
    0xd7e: vd7e(0x1) = CONST 
    0xd80: vd80(0xa0) = CONST 
    0xd82: vd82(0x2) = CONST 
    0xd84: vd84(0x10000000000000000000000000000000000000000) = EXP vd82(0x2), vd80(0xa0)
    0xd85: vd85(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd84(0x10000000000000000000000000000000000000000), vd7e(0x1)
    0xd87: vd87 = AND v36a, vd85(0xffffffffffffffffffffffffffffffffffffffff)
    0xd89: vd89(0x4fa972e1) = CONST 
    0xd8f: vd8f(0x4) = CONST 
    0xd93: vd93 = ADD vd58, vd8f(0x4)
    0xd95: vd95(0x20) = CONST 
    0xd9c: vd9c = SUB vd58, vd7d
    0xd9d: vd9d = ADD vd9c, vd8f(0x4)
    0xd9f: vd9f(0x0) = CONST 
    0xda3: vda3 = EXTCODESIZE vd87
    0xda4: vda4 = ISZERO vda3
    0xda6: vda6 = ISZERO vda4
    0xda7: vda7(0xdaf) = CONST 
    0xdaa: JUMPI vda7(0xdaf), vda6

    Begin block 0xdab
    prev=[0xd4f], succ=[]
    =================================
    0xdab: vdab(0x0) = CONST 
    0xdae: REVERT vdab(0x0), vdab(0x0)

    Begin block 0xdaf
    prev=[0xd4f], succ=[0xdba, 0xdc3]
    =================================
    0xdb1: vdb1 = GAS 
    0xdb2: vdb2 = CALL vdb1, vd87, vd9f(0x0), vd7d, vd9d, vd7d, vd95(0x20)
    0xdb3: vdb3 = ISZERO vdb2
    0xdb5: vdb5 = ISZERO vdb3
    0xdb6: vdb6(0xdc3) = CONST 
    0xdb9: JUMPI vdb6(0xdc3), vdb5

    Begin block 0xdba
    prev=[0xdaf], succ=[]
    =================================
    0xdba: vdba = RETURNDATASIZE 
    0xdbb: vdbb(0x0) = CONST 
    0xdbe: RETURNDATACOPY vdbb(0x0), vdbb(0x0), vdba
    0xdbf: vdbf = RETURNDATASIZE 
    0xdc0: vdc0(0x0) = CONST 
    0xdc2: REVERT vdc0(0x0), vdbf

    Begin block 0xdc3
    prev=[0xdaf], succ=[0xdd5, 0xdd9]
    =================================
    0xdc8: vdc8(0x40) = CONST 
    0xdca: vdca = MLOAD vdc8(0x40)
    0xdcb: vdcb = RETURNDATASIZE 
    0xdcc: vdcc(0x20) = CONST 
    0xdcf: vdcf = LT vdcb, vdcc(0x20)
    0xdd0: vdd0 = ISZERO vdcf
    0xdd1: vdd1(0xdd9) = CONST 
    0xdd4: JUMPI vdd1(0xdd9), vdd0

    Begin block 0xdd5
    prev=[0xdc3], succ=[]
    =================================
    0xdd5: vdd5(0x0) = CONST 
    0xdd8: REVERT vdd5(0x0), vdd5(0x0)

    Begin block 0xdd9
    prev=[0xdc3], succ=[0xe35, 0xe39]
    =================================
    0xddb: vddb = MLOAD vdca
    0xddc: vddc(0x11) = CONST 
    0xdde: SSTORE vddc(0x11), vddb
    0xddf: vddf(0x40) = CONST 
    0xde2: vde2 = MLOAD vddf(0x40)
    0xde3: vde3(0x6de9f32b00000000000000000000000000000000000000000000000000000000) = CONST 
    0xe05: MSTORE vde2, vde3(0x6de9f32b00000000000000000000000000000000000000000000000000000000)
    0xe07: ve07 = MLOAD vddf(0x40)
    0xe08: ve08(0x1) = CONST 
    0xe0a: ve0a(0xa0) = CONST 
    0xe0c: ve0c(0x2) = CONST 
    0xe0e: ve0e(0x10000000000000000000000000000000000000000) = EXP ve0c(0x2), ve0a(0xa0)
    0xe0f: ve0f(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve0e(0x10000000000000000000000000000000000000000), ve08(0x1)
    0xe11: ve11 = AND v36a, ve0f(0xffffffffffffffffffffffffffffffffffffffff)
    0xe13: ve13(0x6de9f32b) = CONST 
    0xe19: ve19(0x4) = CONST 
    0xe1d: ve1d = ADD vde2, ve19(0x4)
    0xe1f: ve1f(0x20) = CONST 
    0xe26: ve26 = SUB vde2, ve07
    0xe27: ve27 = ADD ve26, ve19(0x4)
    0xe29: ve29(0x0) = CONST 
    0xe2d: ve2d = EXTCODESIZE ve11
    0xe2e: ve2e = ISZERO ve2d
    0xe30: ve30 = ISZERO ve2e
    0xe31: ve31(0xe39) = CONST 
    0xe34: JUMPI ve31(0xe39), ve30

    Begin block 0xe35
    prev=[0xdd9], succ=[]
    =================================
    0xe35: ve35(0x0) = CONST 
    0xe38: REVERT ve35(0x0), ve35(0x0)

    Begin block 0xe39
    prev=[0xdd9], succ=[0xe44, 0xe4d]
    =================================
    0xe3b: ve3b = GAS 
    0xe3c: ve3c = CALL ve3b, ve11, ve29(0x0), ve07, ve27, ve07, ve1f(0x20)
    0xe3d: ve3d = ISZERO ve3c
    0xe3f: ve3f = ISZERO ve3d
    0xe40: ve40(0xe4d) = CONST 
    0xe43: JUMPI ve40(0xe4d), ve3f

    Begin block 0xe44
    prev=[0xe39], succ=[]
    =================================
    0xe44: ve44 = RETURNDATASIZE 
    0xe45: ve45(0x0) = CONST 
    0xe48: RETURNDATACOPY ve45(0x0), ve45(0x0), ve44
    0xe49: ve49 = RETURNDATASIZE 
    0xe4a: ve4a(0x0) = CONST 
    0xe4c: REVERT ve4a(0x0), ve49

    Begin block 0xe4d
    prev=[0xe39], succ=[0xe5f, 0xe63]
    =================================
    0xe52: ve52(0x40) = CONST 
    0xe54: ve54 = MLOAD ve52(0x40)
    0xe55: ve55 = RETURNDATASIZE 
    0xe56: ve56(0x20) = CONST 
    0xe59: ve59 = LT ve55, ve56(0x20)
    0xe5a: ve5a = ISZERO ve59
    0xe5b: ve5b(0xe63) = CONST 
    0xe5e: JUMPI ve5b(0xe63), ve5a

    Begin block 0xe5f
    prev=[0xe4d], succ=[]
    =================================
    0xe5f: ve5f(0x0) = CONST 
    0xe62: REVERT ve5f(0x0), ve5f(0x0)

    Begin block 0xe63
    prev=[0xe4d], succ=[0xebf, 0xec3]
    =================================
    0xe65: ve65 = MLOAD ve54
    0xe66: ve66(0x1b) = CONST 
    0xe68: SSTORE ve66(0x1b), ve65
    0xe69: ve69(0x40) = CONST 
    0xe6c: ve6c = MLOAD ve69(0x40)
    0xe6d: ve6d(0x829965cc00000000000000000000000000000000000000000000000000000000) = CONST 
    0xe8f: MSTORE ve6c, ve6d(0x829965cc00000000000000000000000000000000000000000000000000000000)
    0xe91: ve91 = MLOAD ve69(0x40)
    0xe92: ve92(0x1) = CONST 
    0xe94: ve94(0xa0) = CONST 
    0xe96: ve96(0x2) = CONST 
    0xe98: ve98(0x10000000000000000000000000000000000000000) = EXP ve96(0x2), ve94(0xa0)
    0xe99: ve99(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve98(0x10000000000000000000000000000000000000000), ve92(0x1)
    0xe9b: ve9b = AND v36a, ve99(0xffffffffffffffffffffffffffffffffffffffff)
    0xe9d: ve9d(0x829965cc) = CONST 
    0xea3: vea3(0x4) = CONST 
    0xea7: vea7 = ADD ve6c, vea3(0x4)
    0xea9: vea9(0x20) = CONST 
    0xeb0: veb0 = SUB ve6c, ve91
    0xeb1: veb1 = ADD veb0, vea3(0x4)
    0xeb3: veb3(0x0) = CONST 
    0xeb7: veb7 = EXTCODESIZE ve9b
    0xeb8: veb8 = ISZERO veb7
    0xeba: veba = ISZERO veb8
    0xebb: vebb(0xec3) = CONST 
    0xebe: JUMPI vebb(0xec3), veba

    Begin block 0xebf
    prev=[0xe63], succ=[]
    =================================
    0xebf: vebf(0x0) = CONST 
    0xec2: REVERT vebf(0x0), vebf(0x0)

    Begin block 0xec3
    prev=[0xe63], succ=[0xece, 0xed7]
    =================================
    0xec5: vec5 = GAS 
    0xec6: vec6 = CALL vec5, ve9b, veb3(0x0), ve91, veb1, ve91, vea9(0x20)
    0xec7: vec7 = ISZERO vec6
    0xec9: vec9 = ISZERO vec7
    0xeca: veca(0xed7) = CONST 
    0xecd: JUMPI veca(0xed7), vec9

    Begin block 0xece
    prev=[0xec3], succ=[]
    =================================
    0xece: vece = RETURNDATASIZE 
    0xecf: vecf(0x0) = CONST 
    0xed2: RETURNDATACOPY vecf(0x0), vecf(0x0), vece
    0xed3: ved3 = RETURNDATASIZE 
    0xed4: ved4(0x0) = CONST 
    0xed6: REVERT ved4(0x0), ved3

    Begin block 0xed7
    prev=[0xec3], succ=[0xee9, 0xeed]
    =================================
    0xedc: vedc(0x40) = CONST 
    0xede: vede = MLOAD vedc(0x40)
    0xedf: vedf = RETURNDATASIZE 
    0xee0: vee0(0x20) = CONST 
    0xee3: vee3 = LT vedf, vee0(0x20)
    0xee4: vee4 = ISZERO vee3
    0xee5: vee5(0xeed) = CONST 
    0xee8: JUMPI vee5(0xeed), vee4

    Begin block 0xee9
    prev=[0xed7], succ=[]
    =================================
    0xee9: vee9(0x0) = CONST 
    0xeec: REVERT vee9(0x0), vee9(0x0)

    Begin block 0xeed
    prev=[0xed7], succ=[0x1135d]
    =================================
    0xeef: veef = MLOAD vede
    0xef0: vef0(0xb) = CONST 
    0xef2: SSTORE vef0(0xb), veef
    0xef5: vef5(0x21) = CONST 
    0xef8: vef8 = SLOAD vef5(0x21)
    0xef9: vef9(0xff0000000000000000000000000000000000000000) = CONST 
    0xf0f: vf0f(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT vef9(0xff0000000000000000000000000000000000000000)
    0xf10: vf10 = AND vf0f(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), vef8
    0xf11: vf11(0x10000000000000000000000000000000000000000) = CONST 
    0xf27: vf27 = OR vf11(0x10000000000000000000000000000000000000000), vf10
    0xf29: SSTORE vef5(0x21), vf27
    0xf2a: JUMP v35c(0x1135d)

    Begin block 0x1135d
    prev=[0xeed], succ=[]
    =================================
    0x1135e: STOP 

}

function rewardEra()() public {
    Begin block 0x36f
    prev=[], succ=[0x377, 0x37b]
    =================================
    0x370: v370 = CALLVALUE 
    0x372: v372 = ISZERO v370
    0x373: v373(0x37b) = CONST 
    0x376: JUMPI v373(0x37b), v372

    Begin block 0x377
    prev=[0x36f], succ=[]
    =================================
    0x377: v377(0x0) = CONST 
    0x37a: REVERT v377(0x0), v377(0x0)

    Begin block 0x37b
    prev=[0x36f], succ=[0xf2b]
    =================================
    0x37d: v37d(0x1137e) = CONST 
    0x380: v380(0xf2b) = CONST 
    0x383: JUMP v380(0xf2b)

    Begin block 0xf2b
    prev=[0x37b], succ=[0x1137e]
    =================================
    0xf2c: vf2c(0x10) = CONST 
    0xf2e: vf2e = SLOAD vf2c(0x10)
    0xf30: JUMP v37d(0x1137e)

    Begin block 0x1137e
    prev=[0xf2b], succ=[]
    =================================
    0x1137f: v1137f(0x40) = CONST 
    0x11382: v11382 = MLOAD v1137f(0x40)
    0x11385: MSTORE v11382, vf2e
    0x11386: v11386 = MLOAD v1137f(0x40)
    0x1138a: v1138a = SUB v11382, v11386
    0x1138b: v1138b(0x20) = CONST 
    0x1138d: v1138d = ADD v1138b(0x20), v1138a
    0x1138f: RETURN v11386, v1138d

}

function getMiningTarget()() public {
    Begin block 0x384
    prev=[], succ=[0x38c, 0x390]
    =================================
    0x385: v385 = CALLVALUE 
    0x387: v387 = ISZERO v385
    0x388: v388(0x390) = CONST 
    0x38b: JUMPI v388(0x390), v387

    Begin block 0x38c
    prev=[0x384], succ=[]
    =================================
    0x38c: v38c(0x0) = CONST 
    0x38f: REVERT v38c(0x0), v38c(0x0)

    Begin block 0x390
    prev=[0x384], succ=[0xf31]
    =================================
    0x392: v392(0x113af) = CONST 
    0x395: v395(0xf31) = CONST 
    0x398: JUMP v395(0xf31)

    Begin block 0xf31
    prev=[0x390], succ=[0x113af]
    =================================
    0xf32: vf32(0x1a) = CONST 
    0xf34: vf34 = SLOAD vf32(0x1a)
    0xf36: JUMP v392(0x113af)

    Begin block 0x113af
    prev=[0xf31], succ=[]
    =================================
    0x113b0: v113b0(0x40) = CONST 
    0x113b3: v113b3 = MLOAD v113b0(0x40)
    0x113b6: MSTORE v113b3, vf34
    0x113b7: v113b7 = MLOAD v113b0(0x40)
    0x113bb: v113bb = SUB v113b3, v113b7
    0x113bc: v113bc(0x20) = CONST 
    0x113be: v113be = ADD v113bc(0x20), v113bb
    0x113c0: RETURN v113b7, v113be

}

function MINING_RATE_FACTOR()() public {
    Begin block 0x399
    prev=[], succ=[0x3a1, 0x3a5]
    =================================
    0x39a: v39a = CALLVALUE 
    0x39c: v39c = ISZERO v39a
    0x39d: v39d(0x3a5) = CONST 
    0x3a0: JUMPI v39d(0x3a5), v39c

    Begin block 0x3a1
    prev=[0x399], succ=[]
    =================================
    0x3a1: v3a1(0x0) = CONST 
    0x3a4: REVERT v3a1(0x0), v3a1(0x0)

    Begin block 0x3a5
    prev=[0x399], succ=[0xf37]
    =================================
    0x3a7: v3a7(0x113e0) = CONST 
    0x3aa: v3aa(0xf37) = CONST 
    0x3ad: JUMP v3aa(0xf37)

    Begin block 0xf37
    prev=[0x3a5], succ=[0x113e0]
    =================================
    0xf38: vf38(0x13) = CONST 
    0xf3a: vf3a = SLOAD vf38(0x13)
    0xf3c: JUMP v3a7(0x113e0)

    Begin block 0x113e0
    prev=[0xf37], succ=[]
    =================================
    0x113e1: v113e1(0x40) = CONST 
    0x113e4: v113e4 = MLOAD v113e1(0x40)
    0x113e7: MSTORE v113e4, vf3a
    0x113e8: v113e8 = MLOAD v113e1(0x40)
    0x113ec: v113ec = SUB v113e4, v113e8
    0x113ed: v113ed(0x20) = CONST 
    0x113ef: v113ef = ADD v113ed(0x20), v113ec
    0x113f1: RETURN v113e8, v113ef

}

function MAX_REWARD_ERA()() public {
    Begin block 0x3ae
    prev=[], succ=[0x3b6, 0x3ba]
    =================================
    0x3af: v3af = CALLVALUE 
    0x3b1: v3b1 = ISZERO v3af
    0x3b2: v3b2(0x3ba) = CONST 
    0x3b5: JUMPI v3b2(0x3ba), v3b1

    Begin block 0x3b6
    prev=[0x3ae], succ=[]
    =================================
    0x3b6: v3b6(0x0) = CONST 
    0x3b9: REVERT v3b6(0x0), v3b6(0x0)

    Begin block 0x3ba
    prev=[0x3ae], succ=[0xf3d]
    =================================
    0x3bc: v3bc(0x11411) = CONST 
    0x3bf: v3bf(0xf3d) = CONST 
    0x3c2: JUMP v3bf(0xf3d)

    Begin block 0xf3d
    prev=[0x3ba], succ=[0x11411]
    =================================
    0xf3e: vf3e(0x12) = CONST 
    0xf40: vf40 = SLOAD vf3e(0x12)
    0xf42: JUMP v3bc(0x11411)

    Begin block 0x11411
    prev=[0xf3d], succ=[]
    =================================
    0x11412: v11412(0x40) = CONST 
    0x11415: v11415 = MLOAD v11412(0x40)
    0x11418: MSTORE v11415, vf40
    0x11419: v11419 = MLOAD v11412(0x40)
    0x1141d: v1141d = SUB v11415, v11419
    0x1141e: v1141e(0x20) = CONST 
    0x11420: v11420 = ADD v1141e(0x20), v1141d
    0x11422: RETURN v11419, v11420

}

function getMiningReward()() public {
    Begin block 0x3c3
    prev=[], succ=[0x3cb, 0x3cf]
    =================================
    0x3c4: v3c4 = CALLVALUE 
    0x3c6: v3c6 = ISZERO v3c4
    0x3c7: v3c7(0x3cf) = CONST 
    0x3ca: JUMPI v3c7(0x3cf), v3c6

    Begin block 0x3cb
    prev=[0x3c3], succ=[]
    =================================
    0x3cb: v3cb(0x0) = CONST 
    0x3ce: REVERT v3cb(0x0), v3cb(0x0)

    Begin block 0x3cf
    prev=[0x3c3], succ=[0x11442]
    =================================
    0x3d1: v3d1(0x11442) = CONST 
    0x3d4: v3d4(0xf43) = CONST 
    0x3d7: v3d7_0 = CALLPRIVATE v3d4(0xf43), v3d1(0x11442)

    Begin block 0x11442
    prev=[0x3cf], succ=[]
    =================================
    0x11443: v11443(0x40) = CONST 
    0x11446: v11446 = MLOAD v11443(0x40)
    0x11449: MSTORE v11446, v3d7_0
    0x1144a: v1144a = MLOAD v11443(0x40)
    0x1144e: v1144e = SUB v11446, v1144a
    0x1144f: v1144f(0x20) = CONST 
    0x11451: v11451 = ADD v1144f(0x20), v1144e
    0x11453: RETURN v1144a, v11451

}

function getChallengeNumber()() public {
    Begin block 0x3d8
    prev=[], succ=[0x3e0, 0x3e4]
    =================================
    0x3d9: v3d9 = CALLVALUE 
    0x3db: v3db = ISZERO v3d9
    0x3dc: v3dc(0x3e4) = CONST 
    0x3df: JUMPI v3dc(0x3e4), v3db

    Begin block 0x3e0
    prev=[0x3d8], succ=[]
    =================================
    0x3e0: v3e0(0x0) = CONST 
    0x3e3: REVERT v3e0(0x0), v3e0(0x0)

    Begin block 0x3e4
    prev=[0x3d8], succ=[0xf65]
    =================================
    0x3e6: v3e6(0x11473) = CONST 
    0x3e9: v3e9(0xf65) = CONST 
    0x3ec: JUMP v3e9(0xf65)

    Begin block 0xf65
    prev=[0x3e4], succ=[0x11473]
    =================================
    0xf66: vf66(0x19) = CONST 
    0xf68: vf68 = SLOAD vf66(0x19)
    0xf6a: JUMP v3e6(0x11473)

    Begin block 0x11473
    prev=[0xf65], succ=[]
    =================================
    0x11474: v11474(0x40) = CONST 
    0x11477: v11477 = MLOAD v11474(0x40)
    0x1147a: MSTORE v11477, vf68
    0x1147b: v1147b = MLOAD v11474(0x40)
    0x1147f: v1147f = SUB v11477, v1147b
    0x11480: v11480(0x20) = CONST 
    0x11482: v11482 = ADD v11480(0x20), v1147f
    0x11484: RETURN v1147b, v11482

}

function maxSupplyForEra()() public {
    Begin block 0x3ed
    prev=[], succ=[0x3f5, 0x3f9]
    =================================
    0x3ee: v3ee = CALLVALUE 
    0x3f0: v3f0 = ISZERO v3ee
    0x3f1: v3f1(0x3f9) = CONST 
    0x3f4: JUMPI v3f1(0x3f9), v3f0

    Begin block 0x3f5
    prev=[0x3ed], succ=[]
    =================================
    0x3f5: v3f5(0x0) = CONST 
    0x3f8: REVERT v3f5(0x0), v3f5(0x0)

    Begin block 0x3f9
    prev=[0x3ed], succ=[0xf6b]
    =================================
    0x3fb: v3fb(0x114a4) = CONST 
    0x3fe: v3fe(0xf6b) = CONST 
    0x401: JUMP v3fe(0xf6b)

    Begin block 0xf6b
    prev=[0x3f9], succ=[0x114a4]
    =================================
    0xf6c: vf6c(0x11) = CONST 
    0xf6e: vf6e = SLOAD vf6c(0x11)
    0xf70: JUMP v3fb(0x114a4)

    Begin block 0x114a4
    prev=[0xf6b], succ=[]
    =================================
    0x114a5: v114a5(0x40) = CONST 
    0x114a8: v114a8 = MLOAD v114a5(0x40)
    0x114ab: MSTORE v114a8, vf6e
    0x114ac: v114ac = MLOAD v114a5(0x40)
    0x114b0: v114b0 = SUB v114a8, v114ac
    0x114b1: v114b1(0x20) = CONST 
    0x114b3: v114b3 = ADD v114b1(0x20), v114b0
    0x114b5: RETURN v114ac, v114b3

}

function baseMiningReward()() public {
    Begin block 0x402
    prev=[], succ=[0x40a, 0x40e]
    =================================
    0x403: v403 = CALLVALUE 
    0x405: v405 = ISZERO v403
    0x406: v406(0x40e) = CONST 
    0x409: JUMPI v406(0x40e), v405

    Begin block 0x40a
    prev=[0x402], succ=[]
    =================================
    0x40a: v40a(0x0) = CONST 
    0x40d: REVERT v40a(0x0), v40a(0x0)

    Begin block 0x40e
    prev=[0x402], succ=[0xf71]
    =================================
    0x410: v410(0x114d5) = CONST 
    0x413: v413(0xf71) = CONST 
    0x416: JUMP v413(0xf71)

    Begin block 0xf71
    prev=[0x40e], succ=[0x114d5]
    =================================
    0xf72: vf72(0xc) = CONST 
    0xf74: vf74 = SLOAD vf72(0xc)
    0xf76: JUMP v410(0x114d5)

    Begin block 0x114d5
    prev=[0xf71], succ=[]
    =================================
    0x114d6: v114d6(0x40) = CONST 
    0x114d9: v114d9 = MLOAD v114d6(0x40)
    0x114dc: MSTORE v114d9, vf74
    0x114dd: v114dd = MLOAD v114d6(0x40)
    0x114e1: v114e1 = SUB v114d9, v114dd
    0x114e2: v114e2(0x20) = CONST 
    0x114e4: v114e4 = ADD v114e2(0x20), v114e1
    0x114e6: RETURN v114dd, v114e4

}

function tokensMinted()() public {
    Begin block 0x417
    prev=[], succ=[0x41f, 0x423]
    =================================
    0x418: v418 = CALLVALUE 
    0x41a: v41a = ISZERO v418
    0x41b: v41b(0x423) = CONST 
    0x41e: JUMPI v41b(0x423), v41a

    Begin block 0x41f
    prev=[0x417], succ=[]
    =================================
    0x41f: v41f(0x0) = CONST 
    0x422: REVERT v41f(0x0), v41f(0x0)

    Begin block 0x423
    prev=[0x417], succ=[0xf77]
    =================================
    0x425: v425(0x11506) = CONST 
    0x428: v428(0xf77) = CONST 
    0x42b: JUMP v428(0xf77)

    Begin block 0xf77
    prev=[0x423], succ=[0x11506]
    =================================
    0xf78: vf78(0x1b) = CONST 
    0xf7a: vf7a = SLOAD vf78(0x1b)
    0xf7c: JUMP v425(0x11506)

    Begin block 0x11506
    prev=[0xf77], succ=[]
    =================================
    0x11507: v11507(0x40) = CONST 
    0x1150a: v1150a = MLOAD v11507(0x40)
    0x1150d: MSTORE v1150a, vf7a
    0x1150e: v1150e = MLOAD v11507(0x40)
    0x11512: v11512 = SUB v1150a, v1150e
    0x11513: v11513(0x20) = CONST 
    0x11515: v11515 = ADD v11513(0x20), v11512
    0x11517: RETURN v1150e, v11515

}

function balanceOf(address)() public {
    Begin block 0x42c
    prev=[], succ=[0x434, 0x438]
    =================================
    0x42d: v42d = CALLVALUE 
    0x42f: v42f = ISZERO v42d
    0x430: v430(0x438) = CONST 
    0x433: JUMPI v430(0x438), v42f

    Begin block 0x434
    prev=[0x42c], succ=[]
    =================================
    0x434: v434(0x0) = CONST 
    0x437: REVERT v434(0x0), v434(0x0)

    Begin block 0x438
    prev=[0x42c], succ=[0xf7d]
    =================================
    0x43a: v43a(0x11537) = CONST 
    0x43d: v43d(0x1) = CONST 
    0x43f: v43f(0xa0) = CONST 
    0x441: v441(0x2) = CONST 
    0x443: v443(0x10000000000000000000000000000000000000000) = EXP v441(0x2), v43f(0xa0)
    0x444: v444(0xffffffffffffffffffffffffffffffffffffffff) = SUB v443(0x10000000000000000000000000000000000000000), v43d(0x1)
    0x445: v445(0x4) = CONST 
    0x447: v447 = CALLDATALOAD v445(0x4)
    0x448: v448 = AND v447, v444(0xffffffffffffffffffffffffffffffffffffffff)
    0x449: v449(0xf7d) = CONST 
    0x44c: JUMP v449(0xf7d)

    Begin block 0xf7d
    prev=[0x438], succ=[0xfe2, 0xfe6]
    =================================
    0xf7e: vf7e(0x20) = CONST 
    0xf81: vf81 = SLOAD vf7e(0x20)
    0xf82: vf82(0x40) = CONST 
    0xf85: vf85 = MLOAD vf82(0x40)
    0xf86: vf86(0x70a0823100000000000000000000000000000000000000000000000000000000) = CONST 
    0xfa8: MSTORE vf85, vf86(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xfa9: vfa9(0x1) = CONST 
    0xfab: vfab(0xa0) = CONST 
    0xfad: vfad(0x2) = CONST 
    0xfaf: vfaf(0x10000000000000000000000000000000000000000) = EXP vfad(0x2), vfab(0xa0)
    0xfb0: vfb0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfaf(0x10000000000000000000000000000000000000000), vfa9(0x1)
    0xfb3: vfb3 = AND vfb0(0xffffffffffffffffffffffffffffffffffffffff), v448
    0xfb4: vfb4(0x4) = CONST 
    0xfb7: vfb7 = ADD vf85, vfb4(0x4)
    0xfb8: MSTORE vfb7, vfb3
    0xfba: vfba = MLOAD vf82(0x40)
    0xfbb: vfbb(0x0) = CONST 
    0xfc1: vfc1 = AND vf81, vfb0(0xffffffffffffffffffffffffffffffffffffffff)
    0xfc3: vfc3(0x70a08231) = CONST 
    0xfc9: vfc9(0x24) = CONST 
    0xfcd: vfcd = ADD vf85, vfc9(0x24)
    0xfd4: vfd4 = SUB vf85, vfba
    0xfd5: vfd5 = ADD vfd4, vfc9(0x24)
    0xfda: vfda = EXTCODESIZE vfc1
    0xfdb: vfdb = ISZERO vfda
    0xfdd: vfdd = ISZERO vfdb
    0xfde: vfde(0xfe6) = CONST 
    0xfe1: JUMPI vfde(0xfe6), vfdd

    Begin block 0xfe2
    prev=[0xf7d], succ=[]
    =================================
    0xfe2: vfe2(0x0) = CONST 
    0xfe5: REVERT vfe2(0x0), vfe2(0x0)

    Begin block 0xfe6
    prev=[0xf7d], succ=[0xff1, 0xffa]
    =================================
    0xfe8: vfe8 = GAS 
    0xfe9: vfe9 = CALL vfe8, vfc1, vfbb(0x0), vfba, vfd5, vfba, vf7e(0x20)
    0xfea: vfea = ISZERO vfe9
    0xfec: vfec = ISZERO vfea
    0xfed: vfed(0xffa) = CONST 
    0xff0: JUMPI vfed(0xffa), vfec

    Begin block 0xff1
    prev=[0xfe6], succ=[]
    =================================
    0xff1: vff1 = RETURNDATASIZE 
    0xff2: vff2(0x0) = CONST 
    0xff5: RETURNDATACOPY vff2(0x0), vff2(0x0), vff1
    0xff6: vff6 = RETURNDATASIZE 
    0xff7: vff7(0x0) = CONST 
    0xff9: REVERT vff7(0x0), vff6

    Begin block 0xffa
    prev=[0xfe6], succ=[0x100c, 0x1010]
    =================================
    0xfff: vfff(0x40) = CONST 
    0x1001: v1001 = MLOAD vfff(0x40)
    0x1002: v1002 = RETURNDATASIZE 
    0x1003: v1003(0x20) = CONST 
    0x1006: v1006 = LT v1002, v1003(0x20)
    0x1007: v1007 = ISZERO v1006
    0x1008: v1008(0x1010) = CONST 
    0x100b: JUMPI v1008(0x1010), v1007

    Begin block 0x100c
    prev=[0xffa], succ=[]
    =================================
    0x100c: v100c(0x0) = CONST 
    0x100f: REVERT v100c(0x0), v100c(0x0)

    Begin block 0x1010
    prev=[0xffa], succ=[0x11537]
    =================================
    0x1012: v1012 = MLOAD v1001
    0x1017: JUMP v43a(0x11537)

    Begin block 0x11537
    prev=[0x1010], succ=[]
    =================================
    0x11538: v11538(0x40) = CONST 
    0x1153b: v1153b = MLOAD v11538(0x40)
    0x1153e: MSTORE v1153b, v1012
    0x1153f: v1153f = MLOAD v11538(0x40)
    0x11543: v11543 = SUB v1153b, v1153f
    0x11544: v11544(0x20) = CONST 
    0x11546: v11546 = ADD v11544(0x20), v11543
    0x11548: RETURN v1153f, v11546

}

function renounceOwnership()() public {
    Begin block 0x44d
    prev=[], succ=[0x455, 0x459]
    =================================
    0x44e: v44e = CALLVALUE 
    0x450: v450 = ISZERO v44e
    0x451: v451(0x459) = CONST 
    0x454: JUMPI v451(0x459), v450

    Begin block 0x455
    prev=[0x44d], succ=[]
    =================================
    0x455: v455(0x0) = CONST 
    0x458: REVERT v455(0x0), v455(0x0)

    Begin block 0x459
    prev=[0x44d], succ=[0x1018]
    =================================
    0x45b: v45b(0x11568) = CONST 
    0x45e: v45e(0x1018) = CONST 
    0x461: JUMP v45e(0x1018)

    Begin block 0x1018
    prev=[0x459], succ=[0x102b, 0x102f]
    =================================
    0x1019: v1019(0x0) = CONST 
    0x101b: v101b = SLOAD v1019(0x0)
    0x101c: v101c(0x1) = CONST 
    0x101e: v101e(0xa0) = CONST 
    0x1020: v1020(0x2) = CONST 
    0x1022: v1022(0x10000000000000000000000000000000000000000) = EXP v1020(0x2), v101e(0xa0)
    0x1023: v1023(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1022(0x10000000000000000000000000000000000000000), v101c(0x1)
    0x1024: v1024 = AND v1023(0xffffffffffffffffffffffffffffffffffffffff), v101b
    0x1025: v1025 = CALLER 
    0x1026: v1026 = EQ v1025, v1024
    0x1027: v1027(0x102f) = CONST 
    0x102a: JUMPI v1027(0x102f), v1026

    Begin block 0x102b
    prev=[0x1018], succ=[]
    =================================
    0x102b: v102b(0x0) = CONST 
    0x102e: REVERT v102b(0x0), v102b(0x0)

    Begin block 0x102f
    prev=[0x1018], succ=[0x11568]
    =================================
    0x1030: v1030(0x0) = CONST 
    0x1033: v1033 = SLOAD v1030(0x0)
    0x1034: v1034(0x40) = CONST 
    0x1036: v1036 = MLOAD v1034(0x40)
    0x1037: v1037(0x1) = CONST 
    0x1039: v1039(0xa0) = CONST 
    0x103b: v103b(0x2) = CONST 
    0x103d: v103d(0x10000000000000000000000000000000000000000) = EXP v103b(0x2), v1039(0xa0)
    0x103e: v103e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v103d(0x10000000000000000000000000000000000000000), v1037(0x1)
    0x1041: v1041 = AND v1033, v103e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1043: v1043(0xf8df31144d9c2f0f6b59d69b8b98abd5459d07f2742c4df920b25aae33c64820) = CONST 
    0x1065: LOG2 v1036, v1030(0x0), v1043(0xf8df31144d9c2f0f6b59d69b8b98abd5459d07f2742c4df920b25aae33c64820), v1041
    0x1066: v1066(0x0) = CONST 
    0x1069: v1069 = SLOAD v1066(0x0)
    0x106a: v106a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x107f: v107f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v106a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1080: v1080 = AND v107f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1069
    0x1082: SSTORE v1066(0x0), v1080
    0x1083: JUMP v45b(0x11568)

    Begin block 0x11568
    prev=[0x102f], succ=[]
    =================================
    0x11569: STOP 

}

function contractProgress()() public {
    Begin block 0x462
    prev=[], succ=[0x46a, 0x46e]
    =================================
    0x463: v463 = CALLVALUE 
    0x465: v465 = ISZERO v463
    0x466: v466(0x46e) = CONST 
    0x469: JUMPI v466(0x46e), v465

    Begin block 0x46a
    prev=[0x462], succ=[]
    =================================
    0x46a: v46a(0x0) = CONST 
    0x46d: REVERT v46a(0x0), v46a(0x0)

    Begin block 0x46e
    prev=[0x462], succ=[0x1084]
    =================================
    0x470: v470(0x477) = CONST 
    0x473: v473(0x1084) = CONST 
    0x476: JUMP v473(0x1084)

    Begin block 0x1084
    prev=[0x46e], succ=[0x1098]
    =================================
    0x1085: v1085(0x0) = CONST 
    0x1088: v1088(0x0) = CONST 
    0x108b: v108b(0x0) = CONST 
    0x108e: v108e(0x0) = CONST 
    0x1091: v1091(0x1098) = CONST 
    0x1094: v1094(0x1281) = CONST 
    0x1097: v1097_0 = CALLPRIVATE v1094(0x1281), v1091(0x1098)

    Begin block 0x1098
    prev=[0x1084], succ=[0x10d2, 0x10d6]
    =================================
    0x1099: v1099(0x1) = CONST 
    0x109b: v109b(0xa0) = CONST 
    0x109d: v109d(0x2) = CONST 
    0x109f: v109f(0x10000000000000000000000000000000000000000) = EXP v109d(0x2), v109b(0xa0)
    0x10a0: v10a0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v109f(0x10000000000000000000000000000000000000000), v1099(0x1)
    0x10a1: v10a1 = AND v10a0(0xffffffffffffffffffffffffffffffffffffffff), v1097_0
    0x10a2: v10a2(0x7558d81e) = CONST 
    0x10a7: v10a7(0x40) = CONST 
    0x10a9: v10a9 = MLOAD v10a7(0x40)
    0x10ab: v10ab(0xffffffff) = CONST 
    0x10b0: v10b0(0x7558d81e) = AND v10ab(0xffffffff), v10a2(0x7558d81e)
    0x10b1: v10b1(0xe0) = CONST 
    0x10b3: v10b3(0x2) = CONST 
    0x10b5: v10b5(0x100000000000000000000000000000000000000000000000000000000) = EXP v10b3(0x2), v10b1(0xe0)
    0x10b6: v10b6(0x7558d81e00000000000000000000000000000000000000000000000000000000) = MUL v10b5(0x100000000000000000000000000000000000000000000000000000000), v10b0(0x7558d81e)
    0x10b8: MSTORE v10a9, v10b6(0x7558d81e00000000000000000000000000000000000000000000000000000000)
    0x10b9: v10b9(0x4) = CONST 
    0x10bb: v10bb = ADD v10b9(0x4), v10a9
    0x10bc: v10bc(0x100) = CONST 
    0x10bf: v10bf(0x40) = CONST 
    0x10c1: v10c1 = MLOAD v10bf(0x40)
    0x10c4: v10c4 = SUB v10bb, v10c1
    0x10c6: v10c6(0x0) = CONST 
    0x10ca: v10ca = EXTCODESIZE v10a1
    0x10cb: v10cb = ISZERO v10ca
    0x10cd: v10cd = ISZERO v10cb
    0x10ce: v10ce(0x10d6) = CONST 
    0x10d1: JUMPI v10ce(0x10d6), v10cd

    Begin block 0x10d2
    prev=[0x1098], succ=[]
    =================================
    0x10d2: v10d2(0x0) = CONST 
    0x10d5: REVERT v10d2(0x0), v10d2(0x0)

    Begin block 0x10d6
    prev=[0x1098], succ=[0x10e1, 0x10ea]
    =================================
    0x10d8: v10d8 = GAS 
    0x10d9: v10d9 = CALL v10d8, v10a1, v10c6(0x0), v10c1, v10c4, v10c1, v10bc(0x100)
    0x10da: v10da = ISZERO v10d9
    0x10dc: v10dc = ISZERO v10da
    0x10dd: v10dd(0x10ea) = CONST 
    0x10e0: JUMPI v10dd(0x10ea), v10dc

    Begin block 0x10e1
    prev=[0x10d6], succ=[]
    =================================
    0x10e1: v10e1 = RETURNDATASIZE 
    0x10e2: v10e2(0x0) = CONST 
    0x10e5: RETURNDATACOPY v10e2(0x0), v10e2(0x0), v10e1
    0x10e6: v10e6 = RETURNDATASIZE 
    0x10e7: v10e7(0x0) = CONST 
    0x10e9: REVERT v10e7(0x0), v10e6

    Begin block 0x10ea
    prev=[0x10d6], succ=[0x10fd, 0x1101]
    =================================
    0x10ef: v10ef(0x40) = CONST 
    0x10f1: v10f1 = MLOAD v10ef(0x40)
    0x10f2: v10f2 = RETURNDATASIZE 
    0x10f3: v10f3(0x100) = CONST 
    0x10f7: v10f7 = LT v10f2, v10f3(0x100)
    0x10f8: v10f8 = ISZERO v10f7
    0x10f9: v10f9(0x1101) = CONST 
    0x10fc: JUMPI v10f9(0x1101), v10f8

    Begin block 0x10fd
    prev=[0x10ea], succ=[]
    =================================
    0x10fd: v10fd(0x0) = CONST 
    0x1100: REVERT v10fd(0x0), v10fd(0x0)

    Begin block 0x1101
    prev=[0x10ea], succ=[0x477]
    =================================
    0x1104: v1104 = MLOAD v10f1
    0x1105: v1105(0x20) = CONST 
    0x1108: v1108 = ADD v10f1, v1105(0x20)
    0x1109: v1109 = MLOAD v1108
    0x110a: v110a(0x40) = CONST 
    0x110d: v110d = ADD v10f1, v110a(0x40)
    0x110e: v110e = MLOAD v110d
    0x110f: v110f(0x60) = CONST 
    0x1112: v1112 = ADD v10f1, v110f(0x60)
    0x1113: v1113 = MLOAD v1112
    0x1114: v1114(0x80) = CONST 
    0x1117: v1117 = ADD v10f1, v1114(0x80)
    0x1118: v1118 = MLOAD v1117
    0x1119: v1119(0xa0) = CONST 
    0x111c: v111c = ADD v10f1, v1119(0xa0)
    0x111d: v111d = MLOAD v111c
    0x111e: v111e(0xc0) = CONST 
    0x1121: v1121 = ADD v10f1, v111e(0xc0)
    0x1122: v1122 = MLOAD v1121
    0x1123: v1123(0xe0) = CONST 
    0x1127: v1127 = ADD v10f1, v1123(0xe0)
    0x1128: v1128 = MLOAD v1127
    0x113f: JUMP v470(0x477)

    Begin block 0x477
    prev=[0x1101], succ=[]
    =================================
    0x478: v478(0x40) = CONST 
    0x47b: v47b = MLOAD v478(0x40)
    0x47e: MSTORE v47b, v1104
    0x47f: v47f(0x20) = CONST 
    0x482: v482 = ADD v47b, v47f(0x20)
    0x486: MSTORE v482, v1109
    0x489: v489 = ADD v478(0x40), v47b
    0x48d: MSTORE v489, v110e
    0x48e: v48e(0x60) = CONST 
    0x491: v491 = ADD v47b, v48e(0x60)
    0x495: MSTORE v491, v1113
    0x496: v496(0x80) = CONST 
    0x499: v499 = ADD v47b, v496(0x80)
    0x49d: MSTORE v499, v1118
    0x49e: v49e(0xa0) = CONST 
    0x4a1: v4a1 = ADD v47b, v49e(0xa0)
    0x4a2: MSTORE v4a1, v111d
    0x4a3: v4a3(0xc0) = CONST 
    0x4a6: v4a6 = ADD v47b, v4a3(0xc0)
    0x4a7: MSTORE v4a6, v1122
    0x4a8: v4a8(0xe0) = CONST 
    0x4ab: v4ab = ADD v47b, v4a8(0xe0)
    0x4ac: MSTORE v4ab, v1128
    0x4ad: v4ad = MLOAD v478(0x40)
    0x4b1: v4b1 = SUB v47b, v4ad
    0x4b2: v4b2(0x100) = CONST 
    0x4b5: v4b5 = ADD v4b2(0x100), v4b1
    0x4b7: RETURN v4ad, v4b5

}

function checkMintSolution(uint256,bytes32,bytes32,uint256)() public {
    Begin block 0x4b8
    prev=[], succ=[0x4c0, 0x4c4]
    =================================
    0x4b9: v4b9 = CALLVALUE 
    0x4bb: v4bb = ISZERO v4b9
    0x4bc: v4bc(0x4c4) = CONST 
    0x4bf: JUMPI v4bc(0x4c4), v4bb

    Begin block 0x4c0
    prev=[0x4b8], succ=[]
    =================================
    0x4c0: v4c0(0x0) = CONST 
    0x4c3: REVERT v4c0(0x0), v4c0(0x0)

    Begin block 0x4c4
    prev=[0x4b8], succ=[0x1140]
    =================================
    0x4c6: v4c6(0x11589) = CONST 
    0x4c9: v4c9(0x4) = CONST 
    0x4cb: v4cb = CALLDATALOAD v4c9(0x4)
    0x4cc: v4cc(0x24) = CONST 
    0x4ce: v4ce = CALLDATALOAD v4cc(0x24)
    0x4cf: v4cf(0x44) = CONST 
    0x4d1: v4d1 = CALLDATALOAD v4cf(0x44)
    0x4d2: v4d2(0x64) = CONST 
    0x4d4: v4d4 = CALLDATALOAD v4d2(0x64)
    0x4d5: v4d5(0x1140) = CONST 
    0x4d8: JUMP v4d5(0x1140)

    Begin block 0x1140
    prev=[0x4c4], succ=[0x117a, 0x117e]
    =================================
    0x1141: v1141(0x40) = CONST 
    0x1144: v1144 = MLOAD v1141(0x40)
    0x1147: MSTORE v1144, v4d1
    0x1148: v1148(0x1000000000000000000000000) = CONST 
    0x1156: v1156 = CALLER 
    0x1157: v1157 = MUL v1156, v1148(0x1000000000000000000000000)
    0x1158: v1158(0x20) = CONST 
    0x115b: v115b = ADD v1144, v1158(0x20)
    0x115c: MSTORE v115b, v1157
    0x115d: v115d(0x34) = CONST 
    0x1160: v1160 = ADD v1144, v115d(0x34)
    0x1163: MSTORE v1160, v4cb
    0x1165: v1165 = MLOAD v1141(0x40)
    0x1169: v1169 = SUB v1144, v1165
    0x116a: v116a(0x54) = CONST 
    0x116c: v116c = ADD v116a(0x54), v1169
    0x116e: v116e = SHA3 v1165, v116c
    0x116f: v116f(0x0) = CONST 
    0x1174: v1174 = GT v116e, v4d4
    0x1175: v1175 = ISZERO v1174
    0x1176: v1176(0x117e) = CONST 
    0x1179: JUMPI v1176(0x117e), v1175

    Begin block 0x117a
    prev=[0x1140], succ=[]
    =================================
    0x117a: v117a(0x0) = CONST 
    0x117d: REVERT v117a(0x0), v117a(0x0)

    Begin block 0x117e
    prev=[0x1140], succ=[0x11589]
    =================================
    0x1182: v1182 = EQ v116e, v4ce
    0x1189: JUMP v4c6(0x11589)

    Begin block 0x11589
    prev=[0x117e], succ=[]
    =================================
    0x1158a: v1158a(0x40) = CONST 
    0x1158d: v1158d = MLOAD v1158a(0x40)
    0x1158f: v1158f = ISZERO v1182
    0x11590: v11590 = ISZERO v1158f
    0x11592: MSTORE v1158d, v11590
    0x11593: v11593 = MLOAD v1158a(0x40)
    0x11597: v11597 = SUB v1158d, v11593
    0x11598: v11598(0x20) = CONST 
    0x1159a: v1159a = ADD v11598(0x20), v11597
    0x1159c: RETURN v11593, v1159a

}

function _contract_voting()() public {
    Begin block 0x4d9
    prev=[], succ=[0x4e1, 0x4e5]
    =================================
    0x4da: v4da = CALLVALUE 
    0x4dc: v4dc = ISZERO v4da
    0x4dd: v4dd(0x4e5) = CONST 
    0x4e0: JUMPI v4dd(0x4e5), v4dc

    Begin block 0x4e1
    prev=[0x4d9], succ=[]
    =================================
    0x4e1: v4e1(0x0) = CONST 
    0x4e4: REVERT v4e1(0x0), v4e1(0x0)

    Begin block 0x4e5
    prev=[0x4d9], succ=[0x115bc]
    =================================
    0x4e7: v4e7(0x115bc) = CONST 
    0x4ea: v4ea(0x118a) = CONST 
    0x4ed: v4ed_0 = CALLPRIVATE v4ea(0x118a), v4e7(0x115bc)

    Begin block 0x115bc
    prev=[0x4e5], succ=[]
    =================================
    0x115bd: v115bd(0x40) = CONST 
    0x115c0: v115c0 = MLOAD v115bd(0x40)
    0x115c1: v115c1(0x1) = CONST 
    0x115c3: v115c3(0xa0) = CONST 
    0x115c5: v115c5(0x2) = CONST 
    0x115c7: v115c7(0x10000000000000000000000000000000000000000) = EXP v115c5(0x2), v115c3(0xa0)
    0x115c8: v115c8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v115c7(0x10000000000000000000000000000000000000000), v115c1(0x1)
    0x115cb: v115cb = AND v4ed_0, v115c8(0xffffffffffffffffffffffffffffffffffffffff)
    0x115cd: MSTORE v115c0, v115cb
    0x115ce: v115ce = MLOAD v115bd(0x40)
    0x115d2: v115d2 = SUB v115c0, v115ce
    0x115d3: v115d3(0x20) = CONST 
    0x115d5: v115d5 = ADD v115d3(0x20), v115d2
    0x115d7: RETURN v115ce, v115d5

}

function epochCount()() public {
    Begin block 0x4ee
    prev=[], succ=[0x4f6, 0x4fa]
    =================================
    0x4ef: v4ef = CALLVALUE 
    0x4f1: v4f1 = ISZERO v4ef
    0x4f2: v4f2(0x4fa) = CONST 
    0x4f5: JUMPI v4f2(0x4fa), v4f1

    Begin block 0x4f6
    prev=[0x4ee], succ=[]
    =================================
    0x4f6: v4f6(0x0) = CONST 
    0x4f9: REVERT v4f6(0x0), v4f6(0x0)

    Begin block 0x4fa
    prev=[0x4ee], succ=[0x11e9]
    =================================
    0x4fc: v4fc(0x115f7) = CONST 
    0x4ff: v4ff(0x11e9) = CONST 
    0x502: JUMP v4ff(0x11e9)

    Begin block 0x11e9
    prev=[0x4fa], succ=[0x115f7]
    =================================
    0x11ea: v11ea(0xb) = CONST 
    0x11ec: v11ec = SLOAD v11ea(0xb)
    0x11ee: JUMP v4fc(0x115f7)

    Begin block 0x115f7
    prev=[0x11e9], succ=[]
    =================================
    0x115f8: v115f8(0x40) = CONST 
    0x115fb: v115fb = MLOAD v115f8(0x40)
    0x115fe: MSTORE v115fb, v11ec
    0x115ff: v115ff = MLOAD v115f8(0x40)
    0x11603: v11603 = SUB v115fb, v115ff
    0x11604: v11604(0x20) = CONST 
    0x11606: v11606 = ADD v11604(0x20), v11603
    0x11608: RETURN v115ff, v11606

}

function ACTIVE_STATE()() public {
    Begin block 0x503
    prev=[], succ=[0x50b, 0x50f]
    =================================
    0x504: v504 = CALLVALUE 
    0x506: v506 = ISZERO v504
    0x507: v507(0x50f) = CONST 
    0x50a: JUMPI v507(0x50f), v506

    Begin block 0x50b
    prev=[0x503], succ=[]
    =================================
    0x50b: v50b(0x0) = CONST 
    0x50e: REVERT v50b(0x0), v50b(0x0)

    Begin block 0x50f
    prev=[0x503], succ=[0x11ef]
    =================================
    0x511: v511(0x11628) = CONST 
    0x514: v514(0x11ef) = CONST 
    0x517: JUMP v514(0x11ef)

    Begin block 0x11ef
    prev=[0x50f], succ=[0x11628]
    =================================
    0x11f0: v11f0(0x21) = CONST 
    0x11f2: v11f2 = SLOAD v11f0(0x21)
    0x11f3: v11f3(0x10000000000000000000000000000000000000000) = CONST 
    0x120a: v120a = DIV v11f2, v11f3(0x10000000000000000000000000000000000000000)
    0x120b: v120b(0xff) = CONST 
    0x120d: v120d = AND v120b(0xff), v120a
    0x120f: JUMP v511(0x11628)

    Begin block 0x11628
    prev=[0x11ef], succ=[]
    =================================
    0x11629: v11629(0x40) = CONST 
    0x1162c: v1162c = MLOAD v11629(0x40)
    0x1162e: v1162e = ISZERO v120d
    0x1162f: v1162f = ISZERO v1162e
    0x11631: MSTORE v1162c, v1162f
    0x11632: v11632 = MLOAD v11629(0x40)
    0x11636: v11636 = SUB v1162c, v11632
    0x11637: v11637(0x20) = CONST 
    0x11639: v11639 = ADD v11637(0x20), v11636
    0x1163b: RETURN v11632, v11639

}

function _MAXIMUM_TARGET()() public {
    Begin block 0x518
    prev=[], succ=[0x520, 0x524]
    =================================
    0x519: v519 = CALLVALUE 
    0x51b: v51b = ISZERO v519
    0x51c: v51c(0x524) = CONST 
    0x51f: JUMPI v51c(0x524), v51b

    Begin block 0x520
    prev=[0x518], succ=[]
    =================================
    0x520: v520(0x0) = CONST 
    0x523: REVERT v520(0x0), v520(0x0)

    Begin block 0x524
    prev=[0x518], succ=[0x1210]
    =================================
    0x526: v526(0x1165b) = CONST 
    0x529: v529(0x1210) = CONST 
    0x52c: JUMP v529(0x1210)

    Begin block 0x1210
    prev=[0x524], succ=[0x1165b]
    =================================
    0x1211: v1211(0xf) = CONST 
    0x1213: v1213 = SLOAD v1211(0xf)
    0x1215: JUMP v526(0x1165b)

    Begin block 0x1165b
    prev=[0x1210], succ=[]
    =================================
    0x1165c: v1165c(0x40) = CONST 
    0x1165f: v1165f = MLOAD v1165c(0x40)
    0x11662: MSTORE v1165f, v1213
    0x11663: v11663 = MLOAD v1165c(0x40)
    0x11667: v11667 = SUB v1165f, v11663
    0x11668: v11668(0x20) = CONST 
    0x1166a: v1166a = ADD v11668(0x20), v11667
    0x1166c: RETURN v11663, v1166a

}

function challengeNumber()() public {
    Begin block 0x52d
    prev=[], succ=[0x535, 0x539]
    =================================
    0x52e: v52e = CALLVALUE 
    0x530: v530 = ISZERO v52e
    0x531: v531(0x539) = CONST 
    0x534: JUMPI v531(0x539), v530

    Begin block 0x535
    prev=[0x52d], succ=[]
    =================================
    0x535: v535(0x0) = CONST 
    0x538: REVERT v535(0x0), v535(0x0)

    Begin block 0x539
    prev=[0x52d], succ=[0x1216]
    =================================
    0x53b: v53b(0x1168c) = CONST 
    0x53e: v53e(0x1216) = CONST 
    0x541: JUMP v53e(0x1216)

    Begin block 0x1216
    prev=[0x539], succ=[0x1168c]
    =================================
    0x1217: v1217(0x19) = CONST 
    0x1219: v1219 = SLOAD v1217(0x19)
    0x121b: JUMP v53b(0x1168c)

    Begin block 0x1168c
    prev=[0x1216], succ=[]
    =================================
    0x1168d: v1168d(0x40) = CONST 
    0x11690: v11690 = MLOAD v1168d(0x40)
    0x11693: MSTORE v11690, v1219
    0x11694: v11694 = MLOAD v1168d(0x40)
    0x11698: v11698 = SUB v11690, v11694
    0x11699: v11699(0x20) = CONST 
    0x1169b: v1169b = ADD v11699(0x20), v11698
    0x1169d: RETURN v11694, v1169b

}

function owner()() public {
    Begin block 0x542
    prev=[], succ=[0x54a, 0x54e]
    =================================
    0x543: v543 = CALLVALUE 
    0x545: v545 = ISZERO v543
    0x546: v546(0x54e) = CONST 
    0x549: JUMPI v546(0x54e), v545

    Begin block 0x54a
    prev=[0x542], succ=[]
    =================================
    0x54a: v54a(0x0) = CONST 
    0x54d: REVERT v54a(0x0), v54a(0x0)

    Begin block 0x54e
    prev=[0x542], succ=[0x121c]
    =================================
    0x550: v550(0x116bd) = CONST 
    0x553: v553(0x121c) = CONST 
    0x556: JUMP v553(0x121c)

    Begin block 0x121c
    prev=[0x54e], succ=[0x116bd]
    =================================
    0x121d: v121d(0x0) = CONST 
    0x121f: v121f = SLOAD v121d(0x0)
    0x1220: v1220(0x1) = CONST 
    0x1222: v1222(0xa0) = CONST 
    0x1224: v1224(0x2) = CONST 
    0x1226: v1226(0x10000000000000000000000000000000000000000) = EXP v1224(0x2), v1222(0xa0)
    0x1227: v1227(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1226(0x10000000000000000000000000000000000000000), v1220(0x1)
    0x1228: v1228 = AND v1227(0xffffffffffffffffffffffffffffffffffffffff), v121f
    0x122a: JUMP v550(0x116bd)

    Begin block 0x116bd
    prev=[0x121c], succ=[]
    =================================
    0x116be: v116be(0x40) = CONST 
    0x116c1: v116c1 = MLOAD v116be(0x40)
    0x116c2: v116c2(0x1) = CONST 
    0x116c4: v116c4(0xa0) = CONST 
    0x116c6: v116c6(0x2) = CONST 
    0x116c8: v116c8(0x10000000000000000000000000000000000000000) = EXP v116c6(0x2), v116c4(0xa0)
    0x116c9: v116c9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v116c8(0x10000000000000000000000000000000000000000), v116c2(0x1)
    0x116cc: v116cc = AND v1228, v116c9(0xffffffffffffffffffffffffffffffffffffffff)
    0x116ce: MSTORE v116c1, v116cc
    0x116cf: v116cf = MLOAD v116be(0x40)
    0x116d3: v116d3 = SUB v116c1, v116cf
    0x116d4: v116d4(0x20) = CONST 
    0x116d6: v116d6 = ADD v116d4(0x20), v116d3
    0x116d8: RETURN v116cf, v116d6

}

function statistics()() public {
    Begin block 0x557
    prev=[], succ=[0x55f, 0x563]
    =================================
    0x558: v558 = CALLVALUE 
    0x55a: v55a = ISZERO v558
    0x55b: v55b(0x563) = CONST 
    0x55e: JUMPI v55b(0x563), v55a

    Begin block 0x55f
    prev=[0x557], succ=[]
    =================================
    0x55f: v55f(0x0) = CONST 
    0x562: REVERT v55f(0x0), v55f(0x0)

    Begin block 0x563
    prev=[0x557], succ=[0x122b]
    =================================
    0x565: v565(0x56c) = CONST 
    0x568: v568(0x122b) = CONST 
    0x56b: JUMP v568(0x122b)

    Begin block 0x122b
    prev=[0x563], succ=[0x56c]
    =================================
    0x122c: v122c(0x1c) = CONST 
    0x122e: v122e = SLOAD v122c(0x1c)
    0x122f: v122f(0x1d) = CONST 
    0x1231: v1231 = SLOAD v122f(0x1d)
    0x1232: v1232(0x1e) = CONST 
    0x1234: v1234 = SLOAD v1232(0x1e)
    0x1235: v1235(0x1f) = CONST 
    0x1237: v1237 = SLOAD v1235(0x1f)
    0x1238: v1238(0x1) = CONST 
    0x123a: v123a(0xa0) = CONST 
    0x123c: v123c(0x2) = CONST 
    0x123e: v123e(0x10000000000000000000000000000000000000000) = EXP v123c(0x2), v123a(0xa0)
    0x123f: v123f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v123e(0x10000000000000000000000000000000000000000), v1238(0x1)
    0x1242: v1242 = AND v122e, v123f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1245: JUMP v565(0x56c)

    Begin block 0x56c
    prev=[0x122b], succ=[]
    =================================
    0x56d: v56d(0x40) = CONST 
    0x570: v570 = MLOAD v56d(0x40)
    0x571: v571(0x1) = CONST 
    0x573: v573(0xa0) = CONST 
    0x575: v575(0x2) = CONST 
    0x577: v577(0x10000000000000000000000000000000000000000) = EXP v575(0x2), v573(0xa0)
    0x578: v578(0xffffffffffffffffffffffffffffffffffffffff) = SUB v577(0x10000000000000000000000000000000000000000), v571(0x1)
    0x57b: v57b = AND v1242, v578(0xffffffffffffffffffffffffffffffffffffffff)
    0x57d: MSTORE v570, v57b
    0x57e: v57e(0x20) = CONST 
    0x581: v581 = ADD v570, v57e(0x20)
    0x585: MSTORE v581, v1231
    0x588: v588 = ADD v56d(0x40), v570
    0x58c: MSTORE v588, v1234
    0x58d: v58d(0x60) = CONST 
    0x590: v590 = ADD v570, v58d(0x60)
    0x591: MSTORE v590, v1237
    0x592: v592 = MLOAD v56d(0x40)
    0x596: v596 = SUB v570, v592
    0x597: v597(0x80) = CONST 
    0x599: v599 = ADD v597(0x80), v596
    0x59b: RETURN v592, v599

}

function gasPriceLimit()() public {
    Begin block 0x59c
    prev=[], succ=[0x5a4, 0x5a8]
    =================================
    0x59d: v59d = CALLVALUE 
    0x59f: v59f = ISZERO v59d
    0x5a0: v5a0(0x5a8) = CONST 
    0x5a3: JUMPI v5a0(0x5a8), v59f

    Begin block 0x5a4
    prev=[0x59c], succ=[]
    =================================
    0x5a4: v5a4(0x0) = CONST 
    0x5a7: REVERT v5a4(0x0), v5a4(0x0)

    Begin block 0x5a8
    prev=[0x59c], succ=[0x1246]
    =================================
    0x5aa: v5aa(0x116f8) = CONST 
    0x5ad: v5ad(0x1246) = CONST 
    0x5b0: JUMP v5ad(0x1246)

    Begin block 0x1246
    prev=[0x5a8], succ=[0x116f8]
    =================================
    0x1247: v1247(0x23) = CONST 
    0x1249: v1249 = SLOAD v1247(0x23)
    0x124b: JUMP v5aa(0x116f8)

    Begin block 0x116f8
    prev=[0x1246], succ=[]
    =================================
    0x116f9: v116f9(0x40) = CONST 
    0x116fc: v116fc = MLOAD v116f9(0x40)
    0x116ff: MSTORE v116fc, v1249
    0x11700: v11700 = MLOAD v116f9(0x40)
    0x11704: v11704 = SUB v116fc, v11700
    0x11705: v11705(0x20) = CONST 
    0x11707: v11707 = ADD v11705(0x20), v11704
    0x11709: RETURN v11700, v11707

}

function getMintDigest(uint256,bytes32,bytes32)() public {
    Begin block 0x5b1
    prev=[], succ=[0x5b9, 0x5bd]
    =================================
    0x5b2: v5b2 = CALLVALUE 
    0x5b4: v5b4 = ISZERO v5b2
    0x5b5: v5b5(0x5bd) = CONST 
    0x5b8: JUMPI v5b5(0x5bd), v5b4

    Begin block 0x5b9
    prev=[0x5b1], succ=[]
    =================================
    0x5b9: v5b9(0x0) = CONST 
    0x5bc: REVERT v5b9(0x0), v5b9(0x0)

    Begin block 0x5bd
    prev=[0x5b1], succ=[0x124c]
    =================================
    0x5bf: v5bf(0x11729) = CONST 
    0x5c2: v5c2(0x4) = CONST 
    0x5c4: v5c4 = CALLDATALOAD v5c2(0x4)
    0x5c5: v5c5(0x24) = CONST 
    0x5c7: v5c7 = CALLDATALOAD v5c5(0x24)
    0x5c8: v5c8(0x44) = CONST 
    0x5ca: v5ca = CALLDATALOAD v5c8(0x44)
    0x5cb: v5cb(0x124c) = CONST 
    0x5ce: JUMP v5cb(0x124c)

    Begin block 0x124c
    prev=[0x5bd], succ=[0x11729]
    =================================
    0x124d: v124d(0x40) = CONST 
    0x1250: v1250 = MLOAD v124d(0x40)
    0x1253: MSTORE v1250, v5ca
    0x1254: v1254(0x1000000000000000000000000) = CONST 
    0x1262: v1262 = CALLER 
    0x1263: v1263 = MUL v1262, v1254(0x1000000000000000000000000)
    0x1264: v1264(0x20) = CONST 
    0x1267: v1267 = ADD v1250, v1264(0x20)
    0x1268: MSTORE v1267, v1263
    0x1269: v1269(0x34) = CONST 
    0x126c: v126c = ADD v1250, v1269(0x34)
    0x126f: MSTORE v126c, v5c4
    0x1271: v1271 = MLOAD v124d(0x40)
    0x1275: v1275 = SUB v1250, v1271
    0x1276: v1276(0x54) = CONST 
    0x1278: v1278 = ADD v1276(0x54), v1275
    0x127a: v127a = SHA3 v1271, v1278
    0x1280: JUMP v5bf(0x11729)

    Begin block 0x11729
    prev=[0x124c], succ=[]
    =================================
    0x1172a: v1172a(0x40) = CONST 
    0x1172d: v1172d = MLOAD v1172a(0x40)
    0x11730: MSTORE v1172d, v127a
    0x11731: v11731 = MLOAD v1172a(0x40)
    0x11735: v11735 = SUB v1172d, v11731
    0x11736: v11736(0x20) = CONST 
    0x11738: v11738 = ADD v11736(0x20), v11735
    0x1173a: RETURN v11731, v11738

}

function _contract_masternode()() public {
    Begin block 0x5cf
    prev=[], succ=[0x5d7, 0x5db]
    =================================
    0x5d0: v5d0 = CALLVALUE 
    0x5d2: v5d2 = ISZERO v5d0
    0x5d3: v5d3(0x5db) = CONST 
    0x5d6: JUMPI v5d3(0x5db), v5d2

    Begin block 0x5d7
    prev=[0x5cf], succ=[]
    =================================
    0x5d7: v5d7(0x0) = CONST 
    0x5da: REVERT v5d7(0x0), v5d7(0x0)

    Begin block 0x5db
    prev=[0x5cf], succ=[0x1175a]
    =================================
    0x5dd: v5dd(0x1175a) = CONST 
    0x5e0: v5e0(0x1281) = CONST 
    0x5e3: v5e3_0 = CALLPRIVATE v5e0(0x1281), v5dd(0x1175a)

    Begin block 0x1175a
    prev=[0x5db], succ=[]
    =================================
    0x1175b: v1175b(0x40) = CONST 
    0x1175e: v1175e = MLOAD v1175b(0x40)
    0x1175f: v1175f(0x1) = CONST 
    0x11761: v11761(0xa0) = CONST 
    0x11763: v11763(0x2) = CONST 
    0x11765: v11765(0x10000000000000000000000000000000000000000) = EXP v11763(0x2), v11761(0xa0)
    0x11766: v11766(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11765(0x10000000000000000000000000000000000000000), v1175f(0x1)
    0x11769: v11769 = AND v5e3_0, v11766(0xffffffffffffffffffffffffffffffffffffffff)
    0x1176b: MSTORE v1175e, v11769
    0x1176c: v1176c = MLOAD v1175b(0x40)
    0x11770: v11770 = SUB v1175e, v1176c
    0x11771: v11771(0x20) = CONST 
    0x11773: v11773 = ADD v11771(0x20), v11770
    0x11775: RETURN v1176c, v11773

}

function QUOTIENT_LIMIT()() public {
    Begin block 0x5e4
    prev=[], succ=[0x5ec, 0x5f0]
    =================================
    0x5e5: v5e5 = CALLVALUE 
    0x5e7: v5e7 = ISZERO v5e5
    0x5e8: v5e8(0x5f0) = CONST 
    0x5eb: JUMPI v5e8(0x5f0), v5e7

    Begin block 0x5ec
    prev=[0x5e4], succ=[]
    =================================
    0x5ec: v5ec(0x0) = CONST 
    0x5ef: REVERT v5ec(0x0), v5ec(0x0)

    Begin block 0x5f0
    prev=[0x5e4], succ=[0x12e0]
    =================================
    0x5f2: v5f2(0x11795) = CONST 
    0x5f5: v5f5(0x12e0) = CONST 
    0x5f8: JUMP v5f5(0x12e0)

    Begin block 0x12e0
    prev=[0x5f0], succ=[0x11795]
    =================================
    0x12e1: v12e1(0x16) = CONST 
    0x12e3: v12e3 = SLOAD v12e1(0x16)
    0x12e5: JUMP v5f2(0x11795)

    Begin block 0x11795
    prev=[0x12e0], succ=[]
    =================================
    0x11796: v11796(0x40) = CONST 
    0x11799: v11799 = MLOAD v11796(0x40)
    0x1179c: MSTORE v11799, v12e3
    0x1179d: v1179d = MLOAD v11796(0x40)
    0x117a1: v117a1 = SUB v11799, v1179d
    0x117a2: v117a2(0x20) = CONST 
    0x117a4: v117a4 = ADD v117a2(0x20), v117a1
    0x117a6: RETURN v1179d, v117a4

}

function _contract_token()() public {
    Begin block 0x5f9
    prev=[], succ=[0x601, 0x605]
    =================================
    0x5fa: v5fa = CALLVALUE 
    0x5fc: v5fc = ISZERO v5fa
    0x5fd: v5fd(0x605) = CONST 
    0x600: JUMPI v5fd(0x605), v5fc

    Begin block 0x601
    prev=[0x5f9], succ=[]
    =================================
    0x601: v601(0x0) = CONST 
    0x604: REVERT v601(0x0), v601(0x0)

    Begin block 0x605
    prev=[0x5f9], succ=[0x117c6]
    =================================
    0x607: v607(0x117c6) = CONST 
    0x60a: v60a(0x12e6) = CONST 
    0x60d: v60d_0 = CALLPRIVATE v60a(0x12e6), v607(0x117c6)

    Begin block 0x117c6
    prev=[0x605], succ=[]
    =================================
    0x117c7: v117c7(0x40) = CONST 
    0x117ca: v117ca = MLOAD v117c7(0x40)
    0x117cb: v117cb(0x1) = CONST 
    0x117cd: v117cd(0xa0) = CONST 
    0x117cf: v117cf(0x2) = CONST 
    0x117d1: v117d1(0x10000000000000000000000000000000000000000) = EXP v117cf(0x2), v117cd(0xa0)
    0x117d2: v117d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v117d1(0x10000000000000000000000000000000000000000), v117cb(0x1)
    0x117d5: v117d5 = AND v60d_0, v117d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x117d7: MSTORE v117ca, v117d5
    0x117d8: v117d8 = MLOAD v117c7(0x40)
    0x117dc: v117dc = SUB v117ca, v117d8
    0x117dd: v117dd(0x20) = CONST 
    0x117df: v117df = ADD v117dd(0x20), v117dc
    0x117e1: RETURN v117d8, v117df

}

function _internalMod()() public {
    Begin block 0x60e
    prev=[], succ=[0x616, 0x61a]
    =================================
    0x60f: v60f = CALLVALUE 
    0x611: v611 = ISZERO v60f
    0x612: v612(0x61a) = CONST 
    0x615: JUMPI v612(0x61a), v611

    Begin block 0x616
    prev=[0x60e], succ=[]
    =================================
    0x616: v616(0x0) = CONST 
    0x619: REVERT v616(0x0), v616(0x0)

    Begin block 0x61a
    prev=[0x60e], succ=[0x1345]
    =================================
    0x61c: v61c(0x11801) = CONST 
    0x61f: v61f(0x1345) = CONST 
    0x622: JUMP v61f(0x1345)

    Begin block 0x1345
    prev=[0x61a], succ=[0x11801]
    =================================
    0x1346: v1346(0x1) = CONST 
    0x1348: v1348 = SLOAD v1346(0x1)
    0x1349: v1349(0x1) = CONST 
    0x134b: v134b(0xa0) = CONST 
    0x134d: v134d(0x2) = CONST 
    0x134f: v134f(0x10000000000000000000000000000000000000000) = EXP v134d(0x2), v134b(0xa0)
    0x1350: v1350(0xffffffffffffffffffffffffffffffffffffffff) = SUB v134f(0x10000000000000000000000000000000000000000), v1349(0x1)
    0x1351: v1351 = AND v1350(0xffffffffffffffffffffffffffffffffffffffff), v1348
    0x1353: JUMP v61c(0x11801)

    Begin block 0x11801
    prev=[0x1345], succ=[]
    =================================
    0x11802: v11802(0x40) = CONST 
    0x11805: v11805 = MLOAD v11802(0x40)
    0x11806: v11806(0x1) = CONST 
    0x11808: v11808(0xa0) = CONST 
    0x1180a: v1180a(0x2) = CONST 
    0x1180c: v1180c(0x10000000000000000000000000000000000000000) = EXP v1180a(0x2), v11808(0xa0)
    0x1180d: v1180d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1180c(0x10000000000000000000000000000000000000000), v11806(0x1)
    0x11810: v11810 = AND v1351, v1180d(0xffffffffffffffffffffffffffffffffffffffff)
    0x11812: MSTORE v11805, v11810
    0x11813: v11813 = MLOAD v11802(0x40)
    0x11817: v11817 = SUB v11805, v11813
    0x11818: v11818(0x20) = CONST 
    0x1181a: v1181a = ADD v11818(0x20), v11817
    0x1181c: RETURN v11813, v1181a

}

function latestDifficultyPeriodStarted()() public {
    Begin block 0x623
    prev=[], succ=[0x62b, 0x62f]
    =================================
    0x624: v624 = CALLVALUE 
    0x626: v626 = ISZERO v624
    0x627: v627(0x62f) = CONST 
    0x62a: JUMPI v627(0x62f), v626

    Begin block 0x62b
    prev=[0x623], succ=[]
    =================================
    0x62b: v62b(0x0) = CONST 
    0x62e: REVERT v62b(0x0), v62b(0x0)

    Begin block 0x62f
    prev=[0x623], succ=[0x1354]
    =================================
    0x631: v631(0x1183c) = CONST 
    0x634: v634(0x1354) = CONST 
    0x637: JUMP v634(0x1354)

    Begin block 0x1354
    prev=[0x62f], succ=[0x1183c]
    =================================
    0x1355: v1355(0xa) = CONST 
    0x1357: v1357 = SLOAD v1355(0xa)
    0x1359: JUMP v631(0x1183c)

    Begin block 0x1183c
    prev=[0x1354], succ=[]
    =================================
    0x1183d: v1183d(0x40) = CONST 
    0x11840: v11840 = MLOAD v1183d(0x40)
    0x11843: MSTORE v11840, v1357
    0x11844: v11844 = MLOAD v1183d(0x40)
    0x11848: v11848 = SUB v11840, v11844
    0x11849: v11849(0x20) = CONST 
    0x1184b: v1184b = ADD v11849(0x20), v11848
    0x1184d: RETURN v11844, v1184b

}

function blocksPerReadjustment()() public {
    Begin block 0x638
    prev=[], succ=[0x640, 0x644]
    =================================
    0x639: v639 = CALLVALUE 
    0x63b: v63b = ISZERO v639
    0x63c: v63c(0x644) = CONST 
    0x63f: JUMPI v63c(0x644), v63b

    Begin block 0x640
    prev=[0x638], succ=[]
    =================================
    0x640: v640(0x0) = CONST 
    0x643: REVERT v640(0x0), v640(0x0)

    Begin block 0x644
    prev=[0x638], succ=[0x135a]
    =================================
    0x646: v646(0x1186d) = CONST 
    0x649: v649(0x135a) = CONST 
    0x64c: JUMP v649(0x135a)

    Begin block 0x135a
    prev=[0x644], succ=[0x1186d]
    =================================
    0x135b: v135b(0xd) = CONST 
    0x135d: v135d = SLOAD v135b(0xd)
    0x135f: JUMP v646(0x1186d)

    Begin block 0x1186d
    prev=[0x135a], succ=[]
    =================================
    0x1186e: v1186e(0x40) = CONST 
    0x11871: v11871 = MLOAD v1186e(0x40)
    0x11874: MSTORE v11871, v135d
    0x11875: v11875 = MLOAD v1186e(0x40)
    0x11879: v11879 = SUB v11871, v11875
    0x1187a: v1187a(0x20) = CONST 
    0x1187c: v1187c = ADD v1187a(0x20), v11879
    0x1187e: RETURN v11875, v1187c

}

function _MINIMUM_TARGET()() public {
    Begin block 0x64d
    prev=[], succ=[0x655, 0x659]
    =================================
    0x64e: v64e = CALLVALUE 
    0x650: v650 = ISZERO v64e
    0x651: v651(0x659) = CONST 
    0x654: JUMPI v651(0x659), v650

    Begin block 0x655
    prev=[0x64d], succ=[]
    =================================
    0x655: v655(0x0) = CONST 
    0x658: REVERT v655(0x0), v655(0x0)

    Begin block 0x659
    prev=[0x64d], succ=[0x1360]
    =================================
    0x65b: v65b(0x1189e) = CONST 
    0x65e: v65e(0x1360) = CONST 
    0x661: JUMP v65e(0x1360)

    Begin block 0x1360
    prev=[0x659], succ=[0x1189e]
    =================================
    0x1361: v1361(0xe) = CONST 
    0x1363: v1363 = SLOAD v1361(0xe)
    0x1365: JUMP v65b(0x1189e)

    Begin block 0x1189e
    prev=[0x1360], succ=[]
    =================================
    0x1189f: v1189f(0x40) = CONST 
    0x118a2: v118a2 = MLOAD v1189f(0x40)
    0x118a5: MSTORE v118a2, v1363
    0x118a6: v118a6 = MLOAD v1189f(0x40)
    0x118aa: v118aa = SUB v118a2, v118a6
    0x118ab: v118ab(0x20) = CONST 
    0x118ad: v118ad = ADD v118ab(0x20), v118aa
    0x118af: RETURN v118a6, v118ad

}

function transferOwnership(address)() public {
    Begin block 0x662
    prev=[], succ=[0x66a, 0x66e]
    =================================
    0x663: v663 = CALLVALUE 
    0x665: v665 = ISZERO v663
    0x666: v666(0x66e) = CONST 
    0x669: JUMPI v666(0x66e), v665

    Begin block 0x66a
    prev=[0x662], succ=[]
    =================================
    0x66a: v66a(0x0) = CONST 
    0x66d: REVERT v66a(0x0), v66a(0x0)

    Begin block 0x66e
    prev=[0x662], succ=[0x118cf]
    =================================
    0x670: v670(0x118cf) = CONST 
    0x673: v673(0x1) = CONST 
    0x675: v675(0xa0) = CONST 
    0x677: v677(0x2) = CONST 
    0x679: v679(0x10000000000000000000000000000000000000000) = EXP v677(0x2), v675(0xa0)
    0x67a: v67a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v679(0x10000000000000000000000000000000000000000), v673(0x1)
    0x67b: v67b(0x4) = CONST 
    0x67d: v67d = CALLDATALOAD v67b(0x4)
    0x67e: v67e = AND v67d, v67a(0xffffffffffffffffffffffffffffffffffffffff)
    0x67f: v67f(0x1366) = CONST 
    0x682: CALLPRIVATE v67f(0x1366), v67e, v670(0x118cf)

    Begin block 0x118cf
    prev=[0x66e], succ=[]
    =================================
    0x118d0: STOP 

}

function tokenInterface()() public {
    Begin block 0x683
    prev=[], succ=[0x68b, 0x68f]
    =================================
    0x684: v684 = CALLVALUE 
    0x686: v686 = ISZERO v684
    0x687: v687(0x68f) = CONST 
    0x68a: JUMPI v687(0x68f), v686

    Begin block 0x68b
    prev=[0x683], succ=[]
    =================================
    0x68b: v68b(0x0) = CONST 
    0x68e: REVERT v68b(0x0), v68b(0x0)

    Begin block 0x68f
    prev=[0x683], succ=[0x1386]
    =================================
    0x691: v691(0x118f0) = CONST 
    0x694: v694(0x1386) = CONST 
    0x697: JUMP v694(0x1386)

    Begin block 0x1386
    prev=[0x68f], succ=[0x118f0]
    =================================
    0x1387: v1387(0x20) = CONST 
    0x1389: v1389 = SLOAD v1387(0x20)
    0x138a: v138a(0x1) = CONST 
    0x138c: v138c(0xa0) = CONST 
    0x138e: v138e(0x2) = CONST 
    0x1390: v1390(0x10000000000000000000000000000000000000000) = EXP v138e(0x2), v138c(0xa0)
    0x1391: v1391(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1390(0x10000000000000000000000000000000000000000), v138a(0x1)
    0x1392: v1392 = AND v1391(0xffffffffffffffffffffffffffffffffffffffff), v1389
    0x1394: JUMP v691(0x118f0)

    Begin block 0x118f0
    prev=[0x1386], succ=[]
    =================================
    0x118f1: v118f1(0x40) = CONST 
    0x118f4: v118f4 = MLOAD v118f1(0x40)
    0x118f5: v118f5(0x1) = CONST 
    0x118f7: v118f7(0xa0) = CONST 
    0x118f9: v118f9(0x2) = CONST 
    0x118fb: v118fb(0x10000000000000000000000000000000000000000) = EXP v118f9(0x2), v118f7(0xa0)
    0x118fc: v118fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v118fb(0x10000000000000000000000000000000000000000), v118f5(0x1)
    0x118ff: v118ff = AND v1392, v118fc(0xffffffffffffffffffffffffffffffffffffffff)
    0x11901: MSTORE v118f4, v118ff
    0x11902: v11902 = MLOAD v118f1(0x40)
    0x11906: v11906 = SUB v118f4, v11902
    0x11907: v11907(0x20) = CONST 
    0x11909: v11909 = ADD v11907(0x20), v11906
    0x1190b: RETURN v11902, v11909

}

function setGasPriceLimit(uint8)() public {
    Begin block 0x698
    prev=[], succ=[0x6a0, 0x6a4]
    =================================
    0x699: v699 = CALLVALUE 
    0x69b: v69b = ISZERO v699
    0x69c: v69c(0x6a4) = CONST 
    0x69f: JUMPI v69c(0x6a4), v69b

    Begin block 0x6a0
    prev=[0x698], succ=[]
    =================================
    0x6a0: v6a0(0x0) = CONST 
    0x6a3: REVERT v6a0(0x0), v6a0(0x0)

    Begin block 0x6a4
    prev=[0x698], succ=[0x1395]
    =================================
    0x6a6: v6a6(0x1192b) = CONST 
    0x6a9: v6a9(0xff) = CONST 
    0x6ab: v6ab(0x4) = CONST 
    0x6ad: v6ad = CALLDATALOAD v6ab(0x4)
    0x6ae: v6ae = AND v6ad, v6a9(0xff)
    0x6af: v6af(0x1395) = CONST 
    0x6b2: JUMP v6af(0x1395)

    Begin block 0x1395
    prev=[0x6a4], succ=[0x13a8, 0x13ac]
    =================================
    0x1396: v1396(0x0) = CONST 
    0x1398: v1398 = SLOAD v1396(0x0)
    0x1399: v1399(0x1) = CONST 
    0x139b: v139b(0xa0) = CONST 
    0x139d: v139d(0x2) = CONST 
    0x139f: v139f(0x10000000000000000000000000000000000000000) = EXP v139d(0x2), v139b(0xa0)
    0x13a0: v13a0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v139f(0x10000000000000000000000000000000000000000), v1399(0x1)
    0x13a1: v13a1 = AND v13a0(0xffffffffffffffffffffffffffffffffffffffff), v1398
    0x13a2: v13a2 = CALLER 
    0x13a3: v13a3 = EQ v13a2, v13a1
    0x13a4: v13a4(0x13ac) = CONST 
    0x13a7: JUMPI v13a4(0x13ac), v13a3

    Begin block 0x13a8
    prev=[0x1395], succ=[]
    =================================
    0x13a8: v13a8(0x0) = CONST 
    0x13ab: REVERT v13a8(0x0), v13a8(0x0)

    Begin block 0x13ac
    prev=[0x1395], succ=[0x13b8, 0x13bc]
    =================================
    0x13ad: v13ad(0x0) = CONST 
    0x13af: v13af(0xff) = CONST 
    0x13b2: v13b2 = AND v6ae, v13af(0xff)
    0x13b3: v13b3 = GT v13b2, v13ad(0x0)
    0x13b4: v13b4(0x13bc) = CONST 
    0x13b7: JUMPI v13b4(0x13bc), v13b3

    Begin block 0x13b8
    prev=[0x13ac], succ=[]
    =================================
    0x13b8: v13b8(0x0) = CONST 
    0x13bb: REVERT v13b8(0x0), v13b8(0x0)

    Begin block 0x13bc
    prev=[0x13ac], succ=[0x1192b]
    =================================
    0x13bd: v13bd(0xff) = CONST 
    0x13c0: v13c0 = AND v6ae, v13bd(0xff)
    0x13c1: v13c1(0x23) = CONST 
    0x13c5: SSTORE v13c1(0x23), v13c0
    0x13c6: v13c6(0x40) = CONST 
    0x13c9: v13c9 = MLOAD v13c6(0x40)
    0x13cc: MSTORE v13c9, v13c0
    0x13cd: v13cd = MLOAD v13c6(0x40)
    0x13ce: v13ce(0xdfd0de69153615d091009f6a203a3188c76f7dbdccfcdb30ae401af52279dd48) = CONST 
    0x13f2: v13f2 = SUB v13c9, v13cd
    0x13f3: v13f3(0x20) = CONST 
    0x13f5: v13f5 = ADD v13f3(0x20), v13f2
    0x13f7: LOG1 v13cd, v13f5, v13ce(0xdfd0de69153615d091009f6a203a3188c76f7dbdccfcdb30ae401af52279dd48)
    0x13f9: JUMP v6a6(0x1192b)

    Begin block 0x1192b
    prev=[0x13bc], succ=[]
    =================================
    0x1192c: STOP 

}

function 0x6b9(v6b9arg0) private {
    Begin block 0x6b9
    prev=[], succ=[0x714, 0x7180x6b9]
    =================================
    0x6ba: v6ba(0x21) = CONST 
    0x6bc: v6bc = SLOAD v6ba(0x21)
    0x6bd: v6bd(0x40) = CONST 
    0x6c0: v6c0 = MLOAD v6bd(0x40)
    0x6c1: v6c1(0x1ad93a9b00000000000000000000000000000000000000000000000000000000) = CONST 
    0x6e3: MSTORE v6c0, v6c1(0x1ad93a9b00000000000000000000000000000000000000000000000000000000)
    0x6e5: v6e5 = MLOAD v6bd(0x40)
    0x6e6: v6e6(0x0) = CONST 
    0x6e9: v6e9(0x1) = CONST 
    0x6eb: v6eb(0xa0) = CONST 
    0x6ed: v6ed(0x2) = CONST 
    0x6ef: v6ef(0x10000000000000000000000000000000000000000) = EXP v6ed(0x2), v6eb(0xa0)
    0x6f0: v6f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ef(0x10000000000000000000000000000000000000000), v6e9(0x1)
    0x6f1: v6f1 = AND v6f0(0xffffffffffffffffffffffffffffffffffffffff), v6bc
    0x6f3: v6f3(0x1ad93a9b) = CONST 
    0x6f9: v6f9(0x4) = CONST 
    0x6fd: v6fd = ADD v6c0, v6f9(0x4)
    0x6ff: v6ff(0x20) = CONST 
    0x706: v706 = SUB v6c0, v6e5
    0x707: v707 = ADD v706, v6f9(0x4)
    0x70c: v70c = EXTCODESIZE v6f1
    0x70d: v70d = ISZERO v70c
    0x70f: v70f = ISZERO v70d
    0x710: v710(0x718) = CONST 
    0x713: JUMPI v710(0x718), v70f

    Begin block 0x714
    prev=[0x6b9], succ=[]
    =================================
    0x714: v714(0x0) = CONST 
    0x717: REVERT v714(0x0), v714(0x0)

    Begin block 0x7180x6b9
    prev=[0x6b9], succ=[0x7230x6b9, 0x72c0x6b9]
    =================================
    0x71a0x6b9: v6b971a = GAS 
    0x71b0x6b9: v6b971b = CALL v6b971a, v6f1, v6e6(0x0), v6e5, v707, v6e5, v6ff(0x20)
    0x71c0x6b9: v6b971c = ISZERO v6b971b
    0x71e0x6b9: v6b971e = ISZERO v6b971c
    0x71f0x6b9: v6b971f(0x72c) = CONST 
    0x7220x6b9: JUMPI v6b971f(0x72c), v6b971e

    Begin block 0x7230x6b9
    prev=[0x7180x6b9], succ=[]
    =================================
    0x7230x6b9: v6b9723 = RETURNDATASIZE 
    0x7240x6b9: v6b9724(0x0) = CONST 
    0x7270x6b9: RETURNDATACOPY v6b9724(0x0), v6b9724(0x0), v6b9723
    0x7280x6b9: v6b9728 = RETURNDATASIZE 
    0x7290x6b9: v6b9729(0x0) = CONST 
    0x72b0x6b9: REVERT v6b9729(0x0), v6b9728

    Begin block 0x72c0x6b9
    prev=[0x7180x6b9], succ=[0x73e0x6b9, 0x7420x6b9]
    =================================
    0x7310x6b9: v6b9731(0x40) = CONST 
    0x7330x6b9: v6b9733 = MLOAD v6b9731(0x40)
    0x7340x6b9: v6b9734 = RETURNDATASIZE 
    0x7350x6b9: v6b9735(0x20) = CONST 
    0x7380x6b9: v6b9738 = LT v6b9734, v6b9735(0x20)
    0x7390x6b9: v6b9739 = ISZERO v6b9738
    0x73a0x6b9: v6b973a(0x742) = CONST 
    0x73d0x6b9: JUMPI v6b973a(0x742), v6b9739

    Begin block 0x73e0x6b9
    prev=[0x72c0x6b9], succ=[]
    =================================
    0x73e0x6b9: v6b973e(0x0) = CONST 
    0x7410x6b9: REVERT v6b973e(0x0), v6b973e(0x0)

    Begin block 0x7420x6b9
    prev=[0x72c0x6b9], succ=[]
    =================================
    0x7440x6b9: v6b9744 = MLOAD v6b9733
    0x7480x6b9: RETURNPRIVATE v6b9arg0, v6b9744

}

function 0x749(v749arg0) private {
    Begin block 0x749
    prev=[], succ=[0x7a4, 0x7180x749]
    =================================
    0x74a: v74a(0x1) = CONST 
    0x74c: v74c = SLOAD v74a(0x1)
    0x74d: v74d(0x40) = CONST 
    0x750: v750 = MLOAD v74d(0x40)
    0x751: v751(0xde3321000000000000000000000000000000000000000000000000000000000) = CONST 
    0x773: MSTORE v750, v751(0xde3321000000000000000000000000000000000000000000000000000000000)
    0x775: v775 = MLOAD v74d(0x40)
    0x776: v776(0x0) = CONST 
    0x779: v779(0x1) = CONST 
    0x77b: v77b(0xa0) = CONST 
    0x77d: v77d(0x2) = CONST 
    0x77f: v77f(0x10000000000000000000000000000000000000000) = EXP v77d(0x2), v77b(0xa0)
    0x780: v780(0xffffffffffffffffffffffffffffffffffffffff) = SUB v77f(0x10000000000000000000000000000000000000000), v779(0x1)
    0x781: v781 = AND v780(0xffffffffffffffffffffffffffffffffffffffff), v74c
    0x783: v783(0xde33210) = CONST 
    0x789: v789(0x4) = CONST 
    0x78d: v78d = ADD v750, v789(0x4)
    0x78f: v78f(0x20) = CONST 
    0x796: v796 = SUB v750, v775
    0x797: v797 = ADD v796, v789(0x4)
    0x79c: v79c = EXTCODESIZE v781
    0x79d: v79d = ISZERO v79c
    0x79f: v79f = ISZERO v79d
    0x7a0: v7a0(0x718) = CONST 
    0x7a3: JUMPI v7a0(0x718), v79f

    Begin block 0x7a4
    prev=[0x749], succ=[]
    =================================
    0x7a4: v7a4(0x0) = CONST 
    0x7a7: REVERT v7a4(0x0), v7a4(0x0)

    Begin block 0x7180x749
    prev=[0x749], succ=[0x7230x749, 0x72c0x749]
    =================================
    0x71a0x749: v74971a = GAS 
    0x71b0x749: v74971b = CALL v74971a, v781, v776(0x0), v775, v797, v775, v78f(0x20)
    0x71c0x749: v74971c = ISZERO v74971b
    0x71e0x749: v74971e = ISZERO v74971c
    0x71f0x749: v74971f(0x72c) = CONST 
    0x7220x749: JUMPI v74971f(0x72c), v74971e

    Begin block 0x7230x749
    prev=[0x7180x749], succ=[]
    =================================
    0x7230x749: v749723 = RETURNDATASIZE 
    0x7240x749: v749724(0x0) = CONST 
    0x7270x749: RETURNDATACOPY v749724(0x0), v749724(0x0), v749723
    0x7280x749: v749728 = RETURNDATASIZE 
    0x7290x749: v749729(0x0) = CONST 
    0x72b0x749: REVERT v749729(0x0), v749728

    Begin block 0x72c0x749
    prev=[0x7180x749], succ=[0x7420x749, 0x73e0x749]
    =================================
    0x7310x749: v749731(0x40) = CONST 
    0x7330x749: v749733 = MLOAD v749731(0x40)
    0x7340x749: v749734 = RETURNDATASIZE 
    0x7350x749: v749735(0x20) = CONST 
    0x7380x749: v749738 = LT v749734, v749735(0x20)
    0x7390x749: v749739 = ISZERO v749738
    0x73a0x749: v74973a(0x742) = CONST 
    0x73d0x749: JUMPI v74973a(0x742), v749739

    Begin block 0x7420x749
    prev=[0x72c0x749], succ=[]
    =================================
    0x7440x749: v749744 = MLOAD v749733
    0x7480x749: RETURNPRIVATE v749arg0, v749744

    Begin block 0x73e0x749
    prev=[0x72c0x749], succ=[]
    =================================
    0x73e0x749: v74973e(0x0) = CONST 
    0x7410x749: REVERT v74973e(0x0), v74973e(0x0)

}

function 0x7b7(v7b7arg0, v7b7arg1) private {
    Begin block 0x7b7
    prev=[], succ=[0x806, 0x80a]
    =================================
    0x7b8: v7b8(0x1) = CONST 
    0x7ba: v7ba(0x0) = CONST 
    0x7bd: v7bd = SLOAD v7b8(0x1)
    0x7bf: v7bf(0x100) = CONST 
    0x7c2: v7c2(0x1) = EXP v7bf(0x100), v7ba(0x0)
    0x7c4: v7c4 = DIV v7bd, v7c2(0x1)
    0x7c5: v7c5(0x1) = CONST 
    0x7c7: v7c7(0xa0) = CONST 
    0x7c9: v7c9(0x2) = CONST 
    0x7cb: v7cb(0x10000000000000000000000000000000000000000) = EXP v7c9(0x2), v7c7(0xa0)
    0x7cc: v7cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7cb(0x10000000000000000000000000000000000000000), v7c5(0x1)
    0x7cd: v7cd = AND v7cc(0xffffffffffffffffffffffffffffffffffffffff), v7c4
    0x7ce: v7ce(0x1) = CONST 
    0x7d0: v7d0(0xa0) = CONST 
    0x7d2: v7d2(0x2) = CONST 
    0x7d4: v7d4(0x10000000000000000000000000000000000000000) = EXP v7d2(0x2), v7d0(0xa0)
    0x7d5: v7d5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7d4(0x10000000000000000000000000000000000000000), v7ce(0x1)
    0x7d6: v7d6 = AND v7d5(0xffffffffffffffffffffffffffffffffffffffff), v7cd
    0x7d7: v7d7(0x81ae8d86) = CONST 
    0x7dc: v7dc(0x40) = CONST 
    0x7de: v7de = MLOAD v7dc(0x40)
    0x7e0: v7e0(0xffffffff) = CONST 
    0x7e5: v7e5(0x81ae8d86) = AND v7e0(0xffffffff), v7d7(0x81ae8d86)
    0x7e6: v7e6(0xe0) = CONST 
    0x7e8: v7e8(0x2) = CONST 
    0x7ea: v7ea(0x100000000000000000000000000000000000000000000000000000000) = EXP v7e8(0x2), v7e6(0xe0)
    0x7eb: v7eb(0x81ae8d8600000000000000000000000000000000000000000000000000000000) = MUL v7ea(0x100000000000000000000000000000000000000000000000000000000), v7e5(0x81ae8d86)
    0x7ed: MSTORE v7de, v7eb(0x81ae8d8600000000000000000000000000000000000000000000000000000000)
    0x7ee: v7ee(0x4) = CONST 
    0x7f0: v7f0 = ADD v7ee(0x4), v7de
    0x7f1: v7f1(0x20) = CONST 
    0x7f3: v7f3(0x40) = CONST 
    0x7f5: v7f5 = MLOAD v7f3(0x40)
    0x7f8: v7f8 = SUB v7f0, v7f5
    0x7fa: v7fa(0x0) = CONST 
    0x7fe: v7fe = EXTCODESIZE v7d6
    0x7ff: v7ff = ISZERO v7fe
    0x801: v801 = ISZERO v7ff
    0x802: v802(0x80a) = CONST 
    0x805: JUMPI v802(0x80a), v801

    Begin block 0x806
    prev=[0x7b7], succ=[]
    =================================
    0x806: v806(0x0) = CONST 
    0x809: REVERT v806(0x0), v806(0x0)

    Begin block 0x80a
    prev=[0x7b7], succ=[0x815, 0x81e]
    =================================
    0x80c: v80c = GAS 
    0x80d: v80d = CALL v80c, v7d6, v7fa(0x0), v7f5, v7f8, v7f5, v7f1(0x20)
    0x80e: v80e = ISZERO v80d
    0x810: v810 = ISZERO v80e
    0x811: v811(0x81e) = CONST 
    0x814: JUMPI v811(0x81e), v810

    Begin block 0x815
    prev=[0x80a], succ=[]
    =================================
    0x815: v815 = RETURNDATASIZE 
    0x816: v816(0x0) = CONST 
    0x819: RETURNDATACOPY v816(0x0), v816(0x0), v815
    0x81a: v81a = RETURNDATASIZE 
    0x81b: v81b(0x0) = CONST 
    0x81d: REVERT v81b(0x0), v81a

    Begin block 0x81e
    prev=[0x80a], succ=[0x830, 0x834]
    =================================
    0x823: v823(0x40) = CONST 
    0x825: v825 = MLOAD v823(0x40)
    0x826: v826 = RETURNDATASIZE 
    0x827: v827(0x20) = CONST 
    0x82a: v82a = LT v826, v827(0x20)
    0x82b: v82b = ISZERO v82a
    0x82c: v82c(0x834) = CONST 
    0x82f: JUMPI v82c(0x834), v82b

    Begin block 0x830
    prev=[0x81e], succ=[]
    =================================
    0x830: v830(0x0) = CONST 
    0x833: REVERT v830(0x0), v830(0x0)

    Begin block 0x834
    prev=[0x81e], succ=[0x847, 0x856]
    =================================
    0x836: v836 = MLOAD v825
    0x837: v837(0x1) = CONST 
    0x839: v839(0xa0) = CONST 
    0x83b: v83b(0x2) = CONST 
    0x83d: v83d(0x10000000000000000000000000000000000000000) = EXP v83b(0x2), v839(0xa0)
    0x83e: v83e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v83d(0x10000000000000000000000000000000000000000), v837(0x1)
    0x83f: v83f = AND v83e(0xffffffffffffffffffffffffffffffffffffffff), v836
    0x840: v840 = CALLER 
    0x841: v841 = EQ v840, v83f
    0x843: v843(0x856) = CONST 
    0x846: JUMPI v843(0x856), v841

    Begin block 0x847
    prev=[0x834], succ=[0x856]
    =================================
    0x848: v848(0x0) = CONST 
    0x84a: v84a = SLOAD v848(0x0)
    0x84b: v84b(0x1) = CONST 
    0x84d: v84d(0xa0) = CONST 
    0x84f: v84f(0x2) = CONST 
    0x851: v851(0x10000000000000000000000000000000000000000) = EXP v84f(0x2), v84d(0xa0)
    0x852: v852(0xffffffffffffffffffffffffffffffffffffffff) = SUB v851(0x10000000000000000000000000000000000000000), v84b(0x1)
    0x853: v853 = AND v852(0xffffffffffffffffffffffffffffffffffffffff), v84a
    0x854: v854 = CALLER 
    0x855: v855 = EQ v854, v853
    0x3876: v3876(0x856) = CONST 
    0x3896: JUMP v3876(0x856)

    Begin block 0x856
    prev=[0x834, 0x847], succ=[0x85d, 0x8c30x7b7]
    =================================
    0x856_0x0: v856_0 = PHI v841, v855
    0x857: v857 = ISZERO v856_0
    0x858: v858 = ISZERO v857
    0x859: v859(0x8c3) = CONST 
    0x85c: JUMPI v859(0x8c3), v858

    Begin block 0x85d
    prev=[0x856], succ=[]
    =================================
    0x85d: v85d(0x40) = CONST 
    0x860: v860 = MLOAD v85d(0x40)
    0x861: v861(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x883: MSTORE v860, v861(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x884: v884(0x20) = CONST 
    0x886: v886(0x4) = CONST 
    0x889: v889 = ADD v860, v886(0x4)
    0x88a: MSTORE v889, v884(0x20)
    0x88b: v88b(0xc) = CONST 
    0x88d: v88d(0x24) = CONST 
    0x890: v890 = ADD v860, v88d(0x24)
    0x891: MSTORE v890, v88b(0xc)
    0x892: v892(0x57726f6e672073656e6465720000000000000000000000000000000000000000) = CONST 
    0x8b3: v8b3(0x44) = CONST 
    0x8b6: v8b6 = ADD v860, v8b3(0x44)
    0x8b7: MSTORE v8b6, v892(0x57726f6e672073656e6465720000000000000000000000000000000000000000)
    0x8b9: v8b9 = MLOAD v85d(0x40)
    0x8bd: v8bd = SUB v860, v8b9
    0x8be: v8be(0x64) = CONST 
    0x8c0: v8c0 = ADD v8be(0x64), v8bd
    0x8c2: REVERT v8b9, v8c0

    Begin block 0x8c30x7b7
    prev=[0x856], succ=[0x13fa0x7b7]
    =================================
    0x8c40x7b7: v7b78c4(0x1) = CONST 
    0x8c70x7b7: v7b78c7 = SLOAD v7b78c4(0x1)
    0x8c80x7b7: v7b78c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8dd0x7b7: v7b78dd(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v7b78c8(0xffffffffffffffffffffffffffffffffffffffff)
    0x8de0x7b7: v7b78de = AND v7b78dd(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v7b78c7
    0x8df0x7b7: v7b78df(0x1) = CONST 
    0x8e10x7b7: v7b78e1(0xa0) = CONST 
    0x8e30x7b7: v7b78e3(0x2) = CONST 
    0x8e50x7b7: v7b78e5(0x10000000000000000000000000000000000000000) = EXP v7b78e3(0x2), v7b78e1(0xa0)
    0x8e60x7b7: v7b78e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b78e5(0x10000000000000000000000000000000000000000), v7b78df(0x1)
    0x8e80x7b7: v7b78e8 = AND v7b7arg0, v7b78e6(0xffffffffffffffffffffffffffffffffffffffff)
    0x8e90x7b7: v7b78e9 = OR v7b78e8, v7b78de
    0x8eb0x7b7: SSTORE v7b78c4(0x1), v7b78e9
    0x8ec0x7b7: v7b78ec(0x8f3) = CONST 
    0x8ef0x7b7: v7b78ef(0x13fa) = CONST 
    0x8f20x7b7: JUMP v7b78ef(0x13fa)

    Begin block 0x13fa0x7b7
    prev=[0x8c30x7b7], succ=[0x14020x7b7]
    =================================
    0x13fb0x7b7: v7b713fb(0x1402) = CONST 
    0x13fe0x7b7: v7b713fe(0x1281) = CONST 
    0x14010x7b7: v7b71401_0 = CALLPRIVATE v7b713fe(0x1281), v7b713fb(0x1402)

    Begin block 0x14020x7b7
    prev=[0x13fa0x7b7], succ=[0x8f30x7b7]
    =================================
    0x14030x7b7: v7b71403(0x21) = CONST 
    0x14060x7b7: v7b71406 = SLOAD v7b71403(0x21)
    0x14070x7b7: v7b71407(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141c0x7b7: v7b7141c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v7b71407(0xffffffffffffffffffffffffffffffffffffffff)
    0x141d0x7b7: v7b7141d = AND v7b7141c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v7b71406
    0x141e0x7b7: v7b7141e(0x1) = CONST 
    0x14200x7b7: v7b71420(0xa0) = CONST 
    0x14220x7b7: v7b71422(0x2) = CONST 
    0x14240x7b7: v7b71424(0x10000000000000000000000000000000000000000) = EXP v7b71422(0x2), v7b71420(0xa0)
    0x14250x7b7: v7b71425(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b71424(0x10000000000000000000000000000000000000000), v7b7141e(0x1)
    0x14290x7b7: v7b71429 = AND v7b71425(0xffffffffffffffffffffffffffffffffffffffff), v7b71401_0
    0x142d0x7b7: v7b7142d = OR v7b71429, v7b7141d
    0x142f0x7b7: SSTORE v7b71403(0x21), v7b7142d
    0x14300x7b7: JUMP v7b78ec(0x8f3)

    Begin block 0x8f30x7b7
    prev=[0x14020x7b7], succ=[0x14310x7b7]
    =================================
    0x8f40x7b7: v7b78f4(0x1194c) = CONST 
    0x8f70x7b7: v7b78f7(0x1431) = CONST 
    0x8fa0x7b7: JUMP v7b78f7(0x1431)

    Begin block 0x14310x7b7
    prev=[0x8f30x7b7], succ=[0x14390x7b7]
    =================================
    0x14320x7b7: v7b71432(0x1439) = CONST 
    0x14350x7b7: v7b71435(0x12e6) = CONST 
    0x14380x7b7: v7b71438_0 = CALLPRIVATE v7b71435(0x12e6), v7b71432(0x1439)

    Begin block 0x14390x7b7
    prev=[0x14310x7b7], succ=[0x1194c0x7b7]
    =================================
    0x143a0x7b7: v7b7143a(0x20) = CONST 
    0x143d0x7b7: v7b7143d = SLOAD v7b7143a(0x20)
    0x143e0x7b7: v7b7143e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14530x7b7: v7b71453(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v7b7143e(0xffffffffffffffffffffffffffffffffffffffff)
    0x14540x7b7: v7b71454 = AND v7b71453(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v7b7143d
    0x14550x7b7: v7b71455(0x1) = CONST 
    0x14570x7b7: v7b71457(0xa0) = CONST 
    0x14590x7b7: v7b71459(0x2) = CONST 
    0x145b0x7b7: v7b7145b(0x10000000000000000000000000000000000000000) = EXP v7b71459(0x2), v7b71457(0xa0)
    0x145c0x7b7: v7b7145c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b7145b(0x10000000000000000000000000000000000000000), v7b71455(0x1)
    0x14600x7b7: v7b71460 = AND v7b7145c(0xffffffffffffffffffffffffffffffffffffffff), v7b71438_0
    0x14640x7b7: v7b71464 = OR v7b71460, v7b71454
    0x14660x7b7: SSTORE v7b7143a(0x20), v7b71464
    0x14670x7b7: JUMP v7b78f4(0x1194c)

    Begin block 0x1194c0x7b7
    prev=[0x14390x7b7], succ=[]
    =================================
    0x1194e0x7b7: RETURNPRIVATE v7b7arg1

}

function 0x8fe(v8fearg0) private {
    Begin block 0x8fe
    prev=[], succ=[0x1196e]
    =================================
    0x8ff: v8ff(0x0) = CONST 
    0x901: v901(0x1196e) = CONST 
    0x904: v904(0x1a) = CONST 
    0x906: v906 = SLOAD v904(0x1a)
    0x907: v907(0xf) = CONST 
    0x909: v909 = SLOAD v907(0xf)
    0x90a: v90a(0x1468) = CONST 
    0x910: v910(0xffffffff) = CONST 
    0x915: v915(0x1468) = AND v910(0xffffffff), v90a(0x1468)
    0x916: v916_0 = CALLPRIVATE v915(0x1468), v906, v909, v901(0x1196e)

    Begin block 0x1196e
    prev=[0x8fe], succ=[]
    =================================
    0x11972: RETURNPRIVATE v8fearg0, v916_0

}

function 0xb2d(vb2darg0, vb2darg1) private {
    Begin block 0xb2d
    prev=[], succ=[0xb40, 0xb44]
    =================================
    0xb2e: vb2e(0x0) = CONST 
    0xb30: vb30 = SLOAD vb2e(0x0)
    0xb31: vb31(0x1) = CONST 
    0xb33: vb33(0xa0) = CONST 
    0xb35: vb35(0x2) = CONST 
    0xb37: vb37(0x10000000000000000000000000000000000000000) = EXP vb35(0x2), vb33(0xa0)
    0xb38: vb38(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb37(0x10000000000000000000000000000000000000000), vb31(0x1)
    0xb39: vb39 = AND vb38(0xffffffffffffffffffffffffffffffffffffffff), vb30
    0xb3a: vb3a = CALLER 
    0xb3b: vb3b = EQ vb3a, vb39
    0xb3c: vb3c(0xb44) = CONST 
    0xb3f: JUMPI vb3c(0xb44), vb3b

    Begin block 0xb40
    prev=[0xb2d], succ=[]
    =================================
    0xb40: vb40(0x0) = CONST 
    0xb43: REVERT vb40(0x0), vb40(0x0)

    Begin block 0xb44
    prev=[0xb2d], succ=[0xb54, 0x8c30xb2d]
    =================================
    0xb45: vb45(0x22) = CONST 
    0xb47: vb47 = SLOAD vb45(0x22)
    0xb48: vb48(0xd2f00) = CONST 
    0xb4c: vb4c = ADD vb48(0xd2f00), vb47
    0xb4d: vb4d = TIMESTAMP 
    0xb4e: vb4e = GT vb4d, vb4c
    0xb4f: vb4f = ISZERO vb4e
    0xb50: vb50(0x8c3) = CONST 
    0xb53: JUMPI vb50(0x8c3), vb4f

    Begin block 0xb54
    prev=[0xb44], succ=[]
    =================================
    0xb54: vb54(0x0) = CONST 
    0xb57: REVERT vb54(0x0), vb54(0x0)

    Begin block 0x8c30xb2d
    prev=[0xb44], succ=[0x13fa0xb2d]
    =================================
    0x8c40xb2d: vb2d8c4(0x1) = CONST 
    0x8c70xb2d: vb2d8c7 = SLOAD vb2d8c4(0x1)
    0x8c80xb2d: vb2d8c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8dd0xb2d: vb2d8dd(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb2d8c8(0xffffffffffffffffffffffffffffffffffffffff)
    0x8de0xb2d: vb2d8de = AND vb2d8dd(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb2d8c7
    0x8df0xb2d: vb2d8df(0x1) = CONST 
    0x8e10xb2d: vb2d8e1(0xa0) = CONST 
    0x8e30xb2d: vb2d8e3(0x2) = CONST 
    0x8e50xb2d: vb2d8e5(0x10000000000000000000000000000000000000000) = EXP vb2d8e3(0x2), vb2d8e1(0xa0)
    0x8e60xb2d: vb2d8e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb2d8e5(0x10000000000000000000000000000000000000000), vb2d8df(0x1)
    0x8e80xb2d: vb2d8e8 = AND vb2darg0, vb2d8e6(0xffffffffffffffffffffffffffffffffffffffff)
    0x8e90xb2d: vb2d8e9 = OR vb2d8e8, vb2d8de
    0x8eb0xb2d: SSTORE vb2d8c4(0x1), vb2d8e9
    0x8ec0xb2d: vb2d8ec(0x8f3) = CONST 
    0x8ef0xb2d: vb2d8ef(0x13fa) = CONST 
    0x8f20xb2d: JUMP vb2d8ef(0x13fa)

    Begin block 0x13fa0xb2d
    prev=[0x8c30xb2d], succ=[0x14020xb2d]
    =================================
    0x13fb0xb2d: vb2d13fb(0x1402) = CONST 
    0x13fe0xb2d: vb2d13fe(0x1281) = CONST 
    0x14010xb2d: vb2d1401_0 = CALLPRIVATE vb2d13fe(0x1281), vb2d13fb(0x1402)

    Begin block 0x14020xb2d
    prev=[0x13fa0xb2d], succ=[0x8f30xb2d]
    =================================
    0x14030xb2d: vb2d1403(0x21) = CONST 
    0x14060xb2d: vb2d1406 = SLOAD vb2d1403(0x21)
    0x14070xb2d: vb2d1407(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141c0xb2d: vb2d141c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb2d1407(0xffffffffffffffffffffffffffffffffffffffff)
    0x141d0xb2d: vb2d141d = AND vb2d141c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb2d1406
    0x141e0xb2d: vb2d141e(0x1) = CONST 
    0x14200xb2d: vb2d1420(0xa0) = CONST 
    0x14220xb2d: vb2d1422(0x2) = CONST 
    0x14240xb2d: vb2d1424(0x10000000000000000000000000000000000000000) = EXP vb2d1422(0x2), vb2d1420(0xa0)
    0x14250xb2d: vb2d1425(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb2d1424(0x10000000000000000000000000000000000000000), vb2d141e(0x1)
    0x14290xb2d: vb2d1429 = AND vb2d1425(0xffffffffffffffffffffffffffffffffffffffff), vb2d1401_0
    0x142d0xb2d: vb2d142d = OR vb2d1429, vb2d141d
    0x142f0xb2d: SSTORE vb2d1403(0x21), vb2d142d
    0x14300xb2d: JUMP vb2d8ec(0x8f3)

    Begin block 0x8f30xb2d
    prev=[0x14020xb2d], succ=[0x14310xb2d]
    =================================
    0x8f40xb2d: vb2d8f4(0x1194c) = CONST 
    0x8f70xb2d: vb2d8f7(0x1431) = CONST 
    0x8fa0xb2d: JUMP vb2d8f7(0x1431)

    Begin block 0x14310xb2d
    prev=[0x8f30xb2d], succ=[0x14390xb2d]
    =================================
    0x14320xb2d: vb2d1432(0x1439) = CONST 
    0x14350xb2d: vb2d1435(0x12e6) = CONST 
    0x14380xb2d: vb2d1438_0 = CALLPRIVATE vb2d1435(0x12e6), vb2d1432(0x1439)

    Begin block 0x14390xb2d
    prev=[0x14310xb2d], succ=[0x1194c0xb2d]
    =================================
    0x143a0xb2d: vb2d143a(0x20) = CONST 
    0x143d0xb2d: vb2d143d = SLOAD vb2d143a(0x20)
    0x143e0xb2d: vb2d143e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14530xb2d: vb2d1453(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vb2d143e(0xffffffffffffffffffffffffffffffffffffffff)
    0x14540xb2d: vb2d1454 = AND vb2d1453(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vb2d143d
    0x14550xb2d: vb2d1455(0x1) = CONST 
    0x14570xb2d: vb2d1457(0xa0) = CONST 
    0x14590xb2d: vb2d1459(0x2) = CONST 
    0x145b0xb2d: vb2d145b(0x10000000000000000000000000000000000000000) = EXP vb2d1459(0x2), vb2d1457(0xa0)
    0x145c0xb2d: vb2d145c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb2d145b(0x10000000000000000000000000000000000000000), vb2d1455(0x1)
    0x14600xb2d: vb2d1460 = AND vb2d145c(0xffffffffffffffffffffffffffffffffffffffff), vb2d1438_0
    0x14640xb2d: vb2d1464 = OR vb2d1460, vb2d1454
    0x14660xb2d: SSTORE vb2d143a(0x20), vb2d1464
    0x14670xb2d: JUMP vb2d8f4(0x1194c)

    Begin block 0x1194c0xb2d
    prev=[0x14390xb2d], succ=[]
    =================================
    0x1194e0xb2d: RETURNPRIVATE vb2darg1

}

function 0xf43(vf43arg0) private {
    Begin block 0xf43
    prev=[], succ=[0x11992]
    =================================
    0xf44: vf44(0x0) = CONST 
    0xf46: vf46(0x11992) = CONST 
    0xf49: vf49(0x10) = CONST 
    0xf4b: vf4b = SLOAD vf49(0x10)
    0xf4c: vf4c(0x2) = CONST 
    0xf4e: vf4e = EXP vf4c(0x2), vf4b
    0xf4f: vf4f(0xc) = CONST 
    0xf51: vf51 = SLOAD vf4f(0xc)
    0xf52: vf52(0x5f5e100) = CONST 
    0xf57: vf57 = MUL vf52(0x5f5e100), vf51
    0xf58: vf58(0x1468) = CONST 
    0xf5e: vf5e(0xffffffff) = CONST 
    0xf63: vf63(0x1468) = AND vf5e(0xffffffff), vf58(0x1468)
    0xf64: vf64_0 = CALLPRIVATE vf63(0x1468), vf4e, vf57, vf46(0x11992)

    Begin block 0x11992
    prev=[0xf43], succ=[]
    =================================
    0x11996: RETURNPRIVATE vf43arg0, vf64_0

}

