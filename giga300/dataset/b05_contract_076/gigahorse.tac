// ---- Gigahorse recovered facts ----
// Contract: b05_contract_076
// Public functions (24):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   blacklist(address)  [0xf9f92be4]
//   burn(uint256)  [0x42966c68]
//   burnFrom(uint256,address)  [0x8a56f3ee]
//   buyToken(address,uint256)  [0x68f8fc10]
//   decimals()  [0x313ce567]
//   distributionFinished()  [0xc108d542]
//   fallback()  [0x00000000]
//   finishDistribution()  [0x9b1cbccc]
//   getTokenBalance(address,address)  [0xc489744b]
//   name()  [0x6fdde03]
//   symbol()  [0x95d89b41]
//   tokenPerETH()  [0xd207b7aa]
//   totalDistributed()  [0xefca2eed]
//   totalRemaining()  [0xd8a54360]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   valueToGive()  [0xcbcb2e23]
//   withdraw()  [0x3ccfd60b]
//   withdrawAltcoinTokens(address)  [0x2195845f]
// Storage (10 entries):
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xa_0_0]
// Access-guarded functions (7):
//   burn(uint256) guarded by 0x2
//   burn(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   burnFrom(uint256,address) guarded by stor0x1_0_19 [owner/access-guarded]
//   fallback() guarded by 0x4
//   finishDistribution() guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x2
//   transferFrom(address,address,uint256) guarded by 0x3
//   withdrawAltcoinTokens(address) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x44620]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x35620: v35620(0x44620) = CONST 
    0x35640: JUMPI v35620(0x44620), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x45020]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x36020: v36020(0x45020) = CONST 
    0x36040: JUMPI v36020(0x45020), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x45a20]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x36a20: v36a20(0x45a20) = CONST 
    0x36a40: JUMPI v36a20(0x45a20), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x46420]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x37420: v37420(0x46420) = CONST 
    0x37440: JUMPI v37420(0x46420), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x46e20]
    =================================
    0x58: v58(0x2195845f) = CONST 
    0x5d: v5d = EQ v58(0x2195845f), v35
    0x37e20: v37e20(0x46e20) = CONST 
    0x37e40: JUMPI v37e20(0x46e20), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x47820]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0x38820: v38820(0x47820) = CONST 
    0x38840: JUMPI v38820(0x47820), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x48220]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x39220: v39220(0x48220) = CONST 
    0x39240: JUMPI v39220(0x48220), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x48c20]
    =================================
    0x79: v79(0x3ccfd60b) = CONST 
    0x7e: v7e = EQ v79(0x3ccfd60b), v35
    0x39c20: v39c20(0x48c20) = CONST 
    0x39c40: JUMPI v39c20(0x48c20), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x49620]
    =================================
    0x84: v84(0x42966c68) = CONST 
    0x89: v89 = EQ v84(0x42966c68), v35
    0x3a620: v3a620(0x49620) = CONST 
    0x3a640: JUMPI v3a620(0x49620), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x4a020]
    =================================
    0x8f: v8f(0x68f8fc10) = CONST 
    0x94: v94 = EQ v8f(0x68f8fc10), v35
    0x3b020: v3b020(0x4a020) = CONST 
    0x3b040: JUMPI v3b020(0x4a020), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x4aa20]
    =================================
    0x9a: v9a(0x70a08231) = CONST 
    0x9f: v9f = EQ v9a(0x70a08231), v35
    0x3ba20: v3ba20(0x4aa20) = CONST 
    0x3ba40: JUMPI v3ba20(0x4aa20), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x4b420]
    =================================
    0xa5: va5(0x8a56f3ee) = CONST 
    0xaa: vaa = EQ va5(0x8a56f3ee), v35
    0x3c420: v3c420(0x4b420) = CONST 
    0x3c440: JUMPI v3c420(0x4b420), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x4be20]
    =================================
    0xb0: vb0(0x95d89b41) = CONST 
    0xb5: vb5 = EQ vb0(0x95d89b41), v35
    0x3ce20: v3ce20(0x4be20) = CONST 
    0x3ce40: JUMPI v3ce20(0x4be20), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x4c820]
    =================================
    0xbb: vbb(0x9b1cbccc) = CONST 
    0xc0: vc0 = EQ vbb(0x9b1cbccc), v35
    0x3d820: v3d820(0x4c820) = CONST 
    0x3d840: JUMPI v3d820(0x4c820), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x4d220]
    =================================
    0xc6: vc6(0xa9059cbb) = CONST 
    0xcb: vcb = EQ vc6(0xa9059cbb), v35
    0x3e220: v3e220(0x4d220) = CONST 
    0x3e240: JUMPI v3e220(0x4d220), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x4dc20]
    =================================
    0xd1: vd1(0xc108d542) = CONST 
    0xd6: vd6 = EQ vd1(0xc108d542), v35
    0x3ec20: v3ec20(0x4dc20) = CONST 
    0x3ec40: JUMPI v3ec20(0x4dc20), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x4e620]
    =================================
    0xdc: vdc(0xc489744b) = CONST 
    0xe1: ve1 = EQ vdc(0xc489744b), v35
    0x3f620: v3f620(0x4e620) = CONST 
    0x3f640: JUMPI v3f620(0x4e620), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x4f020]
    =================================
    0xe7: ve7(0xcbcb2e23) = CONST 
    0xec: vec = EQ ve7(0xcbcb2e23), v35
    0x40020: v40020(0x4f020) = CONST 
    0x40040: JUMPI v40020(0x4f020), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x4fa20]
    =================================
    0xf2: vf2(0xd207b7aa) = CONST 
    0xf7: vf7 = EQ vf2(0xd207b7aa), v35
    0x40a20: v40a20(0x4fa20) = CONST 
    0x40a40: JUMPI v40a20(0x4fa20), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x50420]
    =================================
    0xfd: vfd(0xd8a54360) = CONST 
    0x102: v102 = EQ vfd(0xd8a54360), v35
    0x41420: v41420(0x50420) = CONST 
    0x41440: JUMPI v41420(0x50420), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x50e20]
    =================================
    0x108: v108(0xdd62ed3e) = CONST 
    0x10d: v10d = EQ v108(0xdd62ed3e), v35
    0x41e20: v41e20(0x50e20) = CONST 
    0x41e40: JUMPI v41e20(0x50e20), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x51820]
    =================================
    0x113: v113(0xefca2eed) = CONST 
    0x118: v118 = EQ v113(0xefca2eed), v35
    0x42820: v42820(0x51820) = CONST 
    0x42840: JUMPI v42820(0x51820), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x52220]
    =================================
    0x11e: v11e(0xf2fde38b) = CONST 
    0x123: v123 = EQ v11e(0xf2fde38b), v35
    0x43220: v43220(0x52220) = CONST 
    0x43240: JUMPI v43220(0x52220), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x44620, 0x52c20]
    =================================
    0x129: v129(0xf9f92be4) = CONST 
    0x12e: v12e = EQ v129(0xf9f92be4), v35
    0x43c20: v43c20(0x52c20) = CONST 
    0x43c40: JUMPI v43c20(0x52c20), v12e

    Begin block 0x44620
    prev=[0x0, 0x128], succ=[]
    =================================
    0x44640: v44640(0x133) = CONST 
    0x44660: CALLPRIVATE v44640(0x133)

    Begin block 0x52c20
    prev=[0x128], succ=[]
    =================================
    0x52c40: v52c40(0x8fe) = CONST 
    0x52c60: CALLPRIVATE v52c40(0x8fe)

    Begin block 0x52220
    prev=[0x11d], succ=[]
    =================================
    0x52240: v52240(0x8bb) = CONST 
    0x52260: CALLPRIVATE v52240(0x8bb)

    Begin block 0x51820
    prev=[0x112], succ=[]
    =================================
    0x51840: v51840(0x890) = CONST 
    0x51860: CALLPRIVATE v51840(0x890)

    Begin block 0x50e20
    prev=[0x107], succ=[]
    =================================
    0x50e40: v50e40(0x819) = CONST 
    0x50e60: CALLPRIVATE v50e40(0x819)

    Begin block 0x50420
    prev=[0xfc], succ=[]
    =================================
    0x50440: v50440(0x7ee) = CONST 
    0x50460: CALLPRIVATE v50440(0x7ee)

    Begin block 0x4fa20
    prev=[0xf1], succ=[]
    =================================
    0x4fa40: v4fa40(0x7c3) = CONST 
    0x4fa60: CALLPRIVATE v4fa40(0x7c3)

    Begin block 0x4f020
    prev=[0xe6], succ=[]
    =================================
    0x4f040: v4f040(0x798) = CONST 
    0x4f060: CALLPRIVATE v4f040(0x798)

    Begin block 0x4e620
    prev=[0xdb], succ=[]
    =================================
    0x4e640: v4e640(0x721) = CONST 
    0x4e660: CALLPRIVATE v4e640(0x721)

    Begin block 0x4dc20
    prev=[0xd0], succ=[]
    =================================
    0x4dc40: v4dc40(0x6f2) = CONST 
    0x4dc60: CALLPRIVATE v4dc40(0x6f2)

    Begin block 0x4d220
    prev=[0xc5], succ=[]
    =================================
    0x4d240: v4d240(0x68d) = CONST 
    0x4d260: CALLPRIVATE v4d240(0x68d)

    Begin block 0x4c820
    prev=[0xba], succ=[]
    =================================
    0x4c840: v4c840(0x65e) = CONST 
    0x4c860: CALLPRIVATE v4c840(0x65e)

    Begin block 0x4be20
    prev=[0xaf], succ=[]
    =================================
    0x4be40: v4be40(0x5ce) = CONST 
    0x4be60: CALLPRIVATE v4be40(0x5ce)

    Begin block 0x4b420
    prev=[0xa4], succ=[]
    =================================
    0x4b440: v4b440(0x581) = CONST 
    0x4b460: CALLPRIVATE v4b440(0x581)

    Begin block 0x4aa20
    prev=[0x99], succ=[]
    =================================
    0x4aa40: v4aa40(0x52a) = CONST 
    0x4aa60: CALLPRIVATE v4aa40(0x52a)

    Begin block 0x4a020
    prev=[0x8e], succ=[]
    =================================
    0x4a040: v4a040(0x4dd) = CONST 
    0x4a060: CALLPRIVATE v4a040(0x4dd)

    Begin block 0x49620
    prev=[0x83], succ=[]
    =================================
    0x49640: v49640(0x4b0) = CONST 
    0x49660: CALLPRIVATE v49640(0x4b0)

    Begin block 0x48c20
    prev=[0x78], succ=[]
    =================================
    0x48c40: v48c40(0x499) = CONST 
    0x48c60: CALLPRIVATE v48c40(0x499)

    Begin block 0x48220
    prev=[0x6d], succ=[]
    =================================
    0x48240: v48240(0x46e) = CONST 
    0x48260: CALLPRIVATE v48240(0x46e)

    Begin block 0x47820
    prev=[0x62], succ=[]
    =================================
    0x47840: v47840(0x3e9) = CONST 
    0x47860: CALLPRIVATE v47840(0x3e9)

    Begin block 0x46e20
    prev=[0x57], succ=[]
    =================================
    0x46e40: v46e40(0x38e) = CONST 
    0x46e60: CALLPRIVATE v46e40(0x38e)

    Begin block 0x46420
    prev=[0x4c], succ=[]
    =================================
    0x46440: v46440(0x363) = CONST 
    0x46460: CALLPRIVATE v46440(0x363)

    Begin block 0x45a20
    prev=[0x41], succ=[]
    =================================
    0x45a40: v45a40(0x2fe) = CONST 
    0x45a60: CALLPRIVATE v45a40(0x2fe)

    Begin block 0x45020
    prev=[0xd], succ=[]
    =================================
    0x45040: v45040(0x26e) = CONST 
    0x45060: CALLPRIVATE v45040(0x26e)

}

function fallback()() public {
    Begin block 0x133
    prev=[], succ=[0x148, 0x255]
    =================================
    0x134: v134(0x0) = CONST 
    0x137: v137(0x0) = CONST 
    0x139: v139 = CALLER 
    0x13c: v13c = CALLVALUE 
    0x13f: v13f(0x0) = CONST 
    0x142: v142 = EQ v13c, v13f(0x0)
    0x143: v143 = ISZERO v142
    0x144: v144(0x255) = CONST 
    0x147: JUMPI v144(0x255), v143

    Begin block 0x148
    prev=[0x133], succ=[0x156, 0x15a]
    =================================
    0x148: v148(0x9) = CONST 
    0x14a: v14a = SLOAD v148(0x9)
    0x14b: v14b(0x7) = CONST 
    0x14d: v14d = SLOAD v14b(0x7)
    0x14e: v14e = GT v14d, v14a
    0x14f: v14f = ISZERO v14e
    0x150: v150 = ISZERO v14f
    0x151: v151 = ISZERO v150
    0x152: v152(0x15a) = CONST 
    0x155: JUMPI v152(0x15a), v151

    Begin block 0x156
    prev=[0x148], succ=[]
    =================================
    0x156: v156(0x0) = CONST 
    0x159: REVERT v156(0x0), v156(0x0)

    Begin block 0x15a
    prev=[0x148], succ=[0x1b5, 0x1b9]
    =================================
    0x15b: v15b(0x0) = CONST 
    0x15d: v15d(0x1) = ISZERO v15b(0x0)
    0x15e: v15e(0x0) = ISZERO v15d(0x1)
    0x15f: v15f(0x4) = CONST 
    0x161: v161(0x0) = CONST 
    0x164: v164(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x179: v179 = AND v164(0xffffffffffffffffffffffffffffffffffffffff), v139
    0x17a: v17a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18f: v18f = AND v17a(0xffffffffffffffffffffffffffffffffffffffff), v179
    0x191: MSTORE v161(0x0), v18f
    0x192: v192(0x20) = CONST 
    0x194: v194(0x20) = ADD v192(0x20), v161(0x0)
    0x197: MSTORE v194(0x20), v15f(0x4)
    0x198: v198(0x20) = CONST 
    0x19a: v19a(0x40) = ADD v198(0x20), v194(0x20)
    0x19b: v19b(0x0) = CONST 
    0x19d: v19d = SHA3 v19b(0x0), v19a(0x40)
    0x19e: v19e(0x0) = CONST 
    0x1a1: v1a1 = SLOAD v19d
    0x1a3: v1a3(0x100) = CONST 
    0x1a6: v1a6(0x1) = EXP v1a3(0x100), v19e(0x0)
    0x1a8: v1a8 = DIV v1a1, v1a6(0x1)
    0x1a9: v1a9(0xff) = CONST 
    0x1ab: v1ab = AND v1a9(0xff), v1a8
    0x1ac: v1ac = ISZERO v1ab
    0x1ad: v1ad = ISZERO v1ac
    0x1ae: v1ae = EQ v1ad, v15e(0x0)
    0x1af: v1af = ISZERO v1ae
    0x1b0: v1b0 = ISZERO v1af
    0x1b1: v1b1(0x1b9) = CONST 
    0x1b4: JUMPI v1b1(0x1b9), v1b0

    Begin block 0x1b5
    prev=[0x15a], succ=[]
    =================================
    0x1b5: v1b5(0x0) = CONST 
    0x1b8: REVERT v1b5(0x0), v1b5(0x0)

    Begin block 0x1b9
    prev=[0x15a], succ=[0x1c8]
    =================================
    0x1ba: v1ba(0x7) = CONST 
    0x1bc: v1bc = SLOAD v1ba(0x7)
    0x1bf: v1bf(0x1c8) = CONST 
    0x1c4: v1c4(0x959) = CONST 
    0x1c7: v1c7_0 = CALLPRIVATE v1c4(0x959), v1bc, v139, v1bf(0x1c8)

    Begin block 0x1c8
    prev=[0x1b9], succ=[0xb00]
    =================================
    0x1ca: v1ca(0x1) = CONST 
    0x1cc: v1cc(0x4) = CONST 
    0x1ce: v1ce(0x0) = CONST 
    0x1d1: v1d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e6: v1e6 = AND v1d1(0xffffffffffffffffffffffffffffffffffffffff), v139
    0x1e7: v1e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fc: v1fc = AND v1e7(0xffffffffffffffffffffffffffffffffffffffff), v1e6
    0x1fe: MSTORE v1ce(0x0), v1fc
    0x1ff: v1ff(0x20) = CONST 
    0x201: v201(0x20) = ADD v1ff(0x20), v1ce(0x0)
    0x204: MSTORE v201(0x20), v1cc(0x4)
    0x205: v205(0x20) = CONST 
    0x207: v207(0x40) = ADD v205(0x20), v201(0x20)
    0x208: v208(0x0) = CONST 
    0x20a: v20a = SHA3 v208(0x0), v207(0x40)
    0x20b: v20b(0x0) = CONST 
    0x20d: v20d(0x100) = CONST 
    0x210: v210(0x1) = EXP v20d(0x100), v20b(0x0)
    0x212: v212 = SLOAD v20a
    0x214: v214(0xff) = CONST 
    0x216: v216(0xff) = MUL v214(0xff), v210(0x1)
    0x217: v217(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v216(0xff)
    0x218: v218 = AND v217(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v212
    0x21b: v21b(0x0) = ISZERO v1ca(0x1)
    0x21c: v21c(0x1) = ISZERO v21b(0x0)
    0x21d: v21d(0x1) = MUL v21c(0x1), v210(0x1)
    0x21e: v21e = OR v21d(0x1), v218
    0x220: SSTORE v20a, v21e
    0x222: v222(0x24e) = CONST 
    0x225: v225(0xf423f) = CONST 
    0x229: v229(0x240) = CONST 
    0x22c: v22c(0xf4240) = CONST 
    0x230: v230(0x7) = CONST 
    0x232: v232 = SLOAD v230(0x7)
    0x233: v233(0xb00) = CONST 
    0x239: v239(0xffffffff) = CONST 
    0x23e: v23e(0xb00) = AND v239(0xffffffff), v233(0xb00)
    0x23f: JUMP v23e(0xb00)

    Begin block 0xb00
    prev=[0x1c8], succ=[0xb0c, 0xb0d]
    =================================
    0xb01: vb01(0x0) = CONST 
    0xb06: vb06 = ISZERO v22c(0xf4240)
    0xb07: vb07 = ISZERO vb06
    0xb08: vb08(0xb0d) = CONST 
    0xb0b: JUMPI vb08(0xb0d), vb07

    Begin block 0xb0c
    prev=[0xb00], succ=[]
    =================================
    0xb0c: THROW 

    Begin block 0xb0d
    prev=[0xb00], succ=[0x240]
    =================================
    0xb0e: vb0e = DIV v232, v22c(0xf4240)
    0xb15: JUMP v229(0x240)

    Begin block 0x240
    prev=[0xb0d], succ=[0x24e]
    =================================
    0x241: v241(0xb16) = CONST 
    0x247: v247(0xffffffff) = CONST 
    0x24c: v24c(0xb16) = AND v247(0xffffffff), v241(0xb16)
    0x24d: v24d_0 = CALLPRIVATE v24c(0xb16), v225(0xf423f), vb0e, v222(0x24e)

    Begin block 0x24e
    prev=[0x240], succ=[0x255]
    =================================
    0x24f: v24f(0x7) = CONST 
    0x253: SSTORE v24f(0x7), v24d_0
    0x3ef4: v3ef4(0x255) = CONST 
    0x3f14: JUMP v3ef4(0x255)

    Begin block 0x255
    prev=[0x133, 0x24e], succ=[0x25f, 0x269]
    =================================
    0x256: v256(0x0) = CONST 
    0x259: v259 = GT v13c, v256(0x0)
    0x25a: v25a = ISZERO v259
    0x25b: v25b(0x269) = CONST 
    0x25e: JUMPI v25b(0x269), v25a

    Begin block 0x25f
    prev=[0x255], succ=[0x268]
    =================================
    0x25f: v25f(0x268) = CONST 
    0x264: v264(0xb4e) = CONST 
    0x267: CALLPRIVATE v264(0xb4e), v13c, v139, v25f(0x268)

    Begin block 0x268
    prev=[0x25f], succ=[0x269]
    =================================
    0x48f4: v48f4(0x269) = CONST 
    0x4914: JUMP v48f4(0x269)

    Begin block 0x269
    prev=[0x255, 0x268], succ=[]
    =================================
    0x26d: STOP 

}

function 0x1475(v1475arg0) private {
    Begin block 0x1475
    prev=[], succ=[0x14d0, 0x14d4]
    =================================
    0x1476: v1476(0x0) = CONST 
    0x1479: v1479(0x1) = CONST 
    0x147b: v147b(0x0) = CONST 
    0x147e: v147e = SLOAD v1479(0x1)
    0x1480: v1480(0x100) = CONST 
    0x1483: v1483(0x1) = EXP v1480(0x100), v147b(0x0)
    0x1485: v1485 = DIV v147e, v1483(0x1)
    0x1486: v1486(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x149b: v149b = AND v1486(0xffffffffffffffffffffffffffffffffffffffff), v1485
    0x149c: v149c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14b1: v14b1 = AND v149c(0xffffffffffffffffffffffffffffffffffffffff), v149b
    0x14b2: v14b2 = CALLER 
    0x14b3: v14b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c8: v14c8 = AND v14b3(0xffffffffffffffffffffffffffffffffffffffff), v14b2
    0x14c9: v14c9 = EQ v14c8, v14b1
    0x14ca: v14ca = ISZERO v14c9
    0x14cb: v14cb = ISZERO v14ca
    0x14cc: v14cc(0x14d4) = CONST 
    0x14cf: JUMPI v14cc(0x14d4), v14cb

    Begin block 0x14d0
    prev=[0x1475], succ=[]
    =================================
    0x14d0: v14d0(0x0) = CONST 
    0x14d3: REVERT v14d0(0x0), v14d0(0x0)

    Begin block 0x14d4
    prev=[0x1475], succ=[0x1550, 0x1559]
    =================================
    0x14d5: v14d5 = ADDRESS 
    0x14d9: v14d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ee: v14ee = AND v14d9(0xffffffffffffffffffffffffffffffffffffffff), v14d5
    0x14ef: v14ef = BALANCE v14ee
    0x14f2: v14f2(0x1) = CONST 
    0x14f4: v14f4(0x0) = CONST 
    0x14f7: v14f7 = SLOAD v14f2(0x1)
    0x14f9: v14f9(0x100) = CONST 
    0x14fc: v14fc(0x1) = EXP v14f9(0x100), v14f4(0x0)
    0x14fe: v14fe = DIV v14f7, v14fc(0x1)
    0x14ff: v14ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1514: v1514 = AND v14ff(0xffffffffffffffffffffffffffffffffffffffff), v14fe
    0x1515: v1515(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x152a: v152a = AND v1515(0xffffffffffffffffffffffffffffffffffffffff), v1514
    0x152b: v152b(0x8fc) = CONST 
    0x1531: v1531 = ISZERO v14ef
    0x1532: v1532 = MUL v1531, v152b(0x8fc)
    0x1534: v1534(0x40) = CONST 
    0x1536: v1536 = MLOAD v1534(0x40)
    0x1537: v1537(0x0) = CONST 
    0x1539: v1539(0x40) = CONST 
    0x153b: v153b = MLOAD v1539(0x40)
    0x153e: v153e = SUB v1536, v153b
    0x1543: v1543 = CALL v1532, v152a, v14ef, v153b, v153e, v153b, v1537(0x0)
    0x1549: v1549 = ISZERO v1543
    0x154b: v154b = ISZERO v1549
    0x154c: v154c(0x1559) = CONST 
    0x154f: JUMPI v154c(0x1559), v154b

    Begin block 0x1550
    prev=[0x14d4], succ=[]
    =================================
    0x1550: v1550 = RETURNDATASIZE 
    0x1551: v1551(0x0) = CONST 
    0x1554: RETURNDATACOPY v1551(0x0), v1551(0x0), v1550
    0x1555: v1555 = RETURNDATASIZE 
    0x1556: v1556(0x0) = CONST 
    0x1558: REVERT v1556(0x0), v1555

    Begin block 0x1559
    prev=[0x14d4], succ=[]
    =================================
    0x155d: RETURNPRIVATE v1475arg0

}

function 0x1e13(v1e13arg0, v1e13arg1) private {
    Begin block 0x1e13
    prev=[], succ=[0x1e6b, 0x1e6f]
    =================================
    0x1e14: v1e14(0x1) = CONST 
    0x1e16: v1e16(0x0) = CONST 
    0x1e19: v1e19 = SLOAD v1e14(0x1)
    0x1e1b: v1e1b(0x100) = CONST 
    0x1e1e: v1e1e(0x1) = EXP v1e1b(0x100), v1e16(0x0)
    0x1e20: v1e20 = DIV v1e19, v1e1e(0x1)
    0x1e21: v1e21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e36: v1e36 = AND v1e21(0xffffffffffffffffffffffffffffffffffffffff), v1e20
    0x1e37: v1e37(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e4c: v1e4c = AND v1e37(0xffffffffffffffffffffffffffffffffffffffff), v1e36
    0x1e4d: v1e4d = CALLER 
    0x1e4e: v1e4e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e63: v1e63 = AND v1e4e(0xffffffffffffffffffffffffffffffffffffffff), v1e4d
    0x1e64: v1e64 = EQ v1e63, v1e4c
    0x1e65: v1e65 = ISZERO v1e64
    0x1e66: v1e66 = ISZERO v1e65
    0x1e67: v1e67(0x1e6f) = CONST 
    0x1e6a: JUMPI v1e67(0x1e6f), v1e66

    Begin block 0x1e6b
    prev=[0x1e13], succ=[]
    =================================
    0x1e6b: v1e6b(0x0) = CONST 
    0x1e6e: REVERT v1e6b(0x0), v1e6b(0x0)

    Begin block 0x1e6f
    prev=[0x1e13], succ=[0x1ea6, 0x1aa92]
    =================================
    0x1e70: v1e70(0x0) = CONST 
    0x1e72: v1e72(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e87: v1e87(0x0) = AND v1e72(0xffffffffffffffffffffffffffffffffffffffff), v1e70(0x0)
    0x1e89: v1e89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e9e: v1e9e = AND v1e89(0xffffffffffffffffffffffffffffffffffffffff), v1e13arg0
    0x1e9f: v1e9f = EQ v1e9e, v1e87(0x0)
    0x1ea0: v1ea0 = ISZERO v1e9f
    0x1ea1: v1ea1 = ISZERO v1ea0
    0x1ea2: v1ea2(0x1aa92) = CONST 
    0x1ea5: JUMPI v1ea2(0x1aa92), v1ea1

    Begin block 0x1ea6
    prev=[0x1e6f], succ=[0x1aafe]
    =================================
    0x1ea7: v1ea7(0x1) = CONST 
    0x1ea9: v1ea9(0x0) = CONST 
    0x1eab: v1eab(0x100) = CONST 
    0x1eae: v1eae(0x1) = EXP v1eab(0x100), v1ea9(0x0)
    0x1eb0: v1eb0 = SLOAD v1ea7(0x1)
    0x1eb2: v1eb2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ec7: v1ec7(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1eb2(0xffffffffffffffffffffffffffffffffffffffff), v1eae(0x1)
    0x1ec8: v1ec8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1ec7(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ec9: v1ec9 = AND v1ec8(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1eb0
    0x1ecc: v1ecc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ee1: v1ee1 = AND v1ecc(0xffffffffffffffffffffffffffffffffffffffff), v1e13arg0
    0x1ee2: v1ee2 = MUL v1ee1, v1eae(0x1)
    0x1ee3: v1ee3 = OR v1ee2, v1ec9
    0x1ee5: SSTORE v1ea7(0x1), v1ee3
    0xd4f4: vd4f4(0x1aafe) = CONST 
    0xd514: JUMP vd4f4(0x1aafe)

    Begin block 0x1aafe
    prev=[0x1ea6], succ=[]
    =================================
    0x1ab00: RETURNPRIVATE v1e13arg1

    Begin block 0x1aa92
    prev=[0x1e6f], succ=[]
    =================================
    0x1aa94: RETURNPRIVATE v1e13arg1

}

function 0x1f0a(v1f0aarg0, v1f0aarg1, v1f0aarg2) private {
    Begin block 0x1f0a
    prev=[], succ=[0x1f1c, 0x1f1d]
    =================================
    0x1f0b: v1f0b(0x0) = CONST 
    0x1f0f: v1f0f = ADD v1f0aarg1, v1f0aarg0
    0x1f14: v1f14 = LT v1f0f, v1f0aarg1
    0x1f15: v1f15 = ISZERO v1f14
    0x1f16: v1f16 = ISZERO v1f15
    0x1f17: v1f17 = ISZERO v1f16
    0x1f18: v1f18(0x1f1d) = CONST 
    0x1f1b: JUMPI v1f18(0x1f1d), v1f17

    Begin block 0x1f1c
    prev=[0x1f0a], succ=[]
    =================================
    0x1f1c: THROW 

    Begin block 0x1f1d
    prev=[0x1f0a], succ=[]
    =================================
    0x1f25: RETURNPRIVATE v1f0aarg2, v1f0f

}

function 0x1f26(v1f26arg0, v1f26arg1, v1f26arg2) private {
    Begin block 0x1f26
    prev=[], succ=[0x1f33, 0x1f34]
    =================================
    0x1f27: v1f27(0x0) = CONST 
    0x1f2b: v1f2b = GT v1f26arg0, v1f26arg1
    0x1f2c: v1f2c = ISZERO v1f2b
    0x1f2d: v1f2d = ISZERO v1f2c
    0x1f2e: v1f2e = ISZERO v1f2d
    0x1f2f: v1f2f(0x1f34) = CONST 
    0x1f32: JUMPI v1f2f(0x1f34), v1f2e

    Begin block 0x1f33
    prev=[0x1f26], succ=[]
    =================================
    0x1f33: THROW 

    Begin block 0x1f34
    prev=[0x1f26], succ=[]
    =================================
    0x1f37: v1f37 = SUB v1f26arg1, v1f26arg0
    0x1f3e: RETURNPRIVATE v1f26arg2, v1f37

}

function name()() public {
    Begin block 0x26e
    prev=[], succ=[0x276, 0x27a]
    =================================
    0x26f: v26f = CALLVALUE 
    0x271: v271 = ISZERO v26f
    0x272: v272(0x27a) = CONST 
    0x275: JUMPI v272(0x27a), v271

    Begin block 0x276
    prev=[0x26e], succ=[]
    =================================
    0x276: v276(0x0) = CONST 
    0x279: REVERT v276(0x0), v276(0x0)

    Begin block 0x27a
    prev=[0x26e], succ=[0xc88]
    =================================
    0x27c: v27c(0x283) = CONST 
    0x27f: v27f(0xc88) = CONST 
    0x282: JUMP v27f(0xc88)

    Begin block 0xc88
    prev=[0x27a], succ=[0x283]
    =================================
    0xc89: vc89(0x40) = CONST 
    0xc8c: vc8c = MLOAD vc89(0x40)
    0xc8f: vc8f = ADD vc8c, vc89(0x40)
    0xc90: vc90(0x40) = CONST 
    0xc92: MSTORE vc90(0x40), vc8f
    0xc94: vc94(0xd) = CONST 
    0xc97: MSTORE vc8c, vc94(0xd)
    0xc98: vc98(0x20) = CONST 
    0xc9a: vc9a = ADD vc98(0x20), vc8c
    0xc9b: vc9b(0x53796e6572656f2d455243323000000000000000000000000000000000000000) = CONST 
    0xcbd: MSTORE vc9a, vc9b(0x53796e6572656f2d455243323000000000000000000000000000000000000000)
    0xcc0: JUMP v27c(0x283)

    Begin block 0x283
    prev=[0xc88], succ=[0x2a8]
    =================================
    0x284: v284(0x40) = CONST 
    0x286: v286 = MLOAD v284(0x40)
    0x289: v289(0x20) = CONST 
    0x28b: v28b = ADD v289(0x20), v286
    0x28e: v28e = SUB v28b, v286
    0x290: MSTORE v286, v28e
    0x294: v294 = MLOAD vc8c
    0x296: MSTORE v28b, v294
    0x297: v297(0x20) = CONST 
    0x299: v299 = ADD v297(0x20), v28b
    0x29d: v29d = MLOAD vc8c
    0x29f: v29f(0x20) = CONST 
    0x2a1: v2a1 = ADD v29f(0x20), vc8c
    0x2a6: v2a6(0x0) = CONST 
    0x52f4: v52f4(0x2a8) = CONST 
    0x5314: JUMP v52f4(0x2a8)

    Begin block 0x2a8
    prev=[0x283, 0x2b1], succ=[0x2b1, 0x2c3]
    =================================
    0x2a8_0x0: v2a8_0 = PHI v2a6(0x0), v2bc
    0x2ab: v2ab = LT v2a8_0, v29d
    0x2ac: v2ac = ISZERO v2ab
    0x2ad: v2ad(0x2c3) = CONST 
    0x2b0: JUMPI v2ad(0x2c3), v2ac

    Begin block 0x2b1
    prev=[0x2a8], succ=[0x2a8]
    =================================
    0x2b1_0x0: v2b1_0 = PHI v2a6(0x0), v2bc
    0x2b3: v2b3 = ADD v2a1, v2b1_0
    0x2b4: v2b4 = MLOAD v2b3
    0x2b7: v2b7 = ADD v299, v2b1_0
    0x2b8: MSTORE v2b7, v2b4
    0x2b9: v2b9(0x20) = CONST 
    0x2bc: v2bc = ADD v2b1_0, v2b9(0x20)
    0x2bf: v2bf(0x2a8) = CONST 
    0x2c2: JUMP v2bf(0x2a8)

    Begin block 0x2c3
    prev=[0x2a8], succ=[0x2d7, 0x2f0]
    =================================
    0x2cc: v2cc = ADD v29d, v299
    0x2ce: v2ce(0x1f) = CONST 
    0x2d0: v2d0 = AND v2ce(0x1f), v29d
    0x2d2: v2d2 = ISZERO v2d0
    0x2d3: v2d3(0x2f0) = CONST 
    0x2d6: JUMPI v2d3(0x2f0), v2d2

    Begin block 0x2d7
    prev=[0x2c3], succ=[0x2f0]
    =================================
    0x2d9: v2d9 = SUB v2cc, v2d0
    0x2db: v2db = MLOAD v2d9
    0x2dc: v2dc(0x1) = CONST 
    0x2df: v2df(0x20) = CONST 
    0x2e1: v2e1 = SUB v2df(0x20), v2d0
    0x2e2: v2e2(0x100) = CONST 
    0x2e5: v2e5 = EXP v2e2(0x100), v2e1
    0x2e6: v2e6 = SUB v2e5, v2dc(0x1)
    0x2e7: v2e7 = NOT v2e6
    0x2e8: v2e8 = AND v2e7, v2db
    0x2ea: MSTORE v2d9, v2e8
    0x2eb: v2eb(0x20) = CONST 
    0x2ed: v2ed = ADD v2eb(0x20), v2d9
    0x5cf4: v5cf4(0x2f0) = CONST 
    0x5d14: JUMP v5cf4(0x2f0)

    Begin block 0x2f0
    prev=[0x2c3, 0x2d7], succ=[]
    =================================
    0x2f0_0x1: v2f0_1 = PHI v2cc, v2ed
    0x2f6: v2f6(0x40) = CONST 
    0x2f8: v2f8 = MLOAD v2f6(0x40)
    0x2fb: v2fb = SUB v2f0_1, v2f8
    0x2fd: RETURN v2f8, v2fb

}

function approve(address,uint256)() public {
    Begin block 0x2fe
    prev=[], succ=[0x306, 0x30a]
    =================================
    0x2ff: v2ff = CALLVALUE 
    0x301: v301 = ISZERO v2ff
    0x302: v302(0x30a) = CONST 
    0x305: JUMPI v302(0x30a), v301

    Begin block 0x306
    prev=[0x2fe], succ=[]
    =================================
    0x306: v306(0x0) = CONST 
    0x309: REVERT v306(0x0), v306(0x0)

    Begin block 0x30a
    prev=[0x2fe], succ=[0x349]
    =================================
    0x30c: v30c(0x349) = CONST 
    0x30f: v30f(0x4) = CONST 
    0x312: v312 = CALLDATASIZE 
    0x313: v313 = SUB v312, v30f(0x4)
    0x315: v315 = ADD v30f(0x4), v313
    0x319: v319 = CALLDATALOAD v30f(0x4)
    0x31a: v31a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x32f: v32f = AND v31a(0xffffffffffffffffffffffffffffffffffffffff), v319
    0x331: v331(0x20) = CONST 
    0x333: v333(0x24) = ADD v331(0x20), v30f(0x4)
    0x339: v339 = CALLDATALOAD v333(0x24)
    0x33b: v33b(0x20) = CONST 
    0x33d: v33d(0x44) = ADD v33b(0x20), v333(0x24)
    0x345: v345(0xcc1) = CONST 
    0x348: v348_0 = CALLPRIVATE v345(0xcc1), v339, v32f, v30c(0x349)

    Begin block 0x349
    prev=[0x30a], succ=[]
    =================================
    0x34a: v34a(0x40) = CONST 
    0x34c: v34c = MLOAD v34a(0x40)
    0x34f: v34f = ISZERO v348_0
    0x350: v350 = ISZERO v34f
    0x351: v351 = ISZERO v350
    0x352: v352 = ISZERO v351
    0x354: MSTORE v34c, v352
    0x355: v355(0x20) = CONST 
    0x357: v357 = ADD v355(0x20), v34c
    0x35b: v35b(0x40) = CONST 
    0x35d: v35d = MLOAD v35b(0x40)
    0x360: v360 = SUB v357, v35d
    0x362: RETURN v35d, v360

}

function totalSupply()() public {
    Begin block 0x363
    prev=[], succ=[0x36b, 0x36f]
    =================================
    0x364: v364 = CALLVALUE 
    0x366: v366 = ISZERO v364
    0x367: v367(0x36f) = CONST 
    0x36a: JUMPI v367(0x36f), v366

    Begin block 0x36b
    prev=[0x363], succ=[]
    =================================
    0x36b: v36b(0x0) = CONST 
    0x36e: REVERT v36b(0x0), v36b(0x0)

    Begin block 0x36f
    prev=[0x363], succ=[0xe4f]
    =================================
    0x371: v371(0x378) = CONST 
    0x374: v374(0xe4f) = CONST 
    0x377: JUMP v374(0xe4f)

    Begin block 0xe4f
    prev=[0x36f], succ=[0x378]
    =================================
    0xe50: ve50(0x5) = CONST 
    0xe52: ve52 = SLOAD ve50(0x5)
    0xe54: JUMP v371(0x378)

    Begin block 0x378
    prev=[0xe4f], succ=[]
    =================================
    0x379: v379(0x40) = CONST 
    0x37b: v37b = MLOAD v379(0x40)
    0x37f: MSTORE v37b, ve52
    0x380: v380(0x20) = CONST 
    0x382: v382 = ADD v380(0x20), v37b
    0x386: v386(0x40) = CONST 
    0x388: v388 = MLOAD v386(0x40)
    0x38b: v38b = SUB v382, v388
    0x38d: RETURN v388, v38b

}

function withdrawAltcoinTokens(address)() public {
    Begin block 0x38e
    prev=[], succ=[0x396, 0x39a]
    =================================
    0x38f: v38f = CALLVALUE 
    0x391: v391 = ISZERO v38f
    0x392: v392(0x39a) = CONST 
    0x395: JUMPI v392(0x39a), v391

    Begin block 0x396
    prev=[0x38e], succ=[]
    =================================
    0x396: v396(0x0) = CONST 
    0x399: REVERT v396(0x0), v396(0x0)

    Begin block 0x39a
    prev=[0x38e], succ=[0xe55]
    =================================
    0x39c: v39c(0x3cf) = CONST 
    0x39f: v39f(0x4) = CONST 
    0x3a2: v3a2 = CALLDATASIZE 
    0x3a3: v3a3 = SUB v3a2, v39f(0x4)
    0x3a5: v3a5 = ADD v39f(0x4), v3a3
    0x3a9: v3a9 = CALLDATALOAD v39f(0x4)
    0x3aa: v3aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3bf: v3bf = AND v3aa(0xffffffffffffffffffffffffffffffffffffffff), v3a9
    0x3c1: v3c1(0x20) = CONST 
    0x3c3: v3c3(0x24) = ADD v3c1(0x20), v39f(0x4)
    0x3cb: v3cb(0xe55) = CONST 
    0x3ce: JUMP v3cb(0xe55)

    Begin block 0xe55
    prev=[0x39a], succ=[0xeb2, 0xeb6]
    =================================
    0xe56: ve56(0x0) = CONST 
    0xe59: ve59(0x0) = CONST 
    0xe5b: ve5b(0x1) = CONST 
    0xe5d: ve5d(0x0) = CONST 
    0xe60: ve60 = SLOAD ve5b(0x1)
    0xe62: ve62(0x100) = CONST 
    0xe65: ve65(0x1) = EXP ve62(0x100), ve5d(0x0)
    0xe67: ve67 = DIV ve60, ve65(0x1)
    0xe68: ve68(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7d: ve7d = AND ve68(0xffffffffffffffffffffffffffffffffffffffff), ve67
    0xe7e: ve7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe93: ve93 = AND ve7e(0xffffffffffffffffffffffffffffffffffffffff), ve7d
    0xe94: ve94 = CALLER 
    0xe95: ve95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeaa: veaa = AND ve95(0xffffffffffffffffffffffffffffffffffffffff), ve94
    0xeab: veab = EQ veaa, ve93
    0xeac: veac = ISZERO veab
    0xead: vead = ISZERO veac
    0xeae: veae(0xeb6) = CONST 
    0xeb1: JUMPI veae(0xeb6), vead

    Begin block 0xeb2
    prev=[0xe55], succ=[]
    =================================
    0xeb2: veb2(0x0) = CONST 
    0xeb5: REVERT veb2(0x0), veb2(0x0)

    Begin block 0xeb6
    prev=[0xe55], succ=[0xf50, 0xf54]
    =================================
    0xebb: vebb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed0: ved0 = AND vebb(0xffffffffffffffffffffffffffffffffffffffff), v3bf
    0xed1: ved1(0x70a08231) = CONST 
    0xed6: ved6 = ADDRESS 
    0xed7: ved7(0x40) = CONST 
    0xed9: ved9 = MLOAD ved7(0x40)
    0xedb: vedb(0xffffffff) = CONST 
    0xee0: vee0(0x70a08231) = AND vedb(0xffffffff), ved1(0x70a08231)
    0xee1: vee1(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xeff: veff(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vee1(0x100000000000000000000000000000000000000000000000000000000), vee0(0x70a08231)
    0xf01: MSTORE ved9, veff(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xf02: vf02(0x4) = CONST 
    0xf04: vf04 = ADD vf02(0x4), ved9
    0xf07: vf07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf1c: vf1c = AND vf07(0xffffffffffffffffffffffffffffffffffffffff), ved6
    0xf1d: vf1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf32: vf32 = AND vf1d(0xffffffffffffffffffffffffffffffffffffffff), vf1c
    0xf34: MSTORE vf04, vf32
    0xf35: vf35(0x20) = CONST 
    0xf37: vf37 = ADD vf35(0x20), vf04
    0xf3b: vf3b(0x20) = CONST 
    0xf3d: vf3d(0x40) = CONST 
    0xf3f: vf3f = MLOAD vf3d(0x40)
    0xf42: vf42 = SUB vf37, vf3f
    0xf44: vf44(0x0) = CONST 
    0xf48: vf48 = EXTCODESIZE ved0
    0xf49: vf49 = ISZERO vf48
    0xf4b: vf4b = ISZERO vf49
    0xf4c: vf4c(0xf54) = CONST 
    0xf4f: JUMPI vf4c(0xf54), vf4b

    Begin block 0xf50
    prev=[0xeb6], succ=[]
    =================================
    0xf50: vf50(0x0) = CONST 
    0xf53: REVERT vf50(0x0), vf50(0x0)

    Begin block 0xf54
    prev=[0xeb6], succ=[0xf5f, 0xf68]
    =================================
    0xf56: vf56 = GAS 
    0xf57: vf57 = CALL vf56, ved0, vf44(0x0), vf3f, vf42, vf3f, vf3b(0x20)
    0xf58: vf58 = ISZERO vf57
    0xf5a: vf5a = ISZERO vf58
    0xf5b: vf5b(0xf68) = CONST 
    0xf5e: JUMPI vf5b(0xf68), vf5a

    Begin block 0xf5f
    prev=[0xf54], succ=[]
    =================================
    0xf5f: vf5f = RETURNDATASIZE 
    0xf60: vf60(0x0) = CONST 
    0xf63: RETURNDATACOPY vf60(0x0), vf60(0x0), vf5f
    0xf64: vf64 = RETURNDATASIZE 
    0xf65: vf65(0x0) = CONST 
    0xf67: REVERT vf65(0x0), vf64

    Begin block 0xf68
    prev=[0xf54], succ=[0xf7a, 0xf7e]
    =================================
    0xf6d: vf6d(0x40) = CONST 
    0xf6f: vf6f = MLOAD vf6d(0x40)
    0xf70: vf70 = RETURNDATASIZE 
    0xf71: vf71(0x20) = CONST 
    0xf74: vf74 = LT vf70, vf71(0x20)
    0xf75: vf75 = ISZERO vf74
    0xf76: vf76(0xf7e) = CONST 
    0xf79: JUMPI vf76(0xf7e), vf75

    Begin block 0xf7a
    prev=[0xf68], succ=[]
    =================================
    0xf7a: vf7a(0x0) = CONST 
    0xf7d: REVERT vf7a(0x0), vf7a(0x0)

    Begin block 0xf7e
    prev=[0xf68], succ=[0x1052, 0x1056]
    =================================
    0xf80: vf80 = ADD vf6f, vf70
    0xf84: vf84 = MLOAD vf6f
    0xf86: vf86(0x20) = CONST 
    0xf88: vf88 = ADD vf86(0x20), vf6f
    0xf93: vf93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa8: vfa8 = AND vf93(0xffffffffffffffffffffffffffffffffffffffff), v3bf
    0xfa9: vfa9(0xa9059cbb) = CONST 
    0xfae: vfae(0x1) = CONST 
    0xfb0: vfb0(0x0) = CONST 
    0xfb3: vfb3 = SLOAD vfae(0x1)
    0xfb5: vfb5(0x100) = CONST 
    0xfb8: vfb8(0x1) = EXP vfb5(0x100), vfb0(0x0)
    0xfba: vfba = DIV vfb3, vfb8(0x1)
    0xfbb: vfbb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd0: vfd0 = AND vfbb(0xffffffffffffffffffffffffffffffffffffffff), vfba
    0xfd2: vfd2(0x40) = CONST 
    0xfd4: vfd4 = MLOAD vfd2(0x40)
    0xfd6: vfd6(0xffffffff) = CONST 
    0xfdb: vfdb(0xa9059cbb) = AND vfd6(0xffffffff), vfa9(0xa9059cbb)
    0xfdc: vfdc(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xffa: vffa(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL vfdc(0x100000000000000000000000000000000000000000000000000000000), vfdb(0xa9059cbb)
    0xffc: MSTORE vfd4, vffa(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xffd: vffd(0x4) = CONST 
    0xfff: vfff = ADD vffd(0x4), vfd4
    0x1002: v1002(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1017: v1017 = AND v1002(0xffffffffffffffffffffffffffffffffffffffff), vfd0
    0x1018: v1018(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x102d: v102d = AND v1018(0xffffffffffffffffffffffffffffffffffffffff), v1017
    0x102f: MSTORE vfff, v102d
    0x1030: v1030(0x20) = CONST 
    0x1032: v1032 = ADD v1030(0x20), vfff
    0x1035: MSTORE v1032, vf84
    0x1036: v1036(0x20) = CONST 
    0x1038: v1038 = ADD v1036(0x20), v1032
    0x103d: v103d(0x20) = CONST 
    0x103f: v103f(0x40) = CONST 
    0x1041: v1041 = MLOAD v103f(0x40)
    0x1044: v1044 = SUB v1038, v1041
    0x1046: v1046(0x0) = CONST 
    0x104a: v104a = EXTCODESIZE vfa8
    0x104b: v104b = ISZERO v104a
    0x104d: v104d = ISZERO v104b
    0x104e: v104e(0x1056) = CONST 
    0x1051: JUMPI v104e(0x1056), v104d

    Begin block 0x1052
    prev=[0xf7e], succ=[]
    =================================
    0x1052: v1052(0x0) = CONST 
    0x1055: REVERT v1052(0x0), v1052(0x0)

    Begin block 0x1056
    prev=[0xf7e], succ=[0x1061, 0x106a]
    =================================
    0x1058: v1058 = GAS 
    0x1059: v1059 = CALL v1058, vfa8, v1046(0x0), v1041, v1044, v1041, v103d(0x20)
    0x105a: v105a = ISZERO v1059
    0x105c: v105c = ISZERO v105a
    0x105d: v105d(0x106a) = CONST 
    0x1060: JUMPI v105d(0x106a), v105c

    Begin block 0x1061
    prev=[0x1056], succ=[]
    =================================
    0x1061: v1061 = RETURNDATASIZE 
    0x1062: v1062(0x0) = CONST 
    0x1065: RETURNDATACOPY v1062(0x0), v1062(0x0), v1061
    0x1066: v1066 = RETURNDATASIZE 
    0x1067: v1067(0x0) = CONST 
    0x1069: REVERT v1067(0x0), v1066

    Begin block 0x106a
    prev=[0x1056], succ=[0x107c, 0x1080]
    =================================
    0x106f: v106f(0x40) = CONST 
    0x1071: v1071 = MLOAD v106f(0x40)
    0x1072: v1072 = RETURNDATASIZE 
    0x1073: v1073(0x20) = CONST 
    0x1076: v1076 = LT v1072, v1073(0x20)
    0x1077: v1077 = ISZERO v1076
    0x1078: v1078(0x1080) = CONST 
    0x107b: JUMPI v1078(0x1080), v1077

    Begin block 0x107c
    prev=[0x106a], succ=[]
    =================================
    0x107c: v107c(0x0) = CONST 
    0x107f: REVERT v107c(0x0), v107c(0x0)

    Begin block 0x1080
    prev=[0x106a], succ=[0x3cf]
    =================================
    0x1082: v1082 = ADD v1071, v1072
    0x1086: v1086 = MLOAD v1071
    0x1088: v1088(0x20) = CONST 
    0x108a: v108a = ADD v1088(0x20), v1071
    0x1099: JUMP v39c(0x3cf)

    Begin block 0x3cf
    prev=[0x1080], succ=[]
    =================================
    0x3d0: v3d0(0x40) = CONST 
    0x3d2: v3d2 = MLOAD v3d0(0x40)
    0x3d5: v3d5 = ISZERO v1086
    0x3d6: v3d6 = ISZERO v3d5
    0x3d7: v3d7 = ISZERO v3d6
    0x3d8: v3d8 = ISZERO v3d7
    0x3da: MSTORE v3d2, v3d8
    0x3db: v3db(0x20) = CONST 
    0x3dd: v3dd = ADD v3db(0x20), v3d2
    0x3e1: v3e1(0x40) = CONST 
    0x3e3: v3e3 = MLOAD v3e1(0x40)
    0x3e6: v3e6 = SUB v3dd, v3e3
    0x3e8: RETURN v3e3, v3e6

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x3e9
    prev=[], succ=[0x3f1, 0x3f5]
    =================================
    0x3ea: v3ea = CALLVALUE 
    0x3ec: v3ec = ISZERO v3ea
    0x3ed: v3ed(0x3f5) = CONST 
    0x3f0: JUMPI v3ed(0x3f5), v3ec

    Begin block 0x3f1
    prev=[0x3e9], succ=[]
    =================================
    0x3f1: v3f1(0x0) = CONST 
    0x3f4: REVERT v3f1(0x0), v3f1(0x0)

    Begin block 0x3f5
    prev=[0x3e9], succ=[0x109a]
    =================================
    0x3f7: v3f7(0x454) = CONST 
    0x3fa: v3fa(0x4) = CONST 
    0x3fd: v3fd = CALLDATASIZE 
    0x3fe: v3fe = SUB v3fd, v3fa(0x4)
    0x400: v400 = ADD v3fa(0x4), v3fe
    0x404: v404 = CALLDATALOAD v3fa(0x4)
    0x405: v405(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x41a: v41a = AND v405(0xffffffffffffffffffffffffffffffffffffffff), v404
    0x41c: v41c(0x20) = CONST 
    0x41e: v41e(0x24) = ADD v41c(0x20), v3fa(0x4)
    0x424: v424 = CALLDATALOAD v41e(0x24)
    0x425: v425(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43a: v43a = AND v425(0xffffffffffffffffffffffffffffffffffffffff), v424
    0x43c: v43c(0x20) = CONST 
    0x43e: v43e(0x44) = ADD v43c(0x20), v41e(0x24)
    0x444: v444 = CALLDATALOAD v43e(0x44)
    0x446: v446(0x20) = CONST 
    0x448: v448(0x64) = ADD v446(0x20), v43e(0x44)
    0x450: v450(0x109a) = CONST 
    0x453: JUMP v450(0x109a)

    Begin block 0x109a
    prev=[0x3f5], succ=[0x10b0, 0x10b1]
    =================================
    0x109b: v109b(0x0) = CONST 
    0x109d: v109d(0x60) = CONST 
    0x109f: v109f(0x4) = CONST 
    0x10a2: v10a2(0x64) = ADD v109d(0x60), v109f(0x4)
    0x10a3: v10a3(0x0) = CONST 
    0x10a5: v10a5 = CALLDATASIZE 
    0x10a8: v10a8 = LT v10a5, v10a2(0x64)
    0x10a9: v10a9 = ISZERO v10a8
    0x10aa: v10aa = ISZERO v10a9
    0x10ab: v10ab = ISZERO v10aa
    0x10ac: v10ac(0x10b1) = CONST 
    0x10af: JUMPI v10ac(0x10b1), v10ab

    Begin block 0x10b0
    prev=[0x109a], succ=[]
    =================================
    0x10b0: THROW 

    Begin block 0x10b1
    prev=[0x109a], succ=[0x10e9, 0x10ed]
    =================================
    0x10b2: v10b2(0x0) = CONST 
    0x10b4: v10b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10c9: v10c9(0x0) = AND v10b4(0xffffffffffffffffffffffffffffffffffffffff), v10b2(0x0)
    0x10cb: v10cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e0: v10e0 = AND v10cb(0xffffffffffffffffffffffffffffffffffffffff), v43a
    0x10e1: v10e1 = EQ v10e0, v10c9(0x0)
    0x10e2: v10e2 = ISZERO v10e1
    0x10e3: v10e3 = ISZERO v10e2
    0x10e4: v10e4 = ISZERO v10e3
    0x10e5: v10e5(0x10ed) = CONST 
    0x10e8: JUMPI v10e5(0x10ed), v10e4

    Begin block 0x10e9
    prev=[0x10b1], succ=[]
    =================================
    0x10e9: v10e9(0x0) = CONST 
    0x10ec: REVERT v10e9(0x0), v10e9(0x0)

    Begin block 0x10ed
    prev=[0x10b1], succ=[0x1137, 0x113b]
    =================================
    0x10ee: v10ee(0x2) = CONST 
    0x10f0: v10f0(0x0) = CONST 
    0x10f3: v10f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1108: v1108 = AND v10f3(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x1109: v1109(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x111e: v111e = AND v1109(0xffffffffffffffffffffffffffffffffffffffff), v1108
    0x1120: MSTORE v10f0(0x0), v111e
    0x1121: v1121(0x20) = CONST 
    0x1123: v1123(0x20) = ADD v1121(0x20), v10f0(0x0)
    0x1126: MSTORE v1123(0x20), v10ee(0x2)
    0x1127: v1127(0x20) = CONST 
    0x1129: v1129(0x40) = ADD v1127(0x20), v1123(0x20)
    0x112a: v112a(0x0) = CONST 
    0x112c: v112c = SHA3 v112a(0x0), v1129(0x40)
    0x112d: v112d = SLOAD v112c
    0x112f: v112f = GT v444, v112d
    0x1130: v1130 = ISZERO v112f
    0x1131: v1131 = ISZERO v1130
    0x1132: v1132 = ISZERO v1131
    0x1133: v1133(0x113b) = CONST 
    0x1136: JUMPI v1133(0x113b), v1132

    Begin block 0x1137
    prev=[0x10ed], succ=[]
    =================================
    0x1137: v1137(0x0) = CONST 
    0x113a: REVERT v1137(0x0), v1137(0x0)

    Begin block 0x113b
    prev=[0x10ed], succ=[0x11c2, 0x11c6]
    =================================
    0x113c: v113c(0x3) = CONST 
    0x113e: v113e(0x0) = CONST 
    0x1141: v1141(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1156: v1156 = AND v1141(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x1157: v1157(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x116c: v116c = AND v1157(0xffffffffffffffffffffffffffffffffffffffff), v1156
    0x116e: MSTORE v113e(0x0), v116c
    0x116f: v116f(0x20) = CONST 
    0x1171: v1171(0x20) = ADD v116f(0x20), v113e(0x0)
    0x1174: MSTORE v1171(0x20), v113c(0x3)
    0x1175: v1175(0x20) = CONST 
    0x1177: v1177(0x40) = ADD v1175(0x20), v1171(0x20)
    0x1178: v1178(0x0) = CONST 
    0x117a: v117a = SHA3 v1178(0x0), v1177(0x40)
    0x117b: v117b(0x0) = CONST 
    0x117d: v117d = CALLER 
    0x117e: v117e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1193: v1193 = AND v117e(0xffffffffffffffffffffffffffffffffffffffff), v117d
    0x1194: v1194(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11a9: v11a9 = AND v1194(0xffffffffffffffffffffffffffffffffffffffff), v1193
    0x11ab: MSTORE v117b(0x0), v11a9
    0x11ac: v11ac(0x20) = CONST 
    0x11ae: v11ae(0x20) = ADD v11ac(0x20), v117b(0x0)
    0x11b1: MSTORE v11ae(0x20), v117a
    0x11b2: v11b2(0x20) = CONST 
    0x11b4: v11b4(0x40) = ADD v11b2(0x20), v11ae(0x20)
    0x11b5: v11b5(0x0) = CONST 
    0x11b7: v11b7 = SHA3 v11b5(0x0), v11b4(0x40)
    0x11b8: v11b8 = SLOAD v11b7
    0x11ba: v11ba = GT v444, v11b8
    0x11bb: v11bb = ISZERO v11ba
    0x11bc: v11bc = ISZERO v11bb
    0x11bd: v11bd = ISZERO v11bc
    0x11be: v11be(0x11c6) = CONST 
    0x11c1: JUMPI v11be(0x11c6), v11bd

    Begin block 0x11c2
    prev=[0x113b], succ=[]
    =================================
    0x11c2: v11c2(0x0) = CONST 
    0x11c5: REVERT v11c2(0x0), v11c2(0x0)

    Begin block 0x11c6
    prev=[0x113b], succ=[0x1218]
    =================================
    0x11c7: v11c7(0x1218) = CONST 
    0x11cb: v11cb(0x2) = CONST 
    0x11cd: v11cd(0x0) = CONST 
    0x11d0: v11d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11e5: v11e5 = AND v11d0(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x11e6: v11e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11fb: v11fb = AND v11e6(0xffffffffffffffffffffffffffffffffffffffff), v11e5
    0x11fd: MSTORE v11cd(0x0), v11fb
    0x11fe: v11fe(0x20) = CONST 
    0x1200: v1200(0x20) = ADD v11fe(0x20), v11cd(0x0)
    0x1203: MSTORE v1200(0x20), v11cb(0x2)
    0x1204: v1204(0x20) = CONST 
    0x1206: v1206(0x40) = ADD v1204(0x20), v1200(0x20)
    0x1207: v1207(0x0) = CONST 
    0x1209: v1209 = SHA3 v1207(0x0), v1206(0x40)
    0x120a: v120a = SLOAD v1209
    0x120b: v120b(0x1f26) = CONST 
    0x1211: v1211(0xffffffff) = CONST 
    0x1216: v1216(0x1f26) = AND v1211(0xffffffff), v120b(0x1f26)
    0x1217: v1217_0 = CALLPRIVATE v1216(0x1f26), v444, v120a, v11c7(0x1218)

    Begin block 0x1218
    prev=[0x11c6], succ=[0x12ea]
    =================================
    0x1219: v1219(0x2) = CONST 
    0x121b: v121b(0x0) = CONST 
    0x121e: v121e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1233: v1233 = AND v121e(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x1234: v1234(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1249: v1249 = AND v1234(0xffffffffffffffffffffffffffffffffffffffff), v1233
    0x124b: MSTORE v121b(0x0), v1249
    0x124c: v124c(0x20) = CONST 
    0x124e: v124e(0x20) = ADD v124c(0x20), v121b(0x0)
    0x1251: MSTORE v124e(0x20), v1219(0x2)
    0x1252: v1252(0x20) = CONST 
    0x1254: v1254(0x40) = ADD v1252(0x20), v124e(0x20)
    0x1255: v1255(0x0) = CONST 
    0x1257: v1257 = SHA3 v1255(0x0), v1254(0x40)
    0x125a: SSTORE v1257, v1217_0
    0x125c: v125c(0x12ea) = CONST 
    0x1260: v1260(0x3) = CONST 
    0x1262: v1262(0x0) = CONST 
    0x1265: v1265(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x127a: v127a = AND v1265(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x127b: v127b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1290: v1290 = AND v127b(0xffffffffffffffffffffffffffffffffffffffff), v127a
    0x1292: MSTORE v1262(0x0), v1290
    0x1293: v1293(0x20) = CONST 
    0x1295: v1295(0x20) = ADD v1293(0x20), v1262(0x0)
    0x1298: MSTORE v1295(0x20), v1260(0x3)
    0x1299: v1299(0x20) = CONST 
    0x129b: v129b(0x40) = ADD v1299(0x20), v1295(0x20)
    0x129c: v129c(0x0) = CONST 
    0x129e: v129e = SHA3 v129c(0x0), v129b(0x40)
    0x129f: v129f(0x0) = CONST 
    0x12a1: v12a1 = CALLER 
    0x12a2: v12a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12b7: v12b7 = AND v12a2(0xffffffffffffffffffffffffffffffffffffffff), v12a1
    0x12b8: v12b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12cd: v12cd = AND v12b8(0xffffffffffffffffffffffffffffffffffffffff), v12b7
    0x12cf: MSTORE v129f(0x0), v12cd
    0x12d0: v12d0(0x20) = CONST 
    0x12d2: v12d2(0x20) = ADD v12d0(0x20), v129f(0x0)
    0x12d5: MSTORE v12d2(0x20), v129e
    0x12d6: v12d6(0x20) = CONST 
    0x12d8: v12d8(0x40) = ADD v12d6(0x20), v12d2(0x20)
    0x12d9: v12d9(0x0) = CONST 
    0x12db: v12db = SHA3 v12d9(0x0), v12d8(0x40)
    0x12dc: v12dc = SLOAD v12db
    0x12dd: v12dd(0x1f26) = CONST 
    0x12e3: v12e3(0xffffffff) = CONST 
    0x12e8: v12e8(0x1f26) = AND v12e3(0xffffffff), v12dd(0x1f26)
    0x12e9: v12e9_0 = CALLPRIVATE v12e8(0x1f26), v444, v12dc, v125c(0x12ea)

    Begin block 0x12ea
    prev=[0x1218], succ=[0x13bc]
    =================================
    0x12eb: v12eb(0x3) = CONST 
    0x12ed: v12ed(0x0) = CONST 
    0x12f0: v12f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1305: v1305 = AND v12f0(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x1306: v1306(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x131b: v131b = AND v1306(0xffffffffffffffffffffffffffffffffffffffff), v1305
    0x131d: MSTORE v12ed(0x0), v131b
    0x131e: v131e(0x20) = CONST 
    0x1320: v1320(0x20) = ADD v131e(0x20), v12ed(0x0)
    0x1323: MSTORE v1320(0x20), v12eb(0x3)
    0x1324: v1324(0x20) = CONST 
    0x1326: v1326(0x40) = ADD v1324(0x20), v1320(0x20)
    0x1327: v1327(0x0) = CONST 
    0x1329: v1329 = SHA3 v1327(0x0), v1326(0x40)
    0x132a: v132a(0x0) = CONST 
    0x132c: v132c = CALLER 
    0x132d: v132d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1342: v1342 = AND v132d(0xffffffffffffffffffffffffffffffffffffffff), v132c
    0x1343: v1343(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1358: v1358 = AND v1343(0xffffffffffffffffffffffffffffffffffffffff), v1342
    0x135a: MSTORE v132a(0x0), v1358
    0x135b: v135b(0x20) = CONST 
    0x135d: v135d(0x20) = ADD v135b(0x20), v132a(0x0)
    0x1360: MSTORE v135d(0x20), v1329
    0x1361: v1361(0x20) = CONST 
    0x1363: v1363(0x40) = ADD v1361(0x20), v135d(0x20)
    0x1364: v1364(0x0) = CONST 
    0x1366: v1366 = SHA3 v1364(0x0), v1363(0x40)
    0x1369: SSTORE v1366, v12e9_0
    0x136b: v136b(0x13bc) = CONST 
    0x136f: v136f(0x2) = CONST 
    0x1371: v1371(0x0) = CONST 
    0x1374: v1374(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1389: v1389 = AND v1374(0xffffffffffffffffffffffffffffffffffffffff), v43a
    0x138a: v138a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139f: v139f = AND v138a(0xffffffffffffffffffffffffffffffffffffffff), v1389
    0x13a1: MSTORE v1371(0x0), v139f
    0x13a2: v13a2(0x20) = CONST 
    0x13a4: v13a4(0x20) = ADD v13a2(0x20), v1371(0x0)
    0x13a7: MSTORE v13a4(0x20), v136f(0x2)
    0x13a8: v13a8(0x20) = CONST 
    0x13aa: v13aa(0x40) = ADD v13a8(0x20), v13a4(0x20)
    0x13ab: v13ab(0x0) = CONST 
    0x13ad: v13ad = SHA3 v13ab(0x0), v13aa(0x40)
    0x13ae: v13ae = SLOAD v13ad
    0x13af: v13af(0x1f0a) = CONST 
    0x13b5: v13b5(0xffffffff) = CONST 
    0x13ba: v13ba(0x1f0a) = AND v13b5(0xffffffff), v13af(0x1f0a)
    0x13bb: v13bb_0 = CALLPRIVATE v13ba(0x1f0a), v444, v13ae, v136b(0x13bc)

    Begin block 0x13bc
    prev=[0x12ea], succ=[0x454]
    =================================
    0x13bd: v13bd(0x2) = CONST 
    0x13bf: v13bf(0x0) = CONST 
    0x13c2: v13c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13d7: v13d7 = AND v13c2(0xffffffffffffffffffffffffffffffffffffffff), v43a
    0x13d8: v13d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ed: v13ed = AND v13d8(0xffffffffffffffffffffffffffffffffffffffff), v13d7
    0x13ef: MSTORE v13bf(0x0), v13ed
    0x13f0: v13f0(0x20) = CONST 
    0x13f2: v13f2(0x20) = ADD v13f0(0x20), v13bf(0x0)
    0x13f5: MSTORE v13f2(0x20), v13bd(0x2)
    0x13f6: v13f6(0x20) = CONST 
    0x13f8: v13f8(0x40) = ADD v13f6(0x20), v13f2(0x20)
    0x13f9: v13f9(0x0) = CONST 
    0x13fb: v13fb = SHA3 v13f9(0x0), v13f8(0x40)
    0x13fe: SSTORE v13fb, v13bb_0
    0x1401: v1401(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1416: v1416 = AND v1401(0xffffffffffffffffffffffffffffffffffffffff), v43a
    0x1418: v1418(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x142d: v142d = AND v1418(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x142e: v142e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1450: v1450(0x40) = CONST 
    0x1452: v1452 = MLOAD v1450(0x40)
    0x1456: MSTORE v1452, v444
    0x1457: v1457(0x20) = CONST 
    0x1459: v1459 = ADD v1457(0x20), v1452
    0x145d: v145d(0x40) = CONST 
    0x145f: v145f = MLOAD v145d(0x40)
    0x1462: v1462 = SUB v1459, v145f
    0x1464: LOG3 v145f, v1462, v142e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v142d, v1416
    0x1465: v1465(0x1) = CONST 
    0x146f: JUMP v3f7(0x454)

    Begin block 0x454
    prev=[0x13bc], succ=[]
    =================================
    0x455: v455(0x40) = CONST 
    0x457: v457 = MLOAD v455(0x40)
    0x45a: v45a = ISZERO v1465(0x1)
    0x45b: v45b = ISZERO v45a
    0x45c: v45c = ISZERO v45b
    0x45d: v45d = ISZERO v45c
    0x45f: MSTORE v457, v45d
    0x460: v460(0x20) = CONST 
    0x462: v462 = ADD v460(0x20), v457
    0x466: v466(0x40) = CONST 
    0x468: v468 = MLOAD v466(0x40)
    0x46b: v46b = SUB v462, v468
    0x46d: RETURN v468, v46b

}

function decimals()() public {
    Begin block 0x46e
    prev=[], succ=[0x476, 0x47a]
    =================================
    0x46f: v46f = CALLVALUE 
    0x471: v471 = ISZERO v46f
    0x472: v472(0x47a) = CONST 
    0x475: JUMPI v472(0x47a), v471

    Begin block 0x476
    prev=[0x46e], succ=[]
    =================================
    0x476: v476(0x0) = CONST 
    0x479: REVERT v476(0x0), v476(0x0)

    Begin block 0x47a
    prev=[0x46e], succ=[0x1470]
    =================================
    0x47c: v47c(0x483) = CONST 
    0x47f: v47f(0x1470) = CONST 
    0x482: JUMP v47f(0x1470)

    Begin block 0x1470
    prev=[0x47a], succ=[0x483]
    =================================
    0x1471: v1471(0x12) = CONST 
    0x1474: JUMP v47c(0x483)

    Begin block 0x483
    prev=[0x1470], succ=[]
    =================================
    0x484: v484(0x40) = CONST 
    0x486: v486 = MLOAD v484(0x40)
    0x48a: MSTORE v486, v1471(0x12)
    0x48b: v48b(0x20) = CONST 
    0x48d: v48d = ADD v48b(0x20), v486
    0x491: v491(0x40) = CONST 
    0x493: v493 = MLOAD v491(0x40)
    0x496: v496 = SUB v48d, v493
    0x498: RETURN v493, v496

}

function withdraw()() public {
    Begin block 0x499
    prev=[], succ=[0x4a1, 0x4a5]
    =================================
    0x49a: v49a = CALLVALUE 
    0x49c: v49c = ISZERO v49a
    0x49d: v49d(0x4a5) = CONST 
    0x4a0: JUMPI v49d(0x4a5), v49c

    Begin block 0x4a1
    prev=[0x499], succ=[]
    =================================
    0x4a1: v4a1(0x0) = CONST 
    0x4a4: REVERT v4a1(0x0), v4a1(0x0)

    Begin block 0x4a5
    prev=[0x499], succ=[0x4ae]
    =================================
    0x4a7: v4a7(0x4ae) = CONST 
    0x4aa: v4aa(0x1475) = CONST 
    0x4ad: CALLPRIVATE v4aa(0x1475), v4a7(0x4ae)

    Begin block 0x4ae
    prev=[0x4a5], succ=[]
    =================================
    0x4af: STOP 

}

function burn(uint256)() public {
    Begin block 0x4b0
    prev=[], succ=[0x4b8, 0x4bc]
    =================================
    0x4b1: v4b1 = CALLVALUE 
    0x4b3: v4b3 = ISZERO v4b1
    0x4b4: v4b4(0x4bc) = CONST 
    0x4b7: JUMPI v4b4(0x4bc), v4b3

    Begin block 0x4b8
    prev=[0x4b0], succ=[]
    =================================
    0x4b8: v4b8(0x0) = CONST 
    0x4bb: REVERT v4b8(0x0), v4b8(0x0)

    Begin block 0x4bc
    prev=[0x4b0], succ=[0x155e]
    =================================
    0x4be: v4be(0x4db) = CONST 
    0x4c1: v4c1(0x4) = CONST 
    0x4c4: v4c4 = CALLDATASIZE 
    0x4c5: v4c5 = SUB v4c4, v4c1(0x4)
    0x4c7: v4c7 = ADD v4c1(0x4), v4c5
    0x4cb: v4cb = CALLDATALOAD v4c1(0x4)
    0x4cd: v4cd(0x20) = CONST 
    0x4cf: v4cf(0x24) = ADD v4cd(0x20), v4c1(0x4)
    0x4d7: v4d7(0x155e) = CONST 
    0x4da: JUMP v4d7(0x155e)

    Begin block 0x155e
    prev=[0x4bc], succ=[0x15b8, 0x15bc]
    =================================
    0x155f: v155f(0x0) = CONST 
    0x1561: v1561(0x1) = CONST 
    0x1563: v1563(0x0) = CONST 
    0x1566: v1566 = SLOAD v1561(0x1)
    0x1568: v1568(0x100) = CONST 
    0x156b: v156b(0x1) = EXP v1568(0x100), v1563(0x0)
    0x156d: v156d = DIV v1566, v156b(0x1)
    0x156e: v156e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1583: v1583 = AND v156e(0xffffffffffffffffffffffffffffffffffffffff), v156d
    0x1584: v1584(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1599: v1599 = AND v1584(0xffffffffffffffffffffffffffffffffffffffff), v1583
    0x159a: v159a = CALLER 
    0x159b: v159b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15b0: v15b0 = AND v159b(0xffffffffffffffffffffffffffffffffffffffff), v159a
    0x15b1: v15b1 = EQ v15b0, v1599
    0x15b2: v15b2 = ISZERO v15b1
    0x15b3: v15b3 = ISZERO v15b2
    0x15b4: v15b4(0x15bc) = CONST 
    0x15b7: JUMPI v15b4(0x15bc), v15b3

    Begin block 0x15b8
    prev=[0x155e], succ=[]
    =================================
    0x15b8: v15b8(0x0) = CONST 
    0x15bb: REVERT v15b8(0x0), v15b8(0x0)

    Begin block 0x15bc
    prev=[0x155e], succ=[0x1606, 0x160a]
    =================================
    0x15bd: v15bd(0x2) = CONST 
    0x15bf: v15bf(0x0) = CONST 
    0x15c1: v15c1 = CALLER 
    0x15c2: v15c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d7: v15d7 = AND v15c2(0xffffffffffffffffffffffffffffffffffffffff), v15c1
    0x15d8: v15d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15ed: v15ed = AND v15d8(0xffffffffffffffffffffffffffffffffffffffff), v15d7
    0x15ef: MSTORE v15bf(0x0), v15ed
    0x15f0: v15f0(0x20) = CONST 
    0x15f2: v15f2(0x20) = ADD v15f0(0x20), v15bf(0x0)
    0x15f5: MSTORE v15f2(0x20), v15bd(0x2)
    0x15f6: v15f6(0x20) = CONST 
    0x15f8: v15f8(0x40) = ADD v15f6(0x20), v15f2(0x20)
    0x15f9: v15f9(0x0) = CONST 
    0x15fb: v15fb = SHA3 v15f9(0x0), v15f8(0x40)
    0x15fc: v15fc = SLOAD v15fb
    0x15fe: v15fe = GT v4cb, v15fc
    0x15ff: v15ff = ISZERO v15fe
    0x1600: v1600 = ISZERO v15ff
    0x1601: v1601 = ISZERO v1600
    0x1602: v1602(0x160a) = CONST 
    0x1605: JUMPI v1602(0x160a), v1601

    Begin block 0x1606
    prev=[0x15bc], succ=[]
    =================================
    0x1606: v1606(0x0) = CONST 
    0x1609: REVERT v1606(0x0), v1606(0x0)

    Begin block 0x160a
    prev=[0x15bc], succ=[0x165f]
    =================================
    0x160b: v160b = CALLER 
    0x160e: v160e(0x165f) = CONST 
    0x1612: v1612(0x2) = CONST 
    0x1614: v1614(0x0) = CONST 
    0x1617: v1617(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x162c: v162c = AND v1617(0xffffffffffffffffffffffffffffffffffffffff), v160b
    0x162d: v162d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1642: v1642 = AND v162d(0xffffffffffffffffffffffffffffffffffffffff), v162c
    0x1644: MSTORE v1614(0x0), v1642
    0x1645: v1645(0x20) = CONST 
    0x1647: v1647(0x20) = ADD v1645(0x20), v1614(0x0)
    0x164a: MSTORE v1647(0x20), v1612(0x2)
    0x164b: v164b(0x20) = CONST 
    0x164d: v164d(0x40) = ADD v164b(0x20), v1647(0x20)
    0x164e: v164e(0x0) = CONST 
    0x1650: v1650 = SHA3 v164e(0x0), v164d(0x40)
    0x1651: v1651 = SLOAD v1650
    0x1652: v1652(0x1f26) = CONST 
    0x1658: v1658(0xffffffff) = CONST 
    0x165d: v165d(0x1f26) = AND v1658(0xffffffff), v1652(0x1f26)
    0x165e: v165e_0 = CALLPRIVATE v165d(0x1f26), v4cb, v1651, v160e(0x165f)

    Begin block 0x165f
    prev=[0x160a], succ=[0x16b7]
    =================================
    0x1660: v1660(0x2) = CONST 
    0x1662: v1662(0x0) = CONST 
    0x1665: v1665(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x167a: v167a = AND v1665(0xffffffffffffffffffffffffffffffffffffffff), v160b
    0x167b: v167b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1690: v1690 = AND v167b(0xffffffffffffffffffffffffffffffffffffffff), v167a
    0x1692: MSTORE v1662(0x0), v1690
    0x1693: v1693(0x20) = CONST 
    0x1695: v1695(0x20) = ADD v1693(0x20), v1662(0x0)
    0x1698: MSTORE v1695(0x20), v1660(0x2)
    0x1699: v1699(0x20) = CONST 
    0x169b: v169b(0x40) = ADD v1699(0x20), v1695(0x20)
    0x169c: v169c(0x0) = CONST 
    0x169e: v169e = SHA3 v169c(0x0), v169b(0x40)
    0x16a1: SSTORE v169e, v165e_0
    0x16a3: v16a3(0x16b7) = CONST 
    0x16a7: v16a7(0x5) = CONST 
    0x16a9: v16a9 = SLOAD v16a7(0x5)
    0x16aa: v16aa(0x1f26) = CONST 
    0x16b0: v16b0(0xffffffff) = CONST 
    0x16b5: v16b5(0x1f26) = AND v16b0(0xffffffff), v16aa(0x1f26)
    0x16b6: v16b6_0 = CALLPRIVATE v16b5(0x1f26), v4cb, v16a9, v16a3(0x16b7)

    Begin block 0x16b7
    prev=[0x165f], succ=[0x16d2]
    =================================
    0x16b8: v16b8(0x5) = CONST 
    0x16bc: SSTORE v16b8(0x5), v16b6_0
    0x16be: v16be(0x16d2) = CONST 
    0x16c2: v16c2(0x8) = CONST 
    0x16c4: v16c4 = SLOAD v16c2(0x8)
    0x16c5: v16c5(0x1f26) = CONST 
    0x16cb: v16cb(0xffffffff) = CONST 
    0x16d0: v16d0(0x1f26) = AND v16cb(0xffffffff), v16c5(0x1f26)
    0x16d1: v16d1_0 = CALLPRIVATE v16d0(0x1f26), v4cb, v16c4, v16be(0x16d2)

    Begin block 0x16d2
    prev=[0x16b7], succ=[0x4db]
    =================================
    0x16d3: v16d3(0x8) = CONST 
    0x16d7: SSTORE v16d3(0x8), v16d1_0
    0x16da: v16da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16ef: v16ef = AND v16da(0xffffffffffffffffffffffffffffffffffffffff), v160b
    0x16f0: v16f0(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x1712: v1712(0x40) = CONST 
    0x1714: v1714 = MLOAD v1712(0x40)
    0x1718: MSTORE v1714, v4cb
    0x1719: v1719(0x20) = CONST 
    0x171b: v171b = ADD v1719(0x20), v1714
    0x171f: v171f(0x40) = CONST 
    0x1721: v1721 = MLOAD v171f(0x40)
    0x1724: v1724 = SUB v171b, v1721
    0x1726: LOG2 v1721, v1724, v16f0(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v16ef
    0x1729: JUMP v4be(0x4db)

    Begin block 0x4db
    prev=[0x16d2], succ=[]
    =================================
    0x4dc: STOP 

}

function buyToken(address,uint256)() public {
    Begin block 0x4dd
    prev=[], succ=[0x4e5, 0x4e9]
    =================================
    0x4de: v4de = CALLVALUE 
    0x4e0: v4e0 = ISZERO v4de
    0x4e1: v4e1(0x4e9) = CONST 
    0x4e4: JUMPI v4e1(0x4e9), v4e0

    Begin block 0x4e5
    prev=[0x4dd], succ=[]
    =================================
    0x4e5: v4e5(0x0) = CONST 
    0x4e8: REVERT v4e5(0x0), v4e5(0x0)

    Begin block 0x4e9
    prev=[0x4dd], succ=[0x528]
    =================================
    0x4eb: v4eb(0x528) = CONST 
    0x4ee: v4ee(0x4) = CONST 
    0x4f1: v4f1 = CALLDATASIZE 
    0x4f2: v4f2 = SUB v4f1, v4ee(0x4)
    0x4f4: v4f4 = ADD v4ee(0x4), v4f2
    0x4f8: v4f8 = CALLDATALOAD v4ee(0x4)
    0x4f9: v4f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x50e: v50e = AND v4f9(0xffffffffffffffffffffffffffffffffffffffff), v4f8
    0x510: v510(0x20) = CONST 
    0x512: v512(0x24) = ADD v510(0x20), v4ee(0x4)
    0x518: v518 = CALLDATALOAD v512(0x24)
    0x51a: v51a(0x20) = CONST 
    0x51c: v51c(0x44) = ADD v51a(0x20), v512(0x24)
    0x524: v524(0xb4e) = CONST 
    0x527: CALLPRIVATE v524(0xb4e), v518, v50e, v4eb(0x528)

    Begin block 0x528
    prev=[0x4e9], succ=[]
    =================================
    0x529: STOP 

}

function balanceOf(address)() public {
    Begin block 0x52a
    prev=[], succ=[0x532, 0x536]
    =================================
    0x52b: v52b = CALLVALUE 
    0x52d: v52d = ISZERO v52b
    0x52e: v52e(0x536) = CONST 
    0x531: JUMPI v52e(0x536), v52d

    Begin block 0x532
    prev=[0x52a], succ=[]
    =================================
    0x532: v532(0x0) = CONST 
    0x535: REVERT v532(0x0), v532(0x0)

    Begin block 0x536
    prev=[0x52a], succ=[0x172a]
    =================================
    0x538: v538(0x56b) = CONST 
    0x53b: v53b(0x4) = CONST 
    0x53e: v53e = CALLDATASIZE 
    0x53f: v53f = SUB v53e, v53b(0x4)
    0x541: v541 = ADD v53b(0x4), v53f
    0x545: v545 = CALLDATALOAD v53b(0x4)
    0x546: v546(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x55b: v55b = AND v546(0xffffffffffffffffffffffffffffffffffffffff), v545
    0x55d: v55d(0x20) = CONST 
    0x55f: v55f(0x24) = ADD v55d(0x20), v53b(0x4)
    0x567: v567(0x172a) = CONST 
    0x56a: JUMP v567(0x172a)

    Begin block 0x172a
    prev=[0x536], succ=[0x56b]
    =================================
    0x172b: v172b(0x0) = CONST 
    0x172d: v172d(0x2) = CONST 
    0x172f: v172f(0x0) = CONST 
    0x1732: v1732(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1747: v1747 = AND v1732(0xffffffffffffffffffffffffffffffffffffffff), v55b
    0x1748: v1748(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x175d: v175d = AND v1748(0xffffffffffffffffffffffffffffffffffffffff), v1747
    0x175f: MSTORE v172f(0x0), v175d
    0x1760: v1760(0x20) = CONST 
    0x1762: v1762(0x20) = ADD v1760(0x20), v172f(0x0)
    0x1765: MSTORE v1762(0x20), v172d(0x2)
    0x1766: v1766(0x20) = CONST 
    0x1768: v1768(0x40) = ADD v1766(0x20), v1762(0x20)
    0x1769: v1769(0x0) = CONST 
    0x176b: v176b = SHA3 v1769(0x0), v1768(0x40)
    0x176c: v176c = SLOAD v176b
    0x1772: JUMP v538(0x56b)

    Begin block 0x56b
    prev=[0x172a], succ=[]
    =================================
    0x56c: v56c(0x40) = CONST 
    0x56e: v56e = MLOAD v56c(0x40)
    0x572: MSTORE v56e, v176c
    0x573: v573(0x20) = CONST 
    0x575: v575 = ADD v573(0x20), v56e
    0x579: v579(0x40) = CONST 
    0x57b: v57b = MLOAD v579(0x40)
    0x57e: v57e = SUB v575, v57b
    0x580: RETURN v57b, v57e

}

function burnFrom(uint256,address)() public {
    Begin block 0x581
    prev=[], succ=[0x589, 0x58d]
    =================================
    0x582: v582 = CALLVALUE 
    0x584: v584 = ISZERO v582
    0x585: v585(0x58d) = CONST 
    0x588: JUMPI v585(0x58d), v584

    Begin block 0x589
    prev=[0x581], succ=[]
    =================================
    0x589: v589(0x0) = CONST 
    0x58c: REVERT v589(0x0), v589(0x0)

    Begin block 0x58d
    prev=[0x581], succ=[0x1773]
    =================================
    0x58f: v58f(0x5cc) = CONST 
    0x592: v592(0x4) = CONST 
    0x595: v595 = CALLDATASIZE 
    0x596: v596 = SUB v595, v592(0x4)
    0x598: v598 = ADD v592(0x4), v596
    0x59c: v59c = CALLDATALOAD v592(0x4)
    0x59e: v59e(0x20) = CONST 
    0x5a0: v5a0(0x24) = ADD v59e(0x20), v592(0x4)
    0x5a6: v5a6 = CALLDATALOAD v5a0(0x24)
    0x5a7: v5a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5bc: v5bc = AND v5a7(0xffffffffffffffffffffffffffffffffffffffff), v5a6
    0x5be: v5be(0x20) = CONST 
    0x5c0: v5c0(0x44) = ADD v5be(0x20), v5a0(0x24)
    0x5c8: v5c8(0x1773) = CONST 
    0x5cb: JUMP v5c8(0x1773)

    Begin block 0x1773
    prev=[0x58d], succ=[0x17cb, 0x17cf]
    =================================
    0x1774: v1774(0x1) = CONST 
    0x1776: v1776(0x0) = CONST 
    0x1779: v1779 = SLOAD v1774(0x1)
    0x177b: v177b(0x100) = CONST 
    0x177e: v177e(0x1) = EXP v177b(0x100), v1776(0x0)
    0x1780: v1780 = DIV v1779, v177e(0x1)
    0x1781: v1781(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1796: v1796 = AND v1781(0xffffffffffffffffffffffffffffffffffffffff), v1780
    0x1797: v1797(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ac: v17ac = AND v1797(0xffffffffffffffffffffffffffffffffffffffff), v1796
    0x17ad: v17ad = CALLER 
    0x17ae: v17ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17c3: v17c3 = AND v17ae(0xffffffffffffffffffffffffffffffffffffffff), v17ad
    0x17c4: v17c4 = EQ v17c3, v17ac
    0x17c5: v17c5 = ISZERO v17c4
    0x17c6: v17c6 = ISZERO v17c5
    0x17c7: v17c7(0x17cf) = CONST 
    0x17ca: JUMPI v17c7(0x17cf), v17c6

    Begin block 0x17cb
    prev=[0x1773], succ=[]
    =================================
    0x17cb: v17cb(0x0) = CONST 
    0x17ce: REVERT v17cb(0x0), v17cb(0x0)

    Begin block 0x17cf
    prev=[0x1773], succ=[0x1819, 0x181d]
    =================================
    0x17d0: v17d0(0x2) = CONST 
    0x17d2: v17d2(0x0) = CONST 
    0x17d5: v17d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ea: v17ea = AND v17d5(0xffffffffffffffffffffffffffffffffffffffff), v5bc
    0x17eb: v17eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1800: v1800 = AND v17eb(0xffffffffffffffffffffffffffffffffffffffff), v17ea
    0x1802: MSTORE v17d2(0x0), v1800
    0x1803: v1803(0x20) = CONST 
    0x1805: v1805(0x20) = ADD v1803(0x20), v17d2(0x0)
    0x1808: MSTORE v1805(0x20), v17d0(0x2)
    0x1809: v1809(0x20) = CONST 
    0x180b: v180b(0x40) = ADD v1809(0x20), v1805(0x20)
    0x180c: v180c(0x0) = CONST 
    0x180e: v180e = SHA3 v180c(0x0), v180b(0x40)
    0x180f: v180f = SLOAD v180e
    0x1811: v1811 = GT v59c, v180f
    0x1812: v1812 = ISZERO v1811
    0x1813: v1813 = ISZERO v1812
    0x1814: v1814 = ISZERO v1813
    0x1815: v1815(0x181d) = CONST 
    0x1818: JUMPI v1815(0x181d), v1814

    Begin block 0x1819
    prev=[0x17cf], succ=[]
    =================================
    0x1819: v1819(0x0) = CONST 
    0x181c: REVERT v1819(0x0), v1819(0x0)

    Begin block 0x181d
    prev=[0x17cf], succ=[0x186f]
    =================================
    0x181e: v181e(0x186f) = CONST 
    0x1822: v1822(0x2) = CONST 
    0x1824: v1824(0x0) = CONST 
    0x1827: v1827(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x183c: v183c = AND v1827(0xffffffffffffffffffffffffffffffffffffffff), v5bc
    0x183d: v183d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1852: v1852 = AND v183d(0xffffffffffffffffffffffffffffffffffffffff), v183c
    0x1854: MSTORE v1824(0x0), v1852
    0x1855: v1855(0x20) = CONST 
    0x1857: v1857(0x20) = ADD v1855(0x20), v1824(0x0)
    0x185a: MSTORE v1857(0x20), v1822(0x2)
    0x185b: v185b(0x20) = CONST 
    0x185d: v185d(0x40) = ADD v185b(0x20), v1857(0x20)
    0x185e: v185e(0x0) = CONST 
    0x1860: v1860 = SHA3 v185e(0x0), v185d(0x40)
    0x1861: v1861 = SLOAD v1860
    0x1862: v1862(0x1f26) = CONST 
    0x1868: v1868(0xffffffff) = CONST 
    0x186d: v186d(0x1f26) = AND v1868(0xffffffff), v1862(0x1f26)
    0x186e: v186e_0 = CALLPRIVATE v186d(0x1f26), v59c, v1861, v181e(0x186f)

    Begin block 0x186f
    prev=[0x181d], succ=[0x18c7]
    =================================
    0x1870: v1870(0x2) = CONST 
    0x1872: v1872(0x0) = CONST 
    0x1875: v1875(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x188a: v188a = AND v1875(0xffffffffffffffffffffffffffffffffffffffff), v5bc
    0x188b: v188b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18a0: v18a0 = AND v188b(0xffffffffffffffffffffffffffffffffffffffff), v188a
    0x18a2: MSTORE v1872(0x0), v18a0
    0x18a3: v18a3(0x20) = CONST 
    0x18a5: v18a5(0x20) = ADD v18a3(0x20), v1872(0x0)
    0x18a8: MSTORE v18a5(0x20), v1870(0x2)
    0x18a9: v18a9(0x20) = CONST 
    0x18ab: v18ab(0x40) = ADD v18a9(0x20), v18a5(0x20)
    0x18ac: v18ac(0x0) = CONST 
    0x18ae: v18ae = SHA3 v18ac(0x0), v18ab(0x40)
    0x18b1: SSTORE v18ae, v186e_0
    0x18b3: v18b3(0x18c7) = CONST 
    0x18b7: v18b7(0x5) = CONST 
    0x18b9: v18b9 = SLOAD v18b7(0x5)
    0x18ba: v18ba(0x1f26) = CONST 
    0x18c0: v18c0(0xffffffff) = CONST 
    0x18c5: v18c5(0x1f26) = AND v18c0(0xffffffff), v18ba(0x1f26)
    0x18c6: v18c6_0 = CALLPRIVATE v18c5(0x1f26), v59c, v18b9, v18b3(0x18c7)

    Begin block 0x18c7
    prev=[0x186f], succ=[0x18e2]
    =================================
    0x18c8: v18c8(0x5) = CONST 
    0x18cc: SSTORE v18c8(0x5), v18c6_0
    0x18ce: v18ce(0x18e2) = CONST 
    0x18d2: v18d2(0x8) = CONST 
    0x18d4: v18d4 = SLOAD v18d2(0x8)
    0x18d5: v18d5(0x1f26) = CONST 
    0x18db: v18db(0xffffffff) = CONST 
    0x18e0: v18e0(0x1f26) = AND v18db(0xffffffff), v18d5(0x1f26)
    0x18e1: v18e1_0 = CALLPRIVATE v18e0(0x1f26), v59c, v18d4, v18ce(0x18e2)

    Begin block 0x18e2
    prev=[0x18c7], succ=[0x5cc]
    =================================
    0x18e3: v18e3(0x8) = CONST 
    0x18e7: SSTORE v18e3(0x8), v18e1_0
    0x18ea: v18ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18ff: v18ff = AND v18ea(0xffffffffffffffffffffffffffffffffffffffff), v5bc
    0x1900: v1900(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x1922: v1922(0x40) = CONST 
    0x1924: v1924 = MLOAD v1922(0x40)
    0x1928: MSTORE v1924, v59c
    0x1929: v1929(0x20) = CONST 
    0x192b: v192b = ADD v1929(0x20), v1924
    0x192f: v192f(0x40) = CONST 
    0x1931: v1931 = MLOAD v192f(0x40)
    0x1934: v1934 = SUB v192b, v1931
    0x1936: LOG2 v1931, v1934, v1900(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v18ff
    0x1939: JUMP v58f(0x5cc)

    Begin block 0x5cc
    prev=[0x18e2], succ=[]
    =================================
    0x5cd: STOP 

}

function symbol()() public {
    Begin block 0x5ce
    prev=[], succ=[0x5d6, 0x5da]
    =================================
    0x5cf: v5cf = CALLVALUE 
    0x5d1: v5d1 = ISZERO v5cf
    0x5d2: v5d2(0x5da) = CONST 
    0x5d5: JUMPI v5d2(0x5da), v5d1

    Begin block 0x5d6
    prev=[0x5ce], succ=[]
    =================================
    0x5d6: v5d6(0x0) = CONST 
    0x5d9: REVERT v5d6(0x0), v5d6(0x0)

    Begin block 0x5da
    prev=[0x5ce], succ=[0x193a]
    =================================
    0x5dc: v5dc(0x5e3) = CONST 
    0x5df: v5df(0x193a) = CONST 
    0x5e2: JUMP v5df(0x193a)

    Begin block 0x193a
    prev=[0x5da], succ=[0x5e3]
    =================================
    0x193b: v193b(0x40) = CONST 
    0x193e: v193e = MLOAD v193b(0x40)
    0x1941: v1941 = ADD v193e, v193b(0x40)
    0x1942: v1942(0x40) = CONST 
    0x1944: MSTORE v1942(0x40), v1941
    0x1946: v1946(0x3) = CONST 
    0x1949: MSTORE v193e, v1946(0x3)
    0x194a: v194a(0x20) = CONST 
    0x194c: v194c = ADD v194a(0x20), v193e
    0x194d: v194d(0x414d500000000000000000000000000000000000000000000000000000000000) = CONST 
    0x196f: MSTORE v194c, v194d(0x414d500000000000000000000000000000000000000000000000000000000000)
    0x1972: JUMP v5dc(0x5e3)

    Begin block 0x5e3
    prev=[0x193a], succ=[0x608]
    =================================
    0x5e4: v5e4(0x40) = CONST 
    0x5e6: v5e6 = MLOAD v5e4(0x40)
    0x5e9: v5e9(0x20) = CONST 
    0x5eb: v5eb = ADD v5e9(0x20), v5e6
    0x5ee: v5ee = SUB v5eb, v5e6
    0x5f0: MSTORE v5e6, v5ee
    0x5f4: v5f4 = MLOAD v193e
    0x5f6: MSTORE v5eb, v5f4
    0x5f7: v5f7(0x20) = CONST 
    0x5f9: v5f9 = ADD v5f7(0x20), v5eb
    0x5fd: v5fd = MLOAD v193e
    0x5ff: v5ff(0x20) = CONST 
    0x601: v601 = ADD v5ff(0x20), v193e
    0x606: v606(0x0) = CONST 
    0x66f4: v66f4(0x608) = CONST 
    0x6714: JUMP v66f4(0x608)

    Begin block 0x608
    prev=[0x5e3, 0x611], succ=[0x611, 0x623]
    =================================
    0x608_0x0: v608_0 = PHI v606(0x0), v61c
    0x60b: v60b = LT v608_0, v5fd
    0x60c: v60c = ISZERO v60b
    0x60d: v60d(0x623) = CONST 
    0x610: JUMPI v60d(0x623), v60c

    Begin block 0x611
    prev=[0x608], succ=[0x608]
    =================================
    0x611_0x0: v611_0 = PHI v606(0x0), v61c
    0x613: v613 = ADD v601, v611_0
    0x614: v614 = MLOAD v613
    0x617: v617 = ADD v5f9, v611_0
    0x618: MSTORE v617, v614
    0x619: v619(0x20) = CONST 
    0x61c: v61c = ADD v611_0, v619(0x20)
    0x61f: v61f(0x608) = CONST 
    0x622: JUMP v61f(0x608)

    Begin block 0x623
    prev=[0x608], succ=[0x637, 0x650]
    =================================
    0x62c: v62c = ADD v5fd, v5f9
    0x62e: v62e(0x1f) = CONST 
    0x630: v630 = AND v62e(0x1f), v5fd
    0x632: v632 = ISZERO v630
    0x633: v633(0x650) = CONST 
    0x636: JUMPI v633(0x650), v632

    Begin block 0x637
    prev=[0x623], succ=[0x650]
    =================================
    0x639: v639 = SUB v62c, v630
    0x63b: v63b = MLOAD v639
    0x63c: v63c(0x1) = CONST 
    0x63f: v63f(0x20) = CONST 
    0x641: v641 = SUB v63f(0x20), v630
    0x642: v642(0x100) = CONST 
    0x645: v645 = EXP v642(0x100), v641
    0x646: v646 = SUB v645, v63c(0x1)
    0x647: v647 = NOT v646
    0x648: v648 = AND v647, v63b
    0x64a: MSTORE v639, v648
    0x64b: v64b(0x20) = CONST 
    0x64d: v64d = ADD v64b(0x20), v639
    0x70f4: v70f4(0x650) = CONST 
    0x7114: JUMP v70f4(0x650)

    Begin block 0x650
    prev=[0x623, 0x637], succ=[]
    =================================
    0x650_0x1: v650_1 = PHI v62c, v64d
    0x656: v656(0x40) = CONST 
    0x658: v658 = MLOAD v656(0x40)
    0x65b: v65b = SUB v650_1, v658
    0x65d: RETURN v658, v65b

}

function finishDistribution()() public {
    Begin block 0x65e
    prev=[], succ=[0x666, 0x66a]
    =================================
    0x65f: v65f = CALLVALUE 
    0x661: v661 = ISZERO v65f
    0x662: v662(0x66a) = CONST 
    0x665: JUMPI v662(0x66a), v661

    Begin block 0x666
    prev=[0x65e], succ=[]
    =================================
    0x666: v666(0x0) = CONST 
    0x669: REVERT v666(0x0), v666(0x0)

    Begin block 0x66a
    prev=[0x65e], succ=[0x1973]
    =================================
    0x66c: v66c(0x673) = CONST 
    0x66f: v66f(0x1973) = CONST 
    0x672: JUMP v66f(0x1973)

    Begin block 0x1973
    prev=[0x66a], succ=[0x19cd, 0x19d1]
    =================================
    0x1974: v1974(0x0) = CONST 
    0x1976: v1976(0x1) = CONST 
    0x1978: v1978(0x0) = CONST 
    0x197b: v197b = SLOAD v1976(0x1)
    0x197d: v197d(0x100) = CONST 
    0x1980: v1980(0x1) = EXP v197d(0x100), v1978(0x0)
    0x1982: v1982 = DIV v197b, v1980(0x1)
    0x1983: v1983(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1998: v1998 = AND v1983(0xffffffffffffffffffffffffffffffffffffffff), v1982
    0x1999: v1999(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19ae: v19ae = AND v1999(0xffffffffffffffffffffffffffffffffffffffff), v1998
    0x19af: v19af = CALLER 
    0x19b0: v19b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19c5: v19c5 = AND v19b0(0xffffffffffffffffffffffffffffffffffffffff), v19af
    0x19c6: v19c6 = EQ v19c5, v19ae
    0x19c7: v19c7 = ISZERO v19c6
    0x19c8: v19c8 = ISZERO v19c7
    0x19c9: v19c9(0x19d1) = CONST 
    0x19cc: JUMPI v19c9(0x19d1), v19c8

    Begin block 0x19cd
    prev=[0x1973], succ=[]
    =================================
    0x19cd: v19cd(0x0) = CONST 
    0x19d0: REVERT v19cd(0x0), v19cd(0x0)

    Begin block 0x19d1
    prev=[0x1973], succ=[0x19e9, 0x19ed]
    =================================
    0x19d2: v19d2(0xa) = CONST 
    0x19d4: v19d4(0x0) = CONST 
    0x19d7: v19d7 = SLOAD v19d2(0xa)
    0x19d9: v19d9(0x100) = CONST 
    0x19dc: v19dc(0x1) = EXP v19d9(0x100), v19d4(0x0)
    0x19de: v19de = DIV v19d7, v19dc(0x1)
    0x19df: v19df(0xff) = CONST 
    0x19e1: v19e1 = AND v19df(0xff), v19de
    0x19e2: v19e2 = ISZERO v19e1
    0x19e3: v19e3 = ISZERO v19e2
    0x19e4: v19e4 = ISZERO v19e3
    0x19e5: v19e5(0x19ed) = CONST 
    0x19e8: JUMPI v19e5(0x19ed), v19e4

    Begin block 0x19e9
    prev=[0x19d1], succ=[]
    =================================
    0x19e9: v19e9(0x0) = CONST 
    0x19ec: REVERT v19e9(0x0), v19e9(0x0)

    Begin block 0x19ed
    prev=[0x19d1], succ=[0x673]
    =================================
    0x19ee: v19ee(0x1) = CONST 
    0x19f0: v19f0(0xa) = CONST 
    0x19f2: v19f2(0x0) = CONST 
    0x19f4: v19f4(0x100) = CONST 
    0x19f7: v19f7(0x1) = EXP v19f4(0x100), v19f2(0x0)
    0x19f9: v19f9 = SLOAD v19f0(0xa)
    0x19fb: v19fb(0xff) = CONST 
    0x19fd: v19fd(0xff) = MUL v19fb(0xff), v19f7(0x1)
    0x19fe: v19fe(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v19fd(0xff)
    0x19ff: v19ff = AND v19fe(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v19f9
    0x1a02: v1a02(0x0) = ISZERO v19ee(0x1)
    0x1a03: v1a03(0x1) = ISZERO v1a02(0x0)
    0x1a04: v1a04(0x1) = MUL v1a03(0x1), v19f7(0x1)
    0x1a05: v1a05 = OR v1a04(0x1), v19ff
    0x1a07: SSTORE v19f0(0xa), v1a05
    0x1a09: v1a09(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc) = CONST 
    0x1a2a: v1a2a(0x40) = CONST 
    0x1a2c: v1a2c = MLOAD v1a2a(0x40)
    0x1a2d: v1a2d(0x40) = CONST 
    0x1a2f: v1a2f = MLOAD v1a2d(0x40)
    0x1a32: v1a32 = SUB v1a2c, v1a2f
    0x1a34: LOG1 v1a2f, v1a32, v1a09(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc)
    0x1a35: v1a35(0x1) = CONST 
    0x1a3a: JUMP v66c(0x673)

    Begin block 0x673
    prev=[0x19ed], succ=[]
    =================================
    0x674: v674(0x40) = CONST 
    0x676: v676 = MLOAD v674(0x40)
    0x679: v679 = ISZERO v1a35(0x1)
    0x67a: v67a = ISZERO v679
    0x67b: v67b = ISZERO v67a
    0x67c: v67c = ISZERO v67b
    0x67e: MSTORE v676, v67c
    0x67f: v67f(0x20) = CONST 
    0x681: v681 = ADD v67f(0x20), v676
    0x685: v685(0x40) = CONST 
    0x687: v687 = MLOAD v685(0x40)
    0x68a: v68a = SUB v681, v687
    0x68c: RETURN v687, v68a

}

function transfer(address,uint256)() public {
    Begin block 0x68d
    prev=[], succ=[0x695, 0x699]
    =================================
    0x68e: v68e = CALLVALUE 
    0x690: v690 = ISZERO v68e
    0x691: v691(0x699) = CONST 
    0x694: JUMPI v691(0x699), v690

    Begin block 0x695
    prev=[0x68d], succ=[]
    =================================
    0x695: v695(0x0) = CONST 
    0x698: REVERT v695(0x0), v695(0x0)

    Begin block 0x699
    prev=[0x68d], succ=[0x1a3b]
    =================================
    0x69b: v69b(0x6d8) = CONST 
    0x69e: v69e(0x4) = CONST 
    0x6a1: v6a1 = CALLDATASIZE 
    0x6a2: v6a2 = SUB v6a1, v69e(0x4)
    0x6a4: v6a4 = ADD v69e(0x4), v6a2
    0x6a8: v6a8 = CALLDATALOAD v69e(0x4)
    0x6a9: v6a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6be: v6be = AND v6a9(0xffffffffffffffffffffffffffffffffffffffff), v6a8
    0x6c0: v6c0(0x20) = CONST 
    0x6c2: v6c2(0x24) = ADD v6c0(0x20), v69e(0x4)
    0x6c8: v6c8 = CALLDATALOAD v6c2(0x24)
    0x6ca: v6ca(0x20) = CONST 
    0x6cc: v6cc(0x44) = ADD v6ca(0x20), v6c2(0x24)
    0x6d4: v6d4(0x1a3b) = CONST 
    0x6d7: JUMP v6d4(0x1a3b)

    Begin block 0x1a3b
    prev=[0x699], succ=[0x1a51, 0x1a52]
    =================================
    0x1a3c: v1a3c(0x0) = CONST 
    0x1a3e: v1a3e(0x40) = CONST 
    0x1a40: v1a40(0x4) = CONST 
    0x1a43: v1a43(0x44) = ADD v1a3e(0x40), v1a40(0x4)
    0x1a44: v1a44(0x0) = CONST 
    0x1a46: v1a46 = CALLDATASIZE 
    0x1a49: v1a49 = LT v1a46, v1a43(0x44)
    0x1a4a: v1a4a = ISZERO v1a49
    0x1a4b: v1a4b = ISZERO v1a4a
    0x1a4c: v1a4c = ISZERO v1a4b
    0x1a4d: v1a4d(0x1a52) = CONST 
    0x1a50: JUMPI v1a4d(0x1a52), v1a4c

    Begin block 0x1a51
    prev=[0x1a3b], succ=[]
    =================================
    0x1a51: THROW 

    Begin block 0x1a52
    prev=[0x1a3b], succ=[0x1a8a, 0x1a8e]
    =================================
    0x1a53: v1a53(0x0) = CONST 
    0x1a55: v1a55(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a6a: v1a6a(0x0) = AND v1a55(0xffffffffffffffffffffffffffffffffffffffff), v1a53(0x0)
    0x1a6c: v1a6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a81: v1a81 = AND v1a6c(0xffffffffffffffffffffffffffffffffffffffff), v6be
    0x1a82: v1a82 = EQ v1a81, v1a6a(0x0)
    0x1a83: v1a83 = ISZERO v1a82
    0x1a84: v1a84 = ISZERO v1a83
    0x1a85: v1a85 = ISZERO v1a84
    0x1a86: v1a86(0x1a8e) = CONST 
    0x1a89: JUMPI v1a86(0x1a8e), v1a85

    Begin block 0x1a8a
    prev=[0x1a52], succ=[]
    =================================
    0x1a8a: v1a8a(0x0) = CONST 
    0x1a8d: REVERT v1a8a(0x0), v1a8a(0x0)

    Begin block 0x1a8e
    prev=[0x1a52], succ=[0x1ad8, 0x1adc]
    =================================
    0x1a8f: v1a8f(0x2) = CONST 
    0x1a91: v1a91(0x0) = CONST 
    0x1a93: v1a93 = CALLER 
    0x1a94: v1a94(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aa9: v1aa9 = AND v1a94(0xffffffffffffffffffffffffffffffffffffffff), v1a93
    0x1aaa: v1aaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1abf: v1abf = AND v1aaa(0xffffffffffffffffffffffffffffffffffffffff), v1aa9
    0x1ac1: MSTORE v1a91(0x0), v1abf
    0x1ac2: v1ac2(0x20) = CONST 
    0x1ac4: v1ac4(0x20) = ADD v1ac2(0x20), v1a91(0x0)
    0x1ac7: MSTORE v1ac4(0x20), v1a8f(0x2)
    0x1ac8: v1ac8(0x20) = CONST 
    0x1aca: v1aca(0x40) = ADD v1ac8(0x20), v1ac4(0x20)
    0x1acb: v1acb(0x0) = CONST 
    0x1acd: v1acd = SHA3 v1acb(0x0), v1aca(0x40)
    0x1ace: v1ace = SLOAD v1acd
    0x1ad0: v1ad0 = GT v6c8, v1ace
    0x1ad1: v1ad1 = ISZERO v1ad0
    0x1ad2: v1ad2 = ISZERO v1ad1
    0x1ad3: v1ad3 = ISZERO v1ad2
    0x1ad4: v1ad4(0x1adc) = CONST 
    0x1ad7: JUMPI v1ad4(0x1adc), v1ad3

    Begin block 0x1ad8
    prev=[0x1a8e], succ=[]
    =================================
    0x1ad8: v1ad8(0x0) = CONST 
    0x1adb: REVERT v1ad8(0x0), v1ad8(0x0)

    Begin block 0x1adc
    prev=[0x1a8e], succ=[0x1b2e]
    =================================
    0x1add: v1add(0x1b2e) = CONST 
    0x1ae1: v1ae1(0x2) = CONST 
    0x1ae3: v1ae3(0x0) = CONST 
    0x1ae5: v1ae5 = CALLER 
    0x1ae6: v1ae6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1afb: v1afb = AND v1ae6(0xffffffffffffffffffffffffffffffffffffffff), v1ae5
    0x1afc: v1afc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b11: v1b11 = AND v1afc(0xffffffffffffffffffffffffffffffffffffffff), v1afb
    0x1b13: MSTORE v1ae3(0x0), v1b11
    0x1b14: v1b14(0x20) = CONST 
    0x1b16: v1b16(0x20) = ADD v1b14(0x20), v1ae3(0x0)
    0x1b19: MSTORE v1b16(0x20), v1ae1(0x2)
    0x1b1a: v1b1a(0x20) = CONST 
    0x1b1c: v1b1c(0x40) = ADD v1b1a(0x20), v1b16(0x20)
    0x1b1d: v1b1d(0x0) = CONST 
    0x1b1f: v1b1f = SHA3 v1b1d(0x0), v1b1c(0x40)
    0x1b20: v1b20 = SLOAD v1b1f
    0x1b21: v1b21(0x1f26) = CONST 
    0x1b27: v1b27(0xffffffff) = CONST 
    0x1b2c: v1b2c(0x1f26) = AND v1b27(0xffffffff), v1b21(0x1f26)
    0x1b2d: v1b2d_0 = CALLPRIVATE v1b2c(0x1f26), v6c8, v1b20, v1add(0x1b2e)

    Begin block 0x1b2e
    prev=[0x1adc], succ=[0x1bc3]
    =================================
    0x1b2f: v1b2f(0x2) = CONST 
    0x1b31: v1b31(0x0) = CONST 
    0x1b33: v1b33 = CALLER 
    0x1b34: v1b34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b49: v1b49 = AND v1b34(0xffffffffffffffffffffffffffffffffffffffff), v1b33
    0x1b4a: v1b4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b5f: v1b5f = AND v1b4a(0xffffffffffffffffffffffffffffffffffffffff), v1b49
    0x1b61: MSTORE v1b31(0x0), v1b5f
    0x1b62: v1b62(0x20) = CONST 
    0x1b64: v1b64(0x20) = ADD v1b62(0x20), v1b31(0x0)
    0x1b67: MSTORE v1b64(0x20), v1b2f(0x2)
    0x1b68: v1b68(0x20) = CONST 
    0x1b6a: v1b6a(0x40) = ADD v1b68(0x20), v1b64(0x20)
    0x1b6b: v1b6b(0x0) = CONST 
    0x1b6d: v1b6d = SHA3 v1b6b(0x0), v1b6a(0x40)
    0x1b70: SSTORE v1b6d, v1b2d_0
    0x1b72: v1b72(0x1bc3) = CONST 
    0x1b76: v1b76(0x2) = CONST 
    0x1b78: v1b78(0x0) = CONST 
    0x1b7b: v1b7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b90: v1b90 = AND v1b7b(0xffffffffffffffffffffffffffffffffffffffff), v6be
    0x1b91: v1b91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ba6: v1ba6 = AND v1b91(0xffffffffffffffffffffffffffffffffffffffff), v1b90
    0x1ba8: MSTORE v1b78(0x0), v1ba6
    0x1ba9: v1ba9(0x20) = CONST 
    0x1bab: v1bab(0x20) = ADD v1ba9(0x20), v1b78(0x0)
    0x1bae: MSTORE v1bab(0x20), v1b76(0x2)
    0x1baf: v1baf(0x20) = CONST 
    0x1bb1: v1bb1(0x40) = ADD v1baf(0x20), v1bab(0x20)
    0x1bb2: v1bb2(0x0) = CONST 
    0x1bb4: v1bb4 = SHA3 v1bb2(0x0), v1bb1(0x40)
    0x1bb5: v1bb5 = SLOAD v1bb4
    0x1bb6: v1bb6(0x1f0a) = CONST 
    0x1bbc: v1bbc(0xffffffff) = CONST 
    0x1bc1: v1bc1(0x1f0a) = AND v1bbc(0xffffffff), v1bb6(0x1f0a)
    0x1bc2: v1bc2_0 = CALLPRIVATE v1bc1(0x1f0a), v6c8, v1bb5, v1b72(0x1bc3)

    Begin block 0x1bc3
    prev=[0x1b2e], succ=[0x6d8]
    =================================
    0x1bc4: v1bc4(0x2) = CONST 
    0x1bc6: v1bc6(0x0) = CONST 
    0x1bc9: v1bc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bde: v1bde = AND v1bc9(0xffffffffffffffffffffffffffffffffffffffff), v6be
    0x1bdf: v1bdf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bf4: v1bf4 = AND v1bdf(0xffffffffffffffffffffffffffffffffffffffff), v1bde
    0x1bf6: MSTORE v1bc6(0x0), v1bf4
    0x1bf7: v1bf7(0x20) = CONST 
    0x1bf9: v1bf9(0x20) = ADD v1bf7(0x20), v1bc6(0x0)
    0x1bfc: MSTORE v1bf9(0x20), v1bc4(0x2)
    0x1bfd: v1bfd(0x20) = CONST 
    0x1bff: v1bff(0x40) = ADD v1bfd(0x20), v1bf9(0x20)
    0x1c00: v1c00(0x0) = CONST 
    0x1c02: v1c02 = SHA3 v1c00(0x0), v1bff(0x40)
    0x1c05: SSTORE v1c02, v1bc2_0
    0x1c08: v1c08(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c1d: v1c1d = AND v1c08(0xffffffffffffffffffffffffffffffffffffffff), v6be
    0x1c1e: v1c1e = CALLER 
    0x1c1f: v1c1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c34: v1c34 = AND v1c1f(0xffffffffffffffffffffffffffffffffffffffff), v1c1e
    0x1c35: v1c35(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1c57: v1c57(0x40) = CONST 
    0x1c59: v1c59 = MLOAD v1c57(0x40)
    0x1c5d: MSTORE v1c59, v6c8
    0x1c5e: v1c5e(0x20) = CONST 
    0x1c60: v1c60 = ADD v1c5e(0x20), v1c59
    0x1c64: v1c64(0x40) = CONST 
    0x1c66: v1c66 = MLOAD v1c64(0x40)
    0x1c69: v1c69 = SUB v1c60, v1c66
    0x1c6b: LOG3 v1c66, v1c69, v1c35(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1c34, v1c1d
    0x1c6c: v1c6c(0x1) = CONST 
    0x1c75: JUMP v69b(0x6d8)

    Begin block 0x6d8
    prev=[0x1bc3], succ=[]
    =================================
    0x6d9: v6d9(0x40) = CONST 
    0x6db: v6db = MLOAD v6d9(0x40)
    0x6de: v6de = ISZERO v1c6c(0x1)
    0x6df: v6df = ISZERO v6de
    0x6e0: v6e0 = ISZERO v6df
    0x6e1: v6e1 = ISZERO v6e0
    0x6e3: MSTORE v6db, v6e1
    0x6e4: v6e4(0x20) = CONST 
    0x6e6: v6e6 = ADD v6e4(0x20), v6db
    0x6ea: v6ea(0x40) = CONST 
    0x6ec: v6ec = MLOAD v6ea(0x40)
    0x6ef: v6ef = SUB v6e6, v6ec
    0x6f1: RETURN v6ec, v6ef

}

function distributionFinished()() public {
    Begin block 0x6f2
    prev=[], succ=[0x6fa, 0x6fe]
    =================================
    0x6f3: v6f3 = CALLVALUE 
    0x6f5: v6f5 = ISZERO v6f3
    0x6f6: v6f6(0x6fe) = CONST 
    0x6f9: JUMPI v6f6(0x6fe), v6f5

    Begin block 0x6fa
    prev=[0x6f2], succ=[]
    =================================
    0x6fa: v6fa(0x0) = CONST 
    0x6fd: REVERT v6fa(0x0), v6fa(0x0)

    Begin block 0x6fe
    prev=[0x6f2], succ=[0x1c76]
    =================================
    0x700: v700(0x707) = CONST 
    0x703: v703(0x1c76) = CONST 
    0x706: JUMP v703(0x1c76)

    Begin block 0x1c76
    prev=[0x6fe], succ=[0x707]
    =================================
    0x1c77: v1c77(0xa) = CONST 
    0x1c79: v1c79(0x0) = CONST 
    0x1c7c: v1c7c = SLOAD v1c77(0xa)
    0x1c7e: v1c7e(0x100) = CONST 
    0x1c81: v1c81(0x1) = EXP v1c7e(0x100), v1c79(0x0)
    0x1c83: v1c83 = DIV v1c7c, v1c81(0x1)
    0x1c84: v1c84(0xff) = CONST 
    0x1c86: v1c86 = AND v1c84(0xff), v1c83
    0x1c88: JUMP v700(0x707)

    Begin block 0x707
    prev=[0x1c76], succ=[]
    =================================
    0x708: v708(0x40) = CONST 
    0x70a: v70a = MLOAD v708(0x40)
    0x70d: v70d = ISZERO v1c86
    0x70e: v70e = ISZERO v70d
    0x70f: v70f = ISZERO v70e
    0x710: v710 = ISZERO v70f
    0x712: MSTORE v70a, v710
    0x713: v713(0x20) = CONST 
    0x715: v715 = ADD v713(0x20), v70a
    0x719: v719(0x40) = CONST 
    0x71b: v71b = MLOAD v719(0x40)
    0x71e: v71e = SUB v715, v71b
    0x720: RETURN v71b, v71e

}

function getTokenBalance(address,address)() public {
    Begin block 0x721
    prev=[], succ=[0x729, 0x72d]
    =================================
    0x722: v722 = CALLVALUE 
    0x724: v724 = ISZERO v722
    0x725: v725(0x72d) = CONST 
    0x728: JUMPI v725(0x72d), v724

    Begin block 0x729
    prev=[0x721], succ=[]
    =================================
    0x729: v729(0x0) = CONST 
    0x72c: REVERT v729(0x0), v729(0x0)

    Begin block 0x72d
    prev=[0x721], succ=[0x1c89]
    =================================
    0x72f: v72f(0x782) = CONST 
    0x732: v732(0x4) = CONST 
    0x735: v735 = CALLDATASIZE 
    0x736: v736 = SUB v735, v732(0x4)
    0x738: v738 = ADD v732(0x4), v736
    0x73c: v73c = CALLDATALOAD v732(0x4)
    0x73d: v73d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x752: v752 = AND v73d(0xffffffffffffffffffffffffffffffffffffffff), v73c
    0x754: v754(0x20) = CONST 
    0x756: v756(0x24) = ADD v754(0x20), v732(0x4)
    0x75c: v75c = CALLDATALOAD v756(0x24)
    0x75d: v75d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x772: v772 = AND v75d(0xffffffffffffffffffffffffffffffffffffffff), v75c
    0x774: v774(0x20) = CONST 
    0x776: v776(0x44) = ADD v774(0x20), v756(0x24)
    0x77e: v77e(0x1c89) = CONST 
    0x781: JUMP v77e(0x1c89)

    Begin block 0x1c89
    prev=[0x72d], succ=[0x1d28, 0x1d2c]
    =================================
    0x1c8a: v1c8a(0x0) = CONST 
    0x1c8d: v1c8d(0x0) = CONST 
    0x1c93: v1c93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ca8: v1ca8 = AND v1c93(0xffffffffffffffffffffffffffffffffffffffff), v752
    0x1ca9: v1ca9(0x70a08231) = CONST 
    0x1caf: v1caf(0x40) = CONST 
    0x1cb1: v1cb1 = MLOAD v1caf(0x40)
    0x1cb3: v1cb3(0xffffffff) = CONST 
    0x1cb8: v1cb8(0x70a08231) = AND v1cb3(0xffffffff), v1ca9(0x70a08231)
    0x1cb9: v1cb9(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1cd7: v1cd7(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1cb9(0x100000000000000000000000000000000000000000000000000000000), v1cb8(0x70a08231)
    0x1cd9: MSTORE v1cb1, v1cd7(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1cda: v1cda(0x4) = CONST 
    0x1cdc: v1cdc = ADD v1cda(0x4), v1cb1
    0x1cdf: v1cdf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cf4: v1cf4 = AND v1cdf(0xffffffffffffffffffffffffffffffffffffffff), v772
    0x1cf5: v1cf5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d0a: v1d0a = AND v1cf5(0xffffffffffffffffffffffffffffffffffffffff), v1cf4
    0x1d0c: MSTORE v1cdc, v1d0a
    0x1d0d: v1d0d(0x20) = CONST 
    0x1d0f: v1d0f = ADD v1d0d(0x20), v1cdc
    0x1d13: v1d13(0x20) = CONST 
    0x1d15: v1d15(0x40) = CONST 
    0x1d17: v1d17 = MLOAD v1d15(0x40)
    0x1d1a: v1d1a = SUB v1d0f, v1d17
    0x1d1c: v1d1c(0x0) = CONST 
    0x1d20: v1d20 = EXTCODESIZE v1ca8
    0x1d21: v1d21 = ISZERO v1d20
    0x1d23: v1d23 = ISZERO v1d21
    0x1d24: v1d24(0x1d2c) = CONST 
    0x1d27: JUMPI v1d24(0x1d2c), v1d23

    Begin block 0x1d28
    prev=[0x1c89], succ=[]
    =================================
    0x1d28: v1d28(0x0) = CONST 
    0x1d2b: REVERT v1d28(0x0), v1d28(0x0)

    Begin block 0x1d2c
    prev=[0x1c89], succ=[0x1d37, 0x1d40]
    =================================
    0x1d2e: v1d2e = GAS 
    0x1d2f: v1d2f = CALL v1d2e, v1ca8, v1d1c(0x0), v1d17, v1d1a, v1d17, v1d13(0x20)
    0x1d30: v1d30 = ISZERO v1d2f
    0x1d32: v1d32 = ISZERO v1d30
    0x1d33: v1d33(0x1d40) = CONST 
    0x1d36: JUMPI v1d33(0x1d40), v1d32

    Begin block 0x1d37
    prev=[0x1d2c], succ=[]
    =================================
    0x1d37: v1d37 = RETURNDATASIZE 
    0x1d38: v1d38(0x0) = CONST 
    0x1d3b: RETURNDATACOPY v1d38(0x0), v1d38(0x0), v1d37
    0x1d3c: v1d3c = RETURNDATASIZE 
    0x1d3d: v1d3d(0x0) = CONST 
    0x1d3f: REVERT v1d3d(0x0), v1d3c

    Begin block 0x1d40
    prev=[0x1d2c], succ=[0x1d52, 0x1d56]
    =================================
    0x1d45: v1d45(0x40) = CONST 
    0x1d47: v1d47 = MLOAD v1d45(0x40)
    0x1d48: v1d48 = RETURNDATASIZE 
    0x1d49: v1d49(0x20) = CONST 
    0x1d4c: v1d4c = LT v1d48, v1d49(0x20)
    0x1d4d: v1d4d = ISZERO v1d4c
    0x1d4e: v1d4e(0x1d56) = CONST 
    0x1d51: JUMPI v1d4e(0x1d56), v1d4d

    Begin block 0x1d52
    prev=[0x1d40], succ=[]
    =================================
    0x1d52: v1d52(0x0) = CONST 
    0x1d55: REVERT v1d52(0x0), v1d52(0x0)

    Begin block 0x1d56
    prev=[0x1d40], succ=[0x782]
    =================================
    0x1d58: v1d58 = ADD v1d47, v1d48
    0x1d5c: v1d5c = MLOAD v1d47
    0x1d5e: v1d5e(0x20) = CONST 
    0x1d60: v1d60 = ADD v1d5e(0x20), v1d47
    0x1d73: JUMP v72f(0x782)

    Begin block 0x782
    prev=[0x1d56], succ=[]
    =================================
    0x783: v783(0x40) = CONST 
    0x785: v785 = MLOAD v783(0x40)
    0x789: MSTORE v785, v1d5c
    0x78a: v78a(0x20) = CONST 
    0x78c: v78c = ADD v78a(0x20), v785
    0x790: v790(0x40) = CONST 
    0x792: v792 = MLOAD v790(0x40)
    0x795: v795 = SUB v78c, v792
    0x797: RETURN v792, v795

}

function valueToGive()() public {
    Begin block 0x798
    prev=[], succ=[0x7a0, 0x7a4]
    =================================
    0x799: v799 = CALLVALUE 
    0x79b: v79b = ISZERO v799
    0x79c: v79c(0x7a4) = CONST 
    0x79f: JUMPI v79c(0x7a4), v79b

    Begin block 0x7a0
    prev=[0x798], succ=[]
    =================================
    0x7a0: v7a0(0x0) = CONST 
    0x7a3: REVERT v7a0(0x0), v7a0(0x0)

    Begin block 0x7a4
    prev=[0x798], succ=[0x1d74]
    =================================
    0x7a6: v7a6(0x7ad) = CONST 
    0x7a9: v7a9(0x1d74) = CONST 
    0x7ac: JUMP v7a9(0x1d74)

    Begin block 0x1d74
    prev=[0x7a4], succ=[0x7ad]
    =================================
    0x1d75: v1d75(0x7) = CONST 
    0x1d77: v1d77 = SLOAD v1d75(0x7)
    0x1d79: JUMP v7a6(0x7ad)

    Begin block 0x7ad
    prev=[0x1d74], succ=[]
    =================================
    0x7ae: v7ae(0x40) = CONST 
    0x7b0: v7b0 = MLOAD v7ae(0x40)
    0x7b4: MSTORE v7b0, v1d77
    0x7b5: v7b5(0x20) = CONST 
    0x7b7: v7b7 = ADD v7b5(0x20), v7b0
    0x7bb: v7bb(0x40) = CONST 
    0x7bd: v7bd = MLOAD v7bb(0x40)
    0x7c0: v7c0 = SUB v7b7, v7bd
    0x7c2: RETURN v7bd, v7c0

}

function tokenPerETH()() public {
    Begin block 0x7c3
    prev=[], succ=[0x7cb, 0x7cf]
    =================================
    0x7c4: v7c4 = CALLVALUE 
    0x7c6: v7c6 = ISZERO v7c4
    0x7c7: v7c7(0x7cf) = CONST 
    0x7ca: JUMPI v7c7(0x7cf), v7c6

    Begin block 0x7cb
    prev=[0x7c3], succ=[]
    =================================
    0x7cb: v7cb(0x0) = CONST 
    0x7ce: REVERT v7cb(0x0), v7cb(0x0)

    Begin block 0x7cf
    prev=[0x7c3], succ=[0x1d7a]
    =================================
    0x7d1: v7d1(0x7d8) = CONST 
    0x7d4: v7d4(0x1d7a) = CONST 
    0x7d7: JUMP v7d4(0x1d7a)

    Begin block 0x1d7a
    prev=[0x7cf], succ=[0x7d8]
    =================================
    0x1d7b: v1d7b(0x6) = CONST 
    0x1d7d: v1d7d = SLOAD v1d7b(0x6)
    0x1d7f: JUMP v7d1(0x7d8)

    Begin block 0x7d8
    prev=[0x1d7a], succ=[]
    =================================
    0x7d9: v7d9(0x40) = CONST 
    0x7db: v7db = MLOAD v7d9(0x40)
    0x7df: MSTORE v7db, v1d7d
    0x7e0: v7e0(0x20) = CONST 
    0x7e2: v7e2 = ADD v7e0(0x20), v7db
    0x7e6: v7e6(0x40) = CONST 
    0x7e8: v7e8 = MLOAD v7e6(0x40)
    0x7eb: v7eb = SUB v7e2, v7e8
    0x7ed: RETURN v7e8, v7eb

}

function totalRemaining()() public {
    Begin block 0x7ee
    prev=[], succ=[0x7f6, 0x7fa]
    =================================
    0x7ef: v7ef = CALLVALUE 
    0x7f1: v7f1 = ISZERO v7ef
    0x7f2: v7f2(0x7fa) = CONST 
    0x7f5: JUMPI v7f2(0x7fa), v7f1

    Begin block 0x7f6
    prev=[0x7ee], succ=[]
    =================================
    0x7f6: v7f6(0x0) = CONST 
    0x7f9: REVERT v7f6(0x0), v7f6(0x0)

    Begin block 0x7fa
    prev=[0x7ee], succ=[0x1d80]
    =================================
    0x7fc: v7fc(0x803) = CONST 
    0x7ff: v7ff(0x1d80) = CONST 
    0x802: JUMP v7ff(0x1d80)

    Begin block 0x1d80
    prev=[0x7fa], succ=[0x803]
    =================================
    0x1d81: v1d81(0x9) = CONST 
    0x1d83: v1d83 = SLOAD v1d81(0x9)
    0x1d85: JUMP v7fc(0x803)

    Begin block 0x803
    prev=[0x1d80], succ=[]
    =================================
    0x804: v804(0x40) = CONST 
    0x806: v806 = MLOAD v804(0x40)
    0x80a: MSTORE v806, v1d83
    0x80b: v80b(0x20) = CONST 
    0x80d: v80d = ADD v80b(0x20), v806
    0x811: v811(0x40) = CONST 
    0x813: v813 = MLOAD v811(0x40)
    0x816: v816 = SUB v80d, v813
    0x818: RETURN v813, v816

}

function allowance(address,address)() public {
    Begin block 0x819
    prev=[], succ=[0x821, 0x825]
    =================================
    0x81a: v81a = CALLVALUE 
    0x81c: v81c = ISZERO v81a
    0x81d: v81d(0x825) = CONST 
    0x820: JUMPI v81d(0x825), v81c

    Begin block 0x821
    prev=[0x819], succ=[]
    =================================
    0x821: v821(0x0) = CONST 
    0x824: REVERT v821(0x0), v821(0x0)

    Begin block 0x825
    prev=[0x819], succ=[0x1d86]
    =================================
    0x827: v827(0x87a) = CONST 
    0x82a: v82a(0x4) = CONST 
    0x82d: v82d = CALLDATASIZE 
    0x82e: v82e = SUB v82d, v82a(0x4)
    0x830: v830 = ADD v82a(0x4), v82e
    0x834: v834 = CALLDATALOAD v82a(0x4)
    0x835: v835(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x84a: v84a = AND v835(0xffffffffffffffffffffffffffffffffffffffff), v834
    0x84c: v84c(0x20) = CONST 
    0x84e: v84e(0x24) = ADD v84c(0x20), v82a(0x4)
    0x854: v854 = CALLDATALOAD v84e(0x24)
    0x855: v855(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x86a: v86a = AND v855(0xffffffffffffffffffffffffffffffffffffffff), v854
    0x86c: v86c(0x20) = CONST 
    0x86e: v86e(0x44) = ADD v86c(0x20), v84e(0x24)
    0x876: v876(0x1d86) = CONST 
    0x879: JUMP v876(0x1d86)

    Begin block 0x1d86
    prev=[0x825], succ=[0x87a]
    =================================
    0x1d87: v1d87(0x0) = CONST 
    0x1d89: v1d89(0x3) = CONST 
    0x1d8b: v1d8b(0x0) = CONST 
    0x1d8e: v1d8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1da3: v1da3 = AND v1d8e(0xffffffffffffffffffffffffffffffffffffffff), v84a
    0x1da4: v1da4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1db9: v1db9 = AND v1da4(0xffffffffffffffffffffffffffffffffffffffff), v1da3
    0x1dbb: MSTORE v1d8b(0x0), v1db9
    0x1dbc: v1dbc(0x20) = CONST 
    0x1dbe: v1dbe(0x20) = ADD v1dbc(0x20), v1d8b(0x0)
    0x1dc1: MSTORE v1dbe(0x20), v1d89(0x3)
    0x1dc2: v1dc2(0x20) = CONST 
    0x1dc4: v1dc4(0x40) = ADD v1dc2(0x20), v1dbe(0x20)
    0x1dc5: v1dc5(0x0) = CONST 
    0x1dc7: v1dc7 = SHA3 v1dc5(0x0), v1dc4(0x40)
    0x1dc8: v1dc8(0x0) = CONST 
    0x1dcb: v1dcb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1de0: v1de0 = AND v1dcb(0xffffffffffffffffffffffffffffffffffffffff), v86a
    0x1de1: v1de1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1df6: v1df6 = AND v1de1(0xffffffffffffffffffffffffffffffffffffffff), v1de0
    0x1df8: MSTORE v1dc8(0x0), v1df6
    0x1df9: v1df9(0x20) = CONST 
    0x1dfb: v1dfb(0x20) = ADD v1df9(0x20), v1dc8(0x0)
    0x1dfe: MSTORE v1dfb(0x20), v1dc7
    0x1dff: v1dff(0x20) = CONST 
    0x1e01: v1e01(0x40) = ADD v1dff(0x20), v1dfb(0x20)
    0x1e02: v1e02(0x0) = CONST 
    0x1e04: v1e04 = SHA3 v1e02(0x0), v1e01(0x40)
    0x1e05: v1e05 = SLOAD v1e04
    0x1e0c: JUMP v827(0x87a)

    Begin block 0x87a
    prev=[0x1d86], succ=[]
    =================================
    0x87b: v87b(0x40) = CONST 
    0x87d: v87d = MLOAD v87b(0x40)
    0x881: MSTORE v87d, v1e05
    0x882: v882(0x20) = CONST 
    0x884: v884 = ADD v882(0x20), v87d
    0x888: v888(0x40) = CONST 
    0x88a: v88a = MLOAD v888(0x40)
    0x88d: v88d = SUB v884, v88a
    0x88f: RETURN v88a, v88d

}

function totalDistributed()() public {
    Begin block 0x890
    prev=[], succ=[0x898, 0x89c]
    =================================
    0x891: v891 = CALLVALUE 
    0x893: v893 = ISZERO v891
    0x894: v894(0x89c) = CONST 
    0x897: JUMPI v894(0x89c), v893

    Begin block 0x898
    prev=[0x890], succ=[]
    =================================
    0x898: v898(0x0) = CONST 
    0x89b: REVERT v898(0x0), v898(0x0)

    Begin block 0x89c
    prev=[0x890], succ=[0x1e0d]
    =================================
    0x89e: v89e(0x8a5) = CONST 
    0x8a1: v8a1(0x1e0d) = CONST 
    0x8a4: JUMP v8a1(0x1e0d)

    Begin block 0x1e0d
    prev=[0x89c], succ=[0x8a5]
    =================================
    0x1e0e: v1e0e(0x8) = CONST 
    0x1e10: v1e10 = SLOAD v1e0e(0x8)
    0x1e12: JUMP v89e(0x8a5)

    Begin block 0x8a5
    prev=[0x1e0d], succ=[]
    =================================
    0x8a6: v8a6(0x40) = CONST 
    0x8a8: v8a8 = MLOAD v8a6(0x40)
    0x8ac: MSTORE v8a8, v1e10
    0x8ad: v8ad(0x20) = CONST 
    0x8af: v8af = ADD v8ad(0x20), v8a8
    0x8b3: v8b3(0x40) = CONST 
    0x8b5: v8b5 = MLOAD v8b3(0x40)
    0x8b8: v8b8 = SUB v8af, v8b5
    0x8ba: RETURN v8b5, v8b8

}

function transferOwnership(address)() public {
    Begin block 0x8bb
    prev=[], succ=[0x8c3, 0x8c7]
    =================================
    0x8bc: v8bc = CALLVALUE 
    0x8be: v8be = ISZERO v8bc
    0x8bf: v8bf(0x8c7) = CONST 
    0x8c2: JUMPI v8bf(0x8c7), v8be

    Begin block 0x8c3
    prev=[0x8bb], succ=[]
    =================================
    0x8c3: v8c3(0x0) = CONST 
    0x8c6: REVERT v8c3(0x0), v8c3(0x0)

    Begin block 0x8c7
    prev=[0x8bb], succ=[0x8fc]
    =================================
    0x8c9: v8c9(0x8fc) = CONST 
    0x8cc: v8cc(0x4) = CONST 
    0x8cf: v8cf = CALLDATASIZE 
    0x8d0: v8d0 = SUB v8cf, v8cc(0x4)
    0x8d2: v8d2 = ADD v8cc(0x4), v8d0
    0x8d6: v8d6 = CALLDATALOAD v8cc(0x4)
    0x8d7: v8d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8ec: v8ec = AND v8d7(0xffffffffffffffffffffffffffffffffffffffff), v8d6
    0x8ee: v8ee(0x20) = CONST 
    0x8f0: v8f0(0x24) = ADD v8ee(0x20), v8cc(0x4)
    0x8f8: v8f8(0x1e13) = CONST 
    0x8fb: CALLPRIVATE v8f8(0x1e13), v8ec, v8c9(0x8fc)

    Begin block 0x8fc
    prev=[0x8c7], succ=[]
    =================================
    0x8fd: STOP 

}

function blacklist(address)() public {
    Begin block 0x8fe
    prev=[], succ=[0x906, 0x90a]
    =================================
    0x8ff: v8ff = CALLVALUE 
    0x901: v901 = ISZERO v8ff
    0x902: v902(0x90a) = CONST 
    0x905: JUMPI v902(0x90a), v901

    Begin block 0x906
    prev=[0x8fe], succ=[]
    =================================
    0x906: v906(0x0) = CONST 
    0x909: REVERT v906(0x0), v906(0x0)

    Begin block 0x90a
    prev=[0x8fe], succ=[0x1eea]
    =================================
    0x90c: v90c(0x93f) = CONST 
    0x90f: v90f(0x4) = CONST 
    0x912: v912 = CALLDATASIZE 
    0x913: v913 = SUB v912, v90f(0x4)
    0x915: v915 = ADD v90f(0x4), v913
    0x919: v919 = CALLDATALOAD v90f(0x4)
    0x91a: v91a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x92f: v92f = AND v91a(0xffffffffffffffffffffffffffffffffffffffff), v919
    0x931: v931(0x20) = CONST 
    0x933: v933(0x24) = ADD v931(0x20), v90f(0x4)
    0x93b: v93b(0x1eea) = CONST 
    0x93e: JUMP v93b(0x1eea)

    Begin block 0x1eea
    prev=[0x90a], succ=[0x93f]
    =================================
    0x1eeb: v1eeb(0x4) = CONST 
    0x1eed: v1eed(0x20) = CONST 
    0x1eef: MSTORE v1eed(0x20), v1eeb(0x4)
    0x1ef1: v1ef1(0x0) = CONST 
    0x1ef3: MSTORE v1ef1(0x0), v92f
    0x1ef4: v1ef4(0x40) = CONST 
    0x1ef6: v1ef6(0x0) = CONST 
    0x1ef8: v1ef8 = SHA3 v1ef6(0x0), v1ef4(0x40)
    0x1ef9: v1ef9(0x0) = CONST 
    0x1efd: v1efd = SLOAD v1ef8
    0x1eff: v1eff(0x100) = CONST 
    0x1f02: v1f02(0x1) = EXP v1eff(0x100), v1ef9(0x0)
    0x1f04: v1f04 = DIV v1efd, v1f02(0x1)
    0x1f05: v1f05(0xff) = CONST 
    0x1f07: v1f07 = AND v1f05(0xff), v1f04
    0x1f09: JUMP v90c(0x93f)

    Begin block 0x93f
    prev=[0x1eea], succ=[]
    =================================
    0x940: v940(0x40) = CONST 
    0x942: v942 = MLOAD v940(0x40)
    0x945: v945 = ISZERO v1f07
    0x946: v946 = ISZERO v945
    0x947: v947 = ISZERO v946
    0x948: v948 = ISZERO v947
    0x94a: MSTORE v942, v948
    0x94b: v94b(0x20) = CONST 
    0x94d: v94d = ADD v94b(0x20), v942
    0x951: v951(0x40) = CONST 
    0x953: v953 = MLOAD v951(0x40)
    0x956: v956 = SUB v94d, v953
    0x958: RETURN v953, v956

}

function 0x959(v959arg0, v959arg1, v959arg2) private {
    Begin block 0x959
    prev=[], succ=[0x973, 0x977]
    =================================
    0x95a: v95a(0x0) = CONST 
    0x95c: v95c(0xa) = CONST 
    0x95e: v95e(0x0) = CONST 
    0x961: v961 = SLOAD v95c(0xa)
    0x963: v963(0x100) = CONST 
    0x966: v966(0x1) = EXP v963(0x100), v95e(0x0)
    0x968: v968 = DIV v961, v966(0x1)
    0x969: v969(0xff) = CONST 
    0x96b: v96b = AND v969(0xff), v968
    0x96c: v96c = ISZERO v96b
    0x96d: v96d = ISZERO v96c
    0x96e: v96e = ISZERO v96d
    0x96f: v96f(0x977) = CONST 
    0x972: JUMPI v96f(0x977), v96e

    Begin block 0x973
    prev=[0x959], succ=[]
    =================================
    0x973: v973(0x0) = CONST 
    0x976: REVERT v973(0x0), v973(0x0)

    Begin block 0x977
    prev=[0x959], succ=[0x98c]
    =================================
    0x978: v978(0x98c) = CONST 
    0x97c: v97c(0x8) = CONST 
    0x97e: v97e = SLOAD v97c(0x8)
    0x97f: v97f(0x1f0a) = CONST 
    0x985: v985(0xffffffff) = CONST 
    0x98a: v98a(0x1f0a) = AND v985(0xffffffff), v97f(0x1f0a)
    0x98b: v98b_0 = CALLPRIVATE v98a(0x1f0a), v959arg0, v97e, v978(0x98c)

    Begin block 0x98c
    prev=[0x977], succ=[0x9a7]
    =================================
    0x98d: v98d(0x8) = CONST 
    0x991: SSTORE v98d(0x8), v98b_0
    0x993: v993(0x9a7) = CONST 
    0x997: v997(0x9) = CONST 
    0x999: v999 = SLOAD v997(0x9)
    0x99a: v99a(0x1f26) = CONST 
    0x9a0: v9a0(0xffffffff) = CONST 
    0x9a5: v9a5(0x1f26) = AND v9a0(0xffffffff), v99a(0x1f26)
    0x9a6: v9a6_0 = CALLPRIVATE v9a5(0x1f26), v959arg0, v999, v993(0x9a7)

    Begin block 0x9a7
    prev=[0x98c], succ=[0x9ff]
    =================================
    0x9a8: v9a8(0x9) = CONST 
    0x9ac: SSTORE v9a8(0x9), v9a6_0
    0x9ae: v9ae(0x9ff) = CONST 
    0x9b2: v9b2(0x2) = CONST 
    0x9b4: v9b4(0x0) = CONST 
    0x9b7: v9b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9cc: v9cc = AND v9b7(0xffffffffffffffffffffffffffffffffffffffff), v959arg1
    0x9cd: v9cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e2: v9e2 = AND v9cd(0xffffffffffffffffffffffffffffffffffffffff), v9cc
    0x9e4: MSTORE v9b4(0x0), v9e2
    0x9e5: v9e5(0x20) = CONST 
    0x9e7: v9e7(0x20) = ADD v9e5(0x20), v9b4(0x0)
    0x9ea: MSTORE v9e7(0x20), v9b2(0x2)
    0x9eb: v9eb(0x20) = CONST 
    0x9ed: v9ed(0x40) = ADD v9eb(0x20), v9e7(0x20)
    0x9ee: v9ee(0x0) = CONST 
    0x9f0: v9f0 = SHA3 v9ee(0x0), v9ed(0x40)
    0x9f1: v9f1 = SLOAD v9f0
    0x9f2: v9f2(0x1f0a) = CONST 
    0x9f8: v9f8(0xffffffff) = CONST 
    0x9fd: v9fd(0x1f0a) = AND v9f8(0xffffffff), v9f2(0x1f0a)
    0x9fe: v9fe_0 = CALLPRIVATE v9fd(0x1f0a), v959arg0, v9f1, v9ae(0x9ff)

    Begin block 0x9ff
    prev=[0x9a7], succ=[]
    =================================
    0xa00: va00(0x2) = CONST 
    0xa02: va02(0x0) = CONST 
    0xa05: va05(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1a: va1a = AND va05(0xffffffffffffffffffffffffffffffffffffffff), v959arg1
    0xa1b: va1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa30: va30 = AND va1b(0xffffffffffffffffffffffffffffffffffffffff), va1a
    0xa32: MSTORE va02(0x0), va30
    0xa33: va33(0x20) = CONST 
    0xa35: va35(0x20) = ADD va33(0x20), va02(0x0)
    0xa38: MSTORE va35(0x20), va00(0x2)
    0xa39: va39(0x20) = CONST 
    0xa3b: va3b(0x40) = ADD va39(0x20), va35(0x20)
    0xa3c: va3c(0x0) = CONST 
    0xa3e: va3e = SHA3 va3c(0x0), va3b(0x40)
    0xa41: SSTORE va3e, v9fe_0
    0xa44: va44(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa59: va59 = AND va44(0xffffffffffffffffffffffffffffffffffffffff), v959arg1
    0xa5a: va5a(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77) = CONST 
    0xa7c: va7c(0x40) = CONST 
    0xa7e: va7e = MLOAD va7c(0x40)
    0xa82: MSTORE va7e, v959arg0
    0xa83: va83(0x20) = CONST 
    0xa85: va85 = ADD va83(0x20), va7e
    0xa89: va89(0x40) = CONST 
    0xa8b: va8b = MLOAD va89(0x40)
    0xa8e: va8e = SUB va85, va8b
    0xa90: LOG2 va8b, va8e, va5a(0x8940c4b8e215f8822c5c8f0056c12652c746cbc57eedbd2a440b175971d47a77), va59
    0xa92: va92(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa7: vaa7 = AND va92(0xffffffffffffffffffffffffffffffffffffffff), v959arg1
    0xaa8: vaa8(0x0) = CONST 
    0xaaa: vaaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabf: vabf(0x0) = AND vaaa(0xffffffffffffffffffffffffffffffffffffffff), vaa8(0x0)
    0xac0: vac0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xae2: vae2(0x40) = CONST 
    0xae4: vae4 = MLOAD vae2(0x40)
    0xae8: MSTORE vae4, v959arg0
    0xae9: vae9(0x20) = CONST 
    0xaeb: vaeb = ADD vae9(0x20), vae4
    0xaef: vaef(0x40) = CONST 
    0xaf1: vaf1 = MLOAD vaef(0x40)
    0xaf4: vaf4 = SUB vaeb, vaf1
    0xaf6: LOG3 vaf1, vaf4, vac0(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vabf(0x0), vaa7
    0xaf7: vaf7(0x1) = CONST 
    0xaff: RETURNPRIVATE v959arg2, vaf7(0x1)

}

function 0xb16(vb16arg0, vb16arg1, vb16arg2) private {
    Begin block 0xb16
    prev=[], succ=[0xb21, 0xb29]
    =================================
    0xb17: vb17(0x0) = CONST 
    0xb1b: vb1b = EQ vb16arg1, vb17(0x0)
    0xb1c: vb1c = ISZERO vb1b
    0xb1d: vb1d(0xb29) = CONST 
    0xb20: JUMPI vb1d(0xb29), vb1c

    Begin block 0xb21
    prev=[0xb16], succ=[0x1aa48]
    =================================
    0xb21: vb21(0x0) = CONST 
    0xb25: vb25(0x1aa48) = CONST 
    0xb28: JUMP vb25(0x1aa48)

    Begin block 0x1aa48
    prev=[0xb21], succ=[]
    =================================
    0x1aa4d: RETURNPRIVATE vb16arg2, vb21(0x0)

    Begin block 0xb29
    prev=[0xb16], succ=[0xb39, 0xb3a]
    =================================
    0xb2c: vb2c = MUL vb16arg1, vb16arg0
    0xb33: vb33 = ISZERO vb16arg1
    0xb34: vb34 = ISZERO vb33
    0xb35: vb35(0xb3a) = CONST 
    0xb38: JUMPI vb35(0xb3a), vb34

    Begin block 0xb39
    prev=[0xb29], succ=[]
    =================================
    0xb39: THROW 

    Begin block 0xb3a
    prev=[0xb29], succ=[0xb43, 0xb44]
    =================================
    0xb3b: vb3b = DIV vb2c, vb16arg1
    0xb3c: vb3c = EQ vb3b, vb16arg0
    0xb3d: vb3d = ISZERO vb3c
    0xb3e: vb3e = ISZERO vb3d
    0xb3f: vb3f(0xb44) = CONST 
    0xb42: JUMPI vb3f(0xb44), vb3e

    Begin block 0xb43
    prev=[0xb3a], succ=[]
    =================================
    0xb43: THROW 

    Begin block 0xb44
    prev=[0xb3a], succ=[0x1aad9]
    =================================
    0x7af4: v7af4(0x1aad9) = CONST 
    0x7b14: JUMP v7af4(0x1aad9)

    Begin block 0x1aad9
    prev=[0xb44], succ=[]
    =================================
    0x1aade: RETURNPRIVATE vb16arg2, vb2c

}

function 0xb4e(vb4earg0, vb4earg1, vb4earg2) private {
    Begin block 0xb4e
    prev=[], succ=[0xb69, 0xb6d]
    =================================
    0xb4f: vb4f(0x0) = CONST 
    0xb52: vb52(0xa) = CONST 
    0xb54: vb54(0x0) = CONST 
    0xb57: vb57 = SLOAD vb52(0xa)
    0xb59: vb59(0x100) = CONST 
    0xb5c: vb5c(0x1) = EXP vb59(0x100), vb54(0x0)
    0xb5e: vb5e = DIV vb57, vb5c(0x1)
    0xb5f: vb5f(0xff) = CONST 
    0xb61: vb61 = AND vb5f(0xff), vb5e
    0xb62: vb62 = ISZERO vb61
    0xb63: vb63 = ISZERO vb62
    0xb64: vb64 = ISZERO vb63
    0xb65: vb65(0xb6d) = CONST 
    0xb68: JUMPI vb65(0xb6d), vb64

    Begin block 0xb69
    prev=[0xb4e], succ=[]
    =================================
    0xb69: vb69(0x0) = CONST 
    0xb6c: REVERT vb69(0x0), vb69(0x0)

    Begin block 0xb6d
    prev=[0xb4e], succ=[0xb8b]
    =================================
    0xb6e: vb6e(0xde0b6b3a7640000) = CONST 
    0xb77: vb77(0xb8b) = CONST 
    0xb7b: vb7b(0x6) = CONST 
    0xb7d: vb7d = SLOAD vb7b(0x6)
    0xb7e: vb7e(0xb16) = CONST 
    0xb84: vb84(0xffffffff) = CONST 
    0xb89: vb89(0xb16) = AND vb84(0xffffffff), vb7e(0xb16)
    0xb8a: vb8a_0 = CALLPRIVATE vb89(0xb16), vb4earg0, vb7d, vb77(0xb8b)

    Begin block 0xb8b
    prev=[0xb6d], succ=[0xb93, 0xb94]
    =================================
    0xb8d: vb8d = ISZERO vb6e(0xde0b6b3a7640000)
    0xb8e: vb8e = ISZERO vb8d
    0xb8f: vb8f(0xb94) = CONST 
    0xb92: JUMPI vb8f(0xb94), vb8e

    Begin block 0xb93
    prev=[0xb8b], succ=[]
    =================================
    0xb93: THROW 

    Begin block 0xb94
    prev=[0xb8b], succ=[0xbad, 0xbb9]
    =================================
    0xb95: vb95 = DIV vb8a_0, vb6e(0xde0b6b3a7640000)
    0xb98: vb98(0x0) = CONST 
    0xb9c: vb9c(0x2386f26fc10000) = CONST 
    0xba5: vba5 = LT vb4earg0, vb9c(0x2386f26fc10000)
    0xba6: vba6 = ISZERO vba5
    0xba8: vba8 = ISZERO vba6
    0xba9: vba9(0xbb9) = CONST 
    0xbac: JUMPI vba9(0xbb9), vba8

    Begin block 0xbad
    prev=[0xb94], succ=[0xbb9]
    =================================
    0xbae: vbae(0x16345785d8a0000) = CONST 
    0xbb8: vbb8 = LT vb4earg0, vbae(0x16345785d8a0000)
    0x84f4: v84f4(0xbb9) = CONST 
    0x8514: JUMP v84f4(0xbb9)

    Begin block 0xbb9
    prev=[0xb94, 0xbad], succ=[0xbbf, 0xbd1]
    =================================
    0xbb9_0x0: vbb9_0 = PHI vba6, vbb8
    0xbba: vbba = ISZERO vbb9_0
    0xbbb: vbbb(0xbd1) = CONST 
    0xbbe: JUMPI vbbb(0xbd1), vbba

    Begin block 0xbbf
    prev=[0xbb9], succ=[0xbcc, 0xbcd]
    =================================
    0xbbf: vbbf(0x64) = CONST 
    0xbc1: vbc1(0xa) = CONST 
    0xbc4: vbc4 = MUL vb95, vbc1(0xa)
    0xbc6: vbc6(0x0) = ISZERO vbbf(0x64)
    0xbc7: vbc7(0x1) = ISZERO vbc6(0x0)
    0xbc8: vbc8(0xbcd) = CONST 
    0xbcb: JUMPI vbc8(0xbcd), vbc7(0x1)

    Begin block 0xbcc
    prev=[0xbbf], succ=[]
    =================================
    0xbcc: THROW 

    Begin block 0xbcd
    prev=[0xbbf], succ=[0xbd1]
    =================================
    0xbce: vbce = DIV vbc4, vbbf(0x64)
    0x8ef4: v8ef4(0xbd1) = CONST 
    0x8f14: JUMP v8ef4(0xbd1)

    Begin block 0xbd1
    prev=[0xbb9, 0xbcd], succ=[0xbe4, 0xbf0]
    =================================
    0xbd2: vbd2(0x16345785d8a0000) = CONST 
    0xbdc: vbdc = LT vb4earg0, vbd2(0x16345785d8a0000)
    0xbdd: vbdd = ISZERO vbdc
    0xbdf: vbdf = ISZERO vbdd
    0xbe0: vbe0(0xbf0) = CONST 
    0xbe3: JUMPI vbe0(0xbf0), vbdf

    Begin block 0xbe4
    prev=[0xbd1], succ=[0xbf0]
    =================================
    0xbe5: vbe5(0xde0b6b3a7640000) = CONST 
    0xbef: vbef = LT vb4earg0, vbe5(0xde0b6b3a7640000)
    0x98f4: v98f4(0xbf0) = CONST 
    0x9914: JUMP v98f4(0xbf0)

    Begin block 0xbf0
    prev=[0xbd1, 0xbe4], succ=[0xbf6, 0xc08]
    =================================
    0xbf0_0x0: vbf0_0 = PHI vbdd, vbef
    0xbf1: vbf1 = ISZERO vbf0_0
    0xbf2: vbf2(0xc08) = CONST 
    0xbf5: JUMPI vbf2(0xc08), vbf1

    Begin block 0xbf6
    prev=[0xbf0], succ=[0xc03, 0xc04]
    =================================
    0xbf6: vbf6(0x64) = CONST 
    0xbf8: vbf8(0xf) = CONST 
    0xbfb: vbfb = MUL vb95, vbf8(0xf)
    0xbfd: vbfd(0x0) = ISZERO vbf6(0x64)
    0xbfe: vbfe(0x1) = ISZERO vbfd(0x0)
    0xbff: vbff(0xc04) = CONST 
    0xc02: JUMPI vbff(0xc04), vbfe(0x1)

    Begin block 0xc03
    prev=[0xbf6], succ=[]
    =================================
    0xc03: THROW 

    Begin block 0xc04
    prev=[0xbf6], succ=[0xc08]
    =================================
    0xc05: vc05 = DIV vbfb, vbf6(0x64)
    0xa2f4: va2f4(0xc08) = CONST 
    0xa314: JUMP va2f4(0xc08)

    Begin block 0xc08
    prev=[0xbf0, 0xc04], succ=[0xc1a, 0xc2c]
    =================================
    0xc09: vc09(0xde0b6b3a7640000) = CONST 
    0xc13: vc13 = LT vb4earg0, vc09(0xde0b6b3a7640000)
    0xc14: vc14 = ISZERO vc13
    0xc15: vc15 = ISZERO vc14
    0xc16: vc16(0xc2c) = CONST 
    0xc19: JUMPI vc16(0xc2c), vc15

    Begin block 0xc1a
    prev=[0xc08], succ=[0xc27, 0xc28]
    =================================
    0xc1a: vc1a(0x64) = CONST 
    0xc1c: vc1c(0x14) = CONST 
    0xc1f: vc1f = MUL vb95, vc1c(0x14)
    0xc21: vc21(0x0) = ISZERO vc1a(0x64)
    0xc22: vc22(0x1) = ISZERO vc21(0x0)
    0xc23: vc23(0xc28) = CONST 
    0xc26: JUMPI vc23(0xc28), vc22(0x1)

    Begin block 0xc27
    prev=[0xc1a], succ=[]
    =================================
    0xc27: THROW 

    Begin block 0xc28
    prev=[0xc1a], succ=[0xc2c]
    =================================
    0xc29: vc29 = DIV vc1f, vc1a(0x64)
    0xacf4: vacf4(0xc2c) = CONST 
    0xad14: JUMP vacf4(0xc2c)

    Begin block 0xc2c
    prev=[0xc08, 0xc28], succ=[0xc3e, 0xc51]
    =================================
    0xc2d: vc2d(0x4563918244f40000) = CONST 
    0xc37: vc37 = LT vb4earg0, vc2d(0x4563918244f40000)
    0xc38: vc38 = ISZERO vc37
    0xc39: vc39 = ISZERO vc38
    0xc3a: vc3a(0xc51) = CONST 
    0xc3d: JUMPI vc3a(0xc51), vc39

    Begin block 0xc3e
    prev=[0xc2c], succ=[0xc4c, 0xc4d]
    =================================
    0xc3e: vc3e(0x64) = CONST 
    0xc40: vc40(0x12c) = CONST 
    0xc44: vc44 = MUL vb95, vc40(0x12c)
    0xc46: vc46(0x0) = ISZERO vc3e(0x64)
    0xc47: vc47(0x1) = ISZERO vc46(0x0)
    0xc48: vc48(0xc4d) = CONST 
    0xc4b: JUMPI vc48(0xc4d), vc47(0x1)

    Begin block 0xc4c
    prev=[0xc3e], succ=[]
    =================================
    0xc4c: THROW 

    Begin block 0xc4d
    prev=[0xc3e], succ=[0xc51]
    =================================
    0xc4e: vc4e = DIV vc44, vc3e(0x64)
    0xb6f4: vb6f4(0xc51) = CONST 
    0xb714: JUMP vb6f4(0xc51)

    Begin block 0xc51
    prev=[0xc2c, 0xc4d], succ=[0xc64]
    =================================
    0xc51_0x0: vc51_0 = PHI vb98(0x0), vbce, vc05, vc29, vc4e
    0xc52: vc52(0xc64) = CONST 
    0xc57: vc57(0x1f0a) = CONST 
    0xc5d: vc5d(0xffffffff) = CONST 
    0xc62: vc62(0x1f0a) = AND vc5d(0xffffffff), vc57(0x1f0a)
    0xc63: vc63_0 = CALLPRIVATE vc62(0x1f0a), vc51_0, vb95, vc52(0xc64)

    Begin block 0xc64
    prev=[0xc51], succ=[0xc73, 0xc77]
    =================================
    0xc67: vc67(0x9) = CONST 
    0xc69: vc69 = SLOAD vc67(0x9)
    0xc6b: vc6b = GT vc63_0, vc69
    0xc6c: vc6c = ISZERO vc6b
    0xc6d: vc6d = ISZERO vc6c
    0xc6e: vc6e = ISZERO vc6d
    0xc6f: vc6f(0xc77) = CONST 
    0xc72: JUMPI vc6f(0xc77), vc6e

    Begin block 0xc73
    prev=[0xc64], succ=[]
    =================================
    0xc73: vc73(0x0) = CONST 
    0xc76: REVERT vc73(0x0), vc73(0x0)

    Begin block 0xc77
    prev=[0xc64], succ=[0xc81]
    =================================
    0xc78: vc78(0xc81) = CONST 
    0xc7d: vc7d(0x959) = CONST 
    0xc80: vc80_0 = CALLPRIVATE vc7d(0x959), vc63_0, vb4earg1, vc78(0xc81)

    Begin block 0xc81
    prev=[0xc77], succ=[]
    =================================
    0xc87: RETURNPRIVATE vb4earg2

}

function 0xcc1(vcc1arg0, vcc1arg1, vcc1arg2) private {
    Begin block 0xcc1
    prev=[], succ=[0xcce, 0xd50]
    =================================
    0xcc2: vcc2(0x0) = CONST 
    0xcc6: vcc6 = EQ vcc1arg0, vcc2(0x0)
    0xcc7: vcc7 = ISZERO vcc6
    0xcc9: vcc9 = ISZERO vcc7
    0xcca: vcca(0xd50) = CONST 
    0xccd: JUMPI vcca(0xd50), vcc9

    Begin block 0xcce
    prev=[0xcc1], succ=[0xd50]
    =================================
    0xccf: vccf(0x0) = CONST 
    0xcd1: vcd1(0x3) = CONST 
    0xcd3: vcd3(0x0) = CONST 
    0xcd5: vcd5 = CALLER 
    0xcd6: vcd6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xceb: vceb = AND vcd6(0xffffffffffffffffffffffffffffffffffffffff), vcd5
    0xcec: vcec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd01: vd01 = AND vcec(0xffffffffffffffffffffffffffffffffffffffff), vceb
    0xd03: MSTORE vcd3(0x0), vd01
    0xd04: vd04(0x20) = CONST 
    0xd06: vd06(0x20) = ADD vd04(0x20), vcd3(0x0)
    0xd09: MSTORE vd06(0x20), vcd1(0x3)
    0xd0a: vd0a(0x20) = CONST 
    0xd0c: vd0c(0x40) = ADD vd0a(0x20), vd06(0x20)
    0xd0d: vd0d(0x0) = CONST 
    0xd0f: vd0f = SHA3 vd0d(0x0), vd0c(0x40)
    0xd10: vd10(0x0) = CONST 
    0xd13: vd13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd28: vd28 = AND vd13(0xffffffffffffffffffffffffffffffffffffffff), vcc1arg1
    0xd29: vd29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd3e: vd3e = AND vd29(0xffffffffffffffffffffffffffffffffffffffff), vd28
    0xd40: MSTORE vd10(0x0), vd3e
    0xd41: vd41(0x20) = CONST 
    0xd43: vd43(0x20) = ADD vd41(0x20), vd10(0x0)
    0xd46: MSTORE vd43(0x20), vd0f
    0xd47: vd47(0x20) = CONST 
    0xd49: vd49(0x40) = ADD vd47(0x20), vd43(0x20)
    0xd4a: vd4a(0x0) = CONST 
    0xd4c: vd4c = SHA3 vd4a(0x0), vd49(0x40)
    0xd4d: vd4d = SLOAD vd4c
    0xd4e: vd4e = EQ vd4d, vccf(0x0)
    0xd4f: vd4f = ISZERO vd4e
    0xc0f4: vc0f4(0xd50) = CONST 
    0xc114: JUMP vc0f4(0xd50)

    Begin block 0xd50
    prev=[0xcc1, 0xcce], succ=[0xd56, 0xd5e]
    =================================
    0xd50_0x0: vd50_0 = PHI vcc7, vd4f
    0xd51: vd51 = ISZERO vd50_0
    0xd52: vd52(0xd5e) = CONST 
    0xd55: JUMPI vd52(0xd5e), vd51

    Begin block 0xd56
    prev=[0xd50], succ=[0x1aa6d]
    =================================
    0xd56: vd56(0x0) = CONST 
    0xd5a: vd5a(0x1aa6d) = CONST 
    0xd5d: JUMP vd5a(0x1aa6d)

    Begin block 0x1aa6d
    prev=[0xd56], succ=[]
    =================================
    0x1aa72: RETURNPRIVATE vcc1arg2, vd56(0x0)

    Begin block 0xd5e
    prev=[0xd50], succ=[0x1aab4]
    =================================
    0xd60: vd60(0x3) = CONST 
    0xd62: vd62(0x0) = CONST 
    0xd64: vd64 = CALLER 
    0xd65: vd65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd7a: vd7a = AND vd65(0xffffffffffffffffffffffffffffffffffffffff), vd64
    0xd7b: vd7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd90: vd90 = AND vd7b(0xffffffffffffffffffffffffffffffffffffffff), vd7a
    0xd92: MSTORE vd62(0x0), vd90
    0xd93: vd93(0x20) = CONST 
    0xd95: vd95(0x20) = ADD vd93(0x20), vd62(0x0)
    0xd98: MSTORE vd95(0x20), vd60(0x3)
    0xd99: vd99(0x20) = CONST 
    0xd9b: vd9b(0x40) = ADD vd99(0x20), vd95(0x20)
    0xd9c: vd9c(0x0) = CONST 
    0xd9e: vd9e = SHA3 vd9c(0x0), vd9b(0x40)
    0xd9f: vd9f(0x0) = CONST 
    0xda2: vda2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdb7: vdb7 = AND vda2(0xffffffffffffffffffffffffffffffffffffffff), vcc1arg1
    0xdb8: vdb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdcd: vdcd = AND vdb8(0xffffffffffffffffffffffffffffffffffffffff), vdb7
    0xdcf: MSTORE vd9f(0x0), vdcd
    0xdd0: vdd0(0x20) = CONST 
    0xdd2: vdd2(0x20) = ADD vdd0(0x20), vd9f(0x0)
    0xdd5: MSTORE vdd2(0x20), vd9e
    0xdd6: vdd6(0x20) = CONST 
    0xdd8: vdd8(0x40) = ADD vdd6(0x20), vdd2(0x20)
    0xdd9: vdd9(0x0) = CONST 
    0xddb: vddb = SHA3 vdd9(0x0), vdd8(0x40)
    0xdde: SSTORE vddb, vcc1arg0
    0xde1: vde1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf6: vdf6 = AND vde1(0xffffffffffffffffffffffffffffffffffffffff), vcc1arg1
    0xdf7: vdf7 = CALLER 
    0xdf8: vdf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe0d: ve0d = AND vdf8(0xffffffffffffffffffffffffffffffffffffffff), vdf7
    0xe0e: ve0e(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xe30: ve30(0x40) = CONST 
    0xe32: ve32 = MLOAD ve30(0x40)
    0xe36: MSTORE ve32, vcc1arg0
    0xe37: ve37(0x20) = CONST 
    0xe39: ve39 = ADD ve37(0x20), ve32
    0xe3d: ve3d(0x40) = CONST 
    0xe3f: ve3f = MLOAD ve3d(0x40)
    0xe42: ve42 = SUB ve39, ve3f
    0xe44: LOG3 ve3f, ve42, ve0e(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), ve0d, vdf6
    0xe45: ve45(0x1) = CONST 
    0xcaf4: vcaf4(0x1aab4) = CONST 
    0xcb14: JUMP vcaf4(0x1aab4)

    Begin block 0x1aab4
    prev=[0xd5e], succ=[]
    =================================
    0x1aab9: RETURNPRIVATE vcc1arg2, ve45(0x1)

}

