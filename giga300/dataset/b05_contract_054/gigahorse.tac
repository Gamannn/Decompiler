// ---- Gigahorse recovered facts ----
// Contract: b05_contract_054
// Public functions (28):
//   COMPOUND_TOKEN_ADDRESS()  [0x30139f7f]
//   DAI_TOKEN_ADDRESS()  [0x80ad3008]
//   ETH_TOKEN_ADDRESS()  [0x1878d1f1]
//   LetsInvest(address,uint256)  [0xe8c949c3]
//   NEWDAI_TOKEN_ADDRESS()  [0xea181d1d]
//   ONESPLIT_ADDRESS()  [0x3bd1db77]
//   OneSplitInterfaceAddress()  [0x2c8158dc]
//   Redeem(address,uint256)  [0x222838db]
//   UniSwapFactoryAddress()  [0x525d509e]
//   destruct()  [0x2b68b9c6]
//   fallback()  [0x00000000]
//   getEthBalance(address)  [0x4d2301cc]
//   getExpectedReturn(uint256)  [0x965c0f28]
//   getMaxTokens(address,address,uint256)  [0xb1adb190]
//   getReturn(address,address,uint256)  [0x1e1401f8]
//   getTokenReserves(address,address)  [0xd95b28bd]
//   getTotalShares(address)  [0xf20d8634]
//   inCaseTokengetsStuck(address)  [0x551196d5]
//   initialize()  [0x8129fc1c]
//   isOwner()  [0x8f32d59b]
//   owner()  [0x8da5cb5b]
//   set_OneSplitInterfaceAddress(address)  [0xc25e0e0]
//   set_new_DAI_TOKEN_ADDRESS(address)  [0xd30e929]
//   set_new_UniSwapFactoryAddress(address)  [0xae4de7fa]
//   set_new_cDAI_TokenContractAddress(address)  [0x588f08c4]
//   toggleContractActive()  [0x1385d24c]
//   transferOwnership(address)  [0xf2fde38b]
//   withdraw()  [0x3ccfd60b]
// Storage (11 entries):
//   slot 0x0, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x0_0_0]
//   slot 0x0, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x0_1_1]
//   slot 0x33, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x33_0_0]
//   slot 0x33, bytes 1-20, width 20 bytes (address-sized)   [stor0x33_1_20]
//   slot 0x34, bytes 0-19, width 20 bytes (address-sized)   [stor0x34_0_19]
//   slot 0x35, bytes 0-19, width 20 bytes (address-sized)   [stor0x35_0_19]
//   slot 0x36, bytes 0-19, width 20 bytes (address-sized)   [stor0x36_0_19]
//   slot 0x37, bytes 0-19, width 20 bytes (address-sized)   [stor0x37_0_19]
//   slot 0x38, bytes 0-19, width 20 bytes (address-sized)   [stor0x38_0_19]
//   slot 0x39, bytes 0-19, width 20 bytes (address-sized)   [stor0x39_0_19]
//   slot 0x3a, bytes 0-19, width 20 bytes (address-sized)   [stor0x3a_0_19]
// Access-guarded functions (8):
//   destruct() guarded by stor0x33_1_20 [owner/access-guarded]
//   fallback() guarded by stor0x33_1_20 [owner/access-guarded]
//   inCaseTokengetsStuck(address) guarded by stor0x33_1_20 [owner/access-guarded]
//   set_OneSplitInterfaceAddress(address) guarded by stor0x33_1_20 [owner/access-guarded]
//   set_new_DAI_TOKEN_ADDRESS(address) guarded by stor0x33_1_20 [owner/access-guarded]
//   set_new_UniSwapFactoryAddress(address) guarded by stor0x33_1_20 [owner/access-guarded]
//   set_new_cDAI_TokenContractAddress(address) guarded by stor0x33_1_20 [owner/access-guarded]
//   toggleContractActive() guarded by stor0x33_1_20 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x57c84]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x46484: v46484(0x57c84) = CONST 
    0x464a4: JUMPI v46484(0x57c84), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0xec]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x551196d5) = CONST 
    0x19: v19 = GT v14(0x551196d5), v12
    0x1a: v1a(0xec) = CONST 
    0x1d: JUMPI v1a(0xec), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x8a]
    =================================
    0x1f: v1f(0xae4de7fa) = CONST 
    0x24: v24 = GT v1f(0xae4de7fa), v12
    0x25: v25(0x8a) = CONST 
    0x28: JUMPI v25(0x8a), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x64]
    =================================
    0x2a: v2a(0xe8c949c3) = CONST 
    0x2f: v2f = GT v2a(0xe8c949c3), v12
    0x30: v30(0x64) = CONST 
    0x33: JUMPI v30(0x64), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x66c84]
    =================================
    0x35: v35(0xe8c949c3) = CONST 
    0x3a: v3a = EQ v35(0xe8c949c3), v12
    0x46e84: v46e84(0x66c84) = CONST 
    0x46ea4: JUMPI v46e84(0x66c84), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x67684]
    =================================
    0x40: v40(0xea181d1d) = CONST 
    0x45: v45 = EQ v40(0xea181d1d), v12
    0x47884: v47884(0x67684) = CONST 
    0x478a4: JUMPI v47884(0x67684), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x68084]
    =================================
    0x4b: v4b(0xf20d8634) = CONST 
    0x50: v50 = EQ v4b(0xf20d8634), v12
    0x48284: v48284(0x68084) = CONST 
    0x482a4: JUMPI v48284(0x68084), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x68a84]
    =================================
    0x56: v56(0xf2fde38b) = CONST 
    0x5b: v5b = EQ v56(0xf2fde38b), v12
    0x48c84: v48c84(0x68a84) = CONST 
    0x48ca4: JUMPI v48c84(0x68a84), v5b

    Begin block 0x60
    prev=[0x55], succ=[]
    =================================
    0x60: v60(0x19c) = CONST 
    0x63: JUMP v60(0x19c)

    Begin block 0x68a84
    prev=[0x55], succ=[]
    =================================
    0x68aa4: v68aa4(0xa73) = CONST 
    0x68ac4: CALLPRIVATE v68aa4(0xa73)

    Begin block 0x68084
    prev=[0x4a], succ=[]
    =================================
    0x680a4: v680a4(0xa0e) = CONST 
    0x680c4: CALLPRIVATE v680a4(0xa0e)

    Begin block 0x67684
    prev=[0x3f], succ=[]
    =================================
    0x676a4: v676a4(0x9b7) = CONST 
    0x676c4: CALLPRIVATE v676a4(0x9b7)

    Begin block 0x66c84
    prev=[0x34], succ=[]
    =================================
    0x66ca4: v66ca4(0x955) = CONST 
    0x66cc4: CALLPRIVATE v66ca4(0x955)

    Begin block 0x64
    prev=[0x29], succ=[0x70, 0x64e84]
    =================================
    0x66: v66(0xae4de7fa) = CONST 
    0x6b: v6b = EQ v66(0xae4de7fa), v12
    0x49684: v49684(0x64e84) = CONST 
    0x496a4: JUMPI v49684(0x64e84), v6b

    Begin block 0x70
    prev=[0x64], succ=[0x7b, 0x65884]
    =================================
    0x71: v71(0xb1adb190) = CONST 
    0x76: v76 = EQ v71(0xb1adb190), v12
    0x4a084: v4a084(0x65884) = CONST 
    0x4a0a4: JUMPI v4a084(0x65884), v76

    Begin block 0x7b
    prev=[0x70], succ=[0x86, 0x66284]
    =================================
    0x7c: v7c(0xd95b28bd) = CONST 
    0x81: v81 = EQ v7c(0xd95b28bd), v12
    0x4aa84: v4aa84(0x66284) = CONST 
    0x4aaa4: JUMPI v4aa84(0x66284), v81

    Begin block 0x86
    prev=[0x7b], succ=[]
    =================================
    0x86: v86(0x19c) = CONST 
    0x89: JUMP v86(0x19c)

    Begin block 0x66284
    prev=[0x7b], succ=[]
    =================================
    0x662a4: v662a4(0x8d0) = CONST 
    0x662c4: CALLPRIVATE v662a4(0x8d0)

    Begin block 0x65884
    prev=[0x70], succ=[]
    =================================
    0x658a4: v658a4(0x841) = CONST 
    0x658c4: CALLPRIVATE v658a4(0x841)

    Begin block 0x64e84
    prev=[0x64], succ=[]
    =================================
    0x64ea4: v64ea4(0x7f0) = CONST 
    0x64ec4: CALLPRIVATE v64ea4(0x7f0)

    Begin block 0x8a
    prev=[0x1e], succ=[0x96, 0xc6]
    =================================
    0x8c: v8c(0x8129fc1c) = CONST 
    0x91: v91 = GT v8c(0x8129fc1c), v12
    0x92: v92(0xc6) = CONST 
    0x95: JUMPI v92(0xc6), v91

    Begin block 0x96
    prev=[0x8a], succ=[0xa1, 0x62684]
    =================================
    0x97: v97(0x8129fc1c) = CONST 
    0x9c: v9c = EQ v97(0x8129fc1c), v12
    0x4b484: v4b484(0x62684) = CONST 
    0x4b4a4: JUMPI v4b484(0x62684), v9c

    Begin block 0xa1
    prev=[0x96], succ=[0xac, 0x63084]
    =================================
    0xa2: va2(0x8da5cb5b) = CONST 
    0xa7: va7 = EQ va2(0x8da5cb5b), v12
    0x4be84: v4be84(0x63084) = CONST 
    0x4bea4: JUMPI v4be84(0x63084), va7

    Begin block 0xac
    prev=[0xa1], succ=[0xb7, 0x63a84]
    =================================
    0xad: vad(0x8f32d59b) = CONST 
    0xb2: vb2 = EQ vad(0x8f32d59b), v12
    0x4c884: v4c884(0x63a84) = CONST 
    0x4c8a4: JUMPI v4c884(0x63a84), vb2

    Begin block 0xb7
    prev=[0xac], succ=[0xc2, 0x64484]
    =================================
    0xb8: vb8(0x965c0f28) = CONST 
    0xbd: vbd = EQ vb8(0x965c0f28), v12
    0x4d284: v4d284(0x64484) = CONST 
    0x4d2a4: JUMPI v4d284(0x64484), vbd

    Begin block 0xc2
    prev=[0xb7], succ=[]
    =================================
    0xc2: vc2(0x19c) = CONST 
    0xc5: JUMP vc2(0x19c)

    Begin block 0x64484
    prev=[0xb7], succ=[]
    =================================
    0x644a4: v644a4(0x7a1) = CONST 
    0x644c4: CALLPRIVATE v644a4(0x7a1)

    Begin block 0x63a84
    prev=[0xac], succ=[]
    =================================
    0x63aa4: v63aa4(0x772) = CONST 
    0x63ac4: CALLPRIVATE v63aa4(0x772)

    Begin block 0x63084
    prev=[0xa1], succ=[]
    =================================
    0x630a4: v630a4(0x71b) = CONST 
    0x630c4: CALLPRIVATE v630a4(0x71b)

    Begin block 0x62684
    prev=[0x96], succ=[]
    =================================
    0x626a4: v626a4(0x704) = CONST 
    0x626c4: CALLPRIVATE v626a4(0x704)

    Begin block 0xc6
    prev=[0x8a], succ=[0xd2, 0x60884]
    =================================
    0xc8: vc8(0x551196d5) = CONST 
    0xcd: vcd = EQ vc8(0x551196d5), v12
    0x4dc84: v4dc84(0x60884) = CONST 
    0x4dca4: JUMPI v4dc84(0x60884), vcd

    Begin block 0xd2
    prev=[0xc6], succ=[0xdd, 0x61284]
    =================================
    0xd3: vd3(0x588f08c4) = CONST 
    0xd8: vd8 = EQ vd3(0x588f08c4), v12
    0x4e684: v4e684(0x61284) = CONST 
    0x4e6a4: JUMPI v4e684(0x61284), vd8

    Begin block 0xdd
    prev=[0xd2], succ=[0xe8, 0x61c84]
    =================================
    0xde: vde(0x80ad3008) = CONST 
    0xe3: ve3 = EQ vde(0x80ad3008), v12
    0x4f084: v4f084(0x61c84) = CONST 
    0x4f0a4: JUMPI v4f084(0x61c84), ve3

    Begin block 0xe8
    prev=[0xdd], succ=[]
    =================================
    0xe8: ve8(0x19c) = CONST 
    0xeb: JUMP ve8(0x19c)

    Begin block 0x61c84
    prev=[0xdd], succ=[]
    =================================
    0x61ca4: v61ca4(0x6ad) = CONST 
    0x61cc4: CALLPRIVATE v61ca4(0x6ad)

    Begin block 0x61284
    prev=[0xd2], succ=[]
    =================================
    0x612a4: v612a4(0x65c) = CONST 
    0x612c4: CALLPRIVATE v612a4(0x65c)

    Begin block 0x60884
    prev=[0xc6], succ=[]
    =================================
    0x608a4: v608a4(0x60b) = CONST 
    0x608c4: CALLPRIVATE v608a4(0x60b)

    Begin block 0xec
    prev=[0xd], succ=[0xf8, 0x159]
    =================================
    0xee: vee(0x2b68b9c6) = CONST 
    0xf3: vf3 = GT vee(0x2b68b9c6), v12
    0xf4: vf4(0x159) = CONST 
    0xf7: JUMPI vf4(0x159), vf3

    Begin block 0xf8
    prev=[0xec], succ=[0x103, 0x133]
    =================================
    0xf9: vf9(0x3bd1db77) = CONST 
    0xfe: vfe = GT vf9(0x3bd1db77), v12
    0xff: vff(0x133) = CONST 
    0x102: JUMPI vff(0x133), vfe

    Begin block 0x103
    prev=[0xf8], succ=[0x10e, 0x5e084]
    =================================
    0x104: v104(0x3bd1db77) = CONST 
    0x109: v109 = EQ v104(0x3bd1db77), v12
    0x4fa84: v4fa84(0x5e084) = CONST 
    0x4faa4: JUMPI v4fa84(0x5e084), v109

    Begin block 0x10e
    prev=[0x103], succ=[0x119, 0x5ea84]
    =================================
    0x10f: v10f(0x3ccfd60b) = CONST 
    0x114: v114 = EQ v10f(0x3ccfd60b), v12
    0x50484: v50484(0x5ea84) = CONST 
    0x504a4: JUMPI v50484(0x5ea84), v114

    Begin block 0x119
    prev=[0x10e], succ=[0x124, 0x5f484]
    =================================
    0x11a: v11a(0x4d2301cc) = CONST 
    0x11f: v11f = EQ v11a(0x4d2301cc), v12
    0x50e84: v50e84(0x5f484) = CONST 
    0x50ea4: JUMPI v50e84(0x5f484), v11f

    Begin block 0x124
    prev=[0x119], succ=[0x12f, 0x5fe84]
    =================================
    0x125: v125(0x525d509e) = CONST 
    0x12a: v12a = EQ v125(0x525d509e), v12
    0x51884: v51884(0x5fe84) = CONST 
    0x518a4: JUMPI v51884(0x5fe84), v12a

    Begin block 0x12f
    prev=[0x124], succ=[]
    =================================
    0x12f: v12f(0x19c) = CONST 
    0x132: JUMP v12f(0x19c)

    Begin block 0x5fe84
    prev=[0x124], succ=[]
    =================================
    0x5fea4: v5fea4(0x5b4) = CONST 
    0x5fec4: CALLPRIVATE v5fea4(0x5b4)

    Begin block 0x5f484
    prev=[0x119], succ=[]
    =================================
    0x5f4a4: v5f4a4(0x54f) = CONST 
    0x5f4c4: CALLPRIVATE v5f4a4(0x54f)

    Begin block 0x5ea84
    prev=[0x10e], succ=[]
    =================================
    0x5eaa4: v5eaa4(0x538) = CONST 
    0x5eac4: CALLPRIVATE v5eaa4(0x538)

    Begin block 0x5e084
    prev=[0x103], succ=[]
    =================================
    0x5e0a4: v5e0a4(0x4e1) = CONST 
    0x5e0c4: CALLPRIVATE v5e0a4(0x4e1)

    Begin block 0x133
    prev=[0xf8], succ=[0x13f, 0x5c284]
    =================================
    0x135: v135(0x2b68b9c6) = CONST 
    0x13a: v13a = EQ v135(0x2b68b9c6), v12
    0x52284: v52284(0x5c284) = CONST 
    0x522a4: JUMPI v52284(0x5c284), v13a

    Begin block 0x13f
    prev=[0x133], succ=[0x14a, 0x5cc84]
    =================================
    0x140: v140(0x2c8158dc) = CONST 
    0x145: v145 = EQ v140(0x2c8158dc), v12
    0x52c84: v52c84(0x5cc84) = CONST 
    0x52ca4: JUMPI v52c84(0x5cc84), v145

    Begin block 0x14a
    prev=[0x13f], succ=[0x155, 0x5d684]
    =================================
    0x14b: v14b(0x30139f7f) = CONST 
    0x150: v150 = EQ v14b(0x30139f7f), v12
    0x53684: v53684(0x5d684) = CONST 
    0x536a4: JUMPI v53684(0x5d684), v150

    Begin block 0x155
    prev=[0x14a], succ=[]
    =================================
    0x155: v155(0x19c) = CONST 
    0x158: JUMP v155(0x19c)

    Begin block 0x5d684
    prev=[0x14a], succ=[]
    =================================
    0x5d6a4: v5d6a4(0x48a) = CONST 
    0x5d6c4: CALLPRIVATE v5d6a4(0x48a)

    Begin block 0x5cc84
    prev=[0x13f], succ=[]
    =================================
    0x5cca4: v5cca4(0x433) = CONST 
    0x5ccc4: CALLPRIVATE v5cca4(0x433)

    Begin block 0x5c284
    prev=[0x133], succ=[]
    =================================
    0x5c2a4: v5c2a4(0x41c) = CONST 
    0x5c2c4: CALLPRIVATE v5c2a4(0x41c)

    Begin block 0x159
    prev=[0xec], succ=[0x165, 0x58684]
    =================================
    0x15b: v15b(0xc25e0e0) = CONST 
    0x160: v160 = EQ v15b(0xc25e0e0), v12
    0x54084: v54084(0x58684) = CONST 
    0x540a4: JUMPI v54084(0x58684), v160

    Begin block 0x165
    prev=[0x159], succ=[0x170, 0x59084]
    =================================
    0x166: v166(0xd30e929) = CONST 
    0x16b: v16b = EQ v166(0xd30e929), v12
    0x54a84: v54a84(0x59084) = CONST 
    0x54aa4: JUMPI v54a84(0x59084), v16b

    Begin block 0x170
    prev=[0x165], succ=[0x17b, 0x59a84]
    =================================
    0x171: v171(0x1385d24c) = CONST 
    0x176: v176 = EQ v171(0x1385d24c), v12
    0x55484: v55484(0x59a84) = CONST 
    0x554a4: JUMPI v55484(0x59a84), v176

    Begin block 0x17b
    prev=[0x170], succ=[0x186, 0x5a484]
    =================================
    0x17c: v17c(0x1878d1f1) = CONST 
    0x181: v181 = EQ v17c(0x1878d1f1), v12
    0x55e84: v55e84(0x5a484) = CONST 
    0x55ea4: JUMPI v55e84(0x5a484), v181

    Begin block 0x186
    prev=[0x17b], succ=[0x191, 0x5ae84]
    =================================
    0x187: v187(0x1e1401f8) = CONST 
    0x18c: v18c = EQ v187(0x1e1401f8), v12
    0x56884: v56884(0x5ae84) = CONST 
    0x568a4: JUMPI v56884(0x5ae84), v18c

    Begin block 0x191
    prev=[0x186], succ=[0x57c84, 0x5b884]
    =================================
    0x192: v192(0x222838db) = CONST 
    0x197: v197 = EQ v192(0x222838db), v12
    0x57284: v57284(0x5b884) = CONST 
    0x572a4: JUMPI v57284(0x5b884), v197

    Begin block 0x57c84
    prev=[0x0, 0x191], succ=[]
    =================================
    0x57ca4: v57ca4(0x19c) = CONST 
    0x57cc4: CALLPRIVATE v57ca4(0x19c)

    Begin block 0x5b884
    prev=[0x191], succ=[]
    =================================
    0x5b8a4: v5b8a4(0x3ad) = CONST 
    0x5b8c4: CALLPRIVATE v5b8a4(0x3ad)

    Begin block 0x5ae84
    prev=[0x186], succ=[]
    =================================
    0x5aea4: v5aea4(0x310) = CONST 
    0x5aec4: CALLPRIVATE v5aea4(0x310)

    Begin block 0x5a484
    prev=[0x17b], succ=[]
    =================================
    0x5a4a4: v5a4a4(0x2b9) = CONST 
    0x5a4c4: CALLPRIVATE v5a4a4(0x2b9)

    Begin block 0x59a84
    prev=[0x170], succ=[]
    =================================
    0x59aa4: v59aa4(0x2a2) = CONST 
    0x59ac4: CALLPRIVATE v59aa4(0x2a2)

    Begin block 0x59084
    prev=[0x165], succ=[]
    =================================
    0x590a4: v590a4(0x251) = CONST 
    0x590c4: CALLPRIVATE v590a4(0x251)

    Begin block 0x58684
    prev=[0x159], succ=[]
    =================================
    0x586a4: v586a4(0x200) = CONST 
    0x586c4: CALLPRIVATE v586a4(0x200)

}

function fallback()() public {
    Begin block 0x19c
    prev=[], succ=[0x1f2, 0x1fe]
    =================================
    0x19d: v19d(0x33) = CONST 
    0x19f: v19f(0x1) = CONST 
    0x1a2: v1a2 = SLOAD v19d(0x33)
    0x1a4: v1a4(0x100) = CONST 
    0x1a7: v1a7(0x100) = EXP v1a4(0x100), v19f(0x1)
    0x1a9: v1a9 = DIV v1a2, v1a7(0x100)
    0x1aa: v1aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bf: v1bf = AND v1aa(0xffffffffffffffffffffffffffffffffffffffff), v1a9
    0x1c0: v1c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d5: v1d5 = AND v1c0(0xffffffffffffffffffffffffffffffffffffffff), v1bf
    0x1d6: v1d6 = CALLER 
    0x1d7: v1d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ec: v1ec = AND v1d7(0xffffffffffffffffffffffffffffffffffffffff), v1d6
    0x1ed: v1ed = EQ v1ec, v1d5
    0x1ee: v1ee(0x1fe) = CONST 
    0x1f1: JUMPI v1ee(0x1fe), v1ed

    Begin block 0x1f2
    prev=[0x19c], succ=[0x1fc]
    =================================
    0x1f2: v1f2(0x1fc) = CONST 
    0x1f5: v1f5 = CALLER 
    0x1f6: v1f6(0x0) = CONST 
    0x1f8: v1f8(0xac4) = CONST 
    0x1fb: v1fb_0 = CALLPRIVATE v1f8(0xac4), v1f6(0x0), v1f5, v1f2(0x1fc)

    Begin block 0x1fc
    prev=[0x1f2], succ=[0x1fe]
    =================================
    0x8268: v8268(0x1fe) = CONST 
    0x8288: JUMP v8268(0x1fe)

    Begin block 0x1fe
    prev=[0x19c, 0x1fc], succ=[]
    =================================
    0x1ff: STOP 

}

function 0x1cae(v1caearg0, v1caearg1, v1caearg2, v1caearg3) private {
    Begin block 0x1cae
    prev=[], succ=[0x1d2d, 0x1d31]
    =================================
    0x1caf: v1caf(0x0) = CONST 
    0x1cb2: v1cb2(0x0) = CONST 
    0x1cb6: v1cb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ccb: v1ccb = AND v1cb6(0xffffffffffffffffffffffffffffffffffffffff), v1caearg1
    0x1ccc: v1ccc(0x70a08231) = CONST 
    0x1cd2: v1cd2(0x40) = CONST 
    0x1cd4: v1cd4 = MLOAD v1cd2(0x40)
    0x1cd6: v1cd6(0xffffffff) = CONST 
    0x1cdb: v1cdb(0x70a08231) = AND v1cd6(0xffffffff), v1ccc(0x70a08231)
    0x1cdc: v1cdc(0xe0) = CONST 
    0x1cde: v1cde(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL v1cdc(0xe0), v1cdb(0x70a08231)
    0x1ce0: MSTORE v1cd4, v1cde(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1ce1: v1ce1(0x4) = CONST 
    0x1ce3: v1ce3 = ADD v1ce1(0x4), v1cd4
    0x1ce6: v1ce6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cfb: v1cfb = AND v1ce6(0xffffffffffffffffffffffffffffffffffffffff), v1caearg2
    0x1cfc: v1cfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d11: v1d11 = AND v1cfc(0xffffffffffffffffffffffffffffffffffffffff), v1cfb
    0x1d13: MSTORE v1ce3, v1d11
    0x1d14: v1d14(0x20) = CONST 
    0x1d16: v1d16 = ADD v1d14(0x20), v1ce3
    0x1d1a: v1d1a(0x20) = CONST 
    0x1d1c: v1d1c(0x40) = CONST 
    0x1d1e: v1d1e = MLOAD v1d1c(0x40)
    0x1d21: v1d21 = SUB v1d16, v1d1e
    0x1d25: v1d25 = EXTCODESIZE v1ccb
    0x1d26: v1d26 = ISZERO v1d25
    0x1d28: v1d28 = ISZERO v1d26
    0x1d29: v1d29(0x1d31) = CONST 
    0x1d2c: JUMPI v1d29(0x1d31), v1d28

    Begin block 0x1d2d
    prev=[0x1cae], succ=[]
    =================================
    0x1d2d: v1d2d(0x0) = CONST 
    0x1d30: REVERT v1d2d(0x0), v1d2d(0x0)

    Begin block 0x1d31
    prev=[0x1cae], succ=[0x1d3c, 0x1d45]
    =================================
    0x1d33: v1d33 = GAS 
    0x1d34: v1d34 = STATICCALL v1d33, v1ccb, v1d1e, v1d21, v1d1e, v1d1a(0x20)
    0x1d35: v1d35 = ISZERO v1d34
    0x1d37: v1d37 = ISZERO v1d35
    0x1d38: v1d38(0x1d45) = CONST 
    0x1d3b: JUMPI v1d38(0x1d45), v1d37

    Begin block 0x1d3c
    prev=[0x1d31], succ=[]
    =================================
    0x1d3c: v1d3c = RETURNDATASIZE 
    0x1d3d: v1d3d(0x0) = CONST 
    0x1d40: RETURNDATACOPY v1d3d(0x0), v1d3d(0x0), v1d3c
    0x1d41: v1d41 = RETURNDATASIZE 
    0x1d42: v1d42(0x0) = CONST 
    0x1d44: REVERT v1d42(0x0), v1d41

    Begin block 0x1d45
    prev=[0x1d31], succ=[0x1d57, 0x1d5b]
    =================================
    0x1d4a: v1d4a(0x40) = CONST 
    0x1d4c: v1d4c = MLOAD v1d4a(0x40)
    0x1d4d: v1d4d = RETURNDATASIZE 
    0x1d4e: v1d4e(0x20) = CONST 
    0x1d51: v1d51 = LT v1d4d, v1d4e(0x20)
    0x1d52: v1d52 = ISZERO v1d51
    0x1d53: v1d53(0x1d5b) = CONST 
    0x1d56: JUMPI v1d53(0x1d5b), v1d52

    Begin block 0x1d57
    prev=[0x1d45], succ=[]
    =================================
    0x1d57: v1d57(0x0) = CONST 
    0x1d5a: REVERT v1d57(0x0), v1d57(0x0)

    Begin block 0x1d5b
    prev=[0x1d45], succ=[0x1dce, 0x1dd2]
    =================================
    0x1d5d: v1d5d = ADD v1d4c, v1d4d
    0x1d61: v1d61 = MLOAD v1d4c
    0x1d63: v1d63(0x20) = CONST 
    0x1d65: v1d65 = ADD v1d63(0x20), v1d4c
    0x1d6f: v1d6f(0x0) = CONST 
    0x1d72: v1d72(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d87: v1d87 = AND v1d72(0xffffffffffffffffffffffffffffffffffffffff), v1caearg2
    0x1d88: v1d88 = BALANCE v1d87
    0x1d8b: v1d8b(0x0) = CONST 
    0x1d8e: v1d8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1da3: v1da3 = AND v1d8e(0xffffffffffffffffffffffffffffffffffffffff), v1caearg2
    0x1da4: v1da4(0x18160ddd) = CONST 
    0x1da9: v1da9(0x40) = CONST 
    0x1dab: v1dab = MLOAD v1da9(0x40)
    0x1dad: v1dad(0xffffffff) = CONST 
    0x1db2: v1db2(0x18160ddd) = AND v1dad(0xffffffff), v1da4(0x18160ddd)
    0x1db3: v1db3(0xe0) = CONST 
    0x1db5: v1db5(0x18160ddd00000000000000000000000000000000000000000000000000000000) = SHL v1db3(0xe0), v1db2(0x18160ddd)
    0x1db7: MSTORE v1dab, v1db5(0x18160ddd00000000000000000000000000000000000000000000000000000000)
    0x1db8: v1db8(0x4) = CONST 
    0x1dba: v1dba = ADD v1db8(0x4), v1dab
    0x1dbb: v1dbb(0x20) = CONST 
    0x1dbd: v1dbd(0x40) = CONST 
    0x1dbf: v1dbf = MLOAD v1dbd(0x40)
    0x1dc2: v1dc2 = SUB v1dba, v1dbf
    0x1dc6: v1dc6 = EXTCODESIZE v1da3
    0x1dc7: v1dc7 = ISZERO v1dc6
    0x1dc9: v1dc9 = ISZERO v1dc7
    0x1dca: v1dca(0x1dd2) = CONST 
    0x1dcd: JUMPI v1dca(0x1dd2), v1dc9

    Begin block 0x1dce
    prev=[0x1d5b], succ=[]
    =================================
    0x1dce: v1dce(0x0) = CONST 
    0x1dd1: REVERT v1dce(0x0), v1dce(0x0)

    Begin block 0x1dd2
    prev=[0x1d5b], succ=[0x1ddd, 0x1de6]
    =================================
    0x1dd4: v1dd4 = GAS 
    0x1dd5: v1dd5 = STATICCALL v1dd4, v1da3, v1dbf, v1dc2, v1dbf, v1dbb(0x20)
    0x1dd6: v1dd6 = ISZERO v1dd5
    0x1dd8: v1dd8 = ISZERO v1dd6
    0x1dd9: v1dd9(0x1de6) = CONST 
    0x1ddc: JUMPI v1dd9(0x1de6), v1dd8

    Begin block 0x1ddd
    prev=[0x1dd2], succ=[]
    =================================
    0x1ddd: v1ddd = RETURNDATASIZE 
    0x1dde: v1dde(0x0) = CONST 
    0x1de1: RETURNDATACOPY v1dde(0x0), v1dde(0x0), v1ddd
    0x1de2: v1de2 = RETURNDATASIZE 
    0x1de3: v1de3(0x0) = CONST 
    0x1de5: REVERT v1de3(0x0), v1de2

    Begin block 0x1de6
    prev=[0x1dd2], succ=[0x1df8, 0x1dfc]
    =================================
    0x1deb: v1deb(0x40) = CONST 
    0x1ded: v1ded = MLOAD v1deb(0x40)
    0x1dee: v1dee = RETURNDATASIZE 
    0x1def: v1def(0x20) = CONST 
    0x1df2: v1df2 = LT v1dee, v1def(0x20)
    0x1df3: v1df3 = ISZERO v1df2
    0x1df4: v1df4(0x1dfc) = CONST 
    0x1df7: JUMPI v1df4(0x1dfc), v1df3

    Begin block 0x1df8
    prev=[0x1de6], succ=[]
    =================================
    0x1df8: v1df8(0x0) = CONST 
    0x1dfb: REVERT v1df8(0x0), v1df8(0x0)

    Begin block 0x1dfc
    prev=[0x1de6], succ=[0x1e1e]
    =================================
    0x1dfe: v1dfe = ADD v1ded, v1dee
    0x1e02: v1e02 = MLOAD v1ded
    0x1e04: v1e04(0x20) = CONST 
    0x1e06: v1e06 = ADD v1e04(0x20), v1ded
    0x1e10: v1e10(0x0) = CONST 
    0x1e12: v1e12(0x1e24) = CONST 
    0x1e15: v1e15(0x1e1e) = CONST 
    0x1e1a: v1e1a(0x3c2b) = CONST 
    0x1e1d: v1e1d_0 = CALLPRIVATE v1e1a(0x3c2b), v1d88, v1caearg0, v1e15(0x1e1e)

    Begin block 0x1e1e
    prev=[0x1dfc], succ=[0x1e24]
    =================================
    0x1e20: v1e20(0x3cb1) = CONST 
    0x1e23: v1e23_0 = CALLPRIVATE v1e20(0x3cb1), v1e02, v1e1d_0, v1e12(0x1e24)

    Begin block 0x1e24
    prev=[0x1e1e], succ=[0x1e35]
    =================================
    0x1e27: v1e27(0x0) = CONST 
    0x1e29: v1e29(0x1e3b) = CONST 
    0x1e2c: v1e2c(0x1e35) = CONST 
    0x1e31: v1e31(0x3c2b) = CONST 
    0x1e34: v1e34_0 = CALLPRIVATE v1e31(0x3c2b), v1d61, v1caearg0, v1e2c(0x1e35)

    Begin block 0x1e35
    prev=[0x1e24], succ=[0x1e3b]
    =================================
    0x1e37: v1e37(0x3cb1) = CONST 
    0x1e3a: v1e3a_0 = CALLPRIVATE v1e37(0x3cb1), v1e02, v1e34_0, v1e29(0x1e3b)

    Begin block 0x1e3b
    prev=[0x1e35], succ=[0x1e8c, 0x1e90]
    =================================
    0x1e3e: v1e3e(0x0) = CONST 
    0x1e41: v1e41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e56: v1e56 = AND v1e41(0xffffffffffffffffffffffffffffffffffffffff), v1caearg2
    0x1e57: v1e57(0x95b68fe7) = CONST 
    0x1e5d: v1e5d(0x40) = CONST 
    0x1e5f: v1e5f = MLOAD v1e5d(0x40)
    0x1e61: v1e61(0xffffffff) = CONST 
    0x1e66: v1e66(0x95b68fe7) = AND v1e61(0xffffffff), v1e57(0x95b68fe7)
    0x1e67: v1e67(0xe0) = CONST 
    0x1e69: v1e69(0x95b68fe700000000000000000000000000000000000000000000000000000000) = SHL v1e67(0xe0), v1e66(0x95b68fe7)
    0x1e6b: MSTORE v1e5f, v1e69(0x95b68fe700000000000000000000000000000000000000000000000000000000)
    0x1e6c: v1e6c(0x4) = CONST 
    0x1e6e: v1e6e = ADD v1e6c(0x4), v1e5f
    0x1e72: MSTORE v1e6e, v1e3a_0
    0x1e73: v1e73(0x20) = CONST 
    0x1e75: v1e75 = ADD v1e73(0x20), v1e6e
    0x1e79: v1e79(0x20) = CONST 
    0x1e7b: v1e7b(0x40) = CONST 
    0x1e7d: v1e7d = MLOAD v1e7b(0x40)
    0x1e80: v1e80 = SUB v1e75, v1e7d
    0x1e84: v1e84 = EXTCODESIZE v1e56
    0x1e85: v1e85 = ISZERO v1e84
    0x1e87: v1e87 = ISZERO v1e85
    0x1e88: v1e88(0x1e90) = CONST 
    0x1e8b: JUMPI v1e88(0x1e90), v1e87

    Begin block 0x1e8c
    prev=[0x1e3b], succ=[]
    =================================
    0x1e8c: v1e8c(0x0) = CONST 
    0x1e8f: REVERT v1e8c(0x0), v1e8c(0x0)

    Begin block 0x1e90
    prev=[0x1e3b], succ=[0x1e9b, 0x1ea4]
    =================================
    0x1e92: v1e92 = GAS 
    0x1e93: v1e93 = STATICCALL v1e92, v1e56, v1e7d, v1e80, v1e7d, v1e79(0x20)
    0x1e94: v1e94 = ISZERO v1e93
    0x1e96: v1e96 = ISZERO v1e94
    0x1e97: v1e97(0x1ea4) = CONST 
    0x1e9a: JUMPI v1e97(0x1ea4), v1e96

    Begin block 0x1e9b
    prev=[0x1e90], succ=[]
    =================================
    0x1e9b: v1e9b = RETURNDATASIZE 
    0x1e9c: v1e9c(0x0) = CONST 
    0x1e9f: RETURNDATACOPY v1e9c(0x0), v1e9c(0x0), v1e9b
    0x1ea0: v1ea0 = RETURNDATASIZE 
    0x1ea1: v1ea1(0x0) = CONST 
    0x1ea3: REVERT v1ea1(0x0), v1ea0

    Begin block 0x1ea4
    prev=[0x1e90], succ=[0x1eb6, 0x1eba]
    =================================
    0x1ea9: v1ea9(0x40) = CONST 
    0x1eab: v1eab = MLOAD v1ea9(0x40)
    0x1eac: v1eac = RETURNDATASIZE 
    0x1ead: v1ead(0x20) = CONST 
    0x1eb0: v1eb0 = LT v1eac, v1ead(0x20)
    0x1eb1: v1eb1 = ISZERO v1eb0
    0x1eb2: v1eb2(0x1eba) = CONST 
    0x1eb5: JUMPI v1eb2(0x1eba), v1eb1

    Begin block 0x1eb6
    prev=[0x1ea4], succ=[]
    =================================
    0x1eb6: v1eb6(0x0) = CONST 
    0x1eb9: REVERT v1eb6(0x0), v1eb6(0x0)

    Begin block 0x1eba
    prev=[0x1ea4], succ=[0x1ed9]
    =================================
    0x1ebc: v1ebc = ADD v1eab, v1eac
    0x1ec0: v1ec0 = MLOAD v1eab
    0x1ec2: v1ec2(0x20) = CONST 
    0x1ec4: v1ec4 = ADD v1ec2(0x20), v1eab
    0x1ece: v1ece(0x0) = CONST 
    0x1ed0: v1ed0(0x1ed9) = CONST 
    0x1ed5: v1ed5(0x3d45) = CONST 
    0x1ed8: v1ed8_0 = CALLPRIVATE v1ed5(0x3d45), v1e23_0, v1ec0, v1ed0(0x1ed9)

    Begin block 0x1ed9
    prev=[0x1eba], succ=[]
    =================================
    0x1ef3: RETURNPRIVATE v1caearg3, v1e3a_0, v1e23_0, v1ed8_0

}

function 0x1ef4(v1ef4arg0, v1ef4arg1, v1ef4arg2) private {
    Begin block 0x1ef4
    prev=[], succ=[0x1f0b, 0x23155]
    =================================
    0x1ef5: v1ef5(0x0) = CONST 
    0x1ef7: v1ef7(0x33) = CONST 
    0x1ef9: v1ef9(0x0) = CONST 
    0x1efc: v1efc = SLOAD v1ef7(0x33)
    0x1efe: v1efe(0x100) = CONST 
    0x1f01: v1f01(0x1) = EXP v1efe(0x100), v1ef9(0x0)
    0x1f03: v1f03 = DIV v1efc, v1f01(0x1)
    0x1f04: v1f04(0xff) = CONST 
    0x1f06: v1f06 = AND v1f04(0xff), v1f03
    0x1f07: v1f07(0x23155) = CONST 
    0x1f0a: JUMPI v1f07(0x23155), v1f06

    Begin block 0x1f0b
    prev=[0x1ef4], succ=[0x1ff0, 0x1ff4]
    =================================
    0x1f0b: v1f0b(0x0) = CONST 
    0x1f0d: v1f0d(0x37) = CONST 
    0x1f0f: v1f0f(0x0) = CONST 
    0x1f12: v1f12 = SLOAD v1f0d(0x37)
    0x1f14: v1f14(0x100) = CONST 
    0x1f17: v1f17(0x1) = EXP v1f14(0x100), v1f0f(0x0)
    0x1f19: v1f19 = DIV v1f12, v1f17(0x1)
    0x1f1a: v1f1a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f2f: v1f2f = AND v1f1a(0xffffffffffffffffffffffffffffffffffffffff), v1f19
    0x1f32: v1f32(0x0) = CONST 
    0x1f34: v1f34(0x34) = CONST 
    0x1f36: v1f36(0x0) = CONST 
    0x1f39: v1f39 = SLOAD v1f34(0x34)
    0x1f3b: v1f3b(0x100) = CONST 
    0x1f3e: v1f3e(0x1) = EXP v1f3b(0x100), v1f36(0x0)
    0x1f40: v1f40 = DIV v1f39, v1f3e(0x1)
    0x1f41: v1f41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f56: v1f56 = AND v1f41(0xffffffffffffffffffffffffffffffffffffffff), v1f40
    0x1f57: v1f57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f6c: v1f6c = AND v1f57(0xffffffffffffffffffffffffffffffffffffffff), v1f56
    0x1f6d: v1f6d(0x6f2bf62) = CONST 
    0x1f72: v1f72(0x37) = CONST 
    0x1f74: v1f74(0x0) = CONST 
    0x1f77: v1f77 = SLOAD v1f72(0x37)
    0x1f79: v1f79(0x100) = CONST 
    0x1f7c: v1f7c(0x1) = EXP v1f79(0x100), v1f74(0x0)
    0x1f7e: v1f7e = DIV v1f77, v1f7c(0x1)
    0x1f7f: v1f7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f94: v1f94 = AND v1f7f(0xffffffffffffffffffffffffffffffffffffffff), v1f7e
    0x1f95: v1f95(0x40) = CONST 
    0x1f97: v1f97 = MLOAD v1f95(0x40)
    0x1f99: v1f99(0xffffffff) = CONST 
    0x1f9e: v1f9e(0x6f2bf62) = AND v1f99(0xffffffff), v1f6d(0x6f2bf62)
    0x1f9f: v1f9f(0xe0) = CONST 
    0x1fa1: v1fa1(0x6f2bf6200000000000000000000000000000000000000000000000000000000) = SHL v1f9f(0xe0), v1f9e(0x6f2bf62)
    0x1fa3: MSTORE v1f97, v1fa1(0x6f2bf6200000000000000000000000000000000000000000000000000000000)
    0x1fa4: v1fa4(0x4) = CONST 
    0x1fa6: v1fa6 = ADD v1fa4(0x4), v1f97
    0x1fa9: v1fa9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fbe: v1fbe = AND v1fa9(0xffffffffffffffffffffffffffffffffffffffff), v1f94
    0x1fbf: v1fbf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fd4: v1fd4 = AND v1fbf(0xffffffffffffffffffffffffffffffffffffffff), v1fbe
    0x1fd6: MSTORE v1fa6, v1fd4
    0x1fd7: v1fd7(0x20) = CONST 
    0x1fd9: v1fd9 = ADD v1fd7(0x20), v1fa6
    0x1fdd: v1fdd(0x20) = CONST 
    0x1fdf: v1fdf(0x40) = CONST 
    0x1fe1: v1fe1 = MLOAD v1fdf(0x40)
    0x1fe4: v1fe4 = SUB v1fd9, v1fe1
    0x1fe8: v1fe8 = EXTCODESIZE v1f6c
    0x1fe9: v1fe9 = ISZERO v1fe8
    0x1feb: v1feb = ISZERO v1fe9
    0x1fec: v1fec(0x1ff4) = CONST 
    0x1fef: JUMPI v1fec(0x1ff4), v1feb

    Begin block 0x1ff0
    prev=[0x1f0b], succ=[]
    =================================
    0x1ff0: v1ff0(0x0) = CONST 
    0x1ff3: REVERT v1ff0(0x0), v1ff0(0x0)

    Begin block 0x1ff4
    prev=[0x1f0b], succ=[0x1fff, 0x2008]
    =================================
    0x1ff6: v1ff6 = GAS 
    0x1ff7: v1ff7 = STATICCALL v1ff6, v1f6c, v1fe1, v1fe4, v1fe1, v1fdd(0x20)
    0x1ff8: v1ff8 = ISZERO v1ff7
    0x1ffa: v1ffa = ISZERO v1ff8
    0x1ffb: v1ffb(0x2008) = CONST 
    0x1ffe: JUMPI v1ffb(0x2008), v1ffa

    Begin block 0x1fff
    prev=[0x1ff4], succ=[]
    =================================
    0x1fff: v1fff = RETURNDATASIZE 
    0x2000: v2000(0x0) = CONST 
    0x2003: RETURNDATACOPY v2000(0x0), v2000(0x0), v1fff
    0x2004: v2004 = RETURNDATASIZE 
    0x2005: v2005(0x0) = CONST 
    0x2007: REVERT v2005(0x0), v2004

    Begin block 0x2008
    prev=[0x1ff4], succ=[0x201a, 0x201e]
    =================================
    0x200d: v200d(0x40) = CONST 
    0x200f: v200f = MLOAD v200d(0x40)
    0x2010: v2010 = RETURNDATASIZE 
    0x2011: v2011(0x20) = CONST 
    0x2014: v2014 = LT v2010, v2011(0x20)
    0x2015: v2015 = ISZERO v2014
    0x2016: v2016(0x201e) = CONST 
    0x2019: JUMPI v2016(0x201e), v2015

    Begin block 0x201a
    prev=[0x2008], succ=[]
    =================================
    0x201a: v201a(0x0) = CONST 
    0x201d: REVERT v201a(0x0), v201a(0x0)

    Begin block 0x201e
    prev=[0x2008], succ=[0x20ac, 0x20b0]
    =================================
    0x2020: v2020 = ADD v200f, v2010
    0x2024: v2024 = MLOAD v200f
    0x2026: v2026(0x20) = CONST 
    0x2028: v2028 = ADD v2026(0x20), v200f
    0x2032: v2032(0x0) = CONST 
    0x2035: v2035(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x204a: v204a = AND v2035(0xffffffffffffffffffffffffffffffffffffffff), v2024
    0x204b: v204b(0x70a08231) = CONST 
    0x2050: v2050 = CALLER 
    0x2051: v2051(0x40) = CONST 
    0x2053: v2053 = MLOAD v2051(0x40)
    0x2055: v2055(0xffffffff) = CONST 
    0x205a: v205a(0x70a08231) = AND v2055(0xffffffff), v204b(0x70a08231)
    0x205b: v205b(0xe0) = CONST 
    0x205d: v205d(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL v205b(0xe0), v205a(0x70a08231)
    0x205f: MSTORE v2053, v205d(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x2060: v2060(0x4) = CONST 
    0x2062: v2062 = ADD v2060(0x4), v2053
    0x2065: v2065(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x207a: v207a = AND v2065(0xffffffffffffffffffffffffffffffffffffffff), v2050
    0x207b: v207b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2090: v2090 = AND v207b(0xffffffffffffffffffffffffffffffffffffffff), v207a
    0x2092: MSTORE v2062, v2090
    0x2093: v2093(0x20) = CONST 
    0x2095: v2095 = ADD v2093(0x20), v2062
    0x2099: v2099(0x20) = CONST 
    0x209b: v209b(0x40) = CONST 
    0x209d: v209d = MLOAD v209b(0x40)
    0x20a0: v20a0 = SUB v2095, v209d
    0x20a4: v20a4 = EXTCODESIZE v204a
    0x20a5: v20a5 = ISZERO v20a4
    0x20a7: v20a7 = ISZERO v20a5
    0x20a8: v20a8(0x20b0) = CONST 
    0x20ab: JUMPI v20a8(0x20b0), v20a7

    Begin block 0x20ac
    prev=[0x201e], succ=[]
    =================================
    0x20ac: v20ac(0x0) = CONST 
    0x20af: REVERT v20ac(0x0), v20ac(0x0)

    Begin block 0x20b0
    prev=[0x201e], succ=[0x20bb, 0x20c4]
    =================================
    0x20b2: v20b2 = GAS 
    0x20b3: v20b3 = STATICCALL v20b2, v204a, v209d, v20a0, v209d, v2099(0x20)
    0x20b4: v20b4 = ISZERO v20b3
    0x20b6: v20b6 = ISZERO v20b4
    0x20b7: v20b7(0x20c4) = CONST 
    0x20ba: JUMPI v20b7(0x20c4), v20b6

    Begin block 0x20bb
    prev=[0x20b0], succ=[]
    =================================
    0x20bb: v20bb = RETURNDATASIZE 
    0x20bc: v20bc(0x0) = CONST 
    0x20bf: RETURNDATACOPY v20bc(0x0), v20bc(0x0), v20bb
    0x20c0: v20c0 = RETURNDATASIZE 
    0x20c1: v20c1(0x0) = CONST 
    0x20c3: REVERT v20c1(0x0), v20c0

    Begin block 0x20c4
    prev=[0x20b0], succ=[0x20d6, 0x20da]
    =================================
    0x20c9: v20c9(0x40) = CONST 
    0x20cb: v20cb = MLOAD v20c9(0x40)
    0x20cc: v20cc = RETURNDATASIZE 
    0x20cd: v20cd(0x20) = CONST 
    0x20d0: v20d0 = LT v20cc, v20cd(0x20)
    0x20d1: v20d1 = ISZERO v20d0
    0x20d2: v20d2(0x20da) = CONST 
    0x20d5: JUMPI v20d2(0x20da), v20d1

    Begin block 0x20d6
    prev=[0x20c4], succ=[]
    =================================
    0x20d6: v20d6(0x0) = CONST 
    0x20d9: REVERT v20d6(0x0), v20d6(0x0)

    Begin block 0x20da
    prev=[0x20c4], succ=[0x20f6, 0x2163]
    =================================
    0x20dc: v20dc = ADD v20cb, v20cc
    0x20e0: v20e0 = MLOAD v20cb
    0x20e2: v20e2(0x20) = CONST 
    0x20e4: v20e4 = ADD v20e2(0x20), v20cb
    0x20f0: v20f0 = LT v20e0, v1ef4arg0
    0x20f1: v20f1 = ISZERO v20f0
    0x20f2: v20f2(0x2163) = CONST 
    0x20f5: JUMPI v20f2(0x2163), v20f1

    Begin block 0x20f6
    prev=[0x20da], succ=[]
    =================================
    0x20f6: v20f6(0x40) = CONST 
    0x20f8: v20f8 = MLOAD v20f6(0x40)
    0x20f9: v20f9(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x211b: MSTORE v20f8, v20f9(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x211c: v211c(0x4) = CONST 
    0x211e: v211e = ADD v211c(0x4), v20f8
    0x2121: v2121(0x20) = CONST 
    0x2123: v2123 = ADD v2121(0x20), v211e
    0x2126: v2126 = SUB v2123, v211e
    0x2128: MSTORE v211e, v2126
    0x2129: v2129(0x14) = CONST 
    0x212c: MSTORE v2123, v2129(0x14)
    0x212d: v212d(0x20) = CONST 
    0x212f: v212f = ADD v212d(0x20), v2123
    0x2131: v2131(0x696e73756666696369656e742062616c616e6365000000000000000000000000) = CONST 
    0x2153: MSTORE v212f, v2131(0x696e73756666696369656e742062616c616e6365000000000000000000000000)
    0x2155: v2155(0x20) = CONST 
    0x2157: v2157 = ADD v2155(0x20), v212f
    0x215b: v215b(0x40) = CONST 
    0x215d: v215d = MLOAD v215b(0x40)
    0x2160: v2160 = SUB v2157, v215d
    0x2162: REVERT v215d, v2160

    Begin block 0x2163
    prev=[0x20da], succ=[0x2212, 0x2216]
    =================================
    0x2164: v2164(0x0) = CONST 
    0x2167: v2167(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x217c: v217c = AND v2167(0xffffffffffffffffffffffffffffffffffffffff), v2024
    0x217d: v217d(0xdd62ed3e) = CONST 
    0x2182: v2182 = CALLER 
    0x2183: v2183 = ADDRESS 
    0x2184: v2184(0x40) = CONST 
    0x2186: v2186 = MLOAD v2184(0x40)
    0x2188: v2188(0xffffffff) = CONST 
    0x218d: v218d(0xdd62ed3e) = AND v2188(0xffffffff), v217d(0xdd62ed3e)
    0x218e: v218e(0xe0) = CONST 
    0x2190: v2190(0xdd62ed3e00000000000000000000000000000000000000000000000000000000) = SHL v218e(0xe0), v218d(0xdd62ed3e)
    0x2192: MSTORE v2186, v2190(0xdd62ed3e00000000000000000000000000000000000000000000000000000000)
    0x2193: v2193(0x4) = CONST 
    0x2195: v2195 = ADD v2193(0x4), v2186
    0x2198: v2198(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21ad: v21ad = AND v2198(0xffffffffffffffffffffffffffffffffffffffff), v2182
    0x21ae: v21ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21c3: v21c3 = AND v21ae(0xffffffffffffffffffffffffffffffffffffffff), v21ad
    0x21c5: MSTORE v2195, v21c3
    0x21c6: v21c6(0x20) = CONST 
    0x21c8: v21c8 = ADD v21c6(0x20), v2195
    0x21ca: v21ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21df: v21df = AND v21ca(0xffffffffffffffffffffffffffffffffffffffff), v2183
    0x21e0: v21e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21f5: v21f5 = AND v21e0(0xffffffffffffffffffffffffffffffffffffffff), v21df
    0x21f7: MSTORE v21c8, v21f5
    0x21f8: v21f8(0x20) = CONST 
    0x21fa: v21fa = ADD v21f8(0x20), v21c8
    0x21ff: v21ff(0x20) = CONST 
    0x2201: v2201(0x40) = CONST 
    0x2203: v2203 = MLOAD v2201(0x40)
    0x2206: v2206 = SUB v21fa, v2203
    0x220a: v220a = EXTCODESIZE v217c
    0x220b: v220b = ISZERO v220a
    0x220d: v220d = ISZERO v220b
    0x220e: v220e(0x2216) = CONST 
    0x2211: JUMPI v220e(0x2216), v220d

    Begin block 0x2212
    prev=[0x2163], succ=[]
    =================================
    0x2212: v2212(0x0) = CONST 
    0x2215: REVERT v2212(0x0), v2212(0x0)

    Begin block 0x2216
    prev=[0x2163], succ=[0x2221, 0x222a]
    =================================
    0x2218: v2218 = GAS 
    0x2219: v2219 = STATICCALL v2218, v217c, v2203, v2206, v2203, v21ff(0x20)
    0x221a: v221a = ISZERO v2219
    0x221c: v221c = ISZERO v221a
    0x221d: v221d(0x222a) = CONST 
    0x2220: JUMPI v221d(0x222a), v221c

    Begin block 0x2221
    prev=[0x2216], succ=[]
    =================================
    0x2221: v2221 = RETURNDATASIZE 
    0x2222: v2222(0x0) = CONST 
    0x2225: RETURNDATACOPY v2222(0x0), v2222(0x0), v2221
    0x2226: v2226 = RETURNDATASIZE 
    0x2227: v2227(0x0) = CONST 
    0x2229: REVERT v2227(0x0), v2226

    Begin block 0x222a
    prev=[0x2216], succ=[0x223c, 0x2240]
    =================================
    0x222f: v222f(0x40) = CONST 
    0x2231: v2231 = MLOAD v222f(0x40)
    0x2232: v2232 = RETURNDATASIZE 
    0x2233: v2233(0x20) = CONST 
    0x2236: v2236 = LT v2232, v2233(0x20)
    0x2237: v2237 = ISZERO v2236
    0x2238: v2238(0x2240) = CONST 
    0x223b: JUMPI v2238(0x2240), v2237

    Begin block 0x223c
    prev=[0x222a], succ=[]
    =================================
    0x223c: v223c(0x0) = CONST 
    0x223f: REVERT v223c(0x0), v223c(0x0)

    Begin block 0x2240
    prev=[0x222a], succ=[0x225c, 0x22c9]
    =================================
    0x2242: v2242 = ADD v2231, v2232
    0x2246: v2246 = MLOAD v2231
    0x2248: v2248(0x20) = CONST 
    0x224a: v224a = ADD v2248(0x20), v2231
    0x2256: v2256 = LT v2246, v1ef4arg0
    0x2257: v2257 = ISZERO v2256
    0x2258: v2258(0x22c9) = CONST 
    0x225b: JUMPI v2258(0x22c9), v2257

    Begin block 0x225c
    prev=[0x2240], succ=[]
    =================================
    0x225c: v225c(0x40) = CONST 
    0x225e: v225e = MLOAD v225c(0x40)
    0x225f: v225f(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x2281: MSTORE v225e, v225f(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x2282: v2282(0x4) = CONST 
    0x2284: v2284 = ADD v2282(0x4), v225e
    0x2287: v2287(0x20) = CONST 
    0x2289: v2289 = ADD v2287(0x20), v2284
    0x228c: v228c = SUB v2289, v2284
    0x228e: MSTORE v2284, v228c
    0x228f: v228f(0x16) = CONST 
    0x2292: MSTORE v2289, v228f(0x16)
    0x2293: v2293(0x20) = CONST 
    0x2295: v2295 = ADD v2293(0x20), v2289
    0x2297: v2297(0x696e73756666696369656e7420616c6c6f77616e636500000000000000000000) = CONST 
    0x22b9: MSTORE v2295, v2297(0x696e73756666696369656e7420616c6c6f77616e636500000000000000000000)
    0x22bb: v22bb(0x20) = CONST 
    0x22bd: v22bd = ADD v22bb(0x20), v2295
    0x22c1: v22c1(0x40) = CONST 
    0x22c3: v22c3 = MLOAD v22c1(0x40)
    0x22c6: v22c6 = SUB v22bd, v22c3
    0x22c8: REVERT v22c3, v22c6

    Begin block 0x22c9
    prev=[0x2240], succ=[0x2344, 0x2348]
    =================================
    0x22ca: v22ca(0x0) = CONST 
    0x22cd: v22cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22e2: v22e2 = AND v22cd(0xffffffffffffffffffffffffffffffffffffffff), v2024
    0x22e3: v22e3(0x70a08231) = CONST 
    0x22e8: v22e8 = ADDRESS 
    0x22e9: v22e9(0x40) = CONST 
    0x22eb: v22eb = MLOAD v22e9(0x40)
    0x22ed: v22ed(0xffffffff) = CONST 
    0x22f2: v22f2(0x70a08231) = AND v22ed(0xffffffff), v22e3(0x70a08231)
    0x22f3: v22f3(0xe0) = CONST 
    0x22f5: v22f5(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL v22f3(0xe0), v22f2(0x70a08231)
    0x22f7: MSTORE v22eb, v22f5(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x22f8: v22f8(0x4) = CONST 
    0x22fa: v22fa = ADD v22f8(0x4), v22eb
    0x22fd: v22fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2312: v2312 = AND v22fd(0xffffffffffffffffffffffffffffffffffffffff), v22e8
    0x2313: v2313(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2328: v2328 = AND v2313(0xffffffffffffffffffffffffffffffffffffffff), v2312
    0x232a: MSTORE v22fa, v2328
    0x232b: v232b(0x20) = CONST 
    0x232d: v232d = ADD v232b(0x20), v22fa
    0x2331: v2331(0x20) = CONST 
    0x2333: v2333(0x40) = CONST 
    0x2335: v2335 = MLOAD v2333(0x40)
    0x2338: v2338 = SUB v232d, v2335
    0x233c: v233c = EXTCODESIZE v22e2
    0x233d: v233d = ISZERO v233c
    0x233f: v233f = ISZERO v233d
    0x2340: v2340(0x2348) = CONST 
    0x2343: JUMPI v2340(0x2348), v233f

    Begin block 0x2344
    prev=[0x22c9], succ=[]
    =================================
    0x2344: v2344(0x0) = CONST 
    0x2347: REVERT v2344(0x0), v2344(0x0)

    Begin block 0x2348
    prev=[0x22c9], succ=[0x2353, 0x235c]
    =================================
    0x234a: v234a = GAS 
    0x234b: v234b = STATICCALL v234a, v22e2, v2335, v2338, v2335, v2331(0x20)
    0x234c: v234c = ISZERO v234b
    0x234e: v234e = ISZERO v234c
    0x234f: v234f(0x235c) = CONST 
    0x2352: JUMPI v234f(0x235c), v234e

    Begin block 0x2353
    prev=[0x2348], succ=[]
    =================================
    0x2353: v2353 = RETURNDATASIZE 
    0x2354: v2354(0x0) = CONST 
    0x2357: RETURNDATACOPY v2354(0x0), v2354(0x0), v2353
    0x2358: v2358 = RETURNDATASIZE 
    0x2359: v2359(0x0) = CONST 
    0x235b: REVERT v2359(0x0), v2358

    Begin block 0x235c
    prev=[0x2348], succ=[0x236e, 0x2372]
    =================================
    0x2361: v2361(0x40) = CONST 
    0x2363: v2363 = MLOAD v2361(0x40)
    0x2364: v2364 = RETURNDATASIZE 
    0x2365: v2365(0x20) = CONST 
    0x2368: v2368 = LT v2364, v2365(0x20)
    0x2369: v2369 = ISZERO v2368
    0x236a: v236a(0x2372) = CONST 
    0x236d: JUMPI v236a(0x2372), v2369

    Begin block 0x236e
    prev=[0x235c], succ=[]
    =================================
    0x236e: v236e(0x0) = CONST 
    0x2371: REVERT v236e(0x0), v236e(0x0)

    Begin block 0x2372
    prev=[0x235c], succ=[0x243e, 0x2442]
    =================================
    0x2374: v2374 = ADD v2363, v2364
    0x2378: v2378 = MLOAD v2363
    0x237a: v237a(0x20) = CONST 
    0x237c: v237c = ADD v237a(0x20), v2363
    0x2386: v2386(0x0) = CONST 
    0x2389: v2389(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x239e: v239e = AND v2389(0xffffffffffffffffffffffffffffffffffffffff), v2024
    0x239f: v239f(0x23b872dd) = CONST 
    0x23a4: v23a4 = CALLER 
    0x23a5: v23a5 = ADDRESS 
    0x23a7: v23a7(0x40) = CONST 
    0x23a9: v23a9 = MLOAD v23a7(0x40)
    0x23ab: v23ab(0xffffffff) = CONST 
    0x23b0: v23b0(0x23b872dd) = AND v23ab(0xffffffff), v239f(0x23b872dd)
    0x23b1: v23b1(0xe0) = CONST 
    0x23b3: v23b3(0x23b872dd00000000000000000000000000000000000000000000000000000000) = SHL v23b1(0xe0), v23b0(0x23b872dd)
    0x23b5: MSTORE v23a9, v23b3(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0x23b6: v23b6(0x4) = CONST 
    0x23b8: v23b8 = ADD v23b6(0x4), v23a9
    0x23bb: v23bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23d0: v23d0 = AND v23bb(0xffffffffffffffffffffffffffffffffffffffff), v23a4
    0x23d1: v23d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23e6: v23e6 = AND v23d1(0xffffffffffffffffffffffffffffffffffffffff), v23d0
    0x23e8: MSTORE v23b8, v23e6
    0x23e9: v23e9(0x20) = CONST 
    0x23eb: v23eb = ADD v23e9(0x20), v23b8
    0x23ed: v23ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2402: v2402 = AND v23ed(0xffffffffffffffffffffffffffffffffffffffff), v23a5
    0x2403: v2403(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2418: v2418 = AND v2403(0xffffffffffffffffffffffffffffffffffffffff), v2402
    0x241a: MSTORE v23eb, v2418
    0x241b: v241b(0x20) = CONST 
    0x241d: v241d = ADD v241b(0x20), v23eb
    0x2420: MSTORE v241d, v1ef4arg0
    0x2421: v2421(0x20) = CONST 
    0x2423: v2423 = ADD v2421(0x20), v241d
    0x2429: v2429(0x20) = CONST 
    0x242b: v242b(0x40) = CONST 
    0x242d: v242d = MLOAD v242b(0x40)
    0x2430: v2430 = SUB v2423, v242d
    0x2432: v2432(0x0) = CONST 
    0x2436: v2436 = EXTCODESIZE v239e
    0x2437: v2437 = ISZERO v2436
    0x2439: v2439 = ISZERO v2437
    0x243a: v243a(0x2442) = CONST 
    0x243d: JUMPI v243a(0x2442), v2439

    Begin block 0x243e
    prev=[0x2372], succ=[]
    =================================
    0x243e: v243e(0x0) = CONST 
    0x2441: REVERT v243e(0x0), v243e(0x0)

    Begin block 0x2442
    prev=[0x2372], succ=[0x244d, 0x2456]
    =================================
    0x2444: v2444 = GAS 
    0x2445: v2445 = CALL v2444, v239e, v2432(0x0), v242d, v2430, v242d, v2429(0x20)
    0x2446: v2446 = ISZERO v2445
    0x2448: v2448 = ISZERO v2446
    0x2449: v2449(0x2456) = CONST 
    0x244c: JUMPI v2449(0x2456), v2448

    Begin block 0x244d
    prev=[0x2442], succ=[]
    =================================
    0x244d: v244d = RETURNDATASIZE 
    0x244e: v244e(0x0) = CONST 
    0x2451: RETURNDATACOPY v244e(0x0), v244e(0x0), v244d
    0x2452: v2452 = RETURNDATASIZE 
    0x2453: v2453(0x0) = CONST 
    0x2455: REVERT v2453(0x0), v2452

    Begin block 0x2456
    prev=[0x2442], succ=[0x2468, 0x246c]
    =================================
    0x245b: v245b(0x40) = CONST 
    0x245d: v245d = MLOAD v245b(0x40)
    0x245e: v245e = RETURNDATASIZE 
    0x245f: v245f(0x20) = CONST 
    0x2462: v2462 = LT v245e, v245f(0x20)
    0x2463: v2463 = ISZERO v2462
    0x2464: v2464(0x246c) = CONST 
    0x2467: JUMPI v2464(0x246c), v2463

    Begin block 0x2468
    prev=[0x2456], succ=[]
    =================================
    0x2468: v2468(0x0) = CONST 
    0x246b: REVERT v2468(0x0), v2468(0x0)

    Begin block 0x246c
    prev=[0x2456], succ=[0x24fa, 0x24fe]
    =================================
    0x246e: v246e = ADD v245d, v245e
    0x2472: v2472 = MLOAD v245d
    0x2474: v2474(0x20) = CONST 
    0x2476: v2476 = ADD v2474(0x20), v245d
    0x2480: v2480(0x0) = CONST 
    0x2483: v2483(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2498: v2498 = AND v2483(0xffffffffffffffffffffffffffffffffffffffff), v2024
    0x2499: v2499(0x70a08231) = CONST 
    0x249e: v249e = ADDRESS 
    0x249f: v249f(0x40) = CONST 
    0x24a1: v24a1 = MLOAD v249f(0x40)
    0x24a3: v24a3(0xffffffff) = CONST 
    0x24a8: v24a8(0x70a08231) = AND v24a3(0xffffffff), v2499(0x70a08231)
    0x24a9: v24a9(0xe0) = CONST 
    0x24ab: v24ab(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL v24a9(0xe0), v24a8(0x70a08231)
    0x24ad: MSTORE v24a1, v24ab(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x24ae: v24ae(0x4) = CONST 
    0x24b0: v24b0 = ADD v24ae(0x4), v24a1
    0x24b3: v24b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24c8: v24c8 = AND v24b3(0xffffffffffffffffffffffffffffffffffffffff), v249e
    0x24c9: v24c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24de: v24de = AND v24c9(0xffffffffffffffffffffffffffffffffffffffff), v24c8
    0x24e0: MSTORE v24b0, v24de
    0x24e1: v24e1(0x20) = CONST 
    0x24e3: v24e3 = ADD v24e1(0x20), v24b0
    0x24e7: v24e7(0x20) = CONST 
    0x24e9: v24e9(0x40) = CONST 
    0x24eb: v24eb = MLOAD v24e9(0x40)
    0x24ee: v24ee = SUB v24e3, v24eb
    0x24f2: v24f2 = EXTCODESIZE v2498
    0x24f3: v24f3 = ISZERO v24f2
    0x24f5: v24f5 = ISZERO v24f3
    0x24f6: v24f6(0x24fe) = CONST 
    0x24f9: JUMPI v24f6(0x24fe), v24f5

    Begin block 0x24fa
    prev=[0x246c], succ=[]
    =================================
    0x24fa: v24fa(0x0) = CONST 
    0x24fd: REVERT v24fa(0x0), v24fa(0x0)

    Begin block 0x24fe
    prev=[0x246c], succ=[0x2509, 0x2512]
    =================================
    0x2500: v2500 = GAS 
    0x2501: v2501 = STATICCALL v2500, v2498, v24eb, v24ee, v24eb, v24e7(0x20)
    0x2502: v2502 = ISZERO v2501
    0x2504: v2504 = ISZERO v2502
    0x2505: v2505(0x2512) = CONST 
    0x2508: JUMPI v2505(0x2512), v2504

    Begin block 0x2509
    prev=[0x24fe], succ=[]
    =================================
    0x2509: v2509 = RETURNDATASIZE 
    0x250a: v250a(0x0) = CONST 
    0x250d: RETURNDATACOPY v250a(0x0), v250a(0x0), v2509
    0x250e: v250e = RETURNDATASIZE 
    0x250f: v250f(0x0) = CONST 
    0x2511: REVERT v250f(0x0), v250e

    Begin block 0x2512
    prev=[0x24fe], succ=[0x2524, 0x2528]
    =================================
    0x2517: v2517(0x40) = CONST 
    0x2519: v2519 = MLOAD v2517(0x40)
    0x251a: v251a = RETURNDATASIZE 
    0x251b: v251b(0x20) = CONST 
    0x251e: v251e = LT v251a, v251b(0x20)
    0x251f: v251f = ISZERO v251e
    0x2520: v2520(0x2528) = CONST 
    0x2523: JUMPI v2520(0x2528), v251f

    Begin block 0x2524
    prev=[0x2512], succ=[]
    =================================
    0x2524: v2524(0x0) = CONST 
    0x2527: REVERT v2524(0x0), v2524(0x0)

    Begin block 0x2528
    prev=[0x2512], succ=[0x2541, 0x25ae]
    =================================
    0x252a: v252a = ADD v2519, v251a
    0x252e: v252e = MLOAD v2519
    0x2530: v2530(0x20) = CONST 
    0x2532: v2532 = ADD v2530(0x20), v2519
    0x253d: v253d(0x25ae) = CONST 
    0x2540: JUMPI v253d(0x25ae), v2472

    Begin block 0x2541
    prev=[0x2528], succ=[]
    =================================
    0x2541: v2541(0x40) = CONST 
    0x2543: v2543 = MLOAD v2541(0x40)
    0x2544: v2544(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x2566: MSTORE v2543, v2544(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x2567: v2567(0x4) = CONST 
    0x2569: v2569 = ADD v2567(0x4), v2543
    0x256c: v256c(0x20) = CONST 
    0x256e: v256e = ADD v256c(0x20), v2569
    0x2571: v2571 = SUB v256e, v2569
    0x2573: MSTORE v2569, v2571
    0x2574: v2574(0x16) = CONST 
    0x2577: MSTORE v256e, v2574(0x16)
    0x2578: v2578(0x20) = CONST 
    0x257a: v257a = ADD v2578(0x20), v256e
    0x257c: v257c(0x7472616e73666572206f6620756e69206661696c656400000000000000000000) = CONST 
    0x259e: MSTORE v257a, v257c(0x7472616e73666572206f6620756e69206661696c656400000000000000000000)
    0x25a0: v25a0(0x20) = CONST 
    0x25a2: v25a2 = ADD v25a0(0x20), v257a
    0x25a6: v25a6(0x40) = CONST 
    0x25a8: v25a8 = MLOAD v25a6(0x40)
    0x25ab: v25ab = SUB v25a2, v25a8
    0x25ad: REVERT v25a8, v25ab

    Begin block 0x25ae
    prev=[0x2528], succ=[0x25b6, 0x2623]
    =================================
    0x25b1: v25b1 = GT v252e, v2378
    0x25b2: v25b2(0x2623) = CONST 
    0x25b5: JUMPI v25b2(0x2623), v25b1

    Begin block 0x25b6
    prev=[0x25ae], succ=[]
    =================================
    0x25b6: v25b6(0x40) = CONST 
    0x25b8: v25b8 = MLOAD v25b6(0x40)
    0x25b9: v25b9(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x25db: MSTORE v25b8, v25b9(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x25dc: v25dc(0x4) = CONST 
    0x25de: v25de = ADD v25dc(0x4), v25b8
    0x25e1: v25e1(0x20) = CONST 
    0x25e3: v25e3 = ADD v25e1(0x20), v25de
    0x25e6: v25e6 = SUB v25e3, v25de
    0x25e8: MSTORE v25de, v25e6
    0x25e9: v25e9(0x18) = CONST 
    0x25ec: MSTORE v25e3, v25e9(0x18)
    0x25ed: v25ed(0x20) = CONST 
    0x25ef: v25ef = ADD v25ed(0x20), v25e3
    0x25f1: v25f1(0x696e73756666696369656e7420756e692062616c616e63650000000000000000) = CONST 
    0x2613: MSTORE v25ef, v25f1(0x696e73756666696369656e7420756e692062616c616e63650000000000000000)
    0x2615: v2615(0x20) = CONST 
    0x2617: v2617 = ADD v2615(0x20), v25ef
    0x261b: v261b(0x40) = CONST 
    0x261d: v261d = MLOAD v261b(0x40)
    0x2620: v2620 = SUB v2617, v261d
    0x2622: REVERT v261d, v2620

    Begin block 0x2623
    prev=[0x25ae], succ=[0x26a6, 0x26aa]
    =================================
    0x2625: v2625(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x263a: v263a = AND v2625(0xffffffffffffffffffffffffffffffffffffffff), v2024
    0x263b: v263b(0x95ea7b3) = CONST 
    0x2642: v2642(0x40) = CONST 
    0x2644: v2644 = MLOAD v2642(0x40)
    0x2646: v2646(0xffffffff) = CONST 
    0x264b: v264b(0x95ea7b3) = AND v2646(0xffffffff), v263b(0x95ea7b3)
    0x264c: v264c(0xe0) = CONST 
    0x264e: v264e(0x95ea7b300000000000000000000000000000000000000000000000000000000) = SHL v264c(0xe0), v264b(0x95ea7b3)
    0x2650: MSTORE v2644, v264e(0x95ea7b300000000000000000000000000000000000000000000000000000000)
    0x2651: v2651(0x4) = CONST 
    0x2653: v2653 = ADD v2651(0x4), v2644
    0x2656: v2656(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x266b: v266b = AND v2656(0xffffffffffffffffffffffffffffffffffffffff), v2024
    0x266c: v266c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2681: v2681 = AND v266c(0xffffffffffffffffffffffffffffffffffffffff), v266b
    0x2683: MSTORE v2653, v2681
    0x2684: v2684(0x20) = CONST 
    0x2686: v2686 = ADD v2684(0x20), v2653
    0x2689: MSTORE v2686, v1ef4arg0
    0x268a: v268a(0x20) = CONST 
    0x268c: v268c = ADD v268a(0x20), v2686
    0x2691: v2691(0x20) = CONST 
    0x2693: v2693(0x40) = CONST 
    0x2695: v2695 = MLOAD v2693(0x40)
    0x2698: v2698 = SUB v268c, v2695
    0x269a: v269a(0x0) = CONST 
    0x269e: v269e = EXTCODESIZE v263a
    0x269f: v269f = ISZERO v269e
    0x26a1: v26a1 = ISZERO v269f
    0x26a2: v26a2(0x26aa) = CONST 
    0x26a5: JUMPI v26a2(0x26aa), v26a1

    Begin block 0x26a6
    prev=[0x2623], succ=[]
    =================================
    0x26a6: v26a6(0x0) = CONST 
    0x26a9: REVERT v26a6(0x0), v26a6(0x0)

    Begin block 0x26aa
    prev=[0x2623], succ=[0x26b5, 0x26be]
    =================================
    0x26ac: v26ac = GAS 
    0x26ad: v26ad = CALL v26ac, v263a, v269a(0x0), v2695, v2698, v2695, v2691(0x20)
    0x26ae: v26ae = ISZERO v26ad
    0x26b0: v26b0 = ISZERO v26ae
    0x26b1: v26b1(0x26be) = CONST 
    0x26b4: JUMPI v26b1(0x26be), v26b0

    Begin block 0x26b5
    prev=[0x26aa], succ=[]
    =================================
    0x26b5: v26b5 = RETURNDATASIZE 
    0x26b6: v26b6(0x0) = CONST 
    0x26b9: RETURNDATACOPY v26b6(0x0), v26b6(0x0), v26b5
    0x26ba: v26ba = RETURNDATASIZE 
    0x26bb: v26bb(0x0) = CONST 
    0x26bd: REVERT v26bb(0x0), v26ba

    Begin block 0x26be
    prev=[0x26aa], succ=[0x26d0, 0x26d4]
    =================================
    0x26c3: v26c3(0x40) = CONST 
    0x26c5: v26c5 = MLOAD v26c3(0x40)
    0x26c6: v26c6 = RETURNDATASIZE 
    0x26c7: v26c7(0x20) = CONST 
    0x26ca: v26ca = LT v26c6, v26c7(0x20)
    0x26cb: v26cb = ISZERO v26ca
    0x26cc: v26cc(0x26d4) = CONST 
    0x26cf: JUMPI v26cc(0x26d4), v26cb

    Begin block 0x26d0
    prev=[0x26be], succ=[]
    =================================
    0x26d0: v26d0(0x0) = CONST 
    0x26d3: REVERT v26d0(0x0), v26d0(0x0)

    Begin block 0x26d4
    prev=[0x26be], succ=[0x2715]
    =================================
    0x26d6: v26d6 = ADD v26c5, v26c6
    0x26da: v26da = MLOAD v26c5
    0x26dc: v26dc(0x20) = CONST 
    0x26de: v26de = ADD v26dc(0x20), v26c5
    0x26e7: v26e7(0x0) = CONST 
    0x26eb: v26eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2700: v2700 = AND v26eb(0xffffffffffffffffffffffffffffffffffffffff), v2024
    0x2701: v2701(0xf88bf15a) = CONST 
    0x2707: v2707(0x1) = CONST 
    0x270a: v270a(0x2715) = CONST 
    0x270d: v270d = TIMESTAMP 
    0x270e: v270e(0x708) = CONST 
    0x2711: v2711(0x3d45) = CONST 
    0x2714: v2714_0 = CALLPRIVATE v2711(0x3d45), v270e(0x708), v270d, v270a(0x2715)

    Begin block 0x2715
    prev=[0x26d4], succ=[0x275b, 0x275f]
    =================================
    0x2716: v2716(0x40) = CONST 
    0x2718: v2718 = MLOAD v2716(0x40)
    0x271a: v271a(0xffffffff) = CONST 
    0x271f: v271f = AND v271a(0xffffffff), v2701(0xf88bf15a)
    0x2720: v2720(0xe0) = CONST 
    0x2722: v2722 = SHL v2720(0xe0), v271f
    0x2724: MSTORE v2718, v2722
    0x2725: v2725(0x4) = CONST 
    0x2727: v2727 = ADD v2725(0x4), v2718
    0x272b: MSTORE v2727, v1ef4arg0
    0x272c: v272c(0x20) = CONST 
    0x272e: v272e = ADD v272c(0x20), v2727
    0x2731: MSTORE v272e, v2707(0x1)
    0x2732: v2732(0x20) = CONST 
    0x2734: v2734 = ADD v2732(0x20), v272e
    0x2737: MSTORE v2734, v2707(0x1)
    0x2738: v2738(0x20) = CONST 
    0x273a: v273a = ADD v2738(0x20), v2734
    0x273d: MSTORE v273a, v2714_0
    0x273e: v273e(0x20) = CONST 
    0x2740: v2740 = ADD v273e(0x20), v273a
    0x2747: v2747(0x40) = CONST 
    0x274a: v274a = MLOAD v2747(0x40)
    0x274d: v274d = SUB v2740, v274a
    0x274f: v274f(0x0) = CONST 
    0x2753: v2753 = EXTCODESIZE v2700
    0x2754: v2754 = ISZERO v2753
    0x2756: v2756 = ISZERO v2754
    0x2757: v2757(0x275f) = CONST 
    0x275a: JUMPI v2757(0x275f), v2756

    Begin block 0x275b
    prev=[0x2715], succ=[]
    =================================
    0x275b: v275b(0x0) = CONST 
    0x275e: REVERT v275b(0x0), v275b(0x0)

    Begin block 0x275f
    prev=[0x2715], succ=[0x276a, 0x2773]
    =================================
    0x2761: v2761 = GAS 
    0x2762: v2762 = CALL v2761, v2700, v274f(0x0), v274a, v274d, v274a, v2747(0x40)
    0x2763: v2763 = ISZERO v2762
    0x2765: v2765 = ISZERO v2763
    0x2766: v2766(0x2773) = CONST 
    0x2769: JUMPI v2766(0x2773), v2765

    Begin block 0x276a
    prev=[0x275f], succ=[]
    =================================
    0x276a: v276a = RETURNDATASIZE 
    0x276b: v276b(0x0) = CONST 
    0x276e: RETURNDATACOPY v276b(0x0), v276b(0x0), v276a
    0x276f: v276f = RETURNDATASIZE 
    0x2770: v2770(0x0) = CONST 
    0x2772: REVERT v2770(0x0), v276f

    Begin block 0x2773
    prev=[0x275f], succ=[0x2785, 0x2789]
    =================================
    0x2778: v2778(0x40) = CONST 
    0x277a: v277a = MLOAD v2778(0x40)
    0x277b: v277b = RETURNDATASIZE 
    0x277c: v277c(0x40) = CONST 
    0x277f: v277f = LT v277b, v277c(0x40)
    0x2780: v2780 = ISZERO v277f
    0x2781: v2781(0x2789) = CONST 
    0x2784: JUMPI v2781(0x2789), v2780

    Begin block 0x2785
    prev=[0x2773], succ=[]
    =================================
    0x2785: v2785(0x0) = CONST 
    0x2788: REVERT v2785(0x0), v2785(0x0)

    Begin block 0x2789
    prev=[0x2773], succ=[0x284d, 0x2851]
    =================================
    0x278b: v278b = ADD v277a, v277b
    0x278f: v278f = MLOAD v277a
    0x2791: v2791(0x20) = CONST 
    0x2793: v2793 = ADD v2791(0x20), v277a
    0x2799: v2799 = MLOAD v2793
    0x279b: v279b(0x20) = CONST 
    0x279d: v279d = ADD v279b(0x20), v2793
    0x27aa: v27aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27bf: v27bf = AND v27aa(0xffffffffffffffffffffffffffffffffffffffff), v1f2f
    0x27c0: v27c0(0x95ea7b3) = CONST 
    0x27c5: v27c5(0x3a) = CONST 
    0x27c7: v27c7(0x0) = CONST 
    0x27ca: v27ca = SLOAD v27c5(0x3a)
    0x27cc: v27cc(0x100) = CONST 
    0x27cf: v27cf(0x1) = EXP v27cc(0x100), v27c7(0x0)
    0x27d1: v27d1 = DIV v27ca, v27cf(0x1)
    0x27d2: v27d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27e7: v27e7 = AND v27d2(0xffffffffffffffffffffffffffffffffffffffff), v27d1
    0x27e9: v27e9(0x40) = CONST 
    0x27eb: v27eb = MLOAD v27e9(0x40)
    0x27ed: v27ed(0xffffffff) = CONST 
    0x27f2: v27f2(0x95ea7b3) = AND v27ed(0xffffffff), v27c0(0x95ea7b3)
    0x27f3: v27f3(0xe0) = CONST 
    0x27f5: v27f5(0x95ea7b300000000000000000000000000000000000000000000000000000000) = SHL v27f3(0xe0), v27f2(0x95ea7b3)
    0x27f7: MSTORE v27eb, v27f5(0x95ea7b300000000000000000000000000000000000000000000000000000000)
    0x27f8: v27f8(0x4) = CONST 
    0x27fa: v27fa = ADD v27f8(0x4), v27eb
    0x27fd: v27fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2812: v2812 = AND v27fd(0xffffffffffffffffffffffffffffffffffffffff), v27e7
    0x2813: v2813(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2828: v2828 = AND v2813(0xffffffffffffffffffffffffffffffffffffffff), v2812
    0x282a: MSTORE v27fa, v2828
    0x282b: v282b(0x20) = CONST 
    0x282d: v282d = ADD v282b(0x20), v27fa
    0x2830: MSTORE v282d, v2799
    0x2831: v2831(0x20) = CONST 
    0x2833: v2833 = ADD v2831(0x20), v282d
    0x2838: v2838(0x20) = CONST 
    0x283a: v283a(0x40) = CONST 
    0x283c: v283c = MLOAD v283a(0x40)
    0x283f: v283f = SUB v2833, v283c
    0x2841: v2841(0x0) = CONST 
    0x2845: v2845 = EXTCODESIZE v27bf
    0x2846: v2846 = ISZERO v2845
    0x2848: v2848 = ISZERO v2846
    0x2849: v2849(0x2851) = CONST 
    0x284c: JUMPI v2849(0x2851), v2848

    Begin block 0x284d
    prev=[0x2789], succ=[]
    =================================
    0x284d: v284d(0x0) = CONST 
    0x2850: REVERT v284d(0x0), v284d(0x0)

    Begin block 0x2851
    prev=[0x2789], succ=[0x285c, 0x2865]
    =================================
    0x2853: v2853 = GAS 
    0x2854: v2854 = CALL v2853, v27bf, v2841(0x0), v283c, v283f, v283c, v2838(0x20)
    0x2855: v2855 = ISZERO v2854
    0x2857: v2857 = ISZERO v2855
    0x2858: v2858(0x2865) = CONST 
    0x285b: JUMPI v2858(0x2865), v2857

    Begin block 0x285c
    prev=[0x2851], succ=[]
    =================================
    0x285c: v285c = RETURNDATASIZE 
    0x285d: v285d(0x0) = CONST 
    0x2860: RETURNDATACOPY v285d(0x0), v285d(0x0), v285c
    0x2861: v2861 = RETURNDATASIZE 
    0x2862: v2862(0x0) = CONST 
    0x2864: REVERT v2862(0x0), v2861

    Begin block 0x2865
    prev=[0x2851], succ=[0x2877, 0x287b]
    =================================
    0x286a: v286a(0x40) = CONST 
    0x286c: v286c = MLOAD v286a(0x40)
    0x286d: v286d = RETURNDATASIZE 
    0x286e: v286e(0x20) = CONST 
    0x2871: v2871 = LT v286d, v286e(0x20)
    0x2872: v2872 = ISZERO v2871
    0x2873: v2873(0x287b) = CONST 
    0x2876: JUMPI v2873(0x287b), v2872

    Begin block 0x2877
    prev=[0x2865], succ=[]
    =================================
    0x2877: v2877(0x0) = CONST 
    0x287a: REVERT v2877(0x0), v2877(0x0)

    Begin block 0x287b
    prev=[0x2865], succ=[0x29bc, 0x29c0]
    =================================
    0x287d: v287d = ADD v286c, v286d
    0x2881: v2881 = MLOAD v286c
    0x2883: v2883(0x20) = CONST 
    0x2885: v2885 = ADD v2883(0x20), v286c
    0x288e: v288e(0x0) = CONST 
    0x2890: v2890(0x35) = CONST 
    0x2892: v2892(0x0) = CONST 
    0x2895: v2895 = SLOAD v2890(0x35)
    0x2897: v2897(0x100) = CONST 
    0x289a: v289a(0x1) = EXP v2897(0x100), v2892(0x0)
    0x289c: v289c = DIV v2895, v289a(0x1)
    0x289d: v289d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28b2: v28b2 = AND v289d(0xffffffffffffffffffffffffffffffffffffffff), v289c
    0x28b3: v28b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28c8: v28c8 = AND v28b3(0xffffffffffffffffffffffffffffffffffffffff), v28b2
    0x28c9: v28c9(0x85e2c5b) = CONST 
    0x28ce: v28ce(0x37) = CONST 
    0x28d0: v28d0(0x0) = CONST 
    0x28d3: v28d3 = SLOAD v28ce(0x37)
    0x28d5: v28d5(0x100) = CONST 
    0x28d8: v28d8(0x1) = EXP v28d5(0x100), v28d0(0x0)
    0x28da: v28da = DIV v28d3, v28d8(0x1)
    0x28db: v28db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28f0: v28f0 = AND v28db(0xffffffffffffffffffffffffffffffffffffffff), v28da
    0x28f1: v28f1(0x39) = CONST 
    0x28f3: v28f3(0x0) = CONST 
    0x28f6: v28f6 = SLOAD v28f1(0x39)
    0x28f8: v28f8(0x100) = CONST 
    0x28fb: v28fb(0x1) = EXP v28f8(0x100), v28f3(0x0)
    0x28fd: v28fd = DIV v28f6, v28fb(0x1)
    0x28fe: v28fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2913: v2913 = AND v28fe(0xffffffffffffffffffffffffffffffffffffffff), v28fd
    0x2915: v2915(0x1) = CONST 
    0x2917: v2917(0x0) = CONST 
    0x2919: v2919(0x40) = CONST 
    0x291b: v291b = MLOAD v2919(0x40)
    0x291d: v291d(0xffffffff) = CONST 
    0x2922: v2922(0x85e2c5b) = AND v291d(0xffffffff), v28c9(0x85e2c5b)
    0x2923: v2923(0xe0) = CONST 
    0x2925: v2925(0x85e2c5b00000000000000000000000000000000000000000000000000000000) = SHL v2923(0xe0), v2922(0x85e2c5b)
    0x2927: MSTORE v291b, v2925(0x85e2c5b00000000000000000000000000000000000000000000000000000000)
    0x2928: v2928(0x4) = CONST 
    0x292a: v292a = ADD v2928(0x4), v291b
    0x292d: v292d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2942: v2942 = AND v292d(0xffffffffffffffffffffffffffffffffffffffff), v28f0
    0x2943: v2943(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2958: v2958 = AND v2943(0xffffffffffffffffffffffffffffffffffffffff), v2942
    0x295a: MSTORE v292a, v2958
    0x295b: v295b(0x20) = CONST 
    0x295d: v295d = ADD v295b(0x20), v292a
    0x295f: v295f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2974: v2974 = AND v295f(0xffffffffffffffffffffffffffffffffffffffff), v2913
    0x2975: v2975(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x298a: v298a = AND v2975(0xffffffffffffffffffffffffffffffffffffffff), v2974
    0x298c: MSTORE v295d, v298a
    0x298d: v298d(0x20) = CONST 
    0x298f: v298f = ADD v298d(0x20), v295d
    0x2992: MSTORE v298f, v2799
    0x2993: v2993(0x20) = CONST 
    0x2995: v2995 = ADD v2993(0x20), v298f
    0x2998: MSTORE v2995, v2915(0x1)
    0x2999: v2999(0x20) = CONST 
    0x299b: v299b = ADD v2999(0x20), v2995
    0x299e: MSTORE v299b, v2917(0x0)
    0x299f: v299f(0x20) = CONST 
    0x29a1: v29a1 = ADD v299f(0x20), v299b
    0x29a9: v29a9(0x0) = CONST 
    0x29ab: v29ab(0x40) = CONST 
    0x29ad: v29ad = MLOAD v29ab(0x40)
    0x29b0: v29b0 = SUB v29a1, v29ad
    0x29b4: v29b4 = EXTCODESIZE v28c8
    0x29b5: v29b5 = ISZERO v29b4
    0x29b7: v29b7 = ISZERO v29b5
    0x29b8: v29b8(0x29c0) = CONST 
    0x29bb: JUMPI v29b8(0x29c0), v29b7

    Begin block 0x29bc
    prev=[0x287b], succ=[]
    =================================
    0x29bc: v29bc(0x0) = CONST 
    0x29bf: REVERT v29bc(0x0), v29bc(0x0)

    Begin block 0x29c0
    prev=[0x287b], succ=[0x29cb, 0x29d4]
    =================================
    0x29c2: v29c2 = GAS 
    0x29c3: v29c3 = STATICCALL v29c2, v28c8, v29ad, v29b0, v29ad, v29a9(0x0)
    0x29c4: v29c4 = ISZERO v29c3
    0x29c6: v29c6 = ISZERO v29c4
    0x29c7: v29c7(0x29d4) = CONST 
    0x29ca: JUMPI v29c7(0x29d4), v29c6

    Begin block 0x29cb
    prev=[0x29c0], succ=[]
    =================================
    0x29cb: v29cb = RETURNDATASIZE 
    0x29cc: v29cc(0x0) = CONST 
    0x29cf: RETURNDATACOPY v29cc(0x0), v29cc(0x0), v29cb
    0x29d0: v29d0 = RETURNDATASIZE 
    0x29d1: v29d1(0x0) = CONST 
    0x29d3: REVERT v29d1(0x0), v29d0

    Begin block 0x29d4
    prev=[0x29c0], succ=[0x29fa, 0x29fe]
    =================================
    0x29d9: v29d9(0x40) = CONST 
    0x29db: v29db = MLOAD v29d9(0x40)
    0x29dc: v29dc = RETURNDATASIZE 
    0x29dd: v29dd(0x0) = CONST 
    0x29e0: RETURNDATACOPY v29db, v29dd(0x0), v29dc
    0x29e1: v29e1 = RETURNDATASIZE 
    0x29e2: v29e2(0x1f) = CONST 
    0x29e4: v29e4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v29e2(0x1f)
    0x29e5: v29e5(0x1f) = CONST 
    0x29e8: v29e8 = ADD v29e1, v29e5(0x1f)
    0x29e9: v29e9 = AND v29e8, v29e4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x29eb: v29eb = ADD v29db, v29e9
    0x29ed: v29ed(0x40) = CONST 
    0x29ef: MSTORE v29ed(0x40), v29eb
    0x29f1: v29f1(0x40) = CONST 
    0x29f4: v29f4 = LT v29e1, v29f1(0x40)
    0x29f5: v29f5 = ISZERO v29f4
    0x29f6: v29f6(0x29fe) = CONST 
    0x29f9: JUMPI v29f6(0x29fe), v29f5

    Begin block 0x29fa
    prev=[0x29d4], succ=[]
    =================================
    0x29fa: v29fa(0x0) = CONST 
    0x29fd: REVERT v29fa(0x0), v29fa(0x0)

    Begin block 0x29fe
    prev=[0x29d4], succ=[0x2a24, 0x2a28]
    =================================
    0x2a00: v2a00 = ADD v29db, v29e1
    0x2a04: v2a04 = MLOAD v29db
    0x2a06: v2a06(0x20) = CONST 
    0x2a08: v2a08 = ADD v2a06(0x20), v29db
    0x2a0e: v2a0e = MLOAD v2a08
    0x2a0f: v2a0f(0x40) = CONST 
    0x2a11: v2a11 = MLOAD v2a0f(0x40)
    0x2a17: v2a17(0x100000000) = CONST 
    0x2a1e: v2a1e = GT v2a0e, v2a17(0x100000000)
    0x2a1f: v2a1f = ISZERO v2a1e
    0x2a20: v2a20(0x2a28) = CONST 
    0x2a23: JUMPI v2a20(0x2a28), v2a1f

    Begin block 0x2a24
    prev=[0x29fe], succ=[]
    =================================
    0x2a24: v2a24(0x0) = CONST 
    0x2a27: REVERT v2a24(0x0), v2a24(0x0)

    Begin block 0x2a28
    prev=[0x29fe], succ=[0x2a3a, 0x2a3e]
    =================================
    0x2a2b: v2a2b = ADD v2a0e, v29db
    0x2a2e: v2a2e(0x20) = CONST 
    0x2a31: v2a31 = ADD v2a2b, v2a2e(0x20)
    0x2a34: v2a34 = GT v2a31, v2a00
    0x2a35: v2a35 = ISZERO v2a34
    0x2a36: v2a36(0x2a3e) = CONST 
    0x2a39: JUMPI v2a36(0x2a3e), v2a35

    Begin block 0x2a3a
    prev=[0x2a28], succ=[]
    =================================
    0x2a3a: v2a3a(0x0) = CONST 
    0x2a3d: REVERT v2a3a(0x0), v2a3a(0x0)

    Begin block 0x2a3e
    prev=[0x2a28], succ=[0x2a57, 0x2a5b]
    =================================
    0x2a40: v2a40 = MLOAD v2a2b
    0x2a42: v2a42(0x20) = CONST 
    0x2a45: v2a45 = MUL v2a40, v2a42(0x20)
    0x2a47: v2a47 = ADD v2a31, v2a45
    0x2a48: v2a48 = GT v2a47, v2a00
    0x2a49: v2a49(0x100000000) = CONST 
    0x2a50: v2a50 = GT v2a40, v2a49(0x100000000)
    0x2a51: v2a51 = OR v2a50, v2a48
    0x2a52: v2a52 = ISZERO v2a51
    0x2a53: v2a53(0x2a5b) = CONST 
    0x2a56: JUMPI v2a53(0x2a5b), v2a52

    Begin block 0x2a57
    prev=[0x2a3e], succ=[]
    =================================
    0x2a57: v2a57(0x0) = CONST 
    0x2a5a: REVERT v2a57(0x0), v2a57(0x0)

    Begin block 0x2a5b
    prev=[0x2a3e], succ=[0x2a77]
    =================================
    0x2a5e: MSTORE v2a11, v2a40
    0x2a5f: v2a5f(0x20) = CONST 
    0x2a62: v2a62 = ADD v2a11, v2a5f(0x20)
    0x2a69: v2a69 = MLOAD v2a2b
    0x2a6b: v2a6b(0x20) = CONST 
    0x2a6d: v2a6d = ADD v2a6b(0x20), v2a2b
    0x2a6f: v2a6f(0x20) = CONST 
    0x2a71: v2a71 = MUL v2a6f(0x20), v2a69
    0x2a75: v2a75(0x0) = CONST 
    0xaa68: vaa68(0x2a77) = CONST 
    0xaa88: JUMP vaa68(0x2a77)

    Begin block 0x2a77
    prev=[0x2a5b, 0x2a80], succ=[0x2a80, 0x2a92]
    =================================
    0x2a77_0x0: v2a77_0 = PHI v2a75(0x0), v2a8b
    0x2a7a: v2a7a = LT v2a77_0, v2a71
    0x2a7b: v2a7b = ISZERO v2a7a
    0x2a7c: v2a7c(0x2a92) = CONST 
    0x2a7f: JUMPI v2a7c(0x2a92), v2a7b

    Begin block 0x2a80
    prev=[0x2a77], succ=[0x2a77]
    =================================
    0x2a80_0x0: v2a80_0 = PHI v2a75(0x0), v2a8b
    0x2a82: v2a82 = ADD v2a6d, v2a80_0
    0x2a83: v2a83 = MLOAD v2a82
    0x2a86: v2a86 = ADD v2a62, v2a80_0
    0x2a87: MSTORE v2a86, v2a83
    0x2a88: v2a88(0x20) = CONST 
    0x2a8b: v2a8b = ADD v2a80_0, v2a88(0x20)
    0x2a8e: v2a8e(0x2a77) = CONST 
    0x2a91: JUMP v2a8e(0x2a77)

    Begin block 0x2a92
    prev=[0x2a77], succ=[0x2bda, 0x2bde]
    =================================
    0x2a99: v2a99 = ADD v2a71, v2a62
    0x2a9a: v2a9a(0x40) = CONST 
    0x2a9c: MSTORE v2a9a(0x40), v2a99
    0x2aa3: v2aa3(0x35) = CONST 
    0x2aa5: v2aa5(0x0) = CONST 
    0x2aa8: v2aa8 = SLOAD v2aa3(0x35)
    0x2aaa: v2aaa(0x100) = CONST 
    0x2aad: v2aad(0x1) = EXP v2aaa(0x100), v2aa5(0x0)
    0x2aaf: v2aaf = DIV v2aa8, v2aad(0x1)
    0x2ab0: v2ab0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ac5: v2ac5 = AND v2ab0(0xffffffffffffffffffffffffffffffffffffffff), v2aaf
    0x2ac6: v2ac6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2adb: v2adb = AND v2ac6(0xffffffffffffffffffffffffffffffffffffffff), v2ac5
    0x2adc: v2adc(0x6b9589aa) = CONST 
    0x2ae1: v2ae1(0x0) = CONST 
    0x2ae3: v2ae3(0x37) = CONST 
    0x2ae5: v2ae5(0x0) = CONST 
    0x2ae8: v2ae8 = SLOAD v2ae3(0x37)
    0x2aea: v2aea(0x100) = CONST 
    0x2aed: v2aed(0x1) = EXP v2aea(0x100), v2ae5(0x0)
    0x2aef: v2aef = DIV v2ae8, v2aed(0x1)
    0x2af0: v2af0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b05: v2b05 = AND v2af0(0xffffffffffffffffffffffffffffffffffffffff), v2aef
    0x2b06: v2b06(0x39) = CONST 
    0x2b08: v2b08(0x0) = CONST 
    0x2b0b: v2b0b = SLOAD v2b06(0x39)
    0x2b0d: v2b0d(0x100) = CONST 
    0x2b10: v2b10(0x1) = EXP v2b0d(0x100), v2b08(0x0)
    0x2b12: v2b12 = DIV v2b0b, v2b10(0x1)
    0x2b13: v2b13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b28: v2b28 = AND v2b13(0xffffffffffffffffffffffffffffffffffffffff), v2b12
    0x2b2b: v2b2b(0x1) = CONST 
    0x2b2d: v2b2d(0x0) = CONST 
    0x2b2f: v2b2f(0x40) = CONST 
    0x2b31: v2b31 = MLOAD v2b2f(0x40)
    0x2b33: v2b33(0xffffffff) = CONST 
    0x2b38: v2b38(0x6b9589aa) = AND v2b33(0xffffffff), v2adc(0x6b9589aa)
    0x2b39: v2b39(0xe0) = CONST 
    0x2b3b: v2b3b(0x6b9589aa00000000000000000000000000000000000000000000000000000000) = SHL v2b39(0xe0), v2b38(0x6b9589aa)
    0x2b3d: MSTORE v2b31, v2b3b(0x6b9589aa00000000000000000000000000000000000000000000000000000000)
    0x2b3e: v2b3e(0x4) = CONST 
    0x2b40: v2b40 = ADD v2b3e(0x4), v2b31
    0x2b43: v2b43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b58: v2b58 = AND v2b43(0xffffffffffffffffffffffffffffffffffffffff), v2b05
    0x2b59: v2b59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b6e: v2b6e = AND v2b59(0xffffffffffffffffffffffffffffffffffffffff), v2b58
    0x2b70: MSTORE v2b40, v2b6e
    0x2b71: v2b71(0x20) = CONST 
    0x2b73: v2b73 = ADD v2b71(0x20), v2b40
    0x2b75: v2b75(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b8a: v2b8a = AND v2b75(0xffffffffffffffffffffffffffffffffffffffff), v2b28
    0x2b8b: v2b8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ba0: v2ba0 = AND v2b8b(0xffffffffffffffffffffffffffffffffffffffff), v2b8a
    0x2ba2: MSTORE v2b73, v2ba0
    0x2ba3: v2ba3(0x20) = CONST 
    0x2ba5: v2ba5 = ADD v2ba3(0x20), v2b73
    0x2ba8: MSTORE v2ba5, v2799
    0x2ba9: v2ba9(0x20) = CONST 
    0x2bab: v2bab = ADD v2ba9(0x20), v2ba5
    0x2bae: MSTORE v2bab, v2a04
    0x2baf: v2baf(0x20) = CONST 
    0x2bb1: v2bb1 = ADD v2baf(0x20), v2bab
    0x2bb4: MSTORE v2bb1, v2b2b(0x1)
    0x2bb5: v2bb5(0x20) = CONST 
    0x2bb7: v2bb7 = ADD v2bb5(0x20), v2bb1
    0x2bba: MSTORE v2bb7, v2b2d(0x0)
    0x2bbb: v2bbb(0x20) = CONST 
    0x2bbd: v2bbd = ADD v2bbb(0x20), v2bb7
    0x2bc6: v2bc6(0x0) = CONST 
    0x2bc8: v2bc8(0x40) = CONST 
    0x2bca: v2bca = MLOAD v2bc8(0x40)
    0x2bcd: v2bcd = SUB v2bbd, v2bca
    0x2bd2: v2bd2 = EXTCODESIZE v2adb
    0x2bd3: v2bd3 = ISZERO v2bd2
    0x2bd5: v2bd5 = ISZERO v2bd3
    0x2bd6: v2bd6(0x2bde) = CONST 
    0x2bd9: JUMPI v2bd6(0x2bde), v2bd5

    Begin block 0x2bda
    prev=[0x2a92], succ=[]
    =================================
    0x2bda: v2bda(0x0) = CONST 
    0x2bdd: REVERT v2bda(0x0), v2bda(0x0)

    Begin block 0x2bde
    prev=[0x2a92], succ=[0x2be9, 0x2bf2]
    =================================
    0x2be0: v2be0 = GAS 
    0x2be1: v2be1 = CALL v2be0, v2adb, v2ae1(0x0), v2bca, v2bcd, v2bca, v2bc6(0x0)
    0x2be2: v2be2 = ISZERO v2be1
    0x2be4: v2be4 = ISZERO v2be2
    0x2be5: v2be5(0x2bf2) = CONST 
    0x2be8: JUMPI v2be5(0x2bf2), v2be4

    Begin block 0x2be9
    prev=[0x2bde], succ=[]
    =================================
    0x2be9: v2be9 = RETURNDATASIZE 
    0x2bea: v2bea(0x0) = CONST 
    0x2bed: RETURNDATACOPY v2bea(0x0), v2bea(0x0), v2be9
    0x2bee: v2bee = RETURNDATASIZE 
    0x2bef: v2bef(0x0) = CONST 
    0x2bf1: REVERT v2bef(0x0), v2bee

    Begin block 0x2bf2
    prev=[0x2bde], succ=[0x2c9d, 0x2ca1]
    =================================
    0x2bf9: v2bf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c0e: v2c0e = AND v2bf9(0xffffffffffffffffffffffffffffffffffffffff), v1f2f
    0x2c0f: v2c0f(0x95ea7b3) = CONST 
    0x2c14: v2c14(0x3a) = CONST 
    0x2c16: v2c16(0x0) = CONST 
    0x2c19: v2c19 = SLOAD v2c14(0x3a)
    0x2c1b: v2c1b(0x100) = CONST 
    0x2c1e: v2c1e(0x1) = EXP v2c1b(0x100), v2c16(0x0)
    0x2c20: v2c20 = DIV v2c19, v2c1e(0x1)
    0x2c21: v2c21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c36: v2c36 = AND v2c21(0xffffffffffffffffffffffffffffffffffffffff), v2c20
    0x2c37: v2c37(0x0) = CONST 
    0x2c39: v2c39(0x40) = CONST 
    0x2c3b: v2c3b = MLOAD v2c39(0x40)
    0x2c3d: v2c3d(0xffffffff) = CONST 
    0x2c42: v2c42(0x95ea7b3) = AND v2c3d(0xffffffff), v2c0f(0x95ea7b3)
    0x2c43: v2c43(0xe0) = CONST 
    0x2c45: v2c45(0x95ea7b300000000000000000000000000000000000000000000000000000000) = SHL v2c43(0xe0), v2c42(0x95ea7b3)
    0x2c47: MSTORE v2c3b, v2c45(0x95ea7b300000000000000000000000000000000000000000000000000000000)
    0x2c48: v2c48(0x4) = CONST 
    0x2c4a: v2c4a = ADD v2c48(0x4), v2c3b
    0x2c4d: v2c4d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c62: v2c62 = AND v2c4d(0xffffffffffffffffffffffffffffffffffffffff), v2c36
    0x2c63: v2c63(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c78: v2c78 = AND v2c63(0xffffffffffffffffffffffffffffffffffffffff), v2c62
    0x2c7a: MSTORE v2c4a, v2c78
    0x2c7b: v2c7b(0x20) = CONST 
    0x2c7d: v2c7d = ADD v2c7b(0x20), v2c4a
    0x2c80: MSTORE v2c7d, v2c37(0x0)
    0x2c81: v2c81(0x20) = CONST 
    0x2c83: v2c83 = ADD v2c81(0x20), v2c7d
    0x2c88: v2c88(0x20) = CONST 
    0x2c8a: v2c8a(0x40) = CONST 
    0x2c8c: v2c8c = MLOAD v2c8a(0x40)
    0x2c8f: v2c8f = SUB v2c83, v2c8c
    0x2c91: v2c91(0x0) = CONST 
    0x2c95: v2c95 = EXTCODESIZE v2c0e
    0x2c96: v2c96 = ISZERO v2c95
    0x2c98: v2c98 = ISZERO v2c96
    0x2c99: v2c99(0x2ca1) = CONST 
    0x2c9c: JUMPI v2c99(0x2ca1), v2c98

    Begin block 0x2c9d
    prev=[0x2bf2], succ=[]
    =================================
    0x2c9d: v2c9d(0x0) = CONST 
    0x2ca0: REVERT v2c9d(0x0), v2c9d(0x0)

    Begin block 0x2ca1
    prev=[0x2bf2], succ=[0x2cac, 0x2cb5]
    =================================
    0x2ca3: v2ca3 = GAS 
    0x2ca4: v2ca4 = CALL v2ca3, v2c0e, v2c91(0x0), v2c8c, v2c8f, v2c8c, v2c88(0x20)
    0x2ca5: v2ca5 = ISZERO v2ca4
    0x2ca7: v2ca7 = ISZERO v2ca5
    0x2ca8: v2ca8(0x2cb5) = CONST 
    0x2cab: JUMPI v2ca8(0x2cb5), v2ca7

    Begin block 0x2cac
    prev=[0x2ca1], succ=[]
    =================================
    0x2cac: v2cac = RETURNDATASIZE 
    0x2cad: v2cad(0x0) = CONST 
    0x2cb0: RETURNDATACOPY v2cad(0x0), v2cad(0x0), v2cac
    0x2cb1: v2cb1 = RETURNDATASIZE 
    0x2cb2: v2cb2(0x0) = CONST 
    0x2cb4: REVERT v2cb2(0x0), v2cb1

    Begin block 0x2cb5
    prev=[0x2ca1], succ=[0x2cc7, 0x2ccb]
    =================================
    0x2cba: v2cba(0x40) = CONST 
    0x2cbc: v2cbc = MLOAD v2cba(0x40)
    0x2cbd: v2cbd = RETURNDATASIZE 
    0x2cbe: v2cbe(0x20) = CONST 
    0x2cc1: v2cc1 = LT v2cbd, v2cbe(0x20)
    0x2cc2: v2cc2 = ISZERO v2cc1
    0x2cc3: v2cc3(0x2ccb) = CONST 
    0x2cc6: JUMPI v2cc3(0x2ccb), v2cc2

    Begin block 0x2cc7
    prev=[0x2cb5], succ=[]
    =================================
    0x2cc7: v2cc7(0x0) = CONST 
    0x2cca: REVERT v2cc7(0x0), v2cc7(0x0)

    Begin block 0x2ccb
    prev=[0x2cb5], succ=[0x2ce9]
    =================================
    0x2ccd: v2ccd = ADD v2cbc, v2cbd
    0x2cd1: v2cd1 = MLOAD v2cbc
    0x2cd3: v2cd3(0x20) = CONST 
    0x2cd5: v2cd5 = ADD v2cd3(0x20), v2cbc
    0x2cde: v2cde(0x0) = CONST 
    0x2ce0: v2ce0(0x2ce9) = CONST 
    0x2ce5: v2ce5(0x3d45) = CONST 
    0x2ce8: v2ce8_0 = CALLPRIVATE v2ce5(0x3d45), v2a04, v278f, v2ce0(0x2ce9)

    Begin block 0x2ce9
    prev=[0x2ccb], succ=[0x2d28, 0x2d31]
    =================================
    0x2ced: v2ced(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d02: v2d02 = AND v2ced(0xffffffffffffffffffffffffffffffffffffffff), v1ef4arg1
    0x2d03: v2d03(0x8fc) = CONST 
    0x2d09: v2d09 = ISZERO v2ce8_0
    0x2d0a: v2d0a = MUL v2d09, v2d03(0x8fc)
    0x2d0c: v2d0c(0x40) = CONST 
    0x2d0e: v2d0e = MLOAD v2d0c(0x40)
    0x2d0f: v2d0f(0x0) = CONST 
    0x2d11: v2d11(0x40) = CONST 
    0x2d13: v2d13 = MLOAD v2d11(0x40)
    0x2d16: v2d16 = SUB v2d0e, v2d13
    0x2d1b: v2d1b = CALL v2d0a, v2d02, v2ce8_0, v2d13, v2d16, v2d13, v2d0f(0x0)
    0x2d21: v2d21 = ISZERO v2d1b
    0x2d23: v2d23 = ISZERO v2d21
    0x2d24: v2d24(0x2d31) = CONST 
    0x2d27: JUMPI v2d24(0x2d31), v2d23

    Begin block 0x2d28
    prev=[0x2ce9], succ=[]
    =================================
    0x2d28: v2d28 = RETURNDATASIZE 
    0x2d29: v2d29(0x0) = CONST 
    0x2d2c: RETURNDATACOPY v2d29(0x0), v2d29(0x0), v2d28
    0x2d2d: v2d2d = RETURNDATASIZE 
    0x2d2e: v2d2e(0x0) = CONST 
    0x2d30: REVERT v2d2e(0x0), v2d2d

    Begin block 0x2d31
    prev=[0x2ce9], succ=[0x2322d]
    =================================
    0xb468: vb468(0x2322d) = CONST 
    0xb488: JUMP vb468(0x2322d)

    Begin block 0x2322d
    prev=[0x2d31], succ=[]
    =================================
    0x23232: RETURNPRIVATE v1ef4arg2, v2ce8_0

    Begin block 0x23155
    prev=[0x1ef4], succ=[]
    =================================
    0x2315a: RETURNPRIVATE v1ef4arg2, v1ef5(0x0)

}

function set_OneSplitInterfaceAddress(address)() public {
    Begin block 0x200
    prev=[], succ=[0x208, 0x20c]
    =================================
    0x201: v201 = CALLVALUE 
    0x203: v203 = ISZERO v201
    0x204: v204(0x20c) = CONST 
    0x207: JUMPI v204(0x20c), v203

    Begin block 0x208
    prev=[0x200], succ=[]
    =================================
    0x208: v208(0x0) = CONST 
    0x20b: REVERT v208(0x0), v208(0x0)

    Begin block 0x20c
    prev=[0x200], succ=[0x21f, 0x223]
    =================================
    0x20e: v20e(0x24f) = CONST 
    0x211: v211(0x4) = CONST 
    0x214: v214 = CALLDATASIZE 
    0x215: v215 = SUB v214, v211(0x4)
    0x216: v216(0x20) = CONST 
    0x219: v219 = LT v215, v216(0x20)
    0x21a: v21a = ISZERO v219
    0x21b: v21b(0x223) = CONST 
    0x21e: JUMPI v21b(0x223), v21a

    Begin block 0x21f
    prev=[0x20c], succ=[]
    =================================
    0x21f: v21f(0x0) = CONST 
    0x222: REVERT v21f(0x0), v21f(0x0)

    Begin block 0x223
    prev=[0x20c], succ=[0x1a3b]
    =================================
    0x225: v225 = ADD v211(0x4), v215
    0x229: v229 = CALLDATALOAD v211(0x4)
    0x22a: v22a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23f: v23f = AND v22a(0xffffffffffffffffffffffffffffffffffffffff), v229
    0x241: v241(0x20) = CONST 
    0x243: v243 = ADD v241(0x20), v211(0x4)
    0x24b: v24b(0x1a3b) = CONST 
    0x24e: JUMP v24b(0x1a3b)

    Begin block 0x1a3b
    prev=[0x223], succ=[0x1a43]
    =================================
    0x1a3c: v1a3c(0x1a43) = CONST 
    0x1a3f: v1a3f(0x3619) = CONST 
    0x1a42: v1a42_0 = CALLPRIVATE v1a3f(0x3619), v1a3c(0x1a43)

    Begin block 0x1a43
    prev=[0x1a3b], succ=[0x1a48, 0x1a98]
    =================================
    0x1a44: v1a44(0x1a98) = CONST 
    0x1a47: JUMPI v1a44(0x1a98), v1a42_0

    Begin block 0x1a48
    prev=[0x1a43], succ=[]
    =================================
    0x1a48: v1a48(0x40) = CONST 
    0x1a4a: v1a4a = MLOAD v1a48(0x40)
    0x1a4b: v1a4b(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1a6d: MSTORE v1a4a, v1a4b(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1a6e: v1a6e(0x4) = CONST 
    0x1a70: v1a70 = ADD v1a6e(0x4), v1a4a
    0x1a73: v1a73(0x20) = CONST 
    0x1a75: v1a75 = ADD v1a73(0x20), v1a70
    0x1a78: v1a78 = SUB v1a75, v1a70
    0x1a7a: MSTORE v1a70, v1a78
    0x1a7b: v1a7b(0x2c) = CONST 
    0x1a7e: MSTORE v1a75, v1a7b(0x2c)
    0x1a7f: v1a7f(0x20) = CONST 
    0x1a81: v1a81 = ADD v1a7f(0x20), v1a75
    0x1a83: v1a83(0x4055) = CONST 
    0x1a86: v1a86(0x2c) = CONST 
    0x1a89: CODECOPY v1a81, v1a83(0x4055), v1a86(0x2c)
    0x1a8a: v1a8a(0x40) = CONST 
    0x1a8c: v1a8c = ADD v1a8a(0x40), v1a81
    0x1a90: v1a90(0x40) = CONST 
    0x1a92: v1a92 = MLOAD v1a90(0x40)
    0x1a95: v1a95 = SUB v1a8c, v1a92
    0x1a97: REVERT v1a92, v1a95

    Begin block 0x1a98
    prev=[0x1a43], succ=[0x24f]
    =================================
    0x1a9a: v1a9a(0x35) = CONST 
    0x1a9c: v1a9c(0x0) = CONST 
    0x1a9e: v1a9e(0x100) = CONST 
    0x1aa1: v1aa1(0x1) = EXP v1a9e(0x100), v1a9c(0x0)
    0x1aa3: v1aa3 = SLOAD v1a9a(0x35)
    0x1aa5: v1aa5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aba: v1aba(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1aa5(0xffffffffffffffffffffffffffffffffffffffff), v1aa1(0x1)
    0x1abb: v1abb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1aba(0xffffffffffffffffffffffffffffffffffffffff)
    0x1abc: v1abc = AND v1abb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1aa3
    0x1abf: v1abf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ad4: v1ad4 = AND v1abf(0xffffffffffffffffffffffffffffffffffffffff), v23f
    0x1ad5: v1ad5 = MUL v1ad4, v1aa1(0x1)
    0x1ad6: v1ad6 = OR v1ad5, v1abc
    0x1ad8: SSTORE v1a9a(0x35), v1ad6
    0x1adb: v1adb(0x3a) = CONST 
    0x1add: v1add(0x0) = CONST 
    0x1adf: v1adf(0x100) = CONST 
    0x1ae2: v1ae2(0x1) = EXP v1adf(0x100), v1add(0x0)
    0x1ae4: v1ae4 = SLOAD v1adb(0x3a)
    0x1ae6: v1ae6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1afb: v1afb(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1ae6(0xffffffffffffffffffffffffffffffffffffffff), v1ae2(0x1)
    0x1afc: v1afc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1afb(0xffffffffffffffffffffffffffffffffffffffff)
    0x1afd: v1afd = AND v1afc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1ae4
    0x1b00: v1b00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b15: v1b15 = AND v1b00(0xffffffffffffffffffffffffffffffffffffffff), v23f
    0x1b16: v1b16 = MUL v1b15, v1ae2(0x1)
    0x1b17: v1b17 = OR v1b16, v1afd
    0x1b19: SSTORE v1adb(0x3a), v1b17
    0x1b1c: JUMP v20e(0x24f)

    Begin block 0x24f
    prev=[0x1a98], succ=[]
    =================================
    0x250: STOP 

}

function set_new_DAI_TOKEN_ADDRESS(address)() public {
    Begin block 0x251
    prev=[], succ=[0x259, 0x25d]
    =================================
    0x252: v252 = CALLVALUE 
    0x254: v254 = ISZERO v252
    0x255: v255(0x25d) = CONST 
    0x258: JUMPI v255(0x25d), v254

    Begin block 0x259
    prev=[0x251], succ=[]
    =================================
    0x259: v259(0x0) = CONST 
    0x25c: REVERT v259(0x0), v259(0x0)

    Begin block 0x25d
    prev=[0x251], succ=[0x270, 0x274]
    =================================
    0x25f: v25f(0x2a0) = CONST 
    0x262: v262(0x4) = CONST 
    0x265: v265 = CALLDATASIZE 
    0x266: v266 = SUB v265, v262(0x4)
    0x267: v267(0x20) = CONST 
    0x26a: v26a = LT v266, v267(0x20)
    0x26b: v26b = ISZERO v26a
    0x26c: v26c(0x274) = CONST 
    0x26f: JUMPI v26c(0x274), v26b

    Begin block 0x270
    prev=[0x25d], succ=[]
    =================================
    0x270: v270(0x0) = CONST 
    0x273: REVERT v270(0x0), v270(0x0)

    Begin block 0x274
    prev=[0x25d], succ=[0x1b1d]
    =================================
    0x276: v276 = ADD v262(0x4), v266
    0x27a: v27a = CALLDATALOAD v262(0x4)
    0x27b: v27b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x290: v290 = AND v27b(0xffffffffffffffffffffffffffffffffffffffff), v27a
    0x292: v292(0x20) = CONST 
    0x294: v294 = ADD v292(0x20), v262(0x4)
    0x29c: v29c(0x1b1d) = CONST 
    0x29f: JUMP v29c(0x1b1d)

    Begin block 0x1b1d
    prev=[0x274], succ=[0x1b25]
    =================================
    0x1b1e: v1b1e(0x1b25) = CONST 
    0x1b21: v1b21(0x3619) = CONST 
    0x1b24: v1b24_0 = CALLPRIVATE v1b21(0x3619), v1b1e(0x1b25)

    Begin block 0x1b25
    prev=[0x1b1d], succ=[0x1b2a, 0x1b7a]
    =================================
    0x1b26: v1b26(0x1b7a) = CONST 
    0x1b29: JUMPI v1b26(0x1b7a), v1b24_0

    Begin block 0x1b2a
    prev=[0x1b25], succ=[]
    =================================
    0x1b2a: v1b2a(0x40) = CONST 
    0x1b2c: v1b2c = MLOAD v1b2a(0x40)
    0x1b2d: v1b2d(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1b4f: MSTORE v1b2c, v1b2d(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1b50: v1b50(0x4) = CONST 
    0x1b52: v1b52 = ADD v1b50(0x4), v1b2c
    0x1b55: v1b55(0x20) = CONST 
    0x1b57: v1b57 = ADD v1b55(0x20), v1b52
    0x1b5a: v1b5a = SUB v1b57, v1b52
    0x1b5c: MSTORE v1b52, v1b5a
    0x1b5d: v1b5d(0x2c) = CONST 
    0x1b60: MSTORE v1b57, v1b5d(0x2c)
    0x1b61: v1b61(0x20) = CONST 
    0x1b63: v1b63 = ADD v1b61(0x20), v1b57
    0x1b65: v1b65(0x4055) = CONST 
    0x1b68: v1b68(0x2c) = CONST 
    0x1b6b: CODECOPY v1b63, v1b65(0x4055), v1b68(0x2c)
    0x1b6c: v1b6c(0x40) = CONST 
    0x1b6e: v1b6e = ADD v1b6c(0x40), v1b63
    0x1b72: v1b72(0x40) = CONST 
    0x1b74: v1b74 = MLOAD v1b72(0x40)
    0x1b77: v1b77 = SUB v1b6e, v1b74
    0x1b79: REVERT v1b74, v1b77

    Begin block 0x1b7a
    prev=[0x1b25], succ=[0x2a0]
    =================================
    0x1b7c: v1b7c(0x36) = CONST 
    0x1b7e: v1b7e(0x0) = CONST 
    0x1b80: v1b80(0x100) = CONST 
    0x1b83: v1b83(0x1) = EXP v1b80(0x100), v1b7e(0x0)
    0x1b85: v1b85 = SLOAD v1b7c(0x36)
    0x1b87: v1b87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b9c: v1b9c(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1b87(0xffffffffffffffffffffffffffffffffffffffff), v1b83(0x1)
    0x1b9d: v1b9d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1b9c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b9e: v1b9e = AND v1b9d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1b85
    0x1ba1: v1ba1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bb6: v1bb6 = AND v1ba1(0xffffffffffffffffffffffffffffffffffffffff), v290
    0x1bb7: v1bb7 = MUL v1bb6, v1b83(0x1)
    0x1bb8: v1bb8 = OR v1bb7, v1b9e
    0x1bba: SSTORE v1b7c(0x36), v1bb8
    0x1bbd: v1bbd(0x38) = CONST 
    0x1bbf: v1bbf(0x0) = CONST 
    0x1bc1: v1bc1(0x100) = CONST 
    0x1bc4: v1bc4(0x1) = EXP v1bc1(0x100), v1bbf(0x0)
    0x1bc6: v1bc6 = SLOAD v1bbd(0x38)
    0x1bc8: v1bc8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bdd: v1bdd(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1bc8(0xffffffffffffffffffffffffffffffffffffffff), v1bc4(0x1)
    0x1bde: v1bde(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1bdd(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bdf: v1bdf = AND v1bde(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1bc6
    0x1be2: v1be2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bf7: v1bf7 = AND v1be2(0xffffffffffffffffffffffffffffffffffffffff), v290
    0x1bf8: v1bf8 = MUL v1bf7, v1bc4(0x1)
    0x1bf9: v1bf9 = OR v1bf8, v1bdf
    0x1bfb: SSTORE v1bbd(0x38), v1bf9
    0x1bfe: JUMP v25f(0x2a0)

    Begin block 0x2a0
    prev=[0x1b7a], succ=[]
    =================================
    0x2a1: STOP 

}

function toggleContractActive()() public {
    Begin block 0x2a2
    prev=[], succ=[0x2aa, 0x2ae]
    =================================
    0x2a3: v2a3 = CALLVALUE 
    0x2a5: v2a5 = ISZERO v2a3
    0x2a6: v2a6(0x2ae) = CONST 
    0x2a9: JUMPI v2a6(0x2ae), v2a5

    Begin block 0x2aa
    prev=[0x2a2], succ=[]
    =================================
    0x2aa: v2aa(0x0) = CONST 
    0x2ad: REVERT v2aa(0x0), v2aa(0x0)

    Begin block 0x2ae
    prev=[0x2a2], succ=[0x1bff]
    =================================
    0x2b0: v2b0(0x2b7) = CONST 
    0x2b3: v2b3(0x1bff) = CONST 
    0x2b6: JUMP v2b3(0x1bff)

    Begin block 0x1bff
    prev=[0x2ae], succ=[0x1c07]
    =================================
    0x1c00: v1c00(0x1c07) = CONST 
    0x1c03: v1c03(0x3619) = CONST 
    0x1c06: v1c06_0 = CALLPRIVATE v1c03(0x3619), v1c00(0x1c07)

    Begin block 0x1c07
    prev=[0x1bff], succ=[0x1c0c, 0x1c5c]
    =================================
    0x1c08: v1c08(0x1c5c) = CONST 
    0x1c0b: JUMPI v1c08(0x1c5c), v1c06_0

    Begin block 0x1c0c
    prev=[0x1c07], succ=[]
    =================================
    0x1c0c: v1c0c(0x40) = CONST 
    0x1c0e: v1c0e = MLOAD v1c0c(0x40)
    0x1c0f: v1c0f(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1c31: MSTORE v1c0e, v1c0f(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1c32: v1c32(0x4) = CONST 
    0x1c34: v1c34 = ADD v1c32(0x4), v1c0e
    0x1c37: v1c37(0x20) = CONST 
    0x1c39: v1c39 = ADD v1c37(0x20), v1c34
    0x1c3c: v1c3c = SUB v1c39, v1c34
    0x1c3e: MSTORE v1c34, v1c3c
    0x1c3f: v1c3f(0x2c) = CONST 
    0x1c42: MSTORE v1c39, v1c3f(0x2c)
    0x1c43: v1c43(0x20) = CONST 
    0x1c45: v1c45 = ADD v1c43(0x20), v1c39
    0x1c47: v1c47(0x4055) = CONST 
    0x1c4a: v1c4a(0x2c) = CONST 
    0x1c4d: CODECOPY v1c45, v1c47(0x4055), v1c4a(0x2c)
    0x1c4e: v1c4e(0x40) = CONST 
    0x1c50: v1c50 = ADD v1c4e(0x40), v1c45
    0x1c54: v1c54(0x40) = CONST 
    0x1c56: v1c56 = MLOAD v1c54(0x40)
    0x1c59: v1c59 = SUB v1c50, v1c56
    0x1c5b: REVERT v1c56, v1c59

    Begin block 0x1c5c
    prev=[0x1c07], succ=[0x2b7]
    =================================
    0x1c5d: v1c5d(0x33) = CONST 
    0x1c5f: v1c5f(0x0) = CONST 
    0x1c62: v1c62 = SLOAD v1c5d(0x33)
    0x1c64: v1c64(0x100) = CONST 
    0x1c67: v1c67(0x1) = EXP v1c64(0x100), v1c5f(0x0)
    0x1c69: v1c69 = DIV v1c62, v1c67(0x1)
    0x1c6a: v1c6a(0xff) = CONST 
    0x1c6c: v1c6c = AND v1c6a(0xff), v1c69
    0x1c6d: v1c6d = ISZERO v1c6c
    0x1c6e: v1c6e(0x33) = CONST 
    0x1c70: v1c70(0x0) = CONST 
    0x1c72: v1c72(0x100) = CONST 
    0x1c75: v1c75(0x1) = EXP v1c72(0x100), v1c70(0x0)
    0x1c77: v1c77 = SLOAD v1c6e(0x33)
    0x1c79: v1c79(0xff) = CONST 
    0x1c7b: v1c7b(0xff) = MUL v1c79(0xff), v1c75(0x1)
    0x1c7c: v1c7c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1c7b(0xff)
    0x1c7d: v1c7d = AND v1c7c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1c77
    0x1c80: v1c80 = ISZERO v1c6d
    0x1c81: v1c81 = ISZERO v1c80
    0x1c82: v1c82 = MUL v1c81, v1c75(0x1)
    0x1c83: v1c83 = OR v1c82, v1c7d
    0x1c85: SSTORE v1c6e(0x33), v1c83
    0x1c87: JUMP v2b0(0x2b7)

    Begin block 0x2b7
    prev=[0x1c5c], succ=[]
    =================================
    0x2b8: STOP 

}

function ETH_TOKEN_ADDRESS()() public {
    Begin block 0x2b9
    prev=[], succ=[0x2c1, 0x2c5]
    =================================
    0x2ba: v2ba = CALLVALUE 
    0x2bc: v2bc = ISZERO v2ba
    0x2bd: v2bd(0x2c5) = CONST 
    0x2c0: JUMPI v2bd(0x2c5), v2bc

    Begin block 0x2c1
    prev=[0x2b9], succ=[]
    =================================
    0x2c1: v2c1(0x0) = CONST 
    0x2c4: REVERT v2c1(0x0), v2c1(0x0)

    Begin block 0x2c5
    prev=[0x2b9], succ=[0x1c88]
    =================================
    0x2c7: v2c7(0x2ce) = CONST 
    0x2ca: v2ca(0x1c88) = CONST 
    0x2cd: JUMP v2ca(0x1c88)

    Begin block 0x1c88
    prev=[0x2c5], succ=[0x2ce]
    =================================
    0x1c89: v1c89(0x39) = CONST 
    0x1c8b: v1c8b(0x0) = CONST 
    0x1c8e: v1c8e = SLOAD v1c89(0x39)
    0x1c90: v1c90(0x100) = CONST 
    0x1c93: v1c93(0x1) = EXP v1c90(0x100), v1c8b(0x0)
    0x1c95: v1c95 = DIV v1c8e, v1c93(0x1)
    0x1c96: v1c96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cab: v1cab = AND v1c96(0xffffffffffffffffffffffffffffffffffffffff), v1c95
    0x1cad: JUMP v2c7(0x2ce)

    Begin block 0x2ce
    prev=[0x1c88], succ=[]
    =================================
    0x2cf: v2cf(0x40) = CONST 
    0x2d1: v2d1 = MLOAD v2cf(0x40)
    0x2d4: v2d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e9: v2e9 = AND v2d4(0xffffffffffffffffffffffffffffffffffffffff), v1cab
    0x2ea: v2ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ff: v2ff = AND v2ea(0xffffffffffffffffffffffffffffffffffffffff), v2e9
    0x301: MSTORE v2d1, v2ff
    0x302: v302(0x20) = CONST 
    0x304: v304 = ADD v302(0x20), v2d1
    0x308: v308(0x40) = CONST 
    0x30a: v30a = MLOAD v308(0x40)
    0x30d: v30d = SUB v304, v30a
    0x30f: RETURN v30a, v30d

}

function 0x2e51(v2e51arg0) private {
    Begin block 0x2e51
    prev=[], succ=[0x2e59]
    =================================
    0x2e52: v2e52(0x2e59) = CONST 
    0x2e55: v2e55(0x3619) = CONST 
    0x2e58: v2e58_0 = CALLPRIVATE v2e55(0x3619), v2e52(0x2e59)

    Begin block 0x2e59
    prev=[0x2e51], succ=[0x2e5e, 0x2eae]
    =================================
    0x2e5a: v2e5a(0x2eae) = CONST 
    0x2e5d: JUMPI v2e5a(0x2eae), v2e58_0

    Begin block 0x2e5e
    prev=[0x2e59], succ=[]
    =================================
    0x2e5e: v2e5e(0x40) = CONST 
    0x2e60: v2e60 = MLOAD v2e5e(0x40)
    0x2e61: v2e61(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x2e83: MSTORE v2e60, v2e61(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x2e84: v2e84(0x4) = CONST 
    0x2e86: v2e86 = ADD v2e84(0x4), v2e60
    0x2e89: v2e89(0x20) = CONST 
    0x2e8b: v2e8b = ADD v2e89(0x20), v2e86
    0x2e8e: v2e8e = SUB v2e8b, v2e86
    0x2e90: MSTORE v2e86, v2e8e
    0x2e91: v2e91(0x2c) = CONST 
    0x2e94: MSTORE v2e8b, v2e91(0x2c)
    0x2e95: v2e95(0x20) = CONST 
    0x2e97: v2e97 = ADD v2e95(0x20), v2e8b
    0x2e99: v2e99(0x4055) = CONST 
    0x2e9c: v2e9c(0x2c) = CONST 
    0x2e9f: CODECOPY v2e97, v2e99(0x4055), v2e9c(0x2c)
    0x2ea0: v2ea0(0x40) = CONST 
    0x2ea2: v2ea2 = ADD v2ea0(0x40), v2e97
    0x2ea6: v2ea6(0x40) = CONST 
    0x2ea8: v2ea8 = MLOAD v2ea6(0x40)
    0x2eab: v2eab = SUB v2ea2, v2ea8
    0x2ead: REVERT v2ea8, v2eab

    Begin block 0x2eae
    prev=[0x2e59], succ=[0x2f24, 0x2f2d]
    =================================
    0x2eaf: v2eaf(0x33) = CONST 
    0x2eb1: v2eb1(0x1) = CONST 
    0x2eb4: v2eb4 = SLOAD v2eaf(0x33)
    0x2eb6: v2eb6(0x100) = CONST 
    0x2eb9: v2eb9(0x100) = EXP v2eb6(0x100), v2eb1(0x1)
    0x2ebb: v2ebb = DIV v2eb4, v2eb9(0x100)
    0x2ebc: v2ebc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ed1: v2ed1 = AND v2ebc(0xffffffffffffffffffffffffffffffffffffffff), v2ebb
    0x2ed2: v2ed2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ee7: v2ee7 = AND v2ed2(0xffffffffffffffffffffffffffffffffffffffff), v2ed1
    0x2ee8: v2ee8(0x8fc) = CONST 
    0x2eeb: v2eeb = ADDRESS 
    0x2eec: v2eec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f01: v2f01 = AND v2eec(0xffffffffffffffffffffffffffffffffffffffff), v2eeb
    0x2f02: v2f02 = BALANCE v2f01
    0x2f05: v2f05 = ISZERO v2f02
    0x2f06: v2f06 = MUL v2f05, v2ee8(0x8fc)
    0x2f08: v2f08(0x40) = CONST 
    0x2f0a: v2f0a = MLOAD v2f08(0x40)
    0x2f0b: v2f0b(0x0) = CONST 
    0x2f0d: v2f0d(0x40) = CONST 
    0x2f0f: v2f0f = MLOAD v2f0d(0x40)
    0x2f12: v2f12 = SUB v2f0a, v2f0f
    0x2f17: v2f17 = CALL v2f06, v2ee7, v2f02, v2f0f, v2f12, v2f0f, v2f0b(0x0)
    0x2f1d: v2f1d = ISZERO v2f17
    0x2f1f: v2f1f = ISZERO v2f1d
    0x2f20: v2f20(0x2f2d) = CONST 
    0x2f23: JUMPI v2f20(0x2f2d), v2f1f

    Begin block 0x2f24
    prev=[0x2eae], succ=[]
    =================================
    0x2f24: v2f24 = RETURNDATASIZE 
    0x2f25: v2f25(0x0) = CONST 
    0x2f28: RETURNDATACOPY v2f25(0x0), v2f25(0x0), v2f24
    0x2f29: v2f29 = RETURNDATASIZE 
    0x2f2a: v2f2a(0x0) = CONST 
    0x2f2c: REVERT v2f2a(0x0), v2f29

    Begin block 0x2f2d
    prev=[0x2eae], succ=[]
    =================================
    0x2f2f: RETURNPRIVATE v2e51arg0

}

function getReturn(address,address,uint256)() public {
    Begin block 0x310
    prev=[], succ=[0x318, 0x31c]
    =================================
    0x311: v311 = CALLVALUE 
    0x313: v313 = ISZERO v311
    0x314: v314(0x31c) = CONST 
    0x317: JUMPI v314(0x31c), v313

    Begin block 0x318
    prev=[0x310], succ=[]
    =================================
    0x318: v318(0x0) = CONST 
    0x31b: REVERT v318(0x0), v318(0x0)

    Begin block 0x31c
    prev=[0x310], succ=[0x32f, 0x333]
    =================================
    0x31e: v31e(0x389) = CONST 
    0x321: v321(0x4) = CONST 
    0x324: v324 = CALLDATASIZE 
    0x325: v325 = SUB v324, v321(0x4)
    0x326: v326(0x60) = CONST 
    0x329: v329 = LT v325, v326(0x60)
    0x32a: v32a = ISZERO v329
    0x32b: v32b(0x333) = CONST 
    0x32e: JUMPI v32b(0x333), v32a

    Begin block 0x32f
    prev=[0x31c], succ=[]
    =================================
    0x32f: v32f(0x0) = CONST 
    0x332: REVERT v32f(0x0), v32f(0x0)

    Begin block 0x333
    prev=[0x31c], succ=[0x389]
    =================================
    0x335: v335 = ADD v321(0x4), v325
    0x339: v339 = CALLDATALOAD v321(0x4)
    0x33a: v33a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x34f: v34f = AND v33a(0xffffffffffffffffffffffffffffffffffffffff), v339
    0x351: v351(0x20) = CONST 
    0x353: v353 = ADD v351(0x20), v321(0x4)
    0x359: v359 = CALLDATALOAD v353
    0x35a: v35a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36f: v36f = AND v35a(0xffffffffffffffffffffffffffffffffffffffff), v359
    0x371: v371(0x20) = CONST 
    0x373: v373 = ADD v371(0x20), v353
    0x379: v379 = CALLDATALOAD v373
    0x37b: v37b(0x20) = CONST 
    0x37d: v37d = ADD v37b(0x20), v373
    0x385: v385(0x1cae) = CONST 
    0x388: v388_0, v388_1, v388_2 = CALLPRIVATE v385(0x1cae), v379, v36f, v34f, v31e(0x389)

    Begin block 0x389
    prev=[0x333], succ=[]
    =================================
    0x38a: v38a(0x40) = CONST 
    0x38c: v38c = MLOAD v38a(0x40)
    0x390: MSTORE v38c, v388_2
    0x391: v391(0x20) = CONST 
    0x393: v393 = ADD v391(0x20), v38c
    0x396: MSTORE v393, v388_1
    0x397: v397(0x20) = CONST 
    0x399: v399 = ADD v397(0x20), v393
    0x39c: MSTORE v399, v388_0
    0x39d: v39d(0x20) = CONST 
    0x39f: v39f = ADD v39d(0x20), v399
    0x3a5: v3a5(0x40) = CONST 
    0x3a7: v3a7 = MLOAD v3a5(0x40)
    0x3aa: v3aa = SUB v39f, v3a7
    0x3ac: RETURN v3a7, v3aa

}

function 0x3245(v3245arg0) private {
    Begin block 0x3245
    prev=[], succ=[0x325b, 0x3264]
    =================================
    0x3246: v3246(0x0) = CONST 
    0x3248: v3248(0x1) = CONST 
    0x324b: v324b = SLOAD v3246(0x0)
    0x324d: v324d(0x100) = CONST 
    0x3250: v3250(0x100) = EXP v324d(0x100), v3248(0x1)
    0x3252: v3252 = DIV v324b, v3250(0x100)
    0x3253: v3253(0xff) = CONST 
    0x3255: v3255 = AND v3253(0xff), v3252
    0x3257: v3257(0x3264) = CONST 
    0x325a: JUMPI v3257(0x3264), v3255

    Begin block 0x325b
    prev=[0x3245], succ=[0x3dcd]
    =================================
    0x325c: v325c(0x3263) = CONST 
    0x325f: v325f(0x3dcd) = CONST 
    0x3262: JUMP v325f(0x3dcd)

    Begin block 0x3dcd
    prev=[0x325b], succ=[0x3263]
    =================================
    0x3dce: v3dce(0x0) = CONST 
    0x3dd1: v3dd1 = ADDRESS 
    0x3dd2: v3dd2 = EXTCODESIZE v3dd1
    0x3dd5: v3dd5(0x0) = CONST 
    0x3dd8: v3dd8 = EQ v3dd2, v3dd5(0x0)
    0x3ddd: JUMP v325c(0x3263)

    Begin block 0x3263
    prev=[0x3dcd], succ=[0x3264]
    =================================
    0xbe68: vbe68(0x3264) = CONST 
    0xbe88: JUMP vbe68(0x3264)

    Begin block 0x3264
    prev=[0x3245, 0x3263], succ=[0x326a, 0x327b]
    =================================
    0x3264_0x0: v3264_0 = PHI v3255, v3dd8
    0x3266: v3266(0x327b) = CONST 
    0x3269: JUMPI v3266(0x327b), v3264_0

    Begin block 0x326a
    prev=[0x3264], succ=[0x327b]
    =================================
    0x326b: v326b(0x0) = CONST 
    0x326f: v326f = SLOAD v326b(0x0)
    0x3271: v3271(0x100) = CONST 
    0x3274: v3274(0x1) = EXP v3271(0x100), v326b(0x0)
    0x3276: v3276 = DIV v326f, v3274(0x1)
    0x3277: v3277(0xff) = CONST 
    0x3279: v3279 = AND v3277(0xff), v3276
    0x327a: v327a = ISZERO v3279
    0xc868: vc868(0x327b) = CONST 
    0xc888: JUMP vc868(0x327b)

    Begin block 0x327b
    prev=[0x3264, 0x326a], succ=[0x3280, 0x32d0]
    =================================
    0x327b_0x0: v327b_0 = PHI v3255, v327a, v3dd8
    0x327c: v327c(0x32d0) = CONST 
    0x327f: JUMPI v327c(0x32d0), v327b_0

    Begin block 0x3280
    prev=[0x327b], succ=[]
    =================================
    0x3280: v3280(0x40) = CONST 
    0x3282: v3282 = MLOAD v3280(0x40)
    0x3283: v3283(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x32a5: MSTORE v3282, v3283(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x32a6: v32a6(0x4) = CONST 
    0x32a8: v32a8 = ADD v32a6(0x4), v3282
    0x32ab: v32ab(0x20) = CONST 
    0x32ad: v32ad = ADD v32ab(0x20), v32a8
    0x32b0: v32b0 = SUB v32ad, v32a8
    0x32b2: MSTORE v32a8, v32b0
    0x32b3: v32b3(0x2e) = CONST 
    0x32b6: MSTORE v32ad, v32b3(0x2e)
    0x32b7: v32b7(0x20) = CONST 
    0x32b9: v32b9 = ADD v32b7(0x20), v32ad
    0x32bb: v32bb(0x40ca) = CONST 
    0x32be: v32be(0x2e) = CONST 
    0x32c1: CODECOPY v32b9, v32bb(0x40ca), v32be(0x2e)
    0x32c2: v32c2(0x40) = CONST 
    0x32c4: v32c4 = ADD v32c2(0x40), v32b9
    0x32c8: v32c8(0x40) = CONST 
    0x32ca: v32ca = MLOAD v32c8(0x40)
    0x32cd: v32cd = SUB v32c4, v32ca
    0x32cf: REVERT v32ca, v32cd

    Begin block 0x32d0
    prev=[0x327b], succ=[0x32eb, 0x3320]
    =================================
    0x32d1: v32d1(0x0) = CONST 
    0x32d4: v32d4(0x1) = CONST 
    0x32d7: v32d7 = SLOAD v32d1(0x0)
    0x32d9: v32d9(0x100) = CONST 
    0x32dc: v32dc(0x100) = EXP v32d9(0x100), v32d4(0x1)
    0x32de: v32de = DIV v32d7, v32dc(0x100)
    0x32df: v32df(0xff) = CONST 
    0x32e1: v32e1 = AND v32df(0xff), v32de
    0x32e2: v32e2 = ISZERO v32e1
    0x32e6: v32e6 = ISZERO v32e2
    0x32e7: v32e7(0x3320) = CONST 
    0x32ea: JUMPI v32e7(0x3320), v32e6

    Begin block 0x32eb
    prev=[0x32d0], succ=[0x3320]
    =================================
    0x32eb: v32eb(0x1) = CONST 
    0x32ed: v32ed(0x0) = CONST 
    0x32ef: v32ef(0x1) = CONST 
    0x32f1: v32f1(0x100) = CONST 
    0x32f4: v32f4(0x100) = EXP v32f1(0x100), v32ef(0x1)
    0x32f6: v32f6 = SLOAD v32ed(0x0)
    0x32f8: v32f8(0xff) = CONST 
    0x32fa: v32fa(0xff00) = MUL v32f8(0xff), v32f4(0x100)
    0x32fb: v32fb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v32fa(0xff00)
    0x32fc: v32fc = AND v32fb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v32f6
    0x32ff: v32ff(0x0) = ISZERO v32eb(0x1)
    0x3300: v3300(0x1) = ISZERO v32ff(0x0)
    0x3301: v3301(0x100) = MUL v3300(0x1), v32f4(0x100)
    0x3302: v3302 = OR v3301(0x100), v32fc
    0x3304: SSTORE v32ed(0x0), v3302
    0x3306: v3306(0x1) = CONST 
    0x3308: v3308(0x0) = CONST 
    0x330b: v330b(0x100) = CONST 
    0x330e: v330e(0x1) = EXP v330b(0x100), v3308(0x0)
    0x3310: v3310 = SLOAD v3308(0x0)
    0x3312: v3312(0xff) = CONST 
    0x3314: v3314(0xff) = MUL v3312(0xff), v330e(0x1)
    0x3315: v3315(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v3314(0xff)
    0x3316: v3316 = AND v3315(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v3310
    0x3319: v3319(0x0) = ISZERO v3306(0x1)
    0x331a: v331a(0x1) = ISZERO v3319(0x0)
    0x331b: v331b(0x1) = MUL v331a(0x1), v330e(0x1)
    0x331c: v331c = OR v331b(0x1), v3316
    0x331e: SSTORE v3308(0x0), v331c
    0xd268: vd268(0x3320) = CONST 
    0xd288: JUMP vd268(0x3320)

    Begin block 0x3320
    prev=[0x32d0, 0x32eb], succ=[0x35d6, 0x2317a]
    =================================
    0x3321: v3321(0x0) = CONST 
    0x3323: v3323(0x33) = CONST 
    0x3325: v3325(0x0) = CONST 
    0x3327: v3327(0x100) = CONST 
    0x332a: v332a(0x1) = EXP v3327(0x100), v3325(0x0)
    0x332c: v332c = SLOAD v3323(0x33)
    0x332e: v332e(0xff) = CONST 
    0x3330: v3330(0xff) = MUL v332e(0xff), v332a(0x1)
    0x3331: v3331(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v3330(0xff)
    0x3332: v3332 = AND v3331(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v332c
    0x3335: v3335(0x1) = ISZERO v3321(0x0)
    0x3336: v3336(0x0) = ISZERO v3335(0x1)
    0x3337: v3337(0x0) = MUL v3336(0x0), v332a(0x1)
    0x3338: v3338 = OR v3337(0x0), v3332
    0x333a: SSTORE v3323(0x33), v3338
    0x333c: v333c = CALLER 
    0x333d: v333d(0x33) = CONST 
    0x333f: v333f(0x1) = CONST 
    0x3341: v3341(0x100) = CONST 
    0x3344: v3344(0x100) = EXP v3341(0x100), v333f(0x1)
    0x3346: v3346 = SLOAD v333d(0x33)
    0x3348: v3348(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x335d: v335d(0xffffffffffffffffffffffffffffffffffffffff00) = MUL v3348(0xffffffffffffffffffffffffffffffffffffffff), v3344(0x100)
    0x335e: v335e(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff) = NOT v335d(0xffffffffffffffffffffffffffffffffffffffff00)
    0x335f: v335f = AND v335e(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff), v3346
    0x3362: v3362(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3377: v3377 = AND v3362(0xffffffffffffffffffffffffffffffffffffffff), v333c
    0x3378: v3378 = MUL v3377, v3344(0x100)
    0x3379: v3379 = OR v3378, v335f
    0x337b: SSTORE v333d(0x33), v3379
    0x337d: v337d(0xc0a47dfe034b400b47bdad5fecda2621de6c4d95) = CONST 
    0x3392: v3392(0x34) = CONST 
    0x3394: v3394(0x0) = CONST 
    0x3396: v3396(0x100) = CONST 
    0x3399: v3399(0x1) = EXP v3396(0x100), v3394(0x0)
    0x339b: v339b = SLOAD v3392(0x34)
    0x339d: v339d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33b2: v33b2(0xffffffffffffffffffffffffffffffffffffffff) = MUL v339d(0xffffffffffffffffffffffffffffffffffffffff), v3399(0x1)
    0x33b3: v33b3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v33b2(0xffffffffffffffffffffffffffffffffffffffff)
    0x33b4: v33b4 = AND v33b3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v339b
    0x33b7: v33b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33cc: v33cc(0xc0a47dfe034b400b47bdad5fecda2621de6c4d95) = AND v33b7(0xffffffffffffffffffffffffffffffffffffffff), v337d(0xc0a47dfe034b400b47bdad5fecda2621de6c4d95)
    0x33cd: v33cd(0xc0a47dfe034b400b47bdad5fecda2621de6c4d95) = MUL v33cc(0xc0a47dfe034b400b47bdad5fecda2621de6c4d95), v3399(0x1)
    0x33ce: v33ce = OR v33cd(0xc0a47dfe034b400b47bdad5fecda2621de6c4d95), v33b4
    0x33d0: SSTORE v3392(0x34), v33ce
    0x33d2: v33d2(0x6b175474e89094c44da98b954eedeac495271d0f) = CONST 
    0x33e7: v33e7(0x36) = CONST 
    0x33e9: v33e9(0x0) = CONST 
    0x33eb: v33eb(0x100) = CONST 
    0x33ee: v33ee(0x1) = EXP v33eb(0x100), v33e9(0x0)
    0x33f0: v33f0 = SLOAD v33e7(0x36)
    0x33f2: v33f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3407: v3407(0xffffffffffffffffffffffffffffffffffffffff) = MUL v33f2(0xffffffffffffffffffffffffffffffffffffffff), v33ee(0x1)
    0x3408: v3408(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v3407(0xffffffffffffffffffffffffffffffffffffffff)
    0x3409: v3409 = AND v3408(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v33f0
    0x340c: v340c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3421: v3421(0x6b175474e89094c44da98b954eedeac495271d0f) = AND v340c(0xffffffffffffffffffffffffffffffffffffffff), v33d2(0x6b175474e89094c44da98b954eedeac495271d0f)
    0x3422: v3422(0x6b175474e89094c44da98b954eedeac495271d0f) = MUL v3421(0x6b175474e89094c44da98b954eedeac495271d0f), v33ee(0x1)
    0x3423: v3423 = OR v3422(0x6b175474e89094c44da98b954eedeac495271d0f), v3409
    0x3425: SSTORE v33e7(0x36), v3423
    0x3427: v3427(0x5d3a536e4d6dbd6114cc1ead35777bab948e3643) = CONST 
    0x343c: v343c(0x37) = CONST 
    0x343e: v343e(0x0) = CONST 
    0x3440: v3440(0x100) = CONST 
    0x3443: v3443(0x1) = EXP v3440(0x100), v343e(0x0)
    0x3445: v3445 = SLOAD v343c(0x37)
    0x3447: v3447(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x345c: v345c(0xffffffffffffffffffffffffffffffffffffffff) = MUL v3447(0xffffffffffffffffffffffffffffffffffffffff), v3443(0x1)
    0x345d: v345d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v345c(0xffffffffffffffffffffffffffffffffffffffff)
    0x345e: v345e = AND v345d(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v3445
    0x3461: v3461(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3476: v3476(0x5d3a536e4d6dbd6114cc1ead35777bab948e3643) = AND v3461(0xffffffffffffffffffffffffffffffffffffffff), v3427(0x5d3a536e4d6dbd6114cc1ead35777bab948e3643)
    0x3477: v3477(0x5d3a536e4d6dbd6114cc1ead35777bab948e3643) = MUL v3476(0x5d3a536e4d6dbd6114cc1ead35777bab948e3643), v3443(0x1)
    0x3478: v3478 = OR v3477(0x5d3a536e4d6dbd6114cc1ead35777bab948e3643), v345e
    0x347a: SSTORE v343c(0x37), v3478
    0x347c: v347c(0xd010b65120e027419586216d25bf86c2c24fcc4a) = CONST 
    0x3491: v3491(0x35) = CONST 
    0x3493: v3493(0x0) = CONST 
    0x3495: v3495(0x100) = CONST 
    0x3498: v3498(0x1) = EXP v3495(0x100), v3493(0x0)
    0x349a: v349a = SLOAD v3491(0x35)
    0x349c: v349c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x34b1: v34b1(0xffffffffffffffffffffffffffffffffffffffff) = MUL v349c(0xffffffffffffffffffffffffffffffffffffffff), v3498(0x1)
    0x34b2: v34b2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v34b1(0xffffffffffffffffffffffffffffffffffffffff)
    0x34b3: v34b3 = AND v34b2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v349a
    0x34b6: v34b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x34cb: v34cb(0xd010b65120e027419586216d25bf86c2c24fcc4a) = AND v34b6(0xffffffffffffffffffffffffffffffffffffffff), v347c(0xd010b65120e027419586216d25bf86c2c24fcc4a)
    0x34cc: v34cc(0xd010b65120e027419586216d25bf86c2c24fcc4a) = MUL v34cb(0xd010b65120e027419586216d25bf86c2c24fcc4a), v3498(0x1)
    0x34cd: v34cd = OR v34cc(0xd010b65120e027419586216d25bf86c2c24fcc4a), v34b3
    0x34cf: SSTORE v3491(0x35), v34cd
    0x34d1: v34d1(0xd010b65120e027419586216d25bf86c2c24fcc4a) = CONST 
    0x34e6: v34e6(0x3a) = CONST 
    0x34e8: v34e8(0x0) = CONST 
    0x34ea: v34ea(0x100) = CONST 
    0x34ed: v34ed(0x1) = EXP v34ea(0x100), v34e8(0x0)
    0x34ef: v34ef = SLOAD v34e6(0x3a)
    0x34f1: v34f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3506: v3506(0xffffffffffffffffffffffffffffffffffffffff) = MUL v34f1(0xffffffffffffffffffffffffffffffffffffffff), v34ed(0x1)
    0x3507: v3507(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v3506(0xffffffffffffffffffffffffffffffffffffffff)
    0x3508: v3508 = AND v3507(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v34ef
    0x350b: v350b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3520: v3520(0xd010b65120e027419586216d25bf86c2c24fcc4a) = AND v350b(0xffffffffffffffffffffffffffffffffffffffff), v34d1(0xd010b65120e027419586216d25bf86c2c24fcc4a)
    0x3521: v3521(0xd010b65120e027419586216d25bf86c2c24fcc4a) = MUL v3520(0xd010b65120e027419586216d25bf86c2c24fcc4a), v34ed(0x1)
    0x3522: v3522 = OR v3521(0xd010b65120e027419586216d25bf86c2c24fcc4a), v3508
    0x3524: SSTORE v34e6(0x3a), v3522
    0x3526: v3526(0x6b175474e89094c44da98b954eedeac495271d0f) = CONST 
    0x353b: v353b(0x38) = CONST 
    0x353d: v353d(0x0) = CONST 
    0x353f: v353f(0x100) = CONST 
    0x3542: v3542(0x1) = EXP v353f(0x100), v353d(0x0)
    0x3544: v3544 = SLOAD v353b(0x38)
    0x3546: v3546(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x355b: v355b(0xffffffffffffffffffffffffffffffffffffffff) = MUL v3546(0xffffffffffffffffffffffffffffffffffffffff), v3542(0x1)
    0x355c: v355c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v355b(0xffffffffffffffffffffffffffffffffffffffff)
    0x355d: v355d = AND v355c(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v3544
    0x3560: v3560(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3575: v3575(0x6b175474e89094c44da98b954eedeac495271d0f) = AND v3560(0xffffffffffffffffffffffffffffffffffffffff), v3526(0x6b175474e89094c44da98b954eedeac495271d0f)
    0x3576: v3576(0x6b175474e89094c44da98b954eedeac495271d0f) = MUL v3575(0x6b175474e89094c44da98b954eedeac495271d0f), v3542(0x1)
    0x3577: v3577 = OR v3576(0x6b175474e89094c44da98b954eedeac495271d0f), v355d
    0x3579: SSTORE v353b(0x38), v3577
    0x357b: v357b(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee) = CONST 
    0x3590: v3590(0x39) = CONST 
    0x3592: v3592(0x0) = CONST 
    0x3594: v3594(0x100) = CONST 
    0x3597: v3597(0x1) = EXP v3594(0x100), v3592(0x0)
    0x3599: v3599 = SLOAD v3590(0x39)
    0x359b: v359b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x35b0: v35b0(0xffffffffffffffffffffffffffffffffffffffff) = MUL v359b(0xffffffffffffffffffffffffffffffffffffffff), v3597(0x1)
    0x35b1: v35b1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v35b0(0xffffffffffffffffffffffffffffffffffffffff)
    0x35b2: v35b2 = AND v35b1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v3599
    0x35b5: v35b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x35ca: v35ca(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee) = AND v35b5(0xffffffffffffffffffffffffffffffffffffffff), v357b(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee)
    0x35cb: v35cb(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee) = MUL v35ca(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee), v3597(0x1)
    0x35cc: v35cc = OR v35cb(0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee), v35b2
    0x35ce: SSTORE v3590(0x39), v35cc
    0x35d1: v35d1 = ISZERO v32e2
    0x35d2: v35d2(0x2317a) = CONST 
    0x35d5: JUMPI v35d2(0x2317a), v35d1

    Begin block 0x35d6
    prev=[0x3320], succ=[0x2320b]
    =================================
    0x35d6: v35d6(0x0) = CONST 
    0x35d9: v35d9(0x1) = CONST 
    0x35db: v35db(0x100) = CONST 
    0x35de: v35de(0x100) = EXP v35db(0x100), v35d9(0x1)
    0x35e0: v35e0 = SLOAD v35d6(0x0)
    0x35e2: v35e2(0xff) = CONST 
    0x35e4: v35e4(0xff00) = MUL v35e2(0xff), v35de(0x100)
    0x35e5: v35e5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v35e4(0xff00)
    0x35e6: v35e6 = AND v35e5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v35e0
    0x35e9: v35e9(0x1) = ISZERO v35d6(0x0)
    0x35ea: v35ea(0x0) = ISZERO v35e9(0x1)
    0x35eb: v35eb(0x0) = MUL v35ea(0x0), v35de(0x100)
    0x35ec: v35ec = OR v35eb(0x0), v35e6
    0x35ee: SSTORE v35d6(0x0), v35ec
    0xdc68: vdc68(0x2320b) = CONST 
    0xdc88: JUMP vdc68(0x2320b)

    Begin block 0x2320b
    prev=[0x35d6], succ=[]
    =================================
    0x2320d: RETURNPRIVATE v3245arg0

    Begin block 0x2317a
    prev=[0x3320], succ=[]
    =================================
    0x2317c: RETURNPRIVATE v3245arg0

}

function 0x3619(v3619arg0) private {
    Begin block 0x3619
    prev=[], succ=[]
    =================================
    0x361a: v361a(0x0) = CONST 
    0x361c: v361c(0x33) = CONST 
    0x361e: v361e(0x1) = CONST 
    0x3621: v3621 = SLOAD v361c(0x33)
    0x3623: v3623(0x100) = CONST 
    0x3626: v3626(0x100) = EXP v3623(0x100), v361e(0x1)
    0x3628: v3628 = DIV v3621, v3626(0x100)
    0x3629: v3629(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x363e: v363e = AND v3629(0xffffffffffffffffffffffffffffffffffffffff), v3628
    0x363f: v363f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3654: v3654 = AND v363f(0xffffffffffffffffffffffffffffffffffffffff), v363e
    0x3655: v3655 = CALLER 
    0x3656: v3656(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x366b: v366b = AND v3656(0xffffffffffffffffffffffffffffffffffffffff), v3655
    0x366c: v366c = EQ v366b, v3654
    0x3670: RETURNPRIVATE v3619arg0, v366c

}

function 0x3937(v3937arg0, v3937arg1, v3937arg2, v3937arg3) private {
    Begin block 0x3937
    prev=[], succ=[0x3960]
    =================================
    0x3938: v3938(0x0) = CONST 
    0x393c: v393c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3951: v3951 = AND v393c(0xffffffffffffffffffffffffffffffffffffffff), v3937arg2
    0x3952: v3952 = BALANCE v3951
    0x3955: v3955(0x0) = CONST 
    0x3957: v3957(0x3960) = CONST 
    0x395c: v395c(0x3cfb) = CONST 
    0x395f: v395f_0 = CALLPRIVATE v395c(0x3cfb), v3937arg0, v3952, v3957(0x3960)

    Begin block 0x3960
    prev=[0x3937], succ=[0x39dd, 0x39e1]
    =================================
    0x3963: v3963(0x0) = CONST 
    0x3966: v3966(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x397b: v397b = AND v3966(0xffffffffffffffffffffffffffffffffffffffff), v3937arg1
    0x397c: v397c(0x70a08231) = CONST 
    0x3982: v3982(0x40) = CONST 
    0x3984: v3984 = MLOAD v3982(0x40)
    0x3986: v3986(0xffffffff) = CONST 
    0x398b: v398b(0x70a08231) = AND v3986(0xffffffff), v397c(0x70a08231)
    0x398c: v398c(0xe0) = CONST 
    0x398e: v398e(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL v398c(0xe0), v398b(0x70a08231)
    0x3990: MSTORE v3984, v398e(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x3991: v3991(0x4) = CONST 
    0x3993: v3993 = ADD v3991(0x4), v3984
    0x3996: v3996(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x39ab: v39ab = AND v3996(0xffffffffffffffffffffffffffffffffffffffff), v3937arg2
    0x39ac: v39ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x39c1: v39c1 = AND v39ac(0xffffffffffffffffffffffffffffffffffffffff), v39ab
    0x39c3: MSTORE v3993, v39c1
    0x39c4: v39c4(0x20) = CONST 
    0x39c6: v39c6 = ADD v39c4(0x20), v3993
    0x39ca: v39ca(0x20) = CONST 
    0x39cc: v39cc(0x40) = CONST 
    0x39ce: v39ce = MLOAD v39cc(0x40)
    0x39d1: v39d1 = SUB v39c6, v39ce
    0x39d5: v39d5 = EXTCODESIZE v397b
    0x39d6: v39d6 = ISZERO v39d5
    0x39d8: v39d8 = ISZERO v39d6
    0x39d9: v39d9(0x39e1) = CONST 
    0x39dc: JUMPI v39d9(0x39e1), v39d8

    Begin block 0x39dd
    prev=[0x3960], succ=[]
    =================================
    0x39dd: v39dd(0x0) = CONST 
    0x39e0: REVERT v39dd(0x0), v39dd(0x0)

    Begin block 0x39e1
    prev=[0x3960], succ=[0x39ec, 0x39f5]
    =================================
    0x39e3: v39e3 = GAS 
    0x39e4: v39e4 = STATICCALL v39e3, v397b, v39ce, v39d1, v39ce, v39ca(0x20)
    0x39e5: v39e5 = ISZERO v39e4
    0x39e7: v39e7 = ISZERO v39e5
    0x39e8: v39e8(0x39f5) = CONST 
    0x39eb: JUMPI v39e8(0x39f5), v39e7

    Begin block 0x39ec
    prev=[0x39e1], succ=[]
    =================================
    0x39ec: v39ec = RETURNDATASIZE 
    0x39ed: v39ed(0x0) = CONST 
    0x39f0: RETURNDATACOPY v39ed(0x0), v39ed(0x0), v39ec
    0x39f1: v39f1 = RETURNDATASIZE 
    0x39f2: v39f2(0x0) = CONST 
    0x39f4: REVERT v39f2(0x0), v39f1

    Begin block 0x39f5
    prev=[0x39e1], succ=[0x3a07, 0x3a0b]
    =================================
    0x39fa: v39fa(0x40) = CONST 
    0x39fc: v39fc = MLOAD v39fa(0x40)
    0x39fd: v39fd = RETURNDATASIZE 
    0x39fe: v39fe(0x20) = CONST 
    0x3a01: v3a01 = LT v39fd, v39fe(0x20)
    0x3a02: v3a02 = ISZERO v3a01
    0x3a03: v3a03(0x3a0b) = CONST 
    0x3a06: JUMPI v3a03(0x3a0b), v3a02

    Begin block 0x3a07
    prev=[0x39f5], succ=[]
    =================================
    0x3a07: v3a07(0x0) = CONST 
    0x3a0a: REVERT v3a07(0x0), v3a07(0x0)

    Begin block 0x3a0b
    prev=[0x39f5], succ=[0x3a2f]
    =================================
    0x3a0d: v3a0d = ADD v39fc, v39fd
    0x3a11: v3a11 = MLOAD v39fc
    0x3a13: v3a13(0x20) = CONST 
    0x3a15: v3a15 = ADD v3a13(0x20), v39fc
    0x3a1f: v3a1f(0x0) = CONST 
    0x3a21: v3a21(0x1) = CONST 
    0x3a23: v3a23(0x3a35) = CONST 
    0x3a26: v3a26(0x3a2f) = CONST 
    0x3a2b: v3a2b(0x3c2b) = CONST 
    0x3a2e: v3a2e_0 = CALLPRIVATE v3a2b(0x3c2b), v3a11, v3937arg0, v3a26(0x3a2f)

    Begin block 0x3a2f
    prev=[0x3a0b], succ=[0x3a35]
    =================================
    0x3a31: v3a31(0x3cb1) = CONST 
    0x3a34: v3a34_0 = CALLPRIVATE v3a31(0x3cb1), v395f_0, v3a2e_0, v3a23(0x3a35)

    Begin block 0x3a35
    prev=[0x3a2f], succ=[]
    =================================
    0x3a36: v3a36 = ADD v3a34_0, v3a21(0x1)
    0x3a45: RETURNPRIVATE v3937arg3, v3a36

}

function Redeem(address,uint256)() public {
    Begin block 0x3ad
    prev=[], succ=[0x3b5, 0x3b9]
    =================================
    0x3ae: v3ae = CALLVALUE 
    0x3b0: v3b0 = ISZERO v3ae
    0x3b1: v3b1(0x3b9) = CONST 
    0x3b4: JUMPI v3b1(0x3b9), v3b0

    Begin block 0x3b5
    prev=[0x3ad], succ=[]
    =================================
    0x3b5: v3b5(0x0) = CONST 
    0x3b8: REVERT v3b5(0x0), v3b5(0x0)

    Begin block 0x3b9
    prev=[0x3ad], succ=[0x3cc, 0x3d0]
    =================================
    0x3bb: v3bb(0x406) = CONST 
    0x3be: v3be(0x4) = CONST 
    0x3c1: v3c1 = CALLDATASIZE 
    0x3c2: v3c2 = SUB v3c1, v3be(0x4)
    0x3c3: v3c3(0x40) = CONST 
    0x3c6: v3c6 = LT v3c2, v3c3(0x40)
    0x3c7: v3c7 = ISZERO v3c6
    0x3c8: v3c8(0x3d0) = CONST 
    0x3cb: JUMPI v3c8(0x3d0), v3c7

    Begin block 0x3cc
    prev=[0x3b9], succ=[]
    =================================
    0x3cc: v3cc(0x0) = CONST 
    0x3cf: REVERT v3cc(0x0), v3cc(0x0)

    Begin block 0x3d0
    prev=[0x3b9], succ=[0x406]
    =================================
    0x3d2: v3d2 = ADD v3be(0x4), v3c2
    0x3d6: v3d6 = CALLDATALOAD v3be(0x4)
    0x3d7: v3d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ec: v3ec = AND v3d7(0xffffffffffffffffffffffffffffffffffffffff), v3d6
    0x3ee: v3ee(0x20) = CONST 
    0x3f0: v3f0 = ADD v3ee(0x20), v3be(0x4)
    0x3f6: v3f6 = CALLDATALOAD v3f0
    0x3f8: v3f8(0x20) = CONST 
    0x3fa: v3fa = ADD v3f8(0x20), v3f0
    0x402: v402(0x1ef4) = CONST 
    0x405: v405_0 = CALLPRIVATE v402(0x1ef4), v3f6, v3ec, v3bb(0x406)

    Begin block 0x406
    prev=[0x3d0], succ=[]
    =================================
    0x407: v407(0x40) = CONST 
    0x409: v409 = MLOAD v407(0x40)
    0x40d: MSTORE v409, v405_0
    0x40e: v40e(0x20) = CONST 
    0x410: v410 = ADD v40e(0x20), v409
    0x414: v414(0x40) = CONST 
    0x416: v416 = MLOAD v414(0x40)
    0x419: v419 = SUB v410, v416
    0x41b: RETURN v416, v419

}

function 0x3bc2(v3bc2arg0, v3bc2arg1) private {
    Begin block 0x3bc2
    prev=[], succ=[0x3bca]
    =================================
    0x3bc3: v3bc3(0x3bca) = CONST 
    0x3bc6: v3bc6(0x3619) = CONST 
    0x3bc9: v3bc9_0 = CALLPRIVATE v3bc6(0x3619), v3bc3(0x3bca)

    Begin block 0x3bca
    prev=[0x3bc2], succ=[0x3bcf, 0x3c1f]
    =================================
    0x3bcb: v3bcb(0x3c1f) = CONST 
    0x3bce: JUMPI v3bcb(0x3c1f), v3bc9_0

    Begin block 0x3bcf
    prev=[0x3bca], succ=[]
    =================================
    0x3bcf: v3bcf(0x40) = CONST 
    0x3bd1: v3bd1 = MLOAD v3bcf(0x40)
    0x3bd2: v3bd2(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x3bf4: MSTORE v3bd1, v3bd2(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x3bf5: v3bf5(0x4) = CONST 
    0x3bf7: v3bf7 = ADD v3bf5(0x4), v3bd1
    0x3bfa: v3bfa(0x20) = CONST 
    0x3bfc: v3bfc = ADD v3bfa(0x20), v3bf7
    0x3bff: v3bff = SUB v3bfc, v3bf7
    0x3c01: MSTORE v3bf7, v3bff
    0x3c02: v3c02(0x2c) = CONST 
    0x3c05: MSTORE v3bfc, v3c02(0x2c)
    0x3c06: v3c06(0x20) = CONST 
    0x3c08: v3c08 = ADD v3c06(0x20), v3bfc
    0x3c0a: v3c0a(0x4055) = CONST 
    0x3c0d: v3c0d(0x2c) = CONST 
    0x3c10: CODECOPY v3c08, v3c0a(0x4055), v3c0d(0x2c)
    0x3c11: v3c11(0x40) = CONST 
    0x3c13: v3c13 = ADD v3c11(0x40), v3c08
    0x3c17: v3c17(0x40) = CONST 
    0x3c19: v3c19 = MLOAD v3c17(0x40)
    0x3c1c: v3c1c = SUB v3c13, v3c19
    0x3c1e: REVERT v3c19, v3c1c

    Begin block 0x3c1f
    prev=[0x3bca], succ=[0x3dde]
    =================================
    0x3c20: v3c20(0x3c28) = CONST 
    0x3c24: v3c24(0x3dde) = CONST 
    0x3c27: JUMP v3c24(0x3dde)

    Begin block 0x3dde
    prev=[0x3c1f], succ=[0x3e14, 0x3e64]
    =================================
    0x3ddf: v3ddf(0x0) = CONST 
    0x3de1: v3de1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3df6: v3df6(0x0) = AND v3de1(0xffffffffffffffffffffffffffffffffffffffff), v3ddf(0x0)
    0x3df8: v3df8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e0d: v3e0d = AND v3df8(0xffffffffffffffffffffffffffffffffffffffff), v3bc2arg0
    0x3e0e: v3e0e = EQ v3e0d, v3df6(0x0)
    0x3e0f: v3e0f = ISZERO v3e0e
    0x3e10: v3e10(0x3e64) = CONST 
    0x3e13: JUMPI v3e10(0x3e64), v3e0f

    Begin block 0x3e14
    prev=[0x3dde], succ=[]
    =================================
    0x3e14: v3e14(0x40) = CONST 
    0x3e16: v3e16 = MLOAD v3e14(0x40)
    0x3e17: v3e17(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x3e39: MSTORE v3e16, v3e17(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x3e3a: v3e3a(0x4) = CONST 
    0x3e3c: v3e3c = ADD v3e3a(0x4), v3e16
    0x3e3f: v3e3f(0x20) = CONST 
    0x3e41: v3e41 = ADD v3e3f(0x20), v3e3c
    0x3e44: v3e44 = SUB v3e41, v3e3c
    0x3e46: MSTORE v3e3c, v3e44
    0x3e47: v3e47(0x26) = CONST 
    0x3e4a: MSTORE v3e41, v3e47(0x26)
    0x3e4b: v3e4b(0x20) = CONST 
    0x3e4d: v3e4d = ADD v3e4b(0x20), v3e41
    0x3e4f: v3e4f(0x402f) = CONST 
    0x3e52: v3e52(0x26) = CONST 
    0x3e55: CODECOPY v3e4d, v3e4f(0x402f), v3e52(0x26)
    0x3e56: v3e56(0x40) = CONST 
    0x3e58: v3e58 = ADD v3e56(0x40), v3e4d
    0x3e5c: v3e5c(0x40) = CONST 
    0x3e5e: v3e5e = MLOAD v3e5c(0x40)
    0x3e61: v3e61 = SUB v3e58, v3e5e
    0x3e63: REVERT v3e5e, v3e61

    Begin block 0x3e64
    prev=[0x3dde], succ=[0x3c28]
    =================================
    0x3e66: v3e66(0x33) = CONST 
    0x3e68: v3e68(0x1) = CONST 
    0x3e6a: v3e6a(0x100) = CONST 
    0x3e6d: v3e6d(0x100) = EXP v3e6a(0x100), v3e68(0x1)
    0x3e6f: v3e6f = SLOAD v3e66(0x33)
    0x3e71: v3e71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e86: v3e86(0xffffffffffffffffffffffffffffffffffffffff00) = MUL v3e71(0xffffffffffffffffffffffffffffffffffffffff), v3e6d(0x100)
    0x3e87: v3e87(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff) = NOT v3e86(0xffffffffffffffffffffffffffffffffffffffff00)
    0x3e88: v3e88 = AND v3e87(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff), v3e6f
    0x3e8b: v3e8b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ea0: v3ea0 = AND v3e8b(0xffffffffffffffffffffffffffffffffffffffff), v3bc2arg0
    0x3ea1: v3ea1 = MUL v3ea0, v3e6d(0x100)
    0x3ea2: v3ea2 = OR v3ea1, v3e88
    0x3ea4: SSTORE v3e66(0x33), v3ea2
    0x3ea7: JUMP v3c20(0x3c28)

    Begin block 0x3c28
    prev=[0x3e64], succ=[]
    =================================
    0x3c2a: RETURNPRIVATE v3bc2arg1

}

function 0x3c2b(v3c2barg0, v3c2barg1, v3c2barg2) private {
    Begin block 0x3c2b
    prev=[], succ=[0x3c36, 0x3c3e]
    =================================
    0x3c2c: v3c2c(0x0) = CONST 
    0x3c30: v3c30 = EQ v3c2barg1, v3c2c(0x0)
    0x3c31: v3c31 = ISZERO v3c30
    0x3c32: v3c32(0x3c3e) = CONST 
    0x3c35: JUMPI v3c32(0x3c3e), v3c31

    Begin block 0x3c36
    prev=[0x3c2b], succ=[0x2319c]
    =================================
    0x3c36: v3c36(0x0) = CONST 
    0x3c3a: v3c3a(0x2319c) = CONST 
    0x3c3d: JUMP v3c3a(0x2319c)

    Begin block 0x2319c
    prev=[0x3c36], succ=[]
    =================================
    0x231a1: RETURNPRIVATE v3c2barg2, v3c36(0x0)

    Begin block 0x3c3e
    prev=[0x3c2b], succ=[0x3c4e, 0x3c4f]
    =================================
    0x3c3f: v3c3f(0x0) = CONST 
    0x3c43: v3c43 = MUL v3c2barg1, v3c2barg0
    0x3c4a: v3c4a(0x3c4f) = CONST 
    0x3c4d: JUMPI v3c4a(0x3c4f), v3c2barg1

    Begin block 0x3c4e
    prev=[0x3c3e], succ=[]
    =================================
    0x3c4e: THROW 

    Begin block 0x3c4f
    prev=[0x3c3e], succ=[0x3c56, 0x3ca6]
    =================================
    0x3c50: v3c50 = DIV v3c43, v3c2barg1
    0x3c51: v3c51 = EQ v3c50, v3c2barg0
    0x3c52: v3c52(0x3ca6) = CONST 
    0x3c55: JUMPI v3c52(0x3ca6), v3c51

    Begin block 0x3c56
    prev=[0x3c4f], succ=[]
    =================================
    0x3c56: v3c56(0x40) = CONST 
    0x3c58: v3c58 = MLOAD v3c56(0x40)
    0x3c59: v3c59(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x3c7b: MSTORE v3c58, v3c59(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x3c7c: v3c7c(0x4) = CONST 
    0x3c7e: v3c7e = ADD v3c7c(0x4), v3c58
    0x3c81: v3c81(0x20) = CONST 
    0x3c83: v3c83 = ADD v3c81(0x20), v3c7e
    0x3c86: v3c86 = SUB v3c83, v3c7e
    0x3c88: MSTORE v3c7e, v3c86
    0x3c89: v3c89(0x21) = CONST 
    0x3c8c: MSTORE v3c83, v3c89(0x21)
    0x3c8d: v3c8d(0x20) = CONST 
    0x3c8f: v3c8f = ADD v3c8d(0x20), v3c83
    0x3c91: v3c91(0x4081) = CONST 
    0x3c94: v3c94(0x21) = CONST 
    0x3c97: CODECOPY v3c8f, v3c91(0x4081), v3c94(0x21)
    0x3c98: v3c98(0x40) = CONST 
    0x3c9a: v3c9a = ADD v3c98(0x40), v3c8f
    0x3c9e: v3c9e(0x40) = CONST 
    0x3ca0: v3ca0 = MLOAD v3c9e(0x40)
    0x3ca3: v3ca3 = SUB v3c9a, v3ca0
    0x3ca5: REVERT v3ca0, v3ca3

    Begin block 0x3ca6
    prev=[0x3c4f], succ=[0x231c1]
    =================================
    0xf068: vf068(0x231c1) = CONST 
    0xf088: JUMP vf068(0x231c1)

    Begin block 0x231c1
    prev=[0x3ca6], succ=[]
    =================================
    0x231c6: RETURNPRIVATE v3c2barg2, v3c43

}

function 0x3cb1(v3cb1arg0, v3cb1arg1, v3cb1arg2) private {
    Begin block 0x3cb1
    prev=[], succ=[0x3ea8]
    =================================
    0x3cb2: v3cb2(0x0) = CONST 
    0x3cb4: v3cb4(0x3cf3) = CONST 
    0x3cb9: v3cb9(0x40) = CONST 
    0x3cbb: v3cbb = MLOAD v3cb9(0x40)
    0x3cbd: v3cbd(0x40) = CONST 
    0x3cbf: v3cbf = ADD v3cbd(0x40), v3cbb
    0x3cc0: v3cc0(0x40) = CONST 
    0x3cc2: MSTORE v3cc0(0x40), v3cbf
    0x3cc4: v3cc4(0x1a) = CONST 
    0x3cc7: MSTORE v3cbb, v3cc4(0x1a)
    0x3cc8: v3cc8(0x20) = CONST 
    0x3cca: v3cca = ADD v3cc8(0x20), v3cbb
    0x3ccb: v3ccb(0x536166654d6174683a206469766973696f6e206279207a65726f000000000000) = CONST 
    0x3ced: MSTORE v3cca, v3ccb(0x536166654d6174683a206469766973696f6e206279207a65726f000000000000)
    0x3cef: v3cef(0x3ea8) = CONST 
    0x3cf2: JUMP v3cef(0x3ea8)

    Begin block 0x3ea8
    prev=[0x3cb1], succ=[0x3eb4, 0x3f54]
    =================================
    0x3ea9: v3ea9(0x0) = CONST 
    0x3ead: v3ead = GT v3cb1arg0, v3ea9(0x0)
    0x3eb0: v3eb0(0x3f54) = CONST 
    0x3eb3: JUMPI v3eb0(0x3f54), v3ead

    Begin block 0x3eb4
    prev=[0x3ea8], succ=[0x3efe]
    =================================
    0x3eb4: v3eb4(0x40) = CONST 
    0x3eb6: v3eb6 = MLOAD v3eb4(0x40)
    0x3eb7: v3eb7(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x3ed9: MSTORE v3eb6, v3eb7(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x3eda: v3eda(0x4) = CONST 
    0x3edc: v3edc = ADD v3eda(0x4), v3eb6
    0x3edf: v3edf(0x20) = CONST 
    0x3ee1: v3ee1 = ADD v3edf(0x20), v3edc
    0x3ee4: v3ee4 = SUB v3ee1, v3edc
    0x3ee6: MSTORE v3edc, v3ee4
    0x3eea: v3eea = MLOAD v3cbb
    0x3eec: MSTORE v3ee1, v3eea
    0x3eed: v3eed(0x20) = CONST 
    0x3eef: v3eef = ADD v3eed(0x20), v3ee1
    0x3ef3: v3ef3 = MLOAD v3cbb
    0x3ef5: v3ef5(0x20) = CONST 
    0x3ef7: v3ef7 = ADD v3ef5(0x20), v3cbb
    0x3efc: v3efc(0x0) = CONST 
    0xfa68: vfa68(0x3efe) = CONST 
    0xfa88: JUMP vfa68(0x3efe)

    Begin block 0x3efe
    prev=[0x3eb4, 0x3f07], succ=[0x3f07, 0x3f19]
    =================================
    0x3efe_0x0: v3efe_0 = PHI v3efc(0x0), v3f12
    0x3f01: v3f01 = LT v3efe_0, v3ef3
    0x3f02: v3f02 = ISZERO v3f01
    0x3f03: v3f03(0x3f19) = CONST 
    0x3f06: JUMPI v3f03(0x3f19), v3f02

    Begin block 0x3f07
    prev=[0x3efe], succ=[0x3efe]
    =================================
    0x3f07_0x0: v3f07_0 = PHI v3efc(0x0), v3f12
    0x3f09: v3f09 = ADD v3ef7, v3f07_0
    0x3f0a: v3f0a = MLOAD v3f09
    0x3f0d: v3f0d = ADD v3eef, v3f07_0
    0x3f0e: MSTORE v3f0d, v3f0a
    0x3f0f: v3f0f(0x20) = CONST 
    0x3f12: v3f12 = ADD v3f07_0, v3f0f(0x20)
    0x3f15: v3f15(0x3efe) = CONST 
    0x3f18: JUMP v3f15(0x3efe)

    Begin block 0x3f19
    prev=[0x3efe], succ=[0x3f2d, 0x3f46]
    =================================
    0x3f22: v3f22 = ADD v3ef3, v3eef
    0x3f24: v3f24(0x1f) = CONST 
    0x3f26: v3f26 = AND v3f24(0x1f), v3ef3
    0x3f28: v3f28 = ISZERO v3f26
    0x3f29: v3f29(0x3f46) = CONST 
    0x3f2c: JUMPI v3f29(0x3f46), v3f28

    Begin block 0x3f2d
    prev=[0x3f19], succ=[0x3f46]
    =================================
    0x3f2f: v3f2f = SUB v3f22, v3f26
    0x3f31: v3f31 = MLOAD v3f2f
    0x3f32: v3f32(0x1) = CONST 
    0x3f35: v3f35(0x20) = CONST 
    0x3f37: v3f37 = SUB v3f35(0x20), v3f26
    0x3f38: v3f38(0x100) = CONST 
    0x3f3b: v3f3b = EXP v3f38(0x100), v3f37
    0x3f3c: v3f3c = SUB v3f3b, v3f32(0x1)
    0x3f3d: v3f3d = NOT v3f3c
    0x3f3e: v3f3e = AND v3f3d, v3f31
    0x3f40: MSTORE v3f2f, v3f3e
    0x3f41: v3f41(0x20) = CONST 
    0x3f43: v3f43 = ADD v3f41(0x20), v3f2f
    0x10468: v10468(0x3f46) = CONST 
    0x10488: JUMP v10468(0x3f46)

    Begin block 0x3f46
    prev=[0x3f19, 0x3f2d], succ=[]
    =================================
    0x3f46_0x1: v3f46_1 = PHI v3f22, v3f43
    0x3f4c: v3f4c(0x40) = CONST 
    0x3f4e: v3f4e = MLOAD v3f4c(0x40)
    0x3f51: v3f51 = SUB v3f46_1, v3f4e
    0x3f53: REVERT v3f4e, v3f51

    Begin block 0x3f54
    prev=[0x3ea8], succ=[0x3f5f, 0x3f60]
    =================================
    0x3f56: v3f56(0x0) = CONST 
    0x3f5b: v3f5b(0x3f60) = CONST 
    0x3f5e: JUMPI v3f5b(0x3f60), v3cb1arg0

    Begin block 0x3f5f
    prev=[0x3f54], succ=[]
    =================================
    0x3f5f: THROW 

    Begin block 0x3f60
    prev=[0x3f54], succ=[0x3cf3]
    =================================
    0x3f61: v3f61 = DIV v3cb1arg1, v3cb1arg0
    0x3f6d: JUMP v3cb4(0x3cf3)

    Begin block 0x3cf3
    prev=[0x3f60], succ=[]
    =================================
    0x3cfa: RETURNPRIVATE v3cb1arg2, v3f61

}

function 0x3cfb(v3cfbarg0, v3cfbarg1, v3cfbarg2) private {
    Begin block 0x3cfb
    prev=[], succ=[0x3f6e]
    =================================
    0x3cfc: v3cfc(0x0) = CONST 
    0x3cfe: v3cfe(0x3d3d) = CONST 
    0x3d03: v3d03(0x40) = CONST 
    0x3d05: v3d05 = MLOAD v3d03(0x40)
    0x3d07: v3d07(0x40) = CONST 
    0x3d09: v3d09 = ADD v3d07(0x40), v3d05
    0x3d0a: v3d0a(0x40) = CONST 
    0x3d0c: MSTORE v3d0a(0x40), v3d09
    0x3d0e: v3d0e(0x1e) = CONST 
    0x3d11: MSTORE v3d05, v3d0e(0x1e)
    0x3d12: v3d12(0x20) = CONST 
    0x3d14: v3d14 = ADD v3d12(0x20), v3d05
    0x3d15: v3d15(0x536166654d6174683a207375627472616374696f6e206f766572666c6f770000) = CONST 
    0x3d37: MSTORE v3d14, v3d15(0x536166654d6174683a207375627472616374696f6e206f766572666c6f770000)
    0x3d39: v3d39(0x3f6e) = CONST 
    0x3d3c: JUMP v3d39(0x3f6e)

    Begin block 0x3f6e
    prev=[0x3cfb], succ=[0x3f7b, 0x401b]
    =================================
    0x3f6f: v3f6f(0x0) = CONST 
    0x3f73: v3f73 = GT v3cfbarg0, v3cfbarg1
    0x3f74: v3f74 = ISZERO v3f73
    0x3f77: v3f77(0x401b) = CONST 
    0x3f7a: JUMPI v3f77(0x401b), v3f74

    Begin block 0x3f7b
    prev=[0x3f6e], succ=[0x3fc5]
    =================================
    0x3f7b: v3f7b(0x40) = CONST 
    0x3f7d: v3f7d = MLOAD v3f7b(0x40)
    0x3f7e: v3f7e(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x3fa0: MSTORE v3f7d, v3f7e(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x3fa1: v3fa1(0x4) = CONST 
    0x3fa3: v3fa3 = ADD v3fa1(0x4), v3f7d
    0x3fa6: v3fa6(0x20) = CONST 
    0x3fa8: v3fa8 = ADD v3fa6(0x20), v3fa3
    0x3fab: v3fab = SUB v3fa8, v3fa3
    0x3fad: MSTORE v3fa3, v3fab
    0x3fb1: v3fb1 = MLOAD v3d05
    0x3fb3: MSTORE v3fa8, v3fb1
    0x3fb4: v3fb4(0x20) = CONST 
    0x3fb6: v3fb6 = ADD v3fb4(0x20), v3fa8
    0x3fba: v3fba = MLOAD v3d05
    0x3fbc: v3fbc(0x20) = CONST 
    0x3fbe: v3fbe = ADD v3fbc(0x20), v3d05
    0x3fc3: v3fc3(0x0) = CONST 
    0x10e68: v10e68(0x3fc5) = CONST 
    0x10e88: JUMP v10e68(0x3fc5)

    Begin block 0x3fc5
    prev=[0x3f7b, 0x3fce], succ=[0x3fce, 0x3fe0]
    =================================
    0x3fc5_0x0: v3fc5_0 = PHI v3fc3(0x0), v3fd9
    0x3fc8: v3fc8 = LT v3fc5_0, v3fba
    0x3fc9: v3fc9 = ISZERO v3fc8
    0x3fca: v3fca(0x3fe0) = CONST 
    0x3fcd: JUMPI v3fca(0x3fe0), v3fc9

    Begin block 0x3fce
    prev=[0x3fc5], succ=[0x3fc5]
    =================================
    0x3fce_0x0: v3fce_0 = PHI v3fc3(0x0), v3fd9
    0x3fd0: v3fd0 = ADD v3fbe, v3fce_0
    0x3fd1: v3fd1 = MLOAD v3fd0
    0x3fd4: v3fd4 = ADD v3fb6, v3fce_0
    0x3fd5: MSTORE v3fd4, v3fd1
    0x3fd6: v3fd6(0x20) = CONST 
    0x3fd9: v3fd9 = ADD v3fce_0, v3fd6(0x20)
    0x3fdc: v3fdc(0x3fc5) = CONST 
    0x3fdf: JUMP v3fdc(0x3fc5)

    Begin block 0x3fe0
    prev=[0x3fc5], succ=[0x3ff4, 0x400d]
    =================================
    0x3fe9: v3fe9 = ADD v3fba, v3fb6
    0x3feb: v3feb(0x1f) = CONST 
    0x3fed: v3fed = AND v3feb(0x1f), v3fba
    0x3fef: v3fef = ISZERO v3fed
    0x3ff0: v3ff0(0x400d) = CONST 
    0x3ff3: JUMPI v3ff0(0x400d), v3fef

    Begin block 0x3ff4
    prev=[0x3fe0], succ=[0x400d]
    =================================
    0x3ff6: v3ff6 = SUB v3fe9, v3fed
    0x3ff8: v3ff8 = MLOAD v3ff6
    0x3ff9: v3ff9(0x1) = CONST 
    0x3ffc: v3ffc(0x20) = CONST 
    0x3ffe: v3ffe = SUB v3ffc(0x20), v3fed
    0x3fff: v3fff(0x100) = CONST 
    0x4002: v4002 = EXP v3fff(0x100), v3ffe
    0x4003: v4003 = SUB v4002, v3ff9(0x1)
    0x4004: v4004 = NOT v4003
    0x4005: v4005 = AND v4004, v3ff8
    0x4007: MSTORE v3ff6, v4005
    0x4008: v4008(0x20) = CONST 
    0x400a: v400a = ADD v4008(0x20), v3ff6
    0x11868: v11868(0x400d) = CONST 
    0x11888: JUMP v11868(0x400d)

    Begin block 0x400d
    prev=[0x3fe0, 0x3ff4], succ=[]
    =================================
    0x400d_0x1: v400d_1 = PHI v3fe9, v400a
    0x4013: v4013(0x40) = CONST 
    0x4015: v4015 = MLOAD v4013(0x40)
    0x4018: v4018 = SUB v400d_1, v4015
    0x401a: REVERT v4015, v4018

    Begin block 0x401b
    prev=[0x3f6e], succ=[0x3d3d]
    =================================
    0x401d: v401d(0x0) = CONST 
    0x4021: v4021 = SUB v3cfbarg1, v3cfbarg0
    0x402d: JUMP v3cfe(0x3d3d)

    Begin block 0x3d3d
    prev=[0x401b], succ=[]
    =================================
    0x3d44: RETURNPRIVATE v3cfbarg2, v4021

}

function 0x3d45(v3d45arg0, v3d45arg1, v3d45arg2) private {
    Begin block 0x3d45
    prev=[], succ=[0x3d56, 0x3dc3]
    =================================
    0x3d46: v3d46(0x0) = CONST 
    0x3d4b: v3d4b = ADD v3d45arg1, v3d45arg0
    0x3d50: v3d50 = LT v3d4b, v3d45arg1
    0x3d51: v3d51 = ISZERO v3d50
    0x3d52: v3d52(0x3dc3) = CONST 
    0x3d55: JUMPI v3d52(0x3dc3), v3d51

    Begin block 0x3d56
    prev=[0x3d45], succ=[]
    =================================
    0x3d56: v3d56(0x40) = CONST 
    0x3d58: v3d58 = MLOAD v3d56(0x40)
    0x3d59: v3d59(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x3d7b: MSTORE v3d58, v3d59(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x3d7c: v3d7c(0x4) = CONST 
    0x3d7e: v3d7e = ADD v3d7c(0x4), v3d58
    0x3d81: v3d81(0x20) = CONST 
    0x3d83: v3d83 = ADD v3d81(0x20), v3d7e
    0x3d86: v3d86 = SUB v3d83, v3d7e
    0x3d88: MSTORE v3d7e, v3d86
    0x3d89: v3d89(0x1b) = CONST 
    0x3d8c: MSTORE v3d83, v3d89(0x1b)
    0x3d8d: v3d8d(0x20) = CONST 
    0x3d8f: v3d8f = ADD v3d8d(0x20), v3d83
    0x3d91: v3d91(0x536166654d6174683a206164646974696f6e206f766572666c6f770000000000) = CONST 
    0x3db3: MSTORE v3d8f, v3d91(0x536166654d6174683a206164646974696f6e206f766572666c6f770000000000)
    0x3db5: v3db5(0x20) = CONST 
    0x3db7: v3db7 = ADD v3db5(0x20), v3d8f
    0x3dbb: v3dbb(0x40) = CONST 
    0x3dbd: v3dbd = MLOAD v3dbb(0x40)
    0x3dc0: v3dc0 = SUB v3db7, v3dbd
    0x3dc2: REVERT v3dbd, v3dc0

    Begin block 0x3dc3
    prev=[0x3d45], succ=[]
    =================================
    0x3dcc: RETURNPRIVATE v3d45arg2, v3d4b

}

function destruct()() public {
    Begin block 0x41c
    prev=[], succ=[0x424, 0x428]
    =================================
    0x41d: v41d = CALLVALUE 
    0x41f: v41f = ISZERO v41d
    0x420: v420(0x428) = CONST 
    0x423: JUMPI v420(0x428), v41f

    Begin block 0x424
    prev=[0x41c], succ=[]
    =================================
    0x424: v424(0x0) = CONST 
    0x427: REVERT v424(0x0), v424(0x0)

    Begin block 0x428
    prev=[0x41c], succ=[0x2d47]
    =================================
    0x42a: v42a(0x431) = CONST 
    0x42d: v42d(0x2d47) = CONST 
    0x430: JUMP v42d(0x2d47)

    Begin block 0x2d47
    prev=[0x428], succ=[0x2d4f]
    =================================
    0x2d48: v2d48(0x2d4f) = CONST 
    0x2d4b: v2d4b(0x3619) = CONST 
    0x2d4e: v2d4e_0 = CALLPRIVATE v2d4b(0x3619), v2d48(0x2d4f)

    Begin block 0x2d4f
    prev=[0x2d47], succ=[0x2d54, 0x2da4]
    =================================
    0x2d50: v2d50(0x2da4) = CONST 
    0x2d53: JUMPI v2d50(0x2da4), v2d4e_0

    Begin block 0x2d54
    prev=[0x2d4f], succ=[]
    =================================
    0x2d54: v2d54(0x40) = CONST 
    0x2d56: v2d56 = MLOAD v2d54(0x40)
    0x2d57: v2d57(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x2d79: MSTORE v2d56, v2d57(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x2d7a: v2d7a(0x4) = CONST 
    0x2d7c: v2d7c = ADD v2d7a(0x4), v2d56
    0x2d7f: v2d7f(0x20) = CONST 
    0x2d81: v2d81 = ADD v2d7f(0x20), v2d7c
    0x2d84: v2d84 = SUB v2d81, v2d7c
    0x2d86: MSTORE v2d7c, v2d84
    0x2d87: v2d87(0x2c) = CONST 
    0x2d8a: MSTORE v2d81, v2d87(0x2c)
    0x2d8b: v2d8b(0x20) = CONST 
    0x2d8d: v2d8d = ADD v2d8b(0x20), v2d81
    0x2d8f: v2d8f(0x4055) = CONST 
    0x2d92: v2d92(0x2c) = CONST 
    0x2d95: CODECOPY v2d8d, v2d8f(0x4055), v2d92(0x2c)
    0x2d96: v2d96(0x40) = CONST 
    0x2d98: v2d98 = ADD v2d96(0x40), v2d8d
    0x2d9c: v2d9c(0x40) = CONST 
    0x2d9e: v2d9e = MLOAD v2d9c(0x40)
    0x2da1: v2da1 = SUB v2d98, v2d9e
    0x2da3: REVERT v2d9e, v2da1

    Begin block 0x2da4
    prev=[0x2d4f], succ=[]
    =================================
    0x2da5: v2da5(0x33) = CONST 
    0x2da7: v2da7(0x1) = CONST 
    0x2daa: v2daa = SLOAD v2da5(0x33)
    0x2dac: v2dac(0x100) = CONST 
    0x2daf: v2daf(0x100) = EXP v2dac(0x100), v2da7(0x1)
    0x2db1: v2db1 = DIV v2daa, v2daf(0x100)
    0x2db2: v2db2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2dc7: v2dc7 = AND v2db2(0xffffffffffffffffffffffffffffffffffffffff), v2db1
    0x2dc8: v2dc8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ddd: v2ddd = AND v2dc8(0xffffffffffffffffffffffffffffffffffffffff), v2dc7
    0x2dde: SELFDESTRUCT v2ddd

}

function OneSplitInterfaceAddress()() public {
    Begin block 0x433
    prev=[], succ=[0x43b, 0x43f]
    =================================
    0x434: v434 = CALLVALUE 
    0x436: v436 = ISZERO v434
    0x437: v437(0x43f) = CONST 
    0x43a: JUMPI v437(0x43f), v436

    Begin block 0x43b
    prev=[0x433], succ=[]
    =================================
    0x43b: v43b(0x0) = CONST 
    0x43e: REVERT v43b(0x0), v43b(0x0)

    Begin block 0x43f
    prev=[0x433], succ=[0x2ddf]
    =================================
    0x441: v441(0x448) = CONST 
    0x444: v444(0x2ddf) = CONST 
    0x447: JUMP v444(0x2ddf)

    Begin block 0x2ddf
    prev=[0x43f], succ=[0x448]
    =================================
    0x2de0: v2de0(0x35) = CONST 
    0x2de2: v2de2(0x0) = CONST 
    0x2de5: v2de5 = SLOAD v2de0(0x35)
    0x2de7: v2de7(0x100) = CONST 
    0x2dea: v2dea(0x1) = EXP v2de7(0x100), v2de2(0x0)
    0x2dec: v2dec = DIV v2de5, v2dea(0x1)
    0x2ded: v2ded(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e02: v2e02 = AND v2ded(0xffffffffffffffffffffffffffffffffffffffff), v2dec
    0x2e04: JUMP v441(0x448)

    Begin block 0x448
    prev=[0x2ddf], succ=[]
    =================================
    0x449: v449(0x40) = CONST 
    0x44b: v44b = MLOAD v449(0x40)
    0x44e: v44e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x463: v463 = AND v44e(0xffffffffffffffffffffffffffffffffffffffff), v2e02
    0x464: v464(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x479: v479 = AND v464(0xffffffffffffffffffffffffffffffffffffffff), v463
    0x47b: MSTORE v44b, v479
    0x47c: v47c(0x20) = CONST 
    0x47e: v47e = ADD v47c(0x20), v44b
    0x482: v482(0x40) = CONST 
    0x484: v484 = MLOAD v482(0x40)
    0x487: v487 = SUB v47e, v484
    0x489: RETURN v484, v487

}

function COMPOUND_TOKEN_ADDRESS()() public {
    Begin block 0x48a
    prev=[], succ=[0x492, 0x496]
    =================================
    0x48b: v48b = CALLVALUE 
    0x48d: v48d = ISZERO v48b
    0x48e: v48e(0x496) = CONST 
    0x491: JUMPI v48e(0x496), v48d

    Begin block 0x492
    prev=[0x48a], succ=[]
    =================================
    0x492: v492(0x0) = CONST 
    0x495: REVERT v492(0x0), v492(0x0)

    Begin block 0x496
    prev=[0x48a], succ=[0x2e05]
    =================================
    0x498: v498(0x49f) = CONST 
    0x49b: v49b(0x2e05) = CONST 
    0x49e: JUMP v49b(0x2e05)

    Begin block 0x2e05
    prev=[0x496], succ=[0x49f]
    =================================
    0x2e06: v2e06(0x37) = CONST 
    0x2e08: v2e08(0x0) = CONST 
    0x2e0b: v2e0b = SLOAD v2e06(0x37)
    0x2e0d: v2e0d(0x100) = CONST 
    0x2e10: v2e10(0x1) = EXP v2e0d(0x100), v2e08(0x0)
    0x2e12: v2e12 = DIV v2e0b, v2e10(0x1)
    0x2e13: v2e13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e28: v2e28 = AND v2e13(0xffffffffffffffffffffffffffffffffffffffff), v2e12
    0x2e2a: JUMP v498(0x49f)

    Begin block 0x49f
    prev=[0x2e05], succ=[]
    =================================
    0x4a0: v4a0(0x40) = CONST 
    0x4a2: v4a2 = MLOAD v4a0(0x40)
    0x4a5: v4a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4ba: v4ba = AND v4a5(0xffffffffffffffffffffffffffffffffffffffff), v2e28
    0x4bb: v4bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d0: v4d0 = AND v4bb(0xffffffffffffffffffffffffffffffffffffffff), v4ba
    0x4d2: MSTORE v4a2, v4d0
    0x4d3: v4d3(0x20) = CONST 
    0x4d5: v4d5 = ADD v4d3(0x20), v4a2
    0x4d9: v4d9(0x40) = CONST 
    0x4db: v4db = MLOAD v4d9(0x40)
    0x4de: v4de = SUB v4d5, v4db
    0x4e0: RETURN v4db, v4de

}

function ONESPLIT_ADDRESS()() public {
    Begin block 0x4e1
    prev=[], succ=[0x4e9, 0x4ed]
    =================================
    0x4e2: v4e2 = CALLVALUE 
    0x4e4: v4e4 = ISZERO v4e2
    0x4e5: v4e5(0x4ed) = CONST 
    0x4e8: JUMPI v4e5(0x4ed), v4e4

    Begin block 0x4e9
    prev=[0x4e1], succ=[]
    =================================
    0x4e9: v4e9(0x0) = CONST 
    0x4ec: REVERT v4e9(0x0), v4e9(0x0)

    Begin block 0x4ed
    prev=[0x4e1], succ=[0x2e2b]
    =================================
    0x4ef: v4ef(0x4f6) = CONST 
    0x4f2: v4f2(0x2e2b) = CONST 
    0x4f5: JUMP v4f2(0x2e2b)

    Begin block 0x2e2b
    prev=[0x4ed], succ=[0x4f6]
    =================================
    0x2e2c: v2e2c(0x3a) = CONST 
    0x2e2e: v2e2e(0x0) = CONST 
    0x2e31: v2e31 = SLOAD v2e2c(0x3a)
    0x2e33: v2e33(0x100) = CONST 
    0x2e36: v2e36(0x1) = EXP v2e33(0x100), v2e2e(0x0)
    0x2e38: v2e38 = DIV v2e31, v2e36(0x1)
    0x2e39: v2e39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e4e: v2e4e = AND v2e39(0xffffffffffffffffffffffffffffffffffffffff), v2e38
    0x2e50: JUMP v4ef(0x4f6)

    Begin block 0x4f6
    prev=[0x2e2b], succ=[]
    =================================
    0x4f7: v4f7(0x40) = CONST 
    0x4f9: v4f9 = MLOAD v4f7(0x40)
    0x4fc: v4fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x511: v511 = AND v4fc(0xffffffffffffffffffffffffffffffffffffffff), v2e4e
    0x512: v512(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x527: v527 = AND v512(0xffffffffffffffffffffffffffffffffffffffff), v511
    0x529: MSTORE v4f9, v527
    0x52a: v52a(0x20) = CONST 
    0x52c: v52c = ADD v52a(0x20), v4f9
    0x530: v530(0x40) = CONST 
    0x532: v532 = MLOAD v530(0x40)
    0x535: v535 = SUB v52c, v532
    0x537: RETURN v532, v535

}

function withdraw()() public {
    Begin block 0x538
    prev=[], succ=[0x540, 0x544]
    =================================
    0x539: v539 = CALLVALUE 
    0x53b: v53b = ISZERO v539
    0x53c: v53c(0x544) = CONST 
    0x53f: JUMPI v53c(0x544), v53b

    Begin block 0x540
    prev=[0x538], succ=[]
    =================================
    0x540: v540(0x0) = CONST 
    0x543: REVERT v540(0x0), v540(0x0)

    Begin block 0x544
    prev=[0x538], succ=[0x54d]
    =================================
    0x546: v546(0x54d) = CONST 
    0x549: v549(0x2e51) = CONST 
    0x54c: CALLPRIVATE v549(0x2e51), v546(0x54d)

    Begin block 0x54d
    prev=[0x544], succ=[]
    =================================
    0x54e: STOP 

}

function getEthBalance(address)() public {
    Begin block 0x54f
    prev=[], succ=[0x557, 0x55b]
    =================================
    0x550: v550 = CALLVALUE 
    0x552: v552 = ISZERO v550
    0x553: v553(0x55b) = CONST 
    0x556: JUMPI v553(0x55b), v552

    Begin block 0x557
    prev=[0x54f], succ=[]
    =================================
    0x557: v557(0x0) = CONST 
    0x55a: REVERT v557(0x0), v557(0x0)

    Begin block 0x55b
    prev=[0x54f], succ=[0x56e, 0x572]
    =================================
    0x55d: v55d(0x59e) = CONST 
    0x560: v560(0x4) = CONST 
    0x563: v563 = CALLDATASIZE 
    0x564: v564 = SUB v563, v560(0x4)
    0x565: v565(0x20) = CONST 
    0x568: v568 = LT v564, v565(0x20)
    0x569: v569 = ISZERO v568
    0x56a: v56a(0x572) = CONST 
    0x56d: JUMPI v56a(0x572), v569

    Begin block 0x56e
    prev=[0x55b], succ=[]
    =================================
    0x56e: v56e(0x0) = CONST 
    0x571: REVERT v56e(0x0), v56e(0x0)

    Begin block 0x572
    prev=[0x55b], succ=[0x2f30]
    =================================
    0x574: v574 = ADD v560(0x4), v564
    0x578: v578 = CALLDATALOAD v560(0x4)
    0x579: v579(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x58e: v58e = AND v579(0xffffffffffffffffffffffffffffffffffffffff), v578
    0x590: v590(0x20) = CONST 
    0x592: v592 = ADD v590(0x20), v560(0x4)
    0x59a: v59a(0x2f30) = CONST 
    0x59d: JUMP v59a(0x2f30)

    Begin block 0x2f30
    prev=[0x572], succ=[0x59e]
    =================================
    0x2f31: v2f31(0x0) = CONST 
    0x2f35: v2f35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f4a: v2f4a = AND v2f35(0xffffffffffffffffffffffffffffffffffffffff), v58e
    0x2f4b: v2f4b = BALANCE v2f4a
    0x2f55: JUMP v55d(0x59e)

    Begin block 0x59e
    prev=[0x2f30], succ=[]
    =================================
    0x59f: v59f(0x40) = CONST 
    0x5a1: v5a1 = MLOAD v59f(0x40)
    0x5a5: MSTORE v5a1, v2f4b
    0x5a6: v5a6(0x20) = CONST 
    0x5a8: v5a8 = ADD v5a6(0x20), v5a1
    0x5ac: v5ac(0x40) = CONST 
    0x5ae: v5ae = MLOAD v5ac(0x40)
    0x5b1: v5b1 = SUB v5a8, v5ae
    0x5b3: RETURN v5ae, v5b1

}

function UniSwapFactoryAddress()() public {
    Begin block 0x5b4
    prev=[], succ=[0x5bc, 0x5c0]
    =================================
    0x5b5: v5b5 = CALLVALUE 
    0x5b7: v5b7 = ISZERO v5b5
    0x5b8: v5b8(0x5c0) = CONST 
    0x5bb: JUMPI v5b8(0x5c0), v5b7

    Begin block 0x5bc
    prev=[0x5b4], succ=[]
    =================================
    0x5bc: v5bc(0x0) = CONST 
    0x5bf: REVERT v5bc(0x0), v5bc(0x0)

    Begin block 0x5c0
    prev=[0x5b4], succ=[0x2f56]
    =================================
    0x5c2: v5c2(0x5c9) = CONST 
    0x5c5: v5c5(0x2f56) = CONST 
    0x5c8: JUMP v5c5(0x2f56)

    Begin block 0x2f56
    prev=[0x5c0], succ=[0x5c9]
    =================================
    0x2f57: v2f57(0x34) = CONST 
    0x2f59: v2f59(0x0) = CONST 
    0x2f5c: v2f5c = SLOAD v2f57(0x34)
    0x2f5e: v2f5e(0x100) = CONST 
    0x2f61: v2f61(0x1) = EXP v2f5e(0x100), v2f59(0x0)
    0x2f63: v2f63 = DIV v2f5c, v2f61(0x1)
    0x2f64: v2f64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f79: v2f79 = AND v2f64(0xffffffffffffffffffffffffffffffffffffffff), v2f63
    0x2f7b: JUMP v5c2(0x5c9)

    Begin block 0x5c9
    prev=[0x2f56], succ=[]
    =================================
    0x5ca: v5ca(0x40) = CONST 
    0x5cc: v5cc = MLOAD v5ca(0x40)
    0x5cf: v5cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e4: v5e4 = AND v5cf(0xffffffffffffffffffffffffffffffffffffffff), v2f79
    0x5e5: v5e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5fa: v5fa = AND v5e5(0xffffffffffffffffffffffffffffffffffffffff), v5e4
    0x5fc: MSTORE v5cc, v5fa
    0x5fd: v5fd(0x20) = CONST 
    0x5ff: v5ff = ADD v5fd(0x20), v5cc
    0x603: v603(0x40) = CONST 
    0x605: v605 = MLOAD v603(0x40)
    0x608: v608 = SUB v5ff, v605
    0x60a: RETURN v605, v608

}

function inCaseTokengetsStuck(address)() public {
    Begin block 0x60b
    prev=[], succ=[0x613, 0x617]
    =================================
    0x60c: v60c = CALLVALUE 
    0x60e: v60e = ISZERO v60c
    0x60f: v60f(0x617) = CONST 
    0x612: JUMPI v60f(0x617), v60e

    Begin block 0x613
    prev=[0x60b], succ=[]
    =================================
    0x613: v613(0x0) = CONST 
    0x616: REVERT v613(0x0), v613(0x0)

    Begin block 0x617
    prev=[0x60b], succ=[0x62a, 0x62e]
    =================================
    0x619: v619(0x65a) = CONST 
    0x61c: v61c(0x4) = CONST 
    0x61f: v61f = CALLDATASIZE 
    0x620: v620 = SUB v61f, v61c(0x4)
    0x621: v621(0x20) = CONST 
    0x624: v624 = LT v620, v621(0x20)
    0x625: v625 = ISZERO v624
    0x626: v626(0x62e) = CONST 
    0x629: JUMPI v626(0x62e), v625

    Begin block 0x62a
    prev=[0x617], succ=[]
    =================================
    0x62a: v62a(0x0) = CONST 
    0x62d: REVERT v62a(0x0), v62a(0x0)

    Begin block 0x62e
    prev=[0x617], succ=[0x2f7c]
    =================================
    0x630: v630 = ADD v61c(0x4), v620
    0x634: v634 = CALLDATALOAD v61c(0x4)
    0x635: v635(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x64a: v64a = AND v635(0xffffffffffffffffffffffffffffffffffffffff), v634
    0x64c: v64c(0x20) = CONST 
    0x64e: v64e = ADD v64c(0x20), v61c(0x4)
    0x656: v656(0x2f7c) = CONST 
    0x659: JUMP v656(0x2f7c)

    Begin block 0x2f7c
    prev=[0x62e], succ=[0x2f84]
    =================================
    0x2f7d: v2f7d(0x2f84) = CONST 
    0x2f80: v2f80(0x3619) = CONST 
    0x2f83: v2f83_0 = CALLPRIVATE v2f80(0x3619), v2f7d(0x2f84)

    Begin block 0x2f84
    prev=[0x2f7c], succ=[0x2f89, 0x2fd9]
    =================================
    0x2f85: v2f85(0x2fd9) = CONST 
    0x2f88: JUMPI v2f85(0x2fd9), v2f83_0

    Begin block 0x2f89
    prev=[0x2f84], succ=[]
    =================================
    0x2f89: v2f89(0x40) = CONST 
    0x2f8b: v2f8b = MLOAD v2f89(0x40)
    0x2f8c: v2f8c(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x2fae: MSTORE v2f8b, v2f8c(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x2faf: v2faf(0x4) = CONST 
    0x2fb1: v2fb1 = ADD v2faf(0x4), v2f8b
    0x2fb4: v2fb4(0x20) = CONST 
    0x2fb6: v2fb6 = ADD v2fb4(0x20), v2fb1
    0x2fb9: v2fb9 = SUB v2fb6, v2fb1
    0x2fbb: MSTORE v2fb1, v2fb9
    0x2fbc: v2fbc(0x2c) = CONST 
    0x2fbf: MSTORE v2fb6, v2fbc(0x2c)
    0x2fc0: v2fc0(0x20) = CONST 
    0x2fc2: v2fc2 = ADD v2fc0(0x20), v2fb6
    0x2fc4: v2fc4(0x4055) = CONST 
    0x2fc7: v2fc7(0x2c) = CONST 
    0x2fca: CODECOPY v2fc2, v2fc4(0x4055), v2fc7(0x2c)
    0x2fcb: v2fcb(0x40) = CONST 
    0x2fcd: v2fcd = ADD v2fcb(0x40), v2fc2
    0x2fd1: v2fd1(0x40) = CONST 
    0x2fd3: v2fd3 = MLOAD v2fd1(0x40)
    0x2fd6: v2fd6 = SUB v2fcd, v2fd3
    0x2fd8: REVERT v2fd3, v2fd6

    Begin block 0x2fd9
    prev=[0x2f84], succ=[0x3054, 0x3058]
    =================================
    0x2fda: v2fda(0x0) = CONST 
    0x2fdd: v2fdd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ff2: v2ff2 = AND v2fdd(0xffffffffffffffffffffffffffffffffffffffff), v64a
    0x2ff3: v2ff3(0x70a08231) = CONST 
    0x2ff8: v2ff8 = ADDRESS 
    0x2ff9: v2ff9(0x40) = CONST 
    0x2ffb: v2ffb = MLOAD v2ff9(0x40)
    0x2ffd: v2ffd(0xffffffff) = CONST 
    0x3002: v3002(0x70a08231) = AND v2ffd(0xffffffff), v2ff3(0x70a08231)
    0x3003: v3003(0xe0) = CONST 
    0x3005: v3005(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL v3003(0xe0), v3002(0x70a08231)
    0x3007: MSTORE v2ffb, v3005(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x3008: v3008(0x4) = CONST 
    0x300a: v300a = ADD v3008(0x4), v2ffb
    0x300d: v300d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3022: v3022 = AND v300d(0xffffffffffffffffffffffffffffffffffffffff), v2ff8
    0x3023: v3023(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3038: v3038 = AND v3023(0xffffffffffffffffffffffffffffffffffffffff), v3022
    0x303a: MSTORE v300a, v3038
    0x303b: v303b(0x20) = CONST 
    0x303d: v303d = ADD v303b(0x20), v300a
    0x3041: v3041(0x20) = CONST 
    0x3043: v3043(0x40) = CONST 
    0x3045: v3045 = MLOAD v3043(0x40)
    0x3048: v3048 = SUB v303d, v3045
    0x304c: v304c = EXTCODESIZE v2ff2
    0x304d: v304d = ISZERO v304c
    0x304f: v304f = ISZERO v304d
    0x3050: v3050(0x3058) = CONST 
    0x3053: JUMPI v3050(0x3058), v304f

    Begin block 0x3054
    prev=[0x2fd9], succ=[]
    =================================
    0x3054: v3054(0x0) = CONST 
    0x3057: REVERT v3054(0x0), v3054(0x0)

    Begin block 0x3058
    prev=[0x2fd9], succ=[0x3063, 0x306c]
    =================================
    0x305a: v305a = GAS 
    0x305b: v305b = STATICCALL v305a, v2ff2, v3045, v3048, v3045, v3041(0x20)
    0x305c: v305c = ISZERO v305b
    0x305e: v305e = ISZERO v305c
    0x305f: v305f(0x306c) = CONST 
    0x3062: JUMPI v305f(0x306c), v305e

    Begin block 0x3063
    prev=[0x3058], succ=[]
    =================================
    0x3063: v3063 = RETURNDATASIZE 
    0x3064: v3064(0x0) = CONST 
    0x3067: RETURNDATACOPY v3064(0x0), v3064(0x0), v3063
    0x3068: v3068 = RETURNDATASIZE 
    0x3069: v3069(0x0) = CONST 
    0x306b: REVERT v3069(0x0), v3068

    Begin block 0x306c
    prev=[0x3058], succ=[0x307e, 0x3082]
    =================================
    0x3071: v3071(0x40) = CONST 
    0x3073: v3073 = MLOAD v3071(0x40)
    0x3074: v3074 = RETURNDATASIZE 
    0x3075: v3075(0x20) = CONST 
    0x3078: v3078 = LT v3074, v3075(0x20)
    0x3079: v3079 = ISZERO v3078
    0x307a: v307a(0x3082) = CONST 
    0x307d: JUMPI v307a(0x3082), v3079

    Begin block 0x307e
    prev=[0x306c], succ=[]
    =================================
    0x307e: v307e(0x0) = CONST 
    0x3081: REVERT v307e(0x0), v307e(0x0)

    Begin block 0x3082
    prev=[0x306c], succ=[0x313a, 0x313e]
    =================================
    0x3084: v3084 = ADD v3073, v3074
    0x3088: v3088 = MLOAD v3073
    0x308a: v308a(0x20) = CONST 
    0x308c: v308c = ADD v308a(0x20), v3073
    0x3097: v3097(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30ac: v30ac = AND v3097(0xffffffffffffffffffffffffffffffffffffffff), v64a
    0x30ad: v30ad(0xa9059cbb) = CONST 
    0x30b2: v30b2(0x33) = CONST 
    0x30b4: v30b4(0x1) = CONST 
    0x30b7: v30b7 = SLOAD v30b2(0x33)
    0x30b9: v30b9(0x100) = CONST 
    0x30bc: v30bc(0x100) = EXP v30b9(0x100), v30b4(0x1)
    0x30be: v30be = DIV v30b7, v30bc(0x100)
    0x30bf: v30bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30d4: v30d4 = AND v30bf(0xffffffffffffffffffffffffffffffffffffffff), v30be
    0x30d6: v30d6(0x40) = CONST 
    0x30d8: v30d8 = MLOAD v30d6(0x40)
    0x30da: v30da(0xffffffff) = CONST 
    0x30df: v30df(0xa9059cbb) = AND v30da(0xffffffff), v30ad(0xa9059cbb)
    0x30e0: v30e0(0xe0) = CONST 
    0x30e2: v30e2(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = SHL v30e0(0xe0), v30df(0xa9059cbb)
    0x30e4: MSTORE v30d8, v30e2(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x30e5: v30e5(0x4) = CONST 
    0x30e7: v30e7 = ADD v30e5(0x4), v30d8
    0x30ea: v30ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30ff: v30ff = AND v30ea(0xffffffffffffffffffffffffffffffffffffffff), v30d4
    0x3100: v3100(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3115: v3115 = AND v3100(0xffffffffffffffffffffffffffffffffffffffff), v30ff
    0x3117: MSTORE v30e7, v3115
    0x3118: v3118(0x20) = CONST 
    0x311a: v311a = ADD v3118(0x20), v30e7
    0x311d: MSTORE v311a, v3088
    0x311e: v311e(0x20) = CONST 
    0x3120: v3120 = ADD v311e(0x20), v311a
    0x3125: v3125(0x20) = CONST 
    0x3127: v3127(0x40) = CONST 
    0x3129: v3129 = MLOAD v3127(0x40)
    0x312c: v312c = SUB v3120, v3129
    0x312e: v312e(0x0) = CONST 
    0x3132: v3132 = EXTCODESIZE v30ac
    0x3133: v3133 = ISZERO v3132
    0x3135: v3135 = ISZERO v3133
    0x3136: v3136(0x313e) = CONST 
    0x3139: JUMPI v3136(0x313e), v3135

    Begin block 0x313a
    prev=[0x3082], succ=[]
    =================================
    0x313a: v313a(0x0) = CONST 
    0x313d: REVERT v313a(0x0), v313a(0x0)

    Begin block 0x313e
    prev=[0x3082], succ=[0x3149, 0x3152]
    =================================
    0x3140: v3140 = GAS 
    0x3141: v3141 = CALL v3140, v30ac, v312e(0x0), v3129, v312c, v3129, v3125(0x20)
    0x3142: v3142 = ISZERO v3141
    0x3144: v3144 = ISZERO v3142
    0x3145: v3145(0x3152) = CONST 
    0x3148: JUMPI v3145(0x3152), v3144

    Begin block 0x3149
    prev=[0x313e], succ=[]
    =================================
    0x3149: v3149 = RETURNDATASIZE 
    0x314a: v314a(0x0) = CONST 
    0x314d: RETURNDATACOPY v314a(0x0), v314a(0x0), v3149
    0x314e: v314e = RETURNDATASIZE 
    0x314f: v314f(0x0) = CONST 
    0x3151: REVERT v314f(0x0), v314e

    Begin block 0x3152
    prev=[0x313e], succ=[0x3164, 0x3168]
    =================================
    0x3157: v3157(0x40) = CONST 
    0x3159: v3159 = MLOAD v3157(0x40)
    0x315a: v315a = RETURNDATASIZE 
    0x315b: v315b(0x20) = CONST 
    0x315e: v315e = LT v315a, v315b(0x20)
    0x315f: v315f = ISZERO v315e
    0x3160: v3160(0x3168) = CONST 
    0x3163: JUMPI v3160(0x3168), v315f

    Begin block 0x3164
    prev=[0x3152], succ=[]
    =================================
    0x3164: v3164(0x0) = CONST 
    0x3167: REVERT v3164(0x0), v3164(0x0)

    Begin block 0x3168
    prev=[0x3152], succ=[0x65a]
    =================================
    0x316a: v316a = ADD v3159, v315a
    0x316e: v316e = MLOAD v3159
    0x3170: v3170(0x20) = CONST 
    0x3172: v3172 = ADD v3170(0x20), v3159
    0x317d: JUMP v619(0x65a)

    Begin block 0x65a
    prev=[0x3168], succ=[]
    =================================
    0x65b: STOP 

}

function set_new_cDAI_TokenContractAddress(address)() public {
    Begin block 0x65c
    prev=[], succ=[0x664, 0x668]
    =================================
    0x65d: v65d = CALLVALUE 
    0x65f: v65f = ISZERO v65d
    0x660: v660(0x668) = CONST 
    0x663: JUMPI v660(0x668), v65f

    Begin block 0x664
    prev=[0x65c], succ=[]
    =================================
    0x664: v664(0x0) = CONST 
    0x667: REVERT v664(0x0), v664(0x0)

    Begin block 0x668
    prev=[0x65c], succ=[0x67b, 0x67f]
    =================================
    0x66a: v66a(0x6ab) = CONST 
    0x66d: v66d(0x4) = CONST 
    0x670: v670 = CALLDATASIZE 
    0x671: v671 = SUB v670, v66d(0x4)
    0x672: v672(0x20) = CONST 
    0x675: v675 = LT v671, v672(0x20)
    0x676: v676 = ISZERO v675
    0x677: v677(0x67f) = CONST 
    0x67a: JUMPI v677(0x67f), v676

    Begin block 0x67b
    prev=[0x668], succ=[]
    =================================
    0x67b: v67b(0x0) = CONST 
    0x67e: REVERT v67b(0x0), v67b(0x0)

    Begin block 0x67f
    prev=[0x668], succ=[0x317e]
    =================================
    0x681: v681 = ADD v66d(0x4), v671
    0x685: v685 = CALLDATALOAD v66d(0x4)
    0x686: v686(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x69b: v69b = AND v686(0xffffffffffffffffffffffffffffffffffffffff), v685
    0x69d: v69d(0x20) = CONST 
    0x69f: v69f = ADD v69d(0x20), v66d(0x4)
    0x6a7: v6a7(0x317e) = CONST 
    0x6aa: JUMP v6a7(0x317e)

    Begin block 0x317e
    prev=[0x67f], succ=[0x3186]
    =================================
    0x317f: v317f(0x3186) = CONST 
    0x3182: v3182(0x3619) = CONST 
    0x3185: v3185_0 = CALLPRIVATE v3182(0x3619), v317f(0x3186)

    Begin block 0x3186
    prev=[0x317e], succ=[0x318b, 0x31db]
    =================================
    0x3187: v3187(0x31db) = CONST 
    0x318a: JUMPI v3187(0x31db), v3185_0

    Begin block 0x318b
    prev=[0x3186], succ=[]
    =================================
    0x318b: v318b(0x40) = CONST 
    0x318d: v318d = MLOAD v318b(0x40)
    0x318e: v318e(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x31b0: MSTORE v318d, v318e(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x31b1: v31b1(0x4) = CONST 
    0x31b3: v31b3 = ADD v31b1(0x4), v318d
    0x31b6: v31b6(0x20) = CONST 
    0x31b8: v31b8 = ADD v31b6(0x20), v31b3
    0x31bb: v31bb = SUB v31b8, v31b3
    0x31bd: MSTORE v31b3, v31bb
    0x31be: v31be(0x2c) = CONST 
    0x31c1: MSTORE v31b8, v31be(0x2c)
    0x31c2: v31c2(0x20) = CONST 
    0x31c4: v31c4 = ADD v31c2(0x20), v31b8
    0x31c6: v31c6(0x4055) = CONST 
    0x31c9: v31c9(0x2c) = CONST 
    0x31cc: CODECOPY v31c4, v31c6(0x4055), v31c9(0x2c)
    0x31cd: v31cd(0x40) = CONST 
    0x31cf: v31cf = ADD v31cd(0x40), v31c4
    0x31d3: v31d3(0x40) = CONST 
    0x31d5: v31d5 = MLOAD v31d3(0x40)
    0x31d8: v31d8 = SUB v31cf, v31d5
    0x31da: REVERT v31d5, v31d8

    Begin block 0x31db
    prev=[0x3186], succ=[0x6ab]
    =================================
    0x31dd: v31dd(0x37) = CONST 
    0x31df: v31df(0x0) = CONST 
    0x31e1: v31e1(0x100) = CONST 
    0x31e4: v31e4(0x1) = EXP v31e1(0x100), v31df(0x0)
    0x31e6: v31e6 = SLOAD v31dd(0x37)
    0x31e8: v31e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31fd: v31fd(0xffffffffffffffffffffffffffffffffffffffff) = MUL v31e8(0xffffffffffffffffffffffffffffffffffffffff), v31e4(0x1)
    0x31fe: v31fe(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v31fd(0xffffffffffffffffffffffffffffffffffffffff)
    0x31ff: v31ff = AND v31fe(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v31e6
    0x3202: v3202(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3217: v3217 = AND v3202(0xffffffffffffffffffffffffffffffffffffffff), v69b
    0x3218: v3218 = MUL v3217, v31e4(0x1)
    0x3219: v3219 = OR v3218, v31ff
    0x321b: SSTORE v31dd(0x37), v3219
    0x321e: JUMP v66a(0x6ab)

    Begin block 0x6ab
    prev=[0x31db], succ=[]
    =================================
    0x6ac: STOP 

}

function DAI_TOKEN_ADDRESS()() public {
    Begin block 0x6ad
    prev=[], succ=[0x6b5, 0x6b9]
    =================================
    0x6ae: v6ae = CALLVALUE 
    0x6b0: v6b0 = ISZERO v6ae
    0x6b1: v6b1(0x6b9) = CONST 
    0x6b4: JUMPI v6b1(0x6b9), v6b0

    Begin block 0x6b5
    prev=[0x6ad], succ=[]
    =================================
    0x6b5: v6b5(0x0) = CONST 
    0x6b8: REVERT v6b5(0x0), v6b5(0x0)

    Begin block 0x6b9
    prev=[0x6ad], succ=[0x321f]
    =================================
    0x6bb: v6bb(0x6c2) = CONST 
    0x6be: v6be(0x321f) = CONST 
    0x6c1: JUMP v6be(0x321f)

    Begin block 0x321f
    prev=[0x6b9], succ=[0x6c2]
    =================================
    0x3220: v3220(0x38) = CONST 
    0x3222: v3222(0x0) = CONST 
    0x3225: v3225 = SLOAD v3220(0x38)
    0x3227: v3227(0x100) = CONST 
    0x322a: v322a(0x1) = EXP v3227(0x100), v3222(0x0)
    0x322c: v322c = DIV v3225, v322a(0x1)
    0x322d: v322d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3242: v3242 = AND v322d(0xffffffffffffffffffffffffffffffffffffffff), v322c
    0x3244: JUMP v6bb(0x6c2)

    Begin block 0x6c2
    prev=[0x321f], succ=[]
    =================================
    0x6c3: v6c3(0x40) = CONST 
    0x6c5: v6c5 = MLOAD v6c3(0x40)
    0x6c8: v6c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6dd: v6dd = AND v6c8(0xffffffffffffffffffffffffffffffffffffffff), v3242
    0x6de: v6de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6f3: v6f3 = AND v6de(0xffffffffffffffffffffffffffffffffffffffff), v6dd
    0x6f5: MSTORE v6c5, v6f3
    0x6f6: v6f6(0x20) = CONST 
    0x6f8: v6f8 = ADD v6f6(0x20), v6c5
    0x6fc: v6fc(0x40) = CONST 
    0x6fe: v6fe = MLOAD v6fc(0x40)
    0x701: v701 = SUB v6f8, v6fe
    0x703: RETURN v6fe, v701

}

function initialize()() public {
    Begin block 0x704
    prev=[], succ=[0x70c, 0x710]
    =================================
    0x705: v705 = CALLVALUE 
    0x707: v707 = ISZERO v705
    0x708: v708(0x710) = CONST 
    0x70b: JUMPI v708(0x710), v707

    Begin block 0x70c
    prev=[0x704], succ=[]
    =================================
    0x70c: v70c(0x0) = CONST 
    0x70f: REVERT v70c(0x0), v70c(0x0)

    Begin block 0x710
    prev=[0x704], succ=[0x719]
    =================================
    0x712: v712(0x719) = CONST 
    0x715: v715(0x3245) = CONST 
    0x718: CALLPRIVATE v715(0x3245), v712(0x719)

    Begin block 0x719
    prev=[0x710], succ=[]
    =================================
    0x71a: STOP 

}

function owner()() public {
    Begin block 0x71b
    prev=[], succ=[0x723, 0x727]
    =================================
    0x71c: v71c = CALLVALUE 
    0x71e: v71e = ISZERO v71c
    0x71f: v71f(0x727) = CONST 
    0x722: JUMPI v71f(0x727), v71e

    Begin block 0x723
    prev=[0x71b], succ=[]
    =================================
    0x723: v723(0x0) = CONST 
    0x726: REVERT v723(0x0), v723(0x0)

    Begin block 0x727
    prev=[0x71b], succ=[0x35f3]
    =================================
    0x729: v729(0x730) = CONST 
    0x72c: v72c(0x35f3) = CONST 
    0x72f: JUMP v72c(0x35f3)

    Begin block 0x35f3
    prev=[0x727], succ=[0x730]
    =================================
    0x35f4: v35f4(0x33) = CONST 
    0x35f6: v35f6(0x1) = CONST 
    0x35f9: v35f9 = SLOAD v35f4(0x33)
    0x35fb: v35fb(0x100) = CONST 
    0x35fe: v35fe(0x100) = EXP v35fb(0x100), v35f6(0x1)
    0x3600: v3600 = DIV v35f9, v35fe(0x100)
    0x3601: v3601(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3616: v3616 = AND v3601(0xffffffffffffffffffffffffffffffffffffffff), v3600
    0x3618: JUMP v729(0x730)

    Begin block 0x730
    prev=[0x35f3], succ=[]
    =================================
    0x731: v731(0x40) = CONST 
    0x733: v733 = MLOAD v731(0x40)
    0x736: v736(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x74b: v74b = AND v736(0xffffffffffffffffffffffffffffffffffffffff), v3616
    0x74c: v74c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x761: v761 = AND v74c(0xffffffffffffffffffffffffffffffffffffffff), v74b
    0x763: MSTORE v733, v761
    0x764: v764(0x20) = CONST 
    0x766: v766 = ADD v764(0x20), v733
    0x76a: v76a(0x40) = CONST 
    0x76c: v76c = MLOAD v76a(0x40)
    0x76f: v76f = SUB v766, v76c
    0x771: RETURN v76c, v76f

}

function isOwner()() public {
    Begin block 0x772
    prev=[], succ=[0x77a, 0x77e]
    =================================
    0x773: v773 = CALLVALUE 
    0x775: v775 = ISZERO v773
    0x776: v776(0x77e) = CONST 
    0x779: JUMPI v776(0x77e), v775

    Begin block 0x77a
    prev=[0x772], succ=[]
    =================================
    0x77a: v77a(0x0) = CONST 
    0x77d: REVERT v77a(0x0), v77a(0x0)

    Begin block 0x77e
    prev=[0x772], succ=[0x787]
    =================================
    0x780: v780(0x787) = CONST 
    0x783: v783(0x3619) = CONST 
    0x786: v786_0 = CALLPRIVATE v783(0x3619), v780(0x787)

    Begin block 0x787
    prev=[0x77e], succ=[]
    =================================
    0x788: v788(0x40) = CONST 
    0x78a: v78a = MLOAD v788(0x40)
    0x78d: v78d = ISZERO v786_0
    0x78e: v78e = ISZERO v78d
    0x78f: v78f = ISZERO v78e
    0x790: v790 = ISZERO v78f
    0x792: MSTORE v78a, v790
    0x793: v793(0x20) = CONST 
    0x795: v795 = ADD v793(0x20), v78a
    0x799: v799(0x40) = CONST 
    0x79b: v79b = MLOAD v799(0x40)
    0x79e: v79e = SUB v795, v79b
    0x7a0: RETURN v79b, v79e

}

function getExpectedReturn(uint256)() public {
    Begin block 0x7a1
    prev=[], succ=[0x7a9, 0x7ad]
    =================================
    0x7a2: v7a2 = CALLVALUE 
    0x7a4: v7a4 = ISZERO v7a2
    0x7a5: v7a5(0x7ad) = CONST 
    0x7a8: JUMPI v7a5(0x7ad), v7a4

    Begin block 0x7a9
    prev=[0x7a1], succ=[]
    =================================
    0x7a9: v7a9(0x0) = CONST 
    0x7ac: REVERT v7a9(0x0), v7a9(0x0)

    Begin block 0x7ad
    prev=[0x7a1], succ=[0x7c0, 0x7c4]
    =================================
    0x7af: v7af(0x7da) = CONST 
    0x7b2: v7b2(0x4) = CONST 
    0x7b5: v7b5 = CALLDATASIZE 
    0x7b6: v7b6 = SUB v7b5, v7b2(0x4)
    0x7b7: v7b7(0x20) = CONST 
    0x7ba: v7ba = LT v7b6, v7b7(0x20)
    0x7bb: v7bb = ISZERO v7ba
    0x7bc: v7bc(0x7c4) = CONST 
    0x7bf: JUMPI v7bc(0x7c4), v7bb

    Begin block 0x7c0
    prev=[0x7ad], succ=[]
    =================================
    0x7c0: v7c0(0x0) = CONST 
    0x7c3: REVERT v7c0(0x0), v7c0(0x0)

    Begin block 0x7c4
    prev=[0x7ad], succ=[0x3671]
    =================================
    0x7c6: v7c6 = ADD v7b2(0x4), v7b6
    0x7ca: v7ca = CALLDATALOAD v7b2(0x4)
    0x7cc: v7cc(0x20) = CONST 
    0x7ce: v7ce = ADD v7cc(0x20), v7b2(0x4)
    0x7d6: v7d6(0x3671) = CONST 
    0x7d9: JUMP v7d6(0x3671)

    Begin block 0x3671
    prev=[0x7c4], succ=[0x37a5, 0x37a9]
    =================================
    0x3672: v3672(0x0) = CONST 
    0x3675: v3675(0x0) = CONST 
    0x3679: v3679(0x35) = CONST 
    0x367b: v367b(0x0) = CONST 
    0x367e: v367e = SLOAD v3679(0x35)
    0x3680: v3680(0x100) = CONST 
    0x3683: v3683(0x1) = EXP v3680(0x100), v367b(0x0)
    0x3685: v3685 = DIV v367e, v3683(0x1)
    0x3686: v3686(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x369b: v369b = AND v3686(0xffffffffffffffffffffffffffffffffffffffff), v3685
    0x369c: v369c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36b1: v36b1 = AND v369c(0xffffffffffffffffffffffffffffffffffffffff), v369b
    0x36b2: v36b2(0x85e2c5b) = CONST 
    0x36b7: v36b7(0x39) = CONST 
    0x36b9: v36b9(0x0) = CONST 
    0x36bc: v36bc = SLOAD v36b7(0x39)
    0x36be: v36be(0x100) = CONST 
    0x36c1: v36c1(0x1) = EXP v36be(0x100), v36b9(0x0)
    0x36c3: v36c3 = DIV v36bc, v36c1(0x1)
    0x36c4: v36c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36d9: v36d9 = AND v36c4(0xffffffffffffffffffffffffffffffffffffffff), v36c3
    0x36da: v36da(0x38) = CONST 
    0x36dc: v36dc(0x0) = CONST 
    0x36df: v36df = SLOAD v36da(0x38)
    0x36e1: v36e1(0x100) = CONST 
    0x36e4: v36e4(0x1) = EXP v36e1(0x100), v36dc(0x0)
    0x36e6: v36e6 = DIV v36df, v36e4(0x1)
    0x36e7: v36e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36fc: v36fc = AND v36e7(0xffffffffffffffffffffffffffffffffffffffff), v36e6
    0x36fe: v36fe(0x1) = CONST 
    0x3700: v3700(0x0) = CONST 
    0x3702: v3702(0x40) = CONST 
    0x3704: v3704 = MLOAD v3702(0x40)
    0x3706: v3706(0xffffffff) = CONST 
    0x370b: v370b(0x85e2c5b) = AND v3706(0xffffffff), v36b2(0x85e2c5b)
    0x370c: v370c(0xe0) = CONST 
    0x370e: v370e(0x85e2c5b00000000000000000000000000000000000000000000000000000000) = SHL v370c(0xe0), v370b(0x85e2c5b)
    0x3710: MSTORE v3704, v370e(0x85e2c5b00000000000000000000000000000000000000000000000000000000)
    0x3711: v3711(0x4) = CONST 
    0x3713: v3713 = ADD v3711(0x4), v3704
    0x3716: v3716(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x372b: v372b = AND v3716(0xffffffffffffffffffffffffffffffffffffffff), v36d9
    0x372c: v372c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3741: v3741 = AND v372c(0xffffffffffffffffffffffffffffffffffffffff), v372b
    0x3743: MSTORE v3713, v3741
    0x3744: v3744(0x20) = CONST 
    0x3746: v3746 = ADD v3744(0x20), v3713
    0x3748: v3748(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x375d: v375d = AND v3748(0xffffffffffffffffffffffffffffffffffffffff), v36fc
    0x375e: v375e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3773: v3773 = AND v375e(0xffffffffffffffffffffffffffffffffffffffff), v375d
    0x3775: MSTORE v3746, v3773
    0x3776: v3776(0x20) = CONST 
    0x3778: v3778 = ADD v3776(0x20), v3746
    0x377b: MSTORE v3778, v7ca
    0x377c: v377c(0x20) = CONST 
    0x377e: v377e = ADD v377c(0x20), v3778
    0x3781: MSTORE v377e, v36fe(0x1)
    0x3782: v3782(0x20) = CONST 
    0x3784: v3784 = ADD v3782(0x20), v377e
    0x3787: MSTORE v3784, v3700(0x0)
    0x3788: v3788(0x20) = CONST 
    0x378a: v378a = ADD v3788(0x20), v3784
    0x3792: v3792(0x0) = CONST 
    0x3794: v3794(0x40) = CONST 
    0x3796: v3796 = MLOAD v3794(0x40)
    0x3799: v3799 = SUB v378a, v3796
    0x379d: v379d = EXTCODESIZE v36b1
    0x379e: v379e = ISZERO v379d
    0x37a0: v37a0 = ISZERO v379e
    0x37a1: v37a1(0x37a9) = CONST 
    0x37a4: JUMPI v37a1(0x37a9), v37a0

    Begin block 0x37a5
    prev=[0x3671], succ=[]
    =================================
    0x37a5: v37a5(0x0) = CONST 
    0x37a8: REVERT v37a5(0x0), v37a5(0x0)

    Begin block 0x37a9
    prev=[0x3671], succ=[0x37b4, 0x37bd]
    =================================
    0x37ab: v37ab = GAS 
    0x37ac: v37ac = STATICCALL v37ab, v36b1, v3796, v3799, v3796, v3792(0x0)
    0x37ad: v37ad = ISZERO v37ac
    0x37af: v37af = ISZERO v37ad
    0x37b0: v37b0(0x37bd) = CONST 
    0x37b3: JUMPI v37b0(0x37bd), v37af

    Begin block 0x37b4
    prev=[0x37a9], succ=[]
    =================================
    0x37b4: v37b4 = RETURNDATASIZE 
    0x37b5: v37b5(0x0) = CONST 
    0x37b8: RETURNDATACOPY v37b5(0x0), v37b5(0x0), v37b4
    0x37b9: v37b9 = RETURNDATASIZE 
    0x37ba: v37ba(0x0) = CONST 
    0x37bc: REVERT v37ba(0x0), v37b9

    Begin block 0x37bd
    prev=[0x37a9], succ=[0x37e3, 0x37e7]
    =================================
    0x37c2: v37c2(0x40) = CONST 
    0x37c4: v37c4 = MLOAD v37c2(0x40)
    0x37c5: v37c5 = RETURNDATASIZE 
    0x37c6: v37c6(0x0) = CONST 
    0x37c9: RETURNDATACOPY v37c4, v37c6(0x0), v37c5
    0x37ca: v37ca = RETURNDATASIZE 
    0x37cb: v37cb(0x1f) = CONST 
    0x37cd: v37cd(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v37cb(0x1f)
    0x37ce: v37ce(0x1f) = CONST 
    0x37d1: v37d1 = ADD v37ca, v37ce(0x1f)
    0x37d2: v37d2 = AND v37d1, v37cd(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x37d4: v37d4 = ADD v37c4, v37d2
    0x37d6: v37d6(0x40) = CONST 
    0x37d8: MSTORE v37d6(0x40), v37d4
    0x37da: v37da(0x40) = CONST 
    0x37dd: v37dd = LT v37ca, v37da(0x40)
    0x37de: v37de = ISZERO v37dd
    0x37df: v37df(0x37e7) = CONST 
    0x37e2: JUMPI v37df(0x37e7), v37de

    Begin block 0x37e3
    prev=[0x37bd], succ=[]
    =================================
    0x37e3: v37e3(0x0) = CONST 
    0x37e6: REVERT v37e3(0x0), v37e3(0x0)

    Begin block 0x37e7
    prev=[0x37bd], succ=[0x380d, 0x3811]
    =================================
    0x37e9: v37e9 = ADD v37c4, v37ca
    0x37ed: v37ed = MLOAD v37c4
    0x37ef: v37ef(0x20) = CONST 
    0x37f1: v37f1 = ADD v37ef(0x20), v37c4
    0x37f7: v37f7 = MLOAD v37f1
    0x37f8: v37f8(0x40) = CONST 
    0x37fa: v37fa = MLOAD v37f8(0x40)
    0x3800: v3800(0x100000000) = CONST 
    0x3807: v3807 = GT v37f7, v3800(0x100000000)
    0x3808: v3808 = ISZERO v3807
    0x3809: v3809(0x3811) = CONST 
    0x380c: JUMPI v3809(0x3811), v3808

    Begin block 0x380d
    prev=[0x37e7], succ=[]
    =================================
    0x380d: v380d(0x0) = CONST 
    0x3810: REVERT v380d(0x0), v380d(0x0)

    Begin block 0x3811
    prev=[0x37e7], succ=[0x3823, 0x3827]
    =================================
    0x3814: v3814 = ADD v37f7, v37c4
    0x3817: v3817(0x20) = CONST 
    0x381a: v381a = ADD v3814, v3817(0x20)
    0x381d: v381d = GT v381a, v37e9
    0x381e: v381e = ISZERO v381d
    0x381f: v381f(0x3827) = CONST 
    0x3822: JUMPI v381f(0x3827), v381e

    Begin block 0x3823
    prev=[0x3811], succ=[]
    =================================
    0x3823: v3823(0x0) = CONST 
    0x3826: REVERT v3823(0x0), v3823(0x0)

    Begin block 0x3827
    prev=[0x3811], succ=[0x3840, 0x3844]
    =================================
    0x3829: v3829 = MLOAD v3814
    0x382b: v382b(0x20) = CONST 
    0x382e: v382e = MUL v3829, v382b(0x20)
    0x3830: v3830 = ADD v381a, v382e
    0x3831: v3831 = GT v3830, v37e9
    0x3832: v3832(0x100000000) = CONST 
    0x3839: v3839 = GT v3829, v3832(0x100000000)
    0x383a: v383a = OR v3839, v3831
    0x383b: v383b = ISZERO v383a
    0x383c: v383c(0x3844) = CONST 
    0x383f: JUMPI v383c(0x3844), v383b

    Begin block 0x3840
    prev=[0x3827], succ=[]
    =================================
    0x3840: v3840(0x0) = CONST 
    0x3843: REVERT v3840(0x0), v3840(0x0)

    Begin block 0x3844
    prev=[0x3827], succ=[0x3860]
    =================================
    0x3847: MSTORE v37fa, v3829
    0x3848: v3848(0x20) = CONST 
    0x384b: v384b = ADD v37fa, v3848(0x20)
    0x3852: v3852 = MLOAD v3814
    0x3854: v3854(0x20) = CONST 
    0x3856: v3856 = ADD v3854(0x20), v3814
    0x3858: v3858(0x20) = CONST 
    0x385a: v385a = MUL v3858(0x20), v3852
    0x385e: v385e(0x0) = CONST 
    0xe668: ve668(0x3860) = CONST 
    0xe688: JUMP ve668(0x3860)

    Begin block 0x3860
    prev=[0x3844, 0x3869], succ=[0x3869, 0x387b]
    =================================
    0x3860_0x0: v3860_0 = PHI v385e(0x0), v3874
    0x3863: v3863 = LT v3860_0, v385a
    0x3864: v3864 = ISZERO v3863
    0x3865: v3865(0x387b) = CONST 
    0x3868: JUMPI v3865(0x387b), v3864

    Begin block 0x3869
    prev=[0x3860], succ=[0x3860]
    =================================
    0x3869_0x0: v3869_0 = PHI v385e(0x0), v3874
    0x386b: v386b = ADD v3856, v3869_0
    0x386c: v386c = MLOAD v386b
    0x386f: v386f = ADD v384b, v3869_0
    0x3870: MSTORE v386f, v386c
    0x3871: v3871(0x20) = CONST 
    0x3874: v3874 = ADD v3869_0, v3871(0x20)
    0x3877: v3877(0x3860) = CONST 
    0x387a: JUMP v3877(0x3860)

    Begin block 0x387b
    prev=[0x3860], succ=[0x7da]
    =================================
    0x3882: v3882 = ADD v385a, v384b
    0x3883: v3883(0x40) = CONST 
    0x3885: MSTORE v3883(0x40), v3882
    0x3895: JUMP v7af(0x7da)

    Begin block 0x7da
    prev=[0x387b], succ=[]
    =================================
    0x7db: v7db(0x40) = CONST 
    0x7dd: v7dd = MLOAD v7db(0x40)
    0x7e1: MSTORE v7dd, v37ed
    0x7e2: v7e2(0x20) = CONST 
    0x7e4: v7e4 = ADD v7e2(0x20), v7dd
    0x7e8: v7e8(0x40) = CONST 
    0x7ea: v7ea = MLOAD v7e8(0x40)
    0x7ed: v7ed = SUB v7e4, v7ea
    0x7ef: RETURN v7ea, v7ed

}

function set_new_UniSwapFactoryAddress(address)() public {
    Begin block 0x7f0
    prev=[], succ=[0x7f8, 0x7fc]
    =================================
    0x7f1: v7f1 = CALLVALUE 
    0x7f3: v7f3 = ISZERO v7f1
    0x7f4: v7f4(0x7fc) = CONST 
    0x7f7: JUMPI v7f4(0x7fc), v7f3

    Begin block 0x7f8
    prev=[0x7f0], succ=[]
    =================================
    0x7f8: v7f8(0x0) = CONST 
    0x7fb: REVERT v7f8(0x0), v7f8(0x0)

    Begin block 0x7fc
    prev=[0x7f0], succ=[0x80f, 0x813]
    =================================
    0x7fe: v7fe(0x83f) = CONST 
    0x801: v801(0x4) = CONST 
    0x804: v804 = CALLDATASIZE 
    0x805: v805 = SUB v804, v801(0x4)
    0x806: v806(0x20) = CONST 
    0x809: v809 = LT v805, v806(0x20)
    0x80a: v80a = ISZERO v809
    0x80b: v80b(0x813) = CONST 
    0x80e: JUMPI v80b(0x813), v80a

    Begin block 0x80f
    prev=[0x7fc], succ=[]
    =================================
    0x80f: v80f(0x0) = CONST 
    0x812: REVERT v80f(0x0), v80f(0x0)

    Begin block 0x813
    prev=[0x7fc], succ=[0x3896]
    =================================
    0x815: v815 = ADD v801(0x4), v805
    0x819: v819 = CALLDATALOAD v801(0x4)
    0x81a: v81a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82f: v82f = AND v81a(0xffffffffffffffffffffffffffffffffffffffff), v819
    0x831: v831(0x20) = CONST 
    0x833: v833 = ADD v831(0x20), v801(0x4)
    0x83b: v83b(0x3896) = CONST 
    0x83e: JUMP v83b(0x3896)

    Begin block 0x3896
    prev=[0x813], succ=[0x389e]
    =================================
    0x3897: v3897(0x389e) = CONST 
    0x389a: v389a(0x3619) = CONST 
    0x389d: v389d_0 = CALLPRIVATE v389a(0x3619), v3897(0x389e)

    Begin block 0x389e
    prev=[0x3896], succ=[0x38a3, 0x38f3]
    =================================
    0x389f: v389f(0x38f3) = CONST 
    0x38a2: JUMPI v389f(0x38f3), v389d_0

    Begin block 0x38a3
    prev=[0x389e], succ=[]
    =================================
    0x38a3: v38a3(0x40) = CONST 
    0x38a5: v38a5 = MLOAD v38a3(0x40)
    0x38a6: v38a6(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x38c8: MSTORE v38a5, v38a6(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x38c9: v38c9(0x4) = CONST 
    0x38cb: v38cb = ADD v38c9(0x4), v38a5
    0x38ce: v38ce(0x20) = CONST 
    0x38d0: v38d0 = ADD v38ce(0x20), v38cb
    0x38d3: v38d3 = SUB v38d0, v38cb
    0x38d5: MSTORE v38cb, v38d3
    0x38d6: v38d6(0x2c) = CONST 
    0x38d9: MSTORE v38d0, v38d6(0x2c)
    0x38da: v38da(0x20) = CONST 
    0x38dc: v38dc = ADD v38da(0x20), v38d0
    0x38de: v38de(0x4055) = CONST 
    0x38e1: v38e1(0x2c) = CONST 
    0x38e4: CODECOPY v38dc, v38de(0x4055), v38e1(0x2c)
    0x38e5: v38e5(0x40) = CONST 
    0x38e7: v38e7 = ADD v38e5(0x40), v38dc
    0x38eb: v38eb(0x40) = CONST 
    0x38ed: v38ed = MLOAD v38eb(0x40)
    0x38f0: v38f0 = SUB v38e7, v38ed
    0x38f2: REVERT v38ed, v38f0

    Begin block 0x38f3
    prev=[0x389e], succ=[0x83f]
    =================================
    0x38f5: v38f5(0x34) = CONST 
    0x38f7: v38f7(0x0) = CONST 
    0x38f9: v38f9(0x100) = CONST 
    0x38fc: v38fc(0x1) = EXP v38f9(0x100), v38f7(0x0)
    0x38fe: v38fe = SLOAD v38f5(0x34)
    0x3900: v3900(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3915: v3915(0xffffffffffffffffffffffffffffffffffffffff) = MUL v3900(0xffffffffffffffffffffffffffffffffffffffff), v38fc(0x1)
    0x3916: v3916(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v3915(0xffffffffffffffffffffffffffffffffffffffff)
    0x3917: v3917 = AND v3916(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v38fe
    0x391a: v391a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x392f: v392f = AND v391a(0xffffffffffffffffffffffffffffffffffffffff), v82f
    0x3930: v3930 = MUL v392f, v38fc(0x1)
    0x3931: v3931 = OR v3930, v3917
    0x3933: SSTORE v38f5(0x34), v3931
    0x3936: JUMP v7fe(0x83f)

    Begin block 0x83f
    prev=[0x38f3], succ=[]
    =================================
    0x840: STOP 

}

function getMaxTokens(address,address,uint256)() public {
    Begin block 0x841
    prev=[], succ=[0x849, 0x84d]
    =================================
    0x842: v842 = CALLVALUE 
    0x844: v844 = ISZERO v842
    0x845: v845(0x84d) = CONST 
    0x848: JUMPI v845(0x84d), v844

    Begin block 0x849
    prev=[0x841], succ=[]
    =================================
    0x849: v849(0x0) = CONST 
    0x84c: REVERT v849(0x0), v849(0x0)

    Begin block 0x84d
    prev=[0x841], succ=[0x860, 0x864]
    =================================
    0x84f: v84f(0x8ba) = CONST 
    0x852: v852(0x4) = CONST 
    0x855: v855 = CALLDATASIZE 
    0x856: v856 = SUB v855, v852(0x4)
    0x857: v857(0x60) = CONST 
    0x85a: v85a = LT v856, v857(0x60)
    0x85b: v85b = ISZERO v85a
    0x85c: v85c(0x864) = CONST 
    0x85f: JUMPI v85c(0x864), v85b

    Begin block 0x860
    prev=[0x84d], succ=[]
    =================================
    0x860: v860(0x0) = CONST 
    0x863: REVERT v860(0x0), v860(0x0)

    Begin block 0x864
    prev=[0x84d], succ=[0x8ba]
    =================================
    0x866: v866 = ADD v852(0x4), v856
    0x86a: v86a = CALLDATALOAD v852(0x4)
    0x86b: v86b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x880: v880 = AND v86b(0xffffffffffffffffffffffffffffffffffffffff), v86a
    0x882: v882(0x20) = CONST 
    0x884: v884 = ADD v882(0x20), v852(0x4)
    0x88a: v88a = CALLDATALOAD v884
    0x88b: v88b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a0: v8a0 = AND v88b(0xffffffffffffffffffffffffffffffffffffffff), v88a
    0x8a2: v8a2(0x20) = CONST 
    0x8a4: v8a4 = ADD v8a2(0x20), v884
    0x8aa: v8aa = CALLDATALOAD v8a4
    0x8ac: v8ac(0x20) = CONST 
    0x8ae: v8ae = ADD v8ac(0x20), v8a4
    0x8b6: v8b6(0x3937) = CONST 
    0x8b9: v8b9_0 = CALLPRIVATE v8b6(0x3937), v8aa, v8a0, v880, v84f(0x8ba)

    Begin block 0x8ba
    prev=[0x864], succ=[]
    =================================
    0x8bb: v8bb(0x40) = CONST 
    0x8bd: v8bd = MLOAD v8bb(0x40)
    0x8c1: MSTORE v8bd, v8b9_0
    0x8c2: v8c2(0x20) = CONST 
    0x8c4: v8c4 = ADD v8c2(0x20), v8bd
    0x8c8: v8c8(0x40) = CONST 
    0x8ca: v8ca = MLOAD v8c8(0x40)
    0x8cd: v8cd = SUB v8c4, v8ca
    0x8cf: RETURN v8ca, v8cd

}

function getTokenReserves(address,address)() public {
    Begin block 0x8d0
    prev=[], succ=[0x8d8, 0x8dc]
    =================================
    0x8d1: v8d1 = CALLVALUE 
    0x8d3: v8d3 = ISZERO v8d1
    0x8d4: v8d4(0x8dc) = CONST 
    0x8d7: JUMPI v8d4(0x8dc), v8d3

    Begin block 0x8d8
    prev=[0x8d0], succ=[]
    =================================
    0x8d8: v8d8(0x0) = CONST 
    0x8db: REVERT v8d8(0x0), v8d8(0x0)

    Begin block 0x8dc
    prev=[0x8d0], succ=[0x8ef, 0x8f3]
    =================================
    0x8de: v8de(0x93f) = CONST 
    0x8e1: v8e1(0x4) = CONST 
    0x8e4: v8e4 = CALLDATASIZE 
    0x8e5: v8e5 = SUB v8e4, v8e1(0x4)
    0x8e6: v8e6(0x40) = CONST 
    0x8e9: v8e9 = LT v8e5, v8e6(0x40)
    0x8ea: v8ea = ISZERO v8e9
    0x8eb: v8eb(0x8f3) = CONST 
    0x8ee: JUMPI v8eb(0x8f3), v8ea

    Begin block 0x8ef
    prev=[0x8dc], succ=[]
    =================================
    0x8ef: v8ef(0x0) = CONST 
    0x8f2: REVERT v8ef(0x0), v8ef(0x0)

    Begin block 0x8f3
    prev=[0x8dc], succ=[0x3a46]
    =================================
    0x8f5: v8f5 = ADD v8e1(0x4), v8e5
    0x8f9: v8f9 = CALLDATALOAD v8e1(0x4)
    0x8fa: v8fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x90f: v90f = AND v8fa(0xffffffffffffffffffffffffffffffffffffffff), v8f9
    0x911: v911(0x20) = CONST 
    0x913: v913 = ADD v911(0x20), v8e1(0x4)
    0x919: v919 = CALLDATALOAD v913
    0x91a: v91a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x92f: v92f = AND v91a(0xffffffffffffffffffffffffffffffffffffffff), v919
    0x931: v931(0x20) = CONST 
    0x933: v933 = ADD v931(0x20), v913
    0x93b: v93b(0x3a46) = CONST 
    0x93e: JUMP v93b(0x3a46)

    Begin block 0x3a46
    prev=[0x8f3], succ=[0x3ac2, 0x3ac6]
    =================================
    0x3a47: v3a47(0x0) = CONST 
    0x3a4b: v3a4b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a60: v3a60 = AND v3a4b(0xffffffffffffffffffffffffffffffffffffffff), v92f
    0x3a61: v3a61(0x70a08231) = CONST 
    0x3a67: v3a67(0x40) = CONST 
    0x3a69: v3a69 = MLOAD v3a67(0x40)
    0x3a6b: v3a6b(0xffffffff) = CONST 
    0x3a70: v3a70(0x70a08231) = AND v3a6b(0xffffffff), v3a61(0x70a08231)
    0x3a71: v3a71(0xe0) = CONST 
    0x3a73: v3a73(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL v3a71(0xe0), v3a70(0x70a08231)
    0x3a75: MSTORE v3a69, v3a73(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x3a76: v3a76(0x4) = CONST 
    0x3a78: v3a78 = ADD v3a76(0x4), v3a69
    0x3a7b: v3a7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a90: v3a90 = AND v3a7b(0xffffffffffffffffffffffffffffffffffffffff), v90f
    0x3a91: v3a91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3aa6: v3aa6 = AND v3a91(0xffffffffffffffffffffffffffffffffffffffff), v3a90
    0x3aa8: MSTORE v3a78, v3aa6
    0x3aa9: v3aa9(0x20) = CONST 
    0x3aab: v3aab = ADD v3aa9(0x20), v3a78
    0x3aaf: v3aaf(0x20) = CONST 
    0x3ab1: v3ab1(0x40) = CONST 
    0x3ab3: v3ab3 = MLOAD v3ab1(0x40)
    0x3ab6: v3ab6 = SUB v3aab, v3ab3
    0x3aba: v3aba = EXTCODESIZE v3a60
    0x3abb: v3abb = ISZERO v3aba
    0x3abd: v3abd = ISZERO v3abb
    0x3abe: v3abe(0x3ac6) = CONST 
    0x3ac1: JUMPI v3abe(0x3ac6), v3abd

    Begin block 0x3ac2
    prev=[0x3a46], succ=[]
    =================================
    0x3ac2: v3ac2(0x0) = CONST 
    0x3ac5: REVERT v3ac2(0x0), v3ac2(0x0)

    Begin block 0x3ac6
    prev=[0x3a46], succ=[0x3ad1, 0x3ada]
    =================================
    0x3ac8: v3ac8 = GAS 
    0x3ac9: v3ac9 = STATICCALL v3ac8, v3a60, v3ab3, v3ab6, v3ab3, v3aaf(0x20)
    0x3aca: v3aca = ISZERO v3ac9
    0x3acc: v3acc = ISZERO v3aca
    0x3acd: v3acd(0x3ada) = CONST 
    0x3ad0: JUMPI v3acd(0x3ada), v3acc

    Begin block 0x3ad1
    prev=[0x3ac6], succ=[]
    =================================
    0x3ad1: v3ad1 = RETURNDATASIZE 
    0x3ad2: v3ad2(0x0) = CONST 
    0x3ad5: RETURNDATACOPY v3ad2(0x0), v3ad2(0x0), v3ad1
    0x3ad6: v3ad6 = RETURNDATASIZE 
    0x3ad7: v3ad7(0x0) = CONST 
    0x3ad9: REVERT v3ad7(0x0), v3ad6

    Begin block 0x3ada
    prev=[0x3ac6], succ=[0x3aec, 0x3af0]
    =================================
    0x3adf: v3adf(0x40) = CONST 
    0x3ae1: v3ae1 = MLOAD v3adf(0x40)
    0x3ae2: v3ae2 = RETURNDATASIZE 
    0x3ae3: v3ae3(0x20) = CONST 
    0x3ae6: v3ae6 = LT v3ae2, v3ae3(0x20)
    0x3ae7: v3ae7 = ISZERO v3ae6
    0x3ae8: v3ae8(0x3af0) = CONST 
    0x3aeb: JUMPI v3ae8(0x3af0), v3ae7

    Begin block 0x3aec
    prev=[0x3ada], succ=[]
    =================================
    0x3aec: v3aec(0x0) = CONST 
    0x3aef: REVERT v3aec(0x0), v3aec(0x0)

    Begin block 0x3af0
    prev=[0x3ada], succ=[0x93f]
    =================================
    0x3af2: v3af2 = ADD v3ae1, v3ae2
    0x3af6: v3af6 = MLOAD v3ae1
    0x3af8: v3af8(0x20) = CONST 
    0x3afa: v3afa = ADD v3af8(0x20), v3ae1
    0x3b0c: JUMP v8de(0x93f)

    Begin block 0x93f
    prev=[0x3af0], succ=[]
    =================================
    0x940: v940(0x40) = CONST 
    0x942: v942 = MLOAD v940(0x40)
    0x946: MSTORE v942, v3af6
    0x947: v947(0x20) = CONST 
    0x949: v949 = ADD v947(0x20), v942
    0x94d: v94d(0x40) = CONST 
    0x94f: v94f = MLOAD v94d(0x40)
    0x952: v952 = SUB v949, v94f
    0x954: RETURN v94f, v952

}

function LetsInvest(address,uint256)() public {
    Begin block 0x955
    prev=[], succ=[0x967, 0x96b]
    =================================
    0x956: v956(0x9a1) = CONST 
    0x959: v959(0x4) = CONST 
    0x95c: v95c = CALLDATASIZE 
    0x95d: v95d = SUB v95c, v959(0x4)
    0x95e: v95e(0x40) = CONST 
    0x961: v961 = LT v95d, v95e(0x40)
    0x962: v962 = ISZERO v961
    0x963: v963(0x96b) = CONST 
    0x966: JUMPI v963(0x96b), v962

    Begin block 0x967
    prev=[0x955], succ=[]
    =================================
    0x967: v967(0x0) = CONST 
    0x96a: REVERT v967(0x0), v967(0x0)

    Begin block 0x96b
    prev=[0x955], succ=[0x9a1]
    =================================
    0x96d: v96d = ADD v959(0x4), v95d
    0x971: v971 = CALLDATALOAD v959(0x4)
    0x972: v972(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x987: v987 = AND v972(0xffffffffffffffffffffffffffffffffffffffff), v971
    0x989: v989(0x20) = CONST 
    0x98b: v98b = ADD v989(0x20), v959(0x4)
    0x991: v991 = CALLDATALOAD v98b
    0x993: v993(0x20) = CONST 
    0x995: v995 = ADD v993(0x20), v98b
    0x99d: v99d(0xac4) = CONST 
    0x9a0: v9a0_0 = CALLPRIVATE v99d(0xac4), v991, v987, v956(0x9a1)

    Begin block 0x9a1
    prev=[0x96b], succ=[]
    =================================
    0x9a2: v9a2(0x40) = CONST 
    0x9a4: v9a4 = MLOAD v9a2(0x40)
    0x9a8: MSTORE v9a4, v9a0_0
    0x9a9: v9a9(0x20) = CONST 
    0x9ab: v9ab = ADD v9a9(0x20), v9a4
    0x9af: v9af(0x40) = CONST 
    0x9b1: v9b1 = MLOAD v9af(0x40)
    0x9b4: v9b4 = SUB v9ab, v9b1
    0x9b6: RETURN v9b1, v9b4

}

function NEWDAI_TOKEN_ADDRESS()() public {
    Begin block 0x9b7
    prev=[], succ=[0x9bf, 0x9c3]
    =================================
    0x9b8: v9b8 = CALLVALUE 
    0x9ba: v9ba = ISZERO v9b8
    0x9bb: v9bb(0x9c3) = CONST 
    0x9be: JUMPI v9bb(0x9c3), v9ba

    Begin block 0x9bf
    prev=[0x9b7], succ=[]
    =================================
    0x9bf: v9bf(0x0) = CONST 
    0x9c2: REVERT v9bf(0x0), v9bf(0x0)

    Begin block 0x9c3
    prev=[0x9b7], succ=[0x3b0d]
    =================================
    0x9c5: v9c5(0x9cc) = CONST 
    0x9c8: v9c8(0x3b0d) = CONST 
    0x9cb: JUMP v9c8(0x3b0d)

    Begin block 0x3b0d
    prev=[0x9c3], succ=[0x9cc]
    =================================
    0x3b0e: v3b0e(0x36) = CONST 
    0x3b10: v3b10(0x0) = CONST 
    0x3b13: v3b13 = SLOAD v3b0e(0x36)
    0x3b15: v3b15(0x100) = CONST 
    0x3b18: v3b18(0x1) = EXP v3b15(0x100), v3b10(0x0)
    0x3b1a: v3b1a = DIV v3b13, v3b18(0x1)
    0x3b1b: v3b1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b30: v3b30 = AND v3b1b(0xffffffffffffffffffffffffffffffffffffffff), v3b1a
    0x3b32: JUMP v9c5(0x9cc)

    Begin block 0x9cc
    prev=[0x3b0d], succ=[]
    =================================
    0x9cd: v9cd(0x40) = CONST 
    0x9cf: v9cf = MLOAD v9cd(0x40)
    0x9d2: v9d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e7: v9e7 = AND v9d2(0xffffffffffffffffffffffffffffffffffffffff), v3b30
    0x9e8: v9e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fd: v9fd = AND v9e8(0xffffffffffffffffffffffffffffffffffffffff), v9e7
    0x9ff: MSTORE v9cf, v9fd
    0xa00: va00(0x20) = CONST 
    0xa02: va02 = ADD va00(0x20), v9cf
    0xa06: va06(0x40) = CONST 
    0xa08: va08 = MLOAD va06(0x40)
    0xa0b: va0b = SUB va02, va08
    0xa0d: RETURN va08, va0b

}

function getTotalShares(address)() public {
    Begin block 0xa0e
    prev=[], succ=[0xa16, 0xa1a]
    =================================
    0xa0f: va0f = CALLVALUE 
    0xa11: va11 = ISZERO va0f
    0xa12: va12(0xa1a) = CONST 
    0xa15: JUMPI va12(0xa1a), va11

    Begin block 0xa16
    prev=[0xa0e], succ=[]
    =================================
    0xa16: va16(0x0) = CONST 
    0xa19: REVERT va16(0x0), va16(0x0)

    Begin block 0xa1a
    prev=[0xa0e], succ=[0xa2d, 0xa31]
    =================================
    0xa1c: va1c(0xa5d) = CONST 
    0xa1f: va1f(0x4) = CONST 
    0xa22: va22 = CALLDATASIZE 
    0xa23: va23 = SUB va22, va1f(0x4)
    0xa24: va24(0x20) = CONST 
    0xa27: va27 = LT va23, va24(0x20)
    0xa28: va28 = ISZERO va27
    0xa29: va29(0xa31) = CONST 
    0xa2c: JUMPI va29(0xa31), va28

    Begin block 0xa2d
    prev=[0xa1a], succ=[]
    =================================
    0xa2d: va2d(0x0) = CONST 
    0xa30: REVERT va2d(0x0), va2d(0x0)

    Begin block 0xa31
    prev=[0xa1a], succ=[0x3b33]
    =================================
    0xa33: va33 = ADD va1f(0x4), va23
    0xa37: va37 = CALLDATALOAD va1f(0x4)
    0xa38: va38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4d: va4d = AND va38(0xffffffffffffffffffffffffffffffffffffffff), va37
    0xa4f: va4f(0x20) = CONST 
    0xa51: va51 = ADD va4f(0x20), va1f(0x4)
    0xa59: va59(0x3b33) = CONST 
    0xa5c: JUMP va59(0x3b33)

    Begin block 0x3b33
    prev=[0xa31], succ=[0x3b78, 0x3b7c]
    =================================
    0x3b34: v3b34(0x0) = CONST 
    0x3b38: v3b38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b4d: v3b4d = AND v3b38(0xffffffffffffffffffffffffffffffffffffffff), va4d
    0x3b4e: v3b4e(0x18160ddd) = CONST 
    0x3b53: v3b53(0x40) = CONST 
    0x3b55: v3b55 = MLOAD v3b53(0x40)
    0x3b57: v3b57(0xffffffff) = CONST 
    0x3b5c: v3b5c(0x18160ddd) = AND v3b57(0xffffffff), v3b4e(0x18160ddd)
    0x3b5d: v3b5d(0xe0) = CONST 
    0x3b5f: v3b5f(0x18160ddd00000000000000000000000000000000000000000000000000000000) = SHL v3b5d(0xe0), v3b5c(0x18160ddd)
    0x3b61: MSTORE v3b55, v3b5f(0x18160ddd00000000000000000000000000000000000000000000000000000000)
    0x3b62: v3b62(0x4) = CONST 
    0x3b64: v3b64 = ADD v3b62(0x4), v3b55
    0x3b65: v3b65(0x20) = CONST 
    0x3b67: v3b67(0x40) = CONST 
    0x3b69: v3b69 = MLOAD v3b67(0x40)
    0x3b6c: v3b6c = SUB v3b64, v3b69
    0x3b70: v3b70 = EXTCODESIZE v3b4d
    0x3b71: v3b71 = ISZERO v3b70
    0x3b73: v3b73 = ISZERO v3b71
    0x3b74: v3b74(0x3b7c) = CONST 
    0x3b77: JUMPI v3b74(0x3b7c), v3b73

    Begin block 0x3b78
    prev=[0x3b33], succ=[]
    =================================
    0x3b78: v3b78(0x0) = CONST 
    0x3b7b: REVERT v3b78(0x0), v3b78(0x0)

    Begin block 0x3b7c
    prev=[0x3b33], succ=[0x3b87, 0x3b90]
    =================================
    0x3b7e: v3b7e = GAS 
    0x3b7f: v3b7f = STATICCALL v3b7e, v3b4d, v3b69, v3b6c, v3b69, v3b65(0x20)
    0x3b80: v3b80 = ISZERO v3b7f
    0x3b82: v3b82 = ISZERO v3b80
    0x3b83: v3b83(0x3b90) = CONST 
    0x3b86: JUMPI v3b83(0x3b90), v3b82

    Begin block 0x3b87
    prev=[0x3b7c], succ=[]
    =================================
    0x3b87: v3b87 = RETURNDATASIZE 
    0x3b88: v3b88(0x0) = CONST 
    0x3b8b: RETURNDATACOPY v3b88(0x0), v3b88(0x0), v3b87
    0x3b8c: v3b8c = RETURNDATASIZE 
    0x3b8d: v3b8d(0x0) = CONST 
    0x3b8f: REVERT v3b8d(0x0), v3b8c

    Begin block 0x3b90
    prev=[0x3b7c], succ=[0x3ba2, 0x3ba6]
    =================================
    0x3b95: v3b95(0x40) = CONST 
    0x3b97: v3b97 = MLOAD v3b95(0x40)
    0x3b98: v3b98 = RETURNDATASIZE 
    0x3b99: v3b99(0x20) = CONST 
    0x3b9c: v3b9c = LT v3b98, v3b99(0x20)
    0x3b9d: v3b9d = ISZERO v3b9c
    0x3b9e: v3b9e(0x3ba6) = CONST 
    0x3ba1: JUMPI v3b9e(0x3ba6), v3b9d

    Begin block 0x3ba2
    prev=[0x3b90], succ=[]
    =================================
    0x3ba2: v3ba2(0x0) = CONST 
    0x3ba5: REVERT v3ba2(0x0), v3ba2(0x0)

    Begin block 0x3ba6
    prev=[0x3b90], succ=[0xa5d]
    =================================
    0x3ba8: v3ba8 = ADD v3b97, v3b98
    0x3bac: v3bac = MLOAD v3b97
    0x3bae: v3bae(0x20) = CONST 
    0x3bb0: v3bb0 = ADD v3bae(0x20), v3b97
    0x3bc1: JUMP va1c(0xa5d)

    Begin block 0xa5d
    prev=[0x3ba6], succ=[]
    =================================
    0xa5e: va5e(0x40) = CONST 
    0xa60: va60 = MLOAD va5e(0x40)
    0xa64: MSTORE va60, v3bac
    0xa65: va65(0x20) = CONST 
    0xa67: va67 = ADD va65(0x20), va60
    0xa6b: va6b(0x40) = CONST 
    0xa6d: va6d = MLOAD va6b(0x40)
    0xa70: va70 = SUB va67, va6d
    0xa72: RETURN va6d, va70

}

function transferOwnership(address)() public {
    Begin block 0xa73
    prev=[], succ=[0xa7b, 0xa7f]
    =================================
    0xa74: va74 = CALLVALUE 
    0xa76: va76 = ISZERO va74
    0xa77: va77(0xa7f) = CONST 
    0xa7a: JUMPI va77(0xa7f), va76

    Begin block 0xa7b
    prev=[0xa73], succ=[]
    =================================
    0xa7b: va7b(0x0) = CONST 
    0xa7e: REVERT va7b(0x0), va7b(0x0)

    Begin block 0xa7f
    prev=[0xa73], succ=[0xa92, 0xa96]
    =================================
    0xa81: va81(0xac2) = CONST 
    0xa84: va84(0x4) = CONST 
    0xa87: va87 = CALLDATASIZE 
    0xa88: va88 = SUB va87, va84(0x4)
    0xa89: va89(0x20) = CONST 
    0xa8c: va8c = LT va88, va89(0x20)
    0xa8d: va8d = ISZERO va8c
    0xa8e: va8e(0xa96) = CONST 
    0xa91: JUMPI va8e(0xa96), va8d

    Begin block 0xa92
    prev=[0xa7f], succ=[]
    =================================
    0xa92: va92(0x0) = CONST 
    0xa95: REVERT va92(0x0), va92(0x0)

    Begin block 0xa96
    prev=[0xa7f], succ=[0xac2]
    =================================
    0xa98: va98 = ADD va84(0x4), va88
    0xa9c: va9c = CALLDATALOAD va84(0x4)
    0xa9d: va9d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab2: vab2 = AND va9d(0xffffffffffffffffffffffffffffffffffffffff), va9c
    0xab4: vab4(0x20) = CONST 
    0xab6: vab6 = ADD vab4(0x20), va84(0x4)
    0xabe: vabe(0x3bc2) = CONST 
    0xac1: CALLPRIVATE vabe(0x3bc2), vab2, va81(0xac2)

    Begin block 0xac2
    prev=[0xa96], succ=[]
    =================================
    0xac3: STOP 

}

function 0xac4(vac4arg0, vac4arg1, vac4arg2) private {
    Begin block 0xac4
    prev=[], succ=[0xadb, 0x23130]
    =================================
    0xac5: vac5(0x0) = CONST 
    0xac7: vac7(0x33) = CONST 
    0xac9: vac9(0x0) = CONST 
    0xacc: vacc = SLOAD vac7(0x33)
    0xace: vace(0x100) = CONST 
    0xad1: vad1(0x1) = EXP vace(0x100), vac9(0x0)
    0xad3: vad3 = DIV vacc, vad1(0x1)
    0xad4: vad4(0xff) = CONST 
    0xad6: vad6 = AND vad4(0xff), vad3
    0xad7: vad7(0x23130) = CONST 
    0xada: JUMPI vad7(0x23130), vad6

    Begin block 0xadb
    prev=[0xac4], succ=[0xbc0, 0xbc4]
    =================================
    0xadb: vadb(0x0) = CONST 
    0xadd: vadd(0x37) = CONST 
    0xadf: vadf(0x0) = CONST 
    0xae2: vae2 = SLOAD vadd(0x37)
    0xae4: vae4(0x100) = CONST 
    0xae7: vae7(0x1) = EXP vae4(0x100), vadf(0x0)
    0xae9: vae9 = DIV vae2, vae7(0x1)
    0xaea: vaea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaff: vaff = AND vaea(0xffffffffffffffffffffffffffffffffffffffff), vae9
    0xb02: vb02(0x0) = CONST 
    0xb04: vb04(0x34) = CONST 
    0xb06: vb06(0x0) = CONST 
    0xb09: vb09 = SLOAD vb04(0x34)
    0xb0b: vb0b(0x100) = CONST 
    0xb0e: vb0e(0x1) = EXP vb0b(0x100), vb06(0x0)
    0xb10: vb10 = DIV vb09, vb0e(0x1)
    0xb11: vb11(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb26: vb26 = AND vb11(0xffffffffffffffffffffffffffffffffffffffff), vb10
    0xb27: vb27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb3c: vb3c = AND vb27(0xffffffffffffffffffffffffffffffffffffffff), vb26
    0xb3d: vb3d(0x6f2bf62) = CONST 
    0xb42: vb42(0x37) = CONST 
    0xb44: vb44(0x0) = CONST 
    0xb47: vb47 = SLOAD vb42(0x37)
    0xb49: vb49(0x100) = CONST 
    0xb4c: vb4c(0x1) = EXP vb49(0x100), vb44(0x0)
    0xb4e: vb4e = DIV vb47, vb4c(0x1)
    0xb4f: vb4f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb64: vb64 = AND vb4f(0xffffffffffffffffffffffffffffffffffffffff), vb4e
    0xb65: vb65(0x40) = CONST 
    0xb67: vb67 = MLOAD vb65(0x40)
    0xb69: vb69(0xffffffff) = CONST 
    0xb6e: vb6e(0x6f2bf62) = AND vb69(0xffffffff), vb3d(0x6f2bf62)
    0xb6f: vb6f(0xe0) = CONST 
    0xb71: vb71(0x6f2bf6200000000000000000000000000000000000000000000000000000000) = SHL vb6f(0xe0), vb6e(0x6f2bf62)
    0xb73: MSTORE vb67, vb71(0x6f2bf6200000000000000000000000000000000000000000000000000000000)
    0xb74: vb74(0x4) = CONST 
    0xb76: vb76 = ADD vb74(0x4), vb67
    0xb79: vb79(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8e: vb8e = AND vb79(0xffffffffffffffffffffffffffffffffffffffff), vb64
    0xb8f: vb8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba4: vba4 = AND vb8f(0xffffffffffffffffffffffffffffffffffffffff), vb8e
    0xba6: MSTORE vb76, vba4
    0xba7: vba7(0x20) = CONST 
    0xba9: vba9 = ADD vba7(0x20), vb76
    0xbad: vbad(0x20) = CONST 
    0xbaf: vbaf(0x40) = CONST 
    0xbb1: vbb1 = MLOAD vbaf(0x40)
    0xbb4: vbb4 = SUB vba9, vbb1
    0xbb8: vbb8 = EXTCODESIZE vb3c
    0xbb9: vbb9 = ISZERO vbb8
    0xbbb: vbbb = ISZERO vbb9
    0xbbc: vbbc(0xbc4) = CONST 
    0xbbf: JUMPI vbbc(0xbc4), vbbb

    Begin block 0xbc0
    prev=[0xadb], succ=[]
    =================================
    0xbc0: vbc0(0x0) = CONST 
    0xbc3: REVERT vbc0(0x0), vbc0(0x0)

    Begin block 0xbc4
    prev=[0xadb], succ=[0xbcf, 0xbd8]
    =================================
    0xbc6: vbc6 = GAS 
    0xbc7: vbc7 = STATICCALL vbc6, vb3c, vbb1, vbb4, vbb1, vbad(0x20)
    0xbc8: vbc8 = ISZERO vbc7
    0xbca: vbca = ISZERO vbc8
    0xbcb: vbcb(0xbd8) = CONST 
    0xbce: JUMPI vbcb(0xbd8), vbca

    Begin block 0xbcf
    prev=[0xbc4], succ=[]
    =================================
    0xbcf: vbcf = RETURNDATASIZE 
    0xbd0: vbd0(0x0) = CONST 
    0xbd3: RETURNDATACOPY vbd0(0x0), vbd0(0x0), vbcf
    0xbd4: vbd4 = RETURNDATASIZE 
    0xbd5: vbd5(0x0) = CONST 
    0xbd7: REVERT vbd5(0x0), vbd4

    Begin block 0xbd8
    prev=[0xbc4], succ=[0xbea, 0xbee]
    =================================
    0xbdd: vbdd(0x40) = CONST 
    0xbdf: vbdf = MLOAD vbdd(0x40)
    0xbe0: vbe0 = RETURNDATASIZE 
    0xbe1: vbe1(0x20) = CONST 
    0xbe4: vbe4 = LT vbe0, vbe1(0x20)
    0xbe5: vbe5 = ISZERO vbe4
    0xbe6: vbe6(0xbee) = CONST 
    0xbe9: JUMPI vbe6(0xbee), vbe5

    Begin block 0xbea
    prev=[0xbd8], succ=[]
    =================================
    0xbea: vbea(0x0) = CONST 
    0xbed: REVERT vbea(0x0), vbea(0x0)

    Begin block 0xbee
    prev=[0xbd8], succ=[0xc12]
    =================================
    0xbf0: vbf0 = ADD vbdf, vbe0
    0xbf4: vbf4 = MLOAD vbdf
    0xbf6: vbf6(0x20) = CONST 
    0xbf8: vbf8 = ADD vbf6(0x20), vbdf
    0xc02: vc02(0x0) = CONST 
    0xc04: vc04(0xc1a) = CONST 
    0xc07: vc07(0xc12) = CONST 
    0xc0a: vc0a = CALLVALUE 
    0xc0b: vc0b(0x1f9) = CONST 
    0xc0e: vc0e(0x3c2b) = CONST 
    0xc11: vc11_0 = CALLPRIVATE vc0e(0x3c2b), vc0b(0x1f9), vc0a, vc07(0xc12)

    Begin block 0xc12
    prev=[0xbee], succ=[0xc1a]
    =================================
    0xc13: vc13(0x3e8) = CONST 
    0xc16: vc16(0x3cb1) = CONST 
    0xc19: vc19_0 = CALLPRIVATE vc16(0x3cb1), vc13(0x3e8), vc11_0, vc04(0xc1a)

    Begin block 0xc1a
    prev=[0xc12], succ=[0xc28]
    =================================
    0xc1d: vc1d(0x0) = CONST 
    0xc1f: vc1f(0xc28) = CONST 
    0xc22: vc22 = CALLVALUE 
    0xc24: vc24(0x3cfb) = CONST 
    0xc27: vc27_0 = CALLPRIVATE vc24(0x3cfb), vc19_0, vc22, vc1f(0xc28)

    Begin block 0xc28
    prev=[0xc1a], succ=[0xc34, 0xe49]
    =================================
    0xc2b: vc2b(0x0) = CONST 
    0xc2e: vc2e = EQ vac4arg0, vc2b(0x0)
    0xc2f: vc2f = ISZERO vc2e
    0xc30: vc30(0xe49) = CONST 
    0xc33: JUMPI vc30(0xe49), vc2f

    Begin block 0xc34
    prev=[0xc28], succ=[0xd60, 0xd64]
    =================================
    0xc34: vc34(0x35) = CONST 
    0xc36: vc36(0x0) = CONST 
    0xc39: vc39 = SLOAD vc34(0x35)
    0xc3b: vc3b(0x100) = CONST 
    0xc3e: vc3e(0x1) = EXP vc3b(0x100), vc36(0x0)
    0xc40: vc40 = DIV vc39, vc3e(0x1)
    0xc41: vc41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc56: vc56 = AND vc41(0xffffffffffffffffffffffffffffffffffffffff), vc40
    0xc57: vc57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc6c: vc6c = AND vc57(0xffffffffffffffffffffffffffffffffffffffff), vc56
    0xc6d: vc6d(0x85e2c5b) = CONST 
    0xc72: vc72(0x39) = CONST 
    0xc74: vc74(0x0) = CONST 
    0xc77: vc77 = SLOAD vc72(0x39)
    0xc79: vc79(0x100) = CONST 
    0xc7c: vc7c(0x1) = EXP vc79(0x100), vc74(0x0)
    0xc7e: vc7e = DIV vc77, vc7c(0x1)
    0xc7f: vc7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc94: vc94 = AND vc7f(0xffffffffffffffffffffffffffffffffffffffff), vc7e
    0xc95: vc95(0x38) = CONST 
    0xc97: vc97(0x0) = CONST 
    0xc9a: vc9a = SLOAD vc95(0x38)
    0xc9c: vc9c(0x100) = CONST 
    0xc9f: vc9f(0x1) = EXP vc9c(0x100), vc97(0x0)
    0xca1: vca1 = DIV vc9a, vc9f(0x1)
    0xca2: vca2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb7: vcb7 = AND vca2(0xffffffffffffffffffffffffffffffffffffffff), vca1
    0xcb9: vcb9(0x1) = CONST 
    0xcbb: vcbb(0x0) = CONST 
    0xcbd: vcbd(0x40) = CONST 
    0xcbf: vcbf = MLOAD vcbd(0x40)
    0xcc1: vcc1(0xffffffff) = CONST 
    0xcc6: vcc6(0x85e2c5b) = AND vcc1(0xffffffff), vc6d(0x85e2c5b)
    0xcc7: vcc7(0xe0) = CONST 
    0xcc9: vcc9(0x85e2c5b00000000000000000000000000000000000000000000000000000000) = SHL vcc7(0xe0), vcc6(0x85e2c5b)
    0xccb: MSTORE vcbf, vcc9(0x85e2c5b00000000000000000000000000000000000000000000000000000000)
    0xccc: vccc(0x4) = CONST 
    0xcce: vcce = ADD vccc(0x4), vcbf
    0xcd1: vcd1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce6: vce6 = AND vcd1(0xffffffffffffffffffffffffffffffffffffffff), vc94
    0xce7: vce7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfc: vcfc = AND vce7(0xffffffffffffffffffffffffffffffffffffffff), vce6
    0xcfe: MSTORE vcce, vcfc
    0xcff: vcff(0x20) = CONST 
    0xd01: vd01 = ADD vcff(0x20), vcce
    0xd03: vd03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd18: vd18 = AND vd03(0xffffffffffffffffffffffffffffffffffffffff), vcb7
    0xd19: vd19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd2e: vd2e = AND vd19(0xffffffffffffffffffffffffffffffffffffffff), vd18
    0xd30: MSTORE vd01, vd2e
    0xd31: vd31(0x20) = CONST 
    0xd33: vd33 = ADD vd31(0x20), vd01
    0xd36: MSTORE vd33, vc19_0
    0xd37: vd37(0x20) = CONST 
    0xd39: vd39 = ADD vd37(0x20), vd33
    0xd3c: MSTORE vd39, vcb9(0x1)
    0xd3d: vd3d(0x20) = CONST 
    0xd3f: vd3f = ADD vd3d(0x20), vd39
    0xd42: MSTORE vd3f, vcbb(0x0)
    0xd43: vd43(0x20) = CONST 
    0xd45: vd45 = ADD vd43(0x20), vd3f
    0xd4d: vd4d(0x0) = CONST 
    0xd4f: vd4f(0x40) = CONST 
    0xd51: vd51 = MLOAD vd4f(0x40)
    0xd54: vd54 = SUB vd45, vd51
    0xd58: vd58 = EXTCODESIZE vc6c
    0xd59: vd59 = ISZERO vd58
    0xd5b: vd5b = ISZERO vd59
    0xd5c: vd5c(0xd64) = CONST 
    0xd5f: JUMPI vd5c(0xd64), vd5b

    Begin block 0xd60
    prev=[0xc34], succ=[]
    =================================
    0xd60: vd60(0x0) = CONST 
    0xd63: REVERT vd60(0x0), vd60(0x0)

    Begin block 0xd64
    prev=[0xc34], succ=[0xd6f, 0xd78]
    =================================
    0xd66: vd66 = GAS 
    0xd67: vd67 = STATICCALL vd66, vc6c, vd51, vd54, vd51, vd4d(0x0)
    0xd68: vd68 = ISZERO vd67
    0xd6a: vd6a = ISZERO vd68
    0xd6b: vd6b(0xd78) = CONST 
    0xd6e: JUMPI vd6b(0xd78), vd6a

    Begin block 0xd6f
    prev=[0xd64], succ=[]
    =================================
    0xd6f: vd6f = RETURNDATASIZE 
    0xd70: vd70(0x0) = CONST 
    0xd73: RETURNDATACOPY vd70(0x0), vd70(0x0), vd6f
    0xd74: vd74 = RETURNDATASIZE 
    0xd75: vd75(0x0) = CONST 
    0xd77: REVERT vd75(0x0), vd74

    Begin block 0xd78
    prev=[0xd64], succ=[0xd9e, 0xda2]
    =================================
    0xd7d: vd7d(0x40) = CONST 
    0xd7f: vd7f = MLOAD vd7d(0x40)
    0xd80: vd80 = RETURNDATASIZE 
    0xd81: vd81(0x0) = CONST 
    0xd84: RETURNDATACOPY vd7f, vd81(0x0), vd80
    0xd85: vd85 = RETURNDATASIZE 
    0xd86: vd86(0x1f) = CONST 
    0xd88: vd88(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT vd86(0x1f)
    0xd89: vd89(0x1f) = CONST 
    0xd8c: vd8c = ADD vd85, vd89(0x1f)
    0xd8d: vd8d = AND vd8c, vd88(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0xd8f: vd8f = ADD vd7f, vd8d
    0xd91: vd91(0x40) = CONST 
    0xd93: MSTORE vd91(0x40), vd8f
    0xd95: vd95(0x40) = CONST 
    0xd98: vd98 = LT vd85, vd95(0x40)
    0xd99: vd99 = ISZERO vd98
    0xd9a: vd9a(0xda2) = CONST 
    0xd9d: JUMPI vd9a(0xda2), vd99

    Begin block 0xd9e
    prev=[0xd78], succ=[]
    =================================
    0xd9e: vd9e(0x0) = CONST 
    0xda1: REVERT vd9e(0x0), vd9e(0x0)

    Begin block 0xda2
    prev=[0xd78], succ=[0xdc8, 0xdcc]
    =================================
    0xda4: vda4 = ADD vd7f, vd85
    0xda8: vda8 = MLOAD vd7f
    0xdaa: vdaa(0x20) = CONST 
    0xdac: vdac = ADD vdaa(0x20), vd7f
    0xdb2: vdb2 = MLOAD vdac
    0xdb3: vdb3(0x40) = CONST 
    0xdb5: vdb5 = MLOAD vdb3(0x40)
    0xdbb: vdbb(0x100000000) = CONST 
    0xdc2: vdc2 = GT vdb2, vdbb(0x100000000)
    0xdc3: vdc3 = ISZERO vdc2
    0xdc4: vdc4(0xdcc) = CONST 
    0xdc7: JUMPI vdc4(0xdcc), vdc3

    Begin block 0xdc8
    prev=[0xda2], succ=[]
    =================================
    0xdc8: vdc8(0x0) = CONST 
    0xdcb: REVERT vdc8(0x0), vdc8(0x0)

    Begin block 0xdcc
    prev=[0xda2], succ=[0xdde, 0xde2]
    =================================
    0xdcf: vdcf = ADD vdb2, vd7f
    0xdd2: vdd2(0x20) = CONST 
    0xdd5: vdd5 = ADD vdcf, vdd2(0x20)
    0xdd8: vdd8 = GT vdd5, vda4
    0xdd9: vdd9 = ISZERO vdd8
    0xdda: vdda(0xde2) = CONST 
    0xddd: JUMPI vdda(0xde2), vdd9

    Begin block 0xdde
    prev=[0xdcc], succ=[]
    =================================
    0xdde: vdde(0x0) = CONST 
    0xde1: REVERT vdde(0x0), vdde(0x0)

    Begin block 0xde2
    prev=[0xdcc], succ=[0xdfb, 0xdff]
    =================================
    0xde4: vde4 = MLOAD vdcf
    0xde6: vde6(0x20) = CONST 
    0xde9: vde9 = MUL vde4, vde6(0x20)
    0xdeb: vdeb = ADD vdd5, vde9
    0xdec: vdec = GT vdeb, vda4
    0xded: vded(0x100000000) = CONST 
    0xdf4: vdf4 = GT vde4, vded(0x100000000)
    0xdf5: vdf5 = OR vdf4, vdec
    0xdf6: vdf6 = ISZERO vdf5
    0xdf7: vdf7(0xdff) = CONST 
    0xdfa: JUMPI vdf7(0xdff), vdf6

    Begin block 0xdfb
    prev=[0xde2], succ=[]
    =================================
    0xdfb: vdfb(0x0) = CONST 
    0xdfe: REVERT vdfb(0x0), vdfb(0x0)

    Begin block 0xdff
    prev=[0xde2], succ=[0xe1b]
    =================================
    0xe02: MSTORE vdb5, vde4
    0xe03: ve03(0x20) = CONST 
    0xe06: ve06 = ADD vdb5, ve03(0x20)
    0xe0d: ve0d = MLOAD vdcf
    0xe0f: ve0f(0x20) = CONST 
    0xe11: ve11 = ADD ve0f(0x20), vdcf
    0xe13: ve13(0x20) = CONST 
    0xe15: ve15 = MUL ve13(0x20), ve0d
    0xe19: ve19(0x0) = CONST 
    0x8c68: v8c68(0xe1b) = CONST 
    0x8c88: JUMP v8c68(0xe1b)

    Begin block 0xe1b
    prev=[0xdff, 0xe24], succ=[0xe24, 0xe36]
    =================================
    0xe1b_0x0: ve1b_0 = PHI ve19(0x0), ve2f
    0xe1e: ve1e = LT ve1b_0, ve15
    0xe1f: ve1f = ISZERO ve1e
    0xe20: ve20(0xe36) = CONST 
    0xe23: JUMPI ve20(0xe36), ve1f

    Begin block 0xe24
    prev=[0xe1b], succ=[0xe1b]
    =================================
    0xe24_0x0: ve24_0 = PHI ve19(0x0), ve2f
    0xe26: ve26 = ADD ve11, ve24_0
    0xe27: ve27 = MLOAD ve26
    0xe2a: ve2a = ADD ve06, ve24_0
    0xe2b: MSTORE ve2a, ve27
    0xe2c: ve2c(0x20) = CONST 
    0xe2f: ve2f = ADD ve24_0, ve2c(0x20)
    0xe32: ve32(0xe1b) = CONST 
    0xe35: JUMP ve32(0xe1b)

    Begin block 0xe36
    prev=[0xe1b], succ=[0xe49]
    =================================
    0xe3d: ve3d = ADD ve15, ve06
    0xe3e: ve3e(0x40) = CONST 
    0xe40: MSTORE ve3e(0x40), ve3d
    0x9668: v9668(0xe49) = CONST 
    0x9688: JUMP v9668(0xe49)

    Begin block 0xe49
    prev=[0xc28, 0xe36], succ=[0xf80, 0xf84]
    =================================
    0xe49_0x5: ve49_5 = PHI vda8, vac4arg0
    0xe4a: ve4a(0x35) = CONST 
    0xe4c: ve4c(0x0) = CONST 
    0xe4f: ve4f = SLOAD ve4a(0x35)
    0xe51: ve51(0x100) = CONST 
    0xe54: ve54(0x1) = EXP ve51(0x100), ve4c(0x0)
    0xe56: ve56 = DIV ve4f, ve54(0x1)
    0xe57: ve57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe6c: ve6c = AND ve57(0xffffffffffffffffffffffffffffffffffffffff), ve56
    0xe6d: ve6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe82: ve82 = AND ve6d(0xffffffffffffffffffffffffffffffffffffffff), ve6c
    0xe83: ve83(0x6b9589aa) = CONST 
    0xe89: ve89(0x39) = CONST 
    0xe8b: ve8b(0x0) = CONST 
    0xe8e: ve8e = SLOAD ve89(0x39)
    0xe90: ve90(0x100) = CONST 
    0xe93: ve93(0x1) = EXP ve90(0x100), ve8b(0x0)
    0xe95: ve95 = DIV ve8e, ve93(0x1)
    0xe96: ve96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeab: veab = AND ve96(0xffffffffffffffffffffffffffffffffffffffff), ve95
    0xeac: veac(0x38) = CONST 
    0xeae: veae(0x0) = CONST 
    0xeb1: veb1 = SLOAD veac(0x38)
    0xeb3: veb3(0x100) = CONST 
    0xeb6: veb6(0x1) = EXP veb3(0x100), veae(0x0)
    0xeb8: veb8 = DIV veb1, veb6(0x1)
    0xeb9: veb9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xece: vece = AND veb9(0xffffffffffffffffffffffffffffffffffffffff), veb8
    0xed1: ved1(0x1) = CONST 
    0xed3: ved3(0x0) = CONST 
    0xed5: ved5(0x40) = CONST 
    0xed7: ved7 = MLOAD ved5(0x40)
    0xed9: ved9(0xffffffff) = CONST 
    0xede: vede(0x6b9589aa) = AND ved9(0xffffffff), ve83(0x6b9589aa)
    0xedf: vedf(0xe0) = CONST 
    0xee1: vee1(0x6b9589aa00000000000000000000000000000000000000000000000000000000) = SHL vedf(0xe0), vede(0x6b9589aa)
    0xee3: MSTORE ved7, vee1(0x6b9589aa00000000000000000000000000000000000000000000000000000000)
    0xee4: vee4(0x4) = CONST 
    0xee6: vee6 = ADD vee4(0x4), ved7
    0xee9: vee9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xefe: vefe = AND vee9(0xffffffffffffffffffffffffffffffffffffffff), veab
    0xeff: veff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf14: vf14 = AND veff(0xffffffffffffffffffffffffffffffffffffffff), vefe
    0xf16: MSTORE vee6, vf14
    0xf17: vf17(0x20) = CONST 
    0xf19: vf19 = ADD vf17(0x20), vee6
    0xf1b: vf1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf30: vf30 = AND vf1b(0xffffffffffffffffffffffffffffffffffffffff), vece
    0xf31: vf31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf46: vf46 = AND vf31(0xffffffffffffffffffffffffffffffffffffffff), vf30
    0xf48: MSTORE vf19, vf46
    0xf49: vf49(0x20) = CONST 
    0xf4b: vf4b = ADD vf49(0x20), vf19
    0xf4e: MSTORE vf4b, vc19_0
    0xf4f: vf4f(0x20) = CONST 
    0xf51: vf51 = ADD vf4f(0x20), vf4b
    0xf54: MSTORE vf51, ve49_5
    0xf55: vf55(0x20) = CONST 
    0xf57: vf57 = ADD vf55(0x20), vf51
    0xf5a: MSTORE vf57, ved1(0x1)
    0xf5b: vf5b(0x20) = CONST 
    0xf5d: vf5d = ADD vf5b(0x20), vf57
    0xf60: MSTORE vf5d, ved3(0x0)
    0xf61: vf61(0x20) = CONST 
    0xf63: vf63 = ADD vf61(0x20), vf5d
    0xf6c: vf6c(0x0) = CONST 
    0xf6e: vf6e(0x40) = CONST 
    0xf70: vf70 = MLOAD vf6e(0x40)
    0xf73: vf73 = SUB vf63, vf70
    0xf78: vf78 = EXTCODESIZE ve82
    0xf79: vf79 = ISZERO vf78
    0xf7b: vf7b = ISZERO vf79
    0xf7c: vf7c(0xf84) = CONST 
    0xf7f: JUMPI vf7c(0xf84), vf7b

    Begin block 0xf80
    prev=[0xe49], succ=[]
    =================================
    0xf80: vf80(0x0) = CONST 
    0xf83: REVERT vf80(0x0), vf80(0x0)

    Begin block 0xf84
    prev=[0xe49], succ=[0xf8f, 0xf98]
    =================================
    0xf86: vf86 = GAS 
    0xf87: vf87 = CALL vf86, ve82, vc19_0, vf70, vf73, vf70, vf6c(0x0)
    0xf88: vf88 = ISZERO vf87
    0xf8a: vf8a = ISZERO vf88
    0xf8b: vf8b(0xf98) = CONST 
    0xf8e: JUMPI vf8b(0xf98), vf8a

    Begin block 0xf8f
    prev=[0xf84], succ=[]
    =================================
    0xf8f: vf8f = RETURNDATASIZE 
    0xf90: vf90(0x0) = CONST 
    0xf93: RETURNDATACOPY vf90(0x0), vf90(0x0), vf8f
    0xf94: vf94 = RETURNDATASIZE 
    0xf95: vf95(0x0) = CONST 
    0xf97: REVERT vf95(0x0), vf94

    Begin block 0xf98
    prev=[0xf84], succ=[0x103a, 0x103e]
    =================================
    0xf9e: vf9e(0x0) = CONST 
    0xfa0: vfa0(0x36) = CONST 
    0xfa2: vfa2(0x0) = CONST 
    0xfa5: vfa5 = SLOAD vfa0(0x36)
    0xfa7: vfa7(0x100) = CONST 
    0xfaa: vfaa(0x1) = EXP vfa7(0x100), vfa2(0x0)
    0xfac: vfac = DIV vfa5, vfaa(0x1)
    0xfad: vfad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc2: vfc2 = AND vfad(0xffffffffffffffffffffffffffffffffffffffff), vfac
    0xfc3: vfc3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd8: vfd8 = AND vfc3(0xffffffffffffffffffffffffffffffffffffffff), vfc2
    0xfd9: vfd9(0x70a08231) = CONST 
    0xfde: vfde = ADDRESS 
    0xfdf: vfdf(0x40) = CONST 
    0xfe1: vfe1 = MLOAD vfdf(0x40)
    0xfe3: vfe3(0xffffffff) = CONST 
    0xfe8: vfe8(0x70a08231) = AND vfe3(0xffffffff), vfd9(0x70a08231)
    0xfe9: vfe9(0xe0) = CONST 
    0xfeb: vfeb(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL vfe9(0xe0), vfe8(0x70a08231)
    0xfed: MSTORE vfe1, vfeb(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xfee: vfee(0x4) = CONST 
    0xff0: vff0 = ADD vfee(0x4), vfe1
    0xff3: vff3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1008: v1008 = AND vff3(0xffffffffffffffffffffffffffffffffffffffff), vfde
    0x1009: v1009(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x101e: v101e = AND v1009(0xffffffffffffffffffffffffffffffffffffffff), v1008
    0x1020: MSTORE vff0, v101e
    0x1021: v1021(0x20) = CONST 
    0x1023: v1023 = ADD v1021(0x20), vff0
    0x1027: v1027(0x20) = CONST 
    0x1029: v1029(0x40) = CONST 
    0x102b: v102b = MLOAD v1029(0x40)
    0x102e: v102e = SUB v1023, v102b
    0x1032: v1032 = EXTCODESIZE vfd8
    0x1033: v1033 = ISZERO v1032
    0x1035: v1035 = ISZERO v1033
    0x1036: v1036(0x103e) = CONST 
    0x1039: JUMPI v1036(0x103e), v1035

    Begin block 0x103a
    prev=[0xf98], succ=[]
    =================================
    0x103a: v103a(0x0) = CONST 
    0x103d: REVERT v103a(0x0), v103a(0x0)

    Begin block 0x103e
    prev=[0xf98], succ=[0x1049, 0x1052]
    =================================
    0x1040: v1040 = GAS 
    0x1041: v1041 = STATICCALL v1040, vfd8, v102b, v102e, v102b, v1027(0x20)
    0x1042: v1042 = ISZERO v1041
    0x1044: v1044 = ISZERO v1042
    0x1045: v1045(0x1052) = CONST 
    0x1048: JUMPI v1045(0x1052), v1044

    Begin block 0x1049
    prev=[0x103e], succ=[]
    =================================
    0x1049: v1049 = RETURNDATASIZE 
    0x104a: v104a(0x0) = CONST 
    0x104d: RETURNDATACOPY v104a(0x0), v104a(0x0), v1049
    0x104e: v104e = RETURNDATASIZE 
    0x104f: v104f(0x0) = CONST 
    0x1051: REVERT v104f(0x0), v104e

    Begin block 0x1052
    prev=[0x103e], succ=[0x1064, 0x1068]
    =================================
    0x1057: v1057(0x40) = CONST 
    0x1059: v1059 = MLOAD v1057(0x40)
    0x105a: v105a = RETURNDATASIZE 
    0x105b: v105b(0x20) = CONST 
    0x105e: v105e = LT v105a, v105b(0x20)
    0x105f: v105f = ISZERO v105e
    0x1060: v1060(0x1068) = CONST 
    0x1063: JUMPI v1060(0x1068), v105f

    Begin block 0x1064
    prev=[0x1052], succ=[]
    =================================
    0x1064: v1064(0x0) = CONST 
    0x1067: REVERT v1064(0x0), v1064(0x0)

    Begin block 0x1068
    prev=[0x1052], succ=[0x1084, 0x10d4]
    =================================
    0x106a: v106a = ADD v1059, v105a
    0x106e: v106e = MLOAD v1059
    0x1070: v1070(0x20) = CONST 
    0x1072: v1072 = ADD v1070(0x20), v1059
    0x107c: v107c(0x0) = CONST 
    0x107f: v107f = GT v106e, v107c(0x0)
    0x1080: v1080(0x10d4) = CONST 
    0x1083: JUMPI v1080(0x10d4), v107f

    Begin block 0x1084
    prev=[0x1068], succ=[]
    =================================
    0x1084: v1084(0x40) = CONST 
    0x1086: v1086 = MLOAD v1084(0x40)
    0x1087: v1087(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x10a9: MSTORE v1086, v1087(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x10aa: v10aa(0x4) = CONST 
    0x10ac: v10ac = ADD v10aa(0x4), v1086
    0x10af: v10af(0x20) = CONST 
    0x10b1: v10b1 = ADD v10af(0x20), v10ac
    0x10b4: v10b4 = SUB v10b1, v10ac
    0x10b6: MSTORE v10ac, v10b4
    0x10b7: v10b7(0x28) = CONST 
    0x10ba: MSTORE v10b1, v10b7(0x28)
    0x10bb: v10bb(0x20) = CONST 
    0x10bd: v10bd = ADD v10bb(0x20), v10b1
    0x10bf: v10bf(0x40a2) = CONST 
    0x10c2: v10c2(0x28) = CONST 
    0x10c5: CODECOPY v10bd, v10bf(0x40a2), v10c2(0x28)
    0x10c6: v10c6(0x40) = CONST 
    0x10c8: v10c8 = ADD v10c6(0x40), v10bd
    0x10cc: v10cc(0x40) = CONST 
    0x10ce: v10ce = MLOAD v10cc(0x40)
    0x10d1: v10d1 = SUB v10c8, v10ce
    0x10d3: REVERT v10ce, v10d1

    Begin block 0x10d4
    prev=[0x1068], succ=[0x10e1]
    =================================
    0x10d5: v10d5(0x0) = CONST 
    0x10d7: v10d7(0x10e1) = CONST 
    0x10db: v10db(0x3) = CONST 
    0x10dd: v10dd(0x3c2b) = CONST 
    0x10e0: v10e0_0 = CALLPRIVATE v10dd(0x3c2b), v10db(0x3), v106e, v10d7(0x10e1)

    Begin block 0x10e1
    prev=[0x10d4], succ=[0x1188, 0x118c]
    =================================
    0x10e4: v10e4(0x36) = CONST 
    0x10e6: v10e6(0x0) = CONST 
    0x10e9: v10e9 = SLOAD v10e4(0x36)
    0x10eb: v10eb(0x100) = CONST 
    0x10ee: v10ee(0x1) = EXP v10eb(0x100), v10e6(0x0)
    0x10f0: v10f0 = DIV v10e9, v10ee(0x1)
    0x10f1: v10f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1106: v1106 = AND v10f1(0xffffffffffffffffffffffffffffffffffffffff), v10f0
    0x1107: v1107(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x111c: v111c = AND v1107(0xffffffffffffffffffffffffffffffffffffffff), v1106
    0x111d: v111d(0x95ea7b3) = CONST 
    0x1124: v1124(0x40) = CONST 
    0x1126: v1126 = MLOAD v1124(0x40)
    0x1128: v1128(0xffffffff) = CONST 
    0x112d: v112d(0x95ea7b3) = AND v1128(0xffffffff), v111d(0x95ea7b3)
    0x112e: v112e(0xe0) = CONST 
    0x1130: v1130(0x95ea7b300000000000000000000000000000000000000000000000000000000) = SHL v112e(0xe0), v112d(0x95ea7b3)
    0x1132: MSTORE v1126, v1130(0x95ea7b300000000000000000000000000000000000000000000000000000000)
    0x1133: v1133(0x4) = CONST 
    0x1135: v1135 = ADD v1133(0x4), v1126
    0x1138: v1138(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114d: v114d = AND v1138(0xffffffffffffffffffffffffffffffffffffffff), vaff
    0x114e: v114e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1163: v1163 = AND v114e(0xffffffffffffffffffffffffffffffffffffffff), v114d
    0x1165: MSTORE v1135, v1163
    0x1166: v1166(0x20) = CONST 
    0x1168: v1168 = ADD v1166(0x20), v1135
    0x116b: MSTORE v1168, v10e0_0
    0x116c: v116c(0x20) = CONST 
    0x116e: v116e = ADD v116c(0x20), v1168
    0x1173: v1173(0x20) = CONST 
    0x1175: v1175(0x40) = CONST 
    0x1177: v1177 = MLOAD v1175(0x40)
    0x117a: v117a = SUB v116e, v1177
    0x117c: v117c(0x0) = CONST 
    0x1180: v1180 = EXTCODESIZE v111c
    0x1181: v1181 = ISZERO v1180
    0x1183: v1183 = ISZERO v1181
    0x1184: v1184(0x118c) = CONST 
    0x1187: JUMPI v1184(0x118c), v1183

    Begin block 0x1188
    prev=[0x10e1], succ=[]
    =================================
    0x1188: v1188(0x0) = CONST 
    0x118b: REVERT v1188(0x0), v1188(0x0)

    Begin block 0x118c
    prev=[0x10e1], succ=[0x1197, 0x11a0]
    =================================
    0x118e: v118e = GAS 
    0x118f: v118f = CALL v118e, v111c, v117c(0x0), v1177, v117a, v1177, v1173(0x20)
    0x1190: v1190 = ISZERO v118f
    0x1192: v1192 = ISZERO v1190
    0x1193: v1193(0x11a0) = CONST 
    0x1196: JUMPI v1193(0x11a0), v1192

    Begin block 0x1197
    prev=[0x118c], succ=[]
    =================================
    0x1197: v1197 = RETURNDATASIZE 
    0x1198: v1198(0x0) = CONST 
    0x119b: RETURNDATACOPY v1198(0x0), v1198(0x0), v1197
    0x119c: v119c = RETURNDATASIZE 
    0x119d: v119d(0x0) = CONST 
    0x119f: REVERT v119d(0x0), v119c

    Begin block 0x11a0
    prev=[0x118c], succ=[0x11b2, 0x11b6]
    =================================
    0x11a5: v11a5(0x40) = CONST 
    0x11a7: v11a7 = MLOAD v11a5(0x40)
    0x11a8: v11a8 = RETURNDATASIZE 
    0x11a9: v11a9(0x20) = CONST 
    0x11ac: v11ac = LT v11a8, v11a9(0x20)
    0x11ad: v11ad = ISZERO v11ac
    0x11ae: v11ae(0x11b6) = CONST 
    0x11b1: JUMPI v11ae(0x11b6), v11ad

    Begin block 0x11b2
    prev=[0x11a0], succ=[]
    =================================
    0x11b2: v11b2(0x0) = CONST 
    0x11b5: REVERT v11b2(0x0), v11b2(0x0)

    Begin block 0x11b6
    prev=[0x11a0], succ=[0x11cc, 0x11d0]
    =================================
    0x11b8: v11b8 = ADD v11a7, v11a8
    0x11bc: v11bc = MLOAD v11a7
    0x11be: v11be(0x20) = CONST 
    0x11c0: v11c0 = ADD v11be(0x20), v11a7
    0x11c8: v11c8(0x11d0) = CONST 
    0x11cb: JUMPI v11c8(0x11d0), v11bc

    Begin block 0x11cc
    prev=[0x11b6], succ=[]
    =================================
    0x11cc: v11cc(0x0) = CONST 
    0x11cf: REVERT v11cc(0x0), v11cc(0x0)

    Begin block 0x11d0
    prev=[0x11b6], succ=[0x1241, 0x1245]
    =================================
    0x11d1: v11d1(0x37) = CONST 
    0x11d3: v11d3(0x0) = CONST 
    0x11d6: v11d6 = SLOAD v11d1(0x37)
    0x11d8: v11d8(0x100) = CONST 
    0x11db: v11db(0x1) = EXP v11d8(0x100), v11d3(0x0)
    0x11dd: v11dd = DIV v11d6, v11db(0x1)
    0x11de: v11de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f3: v11f3 = AND v11de(0xffffffffffffffffffffffffffffffffffffffff), v11dd
    0x11f4: v11f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1209: v1209 = AND v11f4(0xffffffffffffffffffffffffffffffffffffffff), v11f3
    0x120a: v120a(0xa0712d68) = CONST 
    0x1210: v1210(0x40) = CONST 
    0x1212: v1212 = MLOAD v1210(0x40)
    0x1214: v1214(0xffffffff) = CONST 
    0x1219: v1219(0xa0712d68) = AND v1214(0xffffffff), v120a(0xa0712d68)
    0x121a: v121a(0xe0) = CONST 
    0x121c: v121c(0xa0712d6800000000000000000000000000000000000000000000000000000000) = SHL v121a(0xe0), v1219(0xa0712d68)
    0x121e: MSTORE v1212, v121c(0xa0712d6800000000000000000000000000000000000000000000000000000000)
    0x121f: v121f(0x4) = CONST 
    0x1221: v1221 = ADD v121f(0x4), v1212
    0x1225: MSTORE v1221, v106e
    0x1226: v1226(0x20) = CONST 
    0x1228: v1228 = ADD v1226(0x20), v1221
    0x122c: v122c(0x20) = CONST 
    0x122e: v122e(0x40) = CONST 
    0x1230: v1230 = MLOAD v122e(0x40)
    0x1233: v1233 = SUB v1228, v1230
    0x1235: v1235(0x0) = CONST 
    0x1239: v1239 = EXTCODESIZE v1209
    0x123a: v123a = ISZERO v1239
    0x123c: v123c = ISZERO v123a
    0x123d: v123d(0x1245) = CONST 
    0x1240: JUMPI v123d(0x1245), v123c

    Begin block 0x1241
    prev=[0x11d0], succ=[]
    =================================
    0x1241: v1241(0x0) = CONST 
    0x1244: REVERT v1241(0x0), v1241(0x0)

    Begin block 0x1245
    prev=[0x11d0], succ=[0x1250, 0x1259]
    =================================
    0x1247: v1247 = GAS 
    0x1248: v1248 = CALL v1247, v1209, v1235(0x0), v1230, v1233, v1230, v122c(0x20)
    0x1249: v1249 = ISZERO v1248
    0x124b: v124b = ISZERO v1249
    0x124c: v124c(0x1259) = CONST 
    0x124f: JUMPI v124c(0x1259), v124b

    Begin block 0x1250
    prev=[0x1245], succ=[]
    =================================
    0x1250: v1250 = RETURNDATASIZE 
    0x1251: v1251(0x0) = CONST 
    0x1254: RETURNDATACOPY v1251(0x0), v1251(0x0), v1250
    0x1255: v1255 = RETURNDATASIZE 
    0x1256: v1256(0x0) = CONST 
    0x1258: REVERT v1256(0x0), v1255

    Begin block 0x1259
    prev=[0x1245], succ=[0x126b, 0x126f]
    =================================
    0x125e: v125e(0x40) = CONST 
    0x1260: v1260 = MLOAD v125e(0x40)
    0x1261: v1261 = RETURNDATASIZE 
    0x1262: v1262(0x20) = CONST 
    0x1265: v1265 = LT v1261, v1262(0x20)
    0x1266: v1266 = ISZERO v1265
    0x1267: v1267(0x126f) = CONST 
    0x126a: JUMPI v1267(0x126f), v1266

    Begin block 0x126b
    prev=[0x1259], succ=[]
    =================================
    0x126b: v126b(0x0) = CONST 
    0x126e: REVERT v126b(0x0), v126b(0x0)

    Begin block 0x126f
    prev=[0x1259], succ=[0x12fc, 0x1300]
    =================================
    0x1271: v1271 = ADD v1260, v1261
    0x1275: v1275 = MLOAD v1260
    0x1277: v1277(0x20) = CONST 
    0x1279: v1279 = ADD v1277(0x20), v1260
    0x1282: v1282(0x0) = CONST 
    0x1285: v1285(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x129a: v129a = AND v1285(0xffffffffffffffffffffffffffffffffffffffff), vaff
    0x129b: v129b(0x70a08231) = CONST 
    0x12a0: v12a0 = ADDRESS 
    0x12a1: v12a1(0x40) = CONST 
    0x12a3: v12a3 = MLOAD v12a1(0x40)
    0x12a5: v12a5(0xffffffff) = CONST 
    0x12aa: v12aa(0x70a08231) = AND v12a5(0xffffffff), v129b(0x70a08231)
    0x12ab: v12ab(0xe0) = CONST 
    0x12ad: v12ad(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL v12ab(0xe0), v12aa(0x70a08231)
    0x12af: MSTORE v12a3, v12ad(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x12b0: v12b0(0x4) = CONST 
    0x12b2: v12b2 = ADD v12b0(0x4), v12a3
    0x12b5: v12b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ca: v12ca = AND v12b5(0xffffffffffffffffffffffffffffffffffffffff), v12a0
    0x12cb: v12cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e0: v12e0 = AND v12cb(0xffffffffffffffffffffffffffffffffffffffff), v12ca
    0x12e2: MSTORE v12b2, v12e0
    0x12e3: v12e3(0x20) = CONST 
    0x12e5: v12e5 = ADD v12e3(0x20), v12b2
    0x12e9: v12e9(0x20) = CONST 
    0x12eb: v12eb(0x40) = CONST 
    0x12ed: v12ed = MLOAD v12eb(0x40)
    0x12f0: v12f0 = SUB v12e5, v12ed
    0x12f4: v12f4 = EXTCODESIZE v129a
    0x12f5: v12f5 = ISZERO v12f4
    0x12f7: v12f7 = ISZERO v12f5
    0x12f8: v12f8(0x1300) = CONST 
    0x12fb: JUMPI v12f8(0x1300), v12f7

    Begin block 0x12fc
    prev=[0x126f], succ=[]
    =================================
    0x12fc: v12fc(0x0) = CONST 
    0x12ff: REVERT v12fc(0x0), v12fc(0x0)

    Begin block 0x1300
    prev=[0x126f], succ=[0x130b, 0x1314]
    =================================
    0x1302: v1302 = GAS 
    0x1303: v1303 = STATICCALL v1302, v129a, v12ed, v12f0, v12ed, v12e9(0x20)
    0x1304: v1304 = ISZERO v1303
    0x1306: v1306 = ISZERO v1304
    0x1307: v1307(0x1314) = CONST 
    0x130a: JUMPI v1307(0x1314), v1306

    Begin block 0x130b
    prev=[0x1300], succ=[]
    =================================
    0x130b: v130b = RETURNDATASIZE 
    0x130c: v130c(0x0) = CONST 
    0x130f: RETURNDATACOPY v130c(0x0), v130c(0x0), v130b
    0x1310: v1310 = RETURNDATASIZE 
    0x1311: v1311(0x0) = CONST 
    0x1313: REVERT v1311(0x0), v1310

    Begin block 0x1314
    prev=[0x1300], succ=[0x1326, 0x132a]
    =================================
    0x1319: v1319(0x40) = CONST 
    0x131b: v131b = MLOAD v1319(0x40)
    0x131c: v131c = RETURNDATASIZE 
    0x131d: v131d(0x20) = CONST 
    0x1320: v1320 = LT v131c, v131d(0x20)
    0x1321: v1321 = ISZERO v1320
    0x1322: v1322(0x132a) = CONST 
    0x1325: JUMPI v1322(0x132a), v1321

    Begin block 0x1326
    prev=[0x1314], succ=[]
    =================================
    0x1326: v1326(0x0) = CONST 
    0x1329: REVERT v1326(0x0), v1326(0x0)

    Begin block 0x132a
    prev=[0x1314], succ=[0x1346, 0x1396]
    =================================
    0x132c: v132c = ADD v131b, v131c
    0x1330: v1330 = MLOAD v131b
    0x1332: v1332(0x20) = CONST 
    0x1334: v1334 = ADD v1332(0x20), v131b
    0x133e: v133e(0x0) = CONST 
    0x1341: v1341 = GT v1330, v133e(0x0)
    0x1342: v1342(0x1396) = CONST 
    0x1345: JUMPI v1342(0x1396), v1341

    Begin block 0x1346
    prev=[0x132a], succ=[]
    =================================
    0x1346: v1346(0x40) = CONST 
    0x1348: v1348 = MLOAD v1346(0x40)
    0x1349: v1349(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x136b: MSTORE v1348, v1349(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x136c: v136c(0x4) = CONST 
    0x136e: v136e = ADD v136c(0x4), v1348
    0x1371: v1371(0x20) = CONST 
    0x1373: v1373 = ADD v1371(0x20), v136e
    0x1376: v1376 = SUB v1373, v136e
    0x1378: MSTORE v136e, v1376
    0x1379: v1379(0x28) = CONST 
    0x137c: MSTORE v1373, v1379(0x28)
    0x137d: v137d(0x20) = CONST 
    0x137f: v137f = ADD v137d(0x20), v1373
    0x1381: v1381(0x40a2) = CONST 
    0x1384: v1384(0x28) = CONST 
    0x1387: CODECOPY v137f, v1381(0x40a2), v1384(0x28)
    0x1388: v1388(0x40) = CONST 
    0x138a: v138a = ADD v1388(0x40), v137f
    0x138e: v138e(0x40) = CONST 
    0x1390: v1390 = MLOAD v138e(0x40)
    0x1393: v1393 = SUB v138a, v1390
    0x1395: REVERT v1390, v1393

    Begin block 0x1396
    prev=[0x132a], succ=[0x1473, 0x1477]
    =================================
    0x1397: v1397(0x609cec8b329c246fab8023c5080416eac37627fd87b831e229ad54919bb42edb) = CONST 
    0x13b9: v13b9(0x40) = CONST 
    0x13bb: v13bb = MLOAD v13b9(0x40)
    0x13bf: MSTORE v13bb, v1330
    0x13c0: v13c0(0x20) = CONST 
    0x13c2: v13c2 = ADD v13c0(0x20), v13bb
    0x13c6: v13c6(0x40) = CONST 
    0x13c8: v13c8 = MLOAD v13c6(0x40)
    0x13cb: v13cb = SUB v13c2, v13c8
    0x13cd: LOG1 v13c8, v13cb, v1397(0x609cec8b329c246fab8023c5080416eac37627fd87b831e229ad54919bb42edb)
    0x13ce: v13ce(0x36) = CONST 
    0x13d0: v13d0(0x0) = CONST 
    0x13d3: v13d3 = SLOAD v13ce(0x36)
    0x13d5: v13d5(0x100) = CONST 
    0x13d8: v13d8(0x1) = EXP v13d5(0x100), v13d0(0x0)
    0x13da: v13da = DIV v13d3, v13d8(0x1)
    0x13db: v13db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f0: v13f0 = AND v13db(0xffffffffffffffffffffffffffffffffffffffff), v13da
    0x13f1: v13f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1406: v1406 = AND v13f1(0xffffffffffffffffffffffffffffffffffffffff), v13f0
    0x1407: v1407(0x95ea7b3) = CONST 
    0x140d: v140d(0x0) = CONST 
    0x140f: v140f(0x40) = CONST 
    0x1411: v1411 = MLOAD v140f(0x40)
    0x1413: v1413(0xffffffff) = CONST 
    0x1418: v1418(0x95ea7b3) = AND v1413(0xffffffff), v1407(0x95ea7b3)
    0x1419: v1419(0xe0) = CONST 
    0x141b: v141b(0x95ea7b300000000000000000000000000000000000000000000000000000000) = SHL v1419(0xe0), v1418(0x95ea7b3)
    0x141d: MSTORE v1411, v141b(0x95ea7b300000000000000000000000000000000000000000000000000000000)
    0x141e: v141e(0x4) = CONST 
    0x1420: v1420 = ADD v141e(0x4), v1411
    0x1423: v1423(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1438: v1438 = AND v1423(0xffffffffffffffffffffffffffffffffffffffff), vaff
    0x1439: v1439(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x144e: v144e = AND v1439(0xffffffffffffffffffffffffffffffffffffffff), v1438
    0x1450: MSTORE v1420, v144e
    0x1451: v1451(0x20) = CONST 
    0x1453: v1453 = ADD v1451(0x20), v1420
    0x1456: MSTORE v1453, v140d(0x0)
    0x1457: v1457(0x20) = CONST 
    0x1459: v1459 = ADD v1457(0x20), v1453
    0x145e: v145e(0x20) = CONST 
    0x1460: v1460(0x40) = CONST 
    0x1462: v1462 = MLOAD v1460(0x40)
    0x1465: v1465 = SUB v1459, v1462
    0x1467: v1467(0x0) = CONST 
    0x146b: v146b = EXTCODESIZE v1406
    0x146c: v146c = ISZERO v146b
    0x146e: v146e = ISZERO v146c
    0x146f: v146f(0x1477) = CONST 
    0x1472: JUMPI v146f(0x1477), v146e

    Begin block 0x1473
    prev=[0x1396], succ=[]
    =================================
    0x1473: v1473(0x0) = CONST 
    0x1476: REVERT v1473(0x0), v1473(0x0)

    Begin block 0x1477
    prev=[0x1396], succ=[0x1482, 0x148b]
    =================================
    0x1479: v1479 = GAS 
    0x147a: v147a = CALL v1479, v1406, v1467(0x0), v1462, v1465, v1462, v145e(0x20)
    0x147b: v147b = ISZERO v147a
    0x147d: v147d = ISZERO v147b
    0x147e: v147e(0x148b) = CONST 
    0x1481: JUMPI v147e(0x148b), v147d

    Begin block 0x1482
    prev=[0x1477], succ=[]
    =================================
    0x1482: v1482 = RETURNDATASIZE 
    0x1483: v1483(0x0) = CONST 
    0x1486: RETURNDATACOPY v1483(0x0), v1483(0x0), v1482
    0x1487: v1487 = RETURNDATASIZE 
    0x1488: v1488(0x0) = CONST 
    0x148a: REVERT v1488(0x0), v1487

    Begin block 0x148b
    prev=[0x1477], succ=[0x149d, 0x14a1]
    =================================
    0x1490: v1490(0x40) = CONST 
    0x1492: v1492 = MLOAD v1490(0x40)
    0x1493: v1493 = RETURNDATASIZE 
    0x1494: v1494(0x20) = CONST 
    0x1497: v1497 = LT v1493, v1494(0x20)
    0x1498: v1498 = ISZERO v1497
    0x1499: v1499(0x14a1) = CONST 
    0x149c: JUMPI v1499(0x14a1), v1498

    Begin block 0x149d
    prev=[0x148b], succ=[]
    =================================
    0x149d: v149d(0x0) = CONST 
    0x14a0: REVERT v149d(0x0), v149d(0x0)

    Begin block 0x14a1
    prev=[0x148b], succ=[0x1536, 0x153a]
    =================================
    0x14a3: v14a3 = ADD v1492, v1493
    0x14a7: v14a7 = MLOAD v1492
    0x14a9: v14a9(0x20) = CONST 
    0x14ab: v14ab = ADD v14a9(0x20), v1492
    0x14b5: v14b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ca: v14ca = AND v14b5(0xffffffffffffffffffffffffffffffffffffffff), vaff
    0x14cb: v14cb(0x95ea7b3) = CONST 
    0x14d2: v14d2(0x40) = CONST 
    0x14d4: v14d4 = MLOAD v14d2(0x40)
    0x14d6: v14d6(0xffffffff) = CONST 
    0x14db: v14db(0x95ea7b3) = AND v14d6(0xffffffff), v14cb(0x95ea7b3)
    0x14dc: v14dc(0xe0) = CONST 
    0x14de: v14de(0x95ea7b300000000000000000000000000000000000000000000000000000000) = SHL v14dc(0xe0), v14db(0x95ea7b3)
    0x14e0: MSTORE v14d4, v14de(0x95ea7b300000000000000000000000000000000000000000000000000000000)
    0x14e1: v14e1(0x4) = CONST 
    0x14e3: v14e3 = ADD v14e1(0x4), v14d4
    0x14e6: v14e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14fb: v14fb = AND v14e6(0xffffffffffffffffffffffffffffffffffffffff), vbf4
    0x14fc: v14fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1511: v1511 = AND v14fc(0xffffffffffffffffffffffffffffffffffffffff), v14fb
    0x1513: MSTORE v14e3, v1511
    0x1514: v1514(0x20) = CONST 
    0x1516: v1516 = ADD v1514(0x20), v14e3
    0x1519: MSTORE v1516, v1330
    0x151a: v151a(0x20) = CONST 
    0x151c: v151c = ADD v151a(0x20), v1516
    0x1521: v1521(0x20) = CONST 
    0x1523: v1523(0x40) = CONST 
    0x1525: v1525 = MLOAD v1523(0x40)
    0x1528: v1528 = SUB v151c, v1525
    0x152a: v152a(0x0) = CONST 
    0x152e: v152e = EXTCODESIZE v14ca
    0x152f: v152f = ISZERO v152e
    0x1531: v1531 = ISZERO v152f
    0x1532: v1532(0x153a) = CONST 
    0x1535: JUMPI v1532(0x153a), v1531

    Begin block 0x1536
    prev=[0x14a1], succ=[]
    =================================
    0x1536: v1536(0x0) = CONST 
    0x1539: REVERT v1536(0x0), v1536(0x0)

    Begin block 0x153a
    prev=[0x14a1], succ=[0x1545, 0x154e]
    =================================
    0x153c: v153c = GAS 
    0x153d: v153d = CALL v153c, v14ca, v152a(0x0), v1525, v1528, v1525, v1521(0x20)
    0x153e: v153e = ISZERO v153d
    0x1540: v1540 = ISZERO v153e
    0x1541: v1541(0x154e) = CONST 
    0x1544: JUMPI v1541(0x154e), v1540

    Begin block 0x1545
    prev=[0x153a], succ=[]
    =================================
    0x1545: v1545 = RETURNDATASIZE 
    0x1546: v1546(0x0) = CONST 
    0x1549: RETURNDATACOPY v1546(0x0), v1546(0x0), v1545
    0x154a: v154a = RETURNDATASIZE 
    0x154b: v154b(0x0) = CONST 
    0x154d: REVERT v154b(0x0), v154a

    Begin block 0x154e
    prev=[0x153a], succ=[0x1560, 0x1564]
    =================================
    0x1553: v1553(0x40) = CONST 
    0x1555: v1555 = MLOAD v1553(0x40)
    0x1556: v1556 = RETURNDATASIZE 
    0x1557: v1557(0x20) = CONST 
    0x155a: v155a = LT v1556, v1557(0x20)
    0x155b: v155b = ISZERO v155a
    0x155c: v155c(0x1564) = CONST 
    0x155f: JUMPI v155c(0x1564), v155b

    Begin block 0x1560
    prev=[0x154e], succ=[]
    =================================
    0x1560: v1560(0x0) = CONST 
    0x1563: REVERT v1560(0x0), v1560(0x0)

    Begin block 0x1564
    prev=[0x154e], succ=[0x1583]
    =================================
    0x1566: v1566 = ADD v1555, v1556
    0x156a: v156a = MLOAD v1555
    0x156c: v156c(0x20) = CONST 
    0x156e: v156e = ADD v156c(0x20), v1555
    0x1577: v1577(0x0) = CONST 
    0x1579: v1579(0x1583) = CONST 
    0x157f: v157f(0x3937) = CONST 
    0x1582: v1582_0 = CALLPRIVATE v157f(0x3937), vc27_0, vaff, vbf4, v1579(0x1583)

    Begin block 0x1583
    prev=[0x1564], succ=[0x15b1]
    =================================
    0x1587: v1587(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x159c: v159c = AND v1587(0xffffffffffffffffffffffffffffffffffffffff), vbf4
    0x159d: v159d(0x422f1043) = CONST 
    0x15a3: v15a3(0x1) = CONST 
    0x15a6: v15a6(0x15b1) = CONST 
    0x15a9: v15a9 = TIMESTAMP 
    0x15aa: v15aa(0x708) = CONST 
    0x15ad: v15ad(0x3d45) = CONST 
    0x15b0: v15b0_0 = CALLPRIVATE v15ad(0x3d45), v15aa(0x708), v15a9, v15a6(0x15b1)

    Begin block 0x15b1
    prev=[0x1583], succ=[0x15f0, 0x15f4]
    =================================
    0x15b2: v15b2(0x40) = CONST 
    0x15b4: v15b4 = MLOAD v15b2(0x40)
    0x15b6: v15b6(0xffffffff) = CONST 
    0x15bb: v15bb = AND v15b6(0xffffffff), v159d(0x422f1043)
    0x15bc: v15bc(0xe0) = CONST 
    0x15be: v15be = SHL v15bc(0xe0), v15bb
    0x15c0: MSTORE v15b4, v15be
    0x15c1: v15c1(0x4) = CONST 
    0x15c3: v15c3 = ADD v15c1(0x4), v15b4
    0x15c7: MSTORE v15c3, v15a3(0x1)
    0x15c8: v15c8(0x20) = CONST 
    0x15ca: v15ca = ADD v15c8(0x20), v15c3
    0x15cd: MSTORE v15ca, v1582_0
    0x15ce: v15ce(0x20) = CONST 
    0x15d0: v15d0 = ADD v15ce(0x20), v15ca
    0x15d3: MSTORE v15d0, v15b0_0
    0x15d4: v15d4(0x20) = CONST 
    0x15d6: v15d6 = ADD v15d4(0x20), v15d0
    0x15dc: v15dc(0x20) = CONST 
    0x15de: v15de(0x40) = CONST 
    0x15e0: v15e0 = MLOAD v15de(0x40)
    0x15e3: v15e3 = SUB v15d6, v15e0
    0x15e8: v15e8 = EXTCODESIZE v159c
    0x15e9: v15e9 = ISZERO v15e8
    0x15eb: v15eb = ISZERO v15e9
    0x15ec: v15ec(0x15f4) = CONST 
    0x15ef: JUMPI v15ec(0x15f4), v15eb

    Begin block 0x15f0
    prev=[0x15b1], succ=[]
    =================================
    0x15f0: v15f0(0x0) = CONST 
    0x15f3: REVERT v15f0(0x0), v15f0(0x0)

    Begin block 0x15f4
    prev=[0x15b1], succ=[0x15ff, 0x1608]
    =================================
    0x15f6: v15f6 = GAS 
    0x15f7: v15f7 = CALL v15f6, v159c, vc27_0, v15e0, v15e3, v15e0, v15dc(0x20)
    0x15f8: v15f8 = ISZERO v15f7
    0x15fa: v15fa = ISZERO v15f8
    0x15fb: v15fb(0x1608) = CONST 
    0x15fe: JUMPI v15fb(0x1608), v15fa

    Begin block 0x15ff
    prev=[0x15f4], succ=[]
    =================================
    0x15ff: v15ff = RETURNDATASIZE 
    0x1600: v1600(0x0) = CONST 
    0x1603: RETURNDATACOPY v1600(0x0), v1600(0x0), v15ff
    0x1604: v1604 = RETURNDATASIZE 
    0x1605: v1605(0x0) = CONST 
    0x1607: REVERT v1605(0x0), v1604

    Begin block 0x1608
    prev=[0x15f4], succ=[0x161b, 0x161f]
    =================================
    0x160e: v160e(0x40) = CONST 
    0x1610: v1610 = MLOAD v160e(0x40)
    0x1611: v1611 = RETURNDATASIZE 
    0x1612: v1612(0x20) = CONST 
    0x1615: v1615 = LT v1611, v1612(0x20)
    0x1616: v1616 = ISZERO v1615
    0x1617: v1617(0x161f) = CONST 
    0x161a: JUMPI v1617(0x161f), v1616

    Begin block 0x161b
    prev=[0x1608], succ=[]
    =================================
    0x161b: v161b(0x0) = CONST 
    0x161e: REVERT v161b(0x0), v161b(0x0)

    Begin block 0x161f
    prev=[0x1608], succ=[0x16b5, 0x16b9]
    =================================
    0x1621: v1621 = ADD v1610, v1611
    0x1625: v1625 = MLOAD v1610
    0x1627: v1627(0x20) = CONST 
    0x1629: v1629 = ADD v1627(0x20), v1610
    0x1633: v1633(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1648: v1648 = AND v1633(0xffffffffffffffffffffffffffffffffffffffff), vaff
    0x1649: v1649(0x95ea7b3) = CONST 
    0x164f: v164f(0x0) = CONST 
    0x1651: v1651(0x40) = CONST 
    0x1653: v1653 = MLOAD v1651(0x40)
    0x1655: v1655(0xffffffff) = CONST 
    0x165a: v165a(0x95ea7b3) = AND v1655(0xffffffff), v1649(0x95ea7b3)
    0x165b: v165b(0xe0) = CONST 
    0x165d: v165d(0x95ea7b300000000000000000000000000000000000000000000000000000000) = SHL v165b(0xe0), v165a(0x95ea7b3)
    0x165f: MSTORE v1653, v165d(0x95ea7b300000000000000000000000000000000000000000000000000000000)
    0x1660: v1660(0x4) = CONST 
    0x1662: v1662 = ADD v1660(0x4), v1653
    0x1665: v1665(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x167a: v167a = AND v1665(0xffffffffffffffffffffffffffffffffffffffff), vbf4
    0x167b: v167b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1690: v1690 = AND v167b(0xffffffffffffffffffffffffffffffffffffffff), v167a
    0x1692: MSTORE v1662, v1690
    0x1693: v1693(0x20) = CONST 
    0x1695: v1695 = ADD v1693(0x20), v1662
    0x1698: MSTORE v1695, v164f(0x0)
    0x1699: v1699(0x20) = CONST 
    0x169b: v169b = ADD v1699(0x20), v1695
    0x16a0: v16a0(0x20) = CONST 
    0x16a2: v16a2(0x40) = CONST 
    0x16a4: v16a4 = MLOAD v16a2(0x40)
    0x16a7: v16a7 = SUB v169b, v16a4
    0x16a9: v16a9(0x0) = CONST 
    0x16ad: v16ad = EXTCODESIZE v1648
    0x16ae: v16ae = ISZERO v16ad
    0x16b0: v16b0 = ISZERO v16ae
    0x16b1: v16b1(0x16b9) = CONST 
    0x16b4: JUMPI v16b1(0x16b9), v16b0

    Begin block 0x16b5
    prev=[0x161f], succ=[]
    =================================
    0x16b5: v16b5(0x0) = CONST 
    0x16b8: REVERT v16b5(0x0), v16b5(0x0)

    Begin block 0x16b9
    prev=[0x161f], succ=[0x16c4, 0x16cd]
    =================================
    0x16bb: v16bb = GAS 
    0x16bc: v16bc = CALL v16bb, v1648, v16a9(0x0), v16a4, v16a7, v16a4, v16a0(0x20)
    0x16bd: v16bd = ISZERO v16bc
    0x16bf: v16bf = ISZERO v16bd
    0x16c0: v16c0(0x16cd) = CONST 
    0x16c3: JUMPI v16c0(0x16cd), v16bf

    Begin block 0x16c4
    prev=[0x16b9], succ=[]
    =================================
    0x16c4: v16c4 = RETURNDATASIZE 
    0x16c5: v16c5(0x0) = CONST 
    0x16c8: RETURNDATACOPY v16c5(0x0), v16c5(0x0), v16c4
    0x16c9: v16c9 = RETURNDATASIZE 
    0x16ca: v16ca(0x0) = CONST 
    0x16cc: REVERT v16ca(0x0), v16c9

    Begin block 0x16cd
    prev=[0x16b9], succ=[0x16df, 0x16e3]
    =================================
    0x16d2: v16d2(0x40) = CONST 
    0x16d4: v16d4 = MLOAD v16d2(0x40)
    0x16d5: v16d5 = RETURNDATASIZE 
    0x16d6: v16d6(0x20) = CONST 
    0x16d9: v16d9 = LT v16d5, v16d6(0x20)
    0x16da: v16da = ISZERO v16d9
    0x16db: v16db(0x16e3) = CONST 
    0x16de: JUMPI v16db(0x16e3), v16da

    Begin block 0x16df
    prev=[0x16cd], succ=[]
    =================================
    0x16df: v16df(0x0) = CONST 
    0x16e2: REVERT v16df(0x0), v16df(0x0)

    Begin block 0x16e3
    prev=[0x16cd], succ=[0x1770, 0x1774]
    =================================
    0x16e5: v16e5 = ADD v16d4, v16d5
    0x16e9: v16e9 = MLOAD v16d4
    0x16eb: v16eb(0x20) = CONST 
    0x16ed: v16ed = ADD v16eb(0x20), v16d4
    0x16f6: v16f6(0x0) = CONST 
    0x16f9: v16f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x170e: v170e = AND v16f9(0xffffffffffffffffffffffffffffffffffffffff), vbf4
    0x170f: v170f(0x70a08231) = CONST 
    0x1714: v1714 = ADDRESS 
    0x1715: v1715(0x40) = CONST 
    0x1717: v1717 = MLOAD v1715(0x40)
    0x1719: v1719(0xffffffff) = CONST 
    0x171e: v171e(0x70a08231) = AND v1719(0xffffffff), v170f(0x70a08231)
    0x171f: v171f(0xe0) = CONST 
    0x1721: v1721(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL v171f(0xe0), v171e(0x70a08231)
    0x1723: MSTORE v1717, v1721(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1724: v1724(0x4) = CONST 
    0x1726: v1726 = ADD v1724(0x4), v1717
    0x1729: v1729(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x173e: v173e = AND v1729(0xffffffffffffffffffffffffffffffffffffffff), v1714
    0x173f: v173f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1754: v1754 = AND v173f(0xffffffffffffffffffffffffffffffffffffffff), v173e
    0x1756: MSTORE v1726, v1754
    0x1757: v1757(0x20) = CONST 
    0x1759: v1759 = ADD v1757(0x20), v1726
    0x175d: v175d(0x20) = CONST 
    0x175f: v175f(0x40) = CONST 
    0x1761: v1761 = MLOAD v175f(0x40)
    0x1764: v1764 = SUB v1759, v1761
    0x1768: v1768 = EXTCODESIZE v170e
    0x1769: v1769 = ISZERO v1768
    0x176b: v176b = ISZERO v1769
    0x176c: v176c(0x1774) = CONST 
    0x176f: JUMPI v176c(0x1774), v176b

    Begin block 0x1770
    prev=[0x16e3], succ=[]
    =================================
    0x1770: v1770(0x0) = CONST 
    0x1773: REVERT v1770(0x0), v1770(0x0)

    Begin block 0x1774
    prev=[0x16e3], succ=[0x177f, 0x1788]
    =================================
    0x1776: v1776 = GAS 
    0x1777: v1777 = STATICCALL v1776, v170e, v1761, v1764, v1761, v175d(0x20)
    0x1778: v1778 = ISZERO v1777
    0x177a: v177a = ISZERO v1778
    0x177b: v177b(0x1788) = CONST 
    0x177e: JUMPI v177b(0x1788), v177a

    Begin block 0x177f
    prev=[0x1774], succ=[]
    =================================
    0x177f: v177f = RETURNDATASIZE 
    0x1780: v1780(0x0) = CONST 
    0x1783: RETURNDATACOPY v1780(0x0), v1780(0x0), v177f
    0x1784: v1784 = RETURNDATASIZE 
    0x1785: v1785(0x0) = CONST 
    0x1787: REVERT v1785(0x0), v1784

    Begin block 0x1788
    prev=[0x1774], succ=[0x179a, 0x179e]
    =================================
    0x178d: v178d(0x40) = CONST 
    0x178f: v178f = MLOAD v178d(0x40)
    0x1790: v1790 = RETURNDATASIZE 
    0x1791: v1791(0x20) = CONST 
    0x1794: v1794 = LT v1790, v1791(0x20)
    0x1795: v1795 = ISZERO v1794
    0x1796: v1796(0x179e) = CONST 
    0x1799: JUMPI v1796(0x179e), v1795

    Begin block 0x179a
    prev=[0x1788], succ=[]
    =================================
    0x179a: v179a(0x0) = CONST 
    0x179d: REVERT v179a(0x0), v179a(0x0)

    Begin block 0x179e
    prev=[0x1788], succ=[0x186b, 0x186f]
    =================================
    0x17a0: v17a0 = ADD v178f, v1790
    0x17a4: v17a4 = MLOAD v178f
    0x17a6: v17a6(0x20) = CONST 
    0x17a8: v17a8 = ADD v17a6(0x20), v178f
    0x17b2: v17b2(0xf5c05964d6de51616cafa30b23fd7dde709b1dead4389f0e4dc6ae103ef97dff) = CONST 
    0x17d4: v17d4(0x40) = CONST 
    0x17d6: v17d6 = MLOAD v17d4(0x40)
    0x17da: MSTORE v17d6, v17a4
    0x17db: v17db(0x20) = CONST 
    0x17dd: v17dd = ADD v17db(0x20), v17d6
    0x17e1: v17e1(0x40) = CONST 
    0x17e3: v17e3 = MLOAD v17e1(0x40)
    0x17e6: v17e6 = SUB v17dd, v17e3
    0x17e8: LOG1 v17e3, v17e6, v17b2(0xf5c05964d6de51616cafa30b23fd7dde709b1dead4389f0e4dc6ae103ef97dff)
    0x17ea: v17ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ff: v17ff = AND v17ea(0xffffffffffffffffffffffffffffffffffffffff), vbf4
    0x1800: v1800(0xa9059cbb) = CONST 
    0x1807: v1807(0x40) = CONST 
    0x1809: v1809 = MLOAD v1807(0x40)
    0x180b: v180b(0xffffffff) = CONST 
    0x1810: v1810(0xa9059cbb) = AND v180b(0xffffffff), v1800(0xa9059cbb)
    0x1811: v1811(0xe0) = CONST 
    0x1813: v1813(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = SHL v1811(0xe0), v1810(0xa9059cbb)
    0x1815: MSTORE v1809, v1813(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1816: v1816(0x4) = CONST 
    0x1818: v1818 = ADD v1816(0x4), v1809
    0x181b: v181b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1830: v1830 = AND v181b(0xffffffffffffffffffffffffffffffffffffffff), vac4arg1
    0x1831: v1831(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1846: v1846 = AND v1831(0xffffffffffffffffffffffffffffffffffffffff), v1830
    0x1848: MSTORE v1818, v1846
    0x1849: v1849(0x20) = CONST 
    0x184b: v184b = ADD v1849(0x20), v1818
    0x184e: MSTORE v184b, v17a4
    0x184f: v184f(0x20) = CONST 
    0x1851: v1851 = ADD v184f(0x20), v184b
    0x1856: v1856(0x20) = CONST 
    0x1858: v1858(0x40) = CONST 
    0x185a: v185a = MLOAD v1858(0x40)
    0x185d: v185d = SUB v1851, v185a
    0x185f: v185f(0x0) = CONST 
    0x1863: v1863 = EXTCODESIZE v17ff
    0x1864: v1864 = ISZERO v1863
    0x1866: v1866 = ISZERO v1864
    0x1867: v1867(0x186f) = CONST 
    0x186a: JUMPI v1867(0x186f), v1866

    Begin block 0x186b
    prev=[0x179e], succ=[]
    =================================
    0x186b: v186b(0x0) = CONST 
    0x186e: REVERT v186b(0x0), v186b(0x0)

    Begin block 0x186f
    prev=[0x179e], succ=[0x187a, 0x1883]
    =================================
    0x1871: v1871 = GAS 
    0x1872: v1872 = CALL v1871, v17ff, v185f(0x0), v185a, v185d, v185a, v1856(0x20)
    0x1873: v1873 = ISZERO v1872
    0x1875: v1875 = ISZERO v1873
    0x1876: v1876(0x1883) = CONST 
    0x1879: JUMPI v1876(0x1883), v1875

    Begin block 0x187a
    prev=[0x186f], succ=[]
    =================================
    0x187a: v187a = RETURNDATASIZE 
    0x187b: v187b(0x0) = CONST 
    0x187e: RETURNDATACOPY v187b(0x0), v187b(0x0), v187a
    0x187f: v187f = RETURNDATASIZE 
    0x1880: v1880(0x0) = CONST 
    0x1882: REVERT v1880(0x0), v187f

    Begin block 0x1883
    prev=[0x186f], succ=[0x1895, 0x1899]
    =================================
    0x1888: v1888(0x40) = CONST 
    0x188a: v188a = MLOAD v1888(0x40)
    0x188b: v188b = RETURNDATASIZE 
    0x188c: v188c(0x20) = CONST 
    0x188f: v188f = LT v188b, v188c(0x20)
    0x1890: v1890 = ISZERO v188f
    0x1891: v1891(0x1899) = CONST 
    0x1894: JUMPI v1891(0x1899), v1890

    Begin block 0x1895
    prev=[0x1883], succ=[]
    =================================
    0x1895: v1895(0x0) = CONST 
    0x1898: REVERT v1895(0x0), v1895(0x0)

    Begin block 0x1899
    prev=[0x1883], succ=[0x1924, 0x1928]
    =================================
    0x189b: v189b = ADD v188a, v188b
    0x189f: v189f = MLOAD v188a
    0x18a1: v18a1(0x20) = CONST 
    0x18a3: v18a3 = ADD v18a1(0x20), v188a
    0x18ad: v18ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18c2: v18c2 = AND v18ad(0xffffffffffffffffffffffffffffffffffffffff), vaff
    0x18c3: v18c3(0x70a08231) = CONST 
    0x18c8: v18c8 = ADDRESS 
    0x18c9: v18c9(0x40) = CONST 
    0x18cb: v18cb = MLOAD v18c9(0x40)
    0x18cd: v18cd(0xffffffff) = CONST 
    0x18d2: v18d2(0x70a08231) = AND v18cd(0xffffffff), v18c3(0x70a08231)
    0x18d3: v18d3(0xe0) = CONST 
    0x18d5: v18d5(0x70a0823100000000000000000000000000000000000000000000000000000000) = SHL v18d3(0xe0), v18d2(0x70a08231)
    0x18d7: MSTORE v18cb, v18d5(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x18d8: v18d8(0x4) = CONST 
    0x18da: v18da = ADD v18d8(0x4), v18cb
    0x18dd: v18dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18f2: v18f2 = AND v18dd(0xffffffffffffffffffffffffffffffffffffffff), v18c8
    0x18f3: v18f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1908: v1908 = AND v18f3(0xffffffffffffffffffffffffffffffffffffffff), v18f2
    0x190a: MSTORE v18da, v1908
    0x190b: v190b(0x20) = CONST 
    0x190d: v190d = ADD v190b(0x20), v18da
    0x1911: v1911(0x20) = CONST 
    0x1913: v1913(0x40) = CONST 
    0x1915: v1915 = MLOAD v1913(0x40)
    0x1918: v1918 = SUB v190d, v1915
    0x191c: v191c = EXTCODESIZE v18c2
    0x191d: v191d = ISZERO v191c
    0x191f: v191f = ISZERO v191d
    0x1920: v1920(0x1928) = CONST 
    0x1923: JUMPI v1920(0x1928), v191f

    Begin block 0x1924
    prev=[0x1899], succ=[]
    =================================
    0x1924: v1924(0x0) = CONST 
    0x1927: REVERT v1924(0x0), v1924(0x0)

    Begin block 0x1928
    prev=[0x1899], succ=[0x1933, 0x193c]
    =================================
    0x192a: v192a = GAS 
    0x192b: v192b = STATICCALL v192a, v18c2, v1915, v1918, v1915, v1911(0x20)
    0x192c: v192c = ISZERO v192b
    0x192e: v192e = ISZERO v192c
    0x192f: v192f(0x193c) = CONST 
    0x1932: JUMPI v192f(0x193c), v192e

    Begin block 0x1933
    prev=[0x1928], succ=[]
    =================================
    0x1933: v1933 = RETURNDATASIZE 
    0x1934: v1934(0x0) = CONST 
    0x1937: RETURNDATACOPY v1934(0x0), v1934(0x0), v1933
    0x1938: v1938 = RETURNDATASIZE 
    0x1939: v1939(0x0) = CONST 
    0x193b: REVERT v1939(0x0), v1938

    Begin block 0x193c
    prev=[0x1928], succ=[0x194e, 0x1952]
    =================================
    0x1941: v1941(0x40) = CONST 
    0x1943: v1943 = MLOAD v1941(0x40)
    0x1944: v1944 = RETURNDATASIZE 
    0x1945: v1945(0x20) = CONST 
    0x1948: v1948 = LT v1944, v1945(0x20)
    0x1949: v1949 = ISZERO v1948
    0x194a: v194a(0x1952) = CONST 
    0x194d: JUMPI v194a(0x1952), v1949

    Begin block 0x194e
    prev=[0x193c], succ=[]
    =================================
    0x194e: v194e(0x0) = CONST 
    0x1951: REVERT v194e(0x0), v194e(0x0)

    Begin block 0x1952
    prev=[0x193c], succ=[0x19e8, 0x19ec]
    =================================
    0x1954: v1954 = ADD v1943, v1944
    0x1958: v1958 = MLOAD v1943
    0x195a: v195a(0x20) = CONST 
    0x195c: v195c = ADD v195a(0x20), v1943
    0x1967: v1967(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x197c: v197c = AND v1967(0xffffffffffffffffffffffffffffffffffffffff), vaff
    0x197d: v197d(0xa9059cbb) = CONST 
    0x1984: v1984(0x40) = CONST 
    0x1986: v1986 = MLOAD v1984(0x40)
    0x1988: v1988(0xffffffff) = CONST 
    0x198d: v198d(0xa9059cbb) = AND v1988(0xffffffff), v197d(0xa9059cbb)
    0x198e: v198e(0xe0) = CONST 
    0x1990: v1990(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = SHL v198e(0xe0), v198d(0xa9059cbb)
    0x1992: MSTORE v1986, v1990(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1993: v1993(0x4) = CONST 
    0x1995: v1995 = ADD v1993(0x4), v1986
    0x1998: v1998(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19ad: v19ad = AND v1998(0xffffffffffffffffffffffffffffffffffffffff), vac4arg1
    0x19ae: v19ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19c3: v19c3 = AND v19ae(0xffffffffffffffffffffffffffffffffffffffff), v19ad
    0x19c5: MSTORE v1995, v19c3
    0x19c6: v19c6(0x20) = CONST 
    0x19c8: v19c8 = ADD v19c6(0x20), v1995
    0x19cb: MSTORE v19c8, v1958
    0x19cc: v19cc(0x20) = CONST 
    0x19ce: v19ce = ADD v19cc(0x20), v19c8
    0x19d3: v19d3(0x20) = CONST 
    0x19d5: v19d5(0x40) = CONST 
    0x19d7: v19d7 = MLOAD v19d5(0x40)
    0x19da: v19da = SUB v19ce, v19d7
    0x19dc: v19dc(0x0) = CONST 
    0x19e0: v19e0 = EXTCODESIZE v197c
    0x19e1: v19e1 = ISZERO v19e0
    0x19e3: v19e3 = ISZERO v19e1
    0x19e4: v19e4(0x19ec) = CONST 
    0x19e7: JUMPI v19e4(0x19ec), v19e3

    Begin block 0x19e8
    prev=[0x1952], succ=[]
    =================================
    0x19e8: v19e8(0x0) = CONST 
    0x19eb: REVERT v19e8(0x0), v19e8(0x0)

    Begin block 0x19ec
    prev=[0x1952], succ=[0x19f7, 0x1a00]
    =================================
    0x19ee: v19ee = GAS 
    0x19ef: v19ef = CALL v19ee, v197c, v19dc(0x0), v19d7, v19da, v19d7, v19d3(0x20)
    0x19f0: v19f0 = ISZERO v19ef
    0x19f2: v19f2 = ISZERO v19f0
    0x19f3: v19f3(0x1a00) = CONST 
    0x19f6: JUMPI v19f3(0x1a00), v19f2

    Begin block 0x19f7
    prev=[0x19ec], succ=[]
    =================================
    0x19f7: v19f7 = RETURNDATASIZE 
    0x19f8: v19f8(0x0) = CONST 
    0x19fb: RETURNDATACOPY v19f8(0x0), v19f8(0x0), v19f7
    0x19fc: v19fc = RETURNDATASIZE 
    0x19fd: v19fd(0x0) = CONST 
    0x19ff: REVERT v19fd(0x0), v19fc

    Begin block 0x1a00
    prev=[0x19ec], succ=[0x1a12, 0x1a16]
    =================================
    0x1a05: v1a05(0x40) = CONST 
    0x1a07: v1a07 = MLOAD v1a05(0x40)
    0x1a08: v1a08 = RETURNDATASIZE 
    0x1a09: v1a09(0x20) = CONST 
    0x1a0c: v1a0c = LT v1a08, v1a09(0x20)
    0x1a0d: v1a0d = ISZERO v1a0c
    0x1a0e: v1a0e(0x1a16) = CONST 
    0x1a11: JUMPI v1a0e(0x1a16), v1a0d

    Begin block 0x1a12
    prev=[0x1a00], succ=[]
    =================================
    0x1a12: v1a12(0x0) = CONST 
    0x1a15: REVERT v1a12(0x0), v1a12(0x0)

    Begin block 0x1a16
    prev=[0x1a00], succ=[0x231e6]
    =================================
    0x1a18: v1a18 = ADD v1a07, v1a08
    0x1a1c: v1a1c = MLOAD v1a07
    0x1a1e: v1a1e(0x20) = CONST 
    0x1a20: v1a20 = ADD v1a1e(0x20), v1a07
    0xa068: va068(0x231e6) = CONST 
    0xa088: JUMP va068(0x231e6)

    Begin block 0x231e6
    prev=[0x1a16], succ=[]
    =================================
    0x231eb: RETURNPRIVATE vac4arg2, v17a4

    Begin block 0x23130
    prev=[0xac4], succ=[]
    =================================
    0x23135: RETURNPRIVATE vac4arg2, vac5(0x0)

}

