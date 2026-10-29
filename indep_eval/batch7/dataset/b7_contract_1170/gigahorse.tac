// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1170
// Public functions (54):
//   CONTRIBUTION_MAX()  [0x1a2309f0]
//   CONTRIBUTION_MIN()  [0xba9bb827]
//   DECIMALSFACTOR()  [0x8bc04eb7]
//   END_TIME()  [0x37ba682d]
//   PHASE1_ACCOUNT_TOKENS_MAX()  [0xa6e53b99]
//   PHASE1_START_TIME()  [0xe4d5919]
//   PHASE2_START_TIME()  [0x36484ea0]
//   PURCHASE_DIVIDER()  [0x17393f04]
//   TOKENS_ACCELERATOR()  [0x22bcabcd]
//   TOKENS_ADVISORS()  [0x9978be95]
//   TOKENS_EARLY_BACKERS()  [0x69be51bb]
//   TOKENS_FOUNDERS()  [0xf653279c]
//   TOKENS_FUTURE()  [0xf92c9b47]
//   TOKENS_MAX()  [0xa67e91a8]
//   TOKENS_PER_KETHER()  [0xf527c856]
//   TOKENS_SALE()  [0x3280922b]
//   TOKEN_DECIMALS()  [0x5b7f415c]
//   TOKEN_NAME()  [0x18821400]
//   TOKEN_SYMBOL()  [0x2a905318]
//   addPresale(address,uint256,uint256)  [0x69d0292d]
//   adminAddress()  [0xfc6f9468]
//   burnUnsoldTokens()  [0x940bb344]
//   buyTokens()  [0xd0febe4c]
//   changeWallet(address)  [0x98b9a2dc]
//   completeOwnershipTransfer()  [0xe71a7811]
//   currentTime()  [0xd18e81b3]
//   endTime()  [0x3197cbb6]
//   fallback()  [0x00000000]
//   finalize()  [0x4bb278f3]
//   finalized()  [0xb3f05b97]
//   initialize()  [0x8129fc1c]
//   initiateOwnershipTransfer(address)  [0xc0b6f561]
//   opsAddress()  [0x8ea64376]
//   owner()  [0x8da5cb5b]
//   pause()  [0x8456cb59]
//   paused()  [0x5c975abb]
//   pausedTime()  [0xb2cca39d]
//   phase1AccountTokensMax()  [0xe87a9d84]
//   proposedOwner()  [0xd153b60c]
//   reclaimTokens(uint256)  [0x7760da7f]
//   setAdminAddress(address)  [0x2c1e816d]
//   setOpsAddress(address)  [0x707789c5]
//   setPhase1AccountTokensMax(uint256)  [0x69a68f5f]
//   setTokensPerKEther(uint256)  [0xe9d02cc]
//   tokenContract()  [0x55a373d6]
//   tokensPerKEther()  [0xa5bc770c]
//   totalPresaleBase()  [0xa09b7e2b]
//   totalPresaleBonus()  [0x2820d6a5]
//   totalTokensSold()  [0x63b20117]
//   trusteeContract()  [0xbb133331]
//   unpause()  [0x3f4ba83a]
//   updateWhitelist(address,uint8)  [0x4d399cb3]
//   wallet()  [0x521eb273]
//   whitelist(address)  [0x9b19251a]
// Storage (17 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x3, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x3_20_20]
//   slot 0x3, bytes 21-21, width 1 byte (bool/uint8-sized)   [stor0x3_21_21]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, bytes 0-19, width 20 bytes (address-sized)   [stor0xa_0_19]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, type: mapping (uint256 => uint8)   [from StorageOffset_Type]
// Access-guarded functions (12):
//   addPresale(address,uint256,uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   addPresale(address,uint256,uint256) guarded by stor0x9_0_19 [owner/access-guarded]
//   burnUnsoldTokens() guarded by stor0x3_0_19 [owner/access-guarded]
//   changeWallet(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   completeOwnershipTransfer() guarded by stor0x1_0_19 [owner/access-guarded]
//   initialize() guarded by stor0x0_0_19 [owner/access-guarded]
//   initiateOwnershipTransfer(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   reclaimTokens(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   setAdminAddress(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   setAdminAddress(address) guarded by stor0x2_0_19 [owner/access-guarded]
//   setAdminAddress(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   setOpsAddress(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   setOpsAddress(address) guarded by stor0x3_0_19 [owner/access-guarded]
//   setPhase1AccountTokensMax(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   setTokensPerKEther(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   updateWhitelist(address,uint8) guarded by stor0x2_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x7b966]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x59d66: v59d66(0x7b966) = CONST 
    0x59d86: JUMPI v59d66(0x7b966), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x7c366]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0xe4d5919) = CONST 
    0x22: v22 = EQ v1b, v1c(0xe4d5919)
    0x5a766: v5a766(0x7c366) = CONST 
    0x5a786: JUMPI v5a766(0x7c366), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x7cd66]
    =================================
    0x28: v28(0xe9d02cc) = CONST 
    0x2d: v2d = EQ v28(0xe9d02cc), v1b
    0x5b166: v5b166(0x7cd66) = CONST 
    0x5b186: JUMPI v5b166(0x7cd66), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x7d766]
    =================================
    0x33: v33(0x17393f04) = CONST 
    0x38: v38 = EQ v33(0x17393f04), v1b
    0x5bb66: v5bb66(0x7d766) = CONST 
    0x5bb86: JUMPI v5bb66(0x7d766), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x7e166]
    =================================
    0x3e: v3e(0x18821400) = CONST 
    0x43: v43 = EQ v3e(0x18821400), v1b
    0x5c566: v5c566(0x7e166) = CONST 
    0x5c586: JUMPI v5c566(0x7e166), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x7eb66]
    =================================
    0x49: v49(0x1a2309f0) = CONST 
    0x4e: v4e = EQ v49(0x1a2309f0), v1b
    0x5cf66: v5cf66(0x7eb66) = CONST 
    0x5cf86: JUMPI v5cf66(0x7eb66), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x7f566]
    =================================
    0x54: v54(0x22bcabcd) = CONST 
    0x59: v59 = EQ v54(0x22bcabcd), v1b
    0x5d966: v5d966(0x7f566) = CONST 
    0x5d986: JUMPI v5d966(0x7f566), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x7ff66]
    =================================
    0x5f: v5f(0x2820d6a5) = CONST 
    0x64: v64 = EQ v5f(0x2820d6a5), v1b
    0x5e366: v5e366(0x7ff66) = CONST 
    0x5e386: JUMPI v5e366(0x7ff66), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x80966]
    =================================
    0x6a: v6a(0x2a905318) = CONST 
    0x6f: v6f = EQ v6a(0x2a905318), v1b
    0x5ed66: v5ed66(0x80966) = CONST 
    0x5ed86: JUMPI v5ed66(0x80966), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x81366]
    =================================
    0x75: v75(0x2c1e816d) = CONST 
    0x7a: v7a = EQ v75(0x2c1e816d), v1b
    0x5f766: v5f766(0x81366) = CONST 
    0x5f786: JUMPI v5f766(0x81366), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x81d66]
    =================================
    0x80: v80(0x3197cbb6) = CONST 
    0x85: v85 = EQ v80(0x3197cbb6), v1b
    0x60166: v60166(0x81d66) = CONST 
    0x60186: JUMPI v60166(0x81d66), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x82766]
    =================================
    0x8b: v8b(0x3280922b) = CONST 
    0x90: v90 = EQ v8b(0x3280922b), v1b
    0x60b66: v60b66(0x82766) = CONST 
    0x60b86: JUMPI v60b66(0x82766), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x83166]
    =================================
    0x96: v96(0x36484ea0) = CONST 
    0x9b: v9b = EQ v96(0x36484ea0), v1b
    0x61566: v61566(0x83166) = CONST 
    0x61586: JUMPI v61566(0x83166), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x83b66]
    =================================
    0xa1: va1(0x37ba682d) = CONST 
    0xa6: va6 = EQ va1(0x37ba682d), v1b
    0x61f66: v61f66(0x83b66) = CONST 
    0x61f86: JUMPI v61f66(0x83b66), va6

    Begin block 0xab
    prev=[0xa0], succ=[0xb6, 0x84566]
    =================================
    0xac: vac(0x3f4ba83a) = CONST 
    0xb1: vb1 = EQ vac(0x3f4ba83a), v1b
    0x62966: v62966(0x84566) = CONST 
    0x62986: JUMPI v62966(0x84566), vb1

    Begin block 0xb6
    prev=[0xab], succ=[0xc1, 0x84f66]
    =================================
    0xb7: vb7(0x4bb278f3) = CONST 
    0xbc: vbc = EQ vb7(0x4bb278f3), v1b
    0x63366: v63366(0x84f66) = CONST 
    0x63386: JUMPI v63366(0x84f66), vbc

    Begin block 0xc1
    prev=[0xb6], succ=[0xcc, 0x85966]
    =================================
    0xc2: vc2(0x4d399cb3) = CONST 
    0xc7: vc7 = EQ vc2(0x4d399cb3), v1b
    0x63d66: v63d66(0x85966) = CONST 
    0x63d86: JUMPI v63d66(0x85966), vc7

    Begin block 0xcc
    prev=[0xc1], succ=[0xd7, 0x86366]
    =================================
    0xcd: vcd(0x521eb273) = CONST 
    0xd2: vd2 = EQ vcd(0x521eb273), v1b
    0x64766: v64766(0x86366) = CONST 
    0x64786: JUMPI v64766(0x86366), vd2

    Begin block 0xd7
    prev=[0xcc], succ=[0xe2, 0x86d66]
    =================================
    0xd8: vd8(0x55a373d6) = CONST 
    0xdd: vdd = EQ vd8(0x55a373d6), v1b
    0x65166: v65166(0x86d66) = CONST 
    0x65186: JUMPI v65166(0x86d66), vdd

    Begin block 0xe2
    prev=[0xd7], succ=[0xed, 0x87766]
    =================================
    0xe3: ve3(0x5b7f415c) = CONST 
    0xe8: ve8 = EQ ve3(0x5b7f415c), v1b
    0x65b66: v65b66(0x87766) = CONST 
    0x65b86: JUMPI v65b66(0x87766), ve8

    Begin block 0xed
    prev=[0xe2], succ=[0xf8, 0x88166]
    =================================
    0xee: vee(0x5c975abb) = CONST 
    0xf3: vf3 = EQ vee(0x5c975abb), v1b
    0x66566: v66566(0x88166) = CONST 
    0x66586: JUMPI v66566(0x88166), vf3

    Begin block 0xf8
    prev=[0xed], succ=[0x103, 0x88b66]
    =================================
    0xf9: vf9(0x63b20117) = CONST 
    0xfe: vfe = EQ vf9(0x63b20117), v1b
    0x66f66: v66f66(0x88b66) = CONST 
    0x66f86: JUMPI v66f66(0x88b66), vfe

    Begin block 0x103
    prev=[0xf8], succ=[0x10e, 0x89566]
    =================================
    0x104: v104(0x69a68f5f) = CONST 
    0x109: v109 = EQ v104(0x69a68f5f), v1b
    0x67966: v67966(0x89566) = CONST 
    0x67986: JUMPI v67966(0x89566), v109

    Begin block 0x10e
    prev=[0x103], succ=[0x119, 0x89f66]
    =================================
    0x10f: v10f(0x69be51bb) = CONST 
    0x114: v114 = EQ v10f(0x69be51bb), v1b
    0x68366: v68366(0x89f66) = CONST 
    0x68386: JUMPI v68366(0x89f66), v114

    Begin block 0x119
    prev=[0x10e], succ=[0x124, 0x8a966]
    =================================
    0x11a: v11a(0x69d0292d) = CONST 
    0x11f: v11f = EQ v11a(0x69d0292d), v1b
    0x68d66: v68d66(0x8a966) = CONST 
    0x68d86: JUMPI v68d66(0x8a966), v11f

    Begin block 0x124
    prev=[0x119], succ=[0x12f, 0x8b366]
    =================================
    0x125: v125(0x707789c5) = CONST 
    0x12a: v12a = EQ v125(0x707789c5), v1b
    0x69766: v69766(0x8b366) = CONST 
    0x69786: JUMPI v69766(0x8b366), v12a

    Begin block 0x12f
    prev=[0x124], succ=[0x13a, 0x8bd66]
    =================================
    0x130: v130(0x7760da7f) = CONST 
    0x135: v135 = EQ v130(0x7760da7f), v1b
    0x6a166: v6a166(0x8bd66) = CONST 
    0x6a186: JUMPI v6a166(0x8bd66), v135

    Begin block 0x13a
    prev=[0x12f], succ=[0x145, 0x8c766]
    =================================
    0x13b: v13b(0x8129fc1c) = CONST 
    0x140: v140 = EQ v13b(0x8129fc1c), v1b
    0x6ab66: v6ab66(0x8c766) = CONST 
    0x6ab86: JUMPI v6ab66(0x8c766), v140

    Begin block 0x145
    prev=[0x13a], succ=[0x150, 0x8d166]
    =================================
    0x146: v146(0x8456cb59) = CONST 
    0x14b: v14b = EQ v146(0x8456cb59), v1b
    0x6b566: v6b566(0x8d166) = CONST 
    0x6b586: JUMPI v6b566(0x8d166), v14b

    Begin block 0x150
    prev=[0x145], succ=[0x15b, 0x8db66]
    =================================
    0x151: v151(0x8bc04eb7) = CONST 
    0x156: v156 = EQ v151(0x8bc04eb7), v1b
    0x6bf66: v6bf66(0x8db66) = CONST 
    0x6bf86: JUMPI v6bf66(0x8db66), v156

    Begin block 0x15b
    prev=[0x150], succ=[0x166, 0x8e566]
    =================================
    0x15c: v15c(0x8da5cb5b) = CONST 
    0x161: v161 = EQ v15c(0x8da5cb5b), v1b
    0x6c966: v6c966(0x8e566) = CONST 
    0x6c986: JUMPI v6c966(0x8e566), v161

    Begin block 0x166
    prev=[0x15b], succ=[0x171, 0x8ef66]
    =================================
    0x167: v167(0x8ea64376) = CONST 
    0x16c: v16c = EQ v167(0x8ea64376), v1b
    0x6d366: v6d366(0x8ef66) = CONST 
    0x6d386: JUMPI v6d366(0x8ef66), v16c

    Begin block 0x171
    prev=[0x166], succ=[0x17c, 0x8f966]
    =================================
    0x172: v172(0x940bb344) = CONST 
    0x177: v177 = EQ v172(0x940bb344), v1b
    0x6dd66: v6dd66(0x8f966) = CONST 
    0x6dd86: JUMPI v6dd66(0x8f966), v177

    Begin block 0x17c
    prev=[0x171], succ=[0x187, 0x90366]
    =================================
    0x17d: v17d(0x98b9a2dc) = CONST 
    0x182: v182 = EQ v17d(0x98b9a2dc), v1b
    0x6e766: v6e766(0x90366) = CONST 
    0x6e786: JUMPI v6e766(0x90366), v182

    Begin block 0x187
    prev=[0x17c], succ=[0x192, 0x9c166]
    =================================
    0x188: v188(0x9978be95) = CONST 
    0x18d: v18d = EQ v188(0x9978be95), v1b
    0x6f166: v6f166(0x9c166) = CONST 
    0x6f186: JUMPI v6f166(0x9c166), v18d

    Begin block 0x192
    prev=[0x187], succ=[0x19d, 0x90d66]
    =================================
    0x193: v193(0x9b19251a) = CONST 
    0x198: v198 = EQ v193(0x9b19251a), v1b
    0x6fb66: v6fb66(0x90d66) = CONST 
    0x6fb86: JUMPI v6fb66(0x90d66), v198

    Begin block 0x19d
    prev=[0x192], succ=[0x1a8, 0x91766]
    =================================
    0x19e: v19e(0xa09b7e2b) = CONST 
    0x1a3: v1a3 = EQ v19e(0xa09b7e2b), v1b
    0x70566: v70566(0x91766) = CONST 
    0x70586: JUMPI v70566(0x91766), v1a3

    Begin block 0x1a8
    prev=[0x19d], succ=[0x1b3, 0x92166]
    =================================
    0x1a9: v1a9(0xa5bc770c) = CONST 
    0x1ae: v1ae = EQ v1a9(0xa5bc770c), v1b
    0x70f66: v70f66(0x92166) = CONST 
    0x70f86: JUMPI v70f66(0x92166), v1ae

    Begin block 0x1b3
    prev=[0x1a8], succ=[0x1be, 0x92b66]
    =================================
    0x1b4: v1b4(0xa67e91a8) = CONST 
    0x1b9: v1b9 = EQ v1b4(0xa67e91a8), v1b
    0x71966: v71966(0x92b66) = CONST 
    0x71986: JUMPI v71966(0x92b66), v1b9

    Begin block 0x1be
    prev=[0x1b3], succ=[0x1c9, 0x93566]
    =================================
    0x1bf: v1bf(0xa6e53b99) = CONST 
    0x1c4: v1c4 = EQ v1bf(0xa6e53b99), v1b
    0x72366: v72366(0x93566) = CONST 
    0x72386: JUMPI v72366(0x93566), v1c4

    Begin block 0x1c9
    prev=[0x1be], succ=[0x1d4, 0x93f66]
    =================================
    0x1ca: v1ca(0xb2cca39d) = CONST 
    0x1cf: v1cf = EQ v1ca(0xb2cca39d), v1b
    0x72d66: v72d66(0x93f66) = CONST 
    0x72d86: JUMPI v72d66(0x93f66), v1cf

    Begin block 0x1d4
    prev=[0x1c9], succ=[0x1df, 0x94966]
    =================================
    0x1d5: v1d5(0xb3f05b97) = CONST 
    0x1da: v1da = EQ v1d5(0xb3f05b97), v1b
    0x73766: v73766(0x94966) = CONST 
    0x73786: JUMPI v73766(0x94966), v1da

    Begin block 0x1df
    prev=[0x1d4], succ=[0x1ea, 0x95366]
    =================================
    0x1e0: v1e0(0xba9bb827) = CONST 
    0x1e5: v1e5 = EQ v1e0(0xba9bb827), v1b
    0x74166: v74166(0x95366) = CONST 
    0x74186: JUMPI v74166(0x95366), v1e5

    Begin block 0x1ea
    prev=[0x1df], succ=[0x1f5, 0x95d66]
    =================================
    0x1eb: v1eb(0xbb133331) = CONST 
    0x1f0: v1f0 = EQ v1eb(0xbb133331), v1b
    0x74b66: v74b66(0x95d66) = CONST 
    0x74b86: JUMPI v74b66(0x95d66), v1f0

    Begin block 0x1f5
    prev=[0x1ea], succ=[0x200, 0x96766]
    =================================
    0x1f6: v1f6(0xc0b6f561) = CONST 
    0x1fb: v1fb = EQ v1f6(0xc0b6f561), v1b
    0x75566: v75566(0x96766) = CONST 
    0x75586: JUMPI v75566(0x96766), v1fb

    Begin block 0x200
    prev=[0x1f5], succ=[0x20b, 0x97166]
    =================================
    0x201: v201(0xd0febe4c) = CONST 
    0x206: v206 = EQ v201(0xd0febe4c), v1b
    0x75f66: v75f66(0x97166) = CONST 
    0x75f86: JUMPI v75f66(0x97166), v206

    Begin block 0x20b
    prev=[0x200], succ=[0x216, 0x97b66]
    =================================
    0x20c: v20c(0xd153b60c) = CONST 
    0x211: v211 = EQ v20c(0xd153b60c), v1b
    0x76966: v76966(0x97b66) = CONST 
    0x76986: JUMPI v76966(0x97b66), v211

    Begin block 0x216
    prev=[0x20b], succ=[0x221, 0x98566]
    =================================
    0x217: v217(0xd18e81b3) = CONST 
    0x21c: v21c = EQ v217(0xd18e81b3), v1b
    0x77366: v77366(0x98566) = CONST 
    0x77386: JUMPI v77366(0x98566), v21c

    Begin block 0x221
    prev=[0x216], succ=[0x22c, 0x98f66]
    =================================
    0x222: v222(0xe71a7811) = CONST 
    0x227: v227 = EQ v222(0xe71a7811), v1b
    0x77d66: v77d66(0x98f66) = CONST 
    0x77d86: JUMPI v77d66(0x98f66), v227

    Begin block 0x22c
    prev=[0x221], succ=[0x237, 0x99966]
    =================================
    0x22d: v22d(0xe87a9d84) = CONST 
    0x232: v232 = EQ v22d(0xe87a9d84), v1b
    0x78766: v78766(0x99966) = CONST 
    0x78786: JUMPI v78766(0x99966), v232

    Begin block 0x237
    prev=[0x22c], succ=[0x242, 0x9a366]
    =================================
    0x238: v238(0xf527c856) = CONST 
    0x23d: v23d = EQ v238(0xf527c856), v1b
    0x79166: v79166(0x9a366) = CONST 
    0x79186: JUMPI v79166(0x9a366), v23d

    Begin block 0x242
    prev=[0x237], succ=[0x24d, 0x9cb66]
    =================================
    0x243: v243(0xf653279c) = CONST 
    0x248: v248 = EQ v243(0xf653279c), v1b
    0x79b66: v79b66(0x9cb66) = CONST 
    0x79b86: JUMPI v79b66(0x9cb66), v248

    Begin block 0x24d
    prev=[0x242], succ=[0x258, 0x9ad66]
    =================================
    0x24e: v24e(0xf92c9b47) = CONST 
    0x253: v253 = EQ v24e(0xf92c9b47), v1b
    0x7a566: v7a566(0x9ad66) = CONST 
    0x7a586: JUMPI v7a566(0x9ad66), v253

    Begin block 0x258
    prev=[0x24d], succ=[0x7b966, 0x9b766]
    =================================
    0x259: v259(0xfc6f9468) = CONST 
    0x25e: v25e = EQ v259(0xfc6f9468), v1b
    0x7af66: v7af66(0x9b766) = CONST 
    0x7af86: JUMPI v7af66(0x9b766), v25e

    Begin block 0x7b966
    prev=[0x0, 0x258], succ=[]
    =================================
    0x7b986: v7b986(0x263) = CONST 
    0x7b9a6: CALLPRIVATE v7b986(0x263)

    Begin block 0x9b766
    prev=[0x258], succ=[]
    =================================
    0x9b786: v9b786(0x7a8) = CONST 
    0x9b7a6: CALLPRIVATE v9b786(0x7a8)

    Begin block 0x9ad66
    prev=[0x24d], succ=[]
    =================================
    0x9ad86: v9ad86(0x795) = CONST 
    0x9ada6: CALLPRIVATE v9ad86(0x795)

    Begin block 0x9cb66
    prev=[0x242], succ=[]
    =================================
    0x9cb86: v9cb86(0x1e6cb) = CONST 
    0x9cba6: CALLPRIVATE v9cb86(0x1e6cb)

    Begin block 0x9a366
    prev=[0x237], succ=[]
    =================================
    0x9a386: v9a386(0x782) = CONST 
    0x9a3a6: CALLPRIVATE v9a386(0x782)

    Begin block 0x99966
    prev=[0x22c], succ=[]
    =================================
    0x99986: v99986(0x76f) = CONST 
    0x999a6: CALLPRIVATE v99986(0x76f)

    Begin block 0x98f66
    prev=[0x221], succ=[]
    =================================
    0x98f86: v98f86(0x75c) = CONST 
    0x98fa6: CALLPRIVATE v98f86(0x75c)

    Begin block 0x98566
    prev=[0x216], succ=[]
    =================================
    0x98586: v98586(0x749) = CONST 
    0x985a6: CALLPRIVATE v98586(0x749)

    Begin block 0x97b66
    prev=[0x20b], succ=[]
    =================================
    0x97b86: v97b86(0x736) = CONST 
    0x97ba6: CALLPRIVATE v97b86(0x736)

    Begin block 0x97166
    prev=[0x200], succ=[]
    =================================
    0x97186: v97186(0x72e) = CONST 
    0x971a6: CALLPRIVATE v97186(0x72e)

    Begin block 0x96766
    prev=[0x1f5], succ=[]
    =================================
    0x96786: v96786(0x70f) = CONST 
    0x967a6: CALLPRIVATE v96786(0x70f)

    Begin block 0x95d66
    prev=[0x1ea], succ=[]
    =================================
    0x95d86: v95d86(0x6fc) = CONST 
    0x95da6: CALLPRIVATE v95d86(0x6fc)

    Begin block 0x95366
    prev=[0x1df], succ=[]
    =================================
    0x95386: v95386(0x6e9) = CONST 
    0x953a6: CALLPRIVATE v95386(0x6e9)

    Begin block 0x94966
    prev=[0x1d4], succ=[]
    =================================
    0x94986: v94986(0x6d6) = CONST 
    0x949a6: CALLPRIVATE v94986(0x6d6)

    Begin block 0x93f66
    prev=[0x1c9], succ=[]
    =================================
    0x93f86: v93f86(0x6c3) = CONST 
    0x93fa6: CALLPRIVATE v93f86(0x6c3)

    Begin block 0x93566
    prev=[0x1be], succ=[]
    =================================
    0x93586: v93586(0x6b0) = CONST 
    0x935a6: CALLPRIVATE v93586(0x6b0)

    Begin block 0x92b66
    prev=[0x1b3], succ=[]
    =================================
    0x92b86: v92b86(0x69d) = CONST 
    0x92ba6: CALLPRIVATE v92b86(0x69d)

    Begin block 0x92166
    prev=[0x1a8], succ=[]
    =================================
    0x92186: v92186(0x68a) = CONST 
    0x921a6: CALLPRIVATE v92186(0x68a)

    Begin block 0x91766
    prev=[0x19d], succ=[]
    =================================
    0x91786: v91786(0x677) = CONST 
    0x917a6: CALLPRIVATE v91786(0x677)

    Begin block 0x90d66
    prev=[0x192], succ=[]
    =================================
    0x90d86: v90d86(0x658) = CONST 
    0x90da6: CALLPRIVATE v90d86(0x658)

    Begin block 0x9c166
    prev=[0x187], succ=[]
    =================================
    0x9c186: v9c186(0x19200) = CONST 
    0x9c1a6: CALLPRIVATE v9c186(0x19200)

    Begin block 0x90366
    prev=[0x17c], succ=[]
    =================================
    0x90386: v90386(0x626) = CONST 
    0x903a6: CALLPRIVATE v90386(0x626)

    Begin block 0x8f966
    prev=[0x171], succ=[]
    =================================
    0x8f986: v8f986(0x613) = CONST 
    0x8f9a6: CALLPRIVATE v8f986(0x613)

    Begin block 0x8ef66
    prev=[0x166], succ=[]
    =================================
    0x8ef86: v8ef86(0x600) = CONST 
    0x8efa6: CALLPRIVATE v8ef86(0x600)

    Begin block 0x8e566
    prev=[0x15b], succ=[]
    =================================
    0x8e586: v8e586(0x5ed) = CONST 
    0x8e5a6: CALLPRIVATE v8e586(0x5ed)

    Begin block 0x8db66
    prev=[0x150], succ=[]
    =================================
    0x8db86: v8db86(0x5da) = CONST 
    0x8dba6: CALLPRIVATE v8db86(0x5da)

    Begin block 0x8d166
    prev=[0x145], succ=[]
    =================================
    0x8d186: v8d186(0x5c7) = CONST 
    0x8d1a6: CALLPRIVATE v8d186(0x5c7)

    Begin block 0x8c766
    prev=[0x13a], succ=[]
    =================================
    0x8c786: v8c786(0x5b4) = CONST 
    0x8c7a6: CALLPRIVATE v8c786(0x5b4)

    Begin block 0x8bd66
    prev=[0x12f], succ=[]
    =================================
    0x8bd86: v8bd86(0x59e) = CONST 
    0x8bda6: CALLPRIVATE v8bd86(0x59e)

    Begin block 0x8b366
    prev=[0x124], succ=[]
    =================================
    0x8b386: v8b386(0x57f) = CONST 
    0x8b3a6: CALLPRIVATE v8b386(0x57f)

    Begin block 0x8a966
    prev=[0x119], succ=[]
    =================================
    0x8a986: v8a986(0x55a) = CONST 
    0x8a9a6: CALLPRIVATE v8a986(0x55a)

    Begin block 0x89f66
    prev=[0x10e], succ=[]
    =================================
    0x89f86: v89f86(0x547) = CONST 
    0x89fa6: CALLPRIVATE v89f86(0x547)

    Begin block 0x89566
    prev=[0x103], succ=[]
    =================================
    0x89586: v89586(0x531) = CONST 
    0x895a6: CALLPRIVATE v89586(0x531)

    Begin block 0x88b66
    prev=[0xf8], succ=[]
    =================================
    0x88b86: v88b86(0x51e) = CONST 
    0x88ba6: CALLPRIVATE v88b86(0x51e)

    Begin block 0x88166
    prev=[0xed], succ=[]
    =================================
    0x88186: v88186(0x50b) = CONST 
    0x881a6: CALLPRIVATE v88186(0x50b)

    Begin block 0x87766
    prev=[0xe2], succ=[]
    =================================
    0x87786: v87786(0x4e2) = CONST 
    0x877a6: CALLPRIVATE v87786(0x4e2)

    Begin block 0x86d66
    prev=[0xd7], succ=[]
    =================================
    0x86d86: v86d86(0x4cf) = CONST 
    0x86da6: CALLPRIVATE v86d86(0x4cf)

    Begin block 0x86366
    prev=[0xcc], succ=[]
    =================================
    0x86386: v86386(0x4a0) = CONST 
    0x863a6: CALLPRIVATE v86386(0x4a0)

    Begin block 0x85966
    prev=[0xc1], succ=[]
    =================================
    0x85986: v85986(0x47b) = CONST 
    0x859a6: CALLPRIVATE v85986(0x47b)

    Begin block 0x84f66
    prev=[0xb6], succ=[]
    =================================
    0x84f86: v84f86(0x468) = CONST 
    0x84fa6: CALLPRIVATE v84f86(0x468)

    Begin block 0x84566
    prev=[0xab], succ=[]
    =================================
    0x84586: v84586(0x453) = CONST 
    0x845a6: CALLPRIVATE v84586(0x453)

    Begin block 0x83b66
    prev=[0xa0], succ=[]
    =================================
    0x83b86: v83b86(0x440) = CONST 
    0x83ba6: CALLPRIVATE v83b86(0x440)

    Begin block 0x83166
    prev=[0x95], succ=[]
    =================================
    0x83186: v83186(0x42d) = CONST 
    0x831a6: CALLPRIVATE v83186(0x42d)

    Begin block 0x82766
    prev=[0x8a], succ=[]
    =================================
    0x82786: v82786(0x41a) = CONST 
    0x827a6: CALLPRIVATE v82786(0x41a)

    Begin block 0x81d66
    prev=[0x7f], succ=[]
    =================================
    0x81d86: v81d86(0x407) = CONST 
    0x81da6: CALLPRIVATE v81d86(0x407)

    Begin block 0x81366
    prev=[0x74], succ=[]
    =================================
    0x81386: v81386(0x3e8) = CONST 
    0x813a6: CALLPRIVATE v81386(0x3e8)

    Begin block 0x80966
    prev=[0x69], succ=[]
    =================================
    0x80986: v80986(0x3d5) = CONST 
    0x809a6: CALLPRIVATE v80986(0x3d5)

    Begin block 0x7ff66
    prev=[0x5e], succ=[]
    =================================
    0x7ff86: v7ff86(0x3c2) = CONST 
    0x7ffa6: CALLPRIVATE v7ff86(0x3c2)

    Begin block 0x7f566
    prev=[0x53], succ=[]
    =================================
    0x7f586: v7f586(0x3af) = CONST 
    0x7f5a6: CALLPRIVATE v7f586(0x3af)

    Begin block 0x7eb66
    prev=[0x48], succ=[]
    =================================
    0x7eb86: v7eb86(0x39c) = CONST 
    0x7eba6: CALLPRIVATE v7eb86(0x39c)

    Begin block 0x7e166
    prev=[0x3d], succ=[]
    =================================
    0x7e186: v7e186(0x312) = CONST 
    0x7e1a6: CALLPRIVATE v7e186(0x312)

    Begin block 0x7d766
    prev=[0x32], succ=[]
    =================================
    0x7d786: v7d786(0x2ff) = CONST 
    0x7d7a6: CALLPRIVATE v7d786(0x2ff)

    Begin block 0x7cd66
    prev=[0x27], succ=[]
    =================================
    0x7cd86: v7cd86(0x2d5) = CONST 
    0x7cda6: CALLPRIVATE v7cd86(0x2d5)

    Begin block 0x7c366
    prev=[0xd], succ=[]
    =================================
    0x7c386: v7c386(0x2b0) = CONST 
    0x7c3a6: CALLPRIVATE v7c386(0x2b0)

}

function 0x177d(v177darg0) private {
    Begin block 0x177d
    prev=[], succ=[0x1786]
    =================================
    0x177e: v177e(0x1786) = CONST 
    0x1781: v1781 = CALLER 
    0x1782: v1782(0x1cd2) = CONST 
    0x1785: v1785_0 = CALLPRIVATE v1782(0x1cd2), v1781, v177e(0x1786)

    Begin block 0x1786
    prev=[0x177d], succ=[0x178d, 0x1791]
    =================================
    0x1787: v1787 = ISZERO v1785_0
    0x1788: v1788 = ISZERO v1787
    0x1789: v1789(0x1791) = CONST 
    0x178c: JUMPI v1789(0x1791), v1788

    Begin block 0x178d
    prev=[0x1786], succ=[]
    =================================
    0x178d: v178d(0x0) = CONST 
    0x1790: REVERT v178d(0x0), v178d(0x0)

    Begin block 0x1791
    prev=[0x1786], succ=[0x17a4, 0x17a8]
    =================================
    0x1792: v1792(0x3) = CONST 
    0x1794: v1794 = SLOAD v1792(0x3)
    0x1795: v1795(0xa0) = CONST 
    0x1797: v1797(0x2) = CONST 
    0x1799: v1799(0x10000000000000000000000000000000000000000) = EXP v1797(0x2), v1795(0xa0)
    0x179b: v179b = DIV v1794, v1799(0x10000000000000000000000000000000000000000)
    0x179c: v179c(0xff) = CONST 
    0x179e: v179e = AND v179c(0xff), v179b
    0x179f: v179f = ISZERO v179e
    0x17a0: v17a0(0x17a8) = CONST 
    0x17a3: JUMPI v17a0(0x17a8), v179f

    Begin block 0x17a4
    prev=[0x1791], succ=[]
    =================================
    0x17a4: v17a4(0x0) = CONST 
    0x17a7: REVERT v17a4(0x0), v17a4(0x0)

    Begin block 0x17a8
    prev=[0x1791], succ=[0x17b0]
    =================================
    0x17a9: v17a9(0x17b0) = CONST 
    0x17ac: v17ac(0x7bb) = CONST 
    0x17af: v17af_0 = CALLPRIVATE v17ac(0x7bb), v17a9(0x17b0)

    Begin block 0x17b0
    prev=[0x17a8], succ=[0x17b6, 0x17ba]
    =================================
    0x17b1: v17b1 = ISZERO v17af_0
    0x17b2: v17b2(0x17ba) = CONST 
    0x17b5: JUMPI v17b2(0x17ba), v17b1

    Begin block 0x17b6
    prev=[0x17b0], succ=[]
    =================================
    0x17b6: v17b6(0x0) = CONST 
    0x17b9: REVERT v17b6(0x0), v17b6(0x0)

    Begin block 0x17ba
    prev=[0x17b0], succ=[0x17c2]
    =================================
    0x17bb: v17bb(0x17c2) = CONST 
    0x17be: v17be(0x81e) = CONST 
    0x17c1: v17c1_0 = CALLPRIVATE v17be(0x81e), v17bb(0x17c2)

    Begin block 0x17c2
    prev=[0x17ba], succ=[0x1dbb]
    =================================
    0x17c3: v17c3(0x5) = CONST 
    0x17c5: SSTORE v17c3(0x5), v17c1_0
    0x17c6: v17c6(0x17cd) = CONST 
    0x17c9: v17c9(0x1dbb) = CONST 
    0x17cc: JUMP v17c9(0x1dbb)

    Begin block 0x1dbb
    prev=[0x17c2], succ=[0x1dc4]
    =================================
    0x1dbc: v1dbc(0x1dc4) = CONST 
    0x1dbf: v1dbf = CALLER 
    0x1dc0: v1dc0(0x1cd2) = CONST 
    0x1dc3: v1dc3_0 = CALLPRIVATE v1dc0(0x1cd2), v1dbf, v1dbc(0x1dc4)

    Begin block 0x1dc4
    prev=[0x1dbb], succ=[0x1dcb, 0x1dcf]
    =================================
    0x1dc5: v1dc5 = ISZERO v1dc3_0
    0x1dc6: v1dc6 = ISZERO v1dc5
    0x1dc7: v1dc7(0x1dcf) = CONST 
    0x1dca: JUMPI v1dc7(0x1dcf), v1dc6

    Begin block 0x1dcb
    prev=[0x1dc4], succ=[]
    =================================
    0x1dcb: v1dcb(0x0) = CONST 
    0x1dce: REVERT v1dcb(0x0), v1dcb(0x0)

    Begin block 0x1dcf
    prev=[0x1dc4], succ=[0x1de2, 0x1de6]
    =================================
    0x1dd0: v1dd0(0x3) = CONST 
    0x1dd2: v1dd2 = SLOAD v1dd0(0x3)
    0x1dd3: v1dd3(0xa0) = CONST 
    0x1dd5: v1dd5(0x2) = CONST 
    0x1dd7: v1dd7(0x10000000000000000000000000000000000000000) = EXP v1dd5(0x2), v1dd3(0xa0)
    0x1dd9: v1dd9 = DIV v1dd2, v1dd7(0x10000000000000000000000000000000000000000)
    0x1dda: v1dda(0xff) = CONST 
    0x1ddc: v1ddc = AND v1dda(0xff), v1dd9
    0x1ddd: v1ddd = ISZERO v1ddc
    0x1dde: v1dde(0x1de6) = CONST 
    0x1de1: JUMPI v1dde(0x1de6), v1ddd

    Begin block 0x1de2
    prev=[0x1dcf], succ=[]
    =================================
    0x1de2: v1de2(0x0) = CONST 
    0x1de5: REVERT v1de2(0x0), v1de2(0x0)

    Begin block 0x1de6
    prev=[0x1dcf], succ=[0x17cd]
    =================================
    0x1de7: v1de7(0x3) = CONST 
    0x1dea: v1dea = SLOAD v1de7(0x3)
    0x1deb: v1deb(0xff0000000000000000000000000000000000000000) = CONST 
    0x1e01: v1e01(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v1deb(0xff0000000000000000000000000000000000000000)
    0x1e02: v1e02 = AND v1e01(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v1dea
    0x1e03: v1e03(0xa0) = CONST 
    0x1e05: v1e05(0x2) = CONST 
    0x1e07: v1e07(0x10000000000000000000000000000000000000000) = EXP v1e05(0x2), v1e03(0xa0)
    0x1e08: v1e08 = OR v1e07(0x10000000000000000000000000000000000000000), v1e02
    0x1e0a: SSTORE v1de7(0x3), v1e08
    0x1e0b: v1e0b(0x6985a02210a168e66602d3235cb6db0e70f92b3ba4d376a33c0f3d9434bff625) = CONST 
    0x1e2c: v1e2c(0x40) = CONST 
    0x1e2e: v1e2e = MLOAD v1e2c(0x40)
    0x1e2f: v1e2f(0x40) = CONST 
    0x1e31: v1e31 = MLOAD v1e2f(0x40)
    0x1e34: v1e34 = SUB v1e2e, v1e31
    0x1e36: LOG1 v1e31, v1e34, v1e0b(0x6985a02210a168e66602d3235cb6db0e70f92b3ba4d376a33c0f3d9434bff625)
    0x1e37: JUMP v17c6(0x17cd)

    Begin block 0x17cd
    prev=[0x1de6], succ=[]
    =================================
    0x17ce: RETURNPRIVATE v177darg0

}

function TOKENS_ADVISORS()() public {
    Begin block 0x19200
    prev=[], succ=[0x5b100x19200]
    =================================
    0x1e68b: v1e68b(0x5b10) = CONST 
    0x1e6ab: JUMP v1e68b(0x5b10)

    Begin block 0x5b100x19200
    prev=[0x19200], succ=[0x6500x19200, 0x64c0x19200]
    =================================
    0x6460x19200: v19200646 = CALLVALUE 
    0x6470x19200: v19200647 = ISZERO v19200646
    0x6480x19200: v19200648(0x650) = CONST 
    0x64b0x19200: JUMPI v19200648(0x650), v19200647

    Begin block 0x6500x19200
    prev=[0x5b100x19200], succ=[0x1a490x19200]
    =================================
    0x6510x19200: v19200651(0x2c97f) = CONST 
    0x6540x19200: v19200654(0x1a49) = CONST 
    0x6570x19200: JUMP v19200654(0x1a49)

    Begin block 0x1a490x19200
    prev=[0x6500x19200], succ=[0x2c97f0x19200]
    =================================
    0x1a4a0x19200: v192001a4a(0x422ca8b0a00a4250000000) = CONST 
    0x1a570x19200: JUMP v19200651(0x2c97f)

    Begin block 0x2c97f0x19200
    prev=[0x1a490x19200], succ=[]
    =================================
    0x2c9800x19200: v192002c980(0x40) = CONST 
    0x2c9820x19200: v192002c982 = MLOAD v192002c980(0x40)
    0x2c9850x19200: MSTORE v192002c982, v192001a4a(0x422ca8b0a00a4250000000)
    0x2c9860x19200: v192002c986(0x20) = CONST 
    0x2c9880x19200: v192002c988 = ADD v192002c986(0x20), v192002c982
    0x2c9890x19200: v192002c989(0x40) = CONST 
    0x2c98b0x19200: v192002c98b = MLOAD v192002c989(0x40)
    0x2c98e0x19200: v192002c98e = SUB v192002c988, v192002c98b
    0x2c9900x19200: RETURN v192002c98b, v192002c98e

    Begin block 0x64c0x19200
    prev=[0x5b100x19200], succ=[]
    =================================
    0x64c0x19200: v1920064c(0x0) = CONST 
    0x64f0x19200: REVERT v1920064c(0x0), v1920064c(0x0)

}

function 0x1bfe(v1bfearg0, v1bfearg1, v1bfearg2) private {
    Begin block 0x1bfe
    prev=[], succ=[0x1c09, 0x1c0a]
    =================================
    0x1bff: v1bff(0x0) = CONST 
    0x1c03: v1c03 = GT v1bfearg0, v1bfearg1
    0x1c04: v1c04 = ISZERO v1c03
    0x1c05: v1c05(0x1c0a) = CONST 
    0x1c08: JUMPI v1c05(0x1c0a), v1c04

    Begin block 0x1c09
    prev=[0x1bfe], succ=[]
    =================================
    0x1c09: THROW 

    Begin block 0x1c0a
    prev=[0x1bfe], succ=[]
    =================================
    0x1c0d: v1c0d = SUB v1bfearg1, v1bfearg0
    0x1c0f: RETURNPRIVATE v1bfearg2, v1c0d

}

function 0x1c10(v1c10arg0, v1c10arg1, v1c10arg2) private {
    Begin block 0x1c10
    prev=[], succ=[0x1c1d, 0x1c2c]
    =================================
    0x1c11: v1c11(0x0) = CONST 
    0x1c15: v1c15 = MUL v1c10arg0, v1c10arg1
    0x1c17: v1c17 = ISZERO v1c10arg1
    0x1c19: v1c19(0x1c2c) = CONST 
    0x1c1c: JUMPI v1c19(0x1c2c), v1c17

    Begin block 0x1c1d
    prev=[0x1c10], succ=[0x1c28, 0x1c29]
    =================================
    0x1c22: v1c22 = ISZERO v1c10arg1
    0x1c23: v1c23 = ISZERO v1c22
    0x1c24: v1c24(0x1c29) = CONST 
    0x1c27: JUMPI v1c24(0x1c29), v1c23

    Begin block 0x1c28
    prev=[0x1c1d], succ=[]
    =================================
    0x1c28: THROW 

    Begin block 0x1c29
    prev=[0x1c1d], succ=[0x1c2c]
    =================================
    0x1c2a: v1c2a = DIV v1c15, v1c10arg1
    0x1c2b: v1c2b = EQ v1c2a, v1c10arg0
    0xbed0: vbed0(0x1c2c) = CONST 
    0xbef0: JUMP vbed0(0x1c2c)

    Begin block 0x1c2c
    prev=[0x1c10, 0x1c29], succ=[0x1c33, 0x2cde6]
    =================================
    0x1c2c_0x0: v1c2c_0 = PHI v1c17, v1c2b
    0x1c2d: v1c2d = ISZERO v1c2c_0
    0x1c2e: v1c2e = ISZERO v1c2d
    0x1c2f: v1c2f(0x2cde6) = CONST 
    0x1c32: JUMPI v1c2f(0x2cde6), v1c2e

    Begin block 0x1c33
    prev=[0x1c2c], succ=[]
    =================================
    0x1c33: THROW 

    Begin block 0x2cde6
    prev=[0x1c2c], succ=[]
    =================================
    0x2cdec: RETURNPRIVATE v1c10arg2, v1c15

}

function 0x1c3b(v1c3barg0, v1c3barg1, v1c3barg2) private {
    Begin block 0x1c3b
    prev=[], succ=[0x1c48, 0x1c49]
    =================================
    0x1c3c: v1c3c(0x0) = CONST 
    0x1c42: v1c42 = ISZERO v1c3barg0
    0x1c43: v1c43 = ISZERO v1c42
    0x1c44: v1c44(0x1c49) = CONST 
    0x1c47: JUMPI v1c44(0x1c49), v1c43

    Begin block 0x1c48
    prev=[0x1c3b], succ=[]
    =================================
    0x1c48: THROW 

    Begin block 0x1c49
    prev=[0x1c3b], succ=[]
    =================================
    0x1c4a: v1c4a = DIV v1c3barg1, v1c3barg0
    0x1c51: RETURNPRIVATE v1c3barg2, v1c4a

}

function 0x1c52(v1c52arg0, v1c52arg1, v1c52arg2) private {
    Begin block 0x1c52
    prev=[], succ=[0x1c60, 0x2ce0c]
    =================================
    0x1c53: v1c53(0x0) = CONST 
    0x1c57: v1c57 = ADD v1c52arg0, v1c52arg1
    0x1c5a: v1c5a = LT v1c57, v1c52arg1
    0x1c5b: v1c5b = ISZERO v1c5a
    0x1c5c: v1c5c(0x2ce0c) = CONST 
    0x1c5f: JUMPI v1c5c(0x2ce0c), v1c5b

    Begin block 0x1c60
    prev=[0x1c52], succ=[]
    =================================
    0x1c60: THROW 

    Begin block 0x2ce0c
    prev=[0x1c52], succ=[]
    =================================
    0x2ce12: RETURNPRIVATE v1c52arg2, v1c57

}

function 0x1c61(v1c61arg0) private {
    Begin block 0x1c61
    prev=[], succ=[0x1c77, 0x1c7b]
    =================================
    0x1c62: v1c62(0x3) = CONST 
    0x1c64: v1c64 = SLOAD v1c62(0x3)
    0x1c65: v1c65(0x0) = CONST 
    0x1c68: v1c68(0xa8) = CONST 
    0x1c6a: v1c6a(0x2) = CONST 
    0x1c6c: v1c6c(0x1000000000000000000000000000000000000000000) = EXP v1c6a(0x2), v1c68(0xa8)
    0x1c6e: v1c6e = DIV v1c64, v1c6c(0x1000000000000000000000000000000000000000000)
    0x1c6f: v1c6f(0xff) = CONST 
    0x1c71: v1c71 = AND v1c6f(0xff), v1c6e
    0x1c72: v1c72 = ISZERO v1c71
    0x1c73: v1c73(0x1c7b) = CONST 
    0x1c76: JUMPI v1c73(0x1c7b), v1c72

    Begin block 0x1c77
    prev=[0x1c61], succ=[]
    =================================
    0x1c77: v1c77(0x0) = CONST 
    0x1c7a: REVERT v1c77(0x0), v1c77(0x0)

    Begin block 0x1c7b
    prev=[0x1c61], succ=[]
    =================================
    0x1c7c: v1c7c(0x3) = CONST 
    0x1c7f: v1c7f = SLOAD v1c7c(0x3)
    0x1c80: v1c80(0xff000000000000000000000000000000000000000000) = CONST 
    0x1c97: v1c97(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff) = NOT v1c80(0xff000000000000000000000000000000000000000000)
    0x1c98: v1c98 = AND v1c97(0xffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffffff), v1c7f
    0x1c99: v1c99(0xa8) = CONST 
    0x1c9b: v1c9b(0x2) = CONST 
    0x1c9d: v1c9d(0x1000000000000000000000000000000000000000000) = EXP v1c9b(0x2), v1c99(0xa8)
    0x1c9e: v1c9e = OR v1c9d(0x1000000000000000000000000000000000000000000), v1c98
    0x1ca0: SSTORE v1c7c(0x3), v1c9e
    0x1ca1: v1ca1(0x6823b073d48d6e3a7d385eeb601452d680e74bb46afe3255a7d778f3a9b17681) = CONST 
    0x1cc2: v1cc2(0x40) = CONST 
    0x1cc4: v1cc4 = MLOAD v1cc2(0x40)
    0x1cc5: v1cc5(0x40) = CONST 
    0x1cc7: v1cc7 = MLOAD v1cc5(0x40)
    0x1cca: v1cca = SUB v1cc4, v1cc7
    0x1ccc: LOG1 v1cc7, v1cca, v1ca1(0x6823b073d48d6e3a7d385eeb601452d680e74bb46afe3255a7d778f3a9b17681)
    0x1cce: v1cce(0x1) = CONST 
    0x1cd1: RETURNPRIVATE v1c61arg0, v1cce(0x1)

}

function 0x1cd2(v1cd2arg0, v1cd2arg1) private {
    Begin block 0x1cd2
    prev=[], succ=[0x1cea, 0x2ce32]
    =================================
    0x1cd3: v1cd3(0x3) = CONST 
    0x1cd5: v1cd5 = SLOAD v1cd3(0x3)
    0x1cd6: v1cd6(0x0) = CONST 
    0x1cd9: v1cd9(0x1) = CONST 
    0x1cdb: v1cdb(0xa0) = CONST 
    0x1cdd: v1cdd(0x2) = CONST 
    0x1cdf: v1cdf(0x10000000000000000000000000000000000000000) = EXP v1cdd(0x2), v1cdb(0xa0)
    0x1ce0: v1ce0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1cdf(0x10000000000000000000000000000000000000000), v1cd9(0x1)
    0x1ce1: v1ce1 = AND v1ce0(0xffffffffffffffffffffffffffffffffffffffff), v1cd5
    0x1ce2: v1ce2 = ISZERO v1ce1
    0x1ce4: v1ce4 = ISZERO v1ce2
    0x1ce6: v1ce6(0x2ce32) = CONST 
    0x1ce9: JUMPI v1ce6(0x2ce32), v1ce2

    Begin block 0x1cea
    prev=[0x1cd2], succ=[0x2ce9e]
    =================================
    0x1ceb: v1ceb(0x3) = CONST 
    0x1ced: v1ced = SLOAD v1ceb(0x3)
    0x1cee: v1cee(0x1) = CONST 
    0x1cf0: v1cf0(0xa0) = CONST 
    0x1cf2: v1cf2(0x2) = CONST 
    0x1cf4: v1cf4(0x10000000000000000000000000000000000000000) = EXP v1cf2(0x2), v1cf0(0xa0)
    0x1cf5: v1cf5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1cf4(0x10000000000000000000000000000000000000000), v1cee(0x1)
    0x1cf8: v1cf8 = AND v1cf5(0xffffffffffffffffffffffffffffffffffffffff), v1cd2arg0
    0x1cfa: v1cfa = AND v1ced, v1cf5(0xffffffffffffffffffffffffffffffffffffffff)
    0x1cfb: v1cfb = EQ v1cfa, v1cf8
    0xc8d0: vc8d0(0x2ce9e) = CONST 
    0xc8f0: JUMP vc8d0(0x2ce9e)

    Begin block 0x2ce9e
    prev=[0x1cea], succ=[]
    =================================
    0x2cea3: RETURNPRIVATE v1cd2arg1, v1cfb

    Begin block 0x2ce32
    prev=[0x1cd2], succ=[]
    =================================
    0x2ce37: RETURNPRIVATE v1cd2arg1, v1ce4

}

function 0x1d02(v1d02arg0, v1d02arg1) private {
    Begin block 0x1d02
    prev=[], succ=[]
    =================================
    0x1d03: v1d03(0x0) = CONST 
    0x1d05: v1d05 = SLOAD v1d03(0x0)
    0x1d06: v1d06(0x1) = CONST 
    0x1d08: v1d08(0xa0) = CONST 
    0x1d0a: v1d0a(0x2) = CONST 
    0x1d0c: v1d0c(0x10000000000000000000000000000000000000000) = EXP v1d0a(0x2), v1d08(0xa0)
    0x1d0d: v1d0d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d0c(0x10000000000000000000000000000000000000000), v1d06(0x1)
    0x1d10: v1d10 = AND v1d0d(0xffffffffffffffffffffffffffffffffffffffff), v1d05
    0x1d12: v1d12 = AND v1d02arg0, v1d0d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d13: v1d13 = EQ v1d12, v1d10
    0x1d15: RETURNPRIVATE v1d02arg1, v1d13

}

function 0x1d16(v1d16arg0, v1d16arg1) private {
    Begin block 0x1d16
    prev=[], succ=[0x1d2e, 0x2ce57]
    =================================
    0x1d17: v1d17(0x2) = CONST 
    0x1d19: v1d19 = SLOAD v1d17(0x2)
    0x1d1a: v1d1a(0x0) = CONST 
    0x1d1d: v1d1d(0x1) = CONST 
    0x1d1f: v1d1f(0xa0) = CONST 
    0x1d21: v1d21(0x2) = CONST 
    0x1d23: v1d23(0x10000000000000000000000000000000000000000) = EXP v1d21(0x2), v1d1f(0xa0)
    0x1d24: v1d24(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d23(0x10000000000000000000000000000000000000000), v1d1d(0x1)
    0x1d25: v1d25 = AND v1d24(0xffffffffffffffffffffffffffffffffffffffff), v1d19
    0x1d26: v1d26 = ISZERO v1d25
    0x1d28: v1d28 = ISZERO v1d26
    0x1d2a: v1d2a(0x2ce57) = CONST 
    0x1d2d: JUMPI v1d2a(0x2ce57), v1d26

    Begin block 0x1d2e
    prev=[0x1d16], succ=[]
    =================================
    0x1d30: v1d30(0x2) = CONST 
    0x1d32: v1d32 = SLOAD v1d30(0x2)
    0x1d33: v1d33(0x1) = CONST 
    0x1d35: v1d35(0xa0) = CONST 
    0x1d37: v1d37(0x2) = CONST 
    0x1d39: v1d39(0x10000000000000000000000000000000000000000) = EXP v1d37(0x2), v1d35(0xa0)
    0x1d3a: v1d3a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d39(0x10000000000000000000000000000000000000000), v1d33(0x1)
    0x1d3d: v1d3d = AND v1d3a(0xffffffffffffffffffffffffffffffffffffffff), v1d32
    0x1d3f: v1d3f = AND v1d16arg0, v1d3a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d40: v1d40 = EQ v1d3f, v1d3d
    0x1d42: RETURNPRIVATE v1d16arg1, v1d40

    Begin block 0x2ce57
    prev=[0x1d16], succ=[]
    =================================
    0x2ce5c: RETURNPRIVATE v1d16arg1, v1d28

}

function TOKENS_FOUNDERS()() public {
    Begin block 0x1e6cb
    prev=[], succ=[0x5b100x1e6cb]
    =================================
    0x23b56: v23b56(0x5b10) = CONST 
    0x23b76: JUMP v23b56(0x5b10)

    Begin block 0x5b100x1e6cb
    prev=[0x1e6cb], succ=[0x64c0x1e6cb, 0x6500x1e6cb]
    =================================
    0x6460x1e6cb: v1e6cb646 = CALLVALUE 
    0x6470x1e6cb: v1e6cb647 = ISZERO v1e6cb646
    0x6480x1e6cb: v1e6cb648(0x650) = CONST 
    0x64b0x1e6cb: JUMPI v1e6cb648(0x650), v1e6cb647

    Begin block 0x64c0x1e6cb
    prev=[0x5b100x1e6cb], succ=[]
    =================================
    0x64c0x1e6cb: v1e6cb64c(0x0) = CONST 
    0x64f0x1e6cb: REVERT v1e6cb64c(0x0), v1e6cb64c(0x0)

    Begin block 0x6500x1e6cb
    prev=[0x5b100x1e6cb], succ=[0x1a490x1e6cb]
    =================================
    0x6510x1e6cb: v1e6cb651(0x2c97f) = CONST 
    0x6540x1e6cb: v1e6cb654(0x1a49) = CONST 
    0x6570x1e6cb: JUMP v1e6cb654(0x1a49)

    Begin block 0x1a490x1e6cb
    prev=[0x6500x1e6cb], succ=[0x2c97f0x1e6cb]
    =================================
    0x1a4a0x1e6cb: v1e6cb1a4a(0x422ca8b0a00a4250000000) = CONST 
    0x1a570x1e6cb: JUMP v1e6cb651(0x2c97f)

    Begin block 0x2c97f0x1e6cb
    prev=[0x1a490x1e6cb], succ=[]
    =================================
    0x2c9800x1e6cb: v1e6cb2c980(0x40) = CONST 
    0x2c9820x1e6cb: v1e6cb2c982 = MLOAD v1e6cb2c980(0x40)
    0x2c9850x1e6cb: MSTORE v1e6cb2c982, v1e6cb1a4a(0x422ca8b0a00a4250000000)
    0x2c9860x1e6cb: v1e6cb2c986(0x20) = CONST 
    0x2c9880x1e6cb: v1e6cb2c988 = ADD v1e6cb2c986(0x20), v1e6cb2c982
    0x2c9890x1e6cb: v1e6cb2c989(0x40) = CONST 
    0x2c98b0x1e6cb: v1e6cb2c98b = MLOAD v1e6cb2c989(0x40)
    0x2c98e0x1e6cb: v1e6cb2c98e = SUB v1e6cb2c988, v1e6cb2c98b
    0x2c9900x1e6cb: RETURN v1e6cb2c98b, v1e6cb2c98e

}

function fallback()() public {
    Begin block 0x263
    prev=[], succ=[0x276, 0x27a]
    =================================
    0x264: v264(0x3) = CONST 
    0x266: v266 = SLOAD v264(0x3)
    0x267: v267(0xa0) = CONST 
    0x269: v269(0x2) = CONST 
    0x26b: v26b(0x10000000000000000000000000000000000000000) = EXP v269(0x2), v267(0xa0)
    0x26d: v26d = DIV v266, v26b(0x10000000000000000000000000000000000000000)
    0x26e: v26e(0xff) = CONST 
    0x270: v270 = AND v26e(0xff), v26d
    0x271: v271 = ISZERO v270
    0x272: v272(0x27a) = CONST 
    0x275: JUMPI v272(0x27a), v271

    Begin block 0x276
    prev=[0x263], succ=[]
    =================================
    0x276: v276(0x0) = CONST 
    0x279: REVERT v276(0x0), v276(0x0)

    Begin block 0x27a
    prev=[0x263], succ=[0x282]
    =================================
    0x27b: v27b(0x282) = CONST 
    0x27e: v27e(0x7bb) = CONST 
    0x281: v281_0 = CALLPRIVATE v27e(0x7bb), v27b(0x282)

    Begin block 0x282
    prev=[0x27a], succ=[0x28a, 0x29a]
    =================================
    0x283: v283 = ISZERO v281_0
    0x285: v285 = ISZERO v283
    0x286: v286(0x29a) = CONST 
    0x289: JUMPI v286(0x29a), v285

    Begin block 0x28a
    prev=[0x282], succ=[0x297]
    =================================
    0x28b: v28b(0x5a0ae8d0) = CONST 
    0x290: v290(0x297) = CONST 
    0x293: v293(0x81e) = CONST 
    0x296: v296_0 = CALLPRIVATE v293(0x81e), v290(0x297)

    Begin block 0x297
    prev=[0x28a], succ=[0x29a]
    =================================
    0x298: v298 = LT v296_0, v28b(0x5a0ae8d0)
    0x299: v299 = ISZERO v298
    0x3cd0: v3cd0(0x29a) = CONST 
    0x3cf0: JUMP v3cd0(0x29a)

    Begin block 0x29a
    prev=[0x282, 0x297], succ=[0x2a1, 0x2a5]
    =================================
    0x29a_0x0: v29a_0 = PHI v283, v299
    0x29b: v29b = ISZERO v29a_0
    0x29c: v29c = ISZERO v29b
    0x29d: v29d(0x2a5) = CONST 
    0x2a0: JUMPI v29d(0x2a5), v29c

    Begin block 0x2a1
    prev=[0x29a], succ=[]
    =================================
    0x2a1: v2a1(0x0) = CONST 
    0x2a4: REVERT v2a1(0x0), v2a1(0x0)

    Begin block 0x2a5
    prev=[0x29a], succ=[0x2ad]
    =================================
    0x2a6: v2a6(0x2ad) = CONST 
    0x2a9: v2a9(0x822) = CONST 
    0x2ac: v2ac_0 = CALLPRIVATE v2a9(0x822), v2a6(0x2ad)

    Begin block 0x2ad
    prev=[0x2a5], succ=[]
    =================================
    0x2af: STOP 

}

function PHASE1_START_TIME()() public {
    Begin block 0x2b0
    prev=[], succ=[0x2b7, 0x2bb]
    =================================
    0x2b1: v2b1 = CALLVALUE 
    0x2b2: v2b2 = ISZERO v2b1
    0x2b3: v2b3(0x2bb) = CONST 
    0x2b6: JUMPI v2b3(0x2bb), v2b2

    Begin block 0x2b7
    prev=[0x2b0], succ=[]
    =================================
    0x2b7: v2b7(0x0) = CONST 
    0x2ba: REVERT v2b7(0x0), v2b7(0x0)

    Begin block 0x2bb
    prev=[0x2b0], succ=[0xbdb]
    =================================
    0x2bc: v2bc(0x23b96) = CONST 
    0x2bf: v2bf(0xbdb) = CONST 
    0x2c2: JUMP v2bf(0xbdb)

    Begin block 0xbdb
    prev=[0x2bb], succ=[0x23b96]
    =================================
    0xbdc: vbdc(0x5a0ae8d0) = CONST 
    0xbe2: JUMP v2bc(0x23b96)

    Begin block 0x23b96
    prev=[0xbdb], succ=[]
    =================================
    0x23b97: v23b97(0x40) = CONST 
    0x23b99: v23b99 = MLOAD v23b97(0x40)
    0x23b9c: MSTORE v23b99, vbdc(0x5a0ae8d0)
    0x23b9d: v23b9d(0x20) = CONST 
    0x23b9f: v23b9f = ADD v23b9d(0x20), v23b99
    0x23ba0: v23ba0(0x40) = CONST 
    0x23ba2: v23ba2 = MLOAD v23ba0(0x40)
    0x23ba5: v23ba5 = SUB v23b9f, v23ba2
    0x23ba7: RETURN v23ba2, v23ba5

}

function setTokensPerKEther(uint256)() public {
    Begin block 0x2d5
    prev=[], succ=[0x2dc, 0x2e0]
    =================================
    0x2d6: v2d6 = CALLVALUE 
    0x2d7: v2d7 = ISZERO v2d6
    0x2d8: v2d8(0x2e0) = CONST 
    0x2db: JUMPI v2d8(0x2e0), v2d7

    Begin block 0x2dc
    prev=[0x2d5], succ=[]
    =================================
    0x2dc: v2dc(0x0) = CONST 
    0x2df: REVERT v2dc(0x0), v2dc(0x0)

    Begin block 0x2e0
    prev=[0x2d5], succ=[0xbe3]
    =================================
    0x2e1: v2e1(0x23bc7) = CONST 
    0x2e4: v2e4(0x4) = CONST 
    0x2e6: v2e6 = CALLDATALOAD v2e4(0x4)
    0x2e7: v2e7(0xbe3) = CONST 
    0x2ea: JUMP v2e7(0xbe3)

    Begin block 0xbe3
    prev=[0x2e0], succ=[0xbee]
    =================================
    0xbe4: vbe4(0x0) = CONST 
    0xbe6: vbe6(0xbee) = CONST 
    0xbe9: vbe9 = CALLER 
    0xbea: vbea(0x1cd2) = CONST 
    0xbed: vbed_0 = CALLPRIVATE vbea(0x1cd2), vbe9, vbe6(0xbee)

    Begin block 0xbee
    prev=[0xbe3], succ=[0xbf5, 0xbf9]
    =================================
    0xbef: vbef = ISZERO vbed_0
    0xbf0: vbf0 = ISZERO vbef
    0xbf1: vbf1(0xbf9) = CONST 
    0xbf4: JUMPI vbf1(0xbf9), vbf0

    Begin block 0xbf5
    prev=[0xbee], succ=[]
    =================================
    0xbf5: vbf5(0x0) = CONST 
    0xbf8: REVERT vbf5(0x0), vbf5(0x0)

    Begin block 0xbf9
    prev=[0xbee], succ=[0xc01]
    =================================
    0xbfa: vbfa(0xc01) = CONST 
    0xbfd: vbfd(0x7bb) = CONST 
    0xc00: vc00_0 = CALLPRIVATE vbfd(0x7bb), vbfa(0xc01)

    Begin block 0xc01
    prev=[0xbf9], succ=[0xc07, 0xc0b]
    =================================
    0xc02: vc02 = ISZERO vc00_0
    0xc03: vc03(0xc0b) = CONST 
    0xc06: JUMPI vc03(0xc0b), vc02

    Begin block 0xc07
    prev=[0xc01], succ=[]
    =================================
    0xc07: vc07(0x0) = CONST 
    0xc0a: REVERT vc07(0x0), vc07(0x0)

    Begin block 0xc0b
    prev=[0xc01], succ=[0xc18]
    =================================
    0xc0c: vc0c(0x5a0ae8d0) = CONST 
    0xc11: vc11(0xc18) = CONST 
    0xc14: vc14(0x81e) = CONST 
    0xc17: vc17_0 = CALLPRIVATE vc14(0x81e), vc11(0xc18)

    Begin block 0xc18
    prev=[0xc0b], succ=[0xc1e, 0xc22]
    =================================
    0xc19: vc19 = LT vc17_0, vc0c(0x5a0ae8d0)
    0xc1a: vc1a(0xc22) = CONST 
    0xc1d: JUMPI vc1a(0xc22), vc19

    Begin block 0xc1e
    prev=[0xc18], succ=[]
    =================================
    0xc1e: vc1e(0x0) = CONST 
    0xc21: REVERT vc1e(0x0), vc1e(0x0)

    Begin block 0xc22
    prev=[0xc18], succ=[0xc2b, 0xc2f]
    =================================
    0xc23: vc23(0x0) = CONST 
    0xc26: vc26 = GT v2e6, vc23(0x0)
    0xc27: vc27(0xc2f) = CONST 
    0xc2a: JUMPI vc27(0xc2f), vc26

    Begin block 0xc2b
    prev=[0xc22], succ=[]
    =================================
    0xc2b: vc2b(0x0) = CONST 
    0xc2e: REVERT vc2b(0x0), vc2b(0x0)

    Begin block 0xc2f
    prev=[0xc22], succ=[0x23bc7]
    =================================
    0xc30: vc30(0x6) = CONST 
    0xc34: SSTORE vc30(0x6), v2e6
    0xc35: vc35(0xee386bebbe46d39825c2b93313aa1ab1dc57d4774cac81c6debb8c611c9227ab) = CONST 
    0xc57: vc57(0x40) = CONST 
    0xc59: vc59 = MLOAD vc57(0x40)
    0xc5c: MSTORE vc59, v2e6
    0xc5d: vc5d(0x20) = CONST 
    0xc5f: vc5f = ADD vc5d(0x20), vc59
    0xc60: vc60(0x40) = CONST 
    0xc62: vc62 = MLOAD vc60(0x40)
    0xc65: vc65 = SUB vc5f, vc62
    0xc67: LOG1 vc62, vc65, vc35(0xee386bebbe46d39825c2b93313aa1ab1dc57d4774cac81c6debb8c611c9227ab)
    0xc69: vc69(0x1) = CONST 
    0xc6e: JUMP v2e1(0x23bc7)

    Begin block 0x23bc7
    prev=[0xc2f], succ=[]
    =================================
    0x23bc8: v23bc8(0x40) = CONST 
    0x23bca: v23bca = MLOAD v23bc8(0x40)
    0x23bcc: v23bcc = ISZERO vc69(0x1)
    0x23bcd: v23bcd = ISZERO v23bcc
    0x23bcf: MSTORE v23bca, v23bcd
    0x23bd0: v23bd0(0x20) = CONST 
    0x23bd2: v23bd2 = ADD v23bd0(0x20), v23bca
    0x23bd3: v23bd3(0x40) = CONST 
    0x23bd5: v23bd5 = MLOAD v23bd3(0x40)
    0x23bd8: v23bd8 = SUB v23bd2, v23bd5
    0x23bda: RETURN v23bd5, v23bd8

}

function PURCHASE_DIVIDER()() public {
    Begin block 0x2ff
    prev=[], succ=[0x306, 0x30a]
    =================================
    0x300: v300 = CALLVALUE 
    0x301: v301 = ISZERO v300
    0x302: v302(0x30a) = CONST 
    0x305: JUMPI v302(0x30a), v301

    Begin block 0x306
    prev=[0x2ff], succ=[]
    =================================
    0x306: v306(0x0) = CONST 
    0x309: REVERT v306(0x0), v306(0x0)

    Begin block 0x30a
    prev=[0x2ff], succ=[0xc6f]
    =================================
    0x30b: v30b(0x23bfa) = CONST 
    0x30e: v30e(0xc6f) = CONST 
    0x311: JUMP v30e(0xc6f)

    Begin block 0xc6f
    prev=[0x30a], succ=[0x23bfa]
    =================================
    0xc70: vc70(0x3e8) = CONST 
    0xc74: JUMP v30b(0x23bfa)

    Begin block 0x23bfa
    prev=[0xc6f], succ=[]
    =================================
    0x23bfb: v23bfb(0x40) = CONST 
    0x23bfd: v23bfd = MLOAD v23bfb(0x40)
    0x23c00: MSTORE v23bfd, vc70(0x3e8)
    0x23c01: v23c01(0x20) = CONST 
    0x23c03: v23c03 = ADD v23c01(0x20), v23bfd
    0x23c04: v23c04(0x40) = CONST 
    0x23c06: v23c06 = MLOAD v23c04(0x40)
    0x23c09: v23c09 = SUB v23c03, v23c06
    0x23c0b: RETURN v23c06, v23c09

}

function TOKEN_NAME()() public {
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
    prev=[0x312], succ=[0xc75]
    =================================
    0x31e: v31e(0x23c2b) = CONST 
    0x321: v321(0xc75) = CONST 
    0x324: JUMP v321(0xc75)

    Begin block 0xc75
    prev=[0x31d], succ=[0x23c2b]
    =================================
    0xc76: vc76(0x40) = CONST 
    0xc79: vc79 = MLOAD vc76(0x40)
    0xc7c: vc7c = ADD vc79, vc76(0x40)
    0xc7d: vc7d(0x40) = CONST 
    0xc7f: MSTORE vc7d(0x40), vc7c
    0xc80: vc80(0xc) = CONST 
    0xc83: MSTORE vc79, vc80(0xc)
    0xc84: vc84(0x53696d706c6520546f6b656e0000000000000000000000000000000000000000) = CONST 
    0xca5: vca5(0x20) = CONST 
    0xca8: vca8 = ADD vc79, vca5(0x20)
    0xca9: MSTORE vca8, vc84(0x53696d706c6520546f6b656e0000000000000000000000000000000000000000)
    0xcab: JUMP v31e(0x23c2b)

    Begin block 0x23c2b
    prev=[0xc75], succ=[0x3490x312]
    =================================
    0x23c2c: v23c2c(0x40) = CONST 
    0x23c2e: v23c2e = MLOAD v23c2c(0x40)
    0x23c2f: v23c2f(0x20) = CONST 
    0x23c33: MSTORE v23c2e, v23c2f(0x20)
    0x23c37: v23c37 = ADD v23c2e, v23c2f(0x20)
    0x23c3b: v23c3b = MLOAD vc79
    0x23c3d: MSTORE v23c37, v23c3b
    0x23c3e: v23c3e(0x20) = CONST 
    0x23c40: v23c40 = ADD v23c3e(0x20), v23c37
    0x23c44: v23c44 = MLOAD vc79
    0x23c46: v23c46(0x20) = CONST 
    0x23c48: v23c48 = ADD v23c46(0x20), vc79
    0x23c4d: v23c4d(0x0) = CONST 
    0x27fd6: v27fd6(0x349) = CONST 
    0x27ff6: JUMP v27fd6(0x349)

    Begin block 0x3490x312
    prev=[0x23c2b, 0x3520x312], succ=[0x3610x312, 0x3520x312]
    =================================
    0x3490x312_0x0: v349312_0 = PHI v23c4d(0x0), v31235c
    0x34c0x312: v31234c = LT v349312_0, v23c44
    0x34d0x312: v31234d = ISZERO v31234c
    0x34e0x312: v31234e(0x361) = CONST 
    0x3510x312: JUMPI v31234e(0x361), v31234d

    Begin block 0x3610x312
    prev=[0x3490x312], succ=[0x3750x312, 0x38e0x312]
    =================================
    0x36a0x312: v31236a = ADD v23c44, v23c40
    0x36c0x312: v31236c(0x1f) = CONST 
    0x36e0x312: v31236e = AND v31236c(0x1f), v23c44
    0x3700x312: v312370 = ISZERO v31236e
    0x3710x312: v312371(0x38e) = CONST 
    0x3740x312: JUMPI v312371(0x38e), v312370

    Begin block 0x3750x312
    prev=[0x3610x312], succ=[0x38e0x312]
    =================================
    0x3770x312: v312377 = SUB v31236a, v31236e
    0x3790x312: v312379 = MLOAD v312377
    0x37a0x312: v31237a(0x1) = CONST 
    0x37d0x312: v31237d(0x20) = CONST 
    0x37f0x312: v31237f = SUB v31237d(0x20), v31236e
    0x3800x312: v312380(0x100) = CONST 
    0x3830x312: v312383 = EXP v312380(0x100), v31237f
    0x3840x312: v312384 = SUB v312383, v31237a(0x1)
    0x3850x312: v312385 = NOT v312384
    0x3860x312: v312386 = AND v312385, v312379
    0x3880x312: MSTORE v312377, v312386
    0x3890x312: v312389(0x20) = CONST 
    0x38b0x312: v31238b = ADD v312389(0x20), v312377
    0x50d00x312: v31250d0(0x38e) = CONST 
    0x50f00x312: JUMP v31250d0(0x38e)

    Begin block 0x38e0x312
    prev=[0x3610x312, 0x3750x312], succ=[]
    =================================
    0x38e0x312_0x1: v38e312_1 = PHI v31236a, v31238b
    0x3940x312: v312394(0x40) = CONST 
    0x3960x312: v312396 = MLOAD v312394(0x40)
    0x3990x312: v312399 = SUB v38e312_1, v312396
    0x39b0x312: RETURN v312396, v312399

    Begin block 0x3520x312
    prev=[0x3490x312], succ=[0x3490x312]
    =================================
    0x3520x312_0x0: v352312_0 = PHI v23c4d(0x0), v31235c
    0x3540x312: v312354 = ADD v23c48, v352312_0
    0x3550x312: v312355 = MLOAD v312354
    0x3580x312: v312358 = ADD v352312_0, v23c40
    0x3590x312: MSTORE v312358, v312355
    0x35a0x312: v31235a(0x20) = CONST 
    0x35c0x312: v31235c = ADD v31235a(0x20), v352312_0
    0x35d0x312: v31235d(0x349) = CONST 
    0x3600x312: JUMP v31235d(0x349)

}

function CONTRIBUTION_MAX()() public {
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
    prev=[0x39c], succ=[0xcac]
    =================================
    0x3a8: v3a8(0x28016) = CONST 
    0x3ab: v3ab(0xcac) = CONST 
    0x3ae: JUMP v3ab(0xcac)

    Begin block 0xcac
    prev=[0x3a7], succ=[0x28016]
    =================================
    0xcad: vcad(0x21e19e0c9bab2400000) = CONST 
    0xcb9: JUMP v3a8(0x28016)

    Begin block 0x28016
    prev=[0xcac], succ=[]
    =================================
    0x28017: v28017(0x40) = CONST 
    0x28019: v28019 = MLOAD v28017(0x40)
    0x2801c: MSTORE v28019, vcad(0x21e19e0c9bab2400000)
    0x2801d: v2801d(0x20) = CONST 
    0x2801f: v2801f = ADD v2801d(0x20), v28019
    0x28020: v28020(0x40) = CONST 
    0x28022: v28022 = MLOAD v28020(0x40)
    0x28025: v28025 = SUB v2801f, v28022
    0x28027: RETURN v28022, v28025

}

function TOKENS_ACCELERATOR()() public {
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
    prev=[0x3af], succ=[0xcba]
    =================================
    0x3bb: v3bb(0x28047) = CONST 
    0x3be: v3be(0xcba) = CONST 
    0x3c1: JUMP v3be(0xcba)

    Begin block 0xcba
    prev=[0x3ba], succ=[0x28047]
    =================================
    0xcbb: vcbb(0xb3fe97a2fafd2f40000000) = CONST 
    0xcc8: JUMP v3bb(0x28047)

    Begin block 0x28047
    prev=[0xcba], succ=[]
    =================================
    0x28048: v28048(0x40) = CONST 
    0x2804a: v2804a = MLOAD v28048(0x40)
    0x2804d: MSTORE v2804a, vcbb(0xb3fe97a2fafd2f40000000)
    0x2804e: v2804e(0x20) = CONST 
    0x28050: v28050 = ADD v2804e(0x20), v2804a
    0x28051: v28051(0x40) = CONST 
    0x28053: v28053 = MLOAD v28051(0x40)
    0x28056: v28056 = SUB v28050, v28053
    0x28058: RETURN v28053, v28056

}

function totalPresaleBonus()() public {
    Begin block 0x3c2
    prev=[], succ=[0x3c9, 0x3cd]
    =================================
    0x3c3: v3c3 = CALLVALUE 
    0x3c4: v3c4 = ISZERO v3c3
    0x3c5: v3c5(0x3cd) = CONST 
    0x3c8: JUMPI v3c5(0x3cd), v3c4

    Begin block 0x3c9
    prev=[0x3c2], succ=[]
    =================================
    0x3c9: v3c9(0x0) = CONST 
    0x3cc: REVERT v3c9(0x0), v3c9(0x0)

    Begin block 0x3cd
    prev=[0x3c2], succ=[0xcc9]
    =================================
    0x3ce: v3ce(0x28078) = CONST 
    0x3d1: v3d1(0xcc9) = CONST 
    0x3d4: JUMP v3d1(0xcc9)

    Begin block 0xcc9
    prev=[0x3cd], succ=[0x28078]
    =================================
    0xcca: vcca(0xd) = CONST 
    0xccc: vccc = SLOAD vcca(0xd)
    0xcce: JUMP v3ce(0x28078)

    Begin block 0x28078
    prev=[0xcc9], succ=[]
    =================================
    0x28079: v28079(0x40) = CONST 
    0x2807b: v2807b = MLOAD v28079(0x40)
    0x2807e: MSTORE v2807b, vccc
    0x2807f: v2807f(0x20) = CONST 
    0x28081: v28081 = ADD v2807f(0x20), v2807b
    0x28082: v28082(0x40) = CONST 
    0x28084: v28084 = MLOAD v28082(0x40)
    0x28087: v28087 = SUB v28081, v28084
    0x28089: RETURN v28084, v28087

}

function TOKEN_SYMBOL()() public {
    Begin block 0x3d5
    prev=[], succ=[0x3dc, 0x3e0]
    =================================
    0x3d6: v3d6 = CALLVALUE 
    0x3d7: v3d7 = ISZERO v3d6
    0x3d8: v3d8(0x3e0) = CONST 
    0x3db: JUMPI v3d8(0x3e0), v3d7

    Begin block 0x3dc
    prev=[0x3d5], succ=[]
    =================================
    0x3dc: v3dc(0x0) = CONST 
    0x3df: REVERT v3dc(0x0), v3dc(0x0)

    Begin block 0x3e0
    prev=[0x3d5], succ=[0xccf]
    =================================
    0x3e1: v3e1(0x280a9) = CONST 
    0x3e4: v3e4(0xccf) = CONST 
    0x3e7: JUMP v3e4(0xccf)

    Begin block 0xccf
    prev=[0x3e0], succ=[0x280a9]
    =================================
    0xcd0: vcd0(0x40) = CONST 
    0xcd3: vcd3 = MLOAD vcd0(0x40)
    0xcd6: vcd6 = ADD vcd3, vcd0(0x40)
    0xcd7: vcd7(0x40) = CONST 
    0xcd9: MSTORE vcd7(0x40), vcd6
    0xcda: vcda(0x2) = CONST 
    0xcdd: MSTORE vcd3, vcda(0x2)
    0xcde: vcde(0x5354000000000000000000000000000000000000000000000000000000000000) = CONST 
    0xcff: vcff(0x20) = CONST 
    0xd02: vd02 = ADD vcd3, vcff(0x20)
    0xd03: MSTORE vd02, vcde(0x5354000000000000000000000000000000000000000000000000000000000000)
    0xd05: JUMP v3e1(0x280a9)

    Begin block 0x280a9
    prev=[0xccf], succ=[0x3490x3d5]
    =================================
    0x280aa: v280aa(0x40) = CONST 
    0x280ac: v280ac = MLOAD v280aa(0x40)
    0x280ad: v280ad(0x20) = CONST 
    0x280b1: MSTORE v280ac, v280ad(0x20)
    0x280b5: v280b5 = ADD v280ac, v280ad(0x20)
    0x280b9: v280b9 = MLOAD vcd3
    0x280bb: MSTORE v280b5, v280b9
    0x280bc: v280bc(0x20) = CONST 
    0x280be: v280be = ADD v280bc(0x20), v280b5
    0x280c2: v280c2 = MLOAD vcd3
    0x280c4: v280c4(0x20) = CONST 
    0x280c6: v280c6 = ADD v280c4(0x20), vcd3
    0x280cb: v280cb(0x0) = CONST 
    0x2c454: v2c454(0x349) = CONST 
    0x2c474: JUMP v2c454(0x349)

    Begin block 0x3490x3d5
    prev=[0x280a9, 0x3520x3d5], succ=[0x3610x3d5, 0x3520x3d5]
    =================================
    0x3490x3d5_0x0: v3493d5_0 = PHI v280cb(0x0), v3d535c
    0x34c0x3d5: v3d534c = LT v3493d5_0, v280c2
    0x34d0x3d5: v3d534d = ISZERO v3d534c
    0x34e0x3d5: v3d534e(0x361) = CONST 
    0x3510x3d5: JUMPI v3d534e(0x361), v3d534d

    Begin block 0x3610x3d5
    prev=[0x3490x3d5], succ=[0x3750x3d5, 0x38e0x3d5]
    =================================
    0x36a0x3d5: v3d536a = ADD v280c2, v280be
    0x36c0x3d5: v3d536c(0x1f) = CONST 
    0x36e0x3d5: v3d536e = AND v3d536c(0x1f), v280c2
    0x3700x3d5: v3d5370 = ISZERO v3d536e
    0x3710x3d5: v3d5371(0x38e) = CONST 
    0x3740x3d5: JUMPI v3d5371(0x38e), v3d5370

    Begin block 0x3750x3d5
    prev=[0x3610x3d5], succ=[0x38e0x3d5]
    =================================
    0x3770x3d5: v3d5377 = SUB v3d536a, v3d536e
    0x3790x3d5: v3d5379 = MLOAD v3d5377
    0x37a0x3d5: v3d537a(0x1) = CONST 
    0x37d0x3d5: v3d537d(0x20) = CONST 
    0x37f0x3d5: v3d537f = SUB v3d537d(0x20), v3d536e
    0x3800x3d5: v3d5380(0x100) = CONST 
    0x3830x3d5: v3d5383 = EXP v3d5380(0x100), v3d537f
    0x3840x3d5: v3d5384 = SUB v3d5383, v3d537a(0x1)
    0x3850x3d5: v3d5385 = NOT v3d5384
    0x3860x3d5: v3d5386 = AND v3d5385, v3d5379
    0x3880x3d5: MSTORE v3d5377, v3d5386
    0x3890x3d5: v3d5389(0x20) = CONST 
    0x38b0x3d5: v3d538b = ADD v3d5389(0x20), v3d5377
    0x50d00x3d5: v3d550d0(0x38e) = CONST 
    0x50f00x3d5: JUMP v3d550d0(0x38e)

    Begin block 0x38e0x3d5
    prev=[0x3610x3d5, 0x3750x3d5], succ=[]
    =================================
    0x38e0x3d5_0x1: v38e3d5_1 = PHI v3d538b, v3d536a
    0x3940x3d5: v3d5394(0x40) = CONST 
    0x3960x3d5: v3d5396 = MLOAD v3d5394(0x40)
    0x3990x3d5: v3d5399 = SUB v38e3d5_1, v3d5396
    0x39b0x3d5: RETURN v3d5396, v3d5399

    Begin block 0x3520x3d5
    prev=[0x3490x3d5], succ=[0x3490x3d5]
    =================================
    0x3520x3d5_0x0: v3523d5_0 = PHI v280cb(0x0), v3d535c
    0x3540x3d5: v3d5354 = ADD v280c6, v3523d5_0
    0x3550x3d5: v3d5355 = MLOAD v3d5354
    0x3580x3d5: v3d5358 = ADD v3523d5_0, v280be
    0x3590x3d5: MSTORE v3d5358, v3d5355
    0x35a0x3d5: v3d535a(0x20) = CONST 
    0x35c0x3d5: v3d535c = ADD v3d535a(0x20), v3523d5_0
    0x35d0x3d5: v3d535d(0x349) = CONST 
    0x3600x3d5: JUMP v3d535d(0x349)

}

function setAdminAddress(address)() public {
    Begin block 0x3e8
    prev=[], succ=[0x3ef, 0x3f3]
    =================================
    0x3e9: v3e9 = CALLVALUE 
    0x3ea: v3ea = ISZERO v3e9
    0x3eb: v3eb(0x3f3) = CONST 
    0x3ee: JUMPI v3eb(0x3f3), v3ea

    Begin block 0x3ef
    prev=[0x3e8], succ=[]
    =================================
    0x3ef: v3ef(0x0) = CONST 
    0x3f2: REVERT v3ef(0x0), v3ef(0x0)

    Begin block 0x3f3
    prev=[0x3e8], succ=[0xd06]
    =================================
    0x3f4: v3f4(0x2c494) = CONST 
    0x3f7: v3f7(0x1) = CONST 
    0x3f9: v3f9(0xa0) = CONST 
    0x3fb: v3fb(0x2) = CONST 
    0x3fd: v3fd(0x10000000000000000000000000000000000000000) = EXP v3fb(0x2), v3f9(0xa0)
    0x3fe: v3fe(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3fd(0x10000000000000000000000000000000000000000), v3f7(0x1)
    0x3ff: v3ff(0x4) = CONST 
    0x401: v401 = CALLDATALOAD v3ff(0x4)
    0x402: v402 = AND v401, v3fe(0xffffffffffffffffffffffffffffffffffffffff)
    0x403: v403(0xd06) = CONST 
    0x406: JUMP v403(0xd06)

    Begin block 0xd06
    prev=[0x3f3], succ=[0xd11]
    =================================
    0xd07: vd07(0x0) = CONST 
    0xd09: vd09(0xd11) = CONST 
    0xd0c: vd0c = CALLER 
    0xd0d: vd0d(0x1d02) = CONST 
    0xd10: vd10_0 = CALLPRIVATE vd0d(0x1d02), vd0c, vd09(0xd11)

    Begin block 0xd11
    prev=[0xd06], succ=[0xd17, 0xd20]
    =================================
    0xd13: vd13(0xd20) = CONST 
    0xd16: JUMPI vd13(0xd20), vd10_0

    Begin block 0xd17
    prev=[0xd11], succ=[0xd20]
    =================================
    0xd18: vd18(0xd20) = CONST 
    0xd1b: vd1b = CALLER 
    0xd1c: vd1c(0x1cd2) = CONST 
    0xd1f: vd1f_0 = CALLPRIVATE vd1c(0x1cd2), vd1b, vd18(0xd20)

    Begin block 0xd20
    prev=[0xd11, 0xd17], succ=[0xd27, 0xd2b]
    =================================
    0xd20_0x0: vd20_0 = PHI vd1f_0, vd10_0
    0xd21: vd21 = ISZERO vd20_0
    0xd22: vd22 = ISZERO vd21
    0xd23: vd23(0xd2b) = CONST 
    0xd26: JUMPI vd23(0xd2b), vd22

    Begin block 0xd27
    prev=[0xd20], succ=[]
    =================================
    0xd27: vd27(0x0) = CONST 
    0xd2a: REVERT vd27(0x0), vd27(0x0)

    Begin block 0xd2b
    prev=[0xd20], succ=[0xd42, 0xd46]
    =================================
    0xd2c: vd2c(0x0) = CONST 
    0xd2e: vd2e = SLOAD vd2c(0x0)
    0xd2f: vd2f(0x1) = CONST 
    0xd31: vd31(0xa0) = CONST 
    0xd33: vd33(0x2) = CONST 
    0xd35: vd35(0x10000000000000000000000000000000000000000) = EXP vd33(0x2), vd31(0xa0)
    0xd36: vd36(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd35(0x10000000000000000000000000000000000000000), vd2f(0x1)
    0xd39: vd39 = AND vd36(0xffffffffffffffffffffffffffffffffffffffff), v402
    0xd3b: vd3b = AND vd2e, vd36(0xffffffffffffffffffffffffffffffffffffffff)
    0xd3c: vd3c = EQ vd3b, vd39
    0xd3d: vd3d = ISZERO vd3c
    0xd3e: vd3e(0xd46) = CONST 
    0xd41: JUMPI vd3e(0xd46), vd3d

    Begin block 0xd42
    prev=[0xd2b], succ=[]
    =================================
    0xd42: vd42(0x0) = CONST 
    0xd45: REVERT vd42(0x0), vd42(0x0)

    Begin block 0xd46
    prev=[0xd2b], succ=[0xd63, 0xd67]
    =================================
    0xd47: vd47 = ADDRESS 
    0xd48: vd48(0x1) = CONST 
    0xd4a: vd4a(0xa0) = CONST 
    0xd4c: vd4c(0x2) = CONST 
    0xd4e: vd4e(0x10000000000000000000000000000000000000000) = EXP vd4c(0x2), vd4a(0xa0)
    0xd4f: vd4f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd4e(0x10000000000000000000000000000000000000000), vd48(0x1)
    0xd50: vd50 = AND vd4f(0xffffffffffffffffffffffffffffffffffffffff), vd47
    0xd52: vd52(0x1) = CONST 
    0xd54: vd54(0xa0) = CONST 
    0xd56: vd56(0x2) = CONST 
    0xd58: vd58(0x10000000000000000000000000000000000000000) = EXP vd56(0x2), vd54(0xa0)
    0xd59: vd59(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd58(0x10000000000000000000000000000000000000000), vd52(0x1)
    0xd5a: vd5a = AND vd59(0xffffffffffffffffffffffffffffffffffffffff), v402
    0xd5b: vd5b = EQ vd5a, vd50
    0xd5c: vd5c = ISZERO vd5b
    0xd5d: vd5d = ISZERO vd5c
    0xd5e: vd5e = ISZERO vd5d
    0xd5f: vd5f(0xd67) = CONST 
    0xd62: JUMPI vd5f(0xd67), vd5e

    Begin block 0xd63
    prev=[0xd46], succ=[]
    =================================
    0xd63: vd63(0x0) = CONST 
    0xd66: REVERT vd63(0x0), vd63(0x0)

    Begin block 0xd67
    prev=[0xd46], succ=[0xd70]
    =================================
    0xd68: vd68(0xd70) = CONST 
    0xd6c: vd6c(0x1d16) = CONST 
    0xd6f: vd6f_0 = CALLPRIVATE vd6c(0x1d16), v402, vd68(0xd70)

    Begin block 0xd70
    prev=[0xd67], succ=[0xd76, 0xd7a]
    =================================
    0xd71: vd71 = ISZERO vd6f_0
    0xd72: vd72(0xd7a) = CONST 
    0xd75: JUMPI vd72(0xd7a), vd71

    Begin block 0xd76
    prev=[0xd70], succ=[]
    =================================
    0xd76: vd76(0x0) = CONST 
    0xd79: REVERT vd76(0x0), vd76(0x0)

    Begin block 0xd7a
    prev=[0xd70], succ=[0x2c494]
    =================================
    0xd7b: vd7b(0x3) = CONST 
    0xd7e: vd7e = SLOAD vd7b(0x3)
    0xd7f: vd7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd94: vd94(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vd7f(0xffffffffffffffffffffffffffffffffffffffff)
    0xd95: vd95 = AND vd94(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vd7e
    0xd96: vd96(0x1) = CONST 
    0xd98: vd98(0xa0) = CONST 
    0xd9a: vd9a(0x2) = CONST 
    0xd9c: vd9c(0x10000000000000000000000000000000000000000) = EXP vd9a(0x2), vd98(0xa0)
    0xd9d: vd9d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd9c(0x10000000000000000000000000000000000000000), vd96(0x1)
    0xd9f: vd9f = AND v402, vd9d(0xffffffffffffffffffffffffffffffffffffffff)
    0xda2: vda2 = OR vd9f, vd95
    0xda5: SSTORE vd7b(0x3), vda2
    0xda6: vda6(0x17bb0532ac84902a52bb6799529153f5ea501fc54fbcf3ea00dbd42bceb6b0f4) = CONST 
    0xdc7: vdc7(0x40) = CONST 
    0xdc9: vdc9 = MLOAD vdc7(0x40)
    0xdca: vdca(0x40) = CONST 
    0xdcc: vdcc = MLOAD vdca(0x40)
    0xdcf: vdcf = SUB vdc9, vdcc
    0xdd1: LOG2 vdcc, vdcf, vda6(0x17bb0532ac84902a52bb6799529153f5ea501fc54fbcf3ea00dbd42bceb6b0f4), vd9f
    0xdd3: vdd3(0x1) = CONST 
    0xdd8: JUMP v3f4(0x2c494)

    Begin block 0x2c494
    prev=[0xd7a], succ=[]
    =================================
    0x2c495: v2c495(0x40) = CONST 
    0x2c497: v2c497 = MLOAD v2c495(0x40)
    0x2c499: v2c499 = ISZERO vdd3(0x1)
    0x2c49a: v2c49a = ISZERO v2c499
    0x2c49c: MSTORE v2c497, v2c49a
    0x2c49d: v2c49d(0x20) = CONST 
    0x2c49f: v2c49f = ADD v2c49d(0x20), v2c497
    0x2c4a0: v2c4a0(0x40) = CONST 
    0x2c4a2: v2c4a2 = MLOAD v2c4a0(0x40)
    0x2c4a5: v2c4a5 = SUB v2c49f, v2c4a2
    0x2c4a7: RETURN v2c4a2, v2c4a5

}

function endTime()() public {
    Begin block 0x407
    prev=[], succ=[0x40e, 0x412]
    =================================
    0x408: v408 = CALLVALUE 
    0x409: v409 = ISZERO v408
    0x40a: v40a(0x412) = CONST 
    0x40d: JUMPI v40a(0x412), v409

    Begin block 0x40e
    prev=[0x407], succ=[]
    =================================
    0x40e: v40e(0x0) = CONST 
    0x411: REVERT v40e(0x0), v40e(0x0)

    Begin block 0x412
    prev=[0x407], succ=[0xdd9]
    =================================
    0x413: v413(0x2c4c7) = CONST 
    0x416: v416(0xdd9) = CONST 
    0x419: JUMP v416(0xdd9)

    Begin block 0xdd9
    prev=[0x412], succ=[0x2c4c7]
    =================================
    0xdda: vdda(0x4) = CONST 
    0xddc: vddc = SLOAD vdda(0x4)
    0xdde: JUMP v413(0x2c4c7)

    Begin block 0x2c4c7
    prev=[0xdd9], succ=[]
    =================================
    0x2c4c8: v2c4c8(0x40) = CONST 
    0x2c4ca: v2c4ca = MLOAD v2c4c8(0x40)
    0x2c4cd: MSTORE v2c4ca, vddc
    0x2c4ce: v2c4ce(0x20) = CONST 
    0x2c4d0: v2c4d0 = ADD v2c4ce(0x20), v2c4ca
    0x2c4d1: v2c4d1(0x40) = CONST 
    0x2c4d3: v2c4d3 = MLOAD v2c4d1(0x40)
    0x2c4d6: v2c4d6 = SUB v2c4d0, v2c4d3
    0x2c4d8: RETURN v2c4d3, v2c4d6

}

function TOKENS_SALE()() public {
    Begin block 0x41a
    prev=[], succ=[0x421, 0x425]
    =================================
    0x41b: v41b = CALLVALUE 
    0x41c: v41c = ISZERO v41b
    0x41d: v41d(0x425) = CONST 
    0x420: JUMPI v41d(0x425), v41c

    Begin block 0x421
    prev=[0x41a], succ=[]
    =================================
    0x421: v421(0x0) = CONST 
    0x424: REVERT v421(0x0), v421(0x0)

    Begin block 0x425
    prev=[0x41a], succ=[0xddf]
    =================================
    0x426: v426(0x2c4f8) = CONST 
    0x429: v429(0xddf) = CONST 
    0x42c: JUMP v429(0xddf)

    Begin block 0xddf
    prev=[0x425], succ=[0x2c4f8]
    =================================
    0xde0: vde0(0xc685fa11e01ec6f0000000) = CONST 
    0xded: JUMP v426(0x2c4f8)

    Begin block 0x2c4f8
    prev=[0xddf], succ=[]
    =================================
    0x2c4f9: v2c4f9(0x40) = CONST 
    0x2c4fb: v2c4fb = MLOAD v2c4f9(0x40)
    0x2c4fe: MSTORE v2c4fb, vde0(0xc685fa11e01ec6f0000000)
    0x2c4ff: v2c4ff(0x20) = CONST 
    0x2c501: v2c501 = ADD v2c4ff(0x20), v2c4fb
    0x2c502: v2c502(0x40) = CONST 
    0x2c504: v2c504 = MLOAD v2c502(0x40)
    0x2c507: v2c507 = SUB v2c501, v2c504
    0x2c509: RETURN v2c504, v2c507

}

function PHASE2_START_TIME()() public {
    Begin block 0x42d
    prev=[], succ=[0x434, 0x438]
    =================================
    0x42e: v42e = CALLVALUE 
    0x42f: v42f = ISZERO v42e
    0x430: v430(0x438) = CONST 
    0x433: JUMPI v430(0x438), v42f

    Begin block 0x434
    prev=[0x42d], succ=[]
    =================================
    0x434: v434(0x0) = CONST 
    0x437: REVERT v434(0x0), v434(0x0)

    Begin block 0x438
    prev=[0x42d], succ=[0xdee]
    =================================
    0x439: v439(0x2c529) = CONST 
    0x43c: v43c(0xdee) = CONST 
    0x43f: JUMP v43c(0xdee)

    Begin block 0xdee
    prev=[0x438], succ=[0x2c529]
    =================================
    0xdef: vdef(0x5a0c3a50) = CONST 
    0xdf5: JUMP v439(0x2c529)

    Begin block 0x2c529
    prev=[0xdee], succ=[]
    =================================
    0x2c52a: v2c52a(0x40) = CONST 
    0x2c52c: v2c52c = MLOAD v2c52a(0x40)
    0x2c52f: MSTORE v2c52c, vdef(0x5a0c3a50)
    0x2c530: v2c530(0x20) = CONST 
    0x2c532: v2c532 = ADD v2c530(0x20), v2c52c
    0x2c533: v2c533(0x40) = CONST 
    0x2c535: v2c535 = MLOAD v2c533(0x40)
    0x2c538: v2c538 = SUB v2c532, v2c535
    0x2c53a: RETURN v2c535, v2c538

}

function END_TIME()() public {
    Begin block 0x440
    prev=[], succ=[0x447, 0x44b]
    =================================
    0x441: v441 = CALLVALUE 
    0x442: v442 = ISZERO v441
    0x443: v443(0x44b) = CONST 
    0x446: JUMPI v443(0x44b), v442

    Begin block 0x447
    prev=[0x440], succ=[]
    =================================
    0x447: v447(0x0) = CONST 
    0x44a: REVERT v447(0x0), v447(0x0)

    Begin block 0x44b
    prev=[0x440], succ=[0xdf6]
    =================================
    0x44c: v44c(0x2c55a) = CONST 
    0x44f: v44f(0xdf6) = CONST 
    0x452: JUMP v44f(0xdf6)

    Begin block 0xdf6
    prev=[0x44b], succ=[0x2c55a]
    =================================
    0xdf7: vdf7(0x5a21524f) = CONST 
    0xdfd: JUMP v44c(0x2c55a)

    Begin block 0x2c55a
    prev=[0xdf6], succ=[]
    =================================
    0x2c55b: v2c55b(0x40) = CONST 
    0x2c55d: v2c55d = MLOAD v2c55b(0x40)
    0x2c560: MSTORE v2c55d, vdf7(0x5a21524f)
    0x2c561: v2c561(0x20) = CONST 
    0x2c563: v2c563 = ADD v2c561(0x20), v2c55d
    0x2c564: v2c564(0x40) = CONST 
    0x2c566: v2c566 = MLOAD v2c564(0x40)
    0x2c569: v2c569 = SUB v2c563, v2c566
    0x2c56b: RETURN v2c566, v2c569

}

function unpause()() public {
    Begin block 0x453
    prev=[], succ=[0x45a, 0x45e]
    =================================
    0x454: v454 = CALLVALUE 
    0x455: v455 = ISZERO v454
    0x456: v456(0x45e) = CONST 
    0x459: JUMPI v456(0x45e), v455

    Begin block 0x45a
    prev=[0x453], succ=[]
    =================================
    0x45a: v45a(0x0) = CONST 
    0x45d: REVERT v45a(0x0), v45a(0x0)

    Begin block 0x45e
    prev=[0x453], succ=[0x2c58b]
    =================================
    0x45f: v45f(0x2c58b) = CONST 
    0x462: v462(0xdfe) = CONST 
    0x465: CALLPRIVATE v462(0xdfe), v45f(0x2c58b)

    Begin block 0x2c58b
    prev=[0x45e], succ=[]
    =================================
    0x2c58c: STOP 

}

function finalize()() public {
    Begin block 0x468
    prev=[], succ=[0x46f, 0x473]
    =================================
    0x469: v469 = CALLVALUE 
    0x46a: v46a = ISZERO v469
    0x46b: v46b(0x473) = CONST 
    0x46e: JUMPI v46b(0x473), v46a

    Begin block 0x46f
    prev=[0x468], succ=[]
    =================================
    0x46f: v46f(0x0) = CONST 
    0x472: REVERT v46f(0x0), v46f(0x0)

    Begin block 0x473
    prev=[0x468], succ=[0x2c5ac]
    =================================
    0x474: v474(0x2c5ac) = CONST 
    0x477: v477(0xeab) = CONST 
    0x47a: v47a_0 = CALLPRIVATE v477(0xeab), v474(0x2c5ac)

    Begin block 0x2c5ac
    prev=[0x473], succ=[]
    =================================
    0x2c5ad: v2c5ad(0x40) = CONST 
    0x2c5af: v2c5af = MLOAD v2c5ad(0x40)
    0x2c5b1: v2c5b1 = ISZERO v47a_0
    0x2c5b2: v2c5b2 = ISZERO v2c5b1
    0x2c5b4: MSTORE v2c5af, v2c5b2
    0x2c5b5: v2c5b5(0x20) = CONST 
    0x2c5b7: v2c5b7 = ADD v2c5b5(0x20), v2c5af
    0x2c5b8: v2c5b8(0x40) = CONST 
    0x2c5ba: v2c5ba = MLOAD v2c5b8(0x40)
    0x2c5bd: v2c5bd = SUB v2c5b7, v2c5ba
    0x2c5bf: RETURN v2c5ba, v2c5bd

}

function updateWhitelist(address,uint8)() public {
    Begin block 0x47b
    prev=[], succ=[0x482, 0x486]
    =================================
    0x47c: v47c = CALLVALUE 
    0x47d: v47d = ISZERO v47c
    0x47e: v47e(0x486) = CONST 
    0x481: JUMPI v47e(0x486), v47d

    Begin block 0x482
    prev=[0x47b], succ=[]
    =================================
    0x482: v482(0x0) = CONST 
    0x485: REVERT v482(0x0), v482(0x0)

    Begin block 0x486
    prev=[0x47b], succ=[0xece]
    =================================
    0x487: v487(0x2c5df) = CONST 
    0x48a: v48a(0x1) = CONST 
    0x48c: v48c(0xa0) = CONST 
    0x48e: v48e(0x2) = CONST 
    0x490: v490(0x10000000000000000000000000000000000000000) = EXP v48e(0x2), v48c(0xa0)
    0x491: v491(0xffffffffffffffffffffffffffffffffffffffff) = SUB v490(0x10000000000000000000000000000000000000000), v48a(0x1)
    0x492: v492(0x4) = CONST 
    0x494: v494 = CALLDATALOAD v492(0x4)
    0x495: v495 = AND v494, v491(0xffffffffffffffffffffffffffffffffffffffff)
    0x496: v496(0xff) = CONST 
    0x498: v498(0x24) = CONST 
    0x49a: v49a = CALLDATALOAD v498(0x24)
    0x49b: v49b = AND v49a, v496(0xff)
    0x49c: v49c(0xece) = CONST 
    0x49f: JUMP v49c(0xece)

    Begin block 0xece
    prev=[0x486], succ=[0xed9]
    =================================
    0xecf: vecf(0x0) = CONST 
    0xed1: ved1(0xed9) = CONST 
    0xed4: ved4 = CALLER 
    0xed5: ved5(0x1d16) = CONST 
    0xed8: ved8_0 = CALLPRIVATE ved5(0x1d16), ved4, ved1(0xed9)

    Begin block 0xed9
    prev=[0xece], succ=[0xee0, 0xee4]
    =================================
    0xeda: veda = ISZERO ved8_0
    0xedb: vedb = ISZERO veda
    0xedc: vedc(0xee4) = CONST 
    0xedf: JUMPI vedc(0xee4), vedb

    Begin block 0xee0
    prev=[0xed9], succ=[]
    =================================
    0xee0: vee0(0x0) = CONST 
    0xee3: REVERT vee0(0x0), vee0(0x0)

    Begin block 0xee4
    prev=[0xed9], succ=[0xef5, 0xef9]
    =================================
    0xee5: vee5(0x1) = CONST 
    0xee7: vee7(0xa0) = CONST 
    0xee9: vee9(0x2) = CONST 
    0xeeb: veeb(0x10000000000000000000000000000000000000000) = EXP vee9(0x2), vee7(0xa0)
    0xeec: veec(0xffffffffffffffffffffffffffffffffffffffff) = SUB veeb(0x10000000000000000000000000000000000000000), vee5(0x1)
    0xeee: veee = AND v495, veec(0xffffffffffffffffffffffffffffffffffffffff)
    0xeef: veef = ISZERO veee
    0xef0: vef0 = ISZERO veef
    0xef1: vef1(0xef9) = CONST 
    0xef4: JUMPI vef1(0xef9), vef0

    Begin block 0xef5
    prev=[0xee4], succ=[]
    =================================
    0xef5: vef5(0x0) = CONST 
    0xef8: REVERT vef5(0x0), vef5(0x0)

    Begin block 0xef9
    prev=[0xee4], succ=[0xf06, 0xf0a]
    =================================
    0xefa: vefa(0x2) = CONST 
    0xefc: vefc(0xff) = CONST 
    0xeff: veff = AND v49b, vefc(0xff)
    0xf00: vf00 = GT veff, vefa(0x2)
    0xf01: vf01 = ISZERO vf00
    0xf02: vf02(0xf0a) = CONST 
    0xf05: JUMPI vf02(0xf0a), vf01

    Begin block 0xf06
    prev=[0xef9], succ=[]
    =================================
    0xf06: vf06(0x0) = CONST 
    0xf09: REVERT vf06(0x0), vf06(0x0)

    Begin block 0xf0a
    prev=[0xef9], succ=[0xf12]
    =================================
    0xf0b: vf0b(0xf12) = CONST 
    0xf0e: vf0e(0x7bb) = CONST 
    0xf11: vf11_0 = CALLPRIVATE vf0e(0x7bb), vf0b(0xf12)

    Begin block 0xf12
    prev=[0xf0a], succ=[0xf18, 0xf1c]
    =================================
    0xf13: vf13 = ISZERO vf11_0
    0xf14: vf14(0xf1c) = CONST 
    0xf17: JUMPI vf14(0xf1c), vf13

    Begin block 0xf18
    prev=[0xf12], succ=[]
    =================================
    0xf18: vf18(0x0) = CONST 
    0xf1b: REVERT vf18(0x0), vf18(0x0)

    Begin block 0xf1c
    prev=[0xf12], succ=[0x2c5df]
    =================================
    0xf1d: vf1d(0x1) = CONST 
    0xf1f: vf1f(0xa0) = CONST 
    0xf21: vf21(0x2) = CONST 
    0xf23: vf23(0x10000000000000000000000000000000000000000) = EXP vf21(0x2), vf1f(0xa0)
    0xf24: vf24(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf23(0x10000000000000000000000000000000000000000), vf1d(0x1)
    0xf26: vf26 = AND v495, vf24(0xffffffffffffffffffffffffffffffffffffffff)
    0xf27: vf27(0x0) = CONST 
    0xf2b: MSTORE vf27(0x0), vf26
    0xf2c: vf2c(0xe) = CONST 
    0xf2e: vf2e(0x20) = CONST 
    0xf30: MSTORE vf2e(0x20), vf2c(0xe)
    0xf31: vf31(0x40) = CONST 
    0xf36: vf36 = SHA3 vf27(0x0), vf31(0x40)
    0xf38: vf38 = SLOAD vf36
    0xf39: vf39(0xff) = CONST 
    0xf3b: vf3b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vf39(0xff)
    0xf3c: vf3c = AND vf3b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vf38
    0xf3d: vf3d(0xff) = CONST 
    0xf40: vf40 = AND v49b, vf3d(0xff)
    0xf41: vf41 = OR vf40, vf3c
    0xf43: SSTORE vf36, vf41
    0xf44: vf44(0x7ed18aa59a2962897d3e7ed3da887dfb6a03cca6c3cfe8d74e55130f631791c8) = CONST 
    0xf68: vf68 = MLOAD vf31(0x40)
    0xf69: vf69(0xff) = CONST 
    0xf6d: vf6d = AND v49b, vf69(0xff)
    0xf6f: MSTORE vf68, vf6d
    0xf70: vf70(0x20) = CONST 
    0xf72: vf72 = ADD vf70(0x20), vf68
    0xf73: vf73(0x40) = CONST 
    0xf75: vf75 = MLOAD vf73(0x40)
    0xf78: vf78 = SUB vf72, vf75
    0xf7a: LOG2 vf75, vf78, vf44(0x7ed18aa59a2962897d3e7ed3da887dfb6a03cca6c3cfe8d74e55130f631791c8), vf26
    0xf7c: vf7c(0x1) = CONST 
    0xf82: JUMP v487(0x2c5df)

    Begin block 0x2c5df
    prev=[0xf1c], succ=[]
    =================================
    0x2c5e0: v2c5e0(0x40) = CONST 
    0x2c5e2: v2c5e2 = MLOAD v2c5e0(0x40)
    0x2c5e4: v2c5e4 = ISZERO vf7c(0x1)
    0x2c5e5: v2c5e5 = ISZERO v2c5e4
    0x2c5e7: MSTORE v2c5e2, v2c5e5
    0x2c5e8: v2c5e8(0x20) = CONST 
    0x2c5ea: v2c5ea = ADD v2c5e8(0x20), v2c5e2
    0x2c5eb: v2c5eb(0x40) = CONST 
    0x2c5ed: v2c5ed = MLOAD v2c5eb(0x40)
    0x2c5f0: v2c5f0 = SUB v2c5ea, v2c5ed
    0x2c5f2: RETURN v2c5ed, v2c5f0

}

function wallet()() public {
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
    prev=[0x4a0], succ=[0xf83]
    =================================
    0x4ac: v4ac(0x2c612) = CONST 
    0x4af: v4af(0xf83) = CONST 
    0x4b2: JUMP v4af(0xf83)

    Begin block 0xf83
    prev=[0x4ab], succ=[0x2c612]
    =================================
    0xf84: vf84(0x8) = CONST 
    0xf86: vf86 = SLOAD vf84(0x8)
    0xf87: vf87(0x1) = CONST 
    0xf89: vf89(0xa0) = CONST 
    0xf8b: vf8b(0x2) = CONST 
    0xf8d: vf8d(0x10000000000000000000000000000000000000000) = EXP vf8b(0x2), vf89(0xa0)
    0xf8e: vf8e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf8d(0x10000000000000000000000000000000000000000), vf87(0x1)
    0xf8f: vf8f = AND vf8e(0xffffffffffffffffffffffffffffffffffffffff), vf86
    0xf91: JUMP v4ac(0x2c612)

    Begin block 0x2c612
    prev=[0xf83], succ=[]
    =================================
    0x2c613: v2c613(0x40) = CONST 
    0x2c615: v2c615 = MLOAD v2c613(0x40)
    0x2c616: v2c616(0x1) = CONST 
    0x2c618: v2c618(0xa0) = CONST 
    0x2c61a: v2c61a(0x2) = CONST 
    0x2c61c: v2c61c(0x10000000000000000000000000000000000000000) = EXP v2c61a(0x2), v2c618(0xa0)
    0x2c61d: v2c61d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c61c(0x10000000000000000000000000000000000000000), v2c616(0x1)
    0x2c620: v2c620 = AND vf8f, v2c61d(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c622: MSTORE v2c615, v2c620
    0x2c623: v2c623(0x20) = CONST 
    0x2c625: v2c625 = ADD v2c623(0x20), v2c615
    0x2c626: v2c626(0x40) = CONST 
    0x2c628: v2c628 = MLOAD v2c626(0x40)
    0x2c62b: v2c62b = SUB v2c625, v2c628
    0x2c62d: RETURN v2c628, v2c62b

}

function tokenContract()() public {
    Begin block 0x4cf
    prev=[], succ=[0x4d6, 0x4da]
    =================================
    0x4d0: v4d0 = CALLVALUE 
    0x4d1: v4d1 = ISZERO v4d0
    0x4d2: v4d2(0x4da) = CONST 
    0x4d5: JUMPI v4d2(0x4da), v4d1

    Begin block 0x4d6
    prev=[0x4cf], succ=[]
    =================================
    0x4d6: v4d6(0x0) = CONST 
    0x4d9: REVERT v4d6(0x0), v4d6(0x0)

    Begin block 0x4da
    prev=[0x4cf], succ=[0xf92]
    =================================
    0x4db: v4db(0x2c64d) = CONST 
    0x4de: v4de(0xf92) = CONST 
    0x4e1: JUMP v4de(0xf92)

    Begin block 0xf92
    prev=[0x4da], succ=[0x2c64d]
    =================================
    0xf93: vf93(0x9) = CONST 
    0xf95: vf95 = SLOAD vf93(0x9)
    0xf96: vf96(0x1) = CONST 
    0xf98: vf98(0xa0) = CONST 
    0xf9a: vf9a(0x2) = CONST 
    0xf9c: vf9c(0x10000000000000000000000000000000000000000) = EXP vf9a(0x2), vf98(0xa0)
    0xf9d: vf9d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf9c(0x10000000000000000000000000000000000000000), vf96(0x1)
    0xf9e: vf9e = AND vf9d(0xffffffffffffffffffffffffffffffffffffffff), vf95
    0xfa0: JUMP v4db(0x2c64d)

    Begin block 0x2c64d
    prev=[0xf92], succ=[]
    =================================
    0x2c64e: v2c64e(0x40) = CONST 
    0x2c650: v2c650 = MLOAD v2c64e(0x40)
    0x2c651: v2c651(0x1) = CONST 
    0x2c653: v2c653(0xa0) = CONST 
    0x2c655: v2c655(0x2) = CONST 
    0x2c657: v2c657(0x10000000000000000000000000000000000000000) = EXP v2c655(0x2), v2c653(0xa0)
    0x2c658: v2c658(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c657(0x10000000000000000000000000000000000000000), v2c651(0x1)
    0x2c65b: v2c65b = AND vf9e, v2c658(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c65d: MSTORE v2c650, v2c65b
    0x2c65e: v2c65e(0x20) = CONST 
    0x2c660: v2c660 = ADD v2c65e(0x20), v2c650
    0x2c661: v2c661(0x40) = CONST 
    0x2c663: v2c663 = MLOAD v2c661(0x40)
    0x2c666: v2c666 = SUB v2c660, v2c663
    0x2c668: RETURN v2c663, v2c666

}

function TOKEN_DECIMALS()() public {
    Begin block 0x4e2
    prev=[], succ=[0x4e9, 0x4ed]
    =================================
    0x4e3: v4e3 = CALLVALUE 
    0x4e4: v4e4 = ISZERO v4e3
    0x4e5: v4e5(0x4ed) = CONST 
    0x4e8: JUMPI v4e5(0x4ed), v4e4

    Begin block 0x4e9
    prev=[0x4e2], succ=[]
    =================================
    0x4e9: v4e9(0x0) = CONST 
    0x4ec: REVERT v4e9(0x0), v4e9(0x0)

    Begin block 0x4ed
    prev=[0x4e2], succ=[0xfa1]
    =================================
    0x4ee: v4ee(0x2c688) = CONST 
    0x4f1: v4f1(0xfa1) = CONST 
    0x4f4: JUMP v4f1(0xfa1)

    Begin block 0xfa1
    prev=[0x4ed], succ=[0x2c688]
    =================================
    0xfa2: vfa2(0x12) = CONST 
    0xfa5: JUMP v4ee(0x2c688)

    Begin block 0x2c688
    prev=[0xfa1], succ=[]
    =================================
    0x2c689: v2c689(0x40) = CONST 
    0x2c68b: v2c68b = MLOAD v2c689(0x40)
    0x2c68c: v2c68c(0xff) = CONST 
    0x2c690: v2c690 = AND vfa2(0x12), v2c68c(0xff)
    0x2c692: MSTORE v2c68b, v2c690
    0x2c693: v2c693(0x20) = CONST 
    0x2c695: v2c695 = ADD v2c693(0x20), v2c68b
    0x2c696: v2c696(0x40) = CONST 
    0x2c698: v2c698 = MLOAD v2c696(0x40)
    0x2c69b: v2c69b = SUB v2c695, v2c698
    0x2c69d: RETURN v2c698, v2c69b

}

function paused()() public {
    Begin block 0x50b
    prev=[], succ=[0x512, 0x516]
    =================================
    0x50c: v50c = CALLVALUE 
    0x50d: v50d = ISZERO v50c
    0x50e: v50e(0x516) = CONST 
    0x511: JUMPI v50e(0x516), v50d

    Begin block 0x512
    prev=[0x50b], succ=[]
    =================================
    0x512: v512(0x0) = CONST 
    0x515: REVERT v512(0x0), v512(0x0)

    Begin block 0x516
    prev=[0x50b], succ=[0xfa6]
    =================================
    0x517: v517(0x2c6bd) = CONST 
    0x51a: v51a(0xfa6) = CONST 
    0x51d: JUMP v51a(0xfa6)

    Begin block 0xfa6
    prev=[0x516], succ=[0x2c6bd]
    =================================
    0xfa7: vfa7(0x3) = CONST 
    0xfa9: vfa9 = SLOAD vfa7(0x3)
    0xfaa: vfaa(0xa0) = CONST 
    0xfac: vfac(0x2) = CONST 
    0xfae: vfae(0x10000000000000000000000000000000000000000) = EXP vfac(0x2), vfaa(0xa0)
    0xfb0: vfb0 = DIV vfa9, vfae(0x10000000000000000000000000000000000000000)
    0xfb1: vfb1(0xff) = CONST 
    0xfb3: vfb3 = AND vfb1(0xff), vfb0
    0xfb5: JUMP v517(0x2c6bd)

    Begin block 0x2c6bd
    prev=[0xfa6], succ=[]
    =================================
    0x2c6be: v2c6be(0x40) = CONST 
    0x2c6c0: v2c6c0 = MLOAD v2c6be(0x40)
    0x2c6c2: v2c6c2 = ISZERO vfb3
    0x2c6c3: v2c6c3 = ISZERO v2c6c2
    0x2c6c5: MSTORE v2c6c0, v2c6c3
    0x2c6c6: v2c6c6(0x20) = CONST 
    0x2c6c8: v2c6c8 = ADD v2c6c6(0x20), v2c6c0
    0x2c6c9: v2c6c9(0x40) = CONST 
    0x2c6cb: v2c6cb = MLOAD v2c6c9(0x40)
    0x2c6ce: v2c6ce = SUB v2c6c8, v2c6cb
    0x2c6d0: RETURN v2c6cb, v2c6ce

}

function totalTokensSold()() public {
    Begin block 0x51e
    prev=[], succ=[0x525, 0x529]
    =================================
    0x51f: v51f = CALLVALUE 
    0x520: v520 = ISZERO v51f
    0x521: v521(0x529) = CONST 
    0x524: JUMPI v521(0x529), v520

    Begin block 0x525
    prev=[0x51e], succ=[]
    =================================
    0x525: v525(0x0) = CONST 
    0x528: REVERT v525(0x0), v525(0x0)

    Begin block 0x529
    prev=[0x51e], succ=[0xfb6]
    =================================
    0x52a: v52a(0x2c6f0) = CONST 
    0x52d: v52d(0xfb6) = CONST 
    0x530: JUMP v52d(0xfb6)

    Begin block 0xfb6
    prev=[0x529], succ=[0x2c6f0]
    =================================
    0xfb7: vfb7(0xb) = CONST 
    0xfb9: vfb9 = SLOAD vfb7(0xb)
    0xfbb: JUMP v52a(0x2c6f0)

    Begin block 0x2c6f0
    prev=[0xfb6], succ=[]
    =================================
    0x2c6f1: v2c6f1(0x40) = CONST 
    0x2c6f3: v2c6f3 = MLOAD v2c6f1(0x40)
    0x2c6f6: MSTORE v2c6f3, vfb9
    0x2c6f7: v2c6f7(0x20) = CONST 
    0x2c6f9: v2c6f9 = ADD v2c6f7(0x20), v2c6f3
    0x2c6fa: v2c6fa(0x40) = CONST 
    0x2c6fc: v2c6fc = MLOAD v2c6fa(0x40)
    0x2c6ff: v2c6ff = SUB v2c6f9, v2c6fc
    0x2c701: RETURN v2c6fc, v2c6ff

}

function setPhase1AccountTokensMax(uint256)() public {
    Begin block 0x531
    prev=[], succ=[0x538, 0x53c]
    =================================
    0x532: v532 = CALLVALUE 
    0x533: v533 = ISZERO v532
    0x534: v534(0x53c) = CONST 
    0x537: JUMPI v534(0x53c), v533

    Begin block 0x538
    prev=[0x531], succ=[]
    =================================
    0x538: v538(0x0) = CONST 
    0x53b: REVERT v538(0x0), v538(0x0)

    Begin block 0x53c
    prev=[0x531], succ=[0xfbc]
    =================================
    0x53d: v53d(0x2c721) = CONST 
    0x540: v540(0x4) = CONST 
    0x542: v542 = CALLDATALOAD v540(0x4)
    0x543: v543(0xfbc) = CONST 
    0x546: JUMP v543(0xfbc)

    Begin block 0xfbc
    prev=[0x53c], succ=[0xfc7]
    =================================
    0xfbd: vfbd(0x0) = CONST 
    0xfbf: vfbf(0xfc7) = CONST 
    0xfc2: vfc2 = CALLER 
    0xfc3: vfc3(0x1cd2) = CONST 
    0xfc6: vfc6_0 = CALLPRIVATE vfc3(0x1cd2), vfc2, vfbf(0xfc7)

    Begin block 0xfc7
    prev=[0xfbc], succ=[0xfce, 0xfd2]
    =================================
    0xfc8: vfc8 = ISZERO vfc6_0
    0xfc9: vfc9 = ISZERO vfc8
    0xfca: vfca(0xfd2) = CONST 
    0xfcd: JUMPI vfca(0xfd2), vfc9

    Begin block 0xfce
    prev=[0xfc7], succ=[]
    =================================
    0xfce: vfce(0x0) = CONST 
    0xfd1: REVERT vfce(0x0), vfce(0x0)

    Begin block 0xfd2
    prev=[0xfc7], succ=[0xfda]
    =================================
    0xfd3: vfd3(0xfda) = CONST 
    0xfd6: vfd6(0x7bb) = CONST 
    0xfd9: vfd9_0 = CALLPRIVATE vfd6(0x7bb), vfd3(0xfda)

    Begin block 0xfda
    prev=[0xfd2], succ=[0xfe0, 0xfe4]
    =================================
    0xfdb: vfdb = ISZERO vfd9_0
    0xfdc: vfdc(0xfe4) = CONST 
    0xfdf: JUMPI vfdc(0xfe4), vfdb

    Begin block 0xfe0
    prev=[0xfda], succ=[]
    =================================
    0xfe0: vfe0(0x0) = CONST 
    0xfe3: REVERT vfe0(0x0), vfe0(0x0)

    Begin block 0xfe4
    prev=[0xfda], succ=[0xff1]
    =================================
    0xfe5: vfe5(0x5a0ae8d0) = CONST 
    0xfea: vfea(0xff1) = CONST 
    0xfed: vfed(0x81e) = CONST 
    0xff0: vff0_0 = CALLPRIVATE vfed(0x81e), vfea(0xff1)

    Begin block 0xff1
    prev=[0xfe4], succ=[0xff7, 0xffb]
    =================================
    0xff2: vff2 = LT vff0_0, vfe5(0x5a0ae8d0)
    0xff3: vff3(0xffb) = CONST 
    0xff6: JUMPI vff3(0xffb), vff2

    Begin block 0xff7
    prev=[0xff1], succ=[]
    =================================
    0xff7: vff7(0x0) = CONST 
    0xffa: REVERT vff7(0x0), vff7(0x0)

    Begin block 0xffb
    prev=[0xff1], succ=[0x1004, 0x1008]
    =================================
    0xffc: vffc(0x0) = CONST 
    0xfff: vfff = GT v542, vffc(0x0)
    0x1000: v1000(0x1008) = CONST 
    0x1003: JUMPI v1000(0x1008), vfff

    Begin block 0x1004
    prev=[0xffb], succ=[]
    =================================
    0x1004: v1004(0x0) = CONST 
    0x1007: REVERT v1004(0x0), v1004(0x0)

    Begin block 0x1008
    prev=[0xffb], succ=[0x2c721]
    =================================
    0x1009: v1009(0x7) = CONST 
    0x100d: SSTORE v1009(0x7), v542
    0x100e: v100e(0x744598cd73b148cd670bce32eb1ef87a62ed5b38792946e86f562d0860213ed4) = CONST 
    0x1030: v1030(0x40) = CONST 
    0x1032: v1032 = MLOAD v1030(0x40)
    0x1035: MSTORE v1032, v542
    0x1036: v1036(0x20) = CONST 
    0x1038: v1038 = ADD v1036(0x20), v1032
    0x1039: v1039(0x40) = CONST 
    0x103b: v103b = MLOAD v1039(0x40)
    0x103e: v103e = SUB v1038, v103b
    0x1040: LOG1 v103b, v103e, v100e(0x744598cd73b148cd670bce32eb1ef87a62ed5b38792946e86f562d0860213ed4)
    0x1042: v1042(0x1) = CONST 
    0x1047: JUMP v53d(0x2c721)

    Begin block 0x2c721
    prev=[0x1008], succ=[]
    =================================
    0x2c722: v2c722(0x40) = CONST 
    0x2c724: v2c724 = MLOAD v2c722(0x40)
    0x2c726: v2c726 = ISZERO v1042(0x1)
    0x2c727: v2c727 = ISZERO v2c726
    0x2c729: MSTORE v2c724, v2c727
    0x2c72a: v2c72a(0x20) = CONST 
    0x2c72c: v2c72c = ADD v2c72a(0x20), v2c724
    0x2c72d: v2c72d(0x40) = CONST 
    0x2c72f: v2c72f = MLOAD v2c72d(0x40)
    0x2c732: v2c732 = SUB v2c72c, v2c72f
    0x2c734: RETURN v2c72f, v2c732

}

function TOKENS_EARLY_BACKERS()() public {
    Begin block 0x547
    prev=[], succ=[0x54e, 0x552]
    =================================
    0x548: v548 = CALLVALUE 
    0x549: v549 = ISZERO v548
    0x54a: v54a(0x552) = CONST 
    0x54d: JUMPI v54a(0x552), v549

    Begin block 0x54e
    prev=[0x547], succ=[]
    =================================
    0x54e: v54e(0x0) = CONST 
    0x551: REVERT v54e(0x0), v54e(0x0)

    Begin block 0x552
    prev=[0x547], succ=[0x1048]
    =================================
    0x553: v553(0x2c754) = CONST 
    0x556: v556(0x1048) = CONST 
    0x559: JUMP v556(0x1048)

    Begin block 0x1048
    prev=[0x552], succ=[0x2c754]
    =================================
    0x1049: v1049(0x2520bb90685948ca1c0000) = CONST 
    0x1056: JUMP v553(0x2c754)

    Begin block 0x2c754
    prev=[0x1048], succ=[]
    =================================
    0x2c755: v2c755(0x40) = CONST 
    0x2c757: v2c757 = MLOAD v2c755(0x40)
    0x2c75a: MSTORE v2c757, v1049(0x2520bb90685948ca1c0000)
    0x2c75b: v2c75b(0x20) = CONST 
    0x2c75d: v2c75d = ADD v2c75b(0x20), v2c757
    0x2c75e: v2c75e(0x40) = CONST 
    0x2c760: v2c760 = MLOAD v2c75e(0x40)
    0x2c763: v2c763 = SUB v2c75d, v2c760
    0x2c765: RETURN v2c760, v2c763

}

function addPresale(address,uint256,uint256)() public {
    Begin block 0x55a
    prev=[], succ=[0x561, 0x565]
    =================================
    0x55b: v55b = CALLVALUE 
    0x55c: v55c = ISZERO v55b
    0x55d: v55d(0x565) = CONST 
    0x560: JUMPI v55d(0x565), v55c

    Begin block 0x561
    prev=[0x55a], succ=[]
    =================================
    0x561: v561(0x0) = CONST 
    0x564: REVERT v561(0x0), v561(0x0)

    Begin block 0x565
    prev=[0x55a], succ=[0x1057]
    =================================
    0x566: v566(0x2c785) = CONST 
    0x569: v569(0x1) = CONST 
    0x56b: v56b(0xa0) = CONST 
    0x56d: v56d(0x2) = CONST 
    0x56f: v56f(0x10000000000000000000000000000000000000000) = EXP v56d(0x2), v56b(0xa0)
    0x570: v570(0xffffffffffffffffffffffffffffffffffffffff) = SUB v56f(0x10000000000000000000000000000000000000000), v569(0x1)
    0x571: v571(0x4) = CONST 
    0x573: v573 = CALLDATALOAD v571(0x4)
    0x574: v574 = AND v573, v570(0xffffffffffffffffffffffffffffffffffffffff)
    0x575: v575(0x24) = CONST 
    0x577: v577 = CALLDATALOAD v575(0x24)
    0x578: v578(0x44) = CONST 
    0x57a: v57a = CALLDATALOAD v578(0x44)
    0x57b: v57b(0x1057) = CONST 
    0x57e: JUMP v57b(0x1057)

    Begin block 0x1057
    prev=[0x565], succ=[0x1065]
    =================================
    0x1058: v1058(0x0) = CONST 
    0x105b: v105b(0x0) = CONST 
    0x105d: v105d(0x1065) = CONST 
    0x1060: v1060 = CALLER 
    0x1061: v1061(0x1cd2) = CONST 
    0x1064: v1064_0 = CALLPRIVATE v1061(0x1cd2), v1060, v105d(0x1065)

    Begin block 0x1065
    prev=[0x1057], succ=[0x106c, 0x1070]
    =================================
    0x1066: v1066 = ISZERO v1064_0
    0x1067: v1067 = ISZERO v1066
    0x1068: v1068(0x1070) = CONST 
    0x106b: JUMPI v1068(0x1070), v1067

    Begin block 0x106c
    prev=[0x1065], succ=[]
    =================================
    0x106c: v106c(0x0) = CONST 
    0x106f: REVERT v106c(0x0), v106c(0x0)

    Begin block 0x1070
    prev=[0x1065], succ=[0x1078]
    =================================
    0x1071: v1071(0x1078) = CONST 
    0x1074: v1074(0x7bb) = CONST 
    0x1077: v1077_0 = CALLPRIVATE v1074(0x7bb), v1071(0x1078)

    Begin block 0x1078
    prev=[0x1070], succ=[0x107e, 0x1082]
    =================================
    0x1079: v1079 = ISZERO v1077_0
    0x107a: v107a(0x1082) = CONST 
    0x107d: JUMPI v107a(0x1082), v1079

    Begin block 0x107e
    prev=[0x1078], succ=[]
    =================================
    0x107e: v107e(0x0) = CONST 
    0x1081: REVERT v107e(0x0), v107e(0x0)

    Begin block 0x1082
    prev=[0x1078], succ=[0x108f]
    =================================
    0x1083: v1083(0x5a0ae8d0) = CONST 
    0x1088: v1088(0x108f) = CONST 
    0x108b: v108b(0x81e) = CONST 
    0x108e: v108e_0 = CALLPRIVATE v108b(0x81e), v1088(0x108f)

    Begin block 0x108f
    prev=[0x1082], succ=[0x1095, 0x1099]
    =================================
    0x1090: v1090 = LT v108e_0, v1083(0x5a0ae8d0)
    0x1091: v1091(0x1099) = CONST 
    0x1094: JUMPI v1091(0x1099), v1090

    Begin block 0x1095
    prev=[0x108f], succ=[]
    =================================
    0x1095: v1095(0x0) = CONST 
    0x1098: REVERT v1095(0x0), v1095(0x0)

    Begin block 0x1099
    prev=[0x108f], succ=[0x10aa, 0x10ae]
    =================================
    0x109a: v109a(0x1) = CONST 
    0x109c: v109c(0xa0) = CONST 
    0x109e: v109e(0x2) = CONST 
    0x10a0: v10a0(0x10000000000000000000000000000000000000000) = EXP v109e(0x2), v109c(0xa0)
    0x10a1: v10a1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10a0(0x10000000000000000000000000000000000000000), v109a(0x1)
    0x10a3: v10a3 = AND v574, v10a1(0xffffffffffffffffffffffffffffffffffffffff)
    0x10a4: v10a4 = ISZERO v10a3
    0x10a5: v10a5 = ISZERO v10a4
    0x10a6: v10a6(0x10ae) = CONST 
    0x10a9: JUMPI v10a6(0x10ae), v10a5

    Begin block 0x10aa
    prev=[0x1099], succ=[]
    =================================
    0x10aa: v10aa(0x0) = CONST 
    0x10ad: REVERT v10aa(0x0), v10aa(0x0)

    Begin block 0x10ae
    prev=[0x1099], succ=[0x10b7, 0x10bb]
    =================================
    0x10af: v10af(0x0) = CONST 
    0x10b2: v10b2 = GT v577, v10af(0x0)
    0x10b3: v10b3(0x10bb) = CONST 
    0x10b6: JUMPI v10b3(0x10bb), v10b2

    Begin block 0x10b7
    prev=[0x10ae], succ=[]
    =================================
    0x10b7: v10b7(0x0) = CONST 
    0x10ba: REVERT v10b7(0x0), v10b7(0x0)

    Begin block 0x10bb
    prev=[0x10ae], succ=[0x10c3, 0x10c7]
    =================================
    0x10be: v10be = LT v57a, v577
    0x10bf: v10bf(0x10c7) = CONST 
    0x10c2: JUMPI v10bf(0x10c7), v10be

    Begin block 0x10c3
    prev=[0x10bb], succ=[]
    =================================
    0x10c3: v10c3(0x0) = CONST 
    0x10c6: REVERT v10c3(0x0), v10c3(0x0)

    Begin block 0x10c7
    prev=[0x10bb], succ=[0x10da]
    =================================
    0x10c8: v10c8(0xb) = CONST 
    0x10ca: v10ca = SLOAD v10c8(0xb)
    0x10cb: v10cb(0x10da) = CONST 
    0x10d0: v10d0(0xffffffff) = CONST 
    0x10d5: v10d5(0x1c52) = CONST 
    0x10d8: v10d8(0x1c52) = AND v10d5(0x1c52), v10d0(0xffffffff)
    0x10d9: v10d9_0 = CALLPRIVATE v10d8(0x1c52), v577, v10ca, v10cb(0x10da)

    Begin block 0x10da
    prev=[0x10c7], succ=[0x10f3, 0x10f7]
    =================================
    0x10db: v10db(0xb) = CONST 
    0x10df: SSTORE v10db(0xb), v10d9_0
    0x10e0: v10e0(0xc685fa11e01ec6f0000000) = CONST 
    0x10ed: v10ed = GT v10d9_0, v10e0(0xc685fa11e01ec6f0000000)
    0x10ee: v10ee = ISZERO v10ed
    0x10ef: v10ef(0x10f7) = CONST 
    0x10f2: JUMPI v10ef(0x10f7), v10ee

    Begin block 0x10f3
    prev=[0x10da], succ=[]
    =================================
    0x10f3: v10f3(0x0) = CONST 
    0x10f6: REVERT v10f3(0x0), v10f3(0x0)

    Begin block 0x10f7
    prev=[0x10da], succ=[0x114c, 0x1150]
    =================================
    0x10f8: v10f8(0x9) = CONST 
    0x10fa: v10fa = SLOAD v10f8(0x9)
    0x10fb: v10fb(0x1) = CONST 
    0x10fd: v10fd(0xa0) = CONST 
    0x10ff: v10ff(0x2) = CONST 
    0x1101: v1101(0x10000000000000000000000000000000000000000) = EXP v10ff(0x2), v10fd(0xa0)
    0x1102: v1102(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1101(0x10000000000000000000000000000000000000000), v10fb(0x1)
    0x1103: v1103 = AND v1102(0xffffffffffffffffffffffffffffffffffffffff), v10fa
    0x1104: v1104(0x70a08231) = CONST 
    0x1109: v1109 = ADDRESS 
    0x110a: v110a(0x0) = CONST 
    0x110c: v110c(0x40) = CONST 
    0x110e: v110e = MLOAD v110c(0x40)
    0x110f: v110f(0x20) = CONST 
    0x1111: v1111 = ADD v110f(0x20), v110e
    0x1112: MSTORE v1111, v110a(0x0)
    0x1113: v1113(0x40) = CONST 
    0x1115: v1115 = MLOAD v1113(0x40)
    0x1116: v1116(0xe0) = CONST 
    0x1118: v1118(0x2) = CONST 
    0x111a: v111a(0x100000000000000000000000000000000000000000000000000000000) = EXP v1118(0x2), v1116(0xe0)
    0x111b: v111b(0xffffffff) = CONST 
    0x1121: v1121(0x70a08231) = AND v1104(0x70a08231), v111b(0xffffffff)
    0x1122: v1122(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1121(0x70a08231), v111a(0x100000000000000000000000000000000000000000000000000000000)
    0x1124: MSTORE v1115, v1122(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1125: v1125(0x1) = CONST 
    0x1127: v1127(0xa0) = CONST 
    0x1129: v1129(0x2) = CONST 
    0x112b: v112b(0x10000000000000000000000000000000000000000) = EXP v1129(0x2), v1127(0xa0)
    0x112c: v112c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v112b(0x10000000000000000000000000000000000000000), v1125(0x1)
    0x112f: v112f = AND v1109, v112c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1130: v1130(0x4) = CONST 
    0x1133: v1133 = ADD v1115, v1130(0x4)
    0x1134: MSTORE v1133, v112f
    0x1135: v1135(0x24) = CONST 
    0x1137: v1137 = ADD v1135(0x24), v1115
    0x1138: v1138(0x20) = CONST 
    0x113a: v113a(0x40) = CONST 
    0x113c: v113c = MLOAD v113a(0x40)
    0x113f: v113f = SUB v1137, v113c
    0x1141: v1141(0x0) = CONST 
    0x1145: v1145 = EXTCODESIZE v1103
    0x1146: v1146 = ISZERO v1145
    0x1147: v1147 = ISZERO v1146
    0x1148: v1148(0x1150) = CONST 
    0x114b: JUMPI v1148(0x1150), v1147

    Begin block 0x114c
    prev=[0x10f7], succ=[]
    =================================
    0x114c: v114c(0x0) = CONST 
    0x114f: REVERT v114c(0x0), v114c(0x0)

    Begin block 0x1150
    prev=[0x10f7], succ=[0x115d, 0x1161]
    =================================
    0x1151: v1151(0x2c6) = CONST 
    0x1154: v1154 = GAS 
    0x1155: v1155 = SUB v1154, v1151(0x2c6)
    0x1156: v1156 = CALL v1155, v1103, v1141(0x0), v113c, v113f, v113c, v1138(0x20)
    0x1157: v1157 = ISZERO v1156
    0x1158: v1158 = ISZERO v1157
    0x1159: v1159(0x1161) = CONST 
    0x115c: JUMPI v1159(0x1161), v1158

    Begin block 0x115d
    prev=[0x1150], succ=[]
    =================================
    0x115d: v115d(0x0) = CONST 
    0x1160: REVERT v115d(0x0), v115d(0x0)

    Begin block 0x1161
    prev=[0x1150], succ=[0x1175, 0x1179]
    =================================
    0x1165: v1165(0x40) = CONST 
    0x1167: v1167 = MLOAD v1165(0x40)
    0x1169: v1169 = MLOAD v1167
    0x116f: v116f = GT v577, v1169
    0x1170: v1170 = ISZERO v116f
    0x1171: v1171(0x1179) = CONST 
    0x1174: JUMPI v1171(0x1179), v1170

    Begin block 0x1175
    prev=[0x1161], succ=[]
    =================================
    0x1175: v1175(0x0) = CONST 
    0x1178: REVERT v1175(0x0), v1175(0x0)

    Begin block 0x1179
    prev=[0x1161], succ=[0x118c]
    =================================
    0x117a: v117a(0xc) = CONST 
    0x117c: v117c = SLOAD v117a(0xc)
    0x117d: v117d(0x118c) = CONST 
    0x1182: v1182(0xffffffff) = CONST 
    0x1187: v1187(0x1c52) = CONST 
    0x118a: v118a(0x1c52) = AND v1187(0x1c52), v1182(0xffffffff)
    0x118b: v118b_0 = CALLPRIVATE v118a(0x1c52), v577, v117c, v117d(0x118c)

    Begin block 0x118c
    prev=[0x1179], succ=[0x11a2]
    =================================
    0x118d: v118d(0xc) = CONST 
    0x118f: SSTORE v118d(0xc), v118b_0
    0x1190: v1190(0xd) = CONST 
    0x1192: v1192 = SLOAD v1190(0xd)
    0x1193: v1193(0x11a2) = CONST 
    0x1198: v1198(0xffffffff) = CONST 
    0x119d: v119d(0x1c52) = CONST 
    0x11a0: v11a0(0x1c52) = AND v119d(0x1c52), v1198(0xffffffff)
    0x11a1: v11a1_0 = CALLPRIVATE v11a0(0x1c52), v57a, v1192, v1193(0x11a2)

    Begin block 0x11a2
    prev=[0x118c], succ=[0x1207, 0x120b]
    =================================
    0x11a3: v11a3(0xd) = CONST 
    0x11a5: SSTORE v11a3(0xd), v11a1_0
    0x11a6: v11a6(0x9) = CONST 
    0x11a8: v11a8 = SLOAD v11a6(0x9)
    0x11a9: v11a9(0xa) = CONST 
    0x11ab: v11ab = SLOAD v11a9(0xa)
    0x11ac: v11ac(0x1) = CONST 
    0x11ae: v11ae(0xa0) = CONST 
    0x11b0: v11b0(0x2) = CONST 
    0x11b2: v11b2(0x10000000000000000000000000000000000000000) = EXP v11b0(0x2), v11ae(0xa0)
    0x11b3: v11b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11b2(0x10000000000000000000000000000000000000000), v11ac(0x1)
    0x11b6: v11b6 = AND v11b3(0xffffffffffffffffffffffffffffffffffffffff), v11a8
    0x11b8: v11b8(0xa9059cbb) = CONST 
    0x11be: v11be = AND v11ab, v11b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x11c0: v11c0(0x0) = CONST 
    0x11c2: v11c2(0x40) = CONST 
    0x11c4: v11c4 = MLOAD v11c2(0x40)
    0x11c5: v11c5(0x20) = CONST 
    0x11c7: v11c7 = ADD v11c5(0x20), v11c4
    0x11c8: MSTORE v11c7, v11c0(0x0)
    0x11c9: v11c9(0x40) = CONST 
    0x11cb: v11cb = MLOAD v11c9(0x40)
    0x11cc: v11cc(0xe0) = CONST 
    0x11ce: v11ce(0x2) = CONST 
    0x11d0: v11d0(0x100000000000000000000000000000000000000000000000000000000) = EXP v11ce(0x2), v11cc(0xe0)
    0x11d1: v11d1(0xffffffff) = CONST 
    0x11d7: v11d7(0xa9059cbb) = AND v11b8(0xa9059cbb), v11d1(0xffffffff)
    0x11d8: v11d8(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v11d7(0xa9059cbb), v11d0(0x100000000000000000000000000000000000000000000000000000000)
    0x11da: MSTORE v11cb, v11d8(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x11db: v11db(0x1) = CONST 
    0x11dd: v11dd(0xa0) = CONST 
    0x11df: v11df(0x2) = CONST 
    0x11e1: v11e1(0x10000000000000000000000000000000000000000) = EXP v11df(0x2), v11dd(0xa0)
    0x11e2: v11e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11e1(0x10000000000000000000000000000000000000000), v11db(0x1)
    0x11e5: v11e5 = AND v11be, v11e2(0xffffffffffffffffffffffffffffffffffffffff)
    0x11e6: v11e6(0x4) = CONST 
    0x11e9: v11e9 = ADD v11cb, v11e6(0x4)
    0x11ea: MSTORE v11e9, v11e5
    0x11eb: v11eb(0x24) = CONST 
    0x11ee: v11ee = ADD v11cb, v11eb(0x24)
    0x11ef: MSTORE v11ee, v577
    0x11f0: v11f0(0x44) = CONST 
    0x11f2: v11f2 = ADD v11f0(0x44), v11cb
    0x11f3: v11f3(0x20) = CONST 
    0x11f5: v11f5(0x40) = CONST 
    0x11f7: v11f7 = MLOAD v11f5(0x40)
    0x11fa: v11fa = SUB v11f2, v11f7
    0x11fc: v11fc(0x0) = CONST 
    0x1200: v1200 = EXTCODESIZE v11b6
    0x1201: v1201 = ISZERO v1200
    0x1202: v1202 = ISZERO v1201
    0x1203: v1203(0x120b) = CONST 
    0x1206: JUMPI v1203(0x120b), v1202

    Begin block 0x1207
    prev=[0x11a2], succ=[]
    =================================
    0x1207: v1207(0x0) = CONST 
    0x120a: REVERT v1207(0x0), v1207(0x0)

    Begin block 0x120b
    prev=[0x11a2], succ=[0x1218, 0x121c]
    =================================
    0x120c: v120c(0x2c6) = CONST 
    0x120f: v120f = GAS 
    0x1210: v1210 = SUB v120f, v120c(0x2c6)
    0x1211: v1211 = CALL v1210, v11b6, v11fc(0x0), v11f7, v11fa, v11f7, v11f3(0x20)
    0x1212: v1212 = ISZERO v1211
    0x1213: v1213 = ISZERO v1212
    0x1214: v1214(0x121c) = CONST 
    0x1217: JUMPI v1214(0x121c), v1213

    Begin block 0x1218
    prev=[0x120b], succ=[]
    =================================
    0x1218: v1218(0x0) = CONST 
    0x121b: REVERT v1218(0x0), v1218(0x0)

    Begin block 0x121c
    prev=[0x120b], succ=[0x122d, 0x1231]
    =================================
    0x1220: v1220(0x40) = CONST 
    0x1222: v1222 = MLOAD v1220(0x40)
    0x1224: v1224 = MLOAD v1222
    0x1227: v1227 = ISZERO v1224
    0x1228: v1228 = ISZERO v1227
    0x1229: v1229(0x1231) = CONST 
    0x122c: JUMPI v1229(0x1231), v1228

    Begin block 0x122d
    prev=[0x121c], succ=[]
    =================================
    0x122d: v122d(0x0) = CONST 
    0x1230: REVERT v122d(0x0), v122d(0x0)

    Begin block 0x1231
    prev=[0x121c], succ=[0x1241]
    =================================
    0x1232: v1232(0x1241) = CONST 
    0x1237: v1237(0xffffffff) = CONST 
    0x123c: v123c(0x1c52) = CONST 
    0x123f: v123f(0x1c52) = AND v123c(0x1c52), v1237(0xffffffff)
    0x1240: v1240_0 = CALLPRIVATE v123f(0x1c52), v57a, v577, v1232(0x1241)

    Begin block 0x1241
    prev=[0x1231], succ=[0x12aa, 0x12ae]
    =================================
    0x1242: v1242(0xa) = CONST 
    0x1244: v1244 = SLOAD v1242(0xa)
    0x1248: v1248(0x1) = CONST 
    0x124a: v124a(0xa0) = CONST 
    0x124c: v124c(0x2) = CONST 
    0x124e: v124e(0x10000000000000000000000000000000000000000) = EXP v124c(0x2), v124a(0xa0)
    0x124f: v124f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v124e(0x10000000000000000000000000000000000000000), v1248(0x1)
    0x1250: v1250 = AND v124f(0xffffffffffffffffffffffffffffffffffffffff), v1244
    0x1251: v1251(0x95c8d4ee) = CONST 
    0x1258: v1258(0x0) = CONST 
    0x125b: v125b(0x40) = CONST 
    0x125d: v125d = MLOAD v125b(0x40)
    0x125e: v125e(0x20) = CONST 
    0x1260: v1260 = ADD v125e(0x20), v125d
    0x1261: MSTORE v1260, v1258(0x0)
    0x1262: v1262(0x40) = CONST 
    0x1264: v1264 = MLOAD v1262(0x40)
    0x1265: v1265(0xe0) = CONST 
    0x1267: v1267(0x2) = CONST 
    0x1269: v1269(0x100000000000000000000000000000000000000000000000000000000) = EXP v1267(0x2), v1265(0xe0)
    0x126a: v126a(0xffffffff) = CONST 
    0x1270: v1270(0x95c8d4ee) = AND v1251(0x95c8d4ee), v126a(0xffffffff)
    0x1271: v1271(0x95c8d4ee00000000000000000000000000000000000000000000000000000000) = MUL v1270(0x95c8d4ee), v1269(0x100000000000000000000000000000000000000000000000000000000)
    0x1273: MSTORE v1264, v1271(0x95c8d4ee00000000000000000000000000000000000000000000000000000000)
    0x1274: v1274(0x1) = CONST 
    0x1276: v1276(0xa0) = CONST 
    0x1278: v1278(0x2) = CONST 
    0x127a: v127a(0x10000000000000000000000000000000000000000) = EXP v1278(0x2), v1276(0xa0)
    0x127b: v127b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v127a(0x10000000000000000000000000000000000000000), v1274(0x1)
    0x127e: v127e = AND v574, v127b(0xffffffffffffffffffffffffffffffffffffffff)
    0x127f: v127f(0x4) = CONST 
    0x1282: v1282 = ADD v1264, v127f(0x4)
    0x1283: MSTORE v1282, v127e
    0x1284: v1284(0x24) = CONST 
    0x1287: v1287 = ADD v1264, v1284(0x24)
    0x128b: MSTORE v1287, v1240_0
    0x128c: v128c(0x1) = ISZERO v1258(0x0)
    0x128d: v128d(0x0) = ISZERO v128c(0x1)
    0x128e: v128e(0x44) = CONST 
    0x1291: v1291 = ADD v1264, v128e(0x44)
    0x1292: MSTORE v1291, v128d(0x0)
    0x1293: v1293(0x64) = CONST 
    0x1295: v1295 = ADD v1293(0x64), v1264
    0x1296: v1296(0x20) = CONST 
    0x1298: v1298(0x40) = CONST 
    0x129a: v129a = MLOAD v1298(0x40)
    0x129d: v129d = SUB v1295, v129a
    0x129f: v129f(0x0) = CONST 
    0x12a3: v12a3 = EXTCODESIZE v1250
    0x12a4: v12a4 = ISZERO v12a3
    0x12a5: v12a5 = ISZERO v12a4
    0x12a6: v12a6(0x12ae) = CONST 
    0x12a9: JUMPI v12a6(0x12ae), v12a5

    Begin block 0x12aa
    prev=[0x1241], succ=[]
    =================================
    0x12aa: v12aa(0x0) = CONST 
    0x12ad: REVERT v12aa(0x0), v12aa(0x0)

    Begin block 0x12ae
    prev=[0x1241], succ=[0x12bb, 0x12bf]
    =================================
    0x12af: v12af(0x2c6) = CONST 
    0x12b2: v12b2 = GAS 
    0x12b3: v12b3 = SUB v12b2, v12af(0x2c6)
    0x12b4: v12b4 = CALL v12b3, v1250, v129f(0x0), v129a, v129d, v129a, v1296(0x20)
    0x12b5: v12b5 = ISZERO v12b4
    0x12b6: v12b6 = ISZERO v12b5
    0x12b7: v12b7(0x12bf) = CONST 
    0x12ba: JUMPI v12b7(0x12bf), v12b6

    Begin block 0x12bb
    prev=[0x12ae], succ=[]
    =================================
    0x12bb: v12bb(0x0) = CONST 
    0x12be: REVERT v12bb(0x0), v12bb(0x0)

    Begin block 0x12bf
    prev=[0x12ae], succ=[0x12d0, 0x12d4]
    =================================
    0x12c3: v12c3(0x40) = CONST 
    0x12c5: v12c5 = MLOAD v12c3(0x40)
    0x12c7: v12c7 = MLOAD v12c5
    0x12ca: v12ca = ISZERO v12c7
    0x12cb: v12cb = ISZERO v12ca
    0x12cc: v12cc(0x12d4) = CONST 
    0x12cf: JUMPI v12cc(0x12d4), v12cb

    Begin block 0x12d0
    prev=[0x12bf], succ=[]
    =================================
    0x12d0: v12d0(0x0) = CONST 
    0x12d3: REVERT v12d0(0x0), v12d0(0x0)

    Begin block 0x12d4
    prev=[0x12bf], succ=[0x2c785]
    =================================
    0x12d6: v12d6(0x1) = CONST 
    0x12d8: v12d8(0xa0) = CONST 
    0x12da: v12da(0x2) = CONST 
    0x12dc: v12dc(0x10000000000000000000000000000000000000000) = EXP v12da(0x2), v12d8(0xa0)
    0x12dd: v12dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12dc(0x10000000000000000000000000000000000000000), v12d6(0x1)
    0x12de: v12de = AND v12dd(0xffffffffffffffffffffffffffffffffffffffff), v574
    0x12df: v12df(0xfdd0298ea259dd9c953110328b22720e53774c2027c9667a5b275dc5e460cb12) = CONST 
    0x1302: v1302(0x40) = CONST 
    0x1304: v1304 = MLOAD v1302(0x40)
    0x1307: MSTORE v1304, v577
    0x1308: v1308(0x20) = CONST 
    0x130b: v130b = ADD v1304, v1308(0x20)
    0x130c: MSTORE v130b, v57a
    0x130d: v130d(0x40) = CONST 
    0x1311: v1311 = ADD v130d(0x40), v1304
    0x1313: v1313 = MLOAD v130d(0x40)
    0x1316: v1316 = SUB v1311, v1313
    0x1318: LOG2 v1313, v1316, v12df(0xfdd0298ea259dd9c953110328b22720e53774c2027c9667a5b275dc5e460cb12), v12de
    0x131a: v131a(0x1) = CONST 
    0x1323: JUMP v566(0x2c785)

    Begin block 0x2c785
    prev=[0x12d4], succ=[]
    =================================
    0x2c786: v2c786(0x40) = CONST 
    0x2c788: v2c788 = MLOAD v2c786(0x40)
    0x2c78a: v2c78a = ISZERO v131a(0x1)
    0x2c78b: v2c78b = ISZERO v2c78a
    0x2c78d: MSTORE v2c788, v2c78b
    0x2c78e: v2c78e(0x20) = CONST 
    0x2c790: v2c790 = ADD v2c78e(0x20), v2c788
    0x2c791: v2c791(0x40) = CONST 
    0x2c793: v2c793 = MLOAD v2c791(0x40)
    0x2c796: v2c796 = SUB v2c790, v2c793
    0x2c798: RETURN v2c793, v2c796

}

function setOpsAddress(address)() public {
    Begin block 0x57f
    prev=[], succ=[0x586, 0x58a]
    =================================
    0x580: v580 = CALLVALUE 
    0x581: v581 = ISZERO v580
    0x582: v582(0x58a) = CONST 
    0x585: JUMPI v582(0x58a), v581

    Begin block 0x586
    prev=[0x57f], succ=[]
    =================================
    0x586: v586(0x0) = CONST 
    0x589: REVERT v586(0x0), v586(0x0)

    Begin block 0x58a
    prev=[0x57f], succ=[0x1324]
    =================================
    0x58b: v58b(0x2c7b8) = CONST 
    0x58e: v58e(0x1) = CONST 
    0x590: v590(0xa0) = CONST 
    0x592: v592(0x2) = CONST 
    0x594: v594(0x10000000000000000000000000000000000000000) = EXP v592(0x2), v590(0xa0)
    0x595: v595(0xffffffffffffffffffffffffffffffffffffffff) = SUB v594(0x10000000000000000000000000000000000000000), v58e(0x1)
    0x596: v596(0x4) = CONST 
    0x598: v598 = CALLDATALOAD v596(0x4)
    0x599: v599 = AND v598, v595(0xffffffffffffffffffffffffffffffffffffffff)
    0x59a: v59a(0x1324) = CONST 
    0x59d: JUMP v59a(0x1324)

    Begin block 0x1324
    prev=[0x58a], succ=[0x132f]
    =================================
    0x1325: v1325(0x0) = CONST 
    0x1327: v1327(0x132f) = CONST 
    0x132a: v132a = CALLER 
    0x132b: v132b(0x1d02) = CONST 
    0x132e: v132e_0 = CALLPRIVATE v132b(0x1d02), v132a, v1327(0x132f)

    Begin block 0x132f
    prev=[0x1324], succ=[0x1335, 0x133e]
    =================================
    0x1331: v1331(0x133e) = CONST 
    0x1334: JUMPI v1331(0x133e), v132e_0

    Begin block 0x1335
    prev=[0x132f], succ=[0x133e]
    =================================
    0x1336: v1336(0x133e) = CONST 
    0x1339: v1339 = CALLER 
    0x133a: v133a(0x1cd2) = CONST 
    0x133d: v133d_0 = CALLPRIVATE v133a(0x1cd2), v1339, v1336(0x133e)

    Begin block 0x133e
    prev=[0x132f, 0x1335], succ=[0x1345, 0x1349]
    =================================
    0x133e_0x0: v133e_0 = PHI v133d_0, v132e_0
    0x133f: v133f = ISZERO v133e_0
    0x1340: v1340 = ISZERO v133f
    0x1341: v1341(0x1349) = CONST 
    0x1344: JUMPI v1341(0x1349), v1340

    Begin block 0x1345
    prev=[0x133e], succ=[]
    =================================
    0x1345: v1345(0x0) = CONST 
    0x1348: REVERT v1345(0x0), v1345(0x0)

    Begin block 0x1349
    prev=[0x133e], succ=[0x1360, 0x1364]
    =================================
    0x134a: v134a(0x0) = CONST 
    0x134c: v134c = SLOAD v134a(0x0)
    0x134d: v134d(0x1) = CONST 
    0x134f: v134f(0xa0) = CONST 
    0x1351: v1351(0x2) = CONST 
    0x1353: v1353(0x10000000000000000000000000000000000000000) = EXP v1351(0x2), v134f(0xa0)
    0x1354: v1354(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1353(0x10000000000000000000000000000000000000000), v134d(0x1)
    0x1357: v1357 = AND v1354(0xffffffffffffffffffffffffffffffffffffffff), v599
    0x1359: v1359 = AND v134c, v1354(0xffffffffffffffffffffffffffffffffffffffff)
    0x135a: v135a = EQ v1359, v1357
    0x135b: v135b = ISZERO v135a
    0x135c: v135c(0x1364) = CONST 
    0x135f: JUMPI v135c(0x1364), v135b

    Begin block 0x1360
    prev=[0x1349], succ=[]
    =================================
    0x1360: v1360(0x0) = CONST 
    0x1363: REVERT v1360(0x0), v1360(0x0)

    Begin block 0x1364
    prev=[0x1349], succ=[0x1381, 0x1385]
    =================================
    0x1365: v1365 = ADDRESS 
    0x1366: v1366(0x1) = CONST 
    0x1368: v1368(0xa0) = CONST 
    0x136a: v136a(0x2) = CONST 
    0x136c: v136c(0x10000000000000000000000000000000000000000) = EXP v136a(0x2), v1368(0xa0)
    0x136d: v136d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v136c(0x10000000000000000000000000000000000000000), v1366(0x1)
    0x136e: v136e = AND v136d(0xffffffffffffffffffffffffffffffffffffffff), v1365
    0x1370: v1370(0x1) = CONST 
    0x1372: v1372(0xa0) = CONST 
    0x1374: v1374(0x2) = CONST 
    0x1376: v1376(0x10000000000000000000000000000000000000000) = EXP v1374(0x2), v1372(0xa0)
    0x1377: v1377(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1376(0x10000000000000000000000000000000000000000), v1370(0x1)
    0x1378: v1378 = AND v1377(0xffffffffffffffffffffffffffffffffffffffff), v599
    0x1379: v1379 = EQ v1378, v136e
    0x137a: v137a = ISZERO v1379
    0x137b: v137b = ISZERO v137a
    0x137c: v137c = ISZERO v137b
    0x137d: v137d(0x1385) = CONST 
    0x1380: JUMPI v137d(0x1385), v137c

    Begin block 0x1381
    prev=[0x1364], succ=[]
    =================================
    0x1381: v1381(0x0) = CONST 
    0x1384: REVERT v1381(0x0), v1381(0x0)

    Begin block 0x1385
    prev=[0x1364], succ=[0x138e]
    =================================
    0x1386: v1386(0x138e) = CONST 
    0x138a: v138a(0x1cd2) = CONST 
    0x138d: v138d_0 = CALLPRIVATE v138a(0x1cd2), v599, v1386(0x138e)

    Begin block 0x138e
    prev=[0x1385], succ=[0x1394, 0x1398]
    =================================
    0x138f: v138f = ISZERO v138d_0
    0x1390: v1390(0x1398) = CONST 
    0x1393: JUMPI v1390(0x1398), v138f

    Begin block 0x1394
    prev=[0x138e], succ=[]
    =================================
    0x1394: v1394(0x0) = CONST 
    0x1397: REVERT v1394(0x0), v1394(0x0)

    Begin block 0x1398
    prev=[0x138e], succ=[0x2c7b8]
    =================================
    0x1399: v1399(0x2) = CONST 
    0x139c: v139c = SLOAD v1399(0x2)
    0x139d: v139d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b2: v13b2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v139d(0xffffffffffffffffffffffffffffffffffffffff)
    0x13b3: v13b3 = AND v13b2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v139c
    0x13b4: v13b4(0x1) = CONST 
    0x13b6: v13b6(0xa0) = CONST 
    0x13b8: v13b8(0x2) = CONST 
    0x13ba: v13ba(0x10000000000000000000000000000000000000000) = EXP v13b8(0x2), v13b6(0xa0)
    0x13bb: v13bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13ba(0x10000000000000000000000000000000000000000), v13b4(0x1)
    0x13bd: v13bd = AND v599, v13bb(0xffffffffffffffffffffffffffffffffffffffff)
    0x13c0: v13c0 = OR v13bd, v13b3
    0x13c3: SSTORE v1399(0x2), v13c0
    0x13c4: v13c4(0xac46a4511b8366ae3b7cf3cf342e31556274975598dcae03c866f8f0f55d51c4) = CONST 
    0x13e5: v13e5(0x40) = CONST 
    0x13e7: v13e7 = MLOAD v13e5(0x40)
    0x13e8: v13e8(0x40) = CONST 
    0x13ea: v13ea = MLOAD v13e8(0x40)
    0x13ed: v13ed = SUB v13e7, v13ea
    0x13ef: LOG2 v13ea, v13ed, v13c4(0xac46a4511b8366ae3b7cf3cf342e31556274975598dcae03c866f8f0f55d51c4), v13bd
    0x13f1: v13f1(0x1) = CONST 
    0x13f6: JUMP v58b(0x2c7b8)

    Begin block 0x2c7b8
    prev=[0x1398], succ=[]
    =================================
    0x2c7b9: v2c7b9(0x40) = CONST 
    0x2c7bb: v2c7bb = MLOAD v2c7b9(0x40)
    0x2c7bd: v2c7bd = ISZERO v13f1(0x1)
    0x2c7be: v2c7be = ISZERO v2c7bd
    0x2c7c0: MSTORE v2c7bb, v2c7be
    0x2c7c1: v2c7c1(0x20) = CONST 
    0x2c7c3: v2c7c3 = ADD v2c7c1(0x20), v2c7bb
    0x2c7c4: v2c7c4(0x40) = CONST 
    0x2c7c6: v2c7c6 = MLOAD v2c7c4(0x40)
    0x2c7c9: v2c7c9 = SUB v2c7c3, v2c7c6
    0x2c7cb: RETURN v2c7c6, v2c7c9

}

function reclaimTokens(uint256)() public {
    Begin block 0x59e
    prev=[], succ=[0x5a5, 0x5a9]
    =================================
    0x59f: v59f = CALLVALUE 
    0x5a0: v5a0 = ISZERO v59f
    0x5a1: v5a1(0x5a9) = CONST 
    0x5a4: JUMPI v5a1(0x5a9), v5a0

    Begin block 0x5a5
    prev=[0x59e], succ=[]
    =================================
    0x5a5: v5a5(0x0) = CONST 
    0x5a8: REVERT v5a5(0x0), v5a5(0x0)

    Begin block 0x5a9
    prev=[0x59e], succ=[0x13f7]
    =================================
    0x5aa: v5aa(0x2c7eb) = CONST 
    0x5ad: v5ad(0x4) = CONST 
    0x5af: v5af = CALLDATALOAD v5ad(0x4)
    0x5b0: v5b0(0x13f7) = CONST 
    0x5b3: JUMP v5b0(0x13f7)

    Begin block 0x13f7
    prev=[0x5a9], succ=[0x1413, 0x1417]
    =================================
    0x13f8: v13f8(0x0) = CONST 
    0x13fb: v13fb(0x0) = CONST 
    0x13fd: v13fd(0x3) = CONST 
    0x13ff: v13ff(0x15) = CONST 
    0x1402: v1402 = SLOAD v13fd(0x3)
    0x1404: v1404(0x100) = CONST 
    0x1407: v1407(0x1000000000000000000000000000000000000000000) = EXP v1404(0x100), v13ff(0x15)
    0x1409: v1409 = DIV v1402, v1407(0x1000000000000000000000000000000000000000000)
    0x140a: v140a(0xff) = CONST 
    0x140c: v140c = AND v140a(0xff), v1409
    0x140d: v140d = ISZERO v140c
    0x140e: v140e = ISZERO v140d
    0x140f: v140f(0x1417) = CONST 
    0x1412: JUMPI v140f(0x1417), v140e

    Begin block 0x1413
    prev=[0x13f7], succ=[]
    =================================
    0x1413: v1413(0x0) = CONST 
    0x1416: REVERT v1413(0x0), v1413(0x0)

    Begin block 0x1417
    prev=[0x13f7], succ=[0x1420]
    =================================
    0x1418: v1418(0x1420) = CONST 
    0x141b: v141b = CALLER 
    0x141c: v141c(0x1cd2) = CONST 
    0x141f: v141f_0 = CALLPRIVATE v141c(0x1cd2), v141b, v1418(0x1420)

    Begin block 0x1420
    prev=[0x1417], succ=[0x1427, 0x142b]
    =================================
    0x1421: v1421 = ISZERO v141f_0
    0x1422: v1422 = ISZERO v1421
    0x1423: v1423(0x142b) = CONST 
    0x1426: JUMPI v1423(0x142b), v1422

    Begin block 0x1427
    prev=[0x1420], succ=[]
    =================================
    0x1427: v1427(0x0) = CONST 
    0x142a: REVERT v1427(0x0), v1427(0x0)

    Begin block 0x142b
    prev=[0x1420], succ=[0x1480, 0x1484]
    =================================
    0x142c: v142c(0x9) = CONST 
    0x142e: v142e = SLOAD v142c(0x9)
    0x142f: v142f(0x1) = CONST 
    0x1431: v1431(0xa0) = CONST 
    0x1433: v1433(0x2) = CONST 
    0x1435: v1435(0x10000000000000000000000000000000000000000) = EXP v1433(0x2), v1431(0xa0)
    0x1436: v1436(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1435(0x10000000000000000000000000000000000000000), v142f(0x1)
    0x1437: v1437 = AND v1436(0xffffffffffffffffffffffffffffffffffffffff), v142e
    0x1438: v1438(0x70a08231) = CONST 
    0x143d: v143d = ADDRESS 
    0x143e: v143e(0x0) = CONST 
    0x1440: v1440(0x40) = CONST 
    0x1442: v1442 = MLOAD v1440(0x40)
    0x1443: v1443(0x20) = CONST 
    0x1445: v1445 = ADD v1443(0x20), v1442
    0x1446: MSTORE v1445, v143e(0x0)
    0x1447: v1447(0x40) = CONST 
    0x1449: v1449 = MLOAD v1447(0x40)
    0x144a: v144a(0xe0) = CONST 
    0x144c: v144c(0x2) = CONST 
    0x144e: v144e(0x100000000000000000000000000000000000000000000000000000000) = EXP v144c(0x2), v144a(0xe0)
    0x144f: v144f(0xffffffff) = CONST 
    0x1455: v1455(0x70a08231) = AND v1438(0x70a08231), v144f(0xffffffff)
    0x1456: v1456(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1455(0x70a08231), v144e(0x100000000000000000000000000000000000000000000000000000000)
    0x1458: MSTORE v1449, v1456(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1459: v1459(0x1) = CONST 
    0x145b: v145b(0xa0) = CONST 
    0x145d: v145d(0x2) = CONST 
    0x145f: v145f(0x10000000000000000000000000000000000000000) = EXP v145d(0x2), v145b(0xa0)
    0x1460: v1460(0xffffffffffffffffffffffffffffffffffffffff) = SUB v145f(0x10000000000000000000000000000000000000000), v1459(0x1)
    0x1463: v1463 = AND v143d, v1460(0xffffffffffffffffffffffffffffffffffffffff)
    0x1464: v1464(0x4) = CONST 
    0x1467: v1467 = ADD v1449, v1464(0x4)
    0x1468: MSTORE v1467, v1463
    0x1469: v1469(0x24) = CONST 
    0x146b: v146b = ADD v1469(0x24), v1449
    0x146c: v146c(0x20) = CONST 
    0x146e: v146e(0x40) = CONST 
    0x1470: v1470 = MLOAD v146e(0x40)
    0x1473: v1473 = SUB v146b, v1470
    0x1475: v1475(0x0) = CONST 
    0x1479: v1479 = EXTCODESIZE v1437
    0x147a: v147a = ISZERO v1479
    0x147b: v147b = ISZERO v147a
    0x147c: v147c(0x1484) = CONST 
    0x147f: JUMPI v147c(0x1484), v147b

    Begin block 0x1480
    prev=[0x142b], succ=[]
    =================================
    0x1480: v1480(0x0) = CONST 
    0x1483: REVERT v1480(0x0), v1480(0x0)

    Begin block 0x1484
    prev=[0x142b], succ=[0x1491, 0x1495]
    =================================
    0x1485: v1485(0x2c6) = CONST 
    0x1488: v1488 = GAS 
    0x1489: v1489 = SUB v1488, v1485(0x2c6)
    0x148a: v148a = CALL v1489, v1437, v1475(0x0), v1470, v1473, v1470, v146c(0x20)
    0x148b: v148b = ISZERO v148a
    0x148c: v148c = ISZERO v148b
    0x148d: v148d(0x1495) = CONST 
    0x1490: JUMPI v148d(0x1495), v148c

    Begin block 0x1491
    prev=[0x1484], succ=[]
    =================================
    0x1491: v1491(0x0) = CONST 
    0x1494: REVERT v1491(0x0), v1491(0x0)

    Begin block 0x1495
    prev=[0x1484], succ=[0x14a9, 0x14ad]
    =================================
    0x1499: v1499(0x40) = CONST 
    0x149b: v149b = MLOAD v1499(0x40)
    0x149d: v149d = MLOAD v149b
    0x14a3: v14a3 = GT v5af, v149d
    0x14a4: v14a4 = ISZERO v14a3
    0x14a5: v14a5(0x14ad) = CONST 
    0x14a8: JUMPI v14a5(0x14ad), v14a4

    Begin block 0x14a9
    prev=[0x1495], succ=[]
    =================================
    0x14a9: v14a9(0x0) = CONST 
    0x14ac: REVERT v14a9(0x0), v14a9(0x0)

    Begin block 0x14ad
    prev=[0x1495], succ=[0x14f1, 0x14f5]
    =================================
    0x14ae: v14ae(0x9) = CONST 
    0x14b0: v14b0 = SLOAD v14ae(0x9)
    0x14b1: v14b1(0x1) = CONST 
    0x14b3: v14b3(0xa0) = CONST 
    0x14b5: v14b5(0x2) = CONST 
    0x14b7: v14b7(0x10000000000000000000000000000000000000000) = EXP v14b5(0x2), v14b3(0xa0)
    0x14b8: v14b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14b7(0x10000000000000000000000000000000000000000), v14b1(0x1)
    0x14b9: v14b9 = AND v14b8(0xffffffffffffffffffffffffffffffffffffffff), v14b0
    0x14ba: v14ba(0x8da5cb5b) = CONST 
    0x14bf: v14bf(0x0) = CONST 
    0x14c1: v14c1(0x40) = CONST 
    0x14c3: v14c3 = MLOAD v14c1(0x40)
    0x14c4: v14c4(0x20) = CONST 
    0x14c6: v14c6 = ADD v14c4(0x20), v14c3
    0x14c7: MSTORE v14c6, v14bf(0x0)
    0x14c8: v14c8(0x40) = CONST 
    0x14ca: v14ca = MLOAD v14c8(0x40)
    0x14cc: v14cc(0xffffffff) = CONST 
    0x14d1: v14d1(0x8da5cb5b) = AND v14cc(0xffffffff), v14ba(0x8da5cb5b)
    0x14d2: v14d2(0xe0) = CONST 
    0x14d4: v14d4(0x2) = CONST 
    0x14d6: v14d6(0x100000000000000000000000000000000000000000000000000000000) = EXP v14d4(0x2), v14d2(0xe0)
    0x14d7: v14d7(0x8da5cb5b00000000000000000000000000000000000000000000000000000000) = MUL v14d6(0x100000000000000000000000000000000000000000000000000000000), v14d1(0x8da5cb5b)
    0x14d9: MSTORE v14ca, v14d7(0x8da5cb5b00000000000000000000000000000000000000000000000000000000)
    0x14da: v14da(0x4) = CONST 
    0x14dc: v14dc = ADD v14da(0x4), v14ca
    0x14dd: v14dd(0x20) = CONST 
    0x14df: v14df(0x40) = CONST 
    0x14e1: v14e1 = MLOAD v14df(0x40)
    0x14e4: v14e4 = SUB v14dc, v14e1
    0x14e6: v14e6(0x0) = CONST 
    0x14ea: v14ea = EXTCODESIZE v14b9
    0x14eb: v14eb = ISZERO v14ea
    0x14ec: v14ec = ISZERO v14eb
    0x14ed: v14ed(0x14f5) = CONST 
    0x14f0: JUMPI v14ed(0x14f5), v14ec

    Begin block 0x14f1
    prev=[0x14ad], succ=[]
    =================================
    0x14f1: v14f1(0x0) = CONST 
    0x14f4: REVERT v14f1(0x0), v14f1(0x0)

    Begin block 0x14f5
    prev=[0x14ad], succ=[0x1502, 0x1506]
    =================================
    0x14f6: v14f6(0x2c6) = CONST 
    0x14f9: v14f9 = GAS 
    0x14fa: v14fa = SUB v14f9, v14f6(0x2c6)
    0x14fb: v14fb = CALL v14fa, v14b9, v14e6(0x0), v14e1, v14e4, v14e1, v14dd(0x20)
    0x14fc: v14fc = ISZERO v14fb
    0x14fd: v14fd = ISZERO v14fc
    0x14fe: v14fe(0x1506) = CONST 
    0x1501: JUMPI v14fe(0x1506), v14fd

    Begin block 0x1502
    prev=[0x14f5], succ=[]
    =================================
    0x1502: v1502(0x0) = CONST 
    0x1505: REVERT v1502(0x0), v1502(0x0)

    Begin block 0x1506
    prev=[0x14f5], succ=[0x1522, 0x1526]
    =================================
    0x150a: v150a(0x40) = CONST 
    0x150c: v150c = MLOAD v150a(0x40)
    0x150e: v150e = MLOAD v150c
    0x1512: v1512(0x1) = CONST 
    0x1514: v1514(0xa0) = CONST 
    0x1516: v1516(0x2) = CONST 
    0x1518: v1518(0x10000000000000000000000000000000000000000) = EXP v1516(0x2), v1514(0xa0)
    0x1519: v1519(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1518(0x10000000000000000000000000000000000000000), v1512(0x1)
    0x151b: v151b = AND v150e, v1519(0xffffffffffffffffffffffffffffffffffffffff)
    0x151c: v151c = ISZERO v151b
    0x151d: v151d = ISZERO v151c
    0x151e: v151e(0x1526) = CONST 
    0x1521: JUMPI v151e(0x1526), v151d

    Begin block 0x1522
    prev=[0x1506], succ=[]
    =================================
    0x1522: v1522(0x0) = CONST 
    0x1525: REVERT v1522(0x0), v1522(0x0)

    Begin block 0x1526
    prev=[0x1506], succ=[0x1581, 0x1585]
    =================================
    0x1527: v1527(0x9) = CONST 
    0x1529: v1529 = SLOAD v1527(0x9)
    0x152a: v152a(0x1) = CONST 
    0x152c: v152c(0xa0) = CONST 
    0x152e: v152e(0x2) = CONST 
    0x1530: v1530(0x10000000000000000000000000000000000000000) = EXP v152e(0x2), v152c(0xa0)
    0x1531: v1531(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1530(0x10000000000000000000000000000000000000000), v152a(0x1)
    0x1532: v1532 = AND v1531(0xffffffffffffffffffffffffffffffffffffffff), v1529
    0x1533: v1533(0xa9059cbb) = CONST 
    0x153a: v153a(0x0) = CONST 
    0x153c: v153c(0x40) = CONST 
    0x153e: v153e = MLOAD v153c(0x40)
    0x153f: v153f(0x20) = CONST 
    0x1541: v1541 = ADD v153f(0x20), v153e
    0x1542: MSTORE v1541, v153a(0x0)
    0x1543: v1543(0x40) = CONST 
    0x1545: v1545 = MLOAD v1543(0x40)
    0x1546: v1546(0xe0) = CONST 
    0x1548: v1548(0x2) = CONST 
    0x154a: v154a(0x100000000000000000000000000000000000000000000000000000000) = EXP v1548(0x2), v1546(0xe0)
    0x154b: v154b(0xffffffff) = CONST 
    0x1551: v1551(0xa9059cbb) = AND v1533(0xa9059cbb), v154b(0xffffffff)
    0x1552: v1552(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v1551(0xa9059cbb), v154a(0x100000000000000000000000000000000000000000000000000000000)
    0x1554: MSTORE v1545, v1552(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1555: v1555(0x1) = CONST 
    0x1557: v1557(0xa0) = CONST 
    0x1559: v1559(0x2) = CONST 
    0x155b: v155b(0x10000000000000000000000000000000000000000) = EXP v1559(0x2), v1557(0xa0)
    0x155c: v155c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v155b(0x10000000000000000000000000000000000000000), v1555(0x1)
    0x155f: v155f = AND v150e, v155c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1560: v1560(0x4) = CONST 
    0x1563: v1563 = ADD v1545, v1560(0x4)
    0x1564: MSTORE v1563, v155f
    0x1565: v1565(0x24) = CONST 
    0x1568: v1568 = ADD v1545, v1565(0x24)
    0x1569: MSTORE v1568, v5af
    0x156a: v156a(0x44) = CONST 
    0x156c: v156c = ADD v156a(0x44), v1545
    0x156d: v156d(0x20) = CONST 
    0x156f: v156f(0x40) = CONST 
    0x1571: v1571 = MLOAD v156f(0x40)
    0x1574: v1574 = SUB v156c, v1571
    0x1576: v1576(0x0) = CONST 
    0x157a: v157a = EXTCODESIZE v1532
    0x157b: v157b = ISZERO v157a
    0x157c: v157c = ISZERO v157b
    0x157d: v157d(0x1585) = CONST 
    0x1580: JUMPI v157d(0x1585), v157c

    Begin block 0x1581
    prev=[0x1526], succ=[]
    =================================
    0x1581: v1581(0x0) = CONST 
    0x1584: REVERT v1581(0x0), v1581(0x0)

    Begin block 0x1585
    prev=[0x1526], succ=[0x1592, 0x1596]
    =================================
    0x1586: v1586(0x2c6) = CONST 
    0x1589: v1589 = GAS 
    0x158a: v158a = SUB v1589, v1586(0x2c6)
    0x158b: v158b = CALL v158a, v1532, v1576(0x0), v1571, v1574, v1571, v156d(0x20)
    0x158c: v158c = ISZERO v158b
    0x158d: v158d = ISZERO v158c
    0x158e: v158e(0x1596) = CONST 
    0x1591: JUMPI v158e(0x1596), v158d

    Begin block 0x1592
    prev=[0x1585], succ=[]
    =================================
    0x1592: v1592(0x0) = CONST 
    0x1595: REVERT v1592(0x0), v1592(0x0)

    Begin block 0x1596
    prev=[0x1585], succ=[0x15a7, 0x15ab]
    =================================
    0x159a: v159a(0x40) = CONST 
    0x159c: v159c = MLOAD v159a(0x40)
    0x159e: v159e = MLOAD v159c
    0x15a1: v15a1 = ISZERO v159e
    0x15a2: v15a2 = ISZERO v15a1
    0x15a3: v15a3(0x15ab) = CONST 
    0x15a6: JUMPI v15a3(0x15ab), v15a2

    Begin block 0x15a7
    prev=[0x1596], succ=[]
    =================================
    0x15a7: v15a7(0x0) = CONST 
    0x15aa: REVERT v15a7(0x0), v15a7(0x0)

    Begin block 0x15ab
    prev=[0x1596], succ=[0x2c7eb]
    =================================
    0x15ac: v15ac(0xbce3cc672456937708767d1642a17cacb1962753bd5cff46c8dbd377906a6b4b) = CONST 
    0x15ce: v15ce(0x40) = CONST 
    0x15d0: v15d0 = MLOAD v15ce(0x40)
    0x15d3: MSTORE v15d0, v5af
    0x15d4: v15d4(0x20) = CONST 
    0x15d6: v15d6 = ADD v15d4(0x20), v15d0
    0x15d7: v15d7(0x40) = CONST 
    0x15d9: v15d9 = MLOAD v15d7(0x40)
    0x15dc: v15dc = SUB v15d6, v15d9
    0x15de: LOG1 v15d9, v15dc, v15ac(0xbce3cc672456937708767d1642a17cacb1962753bd5cff46c8dbd377906a6b4b)
    0x15e0: v15e0(0x1) = CONST 
    0x15e7: JUMP v5aa(0x2c7eb)

    Begin block 0x2c7eb
    prev=[0x15ab], succ=[]
    =================================
    0x2c7ec: v2c7ec(0x40) = CONST 
    0x2c7ee: v2c7ee = MLOAD v2c7ec(0x40)
    0x2c7f0: v2c7f0 = ISZERO v15e0(0x1)
    0x2c7f1: v2c7f1 = ISZERO v2c7f0
    0x2c7f3: MSTORE v2c7ee, v2c7f1
    0x2c7f4: v2c7f4(0x20) = CONST 
    0x2c7f6: v2c7f6 = ADD v2c7f4(0x20), v2c7ee
    0x2c7f7: v2c7f7(0x40) = CONST 
    0x2c7f9: v2c7f9 = MLOAD v2c7f7(0x40)
    0x2c7fc: v2c7fc = SUB v2c7f6, v2c7f9
    0x2c7fe: RETURN v2c7f9, v2c7fc

}

function initialize()() public {
    Begin block 0x5b4
    prev=[], succ=[0x5bb, 0x5bf]
    =================================
    0x5b5: v5b5 = CALLVALUE 
    0x5b6: v5b6 = ISZERO v5b5
    0x5b7: v5b7(0x5bf) = CONST 
    0x5ba: JUMPI v5b7(0x5bf), v5b6

    Begin block 0x5bb
    prev=[0x5b4], succ=[]
    =================================
    0x5bb: v5bb(0x0) = CONST 
    0x5be: REVERT v5bb(0x0), v5bb(0x0)

    Begin block 0x5bf
    prev=[0x5b4], succ=[0x15e8]
    =================================
    0x5c0: v5c0(0x2c81e) = CONST 
    0x5c3: v5c3(0x15e8) = CONST 
    0x5c6: JUMP v5c3(0x15e8)

    Begin block 0x15e8
    prev=[0x5bf], succ=[0x15f6]
    =================================
    0x15e9: v15e9(0x0) = CONST 
    0x15ec: v15ec(0x0) = CONST 
    0x15ee: v15ee(0x15f6) = CONST 
    0x15f1: v15f1 = CALLER 
    0x15f2: v15f2(0x1d02) = CONST 
    0x15f5: v15f5_0 = CALLPRIVATE v15f2(0x1d02), v15f1, v15ee(0x15f6)

    Begin block 0x15f6
    prev=[0x15e8], succ=[0x15fd, 0x1601]
    =================================
    0x15f7: v15f7 = ISZERO v15f5_0
    0x15f8: v15f8 = ISZERO v15f7
    0x15f9: v15f9(0x1601) = CONST 
    0x15fc: JUMPI v15f9(0x1601), v15f8

    Begin block 0x15fd
    prev=[0x15f6], succ=[]
    =================================
    0x15fd: v15fd(0x0) = CONST 
    0x1600: REVERT v15fd(0x0), v15fd(0x0)

    Begin block 0x1601
    prev=[0x15f6], succ=[0x160a, 0x160e]
    =================================
    0x1602: v1602(0xb) = CONST 
    0x1604: v1604 = SLOAD v1602(0xb)
    0x1605: v1605 = ISZERO v1604
    0x1606: v1606(0x160e) = CONST 
    0x1609: JUMPI v1606(0x160e), v1605

    Begin block 0x160a
    prev=[0x1601], succ=[]
    =================================
    0x160a: v160a(0x0) = CONST 
    0x160d: REVERT v160a(0x0), v160a(0x0)

    Begin block 0x160e
    prev=[0x1601], succ=[0x1617, 0x161b]
    =================================
    0x160f: v160f(0xc) = CONST 
    0x1611: v1611 = SLOAD v160f(0xc)
    0x1612: v1612 = ISZERO v1611
    0x1613: v1613(0x161b) = CONST 
    0x1616: JUMPI v1613(0x161b), v1612

    Begin block 0x1617
    prev=[0x160e], succ=[]
    =================================
    0x1617: v1617(0x0) = CONST 
    0x161a: REVERT v1617(0x0), v1617(0x0)

    Begin block 0x161b
    prev=[0x160e], succ=[0x1624, 0x1628]
    =================================
    0x161c: v161c(0xd) = CONST 
    0x161e: v161e = SLOAD v161c(0xd)
    0x161f: v161f = ISZERO v161e
    0x1620: v1620(0x1628) = CONST 
    0x1623: JUMPI v1620(0x1628), v161f

    Begin block 0x1624
    prev=[0x161b], succ=[]
    =================================
    0x1624: v1624(0x0) = CONST 
    0x1627: REVERT v1624(0x0), v1624(0x0)

    Begin block 0x1628
    prev=[0x161b], succ=[0x167d, 0x1681]
    =================================
    0x1629: v1629(0x9) = CONST 
    0x162b: v162b = SLOAD v1629(0x9)
    0x162c: v162c(0x1) = CONST 
    0x162e: v162e(0xa0) = CONST 
    0x1630: v1630(0x2) = CONST 
    0x1632: v1632(0x10000000000000000000000000000000000000000) = EXP v1630(0x2), v162e(0xa0)
    0x1633: v1633(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1632(0x10000000000000000000000000000000000000000), v162c(0x1)
    0x1634: v1634 = AND v1633(0xffffffffffffffffffffffffffffffffffffffff), v162b
    0x1635: v1635(0x70a08231) = CONST 
    0x163a: v163a = ADDRESS 
    0x163b: v163b(0x0) = CONST 
    0x163d: v163d(0x40) = CONST 
    0x163f: v163f = MLOAD v163d(0x40)
    0x1640: v1640(0x20) = CONST 
    0x1642: v1642 = ADD v1640(0x20), v163f
    0x1643: MSTORE v1642, v163b(0x0)
    0x1644: v1644(0x40) = CONST 
    0x1646: v1646 = MLOAD v1644(0x40)
    0x1647: v1647(0xe0) = CONST 
    0x1649: v1649(0x2) = CONST 
    0x164b: v164b(0x100000000000000000000000000000000000000000000000000000000) = EXP v1649(0x2), v1647(0xe0)
    0x164c: v164c(0xffffffff) = CONST 
    0x1652: v1652(0x70a08231) = AND v1635(0x70a08231), v164c(0xffffffff)
    0x1653: v1653(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1652(0x70a08231), v164b(0x100000000000000000000000000000000000000000000000000000000)
    0x1655: MSTORE v1646, v1653(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1656: v1656(0x1) = CONST 
    0x1658: v1658(0xa0) = CONST 
    0x165a: v165a(0x2) = CONST 
    0x165c: v165c(0x10000000000000000000000000000000000000000) = EXP v165a(0x2), v1658(0xa0)
    0x165d: v165d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v165c(0x10000000000000000000000000000000000000000), v1656(0x1)
    0x1660: v1660 = AND v163a, v165d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1661: v1661(0x4) = CONST 
    0x1664: v1664 = ADD v1646, v1661(0x4)
    0x1665: MSTORE v1664, v1660
    0x1666: v1666(0x24) = CONST 
    0x1668: v1668 = ADD v1666(0x24), v1646
    0x1669: v1669(0x20) = CONST 
    0x166b: v166b(0x40) = CONST 
    0x166d: v166d = MLOAD v166b(0x40)
    0x1670: v1670 = SUB v1668, v166d
    0x1672: v1672(0x0) = CONST 
    0x1676: v1676 = EXTCODESIZE v1634
    0x1677: v1677 = ISZERO v1676
    0x1678: v1678 = ISZERO v1677
    0x1679: v1679(0x1681) = CONST 
    0x167c: JUMPI v1679(0x1681), v1678

    Begin block 0x167d
    prev=[0x1628], succ=[]
    =================================
    0x167d: v167d(0x0) = CONST 
    0x1680: REVERT v167d(0x0), v167d(0x0)

    Begin block 0x1681
    prev=[0x1628], succ=[0x168e, 0x1692]
    =================================
    0x1682: v1682(0x2c6) = CONST 
    0x1685: v1685 = GAS 
    0x1686: v1686 = SUB v1685, v1682(0x2c6)
    0x1687: v1687 = CALL v1686, v1634, v1672(0x0), v166d, v1670, v166d, v1669(0x20)
    0x1688: v1688 = ISZERO v1687
    0x1689: v1689 = ISZERO v1688
    0x168a: v168a(0x1692) = CONST 
    0x168d: JUMPI v168a(0x1692), v1689

    Begin block 0x168e
    prev=[0x1681], succ=[]
    =================================
    0x168e: v168e(0x0) = CONST 
    0x1691: REVERT v168e(0x0), v168e(0x0)

    Begin block 0x1692
    prev=[0x1681], succ=[0x16b0, 0x16b4]
    =================================
    0x1696: v1696(0x40) = CONST 
    0x1698: v1698 = MLOAD v1696(0x40)
    0x169a: v169a = MLOAD v1698
    0x169e: v169e(0xc685fa11e01ec6f0000000) = CONST 
    0x16ab: v16ab = EQ v169a, v169e(0xc685fa11e01ec6f0000000)
    0x16ac: v16ac(0x16b4) = CONST 
    0x16af: JUMPI v16ac(0x16b4), v16ab

    Begin block 0x16b0
    prev=[0x1692], succ=[]
    =================================
    0x16b0: v16b0(0x0) = CONST 
    0x16b3: REVERT v16b0(0x0), v16b0(0x0)

    Begin block 0x16b4
    prev=[0x1692], succ=[0x1710, 0x1714]
    =================================
    0x16b5: v16b5(0x9) = CONST 
    0x16b7: v16b7 = SLOAD v16b5(0x9)
    0x16b8: v16b8(0xa) = CONST 
    0x16ba: v16ba = SLOAD v16b8(0xa)
    0x16bb: v16bb(0x1) = CONST 
    0x16bd: v16bd(0xa0) = CONST 
    0x16bf: v16bf(0x2) = CONST 
    0x16c1: v16c1(0x10000000000000000000000000000000000000000) = EXP v16bf(0x2), v16bd(0xa0)
    0x16c2: v16c2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16c1(0x10000000000000000000000000000000000000000), v16bb(0x1)
    0x16c5: v16c5 = AND v16c2(0xffffffffffffffffffffffffffffffffffffffff), v16b7
    0x16c7: v16c7(0x70a08231) = CONST 
    0x16cd: v16cd = AND v16ba, v16c2(0xffffffffffffffffffffffffffffffffffffffff)
    0x16ce: v16ce(0x0) = CONST 
    0x16d0: v16d0(0x40) = CONST 
    0x16d2: v16d2 = MLOAD v16d0(0x40)
    0x16d3: v16d3(0x20) = CONST 
    0x16d5: v16d5 = ADD v16d3(0x20), v16d2
    0x16d6: MSTORE v16d5, v16ce(0x0)
    0x16d7: v16d7(0x40) = CONST 
    0x16d9: v16d9 = MLOAD v16d7(0x40)
    0x16da: v16da(0xe0) = CONST 
    0x16dc: v16dc(0x2) = CONST 
    0x16de: v16de(0x100000000000000000000000000000000000000000000000000000000) = EXP v16dc(0x2), v16da(0xe0)
    0x16df: v16df(0xffffffff) = CONST 
    0x16e5: v16e5(0x70a08231) = AND v16c7(0x70a08231), v16df(0xffffffff)
    0x16e6: v16e6(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v16e5(0x70a08231), v16de(0x100000000000000000000000000000000000000000000000000000000)
    0x16e8: MSTORE v16d9, v16e6(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x16e9: v16e9(0x1) = CONST 
    0x16eb: v16eb(0xa0) = CONST 
    0x16ed: v16ed(0x2) = CONST 
    0x16ef: v16ef(0x10000000000000000000000000000000000000000) = EXP v16ed(0x2), v16eb(0xa0)
    0x16f0: v16f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16ef(0x10000000000000000000000000000000000000000), v16e9(0x1)
    0x16f3: v16f3 = AND v16cd, v16f0(0xffffffffffffffffffffffffffffffffffffffff)
    0x16f4: v16f4(0x4) = CONST 
    0x16f7: v16f7 = ADD v16d9, v16f4(0x4)
    0x16f8: MSTORE v16f7, v16f3
    0x16f9: v16f9(0x24) = CONST 
    0x16fb: v16fb = ADD v16f9(0x24), v16d9
    0x16fc: v16fc(0x20) = CONST 
    0x16fe: v16fe(0x40) = CONST 
    0x1700: v1700 = MLOAD v16fe(0x40)
    0x1703: v1703 = SUB v16fb, v1700
    0x1705: v1705(0x0) = CONST 
    0x1709: v1709 = EXTCODESIZE v16c5
    0x170a: v170a = ISZERO v1709
    0x170b: v170b = ISZERO v170a
    0x170c: v170c(0x1714) = CONST 
    0x170f: JUMPI v170c(0x1714), v170b

    Begin block 0x1710
    prev=[0x16b4], succ=[]
    =================================
    0x1710: v1710(0x0) = CONST 
    0x1713: REVERT v1710(0x0), v1710(0x0)

    Begin block 0x1714
    prev=[0x16b4], succ=[0x1721, 0x1725]
    =================================
    0x1715: v1715(0x2c6) = CONST 
    0x1718: v1718 = GAS 
    0x1719: v1719 = SUB v1718, v1715(0x2c6)
    0x171a: v171a = CALL v1719, v16c5, v1705(0x0), v1700, v1703, v1700, v16fc(0x20)
    0x171b: v171b = ISZERO v171a
    0x171c: v171c = ISZERO v171b
    0x171d: v171d(0x1725) = CONST 
    0x1720: JUMPI v171d(0x1725), v171c

    Begin block 0x1721
    prev=[0x1714], succ=[]
    =================================
    0x1721: v1721(0x0) = CONST 
    0x1724: REVERT v1721(0x0), v1721(0x0)

    Begin block 0x1725
    prev=[0x1714], succ=[0x1744, 0x1748]
    =================================
    0x1729: v1729(0x40) = CONST 
    0x172b: v172b = MLOAD v1729(0x40)
    0x172d: v172d = MLOAD v172b
    0x1731: v1731(0x71bff83fbcdcd385e40000) = CONST 
    0x173e: v173e = LT v172d, v1731(0x71bff83fbcdcd385e40000)
    0x173f: v173f = ISZERO v173e
    0x1740: v1740(0x1748) = CONST 
    0x1743: JUMPI v1740(0x1748), v173f

    Begin block 0x1744
    prev=[0x1725], succ=[]
    =================================
    0x1744: v1744(0x0) = CONST 
    0x1747: REVERT v1744(0x0), v1744(0x0)

    Begin block 0x1748
    prev=[0x1725], succ=[0x2c81e]
    =================================
    0x1749: v1749(0x5daa87a0e9463431830481fd4b6e3403442dfb9a12b9c07597e9f61d50b633c8) = CONST 
    0x176a: v176a(0x40) = CONST 
    0x176c: v176c = MLOAD v176a(0x40)
    0x176d: v176d(0x40) = CONST 
    0x176f: v176f = MLOAD v176d(0x40)
    0x1772: v1772 = SUB v176c, v176f
    0x1774: LOG1 v176f, v1772, v1749(0x5daa87a0e9463431830481fd4b6e3403442dfb9a12b9c07597e9f61d50b633c8)
    0x1775: v1775(0x1) = CONST 
    0x177c: JUMP v5c0(0x2c81e)

    Begin block 0x2c81e
    prev=[0x1748], succ=[]
    =================================
    0x2c81f: v2c81f(0x40) = CONST 
    0x2c821: v2c821 = MLOAD v2c81f(0x40)
    0x2c823: v2c823 = ISZERO v1775(0x1)
    0x2c824: v2c824 = ISZERO v2c823
    0x2c826: MSTORE v2c821, v2c824
    0x2c827: v2c827(0x20) = CONST 
    0x2c829: v2c829 = ADD v2c827(0x20), v2c821
    0x2c82a: v2c82a(0x40) = CONST 
    0x2c82c: v2c82c = MLOAD v2c82a(0x40)
    0x2c82f: v2c82f = SUB v2c829, v2c82c
    0x2c831: RETURN v2c82c, v2c82f

}

function pause()() public {
    Begin block 0x5c7
    prev=[], succ=[0x5ce, 0x5d2]
    =================================
    0x5c8: v5c8 = CALLVALUE 
    0x5c9: v5c9 = ISZERO v5c8
    0x5ca: v5ca(0x5d2) = CONST 
    0x5cd: JUMPI v5ca(0x5d2), v5c9

    Begin block 0x5ce
    prev=[0x5c7], succ=[]
    =================================
    0x5ce: v5ce(0x0) = CONST 
    0x5d1: REVERT v5ce(0x0), v5ce(0x0)

    Begin block 0x5d2
    prev=[0x5c7], succ=[0x2c851]
    =================================
    0x5d3: v5d3(0x2c851) = CONST 
    0x5d6: v5d6(0x177d) = CONST 
    0x5d9: CALLPRIVATE v5d6(0x177d), v5d3(0x2c851)

    Begin block 0x2c851
    prev=[0x5d2], succ=[]
    =================================
    0x2c852: STOP 

}

function DECIMALSFACTOR()() public {
    Begin block 0x5da
    prev=[], succ=[0x5e1, 0x5e5]
    =================================
    0x5db: v5db = CALLVALUE 
    0x5dc: v5dc = ISZERO v5db
    0x5dd: v5dd(0x5e5) = CONST 
    0x5e0: JUMPI v5dd(0x5e5), v5dc

    Begin block 0x5e1
    prev=[0x5da], succ=[]
    =================================
    0x5e1: v5e1(0x0) = CONST 
    0x5e4: REVERT v5e1(0x0), v5e1(0x0)

    Begin block 0x5e5
    prev=[0x5da], succ=[0x17cf]
    =================================
    0x5e6: v5e6(0x2c872) = CONST 
    0x5e9: v5e9(0x17cf) = CONST 
    0x5ec: JUMP v5e9(0x17cf)

    Begin block 0x17cf
    prev=[0x5e5], succ=[0x2c872]
    =================================
    0x17d0: v17d0(0xde0b6b3a7640000) = CONST 
    0x17da: JUMP v5e6(0x2c872)

    Begin block 0x2c872
    prev=[0x17cf], succ=[]
    =================================
    0x2c873: v2c873(0x40) = CONST 
    0x2c875: v2c875 = MLOAD v2c873(0x40)
    0x2c878: MSTORE v2c875, v17d0(0xde0b6b3a7640000)
    0x2c879: v2c879(0x20) = CONST 
    0x2c87b: v2c87b = ADD v2c879(0x20), v2c875
    0x2c87c: v2c87c(0x40) = CONST 
    0x2c87e: v2c87e = MLOAD v2c87c(0x40)
    0x2c881: v2c881 = SUB v2c87b, v2c87e
    0x2c883: RETURN v2c87e, v2c881

}

function owner()() public {
    Begin block 0x5ed
    prev=[], succ=[0x5f4, 0x5f8]
    =================================
    0x5ee: v5ee = CALLVALUE 
    0x5ef: v5ef = ISZERO v5ee
    0x5f0: v5f0(0x5f8) = CONST 
    0x5f3: JUMPI v5f0(0x5f8), v5ef

    Begin block 0x5f4
    prev=[0x5ed], succ=[]
    =================================
    0x5f4: v5f4(0x0) = CONST 
    0x5f7: REVERT v5f4(0x0), v5f4(0x0)

    Begin block 0x5f8
    prev=[0x5ed], succ=[0x17db]
    =================================
    0x5f9: v5f9(0x2c8a3) = CONST 
    0x5fc: v5fc(0x17db) = CONST 
    0x5ff: JUMP v5fc(0x17db)

    Begin block 0x17db
    prev=[0x5f8], succ=[0x2c8a3]
    =================================
    0x17dc: v17dc(0x0) = CONST 
    0x17de: v17de = SLOAD v17dc(0x0)
    0x17df: v17df(0x1) = CONST 
    0x17e1: v17e1(0xa0) = CONST 
    0x17e3: v17e3(0x2) = CONST 
    0x17e5: v17e5(0x10000000000000000000000000000000000000000) = EXP v17e3(0x2), v17e1(0xa0)
    0x17e6: v17e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17e5(0x10000000000000000000000000000000000000000), v17df(0x1)
    0x17e7: v17e7 = AND v17e6(0xffffffffffffffffffffffffffffffffffffffff), v17de
    0x17e9: JUMP v5f9(0x2c8a3)

    Begin block 0x2c8a3
    prev=[0x17db], succ=[]
    =================================
    0x2c8a4: v2c8a4(0x40) = CONST 
    0x2c8a6: v2c8a6 = MLOAD v2c8a4(0x40)
    0x2c8a7: v2c8a7(0x1) = CONST 
    0x2c8a9: v2c8a9(0xa0) = CONST 
    0x2c8ab: v2c8ab(0x2) = CONST 
    0x2c8ad: v2c8ad(0x10000000000000000000000000000000000000000) = EXP v2c8ab(0x2), v2c8a9(0xa0)
    0x2c8ae: v2c8ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c8ad(0x10000000000000000000000000000000000000000), v2c8a7(0x1)
    0x2c8b1: v2c8b1 = AND v17e7, v2c8ae(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c8b3: MSTORE v2c8a6, v2c8b1
    0x2c8b4: v2c8b4(0x20) = CONST 
    0x2c8b6: v2c8b6 = ADD v2c8b4(0x20), v2c8a6
    0x2c8b7: v2c8b7(0x40) = CONST 
    0x2c8b9: v2c8b9 = MLOAD v2c8b7(0x40)
    0x2c8bc: v2c8bc = SUB v2c8b6, v2c8b9
    0x2c8be: RETURN v2c8b9, v2c8bc

}

function opsAddress()() public {
    Begin block 0x600
    prev=[], succ=[0x607, 0x60b]
    =================================
    0x601: v601 = CALLVALUE 
    0x602: v602 = ISZERO v601
    0x603: v603(0x60b) = CONST 
    0x606: JUMPI v603(0x60b), v602

    Begin block 0x607
    prev=[0x600], succ=[]
    =================================
    0x607: v607(0x0) = CONST 
    0x60a: REVERT v607(0x0), v607(0x0)

    Begin block 0x60b
    prev=[0x600], succ=[0x17ea]
    =================================
    0x60c: v60c(0x2c8de) = CONST 
    0x60f: v60f(0x17ea) = CONST 
    0x612: JUMP v60f(0x17ea)

    Begin block 0x17ea
    prev=[0x60b], succ=[0x2c8de]
    =================================
    0x17eb: v17eb(0x2) = CONST 
    0x17ed: v17ed = SLOAD v17eb(0x2)
    0x17ee: v17ee(0x1) = CONST 
    0x17f0: v17f0(0xa0) = CONST 
    0x17f2: v17f2(0x2) = CONST 
    0x17f4: v17f4(0x10000000000000000000000000000000000000000) = EXP v17f2(0x2), v17f0(0xa0)
    0x17f5: v17f5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17f4(0x10000000000000000000000000000000000000000), v17ee(0x1)
    0x17f6: v17f6 = AND v17f5(0xffffffffffffffffffffffffffffffffffffffff), v17ed
    0x17f8: JUMP v60c(0x2c8de)

    Begin block 0x2c8de
    prev=[0x17ea], succ=[]
    =================================
    0x2c8df: v2c8df(0x40) = CONST 
    0x2c8e1: v2c8e1 = MLOAD v2c8df(0x40)
    0x2c8e2: v2c8e2(0x1) = CONST 
    0x2c8e4: v2c8e4(0xa0) = CONST 
    0x2c8e6: v2c8e6(0x2) = CONST 
    0x2c8e8: v2c8e8(0x10000000000000000000000000000000000000000) = EXP v2c8e6(0x2), v2c8e4(0xa0)
    0x2c8e9: v2c8e9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2c8e8(0x10000000000000000000000000000000000000000), v2c8e2(0x1)
    0x2c8ec: v2c8ec = AND v17f6, v2c8e9(0xffffffffffffffffffffffffffffffffffffffff)
    0x2c8ee: MSTORE v2c8e1, v2c8ec
    0x2c8ef: v2c8ef(0x20) = CONST 
    0x2c8f1: v2c8f1 = ADD v2c8ef(0x20), v2c8e1
    0x2c8f2: v2c8f2(0x40) = CONST 
    0x2c8f4: v2c8f4 = MLOAD v2c8f2(0x40)
    0x2c8f7: v2c8f7 = SUB v2c8f1, v2c8f4
    0x2c8f9: RETURN v2c8f4, v2c8f7

}

function burnUnsoldTokens()() public {
    Begin block 0x613
    prev=[], succ=[0x61a, 0x61e]
    =================================
    0x614: v614 = CALLVALUE 
    0x615: v615 = ISZERO v614
    0x616: v616(0x61e) = CONST 
    0x619: JUMPI v616(0x61e), v615

    Begin block 0x61a
    prev=[0x613], succ=[]
    =================================
    0x61a: v61a(0x0) = CONST 
    0x61d: REVERT v61a(0x0), v61a(0x0)

    Begin block 0x61e
    prev=[0x613], succ=[0x17f9]
    =================================
    0x61f: v61f(0x2c919) = CONST 
    0x622: v622(0x17f9) = CONST 
    0x625: JUMP v622(0x17f9)

    Begin block 0x17f9
    prev=[0x61e], succ=[0x1812, 0x1816]
    =================================
    0x17fa: v17fa(0x3) = CONST 
    0x17fc: v17fc = SLOAD v17fa(0x3)
    0x17fd: v17fd(0x0) = CONST 
    0x1802: v1802(0xa8) = CONST 
    0x1804: v1804(0x2) = CONST 
    0x1806: v1806(0x1000000000000000000000000000000000000000000) = EXP v1804(0x2), v1802(0xa8)
    0x1808: v1808 = DIV v17fc, v1806(0x1000000000000000000000000000000000000000000)
    0x1809: v1809(0xff) = CONST 
    0x180b: v180b = AND v1809(0xff), v1808
    0x180c: v180c = ISZERO v180b
    0x180d: v180d = ISZERO v180c
    0x180e: v180e(0x1816) = CONST 
    0x1811: JUMPI v180e(0x1816), v180d

    Begin block 0x1812
    prev=[0x17f9], succ=[]
    =================================
    0x1812: v1812(0x0) = CONST 
    0x1815: REVERT v1812(0x0), v1812(0x0)

    Begin block 0x1816
    prev=[0x17f9], succ=[0x181f]
    =================================
    0x1817: v1817(0x181f) = CONST 
    0x181a: v181a = CALLER 
    0x181b: v181b(0x1cd2) = CONST 
    0x181e: v181e_0 = CALLPRIVATE v181b(0x1cd2), v181a, v1817(0x181f)

    Begin block 0x181f
    prev=[0x1816], succ=[0x1826, 0x182a]
    =================================
    0x1820: v1820 = ISZERO v181e_0
    0x1821: v1821 = ISZERO v1820
    0x1822: v1822(0x182a) = CONST 
    0x1825: JUMPI v1822(0x182a), v1821

    Begin block 0x1826
    prev=[0x181f], succ=[]
    =================================
    0x1826: v1826(0x0) = CONST 
    0x1829: REVERT v1826(0x0), v1826(0x0)

    Begin block 0x182a
    prev=[0x181f], succ=[0x187f, 0x1883]
    =================================
    0x182b: v182b(0x9) = CONST 
    0x182d: v182d = SLOAD v182b(0x9)
    0x182e: v182e(0x1) = CONST 
    0x1830: v1830(0xa0) = CONST 
    0x1832: v1832(0x2) = CONST 
    0x1834: v1834(0x10000000000000000000000000000000000000000) = EXP v1832(0x2), v1830(0xa0)
    0x1835: v1835(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1834(0x10000000000000000000000000000000000000000), v182e(0x1)
    0x1836: v1836 = AND v1835(0xffffffffffffffffffffffffffffffffffffffff), v182d
    0x1837: v1837(0x70a08231) = CONST 
    0x183c: v183c = ADDRESS 
    0x183d: v183d(0x0) = CONST 
    0x183f: v183f(0x40) = CONST 
    0x1841: v1841 = MLOAD v183f(0x40)
    0x1842: v1842(0x20) = CONST 
    0x1844: v1844 = ADD v1842(0x20), v1841
    0x1845: MSTORE v1844, v183d(0x0)
    0x1846: v1846(0x40) = CONST 
    0x1848: v1848 = MLOAD v1846(0x40)
    0x1849: v1849(0xe0) = CONST 
    0x184b: v184b(0x2) = CONST 
    0x184d: v184d(0x100000000000000000000000000000000000000000000000000000000) = EXP v184b(0x2), v1849(0xe0)
    0x184e: v184e(0xffffffff) = CONST 
    0x1854: v1854(0x70a08231) = AND v1837(0x70a08231), v184e(0xffffffff)
    0x1855: v1855(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1854(0x70a08231), v184d(0x100000000000000000000000000000000000000000000000000000000)
    0x1857: MSTORE v1848, v1855(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1858: v1858(0x1) = CONST 
    0x185a: v185a(0xa0) = CONST 
    0x185c: v185c(0x2) = CONST 
    0x185e: v185e(0x10000000000000000000000000000000000000000) = EXP v185c(0x2), v185a(0xa0)
    0x185f: v185f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v185e(0x10000000000000000000000000000000000000000), v1858(0x1)
    0x1862: v1862 = AND v183c, v185f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1863: v1863(0x4) = CONST 
    0x1866: v1866 = ADD v1848, v1863(0x4)
    0x1867: MSTORE v1866, v1862
    0x1868: v1868(0x24) = CONST 
    0x186a: v186a = ADD v1868(0x24), v1848
    0x186b: v186b(0x20) = CONST 
    0x186d: v186d(0x40) = CONST 
    0x186f: v186f = MLOAD v186d(0x40)
    0x1872: v1872 = SUB v186a, v186f
    0x1874: v1874(0x0) = CONST 
    0x1878: v1878 = EXTCODESIZE v1836
    0x1879: v1879 = ISZERO v1878
    0x187a: v187a = ISZERO v1879
    0x187b: v187b(0x1883) = CONST 
    0x187e: JUMPI v187b(0x1883), v187a

    Begin block 0x187f
    prev=[0x182a], succ=[]
    =================================
    0x187f: v187f(0x0) = CONST 
    0x1882: REVERT v187f(0x0), v187f(0x0)

    Begin block 0x1883
    prev=[0x182a], succ=[0x1890, 0x1894]
    =================================
    0x1884: v1884(0x2c6) = CONST 
    0x1887: v1887 = GAS 
    0x1888: v1888 = SUB v1887, v1884(0x2c6)
    0x1889: v1889 = CALL v1888, v1836, v1874(0x0), v186f, v1872, v186f, v186b(0x20)
    0x188a: v188a = ISZERO v1889
    0x188b: v188b = ISZERO v188a
    0x188c: v188c(0x1894) = CONST 
    0x188f: JUMPI v188c(0x1894), v188b

    Begin block 0x1890
    prev=[0x1883], succ=[]
    =================================
    0x1890: v1890(0x0) = CONST 
    0x1893: REVERT v1890(0x0), v1890(0x0)

    Begin block 0x1894
    prev=[0x1883], succ=[0x18ee, 0x18f2]
    =================================
    0x1898: v1898(0x40) = CONST 
    0x189a: v189a = MLOAD v1898(0x40)
    0x189c: v189c = MLOAD v189a
    0x189d: v189d(0x9) = CONST 
    0x189f: v189f = SLOAD v189d(0x9)
    0x18a3: v18a3(0x1) = CONST 
    0x18a5: v18a5(0xa0) = CONST 
    0x18a7: v18a7(0x2) = CONST 
    0x18a9: v18a9(0x10000000000000000000000000000000000000000) = EXP v18a7(0x2), v18a5(0xa0)
    0x18aa: v18aa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18a9(0x10000000000000000000000000000000000000000), v18a3(0x1)
    0x18ab: v18ab = AND v18aa(0xffffffffffffffffffffffffffffffffffffffff), v189f
    0x18ae: v18ae(0x42966c68) = CONST 
    0x18b4: v18b4(0x0) = CONST 
    0x18b6: v18b6(0x40) = CONST 
    0x18b8: v18b8 = MLOAD v18b6(0x40)
    0x18b9: v18b9(0x20) = CONST 
    0x18bb: v18bb = ADD v18b9(0x20), v18b8
    0x18bc: MSTORE v18bb, v18b4(0x0)
    0x18bd: v18bd(0x40) = CONST 
    0x18bf: v18bf = MLOAD v18bd(0x40)
    0x18c0: v18c0(0xe0) = CONST 
    0x18c2: v18c2(0x2) = CONST 
    0x18c4: v18c4(0x100000000000000000000000000000000000000000000000000000000) = EXP v18c2(0x2), v18c0(0xe0)
    0x18c5: v18c5(0xffffffff) = CONST 
    0x18cb: v18cb(0x42966c68) = AND v18ae(0x42966c68), v18c5(0xffffffff)
    0x18cc: v18cc(0x42966c6800000000000000000000000000000000000000000000000000000000) = MUL v18cb(0x42966c68), v18c4(0x100000000000000000000000000000000000000000000000000000000)
    0x18ce: MSTORE v18bf, v18cc(0x42966c6800000000000000000000000000000000000000000000000000000000)
    0x18cf: v18cf(0x4) = CONST 
    0x18d2: v18d2 = ADD v18bf, v18cf(0x4)
    0x18d6: MSTORE v18d2, v189c
    0x18d7: v18d7(0x24) = CONST 
    0x18d9: v18d9 = ADD v18d7(0x24), v18bf
    0x18da: v18da(0x20) = CONST 
    0x18dc: v18dc(0x40) = CONST 
    0x18de: v18de = MLOAD v18dc(0x40)
    0x18e1: v18e1 = SUB v18d9, v18de
    0x18e3: v18e3(0x0) = CONST 
    0x18e7: v18e7 = EXTCODESIZE v18ab
    0x18e8: v18e8 = ISZERO v18e7
    0x18e9: v18e9 = ISZERO v18e8
    0x18ea: v18ea(0x18f2) = CONST 
    0x18ed: JUMPI v18ea(0x18f2), v18e9

    Begin block 0x18ee
    prev=[0x1894], succ=[]
    =================================
    0x18ee: v18ee(0x0) = CONST 
    0x18f1: REVERT v18ee(0x0), v18ee(0x0)

    Begin block 0x18f2
    prev=[0x1894], succ=[0x18ff, 0x1903]
    =================================
    0x18f3: v18f3(0x2c6) = CONST 
    0x18f6: v18f6 = GAS 
    0x18f7: v18f7 = SUB v18f6, v18f3(0x2c6)
    0x18f8: v18f8 = CALL v18f7, v18ab, v18e3(0x0), v18de, v18e1, v18de, v18da(0x20)
    0x18f9: v18f9 = ISZERO v18f8
    0x18fa: v18fa = ISZERO v18f9
    0x18fb: v18fb(0x1903) = CONST 
    0x18fe: JUMPI v18fb(0x1903), v18fa

    Begin block 0x18ff
    prev=[0x18f2], succ=[]
    =================================
    0x18ff: v18ff(0x0) = CONST 
    0x1902: REVERT v18ff(0x0), v18ff(0x0)

    Begin block 0x1903
    prev=[0x18f2], succ=[0x1914, 0x1918]
    =================================
    0x1907: v1907(0x40) = CONST 
    0x1909: v1909 = MLOAD v1907(0x40)
    0x190b: v190b = MLOAD v1909
    0x190e: v190e = ISZERO v190b
    0x190f: v190f = ISZERO v190e
    0x1910: v1910(0x1918) = CONST 
    0x1913: JUMPI v1910(0x1918), v190f

    Begin block 0x1914
    prev=[0x1903], succ=[]
    =================================
    0x1914: v1914(0x0) = CONST 
    0x1917: REVERT v1914(0x0), v1914(0x0)

    Begin block 0x1918
    prev=[0x1903], succ=[0x2c919]
    =================================
    0x1919: v1919(0x8a18a804523143af3d2399b3fdf76bf116e01d31987f8e774d8f1282f013cb7e) = CONST 
    0x193b: v193b(0x40) = CONST 
    0x193d: v193d = MLOAD v193b(0x40)
    0x1940: MSTORE v193d, v189c
    0x1941: v1941(0x20) = CONST 
    0x1943: v1943 = ADD v1941(0x20), v193d
    0x1944: v1944(0x40) = CONST 
    0x1946: v1946 = MLOAD v1944(0x40)
    0x1949: v1949 = SUB v1943, v1946
    0x194b: LOG1 v1946, v1949, v1919(0x8a18a804523143af3d2399b3fdf76bf116e01d31987f8e774d8f1282f013cb7e)
    0x194c: v194c(0x1) = CONST 
    0x1952: JUMP v61f(0x2c919)

    Begin block 0x2c919
    prev=[0x1918], succ=[]
    =================================
    0x2c91a: v2c91a(0x40) = CONST 
    0x2c91c: v2c91c = MLOAD v2c91a(0x40)
    0x2c91e: v2c91e = ISZERO v194c(0x1)
    0x2c91f: v2c91f = ISZERO v2c91e
    0x2c921: MSTORE v2c91c, v2c91f
    0x2c922: v2c922(0x20) = CONST 
    0x2c924: v2c924 = ADD v2c922(0x20), v2c91c
    0x2c925: v2c925(0x40) = CONST 
    0x2c927: v2c927 = MLOAD v2c925(0x40)
    0x2c92a: v2c92a = SUB v2c924, v2c927
    0x2c92c: RETURN v2c927, v2c92a

}

function changeWallet(address)() public {
    Begin block 0x626
    prev=[], succ=[0x62d, 0x631]
    =================================
    0x627: v627 = CALLVALUE 
    0x628: v628 = ISZERO v627
    0x629: v629(0x631) = CONST 
    0x62c: JUMPI v629(0x631), v628

    Begin block 0x62d
    prev=[0x626], succ=[]
    =================================
    0x62d: v62d(0x0) = CONST 
    0x630: REVERT v62d(0x0), v62d(0x0)

    Begin block 0x631
    prev=[0x626], succ=[0x1953]
    =================================
    0x632: v632(0x2c94c) = CONST 
    0x635: v635(0x1) = CONST 
    0x637: v637(0xa0) = CONST 
    0x639: v639(0x2) = CONST 
    0x63b: v63b(0x10000000000000000000000000000000000000000) = EXP v639(0x2), v637(0xa0)
    0x63c: v63c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63b(0x10000000000000000000000000000000000000000), v635(0x1)
    0x63d: v63d(0x4) = CONST 
    0x63f: v63f = CALLDATALOAD v63d(0x4)
    0x640: v640 = AND v63f, v63c(0xffffffffffffffffffffffffffffffffffffffff)
    0x641: v641(0x1953) = CONST 
    0x644: JUMP v641(0x1953)

    Begin block 0x1953
    prev=[0x631], succ=[0x195e]
    =================================
    0x1954: v1954(0x0) = CONST 
    0x1956: v1956(0x195e) = CONST 
    0x1959: v1959 = CALLER 
    0x195a: v195a(0x1cd2) = CONST 
    0x195d: v195d_0 = CALLPRIVATE v195a(0x1cd2), v1959, v1956(0x195e)

    Begin block 0x195e
    prev=[0x1953], succ=[0x1965, 0x1969]
    =================================
    0x195f: v195f = ISZERO v195d_0
    0x1960: v1960 = ISZERO v195f
    0x1961: v1961(0x1969) = CONST 
    0x1964: JUMPI v1961(0x1969), v1960

    Begin block 0x1965
    prev=[0x195e], succ=[]
    =================================
    0x1965: v1965(0x0) = CONST 
    0x1968: REVERT v1965(0x0), v1965(0x0)

    Begin block 0x1969
    prev=[0x195e], succ=[0x197a, 0x197e]
    =================================
    0x196a: v196a(0x1) = CONST 
    0x196c: v196c(0xa0) = CONST 
    0x196e: v196e(0x2) = CONST 
    0x1970: v1970(0x10000000000000000000000000000000000000000) = EXP v196e(0x2), v196c(0xa0)
    0x1971: v1971(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1970(0x10000000000000000000000000000000000000000), v196a(0x1)
    0x1973: v1973 = AND v640, v1971(0xffffffffffffffffffffffffffffffffffffffff)
    0x1974: v1974 = ISZERO v1973
    0x1975: v1975 = ISZERO v1974
    0x1976: v1976(0x197e) = CONST 
    0x1979: JUMPI v1976(0x197e), v1975

    Begin block 0x197a
    prev=[0x1969], succ=[]
    =================================
    0x197a: v197a(0x0) = CONST 
    0x197d: REVERT v197a(0x0), v197a(0x0)

    Begin block 0x197e
    prev=[0x1969], succ=[0x199b, 0x199f]
    =================================
    0x197f: v197f = ADDRESS 
    0x1980: v1980(0x1) = CONST 
    0x1982: v1982(0xa0) = CONST 
    0x1984: v1984(0x2) = CONST 
    0x1986: v1986(0x10000000000000000000000000000000000000000) = EXP v1984(0x2), v1982(0xa0)
    0x1987: v1987(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1986(0x10000000000000000000000000000000000000000), v1980(0x1)
    0x1988: v1988 = AND v1987(0xffffffffffffffffffffffffffffffffffffffff), v197f
    0x198a: v198a(0x1) = CONST 
    0x198c: v198c(0xa0) = CONST 
    0x198e: v198e(0x2) = CONST 
    0x1990: v1990(0x10000000000000000000000000000000000000000) = EXP v198e(0x2), v198c(0xa0)
    0x1991: v1991(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1990(0x10000000000000000000000000000000000000000), v198a(0x1)
    0x1992: v1992 = AND v1991(0xffffffffffffffffffffffffffffffffffffffff), v640
    0x1993: v1993 = EQ v1992, v1988
    0x1994: v1994 = ISZERO v1993
    0x1995: v1995 = ISZERO v1994
    0x1996: v1996 = ISZERO v1995
    0x1997: v1997(0x199f) = CONST 
    0x199a: JUMPI v1997(0x199f), v1996

    Begin block 0x199b
    prev=[0x197e], succ=[]
    =================================
    0x199b: v199b(0x0) = CONST 
    0x199e: REVERT v199b(0x0), v199b(0x0)

    Begin block 0x199f
    prev=[0x197e], succ=[0x19b6, 0x19ba]
    =================================
    0x19a0: v19a0(0xa) = CONST 
    0x19a2: v19a2 = SLOAD v19a0(0xa)
    0x19a3: v19a3(0x1) = CONST 
    0x19a5: v19a5(0xa0) = CONST 
    0x19a7: v19a7(0x2) = CONST 
    0x19a9: v19a9(0x10000000000000000000000000000000000000000) = EXP v19a7(0x2), v19a5(0xa0)
    0x19aa: v19aa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19a9(0x10000000000000000000000000000000000000000), v19a3(0x1)
    0x19ad: v19ad = AND v19aa(0xffffffffffffffffffffffffffffffffffffffff), v640
    0x19af: v19af = AND v19a2, v19aa(0xffffffffffffffffffffffffffffffffffffffff)
    0x19b0: v19b0 = EQ v19af, v19ad
    0x19b1: v19b1 = ISZERO v19b0
    0x19b2: v19b2(0x19ba) = CONST 
    0x19b5: JUMPI v19b2(0x19ba), v19b1

    Begin block 0x19b6
    prev=[0x199f], succ=[]
    =================================
    0x19b6: v19b6(0x0) = CONST 
    0x19b9: REVERT v19b6(0x0), v19b6(0x0)

    Begin block 0x19ba
    prev=[0x199f], succ=[0x19d1, 0x19d5]
    =================================
    0x19bb: v19bb(0x9) = CONST 
    0x19bd: v19bd = SLOAD v19bb(0x9)
    0x19be: v19be(0x1) = CONST 
    0x19c0: v19c0(0xa0) = CONST 
    0x19c2: v19c2(0x2) = CONST 
    0x19c4: v19c4(0x10000000000000000000000000000000000000000) = EXP v19c2(0x2), v19c0(0xa0)
    0x19c5: v19c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19c4(0x10000000000000000000000000000000000000000), v19be(0x1)
    0x19c8: v19c8 = AND v19c5(0xffffffffffffffffffffffffffffffffffffffff), v640
    0x19ca: v19ca = AND v19bd, v19c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x19cb: v19cb = EQ v19ca, v19c8
    0x19cc: v19cc = ISZERO v19cb
    0x19cd: v19cd(0x19d5) = CONST 
    0x19d0: JUMPI v19cd(0x19d5), v19cc

    Begin block 0x19d1
    prev=[0x19ba], succ=[]
    =================================
    0x19d1: v19d1(0x0) = CONST 
    0x19d4: REVERT v19d1(0x0), v19d1(0x0)

    Begin block 0x19d5
    prev=[0x19ba], succ=[0x2c94c]
    =================================
    0x19d6: v19d6(0x8) = CONST 
    0x19d9: v19d9 = SLOAD v19d6(0x8)
    0x19da: v19da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19ef: v19ef(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v19da(0xffffffffffffffffffffffffffffffffffffffff)
    0x19f0: v19f0 = AND v19ef(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v19d9
    0x19f1: v19f1(0x1) = CONST 
    0x19f3: v19f3(0xa0) = CONST 
    0x19f5: v19f5(0x2) = CONST 
    0x19f7: v19f7(0x10000000000000000000000000000000000000000) = EXP v19f5(0x2), v19f3(0xa0)
    0x19f8: v19f8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19f7(0x10000000000000000000000000000000000000000), v19f1(0x1)
    0x19fb: v19fb = AND v19f8(0xffffffffffffffffffffffffffffffffffffffff), v640
    0x19ff: v19ff = OR v19fb, v19f0
    0x1a03: SSTORE v19d6(0x8), v19ff
    0x1a04: v1a04(0x3ce716f94fe275e52428cbf6b7f388e5a65976d4edabc34355a77f5e89655bdc) = CONST 
    0x1a26: v1a26 = AND v19ff, v19f8(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a27: v1a27(0x40) = CONST 
    0x1a29: v1a29 = MLOAD v1a27(0x40)
    0x1a2a: v1a2a(0x1) = CONST 
    0x1a2c: v1a2c(0xa0) = CONST 
    0x1a2e: v1a2e(0x2) = CONST 
    0x1a30: v1a30(0x10000000000000000000000000000000000000000) = EXP v1a2e(0x2), v1a2c(0xa0)
    0x1a31: v1a31(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a30(0x10000000000000000000000000000000000000000), v1a2a(0x1)
    0x1a34: v1a34 = AND v1a26, v1a31(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a36: MSTORE v1a29, v1a34
    0x1a37: v1a37(0x20) = CONST 
    0x1a39: v1a39 = ADD v1a37(0x20), v1a29
    0x1a3a: v1a3a(0x40) = CONST 
    0x1a3c: v1a3c = MLOAD v1a3a(0x40)
    0x1a3f: v1a3f = SUB v1a39, v1a3c
    0x1a41: LOG1 v1a3c, v1a3f, v1a04(0x3ce716f94fe275e52428cbf6b7f388e5a65976d4edabc34355a77f5e89655bdc)
    0x1a43: v1a43(0x1) = CONST 
    0x1a48: JUMP v632(0x2c94c)

    Begin block 0x2c94c
    prev=[0x19d5], succ=[]
    =================================
    0x2c94d: v2c94d(0x40) = CONST 
    0x2c94f: v2c94f = MLOAD v2c94d(0x40)
    0x2c951: v2c951 = ISZERO v1a43(0x1)
    0x2c952: v2c952 = ISZERO v2c951
    0x2c954: MSTORE v2c94f, v2c952
    0x2c955: v2c955(0x20) = CONST 
    0x2c957: v2c957 = ADD v2c955(0x20), v2c94f
    0x2c958: v2c958(0x40) = CONST 
    0x2c95a: v2c95a = MLOAD v2c958(0x40)
    0x2c95d: v2c95d = SUB v2c957, v2c95a
    0x2c95f: RETURN v2c95a, v2c95d

}

function whitelist(address)() public {
    Begin block 0x658
    prev=[], succ=[0x65f, 0x663]
    =================================
    0x659: v659 = CALLVALUE 
    0x65a: v65a = ISZERO v659
    0x65b: v65b(0x663) = CONST 
    0x65e: JUMPI v65b(0x663), v65a

    Begin block 0x65f
    prev=[0x658], succ=[]
    =================================
    0x65f: v65f(0x0) = CONST 
    0x662: REVERT v65f(0x0), v65f(0x0)

    Begin block 0x663
    prev=[0x658], succ=[0x1a58]
    =================================
    0x664: v664(0x2c9b0) = CONST 
    0x667: v667(0x1) = CONST 
    0x669: v669(0xa0) = CONST 
    0x66b: v66b(0x2) = CONST 
    0x66d: v66d(0x10000000000000000000000000000000000000000) = EXP v66b(0x2), v669(0xa0)
    0x66e: v66e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v66d(0x10000000000000000000000000000000000000000), v667(0x1)
    0x66f: v66f(0x4) = CONST 
    0x671: v671 = CALLDATALOAD v66f(0x4)
    0x672: v672 = AND v671, v66e(0xffffffffffffffffffffffffffffffffffffffff)
    0x673: v673(0x1a58) = CONST 
    0x676: JUMP v673(0x1a58)

    Begin block 0x1a58
    prev=[0x663], succ=[0x2c9b0]
    =================================
    0x1a59: v1a59(0xe) = CONST 
    0x1a5b: v1a5b(0x20) = CONST 
    0x1a5d: MSTORE v1a5b(0x20), v1a59(0xe)
    0x1a5e: v1a5e(0x0) = CONST 
    0x1a62: MSTORE v1a5e(0x0), v672
    0x1a63: v1a63(0x40) = CONST 
    0x1a66: v1a66 = SHA3 v1a5e(0x0), v1a63(0x40)
    0x1a67: v1a67 = SLOAD v1a66
    0x1a68: v1a68(0xff) = CONST 
    0x1a6a: v1a6a = AND v1a68(0xff), v1a67
    0x1a6c: JUMP v664(0x2c9b0)

    Begin block 0x2c9b0
    prev=[0x1a58], succ=[]
    =================================
    0x2c9b1: v2c9b1(0x40) = CONST 
    0x2c9b3: v2c9b3 = MLOAD v2c9b1(0x40)
    0x2c9b4: v2c9b4(0xff) = CONST 
    0x2c9b8: v2c9b8 = AND v1a6a, v2c9b4(0xff)
    0x2c9ba: MSTORE v2c9b3, v2c9b8
    0x2c9bb: v2c9bb(0x20) = CONST 
    0x2c9bd: v2c9bd = ADD v2c9bb(0x20), v2c9b3
    0x2c9be: v2c9be(0x40) = CONST 
    0x2c9c0: v2c9c0 = MLOAD v2c9be(0x40)
    0x2c9c3: v2c9c3 = SUB v2c9bd, v2c9c0
    0x2c9c5: RETURN v2c9c0, v2c9c3

}

function totalPresaleBase()() public {
    Begin block 0x677
    prev=[], succ=[0x67e, 0x682]
    =================================
    0x678: v678 = CALLVALUE 
    0x679: v679 = ISZERO v678
    0x67a: v67a(0x682) = CONST 
    0x67d: JUMPI v67a(0x682), v679

    Begin block 0x67e
    prev=[0x677], succ=[]
    =================================
    0x67e: v67e(0x0) = CONST 
    0x681: REVERT v67e(0x0), v67e(0x0)

    Begin block 0x682
    prev=[0x677], succ=[0x1a6d]
    =================================
    0x683: v683(0x2c9e5) = CONST 
    0x686: v686(0x1a6d) = CONST 
    0x689: JUMP v686(0x1a6d)

    Begin block 0x1a6d
    prev=[0x682], succ=[0x2c9e5]
    =================================
    0x1a6e: v1a6e(0xc) = CONST 
    0x1a70: v1a70 = SLOAD v1a6e(0xc)
    0x1a72: JUMP v683(0x2c9e5)

    Begin block 0x2c9e5
    prev=[0x1a6d], succ=[]
    =================================
    0x2c9e6: v2c9e6(0x40) = CONST 
    0x2c9e8: v2c9e8 = MLOAD v2c9e6(0x40)
    0x2c9eb: MSTORE v2c9e8, v1a70
    0x2c9ec: v2c9ec(0x20) = CONST 
    0x2c9ee: v2c9ee = ADD v2c9ec(0x20), v2c9e8
    0x2c9ef: v2c9ef(0x40) = CONST 
    0x2c9f1: v2c9f1 = MLOAD v2c9ef(0x40)
    0x2c9f4: v2c9f4 = SUB v2c9ee, v2c9f1
    0x2c9f6: RETURN v2c9f1, v2c9f4

}

function tokensPerKEther()() public {
    Begin block 0x68a
    prev=[], succ=[0x691, 0x695]
    =================================
    0x68b: v68b = CALLVALUE 
    0x68c: v68c = ISZERO v68b
    0x68d: v68d(0x695) = CONST 
    0x690: JUMPI v68d(0x695), v68c

    Begin block 0x691
    prev=[0x68a], succ=[]
    =================================
    0x691: v691(0x0) = CONST 
    0x694: REVERT v691(0x0), v691(0x0)

    Begin block 0x695
    prev=[0x68a], succ=[0x1a73]
    =================================
    0x696: v696(0x2ca16) = CONST 
    0x699: v699(0x1a73) = CONST 
    0x69c: JUMP v699(0x1a73)

    Begin block 0x1a73
    prev=[0x695], succ=[0x2ca16]
    =================================
    0x1a74: v1a74(0x6) = CONST 
    0x1a76: v1a76 = SLOAD v1a74(0x6)
    0x1a78: JUMP v696(0x2ca16)

    Begin block 0x2ca16
    prev=[0x1a73], succ=[]
    =================================
    0x2ca17: v2ca17(0x40) = CONST 
    0x2ca19: v2ca19 = MLOAD v2ca17(0x40)
    0x2ca1c: MSTORE v2ca19, v1a76
    0x2ca1d: v2ca1d(0x20) = CONST 
    0x2ca1f: v2ca1f = ADD v2ca1d(0x20), v2ca19
    0x2ca20: v2ca20(0x40) = CONST 
    0x2ca22: v2ca22 = MLOAD v2ca20(0x40)
    0x2ca25: v2ca25 = SUB v2ca1f, v2ca22
    0x2ca27: RETURN v2ca22, v2ca25

}

function TOKENS_MAX()() public {
    Begin block 0x69d
    prev=[], succ=[0x6a4, 0x6a8]
    =================================
    0x69e: v69e = CALLVALUE 
    0x69f: v69f = ISZERO v69e
    0x6a0: v6a0(0x6a8) = CONST 
    0x6a3: JUMPI v6a0(0x6a8), v69f

    Begin block 0x6a4
    prev=[0x69d], succ=[]
    =================================
    0x6a4: v6a4(0x0) = CONST 
    0x6a7: REVERT v6a4(0x0), v6a4(0x0)

    Begin block 0x6a8
    prev=[0x69d], succ=[0x1a79]
    =================================
    0x6a9: v6a9(0x2ca47) = CONST 
    0x6ac: v6ac(0x1a79) = CONST 
    0x6af: JUMP v6ac(0x1a79)

    Begin block 0x1a79
    prev=[0x6a8], succ=[0x2ca47]
    =================================
    0x1a7a: v1a7a(0x295be96e640669720000000) = CONST 
    0x1a88: JUMP v6a9(0x2ca47)

    Begin block 0x2ca47
    prev=[0x1a79], succ=[]
    =================================
    0x2ca48: v2ca48(0x40) = CONST 
    0x2ca4a: v2ca4a = MLOAD v2ca48(0x40)
    0x2ca4d: MSTORE v2ca4a, v1a7a(0x295be96e640669720000000)
    0x2ca4e: v2ca4e(0x20) = CONST 
    0x2ca50: v2ca50 = ADD v2ca4e(0x20), v2ca4a
    0x2ca51: v2ca51(0x40) = CONST 
    0x2ca53: v2ca53 = MLOAD v2ca51(0x40)
    0x2ca56: v2ca56 = SUB v2ca50, v2ca53
    0x2ca58: RETURN v2ca53, v2ca56

}

function PHASE1_ACCOUNT_TOKENS_MAX()() public {
    Begin block 0x6b0
    prev=[], succ=[0x6b7, 0x6bb]
    =================================
    0x6b1: v6b1 = CALLVALUE 
    0x6b2: v6b2 = ISZERO v6b1
    0x6b3: v6b3(0x6bb) = CONST 
    0x6b6: JUMPI v6b3(0x6bb), v6b2

    Begin block 0x6b7
    prev=[0x6b0], succ=[]
    =================================
    0x6b7: v6b7(0x0) = CONST 
    0x6ba: REVERT v6b7(0x0), v6b7(0x0)

    Begin block 0x6bb
    prev=[0x6b0], succ=[0x1a89]
    =================================
    0x6bc: v6bc(0x2ca78) = CONST 
    0x6bf: v6bf(0x1a89) = CONST 
    0x6c2: JUMP v6bf(0x1a89)

    Begin block 0x1a89
    prev=[0x6bb], succ=[0x2ca78]
    =================================
    0x1a8a: v1a8a(0x79f905c6fd34e800000) = CONST 
    0x1a96: JUMP v6bc(0x2ca78)

    Begin block 0x2ca78
    prev=[0x1a89], succ=[]
    =================================
    0x2ca79: v2ca79(0x40) = CONST 
    0x2ca7b: v2ca7b = MLOAD v2ca79(0x40)
    0x2ca7e: MSTORE v2ca7b, v1a8a(0x79f905c6fd34e800000)
    0x2ca7f: v2ca7f(0x20) = CONST 
    0x2ca81: v2ca81 = ADD v2ca7f(0x20), v2ca7b
    0x2ca82: v2ca82(0x40) = CONST 
    0x2ca84: v2ca84 = MLOAD v2ca82(0x40)
    0x2ca87: v2ca87 = SUB v2ca81, v2ca84
    0x2ca89: RETURN v2ca84, v2ca87

}

function pausedTime()() public {
    Begin block 0x6c3
    prev=[], succ=[0x6ca, 0x6ce]
    =================================
    0x6c4: v6c4 = CALLVALUE 
    0x6c5: v6c5 = ISZERO v6c4
    0x6c6: v6c6(0x6ce) = CONST 
    0x6c9: JUMPI v6c6(0x6ce), v6c5

    Begin block 0x6ca
    prev=[0x6c3], succ=[]
    =================================
    0x6ca: v6ca(0x0) = CONST 
    0x6cd: REVERT v6ca(0x0), v6ca(0x0)

    Begin block 0x6ce
    prev=[0x6c3], succ=[0x1a97]
    =================================
    0x6cf: v6cf(0x2caa9) = CONST 
    0x6d2: v6d2(0x1a97) = CONST 
    0x6d5: JUMP v6d2(0x1a97)

    Begin block 0x1a97
    prev=[0x6ce], succ=[0x2caa9]
    =================================
    0x1a98: v1a98(0x5) = CONST 
    0x1a9a: v1a9a = SLOAD v1a98(0x5)
    0x1a9c: JUMP v6cf(0x2caa9)

    Begin block 0x2caa9
    prev=[0x1a97], succ=[]
    =================================
    0x2caaa: v2caaa(0x40) = CONST 
    0x2caac: v2caac = MLOAD v2caaa(0x40)
    0x2caaf: MSTORE v2caac, v1a9a
    0x2cab0: v2cab0(0x20) = CONST 
    0x2cab2: v2cab2 = ADD v2cab0(0x20), v2caac
    0x2cab3: v2cab3(0x40) = CONST 
    0x2cab5: v2cab5 = MLOAD v2cab3(0x40)
    0x2cab8: v2cab8 = SUB v2cab2, v2cab5
    0x2caba: RETURN v2cab5, v2cab8

}

function finalized()() public {
    Begin block 0x6d6
    prev=[], succ=[0x6dd, 0x6e1]
    =================================
    0x6d7: v6d7 = CALLVALUE 
    0x6d8: v6d8 = ISZERO v6d7
    0x6d9: v6d9(0x6e1) = CONST 
    0x6dc: JUMPI v6d9(0x6e1), v6d8

    Begin block 0x6dd
    prev=[0x6d6], succ=[]
    =================================
    0x6dd: v6dd(0x0) = CONST 
    0x6e0: REVERT v6dd(0x0), v6dd(0x0)

    Begin block 0x6e1
    prev=[0x6d6], succ=[0x1a9d]
    =================================
    0x6e2: v6e2(0x2cada) = CONST 
    0x6e5: v6e5(0x1a9d) = CONST 
    0x6e8: JUMP v6e5(0x1a9d)

    Begin block 0x1a9d
    prev=[0x6e1], succ=[0x2cada]
    =================================
    0x1a9e: v1a9e(0x3) = CONST 
    0x1aa0: v1aa0 = SLOAD v1a9e(0x3)
    0x1aa1: v1aa1(0xa8) = CONST 
    0x1aa3: v1aa3(0x2) = CONST 
    0x1aa5: v1aa5(0x1000000000000000000000000000000000000000000) = EXP v1aa3(0x2), v1aa1(0xa8)
    0x1aa7: v1aa7 = DIV v1aa0, v1aa5(0x1000000000000000000000000000000000000000000)
    0x1aa8: v1aa8(0xff) = CONST 
    0x1aaa: v1aaa = AND v1aa8(0xff), v1aa7
    0x1aac: JUMP v6e2(0x2cada)

    Begin block 0x2cada
    prev=[0x1a9d], succ=[]
    =================================
    0x2cadb: v2cadb(0x40) = CONST 
    0x2cadd: v2cadd = MLOAD v2cadb(0x40)
    0x2cadf: v2cadf = ISZERO v1aaa
    0x2cae0: v2cae0 = ISZERO v2cadf
    0x2cae2: MSTORE v2cadd, v2cae0
    0x2cae3: v2cae3(0x20) = CONST 
    0x2cae5: v2cae5 = ADD v2cae3(0x20), v2cadd
    0x2cae6: v2cae6(0x40) = CONST 
    0x2cae8: v2cae8 = MLOAD v2cae6(0x40)
    0x2caeb: v2caeb = SUB v2cae5, v2cae8
    0x2caed: RETURN v2cae8, v2caeb

}

function CONTRIBUTION_MIN()() public {
    Begin block 0x6e9
    prev=[], succ=[0x6f0, 0x6f4]
    =================================
    0x6ea: v6ea = CALLVALUE 
    0x6eb: v6eb = ISZERO v6ea
    0x6ec: v6ec(0x6f4) = CONST 
    0x6ef: JUMPI v6ec(0x6f4), v6eb

    Begin block 0x6f0
    prev=[0x6e9], succ=[]
    =================================
    0x6f0: v6f0(0x0) = CONST 
    0x6f3: REVERT v6f0(0x0), v6f0(0x0)

    Begin block 0x6f4
    prev=[0x6e9], succ=[0x1aad]
    =================================
    0x6f5: v6f5(0x2cb0d) = CONST 
    0x6f8: v6f8(0x1aad) = CONST 
    0x6fb: JUMP v6f8(0x1aad)

    Begin block 0x1aad
    prev=[0x6f4], succ=[0x2cb0d]
    =================================
    0x1aae: v1aae(0x16345785d8a0000) = CONST 
    0x1ab8: JUMP v6f5(0x2cb0d)

    Begin block 0x2cb0d
    prev=[0x1aad], succ=[]
    =================================
    0x2cb0e: v2cb0e(0x40) = CONST 
    0x2cb10: v2cb10 = MLOAD v2cb0e(0x40)
    0x2cb13: MSTORE v2cb10, v1aae(0x16345785d8a0000)
    0x2cb14: v2cb14(0x20) = CONST 
    0x2cb16: v2cb16 = ADD v2cb14(0x20), v2cb10
    0x2cb17: v2cb17(0x40) = CONST 
    0x2cb19: v2cb19 = MLOAD v2cb17(0x40)
    0x2cb1c: v2cb1c = SUB v2cb16, v2cb19
    0x2cb1e: RETURN v2cb19, v2cb1c

}

function trusteeContract()() public {
    Begin block 0x6fc
    prev=[], succ=[0x703, 0x707]
    =================================
    0x6fd: v6fd = CALLVALUE 
    0x6fe: v6fe = ISZERO v6fd
    0x6ff: v6ff(0x707) = CONST 
    0x702: JUMPI v6ff(0x707), v6fe

    Begin block 0x703
    prev=[0x6fc], succ=[]
    =================================
    0x703: v703(0x0) = CONST 
    0x706: REVERT v703(0x0), v703(0x0)

    Begin block 0x707
    prev=[0x6fc], succ=[0x1ab9]
    =================================
    0x708: v708(0x2cb3e) = CONST 
    0x70b: v70b(0x1ab9) = CONST 
    0x70e: JUMP v70b(0x1ab9)

    Begin block 0x1ab9
    prev=[0x707], succ=[0x2cb3e]
    =================================
    0x1aba: v1aba(0xa) = CONST 
    0x1abc: v1abc = SLOAD v1aba(0xa)
    0x1abd: v1abd(0x1) = CONST 
    0x1abf: v1abf(0xa0) = CONST 
    0x1ac1: v1ac1(0x2) = CONST 
    0x1ac3: v1ac3(0x10000000000000000000000000000000000000000) = EXP v1ac1(0x2), v1abf(0xa0)
    0x1ac4: v1ac4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ac3(0x10000000000000000000000000000000000000000), v1abd(0x1)
    0x1ac5: v1ac5 = AND v1ac4(0xffffffffffffffffffffffffffffffffffffffff), v1abc
    0x1ac7: JUMP v708(0x2cb3e)

    Begin block 0x2cb3e
    prev=[0x1ab9], succ=[]
    =================================
    0x2cb3f: v2cb3f(0x40) = CONST 
    0x2cb41: v2cb41 = MLOAD v2cb3f(0x40)
    0x2cb42: v2cb42(0x1) = CONST 
    0x2cb44: v2cb44(0xa0) = CONST 
    0x2cb46: v2cb46(0x2) = CONST 
    0x2cb48: v2cb48(0x10000000000000000000000000000000000000000) = EXP v2cb46(0x2), v2cb44(0xa0)
    0x2cb49: v2cb49(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2cb48(0x10000000000000000000000000000000000000000), v2cb42(0x1)
    0x2cb4c: v2cb4c = AND v1ac5, v2cb49(0xffffffffffffffffffffffffffffffffffffffff)
    0x2cb4e: MSTORE v2cb41, v2cb4c
    0x2cb4f: v2cb4f(0x20) = CONST 
    0x2cb51: v2cb51 = ADD v2cb4f(0x20), v2cb41
    0x2cb52: v2cb52(0x40) = CONST 
    0x2cb54: v2cb54 = MLOAD v2cb52(0x40)
    0x2cb57: v2cb57 = SUB v2cb51, v2cb54
    0x2cb59: RETURN v2cb54, v2cb57

}

function initiateOwnershipTransfer(address)() public {
    Begin block 0x70f
    prev=[], succ=[0x716, 0x71a]
    =================================
    0x710: v710 = CALLVALUE 
    0x711: v711 = ISZERO v710
    0x712: v712(0x71a) = CONST 
    0x715: JUMPI v712(0x71a), v711

    Begin block 0x716
    prev=[0x70f], succ=[]
    =================================
    0x716: v716(0x0) = CONST 
    0x719: REVERT v716(0x0), v716(0x0)

    Begin block 0x71a
    prev=[0x70f], succ=[0x1ac8]
    =================================
    0x71b: v71b(0x2cb79) = CONST 
    0x71e: v71e(0x1) = CONST 
    0x720: v720(0xa0) = CONST 
    0x722: v722(0x2) = CONST 
    0x724: v724(0x10000000000000000000000000000000000000000) = EXP v722(0x2), v720(0xa0)
    0x725: v725(0xffffffffffffffffffffffffffffffffffffffff) = SUB v724(0x10000000000000000000000000000000000000000), v71e(0x1)
    0x726: v726(0x4) = CONST 
    0x728: v728 = CALLDATALOAD v726(0x4)
    0x729: v729 = AND v728, v725(0xffffffffffffffffffffffffffffffffffffffff)
    0x72a: v72a(0x1ac8) = CONST 
    0x72d: JUMP v72a(0x1ac8)

    Begin block 0x1ac8
    prev=[0x71a], succ=[0x1ad3]
    =================================
    0x1ac9: v1ac9(0x0) = CONST 
    0x1acb: v1acb(0x1ad3) = CONST 
    0x1ace: v1ace = CALLER 
    0x1acf: v1acf(0x1d02) = CONST 
    0x1ad2: v1ad2_0 = CALLPRIVATE v1acf(0x1d02), v1ace, v1acb(0x1ad3)

    Begin block 0x1ad3
    prev=[0x1ac8], succ=[0x1ada, 0x1ade]
    =================================
    0x1ad4: v1ad4 = ISZERO v1ad2_0
    0x1ad5: v1ad5 = ISZERO v1ad4
    0x1ad6: v1ad6(0x1ade) = CONST 
    0x1ad9: JUMPI v1ad6(0x1ade), v1ad5

    Begin block 0x1ada
    prev=[0x1ad3], succ=[]
    =================================
    0x1ada: v1ada(0x0) = CONST 
    0x1add: REVERT v1ada(0x0), v1ada(0x0)

    Begin block 0x1ade
    prev=[0x1ad3], succ=[0x2cb79]
    =================================
    0x1adf: v1adf(0x1) = CONST 
    0x1ae2: v1ae2 = SLOAD v1adf(0x1)
    0x1ae3: v1ae3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1af8: v1af8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1ae3(0xffffffffffffffffffffffffffffffffffffffff)
    0x1af9: v1af9 = AND v1af8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1ae2
    0x1afa: v1afa(0x1) = CONST 
    0x1afc: v1afc(0xa0) = CONST 
    0x1afe: v1afe(0x2) = CONST 
    0x1b00: v1b00(0x10000000000000000000000000000000000000000) = EXP v1afe(0x2), v1afc(0xa0)
    0x1b01: v1b01(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b00(0x10000000000000000000000000000000000000000), v1afa(0x1)
    0x1b03: v1b03 = AND v729, v1b01(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b06: v1b06 = OR v1b03, v1af9
    0x1b09: SSTORE v1adf(0x1), v1b06
    0x1b0a: v1b0a(0x20f5afdf40bf7b43c89031a5d4369a30b159e512d164aa46124bcb706b4a1caf) = CONST 
    0x1b2b: v1b2b(0x40) = CONST 
    0x1b2d: v1b2d = MLOAD v1b2b(0x40)
    0x1b2e: v1b2e(0x40) = CONST 
    0x1b30: v1b30 = MLOAD v1b2e(0x40)
    0x1b33: v1b33 = SUB v1b2d, v1b30
    0x1b35: LOG2 v1b30, v1b33, v1b0a(0x20f5afdf40bf7b43c89031a5d4369a30b159e512d164aa46124bcb706b4a1caf), v1b03
    0x1b37: v1b37(0x1) = CONST 
    0x1b3c: JUMP v71b(0x2cb79)

    Begin block 0x2cb79
    prev=[0x1ade], succ=[]
    =================================
    0x2cb7a: v2cb7a(0x40) = CONST 
    0x2cb7c: v2cb7c = MLOAD v2cb7a(0x40)
    0x2cb7e: v2cb7e = ISZERO v1b37(0x1)
    0x2cb7f: v2cb7f = ISZERO v2cb7e
    0x2cb81: MSTORE v2cb7c, v2cb7f
    0x2cb82: v2cb82(0x20) = CONST 
    0x2cb84: v2cb84 = ADD v2cb82(0x20), v2cb7c
    0x2cb85: v2cb85(0x40) = CONST 
    0x2cb87: v2cb87 = MLOAD v2cb85(0x40)
    0x2cb8a: v2cb8a = SUB v2cb84, v2cb87
    0x2cb8c: RETURN v2cb87, v2cb8a

}

function buyTokens()() public {
    Begin block 0x72e
    prev=[], succ=[0x2cbac]
    =================================
    0x72f: v72f(0x2cbac) = CONST 
    0x732: v732(0x822) = CONST 
    0x735: v735_0 = CALLPRIVATE v732(0x822), v72f(0x2cbac)

    Begin block 0x2cbac
    prev=[0x72e], succ=[]
    =================================
    0x2cbad: v2cbad(0x40) = CONST 
    0x2cbaf: v2cbaf = MLOAD v2cbad(0x40)
    0x2cbb1: v2cbb1 = ISZERO v735_0
    0x2cbb2: v2cbb2 = ISZERO v2cbb1
    0x2cbb4: MSTORE v2cbaf, v2cbb2
    0x2cbb5: v2cbb5(0x20) = CONST 
    0x2cbb7: v2cbb7 = ADD v2cbb5(0x20), v2cbaf
    0x2cbb8: v2cbb8(0x40) = CONST 
    0x2cbba: v2cbba = MLOAD v2cbb8(0x40)
    0x2cbbd: v2cbbd = SUB v2cbb7, v2cbba
    0x2cbbf: RETURN v2cbba, v2cbbd

}

function proposedOwner()() public {
    Begin block 0x736
    prev=[], succ=[0x73d, 0x741]
    =================================
    0x737: v737 = CALLVALUE 
    0x738: v738 = ISZERO v737
    0x739: v739(0x741) = CONST 
    0x73c: JUMPI v739(0x741), v738

    Begin block 0x73d
    prev=[0x736], succ=[]
    =================================
    0x73d: v73d(0x0) = CONST 
    0x740: REVERT v73d(0x0), v73d(0x0)

    Begin block 0x741
    prev=[0x736], succ=[0x1b3d]
    =================================
    0x742: v742(0x2cbdf) = CONST 
    0x745: v745(0x1b3d) = CONST 
    0x748: JUMP v745(0x1b3d)

    Begin block 0x1b3d
    prev=[0x741], succ=[0x2cbdf]
    =================================
    0x1b3e: v1b3e(0x1) = CONST 
    0x1b40: v1b40 = SLOAD v1b3e(0x1)
    0x1b41: v1b41(0x1) = CONST 
    0x1b43: v1b43(0xa0) = CONST 
    0x1b45: v1b45(0x2) = CONST 
    0x1b47: v1b47(0x10000000000000000000000000000000000000000) = EXP v1b45(0x2), v1b43(0xa0)
    0x1b48: v1b48(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b47(0x10000000000000000000000000000000000000000), v1b41(0x1)
    0x1b49: v1b49 = AND v1b48(0xffffffffffffffffffffffffffffffffffffffff), v1b40
    0x1b4b: JUMP v742(0x2cbdf)

    Begin block 0x2cbdf
    prev=[0x1b3d], succ=[]
    =================================
    0x2cbe0: v2cbe0(0x40) = CONST 
    0x2cbe2: v2cbe2 = MLOAD v2cbe0(0x40)
    0x2cbe3: v2cbe3(0x1) = CONST 
    0x2cbe5: v2cbe5(0xa0) = CONST 
    0x2cbe7: v2cbe7(0x2) = CONST 
    0x2cbe9: v2cbe9(0x10000000000000000000000000000000000000000) = EXP v2cbe7(0x2), v2cbe5(0xa0)
    0x2cbea: v2cbea(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2cbe9(0x10000000000000000000000000000000000000000), v2cbe3(0x1)
    0x2cbed: v2cbed = AND v1b49, v2cbea(0xffffffffffffffffffffffffffffffffffffffff)
    0x2cbef: MSTORE v2cbe2, v2cbed
    0x2cbf0: v2cbf0(0x20) = CONST 
    0x2cbf2: v2cbf2 = ADD v2cbf0(0x20), v2cbe2
    0x2cbf3: v2cbf3(0x40) = CONST 
    0x2cbf5: v2cbf5 = MLOAD v2cbf3(0x40)
    0x2cbf8: v2cbf8 = SUB v2cbf2, v2cbf5
    0x2cbfa: RETURN v2cbf5, v2cbf8

}

function currentTime()() public {
    Begin block 0x749
    prev=[], succ=[0x750, 0x754]
    =================================
    0x74a: v74a = CALLVALUE 
    0x74b: v74b = ISZERO v74a
    0x74c: v74c(0x754) = CONST 
    0x74f: JUMPI v74c(0x754), v74b

    Begin block 0x750
    prev=[0x749], succ=[]
    =================================
    0x750: v750(0x0) = CONST 
    0x753: REVERT v750(0x0), v750(0x0)

    Begin block 0x754
    prev=[0x749], succ=[0x2cc1a]
    =================================
    0x755: v755(0x2cc1a) = CONST 
    0x758: v758(0x81e) = CONST 
    0x75b: v75b_0 = CALLPRIVATE v758(0x81e), v755(0x2cc1a)

    Begin block 0x2cc1a
    prev=[0x754], succ=[]
    =================================
    0x2cc1b: v2cc1b(0x40) = CONST 
    0x2cc1d: v2cc1d = MLOAD v2cc1b(0x40)
    0x2cc20: MSTORE v2cc1d, v75b_0
    0x2cc21: v2cc21(0x20) = CONST 
    0x2cc23: v2cc23 = ADD v2cc21(0x20), v2cc1d
    0x2cc24: v2cc24(0x40) = CONST 
    0x2cc26: v2cc26 = MLOAD v2cc24(0x40)
    0x2cc29: v2cc29 = SUB v2cc23, v2cc26
    0x2cc2b: RETURN v2cc26, v2cc29

}

function completeOwnershipTransfer()() public {
    Begin block 0x75c
    prev=[], succ=[0x763, 0x767]
    =================================
    0x75d: v75d = CALLVALUE 
    0x75e: v75e = ISZERO v75d
    0x75f: v75f(0x767) = CONST 
    0x762: JUMPI v75f(0x767), v75e

    Begin block 0x763
    prev=[0x75c], succ=[]
    =================================
    0x763: v763(0x0) = CONST 
    0x766: REVERT v763(0x0), v763(0x0)

    Begin block 0x767
    prev=[0x75c], succ=[0x1b4c]
    =================================
    0x768: v768(0x2cc4b) = CONST 
    0x76b: v76b(0x1b4c) = CONST 
    0x76e: JUMP v76b(0x1b4c)

    Begin block 0x1b4c
    prev=[0x767], succ=[0x1b66, 0x1b6a]
    =================================
    0x1b4d: v1b4d(0x1) = CONST 
    0x1b4f: v1b4f = SLOAD v1b4d(0x1)
    0x1b50: v1b50(0x0) = CONST 
    0x1b53: v1b53 = CALLER 
    0x1b54: v1b54(0x1) = CONST 
    0x1b56: v1b56(0xa0) = CONST 
    0x1b58: v1b58(0x2) = CONST 
    0x1b5a: v1b5a(0x10000000000000000000000000000000000000000) = EXP v1b58(0x2), v1b56(0xa0)
    0x1b5b: v1b5b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b5a(0x10000000000000000000000000000000000000000), v1b54(0x1)
    0x1b5e: v1b5e = AND v1b5b(0xffffffffffffffffffffffffffffffffffffffff), v1b53
    0x1b60: v1b60 = AND v1b4f, v1b5b(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b61: v1b61 = EQ v1b60, v1b5e
    0x1b62: v1b62(0x1b6a) = CONST 
    0x1b65: JUMPI v1b62(0x1b6a), v1b61

    Begin block 0x1b66
    prev=[0x1b4c], succ=[]
    =================================
    0x1b66: v1b66(0x0) = CONST 
    0x1b69: REVERT v1b66(0x0), v1b66(0x0)

    Begin block 0x1b6a
    prev=[0x1b4c], succ=[0x2cc4b]
    =================================
    0x1b6b: v1b6b(0x1) = CONST 
    0x1b6e: v1b6e = SLOAD v1b6b(0x1)
    0x1b6f: v1b6f(0x0) = CONST 
    0x1b72: v1b72 = SLOAD v1b6f(0x0)
    0x1b73: v1b73(0x1) = CONST 
    0x1b75: v1b75(0xa0) = CONST 
    0x1b77: v1b77(0x2) = CONST 
    0x1b79: v1b79(0x10000000000000000000000000000000000000000) = EXP v1b77(0x2), v1b75(0xa0)
    0x1b7a: v1b7a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b79(0x10000000000000000000000000000000000000000), v1b73(0x1)
    0x1b7d: v1b7d = AND v1b6e, v1b7a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b7e: v1b7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b93: v1b93(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1b7e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b96: v1b96 = AND v1b93(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1b72
    0x1b97: v1b97 = OR v1b96, v1b7d
    0x1b9b: SSTORE v1b6f(0x0), v1b97
    0x1b9d: v1b9d = AND v1b6e, v1b93(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x1ba0: SSTORE v1b6b(0x1), v1b9d
    0x1ba1: v1ba1 = AND v1b7a(0xffffffffffffffffffffffffffffffffffffffff), v1b97
    0x1ba2: v1ba2(0x624adc4c72536289dd9d5439ccdeccd8923cb9af95fb626b21935447c77b8407) = CONST 
    0x1bc3: v1bc3(0x40) = CONST 
    0x1bc5: v1bc5 = MLOAD v1bc3(0x40)
    0x1bc6: v1bc6(0x40) = CONST 
    0x1bc8: v1bc8 = MLOAD v1bc6(0x40)
    0x1bcb: v1bcb = SUB v1bc5, v1bc8
    0x1bcd: LOG2 v1bc8, v1bcb, v1ba2(0x624adc4c72536289dd9d5439ccdeccd8923cb9af95fb626b21935447c77b8407), v1ba1
    0x1bcf: v1bcf(0x1) = CONST 
    0x1bd2: JUMP v768(0x2cc4b)

    Begin block 0x2cc4b
    prev=[0x1b6a], succ=[]
    =================================
    0x2cc4c: v2cc4c(0x40) = CONST 
    0x2cc4e: v2cc4e = MLOAD v2cc4c(0x40)
    0x2cc50: v2cc50 = ISZERO v1bcf(0x1)
    0x2cc51: v2cc51 = ISZERO v2cc50
    0x2cc53: MSTORE v2cc4e, v2cc51
    0x2cc54: v2cc54(0x20) = CONST 
    0x2cc56: v2cc56 = ADD v2cc54(0x20), v2cc4e
    0x2cc57: v2cc57(0x40) = CONST 
    0x2cc59: v2cc59 = MLOAD v2cc57(0x40)
    0x2cc5c: v2cc5c = SUB v2cc56, v2cc59
    0x2cc5e: RETURN v2cc59, v2cc5c

}

function phase1AccountTokensMax()() public {
    Begin block 0x76f
    prev=[], succ=[0x776, 0x77a]
    =================================
    0x770: v770 = CALLVALUE 
    0x771: v771 = ISZERO v770
    0x772: v772(0x77a) = CONST 
    0x775: JUMPI v772(0x77a), v771

    Begin block 0x776
    prev=[0x76f], succ=[]
    =================================
    0x776: v776(0x0) = CONST 
    0x779: REVERT v776(0x0), v776(0x0)

    Begin block 0x77a
    prev=[0x76f], succ=[0x1bd3]
    =================================
    0x77b: v77b(0x2cc7e) = CONST 
    0x77e: v77e(0x1bd3) = CONST 
    0x781: JUMP v77e(0x1bd3)

    Begin block 0x1bd3
    prev=[0x77a], succ=[0x2cc7e]
    =================================
    0x1bd4: v1bd4(0x7) = CONST 
    0x1bd6: v1bd6 = SLOAD v1bd4(0x7)
    0x1bd8: JUMP v77b(0x2cc7e)

    Begin block 0x2cc7e
    prev=[0x1bd3], succ=[]
    =================================
    0x2cc7f: v2cc7f(0x40) = CONST 
    0x2cc81: v2cc81 = MLOAD v2cc7f(0x40)
    0x2cc84: MSTORE v2cc81, v1bd6
    0x2cc85: v2cc85(0x20) = CONST 
    0x2cc87: v2cc87 = ADD v2cc85(0x20), v2cc81
    0x2cc88: v2cc88(0x40) = CONST 
    0x2cc8a: v2cc8a = MLOAD v2cc88(0x40)
    0x2cc8d: v2cc8d = SUB v2cc87, v2cc8a
    0x2cc8f: RETURN v2cc8a, v2cc8d

}

function TOKENS_PER_KETHER()() public {
    Begin block 0x782
    prev=[], succ=[0x789, 0x78d]
    =================================
    0x783: v783 = CALLVALUE 
    0x784: v784 = ISZERO v783
    0x785: v785(0x78d) = CONST 
    0x788: JUMPI v785(0x78d), v784

    Begin block 0x789
    prev=[0x782], succ=[]
    =================================
    0x789: v789(0x0) = CONST 
    0x78c: REVERT v789(0x0), v789(0x0)

    Begin block 0x78d
    prev=[0x782], succ=[0x1bd9]
    =================================
    0x78e: v78e(0x2ccaf) = CONST 
    0x791: v791(0x1bd9) = CONST 
    0x794: JUMP v791(0x1bd9)

    Begin block 0x1bd9
    prev=[0x78d], succ=[0x2ccaf]
    =================================
    0x1bda: v1bda(0x36ee80) = CONST 
    0x1bdf: JUMP v78e(0x2ccaf)

    Begin block 0x2ccaf
    prev=[0x1bd9], succ=[]
    =================================
    0x2ccb0: v2ccb0(0x40) = CONST 
    0x2ccb2: v2ccb2 = MLOAD v2ccb0(0x40)
    0x2ccb5: MSTORE v2ccb2, v1bda(0x36ee80)
    0x2ccb6: v2ccb6(0x20) = CONST 
    0x2ccb8: v2ccb8 = ADD v2ccb6(0x20), v2ccb2
    0x2ccb9: v2ccb9(0x40) = CONST 
    0x2ccbb: v2ccbb = MLOAD v2ccb9(0x40)
    0x2ccbe: v2ccbe = SUB v2ccb8, v2ccbb
    0x2ccc0: RETURN v2ccbb, v2ccbe

}

function TOKENS_FUTURE()() public {
    Begin block 0x795
    prev=[], succ=[0x79c, 0x7a0]
    =================================
    0x796: v796 = CALLVALUE 
    0x797: v797 = ISZERO v796
    0x798: v798(0x7a0) = CONST 
    0x79b: JUMPI v798(0x7a0), v797

    Begin block 0x79c
    prev=[0x795], succ=[]
    =================================
    0x79c: v79c(0x0) = CONST 
    0x79f: REVERT v79c(0x0), v79c(0x0)

    Begin block 0x7a0
    prev=[0x795], succ=[0x1be0]
    =================================
    0x7a1: v7a1(0x2cce0) = CONST 
    0x7a4: v7a4(0x1be0) = CONST 
    0x7a7: JUMP v7a4(0x1be0)

    Begin block 0x1be0
    prev=[0x7a0], succ=[0x2cce0]
    =================================
    0x1be1: v1be1(0x71bff83fbcdcd385e40000) = CONST 
    0x1bee: JUMP v7a1(0x2cce0)

    Begin block 0x2cce0
    prev=[0x1be0], succ=[]
    =================================
    0x2cce1: v2cce1(0x40) = CONST 
    0x2cce3: v2cce3 = MLOAD v2cce1(0x40)
    0x2cce6: MSTORE v2cce3, v1be1(0x71bff83fbcdcd385e40000)
    0x2cce7: v2cce7(0x20) = CONST 
    0x2cce9: v2cce9 = ADD v2cce7(0x20), v2cce3
    0x2ccea: v2ccea(0x40) = CONST 
    0x2ccec: v2ccec = MLOAD v2ccea(0x40)
    0x2ccef: v2ccef = SUB v2cce9, v2ccec
    0x2ccf1: RETURN v2ccec, v2ccef

}

function adminAddress()() public {
    Begin block 0x7a8
    prev=[], succ=[0x7af, 0x7b3]
    =================================
    0x7a9: v7a9 = CALLVALUE 
    0x7aa: v7aa = ISZERO v7a9
    0x7ab: v7ab(0x7b3) = CONST 
    0x7ae: JUMPI v7ab(0x7b3), v7aa

    Begin block 0x7af
    prev=[0x7a8], succ=[]
    =================================
    0x7af: v7af(0x0) = CONST 
    0x7b2: REVERT v7af(0x0), v7af(0x0)

    Begin block 0x7b3
    prev=[0x7a8], succ=[0x1bef]
    =================================
    0x7b4: v7b4(0x2cd11) = CONST 
    0x7b7: v7b7(0x1bef) = CONST 
    0x7ba: JUMP v7b7(0x1bef)

    Begin block 0x1bef
    prev=[0x7b3], succ=[0x2cd11]
    =================================
    0x1bf0: v1bf0(0x3) = CONST 
    0x1bf2: v1bf2 = SLOAD v1bf0(0x3)
    0x1bf3: v1bf3(0x1) = CONST 
    0x1bf5: v1bf5(0xa0) = CONST 
    0x1bf7: v1bf7(0x2) = CONST 
    0x1bf9: v1bf9(0x10000000000000000000000000000000000000000) = EXP v1bf7(0x2), v1bf5(0xa0)
    0x1bfa: v1bfa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bf9(0x10000000000000000000000000000000000000000), v1bf3(0x1)
    0x1bfb: v1bfb = AND v1bfa(0xffffffffffffffffffffffffffffffffffffffff), v1bf2
    0x1bfd: JUMP v7b4(0x2cd11)

    Begin block 0x2cd11
    prev=[0x1bef], succ=[]
    =================================
    0x2cd12: v2cd12(0x40) = CONST 
    0x2cd14: v2cd14 = MLOAD v2cd12(0x40)
    0x2cd15: v2cd15(0x1) = CONST 
    0x2cd17: v2cd17(0xa0) = CONST 
    0x2cd19: v2cd19(0x2) = CONST 
    0x2cd1b: v2cd1b(0x10000000000000000000000000000000000000000) = EXP v2cd19(0x2), v2cd17(0xa0)
    0x2cd1c: v2cd1c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2cd1b(0x10000000000000000000000000000000000000000), v2cd15(0x1)
    0x2cd1f: v2cd1f = AND v1bfb, v2cd1c(0xffffffffffffffffffffffffffffffffffffffff)
    0x2cd21: MSTORE v2cd14, v2cd1f
    0x2cd22: v2cd22(0x20) = CONST 
    0x2cd24: v2cd24 = ADD v2cd22(0x20), v2cd14
    0x2cd25: v2cd25(0x40) = CONST 
    0x2cd27: v2cd27 = MLOAD v2cd25(0x40)
    0x2cd2a: v2cd2a = SUB v2cd24, v2cd27
    0x2cd2c: RETURN v2cd27, v2cd2a

}

function 0x7bb(v7bbarg0) private {
    Begin block 0x7bb
    prev=[], succ=[0x7d6, 0x7e4]
    =================================
    0x7bc: v7bc(0xb) = CONST 
    0x7be: v7be = SLOAD v7bc(0xb)
    0x7bf: v7bf(0x0) = CONST 
    0x7c2: v7c2(0xc685fa11e01ec6f0000000) = CONST 
    0x7cf: v7cf = LT v7be, v7c2(0xc685fa11e01ec6f0000000)
    0x7d0: v7d0 = ISZERO v7cf
    0x7d2: v7d2(0x7e4) = CONST 
    0x7d5: JUMPI v7d2(0x7e4), v7d0

    Begin block 0x7d6
    prev=[0x7bb], succ=[0x7e4]
    =================================
    0x7d7: v7d7(0x3) = CONST 
    0x7d9: v7d9 = SLOAD v7d7(0x3)
    0x7da: v7da(0xa8) = CONST 
    0x7dc: v7dc(0x2) = CONST 
    0x7de: v7de(0x1000000000000000000000000000000000000000000) = EXP v7dc(0x2), v7da(0xa8)
    0x7e0: v7e0 = DIV v7d9, v7de(0x1000000000000000000000000000000000000000000)
    0x7e1: v7e1(0xff) = CONST 
    0x7e3: v7e3 = AND v7e1(0xff), v7e0
    0x64d0: v64d0(0x7e4) = CONST 
    0x64f0: JUMP v64d0(0x7e4)

    Begin block 0x7e4
    prev=[0x7bb, 0x7d6], succ=[0x7ea, 0x7f1]
    =================================
    0x7e4_0x0: v7e4_0 = PHI v7d0, v7e3
    0x7e5: v7e5 = ISZERO v7e4_0
    0x7e6: v7e6(0x7f1) = CONST 
    0x7e9: JUMPI v7e6(0x7f1), v7e5

    Begin block 0x7ea
    prev=[0x7e4], succ=[0x2cd4c]
    =================================
    0x7eb: v7eb(0x1) = CONST 
    0x7ed: v7ed(0x2cd4c) = CONST 
    0x7f0: JUMP v7ed(0x2cd4c)

    Begin block 0x2cd4c
    prev=[0x7ea], succ=[]
    =================================
    0x2cd4e: RETURNPRIVATE v7bbarg0, v7eb(0x1)

    Begin block 0x7f1
    prev=[0x7e4], succ=[0x7fc, 0x80a]
    =================================
    0x7f2: v7f2(0x5) = CONST 
    0x7f4: v7f4 = SLOAD v7f2(0x5)
    0x7f5: v7f5 = ISZERO v7f4
    0x7f7: v7f7 = ISZERO v7f5
    0x7f8: v7f8(0x80a) = CONST 
    0x7fb: JUMPI v7f8(0x80a), v7f7

    Begin block 0x7fc
    prev=[0x7f1], succ=[0x807]
    =================================
    0x7fd: v7fd(0x4) = CONST 
    0x7ff: v7ff = SLOAD v7fd(0x4)
    0x800: v800(0x807) = CONST 
    0x803: v803(0x81e) = CONST 
    0x806: v806_0 = CALLPRIVATE v803(0x81e), v800(0x807)

    Begin block 0x807
    prev=[0x7fc], succ=[0x80a]
    =================================
    0x808: v808 = LT v806_0, v7ff
    0x809: v809 = ISZERO v808
    0x6ed0: v6ed0(0x80a) = CONST 
    0x6ef0: JUMP v6ed0(0x80a)

    Begin block 0x80a
    prev=[0x7f1, 0x807], succ=[0x810, 0x817]
    =================================
    0x80a_0x0: v80a_0 = PHI v7f5, v809
    0x80b: v80b = ISZERO v80a_0
    0x80c: v80c(0x817) = CONST 
    0x80f: JUMPI v80c(0x817), v80b

    Begin block 0x810
    prev=[0x80a], succ=[0x2cd6e]
    =================================
    0x811: v811(0x1) = CONST 
    0x813: v813(0x2cd6e) = CONST 
    0x816: JUMP v813(0x2cd6e)

    Begin block 0x2cd6e
    prev=[0x810], succ=[]
    =================================
    0x2cd70: RETURNPRIVATE v7bbarg0, v811(0x1)

    Begin block 0x817
    prev=[0x80a], succ=[0x2ce7c]
    =================================
    0x819: v819(0x0) = CONST 
    0x78d0: v78d0(0x2ce7c) = CONST 
    0x78f0: JUMP v78d0(0x2ce7c)

    Begin block 0x2ce7c
    prev=[0x817], succ=[]
    =================================
    0x2ce7e: RETURNPRIVATE v7bbarg0, v819(0x0)

}

function 0x81e(v81earg0) private {
    Begin block 0x81e
    prev=[], succ=[]
    =================================
    0x81f: v81f = TIMESTAMP 
    0x821: RETURNPRIVATE v81earg0, v81f

}

function 0x822(v822arg0) private {
    Begin block 0x822
    prev=[], succ=[0x846, 0x84a]
    =================================
    0x823: v823(0x0) = CONST 
    0x826: v826(0x0) = CONST 
    0x829: v829(0x0) = CONST 
    0x82c: v82c(0x0) = CONST 
    0x82f: v82f(0x3) = CONST 
    0x831: v831(0x14) = CONST 
    0x834: v834 = SLOAD v82f(0x3)
    0x836: v836(0x100) = CONST 
    0x839: v839(0x10000000000000000000000000000000000000000) = EXP v836(0x100), v831(0x14)
    0x83b: v83b = DIV v834, v839(0x10000000000000000000000000000000000000000)
    0x83c: v83c(0xff) = CONST 
    0x83e: v83e = AND v83c(0xff), v83b
    0x83f: v83f = ISZERO v83e
    0x840: v840 = ISZERO v83f
    0x841: v841 = ISZERO v840
    0x842: v842(0x84a) = CONST 
    0x845: JUMPI v842(0x84a), v841

    Begin block 0x846
    prev=[0x822], succ=[]
    =================================
    0x846: v846(0x0) = CONST 
    0x849: REVERT v846(0x0), v846(0x0)

    Begin block 0x84a
    prev=[0x822], succ=[0x852]
    =================================
    0x84b: v84b(0x852) = CONST 
    0x84e: v84e(0x7bb) = CONST 
    0x851: v851_0 = CALLPRIVATE v84e(0x7bb), v84b(0x852)

    Begin block 0x852
    prev=[0x84a], succ=[0x85a, 0x86a]
    =================================
    0x853: v853 = ISZERO v851_0
    0x855: v855 = ISZERO v853
    0x856: v856(0x86a) = CONST 
    0x859: JUMPI v856(0x86a), v855

    Begin block 0x85a
    prev=[0x852], succ=[0x867]
    =================================
    0x85b: v85b(0x5a0ae8d0) = CONST 
    0x860: v860(0x867) = CONST 
    0x863: v863(0x81e) = CONST 
    0x866: v866_0 = CALLPRIVATE v863(0x81e), v860(0x867)

    Begin block 0x867
    prev=[0x85a], succ=[0x86a]
    =================================
    0x868: v868 = LT v866_0, v85b(0x5a0ae8d0)
    0x869: v869 = ISZERO v868
    0x82d0: v82d0(0x86a) = CONST 
    0x82f0: JUMP v82d0(0x86a)

    Begin block 0x86a
    prev=[0x852, 0x867], succ=[0x871, 0x875]
    =================================
    0x86a_0x0: v86a_0 = PHI v853, v869
    0x86b: v86b = ISZERO v86a_0
    0x86c: v86c = ISZERO v86b
    0x86d: v86d(0x875) = CONST 
    0x870: JUMPI v86d(0x875), v86c

    Begin block 0x871
    prev=[0x86a], succ=[]
    =================================
    0x871: v871(0x0) = CONST 
    0x874: REVERT v871(0x0), v871(0x0)

    Begin block 0x875
    prev=[0x86a], succ=[0x886, 0x88a]
    =================================
    0x876: v876(0x16345785d8a0000) = CONST 
    0x87f: v87f = CALLVALUE 
    0x880: v880 = LT v87f, v876(0x16345785d8a0000)
    0x881: v881 = ISZERO v880
    0x882: v882(0x88a) = CONST 
    0x885: JUMPI v882(0x88a), v881

    Begin block 0x886
    prev=[0x875], succ=[]
    =================================
    0x886: v886(0x0) = CONST 
    0x889: REVERT v886(0x0), v886(0x0)

    Begin block 0x88a
    prev=[0x875], succ=[0x89d, 0x8a1]
    =================================
    0x88b: v88b(0x21e19e0c9bab2400000) = CONST 
    0x896: v896 = CALLVALUE 
    0x897: v897 = GT v896, v88b(0x21e19e0c9bab2400000)
    0x898: v898 = ISZERO v897
    0x899: v899(0x8a1) = CONST 
    0x89c: JUMPI v899(0x8a1), v898

    Begin block 0x89d
    prev=[0x88a], succ=[]
    =================================
    0x89d: v89d(0x0) = CONST 
    0x8a0: REVERT v89d(0x0), v89d(0x0)

    Begin block 0x8a1
    prev=[0x88a], succ=[0x8b7, 0x8bb]
    =================================
    0x8a2: v8a2(0xb) = CONST 
    0x8a4: v8a4 = SLOAD v8a2(0xb)
    0x8a5: v8a5(0xc685fa11e01ec6f0000000) = CONST 
    0x8b2: v8b2 = LT v8a4, v8a5(0xc685fa11e01ec6f0000000)
    0x8b3: v8b3(0x8bb) = CONST 
    0x8b6: JUMPI v8b3(0x8bb), v8b2

    Begin block 0x8b7
    prev=[0x8a1], succ=[]
    =================================
    0x8b7: v8b7(0x0) = CONST 
    0x8ba: REVERT v8b7(0x0), v8b7(0x0)

    Begin block 0x8bb
    prev=[0x8a1], succ=[0x8e0, 0x8e4]
    =================================
    0x8bc: v8bc(0x1) = CONST 
    0x8be: v8be(0xa0) = CONST 
    0x8c0: v8c0(0x2) = CONST 
    0x8c2: v8c2(0x10000000000000000000000000000000000000000) = EXP v8c0(0x2), v8be(0xa0)
    0x8c3: v8c3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c2(0x10000000000000000000000000000000000000000), v8bc(0x1)
    0x8c4: v8c4 = CALLER 
    0x8c5: v8c5 = AND v8c4, v8c3(0xffffffffffffffffffffffffffffffffffffffff)
    0x8c6: v8c6(0x0) = CONST 
    0x8ca: MSTORE v8c6(0x0), v8c5
    0x8cb: v8cb(0xe) = CONST 
    0x8cd: v8cd(0x20) = CONST 
    0x8cf: MSTORE v8cd(0x20), v8cb(0xe)
    0x8d0: v8d0(0x40) = CONST 
    0x8d3: v8d3 = SHA3 v8c6(0x0), v8d0(0x40)
    0x8d4: v8d4 = SLOAD v8d3
    0x8d5: v8d5(0xff) = CONST 
    0x8d7: v8d7 = AND v8d5(0xff), v8d4
    0x8db: v8db = GT v8d7, v8c6(0x0)
    0x8dc: v8dc(0x8e4) = CONST 
    0x8df: JUMPI v8dc(0x8e4), v8db

    Begin block 0x8e0
    prev=[0x8bb], succ=[]
    =================================
    0x8e0: v8e0(0x0) = CONST 
    0x8e3: REVERT v8e0(0x0), v8e0(0x0)

    Begin block 0x8e4
    prev=[0x8bb], succ=[0x903]
    =================================
    0x8e5: v8e5(0xb) = CONST 
    0x8e7: v8e7 = SLOAD v8e5(0xb)
    0x8e8: v8e8(0x903) = CONST 
    0x8ec: v8ec(0xc685fa11e01ec6f0000000) = CONST 
    0x8f9: v8f9(0xffffffff) = CONST 
    0x8fe: v8fe(0x1bfe) = CONST 
    0x901: v901(0x1bfe) = AND v8fe(0x1bfe), v8f9(0xffffffff)
    0x902: v902_0 = CALLPRIVATE v901(0x1bfe), v8e7, v8ec(0xc685fa11e01ec6f0000000), v8e8(0x903)

    Begin block 0x903
    prev=[0x8e4], succ=[0x912]
    =================================
    0x906: v906(0x5a0c3a50) = CONST 
    0x90b: v90b(0x912) = CONST 
    0x90e: v90e(0x81e) = CONST 
    0x911: v911_0 = CALLPRIVATE v90e(0x81e), v90b(0x912)

    Begin block 0x912
    prev=[0x903], succ=[0x919, 0x9bf]
    =================================
    0x913: v913 = LT v911_0, v906(0x5a0c3a50)
    0x914: v914 = ISZERO v913
    0x915: v915(0x9bf) = CONST 
    0x918: JUMPI v915(0x9bf), v914

    Begin block 0x919
    prev=[0x912], succ=[0x924, 0x928]
    =================================
    0x919: v919(0x1) = CONST 
    0x91b: v91b(0xff) = CONST 
    0x91e: v91e = AND v8d7, v91b(0xff)
    0x91f: v91f = EQ v91e, v919(0x1)
    0x920: v920(0x928) = CONST 
    0x923: JUMPI v920(0x928), v91f

    Begin block 0x924
    prev=[0x919], succ=[]
    =================================
    0x924: v924(0x0) = CONST 
    0x927: REVERT v924(0x0), v924(0x0)

    Begin block 0x928
    prev=[0x919], succ=[0x97d, 0x981]
    =================================
    0x929: v929(0x9) = CONST 
    0x92b: v92b = SLOAD v929(0x9)
    0x92c: v92c(0x1) = CONST 
    0x92e: v92e(0xa0) = CONST 
    0x930: v930(0x2) = CONST 
    0x932: v932(0x10000000000000000000000000000000000000000) = EXP v930(0x2), v92e(0xa0)
    0x933: v933(0xffffffffffffffffffffffffffffffffffffffff) = SUB v932(0x10000000000000000000000000000000000000000), v92c(0x1)
    0x934: v934 = AND v933(0xffffffffffffffffffffffffffffffffffffffff), v92b
    0x935: v935(0x70a08231) = CONST 
    0x93a: v93a = CALLER 
    0x93b: v93b(0x0) = CONST 
    0x93d: v93d(0x40) = CONST 
    0x93f: v93f = MLOAD v93d(0x40)
    0x940: v940(0x20) = CONST 
    0x942: v942 = ADD v940(0x20), v93f
    0x943: MSTORE v942, v93b(0x0)
    0x944: v944(0x40) = CONST 
    0x946: v946 = MLOAD v944(0x40)
    0x947: v947(0xe0) = CONST 
    0x949: v949(0x2) = CONST 
    0x94b: v94b(0x100000000000000000000000000000000000000000000000000000000) = EXP v949(0x2), v947(0xe0)
    0x94c: v94c(0xffffffff) = CONST 
    0x952: v952(0x70a08231) = AND v935(0x70a08231), v94c(0xffffffff)
    0x953: v953(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v952(0x70a08231), v94b(0x100000000000000000000000000000000000000000000000000000000)
    0x955: MSTORE v946, v953(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x956: v956(0x1) = CONST 
    0x958: v958(0xa0) = CONST 
    0x95a: v95a(0x2) = CONST 
    0x95c: v95c(0x10000000000000000000000000000000000000000) = EXP v95a(0x2), v958(0xa0)
    0x95d: v95d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v95c(0x10000000000000000000000000000000000000000), v956(0x1)
    0x960: v960 = AND v93a, v95d(0xffffffffffffffffffffffffffffffffffffffff)
    0x961: v961(0x4) = CONST 
    0x964: v964 = ADD v946, v961(0x4)
    0x965: MSTORE v964, v960
    0x966: v966(0x24) = CONST 
    0x968: v968 = ADD v966(0x24), v946
    0x969: v969(0x20) = CONST 
    0x96b: v96b(0x40) = CONST 
    0x96d: v96d = MLOAD v96b(0x40)
    0x970: v970 = SUB v968, v96d
    0x972: v972(0x0) = CONST 
    0x976: v976 = EXTCODESIZE v934
    0x977: v977 = ISZERO v976
    0x978: v978 = ISZERO v977
    0x979: v979(0x981) = CONST 
    0x97c: JUMPI v979(0x981), v978

    Begin block 0x97d
    prev=[0x928], succ=[]
    =================================
    0x97d: v97d(0x0) = CONST 
    0x980: REVERT v97d(0x0), v97d(0x0)

    Begin block 0x981
    prev=[0x928], succ=[0x98e, 0x992]
    =================================
    0x982: v982(0x2c6) = CONST 
    0x985: v985 = GAS 
    0x986: v986 = SUB v985, v982(0x2c6)
    0x987: v987 = CALL v986, v934, v972(0x0), v96d, v970, v96d, v969(0x20)
    0x988: v988 = ISZERO v987
    0x989: v989 = ISZERO v988
    0x98a: v98a(0x992) = CONST 
    0x98d: JUMPI v98a(0x992), v989

    Begin block 0x98e
    prev=[0x981], succ=[]
    =================================
    0x98e: v98e(0x0) = CONST 
    0x991: REVERT v98e(0x0), v98e(0x0)

    Begin block 0x992
    prev=[0x981], succ=[0x9b1]
    =================================
    0x996: v996(0x40) = CONST 
    0x998: v998 = MLOAD v996(0x40)
    0x99a: v99a = MLOAD v998
    0x99b: v99b(0x7) = CONST 
    0x99d: v99d = SLOAD v99b(0x7)
    0x9a1: v9a1(0x9b1) = CONST 
    0x9a7: v9a7(0xffffffff) = CONST 
    0x9ac: v9ac(0x1bfe) = CONST 
    0x9af: v9af(0x1bfe) = AND v9ac(0x1bfe), v9a7(0xffffffff)
    0x9b0: v9b0_0 = CALLPRIVATE v9af(0x1bfe), v99a, v99d, v9a1(0x9b1)

    Begin block 0x9b1
    prev=[0x992], succ=[0x9bc, 0x9bf]
    =================================
    0x9b6: v9b6 = LT v9b0_0, v902_0
    0x9b7: v9b7 = ISZERO v9b6
    0x9b8: v9b8(0x9bf) = CONST 
    0x9bb: JUMPI v9b8(0x9bf), v9b7

    Begin block 0x9bc
    prev=[0x9b1], succ=[0x9bf]
    =================================
    0x8cd0: v8cd0(0x9bf) = CONST 
    0x8cf0: JUMP v8cd0(0x9bf)

    Begin block 0x9bf
    prev=[0x912, 0x9b1, 0x9bc], succ=[0x9c8, 0x9cc]
    =================================
    0x9bf_0x5: v9bf_5 = PHI v902_0, v9b0_0
    0x9c0: v9c0(0x0) = CONST 
    0x9c3: v9c3 = GT v9bf_5, v9c0(0x0)
    0x9c4: v9c4(0x9cc) = CONST 
    0x9c7: JUMPI v9c4(0x9cc), v9c3

    Begin block 0x9c8
    prev=[0x9bf], succ=[]
    =================================
    0x9c8: v9c8(0x0) = CONST 
    0x9cb: REVERT v9c8(0x0), v9c8(0x0)

    Begin block 0x9cc
    prev=[0x9bf], succ=[0x2cd90]
    =================================
    0x9cd: v9cd(0x6) = CONST 
    0x9cf: v9cf = SLOAD v9cd(0x6)
    0x9d0: v9d0(0x9f4) = CONST 
    0x9d4: v9d4(0x3e8) = CONST 
    0x9d8: v9d8(0x2cd90) = CONST 
    0x9dc: v9dc = CALLVALUE 
    0x9de: v9de(0xffffffff) = CONST 
    0x9e3: v9e3(0x1c10) = CONST 
    0x9e6: v9e6(0x1c10) = AND v9e3(0x1c10), v9de(0xffffffff)
    0x9e7: v9e7_0 = CALLPRIVATE v9e6(0x1c10), v9cf, v9dc, v9d8(0x2cd90)

    Begin block 0x2cd90
    prev=[0x9cc], succ=[0x9f4]
    =================================
    0x2cd92: v2cd92(0xffffffff) = CONST 
    0x2cd97: v2cd97(0x1c3b) = CONST 
    0x2cd9a: v2cd9a(0x1c3b) = AND v2cd97(0x1c3b), v2cd92(0xffffffff)
    0x2cd9b: v2cd9b_0 = CALLPRIVATE v2cd9a(0x1c3b), v9d4(0x3e8), v9e7_0, v9d0(0x9f4)

    Begin block 0x9f4
    prev=[0x2cd90], succ=[0x9ff, 0xa03]
    =================================
    0x9f7: v9f7(0x0) = CONST 
    0x9fa: v9fa = GT v2cd9b_0, v9f7(0x0)
    0x9fb: v9fb(0xa03) = CONST 
    0x9fe: JUMPI v9fb(0xa03), v9fa

    Begin block 0x9ff
    prev=[0x9f4], succ=[]
    =================================
    0x9ff: v9ff(0x0) = CONST 
    0xa02: REVERT v9ff(0x0), v9ff(0x0)

    Begin block 0xa03
    prev=[0x9f4], succ=[0xa12, 0xa42]
    =================================
    0xa03_0x5: va03_5 = PHI v902_0, v9b0_0
    0xa05: va05 = CALLVALUE 
    0xa08: va08(0x0) = CONST 
    0xa0c: va0c = GT v2cd9b_0, va03_5
    0xa0d: va0d = ISZERO va0c
    0xa0e: va0e(0xa42) = CONST 
    0xa11: JUMPI va0e(0xa42), va0d

    Begin block 0xa12
    prev=[0xa03], succ=[0x2cdbb]
    =================================
    0xa12: va12(0x6) = CONST 
    0xa12_0x5: va12_5 = PHI v902_0, v9b0_0
    0xa14: va14 = SLOAD va12(0x6)
    0xa18: va18(0xa2d) = CONST 
    0xa1c: va1c(0x2cdbb) = CONST 
    0xa20: va20(0x3e8) = CONST 
    0xa23: va23(0xffffffff) = CONST 
    0xa28: va28(0x1c10) = CONST 
    0xa2b: va2b(0x1c10) = AND va28(0x1c10), va23(0xffffffff)
    0xa2c: va2c_0 = CALLPRIVATE va2b(0x1c10), va20(0x3e8), va12_5, va1c(0x2cdbb)

    Begin block 0x2cdbb
    prev=[0xa12], succ=[0xa2d]
    =================================
    0x2cdbd: v2cdbd(0xffffffff) = CONST 
    0x2cdc2: v2cdc2(0x1c3b) = CONST 
    0x2cdc5: v2cdc5(0x1c3b) = AND v2cdc2(0x1c3b), v2cdbd(0xffffffff)
    0x2cdc6: v2cdc6_0 = CALLPRIVATE v2cdc5(0x1c3b), va14, va2c_0, va18(0xa2d)

    Begin block 0xa2d
    prev=[0x2cdbb], succ=[0xa3f]
    =================================
    0xa30: va30(0xa3f) = CONST 
    0xa33: va33 = CALLVALUE 
    0xa35: va35(0xffffffff) = CONST 
    0xa3a: va3a(0x1bfe) = CONST 
    0xa3d: va3d(0x1bfe) = AND va3a(0x1bfe), va35(0xffffffff)
    0xa3e: va3e_0 = CALLPRIVATE va3d(0x1bfe), v2cdc6_0, va33, va30(0xa3f)

    Begin block 0xa3f
    prev=[0xa2d], succ=[0xa42]
    =================================
    0x96d0: v96d0(0xa42) = CONST 
    0x96f0: JUMP v96d0(0xa42)

    Begin block 0xa42
    prev=[0xa03, 0xa3f], succ=[0xa55]
    =================================
    0xa42_0x2: va42_2 = PHI v902_0, v9b0_0, v2cd9b_0
    0xa43: va43(0xb) = CONST 
    0xa45: va45 = SLOAD va43(0xb)
    0xa46: va46(0xa55) = CONST 
    0xa4b: va4b(0xffffffff) = CONST 
    0xa50: va50(0x1c52) = CONST 
    0xa53: va53(0x1c52) = AND va50(0x1c52), va4b(0xffffffff)
    0xa54: va54_0 = CALLPRIVATE va53(0x1c52), va42_2, va45, va46(0xa55)

    Begin block 0xa55
    prev=[0xa42], succ=[0xab3, 0xab7]
    =================================
    0xa55_0x3: va55_3 = PHI v902_0, v9b0_0, v2cd9b_0
    0xa56: va56(0xb) = CONST 
    0xa58: SSTORE va56(0xb), va54_0
    0xa59: va59(0x9) = CONST 
    0xa5b: va5b = SLOAD va59(0x9)
    0xa5c: va5c(0x1) = CONST 
    0xa5e: va5e(0xa0) = CONST 
    0xa60: va60(0x2) = CONST 
    0xa62: va62(0x10000000000000000000000000000000000000000) = EXP va60(0x2), va5e(0xa0)
    0xa63: va63(0xffffffffffffffffffffffffffffffffffffffff) = SUB va62(0x10000000000000000000000000000000000000000), va5c(0x1)
    0xa64: va64 = AND va63(0xffffffffffffffffffffffffffffffffffffffff), va5b
    0xa65: va65(0xa9059cbb) = CONST 
    0xa6a: va6a = CALLER 
    0xa6c: va6c(0x0) = CONST 
    0xa6e: va6e(0x40) = CONST 
    0xa70: va70 = MLOAD va6e(0x40)
    0xa71: va71(0x20) = CONST 
    0xa73: va73 = ADD va71(0x20), va70
    0xa74: MSTORE va73, va6c(0x0)
    0xa75: va75(0x40) = CONST 
    0xa77: va77 = MLOAD va75(0x40)
    0xa78: va78(0xe0) = CONST 
    0xa7a: va7a(0x2) = CONST 
    0xa7c: va7c(0x100000000000000000000000000000000000000000000000000000000) = EXP va7a(0x2), va78(0xe0)
    0xa7d: va7d(0xffffffff) = CONST 
    0xa83: va83(0xa9059cbb) = AND va65(0xa9059cbb), va7d(0xffffffff)
    0xa84: va84(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL va83(0xa9059cbb), va7c(0x100000000000000000000000000000000000000000000000000000000)
    0xa86: MSTORE va77, va84(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xa87: va87(0x1) = CONST 
    0xa89: va89(0xa0) = CONST 
    0xa8b: va8b(0x2) = CONST 
    0xa8d: va8d(0x10000000000000000000000000000000000000000) = EXP va8b(0x2), va89(0xa0)
    0xa8e: va8e(0xffffffffffffffffffffffffffffffffffffffff) = SUB va8d(0x10000000000000000000000000000000000000000), va87(0x1)
    0xa91: va91 = AND va6a, va8e(0xffffffffffffffffffffffffffffffffffffffff)
    0xa92: va92(0x4) = CONST 
    0xa95: va95 = ADD va77, va92(0x4)
    0xa96: MSTORE va95, va91
    0xa97: va97(0x24) = CONST 
    0xa9a: va9a = ADD va77, va97(0x24)
    0xa9b: MSTORE va9a, va55_3
    0xa9c: va9c(0x44) = CONST 
    0xa9e: va9e = ADD va9c(0x44), va77
    0xa9f: va9f(0x20) = CONST 
    0xaa1: vaa1(0x40) = CONST 
    0xaa3: vaa3 = MLOAD vaa1(0x40)
    0xaa6: vaa6 = SUB va9e, vaa3
    0xaa8: vaa8(0x0) = CONST 
    0xaac: vaac = EXTCODESIZE va64
    0xaad: vaad = ISZERO vaac
    0xaae: vaae = ISZERO vaad
    0xaaf: vaaf(0xab7) = CONST 
    0xab2: JUMPI vaaf(0xab7), vaae

    Begin block 0xab3
    prev=[0xa55], succ=[]
    =================================
    0xab3: vab3(0x0) = CONST 
    0xab6: REVERT vab3(0x0), vab3(0x0)

    Begin block 0xab7
    prev=[0xa55], succ=[0xac4, 0xac8]
    =================================
    0xab8: vab8(0x2c6) = CONST 
    0xabb: vabb = GAS 
    0xabc: vabc = SUB vabb, vab8(0x2c6)
    0xabd: vabd = CALL vabc, va64, vaa8(0x0), vaa3, vaa6, vaa3, va9f(0x20)
    0xabe: vabe = ISZERO vabd
    0xabf: vabf = ISZERO vabe
    0xac0: vac0(0xac8) = CONST 
    0xac3: JUMPI vac0(0xac8), vabf

    Begin block 0xac4
    prev=[0xab7], succ=[]
    =================================
    0xac4: vac4(0x0) = CONST 
    0xac7: REVERT vac4(0x0), vac4(0x0)

    Begin block 0xac8
    prev=[0xab7], succ=[0xad9, 0xadd]
    =================================
    0xacc: vacc(0x40) = CONST 
    0xace: vace = MLOAD vacc(0x40)
    0xad0: vad0 = MLOAD vace
    0xad3: vad3 = ISZERO vad0
    0xad4: vad4 = ISZERO vad3
    0xad5: vad5(0xadd) = CONST 
    0xad8: JUMPI vad5(0xadd), vad4

    Begin block 0xad9
    prev=[0xac8], succ=[]
    =================================
    0xad9: vad9(0x0) = CONST 
    0xadc: REVERT vad9(0x0), vad9(0x0)

    Begin block 0xadd
    prev=[0xac8], succ=[0xae7, 0xb17]
    =================================
    0xadd_0x0: vadd_0 = PHI va08(0x0), va3e_0
    0xade: vade(0x0) = CONST 
    0xae1: vae1 = GT vadd_0, vade(0x0)
    0xae2: vae2 = ISZERO vae1
    0xae3: vae3(0xb17) = CONST 
    0xae6: JUMPI vae3(0xb17), vae2

    Begin block 0xae7
    prev=[0xadd], succ=[0xb13, 0xb17]
    =================================
    0xae7: vae7(0x1) = CONST 
    0xae7_0x0: vae7_0 = PHI va08(0x0), va3e_0
    0xae9: vae9(0xa0) = CONST 
    0xaeb: vaeb(0x2) = CONST 
    0xaed: vaed(0x10000000000000000000000000000000000000000) = EXP vaeb(0x2), vae9(0xa0)
    0xaee: vaee(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaed(0x10000000000000000000000000000000000000000), vae7(0x1)
    0xaef: vaef = CALLER 
    0xaf0: vaf0 = AND vaef, vaee(0xffffffffffffffffffffffffffffffffffffffff)
    0xaf2: vaf2 = ISZERO vae7_0
    0xaf3: vaf3(0x8fc) = CONST 
    0xaf6: vaf6 = MUL vaf3(0x8fc), vaf2
    0xaf8: vaf8(0x40) = CONST 
    0xafa: vafa = MLOAD vaf8(0x40)
    0xafb: vafb(0x0) = CONST 
    0xafd: vafd(0x40) = CONST 
    0xaff: vaff = MLOAD vafd(0x40)
    0xb02: vb02 = SUB vafa, vaff
    0xb07: vb07 = CALL vaf6, vaf0, vae7_0, vaff, vb02, vaff, vafb(0x0)
    0xb0d: vb0d = ISZERO vb07
    0xb0e: vb0e = ISZERO vb0d
    0xb0f: vb0f(0xb17) = CONST 
    0xb12: JUMPI vb0f(0xb17), vb0e

    Begin block 0xb13
    prev=[0xae7], succ=[]
    =================================
    0xb13: vb13(0x0) = CONST 
    0xb16: REVERT vb13(0x0), vb13(0x0)

    Begin block 0xb17
    prev=[0xadd, 0xae7], succ=[0xb36]
    =================================
    0xb17_0x0: vb17_0 = PHI va08(0x0), va3e_0
    0xb18: vb18(0x8) = CONST 
    0xb1a: vb1a = SLOAD vb18(0x8)
    0xb1b: vb1b(0x1) = CONST 
    0xb1d: vb1d(0xa0) = CONST 
    0xb1f: vb1f(0x2) = CONST 
    0xb21: vb21(0x10000000000000000000000000000000000000000) = EXP vb1f(0x2), vb1d(0xa0)
    0xb22: vb22(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb21(0x10000000000000000000000000000000000000000), vb1b(0x1)
    0xb23: vb23 = AND vb22(0xffffffffffffffffffffffffffffffffffffffff), vb1a
    0xb24: vb24(0x8fc) = CONST 
    0xb27: vb27(0xb36) = CONST 
    0xb2a: vb2a = CALLVALUE 
    0xb2c: vb2c(0xffffffff) = CONST 
    0xb31: vb31(0x1bfe) = CONST 
    0xb34: vb34(0x1bfe) = AND vb31(0x1bfe), vb2c(0xffffffff)
    0xb35: vb35_0 = CALLPRIVATE vb34(0x1bfe), vb17_0, vb2a, vb27(0xb36)

    Begin block 0xb36
    prev=[0xb17], succ=[0xb57, 0xb5b]
    =================================
    0xb39: vb39 = ISZERO vb35_0
    0xb3a: vb3a = MUL vb39, vb24(0x8fc)
    0xb3c: vb3c(0x40) = CONST 
    0xb3e: vb3e = MLOAD vb3c(0x40)
    0xb3f: vb3f(0x0) = CONST 
    0xb41: vb41(0x40) = CONST 
    0xb43: vb43 = MLOAD vb41(0x40)
    0xb46: vb46 = SUB vb3e, vb43
    0xb4b: vb4b = CALL vb3a, vb23, vb35_0, vb43, vb46, vb43, vb3f(0x0)
    0xb51: vb51 = ISZERO vb4b
    0xb52: vb52 = ISZERO vb51
    0xb53: vb53(0xb5b) = CONST 
    0xb56: JUMPI vb53(0xb5b), vb52

    Begin block 0xb57
    prev=[0xb36], succ=[]
    =================================
    0xb57: vb57(0x0) = CONST 
    0xb5a: REVERT vb57(0x0), vb57(0x0)

    Begin block 0xb5b
    prev=[0xb36], succ=[0xbc4, 0xbcd]
    =================================
    0xb5b_0x1: vb5b_1 = PHI va05, v2cdc6_0
    0xb5b_0x2: vb5b_2 = PHI v902_0, v9b0_0, v2cd9b_0
    0xb5c: vb5c = CALLER 
    0xb5d: vb5d(0x1) = CONST 
    0xb5f: vb5f(0xa0) = CONST 
    0xb61: vb61(0x2) = CONST 
    0xb63: vb63(0x10000000000000000000000000000000000000000) = EXP vb61(0x2), vb5f(0xa0)
    0xb64: vb64(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb63(0x10000000000000000000000000000000000000000), vb5d(0x1)
    0xb65: vb65 = AND vb64(0xffffffffffffffffffffffffffffffffffffffff), vb5c
    0xb66: vb66(0xd1a0d5e3d583a0e92588799dd06e50fd78c07daf05f0cc06d7b848b1ca445f1) = CONST 
    0xb89: vb89(0xb) = CONST 
    0xb8b: vb8b = SLOAD vb89(0xb)
    0xb8c: vb8c(0x40) = CONST 
    0xb8e: vb8e = MLOAD vb8c(0x40)
    0xb92: MSTORE vb8e, vb5b_1
    0xb93: vb93(0x20) = CONST 
    0xb95: vb95 = ADD vb93(0x20), vb8e
    0xb98: MSTORE vb95, vb5b_2
    0xb99: vb99(0x20) = CONST 
    0xb9b: vb9b = ADD vb99(0x20), vb95
    0xb9e: MSTORE vb9b, vb8b
    0xb9f: vb9f(0x20) = CONST 
    0xba1: vba1 = ADD vb9f(0x20), vb9b
    0xba7: vba7(0x40) = CONST 
    0xba9: vba9 = MLOAD vba7(0x40)
    0xbac: vbac = SUB vba1, vba9
    0xbae: LOG2 vba9, vbac, vb66(0xd1a0d5e3d583a0e92588799dd06e50fd78c07daf05f0cc06d7b848b1ca445f1), vb65
    0xbaf: vbaf(0xb) = CONST 
    0xbb1: vbb1 = SLOAD vbaf(0xb)
    0xbb2: vbb2(0xc685fa11e01ec6f0000000) = CONST 
    0xbbe: vbbe = EQ vbb2(0xc685fa11e01ec6f0000000), vbb1
    0xbbf: vbbf = ISZERO vbbe
    0xbc0: vbc0(0xbcd) = CONST 
    0xbc3: JUMPI vbc0(0xbcd), vbbf

    Begin block 0xbc4
    prev=[0xb5b], succ=[0xbcb]
    =================================
    0xbc4: vbc4(0xbcb) = CONST 
    0xbc7: vbc7(0x1c61) = CONST 
    0xbca: vbca_0 = CALLPRIVATE vbc7(0x1c61), vbc4(0xbcb)

    Begin block 0xbcb
    prev=[0xbc4], succ=[0xbcd]
    =================================
    0xa0d0: va0d0(0xbcd) = CONST 
    0xa0f0: JUMP va0d0(0xbcd)

    Begin block 0xbcd
    prev=[0xb5b, 0xbcb], succ=[]
    =================================
    0xbce: vbce(0x1) = CONST 
    0xbda: RETURNPRIVATE v822arg0, vbce(0x1)

}

function 0xdfe(vdfearg0) private {
    Begin block 0xdfe
    prev=[], succ=[0xe0a]
    =================================
    0xdff: vdff(0x0) = CONST 
    0xe02: ve02(0xe0a) = CONST 
    0xe05: ve05 = CALLER 
    0xe06: ve06(0x1cd2) = CONST 
    0xe09: ve09_0 = CALLPRIVATE ve06(0x1cd2), ve05, ve02(0xe0a)

    Begin block 0xe0a
    prev=[0xdfe], succ=[0xe11, 0xe15]
    =================================
    0xe0b: ve0b = ISZERO ve09_0
    0xe0c: ve0c = ISZERO ve0b
    0xe0d: ve0d(0xe15) = CONST 
    0xe10: JUMPI ve0d(0xe15), ve0c

    Begin block 0xe11
    prev=[0xe0a], succ=[]
    =================================
    0xe11: ve11(0x0) = CONST 
    0xe14: REVERT ve11(0x0), ve11(0x0)

    Begin block 0xe15
    prev=[0xe0a], succ=[0xe29, 0xe2d]
    =================================
    0xe16: ve16(0x3) = CONST 
    0xe18: ve18 = SLOAD ve16(0x3)
    0xe19: ve19(0xa0) = CONST 
    0xe1b: ve1b(0x2) = CONST 
    0xe1d: ve1d(0x10000000000000000000000000000000000000000) = EXP ve1b(0x2), ve19(0xa0)
    0xe1f: ve1f = DIV ve18, ve1d(0x10000000000000000000000000000000000000000)
    0xe20: ve20(0xff) = CONST 
    0xe22: ve22 = AND ve20(0xff), ve1f
    0xe23: ve23 = ISZERO ve22
    0xe24: ve24 = ISZERO ve23
    0xe25: ve25(0xe2d) = CONST 
    0xe28: JUMPI ve25(0xe2d), ve24

    Begin block 0xe29
    prev=[0xe15], succ=[]
    =================================
    0xe29: ve29(0x0) = CONST 
    0xe2c: REVERT ve29(0x0), ve29(0x0)

    Begin block 0xe2d
    prev=[0xe15], succ=[0xe35]
    =================================
    0xe2e: ve2e(0xe35) = CONST 
    0xe31: ve31(0x81e) = CONST 
    0xe34: ve34_0 = CALLPRIVATE ve31(0x81e), ve2e(0xe35)

    Begin block 0xe35
    prev=[0xe2d], succ=[0xe44, 0xe9a]
    =================================
    0xe38: ve38(0x5a0ae8d0) = CONST 
    0xe3e: ve3e = GT ve34_0, ve38(0x5a0ae8d0)
    0xe3f: ve3f = ISZERO ve3e
    0xe40: ve40(0xe9a) = CONST 
    0xe43: JUMPI ve40(0xe9a), ve3f

    Begin block 0xe44
    prev=[0xe35], succ=[0xe52, 0xe6c]
    =================================
    0xe44: ve44(0x5a0ae8d0) = CONST 
    0xe49: ve49(0x5) = CONST 
    0xe4b: ve4b = SLOAD ve49(0x5)
    0xe4c: ve4c = LT ve4b, ve44(0x5a0ae8d0)
    0xe4d: ve4d = ISZERO ve4c
    0xe4e: ve4e(0xe6c) = CONST 
    0xe51: JUMPI ve4e(0xe6c), ve4d

    Begin block 0xe52
    prev=[0xe44], succ=[0xe65]
    =================================
    0xe52: ve52(0xe65) = CONST 
    0xe56: ve56(0x5a0ae8d0) = CONST 
    0xe5b: ve5b(0xffffffff) = CONST 
    0xe60: ve60(0x1bfe) = CONST 
    0xe63: ve63(0x1bfe) = AND ve60(0x1bfe), ve5b(0xffffffff)
    0xe64: ve64_0 = CALLPRIVATE ve63(0x1bfe), ve56(0x5a0ae8d0), ve34_0, ve52(0xe65)

    Begin block 0xe65
    prev=[0xe52], succ=[0xe83]
    =================================
    0xe68: ve68(0xe83) = CONST 
    0xe6b: JUMP ve68(0xe83)

    Begin block 0xe83
    prev=[0xe65, 0xe80], succ=[0xe96]
    =================================
    0xe83_0x0: ve83_0 = PHI ve7f_0, ve64_0
    0xe84: ve84(0x4) = CONST 
    0xe86: ve86 = SLOAD ve84(0x4)
    0xe87: ve87(0xe96) = CONST 
    0xe8c: ve8c(0xffffffff) = CONST 
    0xe91: ve91(0x1c52) = CONST 
    0xe94: ve94(0x1c52) = AND ve91(0x1c52), ve8c(0xffffffff)
    0xe95: ve95_0 = CALLPRIVATE ve94(0x1c52), ve83_0, ve86, ve87(0xe96)

    Begin block 0xe96
    prev=[0xe83], succ=[0xe9a]
    =================================
    0xe97: ve97(0x4) = CONST 
    0xe99: SSTORE ve97(0x4), ve95_0
    0xb4d0: vb4d0(0xe9a) = CONST 
    0xb4f0: JUMP vb4d0(0xe9a)

    Begin block 0xe9a
    prev=[0xe35, 0xe96], succ=[0x1d43]
    =================================
    0xe9b: ve9b(0x0) = CONST 
    0xe9d: ve9d(0x5) = CONST 
    0xe9f: SSTORE ve9d(0x5), ve9b(0x0)
    0xea0: vea0(0xea7) = CONST 
    0xea3: vea3(0x1d43) = CONST 
    0xea6: JUMP vea3(0x1d43)

    Begin block 0x1d43
    prev=[0xe9a], succ=[0x1d4c]
    =================================
    0x1d44: v1d44(0x1d4c) = CONST 
    0x1d47: v1d47 = CALLER 
    0x1d48: v1d48(0x1cd2) = CONST 
    0x1d4b: v1d4b_0 = CALLPRIVATE v1d48(0x1cd2), v1d47, v1d44(0x1d4c)

    Begin block 0x1d4c
    prev=[0x1d43], succ=[0x1d53, 0x1d57]
    =================================
    0x1d4d: v1d4d = ISZERO v1d4b_0
    0x1d4e: v1d4e = ISZERO v1d4d
    0x1d4f: v1d4f(0x1d57) = CONST 
    0x1d52: JUMPI v1d4f(0x1d57), v1d4e

    Begin block 0x1d53
    prev=[0x1d4c], succ=[]
    =================================
    0x1d53: v1d53(0x0) = CONST 
    0x1d56: REVERT v1d53(0x0), v1d53(0x0)

    Begin block 0x1d57
    prev=[0x1d4c], succ=[0x1d6b, 0x1d6f]
    =================================
    0x1d58: v1d58(0x3) = CONST 
    0x1d5a: v1d5a = SLOAD v1d58(0x3)
    0x1d5b: v1d5b(0xa0) = CONST 
    0x1d5d: v1d5d(0x2) = CONST 
    0x1d5f: v1d5f(0x10000000000000000000000000000000000000000) = EXP v1d5d(0x2), v1d5b(0xa0)
    0x1d61: v1d61 = DIV v1d5a, v1d5f(0x10000000000000000000000000000000000000000)
    0x1d62: v1d62(0xff) = CONST 
    0x1d64: v1d64 = AND v1d62(0xff), v1d61
    0x1d65: v1d65 = ISZERO v1d64
    0x1d66: v1d66 = ISZERO v1d65
    0x1d67: v1d67(0x1d6f) = CONST 
    0x1d6a: JUMPI v1d67(0x1d6f), v1d66

    Begin block 0x1d6b
    prev=[0x1d57], succ=[]
    =================================
    0x1d6b: v1d6b(0x0) = CONST 
    0x1d6e: REVERT v1d6b(0x0), v1d6b(0x0)

    Begin block 0x1d6f
    prev=[0x1d57], succ=[0xea7]
    =================================
    0x1d70: v1d70(0x3) = CONST 
    0x1d73: v1d73 = SLOAD v1d70(0x3)
    0x1d74: v1d74(0xff0000000000000000000000000000000000000000) = CONST 
    0x1d8a: v1d8a(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v1d74(0xff0000000000000000000000000000000000000000)
    0x1d8b: v1d8b = AND v1d8a(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v1d73
    0x1d8d: SSTORE v1d70(0x3), v1d8b
    0x1d8e: v1d8e(0x7805862f689e2f13df9f062ff482ad3ad112aca9e0847911ed832e158c525b33) = CONST 
    0x1daf: v1daf(0x40) = CONST 
    0x1db1: v1db1 = MLOAD v1daf(0x40)
    0x1db2: v1db2(0x40) = CONST 
    0x1db4: v1db4 = MLOAD v1db2(0x40)
    0x1db7: v1db7 = SUB v1db1, v1db4
    0x1db9: LOG1 v1db4, v1db7, v1d8e(0x7805862f689e2f13df9f062ff482ad3ad112aca9e0847911ed832e158c525b33)
    0x1dba: JUMP vea0(0xea7)

    Begin block 0xea7
    prev=[0x1d6f], succ=[]
    =================================
    0xeaa: RETURNPRIVATE vdfearg0

    Begin block 0xe6c
    prev=[0xe44], succ=[0xe80]
    =================================
    0xe6d: ve6d(0x5) = CONST 
    0xe6f: ve6f = SLOAD ve6d(0x5)
    0xe70: ve70(0xe80) = CONST 
    0xe76: ve76(0xffffffff) = CONST 
    0xe7b: ve7b(0x1bfe) = CONST 
    0xe7e: ve7e(0x1bfe) = AND ve7b(0x1bfe), ve76(0xffffffff)
    0xe7f: ve7f_0 = CALLPRIVATE ve7e(0x1bfe), ve6f, ve34_0, ve70(0xe80)

    Begin block 0xe80
    prev=[0xe6c], succ=[0xe83]
    =================================
    0xaad0: vaad0(0xe83) = CONST 
    0xaaf0: JUMP vaad0(0xe83)

}

function 0xeab(veabarg0) private {
    Begin block 0xeab
    prev=[], succ=[0xeb6]
    =================================
    0xeac: veac(0x0) = CONST 
    0xeae: veae(0xeb6) = CONST 
    0xeb1: veb1 = CALLER 
    0xeb2: veb2(0x1cd2) = CONST 
    0xeb5: veb5_0 = CALLPRIVATE veb2(0x1cd2), veb1, veae(0xeb6)

    Begin block 0xeb6
    prev=[0xeab], succ=[0xebd, 0xec1]
    =================================
    0xeb7: veb7 = ISZERO veb5_0
    0xeb8: veb8 = ISZERO veb7
    0xeb9: veb9(0xec1) = CONST 
    0xebc: JUMPI veb9(0xec1), veb8

    Begin block 0xebd
    prev=[0xeb6], succ=[]
    =================================
    0xebd: vebd(0x0) = CONST 
    0xec0: REVERT vebd(0x0), vebd(0x0)

    Begin block 0xec1
    prev=[0xeb6], succ=[0xec9]
    =================================
    0xec2: vec2(0xec9) = CONST 
    0xec5: vec5(0x1c61) = CONST 
    0xec8: vec8_0 = CALLPRIVATE vec5(0x1c61), vec2(0xec9)

    Begin block 0xec9
    prev=[0xec1], succ=[]
    =================================
    0xecd: RETURNPRIVATE veabarg0, vec8_0

}

