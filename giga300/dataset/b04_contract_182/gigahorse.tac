// ---- Gigahorse recovered facts ----
// Contract: b04_contract_182
// Public functions (30):
//   accountLocked()  [0xdd7a1722]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   blockLockOf(address)  [0xbf65aa91]
//   buyTokensFromPot()  [0x49169f09]
//   creationBlock()  [0x17634514]
//   decimals()  [0x313ce567]
//   donateETHToMainPot()  [0xa4824d64]
//   donateTokensToMainPot(uint256)  [0x956283d5]
//   ethSliceAmount(uint256)  [0xca5fc2e8]
//   ethSliceCap()  [0xb5541307]
//   ethSlicePercentage(uint256)  [0xf7897017]
//   fallback()  [0x00000000]
//   mainPotETHBalance()  [0x8d8d838c]
//   mainPotTokenBalance()  [0xeca2ad9e]
//   multiplier()  [0x1b3ed722]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   sellTokensToPot(uint256)  [0x8960c1c7]
//   symbol()  [0x95d89b41]
//   tokenSliceAmount(uint256)  [0x2d578a66]
//   tokenSliceCap()  [0xbafe7149]
//   tokenSlicePercentage(uint256)  [0x48ca92fc]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transfer(address,uint256,bytes)  [0xbe45fd62]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   withdrawETH()  [0xe086e5ec]
//   withdrawToken(address)  [0x89476069]
// Storage (8 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (4):
//   approve(address,uint256) guarded by 0x2
//   buyTokensFromPot() guarded by 0x1
//   buyTokensFromPot() guarded by 0x2
//   sellTokensToPot(uint256) guarded by 0x1
//   sellTokensToPot(uint256) guarded by 0x2
//   withdrawToken(address) guarded by stor0x3_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x40d2c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2e12c: v2e12c(0x40d2c) = CONST 
    0x2e14c: JUMPI v2e12c(0x40d2c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x4172c]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x2eb2c: v2eb2c(0x4172c) = CONST 
    0x2eb4c: JUMPI v2eb2c(0x4172c), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x4212c]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x2f52c: v2f52c(0x4212c) = CONST 
    0x2f54c: JUMPI v2f52c(0x4212c), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x42b2c]
    =================================
    0x4d: v4d(0x17634514) = CONST 
    0x52: v52 = EQ v4d(0x17634514), v35
    0x2ff2c: v2ff2c(0x42b2c) = CONST 
    0x2ff4c: JUMPI v2ff2c(0x42b2c), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x4352c]
    =================================
    0x58: v58(0x18160ddd) = CONST 
    0x5d: v5d = EQ v58(0x18160ddd), v35
    0x3092c: v3092c(0x4352c) = CONST 
    0x3094c: JUMPI v3092c(0x4352c), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x43f2c]
    =================================
    0x63: v63(0x1b3ed722) = CONST 
    0x68: v68 = EQ v63(0x1b3ed722), v35
    0x3132c: v3132c(0x43f2c) = CONST 
    0x3134c: JUMPI v3132c(0x43f2c), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x4492c]
    =================================
    0x6e: v6e(0x23b872dd) = CONST 
    0x73: v73 = EQ v6e(0x23b872dd), v35
    0x31d2c: v31d2c(0x4492c) = CONST 
    0x31d4c: JUMPI v31d2c(0x4492c), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x4532c]
    =================================
    0x79: v79(0x2d578a66) = CONST 
    0x7e: v7e = EQ v79(0x2d578a66), v35
    0x3272c: v3272c(0x4532c) = CONST 
    0x3274c: JUMPI v3272c(0x4532c), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x45d2c]
    =================================
    0x84: v84(0x313ce567) = CONST 
    0x89: v89 = EQ v84(0x313ce567), v35
    0x3312c: v3312c(0x45d2c) = CONST 
    0x3314c: JUMPI v3312c(0x45d2c), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x4672c]
    =================================
    0x8f: v8f(0x48ca92fc) = CONST 
    0x94: v94 = EQ v8f(0x48ca92fc), v35
    0x33b2c: v33b2c(0x4672c) = CONST 
    0x33b4c: JUMPI v33b2c(0x4672c), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x4712c]
    =================================
    0x9a: v9a(0x49169f09) = CONST 
    0x9f: v9f = EQ v9a(0x49169f09), v35
    0x3452c: v3452c(0x4712c) = CONST 
    0x3454c: JUMPI v3452c(0x4712c), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x47b2c]
    =================================
    0xa5: va5(0x70a08231) = CONST 
    0xaa: vaa = EQ va5(0x70a08231), v35
    0x34f2c: v34f2c(0x47b2c) = CONST 
    0x34f4c: JUMPI v34f2c(0x47b2c), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x4852c]
    =================================
    0xb0: vb0(0x89476069) = CONST 
    0xb5: vb5 = EQ vb0(0x89476069), v35
    0x3592c: v3592c(0x4852c) = CONST 
    0x3594c: JUMPI v3592c(0x4852c), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x48f2c]
    =================================
    0xbb: vbb(0x8960c1c7) = CONST 
    0xc0: vc0 = EQ vbb(0x8960c1c7), v35
    0x3632c: v3632c(0x48f2c) = CONST 
    0x3634c: JUMPI v3632c(0x48f2c), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x4992c]
    =================================
    0xc6: vc6(0x8d8d838c) = CONST 
    0xcb: vcb = EQ vc6(0x8d8d838c), v35
    0x36d2c: v36d2c(0x4992c) = CONST 
    0x36d4c: JUMPI v36d2c(0x4992c), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x4a32c]
    =================================
    0xd1: vd1(0x8da5cb5b) = CONST 
    0xd6: vd6 = EQ vd1(0x8da5cb5b), v35
    0x3772c: v3772c(0x4a32c) = CONST 
    0x3774c: JUMPI v3772c(0x4a32c), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x4ad2c]
    =================================
    0xdc: vdc(0x956283d5) = CONST 
    0xe1: ve1 = EQ vdc(0x956283d5), v35
    0x3812c: v3812c(0x4ad2c) = CONST 
    0x3814c: JUMPI v3812c(0x4ad2c), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x4b72c]
    =================================
    0xe7: ve7(0x95d89b41) = CONST 
    0xec: vec = EQ ve7(0x95d89b41), v35
    0x38b2c: v38b2c(0x4b72c) = CONST 
    0x38b4c: JUMPI v38b2c(0x4b72c), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x4c12c]
    =================================
    0xf2: vf2(0xa4824d64) = CONST 
    0xf7: vf7 = EQ vf2(0xa4824d64), v35
    0x3952c: v3952c(0x4c12c) = CONST 
    0x3954c: JUMPI v3952c(0x4c12c), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x4cb2c]
    =================================
    0xfd: vfd(0xa9059cbb) = CONST 
    0x102: v102 = EQ vfd(0xa9059cbb), v35
    0x39f2c: v39f2c(0x4cb2c) = CONST 
    0x39f4c: JUMPI v39f2c(0x4cb2c), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x4d52c]
    =================================
    0x108: v108(0xb5541307) = CONST 
    0x10d: v10d = EQ v108(0xb5541307), v35
    0x3a92c: v3a92c(0x4d52c) = CONST 
    0x3a94c: JUMPI v3a92c(0x4d52c), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x4df2c]
    =================================
    0x113: v113(0xbafe7149) = CONST 
    0x118: v118 = EQ v113(0xbafe7149), v35
    0x3b32c: v3b32c(0x4df2c) = CONST 
    0x3b34c: JUMPI v3b32c(0x4df2c), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x4e92c]
    =================================
    0x11e: v11e(0xbe45fd62) = CONST 
    0x123: v123 = EQ v11e(0xbe45fd62), v35
    0x3bd2c: v3bd2c(0x4e92c) = CONST 
    0x3bd4c: JUMPI v3bd2c(0x4e92c), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x4f32c]
    =================================
    0x129: v129(0xbf65aa91) = CONST 
    0x12e: v12e = EQ v129(0xbf65aa91), v35
    0x3c72c: v3c72c(0x4f32c) = CONST 
    0x3c74c: JUMPI v3c72c(0x4f32c), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x4fd2c]
    =================================
    0x134: v134(0xca5fc2e8) = CONST 
    0x139: v139 = EQ v134(0xca5fc2e8), v35
    0x3d12c: v3d12c(0x4fd2c) = CONST 
    0x3d14c: JUMPI v3d12c(0x4fd2c), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x5072c]
    =================================
    0x13f: v13f(0xdd62ed3e) = CONST 
    0x144: v144 = EQ v13f(0xdd62ed3e), v35
    0x3db2c: v3db2c(0x5072c) = CONST 
    0x3db4c: JUMPI v3db2c(0x5072c), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0x5112c]
    =================================
    0x14a: v14a(0xdd7a1722) = CONST 
    0x14f: v14f = EQ v14a(0xdd7a1722), v35
    0x3e52c: v3e52c(0x5112c) = CONST 
    0x3e54c: JUMPI v3e52c(0x5112c), v14f

    Begin block 0x154
    prev=[0x149], succ=[0x15f, 0x51b2c]
    =================================
    0x155: v155(0xe086e5ec) = CONST 
    0x15a: v15a = EQ v155(0xe086e5ec), v35
    0x3ef2c: v3ef2c(0x51b2c) = CONST 
    0x3ef4c: JUMPI v3ef2c(0x51b2c), v15a

    Begin block 0x15f
    prev=[0x154], succ=[0x16a, 0x5252c]
    =================================
    0x160: v160(0xeca2ad9e) = CONST 
    0x165: v165 = EQ v160(0xeca2ad9e), v35
    0x3f92c: v3f92c(0x5252c) = CONST 
    0x3f94c: JUMPI v3f92c(0x5252c), v165

    Begin block 0x16a
    prev=[0x15f], succ=[0x40d2c, 0x52f2c]
    =================================
    0x16b: v16b(0xf7897017) = CONST 
    0x170: v170 = EQ v16b(0xf7897017), v35
    0x4032c: v4032c(0x52f2c) = CONST 
    0x4034c: JUMPI v4032c(0x52f2c), v170

    Begin block 0x40d2c
    prev=[0x0, 0x16a], succ=[]
    =================================
    0x40d4c: v40d4c(0x175) = CONST 
    0x40d6c: CALLPRIVATE v40d4c(0x175)

    Begin block 0x52f2c
    prev=[0x16a], succ=[]
    =================================
    0x52f4c: v52f4c(0x97e) = CONST 
    0x52f6c: CALLPRIVATE v52f4c(0x97e)

    Begin block 0x5252c
    prev=[0x15f], succ=[]
    =================================
    0x5254c: v5254c(0x953) = CONST 
    0x5256c: CALLPRIVATE v5254c(0x953)

    Begin block 0x51b2c
    prev=[0x154], succ=[]
    =================================
    0x51b4c: v51b4c(0x93c) = CONST 
    0x51b6c: CALLPRIVATE v51b4c(0x93c)

    Begin block 0x5112c
    prev=[0x149], succ=[]
    =================================
    0x5114c: v5114c(0x90d) = CONST 
    0x5116c: CALLPRIVATE v5114c(0x90d)

    Begin block 0x5072c
    prev=[0x13e], succ=[]
    =================================
    0x5074c: v5074c(0x896) = CONST 
    0x5076c: CALLPRIVATE v5074c(0x896)

    Begin block 0x4fd2c
    prev=[0x133], succ=[]
    =================================
    0x4fd4c: v4fd4c(0x855) = CONST 
    0x4fd6c: CALLPRIVATE v4fd4c(0x855)

    Begin block 0x4f32c
    prev=[0x128], succ=[]
    =================================
    0x4f34c: v4f34c(0x7fe) = CONST 
    0x4f36c: CALLPRIVATE v4f34c(0x7fe)

    Begin block 0x4e92c
    prev=[0x11d], succ=[]
    =================================
    0x4e94c: v4e94c(0x753) = CONST 
    0x4e96c: CALLPRIVATE v4e94c(0x753)

    Begin block 0x4df2c
    prev=[0x112], succ=[]
    =================================
    0x4df4c: v4df4c(0x728) = CONST 
    0x4df6c: CALLPRIVATE v4df4c(0x728)

    Begin block 0x4d52c
    prev=[0x107], succ=[]
    =================================
    0x4d54c: v4d54c(0x6fd) = CONST 
    0x4d56c: CALLPRIVATE v4d54c(0x6fd)

    Begin block 0x4cb2c
    prev=[0xfc], succ=[]
    =================================
    0x4cb4c: v4cb4c(0x698) = CONST 
    0x4cb6c: CALLPRIVATE v4cb4c(0x698)

    Begin block 0x4c12c
    prev=[0xf1], succ=[]
    =================================
    0x4c14c: v4c14c(0x676) = CONST 
    0x4c16c: CALLPRIVATE v4c14c(0x676)

    Begin block 0x4b72c
    prev=[0xe6], succ=[]
    =================================
    0x4b74c: v4b74c(0x5e6) = CONST 
    0x4b76c: CALLPRIVATE v4b74c(0x5e6)

    Begin block 0x4ad2c
    prev=[0xdb], succ=[]
    =================================
    0x4ad4c: v4ad4c(0x5a1) = CONST 
    0x4ad6c: CALLPRIVATE v4ad4c(0x5a1)

    Begin block 0x4a32c
    prev=[0xd0], succ=[]
    =================================
    0x4a34c: v4a34c(0x54a) = CONST 
    0x4a36c: CALLPRIVATE v4a34c(0x54a)

    Begin block 0x4992c
    prev=[0xc5], succ=[]
    =================================
    0x4994c: v4994c(0x51f) = CONST 
    0x4996c: CALLPRIVATE v4994c(0x51f)

    Begin block 0x48f2c
    prev=[0xba], succ=[]
    =================================
    0x48f4c: v48f4c(0x4da) = CONST 
    0x48f6c: CALLPRIVATE v48f4c(0x4da)

    Begin block 0x4852c
    prev=[0xaf], succ=[]
    =================================
    0x4854c: v4854c(0x497) = CONST 
    0x4856c: CALLPRIVATE v4854c(0x497)

    Begin block 0x47b2c
    prev=[0xa4], succ=[]
    =================================
    0x47b4c: v47b4c(0x440) = CONST 
    0x47b6c: CALLPRIVATE v47b4c(0x440)

    Begin block 0x4712c
    prev=[0x99], succ=[]
    =================================
    0x4714c: v4714c(0x422) = CONST 
    0x4716c: CALLPRIVATE v4714c(0x422)

    Begin block 0x4672c
    prev=[0x8e], succ=[]
    =================================
    0x4674c: v4674c(0x3e1) = CONST 
    0x4676c: CALLPRIVATE v4674c(0x3e1)

    Begin block 0x45d2c
    prev=[0x83], succ=[]
    =================================
    0x45d4c: v45d4c(0x3b6) = CONST 
    0x45d6c: CALLPRIVATE v45d4c(0x3b6)

    Begin block 0x4532c
    prev=[0x78], succ=[]
    =================================
    0x4534c: v4534c(0x375) = CONST 
    0x4536c: CALLPRIVATE v4534c(0x375)

    Begin block 0x4492c
    prev=[0x6d], succ=[]
    =================================
    0x4494c: v4494c(0x2f0) = CONST 
    0x4496c: CALLPRIVATE v4494c(0x2f0)

    Begin block 0x43f2c
    prev=[0x62], succ=[]
    =================================
    0x43f4c: v43f4c(0x2c5) = CONST 
    0x43f6c: CALLPRIVATE v43f4c(0x2c5)

    Begin block 0x4352c
    prev=[0x57], succ=[]
    =================================
    0x4354c: v4354c(0x29a) = CONST 
    0x4356c: CALLPRIVATE v4354c(0x29a)

    Begin block 0x42b2c
    prev=[0x4c], succ=[]
    =================================
    0x42b4c: v42b4c(0x26f) = CONST 
    0x42b6c: CALLPRIVATE v42b4c(0x26f)

    Begin block 0x4212c
    prev=[0x41], succ=[]
    =================================
    0x4214c: v4214c(0x20a) = CONST 
    0x4216c: CALLPRIVATE v4214c(0x20a)

    Begin block 0x4172c
    prev=[0xd], succ=[]
    =================================
    0x4174c: v4174c(0x17a) = CONST 
    0x4176c: CALLPRIVATE v4174c(0x17a)

}

function 0x1019(v1019arg0, v1019arg1) private {
    Begin block 0x1019
    prev=[], succ=[0x1025]
    =================================
    0x101a: v101a(0x0) = CONST 
    0x101d: v101d(0x1025) = CONST 
    0x1021: v1021(0xfa2) = CONST 
    0x1024: v1024_0 = CALLPRIVATE v1021(0xfa2), v1019arg0, v101d(0x1025)

    Begin block 0x1025
    prev=[0x1019], succ=[0x1041]
    =================================
    0x1028: v1028(0x104f) = CONST 
    0x102b: v102b(0x5) = CONST 
    0x102d: v102d = SLOAD v102b(0x5)
    0x102e: v102e(0x1041) = CONST 
    0x1031: v1031(0x64) = CONST 
    0x1034: v1034(0x1f61) = CONST 
    0x103a: v103a(0xffffffff) = CONST 
    0x103f: v103f(0x1f61) = AND v103a(0xffffffff), v1034(0x1f61)
    0x1040: v1040_0 = CALLPRIVATE v103f(0x1f61), v1031(0x64), v1024_0, v102e(0x1041)

    Begin block 0x1041
    prev=[0x1025], succ=[0x104f]
    =================================
    0x1042: v1042(0x1f9c) = CONST 
    0x1048: v1048(0xffffffff) = CONST 
    0x104d: v104d(0x1f9c) = AND v1048(0xffffffff), v1042(0x1f9c)
    0x104e: v104e_0 = CALLPRIVATE v104d(0x1f9c), v102d, v1040_0, v1028(0x104f)

    Begin block 0x104f
    prev=[0x1041], succ=[]
    =================================
    0x1056: RETURNPRIVATE v1019arg1, v104e_0

}

function fallback()() public {
    Begin block 0x175
    prev=[], succ=[]
    =================================
    0x176: v176(0x0) = CONST 
    0x179: REVERT v176(0x0), v176(0x0)

}

function name()() public {
    Begin block 0x17a
    prev=[], succ=[0x182, 0x186]
    =================================
    0x17b: v17b = CALLVALUE 
    0x17d: v17d = ISZERO v17b
    0x17e: v17e(0x186) = CONST 
    0x181: JUMPI v17e(0x186), v17d

    Begin block 0x182
    prev=[0x17a], succ=[]
    =================================
    0x182: v182(0x0) = CONST 
    0x185: REVERT v182(0x0), v182(0x0)

    Begin block 0x186
    prev=[0x17a], succ=[0x9bf]
    =================================
    0x188: v188(0x18f) = CONST 
    0x18b: v18b(0x9bf) = CONST 
    0x18e: JUMP v18b(0x9bf)

    Begin block 0x9bf
    prev=[0x186], succ=[0x18f]
    =================================
    0x9c0: v9c0(0x40) = CONST 
    0x9c3: v9c3 = MLOAD v9c0(0x40)
    0x9c6: v9c6 = ADD v9c3, v9c0(0x40)
    0x9c7: v9c7(0x40) = CONST 
    0x9c9: MSTORE v9c7(0x40), v9c6
    0x9cb: v9cb(0x9) = CONST 
    0x9ce: MSTORE v9c3, v9cb(0x9)
    0x9cf: v9cf(0x20) = CONST 
    0x9d1: v9d1 = ADD v9cf(0x20), v9c3
    0x9d2: v9d2(0x566974616c696b32580000000000000000000000000000000000000000000000) = CONST 
    0x9f4: MSTORE v9d1, v9d2(0x566974616c696b32580000000000000000000000000000000000000000000000)
    0x9f7: JUMP v188(0x18f)

    Begin block 0x18f
    prev=[0x9bf], succ=[0x1b4]
    =================================
    0x190: v190(0x40) = CONST 
    0x192: v192 = MLOAD v190(0x40)
    0x195: v195(0x20) = CONST 
    0x197: v197 = ADD v195(0x20), v192
    0x19a: v19a = SUB v197, v192
    0x19c: MSTORE v192, v19a
    0x1a0: v1a0 = MLOAD v9c3
    0x1a2: MSTORE v197, v1a0
    0x1a3: v1a3(0x20) = CONST 
    0x1a5: v1a5 = ADD v1a3(0x20), v197
    0x1a9: v1a9 = MLOAD v9c3
    0x1ab: v1ab(0x20) = CONST 
    0x1ad: v1ad = ADD v1ab(0x20), v9c3
    0x1b2: v1b2(0x0) = CONST 
    0x49d8: v49d8(0x1b4) = CONST 
    0x49f8: JUMP v49d8(0x1b4)

    Begin block 0x1b4
    prev=[0x18f, 0x1bd], succ=[0x1bd, 0x1cf]
    =================================
    0x1b4_0x0: v1b4_0 = PHI v1b2(0x0), v1c8
    0x1b7: v1b7 = LT v1b4_0, v1a9
    0x1b8: v1b8 = ISZERO v1b7
    0x1b9: v1b9(0x1cf) = CONST 
    0x1bc: JUMPI v1b9(0x1cf), v1b8

    Begin block 0x1bd
    prev=[0x1b4], succ=[0x1b4]
    =================================
    0x1bd_0x0: v1bd_0 = PHI v1b2(0x0), v1c8
    0x1bf: v1bf = ADD v1ad, v1bd_0
    0x1c0: v1c0 = MLOAD v1bf
    0x1c3: v1c3 = ADD v1a5, v1bd_0
    0x1c4: MSTORE v1c3, v1c0
    0x1c5: v1c5(0x20) = CONST 
    0x1c8: v1c8 = ADD v1bd_0, v1c5(0x20)
    0x1cb: v1cb(0x1b4) = CONST 
    0x1ce: JUMP v1cb(0x1b4)

    Begin block 0x1cf
    prev=[0x1b4], succ=[0x1e3, 0x1fc]
    =================================
    0x1d8: v1d8 = ADD v1a9, v1a5
    0x1da: v1da(0x1f) = CONST 
    0x1dc: v1dc = AND v1da(0x1f), v1a9
    0x1de: v1de = ISZERO v1dc
    0x1df: v1df(0x1fc) = CONST 
    0x1e2: JUMPI v1df(0x1fc), v1de

    Begin block 0x1e3
    prev=[0x1cf], succ=[0x1fc]
    =================================
    0x1e5: v1e5 = SUB v1d8, v1dc
    0x1e7: v1e7 = MLOAD v1e5
    0x1e8: v1e8(0x1) = CONST 
    0x1eb: v1eb(0x20) = CONST 
    0x1ed: v1ed = SUB v1eb(0x20), v1dc
    0x1ee: v1ee(0x100) = CONST 
    0x1f1: v1f1 = EXP v1ee(0x100), v1ed
    0x1f2: v1f2 = SUB v1f1, v1e8(0x1)
    0x1f3: v1f3 = NOT v1f2
    0x1f4: v1f4 = AND v1f3, v1e7
    0x1f6: MSTORE v1e5, v1f4
    0x1f7: v1f7(0x20) = CONST 
    0x1f9: v1f9 = ADD v1f7(0x20), v1e5
    0x53d8: v53d8(0x1fc) = CONST 
    0x53f8: JUMP v53d8(0x1fc)

    Begin block 0x1fc
    prev=[0x1cf, 0x1e3], succ=[]
    =================================
    0x1fc_0x1: v1fc_1 = PHI v1d8, v1f9
    0x202: v202(0x40) = CONST 
    0x204: v204 = MLOAD v202(0x40)
    0x207: v207 = SUB v1fc_1, v204
    0x209: RETURN v204, v207

}

function 0x1958(v1958arg0, v1958arg1, v1958arg2) private {
    Begin block 0x1958
    prev=[], succ=[0x19a4, 0x1a11]
    =================================
    0x1959: v1959(0x0) = CONST 
    0x195b: v195b(0x7) = CONST 
    0x195d: v195d(0x0) = CONST 
    0x195f: v195f = CALLER 
    0x1960: v1960(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1975: v1975 = AND v1960(0xffffffffffffffffffffffffffffffffffffffff), v195f
    0x1976: v1976(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x198b: v198b = AND v1976(0xffffffffffffffffffffffffffffffffffffffff), v1975
    0x198d: MSTORE v195d(0x0), v198b
    0x198e: v198e(0x20) = CONST 
    0x1990: v1990(0x20) = ADD v198e(0x20), v195d(0x0)
    0x1993: MSTORE v1990(0x20), v195b(0x7)
    0x1994: v1994(0x20) = CONST 
    0x1996: v1996(0x40) = ADD v1994(0x20), v1990(0x20)
    0x1997: v1997(0x0) = CONST 
    0x1999: v1999 = SHA3 v1997(0x0), v1996(0x40)
    0x199a: v199a = SLOAD v1999
    0x199b: v199b = NUMBER 
    0x199c: v199c = LT v199b, v199a
    0x199d: v199d = ISZERO v199c
    0x199e: v199e = ISZERO v199d
    0x199f: v199f = ISZERO v199e
    0x19a0: v19a0(0x1a11) = CONST 
    0x19a3: JUMPI v19a0(0x1a11), v199f

    Begin block 0x19a4
    prev=[0x1958], succ=[]
    =================================
    0x19a4: v19a4(0x40) = CONST 
    0x19a6: v19a6 = MLOAD v19a4(0x40)
    0x19a7: v19a7(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x19c9: MSTORE v19a6, v19a7(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x19ca: v19ca(0x4) = CONST 
    0x19cc: v19cc = ADD v19ca(0x4), v19a6
    0x19cf: v19cf(0x20) = CONST 
    0x19d1: v19d1 = ADD v19cf(0x20), v19cc
    0x19d4: v19d4 = SUB v19d1, v19cc
    0x19d6: MSTORE v19cc, v19d4
    0x19d7: v19d7(0x18) = CONST 
    0x19da: MSTORE v19d1, v19d7(0x18)
    0x19db: v19db(0x20) = CONST 
    0x19dd: v19dd = ADD v19db(0x20), v19d1
    0x19df: v19df(0x41646472657373206973207374696c6c206c6f636b65642e0000000000000000) = CONST 
    0x1a01: MSTORE v19dd, v19df(0x41646472657373206973207374696c6c206c6f636b65642e0000000000000000)
    0x1a03: v1a03(0x20) = CONST 
    0x1a05: v1a05 = ADD v1a03(0x20), v19dd
    0x1a09: v1a09(0x40) = CONST 
    0x1a0b: v1a0b = MLOAD v1a09(0x40)
    0x1a0e: v1a0e = SUB v1a05, v1a0b
    0x1a10: REVERT v1a0b, v1a0e

    Begin block 0x1a11
    prev=[0x1958], succ=[0x1a46, 0x1a56]
    =================================
    0x1a12: v1a12 = ADDRESS 
    0x1a13: v1a13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a28: v1a28 = AND v1a13(0xffffffffffffffffffffffffffffffffffffffff), v1a12
    0x1a2a: v1a2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a3f: v1a3f = AND v1a2a(0xffffffffffffffffffffffffffffffffffffffff), v1958arg1
    0x1a40: v1a40 = EQ v1a3f, v1a28
    0x1a41: v1a41 = ISZERO v1a40
    0x1a42: v1a42(0x1a56) = CONST 
    0x1a45: JUMPI v1a42(0x1a56), v1a41

    Begin block 0x1a46
    prev=[0x1a11], succ=[0x215e]
    =================================
    0x1a46: v1a46(0x1a4f) = CONST 
    0x1a49: v1a49 = CALLER 
    0x1a4b: v1a4b(0x215e) = CONST 
    0x1a4e: JUMP v1a4b(0x215e)

    Begin block 0x215e
    prev=[0x1a46], succ=[0x21ab, 0x2218]
    =================================
    0x215f: v215f(0x0) = CONST 
    0x2163: v2163(0x1) = CONST 
    0x2165: v2165(0x0) = CONST 
    0x2168: v2168(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x217d: v217d = AND v2168(0xffffffffffffffffffffffffffffffffffffffff), v1a49
    0x217e: v217e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2193: v2193 = AND v217e(0xffffffffffffffffffffffffffffffffffffffff), v217d
    0x2195: MSTORE v2165(0x0), v2193
    0x2196: v2196(0x20) = CONST 
    0x2198: v2198(0x20) = ADD v2196(0x20), v2165(0x0)
    0x219b: MSTORE v2198(0x20), v2163(0x1)
    0x219c: v219c(0x20) = CONST 
    0x219e: v219e(0x40) = ADD v219c(0x20), v2198(0x20)
    0x219f: v219f(0x0) = CONST 
    0x21a1: v21a1 = SHA3 v219f(0x0), v219e(0x40)
    0x21a2: v21a2 = SLOAD v21a1
    0x21a3: v21a3 = LT v21a2, v1958arg0
    0x21a4: v21a4 = ISZERO v21a3
    0x21a5: v21a5 = ISZERO v21a4
    0x21a6: v21a6 = ISZERO v21a5
    0x21a7: v21a7(0x2218) = CONST 
    0x21aa: JUMPI v21a7(0x2218), v21a6

    Begin block 0x21ab
    prev=[0x215e], succ=[]
    =================================
    0x21ab: v21ab(0x40) = CONST 
    0x21ad: v21ad = MLOAD v21ab(0x40)
    0x21ae: v21ae(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x21d0: MSTORE v21ad, v21ae(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x21d1: v21d1(0x4) = CONST 
    0x21d3: v21d3 = ADD v21d1(0x4), v21ad
    0x21d6: v21d6(0x20) = CONST 
    0x21d8: v21d8 = ADD v21d6(0x20), v21d3
    0x21db: v21db = SUB v21d8, v21d3
    0x21dd: MSTORE v21d3, v21db
    0x21de: v21de(0x20) = CONST 
    0x21e1: MSTORE v21d8, v21de(0x20)
    0x21e2: v21e2(0x20) = CONST 
    0x21e4: v21e4 = ADD v21e2(0x20), v21d8
    0x21e6: v21e6(0x4f776e657220646f65736e74206861766520656e6f75676820746f6b656e732e) = CONST 
    0x2208: MSTORE v21e4, v21e6(0x4f776e657220646f65736e74206861766520656e6f75676820746f6b656e732e)
    0x220a: v220a(0x20) = CONST 
    0x220c: v220c = ADD v220a(0x20), v21e4
    0x2210: v2210(0x40) = CONST 
    0x2212: v2212 = MLOAD v2210(0x40)
    0x2215: v2215 = SUB v220c, v2212
    0x2217: REVERT v2212, v2215

    Begin block 0x2218
    prev=[0x215e], succ=[0x2227, 0x2228]
    =================================
    0x2219: v2219(0x5) = CONST 
    0x221b: v221b(0x4) = CONST 
    0x221d: v221d = SLOAD v221b(0x4)
    0x221e: v221e = NUMBER 
    0x221f: v221f = SUB v221e, v221d
    0x2221: v2221(0x0) = ISZERO v2219(0x5)
    0x2222: v2222(0x1) = ISZERO v2221(0x0)
    0x2223: v2223(0x2228) = CONST 
    0x2226: JUMPI v2223(0x2228), v2222(0x1)

    Begin block 0x2227
    prev=[0x2218], succ=[]
    =================================
    0x2227: THROW 

    Begin block 0x2228
    prev=[0x2218], succ=[0x2235, 0x223c]
    =================================
    0x2229: v2229 = DIV v221f, v2219(0x5)
    0x222c: v222c(0x539) = CONST 
    0x2230: v2230 = GT v2229, v222c(0x539)
    0x2231: v2231(0x223c) = CONST 
    0x2234: JUMPI v2231(0x223c), v2230

    Begin block 0x2235
    prev=[0x2228], succ=[0x223e]
    =================================
    0x2235: v2235(0x539) = CONST 
    0x2238: v2238(0x223e) = CONST 
    0x223b: JUMP v2238(0x223e)

    Begin block 0x223e
    prev=[0x2235, 0x223c], succ=[0x22d0, 0x2318]
    =================================
    0x223e_0x0: v223e_0 = PHI v2229, v2235(0x539)
    0x223f: v223f = NUMBER 
    0x2240: v2240 = ADD v223f, v223e_0
    0x2241: v2241(0x7) = CONST 
    0x2243: v2243(0x0) = CONST 
    0x2246: v2246(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x225b: v225b = AND v2246(0xffffffffffffffffffffffffffffffffffffffff), v1a49
    0x225c: v225c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2271: v2271 = AND v225c(0xffffffffffffffffffffffffffffffffffffffff), v225b
    0x2273: MSTORE v2243(0x0), v2271
    0x2274: v2274(0x20) = CONST 
    0x2276: v2276(0x20) = ADD v2274(0x20), v2243(0x0)
    0x2279: MSTORE v2276(0x20), v2241(0x7)
    0x227a: v227a(0x20) = CONST 
    0x227c: v227c(0x40) = ADD v227a(0x20), v2276(0x20)
    0x227d: v227d(0x0) = CONST 
    0x227f: v227f = SHA3 v227d(0x0), v227c(0x40)
    0x2282: SSTORE v227f, v2240
    0x2284: v2284(0xa410) = CONST 
    0x2287: v2287 = NUMBER 
    0x2288: v2288 = ADD v2287, v2284(0xa410)
    0x2289: v2289(0x7) = CONST 
    0x228b: v228b(0x0) = CONST 
    0x228e: v228e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22a3: v22a3 = AND v228e(0xffffffffffffffffffffffffffffffffffffffff), v1a49
    0x22a4: v22a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22b9: v22b9 = AND v22a4(0xffffffffffffffffffffffffffffffffffffffff), v22a3
    0x22bb: MSTORE v228b(0x0), v22b9
    0x22bc: v22bc(0x20) = CONST 
    0x22be: v22be(0x20) = ADD v22bc(0x20), v228b(0x0)
    0x22c1: MSTORE v22be(0x20), v2289(0x7)
    0x22c2: v22c2(0x20) = CONST 
    0x22c4: v22c4(0x40) = ADD v22c2(0x20), v22be(0x20)
    0x22c5: v22c5(0x0) = CONST 
    0x22c7: v22c7 = SHA3 v22c5(0x0), v22c4(0x40)
    0x22c8: v22c8 = SLOAD v22c7
    0x22c9: v22c9 = LT v22c8, v2288
    0x22ca: v22ca = ISZERO v22c9
    0x22cb: v22cb = ISZERO v22ca
    0x22cc: v22cc(0x2318) = CONST 
    0x22cf: JUMPI v22cc(0x2318), v22cb

    Begin block 0x22d0
    prev=[0x223e], succ=[0x2318]
    =================================
    0x22d0: v22d0(0xa410) = CONST 
    0x22d3: v22d3 = NUMBER 
    0x22d4: v22d4 = ADD v22d3, v22d0(0xa410)
    0x22d5: v22d5(0x7) = CONST 
    0x22d7: v22d7(0x0) = CONST 
    0x22da: v22da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22ef: v22ef = AND v22da(0xffffffffffffffffffffffffffffffffffffffff), v1a49
    0x22f0: v22f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2305: v2305 = AND v22f0(0xffffffffffffffffffffffffffffffffffffffff), v22ef
    0x2307: MSTORE v22d7(0x0), v2305
    0x2308: v2308(0x20) = CONST 
    0x230a: v230a(0x20) = ADD v2308(0x20), v22d7(0x0)
    0x230d: MSTORE v230a(0x20), v22d5(0x7)
    0x230e: v230e(0x20) = CONST 
    0x2310: v2310(0x40) = ADD v230e(0x20), v230a(0x20)
    0x2311: v2311(0x0) = CONST 
    0x2313: v2313 = SHA3 v2311(0x0), v2310(0x40)
    0x2316: SSTORE v2313, v22d4
    0xb7d8: vb7d8(0x2318) = CONST 
    0xb7f8: JUMP vb7d8(0x2318)

    Begin block 0x2318
    prev=[0x223e, 0x22d0], succ=[0x2407]
    =================================
    0x2319: v2319(0x2322) = CONST 
    0x231e: v231e(0x2407) = CONST 
    0x2321: JUMP v231e(0x2407)

    Begin block 0x2407
    prev=[0x2318], succ=[0x241e]
    =================================
    0x2408: v2408(0x0) = CONST 
    0x240a: v240a(0x241e) = CONST 
    0x240e: v240e(0x0) = CONST 
    0x2410: v2410 = SLOAD v240e(0x0)
    0x2411: v2411(0x1f25) = CONST 
    0x2417: v2417(0xffffffff) = CONST 
    0x241c: v241c(0x1f25) = AND v2417(0xffffffff), v2411(0x1f25)
    0x241d: v241d_0 = CALLPRIVATE v241c(0x1f25), v1958arg0, v2410, v240a(0x241e)

    Begin block 0x241e
    prev=[0x2407], succ=[0x2476]
    =================================
    0x241f: v241f(0x0) = CONST 
    0x2423: SSTORE v241f(0x0), v241d_0
    0x2425: v2425(0x2476) = CONST 
    0x2429: v2429(0x1) = CONST 
    0x242b: v242b(0x0) = CONST 
    0x242e: v242e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2443: v2443 = AND v242e(0xffffffffffffffffffffffffffffffffffffffff), v1a49
    0x2444: v2444(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2459: v2459 = AND v2444(0xffffffffffffffffffffffffffffffffffffffff), v2443
    0x245b: MSTORE v242b(0x0), v2459
    0x245c: v245c(0x20) = CONST 
    0x245e: v245e(0x20) = ADD v245c(0x20), v242b(0x0)
    0x2461: MSTORE v245e(0x20), v2429(0x1)
    0x2462: v2462(0x20) = CONST 
    0x2464: v2464(0x40) = ADD v2462(0x20), v245e(0x20)
    0x2465: v2465(0x0) = CONST 
    0x2467: v2467 = SHA3 v2465(0x0), v2464(0x40)
    0x2468: v2468 = SLOAD v2467
    0x2469: v2469(0x1f25) = CONST 
    0x246f: v246f(0xffffffff) = CONST 
    0x2474: v2474(0x1f25) = AND v246f(0xffffffff), v2469(0x1f25)
    0x2475: v2475_0 = CALLPRIVATE v2474(0x1f25), v1958arg0, v2468, v2425(0x2476)

    Begin block 0x2476
    prev=[0x241e], succ=[0x2322]
    =================================
    0x2477: v2477(0x1) = CONST 
    0x2479: v2479(0x0) = CONST 
    0x247c: v247c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2491: v2491 = AND v247c(0xffffffffffffffffffffffffffffffffffffffff), v1a49
    0x2492: v2492(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24a7: v24a7 = AND v2492(0xffffffffffffffffffffffffffffffffffffffff), v2491
    0x24a9: MSTORE v2479(0x0), v24a7
    0x24aa: v24aa(0x20) = CONST 
    0x24ac: v24ac(0x20) = ADD v24aa(0x20), v2479(0x0)
    0x24af: MSTORE v24ac(0x20), v2477(0x1)
    0x24b0: v24b0(0x20) = CONST 
    0x24b2: v24b2(0x40) = ADD v24b0(0x20), v24ac(0x20)
    0x24b3: v24b3(0x0) = CONST 
    0x24b5: v24b5 = SHA3 v24b3(0x0), v24b2(0x40)
    0x24b8: SSTORE v24b5, v2475_0
    0x24ba: v24ba(0x1) = CONST 
    0x24c2: JUMP v2319(0x2322)

    Begin block 0x2322
    prev=[0x2476], succ=[0x2329, 0x2396]
    =================================
    0x2323: v2323 = ISZERO v24ba(0x1)
    0x2324: v2324 = ISZERO v2323
    0x2325: v2325(0x2396) = CONST 
    0x2328: JUMPI v2325(0x2396), v2324

    Begin block 0x2329
    prev=[0x2322], succ=[]
    =================================
    0x2329: v2329(0x40) = CONST 
    0x232b: v232b = MLOAD v2329(0x40)
    0x232c: v232c(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x234e: MSTORE v232b, v232c(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x234f: v234f(0x4) = CONST 
    0x2351: v2351 = ADD v234f(0x4), v232b
    0x2354: v2354(0x20) = CONST 
    0x2356: v2356 = ADD v2354(0x20), v2351
    0x2359: v2359 = SUB v2356, v2351
    0x235b: MSTORE v2351, v2359
    0x235c: v235c(0xe) = CONST 
    0x235f: MSTORE v2356, v235c(0xe)
    0x2360: v2360(0x20) = CONST 
    0x2362: v2362 = ADD v2360(0x20), v2356
    0x2364: v2364(0x4d696e74696e67206661696c6564000000000000000000000000000000000000) = CONST 
    0x2386: MSTORE v2362, v2364(0x4d696e74696e67206661696c6564000000000000000000000000000000000000)
    0x2388: v2388(0x20) = CONST 
    0x238a: v238a = ADD v2388(0x20), v2362
    0x238e: v238e(0x40) = CONST 
    0x2390: v2390 = MLOAD v238e(0x40)
    0x2393: v2393 = SUB v238a, v2390
    0x2395: REVERT v2390, v2393

    Begin block 0x2396
    prev=[0x2322], succ=[0x1a4f]
    =================================
    0x2398: v2398(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23ad: v23ad = AND v2398(0xffffffffffffffffffffffffffffffffffffffff), v1a49
    0x23ae: v23ae(0x0) = CONST 
    0x23b0: v23b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23c5: v23c5(0x0) = AND v23b0(0xffffffffffffffffffffffffffffffffffffffff), v23ae(0x0)
    0x23c6: v23c6(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x23e8: v23e8(0x40) = CONST 
    0x23ea: v23ea = MLOAD v23e8(0x40)
    0x23ee: MSTORE v23ea, v1958arg0
    0x23ef: v23ef(0x20) = CONST 
    0x23f1: v23f1 = ADD v23ef(0x20), v23ea
    0x23f5: v23f5(0x40) = CONST 
    0x23f7: v23f7 = MLOAD v23f5(0x40)
    0x23fa: v23fa = SUB v23f1, v23f7
    0x23fc: LOG3 v23f7, v23fa, v23c6(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v23c5(0x0), v23ad
    0x23fd: v23fd(0x1) = CONST 
    0x2406: JUMP v1a46(0x1a4f)

    Begin block 0x1a4f
    prev=[0x2396], succ=[0x17010]
    =================================
    0x1a52: v1a52(0x17010) = CONST 
    0x1a55: JUMP v1a52(0x17010)

    Begin block 0x17010
    prev=[0x1a4f], succ=[]
    =================================
    0x17015: RETURNPRIVATE v1958arg2, v23fd(0x1)

    Begin block 0x223c
    prev=[0x2228], succ=[0x223e]
    =================================
    0xadd8: vadd8(0x223e) = CONST 
    0xadf8: JUMP vadd8(0x223e)

    Begin block 0x1a56
    prev=[0x1a11], succ=[0x1a60]
    =================================
    0x1a57: v1a57(0x1a60) = CONST 
    0x1a5c: v1a5c(0x1fc3) = CONST 
    0x1a5f: v1a5f_0 = CALLPRIVATE v1a5c(0x1fc3), v1958arg0, v1958arg1, v1a57(0x1a60)

    Begin block 0x1a60
    prev=[0x1a56], succ=[0x17081]
    =================================
    0x7bd8: v7bd8(0x17081) = CONST 
    0x7bf8: JUMP v7bd8(0x17081)

    Begin block 0x17081
    prev=[0x1a60], succ=[]
    =================================
    0x17086: RETURNPRIVATE v1958arg2, v1a5f_0

}

function 0x1a69(v1a69arg0) private {
    Begin block 0x1a69
    prev=[], succ=[0x1a86]
    =================================
    0x1a6a: v1a6a(0x0) = CONST 
    0x1a6c: v1a6c(0x1a94) = CONST 
    0x1a6f: v1a6f(0x64) = CONST 
    0x1a71: v1a71(0x1a86) = CONST 
    0x1a74: v1a74(0x1e) = CONST 
    0x1a76: v1a76(0x6) = CONST 
    0x1a78: v1a78 = SLOAD v1a76(0x6)
    0x1a79: v1a79(0x1f61) = CONST 
    0x1a7f: v1a7f(0xffffffff) = CONST 
    0x1a84: v1a84(0x1f61) = AND v1a7f(0xffffffff), v1a79(0x1f61)
    0x1a85: v1a85_0 = CALLPRIVATE v1a84(0x1f61), v1a74(0x1e), v1a78, v1a71(0x1a86)

    Begin block 0x1a86
    prev=[0x1a69], succ=[0x1a94]
    =================================
    0x1a87: v1a87(0x1f9c) = CONST 
    0x1a8d: v1a8d(0xffffffff) = CONST 
    0x1a92: v1a92(0x1f9c) = AND v1a8d(0xffffffff), v1a87(0x1f9c)
    0x1a93: v1a93_0 = CALLPRIVATE v1a92(0x1f9c), v1a6f(0x64), v1a85_0, v1a6c(0x1a94)

    Begin block 0x1a94
    prev=[0x1a86], succ=[]
    =================================
    0x1a98: RETURNPRIVATE v1a69arg0, v1a93_0

}

function 0x1a99(v1a99arg0) private {
    Begin block 0x1a99
    prev=[], succ=[0x1ab6]
    =================================
    0x1a9a: v1a9a(0x0) = CONST 
    0x1a9c: v1a9c(0x1ac4) = CONST 
    0x1a9f: v1a9f(0x64) = CONST 
    0x1aa1: v1aa1(0x1ab6) = CONST 
    0x1aa4: v1aa4(0x1e) = CONST 
    0x1aa6: v1aa6(0x5) = CONST 
    0x1aa8: v1aa8 = SLOAD v1aa6(0x5)
    0x1aa9: v1aa9(0x1f61) = CONST 
    0x1aaf: v1aaf(0xffffffff) = CONST 
    0x1ab4: v1ab4(0x1f61) = AND v1aaf(0xffffffff), v1aa9(0x1f61)
    0x1ab5: v1ab5_0 = CALLPRIVATE v1ab4(0x1f61), v1aa4(0x1e), v1aa8, v1aa1(0x1ab6)

    Begin block 0x1ab6
    prev=[0x1a99], succ=[0x1ac4]
    =================================
    0x1ab7: v1ab7(0x1f9c) = CONST 
    0x1abd: v1abd(0xffffffff) = CONST 
    0x1ac2: v1ac2(0x1f9c) = AND v1abd(0xffffffff), v1ab7(0x1f9c)
    0x1ac3: v1ac3_0 = CALLPRIVATE v1ac2(0x1f9c), v1a9f(0x64), v1ab5_0, v1a9c(0x1ac4)

    Begin block 0x1ac4
    prev=[0x1ab6], succ=[]
    =================================
    0x1ac8: RETURNPRIVATE v1a99arg0, v1ac3_0

}

function 0x1cad(v1cadarg0, v1cadarg1) private {
    Begin block 0x1cad
    prev=[], succ=[0x1ccb]
    =================================
    0x1cae: v1cae(0x0) = CONST 
    0x1cb1: v1cb1(0x1cd9) = CONST 
    0x1cb4: v1cb4(0x5) = CONST 
    0x1cb6: v1cb6 = SLOAD v1cb4(0x5)
    0x1cb7: v1cb7(0x1ccb) = CONST 
    0x1cbb: v1cbb(0x6) = CONST 
    0x1cbd: v1cbd = SLOAD v1cbb(0x6)
    0x1cbe: v1cbe(0x1f61) = CONST 
    0x1cc4: v1cc4(0xffffffff) = CONST 
    0x1cc9: v1cc9(0x1f61) = AND v1cc4(0xffffffff), v1cbe(0x1f61)
    0x1cca: v1cca_0 = CALLPRIVATE v1cc9(0x1f61), v1cadarg0, v1cbd, v1cb7(0x1ccb)

    Begin block 0x1ccb
    prev=[0x1cad], succ=[0x1cd9]
    =================================
    0x1ccc: v1ccc(0x1f9c) = CONST 
    0x1cd2: v1cd2(0xffffffff) = CONST 
    0x1cd7: v1cd7(0x1f9c) = AND v1cd2(0xffffffff), v1ccc(0x1f9c)
    0x1cd8: v1cd8_0 = CALLPRIVATE v1cd7(0x1f9c), v1cb6, v1cca_0, v1cb1(0x1cd9)

    Begin block 0x1cd9
    prev=[0x1ccb], succ=[0x1cf7]
    =================================
    0x1cdc: v1cdc(0x1d14) = CONST 
    0x1cdf: v1cdf(0x1d05) = CONST 
    0x1ce2: v1ce2(0x5) = CONST 
    0x1ce4: v1ce4 = SLOAD v1ce2(0x5)
    0x1ce5: v1ce5(0x1cf7) = CONST 
    0x1cea: v1cea(0x1f61) = CONST 
    0x1cf0: v1cf0(0xffffffff) = CONST 
    0x1cf5: v1cf5(0x1f61) = AND v1cf0(0xffffffff), v1cea(0x1f61)
    0x1cf6: v1cf6_0 = CALLPRIVATE v1cf5(0x1f61), v1cadarg0, v1cd8_0, v1ce5(0x1cf7)

    Begin block 0x1cf7
    prev=[0x1cd9], succ=[0x1d05]
    =================================
    0x1cf8: v1cf8(0x1f9c) = CONST 
    0x1cfe: v1cfe(0xffffffff) = CONST 
    0x1d03: v1d03(0x1f9c) = AND v1cfe(0xffffffff), v1cf8(0x1f9c)
    0x1d04: v1d04_0 = CALLPRIVATE v1d03(0x1f9c), v1ce4, v1cf6_0, v1cdf(0x1d05)

    Begin block 0x1d05
    prev=[0x1cf7], succ=[0x1d14]
    =================================
    0x1d07: v1d07(0x1f43) = CONST 
    0x1d0d: v1d0d(0xffffffff) = CONST 
    0x1d12: v1d12(0x1f43) = AND v1d0d(0xffffffff), v1d07(0x1f43)
    0x1d13: v1d13_0 = CALLPRIVATE v1d12(0x1f43), v1d04_0, v1cd8_0, v1cdc(0x1d14)

    Begin block 0x1d14
    prev=[0x1d05], succ=[]
    =================================
    0x1d1e: RETURNPRIVATE v1cadarg1, v1d13_0

}

function 0x1def(v1defarg0) private {
    Begin block 0x1def
    prev=[], succ=[0x1e47, 0x1e4b]
    =================================
    0x1df0: v1df0(0x3) = CONST 
    0x1df2: v1df2(0x0) = CONST 
    0x1df5: v1df5 = SLOAD v1df0(0x3)
    0x1df7: v1df7(0x100) = CONST 
    0x1dfa: v1dfa(0x1) = EXP v1df7(0x100), v1df2(0x0)
    0x1dfc: v1dfc = DIV v1df5, v1dfa(0x1)
    0x1dfd: v1dfd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e12: v1e12 = AND v1dfd(0xffffffffffffffffffffffffffffffffffffffff), v1dfc
    0x1e13: v1e13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e28: v1e28 = AND v1e13(0xffffffffffffffffffffffffffffffffffffffff), v1e12
    0x1e29: v1e29 = CALLER 
    0x1e2a: v1e2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e3f: v1e3f = AND v1e2a(0xffffffffffffffffffffffffffffffffffffffff), v1e29
    0x1e40: v1e40 = EQ v1e3f, v1e28
    0x1e41: v1e41 = ISZERO v1e40
    0x1e42: v1e42 = ISZERO v1e41
    0x1e43: v1e43(0x1e4b) = CONST 
    0x1e46: JUMPI v1e43(0x1e4b), v1e42

    Begin block 0x1e47
    prev=[0x1def], succ=[]
    =================================
    0x1e47: v1e47(0x0) = CONST 
    0x1e4a: REVERT v1e47(0x0), v1e47(0x0)

    Begin block 0x1e4b
    prev=[0x1def], succ=[0x1eb3]
    =================================
    0x1e4c: v1e4c(0x3) = CONST 
    0x1e4e: v1e4e(0x0) = CONST 
    0x1e51: v1e51 = SLOAD v1e4c(0x3)
    0x1e53: v1e53(0x100) = CONST 
    0x1e56: v1e56(0x1) = EXP v1e53(0x100), v1e4e(0x0)
    0x1e58: v1e58 = DIV v1e51, v1e56(0x1)
    0x1e59: v1e59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e6e: v1e6e = AND v1e59(0xffffffffffffffffffffffffffffffffffffffff), v1e58
    0x1e6f: v1e6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e84: v1e84 = AND v1e6f(0xffffffffffffffffffffffffffffffffffffffff), v1e6e
    0x1e85: v1e85(0x8fc) = CONST 
    0x1e88: v1e88(0x1eb3) = CONST 
    0x1e8b: v1e8b(0x6) = CONST 
    0x1e8d: v1e8d = SLOAD v1e8b(0x6)
    0x1e8e: v1e8e = ADDRESS 
    0x1e8f: v1e8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ea4: v1ea4 = AND v1e8f(0xffffffffffffffffffffffffffffffffffffffff), v1e8e
    0x1ea5: v1ea5 = BALANCE v1ea4
    0x1ea6: v1ea6(0x1f43) = CONST 
    0x1eac: v1eac(0xffffffff) = CONST 
    0x1eb1: v1eb1(0x1f43) = AND v1eac(0xffffffff), v1ea6(0x1f43)
    0x1eb2: v1eb2_0 = CALLPRIVATE v1eb1(0x1f43), v1e8d, v1ea5, v1e88(0x1eb3)

    Begin block 0x1eb3
    prev=[0x1e4b], succ=[0x1ed5, 0x1ede]
    =================================
    0x1eb6: v1eb6 = ISZERO v1eb2_0
    0x1eb7: v1eb7 = MUL v1eb6, v1e85(0x8fc)
    0x1eb9: v1eb9(0x40) = CONST 
    0x1ebb: v1ebb = MLOAD v1eb9(0x40)
    0x1ebc: v1ebc(0x0) = CONST 
    0x1ebe: v1ebe(0x40) = CONST 
    0x1ec0: v1ec0 = MLOAD v1ebe(0x40)
    0x1ec3: v1ec3 = SUB v1ebb, v1ec0
    0x1ec8: v1ec8 = CALL v1eb7, v1e84, v1eb2_0, v1ec0, v1ec3, v1ec0, v1ebc(0x0)
    0x1ece: v1ece = ISZERO v1ec8
    0x1ed0: v1ed0 = ISZERO v1ece
    0x1ed1: v1ed1(0x1ede) = CONST 
    0x1ed4: JUMPI v1ed1(0x1ede), v1ed0

    Begin block 0x1ed5
    prev=[0x1eb3], succ=[]
    =================================
    0x1ed5: v1ed5 = RETURNDATASIZE 
    0x1ed6: v1ed6(0x0) = CONST 
    0x1ed9: RETURNDATACOPY v1ed6(0x0), v1ed6(0x0), v1ed5
    0x1eda: v1eda = RETURNDATASIZE 
    0x1edb: v1edb(0x0) = CONST 
    0x1edd: REVERT v1edb(0x0), v1eda

    Begin block 0x1ede
    prev=[0x1eb3], succ=[]
    =================================
    0x1ee0: RETURNPRIVATE v1defarg0

}

function 0x1ee7(v1ee7arg0, v1ee7arg1) private {
    Begin block 0x1ee7
    prev=[], succ=[0x1ef3]
    =================================
    0x1ee8: v1ee8(0x0) = CONST 
    0x1eeb: v1eeb(0x1ef3) = CONST 
    0x1eef: v1eef(0x1cad) = CONST 
    0x1ef2: v1ef2_0 = CALLPRIVATE v1eef(0x1cad), v1ee7arg0, v1eeb(0x1ef3)

    Begin block 0x1ef3
    prev=[0x1ee7], succ=[0x1f0f]
    =================================
    0x1ef6: v1ef6(0x1f1d) = CONST 
    0x1ef9: v1ef9(0x6) = CONST 
    0x1efb: v1efb = SLOAD v1ef9(0x6)
    0x1efc: v1efc(0x1f0f) = CONST 
    0x1eff: v1eff(0x64) = CONST 
    0x1f02: v1f02(0x1f61) = CONST 
    0x1f08: v1f08(0xffffffff) = CONST 
    0x1f0d: v1f0d(0x1f61) = AND v1f08(0xffffffff), v1f02(0x1f61)
    0x1f0e: v1f0e_0 = CALLPRIVATE v1f0d(0x1f61), v1eff(0x64), v1ef2_0, v1efc(0x1f0f)

    Begin block 0x1f0f
    prev=[0x1ef3], succ=[0x1f1d]
    =================================
    0x1f10: v1f10(0x1f9c) = CONST 
    0x1f16: v1f16(0xffffffff) = CONST 
    0x1f1b: v1f1b(0x1f9c) = AND v1f16(0xffffffff), v1f10(0x1f9c)
    0x1f1c: v1f1c_0 = CALLPRIVATE v1f1b(0x1f9c), v1efb, v1f0e_0, v1ef6(0x1f1d)

    Begin block 0x1f1d
    prev=[0x1f0f], succ=[]
    =================================
    0x1f24: RETURNPRIVATE v1ee7arg1, v1f1c_0

}

function 0x1f25(v1f25arg0, v1f25arg1, v1f25arg2) private {
    Begin block 0x1f25
    prev=[], succ=[0x1f38, 0x1f39]
    =================================
    0x1f26: v1f26(0x0) = CONST 
    0x1f2b: v1f2b = ADD v1f25arg1, v1f25arg0
    0x1f30: v1f30 = LT v1f2b, v1f25arg1
    0x1f31: v1f31 = ISZERO v1f30
    0x1f32: v1f32 = ISZERO v1f31
    0x1f33: v1f33 = ISZERO v1f32
    0x1f34: v1f34(0x1f39) = CONST 
    0x1f37: JUMPI v1f34(0x1f39), v1f33

    Begin block 0x1f38
    prev=[0x1f25], succ=[]
    =================================
    0x1f38: THROW 

    Begin block 0x1f39
    prev=[0x1f25], succ=[]
    =================================
    0x1f42: RETURNPRIVATE v1f25arg2, v1f2b

}

function 0x1f43(v1f43arg0, v1f43arg1, v1f43arg2) private {
    Begin block 0x1f43
    prev=[], succ=[0x1f51, 0x1f52]
    =================================
    0x1f44: v1f44(0x0) = CONST 
    0x1f49: v1f49 = GT v1f43arg0, v1f43arg1
    0x1f4a: v1f4a = ISZERO v1f49
    0x1f4b: v1f4b = ISZERO v1f4a
    0x1f4c: v1f4c = ISZERO v1f4b
    0x1f4d: v1f4d(0x1f52) = CONST 
    0x1f50: JUMPI v1f4d(0x1f52), v1f4c

    Begin block 0x1f51
    prev=[0x1f43], succ=[]
    =================================
    0x1f51: THROW 

    Begin block 0x1f52
    prev=[0x1f43], succ=[]
    =================================
    0x1f55: v1f55 = SUB v1f43arg1, v1f43arg0
    0x1f60: RETURNPRIVATE v1f43arg2, v1f55

}

function 0x1f61(v1f61arg0, v1f61arg1, v1f61arg2) private {
    Begin block 0x1f61
    prev=[], succ=[0x1f6e, 0x1f76]
    =================================
    0x1f62: v1f62(0x0) = CONST 
    0x1f65: v1f65(0x0) = CONST 
    0x1f68: v1f68 = EQ v1f61arg1, v1f65(0x0)
    0x1f69: v1f69 = ISZERO v1f68
    0x1f6a: v1f6a(0x1f76) = CONST 
    0x1f6d: JUMPI v1f6a(0x1f76), v1f69

    Begin block 0x1f6e
    prev=[0x1f61], succ=[0x17035]
    =================================
    0x1f6e: v1f6e(0x0) = CONST 
    0x1f72: v1f72(0x17035) = CONST 
    0x1f75: JUMP v1f72(0x17035)

    Begin block 0x17035
    prev=[0x1f6e], succ=[]
    =================================
    0x1703b: RETURNPRIVATE v1f61arg2, v1f6e(0x0)

    Begin block 0x1f76
    prev=[0x1f61], succ=[0x1f86, 0x1f87]
    =================================
    0x1f79: v1f79 = MUL v1f61arg1, v1f61arg0
    0x1f80: v1f80 = ISZERO v1f61arg1
    0x1f81: v1f81 = ISZERO v1f80
    0x1f82: v1f82(0x1f87) = CONST 
    0x1f85: JUMPI v1f82(0x1f87), v1f81

    Begin block 0x1f86
    prev=[0x1f76], succ=[]
    =================================
    0x1f86: THROW 

    Begin block 0x1f87
    prev=[0x1f76], succ=[0x1f90, 0x1f91]
    =================================
    0x1f88: v1f88 = DIV v1f79, v1f61arg1
    0x1f89: v1f89 = EQ v1f88, v1f61arg0
    0x1f8a: v1f8a = ISZERO v1f89
    0x1f8b: v1f8b = ISZERO v1f8a
    0x1f8c: v1f8c(0x1f91) = CONST 
    0x1f8f: JUMPI v1f8c(0x1f91), v1f8b

    Begin block 0x1f90
    prev=[0x1f87], succ=[]
    =================================
    0x1f90: THROW 

    Begin block 0x1f91
    prev=[0x1f87], succ=[0x1705b]
    =================================
    0xa3d8: va3d8(0x1705b) = CONST 
    0xa3f8: JUMP va3d8(0x1705b)

    Begin block 0x1705b
    prev=[0x1f91], succ=[]
    =================================
    0x17061: RETURNPRIVATE v1f61arg2, v1f79

}

function 0x1f9c(v1f9carg0, v1f9carg1, v1f9carg2) private {
    Begin block 0x1f9c
    prev=[], succ=[0x1faa, 0x1fab]
    =================================
    0x1f9d: v1f9d(0x0) = CONST 
    0x1fa0: v1fa0(0x0) = CONST 
    0x1fa3: v1fa3 = GT v1f9carg0, v1fa0(0x0)
    0x1fa4: v1fa4 = ISZERO v1fa3
    0x1fa5: v1fa5 = ISZERO v1fa4
    0x1fa6: v1fa6(0x1fab) = CONST 
    0x1fa9: JUMPI v1fa6(0x1fab), v1fa5

    Begin block 0x1faa
    prev=[0x1f9c], succ=[]
    =================================
    0x1faa: THROW 

    Begin block 0x1fab
    prev=[0x1f9c], succ=[0x1fb5, 0x1fb6]
    =================================
    0x1faf: v1faf = ISZERO v1f9carg0
    0x1fb0: v1fb0 = ISZERO v1faf
    0x1fb1: v1fb1(0x1fb6) = CONST 
    0x1fb4: JUMPI v1fb1(0x1fb6), v1fb0

    Begin block 0x1fb5
    prev=[0x1fab], succ=[]
    =================================
    0x1fb5: THROW 

    Begin block 0x1fb6
    prev=[0x1fab], succ=[]
    =================================
    0x1fb7: v1fb7 = DIV v1f9carg1, v1f9carg0
    0x1fc2: RETURNPRIVATE v1f9carg2, v1fb7

}

function 0x1fc3(v1fc3arg0, v1fc3arg1, v1fc3arg2) private {
    Begin block 0x1fc3
    prev=[], succ=[0x2017]
    =================================
    0x1fc4: v1fc4(0x0) = CONST 
    0x1fc6: v1fc6(0x2017) = CONST 
    0x1fca: v1fca(0x1) = CONST 
    0x1fcc: v1fcc(0x0) = CONST 
    0x1fce: v1fce = CALLER 
    0x1fcf: v1fcf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fe4: v1fe4 = AND v1fcf(0xffffffffffffffffffffffffffffffffffffffff), v1fce
    0x1fe5: v1fe5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ffa: v1ffa = AND v1fe5(0xffffffffffffffffffffffffffffffffffffffff), v1fe4
    0x1ffc: MSTORE v1fcc(0x0), v1ffa
    0x1ffd: v1ffd(0x20) = CONST 
    0x1fff: v1fff(0x20) = ADD v1ffd(0x20), v1fcc(0x0)
    0x2002: MSTORE v1fff(0x20), v1fca(0x1)
    0x2003: v2003(0x20) = CONST 
    0x2005: v2005(0x40) = ADD v2003(0x20), v1fff(0x20)
    0x2006: v2006(0x0) = CONST 
    0x2008: v2008 = SHA3 v2006(0x0), v2005(0x40)
    0x2009: v2009 = SLOAD v2008
    0x200a: v200a(0x1f43) = CONST 
    0x2010: v2010(0xffffffff) = CONST 
    0x2015: v2015(0x1f43) = AND v2010(0xffffffff), v200a(0x1f43)
    0x2016: v2016_0 = CALLPRIVATE v2015(0x1f43), v1fc3arg0, v2009, v1fc6(0x2017)

    Begin block 0x2017
    prev=[0x1fc3], succ=[0x20ac]
    =================================
    0x2018: v2018(0x1) = CONST 
    0x201a: v201a(0x0) = CONST 
    0x201c: v201c = CALLER 
    0x201d: v201d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2032: v2032 = AND v201d(0xffffffffffffffffffffffffffffffffffffffff), v201c
    0x2033: v2033(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2048: v2048 = AND v2033(0xffffffffffffffffffffffffffffffffffffffff), v2032
    0x204a: MSTORE v201a(0x0), v2048
    0x204b: v204b(0x20) = CONST 
    0x204d: v204d(0x20) = ADD v204b(0x20), v201a(0x0)
    0x2050: MSTORE v204d(0x20), v2018(0x1)
    0x2051: v2051(0x20) = CONST 
    0x2053: v2053(0x40) = ADD v2051(0x20), v204d(0x20)
    0x2054: v2054(0x0) = CONST 
    0x2056: v2056 = SHA3 v2054(0x0), v2053(0x40)
    0x2059: SSTORE v2056, v2016_0
    0x205b: v205b(0x20ac) = CONST 
    0x205f: v205f(0x1) = CONST 
    0x2061: v2061(0x0) = CONST 
    0x2064: v2064(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2079: v2079 = AND v2064(0xffffffffffffffffffffffffffffffffffffffff), v1fc3arg1
    0x207a: v207a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x208f: v208f = AND v207a(0xffffffffffffffffffffffffffffffffffffffff), v2079
    0x2091: MSTORE v2061(0x0), v208f
    0x2092: v2092(0x20) = CONST 
    0x2094: v2094(0x20) = ADD v2092(0x20), v2061(0x0)
    0x2097: MSTORE v2094(0x20), v205f(0x1)
    0x2098: v2098(0x20) = CONST 
    0x209a: v209a(0x40) = ADD v2098(0x20), v2094(0x20)
    0x209b: v209b(0x0) = CONST 
    0x209d: v209d = SHA3 v209b(0x0), v209a(0x40)
    0x209e: v209e = SLOAD v209d
    0x209f: v209f(0x1f25) = CONST 
    0x20a5: v20a5(0xffffffff) = CONST 
    0x20aa: v20aa(0x1f25) = AND v20a5(0xffffffff), v209f(0x1f25)
    0x20ab: v20ab_0 = CALLPRIVATE v20aa(0x1f25), v1fc3arg0, v209e, v205b(0x20ac)

    Begin block 0x20ac
    prev=[0x2017], succ=[]
    =================================
    0x20ad: v20ad(0x1) = CONST 
    0x20af: v20af(0x0) = CONST 
    0x20b2: v20b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20c7: v20c7 = AND v20b2(0xffffffffffffffffffffffffffffffffffffffff), v1fc3arg1
    0x20c8: v20c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20dd: v20dd = AND v20c8(0xffffffffffffffffffffffffffffffffffffffff), v20c7
    0x20df: MSTORE v20af(0x0), v20dd
    0x20e0: v20e0(0x20) = CONST 
    0x20e2: v20e2(0x20) = ADD v20e0(0x20), v20af(0x0)
    0x20e5: MSTORE v20e2(0x20), v20ad(0x1)
    0x20e6: v20e6(0x20) = CONST 
    0x20e8: v20e8(0x40) = ADD v20e6(0x20), v20e2(0x20)
    0x20e9: v20e9(0x0) = CONST 
    0x20eb: v20eb = SHA3 v20e9(0x0), v20e8(0x40)
    0x20ee: SSTORE v20eb, v20ab_0
    0x20f1: v20f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2106: v2106 = AND v20f1(0xffffffffffffffffffffffffffffffffffffffff), v1fc3arg1
    0x2107: v2107 = CALLER 
    0x2108: v2108(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x211d: v211d = AND v2108(0xffffffffffffffffffffffffffffffffffffffff), v2107
    0x211e: v211e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x2140: v2140(0x40) = CONST 
    0x2142: v2142 = MLOAD v2140(0x40)
    0x2146: MSTORE v2142, v1fc3arg0
    0x2147: v2147(0x20) = CONST 
    0x2149: v2149 = ADD v2147(0x20), v2142
    0x214d: v214d(0x40) = CONST 
    0x214f: v214f = MLOAD v214d(0x40)
    0x2152: v2152 = SUB v2149, v214f
    0x2154: LOG3 v214f, v2152, v211e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v211d, v2106
    0x2155: v2155(0x1) = CONST 
    0x215d: RETURNPRIVATE v1fc3arg2, v2155(0x1)

}

function approve(address,uint256)() public {
    Begin block 0x20a
    prev=[], succ=[0x212, 0x216]
    =================================
    0x20b: v20b = CALLVALUE 
    0x20d: v20d = ISZERO v20b
    0x20e: v20e(0x216) = CONST 
    0x211: JUMPI v20e(0x216), v20d

    Begin block 0x212
    prev=[0x20a], succ=[]
    =================================
    0x212: v212(0x0) = CONST 
    0x215: REVERT v212(0x0), v212(0x0)

    Begin block 0x216
    prev=[0x20a], succ=[0x9f8]
    =================================
    0x218: v218(0x255) = CONST 
    0x21b: v21b(0x4) = CONST 
    0x21e: v21e = CALLDATASIZE 
    0x21f: v21f = SUB v21e, v21b(0x4)
    0x221: v221 = ADD v21b(0x4), v21f
    0x225: v225 = CALLDATALOAD v21b(0x4)
    0x226: v226(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23b: v23b = AND v226(0xffffffffffffffffffffffffffffffffffffffff), v225
    0x23d: v23d(0x20) = CONST 
    0x23f: v23f(0x24) = ADD v23d(0x20), v21b(0x4)
    0x245: v245 = CALLDATALOAD v23f(0x24)
    0x247: v247(0x20) = CONST 
    0x249: v249(0x44) = ADD v247(0x20), v23f(0x24)
    0x251: v251(0x9f8) = CONST 
    0x254: JUMP v251(0x9f8)

    Begin block 0x9f8
    prev=[0x216], succ=[0xa1b, 0xa1f]
    =================================
    0x9f9: v9f9(0x0) = CONST 
    0x9fd: v9fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa12: va12 = AND v9fd(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0xa13: va13 = EQ va12, v9f9(0x0)
    0xa14: va14 = ISZERO va13
    0xa15: va15 = ISZERO va14
    0xa16: va16 = ISZERO va15
    0xa17: va17(0xa1f) = CONST 
    0xa1a: JUMPI va17(0xa1f), va16

    Begin block 0xa1b
    prev=[0x9f8], succ=[]
    =================================
    0xa1b: va1b(0x0) = CONST 
    0xa1e: REVERT va1b(0x0), va1b(0x0)

    Begin block 0xa1f
    prev=[0x9f8], succ=[0xa29, 0xaaa]
    =================================
    0xa20: va20(0x0) = CONST 
    0xa23: va23 = EQ v245, va20(0x0)
    0xa25: va25(0xaaa) = CONST 
    0xa28: JUMPI va25(0xaaa), va23

    Begin block 0xa29
    prev=[0xa1f], succ=[0xaaa]
    =================================
    0xa2a: va2a(0x0) = CONST 
    0xa2c: va2c(0x2) = CONST 
    0xa2e: va2e(0x0) = CONST 
    0xa30: va30 = CALLER 
    0xa31: va31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa46: va46 = AND va31(0xffffffffffffffffffffffffffffffffffffffff), va30
    0xa47: va47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa5c: va5c = AND va47(0xffffffffffffffffffffffffffffffffffffffff), va46
    0xa5e: MSTORE va2e(0x0), va5c
    0xa5f: va5f(0x20) = CONST 
    0xa61: va61(0x20) = ADD va5f(0x20), va2e(0x0)
    0xa64: MSTORE va61(0x20), va2c(0x2)
    0xa65: va65(0x20) = CONST 
    0xa67: va67(0x40) = ADD va65(0x20), va61(0x20)
    0xa68: va68(0x0) = CONST 
    0xa6a: va6a = SHA3 va68(0x0), va67(0x40)
    0xa6b: va6b(0x0) = CONST 
    0xa6e: va6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa83: va83 = AND va6e(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0xa84: va84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa99: va99 = AND va84(0xffffffffffffffffffffffffffffffffffffffff), va83
    0xa9b: MSTORE va6b(0x0), va99
    0xa9c: va9c(0x20) = CONST 
    0xa9e: va9e(0x20) = ADD va9c(0x20), va6b(0x0)
    0xaa1: MSTORE va9e(0x20), va6a
    0xaa2: vaa2(0x20) = CONST 
    0xaa4: vaa4(0x40) = ADD vaa2(0x20), va9e(0x20)
    0xaa5: vaa5(0x0) = CONST 
    0xaa7: vaa7 = SHA3 vaa5(0x0), vaa4(0x40)
    0xaa8: vaa8 = SLOAD vaa7
    0xaa9: vaa9 = EQ vaa8, va2a(0x0)
    0x71d8: v71d8(0xaaa) = CONST 
    0x71f8: JUMP v71d8(0xaaa)

    Begin block 0xaaa
    prev=[0xa1f, 0xa29], succ=[0xab1, 0xab5]
    =================================
    0xaaa_0x0: vaaa_0 = PHI va23, vaa9
    0xaab: vaab = ISZERO vaaa_0
    0xaac: vaac = ISZERO vaab
    0xaad: vaad(0xab5) = CONST 
    0xab0: JUMPI vaad(0xab5), vaac

    Begin block 0xab1
    prev=[0xaaa], succ=[]
    =================================
    0xab1: vab1(0x0) = CONST 
    0xab4: REVERT vab1(0x0), vab1(0x0)

    Begin block 0xab5
    prev=[0xaaa], succ=[0x255]
    =================================
    0xab7: vab7(0x2) = CONST 
    0xab9: vab9(0x0) = CONST 
    0xabb: vabb = CALLER 
    0xabc: vabc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad1: vad1 = AND vabc(0xffffffffffffffffffffffffffffffffffffffff), vabb
    0xad2: vad2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae7: vae7 = AND vad2(0xffffffffffffffffffffffffffffffffffffffff), vad1
    0xae9: MSTORE vab9(0x0), vae7
    0xaea: vaea(0x20) = CONST 
    0xaec: vaec(0x20) = ADD vaea(0x20), vab9(0x0)
    0xaef: MSTORE vaec(0x20), vab7(0x2)
    0xaf0: vaf0(0x20) = CONST 
    0xaf2: vaf2(0x40) = ADD vaf0(0x20), vaec(0x20)
    0xaf3: vaf3(0x0) = CONST 
    0xaf5: vaf5 = SHA3 vaf3(0x0), vaf2(0x40)
    0xaf6: vaf6(0x0) = CONST 
    0xaf9: vaf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0e: vb0e = AND vaf9(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0xb0f: vb0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb24: vb24 = AND vb0f(0xffffffffffffffffffffffffffffffffffffffff), vb0e
    0xb26: MSTORE vaf6(0x0), vb24
    0xb27: vb27(0x20) = CONST 
    0xb29: vb29(0x20) = ADD vb27(0x20), vaf6(0x0)
    0xb2c: MSTORE vb29(0x20), vaf5
    0xb2d: vb2d(0x20) = CONST 
    0xb2f: vb2f(0x40) = ADD vb2d(0x20), vb29(0x20)
    0xb30: vb30(0x0) = CONST 
    0xb32: vb32 = SHA3 vb30(0x0), vb2f(0x40)
    0xb35: SSTORE vb32, v245
    0xb38: vb38(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb4d: vb4d = AND vb38(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0xb4e: vb4e = CALLER 
    0xb4f: vb4f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb64: vb64 = AND vb4f(0xffffffffffffffffffffffffffffffffffffffff), vb4e
    0xb65: vb65(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xb87: vb87(0x40) = CONST 
    0xb89: vb89 = MLOAD vb87(0x40)
    0xb8d: MSTORE vb89, v245
    0xb8e: vb8e(0x20) = CONST 
    0xb90: vb90 = ADD vb8e(0x20), vb89
    0xb94: vb94(0x40) = CONST 
    0xb96: vb96 = MLOAD vb94(0x40)
    0xb99: vb99 = SUB vb90, vb96
    0xb9b: LOG3 vb96, vb99, vb65(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vb64, vb4d
    0xb9c: vb9c(0x1) = CONST 
    0xba4: JUMP v218(0x255)

    Begin block 0x255
    prev=[0xab5], succ=[]
    =================================
    0x256: v256(0x40) = CONST 
    0x258: v258 = MLOAD v256(0x40)
    0x25b: v25b = ISZERO vb9c(0x1)
    0x25c: v25c = ISZERO v25b
    0x25d: v25d = ISZERO v25c
    0x25e: v25e = ISZERO v25d
    0x260: MSTORE v258, v25e
    0x261: v261(0x20) = CONST 
    0x263: v263 = ADD v261(0x20), v258
    0x267: v267(0x40) = CONST 
    0x269: v269 = MLOAD v267(0x40)
    0x26c: v26c = SUB v263, v269
    0x26e: RETURN v269, v26c

}

function creationBlock()() public {
    Begin block 0x26f
    prev=[], succ=[0x277, 0x27b]
    =================================
    0x270: v270 = CALLVALUE 
    0x272: v272 = ISZERO v270
    0x273: v273(0x27b) = CONST 
    0x276: JUMPI v273(0x27b), v272

    Begin block 0x277
    prev=[0x26f], succ=[]
    =================================
    0x277: v277(0x0) = CONST 
    0x27a: REVERT v277(0x0), v277(0x0)

    Begin block 0x27b
    prev=[0x26f], succ=[0xba5]
    =================================
    0x27d: v27d(0x284) = CONST 
    0x280: v280(0xba5) = CONST 
    0x283: JUMP v280(0xba5)

    Begin block 0xba5
    prev=[0x27b], succ=[0x284]
    =================================
    0xba6: vba6(0x4) = CONST 
    0xba8: vba8 = SLOAD vba6(0x4)
    0xbaa: JUMP v27d(0x284)

    Begin block 0x284
    prev=[0xba5], succ=[]
    =================================
    0x285: v285(0x40) = CONST 
    0x287: v287 = MLOAD v285(0x40)
    0x28b: MSTORE v287, vba8
    0x28c: v28c(0x20) = CONST 
    0x28e: v28e = ADD v28c(0x20), v287
    0x292: v292(0x40) = CONST 
    0x294: v294 = MLOAD v292(0x40)
    0x297: v297 = SUB v28e, v294
    0x299: RETURN v294, v297

}

function totalSupply()() public {
    Begin block 0x29a
    prev=[], succ=[0x2a2, 0x2a6]
    =================================
    0x29b: v29b = CALLVALUE 
    0x29d: v29d = ISZERO v29b
    0x29e: v29e(0x2a6) = CONST 
    0x2a1: JUMPI v29e(0x2a6), v29d

    Begin block 0x2a2
    prev=[0x29a], succ=[]
    =================================
    0x2a2: v2a2(0x0) = CONST 
    0x2a5: REVERT v2a2(0x0), v2a2(0x0)

    Begin block 0x2a6
    prev=[0x29a], succ=[0xbab]
    =================================
    0x2a8: v2a8(0x2af) = CONST 
    0x2ab: v2ab(0xbab) = CONST 
    0x2ae: JUMP v2ab(0xbab)

    Begin block 0xbab
    prev=[0x2a6], succ=[0x2af]
    =================================
    0xbac: vbac(0x0) = CONST 
    0xbae: vbae = SLOAD vbac(0x0)
    0xbb0: JUMP v2a8(0x2af)

    Begin block 0x2af
    prev=[0xbab], succ=[]
    =================================
    0x2b0: v2b0(0x40) = CONST 
    0x2b2: v2b2 = MLOAD v2b0(0x40)
    0x2b6: MSTORE v2b2, vbae
    0x2b7: v2b7(0x20) = CONST 
    0x2b9: v2b9 = ADD v2b7(0x20), v2b2
    0x2bd: v2bd(0x40) = CONST 
    0x2bf: v2bf = MLOAD v2bd(0x40)
    0x2c2: v2c2 = SUB v2b9, v2bf
    0x2c4: RETURN v2bf, v2c2

}

function multiplier()() public {
    Begin block 0x2c5
    prev=[], succ=[0x2cd, 0x2d1]
    =================================
    0x2c6: v2c6 = CALLVALUE 
    0x2c8: v2c8 = ISZERO v2c6
    0x2c9: v2c9(0x2d1) = CONST 
    0x2cc: JUMPI v2c9(0x2d1), v2c8

    Begin block 0x2cd
    prev=[0x2c5], succ=[]
    =================================
    0x2cd: v2cd(0x0) = CONST 
    0x2d0: REVERT v2cd(0x0), v2cd(0x0)

    Begin block 0x2d1
    prev=[0x2c5], succ=[0xbb1]
    =================================
    0x2d3: v2d3(0x2da) = CONST 
    0x2d6: v2d6(0xbb1) = CONST 
    0x2d9: JUMP v2d6(0xbb1)

    Begin block 0xbb1
    prev=[0x2d1], succ=[0x2da]
    =================================
    0xbb2: vbb2(0x12) = CONST 
    0xbb4: vbb4(0xa) = CONST 
    0xbb6: vbb6(0xde0b6b3a7640000) = EXP vbb4(0xa), vbb2(0x12)
    0xbb8: JUMP v2d3(0x2da)

    Begin block 0x2da
    prev=[0xbb1], succ=[]
    =================================
    0x2db: v2db(0x40) = CONST 
    0x2dd: v2dd = MLOAD v2db(0x40)
    0x2e1: MSTORE v2dd, vbb6(0xde0b6b3a7640000)
    0x2e2: v2e2(0x20) = CONST 
    0x2e4: v2e4 = ADD v2e2(0x20), v2dd
    0x2e8: v2e8(0x40) = CONST 
    0x2ea: v2ea = MLOAD v2e8(0x40)
    0x2ed: v2ed = SUB v2e4, v2ea
    0x2ef: RETURN v2ea, v2ed

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2f0
    prev=[], succ=[0x2f8, 0x2fc]
    =================================
    0x2f1: v2f1 = CALLVALUE 
    0x2f3: v2f3 = ISZERO v2f1
    0x2f4: v2f4(0x2fc) = CONST 
    0x2f7: JUMPI v2f4(0x2fc), v2f3

    Begin block 0x2f8
    prev=[0x2f0], succ=[]
    =================================
    0x2f8: v2f8(0x0) = CONST 
    0x2fb: REVERT v2f8(0x0), v2f8(0x0)

    Begin block 0x2fc
    prev=[0x2f0], succ=[0xbb9]
    =================================
    0x2fe: v2fe(0x35b) = CONST 
    0x301: v301(0x4) = CONST 
    0x304: v304 = CALLDATASIZE 
    0x305: v305 = SUB v304, v301(0x4)
    0x307: v307 = ADD v301(0x4), v305
    0x30b: v30b = CALLDATALOAD v301(0x4)
    0x30c: v30c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x321: v321 = AND v30c(0xffffffffffffffffffffffffffffffffffffffff), v30b
    0x323: v323(0x20) = CONST 
    0x325: v325(0x24) = ADD v323(0x20), v301(0x4)
    0x32b: v32b = CALLDATALOAD v325(0x24)
    0x32c: v32c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x341: v341 = AND v32c(0xffffffffffffffffffffffffffffffffffffffff), v32b
    0x343: v343(0x20) = CONST 
    0x345: v345(0x44) = ADD v343(0x20), v325(0x24)
    0x34b: v34b = CALLDATALOAD v345(0x44)
    0x34d: v34d(0x20) = CONST 
    0x34f: v34f(0x64) = ADD v34d(0x20), v345(0x44)
    0x357: v357(0xbb9) = CONST 
    0x35a: JUMP v357(0xbb9)

    Begin block 0xbb9
    prev=[0x2fc], succ=[0xc05, 0xc72]
    =================================
    0xbba: vbba(0x0) = CONST 
    0xbbc: vbbc(0x7) = CONST 
    0xbbe: vbbe(0x0) = CONST 
    0xbc1: vbc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd6: vbd6 = AND vbc1(0xffffffffffffffffffffffffffffffffffffffff), v321
    0xbd7: vbd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbec: vbec = AND vbd7(0xffffffffffffffffffffffffffffffffffffffff), vbd6
    0xbee: MSTORE vbbe(0x0), vbec
    0xbef: vbef(0x20) = CONST 
    0xbf1: vbf1(0x20) = ADD vbef(0x20), vbbe(0x0)
    0xbf4: MSTORE vbf1(0x20), vbbc(0x7)
    0xbf5: vbf5(0x20) = CONST 
    0xbf7: vbf7(0x40) = ADD vbf5(0x20), vbf1(0x20)
    0xbf8: vbf8(0x0) = CONST 
    0xbfa: vbfa = SHA3 vbf8(0x0), vbf7(0x40)
    0xbfb: vbfb = SLOAD vbfa
    0xbfc: vbfc = NUMBER 
    0xbfd: vbfd = LT vbfc, vbfb
    0xbfe: vbfe = ISZERO vbfd
    0xbff: vbff = ISZERO vbfe
    0xc00: vc00 = ISZERO vbff
    0xc01: vc01(0xc72) = CONST 
    0xc04: JUMPI vc01(0xc72), vc00

    Begin block 0xc05
    prev=[0xbb9], succ=[]
    =================================
    0xc05: vc05(0x40) = CONST 
    0xc07: vc07 = MLOAD vc05(0x40)
    0xc08: vc08(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0xc2a: MSTORE vc07, vc08(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xc2b: vc2b(0x4) = CONST 
    0xc2d: vc2d = ADD vc2b(0x4), vc07
    0xc30: vc30(0x20) = CONST 
    0xc32: vc32 = ADD vc30(0x20), vc2d
    0xc35: vc35 = SUB vc32, vc2d
    0xc37: MSTORE vc2d, vc35
    0xc38: vc38(0x18) = CONST 
    0xc3b: MSTORE vc32, vc38(0x18)
    0xc3c: vc3c(0x20) = CONST 
    0xc3e: vc3e = ADD vc3c(0x20), vc32
    0xc40: vc40(0x41646472657373206973207374696c6c206c6f636b65642e0000000000000000) = CONST 
    0xc62: MSTORE vc3e, vc40(0x41646472657373206973207374696c6c206c6f636b65642e0000000000000000)
    0xc64: vc64(0x20) = CONST 
    0xc66: vc66 = ADD vc64(0x20), vc3e
    0xc6a: vc6a(0x40) = CONST 
    0xc6c: vc6c = MLOAD vc6a(0x40)
    0xc6f: vc6f = SUB vc66, vc6c
    0xc71: REVERT vc6c, vc6f

    Begin block 0xc72
    prev=[0xbb9], succ=[0xc94, 0xc98]
    =================================
    0xc73: vc73(0x0) = CONST 
    0xc76: vc76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc8b: vc8b = AND vc76(0xffffffffffffffffffffffffffffffffffffffff), v321
    0xc8c: vc8c = EQ vc8b, vc73(0x0)
    0xc8d: vc8d = ISZERO vc8c
    0xc8e: vc8e = ISZERO vc8d
    0xc8f: vc8f = ISZERO vc8e
    0xc90: vc90(0xc98) = CONST 
    0xc93: JUMPI vc90(0xc98), vc8f

    Begin block 0xc94
    prev=[0xc72], succ=[]
    =================================
    0xc94: vc94(0x0) = CONST 
    0xc97: REVERT vc94(0x0), vc94(0x0)

    Begin block 0xc98
    prev=[0xc72], succ=[0xcba, 0xcbe]
    =================================
    0xc99: vc99(0x0) = CONST 
    0xc9c: vc9c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb1: vcb1 = AND vc9c(0xffffffffffffffffffffffffffffffffffffffff), v341
    0xcb2: vcb2 = EQ vcb1, vc99(0x0)
    0xcb3: vcb3 = ISZERO vcb2
    0xcb4: vcb4 = ISZERO vcb3
    0xcb5: vcb5 = ISZERO vcb4
    0xcb6: vcb6(0xcbe) = CONST 
    0xcb9: JUMPI vcb6(0xcbe), vcb5

    Begin block 0xcba
    prev=[0xc98], succ=[]
    =================================
    0xcba: vcba(0x0) = CONST 
    0xcbd: REVERT vcba(0x0), vcba(0x0)

    Begin block 0xcbe
    prev=[0xc98], succ=[0xcf5, 0xcf9]
    =================================
    0xcbf: vcbf = ADDRESS 
    0xcc0: vcc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd5: vcd5 = AND vcc0(0xffffffffffffffffffffffffffffffffffffffff), vcbf
    0xcd7: vcd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcec: vcec = AND vcd7(0xffffffffffffffffffffffffffffffffffffffff), v341
    0xced: vced = EQ vcec, vcd5
    0xcee: vcee = ISZERO vced
    0xcef: vcef = ISZERO vcee
    0xcf0: vcf0 = ISZERO vcef
    0xcf1: vcf1(0xcf9) = CONST 
    0xcf4: JUMPI vcf1(0xcf9), vcf0

    Begin block 0xcf5
    prev=[0xcbe], succ=[]
    =================================
    0xcf5: vcf5(0x0) = CONST 
    0xcf8: REVERT vcf5(0x0), vcf5(0x0)

    Begin block 0xcf9
    prev=[0xcbe], succ=[0xd4b]
    =================================
    0xcfa: vcfa(0xd4b) = CONST 
    0xcfe: vcfe(0x1) = CONST 
    0xd00: vd00(0x0) = CONST 
    0xd03: vd03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd18: vd18 = AND vd03(0xffffffffffffffffffffffffffffffffffffffff), v341
    0xd19: vd19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd2e: vd2e = AND vd19(0xffffffffffffffffffffffffffffffffffffffff), vd18
    0xd30: MSTORE vd00(0x0), vd2e
    0xd31: vd31(0x20) = CONST 
    0xd33: vd33(0x20) = ADD vd31(0x20), vd00(0x0)
    0xd36: MSTORE vd33(0x20), vcfe(0x1)
    0xd37: vd37(0x20) = CONST 
    0xd39: vd39(0x40) = ADD vd37(0x20), vd33(0x20)
    0xd3a: vd3a(0x0) = CONST 
    0xd3c: vd3c = SHA3 vd3a(0x0), vd39(0x40)
    0xd3d: vd3d = SLOAD vd3c
    0xd3e: vd3e(0x1f25) = CONST 
    0xd44: vd44(0xffffffff) = CONST 
    0xd49: vd49(0x1f25) = AND vd44(0xffffffff), vd3e(0x1f25)
    0xd4a: vd4a_0 = CALLPRIVATE vd49(0x1f25), v34b, vd3d, vcfa(0xd4b)

    Begin block 0xd4b
    prev=[0xcf9], succ=[0xde0]
    =================================
    0xd4c: vd4c(0x1) = CONST 
    0xd4e: vd4e(0x0) = CONST 
    0xd51: vd51(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd66: vd66 = AND vd51(0xffffffffffffffffffffffffffffffffffffffff), v341
    0xd67: vd67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd7c: vd7c = AND vd67(0xffffffffffffffffffffffffffffffffffffffff), vd66
    0xd7e: MSTORE vd4e(0x0), vd7c
    0xd7f: vd7f(0x20) = CONST 
    0xd81: vd81(0x20) = ADD vd7f(0x20), vd4e(0x0)
    0xd84: MSTORE vd81(0x20), vd4c(0x1)
    0xd85: vd85(0x20) = CONST 
    0xd87: vd87(0x40) = ADD vd85(0x20), vd81(0x20)
    0xd88: vd88(0x0) = CONST 
    0xd8a: vd8a = SHA3 vd88(0x0), vd87(0x40)
    0xd8d: SSTORE vd8a, vd4a_0
    0xd8f: vd8f(0xde0) = CONST 
    0xd93: vd93(0x1) = CONST 
    0xd95: vd95(0x0) = CONST 
    0xd98: vd98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdad: vdad = AND vd98(0xffffffffffffffffffffffffffffffffffffffff), v321
    0xdae: vdae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc3: vdc3 = AND vdae(0xffffffffffffffffffffffffffffffffffffffff), vdad
    0xdc5: MSTORE vd95(0x0), vdc3
    0xdc6: vdc6(0x20) = CONST 
    0xdc8: vdc8(0x20) = ADD vdc6(0x20), vd95(0x0)
    0xdcb: MSTORE vdc8(0x20), vd93(0x1)
    0xdcc: vdcc(0x20) = CONST 
    0xdce: vdce(0x40) = ADD vdcc(0x20), vdc8(0x20)
    0xdcf: vdcf(0x0) = CONST 
    0xdd1: vdd1 = SHA3 vdcf(0x0), vdce(0x40)
    0xdd2: vdd2 = SLOAD vdd1
    0xdd3: vdd3(0x1f43) = CONST 
    0xdd9: vdd9(0xffffffff) = CONST 
    0xdde: vdde(0x1f43) = AND vdd9(0xffffffff), vdd3(0x1f43)
    0xddf: vddf_0 = CALLPRIVATE vdde(0x1f43), v34b, vdd2, vd8f(0xde0)

    Begin block 0xde0
    prev=[0xd4b], succ=[0xeb2]
    =================================
    0xde1: vde1(0x1) = CONST 
    0xde3: vde3(0x0) = CONST 
    0xde6: vde6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdfb: vdfb = AND vde6(0xffffffffffffffffffffffffffffffffffffffff), v321
    0xdfc: vdfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe11: ve11 = AND vdfc(0xffffffffffffffffffffffffffffffffffffffff), vdfb
    0xe13: MSTORE vde3(0x0), ve11
    0xe14: ve14(0x20) = CONST 
    0xe16: ve16(0x20) = ADD ve14(0x20), vde3(0x0)
    0xe19: MSTORE ve16(0x20), vde1(0x1)
    0xe1a: ve1a(0x20) = CONST 
    0xe1c: ve1c(0x40) = ADD ve1a(0x20), ve16(0x20)
    0xe1d: ve1d(0x0) = CONST 
    0xe1f: ve1f = SHA3 ve1d(0x0), ve1c(0x40)
    0xe22: SSTORE ve1f, vddf_0
    0xe24: ve24(0xeb2) = CONST 
    0xe28: ve28(0x2) = CONST 
    0xe2a: ve2a(0x0) = CONST 
    0xe2d: ve2d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe42: ve42 = AND ve2d(0xffffffffffffffffffffffffffffffffffffffff), v321
    0xe43: ve43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe58: ve58 = AND ve43(0xffffffffffffffffffffffffffffffffffffffff), ve42
    0xe5a: MSTORE ve2a(0x0), ve58
    0xe5b: ve5b(0x20) = CONST 
    0xe5d: ve5d(0x20) = ADD ve5b(0x20), ve2a(0x0)
    0xe60: MSTORE ve5d(0x20), ve28(0x2)
    0xe61: ve61(0x20) = CONST 
    0xe63: ve63(0x40) = ADD ve61(0x20), ve5d(0x20)
    0xe64: ve64(0x0) = CONST 
    0xe66: ve66 = SHA3 ve64(0x0), ve63(0x40)
    0xe67: ve67(0x0) = CONST 
    0xe69: ve69 = CALLER 
    0xe6a: ve6a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe7f: ve7f = AND ve6a(0xffffffffffffffffffffffffffffffffffffffff), ve69
    0xe80: ve80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe95: ve95 = AND ve80(0xffffffffffffffffffffffffffffffffffffffff), ve7f
    0xe97: MSTORE ve67(0x0), ve95
    0xe98: ve98(0x20) = CONST 
    0xe9a: ve9a(0x20) = ADD ve98(0x20), ve67(0x0)
    0xe9d: MSTORE ve9a(0x20), ve66
    0xe9e: ve9e(0x20) = CONST 
    0xea0: vea0(0x40) = ADD ve9e(0x20), ve9a(0x20)
    0xea1: vea1(0x0) = CONST 
    0xea3: vea3 = SHA3 vea1(0x0), vea0(0x40)
    0xea4: vea4 = SLOAD vea3
    0xea5: vea5(0x1f43) = CONST 
    0xeab: veab(0xffffffff) = CONST 
    0xeb0: veb0(0x1f43) = AND veab(0xffffffff), vea5(0x1f43)
    0xeb1: veb1_0 = CALLPRIVATE veb0(0x1f43), v34b, vea4, ve24(0xeb2)

    Begin block 0xeb2
    prev=[0xde0], succ=[0x35b]
    =================================
    0xeb3: veb3(0x2) = CONST 
    0xeb5: veb5(0x0) = CONST 
    0xeb8: veb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xecd: vecd = AND veb8(0xffffffffffffffffffffffffffffffffffffffff), v321
    0xece: vece(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xee3: vee3 = AND vece(0xffffffffffffffffffffffffffffffffffffffff), vecd
    0xee5: MSTORE veb5(0x0), vee3
    0xee6: vee6(0x20) = CONST 
    0xee8: vee8(0x20) = ADD vee6(0x20), veb5(0x0)
    0xeeb: MSTORE vee8(0x20), veb3(0x2)
    0xeec: veec(0x20) = CONST 
    0xeee: veee(0x40) = ADD veec(0x20), vee8(0x20)
    0xeef: veef(0x0) = CONST 
    0xef1: vef1 = SHA3 veef(0x0), veee(0x40)
    0xef2: vef2(0x0) = CONST 
    0xef4: vef4 = CALLER 
    0xef5: vef5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0a: vf0a = AND vef5(0xffffffffffffffffffffffffffffffffffffffff), vef4
    0xf0b: vf0b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf20: vf20 = AND vf0b(0xffffffffffffffffffffffffffffffffffffffff), vf0a
    0xf22: MSTORE vef2(0x0), vf20
    0xf23: vf23(0x20) = CONST 
    0xf25: vf25(0x20) = ADD vf23(0x20), vef2(0x0)
    0xf28: MSTORE vf25(0x20), vef1
    0xf29: vf29(0x20) = CONST 
    0xf2b: vf2b(0x40) = ADD vf29(0x20), vf25(0x20)
    0xf2c: vf2c(0x0) = CONST 
    0xf2e: vf2e = SHA3 vf2c(0x0), vf2b(0x40)
    0xf31: SSTORE vf2e, veb1_0
    0xf34: vf34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf49: vf49 = AND vf34(0xffffffffffffffffffffffffffffffffffffffff), v341
    0xf4b: vf4b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf60: vf60 = AND vf4b(0xffffffffffffffffffffffffffffffffffffffff), v321
    0xf61: vf61(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xf83: vf83(0x40) = CONST 
    0xf85: vf85 = MLOAD vf83(0x40)
    0xf89: MSTORE vf85, v34b
    0xf8a: vf8a(0x20) = CONST 
    0xf8c: vf8c = ADD vf8a(0x20), vf85
    0xf90: vf90(0x40) = CONST 
    0xf92: vf92 = MLOAD vf90(0x40)
    0xf95: vf95 = SUB vf8c, vf92
    0xf97: LOG3 vf92, vf95, vf61(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vf60, vf49
    0xf98: vf98(0x1) = CONST 
    0xfa1: JUMP v2fe(0x35b)

    Begin block 0x35b
    prev=[0xeb2], succ=[]
    =================================
    0x35c: v35c(0x40) = CONST 
    0x35e: v35e = MLOAD v35c(0x40)
    0x361: v361 = ISZERO vf98(0x1)
    0x362: v362 = ISZERO v361
    0x363: v363 = ISZERO v362
    0x364: v364 = ISZERO v363
    0x366: MSTORE v35e, v364
    0x367: v367(0x20) = CONST 
    0x369: v369 = ADD v367(0x20), v35e
    0x36d: v36d(0x40) = CONST 
    0x36f: v36f = MLOAD v36d(0x40)
    0x372: v372 = SUB v369, v36f
    0x374: RETURN v36f, v372

}

function tokenSliceAmount(uint256)() public {
    Begin block 0x375
    prev=[], succ=[0x37d, 0x381]
    =================================
    0x376: v376 = CALLVALUE 
    0x378: v378 = ISZERO v376
    0x379: v379(0x381) = CONST 
    0x37c: JUMPI v379(0x381), v378

    Begin block 0x37d
    prev=[0x375], succ=[]
    =================================
    0x37d: v37d(0x0) = CONST 
    0x380: REVERT v37d(0x0), v37d(0x0)

    Begin block 0x381
    prev=[0x375], succ=[0x3a0]
    =================================
    0x383: v383(0x3a0) = CONST 
    0x386: v386(0x4) = CONST 
    0x389: v389 = CALLDATASIZE 
    0x38a: v38a = SUB v389, v386(0x4)
    0x38c: v38c = ADD v386(0x4), v38a
    0x390: v390 = CALLDATALOAD v386(0x4)
    0x392: v392(0x20) = CONST 
    0x394: v394(0x24) = ADD v392(0x20), v386(0x4)
    0x39c: v39c(0xfa2) = CONST 
    0x39f: v39f_0 = CALLPRIVATE v39c(0xfa2), v390, v383(0x3a0)

    Begin block 0x3a0
    prev=[0x381], succ=[]
    =================================
    0x3a1: v3a1(0x40) = CONST 
    0x3a3: v3a3 = MLOAD v3a1(0x40)
    0x3a7: MSTORE v3a3, v39f_0
    0x3a8: v3a8(0x20) = CONST 
    0x3aa: v3aa = ADD v3a8(0x20), v3a3
    0x3ae: v3ae(0x40) = CONST 
    0x3b0: v3b0 = MLOAD v3ae(0x40)
    0x3b3: v3b3 = SUB v3aa, v3b0
    0x3b5: RETURN v3b0, v3b3

}

function decimals()() public {
    Begin block 0x3b6
    prev=[], succ=[0x3be, 0x3c2]
    =================================
    0x3b7: v3b7 = CALLVALUE 
    0x3b9: v3b9 = ISZERO v3b7
    0x3ba: v3ba(0x3c2) = CONST 
    0x3bd: JUMPI v3ba(0x3c2), v3b9

    Begin block 0x3be
    prev=[0x3b6], succ=[]
    =================================
    0x3be: v3be(0x0) = CONST 
    0x3c1: REVERT v3be(0x0), v3be(0x0)

    Begin block 0x3c2
    prev=[0x3b6], succ=[0x1014]
    =================================
    0x3c4: v3c4(0x3cb) = CONST 
    0x3c7: v3c7(0x1014) = CONST 
    0x3ca: JUMP v3c7(0x1014)

    Begin block 0x1014
    prev=[0x3c2], succ=[0x3cb]
    =================================
    0x1015: v1015(0x12) = CONST 
    0x1018: JUMP v3c4(0x3cb)

    Begin block 0x3cb
    prev=[0x1014], succ=[]
    =================================
    0x3cc: v3cc(0x40) = CONST 
    0x3ce: v3ce = MLOAD v3cc(0x40)
    0x3d2: MSTORE v3ce, v1015(0x12)
    0x3d3: v3d3(0x20) = CONST 
    0x3d5: v3d5 = ADD v3d3(0x20), v3ce
    0x3d9: v3d9(0x40) = CONST 
    0x3db: v3db = MLOAD v3d9(0x40)
    0x3de: v3de = SUB v3d5, v3db
    0x3e0: RETURN v3db, v3de

}

function tokenSlicePercentage(uint256)() public {
    Begin block 0x3e1
    prev=[], succ=[0x3e9, 0x3ed]
    =================================
    0x3e2: v3e2 = CALLVALUE 
    0x3e4: v3e4 = ISZERO v3e2
    0x3e5: v3e5(0x3ed) = CONST 
    0x3e8: JUMPI v3e5(0x3ed), v3e4

    Begin block 0x3e9
    prev=[0x3e1], succ=[]
    =================================
    0x3e9: v3e9(0x0) = CONST 
    0x3ec: REVERT v3e9(0x0), v3e9(0x0)

    Begin block 0x3ed
    prev=[0x3e1], succ=[0x40c]
    =================================
    0x3ef: v3ef(0x40c) = CONST 
    0x3f2: v3f2(0x4) = CONST 
    0x3f5: v3f5 = CALLDATASIZE 
    0x3f6: v3f6 = SUB v3f5, v3f2(0x4)
    0x3f8: v3f8 = ADD v3f2(0x4), v3f6
    0x3fc: v3fc = CALLDATALOAD v3f2(0x4)
    0x3fe: v3fe(0x20) = CONST 
    0x400: v400(0x24) = ADD v3fe(0x20), v3f2(0x4)
    0x408: v408(0x1019) = CONST 
    0x40b: v40b_0 = CALLPRIVATE v408(0x1019), v3fc, v3ef(0x40c)

    Begin block 0x40c
    prev=[0x3ed], succ=[]
    =================================
    0x40d: v40d(0x40) = CONST 
    0x40f: v40f = MLOAD v40d(0x40)
    0x413: MSTORE v40f, v40b_0
    0x414: v414(0x20) = CONST 
    0x416: v416 = ADD v414(0x20), v40f
    0x41a: v41a(0x40) = CONST 
    0x41c: v41c = MLOAD v41a(0x40)
    0x41f: v41f = SUB v416, v41c
    0x421: RETURN v41c, v41f

}

function buyTokensFromPot()() public {
    Begin block 0x422
    prev=[], succ=[0x1057]
    =================================
    0x423: v423(0x42a) = CONST 
    0x426: v426(0x1057) = CONST 
    0x429: JUMP v426(0x1057)

    Begin block 0x1057
    prev=[0x422], succ=[0x1065, 0x1069]
    =================================
    0x1058: v1058(0x0) = CONST 
    0x105b: v105b(0x0) = CONST 
    0x105d: v105d = CALLVALUE 
    0x105e: v105e = GT v105d, v105b(0x0)
    0x105f: v105f = ISZERO v105e
    0x1060: v1060 = ISZERO v105f
    0x1061: v1061(0x1069) = CONST 
    0x1064: JUMPI v1061(0x1069), v1060

    Begin block 0x1065
    prev=[0x1057], succ=[]
    =================================
    0x1065: v1065(0x0) = CONST 
    0x1068: REVERT v1065(0x0), v1065(0x0)

    Begin block 0x1069
    prev=[0x1057], succ=[0x1072]
    =================================
    0x106a: v106a(0x1072) = CONST 
    0x106d: v106d = CALLVALUE 
    0x106e: v106e(0xfa2) = CONST 
    0x1071: v1071_0 = CALLPRIVATE v106e(0xfa2), v106d, v106a(0x1072)

    Begin block 0x1072
    prev=[0x1069], succ=[0x107c]
    =================================
    0x1075: v1075(0x107c) = CONST 
    0x1078: v1078(0x1a99) = CONST 
    0x107b: v107b_0 = CALLPRIVATE v1078(0x1a99), v1075(0x107c)

    Begin block 0x107c
    prev=[0x1072], succ=[0x1086, 0x10f3]
    =================================
    0x107e: v107e = GT v1071_0, v107b_0
    0x107f: v107f = ISZERO v107e
    0x1080: v1080 = ISZERO v107f
    0x1081: v1081 = ISZERO v1080
    0x1082: v1082(0x10f3) = CONST 
    0x1085: JUMPI v1082(0x10f3), v1081

    Begin block 0x1086
    prev=[0x107c], succ=[]
    =================================
    0x1086: v1086(0x40) = CONST 
    0x1088: v1088 = MLOAD v1086(0x40)
    0x1089: v1089(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x10ab: MSTORE v1088, v1089(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x10ac: v10ac(0x4) = CONST 
    0x10ae: v10ae = ADD v10ac(0x4), v1088
    0x10b1: v10b1(0x20) = CONST 
    0x10b3: v10b3 = ADD v10b1(0x20), v10ae
    0x10b6: v10b6 = SUB v10b3, v10ae
    0x10b8: MSTORE v10ae, v10b6
    0x10b9: v10b9(0x1b) = CONST 
    0x10bc: MSTORE v10b3, v10b9(0x1b)
    0x10bd: v10bd(0x20) = CONST 
    0x10bf: v10bf = ADD v10bd(0x20), v10b3
    0x10c1: v10c1(0x4d73672e76616c75652069732061626f766520746865206361702e0000000000) = CONST 
    0x10e3: MSTORE v10bf, v10c1(0x4d73672e76616c75652069732061626f766520746865206361702e0000000000)
    0x10e5: v10e5(0x20) = CONST 
    0x10e7: v10e7 = ADD v10e5(0x20), v10bf
    0x10eb: v10eb(0x40) = CONST 
    0x10ed: v10ed = MLOAD v10eb(0x40)
    0x10f0: v10f0 = SUB v10e7, v10ed
    0x10f2: REVERT v10ed, v10f0

    Begin block 0x10f3
    prev=[0x107c], succ=[0x1107, 0x1174]
    =================================
    0x10f4: v10f4(0x38d7ea4c68000) = CONST 
    0x10fc: v10fc(0x5) = CONST 
    0x10fe: v10fe = SLOAD v10fc(0x5)
    0x10ff: v10ff = LT v10fe, v10f4(0x38d7ea4c68000)
    0x1100: v1100 = ISZERO v10ff
    0x1101: v1101 = ISZERO v1100
    0x1102: v1102 = ISZERO v1101
    0x1103: v1103(0x1174) = CONST 
    0x1106: JUMPI v1103(0x1174), v1102

    Begin block 0x1107
    prev=[0x10f3], succ=[]
    =================================
    0x1107: v1107(0x40) = CONST 
    0x1109: v1109 = MLOAD v1107(0x40)
    0x110a: v110a(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x112c: MSTORE v1109, v110a(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x112d: v112d(0x4) = CONST 
    0x112f: v112f = ADD v112d(0x4), v1109
    0x1132: v1132(0x20) = CONST 
    0x1134: v1134 = ADD v1132(0x20), v112f
    0x1137: v1137 = SUB v1134, v112f
    0x1139: MSTORE v112f, v1137
    0x113a: v113a(0x20) = CONST 
    0x113d: MSTORE v1134, v113a(0x20)
    0x113e: v113e(0x20) = CONST 
    0x1140: v1140 = ADD v113e(0x20), v1134
    0x1142: v1142(0x506f7420646f6573206e6f74206861766520656e6f75676820746f6b656e732e) = CONST 
    0x1164: MSTORE v1140, v1142(0x506f7420646f6573206e6f74206861766520656e6f75676820746f6b656e732e)
    0x1166: v1166(0x20) = CONST 
    0x1168: v1168 = ADD v1166(0x20), v1140
    0x116c: v116c(0x40) = CONST 
    0x116e: v116e = MLOAD v116c(0x40)
    0x1171: v1171 = SUB v1168, v116e
    0x1173: REVERT v116e, v1171

    Begin block 0x1174
    prev=[0x10f3], succ=[0x1189]
    =================================
    0x1175: v1175(0x1189) = CONST 
    0x1178: v1178 = CALLVALUE 
    0x1179: v1179(0x6) = CONST 
    0x117b: v117b = SLOAD v1179(0x6)
    0x117c: v117c(0x1f25) = CONST 
    0x1182: v1182(0xffffffff) = CONST 
    0x1187: v1187(0x1f25) = AND v1182(0xffffffff), v117c(0x1f25)
    0x1188: v1188_0 = CALLPRIVATE v1187(0x1f25), v1178, v117b, v1175(0x1189)

    Begin block 0x1189
    prev=[0x1174], succ=[0x11a4]
    =================================
    0x118a: v118a(0x6) = CONST 
    0x118e: SSTORE v118a(0x6), v1188_0
    0x1190: v1190(0x11a4) = CONST 
    0x1194: v1194(0x5) = CONST 
    0x1196: v1196 = SLOAD v1194(0x5)
    0x1197: v1197(0x1f43) = CONST 
    0x119d: v119d(0xffffffff) = CONST 
    0x11a2: v11a2(0x1f43) = AND v119d(0xffffffff), v1197(0x1f43)
    0x11a3: v11a3_0 = CALLPRIVATE v11a2(0x1f43), v1071_0, v1196, v1190(0x11a4)

    Begin block 0x11a4
    prev=[0x1189], succ=[0x11fc]
    =================================
    0x11a5: v11a5(0x5) = CONST 
    0x11a9: SSTORE v11a5(0x5), v11a3_0
    0x11ab: v11ab(0x11fc) = CONST 
    0x11af: v11af(0x1) = CONST 
    0x11b1: v11b1(0x0) = CONST 
    0x11b3: v11b3 = ADDRESS 
    0x11b4: v11b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c9: v11c9 = AND v11b4(0xffffffffffffffffffffffffffffffffffffffff), v11b3
    0x11ca: v11ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11df: v11df = AND v11ca(0xffffffffffffffffffffffffffffffffffffffff), v11c9
    0x11e1: MSTORE v11b1(0x0), v11df
    0x11e2: v11e2(0x20) = CONST 
    0x11e4: v11e4(0x20) = ADD v11e2(0x20), v11b1(0x0)
    0x11e7: MSTORE v11e4(0x20), v11af(0x1)
    0x11e8: v11e8(0x20) = CONST 
    0x11ea: v11ea(0x40) = ADD v11e8(0x20), v11e4(0x20)
    0x11eb: v11eb(0x0) = CONST 
    0x11ed: v11ed = SHA3 v11eb(0x0), v11ea(0x40)
    0x11ee: v11ee = SLOAD v11ed
    0x11ef: v11ef(0x1f43) = CONST 
    0x11f5: v11f5(0xffffffff) = CONST 
    0x11fa: v11fa(0x1f43) = AND v11f5(0xffffffff), v11ef(0x1f43)
    0x11fb: v11fb_0 = CALLPRIVATE v11fa(0x1f43), v1071_0, v11ee, v11ab(0x11fc)

    Begin block 0x11fc
    prev=[0x11a4], succ=[0x1291]
    =================================
    0x11fd: v11fd(0x1) = CONST 
    0x11ff: v11ff(0x0) = CONST 
    0x1201: v1201 = ADDRESS 
    0x1202: v1202(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1217: v1217 = AND v1202(0xffffffffffffffffffffffffffffffffffffffff), v1201
    0x1218: v1218(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122d: v122d = AND v1218(0xffffffffffffffffffffffffffffffffffffffff), v1217
    0x122f: MSTORE v11ff(0x0), v122d
    0x1230: v1230(0x20) = CONST 
    0x1232: v1232(0x20) = ADD v1230(0x20), v11ff(0x0)
    0x1235: MSTORE v1232(0x20), v11fd(0x1)
    0x1236: v1236(0x20) = CONST 
    0x1238: v1238(0x40) = ADD v1236(0x20), v1232(0x20)
    0x1239: v1239(0x0) = CONST 
    0x123b: v123b = SHA3 v1239(0x0), v1238(0x40)
    0x123e: SSTORE v123b, v11fb_0
    0x1240: v1240(0x1291) = CONST 
    0x1244: v1244(0x1) = CONST 
    0x1246: v1246(0x0) = CONST 
    0x1248: v1248 = CALLER 
    0x1249: v1249(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x125e: v125e = AND v1249(0xffffffffffffffffffffffffffffffffffffffff), v1248
    0x125f: v125f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1274: v1274 = AND v125f(0xffffffffffffffffffffffffffffffffffffffff), v125e
    0x1276: MSTORE v1246(0x0), v1274
    0x1277: v1277(0x20) = CONST 
    0x1279: v1279(0x20) = ADD v1277(0x20), v1246(0x0)
    0x127c: MSTORE v1279(0x20), v1244(0x1)
    0x127d: v127d(0x20) = CONST 
    0x127f: v127f(0x40) = ADD v127d(0x20), v1279(0x20)
    0x1280: v1280(0x0) = CONST 
    0x1282: v1282 = SHA3 v1280(0x0), v127f(0x40)
    0x1283: v1283 = SLOAD v1282
    0x1284: v1284(0x1f25) = CONST 
    0x128a: v128a(0xffffffff) = CONST 
    0x128f: v128f(0x1f25) = AND v128a(0xffffffff), v1284(0x1f25)
    0x1290: v1290_0 = CALLPRIVATE v128f(0x1f25), v1071_0, v1283, v1240(0x1291)

    Begin block 0x1291
    prev=[0x11fc], succ=[0x42a]
    =================================
    0x1292: v1292(0x1) = CONST 
    0x1294: v1294(0x0) = CONST 
    0x1296: v1296 = CALLER 
    0x1297: v1297(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ac: v12ac = AND v1297(0xffffffffffffffffffffffffffffffffffffffff), v1296
    0x12ad: v12ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c2: v12c2 = AND v12ad(0xffffffffffffffffffffffffffffffffffffffff), v12ac
    0x12c4: MSTORE v1294(0x0), v12c2
    0x12c5: v12c5(0x20) = CONST 
    0x12c7: v12c7(0x20) = ADD v12c5(0x20), v1294(0x0)
    0x12ca: MSTORE v12c7(0x20), v1292(0x1)
    0x12cb: v12cb(0x20) = CONST 
    0x12cd: v12cd(0x40) = ADD v12cb(0x20), v12c7(0x20)
    0x12ce: v12ce(0x0) = CONST 
    0x12d0: v12d0 = SHA3 v12ce(0x0), v12cd(0x40)
    0x12d3: SSTORE v12d0, v1290_0
    0x12d5: v12d5 = CALLER 
    0x12d6: v12d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12eb: v12eb = AND v12d6(0xffffffffffffffffffffffffffffffffffffffff), v12d5
    0x12ec: v12ec = ADDRESS 
    0x12ed: v12ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1302: v1302 = AND v12ed(0xffffffffffffffffffffffffffffffffffffffff), v12ec
    0x1303: v1303(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1325: v1325(0x40) = CONST 
    0x1327: v1327 = MLOAD v1325(0x40)
    0x132b: MSTORE v1327, v1071_0
    0x132c: v132c(0x20) = CONST 
    0x132e: v132e = ADD v132c(0x20), v1327
    0x1332: v1332(0x40) = CONST 
    0x1334: v1334 = MLOAD v1332(0x40)
    0x1337: v1337 = SUB v132e, v1334
    0x1339: LOG3 v1334, v1337, v1303(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1302, v12eb
    0x133a: v133a = CALLER 
    0x133b: v133b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1350: v1350 = AND v133b(0xffffffffffffffffffffffffffffffffffffffff), v133a
    0x1351: v1351(0x6eef1dba1ae719deb1e00115dc4932d3f9bf8bb158e533c79c7132acfebac4a3) = CONST 
    0x1373: v1373(0x40) = CONST 
    0x1375: v1375 = MLOAD v1373(0x40)
    0x1379: MSTORE v1375, v1071_0
    0x137a: v137a(0x20) = CONST 
    0x137c: v137c = ADD v137a(0x20), v1375
    0x1380: v1380(0x40) = CONST 
    0x1382: v1382 = MLOAD v1380(0x40)
    0x1385: v1385 = SUB v137c, v1382
    0x1387: LOG2 v1382, v1385, v1351(0x6eef1dba1ae719deb1e00115dc4932d3f9bf8bb158e533c79c7132acfebac4a3), v1350
    0x138d: JUMP v423(0x42a)

    Begin block 0x42a
    prev=[0x1291], succ=[]
    =================================
    0x42b: v42b(0x40) = CONST 
    0x42d: v42d = MLOAD v42b(0x40)
    0x431: MSTORE v42d, v1071_0
    0x432: v432(0x20) = CONST 
    0x434: v434 = ADD v432(0x20), v42d
    0x438: v438(0x40) = CONST 
    0x43a: v43a = MLOAD v438(0x40)
    0x43d: v43d = SUB v434, v43a
    0x43f: RETURN v43a, v43d

}

function balanceOf(address)() public {
    Begin block 0x440
    prev=[], succ=[0x448, 0x44c]
    =================================
    0x441: v441 = CALLVALUE 
    0x443: v443 = ISZERO v441
    0x444: v444(0x44c) = CONST 
    0x447: JUMPI v444(0x44c), v443

    Begin block 0x448
    prev=[0x440], succ=[]
    =================================
    0x448: v448(0x0) = CONST 
    0x44b: REVERT v448(0x0), v448(0x0)

    Begin block 0x44c
    prev=[0x440], succ=[0x138e]
    =================================
    0x44e: v44e(0x481) = CONST 
    0x451: v451(0x4) = CONST 
    0x454: v454 = CALLDATASIZE 
    0x455: v455 = SUB v454, v451(0x4)
    0x457: v457 = ADD v451(0x4), v455
    0x45b: v45b = CALLDATALOAD v451(0x4)
    0x45c: v45c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x471: v471 = AND v45c(0xffffffffffffffffffffffffffffffffffffffff), v45b
    0x473: v473(0x20) = CONST 
    0x475: v475(0x24) = ADD v473(0x20), v451(0x4)
    0x47d: v47d(0x138e) = CONST 
    0x480: JUMP v47d(0x138e)

    Begin block 0x138e
    prev=[0x44c], succ=[0x481]
    =================================
    0x138f: v138f(0x0) = CONST 
    0x1391: v1391(0x1) = CONST 
    0x1393: v1393(0x0) = CONST 
    0x1396: v1396(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ab: v13ab = AND v1396(0xffffffffffffffffffffffffffffffffffffffff), v471
    0x13ac: v13ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13c1: v13c1 = AND v13ac(0xffffffffffffffffffffffffffffffffffffffff), v13ab
    0x13c3: MSTORE v1393(0x0), v13c1
    0x13c4: v13c4(0x20) = CONST 
    0x13c6: v13c6(0x20) = ADD v13c4(0x20), v1393(0x0)
    0x13c9: MSTORE v13c6(0x20), v1391(0x1)
    0x13ca: v13ca(0x20) = CONST 
    0x13cc: v13cc(0x40) = ADD v13ca(0x20), v13c6(0x20)
    0x13cd: v13cd(0x0) = CONST 
    0x13cf: v13cf = SHA3 v13cd(0x0), v13cc(0x40)
    0x13d0: v13d0 = SLOAD v13cf
    0x13d6: JUMP v44e(0x481)

    Begin block 0x481
    prev=[0x138e], succ=[]
    =================================
    0x482: v482(0x40) = CONST 
    0x484: v484 = MLOAD v482(0x40)
    0x488: MSTORE v484, v13d0
    0x489: v489(0x20) = CONST 
    0x48b: v48b = ADD v489(0x20), v484
    0x48f: v48f(0x40) = CONST 
    0x491: v491 = MLOAD v48f(0x40)
    0x494: v494 = SUB v48b, v491
    0x496: RETURN v491, v494

}

function withdrawToken(address)() public {
    Begin block 0x497
    prev=[], succ=[0x49f, 0x4a3]
    =================================
    0x498: v498 = CALLVALUE 
    0x49a: v49a = ISZERO v498
    0x49b: v49b(0x4a3) = CONST 
    0x49e: JUMPI v49b(0x4a3), v49a

    Begin block 0x49f
    prev=[0x497], succ=[]
    =================================
    0x49f: v49f(0x0) = CONST 
    0x4a2: REVERT v49f(0x0), v49f(0x0)

    Begin block 0x4a3
    prev=[0x497], succ=[0x13d7]
    =================================
    0x4a5: v4a5(0x4d8) = CONST 
    0x4a8: v4a8(0x4) = CONST 
    0x4ab: v4ab = CALLDATASIZE 
    0x4ac: v4ac = SUB v4ab, v4a8(0x4)
    0x4ae: v4ae = ADD v4a8(0x4), v4ac
    0x4b2: v4b2 = CALLDATALOAD v4a8(0x4)
    0x4b3: v4b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4c8: v4c8 = AND v4b3(0xffffffffffffffffffffffffffffffffffffffff), v4b2
    0x4ca: v4ca(0x20) = CONST 
    0x4cc: v4cc(0x24) = ADD v4ca(0x20), v4a8(0x4)
    0x4d4: v4d4(0x13d7) = CONST 
    0x4d7: JUMP v4d4(0x13d7)

    Begin block 0x13d7
    prev=[0x4a3], succ=[0x1431, 0x1435]
    =================================
    0x13d8: v13d8(0x0) = CONST 
    0x13da: v13da(0x3) = CONST 
    0x13dc: v13dc(0x0) = CONST 
    0x13df: v13df = SLOAD v13da(0x3)
    0x13e1: v13e1(0x100) = CONST 
    0x13e4: v13e4(0x1) = EXP v13e1(0x100), v13dc(0x0)
    0x13e6: v13e6 = DIV v13df, v13e4(0x1)
    0x13e7: v13e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13fc: v13fc = AND v13e7(0xffffffffffffffffffffffffffffffffffffffff), v13e6
    0x13fd: v13fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1412: v1412 = AND v13fd(0xffffffffffffffffffffffffffffffffffffffff), v13fc
    0x1413: v1413 = CALLER 
    0x1414: v1414(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1429: v1429 = AND v1414(0xffffffffffffffffffffffffffffffffffffffff), v1413
    0x142a: v142a = EQ v1429, v1412
    0x142b: v142b = ISZERO v142a
    0x142c: v142c = ISZERO v142b
    0x142d: v142d(0x1435) = CONST 
    0x1430: JUMPI v142d(0x1435), v142c

    Begin block 0x1431
    prev=[0x13d7], succ=[]
    =================================
    0x1431: v1431(0x0) = CONST 
    0x1434: REVERT v1431(0x0), v1431(0x0)

    Begin block 0x1435
    prev=[0x13d7], succ=[0x146c, 0x1470]
    =================================
    0x1436: v1436 = ADDRESS 
    0x1437: v1437(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x144c: v144c = AND v1437(0xffffffffffffffffffffffffffffffffffffffff), v1436
    0x144e: v144e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1463: v1463 = AND v144e(0xffffffffffffffffffffffffffffffffffffffff), v4c8
    0x1464: v1464 = EQ v1463, v144c
    0x1465: v1465 = ISZERO v1464
    0x1466: v1466 = ISZERO v1465
    0x1467: v1467 = ISZERO v1466
    0x1468: v1468(0x1470) = CONST 
    0x146b: JUMPI v1468(0x1470), v1467

    Begin block 0x146c
    prev=[0x1435], succ=[]
    =================================
    0x146c: v146c(0x0) = CONST 
    0x146f: REVERT v146c(0x0), v146c(0x0)

    Begin block 0x1470
    prev=[0x1435], succ=[0x1549, 0x154d]
    =================================
    0x1475: v1475(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x148a: v148a = AND v1475(0xffffffffffffffffffffffffffffffffffffffff), v4c8
    0x148b: v148b(0xa9059cbb) = CONST 
    0x1490: v1490(0x3) = CONST 
    0x1492: v1492(0x0) = CONST 
    0x1495: v1495 = SLOAD v1490(0x3)
    0x1497: v1497(0x100) = CONST 
    0x149a: v149a(0x1) = EXP v1497(0x100), v1492(0x0)
    0x149c: v149c = DIV v1495, v149a(0x1)
    0x149d: v149d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14b2: v14b2 = AND v149d(0xffffffffffffffffffffffffffffffffffffffff), v149c
    0x14b4: v14b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c9: v14c9 = AND v14b4(0xffffffffffffffffffffffffffffffffffffffff), v4c8
    0x14ca: v14ca(0x70a08231) = CONST 
    0x14cf: v14cf = ADDRESS 
    0x14d0: v14d0(0x40) = CONST 
    0x14d2: v14d2 = MLOAD v14d0(0x40)
    0x14d4: v14d4(0xffffffff) = CONST 
    0x14d9: v14d9(0x70a08231) = AND v14d4(0xffffffff), v14ca(0x70a08231)
    0x14da: v14da(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x14f8: v14f8(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v14da(0x100000000000000000000000000000000000000000000000000000000), v14d9(0x70a08231)
    0x14fa: MSTORE v14d2, v14f8(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x14fb: v14fb(0x4) = CONST 
    0x14fd: v14fd = ADD v14fb(0x4), v14d2
    0x1500: v1500(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1515: v1515 = AND v1500(0xffffffffffffffffffffffffffffffffffffffff), v14cf
    0x1516: v1516(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x152b: v152b = AND v1516(0xffffffffffffffffffffffffffffffffffffffff), v1515
    0x152d: MSTORE v14fd, v152b
    0x152e: v152e(0x20) = CONST 
    0x1530: v1530 = ADD v152e(0x20), v14fd
    0x1534: v1534(0x20) = CONST 
    0x1536: v1536(0x40) = CONST 
    0x1538: v1538 = MLOAD v1536(0x40)
    0x153b: v153b = SUB v1530, v1538
    0x153d: v153d(0x0) = CONST 
    0x1541: v1541 = EXTCODESIZE v14c9
    0x1542: v1542 = ISZERO v1541
    0x1544: v1544 = ISZERO v1542
    0x1545: v1545(0x154d) = CONST 
    0x1548: JUMPI v1545(0x154d), v1544

    Begin block 0x1549
    prev=[0x1470], succ=[]
    =================================
    0x1549: v1549(0x0) = CONST 
    0x154c: REVERT v1549(0x0), v1549(0x0)

    Begin block 0x154d
    prev=[0x1470], succ=[0x1558, 0x1561]
    =================================
    0x154f: v154f = GAS 
    0x1550: v1550 = CALL v154f, v14c9, v153d(0x0), v1538, v153b, v1538, v1534(0x20)
    0x1551: v1551 = ISZERO v1550
    0x1553: v1553 = ISZERO v1551
    0x1554: v1554(0x1561) = CONST 
    0x1557: JUMPI v1554(0x1561), v1553

    Begin block 0x1558
    prev=[0x154d], succ=[]
    =================================
    0x1558: v1558 = RETURNDATASIZE 
    0x1559: v1559(0x0) = CONST 
    0x155c: RETURNDATACOPY v1559(0x0), v1559(0x0), v1558
    0x155d: v155d = RETURNDATASIZE 
    0x155e: v155e(0x0) = CONST 
    0x1560: REVERT v155e(0x0), v155d

    Begin block 0x1561
    prev=[0x154d], succ=[0x1573, 0x1577]
    =================================
    0x1566: v1566(0x40) = CONST 
    0x1568: v1568 = MLOAD v1566(0x40)
    0x1569: v1569 = RETURNDATASIZE 
    0x156a: v156a(0x20) = CONST 
    0x156d: v156d = LT v1569, v156a(0x20)
    0x156e: v156e = ISZERO v156d
    0x156f: v156f(0x1577) = CONST 
    0x1572: JUMPI v156f(0x1577), v156e

    Begin block 0x1573
    prev=[0x1561], succ=[]
    =================================
    0x1573: v1573(0x0) = CONST 
    0x1576: REVERT v1573(0x0), v1573(0x0)

    Begin block 0x1577
    prev=[0x1561], succ=[0x1609, 0x160d]
    =================================
    0x1579: v1579 = ADD v1568, v1569
    0x157d: v157d = MLOAD v1568
    0x157f: v157f(0x20) = CONST 
    0x1581: v1581 = ADD v157f(0x20), v1568
    0x1589: v1589(0x40) = CONST 
    0x158b: v158b = MLOAD v1589(0x40)
    0x158d: v158d(0xffffffff) = CONST 
    0x1592: v1592 = AND v158d(0xffffffff), v148b(0xa9059cbb)
    0x1593: v1593(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x15b1: v15b1 = MUL v1593(0x100000000000000000000000000000000000000000000000000000000), v1592
    0x15b3: MSTORE v158b, v15b1
    0x15b4: v15b4(0x4) = CONST 
    0x15b6: v15b6 = ADD v15b4(0x4), v158b
    0x15b9: v15b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15ce: v15ce = AND v15b9(0xffffffffffffffffffffffffffffffffffffffff), v14b2
    0x15cf: v15cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15e4: v15e4 = AND v15cf(0xffffffffffffffffffffffffffffffffffffffff), v15ce
    0x15e6: MSTORE v15b6, v15e4
    0x15e7: v15e7(0x20) = CONST 
    0x15e9: v15e9 = ADD v15e7(0x20), v15b6
    0x15ec: MSTORE v15e9, v157d
    0x15ed: v15ed(0x20) = CONST 
    0x15ef: v15ef = ADD v15ed(0x20), v15e9
    0x15f4: v15f4(0x20) = CONST 
    0x15f6: v15f6(0x40) = CONST 
    0x15f8: v15f8 = MLOAD v15f6(0x40)
    0x15fb: v15fb = SUB v15ef, v15f8
    0x15fd: v15fd(0x0) = CONST 
    0x1601: v1601 = EXTCODESIZE v148a
    0x1602: v1602 = ISZERO v1601
    0x1604: v1604 = ISZERO v1602
    0x1605: v1605(0x160d) = CONST 
    0x1608: JUMPI v1605(0x160d), v1604

    Begin block 0x1609
    prev=[0x1577], succ=[]
    =================================
    0x1609: v1609(0x0) = CONST 
    0x160c: REVERT v1609(0x0), v1609(0x0)

    Begin block 0x160d
    prev=[0x1577], succ=[0x1618, 0x1621]
    =================================
    0x160f: v160f = GAS 
    0x1610: v1610 = CALL v160f, v148a, v15fd(0x0), v15f8, v15fb, v15f8, v15f4(0x20)
    0x1611: v1611 = ISZERO v1610
    0x1613: v1613 = ISZERO v1611
    0x1614: v1614(0x1621) = CONST 
    0x1617: JUMPI v1614(0x1621), v1613

    Begin block 0x1618
    prev=[0x160d], succ=[]
    =================================
    0x1618: v1618 = RETURNDATASIZE 
    0x1619: v1619(0x0) = CONST 
    0x161c: RETURNDATACOPY v1619(0x0), v1619(0x0), v1618
    0x161d: v161d = RETURNDATASIZE 
    0x161e: v161e(0x0) = CONST 
    0x1620: REVERT v161e(0x0), v161d

    Begin block 0x1621
    prev=[0x160d], succ=[0x1633, 0x1637]
    =================================
    0x1626: v1626(0x40) = CONST 
    0x1628: v1628 = MLOAD v1626(0x40)
    0x1629: v1629 = RETURNDATASIZE 
    0x162a: v162a(0x20) = CONST 
    0x162d: v162d = LT v1629, v162a(0x20)
    0x162e: v162e = ISZERO v162d
    0x162f: v162f(0x1637) = CONST 
    0x1632: JUMPI v162f(0x1637), v162e

    Begin block 0x1633
    prev=[0x1621], succ=[]
    =================================
    0x1633: v1633(0x0) = CONST 
    0x1636: REVERT v1633(0x0), v1633(0x0)

    Begin block 0x1637
    prev=[0x1621], succ=[0x4d8]
    =================================
    0x1639: v1639 = ADD v1628, v1629
    0x163d: v163d = MLOAD v1628
    0x163f: v163f(0x20) = CONST 
    0x1641: v1641 = ADD v163f(0x20), v1628
    0x164c: JUMP v4a5(0x4d8)

    Begin block 0x4d8
    prev=[0x1637], succ=[]
    =================================
    0x4d9: STOP 

}

function sellTokensToPot(uint256)() public {
    Begin block 0x4da
    prev=[], succ=[0x4e2, 0x4e6]
    =================================
    0x4db: v4db = CALLVALUE 
    0x4dd: v4dd = ISZERO v4db
    0x4de: v4de(0x4e6) = CONST 
    0x4e1: JUMPI v4de(0x4e6), v4dd

    Begin block 0x4e2
    prev=[0x4da], succ=[]
    =================================
    0x4e2: v4e2(0x0) = CONST 
    0x4e5: REVERT v4e2(0x0), v4e2(0x0)

    Begin block 0x4e6
    prev=[0x4da], succ=[0x164d]
    =================================
    0x4e8: v4e8(0x505) = CONST 
    0x4eb: v4eb(0x4) = CONST 
    0x4ee: v4ee = CALLDATASIZE 
    0x4ef: v4ef = SUB v4ee, v4eb(0x4)
    0x4f1: v4f1 = ADD v4eb(0x4), v4ef
    0x4f5: v4f5 = CALLDATALOAD v4eb(0x4)
    0x4f7: v4f7(0x20) = CONST 
    0x4f9: v4f9(0x24) = ADD v4f7(0x20), v4eb(0x4)
    0x501: v501(0x164d) = CONST 
    0x504: JUMP v501(0x164d)

    Begin block 0x164d
    prev=[0x4e6], succ=[0x1659]
    =================================
    0x164e: v164e(0x0) = CONST 
    0x1651: v1651(0x1659) = CONST 
    0x1655: v1655(0x1cad) = CONST 
    0x1658: v1658_0 = CALLPRIVATE v1655(0x1cad), v4f5, v1651(0x1659)

    Begin block 0x1659
    prev=[0x164d], succ=[0x1663]
    =================================
    0x165c: v165c(0x1663) = CONST 
    0x165f: v165f(0x1a69) = CONST 
    0x1662: v1662_0 = CALLPRIVATE v165f(0x1a69), v165c(0x1663)

    Begin block 0x1663
    prev=[0x1659], succ=[0x166d, 0x1700]
    =================================
    0x1665: v1665 = GT v1658_0, v1662_0
    0x1666: v1666 = ISZERO v1665
    0x1667: v1667 = ISZERO v1666
    0x1668: v1668 = ISZERO v1667
    0x1669: v1669(0x1700) = CONST 
    0x166c: JUMPI v1669(0x1700), v1668

    Begin block 0x166d
    prev=[0x1663], succ=[]
    =================================
    0x166d: v166d(0x40) = CONST 
    0x166f: v166f = MLOAD v166d(0x40)
    0x1670: v1670(0x8c379a000000000000000000000000000000000000000000000000000000000) = CONST 
    0x1692: MSTORE v166f, v1670(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1693: v1693(0x4) = CONST 
    0x1695: v1695 = ADD v1693(0x4), v166f
    0x1698: v1698(0x20) = CONST 
    0x169a: v169a = ADD v1698(0x20), v1695
    0x169d: v169d = SUB v169a, v1695
    0x169f: MSTORE v1695, v169d
    0x16a0: v16a0(0x23) = CONST 
    0x16a3: MSTORE v169a, v16a0(0x23)
    0x16a4: v16a4(0x20) = CONST 
    0x16a6: v16a6 = ADD v16a4(0x20), v169a
    0x16a8: v16a8(0x546f6b656e20616d6f756e742073656e742069732061626f7665207468652063) = CONST 
    0x16ca: MSTORE v16a6, v16a8(0x546f6b656e20616d6f756e742073656e742069732061626f7665207468652063)
    0x16cb: v16cb(0x20) = CONST 
    0x16cd: v16cd = ADD v16cb(0x20), v16a6
    0x16ce: v16ce(0x61702e0000000000000000000000000000000000000000000000000000000000) = CONST 
    0x16f0: MSTORE v16cd, v16ce(0x61702e0000000000000000000000000000000000000000000000000000000000)
    0x16f2: v16f2(0x40) = CONST 
    0x16f4: v16f4 = ADD v16f2(0x40), v16a6
    0x16f8: v16f8(0x40) = CONST 
    0x16fa: v16fa = MLOAD v16f8(0x40)
    0x16fd: v16fd = SUB v16f4, v16fa
    0x16ff: REVERT v16fa, v16fd

    Begin block 0x1700
    prev=[0x1663], succ=[0x170a]
    =================================
    0x1701: v1701(0x170a) = CONST 
    0x1704: v1704 = ADDRESS 
    0x1706: v1706(0x1fc3) = CONST 
    0x1709: v1709_0 = CALLPRIVATE v1706(0x1fc3), v4f5, v1704, v1701(0x170a)

    Begin block 0x170a
    prev=[0x1700], succ=[0x1711, 0x1715]
    =================================
    0x170b: v170b = ISZERO v1709_0
    0x170c: v170c = ISZERO v170b
    0x170d: v170d(0x1715) = CONST 
    0x1710: JUMPI v170d(0x1715), v170c

    Begin block 0x1711
    prev=[0x170a], succ=[]
    =================================
    0x1711: v1711(0x0) = CONST 
    0x1714: REVERT v1711(0x0), v1711(0x0)

    Begin block 0x1715
    prev=[0x170a], succ=[0x172a]
    =================================
    0x1716: v1716(0x172a) = CONST 
    0x171a: v171a(0x5) = CONST 
    0x171c: v171c = SLOAD v171a(0x5)
    0x171d: v171d(0x1f25) = CONST 
    0x1723: v1723(0xffffffff) = CONST 
    0x1728: v1728(0x1f25) = AND v1723(0xffffffff), v171d(0x1f25)
    0x1729: v1729_0 = CALLPRIVATE v1728(0x1f25), v4f5, v171c, v1716(0x172a)

    Begin block 0x172a
    prev=[0x1715], succ=[0x1745]
    =================================
    0x172b: v172b(0x5) = CONST 
    0x172f: SSTORE v172b(0x5), v1729_0
    0x1731: v1731(0x1745) = CONST 
    0x1735: v1735(0x6) = CONST 
    0x1737: v1737 = SLOAD v1735(0x6)
    0x1738: v1738(0x1f43) = CONST 
    0x173e: v173e(0xffffffff) = CONST 
    0x1743: v1743(0x1f43) = AND v173e(0xffffffff), v1738(0x1f43)
    0x1744: v1744_0 = CALLPRIVATE v1743(0x1f43), v1658_0, v1737, v1731(0x1745)

    Begin block 0x1745
    prev=[0x172a], succ=[0x1788, 0x1791]
    =================================
    0x1746: v1746(0x6) = CONST 
    0x174a: SSTORE v1746(0x6), v1744_0
    0x174c: v174c = CALLER 
    0x174d: v174d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1762: v1762 = AND v174d(0xffffffffffffffffffffffffffffffffffffffff), v174c
    0x1763: v1763(0x8fc) = CONST 
    0x1769: v1769 = ISZERO v1658_0
    0x176a: v176a = MUL v1769, v1763(0x8fc)
    0x176c: v176c(0x40) = CONST 
    0x176e: v176e = MLOAD v176c(0x40)
    0x176f: v176f(0x0) = CONST 
    0x1771: v1771(0x40) = CONST 
    0x1773: v1773 = MLOAD v1771(0x40)
    0x1776: v1776 = SUB v176e, v1773
    0x177b: v177b = CALL v176a, v1762, v1658_0, v1773, v1776, v1773, v176f(0x0)
    0x1781: v1781 = ISZERO v177b
    0x1783: v1783 = ISZERO v1781
    0x1784: v1784(0x1791) = CONST 
    0x1787: JUMPI v1784(0x1791), v1783

    Begin block 0x1788
    prev=[0x1745], succ=[]
    =================================
    0x1788: v1788 = RETURNDATASIZE 
    0x1789: v1789(0x0) = CONST 
    0x178c: RETURNDATACOPY v1789(0x0), v1789(0x0), v1788
    0x178d: v178d = RETURNDATASIZE 
    0x178e: v178e(0x0) = CONST 
    0x1790: REVERT v178e(0x0), v178d

    Begin block 0x1791
    prev=[0x1745], succ=[0x505]
    =================================
    0x1793: v1793 = CALLER 
    0x1794: v1794(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17a9: v17a9 = AND v1794(0xffffffffffffffffffffffffffffffffffffffff), v1793
    0x17aa: v17aa(0xb96eb6ba855c62cd0f84c452b7f34b779e62c2ec5aa6e2a299bd2532ecf1562c) = CONST 
    0x17cc: v17cc(0x40) = CONST 
    0x17ce: v17ce = MLOAD v17cc(0x40)
    0x17d2: MSTORE v17ce, v4f5
    0x17d3: v17d3(0x20) = CONST 
    0x17d5: v17d5 = ADD v17d3(0x20), v17ce
    0x17d9: v17d9(0x40) = CONST 
    0x17db: v17db = MLOAD v17d9(0x40)
    0x17de: v17de = SUB v17d5, v17db
    0x17e0: LOG2 v17db, v17de, v17aa(0xb96eb6ba855c62cd0f84c452b7f34b779e62c2ec5aa6e2a299bd2532ecf1562c), v17a9
    0x17e1: v17e1(0x1) = CONST 
    0x17e9: JUMP v4e8(0x505)

    Begin block 0x505
    prev=[0x1791], succ=[]
    =================================
    0x506: v506(0x40) = CONST 
    0x508: v508 = MLOAD v506(0x40)
    0x50b: v50b = ISZERO v17e1(0x1)
    0x50c: v50c = ISZERO v50b
    0x50d: v50d = ISZERO v50c
    0x50e: v50e = ISZERO v50d
    0x510: MSTORE v508, v50e
    0x511: v511(0x20) = CONST 
    0x513: v513 = ADD v511(0x20), v508
    0x517: v517(0x40) = CONST 
    0x519: v519 = MLOAD v517(0x40)
    0x51c: v51c = SUB v513, v519
    0x51e: RETURN v519, v51c

}

function mainPotETHBalance()() public {
    Begin block 0x51f
    prev=[], succ=[0x527, 0x52b]
    =================================
    0x520: v520 = CALLVALUE 
    0x522: v522 = ISZERO v520
    0x523: v523(0x52b) = CONST 
    0x526: JUMPI v523(0x52b), v522

    Begin block 0x527
    prev=[0x51f], succ=[]
    =================================
    0x527: v527(0x0) = CONST 
    0x52a: REVERT v527(0x0), v527(0x0)

    Begin block 0x52b
    prev=[0x51f], succ=[0x17ea]
    =================================
    0x52d: v52d(0x534) = CONST 
    0x530: v530(0x17ea) = CONST 
    0x533: JUMP v530(0x17ea)

    Begin block 0x17ea
    prev=[0x52b], succ=[0x534]
    =================================
    0x17eb: v17eb(0x6) = CONST 
    0x17ed: v17ed = SLOAD v17eb(0x6)
    0x17ef: JUMP v52d(0x534)

    Begin block 0x534
    prev=[0x17ea], succ=[]
    =================================
    0x535: v535(0x40) = CONST 
    0x537: v537 = MLOAD v535(0x40)
    0x53b: MSTORE v537, v17ed
    0x53c: v53c(0x20) = CONST 
    0x53e: v53e = ADD v53c(0x20), v537
    0x542: v542(0x40) = CONST 
    0x544: v544 = MLOAD v542(0x40)
    0x547: v547 = SUB v53e, v544
    0x549: RETURN v544, v547

}

function owner()() public {
    Begin block 0x54a
    prev=[], succ=[0x552, 0x556]
    =================================
    0x54b: v54b = CALLVALUE 
    0x54d: v54d = ISZERO v54b
    0x54e: v54e(0x556) = CONST 
    0x551: JUMPI v54e(0x556), v54d

    Begin block 0x552
    prev=[0x54a], succ=[]
    =================================
    0x552: v552(0x0) = CONST 
    0x555: REVERT v552(0x0), v552(0x0)

    Begin block 0x556
    prev=[0x54a], succ=[0x17f0]
    =================================
    0x558: v558(0x55f) = CONST 
    0x55b: v55b(0x17f0) = CONST 
    0x55e: JUMP v55b(0x17f0)

    Begin block 0x17f0
    prev=[0x556], succ=[0x55f]
    =================================
    0x17f1: v17f1(0x3) = CONST 
    0x17f3: v17f3(0x0) = CONST 
    0x17f6: v17f6 = SLOAD v17f1(0x3)
    0x17f8: v17f8(0x100) = CONST 
    0x17fb: v17fb(0x1) = EXP v17f8(0x100), v17f3(0x0)
    0x17fd: v17fd = DIV v17f6, v17fb(0x1)
    0x17fe: v17fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1813: v1813 = AND v17fe(0xffffffffffffffffffffffffffffffffffffffff), v17fd
    0x1815: JUMP v558(0x55f)

    Begin block 0x55f
    prev=[0x17f0], succ=[]
    =================================
    0x560: v560(0x40) = CONST 
    0x562: v562 = MLOAD v560(0x40)
    0x565: v565(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x57a: v57a = AND v565(0xffffffffffffffffffffffffffffffffffffffff), v1813
    0x57b: v57b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x590: v590 = AND v57b(0xffffffffffffffffffffffffffffffffffffffff), v57a
    0x592: MSTORE v562, v590
    0x593: v593(0x20) = CONST 
    0x595: v595 = ADD v593(0x20), v562
    0x599: v599(0x40) = CONST 
    0x59b: v59b = MLOAD v599(0x40)
    0x59e: v59e = SUB v595, v59b
    0x5a0: RETURN v59b, v59e

}

function donateTokensToMainPot(uint256)() public {
    Begin block 0x5a1
    prev=[], succ=[0x5a9, 0x5ad]
    =================================
    0x5a2: v5a2 = CALLVALUE 
    0x5a4: v5a4 = ISZERO v5a2
    0x5a5: v5a5(0x5ad) = CONST 
    0x5a8: JUMPI v5a5(0x5ad), v5a4

    Begin block 0x5a9
    prev=[0x5a1], succ=[]
    =================================
    0x5a9: v5a9(0x0) = CONST 
    0x5ac: REVERT v5a9(0x0), v5a9(0x0)

    Begin block 0x5ad
    prev=[0x5a1], succ=[0x1816]
    =================================
    0x5af: v5af(0x5cc) = CONST 
    0x5b2: v5b2(0x4) = CONST 
    0x5b5: v5b5 = CALLDATASIZE 
    0x5b6: v5b6 = SUB v5b5, v5b2(0x4)
    0x5b8: v5b8 = ADD v5b2(0x4), v5b6
    0x5bc: v5bc = CALLDATALOAD v5b2(0x4)
    0x5be: v5be(0x20) = CONST 
    0x5c0: v5c0(0x24) = ADD v5be(0x20), v5b2(0x4)
    0x5c8: v5c8(0x1816) = CONST 
    0x5cb: JUMP v5c8(0x1816)

    Begin block 0x1816
    prev=[0x5ad], succ=[0x1822]
    =================================
    0x1817: v1817(0x0) = CONST 
    0x1819: v1819(0x1822) = CONST 
    0x181c: v181c = ADDRESS 
    0x181e: v181e(0x1fc3) = CONST 
    0x1821: v1821_0 = CALLPRIVATE v181e(0x1fc3), v5bc, v181c, v1819(0x1822)

    Begin block 0x1822
    prev=[0x1816], succ=[0x1829, 0x182d]
    =================================
    0x1823: v1823 = ISZERO v1821_0
    0x1824: v1824 = ISZERO v1823
    0x1825: v1825(0x182d) = CONST 
    0x1828: JUMPI v1825(0x182d), v1824

    Begin block 0x1829
    prev=[0x1822], succ=[]
    =================================
    0x1829: v1829(0x0) = CONST 
    0x182c: REVERT v1829(0x0), v1829(0x0)

    Begin block 0x182d
    prev=[0x1822], succ=[0x1842]
    =================================
    0x182e: v182e(0x1842) = CONST 
    0x1832: v1832(0x5) = CONST 
    0x1834: v1834 = SLOAD v1832(0x5)
    0x1835: v1835(0x1f25) = CONST 
    0x183b: v183b(0xffffffff) = CONST 
    0x1840: v1840(0x1f25) = AND v183b(0xffffffff), v1835(0x1f25)
    0x1841: v1841_0 = CALLPRIVATE v1840(0x1f25), v5bc, v1834, v182e(0x1842)

    Begin block 0x1842
    prev=[0x182d], succ=[0x5cc]
    =================================
    0x1843: v1843(0x5) = CONST 
    0x1847: SSTORE v1843(0x5), v1841_0
    0x1849: v1849 = CALLER 
    0x184a: v184a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x185f: v185f = AND v184a(0xffffffffffffffffffffffffffffffffffffffff), v1849
    0x1860: v1860(0x6f2d4b290d91d5c0eabdff695af14017ad3ab4fbee7dbb48c3a8475bf659427c) = CONST 
    0x1882: v1882(0x40) = CONST 
    0x1884: v1884 = MLOAD v1882(0x40)
    0x1888: MSTORE v1884, v5bc
    0x1889: v1889(0x20) = CONST 
    0x188b: v188b = ADD v1889(0x20), v1884
    0x188f: v188f(0x40) = CONST 
    0x1891: v1891 = MLOAD v188f(0x40)
    0x1894: v1894 = SUB v188b, v1891
    0x1896: LOG2 v1891, v1894, v1860(0x6f2d4b290d91d5c0eabdff695af14017ad3ab4fbee7dbb48c3a8475bf659427c), v185f
    0x1897: v1897(0x1) = CONST 
    0x189e: JUMP v5af(0x5cc)

    Begin block 0x5cc
    prev=[0x1842], succ=[]
    =================================
    0x5cd: v5cd(0x40) = CONST 
    0x5cf: v5cf = MLOAD v5cd(0x40)
    0x5d2: v5d2 = ISZERO v1897(0x1)
    0x5d3: v5d3 = ISZERO v5d2
    0x5d4: v5d4 = ISZERO v5d3
    0x5d5: v5d5 = ISZERO v5d4
    0x5d7: MSTORE v5cf, v5d5
    0x5d8: v5d8(0x20) = CONST 
    0x5da: v5da = ADD v5d8(0x20), v5cf
    0x5de: v5de(0x40) = CONST 
    0x5e0: v5e0 = MLOAD v5de(0x40)
    0x5e3: v5e3 = SUB v5da, v5e0
    0x5e5: RETURN v5e0, v5e3

}

function symbol()() public {
    Begin block 0x5e6
    prev=[], succ=[0x5ee, 0x5f2]
    =================================
    0x5e7: v5e7 = CALLVALUE 
    0x5e9: v5e9 = ISZERO v5e7
    0x5ea: v5ea(0x5f2) = CONST 
    0x5ed: JUMPI v5ea(0x5f2), v5e9

    Begin block 0x5ee
    prev=[0x5e6], succ=[]
    =================================
    0x5ee: v5ee(0x0) = CONST 
    0x5f1: REVERT v5ee(0x0), v5ee(0x0)

    Begin block 0x5f2
    prev=[0x5e6], succ=[0x189f]
    =================================
    0x5f4: v5f4(0x5fb) = CONST 
    0x5f7: v5f7(0x189f) = CONST 
    0x5fa: JUMP v5f7(0x189f)

    Begin block 0x189f
    prev=[0x5f2], succ=[0x5fb]
    =================================
    0x18a0: v18a0(0x40) = CONST 
    0x18a3: v18a3 = MLOAD v18a0(0x40)
    0x18a6: v18a6 = ADD v18a3, v18a0(0x40)
    0x18a7: v18a7(0x40) = CONST 
    0x18a9: MSTORE v18a7(0x40), v18a6
    0x18ab: v18ab(0x3) = CONST 
    0x18ae: MSTORE v18a3, v18ab(0x3)
    0x18af: v18af(0x20) = CONST 
    0x18b1: v18b1 = ADD v18af(0x20), v18a3
    0x18b2: v18b2(0x5632580000000000000000000000000000000000000000000000000000000000) = CONST 
    0x18d4: MSTORE v18b1, v18b2(0x5632580000000000000000000000000000000000000000000000000000000000)
    0x18d7: JUMP v5f4(0x5fb)

    Begin block 0x5fb
    prev=[0x189f], succ=[0x620]
    =================================
    0x5fc: v5fc(0x40) = CONST 
    0x5fe: v5fe = MLOAD v5fc(0x40)
    0x601: v601(0x20) = CONST 
    0x603: v603 = ADD v601(0x20), v5fe
    0x606: v606 = SUB v603, v5fe
    0x608: MSTORE v5fe, v606
    0x60c: v60c = MLOAD v18a3
    0x60e: MSTORE v603, v60c
    0x60f: v60f(0x20) = CONST 
    0x611: v611 = ADD v60f(0x20), v603
    0x615: v615 = MLOAD v18a3
    0x617: v617(0x20) = CONST 
    0x619: v619 = ADD v617(0x20), v18a3
    0x61e: v61e(0x0) = CONST 
    0x5dd8: v5dd8(0x620) = CONST 
    0x5df8: JUMP v5dd8(0x620)

    Begin block 0x620
    prev=[0x5fb, 0x629], succ=[0x629, 0x63b]
    =================================
    0x620_0x0: v620_0 = PHI v61e(0x0), v634
    0x623: v623 = LT v620_0, v615
    0x624: v624 = ISZERO v623
    0x625: v625(0x63b) = CONST 
    0x628: JUMPI v625(0x63b), v624

    Begin block 0x629
    prev=[0x620], succ=[0x620]
    =================================
    0x629_0x0: v629_0 = PHI v61e(0x0), v634
    0x62b: v62b = ADD v619, v629_0
    0x62c: v62c = MLOAD v62b
    0x62f: v62f = ADD v611, v629_0
    0x630: MSTORE v62f, v62c
    0x631: v631(0x20) = CONST 
    0x634: v634 = ADD v629_0, v631(0x20)
    0x637: v637(0x620) = CONST 
    0x63a: JUMP v637(0x620)

    Begin block 0x63b
    prev=[0x620], succ=[0x64f, 0x668]
    =================================
    0x644: v644 = ADD v615, v611
    0x646: v646(0x1f) = CONST 
    0x648: v648 = AND v646(0x1f), v615
    0x64a: v64a = ISZERO v648
    0x64b: v64b(0x668) = CONST 
    0x64e: JUMPI v64b(0x668), v64a

    Begin block 0x64f
    prev=[0x63b], succ=[0x668]
    =================================
    0x651: v651 = SUB v644, v648
    0x653: v653 = MLOAD v651
    0x654: v654(0x1) = CONST 
    0x657: v657(0x20) = CONST 
    0x659: v659 = SUB v657(0x20), v648
    0x65a: v65a(0x100) = CONST 
    0x65d: v65d = EXP v65a(0x100), v659
    0x65e: v65e = SUB v65d, v654(0x1)
    0x65f: v65f = NOT v65e
    0x660: v660 = AND v65f, v653
    0x662: MSTORE v651, v660
    0x663: v663(0x20) = CONST 
    0x665: v665 = ADD v663(0x20), v651
    0x67d8: v67d8(0x668) = CONST 
    0x67f8: JUMP v67d8(0x668)

    Begin block 0x668
    prev=[0x63b, 0x64f], succ=[]
    =================================
    0x668_0x1: v668_1 = PHI v644, v665
    0x66e: v66e(0x40) = CONST 
    0x670: v670 = MLOAD v66e(0x40)
    0x673: v673 = SUB v668_1, v670
    0x675: RETURN v670, v673

}

function donateETHToMainPot()() public {
    Begin block 0x676
    prev=[], succ=[0x18d8]
    =================================
    0x677: v677(0x67e) = CONST 
    0x67a: v67a(0x18d8) = CONST 
    0x67d: JUMP v67a(0x18d8)

    Begin block 0x18d8
    prev=[0x676], succ=[0x18e4, 0x18e8]
    =================================
    0x18d9: v18d9(0x0) = CONST 
    0x18dc: v18dc = CALLVALUE 
    0x18dd: v18dd = GT v18dc, v18d9(0x0)
    0x18de: v18de = ISZERO v18dd
    0x18df: v18df = ISZERO v18de
    0x18e0: v18e0(0x18e8) = CONST 
    0x18e3: JUMPI v18e0(0x18e8), v18df

    Begin block 0x18e4
    prev=[0x18d8], succ=[]
    =================================
    0x18e4: v18e4(0x0) = CONST 
    0x18e7: REVERT v18e4(0x0), v18e4(0x0)

    Begin block 0x18e8
    prev=[0x18d8], succ=[0x18fd]
    =================================
    0x18e9: v18e9(0x18fd) = CONST 
    0x18ec: v18ec = CALLVALUE 
    0x18ed: v18ed(0x6) = CONST 
    0x18ef: v18ef = SLOAD v18ed(0x6)
    0x18f0: v18f0(0x1f25) = CONST 
    0x18f6: v18f6(0xffffffff) = CONST 
    0x18fb: v18fb(0x1f25) = AND v18f6(0xffffffff), v18f0(0x1f25)
    0x18fc: v18fc_0 = CALLPRIVATE v18fb(0x1f25), v18ec, v18ef, v18e9(0x18fd)

    Begin block 0x18fd
    prev=[0x18e8], succ=[0x67e]
    =================================
    0x18fe: v18fe(0x6) = CONST 
    0x1902: SSTORE v18fe(0x6), v18fc_0
    0x1904: v1904 = CALLER 
    0x1905: v1905(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x191a: v191a = AND v1905(0xffffffffffffffffffffffffffffffffffffffff), v1904
    0x191b: v191b(0xae86e1f3c6bd66925209237dde9bb4a0599bec1b1b940a3f162ffe91b74b5068) = CONST 
    0x193c: v193c = CALLVALUE 
    0x193d: v193d(0x40) = CONST 
    0x193f: v193f = MLOAD v193d(0x40)
    0x1943: MSTORE v193f, v193c
    0x1944: v1944(0x20) = CONST 
    0x1946: v1946 = ADD v1944(0x20), v193f
    0x194a: v194a(0x40) = CONST 
    0x194c: v194c = MLOAD v194a(0x40)
    0x194f: v194f = SUB v1946, v194c
    0x1951: LOG2 v194c, v194f, v191b(0xae86e1f3c6bd66925209237dde9bb4a0599bec1b1b940a3f162ffe91b74b5068), v191a
    0x1952: v1952(0x1) = CONST 
    0x1957: JUMP v677(0x67e)

    Begin block 0x67e
    prev=[0x18fd], succ=[]
    =================================
    0x67f: v67f(0x40) = CONST 
    0x681: v681 = MLOAD v67f(0x40)
    0x684: v684 = ISZERO v1952(0x1)
    0x685: v685 = ISZERO v684
    0x686: v686 = ISZERO v685
    0x687: v687 = ISZERO v686
    0x689: MSTORE v681, v687
    0x68a: v68a(0x20) = CONST 
    0x68c: v68c = ADD v68a(0x20), v681
    0x690: v690(0x40) = CONST 
    0x692: v692 = MLOAD v690(0x40)
    0x695: v695 = SUB v68c, v692
    0x697: RETURN v692, v695

}

function transfer(address,uint256)() public {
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
    prev=[0x698], succ=[0x6e3]
    =================================
    0x6a6: v6a6(0x6e3) = CONST 
    0x6a9: v6a9(0x4) = CONST 
    0x6ac: v6ac = CALLDATASIZE 
    0x6ad: v6ad = SUB v6ac, v6a9(0x4)
    0x6af: v6af = ADD v6a9(0x4), v6ad
    0x6b3: v6b3 = CALLDATALOAD v6a9(0x4)
    0x6b4: v6b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6c9: v6c9 = AND v6b4(0xffffffffffffffffffffffffffffffffffffffff), v6b3
    0x6cb: v6cb(0x20) = CONST 
    0x6cd: v6cd(0x24) = ADD v6cb(0x20), v6a9(0x4)
    0x6d3: v6d3 = CALLDATALOAD v6cd(0x24)
    0x6d5: v6d5(0x20) = CONST 
    0x6d7: v6d7(0x44) = ADD v6d5(0x20), v6cd(0x24)
    0x6df: v6df(0x1958) = CONST 
    0x6e2: v6e2_0 = CALLPRIVATE v6df(0x1958), v6d3, v6c9, v6a6(0x6e3)

    Begin block 0x6e3
    prev=[0x6a4], succ=[]
    =================================
    0x6e4: v6e4(0x40) = CONST 
    0x6e6: v6e6 = MLOAD v6e4(0x40)
    0x6e9: v6e9 = ISZERO v6e2_0
    0x6ea: v6ea = ISZERO v6e9
    0x6eb: v6eb = ISZERO v6ea
    0x6ec: v6ec = ISZERO v6eb
    0x6ee: MSTORE v6e6, v6ec
    0x6ef: v6ef(0x20) = CONST 
    0x6f1: v6f1 = ADD v6ef(0x20), v6e6
    0x6f5: v6f5(0x40) = CONST 
    0x6f7: v6f7 = MLOAD v6f5(0x40)
    0x6fa: v6fa = SUB v6f1, v6f7
    0x6fc: RETURN v6f7, v6fa

}

function ethSliceCap()() public {
    Begin block 0x6fd
    prev=[], succ=[0x705, 0x709]
    =================================
    0x6fe: v6fe = CALLVALUE 
    0x700: v700 = ISZERO v6fe
    0x701: v701(0x709) = CONST 
    0x704: JUMPI v701(0x709), v700

    Begin block 0x705
    prev=[0x6fd], succ=[]
    =================================
    0x705: v705(0x0) = CONST 
    0x708: REVERT v705(0x0), v705(0x0)

    Begin block 0x709
    prev=[0x6fd], succ=[0x712]
    =================================
    0x70b: v70b(0x712) = CONST 
    0x70e: v70e(0x1a69) = CONST 
    0x711: v711_0 = CALLPRIVATE v70e(0x1a69), v70b(0x712)

    Begin block 0x712
    prev=[0x709], succ=[]
    =================================
    0x713: v713(0x40) = CONST 
    0x715: v715 = MLOAD v713(0x40)
    0x719: MSTORE v715, v711_0
    0x71a: v71a(0x20) = CONST 
    0x71c: v71c = ADD v71a(0x20), v715
    0x720: v720(0x40) = CONST 
    0x722: v722 = MLOAD v720(0x40)
    0x725: v725 = SUB v71c, v722
    0x727: RETURN v722, v725

}

function tokenSliceCap()() public {
    Begin block 0x728
    prev=[], succ=[0x730, 0x734]
    =================================
    0x729: v729 = CALLVALUE 
    0x72b: v72b = ISZERO v729
    0x72c: v72c(0x734) = CONST 
    0x72f: JUMPI v72c(0x734), v72b

    Begin block 0x730
    prev=[0x728], succ=[]
    =================================
    0x730: v730(0x0) = CONST 
    0x733: REVERT v730(0x0), v730(0x0)

    Begin block 0x734
    prev=[0x728], succ=[0x73d]
    =================================
    0x736: v736(0x73d) = CONST 
    0x739: v739(0x1a99) = CONST 
    0x73c: v73c_0 = CALLPRIVATE v739(0x1a99), v736(0x73d)

    Begin block 0x73d
    prev=[0x734], succ=[]
    =================================
    0x73e: v73e(0x40) = CONST 
    0x740: v740 = MLOAD v73e(0x40)
    0x744: MSTORE v740, v73c_0
    0x745: v745(0x20) = CONST 
    0x747: v747 = ADD v745(0x20), v740
    0x74b: v74b(0x40) = CONST 
    0x74d: v74d = MLOAD v74b(0x40)
    0x750: v750 = SUB v747, v74d
    0x752: RETURN v74d, v750

}

function transfer(address,uint256,bytes)() public {
    Begin block 0x753
    prev=[], succ=[0x75b, 0x75f]
    =================================
    0x754: v754 = CALLVALUE 
    0x756: v756 = ISZERO v754
    0x757: v757(0x75f) = CONST 
    0x75a: JUMPI v757(0x75f), v756

    Begin block 0x75b
    prev=[0x753], succ=[]
    =================================
    0x75b: v75b(0x0) = CONST 
    0x75e: REVERT v75b(0x0), v75b(0x0)

    Begin block 0x75f
    prev=[0x753], succ=[0x1ac9]
    =================================
    0x761: v761(0x7e4) = CONST 
    0x764: v764(0x4) = CONST 
    0x767: v767 = CALLDATASIZE 
    0x768: v768 = SUB v767, v764(0x4)
    0x76a: v76a = ADD v764(0x4), v768
    0x76e: v76e = CALLDATALOAD v764(0x4)
    0x76f: v76f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x784: v784 = AND v76f(0xffffffffffffffffffffffffffffffffffffffff), v76e
    0x786: v786(0x20) = CONST 
    0x788: v788(0x24) = ADD v786(0x20), v764(0x4)
    0x78e: v78e = CALLDATALOAD v788(0x24)
    0x790: v790(0x20) = CONST 
    0x792: v792(0x44) = ADD v790(0x20), v788(0x24)
    0x798: v798 = CALLDATALOAD v792(0x44)
    0x79a: v79a(0x20) = CONST 
    0x79c: v79c(0x64) = ADD v79a(0x20), v792(0x44)
    0x79f: v79f = ADD v764(0x4), v798
    0x7a1: v7a1 = CALLDATALOAD v79f
    0x7a3: v7a3(0x20) = CONST 
    0x7a5: v7a5 = ADD v7a3(0x20), v79f
    0x7a9: v7a9(0x1f) = CONST 
    0x7ab: v7ab = ADD v7a9(0x1f), v7a1
    0x7ac: v7ac(0x20) = CONST 
    0x7b0: v7b0 = DIV v7ab, v7ac(0x20)
    0x7b1: v7b1 = MUL v7b0, v7ac(0x20)
    0x7b2: v7b2(0x20) = CONST 
    0x7b4: v7b4 = ADD v7b2(0x20), v7b1
    0x7b5: v7b5(0x40) = CONST 
    0x7b7: v7b7 = MLOAD v7b5(0x40)
    0x7ba: v7ba = ADD v7b7, v7b4
    0x7bb: v7bb(0x40) = CONST 
    0x7bd: MSTORE v7bb(0x40), v7ba
    0x7c5: MSTORE v7b7, v7a1
    0x7c6: v7c6(0x20) = CONST 
    0x7c8: v7c8 = ADD v7c6(0x20), v7b7
    0x7ce: CALLDATACOPY v7c8, v7a5, v7a1
    0x7d0: v7d0 = ADD v7c8, v7a1
    0x7e0: v7e0(0x1ac9) = CONST 
    0x7e3: JUMP v7e0(0x1ac9)

    Begin block 0x1ac9
    prev=[0x75f], succ=[0x1b05, 0x1b09]
    =================================
    0x1aca: v1aca(0x0) = CONST 
    0x1acd: v1acd(0x0) = CONST 
    0x1acf: v1acf = ADDRESS 
    0x1ad0: v1ad0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ae5: v1ae5 = AND v1ad0(0xffffffffffffffffffffffffffffffffffffffff), v1acf
    0x1ae7: v1ae7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1afc: v1afc = AND v1ae7(0xffffffffffffffffffffffffffffffffffffffff), v784
    0x1afd: v1afd = EQ v1afc, v1ae5
    0x1afe: v1afe = ISZERO v1afd
    0x1aff: v1aff = ISZERO v1afe
    0x1b00: v1b00 = ISZERO v1aff
    0x1b01: v1b01(0x1b09) = CONST 
    0x1b04: JUMPI v1b01(0x1b09), v1b00

    Begin block 0x1b05
    prev=[0x1ac9], succ=[]
    =================================
    0x1b05: v1b05(0x0) = CONST 
    0x1b08: REVERT v1b05(0x0), v1b05(0x0)

    Begin block 0x1b09
    prev=[0x1ac9], succ=[0x1b13]
    =================================
    0x1b0a: v1b0a(0x1b13) = CONST 
    0x1b0f: v1b0f(0x1958) = CONST 
    0x1b12: v1b12_0 = CALLPRIVATE v1b0f(0x1958), v78e, v784, v1b0a(0x1b13)

    Begin block 0x1b13
    prev=[0x1b09], succ=[0x1b1a, 0x1b1e]
    =================================
    0x1b14: v1b14 = ISZERO v1b12_0
    0x1b15: v1b15 = ISZERO v1b14
    0x1b16: v1b16(0x1b1e) = CONST 
    0x1b19: JUMPI v1b16(0x1b1e), v1b15

    Begin block 0x1b1a
    prev=[0x1b13], succ=[]
    =================================
    0x1b1a: v1b1a(0x0) = CONST 
    0x1b1d: REVERT v1b1a(0x0), v1b1a(0x0)

    Begin block 0x1b1e
    prev=[0x1b13], succ=[0x1b2c, 0x1c57]
    =================================
    0x1b20: v1b20 = EXTCODESIZE v784
    0x1b23: v1b23(0x0) = CONST 
    0x1b26: v1b26 = GT v1b20, v1b23(0x0)
    0x1b27: v1b27 = ISZERO v1b26
    0x1b28: v1b28(0x1c57) = CONST 
    0x1b2b: JUMPI v1b28(0x1c57), v1b27

    Begin block 0x1b2c
    prev=[0x1b1e], succ=[0x1bd5]
    =================================
    0x1b30: v1b30(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b45: v1b45 = AND v1b30(0xffffffffffffffffffffffffffffffffffffffff), v784
    0x1b46: v1b46(0xc0ee0b8a) = CONST 
    0x1b4b: v1b4b = CALLER 
    0x1b4e: v1b4e(0x40) = CONST 
    0x1b50: v1b50 = MLOAD v1b4e(0x40)
    0x1b52: v1b52(0xffffffff) = CONST 
    0x1b57: v1b57(0xc0ee0b8a) = AND v1b52(0xffffffff), v1b46(0xc0ee0b8a)
    0x1b58: v1b58(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1b76: v1b76(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000) = MUL v1b58(0x100000000000000000000000000000000000000000000000000000000), v1b57(0xc0ee0b8a)
    0x1b78: MSTORE v1b50, v1b76(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000)
    0x1b79: v1b79(0x4) = CONST 
    0x1b7b: v1b7b = ADD v1b79(0x4), v1b50
    0x1b7e: v1b7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b93: v1b93 = AND v1b7e(0xffffffffffffffffffffffffffffffffffffffff), v1b4b
    0x1b94: v1b94(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ba9: v1ba9 = AND v1b94(0xffffffffffffffffffffffffffffffffffffffff), v1b93
    0x1bab: MSTORE v1b7b, v1ba9
    0x1bac: v1bac(0x20) = CONST 
    0x1bae: v1bae = ADD v1bac(0x20), v1b7b
    0x1bb1: MSTORE v1bae, v78e
    0x1bb2: v1bb2(0x20) = CONST 
    0x1bb4: v1bb4 = ADD v1bb2(0x20), v1bae
    0x1bb6: v1bb6(0x20) = CONST 
    0x1bb8: v1bb8 = ADD v1bb6(0x20), v1bb4
    0x1bbb: v1bbb = SUB v1bb8, v1b7b
    0x1bbd: MSTORE v1bb4, v1bbb
    0x1bc1: v1bc1 = MLOAD v7b7
    0x1bc3: MSTORE v1bb8, v1bc1
    0x1bc4: v1bc4(0x20) = CONST 
    0x1bc6: v1bc6 = ADD v1bc4(0x20), v1bb8
    0x1bca: v1bca = MLOAD v7b7
    0x1bcc: v1bcc(0x20) = CONST 
    0x1bce: v1bce = ADD v1bcc(0x20), v7b7
    0x1bd3: v1bd3(0x0) = CONST 
    0x85d8: v85d8(0x1bd5) = CONST 
    0x85f8: JUMP v85d8(0x1bd5)

    Begin block 0x1bd5
    prev=[0x1b2c, 0x1bde], succ=[0x1bde, 0x1bf0]
    =================================
    0x1bd5_0x0: v1bd5_0 = PHI v1bd3(0x0), v1be9
    0x1bd8: v1bd8 = LT v1bd5_0, v1bca
    0x1bd9: v1bd9 = ISZERO v1bd8
    0x1bda: v1bda(0x1bf0) = CONST 
    0x1bdd: JUMPI v1bda(0x1bf0), v1bd9

    Begin block 0x1bde
    prev=[0x1bd5], succ=[0x1bd5]
    =================================
    0x1bde_0x0: v1bde_0 = PHI v1bd3(0x0), v1be9
    0x1be0: v1be0 = ADD v1bce, v1bde_0
    0x1be1: v1be1 = MLOAD v1be0
    0x1be4: v1be4 = ADD v1bc6, v1bde_0
    0x1be5: MSTORE v1be4, v1be1
    0x1be6: v1be6(0x20) = CONST 
    0x1be9: v1be9 = ADD v1bde_0, v1be6(0x20)
    0x1bec: v1bec(0x1bd5) = CONST 
    0x1bef: JUMP v1bec(0x1bd5)

    Begin block 0x1bf0
    prev=[0x1bd5], succ=[0x1c04, 0x1c1d]
    =================================
    0x1bf9: v1bf9 = ADD v1bca, v1bc6
    0x1bfb: v1bfb(0x1f) = CONST 
    0x1bfd: v1bfd = AND v1bfb(0x1f), v1bca
    0x1bff: v1bff = ISZERO v1bfd
    0x1c00: v1c00(0x1c1d) = CONST 
    0x1c03: JUMPI v1c00(0x1c1d), v1bff

    Begin block 0x1c04
    prev=[0x1bf0], succ=[0x1c1d]
    =================================
    0x1c06: v1c06 = SUB v1bf9, v1bfd
    0x1c08: v1c08 = MLOAD v1c06
    0x1c09: v1c09(0x1) = CONST 
    0x1c0c: v1c0c(0x20) = CONST 
    0x1c0e: v1c0e = SUB v1c0c(0x20), v1bfd
    0x1c0f: v1c0f(0x100) = CONST 
    0x1c12: v1c12 = EXP v1c0f(0x100), v1c0e
    0x1c13: v1c13 = SUB v1c12, v1c09(0x1)
    0x1c14: v1c14 = NOT v1c13
    0x1c15: v1c15 = AND v1c14, v1c08
    0x1c17: MSTORE v1c06, v1c15
    0x1c18: v1c18(0x20) = CONST 
    0x1c1a: v1c1a = ADD v1c18(0x20), v1c06
    0x8fd8: v8fd8(0x1c1d) = CONST 
    0x8ff8: JUMP v8fd8(0x1c1d)

    Begin block 0x1c1d
    prev=[0x1bf0, 0x1c04], succ=[0x1c3a, 0x1c3e]
    =================================
    0x1c1d_0x1: v1c1d_1 = PHI v1bf9, v1c1a
    0x1c25: v1c25(0x0) = CONST 
    0x1c27: v1c27(0x40) = CONST 
    0x1c29: v1c29 = MLOAD v1c27(0x40)
    0x1c2c: v1c2c = SUB v1c1d_1, v1c29
    0x1c2e: v1c2e(0x0) = CONST 
    0x1c32: v1c32 = EXTCODESIZE v1b45
    0x1c33: v1c33 = ISZERO v1c32
    0x1c35: v1c35 = ISZERO v1c33
    0x1c36: v1c36(0x1c3e) = CONST 
    0x1c39: JUMPI v1c36(0x1c3e), v1c35

    Begin block 0x1c3a
    prev=[0x1c1d], succ=[]
    =================================
    0x1c3a: v1c3a(0x0) = CONST 
    0x1c3d: REVERT v1c3a(0x0), v1c3a(0x0)

    Begin block 0x1c3e
    prev=[0x1c1d], succ=[0x1c49, 0x1c52]
    =================================
    0x1c40: v1c40 = GAS 
    0x1c41: v1c41 = CALL v1c40, v1b45, v1c2e(0x0), v1c29, v1c2c, v1c29, v1c25(0x0)
    0x1c42: v1c42 = ISZERO v1c41
    0x1c44: v1c44 = ISZERO v1c42
    0x1c45: v1c45(0x1c52) = CONST 
    0x1c48: JUMPI v1c45(0x1c52), v1c44

    Begin block 0x1c49
    prev=[0x1c3e], succ=[]
    =================================
    0x1c49: v1c49 = RETURNDATASIZE 
    0x1c4a: v1c4a(0x0) = CONST 
    0x1c4d: RETURNDATACOPY v1c4a(0x0), v1c4a(0x0), v1c49
    0x1c4e: v1c4e = RETURNDATASIZE 
    0x1c4f: v1c4f(0x0) = CONST 
    0x1c51: REVERT v1c4f(0x0), v1c4e

    Begin block 0x1c52
    prev=[0x1c3e], succ=[0x1c57]
    =================================
    0x99d8: v99d8(0x1c57) = CONST 
    0x99f8: JUMP v99d8(0x1c57)

    Begin block 0x1c57
    prev=[0x1b1e, 0x1c52], succ=[0x7e4]
    =================================
    0x1c58: v1c58(0x1) = CONST 
    0x1c63: JUMP v761(0x7e4)

    Begin block 0x7e4
    prev=[0x1c57], succ=[]
    =================================
    0x7e5: v7e5(0x40) = CONST 
    0x7e7: v7e7 = MLOAD v7e5(0x40)
    0x7ea: v7ea = ISZERO v1c58(0x1)
    0x7eb: v7eb = ISZERO v7ea
    0x7ec: v7ec = ISZERO v7eb
    0x7ed: v7ed = ISZERO v7ec
    0x7ef: MSTORE v7e7, v7ed
    0x7f0: v7f0(0x20) = CONST 
    0x7f2: v7f2 = ADD v7f0(0x20), v7e7
    0x7f6: v7f6(0x40) = CONST 
    0x7f8: v7f8 = MLOAD v7f6(0x40)
    0x7fb: v7fb = SUB v7f2, v7f8
    0x7fd: RETURN v7f8, v7fb

}

function blockLockOf(address)() public {
    Begin block 0x7fe
    prev=[], succ=[0x806, 0x80a]
    =================================
    0x7ff: v7ff = CALLVALUE 
    0x801: v801 = ISZERO v7ff
    0x802: v802(0x80a) = CONST 
    0x805: JUMPI v802(0x80a), v801

    Begin block 0x806
    prev=[0x7fe], succ=[]
    =================================
    0x806: v806(0x0) = CONST 
    0x809: REVERT v806(0x0), v806(0x0)

    Begin block 0x80a
    prev=[0x7fe], succ=[0x1c64]
    =================================
    0x80c: v80c(0x83f) = CONST 
    0x80f: v80f(0x4) = CONST 
    0x812: v812 = CALLDATASIZE 
    0x813: v813 = SUB v812, v80f(0x4)
    0x815: v815 = ADD v80f(0x4), v813
    0x819: v819 = CALLDATALOAD v80f(0x4)
    0x81a: v81a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82f: v82f = AND v81a(0xffffffffffffffffffffffffffffffffffffffff), v819
    0x831: v831(0x20) = CONST 
    0x833: v833(0x24) = ADD v831(0x20), v80f(0x4)
    0x83b: v83b(0x1c64) = CONST 
    0x83e: JUMP v83b(0x1c64)

    Begin block 0x1c64
    prev=[0x80a], succ=[0x83f]
    =================================
    0x1c65: v1c65(0x0) = CONST 
    0x1c67: v1c67(0x7) = CONST 
    0x1c69: v1c69(0x0) = CONST 
    0x1c6c: v1c6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c81: v1c81 = AND v1c6c(0xffffffffffffffffffffffffffffffffffffffff), v82f
    0x1c82: v1c82(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c97: v1c97 = AND v1c82(0xffffffffffffffffffffffffffffffffffffffff), v1c81
    0x1c99: MSTORE v1c69(0x0), v1c97
    0x1c9a: v1c9a(0x20) = CONST 
    0x1c9c: v1c9c(0x20) = ADD v1c9a(0x20), v1c69(0x0)
    0x1c9f: MSTORE v1c9c(0x20), v1c67(0x7)
    0x1ca0: v1ca0(0x20) = CONST 
    0x1ca2: v1ca2(0x40) = ADD v1ca0(0x20), v1c9c(0x20)
    0x1ca3: v1ca3(0x0) = CONST 
    0x1ca5: v1ca5 = SHA3 v1ca3(0x0), v1ca2(0x40)
    0x1ca6: v1ca6 = SLOAD v1ca5
    0x1cac: JUMP v80c(0x83f)

    Begin block 0x83f
    prev=[0x1c64], succ=[]
    =================================
    0x840: v840(0x40) = CONST 
    0x842: v842 = MLOAD v840(0x40)
    0x846: MSTORE v842, v1ca6
    0x847: v847(0x20) = CONST 
    0x849: v849 = ADD v847(0x20), v842
    0x84d: v84d(0x40) = CONST 
    0x84f: v84f = MLOAD v84d(0x40)
    0x852: v852 = SUB v849, v84f
    0x854: RETURN v84f, v852

}

function ethSliceAmount(uint256)() public {
    Begin block 0x855
    prev=[], succ=[0x85d, 0x861]
    =================================
    0x856: v856 = CALLVALUE 
    0x858: v858 = ISZERO v856
    0x859: v859(0x861) = CONST 
    0x85c: JUMPI v859(0x861), v858

    Begin block 0x85d
    prev=[0x855], succ=[]
    =================================
    0x85d: v85d(0x0) = CONST 
    0x860: REVERT v85d(0x0), v85d(0x0)

    Begin block 0x861
    prev=[0x855], succ=[0x880]
    =================================
    0x863: v863(0x880) = CONST 
    0x866: v866(0x4) = CONST 
    0x869: v869 = CALLDATASIZE 
    0x86a: v86a = SUB v869, v866(0x4)
    0x86c: v86c = ADD v866(0x4), v86a
    0x870: v870 = CALLDATALOAD v866(0x4)
    0x872: v872(0x20) = CONST 
    0x874: v874(0x24) = ADD v872(0x20), v866(0x4)
    0x87c: v87c(0x1cad) = CONST 
    0x87f: v87f_0 = CALLPRIVATE v87c(0x1cad), v870, v863(0x880)

    Begin block 0x880
    prev=[0x861], succ=[]
    =================================
    0x881: v881(0x40) = CONST 
    0x883: v883 = MLOAD v881(0x40)
    0x887: MSTORE v883, v87f_0
    0x888: v888(0x20) = CONST 
    0x88a: v88a = ADD v888(0x20), v883
    0x88e: v88e(0x40) = CONST 
    0x890: v890 = MLOAD v88e(0x40)
    0x893: v893 = SUB v88a, v890
    0x895: RETURN v890, v893

}

function allowance(address,address)() public {
    Begin block 0x896
    prev=[], succ=[0x89e, 0x8a2]
    =================================
    0x897: v897 = CALLVALUE 
    0x899: v899 = ISZERO v897
    0x89a: v89a(0x8a2) = CONST 
    0x89d: JUMPI v89a(0x8a2), v899

    Begin block 0x89e
    prev=[0x896], succ=[]
    =================================
    0x89e: v89e(0x0) = CONST 
    0x8a1: REVERT v89e(0x0), v89e(0x0)

    Begin block 0x8a2
    prev=[0x896], succ=[0x1d1f]
    =================================
    0x8a4: v8a4(0x8f7) = CONST 
    0x8a7: v8a7(0x4) = CONST 
    0x8aa: v8aa = CALLDATASIZE 
    0x8ab: v8ab = SUB v8aa, v8a7(0x4)
    0x8ad: v8ad = ADD v8a7(0x4), v8ab
    0x8b1: v8b1 = CALLDATALOAD v8a7(0x4)
    0x8b2: v8b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c7: v8c7 = AND v8b2(0xffffffffffffffffffffffffffffffffffffffff), v8b1
    0x8c9: v8c9(0x20) = CONST 
    0x8cb: v8cb(0x24) = ADD v8c9(0x20), v8a7(0x4)
    0x8d1: v8d1 = CALLDATALOAD v8cb(0x24)
    0x8d2: v8d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8e7: v8e7 = AND v8d2(0xffffffffffffffffffffffffffffffffffffffff), v8d1
    0x8e9: v8e9(0x20) = CONST 
    0x8eb: v8eb(0x44) = ADD v8e9(0x20), v8cb(0x24)
    0x8f3: v8f3(0x1d1f) = CONST 
    0x8f6: JUMP v8f3(0x1d1f)

    Begin block 0x1d1f
    prev=[0x8a2], succ=[0x8f7]
    =================================
    0x1d20: v1d20(0x0) = CONST 
    0x1d22: v1d22(0x2) = CONST 
    0x1d24: v1d24(0x0) = CONST 
    0x1d27: v1d27(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d3c: v1d3c = AND v1d27(0xffffffffffffffffffffffffffffffffffffffff), v8c7
    0x1d3d: v1d3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d52: v1d52 = AND v1d3d(0xffffffffffffffffffffffffffffffffffffffff), v1d3c
    0x1d54: MSTORE v1d24(0x0), v1d52
    0x1d55: v1d55(0x20) = CONST 
    0x1d57: v1d57(0x20) = ADD v1d55(0x20), v1d24(0x0)
    0x1d5a: MSTORE v1d57(0x20), v1d22(0x2)
    0x1d5b: v1d5b(0x20) = CONST 
    0x1d5d: v1d5d(0x40) = ADD v1d5b(0x20), v1d57(0x20)
    0x1d5e: v1d5e(0x0) = CONST 
    0x1d60: v1d60 = SHA3 v1d5e(0x0), v1d5d(0x40)
    0x1d61: v1d61(0x0) = CONST 
    0x1d64: v1d64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d79: v1d79 = AND v1d64(0xffffffffffffffffffffffffffffffffffffffff), v8e7
    0x1d7a: v1d7a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d8f: v1d8f = AND v1d7a(0xffffffffffffffffffffffffffffffffffffffff), v1d79
    0x1d91: MSTORE v1d61(0x0), v1d8f
    0x1d92: v1d92(0x20) = CONST 
    0x1d94: v1d94(0x20) = ADD v1d92(0x20), v1d61(0x0)
    0x1d97: MSTORE v1d94(0x20), v1d60
    0x1d98: v1d98(0x20) = CONST 
    0x1d9a: v1d9a(0x40) = ADD v1d98(0x20), v1d94(0x20)
    0x1d9b: v1d9b(0x0) = CONST 
    0x1d9d: v1d9d = SHA3 v1d9b(0x0), v1d9a(0x40)
    0x1d9e: v1d9e = SLOAD v1d9d
    0x1da5: JUMP v8a4(0x8f7)

    Begin block 0x8f7
    prev=[0x1d1f], succ=[]
    =================================
    0x8f8: v8f8(0x40) = CONST 
    0x8fa: v8fa = MLOAD v8f8(0x40)
    0x8fe: MSTORE v8fa, v1d9e
    0x8ff: v8ff(0x20) = CONST 
    0x901: v901 = ADD v8ff(0x20), v8fa
    0x905: v905(0x40) = CONST 
    0x907: v907 = MLOAD v905(0x40)
    0x90a: v90a = SUB v901, v907
    0x90c: RETURN v907, v90a

}

function accountLocked()() public {
    Begin block 0x90d
    prev=[], succ=[0x915, 0x919]
    =================================
    0x90e: v90e = CALLVALUE 
    0x910: v910 = ISZERO v90e
    0x911: v911(0x919) = CONST 
    0x914: JUMPI v911(0x919), v910

    Begin block 0x915
    prev=[0x90d], succ=[]
    =================================
    0x915: v915(0x0) = CONST 
    0x918: REVERT v915(0x0), v915(0x0)

    Begin block 0x919
    prev=[0x90d], succ=[0x1da6]
    =================================
    0x91b: v91b(0x922) = CONST 
    0x91e: v91e(0x1da6) = CONST 
    0x921: JUMP v91e(0x1da6)

    Begin block 0x1da6
    prev=[0x919], succ=[0x922]
    =================================
    0x1da7: v1da7(0x0) = CONST 
    0x1da9: v1da9(0x7) = CONST 
    0x1dab: v1dab(0x0) = CONST 
    0x1dad: v1dad = CALLER 
    0x1dae: v1dae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dc3: v1dc3 = AND v1dae(0xffffffffffffffffffffffffffffffffffffffff), v1dad
    0x1dc4: v1dc4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dd9: v1dd9 = AND v1dc4(0xffffffffffffffffffffffffffffffffffffffff), v1dc3
    0x1ddb: MSTORE v1dab(0x0), v1dd9
    0x1ddc: v1ddc(0x20) = CONST 
    0x1dde: v1dde(0x20) = ADD v1ddc(0x20), v1dab(0x0)
    0x1de1: MSTORE v1dde(0x20), v1da9(0x7)
    0x1de2: v1de2(0x20) = CONST 
    0x1de4: v1de4(0x40) = ADD v1de2(0x20), v1dde(0x20)
    0x1de5: v1de5(0x0) = CONST 
    0x1de7: v1de7 = SHA3 v1de5(0x0), v1de4(0x40)
    0x1de8: v1de8 = SLOAD v1de7
    0x1de9: v1de9 = NUMBER 
    0x1dea: v1dea = LT v1de9, v1de8
    0x1dee: JUMP v91b(0x922)

    Begin block 0x922
    prev=[0x1da6], succ=[]
    =================================
    0x923: v923(0x40) = CONST 
    0x925: v925 = MLOAD v923(0x40)
    0x928: v928 = ISZERO v1dea
    0x929: v929 = ISZERO v928
    0x92a: v92a = ISZERO v929
    0x92b: v92b = ISZERO v92a
    0x92d: MSTORE v925, v92b
    0x92e: v92e(0x20) = CONST 
    0x930: v930 = ADD v92e(0x20), v925
    0x934: v934(0x40) = CONST 
    0x936: v936 = MLOAD v934(0x40)
    0x939: v939 = SUB v930, v936
    0x93b: RETURN v936, v939

}

function withdrawETH()() public {
    Begin block 0x93c
    prev=[], succ=[0x944, 0x948]
    =================================
    0x93d: v93d = CALLVALUE 
    0x93f: v93f = ISZERO v93d
    0x940: v940(0x948) = CONST 
    0x943: JUMPI v940(0x948), v93f

    Begin block 0x944
    prev=[0x93c], succ=[]
    =================================
    0x944: v944(0x0) = CONST 
    0x947: REVERT v944(0x0), v944(0x0)

    Begin block 0x948
    prev=[0x93c], succ=[0x951]
    =================================
    0x94a: v94a(0x951) = CONST 
    0x94d: v94d(0x1def) = CONST 
    0x950: CALLPRIVATE v94d(0x1def), v94a(0x951)

    Begin block 0x951
    prev=[0x948], succ=[]
    =================================
    0x952: STOP 

}

function mainPotTokenBalance()() public {
    Begin block 0x953
    prev=[], succ=[0x95b, 0x95f]
    =================================
    0x954: v954 = CALLVALUE 
    0x956: v956 = ISZERO v954
    0x957: v957(0x95f) = CONST 
    0x95a: JUMPI v957(0x95f), v956

    Begin block 0x95b
    prev=[0x953], succ=[]
    =================================
    0x95b: v95b(0x0) = CONST 
    0x95e: REVERT v95b(0x0), v95b(0x0)

    Begin block 0x95f
    prev=[0x953], succ=[0x1ee1]
    =================================
    0x961: v961(0x968) = CONST 
    0x964: v964(0x1ee1) = CONST 
    0x967: JUMP v964(0x1ee1)

    Begin block 0x1ee1
    prev=[0x95f], succ=[0x968]
    =================================
    0x1ee2: v1ee2(0x5) = CONST 
    0x1ee4: v1ee4 = SLOAD v1ee2(0x5)
    0x1ee6: JUMP v961(0x968)

    Begin block 0x968
    prev=[0x1ee1], succ=[]
    =================================
    0x969: v969(0x40) = CONST 
    0x96b: v96b = MLOAD v969(0x40)
    0x96f: MSTORE v96b, v1ee4
    0x970: v970(0x20) = CONST 
    0x972: v972 = ADD v970(0x20), v96b
    0x976: v976(0x40) = CONST 
    0x978: v978 = MLOAD v976(0x40)
    0x97b: v97b = SUB v972, v978
    0x97d: RETURN v978, v97b

}

function ethSlicePercentage(uint256)() public {
    Begin block 0x97e
    prev=[], succ=[0x986, 0x98a]
    =================================
    0x97f: v97f = CALLVALUE 
    0x981: v981 = ISZERO v97f
    0x982: v982(0x98a) = CONST 
    0x985: JUMPI v982(0x98a), v981

    Begin block 0x986
    prev=[0x97e], succ=[]
    =================================
    0x986: v986(0x0) = CONST 
    0x989: REVERT v986(0x0), v986(0x0)

    Begin block 0x98a
    prev=[0x97e], succ=[0x9a9]
    =================================
    0x98c: v98c(0x9a9) = CONST 
    0x98f: v98f(0x4) = CONST 
    0x992: v992 = CALLDATASIZE 
    0x993: v993 = SUB v992, v98f(0x4)
    0x995: v995 = ADD v98f(0x4), v993
    0x999: v999 = CALLDATALOAD v98f(0x4)
    0x99b: v99b(0x20) = CONST 
    0x99d: v99d(0x24) = ADD v99b(0x20), v98f(0x4)
    0x9a5: v9a5(0x1ee7) = CONST 
    0x9a8: v9a8_0 = CALLPRIVATE v9a5(0x1ee7), v999, v98c(0x9a9)

    Begin block 0x9a9
    prev=[0x98a], succ=[]
    =================================
    0x9aa: v9aa(0x40) = CONST 
    0x9ac: v9ac = MLOAD v9aa(0x40)
    0x9b0: MSTORE v9ac, v9a8_0
    0x9b1: v9b1(0x20) = CONST 
    0x9b3: v9b3 = ADD v9b1(0x20), v9ac
    0x9b7: v9b7(0x40) = CONST 
    0x9b9: v9b9 = MLOAD v9b7(0x40)
    0x9bc: v9bc = SUB v9b3, v9b9
    0x9be: RETURN v9b9, v9bc

}

function 0xfa2(vfa2arg0, vfa2arg1) private {
    Begin block 0xfa2
    prev=[], succ=[0xfc0]
    =================================
    0xfa3: vfa3(0x0) = CONST 
    0xfa6: vfa6(0xfce) = CONST 
    0xfa9: vfa9(0x6) = CONST 
    0xfab: vfab = SLOAD vfa9(0x6)
    0xfac: vfac(0xfc0) = CONST 
    0xfb0: vfb0(0x5) = CONST 
    0xfb2: vfb2 = SLOAD vfb0(0x5)
    0xfb3: vfb3(0x1f61) = CONST 
    0xfb9: vfb9(0xffffffff) = CONST 
    0xfbe: vfbe(0x1f61) = AND vfb9(0xffffffff), vfb3(0x1f61)
    0xfbf: vfbf_0 = CALLPRIVATE vfbe(0x1f61), vfa2arg0, vfb2, vfac(0xfc0)

    Begin block 0xfc0
    prev=[0xfa2], succ=[0xfce]
    =================================
    0xfc1: vfc1(0x1f9c) = CONST 
    0xfc7: vfc7(0xffffffff) = CONST 
    0xfcc: vfcc(0x1f9c) = AND vfc7(0xffffffff), vfc1(0x1f9c)
    0xfcd: vfcd_0 = CALLPRIVATE vfcc(0x1f9c), vfab, vfbf_0, vfa6(0xfce)

    Begin block 0xfce
    prev=[0xfc0], succ=[0xfec]
    =================================
    0xfd1: vfd1(0x1009) = CONST 
    0xfd4: vfd4(0xffa) = CONST 
    0xfd7: vfd7(0x6) = CONST 
    0xfd9: vfd9 = SLOAD vfd7(0x6)
    0xfda: vfda(0xfec) = CONST 
    0xfdf: vfdf(0x1f61) = CONST 
    0xfe5: vfe5(0xffffffff) = CONST 
    0xfea: vfea(0x1f61) = AND vfe5(0xffffffff), vfdf(0x1f61)
    0xfeb: vfeb_0 = CALLPRIVATE vfea(0x1f61), vfa2arg0, vfcd_0, vfda(0xfec)

    Begin block 0xfec
    prev=[0xfce], succ=[0xffa]
    =================================
    0xfed: vfed(0x1f9c) = CONST 
    0xff3: vff3(0xffffffff) = CONST 
    0xff8: vff8(0x1f9c) = AND vff3(0xffffffff), vfed(0x1f9c)
    0xff9: vff9_0 = CALLPRIVATE vff8(0x1f9c), vfd9, vfeb_0, vfd4(0xffa)

    Begin block 0xffa
    prev=[0xfec], succ=[0x1009]
    =================================
    0xffc: vffc(0x1f43) = CONST 
    0x1002: v1002(0xffffffff) = CONST 
    0x1007: v1007(0x1f43) = AND v1002(0xffffffff), vffc(0x1f43)
    0x1008: v1008_0 = CALLPRIVATE v1007(0x1f43), vff9_0, vfcd_0, vfd1(0x1009)

    Begin block 0x1009
    prev=[0xffa], succ=[]
    =================================
    0x1013: RETURNPRIVATE vfa2arg1, v1008_0

}

