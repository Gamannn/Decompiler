// ---- Gigahorse recovered facts ----
// Contract: b04_contract_171
// Public functions (23):
//   auctionCreationReward()  [0xae82e5e4]
//   createAuction(uint256)  [0xd5563f31]
//   emergencyWithdraw()  [0xdb2e21bc]
//   fallback()  [0x00000000]
//   globalAuctionDuration()  [0xf309051c]
//   globalEndingSiringPrice()  [0x40fea7a6]
//   isOwner()  [0x8f32d59b]
//   kittyCoreAddress()  [0x2c2ccdfb]
//   kittyIsWhitelisted(uint256)  [0xfecb072d]
//   kittySiresAddress()  [0x61f7ba58]
//   numberOfWhitelistedKitties()  [0x6a98e8d5]
//   owner()  [0x8da5cb5b]
//   ownerCancelSiringAuction(uint256)  [0xf3086939]
//   ownerChangeAuctionCreationReward(uint256)  [0x7f0b27e5]
//   ownerChangeGlobalAuctionDuration(uint256)  [0x4994f196]
//   ownerChangeGlobalEndingSiringPrice(uint256)  [0x93f10108]
//   ownerChangeStartingSiringPrice(uint256,uint256)  [0xbba52e38]
//   ownerWhitelistKitty(uint256,bool)  [0xed393338]
//   ownerWithdrawAllEarnings()  [0x7b2868d2]
//   ownerWithdrawKitty(address,uint256)  [0x292de45]
//   renounceOwnership()  [0x715018a6]
//   startingSiringPriceForKitty(uint256)  [0x40cbe83d]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (9 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-19, width 20 bytes (address-sized)   [stor0x7_0_19]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
// Access-guarded functions (5):
//   ownerChangeAuctionCreationReward(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   ownerChangeGlobalAuctionDuration(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   ownerChangeGlobalEndingSiringPrice(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   ownerChangeStartingSiringPrice(uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   renounceOwnership() guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1e420]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xfe20: vfe20(0x1e420) = CONST 
    0xfe40: JUMPI vfe20(0x1e420), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0xab]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x8f32d59b) = CONST 
    0x19: v19 = GT v14(0x8f32d59b), v12
    0x1a: v1a(0xab) = CONST 
    0x1d: JUMPI v1a(0xab), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x6f]
    =================================
    0x1f: v1f(0xdb2e21bc) = CONST 
    0x24: v24 = GT v1f(0xdb2e21bc), v12
    0x25: v25(0x6f) = CONST 
    0x28: JUMPI v25(0x6f), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x28e20]
    =================================
    0x2a: v2a(0xdb2e21bc) = CONST 
    0x2f: v2f = EQ v2a(0xdb2e21bc), v12
    0x10820: v10820(0x28e20) = CONST 
    0x10840: JUMPI v10820(0x28e20), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x29820]
    =================================
    0x35: v35(0xed393338) = CONST 
    0x3a: v3a = EQ v35(0xed393338), v12
    0x11220: v11220(0x29820) = CONST 
    0x11240: JUMPI v11220(0x29820), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x2a220]
    =================================
    0x40: v40(0xf2fde38b) = CONST 
    0x45: v45 = EQ v40(0xf2fde38b), v12
    0x11c20: v11c20(0x2a220) = CONST 
    0x11c40: JUMPI v11c20(0x2a220), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x2ac20]
    =================================
    0x4b: v4b(0xf3086939) = CONST 
    0x50: v50 = EQ v4b(0xf3086939), v12
    0x12620: v12620(0x2ac20) = CONST 
    0x12640: JUMPI v12620(0x2ac20), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x2b620]
    =================================
    0x56: v56(0xf309051c) = CONST 
    0x5b: v5b = EQ v56(0xf309051c), v12
    0x13020: v13020(0x2b620) = CONST 
    0x13040: JUMPI v13020(0x2b620), v5b

    Begin block 0x60
    prev=[0x55], succ=[0x6b, 0x2c020]
    =================================
    0x61: v61(0xfecb072d) = CONST 
    0x66: v66 = EQ v61(0xfecb072d), v12
    0x13a20: v13a20(0x2c020) = CONST 
    0x13a40: JUMPI v13a20(0x2c020), v66

    Begin block 0x6b
    prev=[0x60], succ=[]
    =================================
    0x6b: v6b(0x135) = CONST 
    0x6e: JUMP v6b(0x135)

    Begin block 0x2c020
    prev=[0x60], succ=[]
    =================================
    0x2c040: v2c040(0x60a) = CONST 
    0x2c060: CALLPRIVATE v2c040(0x60a)

    Begin block 0x2b620
    prev=[0x55], succ=[]
    =================================
    0x2b640: v2b640(0x5df) = CONST 
    0x2b660: CALLPRIVATE v2b640(0x5df)

    Begin block 0x2ac20
    prev=[0x4a], succ=[]
    =================================
    0x2ac40: v2ac40(0x5a4) = CONST 
    0x2ac60: CALLPRIVATE v2ac40(0x5a4)

    Begin block 0x2a220
    prev=[0x3f], succ=[]
    =================================
    0x2a240: v2a240(0x553) = CONST 
    0x2a260: CALLPRIVATE v2a240(0x553)

    Begin block 0x29820
    prev=[0x34], succ=[]
    =================================
    0x29840: v29840(0x50c) = CONST 
    0x29860: CALLPRIVATE v29840(0x50c)

    Begin block 0x28e20
    prev=[0x29], succ=[]
    =================================
    0x28e40: v28e40(0x4f5) = CONST 
    0x28e60: CALLPRIVATE v28e40(0x4f5)

    Begin block 0x6f
    prev=[0x1e], succ=[0x7b, 0x25c20]
    =================================
    0x71: v71(0x8f32d59b) = CONST 
    0x76: v76 = EQ v71(0x8f32d59b), v12
    0x14420: v14420(0x25c20) = CONST 
    0x14440: JUMPI v14420(0x25c20), v76

    Begin block 0x7b
    prev=[0x6f], succ=[0x86, 0x26620]
    =================================
    0x7c: v7c(0x93f10108) = CONST 
    0x81: v81 = EQ v7c(0x93f10108), v12
    0x14e20: v14e20(0x26620) = CONST 
    0x14e40: JUMPI v14e20(0x26620), v81

    Begin block 0x86
    prev=[0x7b], succ=[0x91, 0x27020]
    =================================
    0x87: v87(0xae82e5e4) = CONST 
    0x8c: v8c = EQ v87(0xae82e5e4), v12
    0x15820: v15820(0x27020) = CONST 
    0x15840: JUMPI v15820(0x27020), v8c

    Begin block 0x91
    prev=[0x86], succ=[0x9c, 0x27a20]
    =================================
    0x92: v92(0xbba52e38) = CONST 
    0x97: v97 = EQ v92(0xbba52e38), v12
    0x16220: v16220(0x27a20) = CONST 
    0x16240: JUMPI v16220(0x27a20), v97

    Begin block 0x9c
    prev=[0x91], succ=[0xa7, 0x28420]
    =================================
    0x9d: v9d(0xd5563f31) = CONST 
    0xa2: va2 = EQ v9d(0xd5563f31), v12
    0x16c20: v16c20(0x28420) = CONST 
    0x16c40: JUMPI v16c20(0x28420), va2

    Begin block 0xa7
    prev=[0x9c], succ=[]
    =================================
    0xa7: va7(0x135) = CONST 
    0xaa: JUMP va7(0x135)

    Begin block 0x28420
    prev=[0x9c], succ=[]
    =================================
    0x28440: v28440(0x4ba) = CONST 
    0x28460: CALLPRIVATE v28440(0x4ba)

    Begin block 0x27a20
    prev=[0x91], succ=[]
    =================================
    0x27a40: v27a40(0x475) = CONST 
    0x27a60: CALLPRIVATE v27a40(0x475)

    Begin block 0x27020
    prev=[0x86], succ=[]
    =================================
    0x27040: v27040(0x44a) = CONST 
    0x27060: CALLPRIVATE v27040(0x44a)

    Begin block 0x26620
    prev=[0x7b], succ=[]
    =================================
    0x26640: v26640(0x40f) = CONST 
    0x26660: CALLPRIVATE v26640(0x40f)

    Begin block 0x25c20
    prev=[0x6f], succ=[]
    =================================
    0x25c40: v25c40(0x3e0) = CONST 
    0x25c60: CALLPRIVATE v25c40(0x3e0)

    Begin block 0xab
    prev=[0xd], succ=[0xb7, 0xfd]
    =================================
    0xad: vad(0x61f7ba58) = CONST 
    0xb2: vb2 = GT vad(0x61f7ba58), v12
    0xb3: vb3(0xfd) = CONST 
    0xb6: JUMPI vb3(0xfd), vb2

    Begin block 0xb7
    prev=[0xab], succ=[0xc2, 0x22020]
    =================================
    0xb8: vb8(0x61f7ba58) = CONST 
    0xbd: vbd = EQ vb8(0x61f7ba58), v12
    0x17620: v17620(0x22020) = CONST 
    0x17640: JUMPI v17620(0x22020), vbd

    Begin block 0xc2
    prev=[0xb7], succ=[0xcd, 0x22a20]
    =================================
    0xc3: vc3(0x6a98e8d5) = CONST 
    0xc8: vc8 = EQ vc3(0x6a98e8d5), v12
    0x18020: v18020(0x22a20) = CONST 
    0x18040: JUMPI v18020(0x22a20), vc8

    Begin block 0xcd
    prev=[0xc2], succ=[0xd8, 0x23420]
    =================================
    0xce: vce(0x715018a6) = CONST 
    0xd3: vd3 = EQ vce(0x715018a6), v12
    0x18a20: v18a20(0x23420) = CONST 
    0x18a40: JUMPI v18a20(0x23420), vd3

    Begin block 0xd8
    prev=[0xcd], succ=[0xe3, 0x23e20]
    =================================
    0xd9: vd9(0x7b2868d2) = CONST 
    0xde: vde = EQ vd9(0x7b2868d2), v12
    0x19420: v19420(0x23e20) = CONST 
    0x19440: JUMPI v19420(0x23e20), vde

    Begin block 0xe3
    prev=[0xd8], succ=[0xee, 0x24820]
    =================================
    0xe4: ve4(0x7f0b27e5) = CONST 
    0xe9: ve9 = EQ ve4(0x7f0b27e5), v12
    0x19e20: v19e20(0x24820) = CONST 
    0x19e40: JUMPI v19e20(0x24820), ve9

    Begin block 0xee
    prev=[0xe3], succ=[0xf9, 0x25220]
    =================================
    0xef: vef(0x8da5cb5b) = CONST 
    0xf4: vf4 = EQ vef(0x8da5cb5b), v12
    0x1a820: v1a820(0x25220) = CONST 
    0x1a840: JUMPI v1a820(0x25220), vf4

    Begin block 0xf9
    prev=[0xee], succ=[]
    =================================
    0xf9: vf9(0x135) = CONST 
    0xfc: JUMP vf9(0x135)

    Begin block 0x25220
    prev=[0xee], succ=[]
    =================================
    0x25240: v25240(0x389) = CONST 
    0x25260: CALLPRIVATE v25240(0x389)

    Begin block 0x24820
    prev=[0xe3], succ=[]
    =================================
    0x24840: v24840(0x34e) = CONST 
    0x24860: CALLPRIVATE v24840(0x34e)

    Begin block 0x23e20
    prev=[0xd8], succ=[]
    =================================
    0x23e40: v23e40(0x337) = CONST 
    0x23e60: CALLPRIVATE v23e40(0x337)

    Begin block 0x23420
    prev=[0xcd], succ=[]
    =================================
    0x23440: v23440(0x320) = CONST 
    0x23460: CALLPRIVATE v23440(0x320)

    Begin block 0x22a20
    prev=[0xc2], succ=[]
    =================================
    0x22a40: v22a40(0x2f5) = CONST 
    0x22a60: CALLPRIVATE v22a40(0x2f5)

    Begin block 0x22020
    prev=[0xb7], succ=[]
    =================================
    0x22040: v22040(0x29e) = CONST 
    0x22060: CALLPRIVATE v22040(0x29e)

    Begin block 0xfd
    prev=[0xab], succ=[0x109, 0x1ee20]
    =================================
    0xff: vff(0x292de45) = CONST 
    0x104: v104 = EQ vff(0x292de45), v12
    0x1b220: v1b220(0x1ee20) = CONST 
    0x1b240: JUMPI v1b220(0x1ee20), v104

    Begin block 0x109
    prev=[0xfd], succ=[0x114, 0x1f820]
    =================================
    0x10a: v10a(0x2c2ccdfb) = CONST 
    0x10f: v10f = EQ v10a(0x2c2ccdfb), v12
    0x1bc20: v1bc20(0x1f820) = CONST 
    0x1bc40: JUMPI v1bc20(0x1f820), v10f

    Begin block 0x114
    prev=[0x109], succ=[0x11f, 0x20220]
    =================================
    0x115: v115(0x40cbe83d) = CONST 
    0x11a: v11a = EQ v115(0x40cbe83d), v12
    0x1c620: v1c620(0x20220) = CONST 
    0x1c640: JUMPI v1c620(0x20220), v11a

    Begin block 0x11f
    prev=[0x114], succ=[0x12a, 0x20c20]
    =================================
    0x120: v120(0x40fea7a6) = CONST 
    0x125: v125 = EQ v120(0x40fea7a6), v12
    0x1d020: v1d020(0x20c20) = CONST 
    0x1d040: JUMPI v1d020(0x20c20), v125

    Begin block 0x12a
    prev=[0x11f], succ=[0x1e420, 0x21620]
    =================================
    0x12b: v12b(0x4994f196) = CONST 
    0x130: v130 = EQ v12b(0x4994f196), v12
    0x1da20: v1da20(0x21620) = CONST 
    0x1da40: JUMPI v1da20(0x21620), v130

    Begin block 0x1e420
    prev=[0x0, 0x12a], succ=[]
    =================================
    0x1e440: v1e440(0x135) = CONST 
    0x1e460: CALLPRIVATE v1e440(0x135)

    Begin block 0x21620
    prev=[0x12a], succ=[]
    =================================
    0x21640: v21640(0x263) = CONST 
    0x21660: CALLPRIVATE v21640(0x263)

    Begin block 0x20c20
    prev=[0x11f], succ=[]
    =================================
    0x20c40: v20c40(0x238) = CONST 
    0x20c60: CALLPRIVATE v20c40(0x238)

    Begin block 0x20220
    prev=[0x114], succ=[]
    =================================
    0x20240: v20240(0x1e9) = CONST 
    0x20260: CALLPRIVATE v20240(0x1e9)

    Begin block 0x1f820
    prev=[0x109], succ=[]
    =================================
    0x1f840: v1f840(0x192) = CONST 
    0x1f860: CALLPRIVATE v1f840(0x192)

    Begin block 0x1ee20
    prev=[0xfd], succ=[]
    =================================
    0x1ee40: v1ee40(0x137) = CONST 
    0x1ee60: CALLPRIVATE v1ee40(0x137)

}

function fallback()() public {
    Begin block 0x135
    prev=[], succ=[]
    =================================
    0x136: STOP 

}

function ownerWithdrawKitty(address,uint256)() public {
    Begin block 0x137
    prev=[], succ=[0x13f, 0x143]
    =================================
    0x138: v138 = CALLVALUE 
    0x13a: v13a = ISZERO v138
    0x13b: v13b(0x143) = CONST 
    0x13e: JUMPI v13b(0x143), v13a

    Begin block 0x13f
    prev=[0x137], succ=[]
    =================================
    0x13f: v13f(0x0) = CONST 
    0x142: REVERT v13f(0x0), v13f(0x0)

    Begin block 0x143
    prev=[0x137], succ=[0x156, 0x15a]
    =================================
    0x145: v145(0x190) = CONST 
    0x148: v148(0x4) = CONST 
    0x14b: v14b = CALLDATASIZE 
    0x14c: v14c = SUB v14b, v148(0x4)
    0x14d: v14d(0x40) = CONST 
    0x150: v150 = LT v14c, v14d(0x40)
    0x151: v151 = ISZERO v150
    0x152: v152(0x15a) = CONST 
    0x155: JUMPI v152(0x15a), v151

    Begin block 0x156
    prev=[0x143], succ=[]
    =================================
    0x156: v156(0x0) = CONST 
    0x159: REVERT v156(0x0), v156(0x0)

    Begin block 0x15a
    prev=[0x143], succ=[0x190]
    =================================
    0x15c: v15c = ADD v148(0x4), v14c
    0x160: v160 = CALLDATALOAD v148(0x4)
    0x161: v161(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x176: v176 = AND v161(0xffffffffffffffffffffffffffffffffffffffff), v160
    0x178: v178(0x20) = CONST 
    0x17a: v17a = ADD v178(0x20), v148(0x4)
    0x180: v180 = CALLDATALOAD v17a
    0x182: v182(0x20) = CONST 
    0x184: v184 = ADD v182(0x20), v17a
    0x18c: v18c(0x65d) = CONST 
    0x18f: CALLPRIVATE v18c(0x65d), v180, v176, v145(0x190)

    Begin block 0x190
    prev=[0x15a], succ=[]
    =================================
    0x191: STOP 

}

function kittyCoreAddress()() public {
    Begin block 0x192
    prev=[], succ=[0x19a, 0x19e]
    =================================
    0x193: v193 = CALLVALUE 
    0x195: v195 = ISZERO v193
    0x196: v196(0x19e) = CONST 
    0x199: JUMPI v196(0x19e), v195

    Begin block 0x19a
    prev=[0x192], succ=[]
    =================================
    0x19a: v19a(0x0) = CONST 
    0x19d: REVERT v19a(0x0), v19a(0x0)

    Begin block 0x19e
    prev=[0x192], succ=[0x733]
    =================================
    0x1a0: v1a0(0x1a7) = CONST 
    0x1a3: v1a3(0x733) = CONST 
    0x1a6: JUMP v1a3(0x733)

    Begin block 0x733
    prev=[0x19e], succ=[0x1a7]
    =================================
    0x734: v734(0x7) = CONST 
    0x736: v736(0x0) = CONST 
    0x739: v739 = SLOAD v734(0x7)
    0x73b: v73b(0x100) = CONST 
    0x73e: v73e(0x1) = EXP v73b(0x100), v736(0x0)
    0x740: v740 = DIV v739, v73e(0x1)
    0x741: v741(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x756: v756 = AND v741(0xffffffffffffffffffffffffffffffffffffffff), v740
    0x758: JUMP v1a0(0x1a7)

    Begin block 0x1a7
    prev=[0x733], succ=[]
    =================================
    0x1a8: v1a8(0x40) = CONST 
    0x1aa: v1aa = MLOAD v1a8(0x40)
    0x1ad: v1ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c2: v1c2 = AND v1ad(0xffffffffffffffffffffffffffffffffffffffff), v756
    0x1c3: v1c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d8: v1d8 = AND v1c3(0xffffffffffffffffffffffffffffffffffffffff), v1c2
    0x1da: MSTORE v1aa, v1d8
    0x1db: v1db(0x20) = CONST 
    0x1dd: v1dd = ADD v1db(0x20), v1aa
    0x1e1: v1e1(0x40) = CONST 
    0x1e3: v1e3 = MLOAD v1e1(0x40)
    0x1e6: v1e6 = SUB v1dd, v1e3
    0x1e8: RETURN v1e3, v1e6

}

function startingSiringPriceForKitty(uint256)() public {
    Begin block 0x1e9
    prev=[], succ=[0x1f1, 0x1f5]
    =================================
    0x1ea: v1ea = CALLVALUE 
    0x1ec: v1ec = ISZERO v1ea
    0x1ed: v1ed(0x1f5) = CONST 
    0x1f0: JUMPI v1ed(0x1f5), v1ec

    Begin block 0x1f1
    prev=[0x1e9], succ=[]
    =================================
    0x1f1: v1f1(0x0) = CONST 
    0x1f4: REVERT v1f1(0x0), v1f1(0x0)

    Begin block 0x1f5
    prev=[0x1e9], succ=[0x208, 0x20c]
    =================================
    0x1f7: v1f7(0x222) = CONST 
    0x1fa: v1fa(0x4) = CONST 
    0x1fd: v1fd = CALLDATASIZE 
    0x1fe: v1fe = SUB v1fd, v1fa(0x4)
    0x1ff: v1ff(0x20) = CONST 
    0x202: v202 = LT v1fe, v1ff(0x20)
    0x203: v203 = ISZERO v202
    0x204: v204(0x20c) = CONST 
    0x207: JUMPI v204(0x20c), v203

    Begin block 0x208
    prev=[0x1f5], succ=[]
    =================================
    0x208: v208(0x0) = CONST 
    0x20b: REVERT v208(0x0), v208(0x0)

    Begin block 0x20c
    prev=[0x1f5], succ=[0x759]
    =================================
    0x20e: v20e = ADD v1fa(0x4), v1fe
    0x212: v212 = CALLDATALOAD v1fa(0x4)
    0x214: v214(0x20) = CONST 
    0x216: v216 = ADD v214(0x20), v1fa(0x4)
    0x21e: v21e(0x759) = CONST 
    0x221: JUMP v21e(0x759)

    Begin block 0x759
    prev=[0x20c], succ=[0x222]
    =================================
    0x75a: v75a(0x4) = CONST 
    0x75c: v75c(0x20) = CONST 
    0x75e: MSTORE v75c(0x20), v75a(0x4)
    0x760: v760(0x0) = CONST 
    0x762: MSTORE v760(0x0), v212
    0x763: v763(0x40) = CONST 
    0x765: v765(0x0) = CONST 
    0x767: v767 = SHA3 v765(0x0), v763(0x40)
    0x768: v768(0x0) = CONST 
    0x76e: v76e = SLOAD v767
    0x770: JUMP v1f7(0x222)

    Begin block 0x222
    prev=[0x759], succ=[]
    =================================
    0x223: v223(0x40) = CONST 
    0x225: v225 = MLOAD v223(0x40)
    0x229: MSTORE v225, v76e
    0x22a: v22a(0x20) = CONST 
    0x22c: v22c = ADD v22a(0x20), v225
    0x230: v230(0x40) = CONST 
    0x232: v232 = MLOAD v230(0x40)
    0x235: v235 = SUB v22c, v232
    0x237: RETURN v232, v235

}

function globalEndingSiringPrice()() public {
    Begin block 0x238
    prev=[], succ=[0x240, 0x244]
    =================================
    0x239: v239 = CALLVALUE 
    0x23b: v23b = ISZERO v239
    0x23c: v23c(0x244) = CONST 
    0x23f: JUMPI v23c(0x244), v23b

    Begin block 0x240
    prev=[0x238], succ=[]
    =================================
    0x240: v240(0x0) = CONST 
    0x243: REVERT v240(0x0), v240(0x0)

    Begin block 0x244
    prev=[0x238], succ=[0x771]
    =================================
    0x246: v246(0x24d) = CONST 
    0x249: v249(0x771) = CONST 
    0x24c: JUMP v249(0x771)

    Begin block 0x771
    prev=[0x244], succ=[0x24d]
    =================================
    0x772: v772(0x5) = CONST 
    0x774: v774 = SLOAD v772(0x5)
    0x776: JUMP v246(0x24d)

    Begin block 0x24d
    prev=[0x771], succ=[]
    =================================
    0x24e: v24e(0x40) = CONST 
    0x250: v250 = MLOAD v24e(0x40)
    0x254: MSTORE v250, v774
    0x255: v255(0x20) = CONST 
    0x257: v257 = ADD v255(0x20), v250
    0x25b: v25b(0x40) = CONST 
    0x25d: v25d = MLOAD v25b(0x40)
    0x260: v260 = SUB v257, v25d
    0x262: RETURN v25d, v260

}

function ownerChangeGlobalAuctionDuration(uint256)() public {
    Begin block 0x263
    prev=[], succ=[0x26b, 0x26f]
    =================================
    0x264: v264 = CALLVALUE 
    0x266: v266 = ISZERO v264
    0x267: v267(0x26f) = CONST 
    0x26a: JUMPI v267(0x26f), v266

    Begin block 0x26b
    prev=[0x263], succ=[]
    =================================
    0x26b: v26b(0x0) = CONST 
    0x26e: REVERT v26b(0x0), v26b(0x0)

    Begin block 0x26f
    prev=[0x263], succ=[0x282, 0x286]
    =================================
    0x271: v271(0x29c) = CONST 
    0x274: v274(0x4) = CONST 
    0x277: v277 = CALLDATASIZE 
    0x278: v278 = SUB v277, v274(0x4)
    0x279: v279(0x20) = CONST 
    0x27c: v27c = LT v278, v279(0x20)
    0x27d: v27d = ISZERO v27c
    0x27e: v27e(0x286) = CONST 
    0x281: JUMPI v27e(0x286), v27d

    Begin block 0x282
    prev=[0x26f], succ=[]
    =================================
    0x282: v282(0x0) = CONST 
    0x285: REVERT v282(0x0), v282(0x0)

    Begin block 0x286
    prev=[0x26f], succ=[0x777]
    =================================
    0x288: v288 = ADD v274(0x4), v278
    0x28c: v28c = CALLDATALOAD v274(0x4)
    0x28e: v28e(0x20) = CONST 
    0x290: v290 = ADD v28e(0x20), v274(0x4)
    0x298: v298(0x777) = CONST 
    0x29b: JUMP v298(0x777)

    Begin block 0x777
    prev=[0x286], succ=[0x77f]
    =================================
    0x778: v778(0x77f) = CONST 
    0x77b: v77b(0x9ac) = CONST 
    0x77e: v77e_0 = CALLPRIVATE v77b(0x9ac), v778(0x77f)

    Begin block 0x77f
    prev=[0x777], succ=[0x784, 0x788]
    =================================
    0x780: v780(0x788) = CONST 
    0x783: JUMPI v780(0x788), v77e_0

    Begin block 0x784
    prev=[0x77f], succ=[]
    =================================
    0x784: v784(0x0) = CONST 
    0x787: REVERT v784(0x0), v784(0x0)

    Begin block 0x788
    prev=[0x77f], succ=[0x29c]
    =================================
    0x78a: v78a(0x6) = CONST 
    0x78e: SSTORE v78a(0x6), v28c
    0x791: JUMP v271(0x29c)

    Begin block 0x29c
    prev=[0x788], succ=[]
    =================================
    0x29d: STOP 

}

function kittySiresAddress()() public {
    Begin block 0x29e
    prev=[], succ=[0x2a6, 0x2aa]
    =================================
    0x29f: v29f = CALLVALUE 
    0x2a1: v2a1 = ISZERO v29f
    0x2a2: v2a2(0x2aa) = CONST 
    0x2a5: JUMPI v2a2(0x2aa), v2a1

    Begin block 0x2a6
    prev=[0x29e], succ=[]
    =================================
    0x2a6: v2a6(0x0) = CONST 
    0x2a9: REVERT v2a6(0x0), v2a6(0x0)

    Begin block 0x2aa
    prev=[0x29e], succ=[0x792]
    =================================
    0x2ac: v2ac(0x2b3) = CONST 
    0x2af: v2af(0x792) = CONST 
    0x2b2: JUMP v2af(0x792)

    Begin block 0x792
    prev=[0x2aa], succ=[0x2b3]
    =================================
    0x793: v793(0x8) = CONST 
    0x795: v795(0x0) = CONST 
    0x798: v798 = SLOAD v793(0x8)
    0x79a: v79a(0x100) = CONST 
    0x79d: v79d(0x1) = EXP v79a(0x100), v795(0x0)
    0x79f: v79f = DIV v798, v79d(0x1)
    0x7a0: v7a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b5: v7b5 = AND v7a0(0xffffffffffffffffffffffffffffffffffffffff), v79f
    0x7b7: JUMP v2ac(0x2b3)

    Begin block 0x2b3
    prev=[0x792], succ=[]
    =================================
    0x2b4: v2b4(0x40) = CONST 
    0x2b6: v2b6 = MLOAD v2b4(0x40)
    0x2b9: v2b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ce: v2ce = AND v2b9(0xffffffffffffffffffffffffffffffffffffffff), v7b5
    0x2cf: v2cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e4: v2e4 = AND v2cf(0xffffffffffffffffffffffffffffffffffffffff), v2ce
    0x2e6: MSTORE v2b6, v2e4
    0x2e7: v2e7(0x20) = CONST 
    0x2e9: v2e9 = ADD v2e7(0x20), v2b6
    0x2ed: v2ed(0x40) = CONST 
    0x2ef: v2ef = MLOAD v2ed(0x40)
    0x2f2: v2f2 = SUB v2e9, v2ef
    0x2f4: RETURN v2ef, v2f2

}

function numberOfWhitelistedKitties()() public {
    Begin block 0x2f5
    prev=[], succ=[0x2fd, 0x301]
    =================================
    0x2f6: v2f6 = CALLVALUE 
    0x2f8: v2f8 = ISZERO v2f6
    0x2f9: v2f9(0x301) = CONST 
    0x2fc: JUMPI v2f9(0x301), v2f8

    Begin block 0x2fd
    prev=[0x2f5], succ=[]
    =================================
    0x2fd: v2fd(0x0) = CONST 
    0x300: REVERT v2fd(0x0), v2fd(0x0)

    Begin block 0x301
    prev=[0x2f5], succ=[0x7b8]
    =================================
    0x303: v303(0x30a) = CONST 
    0x306: v306(0x7b8) = CONST 
    0x309: JUMP v306(0x7b8)

    Begin block 0x7b8
    prev=[0x301], succ=[0x30a]
    =================================
    0x7b9: v7b9(0x3) = CONST 
    0x7bb: v7bb = SLOAD v7b9(0x3)
    0x7bd: JUMP v303(0x30a)

    Begin block 0x30a
    prev=[0x7b8], succ=[]
    =================================
    0x30b: v30b(0x40) = CONST 
    0x30d: v30d = MLOAD v30b(0x40)
    0x311: MSTORE v30d, v7bb
    0x312: v312(0x20) = CONST 
    0x314: v314 = ADD v312(0x20), v30d
    0x318: v318(0x40) = CONST 
    0x31a: v31a = MLOAD v318(0x40)
    0x31d: v31d = SUB v314, v31a
    0x31f: RETURN v31a, v31d

}

function renounceOwnership()() public {
    Begin block 0x320
    prev=[], succ=[0x328, 0x32c]
    =================================
    0x321: v321 = CALLVALUE 
    0x323: v323 = ISZERO v321
    0x324: v324(0x32c) = CONST 
    0x327: JUMPI v324(0x32c), v323

    Begin block 0x328
    prev=[0x320], succ=[]
    =================================
    0x328: v328(0x0) = CONST 
    0x32b: REVERT v328(0x0), v328(0x0)

    Begin block 0x32c
    prev=[0x320], succ=[0x7be]
    =================================
    0x32e: v32e(0x335) = CONST 
    0x331: v331(0x7be) = CONST 
    0x334: JUMP v331(0x7be)

    Begin block 0x7be
    prev=[0x32c], succ=[0x7c6]
    =================================
    0x7bf: v7bf(0x7c6) = CONST 
    0x7c2: v7c2(0x9ac) = CONST 
    0x7c5: v7c5_0 = CALLPRIVATE v7c2(0x9ac), v7bf(0x7c6)

    Begin block 0x7c6
    prev=[0x7be], succ=[0x7cb, 0x7cf]
    =================================
    0x7c7: v7c7(0x7cf) = CONST 
    0x7ca: JUMPI v7c7(0x7cf), v7c5_0

    Begin block 0x7cb
    prev=[0x7c6], succ=[]
    =================================
    0x7cb: v7cb(0x0) = CONST 
    0x7ce: REVERT v7cb(0x0), v7cb(0x0)

    Begin block 0x7cf
    prev=[0x7c6], succ=[0x335]
    =================================
    0x7d0: v7d0(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x7f1: v7f1(0x0) = CONST 
    0x7f5: v7f5 = SLOAD v7f1(0x0)
    0x7f7: v7f7(0x100) = CONST 
    0x7fa: v7fa(0x1) = EXP v7f7(0x100), v7f1(0x0)
    0x7fc: v7fc = DIV v7f5, v7fa(0x1)
    0x7fd: v7fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x812: v812 = AND v7fd(0xffffffffffffffffffffffffffffffffffffffff), v7fc
    0x813: v813(0x0) = CONST 
    0x815: v815(0x40) = CONST 
    0x817: v817 = MLOAD v815(0x40)
    0x81a: v81a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82f: v82f = AND v81a(0xffffffffffffffffffffffffffffffffffffffff), v812
    0x830: v830(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x845: v845 = AND v830(0xffffffffffffffffffffffffffffffffffffffff), v82f
    0x847: MSTORE v817, v845
    0x848: v848(0x20) = CONST 
    0x84a: v84a = ADD v848(0x20), v817
    0x84c: v84c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x861: v861(0x0) = AND v84c(0xffffffffffffffffffffffffffffffffffffffff), v813(0x0)
    0x862: v862(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x877: v877(0x0) = AND v862(0xffffffffffffffffffffffffffffffffffffffff), v861(0x0)
    0x879: MSTORE v84a, v877(0x0)
    0x87a: v87a(0x20) = CONST 
    0x87c: v87c = ADD v87a(0x20), v84a
    0x881: v881(0x40) = CONST 
    0x883: v883 = MLOAD v881(0x40)
    0x886: v886 = SUB v87c, v883
    0x888: LOG1 v883, v886, v7d0(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0)
    0x889: v889(0x0) = CONST 
    0x88c: v88c(0x0) = CONST 
    0x88e: v88e(0x100) = CONST 
    0x891: v891(0x1) = EXP v88e(0x100), v88c(0x0)
    0x893: v893 = SLOAD v889(0x0)
    0x895: v895(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8aa: v8aa(0xffffffffffffffffffffffffffffffffffffffff) = MUL v895(0xffffffffffffffffffffffffffffffffffffffff), v891(0x1)
    0x8ab: v8ab(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v8aa(0xffffffffffffffffffffffffffffffffffffffff)
    0x8ac: v8ac = AND v8ab(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v893
    0x8af: v8af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c4: v8c4(0x0) = AND v8af(0xffffffffffffffffffffffffffffffffffffffff), v889(0x0)
    0x8c5: v8c5(0x0) = MUL v8c4(0x0), v891(0x1)
    0x8c6: v8c6 = OR v8c5(0x0), v8ac
    0x8c8: SSTORE v889(0x0), v8c6
    0x8ca: JUMP v32e(0x335)

    Begin block 0x335
    prev=[0x7cf], succ=[]
    =================================
    0x336: STOP 

}

function ownerWithdrawAllEarnings()() public {
    Begin block 0x337
    prev=[], succ=[0x33f, 0x343]
    =================================
    0x338: v338 = CALLVALUE 
    0x33a: v33a = ISZERO v338
    0x33b: v33b(0x343) = CONST 
    0x33e: JUMPI v33b(0x343), v33a

    Begin block 0x33f
    prev=[0x337], succ=[]
    =================================
    0x33f: v33f(0x0) = CONST 
    0x342: REVERT v33f(0x0), v33f(0x0)

    Begin block 0x343
    prev=[0x337], succ=[0x34c]
    =================================
    0x345: v345(0x34c) = CONST 
    0x348: v348(0x8cb) = CONST 
    0x34b: CALLPRIVATE v348(0x8cb), v345(0x34c)

    Begin block 0x34c
    prev=[0x343], succ=[]
    =================================
    0x34d: STOP 

}

function ownerChangeAuctionCreationReward(uint256)() public {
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
    prev=[0x34e], succ=[0x36d, 0x371]
    =================================
    0x35c: v35c(0x387) = CONST 
    0x35f: v35f(0x4) = CONST 
    0x362: v362 = CALLDATASIZE 
    0x363: v363 = SUB v362, v35f(0x4)
    0x364: v364(0x20) = CONST 
    0x367: v367 = LT v363, v364(0x20)
    0x368: v368 = ISZERO v367
    0x369: v369(0x371) = CONST 
    0x36c: JUMPI v369(0x371), v368

    Begin block 0x36d
    prev=[0x35a], succ=[]
    =================================
    0x36d: v36d(0x0) = CONST 
    0x370: REVERT v36d(0x0), v36d(0x0)

    Begin block 0x371
    prev=[0x35a], succ=[0x968]
    =================================
    0x373: v373 = ADD v35f(0x4), v363
    0x377: v377 = CALLDATALOAD v35f(0x4)
    0x379: v379(0x20) = CONST 
    0x37b: v37b = ADD v379(0x20), v35f(0x4)
    0x383: v383(0x968) = CONST 
    0x386: JUMP v383(0x968)

    Begin block 0x968
    prev=[0x371], succ=[0x970]
    =================================
    0x969: v969(0x970) = CONST 
    0x96c: v96c(0x9ac) = CONST 
    0x96f: v96f_0 = CALLPRIVATE v96c(0x9ac), v969(0x970)

    Begin block 0x970
    prev=[0x968], succ=[0x975, 0x979]
    =================================
    0x971: v971(0x979) = CONST 
    0x974: JUMPI v971(0x979), v96f_0

    Begin block 0x975
    prev=[0x970], succ=[]
    =================================
    0x975: v975(0x0) = CONST 
    0x978: REVERT v975(0x0), v975(0x0)

    Begin block 0x979
    prev=[0x970], succ=[0x387]
    =================================
    0x97b: v97b(0x1) = CONST 
    0x97f: SSTORE v97b(0x1), v377
    0x982: JUMP v35c(0x387)

    Begin block 0x387
    prev=[0x979], succ=[]
    =================================
    0x388: STOP 

}

function owner()() public {
    Begin block 0x389
    prev=[], succ=[0x391, 0x395]
    =================================
    0x38a: v38a = CALLVALUE 
    0x38c: v38c = ISZERO v38a
    0x38d: v38d(0x395) = CONST 
    0x390: JUMPI v38d(0x395), v38c

    Begin block 0x391
    prev=[0x389], succ=[]
    =================================
    0x391: v391(0x0) = CONST 
    0x394: REVERT v391(0x0), v391(0x0)

    Begin block 0x395
    prev=[0x389], succ=[0x983]
    =================================
    0x397: v397(0x39e) = CONST 
    0x39a: v39a(0x983) = CONST 
    0x39d: JUMP v39a(0x983)

    Begin block 0x983
    prev=[0x395], succ=[0x39e]
    =================================
    0x984: v984(0x0) = CONST 
    0x987: v987(0x0) = CONST 
    0x98a: v98a = SLOAD v984(0x0)
    0x98c: v98c(0x100) = CONST 
    0x98f: v98f(0x1) = EXP v98c(0x100), v987(0x0)
    0x991: v991 = DIV v98a, v98f(0x1)
    0x992: v992(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a7: v9a7 = AND v992(0xffffffffffffffffffffffffffffffffffffffff), v991
    0x9ab: JUMP v397(0x39e)

    Begin block 0x39e
    prev=[0x983], succ=[]
    =================================
    0x39f: v39f(0x40) = CONST 
    0x3a1: v3a1 = MLOAD v39f(0x40)
    0x3a4: v3a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b9: v3b9 = AND v3a4(0xffffffffffffffffffffffffffffffffffffffff), v9a7
    0x3ba: v3ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3cf: v3cf = AND v3ba(0xffffffffffffffffffffffffffffffffffffffff), v3b9
    0x3d1: MSTORE v3a1, v3cf
    0x3d2: v3d2(0x20) = CONST 
    0x3d4: v3d4 = ADD v3d2(0x20), v3a1
    0x3d8: v3d8(0x40) = CONST 
    0x3da: v3da = MLOAD v3d8(0x40)
    0x3dd: v3dd = SUB v3d4, v3da
    0x3df: RETURN v3da, v3dd

}

function isOwner()() public {
    Begin block 0x3e0
    prev=[], succ=[0x3e8, 0x3ec]
    =================================
    0x3e1: v3e1 = CALLVALUE 
    0x3e3: v3e3 = ISZERO v3e1
    0x3e4: v3e4(0x3ec) = CONST 
    0x3e7: JUMPI v3e4(0x3ec), v3e3

    Begin block 0x3e8
    prev=[0x3e0], succ=[]
    =================================
    0x3e8: v3e8(0x0) = CONST 
    0x3eb: REVERT v3e8(0x0), v3e8(0x0)

    Begin block 0x3ec
    prev=[0x3e0], succ=[0x3f5]
    =================================
    0x3ee: v3ee(0x3f5) = CONST 
    0x3f1: v3f1(0x9ac) = CONST 
    0x3f4: v3f4_0 = CALLPRIVATE v3f1(0x9ac), v3ee(0x3f5)

    Begin block 0x3f5
    prev=[0x3ec], succ=[]
    =================================
    0x3f6: v3f6(0x40) = CONST 
    0x3f8: v3f8 = MLOAD v3f6(0x40)
    0x3fb: v3fb = ISZERO v3f4_0
    0x3fc: v3fc = ISZERO v3fb
    0x3fd: v3fd = ISZERO v3fc
    0x3fe: v3fe = ISZERO v3fd
    0x400: MSTORE v3f8, v3fe
    0x401: v401(0x20) = CONST 
    0x403: v403 = ADD v401(0x20), v3f8
    0x407: v407(0x40) = CONST 
    0x409: v409 = MLOAD v407(0x40)
    0x40c: v40c = SUB v403, v409
    0x40e: RETURN v409, v40c

}

function ownerChangeGlobalEndingSiringPrice(uint256)() public {
    Begin block 0x40f
    prev=[], succ=[0x417, 0x41b]
    =================================
    0x410: v410 = CALLVALUE 
    0x412: v412 = ISZERO v410
    0x413: v413(0x41b) = CONST 
    0x416: JUMPI v413(0x41b), v412

    Begin block 0x417
    prev=[0x40f], succ=[]
    =================================
    0x417: v417(0x0) = CONST 
    0x41a: REVERT v417(0x0), v417(0x0)

    Begin block 0x41b
    prev=[0x40f], succ=[0x42e, 0x432]
    =================================
    0x41d: v41d(0x448) = CONST 
    0x420: v420(0x4) = CONST 
    0x423: v423 = CALLDATASIZE 
    0x424: v424 = SUB v423, v420(0x4)
    0x425: v425(0x20) = CONST 
    0x428: v428 = LT v424, v425(0x20)
    0x429: v429 = ISZERO v428
    0x42a: v42a(0x432) = CONST 
    0x42d: JUMPI v42a(0x432), v429

    Begin block 0x42e
    prev=[0x41b], succ=[]
    =================================
    0x42e: v42e(0x0) = CONST 
    0x431: REVERT v42e(0x0), v42e(0x0)

    Begin block 0x432
    prev=[0x41b], succ=[0xa03]
    =================================
    0x434: v434 = ADD v420(0x4), v424
    0x438: v438 = CALLDATALOAD v420(0x4)
    0x43a: v43a(0x20) = CONST 
    0x43c: v43c = ADD v43a(0x20), v420(0x4)
    0x444: v444(0xa03) = CONST 
    0x447: JUMP v444(0xa03)

    Begin block 0xa03
    prev=[0x432], succ=[0xa0b]
    =================================
    0xa04: va04(0xa0b) = CONST 
    0xa07: va07(0x9ac) = CONST 
    0xa0a: va0a_0 = CALLPRIVATE va07(0x9ac), va04(0xa0b)

    Begin block 0xa0b
    prev=[0xa03], succ=[0xa10, 0xa14]
    =================================
    0xa0c: va0c(0xa14) = CONST 
    0xa0f: JUMPI va0c(0xa14), va0a_0

    Begin block 0xa10
    prev=[0xa0b], succ=[]
    =================================
    0xa10: va10(0x0) = CONST 
    0xa13: REVERT va10(0x0), va10(0x0)

    Begin block 0xa14
    prev=[0xa0b], succ=[0x448]
    =================================
    0xa16: va16(0x5) = CONST 
    0xa1a: SSTORE va16(0x5), v438
    0xa1d: JUMP v41d(0x448)

    Begin block 0x448
    prev=[0xa14], succ=[]
    =================================
    0x449: STOP 

}

function auctionCreationReward()() public {
    Begin block 0x44a
    prev=[], succ=[0x452, 0x456]
    =================================
    0x44b: v44b = CALLVALUE 
    0x44d: v44d = ISZERO v44b
    0x44e: v44e(0x456) = CONST 
    0x451: JUMPI v44e(0x456), v44d

    Begin block 0x452
    prev=[0x44a], succ=[]
    =================================
    0x452: v452(0x0) = CONST 
    0x455: REVERT v452(0x0), v452(0x0)

    Begin block 0x456
    prev=[0x44a], succ=[0xa1e]
    =================================
    0x458: v458(0x45f) = CONST 
    0x45b: v45b(0xa1e) = CONST 
    0x45e: JUMP v45b(0xa1e)

    Begin block 0xa1e
    prev=[0x456], succ=[0x45f]
    =================================
    0xa1f: va1f(0x1) = CONST 
    0xa21: va21 = SLOAD va1f(0x1)
    0xa23: JUMP v458(0x45f)

    Begin block 0x45f
    prev=[0xa1e], succ=[]
    =================================
    0x460: v460(0x40) = CONST 
    0x462: v462 = MLOAD v460(0x40)
    0x466: MSTORE v462, va21
    0x467: v467(0x20) = CONST 
    0x469: v469 = ADD v467(0x20), v462
    0x46d: v46d(0x40) = CONST 
    0x46f: v46f = MLOAD v46d(0x40)
    0x472: v472 = SUB v469, v46f
    0x474: RETURN v46f, v472

}

function ownerChangeStartingSiringPrice(uint256,uint256)() public {
    Begin block 0x475
    prev=[], succ=[0x47d, 0x481]
    =================================
    0x476: v476 = CALLVALUE 
    0x478: v478 = ISZERO v476
    0x479: v479(0x481) = CONST 
    0x47c: JUMPI v479(0x481), v478

    Begin block 0x47d
    prev=[0x475], succ=[]
    =================================
    0x47d: v47d(0x0) = CONST 
    0x480: REVERT v47d(0x0), v47d(0x0)

    Begin block 0x481
    prev=[0x475], succ=[0x494, 0x498]
    =================================
    0x483: v483(0x4b8) = CONST 
    0x486: v486(0x4) = CONST 
    0x489: v489 = CALLDATASIZE 
    0x48a: v48a = SUB v489, v486(0x4)
    0x48b: v48b(0x40) = CONST 
    0x48e: v48e = LT v48a, v48b(0x40)
    0x48f: v48f = ISZERO v48e
    0x490: v490(0x498) = CONST 
    0x493: JUMPI v490(0x498), v48f

    Begin block 0x494
    prev=[0x481], succ=[]
    =================================
    0x494: v494(0x0) = CONST 
    0x497: REVERT v494(0x0), v494(0x0)

    Begin block 0x498
    prev=[0x481], succ=[0xa24]
    =================================
    0x49a: v49a = ADD v486(0x4), v48a
    0x49e: v49e = CALLDATALOAD v486(0x4)
    0x4a0: v4a0(0x20) = CONST 
    0x4a2: v4a2 = ADD v4a0(0x20), v486(0x4)
    0x4a8: v4a8 = CALLDATALOAD v4a2
    0x4aa: v4aa(0x20) = CONST 
    0x4ac: v4ac = ADD v4aa(0x20), v4a2
    0x4b4: v4b4(0xa24) = CONST 
    0x4b7: JUMP v4b4(0xa24)

    Begin block 0xa24
    prev=[0x498], succ=[0xa2c]
    =================================
    0xa25: va25(0xa2c) = CONST 
    0xa28: va28(0x9ac) = CONST 
    0xa2b: va2b_0 = CALLPRIVATE va28(0x9ac), va25(0xa2c)

    Begin block 0xa2c
    prev=[0xa24], succ=[0xa31, 0xa35]
    =================================
    0xa2d: va2d(0xa35) = CONST 
    0xa30: JUMPI va2d(0xa35), va2b_0

    Begin block 0xa31
    prev=[0xa2c], succ=[]
    =================================
    0xa31: va31(0x0) = CONST 
    0xa34: REVERT va31(0x0), va31(0x0)

    Begin block 0xa35
    prev=[0xa2c], succ=[0x4b8]
    =================================
    0xa37: va37(0x4) = CONST 
    0xa39: va39(0x0) = CONST 
    0xa3d: MSTORE va39(0x0), v49e
    0xa3e: va3e(0x20) = CONST 
    0xa40: va40(0x20) = ADD va3e(0x20), va39(0x0)
    0xa43: MSTORE va40(0x20), va37(0x4)
    0xa44: va44(0x20) = CONST 
    0xa46: va46(0x40) = ADD va44(0x20), va40(0x20)
    0xa47: va47(0x0) = CONST 
    0xa49: va49 = SHA3 va47(0x0), va46(0x40)
    0xa4c: SSTORE va49, v4a8
    0xa50: JUMP v483(0x4b8)

    Begin block 0x4b8
    prev=[0xa35], succ=[]
    =================================
    0x4b9: STOP 

}

function createAuction(uint256)() public {
    Begin block 0x4ba
    prev=[], succ=[0x4c2, 0x4c6]
    =================================
    0x4bb: v4bb = CALLVALUE 
    0x4bd: v4bd = ISZERO v4bb
    0x4be: v4be(0x4c6) = CONST 
    0x4c1: JUMPI v4be(0x4c6), v4bd

    Begin block 0x4c2
    prev=[0x4ba], succ=[]
    =================================
    0x4c2: v4c2(0x0) = CONST 
    0x4c5: REVERT v4c2(0x0), v4c2(0x0)

    Begin block 0x4c6
    prev=[0x4ba], succ=[0x4d9, 0x4dd]
    =================================
    0x4c8: v4c8(0x4f3) = CONST 
    0x4cb: v4cb(0x4) = CONST 
    0x4ce: v4ce = CALLDATASIZE 
    0x4cf: v4cf = SUB v4ce, v4cb(0x4)
    0x4d0: v4d0(0x20) = CONST 
    0x4d3: v4d3 = LT v4cf, v4d0(0x20)
    0x4d4: v4d4 = ISZERO v4d3
    0x4d5: v4d5(0x4dd) = CONST 
    0x4d8: JUMPI v4d5(0x4dd), v4d4

    Begin block 0x4d9
    prev=[0x4c6], succ=[]
    =================================
    0x4d9: v4d9(0x0) = CONST 
    0x4dc: REVERT v4d9(0x0), v4d9(0x0)

    Begin block 0x4dd
    prev=[0x4c6], succ=[0x4f3]
    =================================
    0x4df: v4df = ADD v4cb(0x4), v4cf
    0x4e3: v4e3 = CALLDATALOAD v4cb(0x4)
    0x4e5: v4e5(0x20) = CONST 
    0x4e7: v4e7 = ADD v4e5(0x20), v4cb(0x4)
    0x4ef: v4ef(0xa51) = CONST 
    0x4f2: CALLPRIVATE v4ef(0xa51), v4e3, v4c8(0x4f3)

    Begin block 0x4f3
    prev=[0x4dd], succ=[]
    =================================
    0x4f4: STOP 

}

function emergencyWithdraw()() public {
    Begin block 0x4f5
    prev=[], succ=[0x4fd, 0x501]
    =================================
    0x4f6: v4f6 = CALLVALUE 
    0x4f8: v4f8 = ISZERO v4f6
    0x4f9: v4f9(0x501) = CONST 
    0x4fc: JUMPI v4f9(0x501), v4f8

    Begin block 0x4fd
    prev=[0x4f5], succ=[]
    =================================
    0x4fd: v4fd(0x0) = CONST 
    0x500: REVERT v4fd(0x0), v4fd(0x0)

    Begin block 0x501
    prev=[0x4f5], succ=[0x50a]
    =================================
    0x503: v503(0x50a) = CONST 
    0x506: v506(0xc03) = CONST 
    0x509: CALLPRIVATE v506(0xc03), v503(0x50a)

    Begin block 0x50a
    prev=[0x501], succ=[]
    =================================
    0x50b: STOP 

}

function ownerWhitelistKitty(uint256,bool)() public {
    Begin block 0x50c
    prev=[], succ=[0x514, 0x518]
    =================================
    0x50d: v50d = CALLVALUE 
    0x50f: v50f = ISZERO v50d
    0x510: v510(0x518) = CONST 
    0x513: JUMPI v510(0x518), v50f

    Begin block 0x514
    prev=[0x50c], succ=[]
    =================================
    0x514: v514(0x0) = CONST 
    0x517: REVERT v514(0x0), v514(0x0)

    Begin block 0x518
    prev=[0x50c], succ=[0x52b, 0x52f]
    =================================
    0x51a: v51a(0x551) = CONST 
    0x51d: v51d(0x4) = CONST 
    0x520: v520 = CALLDATASIZE 
    0x521: v521 = SUB v520, v51d(0x4)
    0x522: v522(0x40) = CONST 
    0x525: v525 = LT v521, v522(0x40)
    0x526: v526 = ISZERO v525
    0x527: v527(0x52f) = CONST 
    0x52a: JUMPI v527(0x52f), v526

    Begin block 0x52b
    prev=[0x518], succ=[]
    =================================
    0x52b: v52b(0x0) = CONST 
    0x52e: REVERT v52b(0x0), v52b(0x0)

    Begin block 0x52f
    prev=[0x518], succ=[0x551]
    =================================
    0x531: v531 = ADD v51d(0x4), v521
    0x535: v535 = CALLDATALOAD v51d(0x4)
    0x537: v537(0x20) = CONST 
    0x539: v539 = ADD v537(0x20), v51d(0x4)
    0x53f: v53f = CALLDATALOAD v539
    0x540: v540 = ISZERO v53f
    0x541: v541 = ISZERO v540
    0x543: v543(0x20) = CONST 
    0x545: v545 = ADD v543(0x20), v539
    0x54d: v54d(0xc5d) = CONST 
    0x550: CALLPRIVATE v54d(0xc5d), v541, v535, v51a(0x551)

    Begin block 0x551
    prev=[0x52f], succ=[]
    =================================
    0x552: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x553
    prev=[], succ=[0x55b, 0x55f]
    =================================
    0x554: v554 = CALLVALUE 
    0x556: v556 = ISZERO v554
    0x557: v557(0x55f) = CONST 
    0x55a: JUMPI v557(0x55f), v556

    Begin block 0x55b
    prev=[0x553], succ=[]
    =================================
    0x55b: v55b(0x0) = CONST 
    0x55e: REVERT v55b(0x0), v55b(0x0)

    Begin block 0x55f
    prev=[0x553], succ=[0x572, 0x576]
    =================================
    0x561: v561(0x5a2) = CONST 
    0x564: v564(0x4) = CONST 
    0x567: v567 = CALLDATASIZE 
    0x568: v568 = SUB v567, v564(0x4)
    0x569: v569(0x20) = CONST 
    0x56c: v56c = LT v568, v569(0x20)
    0x56d: v56d = ISZERO v56c
    0x56e: v56e(0x576) = CONST 
    0x571: JUMPI v56e(0x576), v56d

    Begin block 0x572
    prev=[0x55f], succ=[]
    =================================
    0x572: v572(0x0) = CONST 
    0x575: REVERT v572(0x0), v572(0x0)

    Begin block 0x576
    prev=[0x55f], succ=[0x5a2]
    =================================
    0x578: v578 = ADD v564(0x4), v568
    0x57c: v57c = CALLDATALOAD v564(0x4)
    0x57d: v57d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x592: v592 = AND v57d(0xffffffffffffffffffffffffffffffffffffffff), v57c
    0x594: v594(0x20) = CONST 
    0x596: v596 = ADD v594(0x20), v564(0x4)
    0x59e: v59e(0xd5e) = CONST 
    0x5a1: CALLPRIVATE v59e(0xd5e), v592, v561(0x5a2)

    Begin block 0x5a2
    prev=[0x576], succ=[]
    =================================
    0x5a3: STOP 

}

function ownerCancelSiringAuction(uint256)() public {
    Begin block 0x5a4
    prev=[], succ=[0x5ac, 0x5b0]
    =================================
    0x5a5: v5a5 = CALLVALUE 
    0x5a7: v5a7 = ISZERO v5a5
    0x5a8: v5a8(0x5b0) = CONST 
    0x5ab: JUMPI v5a8(0x5b0), v5a7

    Begin block 0x5ac
    prev=[0x5a4], succ=[]
    =================================
    0x5ac: v5ac(0x0) = CONST 
    0x5af: REVERT v5ac(0x0), v5ac(0x0)

    Begin block 0x5b0
    prev=[0x5a4], succ=[0x5c3, 0x5c7]
    =================================
    0x5b2: v5b2(0x5dd) = CONST 
    0x5b5: v5b5(0x4) = CONST 
    0x5b8: v5b8 = CALLDATASIZE 
    0x5b9: v5b9 = SUB v5b8, v5b5(0x4)
    0x5ba: v5ba(0x20) = CONST 
    0x5bd: v5bd = LT v5b9, v5ba(0x20)
    0x5be: v5be = ISZERO v5bd
    0x5bf: v5bf(0x5c7) = CONST 
    0x5c2: JUMPI v5bf(0x5c7), v5be

    Begin block 0x5c3
    prev=[0x5b0], succ=[]
    =================================
    0x5c3: v5c3(0x0) = CONST 
    0x5c6: REVERT v5c3(0x0), v5c3(0x0)

    Begin block 0x5c7
    prev=[0x5b0], succ=[0x5dd]
    =================================
    0x5c9: v5c9 = ADD v5b5(0x4), v5b9
    0x5cd: v5cd = CALLDATALOAD v5b5(0x4)
    0x5cf: v5cf(0x20) = CONST 
    0x5d1: v5d1 = ADD v5cf(0x20), v5b5(0x4)
    0x5d9: v5d9(0xd7b) = CONST 
    0x5dc: CALLPRIVATE v5d9(0xd7b), v5cd, v5b2(0x5dd)

    Begin block 0x5dd
    prev=[0x5c7], succ=[]
    =================================
    0x5de: STOP 

}

function globalAuctionDuration()() public {
    Begin block 0x5df
    prev=[], succ=[0x5e7, 0x5eb]
    =================================
    0x5e0: v5e0 = CALLVALUE 
    0x5e2: v5e2 = ISZERO v5e0
    0x5e3: v5e3(0x5eb) = CONST 
    0x5e6: JUMPI v5e3(0x5eb), v5e2

    Begin block 0x5e7
    prev=[0x5df], succ=[]
    =================================
    0x5e7: v5e7(0x0) = CONST 
    0x5ea: REVERT v5e7(0x0), v5e7(0x0)

    Begin block 0x5eb
    prev=[0x5df], succ=[0xe1c]
    =================================
    0x5ed: v5ed(0x5f4) = CONST 
    0x5f0: v5f0(0xe1c) = CONST 
    0x5f3: JUMP v5f0(0xe1c)

    Begin block 0xe1c
    prev=[0x5eb], succ=[0x5f4]
    =================================
    0xe1d: ve1d(0x6) = CONST 
    0xe1f: ve1f = SLOAD ve1d(0x6)
    0xe21: JUMP v5ed(0x5f4)

    Begin block 0x5f4
    prev=[0xe1c], succ=[]
    =================================
    0x5f5: v5f5(0x40) = CONST 
    0x5f7: v5f7 = MLOAD v5f5(0x40)
    0x5fb: MSTORE v5f7, ve1f
    0x5fc: v5fc(0x20) = CONST 
    0x5fe: v5fe = ADD v5fc(0x20), v5f7
    0x602: v602(0x40) = CONST 
    0x604: v604 = MLOAD v602(0x40)
    0x607: v607 = SUB v5fe, v604
    0x609: RETURN v604, v607

}

function kittyIsWhitelisted(uint256)() public {
    Begin block 0x60a
    prev=[], succ=[0x612, 0x616]
    =================================
    0x60b: v60b = CALLVALUE 
    0x60d: v60d = ISZERO v60b
    0x60e: v60e(0x616) = CONST 
    0x611: JUMPI v60e(0x616), v60d

    Begin block 0x612
    prev=[0x60a], succ=[]
    =================================
    0x612: v612(0x0) = CONST 
    0x615: REVERT v612(0x0), v612(0x0)

    Begin block 0x616
    prev=[0x60a], succ=[0x629, 0x62d]
    =================================
    0x618: v618(0x643) = CONST 
    0x61b: v61b(0x4) = CONST 
    0x61e: v61e = CALLDATASIZE 
    0x61f: v61f = SUB v61e, v61b(0x4)
    0x620: v620(0x20) = CONST 
    0x623: v623 = LT v61f, v620(0x20)
    0x624: v624 = ISZERO v623
    0x625: v625(0x62d) = CONST 
    0x628: JUMPI v625(0x62d), v624

    Begin block 0x629
    prev=[0x616], succ=[]
    =================================
    0x629: v629(0x0) = CONST 
    0x62c: REVERT v629(0x0), v629(0x0)

    Begin block 0x62d
    prev=[0x616], succ=[0xe22]
    =================================
    0x62f: v62f = ADD v61b(0x4), v61f
    0x633: v633 = CALLDATALOAD v61b(0x4)
    0x635: v635(0x20) = CONST 
    0x637: v637 = ADD v635(0x20), v61b(0x4)
    0x63f: v63f(0xe22) = CONST 
    0x642: JUMP v63f(0xe22)

    Begin block 0xe22
    prev=[0x62d], succ=[0x643]
    =================================
    0xe23: ve23(0x2) = CONST 
    0xe25: ve25(0x20) = CONST 
    0xe27: MSTORE ve25(0x20), ve23(0x2)
    0xe29: ve29(0x0) = CONST 
    0xe2b: MSTORE ve29(0x0), v633
    0xe2c: ve2c(0x40) = CONST 
    0xe2e: ve2e(0x0) = CONST 
    0xe30: ve30 = SHA3 ve2e(0x0), ve2c(0x40)
    0xe31: ve31(0x0) = CONST 
    0xe35: ve35 = SLOAD ve30
    0xe37: ve37(0x100) = CONST 
    0xe3a: ve3a(0x1) = EXP ve37(0x100), ve31(0x0)
    0xe3c: ve3c = DIV ve35, ve3a(0x1)
    0xe3d: ve3d(0xff) = CONST 
    0xe3f: ve3f = AND ve3d(0xff), ve3c
    0xe41: JUMP v618(0x643)

    Begin block 0x643
    prev=[0xe22], succ=[]
    =================================
    0x644: v644(0x40) = CONST 
    0x646: v646 = MLOAD v644(0x40)
    0x649: v649 = ISZERO ve3f
    0x64a: v64a = ISZERO v649
    0x64b: v64b = ISZERO v64a
    0x64c: v64c = ISZERO v64b
    0x64e: MSTORE v646, v64c
    0x64f: v64f(0x20) = CONST 
    0x651: v651 = ADD v64f(0x20), v646
    0x655: v655(0x40) = CONST 
    0x657: v657 = MLOAD v655(0x40)
    0x65a: v65a = SUB v651, v657
    0x65c: RETURN v657, v65a

}

function 0x65d(v65darg0, v65darg1, v65darg2) private {
    Begin block 0x65d
    prev=[], succ=[0x665]
    =================================
    0x65e: v65e(0x665) = CONST 
    0x661: v661(0x9ac) = CONST 
    0x664: v664_0 = CALLPRIVATE v661(0x9ac), v65e(0x665)

    Begin block 0x665
    prev=[0x65d], succ=[0x66a, 0x66e]
    =================================
    0x666: v666(0x66e) = CONST 
    0x669: JUMPI v666(0x66e), v664_0

    Begin block 0x66a
    prev=[0x665], succ=[]
    =================================
    0x66a: v66a(0x0) = CONST 
    0x66d: REVERT v66a(0x0), v66a(0x0)

    Begin block 0x66e
    prev=[0x665], succ=[0x713, 0x717]
    =================================
    0x66f: v66f(0x7) = CONST 
    0x671: v671(0x0) = CONST 
    0x674: v674 = SLOAD v66f(0x7)
    0x676: v676(0x100) = CONST 
    0x679: v679(0x1) = EXP v676(0x100), v671(0x0)
    0x67b: v67b = DIV v674, v679(0x1)
    0x67c: v67c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x691: v691 = AND v67c(0xffffffffffffffffffffffffffffffffffffffff), v67b
    0x692: v692(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6a7: v6a7 = AND v692(0xffffffffffffffffffffffffffffffffffffffff), v691
    0x6a8: v6a8(0xa9059cbb) = CONST 
    0x6af: v6af(0x40) = CONST 
    0x6b1: v6b1 = MLOAD v6af(0x40)
    0x6b3: v6b3(0xffffffff) = CONST 
    0x6b8: v6b8(0xa9059cbb) = AND v6b3(0xffffffff), v6a8(0xa9059cbb)
    0x6b9: v6b9(0xe0) = CONST 
    0x6bb: v6bb(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = SHL v6b9(0xe0), v6b8(0xa9059cbb)
    0x6bd: MSTORE v6b1, v6bb(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x6be: v6be(0x4) = CONST 
    0x6c0: v6c0 = ADD v6be(0x4), v6b1
    0x6c3: v6c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6d8: v6d8 = AND v6c3(0xffffffffffffffffffffffffffffffffffffffff), v65darg1
    0x6d9: v6d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6ee: v6ee = AND v6d9(0xffffffffffffffffffffffffffffffffffffffff), v6d8
    0x6f0: MSTORE v6c0, v6ee
    0x6f1: v6f1(0x20) = CONST 
    0x6f3: v6f3 = ADD v6f1(0x20), v6c0
    0x6f6: MSTORE v6f3, v65darg0
    0x6f7: v6f7(0x20) = CONST 
    0x6f9: v6f9 = ADD v6f7(0x20), v6f3
    0x6fe: v6fe(0x0) = CONST 
    0x700: v700(0x40) = CONST 
    0x702: v702 = MLOAD v700(0x40)
    0x705: v705 = SUB v6f9, v702
    0x707: v707(0x0) = CONST 
    0x70b: v70b = EXTCODESIZE v6a7
    0x70c: v70c = ISZERO v70b
    0x70e: v70e = ISZERO v70c
    0x70f: v70f(0x717) = CONST 
    0x712: JUMPI v70f(0x717), v70e

    Begin block 0x713
    prev=[0x66e], succ=[]
    =================================
    0x713: v713(0x0) = CONST 
    0x716: REVERT v713(0x0), v713(0x0)

    Begin block 0x717
    prev=[0x66e], succ=[0x722, 0x72b]
    =================================
    0x719: v719 = GAS 
    0x71a: v71a = CALL v719, v6a7, v707(0x0), v702, v705, v702, v6fe(0x0)
    0x71b: v71b = ISZERO v71a
    0x71d: v71d = ISZERO v71b
    0x71e: v71e(0x72b) = CONST 
    0x721: JUMPI v71e(0x72b), v71d

    Begin block 0x722
    prev=[0x717], succ=[]
    =================================
    0x722: v722 = RETURNDATASIZE 
    0x723: v723(0x0) = CONST 
    0x726: RETURNDATACOPY v723(0x0), v723(0x0), v722
    0x727: v727 = RETURNDATASIZE 
    0x728: v728(0x0) = CONST 
    0x72a: REVERT v728(0x0), v727

    Begin block 0x72b
    prev=[0x717], succ=[]
    =================================
    0x732: RETURNPRIVATE v65darg2

}

function 0x8cb(v8cbarg0) private {
    Begin block 0x8cb
    prev=[], succ=[0x8d3]
    =================================
    0x8cc: v8cc(0x8d3) = CONST 
    0x8cf: v8cf(0x9ac) = CONST 
    0x8d2: v8d2_0 = CALLPRIVATE v8cf(0x9ac), v8cc(0x8d3)

    Begin block 0x8d3
    prev=[0x8cb], succ=[0x8d8, 0x8dc]
    =================================
    0x8d4: v8d4(0x8dc) = CONST 
    0x8d7: JUMPI v8d4(0x8dc), v8d2_0

    Begin block 0x8d8
    prev=[0x8d3], succ=[]
    =================================
    0x8d8: v8d8(0x0) = CONST 
    0x8db: REVERT v8d8(0x0), v8d8(0x0)

    Begin block 0x8dc
    prev=[0x8d3], succ=[0x8fa]
    =================================
    0x8dd: v8dd(0x0) = CONST 
    0x8df: v8df = SELFBALANCE 
    0x8e2: v8e2(0x0) = CONST 
    0x8e4: v8e4(0x8fa) = CONST 
    0x8e7: v8e7(0x3) = CONST 
    0x8e9: v8e9 = SLOAD v8e7(0x3)
    0x8ea: v8ea(0x1) = CONST 
    0x8ec: v8ec = SLOAD v8ea(0x1)
    0x8ed: v8ed(0xe42) = CONST 
    0x8f3: v8f3(0xffffffff) = CONST 
    0x8f8: v8f8(0xe42) = AND v8f3(0xffffffff), v8ed(0xe42)
    0x8f9: v8f9_0 = CALLPRIVATE v8f8(0xe42), v8e9, v8ec, v8e4(0x8fa)

    Begin block 0x8fa
    prev=[0x8dc], succ=[0x905, 0x7e04]
    =================================
    0x8ff: v8ff = GT v8df, v8f9_0
    0x900: v900 = ISZERO v8ff
    0x901: v901(0x7e04) = CONST 
    0x904: JUMPI v901(0x7e04), v900

    Begin block 0x905
    prev=[0x8fa], succ=[0x919]
    =================================
    0x905: v905(0x0) = CONST 
    0x907: v907(0x919) = CONST 
    0x90c: v90c(0xe7c) = CONST 
    0x912: v912(0xffffffff) = CONST 
    0x917: v917(0xe7c) = AND v912(0xffffffff), v90c(0xe7c)
    0x918: v918_0 = CALLPRIVATE v917(0xe7c), v8f9_0, v8df, v907(0x919)

    Begin block 0x919
    prev=[0x905], succ=[0x958, 0x961]
    =================================
    0x91c: v91c = CALLER 
    0x91d: v91d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x932: v932 = AND v91d(0xffffffffffffffffffffffffffffffffffffffff), v91c
    0x933: v933(0x8fc) = CONST 
    0x939: v939 = ISZERO v918_0
    0x93a: v93a = MUL v939, v933(0x8fc)
    0x93c: v93c(0x40) = CONST 
    0x93e: v93e = MLOAD v93c(0x40)
    0x93f: v93f(0x0) = CONST 
    0x941: v941(0x40) = CONST 
    0x943: v943 = MLOAD v941(0x40)
    0x946: v946 = SUB v93e, v943
    0x94b: v94b = CALL v93a, v932, v918_0, v943, v946, v943, v93f(0x0)
    0x951: v951 = ISZERO v94b
    0x953: v953 = ISZERO v951
    0x954: v954(0x961) = CONST 
    0x957: JUMPI v954(0x961), v953

    Begin block 0x958
    prev=[0x919], succ=[]
    =================================
    0x958: v958 = RETURNDATASIZE 
    0x959: v959(0x0) = CONST 
    0x95c: RETURNDATACOPY v959(0x0), v959(0x0), v958
    0x95d: v95d = RETURNDATASIZE 
    0x95e: v95e(0x0) = CONST 
    0x960: REVERT v95e(0x0), v95d

    Begin block 0x961
    prev=[0x919], succ=[0x7eb5]
    =================================
    0x20d2: v20d2(0x7eb5) = CONST 
    0x20f2: JUMP v20d2(0x7eb5)

    Begin block 0x7eb5
    prev=[0x961], succ=[]
    =================================
    0x7eb8: RETURNPRIVATE v8cbarg0

    Begin block 0x7e04
    prev=[0x8fa], succ=[]
    =================================
    0x7e07: RETURNPRIVATE v8cbarg0

}

function 0x9ac(v9acarg0) private {
    Begin block 0x9ac
    prev=[], succ=[]
    =================================
    0x9ad: v9ad(0x0) = CONST 
    0x9b0: v9b0(0x0) = CONST 
    0x9b3: v9b3 = SLOAD v9ad(0x0)
    0x9b5: v9b5(0x100) = CONST 
    0x9b8: v9b8(0x1) = EXP v9b5(0x100), v9b0(0x0)
    0x9ba: v9ba = DIV v9b3, v9b8(0x1)
    0x9bb: v9bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9d0: v9d0 = AND v9bb(0xffffffffffffffffffffffffffffffffffffffff), v9ba
    0x9d1: v9d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e6: v9e6 = AND v9d1(0xffffffffffffffffffffffffffffffffffffffff), v9d0
    0x9e7: v9e7 = CALLER 
    0x9e8: v9e8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9fd: v9fd = AND v9e8(0xffffffffffffffffffffffffffffffffffffffff), v9e7
    0x9fe: v9fe = EQ v9fd, v9e6
    0xa02: RETURNPRIVATE v9acarg0, v9fe

}

function 0xa51(va51arg0, va51arg1) private {
    Begin block 0xa51
    prev=[], succ=[0xa7e, 0xaeb]
    =================================
    0xa52: va52(0x1) = CONST 
    0xa54: va54(0x0) = ISZERO va52(0x1)
    0xa55: va55(0x1) = ISZERO va54(0x0)
    0xa56: va56(0x2) = CONST 
    0xa58: va58(0x0) = CONST 
    0xa5c: MSTORE va58(0x0), va51arg0
    0xa5d: va5d(0x20) = CONST 
    0xa5f: va5f(0x20) = ADD va5d(0x20), va58(0x0)
    0xa62: MSTORE va5f(0x20), va56(0x2)
    0xa63: va63(0x20) = CONST 
    0xa65: va65(0x40) = ADD va63(0x20), va5f(0x20)
    0xa66: va66(0x0) = CONST 
    0xa68: va68 = SHA3 va66(0x0), va65(0x40)
    0xa69: va69(0x0) = CONST 
    0xa6c: va6c = SLOAD va68
    0xa6e: va6e(0x100) = CONST 
    0xa71: va71(0x1) = EXP va6e(0x100), va69(0x0)
    0xa73: va73 = DIV va6c, va71(0x1)
    0xa74: va74(0xff) = CONST 
    0xa76: va76 = AND va74(0xff), va73
    0xa77: va77 = ISZERO va76
    0xa78: va78 = ISZERO va77
    0xa79: va79 = EQ va78, va55(0x1)
    0xa7a: va7a(0xaeb) = CONST 
    0xa7d: JUMPI va7a(0xaeb), va79

    Begin block 0xa7e
    prev=[0xa51], succ=[]
    =================================
    0xa7e: va7e(0x40) = CONST 
    0xa80: va80 = MLOAD va7e(0x40)
    0xa81: va81(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xaa3: MSTORE va80, va81(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xaa4: vaa4(0x4) = CONST 
    0xaa6: vaa6 = ADD vaa4(0x4), va80
    0xaa9: vaa9(0x20) = CONST 
    0xaab: vaab = ADD vaa9(0x20), vaa6
    0xaae: vaae = SUB vaab, vaa6
    0xab0: MSTORE vaa6, vaae
    0xab1: vab1(0x18) = CONST 
    0xab4: MSTORE vaab, vab1(0x18)
    0xab5: vab5(0x20) = CONST 
    0xab7: vab7 = ADD vab5(0x20), vaab
    0xab9: vab9(0x6b69747479206973206e6f742077686974656c69737465640000000000000000) = CONST 
    0xadb: MSTORE vab7, vab9(0x6b69747479206973206e6f742077686974656c69737465640000000000000000)
    0xadd: vadd(0x20) = CONST 
    0xadf: vadf = ADD vadd(0x20), vab7
    0xae3: vae3(0x40) = CONST 
    0xae5: vae5 = MLOAD vae3(0x40)
    0xae8: vae8 = SUB vadf, vae5
    0xaea: REVERT vae5, vae8

    Begin block 0xaeb
    prev=[0xa51], succ=[0xb8b, 0xb8f]
    =================================
    0xaec: vaec(0x7) = CONST 
    0xaee: vaee(0x0) = CONST 
    0xaf1: vaf1 = SLOAD vaec(0x7)
    0xaf3: vaf3(0x100) = CONST 
    0xaf6: vaf6(0x1) = EXP vaf3(0x100), vaee(0x0)
    0xaf8: vaf8 = DIV vaf1, vaf6(0x1)
    0xaf9: vaf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0e: vb0e = AND vaf9(0xffffffffffffffffffffffffffffffffffffffff), vaf8
    0xb0f: vb0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb24: vb24 = AND vb0f(0xffffffffffffffffffffffffffffffffffffffff), vb0e
    0xb25: vb25(0x4ad8c938) = CONST 
    0xb2b: vb2b(0x4) = CONST 
    0xb2d: vb2d(0x0) = CONST 
    0xb31: MSTORE vb2d(0x0), va51arg0
    0xb32: vb32(0x20) = CONST 
    0xb34: vb34(0x20) = ADD vb32(0x20), vb2d(0x0)
    0xb37: MSTORE vb34(0x20), vb2b(0x4)
    0xb38: vb38(0x20) = CONST 
    0xb3a: vb3a(0x40) = ADD vb38(0x20), vb34(0x20)
    0xb3b: vb3b(0x0) = CONST 
    0xb3d: vb3d = SHA3 vb3b(0x0), vb3a(0x40)
    0xb3e: vb3e = SLOAD vb3d
    0xb3f: vb3f(0x5) = CONST 
    0xb41: vb41 = SLOAD vb3f(0x5)
    0xb42: vb42(0x6) = CONST 
    0xb44: vb44 = SLOAD vb42(0x6)
    0xb45: vb45(0x40) = CONST 
    0xb47: vb47 = MLOAD vb45(0x40)
    0xb49: vb49(0xffffffff) = CONST 
    0xb4e: vb4e(0x4ad8c938) = AND vb49(0xffffffff), vb25(0x4ad8c938)
    0xb4f: vb4f(0xe0) = CONST 
    0xb51: vb51(0x4ad8c93800000000000000000000000000000000000000000000000000000000) = SHL vb4f(0xe0), vb4e(0x4ad8c938)
    0xb53: MSTORE vb47, vb51(0x4ad8c93800000000000000000000000000000000000000000000000000000000)
    0xb54: vb54(0x4) = CONST 
    0xb56: vb56 = ADD vb54(0x4), vb47
    0xb5a: MSTORE vb56, va51arg0
    0xb5b: vb5b(0x20) = CONST 
    0xb5d: vb5d = ADD vb5b(0x20), vb56
    0xb60: MSTORE vb5d, vb3e
    0xb61: vb61(0x20) = CONST 
    0xb63: vb63 = ADD vb61(0x20), vb5d
    0xb66: MSTORE vb63, vb41
    0xb67: vb67(0x20) = CONST 
    0xb69: vb69 = ADD vb67(0x20), vb63
    0xb6c: MSTORE vb69, vb44
    0xb6d: vb6d(0x20) = CONST 
    0xb6f: vb6f = ADD vb6d(0x20), vb69
    0xb76: vb76(0x0) = CONST 
    0xb78: vb78(0x40) = CONST 
    0xb7a: vb7a = MLOAD vb78(0x40)
    0xb7d: vb7d = SUB vb6f, vb7a
    0xb7f: vb7f(0x0) = CONST 
    0xb83: vb83 = EXTCODESIZE vb24
    0xb84: vb84 = ISZERO vb83
    0xb86: vb86 = ISZERO vb84
    0xb87: vb87(0xb8f) = CONST 
    0xb8a: JUMPI vb87(0xb8f), vb86

    Begin block 0xb8b
    prev=[0xaeb], succ=[]
    =================================
    0xb8b: vb8b(0x0) = CONST 
    0xb8e: REVERT vb8b(0x0), vb8b(0x0)

    Begin block 0xb8f
    prev=[0xaeb], succ=[0xb9a, 0xba3]
    =================================
    0xb91: vb91 = GAS 
    0xb92: vb92 = CALL vb91, vb24, vb7f(0x0), vb7a, vb7d, vb7a, vb76(0x0)
    0xb93: vb93 = ISZERO vb92
    0xb95: vb95 = ISZERO vb93
    0xb96: vb96(0xba3) = CONST 
    0xb99: JUMPI vb96(0xba3), vb95

    Begin block 0xb9a
    prev=[0xb8f], succ=[]
    =================================
    0xb9a: vb9a = RETURNDATASIZE 
    0xb9b: vb9b(0x0) = CONST 
    0xb9e: RETURNDATACOPY vb9b(0x0), vb9b(0x0), vb9a
    0xb9f: vb9f = RETURNDATASIZE 
    0xba0: vba0(0x0) = CONST 
    0xba2: REVERT vba0(0x0), vb9f

    Begin block 0xba3
    prev=[0xb8f], succ=[0xbb6, 0x7e27]
    =================================
    0xba8: vba8(0x0) = CONST 
    0xbaa: vbaa = SELFBALANCE 
    0xbad: vbad(0x1) = CONST 
    0xbaf: vbaf = SLOAD vbad(0x1)
    0xbb1: vbb1 = LT vbaa, vbaf
    0xbb2: vbb2(0x7e27) = CONST 
    0xbb5: JUMPI vbb2(0x7e27), vbb1

    Begin block 0xbb6
    prev=[0xba3], succ=[0xbf4, 0xbfd]
    =================================
    0xbb6: vbb6 = CALLER 
    0xbb7: vbb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcc: vbcc = AND vbb7(0xffffffffffffffffffffffffffffffffffffffff), vbb6
    0xbcd: vbcd(0x8fc) = CONST 
    0xbd0: vbd0(0x1) = CONST 
    0xbd2: vbd2 = SLOAD vbd0(0x1)
    0xbd5: vbd5 = ISZERO vbd2
    0xbd6: vbd6 = MUL vbd5, vbcd(0x8fc)
    0xbd8: vbd8(0x40) = CONST 
    0xbda: vbda = MLOAD vbd8(0x40)
    0xbdb: vbdb(0x0) = CONST 
    0xbdd: vbdd(0x40) = CONST 
    0xbdf: vbdf = MLOAD vbdd(0x40)
    0xbe2: vbe2 = SUB vbda, vbdf
    0xbe7: vbe7 = CALL vbd6, vbcc, vbd2, vbdf, vbe2, vbdf, vbdb(0x0)
    0xbed: vbed = ISZERO vbe7
    0xbef: vbef = ISZERO vbed
    0xbf0: vbf0(0xbfd) = CONST 
    0xbf3: JUMPI vbf0(0xbfd), vbef

    Begin block 0xbf4
    prev=[0xbb6], succ=[]
    =================================
    0xbf4: vbf4 = RETURNDATASIZE 
    0xbf5: vbf5(0x0) = CONST 
    0xbf8: RETURNDATACOPY vbf5(0x0), vbf5(0x0), vbf4
    0xbf9: vbf9 = RETURNDATASIZE 
    0xbfa: vbfa(0x0) = CONST 
    0xbfc: REVERT vbfa(0x0), vbf9

    Begin block 0xbfd
    prev=[0xbb6], succ=[0x7ed8]
    =================================
    0x2ad2: v2ad2(0x7ed8) = CONST 
    0x2af2: JUMP v2ad2(0x7ed8)

    Begin block 0x7ed8
    prev=[0xbfd], succ=[]
    =================================
    0x7edb: RETURNPRIVATE va51arg1

    Begin block 0x7e27
    prev=[0xba3], succ=[]
    =================================
    0x7e2a: RETURNPRIVATE va51arg1

}

function 0xc03(vc03arg0) private {
    Begin block 0xc03
    prev=[], succ=[0xc0b]
    =================================
    0xc04: vc04(0xc0b) = CONST 
    0xc07: vc07(0x9ac) = CONST 
    0xc0a: vc0a_0 = CALLPRIVATE vc07(0x9ac), vc04(0xc0b)

    Begin block 0xc0b
    prev=[0xc03], succ=[0xc10, 0xc14]
    =================================
    0xc0c: vc0c(0xc14) = CONST 
    0xc0f: JUMPI vc0c(0xc14), vc0a_0

    Begin block 0xc10
    prev=[0xc0b], succ=[]
    =================================
    0xc10: vc10(0x0) = CONST 
    0xc13: REVERT vc10(0x0), vc10(0x0)

    Begin block 0xc14
    prev=[0xc0b], succ=[0xc51, 0xc5a]
    =================================
    0xc15: vc15 = CALLER 
    0xc16: vc16(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc2b: vc2b = AND vc16(0xffffffffffffffffffffffffffffffffffffffff), vc15
    0xc2c: vc2c(0x8fc) = CONST 
    0xc2f: vc2f = SELFBALANCE 
    0xc32: vc32 = ISZERO vc2f
    0xc33: vc33 = MUL vc32, vc2c(0x8fc)
    0xc35: vc35(0x40) = CONST 
    0xc37: vc37 = MLOAD vc35(0x40)
    0xc38: vc38(0x0) = CONST 
    0xc3a: vc3a(0x40) = CONST 
    0xc3c: vc3c = MLOAD vc3a(0x40)
    0xc3f: vc3f = SUB vc37, vc3c
    0xc44: vc44 = CALL vc33, vc2b, vc2f, vc3c, vc3f, vc3c, vc38(0x0)
    0xc4a: vc4a = ISZERO vc44
    0xc4c: vc4c = ISZERO vc4a
    0xc4d: vc4d(0xc5a) = CONST 
    0xc50: JUMPI vc4d(0xc5a), vc4c

    Begin block 0xc51
    prev=[0xc14], succ=[]
    =================================
    0xc51: vc51 = RETURNDATASIZE 
    0xc52: vc52(0x0) = CONST 
    0xc55: RETURNDATACOPY vc52(0x0), vc52(0x0), vc51
    0xc56: vc56 = RETURNDATASIZE 
    0xc57: vc57(0x0) = CONST 
    0xc59: REVERT vc57(0x0), vc56

    Begin block 0xc5a
    prev=[0xc14], succ=[]
    =================================
    0xc5c: RETURNPRIVATE vc03arg0

}

function 0xc5d(vc5darg0, vc5darg1, vc5darg2) private {
    Begin block 0xc5d
    prev=[], succ=[0xc65]
    =================================
    0xc5e: vc5e(0xc65) = CONST 
    0xc61: vc61(0x9ac) = CONST 
    0xc64: vc64_0 = CALLPRIVATE vc61(0x9ac), vc5e(0xc65)

    Begin block 0xc65
    prev=[0xc5d], succ=[0xc6a, 0xc6e]
    =================================
    0xc66: vc66(0xc6e) = CONST 
    0xc69: JUMPI vc66(0xc6e), vc64_0

    Begin block 0xc6a
    prev=[0xc65], succ=[]
    =================================
    0xc6a: vc6a(0x0) = CONST 
    0xc6d: REVERT vc6a(0x0), vc6a(0x0)

    Begin block 0xc6e
    prev=[0xc65], succ=[0xc9b, 0xceb]
    =================================
    0xc70: vc70 = ISZERO vc5darg0
    0xc71: vc71 = ISZERO vc70
    0xc72: vc72(0x2) = CONST 
    0xc74: vc74(0x0) = CONST 
    0xc78: MSTORE vc74(0x0), vc5darg1
    0xc79: vc79(0x20) = CONST 
    0xc7b: vc7b(0x20) = ADD vc79(0x20), vc74(0x0)
    0xc7e: MSTORE vc7b(0x20), vc72(0x2)
    0xc7f: vc7f(0x20) = CONST 
    0xc81: vc81(0x40) = ADD vc7f(0x20), vc7b(0x20)
    0xc82: vc82(0x0) = CONST 
    0xc84: vc84 = SHA3 vc82(0x0), vc81(0x40)
    0xc85: vc85(0x0) = CONST 
    0xc88: vc88 = SLOAD vc84
    0xc8a: vc8a(0x100) = CONST 
    0xc8d: vc8d(0x1) = EXP vc8a(0x100), vc85(0x0)
    0xc8f: vc8f = DIV vc88, vc8d(0x1)
    0xc90: vc90(0xff) = CONST 
    0xc92: vc92 = AND vc90(0xff), vc8f
    0xc93: vc93 = ISZERO vc92
    0xc94: vc94 = ISZERO vc93
    0xc95: vc95 = EQ vc94, vc71
    0xc96: vc96 = ISZERO vc95
    0xc97: vc97(0xceb) = CONST 
    0xc9a: JUMPI vc97(0xceb), vc96

    Begin block 0xc9b
    prev=[0xc6e], succ=[]
    =================================
    0xc9b: vc9b(0x40) = CONST 
    0xc9d: vc9d = MLOAD vc9b(0x40)
    0xc9e: vc9e(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xcc0: MSTORE vc9d, vc9e(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xcc1: vcc1(0x4) = CONST 
    0xcc3: vcc3 = ADD vcc1(0x4), vc9d
    0xcc6: vcc6(0x20) = CONST 
    0xcc8: vcc8 = ADD vcc6(0x20), vcc3
    0xccb: vccb = SUB vcc8, vcc3
    0xccd: MSTORE vcc3, vccb
    0xcce: vcce(0x35) = CONST 
    0xcd1: MSTORE vcc8, vcce(0x35)
    0xcd2: vcd2(0x20) = CONST 
    0xcd4: vcd4 = ADD vcd2(0x20), vcc8
    0xcd6: vcd6(0xff1) = CONST 
    0xcd9: vcd9(0x35) = CONST 
    0xcdc: CODECOPY vcd4, vcd6(0xff1), vcd9(0x35)
    0xcdd: vcdd(0x40) = CONST 
    0xcdf: vcdf = ADD vcdd(0x40), vcd4
    0xce3: vce3(0x40) = CONST 
    0xce5: vce5 = MLOAD vce3(0x40)
    0xce8: vce8 = SUB vcdf, vce5
    0xcea: REVERT vce5, vce8

    Begin block 0xceb
    prev=[0xc6e], succ=[0xd1d, 0xd3d]
    =================================
    0xced: vced(0x2) = CONST 
    0xcef: vcef(0x0) = CONST 
    0xcf3: MSTORE vcef(0x0), vc5darg1
    0xcf4: vcf4(0x20) = CONST 
    0xcf6: vcf6(0x20) = ADD vcf4(0x20), vcef(0x0)
    0xcf9: MSTORE vcf6(0x20), vced(0x2)
    0xcfa: vcfa(0x20) = CONST 
    0xcfc: vcfc(0x40) = ADD vcfa(0x20), vcf6(0x20)
    0xcfd: vcfd(0x0) = CONST 
    0xcff: vcff = SHA3 vcfd(0x0), vcfc(0x40)
    0xd00: vd00(0x0) = CONST 
    0xd02: vd02(0x100) = CONST 
    0xd05: vd05(0x1) = EXP vd02(0x100), vd00(0x0)
    0xd07: vd07 = SLOAD vcff
    0xd09: vd09(0xff) = CONST 
    0xd0b: vd0b(0xff) = MUL vd09(0xff), vd05(0x1)
    0xd0c: vd0c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vd0b(0xff)
    0xd0d: vd0d = AND vd0c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vd07
    0xd10: vd10 = ISZERO vc5darg0
    0xd11: vd11 = ISZERO vd10
    0xd12: vd12 = MUL vd11, vd05(0x1)
    0xd13: vd13 = OR vd12, vd0d
    0xd15: SSTORE vcff, vd13
    0xd18: vd18 = ISZERO vc5darg0
    0xd19: vd19(0xd3d) = CONST 
    0xd1c: JUMPI vd19(0xd3d), vd18

    Begin block 0xd1d
    prev=[0xceb], succ=[0xd32]
    =================================
    0xd1d: vd1d(0xd32) = CONST 
    0xd20: vd20(0x1) = CONST 
    0xd22: vd22(0x3) = CONST 
    0xd24: vd24 = SLOAD vd22(0x3)
    0xd25: vd25(0xe9c) = CONST 
    0xd2b: vd2b(0xffffffff) = CONST 
    0xd30: vd30(0xe9c) = AND vd2b(0xffffffff), vd25(0xe9c)
    0xd31: vd31_0 = CALLPRIVATE vd30(0xe9c), vd20(0x1), vd24, vd1d(0xd32)

    Begin block 0xd32
    prev=[0xd1d], succ=[0x7e4a]
    =================================
    0xd33: vd33(0x3) = CONST 
    0xd37: SSTORE vd33(0x3), vd31_0
    0xd39: vd39(0x7e4a) = CONST 
    0xd3c: JUMP vd39(0x7e4a)

    Begin block 0x7e4a
    prev=[0xd32], succ=[]
    =================================
    0x7e4d: RETURNPRIVATE vc5darg2

    Begin block 0xd3d
    prev=[0xceb], succ=[0xd53]
    =================================
    0xd3e: vd3e(0xd53) = CONST 
    0xd41: vd41(0x1) = CONST 
    0xd43: vd43(0x3) = CONST 
    0xd45: vd45 = SLOAD vd43(0x3)
    0xd46: vd46(0xe7c) = CONST 
    0xd4c: vd4c(0xffffffff) = CONST 
    0xd51: vd51(0xe7c) = AND vd4c(0xffffffff), vd46(0xe7c)
    0xd52: vd52_0 = CALLPRIVATE vd51(0xe7c), vd41(0x1), vd45, vd3e(0xd53)

    Begin block 0xd53
    prev=[0xd3d], succ=[0x7e92]
    =================================
    0xd54: vd54(0x3) = CONST 
    0xd58: SSTORE vd54(0x3), vd52_0
    0x34d2: v34d2(0x7e92) = CONST 
    0x34f2: JUMP v34d2(0x7e92)

    Begin block 0x7e92
    prev=[0xd53], succ=[]
    =================================
    0x7e95: RETURNPRIVATE vc5darg2

}

function 0xd5e(vd5earg0, vd5earg1) private {
    Begin block 0xd5e
    prev=[], succ=[0xd66]
    =================================
    0xd5f: vd5f(0xd66) = CONST 
    0xd62: vd62(0x9ac) = CONST 
    0xd65: vd65_0 = CALLPRIVATE vd62(0x9ac), vd5f(0xd66)

    Begin block 0xd66
    prev=[0xd5e], succ=[0xd6b, 0xd6f]
    =================================
    0xd67: vd67(0xd6f) = CONST 
    0xd6a: JUMPI vd67(0xd6f), vd65_0

    Begin block 0xd6b
    prev=[0xd66], succ=[]
    =================================
    0xd6b: vd6b(0x0) = CONST 
    0xd6e: REVERT vd6b(0x0), vd6b(0x0)

    Begin block 0xd6f
    prev=[0xd66], succ=[0xebb]
    =================================
    0xd70: vd70(0xd78) = CONST 
    0xd74: vd74(0xebb) = CONST 
    0xd77: JUMP vd74(0xebb)

    Begin block 0xebb
    prev=[0xd6f], succ=[0xef1, 0xef5]
    =================================
    0xebc: vebc(0x0) = CONST 
    0xebe: vebe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed3: ved3(0x0) = AND vebe(0xffffffffffffffffffffffffffffffffffffffff), vebc(0x0)
    0xed5: ved5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeea: veea = AND ved5(0xffffffffffffffffffffffffffffffffffffffff), vd5earg0
    0xeeb: veeb = EQ veea, ved3(0x0)
    0xeec: veec = ISZERO veeb
    0xeed: veed(0xef5) = CONST 
    0xef0: JUMPI veed(0xef5), veec

    Begin block 0xef1
    prev=[0xebb], succ=[]
    =================================
    0xef1: vef1(0x0) = CONST 
    0xef4: REVERT vef1(0x0), vef1(0x0)

    Begin block 0xef5
    prev=[0xebb], succ=[0xd78]
    =================================
    0xef6: vef6(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xf17: vf17(0x0) = CONST 
    0xf1b: vf1b = SLOAD vf17(0x0)
    0xf1d: vf1d(0x100) = CONST 
    0xf20: vf20(0x1) = EXP vf1d(0x100), vf17(0x0)
    0xf22: vf22 = DIV vf1b, vf20(0x1)
    0xf23: vf23(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf38: vf38 = AND vf23(0xffffffffffffffffffffffffffffffffffffffff), vf22
    0xf3a: vf3a(0x40) = CONST 
    0xf3c: vf3c = MLOAD vf3a(0x40)
    0xf3f: vf3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf54: vf54 = AND vf3f(0xffffffffffffffffffffffffffffffffffffffff), vf38
    0xf55: vf55(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf6a: vf6a = AND vf55(0xffffffffffffffffffffffffffffffffffffffff), vf54
    0xf6c: MSTORE vf3c, vf6a
    0xf6d: vf6d(0x20) = CONST 
    0xf6f: vf6f = ADD vf6d(0x20), vf3c
    0xf71: vf71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf86: vf86 = AND vf71(0xffffffffffffffffffffffffffffffffffffffff), vd5earg0
    0xf87: vf87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf9c: vf9c = AND vf87(0xffffffffffffffffffffffffffffffffffffffff), vf86
    0xf9e: MSTORE vf6f, vf9c
    0xf9f: vf9f(0x20) = CONST 
    0xfa1: vfa1 = ADD vf9f(0x20), vf6f
    0xfa6: vfa6(0x40) = CONST 
    0xfa8: vfa8 = MLOAD vfa6(0x40)
    0xfab: vfab = SUB vfa1, vfa8
    0xfad: LOG1 vfa8, vfab, vef6(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0)
    0xfaf: vfaf(0x0) = CONST 
    0xfb2: vfb2(0x100) = CONST 
    0xfb5: vfb5(0x1) = EXP vfb2(0x100), vfaf(0x0)
    0xfb7: vfb7 = SLOAD vfaf(0x0)
    0xfb9: vfb9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfce: vfce(0xffffffffffffffffffffffffffffffffffffffff) = MUL vfb9(0xffffffffffffffffffffffffffffffffffffffff), vfb5(0x1)
    0xfcf: vfcf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vfce(0xffffffffffffffffffffffffffffffffffffffff)
    0xfd0: vfd0 = AND vfcf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vfb7
    0xfd3: vfd3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe8: vfe8 = AND vfd3(0xffffffffffffffffffffffffffffffffffffffff), vd5earg0
    0xfe9: vfe9 = MUL vfe8, vfb5(0x1)
    0xfea: vfea = OR vfe9, vfd0
    0xfec: SSTORE vfaf(0x0), vfea
    0xfef: JUMP vd70(0xd78)

    Begin block 0xd78
    prev=[0xef5], succ=[]
    =================================
    0xd7a: RETURNPRIVATE vd5earg1

}

function 0xd7b(vd7barg0, vd7barg1) private {
    Begin block 0xd7b
    prev=[], succ=[0xd83]
    =================================
    0xd7c: vd7c(0xd83) = CONST 
    0xd7f: vd7f(0x9ac) = CONST 
    0xd82: vd82_0 = CALLPRIVATE vd7f(0x9ac), vd7c(0xd83)

    Begin block 0xd83
    prev=[0xd7b], succ=[0xd88, 0xd8c]
    =================================
    0xd84: vd84(0xd8c) = CONST 
    0xd87: JUMPI vd84(0xd8c), vd82_0

    Begin block 0xd88
    prev=[0xd83], succ=[]
    =================================
    0xd88: vd88(0x0) = CONST 
    0xd8b: REVERT vd88(0x0), vd88(0x0)

    Begin block 0xd8c
    prev=[0xd83], succ=[0xdfd, 0xe01]
    =================================
    0xd8d: vd8d(0x8) = CONST 
    0xd8f: vd8f(0x0) = CONST 
    0xd92: vd92 = SLOAD vd8d(0x8)
    0xd94: vd94(0x100) = CONST 
    0xd97: vd97(0x1) = EXP vd94(0x100), vd8f(0x0)
    0xd99: vd99 = DIV vd92, vd97(0x1)
    0xd9a: vd9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdaf: vdaf = AND vd9a(0xffffffffffffffffffffffffffffffffffffffff), vd99
    0xdb0: vdb0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc5: vdc5 = AND vdb0(0xffffffffffffffffffffffffffffffffffffffff), vdaf
    0xdc6: vdc6(0x96b5a755) = CONST 
    0xdcc: vdcc(0x40) = CONST 
    0xdce: vdce = MLOAD vdcc(0x40)
    0xdd0: vdd0(0xffffffff) = CONST 
    0xdd5: vdd5(0x96b5a755) = AND vdd0(0xffffffff), vdc6(0x96b5a755)
    0xdd6: vdd6(0xe0) = CONST 
    0xdd8: vdd8(0x96b5a75500000000000000000000000000000000000000000000000000000000) = SHL vdd6(0xe0), vdd5(0x96b5a755)
    0xdda: MSTORE vdce, vdd8(0x96b5a75500000000000000000000000000000000000000000000000000000000)
    0xddb: vddb(0x4) = CONST 
    0xddd: vddd = ADD vddb(0x4), vdce
    0xde1: MSTORE vddd, vd7barg0
    0xde2: vde2(0x20) = CONST 
    0xde4: vde4 = ADD vde2(0x20), vddd
    0xde8: vde8(0x0) = CONST 
    0xdea: vdea(0x40) = CONST 
    0xdec: vdec = MLOAD vdea(0x40)
    0xdef: vdef = SUB vde4, vdec
    0xdf1: vdf1(0x0) = CONST 
    0xdf5: vdf5 = EXTCODESIZE vdc5
    0xdf6: vdf6 = ISZERO vdf5
    0xdf8: vdf8 = ISZERO vdf6
    0xdf9: vdf9(0xe01) = CONST 
    0xdfc: JUMPI vdf9(0xe01), vdf8

    Begin block 0xdfd
    prev=[0xd8c], succ=[]
    =================================
    0xdfd: vdfd(0x0) = CONST 
    0xe00: REVERT vdfd(0x0), vdfd(0x0)

    Begin block 0xe01
    prev=[0xd8c], succ=[0xe0c, 0xe15]
    =================================
    0xe03: ve03 = GAS 
    0xe04: ve04 = CALL ve03, vdc5, vdf1(0x0), vdec, vdef, vdec, vde8(0x0)
    0xe05: ve05 = ISZERO ve04
    0xe07: ve07 = ISZERO ve05
    0xe08: ve08(0xe15) = CONST 
    0xe0b: JUMPI ve08(0xe15), ve07

    Begin block 0xe0c
    prev=[0xe01], succ=[]
    =================================
    0xe0c: ve0c = RETURNDATASIZE 
    0xe0d: ve0d(0x0) = CONST 
    0xe10: RETURNDATACOPY ve0d(0x0), ve0d(0x0), ve0c
    0xe11: ve11 = RETURNDATASIZE 
    0xe12: ve12(0x0) = CONST 
    0xe14: REVERT ve12(0x0), ve11

    Begin block 0xe15
    prev=[0xe01], succ=[]
    =================================
    0xe1b: RETURNPRIVATE vd7barg1

}

function 0xe42(ve42arg0, ve42arg1, ve42arg2) private {
    Begin block 0xe42
    prev=[], succ=[0xe4d, 0xe55]
    =================================
    0xe43: ve43(0x0) = CONST 
    0xe47: ve47 = EQ ve42arg1, ve43(0x0)
    0xe48: ve48 = ISZERO ve47
    0xe49: ve49(0xe55) = CONST 
    0xe4c: JUMPI ve49(0xe55), ve48

    Begin block 0xe4d
    prev=[0xe42], succ=[0x7e6d]
    =================================
    0xe4d: ve4d(0x0) = CONST 
    0xe51: ve51(0x7e6d) = CONST 
    0xe54: JUMP ve51(0x7e6d)

    Begin block 0x7e6d
    prev=[0xe4d], succ=[]
    =================================
    0x7e72: RETURNPRIVATE ve42arg2, ve4d(0x0)

    Begin block 0xe55
    prev=[0xe42], succ=[0xe65, 0xe66]
    =================================
    0xe56: ve56(0x0) = CONST 
    0xe5a: ve5a = MUL ve42arg1, ve42arg0
    0xe61: ve61(0xe66) = CONST 
    0xe64: JUMPI ve61(0xe66), ve42arg1

    Begin block 0xe65
    prev=[0xe55], succ=[]
    =================================
    0xe65: THROW 

    Begin block 0xe66
    prev=[0xe55], succ=[0xe6d, 0xe71]
    =================================
    0xe67: ve67 = DIV ve5a, ve42arg1
    0xe68: ve68 = EQ ve67, ve42arg0
    0xe69: ve69(0xe71) = CONST 
    0xe6c: JUMPI ve69(0xe71), ve68

    Begin block 0xe6d
    prev=[0xe66], succ=[]
    =================================
    0xe6d: ve6d(0x0) = CONST 
    0xe70: REVERT ve6d(0x0), ve6d(0x0)

    Begin block 0xe71
    prev=[0xe66], succ=[0x7efb]
    =================================
    0x3ed2: v3ed2(0x7efb) = CONST 
    0x3ef2: JUMP v3ed2(0x7efb)

    Begin block 0x7efb
    prev=[0xe71], succ=[]
    =================================
    0x7f00: RETURNPRIVATE ve42arg2, ve5a

}

function 0xe7c(ve7carg0, ve7carg1, ve7carg2) private {
    Begin block 0xe7c
    prev=[], succ=[0xe87, 0xe8b]
    =================================
    0xe7d: ve7d(0x0) = CONST 
    0xe81: ve81 = GT ve7carg0, ve7carg1
    0xe82: ve82 = ISZERO ve81
    0xe83: ve83(0xe8b) = CONST 
    0xe86: JUMPI ve83(0xe8b), ve82

    Begin block 0xe87
    prev=[0xe7c], succ=[]
    =================================
    0xe87: ve87(0x0) = CONST 
    0xe8a: REVERT ve87(0x0), ve87(0x0)

    Begin block 0xe8b
    prev=[0xe7c], succ=[]
    =================================
    0xe8c: ve8c(0x0) = CONST 
    0xe90: ve90 = SUB ve7carg1, ve7carg0
    0xe9b: RETURNPRIVATE ve7carg2, ve90

}

function 0xe9c(ve9carg0, ve9carg1, ve9carg2) private {
    Begin block 0xe9c
    prev=[], succ=[0xead, 0xeb1]
    =================================
    0xe9d: ve9d(0x0) = CONST 
    0xea2: vea2 = ADD ve9carg1, ve9carg0
    0xea7: vea7 = LT vea2, ve9carg1
    0xea8: vea8 = ISZERO vea7
    0xea9: vea9(0xeb1) = CONST 
    0xeac: JUMPI vea9(0xeb1), vea8

    Begin block 0xead
    prev=[0xe9c], succ=[]
    =================================
    0xead: vead(0x0) = CONST 
    0xeb0: REVERT vead(0x0), vead(0x0)

    Begin block 0xeb1
    prev=[0xe9c], succ=[]
    =================================
    0xeba: RETURNPRIVATE ve9carg2, vea2

}

