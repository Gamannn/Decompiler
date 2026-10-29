// ---- Gigahorse recovered facts ----
// Contract: b05_contract_097
// Public functions (21):
//   _maxSupply()  [0x22f4596f]
//   _ratio()  [0x4330301f]
//   _totalSupply()  [0x3eaaf86b]
//   acceptOwnership()  [0x79ba5097]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferAnyERC20Token(address,uint256)  [0xdc39d06d]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   weiBalance()  [0x2969d202]
//   weiToOwner(address,uint256)  [0xdb5db26]
// Storage (10 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (5):
//   acceptOwnership() guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x8
//   transferAnyERC20Token(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   weiToOwner(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2eddc]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x21bdc: v21bdc(0x2eddc) = CONST 
    0x21bfc: JUMPI v21bdc(0x2eddc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x2f7dc]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x225dc: v225dc(0x2f7dc) = CONST 
    0x225fc: JUMPI v225dc(0x2f7dc), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x301dc]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x22fdc: v22fdc(0x301dc) = CONST 
    0x22ffc: JUMPI v22fdc(0x301dc), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x30bdc]
    =================================
    0x4d: v4d(0xdb5db26) = CONST 
    0x52: v52 = EQ v4d(0xdb5db26), v35
    0x239dc: v239dc(0x30bdc) = CONST 
    0x239fc: JUMPI v239dc(0x30bdc), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x315dc]
    =================================
    0x58: v58(0x18160ddd) = CONST 
    0x5d: v5d = EQ v58(0x18160ddd), v35
    0x243dc: v243dc(0x315dc) = CONST 
    0x243fc: JUMPI v243dc(0x315dc), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x31fdc]
    =================================
    0x63: v63(0x22f4596f) = CONST 
    0x68: v68 = EQ v63(0x22f4596f), v35
    0x24ddc: v24ddc(0x31fdc) = CONST 
    0x24dfc: JUMPI v24ddc(0x31fdc), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x329dc]
    =================================
    0x6e: v6e(0x23b872dd) = CONST 
    0x73: v73 = EQ v6e(0x23b872dd), v35
    0x257dc: v257dc(0x329dc) = CONST 
    0x257fc: JUMPI v257dc(0x329dc), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x333dc]
    =================================
    0x79: v79(0x2969d202) = CONST 
    0x7e: v7e = EQ v79(0x2969d202), v35
    0x261dc: v261dc(0x333dc) = CONST 
    0x261fc: JUMPI v261dc(0x333dc), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x33ddc]
    =================================
    0x84: v84(0x313ce567) = CONST 
    0x89: v89 = EQ v84(0x313ce567), v35
    0x26bdc: v26bdc(0x33ddc) = CONST 
    0x26bfc: JUMPI v26bdc(0x33ddc), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x347dc]
    =================================
    0x8f: v8f(0x3eaaf86b) = CONST 
    0x94: v94 = EQ v8f(0x3eaaf86b), v35
    0x275dc: v275dc(0x347dc) = CONST 
    0x275fc: JUMPI v275dc(0x347dc), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x351dc]
    =================================
    0x9a: v9a(0x4330301f) = CONST 
    0x9f: v9f = EQ v9a(0x4330301f), v35
    0x27fdc: v27fdc(0x351dc) = CONST 
    0x27ffc: JUMPI v27fdc(0x351dc), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x35bdc]
    =================================
    0xa5: va5(0x70a08231) = CONST 
    0xaa: vaa = EQ va5(0x70a08231), v35
    0x289dc: v289dc(0x35bdc) = CONST 
    0x289fc: JUMPI v289dc(0x35bdc), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x365dc]
    =================================
    0xb0: vb0(0x79ba5097) = CONST 
    0xb5: vb5 = EQ vb0(0x79ba5097), v35
    0x293dc: v293dc(0x365dc) = CONST 
    0x293fc: JUMPI v293dc(0x365dc), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x36fdc]
    =================================
    0xbb: vbb(0x8da5cb5b) = CONST 
    0xc0: vc0 = EQ vbb(0x8da5cb5b), v35
    0x29ddc: v29ddc(0x36fdc) = CONST 
    0x29dfc: JUMPI v29ddc(0x36fdc), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x379dc]
    =================================
    0xc6: vc6(0x95d89b41) = CONST 
    0xcb: vcb = EQ vc6(0x95d89b41), v35
    0x2a7dc: v2a7dc(0x379dc) = CONST 
    0x2a7fc: JUMPI v2a7dc(0x379dc), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x383dc]
    =================================
    0xd1: vd1(0xa9059cbb) = CONST 
    0xd6: vd6 = EQ vd1(0xa9059cbb), v35
    0x2b1dc: v2b1dc(0x383dc) = CONST 
    0x2b1fc: JUMPI v2b1dc(0x383dc), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x38ddc]
    =================================
    0xdc: vdc(0xcae9ca51) = CONST 
    0xe1: ve1 = EQ vdc(0xcae9ca51), v35
    0x2bbdc: v2bbdc(0x38ddc) = CONST 
    0x2bbfc: JUMPI v2bbdc(0x38ddc), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x397dc]
    =================================
    0xe7: ve7(0xd4ee1d90) = CONST 
    0xec: vec = EQ ve7(0xd4ee1d90), v35
    0x2c5dc: v2c5dc(0x397dc) = CONST 
    0x2c5fc: JUMPI v2c5dc(0x397dc), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x3a1dc]
    =================================
    0xf2: vf2(0xdc39d06d) = CONST 
    0xf7: vf7 = EQ vf2(0xdc39d06d), v35
    0x2cfdc: v2cfdc(0x3a1dc) = CONST 
    0x2cffc: JUMPI v2cfdc(0x3a1dc), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x3abdc]
    =================================
    0xfd: vfd(0xdd62ed3e) = CONST 
    0x102: v102 = EQ vfd(0xdd62ed3e), v35
    0x2d9dc: v2d9dc(0x3abdc) = CONST 
    0x2d9fc: JUMPI v2d9dc(0x3abdc), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x3b5dc, 0x2eddc]
    =================================
    0x108: v108(0xf2fde38b) = CONST 
    0x10d: v10d = EQ v108(0xf2fde38b), v35
    0x2e3dc: v2e3dc(0x3b5dc) = CONST 
    0x2e3fc: JUMPI v2e3dc(0x3b5dc), v10d

    Begin block 0x3b5dc
    prev=[0x107], succ=[]
    =================================
    0x3b5fc: v3b5fc(0x804) = CONST 
    0x3b61c: CALLPRIVATE v3b5fc(0x804)

    Begin block 0x2eddc
    prev=[0x0, 0x107], succ=[]
    =================================
    0x2edfc: v2edfc(0x112) = CONST 
    0x2ee1c: CALLPRIVATE v2edfc(0x112)

    Begin block 0x3abdc
    prev=[0xfc], succ=[]
    =================================
    0x3abfc: v3abfc(0x798) = CONST 
    0x3ac1c: CALLPRIVATE v3abfc(0x798)

    Begin block 0x3a1dc
    prev=[0xf1], succ=[]
    =================================
    0x3a1fc: v3a1fc(0x73e) = CONST 
    0x3a21c: CALLPRIVATE v3a1fc(0x73e)

    Begin block 0x397dc
    prev=[0xe6], succ=[]
    =================================
    0x397fc: v397fc(0x6e9) = CONST 
    0x3981c: CALLPRIVATE v397fc(0x6e9)

    Begin block 0x38ddc
    prev=[0xdb], succ=[]
    =================================
    0x38dfc: v38dfc(0x64c) = CONST 
    0x38e1c: CALLPRIVATE v38dfc(0x64c)

    Begin block 0x383dc
    prev=[0xd0], succ=[]
    =================================
    0x383fc: v383fc(0x5f2) = CONST 
    0x3841c: CALLPRIVATE v383fc(0x5f2)

    Begin block 0x379dc
    prev=[0xc5], succ=[]
    =================================
    0x379fc: v379fc(0x564) = CONST 
    0x37a1c: CALLPRIVATE v379fc(0x564)

    Begin block 0x36fdc
    prev=[0xba], succ=[]
    =================================
    0x36ffc: v36ffc(0x50f) = CONST 
    0x3701c: CALLPRIVATE v36ffc(0x50f)

    Begin block 0x365dc
    prev=[0xaf], succ=[]
    =================================
    0x365fc: v365fc(0x4fa) = CONST 
    0x3661c: CALLPRIVATE v365fc(0x4fa)

    Begin block 0x35bdc
    prev=[0xa4], succ=[]
    =================================
    0x35bfc: v35bfc(0x4ad) = CONST 
    0x35c1c: CALLPRIVATE v35bfc(0x4ad)

    Begin block 0x351dc
    prev=[0x99], succ=[]
    =================================
    0x351fc: v351fc(0x484) = CONST 
    0x3521c: CALLPRIVATE v351fc(0x484)

    Begin block 0x347dc
    prev=[0x8e], succ=[]
    =================================
    0x347fc: v347fc(0x45b) = CONST 
    0x3481c: CALLPRIVATE v347fc(0x45b)

    Begin block 0x33ddc
    prev=[0x83], succ=[]
    =================================
    0x33dfc: v33dfc(0x42c) = CONST 
    0x33e1c: CALLPRIVATE v33dfc(0x42c)

    Begin block 0x333dc
    prev=[0x78], succ=[]
    =================================
    0x333fc: v333fc(0x403) = CONST 
    0x3341c: CALLPRIVATE v333fc(0x403)

    Begin block 0x329dc
    prev=[0x6d], succ=[]
    =================================
    0x329fc: v329fc(0x38a) = CONST 
    0x32a1c: CALLPRIVATE v329fc(0x38a)

    Begin block 0x31fdc
    prev=[0x62], succ=[]
    =================================
    0x31ffc: v31ffc(0x361) = CONST 
    0x3201c: CALLPRIVATE v31ffc(0x361)

    Begin block 0x315dc
    prev=[0x57], succ=[]
    =================================
    0x315fc: v315fc(0x338) = CONST 
    0x3161c: CALLPRIVATE v315fc(0x338)

    Begin block 0x30bdc
    prev=[0x4c], succ=[]
    =================================
    0x30bfc: v30bfc(0x2f6) = CONST 
    0x30c1c: CALLPRIVATE v30bfc(0x2f6)

    Begin block 0x301dc
    prev=[0x41], succ=[]
    =================================
    0x301fc: v301fc(0x29c) = CONST 
    0x3021c: CALLPRIVATE v301fc(0x29c)

    Begin block 0x2f7dc
    prev=[0xd], succ=[]
    =================================
    0x2f7fc: v2f7fc(0x20e) = CONST 
    0x2f81c: CALLPRIVATE v2f7fc(0x20e)

}

function fallback()() public {
    Begin block 0x112
    prev=[], succ=[0x124, 0x128]
    =================================
    0x113: v113(0x0) = CONST 
    0x115: v115(0xe8d4a51000) = CONST 
    0x11b: v11b = CALLVALUE 
    0x11c: v11c = LT v11b, v115(0xe8d4a51000)
    0x11d: v11d = ISZERO v11c
    0x11e: v11e = ISZERO v11d
    0x11f: v11f = ISZERO v11e
    0x120: v120(0x128) = CONST 
    0x123: JUMPI v120(0x128), v11f

    Begin block 0x124
    prev=[0x112], succ=[]
    =================================
    0x124: v124(0x0) = CONST 
    0x127: REVERT v124(0x0), v124(0x0)

    Begin block 0x128
    prev=[0x112], succ=[0x13d, 0x141]
    =================================
    0x129: v129(0x6) = CONST 
    0x12b: v12b = SLOAD v129(0x6)
    0x12c: v12c(0x7) = CONST 
    0x12e: v12e = SLOAD v12c(0x7)
    0x12f: v12f = CALLVALUE 
    0x130: v130 = MUL v12f, v12e
    0x131: v131(0x5) = CONST 
    0x133: v133 = SLOAD v131(0x5)
    0x134: v134 = ADD v133, v130
    0x135: v135 = GT v134, v12b
    0x136: v136 = ISZERO v135
    0x137: v137 = ISZERO v136
    0x138: v138 = ISZERO v137
    0x139: v139(0x141) = CONST 
    0x13c: JUMPI v139(0x141), v138

    Begin block 0x13d
    prev=[0x128], succ=[]
    =================================
    0x13d: v13d(0x0) = CONST 
    0x140: REVERT v13d(0x0), v13d(0x0)

    Begin block 0x141
    prev=[0x128], succ=[]
    =================================
    0x142: v142(0x7) = CONST 
    0x144: v144 = SLOAD v142(0x7)
    0x145: v145 = CALLVALUE 
    0x146: v146 = MUL v145, v144
    0x14a: v14a(0x8) = CONST 
    0x14c: v14c(0x0) = CONST 
    0x14e: v14e = CALLER 
    0x14f: v14f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x164: v164 = AND v14f(0xffffffffffffffffffffffffffffffffffffffff), v14e
    0x165: v165(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17a: v17a = AND v165(0xffffffffffffffffffffffffffffffffffffffff), v164
    0x17c: MSTORE v14c(0x0), v17a
    0x17d: v17d(0x20) = CONST 
    0x17f: v17f(0x20) = ADD v17d(0x20), v14c(0x0)
    0x182: MSTORE v17f(0x20), v14a(0x8)
    0x183: v183(0x20) = CONST 
    0x185: v185(0x40) = ADD v183(0x20), v17f(0x20)
    0x186: v186(0x0) = CONST 
    0x188: v188 = SHA3 v186(0x0), v185(0x40)
    0x189: v189(0x0) = CONST 
    0x18d: v18d = SLOAD v188
    0x18e: v18e = ADD v18d, v146
    0x194: SSTORE v188, v18e
    0x197: v197(0x5) = CONST 
    0x199: v199(0x0) = CONST 
    0x19d: v19d = SLOAD v197(0x5)
    0x19e: v19e = ADD v19d, v146
    0x1a4: SSTORE v197(0x5), v19e
    0x1a6: v1a6 = CALLER 
    0x1a7: v1a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bc: v1bc = AND v1a7(0xffffffffffffffffffffffffffffffffffffffff), v1a6
    0x1bd: v1bd(0x0) = CONST 
    0x1bf: v1bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d4: v1d4(0x0) = AND v1bf(0xffffffffffffffffffffffffffffffffffffffff), v1bd(0x0)
    0x1d5: v1d5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1f7: v1f7(0x40) = CONST 
    0x1f9: v1f9 = MLOAD v1f7(0x40)
    0x1fd: MSTORE v1f9, v146
    0x1fe: v1fe(0x20) = CONST 
    0x200: v200 = ADD v1fe(0x20), v1f9
    0x204: v204(0x40) = CONST 
    0x206: v206 = MLOAD v204(0x40)
    0x209: v209 = SUB v200, v206
    0x20b: LOG3 v206, v209, v1d5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1d4(0x0), v1bc
    0x20d: STOP 

}

function name()() public {
    Begin block 0x20e
    prev=[], succ=[0x215, 0x219]
    =================================
    0x20f: v20f = CALLVALUE 
    0x210: v210 = ISZERO v20f
    0x211: v211(0x219) = CONST 
    0x214: JUMPI v211(0x219), v210

    Begin block 0x215
    prev=[0x20e], succ=[]
    =================================
    0x215: v215(0x0) = CONST 
    0x218: REVERT v215(0x0), v215(0x0)

    Begin block 0x219
    prev=[0x20e], succ=[0x221]
    =================================
    0x21a: v21a(0x221) = CONST 
    0x21d: v21d(0x83d) = CONST 
    0x220: v220_0, v220_1 = CALLPRIVATE v21d(0x83d), v21a(0x221)

    Begin block 0x221
    prev=[0x219], succ=[0x246]
    =================================
    0x222: v222(0x40) = CONST 
    0x224: v224 = MLOAD v222(0x40)
    0x227: v227(0x20) = CONST 
    0x229: v229 = ADD v227(0x20), v224
    0x22c: v22c = SUB v229, v224
    0x22e: MSTORE v224, v22c
    0x232: v232 = MLOAD v220_0
    0x234: MSTORE v229, v232
    0x235: v235(0x20) = CONST 
    0x237: v237 = ADD v235(0x20), v229
    0x23b: v23b = MLOAD v220_0
    0x23d: v23d(0x20) = CONST 
    0x23f: v23f = ADD v23d(0x20), v220_0
    0x244: v244(0x0) = CONST 
    0x2c5a: v2c5a(0x246) = CONST 
    0x2c7a: JUMP v2c5a(0x246)

    Begin block 0x246
    prev=[0x221, 0x24f], succ=[0x24f, 0x261]
    =================================
    0x246_0x0: v246_0 = PHI v244(0x0), v25a
    0x249: v249 = LT v246_0, v23b
    0x24a: v24a = ISZERO v249
    0x24b: v24b(0x261) = CONST 
    0x24e: JUMPI v24b(0x261), v24a

    Begin block 0x24f
    prev=[0x246], succ=[0x246]
    =================================
    0x24f_0x0: v24f_0 = PHI v244(0x0), v25a
    0x251: v251 = ADD v23f, v24f_0
    0x252: v252 = MLOAD v251
    0x255: v255 = ADD v237, v24f_0
    0x256: MSTORE v255, v252
    0x257: v257(0x20) = CONST 
    0x25a: v25a = ADD v24f_0, v257(0x20)
    0x25d: v25d(0x246) = CONST 
    0x260: JUMP v25d(0x246)

    Begin block 0x261
    prev=[0x246], succ=[0x275, 0x28e]
    =================================
    0x26a: v26a = ADD v23b, v237
    0x26c: v26c(0x1f) = CONST 
    0x26e: v26e = AND v26c(0x1f), v23b
    0x270: v270 = ISZERO v26e
    0x271: v271(0x28e) = CONST 
    0x274: JUMPI v271(0x28e), v270

    Begin block 0x275
    prev=[0x261], succ=[0x28e]
    =================================
    0x277: v277 = SUB v26a, v26e
    0x279: v279 = MLOAD v277
    0x27a: v27a(0x1) = CONST 
    0x27d: v27d(0x20) = CONST 
    0x27f: v27f = SUB v27d(0x20), v26e
    0x280: v280(0x100) = CONST 
    0x283: v283 = EXP v280(0x100), v27f
    0x284: v284 = SUB v283, v27a(0x1)
    0x285: v285 = NOT v284
    0x286: v286 = AND v285, v279
    0x288: MSTORE v277, v286
    0x289: v289(0x20) = CONST 
    0x28b: v28b = ADD v289(0x20), v277
    0x365a: v365a(0x28e) = CONST 
    0x367a: JUMP v365a(0x28e)

    Begin block 0x28e
    prev=[0x261, 0x275], succ=[]
    =================================
    0x28e_0x1: v28e_1 = PHI v26a, v28b
    0x294: v294(0x40) = CONST 
    0x296: v296 = MLOAD v294(0x40)
    0x299: v299 = SUB v28e_1, v296
    0x29b: RETURN v296, v299

}

function approve(address,uint256)() public {
    Begin block 0x29c
    prev=[], succ=[0x2a3, 0x2a7]
    =================================
    0x29d: v29d = CALLVALUE 
    0x29e: v29e = ISZERO v29d
    0x29f: v29f(0x2a7) = CONST 
    0x2a2: JUMPI v29f(0x2a7), v29e

    Begin block 0x2a3
    prev=[0x29c], succ=[]
    =================================
    0x2a3: v2a3(0x0) = CONST 
    0x2a6: REVERT v2a3(0x0), v2a3(0x0)

    Begin block 0x2a7
    prev=[0x29c], succ=[0x8db]
    =================================
    0x2a8: v2a8(0x2dc) = CONST 
    0x2ab: v2ab(0x4) = CONST 
    0x2af: v2af = CALLDATALOAD v2ab(0x4)
    0x2b0: v2b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c5: v2c5 = AND v2b0(0xffffffffffffffffffffffffffffffffffffffff), v2af
    0x2c7: v2c7(0x20) = CONST 
    0x2c9: v2c9(0x24) = ADD v2c7(0x20), v2ab(0x4)
    0x2ce: v2ce = CALLDATALOAD v2c9(0x24)
    0x2d0: v2d0(0x20) = CONST 
    0x2d2: v2d2(0x44) = ADD v2d0(0x20), v2c9(0x24)
    0x2d8: v2d8(0x8db) = CONST 
    0x2db: JUMP v2d8(0x8db)

    Begin block 0x8db
    prev=[0x2a7], succ=[0x2dc]
    =================================
    0x8dc: v8dc(0x0) = CONST 
    0x8df: v8df(0x9) = CONST 
    0x8e1: v8e1(0x0) = CONST 
    0x8e3: v8e3 = CALLER 
    0x8e4: v8e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8f9: v8f9 = AND v8e4(0xffffffffffffffffffffffffffffffffffffffff), v8e3
    0x8fa: v8fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x90f: v90f = AND v8fa(0xffffffffffffffffffffffffffffffffffffffff), v8f9
    0x911: MSTORE v8e1(0x0), v90f
    0x912: v912(0x20) = CONST 
    0x914: v914(0x20) = ADD v912(0x20), v8e1(0x0)
    0x917: MSTORE v914(0x20), v8df(0x9)
    0x918: v918(0x20) = CONST 
    0x91a: v91a(0x40) = ADD v918(0x20), v914(0x20)
    0x91b: v91b(0x0) = CONST 
    0x91d: v91d = SHA3 v91b(0x0), v91a(0x40)
    0x91e: v91e(0x0) = CONST 
    0x921: v921(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x936: v936 = AND v921(0xffffffffffffffffffffffffffffffffffffffff), v2c5
    0x937: v937(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94c: v94c = AND v937(0xffffffffffffffffffffffffffffffffffffffff), v936
    0x94e: MSTORE v91e(0x0), v94c
    0x94f: v94f(0x20) = CONST 
    0x951: v951(0x20) = ADD v94f(0x20), v91e(0x0)
    0x954: MSTORE v951(0x20), v91d
    0x955: v955(0x20) = CONST 
    0x957: v957(0x40) = ADD v955(0x20), v951(0x20)
    0x958: v958(0x0) = CONST 
    0x95a: v95a = SHA3 v958(0x0), v957(0x40)
    0x95d: SSTORE v95a, v2ce
    0x960: v960(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x975: v975 = AND v960(0xffffffffffffffffffffffffffffffffffffffff), v2c5
    0x976: v976 = CALLER 
    0x977: v977(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x98c: v98c = AND v977(0xffffffffffffffffffffffffffffffffffffffff), v976
    0x98d: v98d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x9af: v9af(0x40) = CONST 
    0x9b1: v9b1 = MLOAD v9af(0x40)
    0x9b5: MSTORE v9b1, v2ce
    0x9b6: v9b6(0x20) = CONST 
    0x9b8: v9b8 = ADD v9b6(0x20), v9b1
    0x9bc: v9bc(0x40) = CONST 
    0x9be: v9be = MLOAD v9bc(0x40)
    0x9c1: v9c1 = SUB v9b8, v9be
    0x9c3: LOG3 v9be, v9c1, v98d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v98c, v975
    0x9c4: v9c4(0x1) = CONST 
    0x9cc: JUMP v2a8(0x2dc)

    Begin block 0x2dc
    prev=[0x8db], succ=[]
    =================================
    0x2dd: v2dd(0x40) = CONST 
    0x2df: v2df = MLOAD v2dd(0x40)
    0x2e2: v2e2 = ISZERO v9c4(0x1)
    0x2e3: v2e3 = ISZERO v2e2
    0x2e4: v2e4 = ISZERO v2e3
    0x2e5: v2e5 = ISZERO v2e4
    0x2e7: MSTORE v2df, v2e5
    0x2e8: v2e8(0x20) = CONST 
    0x2ea: v2ea = ADD v2e8(0x20), v2df
    0x2ee: v2ee(0x40) = CONST 
    0x2f0: v2f0 = MLOAD v2ee(0x40)
    0x2f3: v2f3 = SUB v2ea, v2f0
    0x2f5: RETURN v2f0, v2f3

}

function weiToOwner(address,uint256)() public {
    Begin block 0x2f6
    prev=[], succ=[0x2fd, 0x301]
    =================================
    0x2f7: v2f7 = CALLVALUE 
    0x2f8: v2f8 = ISZERO v2f7
    0x2f9: v2f9(0x301) = CONST 
    0x2fc: JUMPI v2f9(0x301), v2f8

    Begin block 0x2fd
    prev=[0x2f6], succ=[]
    =================================
    0x2fd: v2fd(0x0) = CONST 
    0x300: REVERT v2fd(0x0), v2fd(0x0)

    Begin block 0x301
    prev=[0x2f6], succ=[0x9cd]
    =================================
    0x302: v302(0x336) = CONST 
    0x305: v305(0x4) = CONST 
    0x309: v309 = CALLDATALOAD v305(0x4)
    0x30a: v30a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31f: v31f = AND v30a(0xffffffffffffffffffffffffffffffffffffffff), v309
    0x321: v321(0x20) = CONST 
    0x323: v323(0x24) = ADD v321(0x20), v305(0x4)
    0x328: v328 = CALLDATALOAD v323(0x24)
    0x32a: v32a(0x20) = CONST 
    0x32c: v32c(0x44) = ADD v32a(0x20), v323(0x24)
    0x332: v332(0x9cd) = CONST 
    0x335: JUMP v332(0x9cd)

    Begin block 0x9cd
    prev=[0x301], succ=[0xa24, 0xa28]
    =================================
    0x9ce: v9ce(0x0) = CONST 
    0x9d2: v9d2 = SLOAD v9ce(0x0)
    0x9d4: v9d4(0x100) = CONST 
    0x9d7: v9d7(0x1) = EXP v9d4(0x100), v9ce(0x0)
    0x9d9: v9d9 = DIV v9d2, v9d7(0x1)
    0x9da: v9da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9ef: v9ef = AND v9da(0xffffffffffffffffffffffffffffffffffffffff), v9d9
    0x9f0: v9f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa05: va05 = AND v9f0(0xffffffffffffffffffffffffffffffffffffffff), v9ef
    0xa06: va06 = CALLER 
    0xa07: va07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa1c: va1c = AND va07(0xffffffffffffffffffffffffffffffffffffffff), va06
    0xa1d: va1d = EQ va1c, va05
    0xa1e: va1e = ISZERO va1d
    0xa1f: va1f = ISZERO va1e
    0xa20: va20(0xa28) = CONST 
    0xa23: JUMPI va20(0xa28), va1f

    Begin block 0xa24
    prev=[0x9cd], succ=[]
    =================================
    0xa24: va24(0x0) = CONST 
    0xa27: REVERT va24(0x0), va24(0x0)

    Begin block 0xa28
    prev=[0x9cd], succ=[0xa4a, 0xa4e]
    =================================
    0xa29: va29 = ADDRESS 
    0xa2a: va2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa3f: va3f = AND va2a(0xffffffffffffffffffffffffffffffffffffffff), va29
    0xa40: va40 = BALANCE va3f
    0xa42: va42 = GT v328, va40
    0xa43: va43 = ISZERO va42
    0xa44: va44 = ISZERO va43
    0xa45: va45 = ISZERO va44
    0xa46: va46(0xa4e) = CONST 
    0xa49: JUMPI va46(0xa4e), va45

    Begin block 0xa4a
    prev=[0xa28], succ=[]
    =================================
    0xa4a: va4a(0x0) = CONST 
    0xa4d: REVERT va4a(0x0), va4a(0x0)

    Begin block 0xa4e
    prev=[0xa28], succ=[0xa8a, 0xa8e]
    =================================
    0xa50: va50(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa65: va65 = AND va50(0xffffffffffffffffffffffffffffffffffffffff), v31f
    0xa66: va66(0x8fc) = CONST 
    0xa6c: va6c = ISZERO v328
    0xa6d: va6d = MUL va6c, va66(0x8fc)
    0xa6f: va6f(0x40) = CONST 
    0xa71: va71 = MLOAD va6f(0x40)
    0xa72: va72(0x0) = CONST 
    0xa74: va74(0x40) = CONST 
    0xa76: va76 = MLOAD va74(0x40)
    0xa79: va79 = SUB va71, va76
    0xa7e: va7e = CALL va6d, va65, v328, va76, va79, va76, va72(0x0)
    0xa84: va84 = ISZERO va7e
    0xa85: va85 = ISZERO va84
    0xa86: va86(0xa8e) = CONST 
    0xa89: JUMPI va86(0xa8e), va85

    Begin block 0xa8a
    prev=[0xa4e], succ=[]
    =================================
    0xa8a: va8a(0x0) = CONST 
    0xa8d: REVERT va8a(0x0), va8a(0x0)

    Begin block 0xa8e
    prev=[0xa4e], succ=[0x336]
    =================================
    0xa90: va90(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa5: vaa5 = AND va90(0xffffffffffffffffffffffffffffffffffffffff), v31f
    0xaa6: vaa6(0x333ab570ff10781cd3b343c3c3e9c8c998f3513879b9af6920f8dd1b20620255) = CONST 
    0xac8: vac8(0x40) = CONST 
    0xaca: vaca = MLOAD vac8(0x40)
    0xace: MSTORE vaca, v328
    0xacf: vacf(0x20) = CONST 
    0xad1: vad1 = ADD vacf(0x20), vaca
    0xad5: vad5(0x40) = CONST 
    0xad7: vad7 = MLOAD vad5(0x40)
    0xada: vada = SUB vad1, vad7
    0xadc: LOG2 vad7, vada, vaa6(0x333ab570ff10781cd3b343c3c3e9c8c998f3513879b9af6920f8dd1b20620255), vaa5
    0xadf: JUMP v302(0x336)

    Begin block 0x336
    prev=[0xa8e], succ=[]
    =================================
    0x337: STOP 

}

function totalSupply()() public {
    Begin block 0x338
    prev=[], succ=[0x33f, 0x343]
    =================================
    0x339: v339 = CALLVALUE 
    0x33a: v33a = ISZERO v339
    0x33b: v33b(0x343) = CONST 
    0x33e: JUMPI v33b(0x343), v33a

    Begin block 0x33f
    prev=[0x338], succ=[]
    =================================
    0x33f: v33f(0x0) = CONST 
    0x342: REVERT v33f(0x0), v33f(0x0)

    Begin block 0x343
    prev=[0x338], succ=[0xae0]
    =================================
    0x344: v344(0x34b) = CONST 
    0x347: v347(0xae0) = CONST 
    0x34a: JUMP v347(0xae0)

    Begin block 0xae0
    prev=[0x343], succ=[0x34b]
    =================================
    0xae1: vae1(0x0) = CONST 
    0xae3: vae3(0x5) = CONST 
    0xae5: vae5 = SLOAD vae3(0x5)
    0xae9: JUMP v344(0x34b)

    Begin block 0x34b
    prev=[0xae0], succ=[]
    =================================
    0x34c: v34c(0x40) = CONST 
    0x34e: v34e = MLOAD v34c(0x40)
    0x352: MSTORE v34e, vae5
    0x353: v353(0x20) = CONST 
    0x355: v355 = ADD v353(0x20), v34e
    0x359: v359(0x40) = CONST 
    0x35b: v35b = MLOAD v359(0x40)
    0x35e: v35e = SUB v355, v35b
    0x360: RETURN v35b, v35e

}

function _maxSupply()() public {
    Begin block 0x361
    prev=[], succ=[0x368, 0x36c]
    =================================
    0x362: v362 = CALLVALUE 
    0x363: v363 = ISZERO v362
    0x364: v364(0x36c) = CONST 
    0x367: JUMPI v364(0x36c), v363

    Begin block 0x368
    prev=[0x361], succ=[]
    =================================
    0x368: v368(0x0) = CONST 
    0x36b: REVERT v368(0x0), v368(0x0)

    Begin block 0x36c
    prev=[0x361], succ=[0xaea]
    =================================
    0x36d: v36d(0x374) = CONST 
    0x370: v370(0xaea) = CONST 
    0x373: JUMP v370(0xaea)

    Begin block 0xaea
    prev=[0x36c], succ=[0x374]
    =================================
    0xaeb: vaeb(0x6) = CONST 
    0xaed: vaed = SLOAD vaeb(0x6)
    0xaef: JUMP v36d(0x374)

    Begin block 0x374
    prev=[0xaea], succ=[]
    =================================
    0x375: v375(0x40) = CONST 
    0x377: v377 = MLOAD v375(0x40)
    0x37b: MSTORE v377, vaed
    0x37c: v37c(0x20) = CONST 
    0x37e: v37e = ADD v37c(0x20), v377
    0x382: v382(0x40) = CONST 
    0x384: v384 = MLOAD v382(0x40)
    0x387: v387 = SUB v37e, v384
    0x389: RETURN v384, v387

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x38a
    prev=[], succ=[0x391, 0x395]
    =================================
    0x38b: v38b = CALLVALUE 
    0x38c: v38c = ISZERO v38b
    0x38d: v38d(0x395) = CONST 
    0x390: JUMPI v38d(0x395), v38c

    Begin block 0x391
    prev=[0x38a], succ=[]
    =================================
    0x391: v391(0x0) = CONST 
    0x394: REVERT v391(0x0), v391(0x0)

    Begin block 0x395
    prev=[0x38a], succ=[0xaf0]
    =================================
    0x396: v396(0x3e9) = CONST 
    0x399: v399(0x4) = CONST 
    0x39d: v39d = CALLDATALOAD v399(0x4)
    0x39e: v39e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b3: v3b3 = AND v39e(0xffffffffffffffffffffffffffffffffffffffff), v39d
    0x3b5: v3b5(0x20) = CONST 
    0x3b7: v3b7(0x24) = ADD v3b5(0x20), v399(0x4)
    0x3bc: v3bc = CALLDATALOAD v3b7(0x24)
    0x3bd: v3bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d2: v3d2 = AND v3bd(0xffffffffffffffffffffffffffffffffffffffff), v3bc
    0x3d4: v3d4(0x20) = CONST 
    0x3d6: v3d6(0x44) = ADD v3d4(0x20), v3b7(0x24)
    0x3db: v3db = CALLDATALOAD v3d6(0x44)
    0x3dd: v3dd(0x20) = CONST 
    0x3df: v3df(0x64) = ADD v3dd(0x20), v3d6(0x44)
    0x3e5: v3e5(0xaf0) = CONST 
    0x3e8: JUMP v3e5(0xaf0)

    Begin block 0xaf0
    prev=[0x395], succ=[0xb3b, 0xb3f]
    =================================
    0xaf1: vaf1(0x0) = CONST 
    0xaf4: vaf4(0x8) = CONST 
    0xaf6: vaf6(0x0) = CONST 
    0xaf9: vaf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb0e: vb0e = AND vaf9(0xffffffffffffffffffffffffffffffffffffffff), v3b3
    0xb0f: vb0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb24: vb24 = AND vb0f(0xffffffffffffffffffffffffffffffffffffffff), vb0e
    0xb26: MSTORE vaf6(0x0), vb24
    0xb27: vb27(0x20) = CONST 
    0xb29: vb29(0x20) = ADD vb27(0x20), vaf6(0x0)
    0xb2c: MSTORE vb29(0x20), vaf4(0x8)
    0xb2d: vb2d(0x20) = CONST 
    0xb2f: vb2f(0x40) = ADD vb2d(0x20), vb29(0x20)
    0xb30: vb30(0x0) = CONST 
    0xb32: vb32 = SHA3 vb30(0x0), vb2f(0x40)
    0xb33: vb33 = SLOAD vb32
    0xb34: vb34 = GT vb33, v3db
    0xb35: vb35 = ISZERO vb34
    0xb36: vb36 = ISZERO vb35
    0xb37: vb37(0xb3f) = CONST 
    0xb3a: JUMPI vb37(0xb3f), vb36

    Begin block 0xb3b
    prev=[0xaf0], succ=[]
    =================================
    0xb3b: vb3b(0x0) = CONST 
    0xb3e: REVERT vb3b(0x0), vb3b(0x0)

    Begin block 0xb3f
    prev=[0xaf0], succ=[0x3e9]
    =================================
    0xb41: vb41(0x8) = CONST 
    0xb43: vb43(0x0) = CONST 
    0xb46: vb46(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb5b: vb5b = AND vb46(0xffffffffffffffffffffffffffffffffffffffff), v3b3
    0xb5c: vb5c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb71: vb71 = AND vb5c(0xffffffffffffffffffffffffffffffffffffffff), vb5b
    0xb73: MSTORE vb43(0x0), vb71
    0xb74: vb74(0x20) = CONST 
    0xb76: vb76(0x20) = ADD vb74(0x20), vb43(0x0)
    0xb79: MSTORE vb76(0x20), vb41(0x8)
    0xb7a: vb7a(0x20) = CONST 
    0xb7c: vb7c(0x40) = ADD vb7a(0x20), vb76(0x20)
    0xb7d: vb7d(0x0) = CONST 
    0xb7f: vb7f = SHA3 vb7d(0x0), vb7c(0x40)
    0xb80: vb80(0x0) = CONST 
    0xb84: vb84 = SLOAD vb7f
    0xb85: vb85 = SUB vb84, v3db
    0xb8b: SSTORE vb7f, vb85
    0xb8e: vb8e(0x9) = CONST 
    0xb90: vb90(0x0) = CONST 
    0xb93: vb93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xba8: vba8 = AND vb93(0xffffffffffffffffffffffffffffffffffffffff), v3b3
    0xba9: vba9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbbe: vbbe = AND vba9(0xffffffffffffffffffffffffffffffffffffffff), vba8
    0xbc0: MSTORE vb90(0x0), vbbe
    0xbc1: vbc1(0x20) = CONST 
    0xbc3: vbc3(0x20) = ADD vbc1(0x20), vb90(0x0)
    0xbc6: MSTORE vbc3(0x20), vb8e(0x9)
    0xbc7: vbc7(0x20) = CONST 
    0xbc9: vbc9(0x40) = ADD vbc7(0x20), vbc3(0x20)
    0xbca: vbca(0x0) = CONST 
    0xbcc: vbcc = SHA3 vbca(0x0), vbc9(0x40)
    0xbcd: vbcd(0x0) = CONST 
    0xbcf: vbcf = CALLER 
    0xbd0: vbd0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbe5: vbe5 = AND vbd0(0xffffffffffffffffffffffffffffffffffffffff), vbcf
    0xbe6: vbe6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbfb: vbfb = AND vbe6(0xffffffffffffffffffffffffffffffffffffffff), vbe5
    0xbfd: MSTORE vbcd(0x0), vbfb
    0xbfe: vbfe(0x20) = CONST 
    0xc00: vc00(0x20) = ADD vbfe(0x20), vbcd(0x0)
    0xc03: MSTORE vc00(0x20), vbcc
    0xc04: vc04(0x20) = CONST 
    0xc06: vc06(0x40) = ADD vc04(0x20), vc00(0x20)
    0xc07: vc07(0x0) = CONST 
    0xc09: vc09 = SHA3 vc07(0x0), vc06(0x40)
    0xc0a: vc0a(0x0) = CONST 
    0xc0e: vc0e = SLOAD vc09
    0xc0f: vc0f = SUB vc0e, v3db
    0xc15: SSTORE vc09, vc0f
    0xc18: vc18(0x8) = CONST 
    0xc1a: vc1a(0x0) = CONST 
    0xc1d: vc1d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc32: vc32 = AND vc1d(0xffffffffffffffffffffffffffffffffffffffff), v3d2
    0xc33: vc33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc48: vc48 = AND vc33(0xffffffffffffffffffffffffffffffffffffffff), vc32
    0xc4a: MSTORE vc1a(0x0), vc48
    0xc4b: vc4b(0x20) = CONST 
    0xc4d: vc4d(0x20) = ADD vc4b(0x20), vc1a(0x0)
    0xc50: MSTORE vc4d(0x20), vc18(0x8)
    0xc51: vc51(0x20) = CONST 
    0xc53: vc53(0x40) = ADD vc51(0x20), vc4d(0x20)
    0xc54: vc54(0x0) = CONST 
    0xc56: vc56 = SHA3 vc54(0x0), vc53(0x40)
    0xc57: vc57(0x0) = CONST 
    0xc5b: vc5b = SLOAD vc56
    0xc5c: vc5c = ADD vc5b, v3db
    0xc62: SSTORE vc56, vc5c
    0xc65: vc65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7a: vc7a = AND vc65(0xffffffffffffffffffffffffffffffffffffffff), v3d2
    0xc7c: vc7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc91: vc91 = AND vc7c(0xffffffffffffffffffffffffffffffffffffffff), v3b3
    0xc92: vc92(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xcb4: vcb4(0x40) = CONST 
    0xcb6: vcb6 = MLOAD vcb4(0x40)
    0xcba: MSTORE vcb6, v3db
    0xcbb: vcbb(0x20) = CONST 
    0xcbd: vcbd = ADD vcbb(0x20), vcb6
    0xcc1: vcc1(0x40) = CONST 
    0xcc3: vcc3 = MLOAD vcc1(0x40)
    0xcc6: vcc6 = SUB vcbd, vcc3
    0xcc8: LOG3 vcc3, vcc6, vc92(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vc91, vc7a
    0xcc9: vcc9(0x1) = CONST 
    0xcd2: JUMP v396(0x3e9)

    Begin block 0x3e9
    prev=[0xb3f], succ=[]
    =================================
    0x3ea: v3ea(0x40) = CONST 
    0x3ec: v3ec = MLOAD v3ea(0x40)
    0x3ef: v3ef = ISZERO vcc9(0x1)
    0x3f0: v3f0 = ISZERO v3ef
    0x3f1: v3f1 = ISZERO v3f0
    0x3f2: v3f2 = ISZERO v3f1
    0x3f4: MSTORE v3ec, v3f2
    0x3f5: v3f5(0x20) = CONST 
    0x3f7: v3f7 = ADD v3f5(0x20), v3ec
    0x3fb: v3fb(0x40) = CONST 
    0x3fd: v3fd = MLOAD v3fb(0x40)
    0x400: v400 = SUB v3f7, v3fd
    0x402: RETURN v3fd, v400

}

function weiBalance()() public {
    Begin block 0x403
    prev=[], succ=[0x40a, 0x40e]
    =================================
    0x404: v404 = CALLVALUE 
    0x405: v405 = ISZERO v404
    0x406: v406(0x40e) = CONST 
    0x409: JUMPI v406(0x40e), v405

    Begin block 0x40a
    prev=[0x403], succ=[]
    =================================
    0x40a: v40a(0x0) = CONST 
    0x40d: REVERT v40a(0x0), v40a(0x0)

    Begin block 0x40e
    prev=[0x403], succ=[0xcd3]
    =================================
    0x40f: v40f(0x416) = CONST 
    0x412: v412(0xcd3) = CONST 
    0x415: JUMP v412(0xcd3)

    Begin block 0xcd3
    prev=[0x40e], succ=[0x416]
    =================================
    0xcd4: vcd4(0x0) = CONST 
    0xcd6: vcd6 = ADDRESS 
    0xcd7: vcd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcec: vcec = AND vcd7(0xffffffffffffffffffffffffffffffffffffffff), vcd6
    0xced: vced = BALANCE vcec
    0xcf1: JUMP v40f(0x416)

    Begin block 0x416
    prev=[0xcd3], succ=[]
    =================================
    0x417: v417(0x40) = CONST 
    0x419: v419 = MLOAD v417(0x40)
    0x41d: MSTORE v419, vced
    0x41e: v41e(0x20) = CONST 
    0x420: v420 = ADD v41e(0x20), v419
    0x424: v424(0x40) = CONST 
    0x426: v426 = MLOAD v424(0x40)
    0x429: v429 = SUB v420, v426
    0x42b: RETURN v426, v429

}

function decimals()() public {
    Begin block 0x42c
    prev=[], succ=[0x433, 0x437]
    =================================
    0x42d: v42d = CALLVALUE 
    0x42e: v42e = ISZERO v42d
    0x42f: v42f(0x437) = CONST 
    0x432: JUMPI v42f(0x437), v42e

    Begin block 0x433
    prev=[0x42c], succ=[]
    =================================
    0x433: v433(0x0) = CONST 
    0x436: REVERT v433(0x0), v433(0x0)

    Begin block 0x437
    prev=[0x42c], succ=[0xcf2]
    =================================
    0x438: v438(0x43f) = CONST 
    0x43b: v43b(0xcf2) = CONST 
    0x43e: JUMP v43b(0xcf2)

    Begin block 0xcf2
    prev=[0x437], succ=[0x43f]
    =================================
    0xcf3: vcf3(0x4) = CONST 
    0xcf5: vcf5(0x0) = CONST 
    0xcf8: vcf8 = SLOAD vcf3(0x4)
    0xcfa: vcfa(0x100) = CONST 
    0xcfd: vcfd(0x1) = EXP vcfa(0x100), vcf5(0x0)
    0xcff: vcff = DIV vcf8, vcfd(0x1)
    0xd00: vd00(0xff) = CONST 
    0xd02: vd02 = AND vd00(0xff), vcff
    0xd04: JUMP v438(0x43f)

    Begin block 0x43f
    prev=[0xcf2], succ=[]
    =================================
    0x440: v440(0x40) = CONST 
    0x442: v442 = MLOAD v440(0x40)
    0x445: v445(0xff) = CONST 
    0x447: v447 = AND v445(0xff), vd02
    0x448: v448(0xff) = CONST 
    0x44a: v44a = AND v448(0xff), v447
    0x44c: MSTORE v442, v44a
    0x44d: v44d(0x20) = CONST 
    0x44f: v44f = ADD v44d(0x20), v442
    0x453: v453(0x40) = CONST 
    0x455: v455 = MLOAD v453(0x40)
    0x458: v458 = SUB v44f, v455
    0x45a: RETURN v455, v458

}

function _totalSupply()() public {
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
    prev=[0x45b], succ=[0xd05]
    =================================
    0x467: v467(0x46e) = CONST 
    0x46a: v46a(0xd05) = CONST 
    0x46d: JUMP v46a(0xd05)

    Begin block 0xd05
    prev=[0x466], succ=[0x46e]
    =================================
    0xd06: vd06(0x5) = CONST 
    0xd08: vd08 = SLOAD vd06(0x5)
    0xd0a: JUMP v467(0x46e)

    Begin block 0x46e
    prev=[0xd05], succ=[]
    =================================
    0x46f: v46f(0x40) = CONST 
    0x471: v471 = MLOAD v46f(0x40)
    0x475: MSTORE v471, vd08
    0x476: v476(0x20) = CONST 
    0x478: v478 = ADD v476(0x20), v471
    0x47c: v47c(0x40) = CONST 
    0x47e: v47e = MLOAD v47c(0x40)
    0x481: v481 = SUB v478, v47e
    0x483: RETURN v47e, v481

}

function _ratio()() public {
    Begin block 0x484
    prev=[], succ=[0x48b, 0x48f]
    =================================
    0x485: v485 = CALLVALUE 
    0x486: v486 = ISZERO v485
    0x487: v487(0x48f) = CONST 
    0x48a: JUMPI v487(0x48f), v486

    Begin block 0x48b
    prev=[0x484], succ=[]
    =================================
    0x48b: v48b(0x0) = CONST 
    0x48e: REVERT v48b(0x0), v48b(0x0)

    Begin block 0x48f
    prev=[0x484], succ=[0xd0b]
    =================================
    0x490: v490(0x497) = CONST 
    0x493: v493(0xd0b) = CONST 
    0x496: JUMP v493(0xd0b)

    Begin block 0xd0b
    prev=[0x48f], succ=[0x497]
    =================================
    0xd0c: vd0c(0x7) = CONST 
    0xd0e: vd0e = SLOAD vd0c(0x7)
    0xd10: JUMP v490(0x497)

    Begin block 0x497
    prev=[0xd0b], succ=[]
    =================================
    0x498: v498(0x40) = CONST 
    0x49a: v49a = MLOAD v498(0x40)
    0x49e: MSTORE v49a, vd0e
    0x49f: v49f(0x20) = CONST 
    0x4a1: v4a1 = ADD v49f(0x20), v49a
    0x4a5: v4a5(0x40) = CONST 
    0x4a7: v4a7 = MLOAD v4a5(0x40)
    0x4aa: v4aa = SUB v4a1, v4a7
    0x4ac: RETURN v4a7, v4aa

}

function balanceOf(address)() public {
    Begin block 0x4ad
    prev=[], succ=[0x4b4, 0x4b8]
    =================================
    0x4ae: v4ae = CALLVALUE 
    0x4af: v4af = ISZERO v4ae
    0x4b0: v4b0(0x4b8) = CONST 
    0x4b3: JUMPI v4b0(0x4b8), v4af

    Begin block 0x4b4
    prev=[0x4ad], succ=[]
    =================================
    0x4b4: v4b4(0x0) = CONST 
    0x4b7: REVERT v4b4(0x0), v4b4(0x0)

    Begin block 0x4b8
    prev=[0x4ad], succ=[0xd11]
    =================================
    0x4b9: v4b9(0x4e4) = CONST 
    0x4bc: v4bc(0x4) = CONST 
    0x4c0: v4c0 = CALLDATALOAD v4bc(0x4)
    0x4c1: v4c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4d6: v4d6 = AND v4c1(0xffffffffffffffffffffffffffffffffffffffff), v4c0
    0x4d8: v4d8(0x20) = CONST 
    0x4da: v4da(0x24) = ADD v4d8(0x20), v4bc(0x4)
    0x4e0: v4e0(0xd11) = CONST 
    0x4e3: JUMP v4e0(0xd11)

    Begin block 0xd11
    prev=[0x4b8], succ=[0x4e4]
    =================================
    0xd12: vd12(0x0) = CONST 
    0xd14: vd14(0x8) = CONST 
    0xd16: vd16(0x0) = CONST 
    0xd19: vd19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd2e: vd2e = AND vd19(0xffffffffffffffffffffffffffffffffffffffff), v4d6
    0xd2f: vd2f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd44: vd44 = AND vd2f(0xffffffffffffffffffffffffffffffffffffffff), vd2e
    0xd46: MSTORE vd16(0x0), vd44
    0xd47: vd47(0x20) = CONST 
    0xd49: vd49(0x20) = ADD vd47(0x20), vd16(0x0)
    0xd4c: MSTORE vd49(0x20), vd14(0x8)
    0xd4d: vd4d(0x20) = CONST 
    0xd4f: vd4f(0x40) = ADD vd4d(0x20), vd49(0x20)
    0xd50: vd50(0x0) = CONST 
    0xd52: vd52 = SHA3 vd50(0x0), vd4f(0x40)
    0xd53: vd53 = SLOAD vd52
    0xd59: JUMP v4b9(0x4e4)

    Begin block 0x4e4
    prev=[0xd11], succ=[]
    =================================
    0x4e5: v4e5(0x40) = CONST 
    0x4e7: v4e7 = MLOAD v4e5(0x40)
    0x4eb: MSTORE v4e7, vd53
    0x4ec: v4ec(0x20) = CONST 
    0x4ee: v4ee = ADD v4ec(0x20), v4e7
    0x4f2: v4f2(0x40) = CONST 
    0x4f4: v4f4 = MLOAD v4f2(0x40)
    0x4f7: v4f7 = SUB v4ee, v4f4
    0x4f9: RETURN v4f4, v4f7

}

function acceptOwnership()() public {
    Begin block 0x4fa
    prev=[], succ=[0x501, 0x505]
    =================================
    0x4fb: v4fb = CALLVALUE 
    0x4fc: v4fc = ISZERO v4fb
    0x4fd: v4fd(0x505) = CONST 
    0x500: JUMPI v4fd(0x505), v4fc

    Begin block 0x501
    prev=[0x4fa], succ=[]
    =================================
    0x501: v501(0x0) = CONST 
    0x504: REVERT v501(0x0), v501(0x0)

    Begin block 0x505
    prev=[0x4fa], succ=[0xd5a]
    =================================
    0x506: v506(0x50d) = CONST 
    0x509: v509(0xd5a) = CONST 
    0x50c: JUMP v509(0xd5a)

    Begin block 0xd5a
    prev=[0x505], succ=[0xdb2, 0xdb6]
    =================================
    0xd5b: vd5b(0x1) = CONST 
    0xd5d: vd5d(0x0) = CONST 
    0xd60: vd60 = SLOAD vd5b(0x1)
    0xd62: vd62(0x100) = CONST 
    0xd65: vd65(0x1) = EXP vd62(0x100), vd5d(0x0)
    0xd67: vd67 = DIV vd60, vd65(0x1)
    0xd68: vd68(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd7d: vd7d = AND vd68(0xffffffffffffffffffffffffffffffffffffffff), vd67
    0xd7e: vd7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd93: vd93 = AND vd7e(0xffffffffffffffffffffffffffffffffffffffff), vd7d
    0xd94: vd94 = CALLER 
    0xd95: vd95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdaa: vdaa = AND vd95(0xffffffffffffffffffffffffffffffffffffffff), vd94
    0xdab: vdab = EQ vdaa, vd93
    0xdac: vdac = ISZERO vdab
    0xdad: vdad = ISZERO vdac
    0xdae: vdae(0xdb6) = CONST 
    0xdb1: JUMPI vdae(0xdb6), vdad

    Begin block 0xdb2
    prev=[0xd5a], succ=[]
    =================================
    0xdb2: vdb2(0x0) = CONST 
    0xdb5: REVERT vdb2(0x0), vdb2(0x0)

    Begin block 0xdb6
    prev=[0xd5a], succ=[0x50d]
    =================================
    0xdb7: vdb7(0x1) = CONST 
    0xdb9: vdb9(0x0) = CONST 
    0xdbc: vdbc = SLOAD vdb7(0x1)
    0xdbe: vdbe(0x100) = CONST 
    0xdc1: vdc1(0x1) = EXP vdbe(0x100), vdb9(0x0)
    0xdc3: vdc3 = DIV vdbc, vdc1(0x1)
    0xdc4: vdc4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd9: vdd9 = AND vdc4(0xffffffffffffffffffffffffffffffffffffffff), vdc3
    0xdda: vdda(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdef: vdef = AND vdda(0xffffffffffffffffffffffffffffffffffffffff), vdd9
    0xdf0: vdf0(0x0) = CONST 
    0xdf4: vdf4 = SLOAD vdf0(0x0)
    0xdf6: vdf6(0x100) = CONST 
    0xdf9: vdf9(0x1) = EXP vdf6(0x100), vdf0(0x0)
    0xdfb: vdfb = DIV vdf4, vdf9(0x1)
    0xdfc: vdfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe11: ve11 = AND vdfc(0xffffffffffffffffffffffffffffffffffffffff), vdfb
    0xe12: ve12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe27: ve27 = AND ve12(0xffffffffffffffffffffffffffffffffffffffff), ve11
    0xe28: ve28(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xe49: ve49(0x40) = CONST 
    0xe4b: ve4b = MLOAD ve49(0x40)
    0xe4c: ve4c(0x40) = CONST 
    0xe4e: ve4e = MLOAD ve4c(0x40)
    0xe51: ve51 = SUB ve4b, ve4e
    0xe53: LOG3 ve4e, ve51, ve28(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), ve27, vdef
    0xe54: ve54(0x1) = CONST 
    0xe56: ve56(0x0) = CONST 
    0xe59: ve59 = SLOAD ve54(0x1)
    0xe5b: ve5b(0x100) = CONST 
    0xe5e: ve5e(0x1) = EXP ve5b(0x100), ve56(0x0)
    0xe60: ve60 = DIV ve59, ve5e(0x1)
    0xe61: ve61(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe76: ve76 = AND ve61(0xffffffffffffffffffffffffffffffffffffffff), ve60
    0xe77: ve77(0x0) = CONST 
    0xe7a: ve7a(0x100) = CONST 
    0xe7d: ve7d(0x1) = EXP ve7a(0x100), ve77(0x0)
    0xe7f: ve7f = SLOAD ve77(0x0)
    0xe81: ve81(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe96: ve96(0xffffffffffffffffffffffffffffffffffffffff) = MUL ve81(0xffffffffffffffffffffffffffffffffffffffff), ve7d(0x1)
    0xe97: ve97(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT ve96(0xffffffffffffffffffffffffffffffffffffffff)
    0xe98: ve98 = AND ve97(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), ve7f
    0xe9b: ve9b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb0: veb0 = AND ve9b(0xffffffffffffffffffffffffffffffffffffffff), ve76
    0xeb1: veb1 = MUL veb0, ve7d(0x1)
    0xeb2: veb2 = OR veb1, ve98
    0xeb4: SSTORE ve77(0x0), veb2
    0xeb6: veb6(0x0) = CONST 
    0xeb8: veb8(0x1) = CONST 
    0xeba: veba(0x0) = CONST 
    0xebc: vebc(0x100) = CONST 
    0xebf: vebf(0x1) = EXP vebc(0x100), veba(0x0)
    0xec1: vec1 = SLOAD veb8(0x1)
    0xec3: vec3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed8: ved8(0xffffffffffffffffffffffffffffffffffffffff) = MUL vec3(0xffffffffffffffffffffffffffffffffffffffff), vebf(0x1)
    0xed9: ved9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT ved8(0xffffffffffffffffffffffffffffffffffffffff)
    0xeda: veda = AND ved9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vec1
    0xedd: vedd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef2: vef2(0x0) = AND vedd(0xffffffffffffffffffffffffffffffffffffffff), veb6(0x0)
    0xef3: vef3(0x0) = MUL vef2(0x0), vebf(0x1)
    0xef4: vef4 = OR vef3(0x0), veda
    0xef6: SSTORE veb8(0x1), vef4
    0xef8: JUMP v506(0x50d)

    Begin block 0x50d
    prev=[0xdb6], succ=[]
    =================================
    0x50e: STOP 

}

function owner()() public {
    Begin block 0x50f
    prev=[], succ=[0x516, 0x51a]
    =================================
    0x510: v510 = CALLVALUE 
    0x511: v511 = ISZERO v510
    0x512: v512(0x51a) = CONST 
    0x515: JUMPI v512(0x51a), v511

    Begin block 0x516
    prev=[0x50f], succ=[]
    =================================
    0x516: v516(0x0) = CONST 
    0x519: REVERT v516(0x0), v516(0x0)

    Begin block 0x51a
    prev=[0x50f], succ=[0xef9]
    =================================
    0x51b: v51b(0x522) = CONST 
    0x51e: v51e(0xef9) = CONST 
    0x521: JUMP v51e(0xef9)

    Begin block 0xef9
    prev=[0x51a], succ=[0x522]
    =================================
    0xefa: vefa(0x0) = CONST 
    0xefe: vefe = SLOAD vefa(0x0)
    0xf00: vf00(0x100) = CONST 
    0xf03: vf03(0x1) = EXP vf00(0x100), vefa(0x0)
    0xf05: vf05 = DIV vefe, vf03(0x1)
    0xf06: vf06(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf1b: vf1b = AND vf06(0xffffffffffffffffffffffffffffffffffffffff), vf05
    0xf1d: JUMP v51b(0x522)

    Begin block 0x522
    prev=[0xef9], succ=[]
    =================================
    0x523: v523(0x40) = CONST 
    0x525: v525 = MLOAD v523(0x40)
    0x528: v528(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x53d: v53d = AND v528(0xffffffffffffffffffffffffffffffffffffffff), vf1b
    0x53e: v53e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x553: v553 = AND v53e(0xffffffffffffffffffffffffffffffffffffffff), v53d
    0x555: MSTORE v525, v553
    0x556: v556(0x20) = CONST 
    0x558: v558 = ADD v556(0x20), v525
    0x55c: v55c(0x40) = CONST 
    0x55e: v55e = MLOAD v55c(0x40)
    0x561: v561 = SUB v558, v55e
    0x563: RETURN v55e, v561

}

function symbol()() public {
    Begin block 0x564
    prev=[], succ=[0x56b, 0x56f]
    =================================
    0x565: v565 = CALLVALUE 
    0x566: v566 = ISZERO v565
    0x567: v567(0x56f) = CONST 
    0x56a: JUMPI v567(0x56f), v566

    Begin block 0x56b
    prev=[0x564], succ=[]
    =================================
    0x56b: v56b(0x0) = CONST 
    0x56e: REVERT v56b(0x0), v56b(0x0)

    Begin block 0x56f
    prev=[0x564], succ=[0x577]
    =================================
    0x570: v570(0x577) = CONST 
    0x573: v573(0xf1e) = CONST 
    0x576: v576_0, v576_1 = CALLPRIVATE v573(0xf1e), v570(0x577)

    Begin block 0x577
    prev=[0x56f], succ=[0x59c]
    =================================
    0x578: v578(0x40) = CONST 
    0x57a: v57a = MLOAD v578(0x40)
    0x57d: v57d(0x20) = CONST 
    0x57f: v57f = ADD v57d(0x20), v57a
    0x582: v582 = SUB v57f, v57a
    0x584: MSTORE v57a, v582
    0x588: v588 = MLOAD v576_0
    0x58a: MSTORE v57f, v588
    0x58b: v58b(0x20) = CONST 
    0x58d: v58d = ADD v58b(0x20), v57f
    0x591: v591 = MLOAD v576_0
    0x593: v593(0x20) = CONST 
    0x595: v595 = ADD v593(0x20), v576_0
    0x59a: v59a(0x0) = CONST 
    0x405a: v405a(0x59c) = CONST 
    0x407a: JUMP v405a(0x59c)

    Begin block 0x59c
    prev=[0x577, 0x5a5], succ=[0x5a5, 0x5b7]
    =================================
    0x59c_0x0: v59c_0 = PHI v59a(0x0), v5b0
    0x59f: v59f = LT v59c_0, v591
    0x5a0: v5a0 = ISZERO v59f
    0x5a1: v5a1(0x5b7) = CONST 
    0x5a4: JUMPI v5a1(0x5b7), v5a0

    Begin block 0x5a5
    prev=[0x59c], succ=[0x59c]
    =================================
    0x5a5_0x0: v5a5_0 = PHI v59a(0x0), v5b0
    0x5a7: v5a7 = ADD v595, v5a5_0
    0x5a8: v5a8 = MLOAD v5a7
    0x5ab: v5ab = ADD v58d, v5a5_0
    0x5ac: MSTORE v5ab, v5a8
    0x5ad: v5ad(0x20) = CONST 
    0x5b0: v5b0 = ADD v5a5_0, v5ad(0x20)
    0x5b3: v5b3(0x59c) = CONST 
    0x5b6: JUMP v5b3(0x59c)

    Begin block 0x5b7
    prev=[0x59c], succ=[0x5cb, 0x5e4]
    =================================
    0x5c0: v5c0 = ADD v591, v58d
    0x5c2: v5c2(0x1f) = CONST 
    0x5c4: v5c4 = AND v5c2(0x1f), v591
    0x5c6: v5c6 = ISZERO v5c4
    0x5c7: v5c7(0x5e4) = CONST 
    0x5ca: JUMPI v5c7(0x5e4), v5c6

    Begin block 0x5cb
    prev=[0x5b7], succ=[0x5e4]
    =================================
    0x5cd: v5cd = SUB v5c0, v5c4
    0x5cf: v5cf = MLOAD v5cd
    0x5d0: v5d0(0x1) = CONST 
    0x5d3: v5d3(0x20) = CONST 
    0x5d5: v5d5 = SUB v5d3(0x20), v5c4
    0x5d6: v5d6(0x100) = CONST 
    0x5d9: v5d9 = EXP v5d6(0x100), v5d5
    0x5da: v5da = SUB v5d9, v5d0(0x1)
    0x5db: v5db = NOT v5da
    0x5dc: v5dc = AND v5db, v5cf
    0x5de: MSTORE v5cd, v5dc
    0x5df: v5df(0x20) = CONST 
    0x5e1: v5e1 = ADD v5df(0x20), v5cd
    0x4a5a: v4a5a(0x5e4) = CONST 
    0x4a7a: JUMP v4a5a(0x5e4)

    Begin block 0x5e4
    prev=[0x5b7, 0x5cb], succ=[]
    =================================
    0x5e4_0x1: v5e4_1 = PHI v5c0, v5e1
    0x5ea: v5ea(0x40) = CONST 
    0x5ec: v5ec = MLOAD v5ea(0x40)
    0x5ef: v5ef = SUB v5e4_1, v5ec
    0x5f1: RETURN v5ec, v5ef

}

function transfer(address,uint256)() public {
    Begin block 0x5f2
    prev=[], succ=[0x5f9, 0x5fd]
    =================================
    0x5f3: v5f3 = CALLVALUE 
    0x5f4: v5f4 = ISZERO v5f3
    0x5f5: v5f5(0x5fd) = CONST 
    0x5f8: JUMPI v5f5(0x5fd), v5f4

    Begin block 0x5f9
    prev=[0x5f2], succ=[]
    =================================
    0x5f9: v5f9(0x0) = CONST 
    0x5fc: REVERT v5f9(0x0), v5f9(0x0)

    Begin block 0x5fd
    prev=[0x5f2], succ=[0xfbc]
    =================================
    0x5fe: v5fe(0x632) = CONST 
    0x601: v601(0x4) = CONST 
    0x605: v605 = CALLDATALOAD v601(0x4)
    0x606: v606(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x61b: v61b = AND v606(0xffffffffffffffffffffffffffffffffffffffff), v605
    0x61d: v61d(0x20) = CONST 
    0x61f: v61f(0x24) = ADD v61d(0x20), v601(0x4)
    0x624: v624 = CALLDATALOAD v61f(0x24)
    0x626: v626(0x20) = CONST 
    0x628: v628(0x44) = ADD v626(0x20), v61f(0x24)
    0x62e: v62e(0xfbc) = CONST 
    0x631: JUMP v62e(0xfbc)

    Begin block 0xfbc
    prev=[0x5fd], succ=[0x1008, 0x100c]
    =================================
    0xfbd: vfbd(0x0) = CONST 
    0xfc0: vfc0(0x8) = CONST 
    0xfc2: vfc2(0x0) = CONST 
    0xfc4: vfc4 = CALLER 
    0xfc5: vfc5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfda: vfda = AND vfc5(0xffffffffffffffffffffffffffffffffffffffff), vfc4
    0xfdb: vfdb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff0: vff0 = AND vfdb(0xffffffffffffffffffffffffffffffffffffffff), vfda
    0xff2: MSTORE vfc2(0x0), vff0
    0xff3: vff3(0x20) = CONST 
    0xff5: vff5(0x20) = ADD vff3(0x20), vfc2(0x0)
    0xff8: MSTORE vff5(0x20), vfc0(0x8)
    0xff9: vff9(0x20) = CONST 
    0xffb: vffb(0x40) = ADD vff9(0x20), vff5(0x20)
    0xffc: vffc(0x0) = CONST 
    0xffe: vffe = SHA3 vffc(0x0), vffb(0x40)
    0xfff: vfff = SLOAD vffe
    0x1000: v1000 = LT vfff, v624
    0x1001: v1001 = ISZERO v1000
    0x1002: v1002 = ISZERO v1001
    0x1003: v1003 = ISZERO v1002
    0x1004: v1004(0x100c) = CONST 
    0x1007: JUMPI v1004(0x100c), v1003

    Begin block 0x1008
    prev=[0xfbc], succ=[]
    =================================
    0x1008: v1008(0x0) = CONST 
    0x100b: REVERT v1008(0x0), v1008(0x0)

    Begin block 0x100c
    prev=[0xfbc], succ=[0x632]
    =================================
    0x100e: v100e(0x8) = CONST 
    0x1010: v1010(0x0) = CONST 
    0x1012: v1012 = CALLER 
    0x1013: v1013(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1028: v1028 = AND v1013(0xffffffffffffffffffffffffffffffffffffffff), v1012
    0x1029: v1029(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x103e: v103e = AND v1029(0xffffffffffffffffffffffffffffffffffffffff), v1028
    0x1040: MSTORE v1010(0x0), v103e
    0x1041: v1041(0x20) = CONST 
    0x1043: v1043(0x20) = ADD v1041(0x20), v1010(0x0)
    0x1046: MSTORE v1043(0x20), v100e(0x8)
    0x1047: v1047(0x20) = CONST 
    0x1049: v1049(0x40) = ADD v1047(0x20), v1043(0x20)
    0x104a: v104a(0x0) = CONST 
    0x104c: v104c = SHA3 v104a(0x0), v1049(0x40)
    0x104d: v104d(0x0) = CONST 
    0x1051: v1051 = SLOAD v104c
    0x1052: v1052 = SUB v1051, v624
    0x1058: SSTORE v104c, v1052
    0x105b: v105b(0x8) = CONST 
    0x105d: v105d(0x0) = CONST 
    0x1060: v1060(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1075: v1075 = AND v1060(0xffffffffffffffffffffffffffffffffffffffff), v61b
    0x1076: v1076(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x108b: v108b = AND v1076(0xffffffffffffffffffffffffffffffffffffffff), v1075
    0x108d: MSTORE v105d(0x0), v108b
    0x108e: v108e(0x20) = CONST 
    0x1090: v1090(0x20) = ADD v108e(0x20), v105d(0x0)
    0x1093: MSTORE v1090(0x20), v105b(0x8)
    0x1094: v1094(0x20) = CONST 
    0x1096: v1096(0x40) = ADD v1094(0x20), v1090(0x20)
    0x1097: v1097(0x0) = CONST 
    0x1099: v1099 = SHA3 v1097(0x0), v1096(0x40)
    0x109a: v109a(0x0) = CONST 
    0x109e: v109e = SLOAD v1099
    0x109f: v109f = ADD v109e, v624
    0x10a5: SSTORE v1099, v109f
    0x10a8: v10a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10bd: v10bd = AND v10a8(0xffffffffffffffffffffffffffffffffffffffff), v61b
    0x10be: v10be = CALLER 
    0x10bf: v10bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d4: v10d4 = AND v10bf(0xffffffffffffffffffffffffffffffffffffffff), v10be
    0x10d5: v10d5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x10f7: v10f7(0x40) = CONST 
    0x10f9: v10f9 = MLOAD v10f7(0x40)
    0x10fd: MSTORE v10f9, v624
    0x10fe: v10fe(0x20) = CONST 
    0x1100: v1100 = ADD v10fe(0x20), v10f9
    0x1104: v1104(0x40) = CONST 
    0x1106: v1106 = MLOAD v1104(0x40)
    0x1109: v1109 = SUB v1100, v1106
    0x110b: LOG3 v1106, v1109, v10d5(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v10d4, v10bd
    0x110c: v110c(0x1) = CONST 
    0x1114: JUMP v5fe(0x632)

    Begin block 0x632
    prev=[0x100c], succ=[]
    =================================
    0x633: v633(0x40) = CONST 
    0x635: v635 = MLOAD v633(0x40)
    0x638: v638 = ISZERO v110c(0x1)
    0x639: v639 = ISZERO v638
    0x63a: v63a = ISZERO v639
    0x63b: v63b = ISZERO v63a
    0x63d: MSTORE v635, v63b
    0x63e: v63e(0x20) = CONST 
    0x640: v640 = ADD v63e(0x20), v635
    0x644: v644(0x40) = CONST 
    0x646: v646 = MLOAD v644(0x40)
    0x649: v649 = SUB v640, v646
    0x64b: RETURN v646, v649

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x64c
    prev=[], succ=[0x653, 0x657]
    =================================
    0x64d: v64d = CALLVALUE 
    0x64e: v64e = ISZERO v64d
    0x64f: v64f(0x657) = CONST 
    0x652: JUMPI v64f(0x657), v64e

    Begin block 0x653
    prev=[0x64c], succ=[]
    =================================
    0x653: v653(0x0) = CONST 
    0x656: REVERT v653(0x0), v653(0x0)

    Begin block 0x657
    prev=[0x64c], succ=[0x1115]
    =================================
    0x658: v658(0x6cf) = CONST 
    0x65b: v65b(0x4) = CONST 
    0x65f: v65f = CALLDATALOAD v65b(0x4)
    0x660: v660(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x675: v675 = AND v660(0xffffffffffffffffffffffffffffffffffffffff), v65f
    0x677: v677(0x20) = CONST 
    0x679: v679(0x24) = ADD v677(0x20), v65b(0x4)
    0x67e: v67e = CALLDATALOAD v679(0x24)
    0x680: v680(0x20) = CONST 
    0x682: v682(0x44) = ADD v680(0x20), v679(0x24)
    0x687: v687 = CALLDATALOAD v682(0x44)
    0x689: v689(0x20) = CONST 
    0x68b: v68b(0x64) = ADD v689(0x20), v682(0x44)
    0x68e: v68e = ADD v65b(0x4), v687
    0x690: v690 = CALLDATALOAD v68e
    0x692: v692(0x20) = CONST 
    0x694: v694 = ADD v692(0x20), v68e
    0x698: v698(0x1f) = CONST 
    0x69a: v69a = ADD v698(0x1f), v690
    0x69b: v69b(0x20) = CONST 
    0x69f: v69f = DIV v69a, v69b(0x20)
    0x6a0: v6a0 = MUL v69f, v69b(0x20)
    0x6a1: v6a1(0x20) = CONST 
    0x6a3: v6a3 = ADD v6a1(0x20), v6a0
    0x6a4: v6a4(0x40) = CONST 
    0x6a6: v6a6 = MLOAD v6a4(0x40)
    0x6a9: v6a9 = ADD v6a6, v6a3
    0x6aa: v6aa(0x40) = CONST 
    0x6ac: MSTORE v6aa(0x40), v6a9
    0x6b4: MSTORE v6a6, v690
    0x6b5: v6b5(0x20) = CONST 
    0x6b7: v6b7 = ADD v6b5(0x20), v6a6
    0x6bd: CALLDATACOPY v6b7, v694, v690
    0x6bf: v6bf = ADD v6b7, v690
    0x6cb: v6cb(0x1115) = CONST 
    0x6ce: JUMP v6cb(0x1115)

    Begin block 0x1115
    prev=[0x657], succ=[0x12d7]
    =================================
    0x1116: v1116(0x0) = CONST 
    0x1119: v1119(0x9) = CONST 
    0x111b: v111b(0x0) = CONST 
    0x111d: v111d = CALLER 
    0x111e: v111e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1133: v1133 = AND v111e(0xffffffffffffffffffffffffffffffffffffffff), v111d
    0x1134: v1134(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1149: v1149 = AND v1134(0xffffffffffffffffffffffffffffffffffffffff), v1133
    0x114b: MSTORE v111b(0x0), v1149
    0x114c: v114c(0x20) = CONST 
    0x114e: v114e(0x20) = ADD v114c(0x20), v111b(0x0)
    0x1151: MSTORE v114e(0x20), v1119(0x9)
    0x1152: v1152(0x20) = CONST 
    0x1154: v1154(0x40) = ADD v1152(0x20), v114e(0x20)
    0x1155: v1155(0x0) = CONST 
    0x1157: v1157 = SHA3 v1155(0x0), v1154(0x40)
    0x1158: v1158(0x0) = CONST 
    0x115b: v115b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1170: v1170 = AND v115b(0xffffffffffffffffffffffffffffffffffffffff), v675
    0x1171: v1171(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1186: v1186 = AND v1171(0xffffffffffffffffffffffffffffffffffffffff), v1170
    0x1188: MSTORE v1158(0x0), v1186
    0x1189: v1189(0x20) = CONST 
    0x118b: v118b(0x20) = ADD v1189(0x20), v1158(0x0)
    0x118e: MSTORE v118b(0x20), v1157
    0x118f: v118f(0x20) = CONST 
    0x1191: v1191(0x40) = ADD v118f(0x20), v118b(0x20)
    0x1192: v1192(0x0) = CONST 
    0x1194: v1194 = SHA3 v1192(0x0), v1191(0x40)
    0x1197: SSTORE v1194, v67e
    0x119a: v119a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11af: v11af = AND v119a(0xffffffffffffffffffffffffffffffffffffffff), v675
    0x11b0: v11b0 = CALLER 
    0x11b1: v11b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c6: v11c6 = AND v11b1(0xffffffffffffffffffffffffffffffffffffffff), v11b0
    0x11c7: v11c7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x11e9: v11e9(0x40) = CONST 
    0x11eb: v11eb = MLOAD v11e9(0x40)
    0x11ef: MSTORE v11eb, v67e
    0x11f0: v11f0(0x20) = CONST 
    0x11f2: v11f2 = ADD v11f0(0x20), v11eb
    0x11f6: v11f6(0x40) = CONST 
    0x11f8: v11f8 = MLOAD v11f6(0x40)
    0x11fb: v11fb = SUB v11f2, v11f8
    0x11fd: LOG3 v11f8, v11fb, v11c7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v11c6, v11af
    0x11ff: v11ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1214: v1214 = AND v11ff(0xffffffffffffffffffffffffffffffffffffffff), v675
    0x1215: v1215(0x8f4ffcb1) = CONST 
    0x121a: v121a = CALLER 
    0x121c: v121c = ADDRESS 
    0x121e: v121e(0x40) = CONST 
    0x1220: v1220 = MLOAD v121e(0x40)
    0x1222: v1222(0xffffffff) = CONST 
    0x1227: v1227(0x8f4ffcb1) = AND v1222(0xffffffff), v1215(0x8f4ffcb1)
    0x1228: v1228(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1246: v1246(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v1228(0x100000000000000000000000000000000000000000000000000000000), v1227(0x8f4ffcb1)
    0x1248: MSTORE v1220, v1246(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x1249: v1249(0x4) = CONST 
    0x124b: v124b = ADD v1249(0x4), v1220
    0x124e: v124e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1263: v1263 = AND v124e(0xffffffffffffffffffffffffffffffffffffffff), v121a
    0x1264: v1264(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1279: v1279 = AND v1264(0xffffffffffffffffffffffffffffffffffffffff), v1263
    0x127b: MSTORE v124b, v1279
    0x127c: v127c(0x20) = CONST 
    0x127e: v127e = ADD v127c(0x20), v124b
    0x1281: MSTORE v127e, v67e
    0x1282: v1282(0x20) = CONST 
    0x1284: v1284 = ADD v1282(0x20), v127e
    0x1286: v1286(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x129b: v129b = AND v1286(0xffffffffffffffffffffffffffffffffffffffff), v121c
    0x129c: v129c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12b1: v12b1 = AND v129c(0xffffffffffffffffffffffffffffffffffffffff), v129b
    0x12b3: MSTORE v1284, v12b1
    0x12b4: v12b4(0x20) = CONST 
    0x12b6: v12b6 = ADD v12b4(0x20), v1284
    0x12b8: v12b8(0x20) = CONST 
    0x12ba: v12ba = ADD v12b8(0x20), v12b6
    0x12bd: v12bd = SUB v12ba, v124b
    0x12bf: MSTORE v12b6, v12bd
    0x12c3: v12c3 = MLOAD v6a6
    0x12c5: MSTORE v12ba, v12c3
    0x12c6: v12c6(0x20) = CONST 
    0x12c8: v12c8 = ADD v12c6(0x20), v12ba
    0x12cc: v12cc = MLOAD v6a6
    0x12ce: v12ce(0x20) = CONST 
    0x12d0: v12d0 = ADD v12ce(0x20), v6a6
    0x12d5: v12d5(0x0) = CONST 
    0x7c5a: v7c5a(0x12d7) = CONST 
    0x7c7a: JUMP v7c5a(0x12d7)

    Begin block 0x12d7
    prev=[0x1115, 0x12e0], succ=[0x12e0, 0x12f2]
    =================================
    0x12d7_0x0: v12d7_0 = PHI v12d5(0x0), v12eb
    0x12da: v12da = LT v12d7_0, v12cc
    0x12db: v12db = ISZERO v12da
    0x12dc: v12dc(0x12f2) = CONST 
    0x12df: JUMPI v12dc(0x12f2), v12db

    Begin block 0x12e0
    prev=[0x12d7], succ=[0x12d7]
    =================================
    0x12e0_0x0: v12e0_0 = PHI v12d5(0x0), v12eb
    0x12e2: v12e2 = ADD v12d0, v12e0_0
    0x12e3: v12e3 = MLOAD v12e2
    0x12e6: v12e6 = ADD v12c8, v12e0_0
    0x12e7: MSTORE v12e6, v12e3
    0x12e8: v12e8(0x20) = CONST 
    0x12eb: v12eb = ADD v12e0_0, v12e8(0x20)
    0x12ee: v12ee(0x12d7) = CONST 
    0x12f1: JUMP v12ee(0x12d7)

    Begin block 0x12f2
    prev=[0x12d7], succ=[0x1306, 0x131f]
    =================================
    0x12fb: v12fb = ADD v12cc, v12c8
    0x12fd: v12fd(0x1f) = CONST 
    0x12ff: v12ff = AND v12fd(0x1f), v12cc
    0x1301: v1301 = ISZERO v12ff
    0x1302: v1302(0x131f) = CONST 
    0x1305: JUMPI v1302(0x131f), v1301

    Begin block 0x1306
    prev=[0x12f2], succ=[0x131f]
    =================================
    0x1308: v1308 = SUB v12fb, v12ff
    0x130a: v130a = MLOAD v1308
    0x130b: v130b(0x1) = CONST 
    0x130e: v130e(0x20) = CONST 
    0x1310: v1310 = SUB v130e(0x20), v12ff
    0x1311: v1311(0x100) = CONST 
    0x1314: v1314 = EXP v1311(0x100), v1310
    0x1315: v1315 = SUB v1314, v130b(0x1)
    0x1316: v1316 = NOT v1315
    0x1317: v1317 = AND v1316, v130a
    0x1319: MSTORE v1308, v1317
    0x131a: v131a(0x20) = CONST 
    0x131c: v131c = ADD v131a(0x20), v1308
    0x865a: v865a(0x131f) = CONST 
    0x867a: JUMP v865a(0x131f)

    Begin block 0x131f
    prev=[0x12f2, 0x1306], succ=[0x133c, 0x1340]
    =================================
    0x131f_0x1: v131f_1 = PHI v12fb, v131c
    0x1328: v1328(0x0) = CONST 
    0x132a: v132a(0x40) = CONST 
    0x132c: v132c = MLOAD v132a(0x40)
    0x132f: v132f = SUB v131f_1, v132c
    0x1331: v1331(0x0) = CONST 
    0x1335: v1335 = EXTCODESIZE v1214
    0x1336: v1336 = ISZERO v1335
    0x1337: v1337 = ISZERO v1336
    0x1338: v1338(0x1340) = CONST 
    0x133b: JUMPI v1338(0x1340), v1337

    Begin block 0x133c
    prev=[0x131f], succ=[]
    =================================
    0x133c: v133c(0x0) = CONST 
    0x133f: REVERT v133c(0x0), v133c(0x0)

    Begin block 0x1340
    prev=[0x131f], succ=[0x134d, 0x1351]
    =================================
    0x1341: v1341(0x2c6) = CONST 
    0x1344: v1344 = GAS 
    0x1345: v1345 = SUB v1344, v1341(0x2c6)
    0x1346: v1346 = CALL v1345, v1214, v1331(0x0), v132c, v132f, v132c, v1328(0x0)
    0x1347: v1347 = ISZERO v1346
    0x1348: v1348 = ISZERO v1347
    0x1349: v1349(0x1351) = CONST 
    0x134c: JUMPI v1349(0x1351), v1348

    Begin block 0x134d
    prev=[0x1340], succ=[]
    =================================
    0x134d: v134d(0x0) = CONST 
    0x1350: REVERT v134d(0x0), v134d(0x0)

    Begin block 0x1351
    prev=[0x1340], succ=[0x6cf]
    =================================
    0x1355: v1355(0x1) = CONST 
    0x135e: JUMP v658(0x6cf)

    Begin block 0x6cf
    prev=[0x1351], succ=[]
    =================================
    0x6d0: v6d0(0x40) = CONST 
    0x6d2: v6d2 = MLOAD v6d0(0x40)
    0x6d5: v6d5 = ISZERO v1355(0x1)
    0x6d6: v6d6 = ISZERO v6d5
    0x6d7: v6d7 = ISZERO v6d6
    0x6d8: v6d8 = ISZERO v6d7
    0x6da: MSTORE v6d2, v6d8
    0x6db: v6db(0x20) = CONST 
    0x6dd: v6dd = ADD v6db(0x20), v6d2
    0x6e1: v6e1(0x40) = CONST 
    0x6e3: v6e3 = MLOAD v6e1(0x40)
    0x6e6: v6e6 = SUB v6dd, v6e3
    0x6e8: RETURN v6e3, v6e6

}

function newOwner()() public {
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
    prev=[0x6e9], succ=[0x135f]
    =================================
    0x6f5: v6f5(0x6fc) = CONST 
    0x6f8: v6f8(0x135f) = CONST 
    0x6fb: JUMP v6f8(0x135f)

    Begin block 0x135f
    prev=[0x6f4], succ=[0x6fc]
    =================================
    0x1360: v1360(0x1) = CONST 
    0x1362: v1362(0x0) = CONST 
    0x1365: v1365 = SLOAD v1360(0x1)
    0x1367: v1367(0x100) = CONST 
    0x136a: v136a(0x1) = EXP v1367(0x100), v1362(0x0)
    0x136c: v136c = DIV v1365, v136a(0x1)
    0x136d: v136d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1382: v1382 = AND v136d(0xffffffffffffffffffffffffffffffffffffffff), v136c
    0x1384: JUMP v6f5(0x6fc)

    Begin block 0x6fc
    prev=[0x135f], succ=[]
    =================================
    0x6fd: v6fd(0x40) = CONST 
    0x6ff: v6ff = MLOAD v6fd(0x40)
    0x702: v702(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x717: v717 = AND v702(0xffffffffffffffffffffffffffffffffffffffff), v1382
    0x718: v718(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x72d: v72d = AND v718(0xffffffffffffffffffffffffffffffffffffffff), v717
    0x72f: MSTORE v6ff, v72d
    0x730: v730(0x20) = CONST 
    0x732: v732 = ADD v730(0x20), v6ff
    0x736: v736(0x40) = CONST 
    0x738: v738 = MLOAD v736(0x40)
    0x73b: v73b = SUB v732, v738
    0x73d: RETURN v738, v73b

}

function transferAnyERC20Token(address,uint256)() public {
    Begin block 0x73e
    prev=[], succ=[0x745, 0x749]
    =================================
    0x73f: v73f = CALLVALUE 
    0x740: v740 = ISZERO v73f
    0x741: v741(0x749) = CONST 
    0x744: JUMPI v741(0x749), v740

    Begin block 0x745
    prev=[0x73e], succ=[]
    =================================
    0x745: v745(0x0) = CONST 
    0x748: REVERT v745(0x0), v745(0x0)

    Begin block 0x749
    prev=[0x73e], succ=[0x1385]
    =================================
    0x74a: v74a(0x77e) = CONST 
    0x74d: v74d(0x4) = CONST 
    0x751: v751 = CALLDATALOAD v74d(0x4)
    0x752: v752(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x767: v767 = AND v752(0xffffffffffffffffffffffffffffffffffffffff), v751
    0x769: v769(0x20) = CONST 
    0x76b: v76b(0x24) = ADD v769(0x20), v74d(0x4)
    0x770: v770 = CALLDATALOAD v76b(0x24)
    0x772: v772(0x20) = CONST 
    0x774: v774(0x44) = ADD v772(0x20), v76b(0x24)
    0x77a: v77a(0x1385) = CONST 
    0x77d: JUMP v77a(0x1385)

    Begin block 0x1385
    prev=[0x749], succ=[0x13de, 0x13e2]
    =================================
    0x1386: v1386(0x0) = CONST 
    0x1389: v1389(0x0) = CONST 
    0x138c: v138c = SLOAD v1386(0x0)
    0x138e: v138e(0x100) = CONST 
    0x1391: v1391(0x1) = EXP v138e(0x100), v1389(0x0)
    0x1393: v1393 = DIV v138c, v1391(0x1)
    0x1394: v1394(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13a9: v13a9 = AND v1394(0xffffffffffffffffffffffffffffffffffffffff), v1393
    0x13aa: v13aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13bf: v13bf = AND v13aa(0xffffffffffffffffffffffffffffffffffffffff), v13a9
    0x13c0: v13c0 = CALLER 
    0x13c1: v13c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13d6: v13d6 = AND v13c1(0xffffffffffffffffffffffffffffffffffffffff), v13c0
    0x13d7: v13d7 = EQ v13d6, v13bf
    0x13d8: v13d8 = ISZERO v13d7
    0x13d9: v13d9 = ISZERO v13d8
    0x13da: v13da(0x13e2) = CONST 
    0x13dd: JUMPI v13da(0x13e2), v13d9

    Begin block 0x13de
    prev=[0x1385], succ=[]
    =================================
    0x13de: v13de(0x0) = CONST 
    0x13e1: REVERT v13de(0x0), v13de(0x0)

    Begin block 0x13e2
    prev=[0x1385], succ=[0x14aa, 0x14ae]
    =================================
    0x13e4: v13e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f9: v13f9 = AND v13e4(0xffffffffffffffffffffffffffffffffffffffff), v767
    0x13fa: v13fa(0xa9059cbb) = CONST 
    0x13ff: v13ff(0x0) = CONST 
    0x1403: v1403 = SLOAD v13ff(0x0)
    0x1405: v1405(0x100) = CONST 
    0x1408: v1408(0x1) = EXP v1405(0x100), v13ff(0x0)
    0x140a: v140a = DIV v1403, v1408(0x1)
    0x140b: v140b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1420: v1420 = AND v140b(0xffffffffffffffffffffffffffffffffffffffff), v140a
    0x1422: v1422(0x0) = CONST 
    0x1424: v1424(0x40) = CONST 
    0x1426: v1426 = MLOAD v1424(0x40)
    0x1427: v1427(0x20) = CONST 
    0x1429: v1429 = ADD v1427(0x20), v1426
    0x142a: MSTORE v1429, v1422(0x0)
    0x142b: v142b(0x40) = CONST 
    0x142d: v142d = MLOAD v142b(0x40)
    0x142f: v142f(0xffffffff) = CONST 
    0x1434: v1434(0xa9059cbb) = AND v142f(0xffffffff), v13fa(0xa9059cbb)
    0x1435: v1435(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1453: v1453(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v1435(0x100000000000000000000000000000000000000000000000000000000), v1434(0xa9059cbb)
    0x1455: MSTORE v142d, v1453(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1456: v1456(0x4) = CONST 
    0x1458: v1458 = ADD v1456(0x4), v142d
    0x145b: v145b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1470: v1470 = AND v145b(0xffffffffffffffffffffffffffffffffffffffff), v1420
    0x1471: v1471(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1486: v1486 = AND v1471(0xffffffffffffffffffffffffffffffffffffffff), v1470
    0x1488: MSTORE v1458, v1486
    0x1489: v1489(0x20) = CONST 
    0x148b: v148b = ADD v1489(0x20), v1458
    0x148e: MSTORE v148b, v770
    0x148f: v148f(0x20) = CONST 
    0x1491: v1491 = ADD v148f(0x20), v148b
    0x1496: v1496(0x20) = CONST 
    0x1498: v1498(0x40) = CONST 
    0x149a: v149a = MLOAD v1498(0x40)
    0x149d: v149d = SUB v1491, v149a
    0x149f: v149f(0x0) = CONST 
    0x14a3: v14a3 = EXTCODESIZE v13f9
    0x14a4: v14a4 = ISZERO v14a3
    0x14a5: v14a5 = ISZERO v14a4
    0x14a6: v14a6(0x14ae) = CONST 
    0x14a9: JUMPI v14a6(0x14ae), v14a5

    Begin block 0x14aa
    prev=[0x13e2], succ=[]
    =================================
    0x14aa: v14aa(0x0) = CONST 
    0x14ad: REVERT v14aa(0x0), v14aa(0x0)

    Begin block 0x14ae
    prev=[0x13e2], succ=[0x14bb, 0x14bf]
    =================================
    0x14af: v14af(0x2c6) = CONST 
    0x14b2: v14b2 = GAS 
    0x14b3: v14b3 = SUB v14b2, v14af(0x2c6)
    0x14b4: v14b4 = CALL v14b3, v13f9, v149f(0x0), v149a, v149d, v149a, v1496(0x20)
    0x14b5: v14b5 = ISZERO v14b4
    0x14b6: v14b6 = ISZERO v14b5
    0x14b7: v14b7(0x14bf) = CONST 
    0x14ba: JUMPI v14b7(0x14bf), v14b6

    Begin block 0x14bb
    prev=[0x14ae], succ=[]
    =================================
    0x14bb: v14bb(0x0) = CONST 
    0x14be: REVERT v14bb(0x0), v14bb(0x0)

    Begin block 0x14bf
    prev=[0x14ae], succ=[0x77e]
    =================================
    0x14c3: v14c3(0x40) = CONST 
    0x14c5: v14c5 = MLOAD v14c3(0x40)
    0x14c7: v14c7 = MLOAD v14c5
    0x14d0: JUMP v74a(0x77e)

    Begin block 0x77e
    prev=[0x14bf], succ=[]
    =================================
    0x77f: v77f(0x40) = CONST 
    0x781: v781 = MLOAD v77f(0x40)
    0x784: v784 = ISZERO v14c7
    0x785: v785 = ISZERO v784
    0x786: v786 = ISZERO v785
    0x787: v787 = ISZERO v786
    0x789: MSTORE v781, v787
    0x78a: v78a(0x20) = CONST 
    0x78c: v78c = ADD v78a(0x20), v781
    0x790: v790(0x40) = CONST 
    0x792: v792 = MLOAD v790(0x40)
    0x795: v795 = SUB v78c, v792
    0x797: RETURN v792, v795

}

function allowance(address,address)() public {
    Begin block 0x798
    prev=[], succ=[0x79f, 0x7a3]
    =================================
    0x799: v799 = CALLVALUE 
    0x79a: v79a = ISZERO v799
    0x79b: v79b(0x7a3) = CONST 
    0x79e: JUMPI v79b(0x7a3), v79a

    Begin block 0x79f
    prev=[0x798], succ=[]
    =================================
    0x79f: v79f(0x0) = CONST 
    0x7a2: REVERT v79f(0x0), v79f(0x0)

    Begin block 0x7a3
    prev=[0x798], succ=[0x14d1]
    =================================
    0x7a4: v7a4(0x7ee) = CONST 
    0x7a7: v7a7(0x4) = CONST 
    0x7ab: v7ab = CALLDATALOAD v7a7(0x4)
    0x7ac: v7ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c1: v7c1 = AND v7ac(0xffffffffffffffffffffffffffffffffffffffff), v7ab
    0x7c3: v7c3(0x20) = CONST 
    0x7c5: v7c5(0x24) = ADD v7c3(0x20), v7a7(0x4)
    0x7ca: v7ca = CALLDATALOAD v7c5(0x24)
    0x7cb: v7cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7e0: v7e0 = AND v7cb(0xffffffffffffffffffffffffffffffffffffffff), v7ca
    0x7e2: v7e2(0x20) = CONST 
    0x7e4: v7e4(0x44) = ADD v7e2(0x20), v7c5(0x24)
    0x7ea: v7ea(0x14d1) = CONST 
    0x7ed: JUMP v7ea(0x14d1)

    Begin block 0x14d1
    prev=[0x7a3], succ=[0x7ee]
    =================================
    0x14d2: v14d2(0x0) = CONST 
    0x14d4: v14d4(0x9) = CONST 
    0x14d6: v14d6(0x0) = CONST 
    0x14d9: v14d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ee: v14ee = AND v14d9(0xffffffffffffffffffffffffffffffffffffffff), v7c1
    0x14ef: v14ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1504: v1504 = AND v14ef(0xffffffffffffffffffffffffffffffffffffffff), v14ee
    0x1506: MSTORE v14d6(0x0), v1504
    0x1507: v1507(0x20) = CONST 
    0x1509: v1509(0x20) = ADD v1507(0x20), v14d6(0x0)
    0x150c: MSTORE v1509(0x20), v14d4(0x9)
    0x150d: v150d(0x20) = CONST 
    0x150f: v150f(0x40) = ADD v150d(0x20), v1509(0x20)
    0x1510: v1510(0x0) = CONST 
    0x1512: v1512 = SHA3 v1510(0x0), v150f(0x40)
    0x1513: v1513(0x0) = CONST 
    0x1516: v1516(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x152b: v152b = AND v1516(0xffffffffffffffffffffffffffffffffffffffff), v7e0
    0x152c: v152c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1541: v1541 = AND v152c(0xffffffffffffffffffffffffffffffffffffffff), v152b
    0x1543: MSTORE v1513(0x0), v1541
    0x1544: v1544(0x20) = CONST 
    0x1546: v1546(0x20) = ADD v1544(0x20), v1513(0x0)
    0x1549: MSTORE v1546(0x20), v1512
    0x154a: v154a(0x20) = CONST 
    0x154c: v154c(0x40) = ADD v154a(0x20), v1546(0x20)
    0x154d: v154d(0x0) = CONST 
    0x154f: v154f = SHA3 v154d(0x0), v154c(0x40)
    0x1550: v1550 = SLOAD v154f
    0x1557: JUMP v7a4(0x7ee)

    Begin block 0x7ee
    prev=[0x14d1], succ=[]
    =================================
    0x7ef: v7ef(0x40) = CONST 
    0x7f1: v7f1 = MLOAD v7ef(0x40)
    0x7f5: MSTORE v7f1, v1550
    0x7f6: v7f6(0x20) = CONST 
    0x7f8: v7f8 = ADD v7f6(0x20), v7f1
    0x7fc: v7fc(0x40) = CONST 
    0x7fe: v7fe = MLOAD v7fc(0x40)
    0x801: v801 = SUB v7f8, v7fe
    0x803: RETURN v7fe, v801

}

function transferOwnership(address)() public {
    Begin block 0x804
    prev=[], succ=[0x80b, 0x80f]
    =================================
    0x805: v805 = CALLVALUE 
    0x806: v806 = ISZERO v805
    0x807: v807(0x80f) = CONST 
    0x80a: JUMPI v807(0x80f), v806

    Begin block 0x80b
    prev=[0x804], succ=[]
    =================================
    0x80b: v80b(0x0) = CONST 
    0x80e: REVERT v80b(0x0), v80b(0x0)

    Begin block 0x80f
    prev=[0x804], succ=[0x1558]
    =================================
    0x810: v810(0x83b) = CONST 
    0x813: v813(0x4) = CONST 
    0x817: v817 = CALLDATALOAD v813(0x4)
    0x818: v818(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82d: v82d = AND v818(0xffffffffffffffffffffffffffffffffffffffff), v817
    0x82f: v82f(0x20) = CONST 
    0x831: v831(0x24) = ADD v82f(0x20), v813(0x4)
    0x837: v837(0x1558) = CONST 
    0x83a: JUMP v837(0x1558)

    Begin block 0x1558
    prev=[0x80f], succ=[0x15af, 0x15b3]
    =================================
    0x1559: v1559(0x0) = CONST 
    0x155d: v155d = SLOAD v1559(0x0)
    0x155f: v155f(0x100) = CONST 
    0x1562: v1562(0x1) = EXP v155f(0x100), v1559(0x0)
    0x1564: v1564 = DIV v155d, v1562(0x1)
    0x1565: v1565(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x157a: v157a = AND v1565(0xffffffffffffffffffffffffffffffffffffffff), v1564
    0x157b: v157b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1590: v1590 = AND v157b(0xffffffffffffffffffffffffffffffffffffffff), v157a
    0x1591: v1591 = CALLER 
    0x1592: v1592(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a7: v15a7 = AND v1592(0xffffffffffffffffffffffffffffffffffffffff), v1591
    0x15a8: v15a8 = EQ v15a7, v1590
    0x15a9: v15a9 = ISZERO v15a8
    0x15aa: v15aa = ISZERO v15a9
    0x15ab: v15ab(0x15b3) = CONST 
    0x15ae: JUMPI v15ab(0x15b3), v15aa

    Begin block 0x15af
    prev=[0x1558], succ=[]
    =================================
    0x15af: v15af(0x0) = CONST 
    0x15b2: REVERT v15af(0x0), v15af(0x0)

    Begin block 0x15b3
    prev=[0x1558], succ=[0x83b]
    =================================
    0x15b5: v15b5(0x1) = CONST 
    0x15b7: v15b7(0x0) = CONST 
    0x15b9: v15b9(0x100) = CONST 
    0x15bc: v15bc(0x1) = EXP v15b9(0x100), v15b7(0x0)
    0x15be: v15be = SLOAD v15b5(0x1)
    0x15c0: v15c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15d5: v15d5(0xffffffffffffffffffffffffffffffffffffffff) = MUL v15c0(0xffffffffffffffffffffffffffffffffffffffff), v15bc(0x1)
    0x15d6: v15d6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v15d5(0xffffffffffffffffffffffffffffffffffffffff)
    0x15d7: v15d7 = AND v15d6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v15be
    0x15da: v15da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15ef: v15ef = AND v15da(0xffffffffffffffffffffffffffffffffffffffff), v82d
    0x15f0: v15f0 = MUL v15ef, v15bc(0x1)
    0x15f1: v15f1 = OR v15f0, v15d7
    0x15f3: SSTORE v15b5(0x1), v15f1
    0x15f6: JUMP v810(0x83b)

    Begin block 0x83b
    prev=[0x15b3], succ=[]
    =================================
    0x83c: STOP 

}

function 0x83d(v83darg0) private {
    Begin block 0x83d
    prev=[], succ=[0x88d, 0x10d14]
    =================================
    0x83e: v83e(0x3) = CONST 
    0x841: v841 = SLOAD v83e(0x3)
    0x842: v842(0x1) = CONST 
    0x845: v845(0x1) = CONST 
    0x847: v847 = AND v845(0x1), v841
    0x848: v848 = ISZERO v847
    0x849: v849(0x100) = CONST 
    0x84c: v84c = MUL v849(0x100), v848
    0x84d: v84d = SUB v84c, v842(0x1)
    0x84e: v84e = AND v84d, v841
    0x84f: v84f(0x2) = CONST 
    0x852: v852 = DIV v84e, v84f(0x2)
    0x854: v854(0x1f) = CONST 
    0x856: v856 = ADD v854(0x1f), v852
    0x857: v857(0x20) = CONST 
    0x85b: v85b = DIV v856, v857(0x20)
    0x85c: v85c = MUL v85b, v857(0x20)
    0x85d: v85d(0x20) = CONST 
    0x85f: v85f = ADD v85d(0x20), v85c
    0x860: v860(0x40) = CONST 
    0x862: v862 = MLOAD v860(0x40)
    0x865: v865 = ADD v862, v85f
    0x866: v866(0x40) = CONST 
    0x868: MSTORE v866(0x40), v865
    0x86f: MSTORE v862, v852
    0x870: v870(0x20) = CONST 
    0x872: v872 = ADD v870(0x20), v862
    0x875: v875 = SLOAD v83e(0x3)
    0x876: v876(0x1) = CONST 
    0x879: v879(0x1) = CONST 
    0x87b: v87b = AND v879(0x1), v875
    0x87c: v87c = ISZERO v87b
    0x87d: v87d(0x100) = CONST 
    0x880: v880 = MUL v87d(0x100), v87c
    0x881: v881 = SUB v880, v876(0x1)
    0x882: v882 = AND v881, v875
    0x883: v883(0x2) = CONST 
    0x886: v886 = DIV v882, v883(0x2)
    0x888: v888 = ISZERO v886
    0x889: v889(0x10d14) = CONST 
    0x88c: JUMPI v889(0x10d14), v888

    Begin block 0x88d
    prev=[0x83d], succ=[0x895, 0x8a8]
    =================================
    0x88e: v88e(0x1f) = CONST 
    0x890: v890 = LT v88e(0x1f), v886
    0x891: v891(0x8a8) = CONST 
    0x894: JUMPI v891(0x8a8), v890

    Begin block 0x895
    prev=[0x88d], succ=[0x10d3b]
    =================================
    0x895: v895(0x100) = CONST 
    0x89a: v89a = SLOAD v83e(0x3)
    0x89b: v89b = DIV v89a, v895(0x100)
    0x89c: v89c = MUL v89b, v895(0x100)
    0x89e: MSTORE v872, v89c
    0x8a0: v8a0(0x20) = CONST 
    0x8a2: v8a2 = ADD v8a0(0x20), v872
    0x8a4: v8a4(0x10d3b) = CONST 
    0x8a7: JUMP v8a4(0x10d3b)

    Begin block 0x10d3b
    prev=[0x895], succ=[]
    =================================
    0x10d42: RETURNPRIVATE v83darg0, v862, v83darg0

    Begin block 0x8a8
    prev=[0x88d], succ=[0x8b6]
    =================================
    0x8aa: v8aa = ADD v872, v886
    0x8ad: v8ad(0x0) = CONST 
    0x8af: MSTORE v8ad(0x0), v83e(0x3)
    0x8b0: v8b0(0x20) = CONST 
    0x8b2: v8b2(0x0) = CONST 
    0x8b4: v8b4 = SHA3 v8b2(0x0), v8b0(0x20)
    0x545a: v545a(0x8b6) = CONST 
    0x547a: JUMP v545a(0x8b6)

    Begin block 0x8b6
    prev=[0x8a8, 0x8b6], succ=[0x8b6, 0x8ca]
    =================================
    0x8b6_0x0: v8b6_0 = PHI v872, v8c2
    0x8b6_0x1: v8b6_1 = PHI v8b4, v8be
    0x8b8: v8b8 = SLOAD v8b6_1
    0x8ba: MSTORE v8b6_0, v8b8
    0x8bc: v8bc(0x1) = CONST 
    0x8be: v8be = ADD v8bc(0x1), v8b6_1
    0x8c0: v8c0(0x20) = CONST 
    0x8c2: v8c2 = ADD v8c0(0x20), v8b6_0
    0x8c5: v8c5 = GT v8aa, v8c2
    0x8c6: v8c6(0x8b6) = CONST 
    0x8c9: JUMPI v8c6(0x8b6), v8c5

    Begin block 0x8ca
    prev=[0x8b6], succ=[0x10db0]
    =================================
    0x8cc: v8cc = SUB v8c2, v8aa
    0x8cd: v8cd(0x1f) = CONST 
    0x8cf: v8cf = AND v8cd(0x1f), v8cc
    0x8d1: v8d1 = ADD v8aa, v8cf
    0x5e5a: v5e5a(0x10db0) = CONST 
    0x5e7a: JUMP v5e5a(0x10db0)

    Begin block 0x10db0
    prev=[0x8ca], succ=[]
    =================================
    0x10db7: RETURNPRIVATE v83darg0, v862, v83darg0

    Begin block 0x10d14
    prev=[0x83d], succ=[]
    =================================
    0x10d1b: RETURNPRIVATE v83darg0, v862, v83darg0

}

function 0xf1e(vf1earg0) private {
    Begin block 0xf1e
    prev=[], succ=[0xf6e, 0x10d62]
    =================================
    0xf1f: vf1f(0x2) = CONST 
    0xf22: vf22 = SLOAD vf1f(0x2)
    0xf23: vf23(0x1) = CONST 
    0xf26: vf26(0x1) = CONST 
    0xf28: vf28 = AND vf26(0x1), vf22
    0xf29: vf29 = ISZERO vf28
    0xf2a: vf2a(0x100) = CONST 
    0xf2d: vf2d = MUL vf2a(0x100), vf29
    0xf2e: vf2e = SUB vf2d, vf23(0x1)
    0xf2f: vf2f = AND vf2e, vf22
    0xf30: vf30(0x2) = CONST 
    0xf33: vf33 = DIV vf2f, vf30(0x2)
    0xf35: vf35(0x1f) = CONST 
    0xf37: vf37 = ADD vf35(0x1f), vf33
    0xf38: vf38(0x20) = CONST 
    0xf3c: vf3c = DIV vf37, vf38(0x20)
    0xf3d: vf3d = MUL vf3c, vf38(0x20)
    0xf3e: vf3e(0x20) = CONST 
    0xf40: vf40 = ADD vf3e(0x20), vf3d
    0xf41: vf41(0x40) = CONST 
    0xf43: vf43 = MLOAD vf41(0x40)
    0xf46: vf46 = ADD vf43, vf40
    0xf47: vf47(0x40) = CONST 
    0xf49: MSTORE vf47(0x40), vf46
    0xf50: MSTORE vf43, vf33
    0xf51: vf51(0x20) = CONST 
    0xf53: vf53 = ADD vf51(0x20), vf43
    0xf56: vf56 = SLOAD vf1f(0x2)
    0xf57: vf57(0x1) = CONST 
    0xf5a: vf5a(0x1) = CONST 
    0xf5c: vf5c = AND vf5a(0x1), vf56
    0xf5d: vf5d = ISZERO vf5c
    0xf5e: vf5e(0x100) = CONST 
    0xf61: vf61 = MUL vf5e(0x100), vf5d
    0xf62: vf62 = SUB vf61, vf57(0x1)
    0xf63: vf63 = AND vf62, vf56
    0xf64: vf64(0x2) = CONST 
    0xf67: vf67 = DIV vf63, vf64(0x2)
    0xf69: vf69 = ISZERO vf67
    0xf6a: vf6a(0x10d62) = CONST 
    0xf6d: JUMPI vf6a(0x10d62), vf69

    Begin block 0xf6e
    prev=[0xf1e], succ=[0xf76, 0xf89]
    =================================
    0xf6f: vf6f(0x1f) = CONST 
    0xf71: vf71 = LT vf6f(0x1f), vf67
    0xf72: vf72(0xf89) = CONST 
    0xf75: JUMPI vf72(0xf89), vf71

    Begin block 0xf76
    prev=[0xf6e], succ=[0x10d89]
    =================================
    0xf76: vf76(0x100) = CONST 
    0xf7b: vf7b = SLOAD vf1f(0x2)
    0xf7c: vf7c = DIV vf7b, vf76(0x100)
    0xf7d: vf7d = MUL vf7c, vf76(0x100)
    0xf7f: MSTORE vf53, vf7d
    0xf81: vf81(0x20) = CONST 
    0xf83: vf83 = ADD vf81(0x20), vf53
    0xf85: vf85(0x10d89) = CONST 
    0xf88: JUMP vf85(0x10d89)

    Begin block 0x10d89
    prev=[0xf76], succ=[]
    =================================
    0x10d90: RETURNPRIVATE vf1earg0, vf43, vf1earg0

    Begin block 0xf89
    prev=[0xf6e], succ=[0xf97]
    =================================
    0xf8b: vf8b = ADD vf53, vf67
    0xf8e: vf8e(0x0) = CONST 
    0xf90: MSTORE vf8e(0x0), vf1f(0x2)
    0xf91: vf91(0x20) = CONST 
    0xf93: vf93(0x0) = CONST 
    0xf95: vf95 = SHA3 vf93(0x0), vf91(0x20)
    0x685a: v685a(0xf97) = CONST 
    0x687a: JUMP v685a(0xf97)

    Begin block 0xf97
    prev=[0xf89, 0xf97], succ=[0xf97, 0xfab]
    =================================
    0xf97_0x0: vf97_0 = PHI vf53, vfa3
    0xf97_0x1: vf97_1 = PHI vf95, vf9f
    0xf99: vf99 = SLOAD vf97_1
    0xf9b: MSTORE vf97_0, vf99
    0xf9d: vf9d(0x1) = CONST 
    0xf9f: vf9f = ADD vf9d(0x1), vf97_1
    0xfa1: vfa1(0x20) = CONST 
    0xfa3: vfa3 = ADD vfa1(0x20), vf97_0
    0xfa6: vfa6 = GT vf8b, vfa3
    0xfa7: vfa7(0xf97) = CONST 
    0xfaa: JUMPI vfa7(0xf97), vfa6

    Begin block 0xfab
    prev=[0xf97], succ=[0x10dd7]
    =================================
    0xfad: vfad = SUB vfa3, vf8b
    0xfae: vfae(0x1f) = CONST 
    0xfb0: vfb0 = AND vfae(0x1f), vfad
    0xfb2: vfb2 = ADD vf8b, vfb0
    0x725a: v725a(0x10dd7) = CONST 
    0x727a: JUMP v725a(0x10dd7)

    Begin block 0x10dd7
    prev=[0xfab], succ=[]
    =================================
    0x10dde: RETURNPRIVATE vf1earg0, vf43, vf1earg0

    Begin block 0x10d62
    prev=[0xf1e], succ=[]
    =================================
    0x10d69: RETURNPRIVATE vf1earg0, vf43, vf1earg0

}

