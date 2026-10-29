// ---- Gigahorse recovered facts ----
// Contract: b05_contract_124
// Public functions (31):
//   allowance(address,address)  [0xdd62ed3e]
//   allowed(address,address)  [0x5c658165]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   balances(address)  [0x27e235e3]
//   burn(uint256)  [0x42966c68]
//   burnFrom(address,uint256)  [0x79cc6790]
//   decimals()  [0x313ce567]
//   endDate()  [0xc24a0f8b]
//   extendSaleTime()  [0xe72b6091]
//   extended()  [0x6f3921ee]
//   fallback()  [0x00000000]
//   finalize()  [0x4bb278f3]
//   getRateAt(uint256)  [0xb52e0dc8]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   push(address,uint256)  [0xb753a98c]
//   saleActive()  [0x68428a1b]
//   saleCap()  [0x78fd9ea]
//   startDate()  [0xb97bc86]
//   symbol()  [0x95d89b41]
//   threshold()  [0x42cde4e8]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   transferable()  [0x92ff0d31]
//   wallet()  [0x521eb273]
//   weiRaised()  [0x4042b66f]
//   withdraw()  [0x3ccfd60b]
// Storage (12 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x1_0_0]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xb_0_0]
// Access-guarded functions (3):
//   extendSaleTime() guarded by stor0x4_0_19 [owner/access-guarded]
//   finalize() guarded by stor0x4_0_19 [owner/access-guarded]
//   push(address,uint256) guarded by stor0x4_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x40fa4]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x2d9a4: v2d9a4(0x40fa4) = CONST 
    0x2d9c4: JUMPI v2d9a4(0x40fa4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x419a4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x2e3a4: v2e3a4(0x419a4) = CONST 
    0x2e3c4: JUMPI v2e3a4(0x419a4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x423a4]
    =================================
    0x42: v42(0x78fd9ea) = CONST 
    0x47: v47 = EQ v42(0x78fd9ea), v35
    0x2eda4: v2eda4(0x423a4) = CONST 
    0x2edc4: JUMPI v2eda4(0x423a4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x42da4]
    =================================
    0x4d: v4d(0x95ea7b3) = CONST 
    0x52: v52 = EQ v4d(0x95ea7b3), v35
    0x2f7a4: v2f7a4(0x42da4) = CONST 
    0x2f7c4: JUMPI v2f7a4(0x42da4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x437a4]
    =================================
    0x58: v58(0xb97bc86) = CONST 
    0x5d: v5d = EQ v58(0xb97bc86), v35
    0x301a4: v301a4(0x437a4) = CONST 
    0x301c4: JUMPI v301a4(0x437a4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x441a4]
    =================================
    0x63: v63(0x18160ddd) = CONST 
    0x68: v68 = EQ v63(0x18160ddd), v35
    0x30ba4: v30ba4(0x441a4) = CONST 
    0x30bc4: JUMPI v30ba4(0x441a4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x44ba4]
    =================================
    0x6e: v6e(0x23b872dd) = CONST 
    0x73: v73 = EQ v6e(0x23b872dd), v35
    0x315a4: v315a4(0x44ba4) = CONST 
    0x315c4: JUMPI v315a4(0x44ba4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x455a4]
    =================================
    0x79: v79(0x27e235e3) = CONST 
    0x7e: v7e = EQ v79(0x27e235e3), v35
    0x31fa4: v31fa4(0x455a4) = CONST 
    0x31fc4: JUMPI v31fa4(0x455a4), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x45fa4]
    =================================
    0x84: v84(0x313ce567) = CONST 
    0x89: v89 = EQ v84(0x313ce567), v35
    0x329a4: v329a4(0x45fa4) = CONST 
    0x329c4: JUMPI v329a4(0x45fa4), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x469a4]
    =================================
    0x8f: v8f(0x3ccfd60b) = CONST 
    0x94: v94 = EQ v8f(0x3ccfd60b), v35
    0x333a4: v333a4(0x469a4) = CONST 
    0x333c4: JUMPI v333a4(0x469a4), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x473a4]
    =================================
    0x9a: v9a(0x4042b66f) = CONST 
    0x9f: v9f = EQ v9a(0x4042b66f), v35
    0x33da4: v33da4(0x473a4) = CONST 
    0x33dc4: JUMPI v33da4(0x473a4), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x47da4]
    =================================
    0xa5: va5(0x42966c68) = CONST 
    0xaa: vaa = EQ va5(0x42966c68), v35
    0x347a4: v347a4(0x47da4) = CONST 
    0x347c4: JUMPI v347a4(0x47da4), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x487a4]
    =================================
    0xb0: vb0(0x42cde4e8) = CONST 
    0xb5: vb5 = EQ vb0(0x42cde4e8), v35
    0x351a4: v351a4(0x487a4) = CONST 
    0x351c4: JUMPI v351a4(0x487a4), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x491a4]
    =================================
    0xbb: vbb(0x4bb278f3) = CONST 
    0xc0: vc0 = EQ vbb(0x4bb278f3), v35
    0x35ba4: v35ba4(0x491a4) = CONST 
    0x35bc4: JUMPI v35ba4(0x491a4), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x49ba4]
    =================================
    0xc6: vc6(0x521eb273) = CONST 
    0xcb: vcb = EQ vc6(0x521eb273), v35
    0x365a4: v365a4(0x49ba4) = CONST 
    0x365c4: JUMPI v365a4(0x49ba4), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x4a5a4]
    =================================
    0xd1: vd1(0x5c658165) = CONST 
    0xd6: vd6 = EQ vd1(0x5c658165), v35
    0x36fa4: v36fa4(0x4a5a4) = CONST 
    0x36fc4: JUMPI v36fa4(0x4a5a4), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x4afa4]
    =================================
    0xdc: vdc(0x68428a1b) = CONST 
    0xe1: ve1 = EQ vdc(0x68428a1b), v35
    0x379a4: v379a4(0x4afa4) = CONST 
    0x379c4: JUMPI v379a4(0x4afa4), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x4b9a4]
    =================================
    0xe7: ve7(0x6f3921ee) = CONST 
    0xec: vec = EQ ve7(0x6f3921ee), v35
    0x383a4: v383a4(0x4b9a4) = CONST 
    0x383c4: JUMPI v383a4(0x4b9a4), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x4c3a4]
    =================================
    0xf2: vf2(0x70a08231) = CONST 
    0xf7: vf7 = EQ vf2(0x70a08231), v35
    0x38da4: v38da4(0x4c3a4) = CONST 
    0x38dc4: JUMPI v38da4(0x4c3a4), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x4cda4]
    =================================
    0xfd: vfd(0x79cc6790) = CONST 
    0x102: v102 = EQ vfd(0x79cc6790), v35
    0x397a4: v397a4(0x4cda4) = CONST 
    0x397c4: JUMPI v397a4(0x4cda4), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x4d7a4]
    =================================
    0x108: v108(0x8da5cb5b) = CONST 
    0x10d: v10d = EQ v108(0x8da5cb5b), v35
    0x3a1a4: v3a1a4(0x4d7a4) = CONST 
    0x3a1c4: JUMPI v3a1a4(0x4d7a4), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x4e1a4]
    =================================
    0x113: v113(0x92ff0d31) = CONST 
    0x118: v118 = EQ v113(0x92ff0d31), v35
    0x3aba4: v3aba4(0x4e1a4) = CONST 
    0x3abc4: JUMPI v3aba4(0x4e1a4), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x4eba4]
    =================================
    0x11e: v11e(0x95d89b41) = CONST 
    0x123: v123 = EQ v11e(0x95d89b41), v35
    0x3b5a4: v3b5a4(0x4eba4) = CONST 
    0x3b5c4: JUMPI v3b5a4(0x4eba4), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x4f5a4]
    =================================
    0x129: v129(0xa9059cbb) = CONST 
    0x12e: v12e = EQ v129(0xa9059cbb), v35
    0x3bfa4: v3bfa4(0x4f5a4) = CONST 
    0x3bfc4: JUMPI v3bfa4(0x4f5a4), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x4ffa4]
    =================================
    0x134: v134(0xb52e0dc8) = CONST 
    0x139: v139 = EQ v134(0xb52e0dc8), v35
    0x3c9a4: v3c9a4(0x4ffa4) = CONST 
    0x3c9c4: JUMPI v3c9a4(0x4ffa4), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x509a4]
    =================================
    0x13f: v13f(0xb753a98c) = CONST 
    0x144: v144 = EQ v13f(0xb753a98c), v35
    0x3d3a4: v3d3a4(0x509a4) = CONST 
    0x3d3c4: JUMPI v3d3a4(0x509a4), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0x513a4]
    =================================
    0x14a: v14a(0xc24a0f8b) = CONST 
    0x14f: v14f = EQ v14a(0xc24a0f8b), v35
    0x3dda4: v3dda4(0x513a4) = CONST 
    0x3ddc4: JUMPI v3dda4(0x513a4), v14f

    Begin block 0x154
    prev=[0x149], succ=[0x15f, 0x51da4]
    =================================
    0x155: v155(0xcae9ca51) = CONST 
    0x15a: v15a = EQ v155(0xcae9ca51), v35
    0x3e7a4: v3e7a4(0x51da4) = CONST 
    0x3e7c4: JUMPI v3e7a4(0x51da4), v15a

    Begin block 0x15f
    prev=[0x154], succ=[0x16a, 0x527a4]
    =================================
    0x160: v160(0xdd62ed3e) = CONST 
    0x165: v165 = EQ v160(0xdd62ed3e), v35
    0x3f1a4: v3f1a4(0x527a4) = CONST 
    0x3f1c4: JUMPI v3f1a4(0x527a4), v165

    Begin block 0x16a
    prev=[0x15f], succ=[0x175, 0x531a4]
    =================================
    0x16b: v16b(0xe72b6091) = CONST 
    0x170: v170 = EQ v16b(0xe72b6091), v35
    0x3fba4: v3fba4(0x531a4) = CONST 
    0x3fbc4: JUMPI v3fba4(0x531a4), v170

    Begin block 0x175
    prev=[0x16a], succ=[0x40fa4, 0x53ba4]
    =================================
    0x176: v176(0xf2fde38b) = CONST 
    0x17b: v17b = EQ v176(0xf2fde38b), v35
    0x405a4: v405a4(0x53ba4) = CONST 
    0x405c4: JUMPI v405a4(0x53ba4), v17b

    Begin block 0x40fa4
    prev=[0x0, 0x175], succ=[]
    =================================
    0x40fc4: v40fc4(0x180) = CONST 
    0x40fe4: CALLPRIVATE v40fc4(0x180)

    Begin block 0x53ba4
    prev=[0x175], succ=[]
    =================================
    0x53bc4: v53bc4(0x987) = CONST 
    0x53be4: CALLPRIVATE v53bc4(0x987)

    Begin block 0x531a4
    prev=[0x16a], succ=[]
    =================================
    0x531c4: v531c4(0x972) = CONST 
    0x531e4: CALLPRIVATE v531c4(0x972)

    Begin block 0x527a4
    prev=[0x15f], succ=[]
    =================================
    0x527c4: v527c4(0x906) = CONST 
    0x527e4: CALLPRIVATE v527c4(0x906)

    Begin block 0x51da4
    prev=[0x154], succ=[]
    =================================
    0x51dc4: v51dc4(0x869) = CONST 
    0x51de4: CALLPRIVATE v51dc4(0x869)

    Begin block 0x513a4
    prev=[0x149], succ=[]
    =================================
    0x513c4: v513c4(0x840) = CONST 
    0x513e4: CALLPRIVATE v513c4(0x840)

    Begin block 0x509a4
    prev=[0x13e], succ=[]
    =================================
    0x509c4: v509c4(0x7fe) = CONST 
    0x509e4: CALLPRIVATE v509c4(0x7fe)

    Begin block 0x4ffa4
    prev=[0x133], succ=[]
    =================================
    0x4ffc4: v4ffc4(0x7c7) = CONST 
    0x4ffe4: CALLPRIVATE v4ffc4(0x7c7)

    Begin block 0x4f5a4
    prev=[0x128], succ=[]
    =================================
    0x4f5c4: v4f5c4(0x76d) = CONST 
    0x4f5e4: CALLPRIVATE v4f5c4(0x76d)

    Begin block 0x4eba4
    prev=[0x11d], succ=[]
    =================================
    0x4ebc4: v4ebc4(0x6df) = CONST 
    0x4ebe4: CALLPRIVATE v4ebc4(0x6df)

    Begin block 0x4e1a4
    prev=[0x112], succ=[]
    =================================
    0x4e1c4: v4e1c4(0x6b2) = CONST 
    0x4e1e4: CALLPRIVATE v4e1c4(0x6b2)

    Begin block 0x4d7a4
    prev=[0x107], succ=[]
    =================================
    0x4d7c4: v4d7c4(0x65d) = CONST 
    0x4d7e4: CALLPRIVATE v4d7c4(0x65d)

    Begin block 0x4cda4
    prev=[0xfc], succ=[]
    =================================
    0x4cdc4: v4cdc4(0x603) = CONST 
    0x4cde4: CALLPRIVATE v4cdc4(0x603)

    Begin block 0x4c3a4
    prev=[0xf1], succ=[]
    =================================
    0x4c3c4: v4c3c4(0x5b6) = CONST 
    0x4c3e4: CALLPRIVATE v4c3c4(0x5b6)

    Begin block 0x4b9a4
    prev=[0xe6], succ=[]
    =================================
    0x4b9c4: v4b9c4(0x589) = CONST 
    0x4b9e4: CALLPRIVATE v4b9c4(0x589)

    Begin block 0x4afa4
    prev=[0xdb], succ=[]
    =================================
    0x4afc4: v4afc4(0x55c) = CONST 
    0x4afe4: CALLPRIVATE v4afc4(0x55c)

    Begin block 0x4a5a4
    prev=[0xd0], succ=[]
    =================================
    0x4a5c4: v4a5c4(0x4f0) = CONST 
    0x4a5e4: CALLPRIVATE v4a5c4(0x4f0)

    Begin block 0x49ba4
    prev=[0xc5], succ=[]
    =================================
    0x49bc4: v49bc4(0x49b) = CONST 
    0x49be4: CALLPRIVATE v49bc4(0x49b)

    Begin block 0x491a4
    prev=[0xba], succ=[]
    =================================
    0x491c4: v491c4(0x486) = CONST 
    0x491e4: CALLPRIVATE v491c4(0x486)

    Begin block 0x487a4
    prev=[0xaf], succ=[]
    =================================
    0x487c4: v487c4(0x45d) = CONST 
    0x487e4: CALLPRIVATE v487c4(0x45d)

    Begin block 0x47da4
    prev=[0xa4], succ=[]
    =================================
    0x47dc4: v47dc4(0x422) = CONST 
    0x47de4: CALLPRIVATE v47dc4(0x422)

    Begin block 0x473a4
    prev=[0x99], succ=[]
    =================================
    0x473c4: v473c4(0x3f9) = CONST 
    0x473e4: CALLPRIVATE v473c4(0x3f9)

    Begin block 0x469a4
    prev=[0x8e], succ=[]
    =================================
    0x469c4: v469c4(0x3e4) = CONST 
    0x469e4: CALLPRIVATE v469c4(0x3e4)

    Begin block 0x45fa4
    prev=[0x83], succ=[]
    =================================
    0x45fc4: v45fc4(0x3b5) = CONST 
    0x45fe4: CALLPRIVATE v45fc4(0x3b5)

    Begin block 0x455a4
    prev=[0x78], succ=[]
    =================================
    0x455c4: v455c4(0x368) = CONST 
    0x455e4: CALLPRIVATE v455c4(0x368)

    Begin block 0x44ba4
    prev=[0x6d], succ=[]
    =================================
    0x44bc4: v44bc4(0x2ef) = CONST 
    0x44be4: CALLPRIVATE v44bc4(0x2ef)

    Begin block 0x441a4
    prev=[0x62], succ=[]
    =================================
    0x441c4: v441c4(0x2c6) = CONST 
    0x441e4: CALLPRIVATE v441c4(0x2c6)

    Begin block 0x437a4
    prev=[0x57], succ=[]
    =================================
    0x437c4: v437c4(0x29d) = CONST 
    0x437e4: CALLPRIVATE v437c4(0x29d)

    Begin block 0x42da4
    prev=[0x4c], succ=[]
    =================================
    0x42dc4: v42dc4(0x243) = CONST 
    0x42de4: CALLPRIVATE v42dc4(0x243)

    Begin block 0x423a4
    prev=[0x41], succ=[]
    =================================
    0x423c4: v423c4(0x21a) = CONST 
    0x423e4: CALLPRIVATE v423c4(0x21a)

    Begin block 0x419a4
    prev=[0xd], succ=[]
    =================================
    0x419c4: v419c4(0x18c) = CONST 
    0x419e4: CALLPRIVATE v419c4(0x18c)

}

function 0x129e(v129earg0) private {
    Begin block 0x129e
    prev=[], succ=[0x12ad, 0x12b4]
    =================================
    0x129f: v129f(0x0) = CONST 
    0x12a1: v12a1(0x5) = CONST 
    0x12a3: v12a3 = SLOAD v12a1(0x5)
    0x12a4: v12a4 = TIMESTAMP 
    0x12a5: v12a5 = LT v12a4, v12a3
    0x12a6: v12a6 = ISZERO v12a5
    0x12a8: v12a8 = ISZERO v12a6
    0x12a9: v12a9(0x12b4) = CONST 
    0x12ac: JUMPI v12a9(0x12b4), v12a8

    Begin block 0x12ad
    prev=[0x129e], succ=[0x12b4]
    =================================
    0x12ae: v12ae(0x6) = CONST 
    0x12b0: v12b0 = SLOAD v12ae(0x6)
    0x12b1: v12b1 = TIMESTAMP 
    0x12b2: v12b2 = GT v12b1, v12b0
    0x12b3: v12b3 = ISZERO v12b2
    0x6f9e: v6f9e(0x12b4) = CONST 
    0x6fbe: JUMP v6f9e(0x12b4)

    Begin block 0x12b4
    prev=[0x129e, 0x12ad], succ=[0x12bb, 0x16b9c]
    =================================
    0x12b4_0x0: v12b4_0 = PHI v12a6, v12b3
    0x12b6: v12b6 = ISZERO v12b4_0
    0x12b7: v12b7(0x16b9c) = CONST 
    0x12ba: JUMPI v12b7(0x16b9c), v12b6

    Begin block 0x12bb
    prev=[0x12b4], succ=[0x12c5]
    =================================
    0x12bc: v12bc(0x0) = CONST 
    0x12be: v12be(0x12c5) = CONST 
    0x12c1: v12c1(0x1c99) = CONST 
    0x12c4: v12c4_0 = CALLPRIVATE v12c1(0x1c99), v12be(0x12c5)

    Begin block 0x12c5
    prev=[0x12bb], succ=[0x16c51]
    =================================
    0x12c6: v12c6 = GT v12c4_0, v12bc(0x0)
    0x799e: v799e(0x16c51) = CONST 
    0x79be: JUMP v799e(0x16c51)

    Begin block 0x16c51
    prev=[0x12c5], succ=[]
    =================================
    0x16c55: RETURNPRIVATE v129earg0, v12c6

    Begin block 0x16b9c
    prev=[0x12b4], succ=[]
    =================================
    0x16b9c_0x0: v16b9c_0 = PHI v12a6, v12b3
    0x16ba0: RETURNPRIVATE v129earg0, v16b9c_0

}

function 0x15ca(v15caarg0, v15caarg1) private {
    Begin block 0x15ca
    prev=[], succ=[0x15d7, 0x15df]
    =================================
    0x15cb: v15cb(0x0) = CONST 
    0x15cd: v15cd(0x5) = CONST 
    0x15cf: v15cf = SLOAD v15cd(0x5)
    0x15d1: v15d1 = LT v15caarg0, v15cf
    0x15d2: v15d2 = ISZERO v15d1
    0x15d3: v15d3(0x15df) = CONST 
    0x15d6: JUMPI v15d3(0x15df), v15d2

    Begin block 0x15d7
    prev=[0x15ca], succ=[0x16bc0]
    =================================
    0x15d7: v15d7(0x0) = CONST 
    0x15db: v15db(0x16bc0) = CONST 
    0x15de: JUMP v15db(0x16bc0)

    Begin block 0x16bc0
    prev=[0x15d7], succ=[]
    =================================
    0x16bc4: RETURNPRIVATE v15caarg1, v15d7(0x0)

    Begin block 0x15df
    prev=[0x15ca], succ=[0x15ef, 0x15f8]
    =================================
    0x15e0: v15e0(0x13c680) = CONST 
    0x15e4: v15e4(0x5) = CONST 
    0x15e6: v15e6 = SLOAD v15e4(0x5)
    0x15e7: v15e7 = ADD v15e6, v15e0(0x13c680)
    0x15e9: v15e9 = LT v15caarg0, v15e7
    0x15ea: v15ea = ISZERO v15e9
    0x15eb: v15eb(0x15f8) = CONST 
    0x15ee: JUMPI v15eb(0x15f8), v15ea

    Begin block 0x15ef
    prev=[0x15df], succ=[0x16be4]
    =================================
    0x15ef: v15ef(0x2904) = CONST 
    0x15f4: v15f4(0x16be4) = CONST 
    0x15f7: JUMP v15f4(0x16be4)

    Begin block 0x16be4
    prev=[0x15ef], succ=[]
    =================================
    0x16be8: RETURNPRIVATE v15caarg1, v15ef(0x2904)

    Begin block 0x15f8
    prev=[0x15df], succ=[0x16c75]
    =================================
    0x15f9: v15f9(0x2710) = CONST 
    0x839e: v839e(0x16c75) = CONST 
    0x83be: JUMP v839e(0x16c75)

    Begin block 0x16c75
    prev=[0x15f8], succ=[]
    =================================
    0x16c79: RETURNPRIVATE v15caarg1, v15f9(0x2710)

}

function fallback()() public {
    Begin block 0x180
    prev=[], succ=[0x9c0]
    =================================
    0x181: v181(0x18a) = CONST 
    0x184: v184 = CALLER 
    0x185: v185 = CALLVALUE 
    0x186: v186(0x9c0) = CONST 
    0x189: JUMP v186(0x9c0)

    Begin block 0x9c0
    prev=[0x180], succ=[0x9ce]
    =================================
    0x9c1: v9c1(0x0) = CONST 
    0x9c4: v9c4(0x0) = CONST 
    0x9c7: v9c7(0x9ce) = CONST 
    0x9ca: v9ca(0x129e) = CONST 
    0x9cd: v9cd_0 = CALLPRIVATE v9ca(0x129e), v9c7(0x9ce)

    Begin block 0x9ce
    prev=[0x9c0], succ=[0x9d5, 0x9d9]
    =================================
    0x9cf: v9cf = ISZERO v9cd_0
    0x9d0: v9d0 = ISZERO v9cf
    0x9d1: v9d1(0x9d9) = CONST 
    0x9d4: JUMPI v9d1(0x9d9), v9d0

    Begin block 0x9d5
    prev=[0x9ce], succ=[]
    =================================
    0x9d5: v9d5(0x0) = CONST 
    0x9d8: REVERT v9d5(0x0), v9d5(0x0)

    Begin block 0x9d9
    prev=[0x9ce], succ=[0x9f1]
    =================================
    0x9dd: v9dd(0x9f1) = CONST 
    0x9e1: v9e1(0x9) = CONST 
    0x9e3: v9e3 = SLOAD v9e1(0x9)
    0x9e4: v9e4(0x1c48) = CONST 
    0x9ea: v9ea(0xffffffff) = CONST 
    0x9ef: v9ef(0x1c48) = AND v9ea(0xffffffff), v9e4(0x1c48)
    0x9f0: v9f0_0 = CALLPRIVATE v9ef(0x1c48), v185, v9e3, v9dd(0x9f1)

    Begin block 0x9f1
    prev=[0x9d9], succ=[0x9fc]
    =================================
    0x9f4: v9f4(0x9fc) = CONST 
    0x9f7: v9f7 = TIMESTAMP 
    0x9f8: v9f8(0x15ca) = CONST 
    0x9fb: v9fb_0 = CALLPRIVATE v9f8(0x15ca), v9f7, v9f4(0x9fc)

    Begin block 0x9fc
    prev=[0x9f1], succ=[0xa11]
    =================================
    0x9ff: v9ff(0xa11) = CONST 
    0xa04: va04(0x1c66) = CONST 
    0xa0a: va0a(0xffffffff) = CONST 
    0xa0f: va0f(0x1c66) = AND va0a(0xffffffff), va04(0x1c66)
    0xa10: va10_0 = CALLPRIVATE va0f(0x1c66), v9fb_0, v185, v9ff(0xa11)

    Begin block 0xa11
    prev=[0x9fc], succ=[0xa1c]
    =================================
    0xa15: va15(0xa1c) = CONST 
    0xa18: va18(0x1c99) = CONST 
    0xa1b: va1b_0 = CALLPRIVATE va18(0x1c99), va15(0xa1c)

    Begin block 0xa1c
    prev=[0xa11], succ=[0xa25, 0xa29]
    =================================
    0xa1d: va1d = LT va1b_0, va10_0
    0xa1e: va1e = ISZERO va1d
    0xa1f: va1f = ISZERO va1e
    0xa20: va20 = ISZERO va1f
    0xa21: va21(0xa29) = CONST 
    0xa24: JUMPI va21(0xa29), va20

    Begin block 0xa25
    prev=[0xa1c], succ=[]
    =================================
    0xa25: va25(0x0) = CONST 
    0xa28: REVERT va25(0x0), va25(0x0)

    Begin block 0xa29
    prev=[0xa1c], succ=[0xa67]
    =================================
    0xa2a: va2a(0xa67) = CONST 
    0xa2e: va2e(0x2) = CONST 
    0xa30: va30(0x0) = CONST 
    0xa32: va32(0xbeef) = CONST 
    0xa35: va35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa4a: va4a(0xbeef) = AND va35(0xffffffffffffffffffffffffffffffffffffffff), va32(0xbeef)
    0xa4c: MSTORE va30(0x0), va4a(0xbeef)
    0xa4d: va4d(0x20) = CONST 
    0xa4f: va4f(0x20) = ADD va4d(0x20), va30(0x0)
    0xa52: MSTORE va4f(0x20), va2e(0x2)
    0xa53: va53(0x20) = CONST 
    0xa55: va55(0x40) = ADD va53(0x20), va4f(0x20)
    0xa56: va56(0x0) = CONST 
    0xa58: va58 = SHA3 va56(0x0), va55(0x40)
    0xa59: va59 = SLOAD va58
    0xa5a: va5a(0x1ccc) = CONST 
    0xa60: va60(0xffffffff) = CONST 
    0xa65: va65(0x1ccc) = AND va60(0xffffffff), va5a(0x1ccc)
    0xa66: va66_0 = CALLPRIVATE va65(0x1ccc), va10_0, va59, va2a(0xa67)

    Begin block 0xa67
    prev=[0xa29], succ=[0xae8]
    =================================
    0xa68: va68(0x2) = CONST 
    0xa6a: va6a(0x0) = CONST 
    0xa6c: va6c(0xbeef) = CONST 
    0xa6f: va6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa84: va84(0xbeef) = AND va6f(0xffffffffffffffffffffffffffffffffffffffff), va6c(0xbeef)
    0xa86: MSTORE va6a(0x0), va84(0xbeef)
    0xa87: va87(0x20) = CONST 
    0xa89: va89(0x20) = ADD va87(0x20), va6a(0x0)
    0xa8c: MSTORE va89(0x20), va68(0x2)
    0xa8d: va8d(0x20) = CONST 
    0xa8f: va8f(0x40) = ADD va8d(0x20), va89(0x20)
    0xa90: va90(0x0) = CONST 
    0xa92: va92 = SHA3 va90(0x0), va8f(0x40)
    0xa95: SSTORE va92, va66_0
    0xa97: va97(0xae8) = CONST 
    0xa9b: va9b(0x2) = CONST 
    0xa9d: va9d(0x0) = CONST 
    0xaa0: vaa0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xab5: vab5 = AND vaa0(0xffffffffffffffffffffffffffffffffffffffff), v184
    0xab6: vab6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xacb: vacb = AND vab6(0xffffffffffffffffffffffffffffffffffffffff), vab5
    0xacd: MSTORE va9d(0x0), vacb
    0xace: vace(0x20) = CONST 
    0xad0: vad0(0x20) = ADD vace(0x20), va9d(0x0)
    0xad3: MSTORE vad0(0x20), va9b(0x2)
    0xad4: vad4(0x20) = CONST 
    0xad6: vad6(0x40) = ADD vad4(0x20), vad0(0x20)
    0xad7: vad7(0x0) = CONST 
    0xad9: vad9 = SHA3 vad7(0x0), vad6(0x40)
    0xada: vada = SLOAD vad9
    0xadb: vadb(0x1c48) = CONST 
    0xae1: vae1(0xffffffff) = CONST 
    0xae6: vae6(0x1c48) = AND vae1(0xffffffff), vadb(0x1c48)
    0xae7: vae7_0 = CALLPRIVATE vae6(0x1c48), va10_0, vada, va97(0xae8)

    Begin block 0xae8
    prev=[0xa67], succ=[0x18a]
    =================================
    0xae9: vae9(0x2) = CONST 
    0xaeb: vaeb(0x0) = CONST 
    0xaee: vaee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb03: vb03 = AND vaee(0xffffffffffffffffffffffffffffffffffffffff), v184
    0xb04: vb04(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb19: vb19 = AND vb04(0xffffffffffffffffffffffffffffffffffffffff), vb03
    0xb1b: MSTORE vaeb(0x0), vb19
    0xb1c: vb1c(0x20) = CONST 
    0xb1e: vb1e(0x20) = ADD vb1c(0x20), vaeb(0x0)
    0xb21: MSTORE vb1e(0x20), vae9(0x2)
    0xb22: vb22(0x20) = CONST 
    0xb24: vb24(0x40) = ADD vb22(0x20), vb1e(0x20)
    0xb25: vb25(0x0) = CONST 
    0xb27: vb27 = SHA3 vb25(0x0), vb24(0x40)
    0xb2a: SSTORE vb27, vae7_0
    0xb2d: vb2d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb42: vb42 = AND vb2d(0xffffffffffffffffffffffffffffffffffffffff), v184
    0xb43: vb43(0xcd60aa75dea3072fbc07ae6d7d856b5dc5f4eee88854f5b4abf7b680ef8bc50f) = CONST 
    0xb66: vb66(0x40) = CONST 
    0xb68: vb68 = MLOAD vb66(0x40)
    0xb6c: MSTORE vb68, v185
    0xb6d: vb6d(0x20) = CONST 
    0xb6f: vb6f = ADD vb6d(0x20), vb68
    0xb72: MSTORE vb6f, va10_0
    0xb73: vb73(0x20) = CONST 
    0xb75: vb75 = ADD vb73(0x20), vb6f
    0xb7a: vb7a(0x40) = CONST 
    0xb7c: vb7c = MLOAD vb7a(0x40)
    0xb7f: vb7f = SUB vb75, vb7c
    0xb81: LOG2 vb7c, vb7f, vb43(0xcd60aa75dea3072fbc07ae6d7d856b5dc5f4eee88854f5b4abf7b680ef8bc50f), vb42
    0xb83: vb83(0x9) = CONST 
    0xb87: SSTORE vb83(0x9), v9f0_0
    0xb8f: JUMP v181(0x18a)

    Begin block 0x18a
    prev=[0xae8], succ=[]
    =================================
    0x18b: STOP 

}

function 0x1895(v1895arg0, v1895arg1, v1895arg2, v1895arg3) private {
    Begin block 0x1895
    prev=[], succ=[0x18a5]
    =================================
    0x1896: v1896(0x0) = CONST 
    0x189c: v189c(0x18a5) = CONST 
    0x18a1: v18a1(0xbcf) = CONST 
    0x18a4: v18a4_0 = CALLPRIVATE v18a1(0xbcf), v1895arg1, v1895arg2, v189c(0x18a5)

    Begin block 0x18a5
    prev=[0x1895], succ=[0x18ab, 0x1a06]
    =================================
    0x18a6: v18a6 = ISZERO v18a4_0
    0x18a7: v18a7(0x1a06) = CONST 
    0x18aa: JUMPI v18a7(0x1a06), v18a6

    Begin block 0x18ab
    prev=[0x18a5], succ=[0x1984]
    =================================
    0x18ac: v18ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18c1: v18c1 = AND v18ac(0xffffffffffffffffffffffffffffffffffffffff), v1895arg2
    0x18c2: v18c2(0x8f4ffcb1) = CONST 
    0x18c7: v18c7 = CALLER 
    0x18c9: v18c9 = ADDRESS 
    0x18cb: v18cb(0x40) = CONST 
    0x18cd: v18cd = MLOAD v18cb(0x40)
    0x18cf: v18cf(0xffffffff) = CONST 
    0x18d4: v18d4(0x8f4ffcb1) = AND v18cf(0xffffffff), v18c2(0x8f4ffcb1)
    0x18d5: v18d5(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x18f3: v18f3(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v18d5(0x100000000000000000000000000000000000000000000000000000000), v18d4(0x8f4ffcb1)
    0x18f5: MSTORE v18cd, v18f3(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x18f6: v18f6(0x4) = CONST 
    0x18f8: v18f8 = ADD v18f6(0x4), v18cd
    0x18fb: v18fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1910: v1910 = AND v18fb(0xffffffffffffffffffffffffffffffffffffffff), v18c7
    0x1911: v1911(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1926: v1926 = AND v1911(0xffffffffffffffffffffffffffffffffffffffff), v1910
    0x1928: MSTORE v18f8, v1926
    0x1929: v1929(0x20) = CONST 
    0x192b: v192b = ADD v1929(0x20), v18f8
    0x192e: MSTORE v192b, v1895arg1
    0x192f: v192f(0x20) = CONST 
    0x1931: v1931 = ADD v192f(0x20), v192b
    0x1933: v1933(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1948: v1948 = AND v1933(0xffffffffffffffffffffffffffffffffffffffff), v18c9
    0x1949: v1949(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x195e: v195e = AND v1949(0xffffffffffffffffffffffffffffffffffffffff), v1948
    0x1960: MSTORE v1931, v195e
    0x1961: v1961(0x20) = CONST 
    0x1963: v1963 = ADD v1961(0x20), v1931
    0x1965: v1965(0x20) = CONST 
    0x1967: v1967 = ADD v1965(0x20), v1963
    0x196a: v196a = SUB v1967, v18f8
    0x196c: MSTORE v1963, v196a
    0x1970: v1970 = MLOAD v1895arg0
    0x1972: MSTORE v1967, v1970
    0x1973: v1973(0x20) = CONST 
    0x1975: v1975 = ADD v1973(0x20), v1967
    0x1979: v1979 = MLOAD v1895arg0
    0x197b: v197b(0x20) = CONST 
    0x197d: v197d = ADD v197b(0x20), v1895arg0
    0x1982: v1982(0x0) = CONST 
    0x8d9e: v8d9e(0x1984) = CONST 
    0x8dbe: JUMP v8d9e(0x1984)

    Begin block 0x1984
    prev=[0x18ab, 0x198d], succ=[0x198d, 0x199f]
    =================================
    0x1984_0x0: v1984_0 = PHI v1982(0x0), v1998
    0x1987: v1987 = LT v1984_0, v1979
    0x1988: v1988 = ISZERO v1987
    0x1989: v1989(0x199f) = CONST 
    0x198c: JUMPI v1989(0x199f), v1988

    Begin block 0x198d
    prev=[0x1984], succ=[0x1984]
    =================================
    0x198d_0x0: v198d_0 = PHI v1982(0x0), v1998
    0x198f: v198f = ADD v197d, v198d_0
    0x1990: v1990 = MLOAD v198f
    0x1993: v1993 = ADD v1975, v198d_0
    0x1994: MSTORE v1993, v1990
    0x1995: v1995(0x20) = CONST 
    0x1998: v1998 = ADD v198d_0, v1995(0x20)
    0x199b: v199b(0x1984) = CONST 
    0x199e: JUMP v199b(0x1984)

    Begin block 0x199f
    prev=[0x1984], succ=[0x19b3, 0x19cc]
    =================================
    0x19a8: v19a8 = ADD v1979, v1975
    0x19aa: v19aa(0x1f) = CONST 
    0x19ac: v19ac = AND v19aa(0x1f), v1979
    0x19ae: v19ae = ISZERO v19ac
    0x19af: v19af(0x19cc) = CONST 
    0x19b2: JUMPI v19af(0x19cc), v19ae

    Begin block 0x19b3
    prev=[0x199f], succ=[0x19cc]
    =================================
    0x19b5: v19b5 = SUB v19a8, v19ac
    0x19b7: v19b7 = MLOAD v19b5
    0x19b8: v19b8(0x1) = CONST 
    0x19bb: v19bb(0x20) = CONST 
    0x19bd: v19bd = SUB v19bb(0x20), v19ac
    0x19be: v19be(0x100) = CONST 
    0x19c1: v19c1 = EXP v19be(0x100), v19bd
    0x19c2: v19c2 = SUB v19c1, v19b8(0x1)
    0x19c3: v19c3 = NOT v19c2
    0x19c4: v19c4 = AND v19c3, v19b7
    0x19c6: MSTORE v19b5, v19c4
    0x19c7: v19c7(0x20) = CONST 
    0x19c9: v19c9 = ADD v19c7(0x20), v19b5
    0x979e: v979e(0x19cc) = CONST 
    0x97be: JUMP v979e(0x19cc)

    Begin block 0x19cc
    prev=[0x199f, 0x19b3], succ=[0x19e9, 0x19ed]
    =================================
    0x19cc_0x1: v19cc_1 = PHI v19a8, v19c9
    0x19d5: v19d5(0x0) = CONST 
    0x19d7: v19d7(0x40) = CONST 
    0x19d9: v19d9 = MLOAD v19d7(0x40)
    0x19dc: v19dc = SUB v19cc_1, v19d9
    0x19de: v19de(0x0) = CONST 
    0x19e2: v19e2 = EXTCODESIZE v18c1
    0x19e3: v19e3 = ISZERO v19e2
    0x19e4: v19e4 = ISZERO v19e3
    0x19e5: v19e5(0x19ed) = CONST 
    0x19e8: JUMPI v19e5(0x19ed), v19e4

    Begin block 0x19e9
    prev=[0x19cc], succ=[]
    =================================
    0x19e9: v19e9(0x0) = CONST 
    0x19ec: REVERT v19e9(0x0), v19e9(0x0)

    Begin block 0x19ed
    prev=[0x19cc], succ=[0x19f6, 0x19fa]
    =================================
    0x19ee: v19ee = GAS 
    0x19ef: v19ef = CALL v19ee, v18c1, v19de(0x0), v19d9, v19dc, v19d9, v19d5(0x0)
    0x19f0: v19f0 = ISZERO v19ef
    0x19f1: v19f1 = ISZERO v19f0
    0x19f2: v19f2(0x19fa) = CONST 
    0x19f5: JUMPI v19f2(0x19fa), v19f1

    Begin block 0x19f6
    prev=[0x19ed], succ=[]
    =================================
    0x19f6: v19f6(0x0) = CONST 
    0x19f9: REVERT v19f6(0x0), v19f6(0x0)

    Begin block 0x19fa
    prev=[0x19ed], succ=[0x16c08]
    =================================
    0x19fe: v19fe(0x1) = CONST 
    0x1a02: v1a02(0x16c08) = CONST 
    0x1a05: JUMP v1a02(0x16c08)

    Begin block 0x16c08
    prev=[0x19fa], succ=[]
    =================================
    0x16c0f: RETURNPRIVATE v1895arg3, v19fe(0x1)

    Begin block 0x1a06
    prev=[0x18a5], succ=[0x16c99]
    =================================
    0x1a07: v1a07(0x0) = CONST 
    0xa19e: va19e(0x16c99) = CONST 
    0xa1be: JUMP va19e(0x16c99)

    Begin block 0x16c99
    prev=[0x1a06], succ=[]
    =================================
    0x16ca0: RETURNPRIVATE v1895arg3, v1a07(0x0)

}

function name()() public {
    Begin block 0x18c
    prev=[], succ=[0x193, 0x197]
    =================================
    0x18d: v18d = CALLVALUE 
    0x18e: v18e = ISZERO v18d
    0x18f: v18f(0x197) = CONST 
    0x192: JUMPI v18f(0x197), v18e

    Begin block 0x193
    prev=[0x18c], succ=[]
    =================================
    0x193: v193(0x0) = CONST 
    0x196: REVERT v193(0x0), v193(0x0)

    Begin block 0x197
    prev=[0x18c], succ=[0xb90]
    =================================
    0x198: v198(0x19f) = CONST 
    0x19b: v19b(0xb90) = CONST 
    0x19e: JUMP v19b(0xb90)

    Begin block 0xb90
    prev=[0x197], succ=[0x19f]
    =================================
    0xb91: vb91(0x40) = CONST 
    0xb94: vb94 = MLOAD vb91(0x40)
    0xb97: vb97 = ADD vb94, vb91(0x40)
    0xb98: vb98(0x40) = CONST 
    0xb9a: MSTORE vb98(0x40), vb97
    0xb9c: vb9c(0xd) = CONST 
    0xb9f: MSTORE vb94, vb9c(0xd)
    0xba0: vba0(0x20) = CONST 
    0xba2: vba2 = ADD vba0(0x20), vb94
    0xba3: vba3(0x4149676174686120546f6b656e00000000000000000000000000000000000000) = CONST 
    0xbc5: MSTORE vba2, vba3(0x4149676174686120546f6b656e00000000000000000000000000000000000000)
    0xbc8: JUMP v198(0x19f)

    Begin block 0x19f
    prev=[0xb90], succ=[0x1c4]
    =================================
    0x1a0: v1a0(0x40) = CONST 
    0x1a2: v1a2 = MLOAD v1a0(0x40)
    0x1a5: v1a5(0x20) = CONST 
    0x1a7: v1a7 = ADD v1a5(0x20), v1a2
    0x1aa: v1aa = SUB v1a7, v1a2
    0x1ac: MSTORE v1a2, v1aa
    0x1b0: v1b0 = MLOAD vb94
    0x1b2: MSTORE v1a7, v1b0
    0x1b3: v1b3(0x20) = CONST 
    0x1b5: v1b5 = ADD v1b3(0x20), v1a7
    0x1b9: v1b9 = MLOAD vb94
    0x1bb: v1bb(0x20) = CONST 
    0x1bd: v1bd = ADD v1bb(0x20), vb94
    0x1c2: v1c2(0x0) = CONST 
    0x3d9e: v3d9e(0x1c4) = CONST 
    0x3dbe: JUMP v3d9e(0x1c4)

    Begin block 0x1c4
    prev=[0x19f, 0x1cd], succ=[0x1cd, 0x1df]
    =================================
    0x1c4_0x0: v1c4_0 = PHI v1c2(0x0), v1d8
    0x1c7: v1c7 = LT v1c4_0, v1b9
    0x1c8: v1c8 = ISZERO v1c7
    0x1c9: v1c9(0x1df) = CONST 
    0x1cc: JUMPI v1c9(0x1df), v1c8

    Begin block 0x1cd
    prev=[0x1c4], succ=[0x1c4]
    =================================
    0x1cd_0x0: v1cd_0 = PHI v1c2(0x0), v1d8
    0x1cf: v1cf = ADD v1bd, v1cd_0
    0x1d0: v1d0 = MLOAD v1cf
    0x1d3: v1d3 = ADD v1b5, v1cd_0
    0x1d4: MSTORE v1d3, v1d0
    0x1d5: v1d5(0x20) = CONST 
    0x1d8: v1d8 = ADD v1cd_0, v1d5(0x20)
    0x1db: v1db(0x1c4) = CONST 
    0x1de: JUMP v1db(0x1c4)

    Begin block 0x1df
    prev=[0x1c4], succ=[0x1f3, 0x20c]
    =================================
    0x1e8: v1e8 = ADD v1b9, v1b5
    0x1ea: v1ea(0x1f) = CONST 
    0x1ec: v1ec = AND v1ea(0x1f), v1b9
    0x1ee: v1ee = ISZERO v1ec
    0x1ef: v1ef(0x20c) = CONST 
    0x1f2: JUMPI v1ef(0x20c), v1ee

    Begin block 0x1f3
    prev=[0x1df], succ=[0x20c]
    =================================
    0x1f5: v1f5 = SUB v1e8, v1ec
    0x1f7: v1f7 = MLOAD v1f5
    0x1f8: v1f8(0x1) = CONST 
    0x1fb: v1fb(0x20) = CONST 
    0x1fd: v1fd = SUB v1fb(0x20), v1ec
    0x1fe: v1fe(0x100) = CONST 
    0x201: v201 = EXP v1fe(0x100), v1fd
    0x202: v202 = SUB v201, v1f8(0x1)
    0x203: v203 = NOT v202
    0x204: v204 = AND v203, v1f7
    0x206: MSTORE v1f5, v204
    0x207: v207(0x20) = CONST 
    0x209: v209 = ADD v207(0x20), v1f5
    0x479e: v479e(0x20c) = CONST 
    0x47be: JUMP v479e(0x20c)

    Begin block 0x20c
    prev=[0x1df, 0x1f3], succ=[]
    =================================
    0x20c_0x1: v20c_1 = PHI v1e8, v209
    0x212: v212(0x40) = CONST 
    0x214: v214 = MLOAD v212(0x40)
    0x217: v217 = SUB v20c_1, v214
    0x219: RETURN v214, v217

}

function 0x1b71(v1b71arg0, v1b71arg1) private {
    Begin block 0x1b71
    prev=[], succ=[0x1bc9, 0x1bcd]
    =================================
    0x1b72: v1b72(0x4) = CONST 
    0x1b74: v1b74(0x0) = CONST 
    0x1b77: v1b77 = SLOAD v1b72(0x4)
    0x1b79: v1b79(0x100) = CONST 
    0x1b7c: v1b7c(0x1) = EXP v1b79(0x100), v1b74(0x0)
    0x1b7e: v1b7e = DIV v1b77, v1b7c(0x1)
    0x1b7f: v1b7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b94: v1b94 = AND v1b7f(0xffffffffffffffffffffffffffffffffffffffff), v1b7e
    0x1b95: v1b95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1baa: v1baa = AND v1b95(0xffffffffffffffffffffffffffffffffffffffff), v1b94
    0x1bab: v1bab = CALLER 
    0x1bac: v1bac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bc1: v1bc1 = AND v1bac(0xffffffffffffffffffffffffffffffffffffffff), v1bab
    0x1bc2: v1bc2 = EQ v1bc1, v1baa
    0x1bc3: v1bc3 = ISZERO v1bc2
    0x1bc4: v1bc4 = ISZERO v1bc3
    0x1bc5: v1bc5(0x1bcd) = CONST 
    0x1bc8: JUMPI v1bc5(0x1bcd), v1bc4

    Begin block 0x1bc9
    prev=[0x1b71], succ=[]
    =================================
    0x1bc9: v1bc9(0x0) = CONST 
    0x1bcc: REVERT v1bc9(0x0), v1bc9(0x0)

    Begin block 0x1bcd
    prev=[0x1b71], succ=[0x1c04, 0x16c2f]
    =================================
    0x1bce: v1bce(0x0) = CONST 
    0x1bd0: v1bd0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1be5: v1be5(0x0) = AND v1bd0(0xffffffffffffffffffffffffffffffffffffffff), v1bce(0x0)
    0x1be7: v1be7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bfc: v1bfc = AND v1be7(0xffffffffffffffffffffffffffffffffffffffff), v1b71arg0
    0x1bfd: v1bfd = EQ v1bfc, v1be5(0x0)
    0x1bfe: v1bfe = ISZERO v1bfd
    0x1bff: v1bff = ISZERO v1bfe
    0x1c00: v1c00(0x16c2f) = CONST 
    0x1c03: JUMPI v1c00(0x16c2f), v1bff

    Begin block 0x1c04
    prev=[0x1bcd], succ=[0x16cc0]
    =================================
    0x1c05: v1c05(0x4) = CONST 
    0x1c07: v1c07(0x0) = CONST 
    0x1c09: v1c09(0x100) = CONST 
    0x1c0c: v1c0c(0x1) = EXP v1c09(0x100), v1c07(0x0)
    0x1c0e: v1c0e = SLOAD v1c05(0x4)
    0x1c10: v1c10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c25: v1c25(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1c10(0xffffffffffffffffffffffffffffffffffffffff), v1c0c(0x1)
    0x1c26: v1c26(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1c25(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c27: v1c27 = AND v1c26(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1c0e
    0x1c2a: v1c2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c3f: v1c3f = AND v1c2a(0xffffffffffffffffffffffffffffffffffffffff), v1b71arg0
    0x1c40: v1c40 = MUL v1c3f, v1c0c(0x1)
    0x1c41: v1c41 = OR v1c40, v1c27
    0x1c43: SSTORE v1c05(0x4), v1c41
    0xab9e: vab9e(0x16cc0) = CONST 
    0xabbe: JUMP vab9e(0x16cc0)

    Begin block 0x16cc0
    prev=[0x1c04], succ=[]
    =================================
    0x16cc2: RETURNPRIVATE v1b71arg1

    Begin block 0x16c2f
    prev=[0x1bcd], succ=[]
    =================================
    0x16c31: RETURNPRIVATE v1b71arg1

}

function 0x1c48(v1c48arg0, v1c48arg1, v1c48arg2) private {
    Begin block 0x1c48
    prev=[], succ=[0x1c5b, 0x1c5c]
    =================================
    0x1c49: v1c49(0x0) = CONST 
    0x1c4e: v1c4e = ADD v1c48arg1, v1c48arg0
    0x1c53: v1c53 = LT v1c4e, v1c48arg1
    0x1c54: v1c54 = ISZERO v1c53
    0x1c55: v1c55 = ISZERO v1c54
    0x1c56: v1c56 = ISZERO v1c55
    0x1c57: v1c57(0x1c5c) = CONST 
    0x1c5a: JUMPI v1c57(0x1c5c), v1c56

    Begin block 0x1c5b
    prev=[0x1c48], succ=[]
    =================================
    0x1c5b: THROW 

    Begin block 0x1c5c
    prev=[0x1c48], succ=[]
    =================================
    0x1c65: RETURNPRIVATE v1c48arg2, v1c4e

}

function 0x1c66(v1c66arg0, v1c66arg1, v1c66arg2) private {
    Begin block 0x1c66
    prev=[], succ=[0x1c78, 0x1c87]
    =================================
    0x1c67: v1c67(0x0) = CONST 
    0x1c6c: v1c6c = MUL v1c66arg1, v1c66arg0
    0x1c6f: v1c6f(0x0) = CONST 
    0x1c72: v1c72 = EQ v1c66arg1, v1c6f(0x0)
    0x1c74: v1c74(0x1c87) = CONST 
    0x1c77: JUMPI v1c74(0x1c87), v1c72

    Begin block 0x1c78
    prev=[0x1c66], succ=[0x1c83, 0x1c84]
    =================================
    0x1c7d: v1c7d = ISZERO v1c66arg1
    0x1c7e: v1c7e = ISZERO v1c7d
    0x1c7f: v1c7f(0x1c84) = CONST 
    0x1c82: JUMPI v1c7f(0x1c84), v1c7e

    Begin block 0x1c83
    prev=[0x1c78], succ=[]
    =================================
    0x1c83: THROW 

    Begin block 0x1c84
    prev=[0x1c78], succ=[0x1c87]
    =================================
    0x1c85: v1c85 = DIV v1c6c, v1c66arg1
    0x1c86: v1c86 = EQ v1c85, v1c66arg0
    0xb59e: vb59e(0x1c87) = CONST 
    0xb5be: JUMP vb59e(0x1c87)

    Begin block 0x1c87
    prev=[0x1c66, 0x1c84], succ=[0x1c8e, 0x1c8f]
    =================================
    0x1c87_0x0: v1c87_0 = PHI v1c72, v1c86
    0x1c88: v1c88 = ISZERO v1c87_0
    0x1c89: v1c89 = ISZERO v1c88
    0x1c8a: v1c8a(0x1c8f) = CONST 
    0x1c8d: JUMPI v1c8a(0x1c8f), v1c89

    Begin block 0x1c8e
    prev=[0x1c87], succ=[]
    =================================
    0x1c8e: THROW 

    Begin block 0x1c8f
    prev=[0x1c87], succ=[]
    =================================
    0x1c98: RETURNPRIVATE v1c66arg2, v1c6c

}

function 0x1c99(v1c99arg0) private {
    Begin block 0x1c99
    prev=[], succ=[]
    =================================
    0x1c9a: v1c9a(0x0) = CONST 
    0x1c9c: v1c9c(0x2) = CONST 
    0x1c9e: v1c9e(0x0) = CONST 
    0x1ca0: v1ca0(0xbeef) = CONST 
    0x1ca3: v1ca3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cb8: v1cb8(0xbeef) = AND v1ca3(0xffffffffffffffffffffffffffffffffffffffff), v1ca0(0xbeef)
    0x1cba: MSTORE v1c9e(0x0), v1cb8(0xbeef)
    0x1cbb: v1cbb(0x20) = CONST 
    0x1cbd: v1cbd(0x20) = ADD v1cbb(0x20), v1c9e(0x0)
    0x1cc0: MSTORE v1cbd(0x20), v1c9c(0x2)
    0x1cc1: v1cc1(0x20) = CONST 
    0x1cc3: v1cc3(0x40) = ADD v1cc1(0x20), v1cbd(0x20)
    0x1cc4: v1cc4(0x0) = CONST 
    0x1cc6: v1cc6 = SHA3 v1cc4(0x0), v1cc3(0x40)
    0x1cc7: v1cc7 = SLOAD v1cc6
    0x1ccb: RETURNPRIVATE v1c99arg0, v1cc7

}

function 0x1ccc(v1cccarg0, v1cccarg1, v1cccarg2) private {
    Begin block 0x1ccc
    prev=[], succ=[0x1cd9, 0x1cda]
    =================================
    0x1ccd: v1ccd(0x0) = CONST 
    0x1cd1: v1cd1 = GT v1cccarg0, v1cccarg1
    0x1cd2: v1cd2 = ISZERO v1cd1
    0x1cd3: v1cd3 = ISZERO v1cd2
    0x1cd4: v1cd4 = ISZERO v1cd3
    0x1cd5: v1cd5(0x1cda) = CONST 
    0x1cd8: JUMPI v1cd5(0x1cda), v1cd4

    Begin block 0x1cd9
    prev=[0x1ccc], succ=[]
    =================================
    0x1cd9: THROW 

    Begin block 0x1cda
    prev=[0x1ccc], succ=[]
    =================================
    0x1cdd: v1cdd = SUB v1cccarg1, v1cccarg0
    0x1ce4: RETURNPRIVATE v1cccarg2, v1cdd

}

function 0x1ce5(v1ce5arg0, v1ce5arg1, v1ce5arg2, v1ce5arg3) private {
    Begin block 0x1ce5
    prev=[], succ=[0x1cfc, 0x1d00]
    =================================
    0x1ce6: v1ce6(0x1) = CONST 
    0x1ce8: v1ce8(0x0) = CONST 
    0x1ceb: v1ceb = SLOAD v1ce6(0x1)
    0x1ced: v1ced(0x100) = CONST 
    0x1cf0: v1cf0(0x1) = EXP v1ced(0x100), v1ce8(0x0)
    0x1cf2: v1cf2 = DIV v1ceb, v1cf0(0x1)
    0x1cf3: v1cf3(0xff) = CONST 
    0x1cf5: v1cf5 = AND v1cf3(0xff), v1cf2
    0x1cf6: v1cf6 = ISZERO v1cf5
    0x1cf7: v1cf7 = ISZERO v1cf6
    0x1cf8: v1cf8(0x1d00) = CONST 
    0x1cfb: JUMPI v1cf8(0x1d00), v1cf7

    Begin block 0x1cfc
    prev=[0x1ce5], succ=[]
    =================================
    0x1cfc: v1cfc(0x0) = CONST 
    0x1cff: REVERT v1cfc(0x0), v1cfc(0x0)

    Begin block 0x1d00
    prev=[0x1ce5], succ=[0x1d52]
    =================================
    0x1d01: v1d01(0x1d52) = CONST 
    0x1d05: v1d05(0x2) = CONST 
    0x1d07: v1d07(0x0) = CONST 
    0x1d0a: v1d0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d1f: v1d1f = AND v1d0a(0xffffffffffffffffffffffffffffffffffffffff), v1ce5arg2
    0x1d20: v1d20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d35: v1d35 = AND v1d20(0xffffffffffffffffffffffffffffffffffffffff), v1d1f
    0x1d37: MSTORE v1d07(0x0), v1d35
    0x1d38: v1d38(0x20) = CONST 
    0x1d3a: v1d3a(0x20) = ADD v1d38(0x20), v1d07(0x0)
    0x1d3d: MSTORE v1d3a(0x20), v1d05(0x2)
    0x1d3e: v1d3e(0x20) = CONST 
    0x1d40: v1d40(0x40) = ADD v1d3e(0x20), v1d3a(0x20)
    0x1d41: v1d41(0x0) = CONST 
    0x1d43: v1d43 = SHA3 v1d41(0x0), v1d40(0x40)
    0x1d44: v1d44 = SLOAD v1d43
    0x1d45: v1d45(0x1ccc) = CONST 
    0x1d4b: v1d4b(0xffffffff) = CONST 
    0x1d50: v1d50(0x1ccc) = AND v1d4b(0xffffffff), v1d45(0x1ccc)
    0x1d51: v1d51_0 = CALLPRIVATE v1d50(0x1ccc), v1ce5arg0, v1d44, v1d01(0x1d52)

    Begin block 0x1d52
    prev=[0x1d00], succ=[0x1de7]
    =================================
    0x1d53: v1d53(0x2) = CONST 
    0x1d55: v1d55(0x0) = CONST 
    0x1d58: v1d58(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d6d: v1d6d = AND v1d58(0xffffffffffffffffffffffffffffffffffffffff), v1ce5arg2
    0x1d6e: v1d6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d83: v1d83 = AND v1d6e(0xffffffffffffffffffffffffffffffffffffffff), v1d6d
    0x1d85: MSTORE v1d55(0x0), v1d83
    0x1d86: v1d86(0x20) = CONST 
    0x1d88: v1d88(0x20) = ADD v1d86(0x20), v1d55(0x0)
    0x1d8b: MSTORE v1d88(0x20), v1d53(0x2)
    0x1d8c: v1d8c(0x20) = CONST 
    0x1d8e: v1d8e(0x40) = ADD v1d8c(0x20), v1d88(0x20)
    0x1d8f: v1d8f(0x0) = CONST 
    0x1d91: v1d91 = SHA3 v1d8f(0x0), v1d8e(0x40)
    0x1d94: SSTORE v1d91, v1d51_0
    0x1d96: v1d96(0x1de7) = CONST 
    0x1d9a: v1d9a(0x2) = CONST 
    0x1d9c: v1d9c(0x0) = CONST 
    0x1d9f: v1d9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1db4: v1db4 = AND v1d9f(0xffffffffffffffffffffffffffffffffffffffff), v1ce5arg1
    0x1db5: v1db5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dca: v1dca = AND v1db5(0xffffffffffffffffffffffffffffffffffffffff), v1db4
    0x1dcc: MSTORE v1d9c(0x0), v1dca
    0x1dcd: v1dcd(0x20) = CONST 
    0x1dcf: v1dcf(0x20) = ADD v1dcd(0x20), v1d9c(0x0)
    0x1dd2: MSTORE v1dcf(0x20), v1d9a(0x2)
    0x1dd3: v1dd3(0x20) = CONST 
    0x1dd5: v1dd5(0x40) = ADD v1dd3(0x20), v1dcf(0x20)
    0x1dd6: v1dd6(0x0) = CONST 
    0x1dd8: v1dd8 = SHA3 v1dd6(0x0), v1dd5(0x40)
    0x1dd9: v1dd9 = SLOAD v1dd8
    0x1dda: v1dda(0x1c48) = CONST 
    0x1de0: v1de0(0xffffffff) = CONST 
    0x1de5: v1de5(0x1c48) = AND v1de0(0xffffffff), v1dda(0x1c48)
    0x1de6: v1de6_0 = CALLPRIVATE v1de5(0x1c48), v1ce5arg0, v1dd9, v1d96(0x1de7)

    Begin block 0x1de7
    prev=[0x1d52], succ=[]
    =================================
    0x1de8: v1de8(0x2) = CONST 
    0x1dea: v1dea(0x0) = CONST 
    0x1ded: v1ded(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e02: v1e02 = AND v1ded(0xffffffffffffffffffffffffffffffffffffffff), v1ce5arg1
    0x1e03: v1e03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e18: v1e18 = AND v1e03(0xffffffffffffffffffffffffffffffffffffffff), v1e02
    0x1e1a: MSTORE v1dea(0x0), v1e18
    0x1e1b: v1e1b(0x20) = CONST 
    0x1e1d: v1e1d(0x20) = ADD v1e1b(0x20), v1dea(0x0)
    0x1e20: MSTORE v1e1d(0x20), v1de8(0x2)
    0x1e21: v1e21(0x20) = CONST 
    0x1e23: v1e23(0x40) = ADD v1e21(0x20), v1e1d(0x20)
    0x1e24: v1e24(0x0) = CONST 
    0x1e26: v1e26 = SHA3 v1e24(0x0), v1e23(0x40)
    0x1e29: SSTORE v1e26, v1de6_0
    0x1e2c: v1e2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e41: v1e41 = AND v1e2c(0xffffffffffffffffffffffffffffffffffffffff), v1ce5arg1
    0x1e43: v1e43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e58: v1e58 = AND v1e43(0xffffffffffffffffffffffffffffffffffffffff), v1ce5arg2
    0x1e59: v1e59(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1e7b: v1e7b(0x40) = CONST 
    0x1e7d: v1e7d = MLOAD v1e7b(0x40)
    0x1e81: MSTORE v1e7d, v1ce5arg0
    0x1e82: v1e82(0x20) = CONST 
    0x1e84: v1e84 = ADD v1e82(0x20), v1e7d
    0x1e88: v1e88(0x40) = CONST 
    0x1e8a: v1e8a = MLOAD v1e88(0x40)
    0x1e8d: v1e8d = SUB v1e84, v1e8a
    0x1e8f: LOG3 v1e8a, v1e8d, v1e59(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1e58, v1e41
    0x1e93: RETURNPRIVATE v1ce5arg3

}

function saleCap()() public {
    Begin block 0x21a
    prev=[], succ=[0x221, 0x225]
    =================================
    0x21b: v21b = CALLVALUE 
    0x21c: v21c = ISZERO v21b
    0x21d: v21d(0x225) = CONST 
    0x220: JUMPI v21d(0x225), v21c

    Begin block 0x221
    prev=[0x21a], succ=[]
    =================================
    0x221: v221(0x0) = CONST 
    0x224: REVERT v221(0x0), v221(0x0)

    Begin block 0x225
    prev=[0x21a], succ=[0xbc9]
    =================================
    0x226: v226(0x22d) = CONST 
    0x229: v229(0xbc9) = CONST 
    0x22c: JUMP v229(0xbc9)

    Begin block 0xbc9
    prev=[0x225], succ=[0x22d]
    =================================
    0xbca: vbca(0x7) = CONST 
    0xbcc: vbcc = SLOAD vbca(0x7)
    0xbce: JUMP v226(0x22d)

    Begin block 0x22d
    prev=[0xbc9], succ=[]
    =================================
    0x22e: v22e(0x40) = CONST 
    0x230: v230 = MLOAD v22e(0x40)
    0x234: MSTORE v230, vbcc
    0x235: v235(0x20) = CONST 
    0x237: v237 = ADD v235(0x20), v230
    0x23b: v23b(0x40) = CONST 
    0x23d: v23d = MLOAD v23b(0x40)
    0x240: v240 = SUB v237, v23d
    0x242: RETURN v23d, v240

}

function approve(address,uint256)() public {
    Begin block 0x243
    prev=[], succ=[0x24a, 0x24e]
    =================================
    0x244: v244 = CALLVALUE 
    0x245: v245 = ISZERO v244
    0x246: v246(0x24e) = CONST 
    0x249: JUMPI v246(0x24e), v245

    Begin block 0x24a
    prev=[0x243], succ=[]
    =================================
    0x24a: v24a(0x0) = CONST 
    0x24d: REVERT v24a(0x0), v24a(0x0)

    Begin block 0x24e
    prev=[0x243], succ=[0x283]
    =================================
    0x24f: v24f(0x283) = CONST 
    0x252: v252(0x4) = CONST 
    0x256: v256 = CALLDATALOAD v252(0x4)
    0x257: v257(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26c: v26c = AND v257(0xffffffffffffffffffffffffffffffffffffffff), v256
    0x26e: v26e(0x20) = CONST 
    0x270: v270(0x24) = ADD v26e(0x20), v252(0x4)
    0x275: v275 = CALLDATALOAD v270(0x24)
    0x277: v277(0x20) = CONST 
    0x279: v279(0x44) = ADD v277(0x20), v270(0x24)
    0x27f: v27f(0xbcf) = CONST 
    0x282: v282_0 = CALLPRIVATE v27f(0xbcf), v275, v26c, v24f(0x283)

    Begin block 0x283
    prev=[0x24e], succ=[]
    =================================
    0x284: v284(0x40) = CONST 
    0x286: v286 = MLOAD v284(0x40)
    0x289: v289 = ISZERO v282_0
    0x28a: v28a = ISZERO v289
    0x28b: v28b = ISZERO v28a
    0x28c: v28c = ISZERO v28b
    0x28e: MSTORE v286, v28c
    0x28f: v28f(0x20) = CONST 
    0x291: v291 = ADD v28f(0x20), v286
    0x295: v295(0x40) = CONST 
    0x297: v297 = MLOAD v295(0x40)
    0x29a: v29a = SUB v291, v297
    0x29c: RETURN v297, v29a

}

function startDate()() public {
    Begin block 0x29d
    prev=[], succ=[0x2a4, 0x2a8]
    =================================
    0x29e: v29e = CALLVALUE 
    0x29f: v29f = ISZERO v29e
    0x2a0: v2a0(0x2a8) = CONST 
    0x2a3: JUMPI v2a0(0x2a8), v29f

    Begin block 0x2a4
    prev=[0x29d], succ=[]
    =================================
    0x2a4: v2a4(0x0) = CONST 
    0x2a7: REVERT v2a4(0x0), v2a4(0x0)

    Begin block 0x2a8
    prev=[0x29d], succ=[0xd56]
    =================================
    0x2a9: v2a9(0x2b0) = CONST 
    0x2ac: v2ac(0xd56) = CONST 
    0x2af: JUMP v2ac(0xd56)

    Begin block 0xd56
    prev=[0x2a8], succ=[0x2b0]
    =================================
    0xd57: vd57(0x5) = CONST 
    0xd59: vd59 = SLOAD vd57(0x5)
    0xd5b: JUMP v2a9(0x2b0)

    Begin block 0x2b0
    prev=[0xd56], succ=[]
    =================================
    0x2b1: v2b1(0x40) = CONST 
    0x2b3: v2b3 = MLOAD v2b1(0x40)
    0x2b7: MSTORE v2b3, vd59
    0x2b8: v2b8(0x20) = CONST 
    0x2ba: v2ba = ADD v2b8(0x20), v2b3
    0x2be: v2be(0x40) = CONST 
    0x2c0: v2c0 = MLOAD v2be(0x40)
    0x2c3: v2c3 = SUB v2ba, v2c0
    0x2c5: RETURN v2c0, v2c3

}

function totalSupply()() public {
    Begin block 0x2c6
    prev=[], succ=[0x2cd, 0x2d1]
    =================================
    0x2c7: v2c7 = CALLVALUE 
    0x2c8: v2c8 = ISZERO v2c7
    0x2c9: v2c9(0x2d1) = CONST 
    0x2cc: JUMPI v2c9(0x2d1), v2c8

    Begin block 0x2cd
    prev=[0x2c6], succ=[]
    =================================
    0x2cd: v2cd(0x0) = CONST 
    0x2d0: REVERT v2cd(0x0), v2cd(0x0)

    Begin block 0x2d1
    prev=[0x2c6], succ=[0xd5c]
    =================================
    0x2d2: v2d2(0x2d9) = CONST 
    0x2d5: v2d5(0xd5c) = CONST 
    0x2d8: JUMP v2d5(0xd5c)

    Begin block 0xd5c
    prev=[0x2d1], succ=[0x2d9]
    =================================
    0xd5d: vd5d(0x0) = CONST 
    0xd5f: vd5f = SLOAD vd5d(0x0)
    0xd61: JUMP v2d2(0x2d9)

    Begin block 0x2d9
    prev=[0xd5c], succ=[]
    =================================
    0x2da: v2da(0x40) = CONST 
    0x2dc: v2dc = MLOAD v2da(0x40)
    0x2e0: MSTORE v2dc, vd5f
    0x2e1: v2e1(0x20) = CONST 
    0x2e3: v2e3 = ADD v2e1(0x20), v2dc
    0x2e7: v2e7(0x40) = CONST 
    0x2e9: v2e9 = MLOAD v2e7(0x40)
    0x2ec: v2ec = SUB v2e3, v2e9
    0x2ee: RETURN v2e9, v2ec

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2ef
    prev=[], succ=[0x2f6, 0x2fa]
    =================================
    0x2f0: v2f0 = CALLVALUE 
    0x2f1: v2f1 = ISZERO v2f0
    0x2f2: v2f2(0x2fa) = CONST 
    0x2f5: JUMPI v2f2(0x2fa), v2f1

    Begin block 0x2f6
    prev=[0x2ef], succ=[]
    =================================
    0x2f6: v2f6(0x0) = CONST 
    0x2f9: REVERT v2f6(0x0), v2f6(0x0)

    Begin block 0x2fa
    prev=[0x2ef], succ=[0xd62]
    =================================
    0x2fb: v2fb(0x34e) = CONST 
    0x2fe: v2fe(0x4) = CONST 
    0x302: v302 = CALLDATALOAD v2fe(0x4)
    0x303: v303(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x318: v318 = AND v303(0xffffffffffffffffffffffffffffffffffffffff), v302
    0x31a: v31a(0x20) = CONST 
    0x31c: v31c(0x24) = ADD v31a(0x20), v2fe(0x4)
    0x321: v321 = CALLDATALOAD v31c(0x24)
    0x322: v322(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x337: v337 = AND v322(0xffffffffffffffffffffffffffffffffffffffff), v321
    0x339: v339(0x20) = CONST 
    0x33b: v33b(0x44) = ADD v339(0x20), v31c(0x24)
    0x340: v340 = CALLDATALOAD v33b(0x44)
    0x342: v342(0x20) = CONST 
    0x344: v344(0x64) = ADD v342(0x20), v33b(0x44)
    0x34a: v34a(0xd62) = CONST 
    0x34d: JUMP v34a(0xd62)

    Begin block 0xd62
    prev=[0x2fa], succ=[0xdf3]
    =================================
    0xd63: vd63(0x0) = CONST 
    0xd65: vd65(0xdf3) = CONST 
    0xd69: vd69(0x3) = CONST 
    0xd6b: vd6b(0x0) = CONST 
    0xd6e: vd6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd83: vd83 = AND vd6e(0xffffffffffffffffffffffffffffffffffffffff), v318
    0xd84: vd84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd99: vd99 = AND vd84(0xffffffffffffffffffffffffffffffffffffffff), vd83
    0xd9b: MSTORE vd6b(0x0), vd99
    0xd9c: vd9c(0x20) = CONST 
    0xd9e: vd9e(0x20) = ADD vd9c(0x20), vd6b(0x0)
    0xda1: MSTORE vd9e(0x20), vd69(0x3)
    0xda2: vda2(0x20) = CONST 
    0xda4: vda4(0x40) = ADD vda2(0x20), vd9e(0x20)
    0xda5: vda5(0x0) = CONST 
    0xda7: vda7 = SHA3 vda5(0x0), vda4(0x40)
    0xda8: vda8(0x0) = CONST 
    0xdaa: vdaa = CALLER 
    0xdab: vdab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc0: vdc0 = AND vdab(0xffffffffffffffffffffffffffffffffffffffff), vdaa
    0xdc1: vdc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd6: vdd6 = AND vdc1(0xffffffffffffffffffffffffffffffffffffffff), vdc0
    0xdd8: MSTORE vda8(0x0), vdd6
    0xdd9: vdd9(0x20) = CONST 
    0xddb: vddb(0x20) = ADD vdd9(0x20), vda8(0x0)
    0xdde: MSTORE vddb(0x20), vda7
    0xddf: vddf(0x20) = CONST 
    0xde1: vde1(0x40) = ADD vddf(0x20), vddb(0x20)
    0xde2: vde2(0x0) = CONST 
    0xde4: vde4 = SHA3 vde2(0x0), vde1(0x40)
    0xde5: vde5 = SLOAD vde4
    0xde6: vde6(0x1ccc) = CONST 
    0xdec: vdec(0xffffffff) = CONST 
    0xdf1: vdf1(0x1ccc) = AND vdec(0xffffffff), vde6(0x1ccc)
    0xdf2: vdf2_0 = CALLPRIVATE vdf1(0x1ccc), v340, vde5, vd65(0xdf3)

    Begin block 0xdf3
    prev=[0xd62], succ=[0xe7e]
    =================================
    0xdf4: vdf4(0x3) = CONST 
    0xdf6: vdf6(0x0) = CONST 
    0xdf9: vdf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe0e: ve0e = AND vdf9(0xffffffffffffffffffffffffffffffffffffffff), v318
    0xe0f: ve0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe24: ve24 = AND ve0f(0xffffffffffffffffffffffffffffffffffffffff), ve0e
    0xe26: MSTORE vdf6(0x0), ve24
    0xe27: ve27(0x20) = CONST 
    0xe29: ve29(0x20) = ADD ve27(0x20), vdf6(0x0)
    0xe2c: MSTORE ve29(0x20), vdf4(0x3)
    0xe2d: ve2d(0x20) = CONST 
    0xe2f: ve2f(0x40) = ADD ve2d(0x20), ve29(0x20)
    0xe30: ve30(0x0) = CONST 
    0xe32: ve32 = SHA3 ve30(0x0), ve2f(0x40)
    0xe33: ve33(0x0) = CONST 
    0xe35: ve35 = CALLER 
    0xe36: ve36(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4b: ve4b = AND ve36(0xffffffffffffffffffffffffffffffffffffffff), ve35
    0xe4c: ve4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe61: ve61 = AND ve4c(0xffffffffffffffffffffffffffffffffffffffff), ve4b
    0xe63: MSTORE ve33(0x0), ve61
    0xe64: ve64(0x20) = CONST 
    0xe66: ve66(0x20) = ADD ve64(0x20), ve33(0x0)
    0xe69: MSTORE ve66(0x20), ve32
    0xe6a: ve6a(0x20) = CONST 
    0xe6c: ve6c(0x40) = ADD ve6a(0x20), ve66(0x20)
    0xe6d: ve6d(0x0) = CONST 
    0xe6f: ve6f = SHA3 ve6d(0x0), ve6c(0x40)
    0xe72: SSTORE ve6f, vdf2_0
    0xe74: ve74(0xe7e) = CONST 
    0xe7a: ve7a(0x1ce5) = CONST 
    0xe7d: CALLPRIVATE ve7a(0x1ce5), v340, v337, v318, ve74(0xe7e)

    Begin block 0xe7e
    prev=[0xdf3], succ=[0x34e]
    =================================
    0xe7f: ve7f(0x1) = CONST 
    0xe88: JUMP v2fb(0x34e)

    Begin block 0x34e
    prev=[0xe7e], succ=[]
    =================================
    0x34f: v34f(0x40) = CONST 
    0x351: v351 = MLOAD v34f(0x40)
    0x354: v354 = ISZERO ve7f(0x1)
    0x355: v355 = ISZERO v354
    0x356: v356 = ISZERO v355
    0x357: v357 = ISZERO v356
    0x359: MSTORE v351, v357
    0x35a: v35a(0x20) = CONST 
    0x35c: v35c = ADD v35a(0x20), v351
    0x360: v360(0x40) = CONST 
    0x362: v362 = MLOAD v360(0x40)
    0x365: v365 = SUB v35c, v362
    0x367: RETURN v362, v365

}

function balances(address)() public {
    Begin block 0x368
    prev=[], succ=[0x36f, 0x373]
    =================================
    0x369: v369 = CALLVALUE 
    0x36a: v36a = ISZERO v369
    0x36b: v36b(0x373) = CONST 
    0x36e: JUMPI v36b(0x373), v36a

    Begin block 0x36f
    prev=[0x368], succ=[]
    =================================
    0x36f: v36f(0x0) = CONST 
    0x372: REVERT v36f(0x0), v36f(0x0)

    Begin block 0x373
    prev=[0x368], succ=[0xe89]
    =================================
    0x374: v374(0x39f) = CONST 
    0x377: v377(0x4) = CONST 
    0x37b: v37b = CALLDATALOAD v377(0x4)
    0x37c: v37c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x391: v391 = AND v37c(0xffffffffffffffffffffffffffffffffffffffff), v37b
    0x393: v393(0x20) = CONST 
    0x395: v395(0x24) = ADD v393(0x20), v377(0x4)
    0x39b: v39b(0xe89) = CONST 
    0x39e: JUMP v39b(0xe89)

    Begin block 0xe89
    prev=[0x373], succ=[0x39f]
    =================================
    0xe8a: ve8a(0x2) = CONST 
    0xe8c: ve8c(0x20) = CONST 
    0xe8e: MSTORE ve8c(0x20), ve8a(0x2)
    0xe90: ve90(0x0) = CONST 
    0xe92: MSTORE ve90(0x0), v391
    0xe93: ve93(0x40) = CONST 
    0xe95: ve95(0x0) = CONST 
    0xe97: ve97 = SHA3 ve95(0x0), ve93(0x40)
    0xe98: ve98(0x0) = CONST 
    0xe9e: ve9e = SLOAD ve97
    0xea0: JUMP v374(0x39f)

    Begin block 0x39f
    prev=[0xe89], succ=[]
    =================================
    0x3a0: v3a0(0x40) = CONST 
    0x3a2: v3a2 = MLOAD v3a0(0x40)
    0x3a6: MSTORE v3a2, ve9e
    0x3a7: v3a7(0x20) = CONST 
    0x3a9: v3a9 = ADD v3a7(0x20), v3a2
    0x3ad: v3ad(0x40) = CONST 
    0x3af: v3af = MLOAD v3ad(0x40)
    0x3b2: v3b2 = SUB v3a9, v3af
    0x3b4: RETURN v3af, v3b2

}

function decimals()() public {
    Begin block 0x3b5
    prev=[], succ=[0x3bc, 0x3c0]
    =================================
    0x3b6: v3b6 = CALLVALUE 
    0x3b7: v3b7 = ISZERO v3b6
    0x3b8: v3b8(0x3c0) = CONST 
    0x3bb: JUMPI v3b8(0x3c0), v3b7

    Begin block 0x3bc
    prev=[0x3b5], succ=[]
    =================================
    0x3bc: v3bc(0x0) = CONST 
    0x3bf: REVERT v3bc(0x0), v3bc(0x0)

    Begin block 0x3c0
    prev=[0x3b5], succ=[0xea1]
    =================================
    0x3c1: v3c1(0x3c8) = CONST 
    0x3c4: v3c4(0xea1) = CONST 
    0x3c7: JUMP v3c4(0xea1)

    Begin block 0xea1
    prev=[0x3c0], succ=[0x3c8]
    =================================
    0xea2: vea2(0x12) = CONST 
    0xea5: JUMP v3c1(0x3c8)

    Begin block 0x3c8
    prev=[0xea1], succ=[]
    =================================
    0x3c9: v3c9(0x40) = CONST 
    0x3cb: v3cb = MLOAD v3c9(0x40)
    0x3ce: v3ce(0xff) = CONST 
    0x3d0: v3d0 = AND v3ce(0xff), vea2(0x12)
    0x3d1: v3d1(0xff) = CONST 
    0x3d3: v3d3 = AND v3d1(0xff), v3d0
    0x3d5: MSTORE v3cb, v3d3
    0x3d6: v3d6(0x20) = CONST 
    0x3d8: v3d8 = ADD v3d6(0x20), v3cb
    0x3dc: v3dc(0x40) = CONST 
    0x3de: v3de = MLOAD v3dc(0x40)
    0x3e1: v3e1 = SUB v3d8, v3de
    0x3e3: RETURN v3de, v3e1

}

function withdraw()() public {
    Begin block 0x3e4
    prev=[], succ=[0x3eb, 0x3ef]
    =================================
    0x3e5: v3e5 = CALLVALUE 
    0x3e6: v3e6 = ISZERO v3e5
    0x3e7: v3e7(0x3ef) = CONST 
    0x3ea: JUMPI v3e7(0x3ef), v3e6

    Begin block 0x3eb
    prev=[0x3e4], succ=[]
    =================================
    0x3eb: v3eb(0x0) = CONST 
    0x3ee: REVERT v3eb(0x0), v3eb(0x0)

    Begin block 0x3ef
    prev=[0x3e4], succ=[0x3f7]
    =================================
    0x3f0: v3f0(0x3f7) = CONST 
    0x3f3: v3f3(0xea6) = CONST 
    0x3f6: CALLPRIVATE v3f3(0xea6), v3f0(0x3f7)

    Begin block 0x3f7
    prev=[0x3ef], succ=[]
    =================================
    0x3f8: STOP 

}

function weiRaised()() public {
    Begin block 0x3f9
    prev=[], succ=[0x400, 0x404]
    =================================
    0x3fa: v3fa = CALLVALUE 
    0x3fb: v3fb = ISZERO v3fa
    0x3fc: v3fc(0x404) = CONST 
    0x3ff: JUMPI v3fc(0x404), v3fb

    Begin block 0x400
    prev=[0x3f9], succ=[]
    =================================
    0x400: v400(0x0) = CONST 
    0x403: REVERT v400(0x0), v400(0x0)

    Begin block 0x404
    prev=[0x3f9], succ=[0xf7d]
    =================================
    0x405: v405(0x40c) = CONST 
    0x408: v408(0xf7d) = CONST 
    0x40b: JUMP v408(0xf7d)

    Begin block 0xf7d
    prev=[0x404], succ=[0x40c]
    =================================
    0xf7e: vf7e(0x9) = CONST 
    0xf80: vf80 = SLOAD vf7e(0x9)
    0xf82: JUMP v405(0x40c)

    Begin block 0x40c
    prev=[0xf7d], succ=[]
    =================================
    0x40d: v40d(0x40) = CONST 
    0x40f: v40f = MLOAD v40d(0x40)
    0x413: MSTORE v40f, vf80
    0x414: v414(0x20) = CONST 
    0x416: v416 = ADD v414(0x20), v40f
    0x41a: v41a(0x40) = CONST 
    0x41c: v41c = MLOAD v41a(0x40)
    0x41f: v41f = SUB v416, v41c
    0x421: RETURN v41c, v41f

}

function burn(uint256)() public {
    Begin block 0x422
    prev=[], succ=[0x429, 0x42d]
    =================================
    0x423: v423 = CALLVALUE 
    0x424: v424 = ISZERO v423
    0x425: v425(0x42d) = CONST 
    0x428: JUMPI v425(0x42d), v424

    Begin block 0x429
    prev=[0x422], succ=[]
    =================================
    0x429: v429(0x0) = CONST 
    0x42c: REVERT v429(0x0), v429(0x0)

    Begin block 0x42d
    prev=[0x422], succ=[0xf83]
    =================================
    0x42e: v42e(0x443) = CONST 
    0x431: v431(0x4) = CONST 
    0x435: v435 = CALLDATALOAD v431(0x4)
    0x437: v437(0x20) = CONST 
    0x439: v439(0x24) = ADD v437(0x20), v431(0x4)
    0x43f: v43f(0xf83) = CONST 
    0x442: JUMP v43f(0xf83)

    Begin block 0xf83
    prev=[0x42d], succ=[0xfd7]
    =================================
    0xf84: vf84(0x0) = CONST 
    0xf86: vf86(0xfd7) = CONST 
    0xf8a: vf8a(0x2) = CONST 
    0xf8c: vf8c(0x0) = CONST 
    0xf8e: vf8e = CALLER 
    0xf8f: vf8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa4: vfa4 = AND vf8f(0xffffffffffffffffffffffffffffffffffffffff), vf8e
    0xfa5: vfa5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfba: vfba = AND vfa5(0xffffffffffffffffffffffffffffffffffffffff), vfa4
    0xfbc: MSTORE vf8c(0x0), vfba
    0xfbd: vfbd(0x20) = CONST 
    0xfbf: vfbf(0x20) = ADD vfbd(0x20), vf8c(0x0)
    0xfc2: MSTORE vfbf(0x20), vf8a(0x2)
    0xfc3: vfc3(0x20) = CONST 
    0xfc5: vfc5(0x40) = ADD vfc3(0x20), vfbf(0x20)
    0xfc6: vfc6(0x0) = CONST 
    0xfc8: vfc8 = SHA3 vfc6(0x0), vfc5(0x40)
    0xfc9: vfc9 = SLOAD vfc8
    0xfca: vfca(0x1ccc) = CONST 
    0xfd0: vfd0(0xffffffff) = CONST 
    0xfd5: vfd5(0x1ccc) = AND vfd0(0xffffffff), vfca(0x1ccc)
    0xfd6: vfd6_0 = CALLPRIVATE vfd5(0x1ccc), v435, vfc9, vf86(0xfd7)

    Begin block 0xfd7
    prev=[0xf83], succ=[0x102f]
    =================================
    0xfd8: vfd8(0x2) = CONST 
    0xfda: vfda(0x0) = CONST 
    0xfdc: vfdc = CALLER 
    0xfdd: vfdd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff2: vff2 = AND vfdd(0xffffffffffffffffffffffffffffffffffffffff), vfdc
    0xff3: vff3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1008: v1008 = AND vff3(0xffffffffffffffffffffffffffffffffffffffff), vff2
    0x100a: MSTORE vfda(0x0), v1008
    0x100b: v100b(0x20) = CONST 
    0x100d: v100d(0x20) = ADD v100b(0x20), vfda(0x0)
    0x1010: MSTORE v100d(0x20), vfd8(0x2)
    0x1011: v1011(0x20) = CONST 
    0x1013: v1013(0x40) = ADD v1011(0x20), v100d(0x20)
    0x1014: v1014(0x0) = CONST 
    0x1016: v1016 = SHA3 v1014(0x0), v1013(0x40)
    0x1019: SSTORE v1016, vfd6_0
    0x101b: v101b(0x102f) = CONST 
    0x101f: v101f(0x0) = CONST 
    0x1021: v1021 = SLOAD v101f(0x0)
    0x1022: v1022(0x1ccc) = CONST 
    0x1028: v1028(0xffffffff) = CONST 
    0x102d: v102d(0x1ccc) = AND v1028(0xffffffff), v1022(0x1ccc)
    0x102e: v102e_0 = CALLPRIVATE v102d(0x1ccc), v435, v1021, v101b(0x102f)

    Begin block 0x102f
    prev=[0xfd7], succ=[0x443]
    =================================
    0x1030: v1030(0x0) = CONST 
    0x1034: SSTORE v1030(0x0), v102e_0
    0x1036: v1036 = CALLER 
    0x1037: v1037(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x104c: v104c = AND v1037(0xffffffffffffffffffffffffffffffffffffffff), v1036
    0x104d: v104d(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x106f: v106f(0x40) = CONST 
    0x1071: v1071 = MLOAD v106f(0x40)
    0x1075: MSTORE v1071, v435
    0x1076: v1076(0x20) = CONST 
    0x1078: v1078 = ADD v1076(0x20), v1071
    0x107c: v107c(0x40) = CONST 
    0x107e: v107e = MLOAD v107c(0x40)
    0x1081: v1081 = SUB v1078, v107e
    0x1083: LOG2 v107e, v1081, v104d(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v104c
    0x1084: v1084(0x1) = CONST 
    0x108b: JUMP v42e(0x443)

    Begin block 0x443
    prev=[0x102f], succ=[]
    =================================
    0x444: v444(0x40) = CONST 
    0x446: v446 = MLOAD v444(0x40)
    0x449: v449 = ISZERO v1084(0x1)
    0x44a: v44a = ISZERO v449
    0x44b: v44b = ISZERO v44a
    0x44c: v44c = ISZERO v44b
    0x44e: MSTORE v446, v44c
    0x44f: v44f(0x20) = CONST 
    0x451: v451 = ADD v44f(0x20), v446
    0x455: v455(0x40) = CONST 
    0x457: v457 = MLOAD v455(0x40)
    0x45a: v45a = SUB v451, v457
    0x45c: RETURN v457, v45a

}

function threshold()() public {
    Begin block 0x45d
    prev=[], succ=[0x464, 0x468]
    =================================
    0x45e: v45e = CALLVALUE 
    0x45f: v45f = ISZERO v45e
    0x460: v460(0x468) = CONST 
    0x463: JUMPI v460(0x468), v45f

    Begin block 0x464
    prev=[0x45d], succ=[]
    =================================
    0x464: v464(0x0) = CONST 
    0x467: REVERT v464(0x0), v464(0x0)

    Begin block 0x468
    prev=[0x45d], succ=[0x108c]
    =================================
    0x469: v469(0x470) = CONST 
    0x46c: v46c(0x108c) = CONST 
    0x46f: JUMP v46c(0x108c)

    Begin block 0x108c
    prev=[0x468], succ=[0x470]
    =================================
    0x108d: v108d(0xa) = CONST 
    0x108f: v108f = SLOAD v108d(0xa)
    0x1091: JUMP v469(0x470)

    Begin block 0x470
    prev=[0x108c], succ=[]
    =================================
    0x471: v471(0x40) = CONST 
    0x473: v473 = MLOAD v471(0x40)
    0x477: MSTORE v473, v108f
    0x478: v478(0x20) = CONST 
    0x47a: v47a = ADD v478(0x20), v473
    0x47e: v47e(0x40) = CONST 
    0x480: v480 = MLOAD v47e(0x40)
    0x483: v483 = SUB v47a, v480
    0x485: RETURN v480, v483

}

function finalize()() public {
    Begin block 0x486
    prev=[], succ=[0x48d, 0x491]
    =================================
    0x487: v487 = CALLVALUE 
    0x488: v488 = ISZERO v487
    0x489: v489(0x491) = CONST 
    0x48c: JUMPI v489(0x491), v488

    Begin block 0x48d
    prev=[0x486], succ=[]
    =================================
    0x48d: v48d(0x0) = CONST 
    0x490: REVERT v48d(0x0), v48d(0x0)

    Begin block 0x491
    prev=[0x486], succ=[0x1092]
    =================================
    0x492: v492(0x499) = CONST 
    0x495: v495(0x1092) = CONST 
    0x498: JUMP v495(0x1092)

    Begin block 0x1092
    prev=[0x491], succ=[0x10ea, 0x10ee]
    =================================
    0x1093: v1093(0x4) = CONST 
    0x1095: v1095(0x0) = CONST 
    0x1098: v1098 = SLOAD v1093(0x4)
    0x109a: v109a(0x100) = CONST 
    0x109d: v109d(0x1) = EXP v109a(0x100), v1095(0x0)
    0x109f: v109f = DIV v1098, v109d(0x1)
    0x10a0: v10a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b5: v10b5 = AND v10a0(0xffffffffffffffffffffffffffffffffffffffff), v109f
    0x10b6: v10b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10cb: v10cb = AND v10b6(0xffffffffffffffffffffffffffffffffffffffff), v10b5
    0x10cc: v10cc = CALLER 
    0x10cd: v10cd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e2: v10e2 = AND v10cd(0xffffffffffffffffffffffffffffffffffffffff), v10cc
    0x10e3: v10e3 = EQ v10e2, v10cb
    0x10e4: v10e4 = ISZERO v10e3
    0x10e5: v10e5 = ISZERO v10e4
    0x10e6: v10e6(0x10ee) = CONST 
    0x10e9: JUMPI v10e6(0x10ee), v10e5

    Begin block 0x10ea
    prev=[0x1092], succ=[]
    =================================
    0x10ea: v10ea(0x0) = CONST 
    0x10ed: REVERT v10ea(0x0), v10ea(0x0)

    Begin block 0x10ee
    prev=[0x1092], succ=[0x10f6]
    =================================
    0x10ef: v10ef(0x10f6) = CONST 
    0x10f2: v10f2(0x129e) = CONST 
    0x10f5: v10f5_0 = CALLPRIVATE v10f2(0x129e), v10ef(0x10f6)

    Begin block 0x10f6
    prev=[0x10ee], succ=[0x10fe, 0x1102]
    =================================
    0x10f7: v10f7 = ISZERO v10f5_0
    0x10f8: v10f8 = ISZERO v10f7
    0x10f9: v10f9 = ISZERO v10f8
    0x10fa: v10fa(0x1102) = CONST 
    0x10fd: JUMPI v10fa(0x1102), v10f9

    Begin block 0x10fe
    prev=[0x10f6], succ=[]
    =================================
    0x10fe: v10fe(0x0) = CONST 
    0x1101: REVERT v10fe(0x0), v10fe(0x0)

    Begin block 0x1102
    prev=[0x10f6], succ=[0x11a1]
    =================================
    0x1103: v1103(0x11a1) = CONST 
    0x1106: v1106(0x2) = CONST 
    0x1108: v1108(0x0) = CONST 
    0x110a: v110a(0xbeef) = CONST 
    0x110d: v110d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1122: v1122(0xbeef) = AND v110d(0xffffffffffffffffffffffffffffffffffffffff), v110a(0xbeef)
    0x1124: MSTORE v1108(0x0), v1122(0xbeef)
    0x1125: v1125(0x20) = CONST 
    0x1127: v1127(0x20) = ADD v1125(0x20), v1108(0x0)
    0x112a: MSTORE v1127(0x20), v1106(0x2)
    0x112b: v112b(0x20) = CONST 
    0x112d: v112d(0x40) = ADD v112b(0x20), v1127(0x20)
    0x112e: v112e(0x0) = CONST 
    0x1130: v1130 = SHA3 v112e(0x0), v112d(0x40)
    0x1131: v1131 = SLOAD v1130
    0x1132: v1132(0x2) = CONST 
    0x1134: v1134(0x0) = CONST 
    0x1136: v1136(0x8) = CONST 
    0x1138: v1138(0x0) = CONST 
    0x113b: v113b = SLOAD v1136(0x8)
    0x113d: v113d(0x100) = CONST 
    0x1140: v1140(0x1) = EXP v113d(0x100), v1138(0x0)
    0x1142: v1142 = DIV v113b, v1140(0x1)
    0x1143: v1143(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1158: v1158 = AND v1143(0xffffffffffffffffffffffffffffffffffffffff), v1142
    0x1159: v1159(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x116e: v116e = AND v1159(0xffffffffffffffffffffffffffffffffffffffff), v1158
    0x116f: v116f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1184: v1184 = AND v116f(0xffffffffffffffffffffffffffffffffffffffff), v116e
    0x1186: MSTORE v1134(0x0), v1184
    0x1187: v1187(0x20) = CONST 
    0x1189: v1189(0x20) = ADD v1187(0x20), v1134(0x0)
    0x118c: MSTORE v1189(0x20), v1132(0x2)
    0x118d: v118d(0x20) = CONST 
    0x118f: v118f(0x40) = ADD v118d(0x20), v1189(0x20)
    0x1190: v1190(0x0) = CONST 
    0x1192: v1192 = SHA3 v1190(0x0), v118f(0x40)
    0x1193: v1193 = SLOAD v1192
    0x1194: v1194(0x1c48) = CONST 
    0x119a: v119a(0xffffffff) = CONST 
    0x119f: v119f(0x1c48) = AND v119a(0xffffffff), v1194(0x1c48)
    0x11a0: v11a0_0 = CALLPRIVATE v119f(0x1c48), v1131, v1193, v1103(0x11a1)

    Begin block 0x11a1
    prev=[0x1102], succ=[0x499]
    =================================
    0x11a2: v11a2(0x2) = CONST 
    0x11a4: v11a4(0x0) = CONST 
    0x11a6: v11a6(0x8) = CONST 
    0x11a8: v11a8(0x0) = CONST 
    0x11ab: v11ab = SLOAD v11a6(0x8)
    0x11ad: v11ad(0x100) = CONST 
    0x11b0: v11b0(0x1) = EXP v11ad(0x100), v11a8(0x0)
    0x11b2: v11b2 = DIV v11ab, v11b0(0x1)
    0x11b3: v11b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c8: v11c8 = AND v11b3(0xffffffffffffffffffffffffffffffffffffffff), v11b2
    0x11c9: v11c9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11de: v11de = AND v11c9(0xffffffffffffffffffffffffffffffffffffffff), v11c8
    0x11df: v11df(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f4: v11f4 = AND v11df(0xffffffffffffffffffffffffffffffffffffffff), v11de
    0x11f6: MSTORE v11a4(0x0), v11f4
    0x11f7: v11f7(0x20) = CONST 
    0x11f9: v11f9(0x20) = ADD v11f7(0x20), v11a4(0x0)
    0x11fc: MSTORE v11f9(0x20), v11a2(0x2)
    0x11fd: v11fd(0x20) = CONST 
    0x11ff: v11ff(0x40) = ADD v11fd(0x20), v11f9(0x20)
    0x1200: v1200(0x0) = CONST 
    0x1202: v1202 = SHA3 v1200(0x0), v11ff(0x40)
    0x1205: SSTORE v1202, v11a0_0
    0x1207: v1207(0x0) = CONST 
    0x1209: v1209(0x2) = CONST 
    0x120b: v120b(0x0) = CONST 
    0x120d: v120d(0xbeef) = CONST 
    0x1210: v1210(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1225: v1225(0xbeef) = AND v1210(0xffffffffffffffffffffffffffffffffffffffff), v120d(0xbeef)
    0x1227: MSTORE v120b(0x0), v1225(0xbeef)
    0x1228: v1228(0x20) = CONST 
    0x122a: v122a(0x20) = ADD v1228(0x20), v120b(0x0)
    0x122d: MSTORE v122a(0x20), v1209(0x2)
    0x122e: v122e(0x20) = CONST 
    0x1230: v1230(0x40) = ADD v122e(0x20), v122a(0x20)
    0x1231: v1231(0x0) = CONST 
    0x1233: v1233 = SHA3 v1231(0x0), v1230(0x40)
    0x1236: SSTORE v1233, v1207(0x0)
    0x1238: v1238(0x1) = CONST 
    0x123b: v123b(0x0) = CONST 
    0x123d: v123d(0x100) = CONST 
    0x1240: v1240(0x1) = EXP v123d(0x100), v123b(0x0)
    0x1242: v1242 = SLOAD v1238(0x1)
    0x1244: v1244(0xff) = CONST 
    0x1246: v1246(0xff) = MUL v1244(0xff), v1240(0x1)
    0x1247: v1247(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1246(0xff)
    0x1248: v1248 = AND v1247(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1242
    0x124b: v124b(0x0) = ISZERO v1238(0x1)
    0x124c: v124c(0x1) = ISZERO v124b(0x0)
    0x124d: v124d(0x1) = MUL v124c(0x1), v1240(0x1)
    0x124e: v124e = OR v124d(0x1), v1248
    0x1250: SSTORE v1238(0x1), v124e
    0x1252: JUMP v492(0x499)

    Begin block 0x499
    prev=[0x11a1], succ=[]
    =================================
    0x49a: STOP 

}

function wallet()() public {
    Begin block 0x49b
    prev=[], succ=[0x4a2, 0x4a6]
    =================================
    0x49c: v49c = CALLVALUE 
    0x49d: v49d = ISZERO v49c
    0x49e: v49e(0x4a6) = CONST 
    0x4a1: JUMPI v49e(0x4a6), v49d

    Begin block 0x4a2
    prev=[0x49b], succ=[]
    =================================
    0x4a2: v4a2(0x0) = CONST 
    0x4a5: REVERT v4a2(0x0), v4a2(0x0)

    Begin block 0x4a6
    prev=[0x49b], succ=[0x1253]
    =================================
    0x4a7: v4a7(0x4ae) = CONST 
    0x4aa: v4aa(0x1253) = CONST 
    0x4ad: JUMP v4aa(0x1253)

    Begin block 0x1253
    prev=[0x4a6], succ=[0x4ae]
    =================================
    0x1254: v1254(0x8) = CONST 
    0x1256: v1256(0x0) = CONST 
    0x1259: v1259 = SLOAD v1254(0x8)
    0x125b: v125b(0x100) = CONST 
    0x125e: v125e(0x1) = EXP v125b(0x100), v1256(0x0)
    0x1260: v1260 = DIV v1259, v125e(0x1)
    0x1261: v1261(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1276: v1276 = AND v1261(0xffffffffffffffffffffffffffffffffffffffff), v1260
    0x1278: JUMP v4a7(0x4ae)

    Begin block 0x4ae
    prev=[0x1253], succ=[]
    =================================
    0x4af: v4af(0x40) = CONST 
    0x4b1: v4b1 = MLOAD v4af(0x40)
    0x4b4: v4b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4c9: v4c9 = AND v4b4(0xffffffffffffffffffffffffffffffffffffffff), v1276
    0x4ca: v4ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4df: v4df = AND v4ca(0xffffffffffffffffffffffffffffffffffffffff), v4c9
    0x4e1: MSTORE v4b1, v4df
    0x4e2: v4e2(0x20) = CONST 
    0x4e4: v4e4 = ADD v4e2(0x20), v4b1
    0x4e8: v4e8(0x40) = CONST 
    0x4ea: v4ea = MLOAD v4e8(0x40)
    0x4ed: v4ed = SUB v4e4, v4ea
    0x4ef: RETURN v4ea, v4ed

}

function allowed(address,address)() public {
    Begin block 0x4f0
    prev=[], succ=[0x4f7, 0x4fb]
    =================================
    0x4f1: v4f1 = CALLVALUE 
    0x4f2: v4f2 = ISZERO v4f1
    0x4f3: v4f3(0x4fb) = CONST 
    0x4f6: JUMPI v4f3(0x4fb), v4f2

    Begin block 0x4f7
    prev=[0x4f0], succ=[]
    =================================
    0x4f7: v4f7(0x0) = CONST 
    0x4fa: REVERT v4f7(0x0), v4f7(0x0)

    Begin block 0x4fb
    prev=[0x4f0], succ=[0x1279]
    =================================
    0x4fc: v4fc(0x546) = CONST 
    0x4ff: v4ff(0x4) = CONST 
    0x503: v503 = CALLDATALOAD v4ff(0x4)
    0x504: v504(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x519: v519 = AND v504(0xffffffffffffffffffffffffffffffffffffffff), v503
    0x51b: v51b(0x20) = CONST 
    0x51d: v51d(0x24) = ADD v51b(0x20), v4ff(0x4)
    0x522: v522 = CALLDATALOAD v51d(0x24)
    0x523: v523(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x538: v538 = AND v523(0xffffffffffffffffffffffffffffffffffffffff), v522
    0x53a: v53a(0x20) = CONST 
    0x53c: v53c(0x44) = ADD v53a(0x20), v51d(0x24)
    0x542: v542(0x1279) = CONST 
    0x545: JUMP v542(0x1279)

    Begin block 0x1279
    prev=[0x4fb], succ=[0x546]
    =================================
    0x127a: v127a(0x3) = CONST 
    0x127c: v127c(0x20) = CONST 
    0x127e: MSTORE v127c(0x20), v127a(0x3)
    0x1280: v1280(0x0) = CONST 
    0x1282: MSTORE v1280(0x0), v519
    0x1283: v1283(0x40) = CONST 
    0x1285: v1285(0x0) = CONST 
    0x1287: v1287 = SHA3 v1285(0x0), v1283(0x40)
    0x1288: v1288(0x20) = CONST 
    0x128a: MSTORE v1288(0x20), v1287
    0x128c: v128c(0x0) = CONST 
    0x128e: MSTORE v128c(0x0), v538
    0x128f: v128f(0x40) = CONST 
    0x1291: v1291(0x0) = CONST 
    0x1293: v1293 = SHA3 v1291(0x0), v128f(0x40)
    0x1294: v1294(0x0) = CONST 
    0x129b: v129b = SLOAD v1293
    0x129d: JUMP v4fc(0x546)

    Begin block 0x546
    prev=[0x1279], succ=[]
    =================================
    0x547: v547(0x40) = CONST 
    0x549: v549 = MLOAD v547(0x40)
    0x54d: MSTORE v549, v129b
    0x54e: v54e(0x20) = CONST 
    0x550: v550 = ADD v54e(0x20), v549
    0x554: v554(0x40) = CONST 
    0x556: v556 = MLOAD v554(0x40)
    0x559: v559 = SUB v550, v556
    0x55b: RETURN v556, v559

}

function saleActive()() public {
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
    prev=[0x55c], succ=[0x56f]
    =================================
    0x568: v568(0x56f) = CONST 
    0x56b: v56b(0x129e) = CONST 
    0x56e: v56e_0 = CALLPRIVATE v56b(0x129e), v568(0x56f)

    Begin block 0x56f
    prev=[0x567], succ=[]
    =================================
    0x570: v570(0x40) = CONST 
    0x572: v572 = MLOAD v570(0x40)
    0x575: v575 = ISZERO v56e_0
    0x576: v576 = ISZERO v575
    0x577: v577 = ISZERO v576
    0x578: v578 = ISZERO v577
    0x57a: MSTORE v572, v578
    0x57b: v57b(0x20) = CONST 
    0x57d: v57d = ADD v57b(0x20), v572
    0x581: v581(0x40) = CONST 
    0x583: v583 = MLOAD v581(0x40)
    0x586: v586 = SUB v57d, v583
    0x588: RETURN v583, v586

}

function extended()() public {
    Begin block 0x589
    prev=[], succ=[0x590, 0x594]
    =================================
    0x58a: v58a = CALLVALUE 
    0x58b: v58b = ISZERO v58a
    0x58c: v58c(0x594) = CONST 
    0x58f: JUMPI v58c(0x594), v58b

    Begin block 0x590
    prev=[0x589], succ=[]
    =================================
    0x590: v590(0x0) = CONST 
    0x593: REVERT v590(0x0), v590(0x0)

    Begin block 0x594
    prev=[0x589], succ=[0x12cc]
    =================================
    0x595: v595(0x59c) = CONST 
    0x598: v598(0x12cc) = CONST 
    0x59b: JUMP v598(0x12cc)

    Begin block 0x12cc
    prev=[0x594], succ=[0x59c]
    =================================
    0x12cd: v12cd(0xb) = CONST 
    0x12cf: v12cf(0x0) = CONST 
    0x12d2: v12d2 = SLOAD v12cd(0xb)
    0x12d4: v12d4(0x100) = CONST 
    0x12d7: v12d7(0x1) = EXP v12d4(0x100), v12cf(0x0)
    0x12d9: v12d9 = DIV v12d2, v12d7(0x1)
    0x12da: v12da(0xff) = CONST 
    0x12dc: v12dc = AND v12da(0xff), v12d9
    0x12de: JUMP v595(0x59c)

    Begin block 0x59c
    prev=[0x12cc], succ=[]
    =================================
    0x59d: v59d(0x40) = CONST 
    0x59f: v59f = MLOAD v59d(0x40)
    0x5a2: v5a2 = ISZERO v12dc
    0x5a3: v5a3 = ISZERO v5a2
    0x5a4: v5a4 = ISZERO v5a3
    0x5a5: v5a5 = ISZERO v5a4
    0x5a7: MSTORE v59f, v5a5
    0x5a8: v5a8(0x20) = CONST 
    0x5aa: v5aa = ADD v5a8(0x20), v59f
    0x5ae: v5ae(0x40) = CONST 
    0x5b0: v5b0 = MLOAD v5ae(0x40)
    0x5b3: v5b3 = SUB v5aa, v5b0
    0x5b5: RETURN v5b0, v5b3

}

function balanceOf(address)() public {
    Begin block 0x5b6
    prev=[], succ=[0x5bd, 0x5c1]
    =================================
    0x5b7: v5b7 = CALLVALUE 
    0x5b8: v5b8 = ISZERO v5b7
    0x5b9: v5b9(0x5c1) = CONST 
    0x5bc: JUMPI v5b9(0x5c1), v5b8

    Begin block 0x5bd
    prev=[0x5b6], succ=[]
    =================================
    0x5bd: v5bd(0x0) = CONST 
    0x5c0: REVERT v5bd(0x0), v5bd(0x0)

    Begin block 0x5c1
    prev=[0x5b6], succ=[0x12df]
    =================================
    0x5c2: v5c2(0x5ed) = CONST 
    0x5c5: v5c5(0x4) = CONST 
    0x5c9: v5c9 = CALLDATALOAD v5c5(0x4)
    0x5ca: v5ca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5df: v5df = AND v5ca(0xffffffffffffffffffffffffffffffffffffffff), v5c9
    0x5e1: v5e1(0x20) = CONST 
    0x5e3: v5e3(0x24) = ADD v5e1(0x20), v5c5(0x4)
    0x5e9: v5e9(0x12df) = CONST 
    0x5ec: JUMP v5e9(0x12df)

    Begin block 0x12df
    prev=[0x5c1], succ=[0x5ed]
    =================================
    0x12e0: v12e0(0x0) = CONST 
    0x12e2: v12e2(0x2) = CONST 
    0x12e4: v12e4(0x0) = CONST 
    0x12e7: v12e7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12fc: v12fc = AND v12e7(0xffffffffffffffffffffffffffffffffffffffff), v5df
    0x12fd: v12fd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1312: v1312 = AND v12fd(0xffffffffffffffffffffffffffffffffffffffff), v12fc
    0x1314: MSTORE v12e4(0x0), v1312
    0x1315: v1315(0x20) = CONST 
    0x1317: v1317(0x20) = ADD v1315(0x20), v12e4(0x0)
    0x131a: MSTORE v1317(0x20), v12e2(0x2)
    0x131b: v131b(0x20) = CONST 
    0x131d: v131d(0x40) = ADD v131b(0x20), v1317(0x20)
    0x131e: v131e(0x0) = CONST 
    0x1320: v1320 = SHA3 v131e(0x0), v131d(0x40)
    0x1321: v1321 = SLOAD v1320
    0x1327: JUMP v5c2(0x5ed)

    Begin block 0x5ed
    prev=[0x12df], succ=[]
    =================================
    0x5ee: v5ee(0x40) = CONST 
    0x5f0: v5f0 = MLOAD v5ee(0x40)
    0x5f4: MSTORE v5f0, v1321
    0x5f5: v5f5(0x20) = CONST 
    0x5f7: v5f7 = ADD v5f5(0x20), v5f0
    0x5fb: v5fb(0x40) = CONST 
    0x5fd: v5fd = MLOAD v5fb(0x40)
    0x600: v600 = SUB v5f7, v5fd
    0x602: RETURN v5fd, v600

}

function burnFrom(address,uint256)() public {
    Begin block 0x603
    prev=[], succ=[0x60a, 0x60e]
    =================================
    0x604: v604 = CALLVALUE 
    0x605: v605 = ISZERO v604
    0x606: v606(0x60e) = CONST 
    0x609: JUMPI v606(0x60e), v605

    Begin block 0x60a
    prev=[0x603], succ=[]
    =================================
    0x60a: v60a(0x0) = CONST 
    0x60d: REVERT v60a(0x0), v60a(0x0)

    Begin block 0x60e
    prev=[0x603], succ=[0x1328]
    =================================
    0x60f: v60f(0x643) = CONST 
    0x612: v612(0x4) = CONST 
    0x616: v616 = CALLDATALOAD v612(0x4)
    0x617: v617(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x62c: v62c = AND v617(0xffffffffffffffffffffffffffffffffffffffff), v616
    0x62e: v62e(0x20) = CONST 
    0x630: v630(0x24) = ADD v62e(0x20), v612(0x4)
    0x635: v635 = CALLDATALOAD v630(0x24)
    0x637: v637(0x20) = CONST 
    0x639: v639(0x44) = ADD v637(0x20), v630(0x24)
    0x63f: v63f(0x1328) = CONST 
    0x642: JUMP v63f(0x1328)

    Begin block 0x1328
    prev=[0x60e], succ=[0x13b9]
    =================================
    0x1329: v1329(0x0) = CONST 
    0x132b: v132b(0x13b9) = CONST 
    0x132f: v132f(0x3) = CONST 
    0x1331: v1331(0x0) = CONST 
    0x1334: v1334(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1349: v1349 = AND v1334(0xffffffffffffffffffffffffffffffffffffffff), v62c
    0x134a: v134a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x135f: v135f = AND v134a(0xffffffffffffffffffffffffffffffffffffffff), v1349
    0x1361: MSTORE v1331(0x0), v135f
    0x1362: v1362(0x20) = CONST 
    0x1364: v1364(0x20) = ADD v1362(0x20), v1331(0x0)
    0x1367: MSTORE v1364(0x20), v132f(0x3)
    0x1368: v1368(0x20) = CONST 
    0x136a: v136a(0x40) = ADD v1368(0x20), v1364(0x20)
    0x136b: v136b(0x0) = CONST 
    0x136d: v136d = SHA3 v136b(0x0), v136a(0x40)
    0x136e: v136e(0x0) = CONST 
    0x1370: v1370 = CALLER 
    0x1371: v1371(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1386: v1386 = AND v1371(0xffffffffffffffffffffffffffffffffffffffff), v1370
    0x1387: v1387(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139c: v139c = AND v1387(0xffffffffffffffffffffffffffffffffffffffff), v1386
    0x139e: MSTORE v136e(0x0), v139c
    0x139f: v139f(0x20) = CONST 
    0x13a1: v13a1(0x20) = ADD v139f(0x20), v136e(0x0)
    0x13a4: MSTORE v13a1(0x20), v136d
    0x13a5: v13a5(0x20) = CONST 
    0x13a7: v13a7(0x40) = ADD v13a5(0x20), v13a1(0x20)
    0x13a8: v13a8(0x0) = CONST 
    0x13aa: v13aa = SHA3 v13a8(0x0), v13a7(0x40)
    0x13ab: v13ab = SLOAD v13aa
    0x13ac: v13ac(0x1ccc) = CONST 
    0x13b2: v13b2(0xffffffff) = CONST 
    0x13b7: v13b7(0x1ccc) = AND v13b2(0xffffffff), v13ac(0x1ccc)
    0x13b8: v13b8_0 = CALLPRIVATE v13b7(0x1ccc), v635, v13ab, v132b(0x13b9)

    Begin block 0x13b9
    prev=[0x1328], succ=[0x148b]
    =================================
    0x13ba: v13ba(0x3) = CONST 
    0x13bc: v13bc(0x0) = CONST 
    0x13bf: v13bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13d4: v13d4 = AND v13bf(0xffffffffffffffffffffffffffffffffffffffff), v62c
    0x13d5: v13d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ea: v13ea = AND v13d5(0xffffffffffffffffffffffffffffffffffffffff), v13d4
    0x13ec: MSTORE v13bc(0x0), v13ea
    0x13ed: v13ed(0x20) = CONST 
    0x13ef: v13ef(0x20) = ADD v13ed(0x20), v13bc(0x0)
    0x13f2: MSTORE v13ef(0x20), v13ba(0x3)
    0x13f3: v13f3(0x20) = CONST 
    0x13f5: v13f5(0x40) = ADD v13f3(0x20), v13ef(0x20)
    0x13f6: v13f6(0x0) = CONST 
    0x13f8: v13f8 = SHA3 v13f6(0x0), v13f5(0x40)
    0x13f9: v13f9(0x0) = CONST 
    0x13fb: v13fb = CALLER 
    0x13fc: v13fc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1411: v1411 = AND v13fc(0xffffffffffffffffffffffffffffffffffffffff), v13fb
    0x1412: v1412(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1427: v1427 = AND v1412(0xffffffffffffffffffffffffffffffffffffffff), v1411
    0x1429: MSTORE v13f9(0x0), v1427
    0x142a: v142a(0x20) = CONST 
    0x142c: v142c(0x20) = ADD v142a(0x20), v13f9(0x0)
    0x142f: MSTORE v142c(0x20), v13f8
    0x1430: v1430(0x20) = CONST 
    0x1432: v1432(0x40) = ADD v1430(0x20), v142c(0x20)
    0x1433: v1433(0x0) = CONST 
    0x1435: v1435 = SHA3 v1433(0x0), v1432(0x40)
    0x1438: SSTORE v1435, v13b8_0
    0x143a: v143a(0x148b) = CONST 
    0x143e: v143e(0x2) = CONST 
    0x1440: v1440(0x0) = CONST 
    0x1443: v1443(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1458: v1458 = AND v1443(0xffffffffffffffffffffffffffffffffffffffff), v62c
    0x1459: v1459(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x146e: v146e = AND v1459(0xffffffffffffffffffffffffffffffffffffffff), v1458
    0x1470: MSTORE v1440(0x0), v146e
    0x1471: v1471(0x20) = CONST 
    0x1473: v1473(0x20) = ADD v1471(0x20), v1440(0x0)
    0x1476: MSTORE v1473(0x20), v143e(0x2)
    0x1477: v1477(0x20) = CONST 
    0x1479: v1479(0x40) = ADD v1477(0x20), v1473(0x20)
    0x147a: v147a(0x0) = CONST 
    0x147c: v147c = SHA3 v147a(0x0), v1479(0x40)
    0x147d: v147d = SLOAD v147c
    0x147e: v147e(0x1ccc) = CONST 
    0x1484: v1484(0xffffffff) = CONST 
    0x1489: v1489(0x1ccc) = AND v1484(0xffffffff), v147e(0x1ccc)
    0x148a: v148a_0 = CALLPRIVATE v1489(0x1ccc), v635, v147d, v143a(0x148b)

    Begin block 0x148b
    prev=[0x13b9], succ=[0x14e3]
    =================================
    0x148c: v148c(0x2) = CONST 
    0x148e: v148e(0x0) = CONST 
    0x1491: v1491(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14a6: v14a6 = AND v1491(0xffffffffffffffffffffffffffffffffffffffff), v62c
    0x14a7: v14a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14bc: v14bc = AND v14a7(0xffffffffffffffffffffffffffffffffffffffff), v14a6
    0x14be: MSTORE v148e(0x0), v14bc
    0x14bf: v14bf(0x20) = CONST 
    0x14c1: v14c1(0x20) = ADD v14bf(0x20), v148e(0x0)
    0x14c4: MSTORE v14c1(0x20), v148c(0x2)
    0x14c5: v14c5(0x20) = CONST 
    0x14c7: v14c7(0x40) = ADD v14c5(0x20), v14c1(0x20)
    0x14c8: v14c8(0x0) = CONST 
    0x14ca: v14ca = SHA3 v14c8(0x0), v14c7(0x40)
    0x14cd: SSTORE v14ca, v148a_0
    0x14cf: v14cf(0x14e3) = CONST 
    0x14d3: v14d3(0x0) = CONST 
    0x14d5: v14d5 = SLOAD v14d3(0x0)
    0x14d6: v14d6(0x1ccc) = CONST 
    0x14dc: v14dc(0xffffffff) = CONST 
    0x14e1: v14e1(0x1ccc) = AND v14dc(0xffffffff), v14d6(0x1ccc)
    0x14e2: v14e2_0 = CALLPRIVATE v14e1(0x1ccc), v635, v14d5, v14cf(0x14e3)

    Begin block 0x14e3
    prev=[0x148b], succ=[0x643]
    =================================
    0x14e4: v14e4(0x0) = CONST 
    0x14e8: SSTORE v14e4(0x0), v14e2_0
    0x14eb: v14eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1500: v1500 = AND v14eb(0xffffffffffffffffffffffffffffffffffffffff), v62c
    0x1501: v1501(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x1523: v1523(0x40) = CONST 
    0x1525: v1525 = MLOAD v1523(0x40)
    0x1529: MSTORE v1525, v635
    0x152a: v152a(0x20) = CONST 
    0x152c: v152c = ADD v152a(0x20), v1525
    0x1530: v1530(0x40) = CONST 
    0x1532: v1532 = MLOAD v1530(0x40)
    0x1535: v1535 = SUB v152c, v1532
    0x1537: LOG2 v1532, v1535, v1501(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v1500
    0x1538: v1538(0x1) = CONST 
    0x1540: JUMP v60f(0x643)

    Begin block 0x643
    prev=[0x14e3], succ=[]
    =================================
    0x644: v644(0x40) = CONST 
    0x646: v646 = MLOAD v644(0x40)
    0x649: v649 = ISZERO v1538(0x1)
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

function owner()() public {
    Begin block 0x65d
    prev=[], succ=[0x664, 0x668]
    =================================
    0x65e: v65e = CALLVALUE 
    0x65f: v65f = ISZERO v65e
    0x660: v660(0x668) = CONST 
    0x663: JUMPI v660(0x668), v65f

    Begin block 0x664
    prev=[0x65d], succ=[]
    =================================
    0x664: v664(0x0) = CONST 
    0x667: REVERT v664(0x0), v664(0x0)

    Begin block 0x668
    prev=[0x65d], succ=[0x1541]
    =================================
    0x669: v669(0x670) = CONST 
    0x66c: v66c(0x1541) = CONST 
    0x66f: JUMP v66c(0x1541)

    Begin block 0x1541
    prev=[0x668], succ=[0x670]
    =================================
    0x1542: v1542(0x4) = CONST 
    0x1544: v1544(0x0) = CONST 
    0x1547: v1547 = SLOAD v1542(0x4)
    0x1549: v1549(0x100) = CONST 
    0x154c: v154c(0x1) = EXP v1549(0x100), v1544(0x0)
    0x154e: v154e = DIV v1547, v154c(0x1)
    0x154f: v154f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1564: v1564 = AND v154f(0xffffffffffffffffffffffffffffffffffffffff), v154e
    0x1566: JUMP v669(0x670)

    Begin block 0x670
    prev=[0x1541], succ=[]
    =================================
    0x671: v671(0x40) = CONST 
    0x673: v673 = MLOAD v671(0x40)
    0x676: v676(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x68b: v68b = AND v676(0xffffffffffffffffffffffffffffffffffffffff), v1564
    0x68c: v68c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6a1: v6a1 = AND v68c(0xffffffffffffffffffffffffffffffffffffffff), v68b
    0x6a3: MSTORE v673, v6a1
    0x6a4: v6a4(0x20) = CONST 
    0x6a6: v6a6 = ADD v6a4(0x20), v673
    0x6aa: v6aa(0x40) = CONST 
    0x6ac: v6ac = MLOAD v6aa(0x40)
    0x6af: v6af = SUB v6a6, v6ac
    0x6b1: RETURN v6ac, v6af

}

function transferable()() public {
    Begin block 0x6b2
    prev=[], succ=[0x6b9, 0x6bd]
    =================================
    0x6b3: v6b3 = CALLVALUE 
    0x6b4: v6b4 = ISZERO v6b3
    0x6b5: v6b5(0x6bd) = CONST 
    0x6b8: JUMPI v6b5(0x6bd), v6b4

    Begin block 0x6b9
    prev=[0x6b2], succ=[]
    =================================
    0x6b9: v6b9(0x0) = CONST 
    0x6bc: REVERT v6b9(0x0), v6b9(0x0)

    Begin block 0x6bd
    prev=[0x6b2], succ=[0x1567]
    =================================
    0x6be: v6be(0x6c5) = CONST 
    0x6c1: v6c1(0x1567) = CONST 
    0x6c4: JUMP v6c1(0x1567)

    Begin block 0x1567
    prev=[0x6bd], succ=[0x6c5]
    =================================
    0x1568: v1568(0x1) = CONST 
    0x156a: v156a(0x0) = CONST 
    0x156d: v156d = SLOAD v1568(0x1)
    0x156f: v156f(0x100) = CONST 
    0x1572: v1572(0x1) = EXP v156f(0x100), v156a(0x0)
    0x1574: v1574 = DIV v156d, v1572(0x1)
    0x1575: v1575(0xff) = CONST 
    0x1577: v1577 = AND v1575(0xff), v1574
    0x1579: JUMP v6be(0x6c5)

    Begin block 0x6c5
    prev=[0x1567], succ=[]
    =================================
    0x6c6: v6c6(0x40) = CONST 
    0x6c8: v6c8 = MLOAD v6c6(0x40)
    0x6cb: v6cb = ISZERO v1577
    0x6cc: v6cc = ISZERO v6cb
    0x6cd: v6cd = ISZERO v6cc
    0x6ce: v6ce = ISZERO v6cd
    0x6d0: MSTORE v6c8, v6ce
    0x6d1: v6d1(0x20) = CONST 
    0x6d3: v6d3 = ADD v6d1(0x20), v6c8
    0x6d7: v6d7(0x40) = CONST 
    0x6d9: v6d9 = MLOAD v6d7(0x40)
    0x6dc: v6dc = SUB v6d3, v6d9
    0x6de: RETURN v6d9, v6dc

}

function symbol()() public {
    Begin block 0x6df
    prev=[], succ=[0x6e6, 0x6ea]
    =================================
    0x6e0: v6e0 = CALLVALUE 
    0x6e1: v6e1 = ISZERO v6e0
    0x6e2: v6e2(0x6ea) = CONST 
    0x6e5: JUMPI v6e2(0x6ea), v6e1

    Begin block 0x6e6
    prev=[0x6df], succ=[]
    =================================
    0x6e6: v6e6(0x0) = CONST 
    0x6e9: REVERT v6e6(0x0), v6e6(0x0)

    Begin block 0x6ea
    prev=[0x6df], succ=[0x157a]
    =================================
    0x6eb: v6eb(0x6f2) = CONST 
    0x6ee: v6ee(0x157a) = CONST 
    0x6f1: JUMP v6ee(0x157a)

    Begin block 0x157a
    prev=[0x6ea], succ=[0x6f2]
    =================================
    0x157b: v157b(0x40) = CONST 
    0x157e: v157e = MLOAD v157b(0x40)
    0x1581: v1581 = ADD v157e, v157b(0x40)
    0x1582: v1582(0x40) = CONST 
    0x1584: MSTORE v1582(0x40), v1581
    0x1586: v1586(0x3) = CONST 
    0x1589: MSTORE v157e, v1586(0x3)
    0x158a: v158a(0x20) = CONST 
    0x158c: v158c = ADD v158a(0x20), v157e
    0x158d: v158d(0x4154480000000000000000000000000000000000000000000000000000000000) = CONST 
    0x15af: MSTORE v158c, v158d(0x4154480000000000000000000000000000000000000000000000000000000000)
    0x15b2: JUMP v6eb(0x6f2)

    Begin block 0x6f2
    prev=[0x157a], succ=[0x717]
    =================================
    0x6f3: v6f3(0x40) = CONST 
    0x6f5: v6f5 = MLOAD v6f3(0x40)
    0x6f8: v6f8(0x20) = CONST 
    0x6fa: v6fa = ADD v6f8(0x20), v6f5
    0x6fd: v6fd = SUB v6fa, v6f5
    0x6ff: MSTORE v6f5, v6fd
    0x703: v703 = MLOAD v157e
    0x705: MSTORE v6fa, v703
    0x706: v706(0x20) = CONST 
    0x708: v708 = ADD v706(0x20), v6fa
    0x70c: v70c = MLOAD v157e
    0x70e: v70e(0x20) = CONST 
    0x710: v710 = ADD v70e(0x20), v157e
    0x715: v715(0x0) = CONST 
    0x519e: v519e(0x717) = CONST 
    0x51be: JUMP v519e(0x717)

    Begin block 0x717
    prev=[0x6f2, 0x720], succ=[0x720, 0x732]
    =================================
    0x717_0x0: v717_0 = PHI v715(0x0), v72b
    0x71a: v71a = LT v717_0, v70c
    0x71b: v71b = ISZERO v71a
    0x71c: v71c(0x732) = CONST 
    0x71f: JUMPI v71c(0x732), v71b

    Begin block 0x720
    prev=[0x717], succ=[0x717]
    =================================
    0x720_0x0: v720_0 = PHI v715(0x0), v72b
    0x722: v722 = ADD v710, v720_0
    0x723: v723 = MLOAD v722
    0x726: v726 = ADD v708, v720_0
    0x727: MSTORE v726, v723
    0x728: v728(0x20) = CONST 
    0x72b: v72b = ADD v720_0, v728(0x20)
    0x72e: v72e(0x717) = CONST 
    0x731: JUMP v72e(0x717)

    Begin block 0x732
    prev=[0x717], succ=[0x746, 0x75f]
    =================================
    0x73b: v73b = ADD v70c, v708
    0x73d: v73d(0x1f) = CONST 
    0x73f: v73f = AND v73d(0x1f), v70c
    0x741: v741 = ISZERO v73f
    0x742: v742(0x75f) = CONST 
    0x745: JUMPI v742(0x75f), v741

    Begin block 0x746
    prev=[0x732], succ=[0x75f]
    =================================
    0x748: v748 = SUB v73b, v73f
    0x74a: v74a = MLOAD v748
    0x74b: v74b(0x1) = CONST 
    0x74e: v74e(0x20) = CONST 
    0x750: v750 = SUB v74e(0x20), v73f
    0x751: v751(0x100) = CONST 
    0x754: v754 = EXP v751(0x100), v750
    0x755: v755 = SUB v754, v74b(0x1)
    0x756: v756 = NOT v755
    0x757: v757 = AND v756, v74a
    0x759: MSTORE v748, v757
    0x75a: v75a(0x20) = CONST 
    0x75c: v75c = ADD v75a(0x20), v748
    0x5b9e: v5b9e(0x75f) = CONST 
    0x5bbe: JUMP v5b9e(0x75f)

    Begin block 0x75f
    prev=[0x732, 0x746], succ=[]
    =================================
    0x75f_0x1: v75f_1 = PHI v73b, v75c
    0x765: v765(0x40) = CONST 
    0x767: v767 = MLOAD v765(0x40)
    0x76a: v76a = SUB v75f_1, v767
    0x76c: RETURN v767, v76a

}

function transfer(address,uint256)() public {
    Begin block 0x76d
    prev=[], succ=[0x774, 0x778]
    =================================
    0x76e: v76e = CALLVALUE 
    0x76f: v76f = ISZERO v76e
    0x770: v770(0x778) = CONST 
    0x773: JUMPI v770(0x778), v76f

    Begin block 0x774
    prev=[0x76d], succ=[]
    =================================
    0x774: v774(0x0) = CONST 
    0x777: REVERT v774(0x0), v774(0x0)

    Begin block 0x778
    prev=[0x76d], succ=[0x15b3]
    =================================
    0x779: v779(0x7ad) = CONST 
    0x77c: v77c(0x4) = CONST 
    0x780: v780 = CALLDATALOAD v77c(0x4)
    0x781: v781(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x796: v796 = AND v781(0xffffffffffffffffffffffffffffffffffffffff), v780
    0x798: v798(0x20) = CONST 
    0x79a: v79a(0x24) = ADD v798(0x20), v77c(0x4)
    0x79f: v79f = CALLDATALOAD v79a(0x24)
    0x7a1: v7a1(0x20) = CONST 
    0x7a3: v7a3(0x44) = ADD v7a1(0x20), v79a(0x24)
    0x7a9: v7a9(0x15b3) = CONST 
    0x7ac: JUMP v7a9(0x15b3)

    Begin block 0x15b3
    prev=[0x778], succ=[0x15c0]
    =================================
    0x15b4: v15b4(0x0) = CONST 
    0x15b6: v15b6(0x15c0) = CONST 
    0x15b9: v15b9 = CALLER 
    0x15bc: v15bc(0x1ce5) = CONST 
    0x15bf: CALLPRIVATE v15bc(0x1ce5), v79f, v796, v15b9, v15b6(0x15c0)

    Begin block 0x15c0
    prev=[0x15b3], succ=[0x7ad]
    =================================
    0x15c1: v15c1(0x1) = CONST 
    0x15c9: JUMP v779(0x7ad)

    Begin block 0x7ad
    prev=[0x15c0], succ=[]
    =================================
    0x7ae: v7ae(0x40) = CONST 
    0x7b0: v7b0 = MLOAD v7ae(0x40)
    0x7b3: v7b3 = ISZERO v15c1(0x1)
    0x7b4: v7b4 = ISZERO v7b3
    0x7b5: v7b5 = ISZERO v7b4
    0x7b6: v7b6 = ISZERO v7b5
    0x7b8: MSTORE v7b0, v7b6
    0x7b9: v7b9(0x20) = CONST 
    0x7bb: v7bb = ADD v7b9(0x20), v7b0
    0x7bf: v7bf(0x40) = CONST 
    0x7c1: v7c1 = MLOAD v7bf(0x40)
    0x7c4: v7c4 = SUB v7bb, v7c1
    0x7c6: RETURN v7c1, v7c4

}

function getRateAt(uint256)() public {
    Begin block 0x7c7
    prev=[], succ=[0x7ce, 0x7d2]
    =================================
    0x7c8: v7c8 = CALLVALUE 
    0x7c9: v7c9 = ISZERO v7c8
    0x7ca: v7ca(0x7d2) = CONST 
    0x7cd: JUMPI v7ca(0x7d2), v7c9

    Begin block 0x7ce
    prev=[0x7c7], succ=[]
    =================================
    0x7ce: v7ce(0x0) = CONST 
    0x7d1: REVERT v7ce(0x0), v7ce(0x0)

    Begin block 0x7d2
    prev=[0x7c7], succ=[0x7e8]
    =================================
    0x7d3: v7d3(0x7e8) = CONST 
    0x7d6: v7d6(0x4) = CONST 
    0x7da: v7da = CALLDATALOAD v7d6(0x4)
    0x7dc: v7dc(0x20) = CONST 
    0x7de: v7de(0x24) = ADD v7dc(0x20), v7d6(0x4)
    0x7e4: v7e4(0x15ca) = CONST 
    0x7e7: v7e7_0 = CALLPRIVATE v7e4(0x15ca), v7da, v7d3(0x7e8)

    Begin block 0x7e8
    prev=[0x7d2], succ=[]
    =================================
    0x7e9: v7e9(0x40) = CONST 
    0x7eb: v7eb = MLOAD v7e9(0x40)
    0x7ef: MSTORE v7eb, v7e7_0
    0x7f0: v7f0(0x20) = CONST 
    0x7f2: v7f2 = ADD v7f0(0x20), v7eb
    0x7f6: v7f6(0x40) = CONST 
    0x7f8: v7f8 = MLOAD v7f6(0x40)
    0x7fb: v7fb = SUB v7f2, v7f8
    0x7fd: RETURN v7f8, v7fb

}

function push(address,uint256)() public {
    Begin block 0x7fe
    prev=[], succ=[0x805, 0x809]
    =================================
    0x7ff: v7ff = CALLVALUE 
    0x800: v800 = ISZERO v7ff
    0x801: v801(0x809) = CONST 
    0x804: JUMPI v801(0x809), v800

    Begin block 0x805
    prev=[0x7fe], succ=[]
    =================================
    0x805: v805(0x0) = CONST 
    0x808: REVERT v805(0x0), v805(0x0)

    Begin block 0x809
    prev=[0x7fe], succ=[0x1603]
    =================================
    0x80a: v80a(0x83e) = CONST 
    0x80d: v80d(0x4) = CONST 
    0x811: v811 = CALLDATALOAD v80d(0x4)
    0x812: v812(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x827: v827 = AND v812(0xffffffffffffffffffffffffffffffffffffffff), v811
    0x829: v829(0x20) = CONST 
    0x82b: v82b(0x24) = ADD v829(0x20), v80d(0x4)
    0x830: v830 = CALLDATALOAD v82b(0x24)
    0x832: v832(0x20) = CONST 
    0x834: v834(0x44) = ADD v832(0x20), v82b(0x24)
    0x83a: v83a(0x1603) = CONST 
    0x83d: JUMP v83a(0x1603)

    Begin block 0x1603
    prev=[0x809], succ=[0x165b, 0x165f]
    =================================
    0x1604: v1604(0x4) = CONST 
    0x1606: v1606(0x0) = CONST 
    0x1609: v1609 = SLOAD v1604(0x4)
    0x160b: v160b(0x100) = CONST 
    0x160e: v160e(0x1) = EXP v160b(0x100), v1606(0x0)
    0x1610: v1610 = DIV v1609, v160e(0x1)
    0x1611: v1611(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1626: v1626 = AND v1611(0xffffffffffffffffffffffffffffffffffffffff), v1610
    0x1627: v1627(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x163c: v163c = AND v1627(0xffffffffffffffffffffffffffffffffffffffff), v1626
    0x163d: v163d = CALLER 
    0x163e: v163e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1653: v1653 = AND v163e(0xffffffffffffffffffffffffffffffffffffffff), v163d
    0x1654: v1654 = EQ v1653, v163c
    0x1655: v1655 = ISZERO v1654
    0x1656: v1656 = ISZERO v1655
    0x1657: v1657(0x165f) = CONST 
    0x165a: JUMPI v1657(0x165f), v1656

    Begin block 0x165b
    prev=[0x1603], succ=[]
    =================================
    0x165b: v165b(0x0) = CONST 
    0x165e: REVERT v165b(0x0), v165b(0x0)

    Begin block 0x165f
    prev=[0x1603], succ=[0x16cb, 0x16cf]
    =================================
    0x1661: v1661(0x2) = CONST 
    0x1663: v1663(0x0) = CONST 
    0x1665: v1665(0x8) = CONST 
    0x1667: v1667(0x0) = CONST 
    0x166a: v166a = SLOAD v1665(0x8)
    0x166c: v166c(0x100) = CONST 
    0x166f: v166f(0x1) = EXP v166c(0x100), v1667(0x0)
    0x1671: v1671 = DIV v166a, v166f(0x1)
    0x1672: v1672(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1687: v1687 = AND v1672(0xffffffffffffffffffffffffffffffffffffffff), v1671
    0x1688: v1688(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x169d: v169d = AND v1688(0xffffffffffffffffffffffffffffffffffffffff), v1687
    0x169e: v169e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16b3: v16b3 = AND v169e(0xffffffffffffffffffffffffffffffffffffffff), v169d
    0x16b5: MSTORE v1663(0x0), v16b3
    0x16b6: v16b6(0x20) = CONST 
    0x16b8: v16b8(0x20) = ADD v16b6(0x20), v1663(0x0)
    0x16bb: MSTORE v16b8(0x20), v1661(0x2)
    0x16bc: v16bc(0x20) = CONST 
    0x16be: v16be(0x40) = ADD v16bc(0x20), v16b8(0x20)
    0x16bf: v16bf(0x0) = CONST 
    0x16c1: v16c1 = SHA3 v16bf(0x0), v16be(0x40)
    0x16c2: v16c2 = SLOAD v16c1
    0x16c3: v16c3 = LT v16c2, v830
    0x16c4: v16c4 = ISZERO v16c3
    0x16c5: v16c5 = ISZERO v16c4
    0x16c6: v16c6 = ISZERO v16c5
    0x16c7: v16c7(0x16cf) = CONST 
    0x16ca: JUMPI v16c7(0x16cf), v16c6

    Begin block 0x16cb
    prev=[0x165f], succ=[]
    =================================
    0x16cb: v16cb(0x0) = CONST 
    0x16ce: REVERT v16cb(0x0), v16cb(0x0)

    Begin block 0x16cf
    prev=[0x165f], succ=[0x1743]
    =================================
    0x16d0: v16d0(0x1743) = CONST 
    0x16d4: v16d4(0x2) = CONST 
    0x16d6: v16d6(0x0) = CONST 
    0x16d8: v16d8(0x8) = CONST 
    0x16da: v16da(0x0) = CONST 
    0x16dd: v16dd = SLOAD v16d8(0x8)
    0x16df: v16df(0x100) = CONST 
    0x16e2: v16e2(0x1) = EXP v16df(0x100), v16da(0x0)
    0x16e4: v16e4 = DIV v16dd, v16e2(0x1)
    0x16e5: v16e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16fa: v16fa = AND v16e5(0xffffffffffffffffffffffffffffffffffffffff), v16e4
    0x16fb: v16fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1710: v1710 = AND v16fb(0xffffffffffffffffffffffffffffffffffffffff), v16fa
    0x1711: v1711(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1726: v1726 = AND v1711(0xffffffffffffffffffffffffffffffffffffffff), v1710
    0x1728: MSTORE v16d6(0x0), v1726
    0x1729: v1729(0x20) = CONST 
    0x172b: v172b(0x20) = ADD v1729(0x20), v16d6(0x0)
    0x172e: MSTORE v172b(0x20), v16d4(0x2)
    0x172f: v172f(0x20) = CONST 
    0x1731: v1731(0x40) = ADD v172f(0x20), v172b(0x20)
    0x1732: v1732(0x0) = CONST 
    0x1734: v1734 = SHA3 v1732(0x0), v1731(0x40)
    0x1735: v1735 = SLOAD v1734
    0x1736: v1736(0x1ccc) = CONST 
    0x173c: v173c(0xffffffff) = CONST 
    0x1741: v1741(0x1ccc) = AND v173c(0xffffffff), v1736(0x1ccc)
    0x1742: v1742_0 = CALLPRIVATE v1741(0x1ccc), v830, v1735, v16d0(0x1743)

    Begin block 0x1743
    prev=[0x16cf], succ=[0x17fa]
    =================================
    0x1744: v1744(0x2) = CONST 
    0x1746: v1746(0x0) = CONST 
    0x1748: v1748(0x8) = CONST 
    0x174a: v174a(0x0) = CONST 
    0x174d: v174d = SLOAD v1748(0x8)
    0x174f: v174f(0x100) = CONST 
    0x1752: v1752(0x1) = EXP v174f(0x100), v174a(0x0)
    0x1754: v1754 = DIV v174d, v1752(0x1)
    0x1755: v1755(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x176a: v176a = AND v1755(0xffffffffffffffffffffffffffffffffffffffff), v1754
    0x176b: v176b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1780: v1780 = AND v176b(0xffffffffffffffffffffffffffffffffffffffff), v176a
    0x1781: v1781(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1796: v1796 = AND v1781(0xffffffffffffffffffffffffffffffffffffffff), v1780
    0x1798: MSTORE v1746(0x0), v1796
    0x1799: v1799(0x20) = CONST 
    0x179b: v179b(0x20) = ADD v1799(0x20), v1746(0x0)
    0x179e: MSTORE v179b(0x20), v1744(0x2)
    0x179f: v179f(0x20) = CONST 
    0x17a1: v17a1(0x40) = ADD v179f(0x20), v179b(0x20)
    0x17a2: v17a2(0x0) = CONST 
    0x17a4: v17a4 = SHA3 v17a2(0x0), v17a1(0x40)
    0x17a7: SSTORE v17a4, v1742_0
    0x17a9: v17a9(0x17fa) = CONST 
    0x17ad: v17ad(0x2) = CONST 
    0x17af: v17af(0x0) = CONST 
    0x17b2: v17b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17c7: v17c7 = AND v17b2(0xffffffffffffffffffffffffffffffffffffffff), v827
    0x17c8: v17c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17dd: v17dd = AND v17c8(0xffffffffffffffffffffffffffffffffffffffff), v17c7
    0x17df: MSTORE v17af(0x0), v17dd
    0x17e0: v17e0(0x20) = CONST 
    0x17e2: v17e2(0x20) = ADD v17e0(0x20), v17af(0x0)
    0x17e5: MSTORE v17e2(0x20), v17ad(0x2)
    0x17e6: v17e6(0x20) = CONST 
    0x17e8: v17e8(0x40) = ADD v17e6(0x20), v17e2(0x20)
    0x17e9: v17e9(0x0) = CONST 
    0x17eb: v17eb = SHA3 v17e9(0x0), v17e8(0x40)
    0x17ec: v17ec = SLOAD v17eb
    0x17ed: v17ed(0x1c48) = CONST 
    0x17f3: v17f3(0xffffffff) = CONST 
    0x17f8: v17f8(0x1c48) = AND v17f3(0xffffffff), v17ed(0x1c48)
    0x17f9: v17f9_0 = CALLPRIVATE v17f8(0x1c48), v830, v17ec, v17a9(0x17fa)

    Begin block 0x17fa
    prev=[0x1743], succ=[0x83e]
    =================================
    0x17fb: v17fb(0x2) = CONST 
    0x17fd: v17fd(0x0) = CONST 
    0x1800: v1800(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1815: v1815 = AND v1800(0xffffffffffffffffffffffffffffffffffffffff), v827
    0x1816: v1816(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x182b: v182b = AND v1816(0xffffffffffffffffffffffffffffffffffffffff), v1815
    0x182d: MSTORE v17fd(0x0), v182b
    0x182e: v182e(0x20) = CONST 
    0x1830: v1830(0x20) = ADD v182e(0x20), v17fd(0x0)
    0x1833: MSTORE v1830(0x20), v17fb(0x2)
    0x1834: v1834(0x20) = CONST 
    0x1836: v1836(0x40) = ADD v1834(0x20), v1830(0x20)
    0x1837: v1837(0x0) = CONST 
    0x1839: v1839 = SHA3 v1837(0x0), v1836(0x40)
    0x183c: SSTORE v1839, v17f9_0
    0x183f: v183f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1854: v1854 = AND v183f(0xffffffffffffffffffffffffffffffffffffffff), v827
    0x1855: v1855(0xdb2d10a559cb6e14fee5a7a2d8c216314e11c22404e85a4f9af45f07c87192bb) = CONST 
    0x1877: v1877(0x40) = CONST 
    0x1879: v1879 = MLOAD v1877(0x40)
    0x187d: MSTORE v1879, v830
    0x187e: v187e(0x20) = CONST 
    0x1880: v1880 = ADD v187e(0x20), v1879
    0x1884: v1884(0x40) = CONST 
    0x1886: v1886 = MLOAD v1884(0x40)
    0x1889: v1889 = SUB v1880, v1886
    0x188b: LOG2 v1886, v1889, v1855(0xdb2d10a559cb6e14fee5a7a2d8c216314e11c22404e85a4f9af45f07c87192bb), v1854
    0x188e: JUMP v80a(0x83e)

    Begin block 0x83e
    prev=[0x17fa], succ=[]
    =================================
    0x83f: STOP 

}

function endDate()() public {
    Begin block 0x840
    prev=[], succ=[0x847, 0x84b]
    =================================
    0x841: v841 = CALLVALUE 
    0x842: v842 = ISZERO v841
    0x843: v843(0x84b) = CONST 
    0x846: JUMPI v843(0x84b), v842

    Begin block 0x847
    prev=[0x840], succ=[]
    =================================
    0x847: v847(0x0) = CONST 
    0x84a: REVERT v847(0x0), v847(0x0)

    Begin block 0x84b
    prev=[0x840], succ=[0x188f]
    =================================
    0x84c: v84c(0x853) = CONST 
    0x84f: v84f(0x188f) = CONST 
    0x852: JUMP v84f(0x188f)

    Begin block 0x188f
    prev=[0x84b], succ=[0x853]
    =================================
    0x1890: v1890(0x6) = CONST 
    0x1892: v1892 = SLOAD v1890(0x6)
    0x1894: JUMP v84c(0x853)

    Begin block 0x853
    prev=[0x188f], succ=[]
    =================================
    0x854: v854(0x40) = CONST 
    0x856: v856 = MLOAD v854(0x40)
    0x85a: MSTORE v856, v1892
    0x85b: v85b(0x20) = CONST 
    0x85d: v85d = ADD v85b(0x20), v856
    0x861: v861(0x40) = CONST 
    0x863: v863 = MLOAD v861(0x40)
    0x866: v866 = SUB v85d, v863
    0x868: RETURN v863, v866

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x869
    prev=[], succ=[0x870, 0x874]
    =================================
    0x86a: v86a = CALLVALUE 
    0x86b: v86b = ISZERO v86a
    0x86c: v86c(0x874) = CONST 
    0x86f: JUMPI v86c(0x874), v86b

    Begin block 0x870
    prev=[0x869], succ=[]
    =================================
    0x870: v870(0x0) = CONST 
    0x873: REVERT v870(0x0), v870(0x0)

    Begin block 0x874
    prev=[0x869], succ=[0x8ec]
    =================================
    0x875: v875(0x8ec) = CONST 
    0x878: v878(0x4) = CONST 
    0x87c: v87c = CALLDATALOAD v878(0x4)
    0x87d: v87d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x892: v892 = AND v87d(0xffffffffffffffffffffffffffffffffffffffff), v87c
    0x894: v894(0x20) = CONST 
    0x896: v896(0x24) = ADD v894(0x20), v878(0x4)
    0x89b: v89b = CALLDATALOAD v896(0x24)
    0x89d: v89d(0x20) = CONST 
    0x89f: v89f(0x44) = ADD v89d(0x20), v896(0x24)
    0x8a4: v8a4 = CALLDATALOAD v89f(0x44)
    0x8a6: v8a6(0x20) = CONST 
    0x8a8: v8a8(0x64) = ADD v8a6(0x20), v89f(0x44)
    0x8ab: v8ab = ADD v878(0x4), v8a4
    0x8ad: v8ad = CALLDATALOAD v8ab
    0x8af: v8af(0x20) = CONST 
    0x8b1: v8b1 = ADD v8af(0x20), v8ab
    0x8b5: v8b5(0x1f) = CONST 
    0x8b7: v8b7 = ADD v8b5(0x1f), v8ad
    0x8b8: v8b8(0x20) = CONST 
    0x8bc: v8bc = DIV v8b7, v8b8(0x20)
    0x8bd: v8bd = MUL v8bc, v8b8(0x20)
    0x8be: v8be(0x20) = CONST 
    0x8c0: v8c0 = ADD v8be(0x20), v8bd
    0x8c1: v8c1(0x40) = CONST 
    0x8c3: v8c3 = MLOAD v8c1(0x40)
    0x8c6: v8c6 = ADD v8c3, v8c0
    0x8c7: v8c7(0x40) = CONST 
    0x8c9: MSTORE v8c7(0x40), v8c6
    0x8d1: MSTORE v8c3, v8ad
    0x8d2: v8d2(0x20) = CONST 
    0x8d4: v8d4 = ADD v8d2(0x20), v8c3
    0x8da: CALLDATACOPY v8d4, v8b1, v8ad
    0x8dc: v8dc = ADD v8d4, v8ad
    0x8e8: v8e8(0x1895) = CONST 
    0x8eb: v8eb_0 = CALLPRIVATE v8e8(0x1895), v8c3, v89b, v892, v875(0x8ec)

    Begin block 0x8ec
    prev=[0x874], succ=[]
    =================================
    0x8ed: v8ed(0x40) = CONST 
    0x8ef: v8ef = MLOAD v8ed(0x40)
    0x8f2: v8f2 = ISZERO v8eb_0
    0x8f3: v8f3 = ISZERO v8f2
    0x8f4: v8f4 = ISZERO v8f3
    0x8f5: v8f5 = ISZERO v8f4
    0x8f7: MSTORE v8ef, v8f5
    0x8f8: v8f8(0x20) = CONST 
    0x8fa: v8fa = ADD v8f8(0x20), v8ef
    0x8fe: v8fe(0x40) = CONST 
    0x900: v900 = MLOAD v8fe(0x40)
    0x903: v903 = SUB v8fa, v900
    0x905: RETURN v900, v903

}

function allowance(address,address)() public {
    Begin block 0x906
    prev=[], succ=[0x90d, 0x911]
    =================================
    0x907: v907 = CALLVALUE 
    0x908: v908 = ISZERO v907
    0x909: v909(0x911) = CONST 
    0x90c: JUMPI v909(0x911), v908

    Begin block 0x90d
    prev=[0x906], succ=[]
    =================================
    0x90d: v90d(0x0) = CONST 
    0x910: REVERT v90d(0x0), v90d(0x0)

    Begin block 0x911
    prev=[0x906], succ=[0x1a13]
    =================================
    0x912: v912(0x95c) = CONST 
    0x915: v915(0x4) = CONST 
    0x919: v919 = CALLDATALOAD v915(0x4)
    0x91a: v91a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x92f: v92f = AND v91a(0xffffffffffffffffffffffffffffffffffffffff), v919
    0x931: v931(0x20) = CONST 
    0x933: v933(0x24) = ADD v931(0x20), v915(0x4)
    0x938: v938 = CALLDATALOAD v933(0x24)
    0x939: v939(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x94e: v94e = AND v939(0xffffffffffffffffffffffffffffffffffffffff), v938
    0x950: v950(0x20) = CONST 
    0x952: v952(0x44) = ADD v950(0x20), v933(0x24)
    0x958: v958(0x1a13) = CONST 
    0x95b: JUMP v958(0x1a13)

    Begin block 0x1a13
    prev=[0x911], succ=[0x95c]
    =================================
    0x1a14: v1a14(0x0) = CONST 
    0x1a16: v1a16(0x3) = CONST 
    0x1a18: v1a18(0x0) = CONST 
    0x1a1b: v1a1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a30: v1a30 = AND v1a1b(0xffffffffffffffffffffffffffffffffffffffff), v92f
    0x1a31: v1a31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a46: v1a46 = AND v1a31(0xffffffffffffffffffffffffffffffffffffffff), v1a30
    0x1a48: MSTORE v1a18(0x0), v1a46
    0x1a49: v1a49(0x20) = CONST 
    0x1a4b: v1a4b(0x20) = ADD v1a49(0x20), v1a18(0x0)
    0x1a4e: MSTORE v1a4b(0x20), v1a16(0x3)
    0x1a4f: v1a4f(0x20) = CONST 
    0x1a51: v1a51(0x40) = ADD v1a4f(0x20), v1a4b(0x20)
    0x1a52: v1a52(0x0) = CONST 
    0x1a54: v1a54 = SHA3 v1a52(0x0), v1a51(0x40)
    0x1a55: v1a55(0x0) = CONST 
    0x1a58: v1a58(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a6d: v1a6d = AND v1a58(0xffffffffffffffffffffffffffffffffffffffff), v94e
    0x1a6e: v1a6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a83: v1a83 = AND v1a6e(0xffffffffffffffffffffffffffffffffffffffff), v1a6d
    0x1a85: MSTORE v1a55(0x0), v1a83
    0x1a86: v1a86(0x20) = CONST 
    0x1a88: v1a88(0x20) = ADD v1a86(0x20), v1a55(0x0)
    0x1a8b: MSTORE v1a88(0x20), v1a54
    0x1a8c: v1a8c(0x20) = CONST 
    0x1a8e: v1a8e(0x40) = ADD v1a8c(0x20), v1a88(0x20)
    0x1a8f: v1a8f(0x0) = CONST 
    0x1a91: v1a91 = SHA3 v1a8f(0x0), v1a8e(0x40)
    0x1a92: v1a92 = SLOAD v1a91
    0x1a99: JUMP v912(0x95c)

    Begin block 0x95c
    prev=[0x1a13], succ=[]
    =================================
    0x95d: v95d(0x40) = CONST 
    0x95f: v95f = MLOAD v95d(0x40)
    0x963: MSTORE v95f, v1a92
    0x964: v964(0x20) = CONST 
    0x966: v966 = ADD v964(0x20), v95f
    0x96a: v96a(0x40) = CONST 
    0x96c: v96c = MLOAD v96a(0x40)
    0x96f: v96f = SUB v966, v96c
    0x971: RETURN v96c, v96f

}

function extendSaleTime()() public {
    Begin block 0x972
    prev=[], succ=[0x979, 0x97d]
    =================================
    0x973: v973 = CALLVALUE 
    0x974: v974 = ISZERO v973
    0x975: v975(0x97d) = CONST 
    0x978: JUMPI v975(0x97d), v974

    Begin block 0x979
    prev=[0x972], succ=[]
    =================================
    0x979: v979(0x0) = CONST 
    0x97c: REVERT v979(0x0), v979(0x0)

    Begin block 0x97d
    prev=[0x972], succ=[0x1a9a]
    =================================
    0x97e: v97e(0x985) = CONST 
    0x981: v981(0x1a9a) = CONST 
    0x984: JUMP v981(0x1a9a)

    Begin block 0x1a9a
    prev=[0x97d], succ=[0x1af2, 0x1af6]
    =================================
    0x1a9b: v1a9b(0x4) = CONST 
    0x1a9d: v1a9d(0x0) = CONST 
    0x1aa0: v1aa0 = SLOAD v1a9b(0x4)
    0x1aa2: v1aa2(0x100) = CONST 
    0x1aa5: v1aa5(0x1) = EXP v1aa2(0x100), v1a9d(0x0)
    0x1aa7: v1aa7 = DIV v1aa0, v1aa5(0x1)
    0x1aa8: v1aa8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1abd: v1abd = AND v1aa8(0xffffffffffffffffffffffffffffffffffffffff), v1aa7
    0x1abe: v1abe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ad3: v1ad3 = AND v1abe(0xffffffffffffffffffffffffffffffffffffffff), v1abd
    0x1ad4: v1ad4 = CALLER 
    0x1ad5: v1ad5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aea: v1aea = AND v1ad5(0xffffffffffffffffffffffffffffffffffffffff), v1ad4
    0x1aeb: v1aeb = EQ v1aea, v1ad3
    0x1aec: v1aec = ISZERO v1aeb
    0x1aed: v1aed = ISZERO v1aec
    0x1aee: v1aee(0x1af6) = CONST 
    0x1af1: JUMPI v1aee(0x1af6), v1aed

    Begin block 0x1af2
    prev=[0x1a9a], succ=[]
    =================================
    0x1af2: v1af2(0x0) = CONST 
    0x1af5: REVERT v1af2(0x0), v1af2(0x0)

    Begin block 0x1af6
    prev=[0x1a9a], succ=[0x1afe]
    =================================
    0x1af7: v1af7(0x1afe) = CONST 
    0x1afa: v1afa(0x129e) = CONST 
    0x1afd: v1afd_0 = CALLPRIVATE v1afa(0x129e), v1af7(0x1afe)

    Begin block 0x1afe
    prev=[0x1af6], succ=[0x1b06, 0x1b0a]
    =================================
    0x1aff: v1aff = ISZERO v1afd_0
    0x1b00: v1b00 = ISZERO v1aff
    0x1b01: v1b01 = ISZERO v1b00
    0x1b02: v1b02(0x1b0a) = CONST 
    0x1b05: JUMPI v1b02(0x1b0a), v1b01

    Begin block 0x1b06
    prev=[0x1afe], succ=[]
    =================================
    0x1b06: v1b06(0x0) = CONST 
    0x1b09: REVERT v1b06(0x0), v1b06(0x0)

    Begin block 0x1b0a
    prev=[0x1afe], succ=[0x1b22, 0x1b26]
    =================================
    0x1b0b: v1b0b(0xb) = CONST 
    0x1b0d: v1b0d(0x0) = CONST 
    0x1b10: v1b10 = SLOAD v1b0b(0xb)
    0x1b12: v1b12(0x100) = CONST 
    0x1b15: v1b15(0x1) = EXP v1b12(0x100), v1b0d(0x0)
    0x1b17: v1b17 = DIV v1b10, v1b15(0x1)
    0x1b18: v1b18(0xff) = CONST 
    0x1b1a: v1b1a = AND v1b18(0xff), v1b17
    0x1b1b: v1b1b = ISZERO v1b1a
    0x1b1c: v1b1c = ISZERO v1b1b
    0x1b1d: v1b1d = ISZERO v1b1c
    0x1b1e: v1b1e(0x1b26) = CONST 
    0x1b21: JUMPI v1b1e(0x1b26), v1b1d

    Begin block 0x1b22
    prev=[0x1b0a], succ=[]
    =================================
    0x1b22: v1b22(0x0) = CONST 
    0x1b25: REVERT v1b22(0x0), v1b22(0x0)

    Begin block 0x1b26
    prev=[0x1b0a], succ=[0x1b31]
    =================================
    0x1b27: v1b27(0xa) = CONST 
    0x1b29: v1b29 = SLOAD v1b27(0xa)
    0x1b2a: v1b2a(0x1b31) = CONST 
    0x1b2d: v1b2d(0x1c99) = CONST 
    0x1b30: v1b30_0 = CALLPRIVATE v1b2d(0x1c99), v1b2a(0x1b31)

    Begin block 0x1b31
    prev=[0x1b26], succ=[0x1b3d, 0x1b41]
    =================================
    0x1b32: v1b32(0x7) = CONST 
    0x1b34: v1b34 = SLOAD v1b32(0x7)
    0x1b35: v1b35 = SUB v1b34, v1b30_0
    0x1b36: v1b36 = LT v1b35, v1b29
    0x1b37: v1b37 = ISZERO v1b36
    0x1b38: v1b38 = ISZERO v1b37
    0x1b39: v1b39(0x1b41) = CONST 
    0x1b3c: JUMPI v1b39(0x1b41), v1b38

    Begin block 0x1b3d
    prev=[0x1b31], succ=[]
    =================================
    0x1b3d: v1b3d(0x0) = CONST 
    0x1b40: REVERT v1b3d(0x0), v1b3d(0x0)

    Begin block 0x1b41
    prev=[0x1b31], succ=[0x985]
    =================================
    0x1b42: v1b42(0x1) = CONST 
    0x1b44: v1b44(0xb) = CONST 
    0x1b46: v1b46(0x0) = CONST 
    0x1b48: v1b48(0x100) = CONST 
    0x1b4b: v1b4b(0x1) = EXP v1b48(0x100), v1b46(0x0)
    0x1b4d: v1b4d = SLOAD v1b44(0xb)
    0x1b4f: v1b4f(0xff) = CONST 
    0x1b51: v1b51(0xff) = MUL v1b4f(0xff), v1b4b(0x1)
    0x1b52: v1b52(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1b51(0xff)
    0x1b53: v1b53 = AND v1b52(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1b4d
    0x1b56: v1b56(0x0) = ISZERO v1b42(0x1)
    0x1b57: v1b57(0x1) = ISZERO v1b56(0x0)
    0x1b58: v1b58(0x1) = MUL v1b57(0x1), v1b4b(0x1)
    0x1b59: v1b59 = OR v1b58(0x1), v1b53
    0x1b5b: SSTORE v1b44(0xb), v1b59
    0x1b5d: v1b5d(0x4f1a00) = CONST 
    0x1b61: v1b61(0x6) = CONST 
    0x1b63: v1b63(0x0) = CONST 
    0x1b67: v1b67 = SLOAD v1b61(0x6)
    0x1b68: v1b68 = ADD v1b67, v1b5d(0x4f1a00)
    0x1b6e: SSTORE v1b61(0x6), v1b68
    0x1b70: JUMP v97e(0x985)

    Begin block 0x985
    prev=[0x1b41], succ=[]
    =================================
    0x986: STOP 

}

function transferOwnership(address)() public {
    Begin block 0x987
    prev=[], succ=[0x98e, 0x992]
    =================================
    0x988: v988 = CALLVALUE 
    0x989: v989 = ISZERO v988
    0x98a: v98a(0x992) = CONST 
    0x98d: JUMPI v98a(0x992), v989

    Begin block 0x98e
    prev=[0x987], succ=[]
    =================================
    0x98e: v98e(0x0) = CONST 
    0x991: REVERT v98e(0x0), v98e(0x0)

    Begin block 0x992
    prev=[0x987], succ=[0x9be]
    =================================
    0x993: v993(0x9be) = CONST 
    0x996: v996(0x4) = CONST 
    0x99a: v99a = CALLDATALOAD v996(0x4)
    0x99b: v99b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b0: v9b0 = AND v99b(0xffffffffffffffffffffffffffffffffffffffff), v99a
    0x9b2: v9b2(0x20) = CONST 
    0x9b4: v9b4(0x24) = ADD v9b2(0x20), v996(0x4)
    0x9ba: v9ba(0x1b71) = CONST 
    0x9bd: CALLPRIVATE v9ba(0x1b71), v9b0, v993(0x9be)

    Begin block 0x9be
    prev=[0x992], succ=[]
    =================================
    0x9bf: STOP 

}

function 0xbcf(vbcfarg0, vbcfarg1, vbcfarg2) private {
    Begin block 0xbcf
    prev=[], succ=[0xbda, 0xc5b]
    =================================
    0xbd0: vbd0(0x0) = CONST 
    0xbd4: vbd4 = EQ vbcfarg0, vbd0(0x0)
    0xbd6: vbd6(0xc5b) = CONST 
    0xbd9: JUMPI vbd6(0xc5b), vbd4

    Begin block 0xbda
    prev=[0xbcf], succ=[0xc5b]
    =================================
    0xbdb: vbdb(0x0) = CONST 
    0xbdd: vbdd(0x3) = CONST 
    0xbdf: vbdf(0x0) = CONST 
    0xbe1: vbe1 = CALLER 
    0xbe2: vbe2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbf7: vbf7 = AND vbe2(0xffffffffffffffffffffffffffffffffffffffff), vbe1
    0xbf8: vbf8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0d: vc0d = AND vbf8(0xffffffffffffffffffffffffffffffffffffffff), vbf7
    0xc0f: MSTORE vbdf(0x0), vc0d
    0xc10: vc10(0x20) = CONST 
    0xc12: vc12(0x20) = ADD vc10(0x20), vbdf(0x0)
    0xc15: MSTORE vc12(0x20), vbdd(0x3)
    0xc16: vc16(0x20) = CONST 
    0xc18: vc18(0x40) = ADD vc16(0x20), vc12(0x20)
    0xc19: vc19(0x0) = CONST 
    0xc1b: vc1b = SHA3 vc19(0x0), vc18(0x40)
    0xc1c: vc1c(0x0) = CONST 
    0xc1f: vc1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc34: vc34 = AND vc1f(0xffffffffffffffffffffffffffffffffffffffff), vbcfarg1
    0xc35: vc35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc4a: vc4a = AND vc35(0xffffffffffffffffffffffffffffffffffffffff), vc34
    0xc4c: MSTORE vc1c(0x0), vc4a
    0xc4d: vc4d(0x20) = CONST 
    0xc4f: vc4f(0x20) = ADD vc4d(0x20), vc1c(0x0)
    0xc52: MSTORE vc4f(0x20), vc1b
    0xc53: vc53(0x20) = CONST 
    0xc55: vc55(0x40) = ADD vc53(0x20), vc4f(0x20)
    0xc56: vc56(0x0) = CONST 
    0xc58: vc58 = SHA3 vc56(0x0), vc55(0x40)
    0xc59: vc59 = SLOAD vc58
    0xc5a: vc5a = EQ vc59, vbdb(0x0)
    0x659e: v659e(0xc5b) = CONST 
    0x65be: JUMP v659e(0xc5b)

    Begin block 0xc5b
    prev=[0xbcf, 0xbda], succ=[0xc62, 0xc66]
    =================================
    0xc5b_0x0: vc5b_0 = PHI vbd4, vc5a
    0xc5c: vc5c = ISZERO vc5b_0
    0xc5d: vc5d = ISZERO vc5c
    0xc5e: vc5e(0xc66) = CONST 
    0xc61: JUMPI vc5e(0xc66), vc5d

    Begin block 0xc62
    prev=[0xc5b], succ=[]
    =================================
    0xc62: vc62(0x0) = CONST 
    0xc65: REVERT vc62(0x0), vc62(0x0)

    Begin block 0xc66
    prev=[0xc5b], succ=[]
    =================================
    0xc68: vc68(0x3) = CONST 
    0xc6a: vc6a(0x0) = CONST 
    0xc6c: vc6c = CALLER 
    0xc6d: vc6d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc82: vc82 = AND vc6d(0xffffffffffffffffffffffffffffffffffffffff), vc6c
    0xc83: vc83(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc98: vc98 = AND vc83(0xffffffffffffffffffffffffffffffffffffffff), vc82
    0xc9a: MSTORE vc6a(0x0), vc98
    0xc9b: vc9b(0x20) = CONST 
    0xc9d: vc9d(0x20) = ADD vc9b(0x20), vc6a(0x0)
    0xca0: MSTORE vc9d(0x20), vc68(0x3)
    0xca1: vca1(0x20) = CONST 
    0xca3: vca3(0x40) = ADD vca1(0x20), vc9d(0x20)
    0xca4: vca4(0x0) = CONST 
    0xca6: vca6 = SHA3 vca4(0x0), vca3(0x40)
    0xca7: vca7(0x0) = CONST 
    0xcaa: vcaa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcbf: vcbf = AND vcaa(0xffffffffffffffffffffffffffffffffffffffff), vbcfarg1
    0xcc0: vcc0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd5: vcd5 = AND vcc0(0xffffffffffffffffffffffffffffffffffffffff), vcbf
    0xcd7: MSTORE vca7(0x0), vcd5
    0xcd8: vcd8(0x20) = CONST 
    0xcda: vcda(0x20) = ADD vcd8(0x20), vca7(0x0)
    0xcdd: MSTORE vcda(0x20), vca6
    0xcde: vcde(0x20) = CONST 
    0xce0: vce0(0x40) = ADD vcde(0x20), vcda(0x20)
    0xce1: vce1(0x0) = CONST 
    0xce3: vce3 = SHA3 vce1(0x0), vce0(0x40)
    0xce6: SSTORE vce3, vbcfarg0
    0xce9: vce9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcfe: vcfe = AND vce9(0xffffffffffffffffffffffffffffffffffffffff), vbcfarg1
    0xcff: vcff = CALLER 
    0xd00: vd00(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd15: vd15 = AND vd00(0xffffffffffffffffffffffffffffffffffffffff), vcff
    0xd16: vd16(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xd38: vd38(0x40) = CONST 
    0xd3a: vd3a = MLOAD vd38(0x40)
    0xd3e: MSTORE vd3a, vbcfarg0
    0xd3f: vd3f(0x20) = CONST 
    0xd41: vd41 = ADD vd3f(0x20), vd3a
    0xd45: vd45(0x40) = CONST 
    0xd47: vd47 = MLOAD vd45(0x40)
    0xd4a: vd4a = SUB vd41, vd47
    0xd4c: LOG3 vd47, vd4a, vd16(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vd15, vcfe
    0xd4d: vd4d(0x1) = CONST 
    0xd55: RETURNPRIVATE vbcfarg2, vd4d(0x1)

}

function 0xea6(vea6arg0) private {
    Begin block 0xea6
    prev=[], succ=[0xefe, 0xf02]
    =================================
    0xea7: vea7(0x4) = CONST 
    0xea9: vea9(0x0) = CONST 
    0xeac: veac = SLOAD vea7(0x4)
    0xeae: veae(0x100) = CONST 
    0xeb1: veb1(0x1) = EXP veae(0x100), vea9(0x0)
    0xeb3: veb3 = DIV veac, veb1(0x1)
    0xeb4: veb4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec9: vec9 = AND veb4(0xffffffffffffffffffffffffffffffffffffffff), veb3
    0xeca: veca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xedf: vedf = AND veca(0xffffffffffffffffffffffffffffffffffffffff), vec9
    0xee0: vee0 = CALLER 
    0xee1: vee1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef6: vef6 = AND vee1(0xffffffffffffffffffffffffffffffffffffffff), vee0
    0xef7: vef7 = EQ vef6, vedf
    0xef8: vef8 = ISZERO vef7
    0xef9: vef9 = ISZERO vef8
    0xefa: vefa(0xf02) = CONST 
    0xefd: JUMPI vefa(0xf02), vef9

    Begin block 0xefe
    prev=[0xea6], succ=[]
    =================================
    0xefe: vefe(0x0) = CONST 
    0xf01: REVERT vefe(0x0), vefe(0x0)

    Begin block 0xf02
    prev=[0xea6], succ=[0xf77, 0xf7b]
    =================================
    0xf03: vf03(0x8) = CONST 
    0xf05: vf05(0x0) = CONST 
    0xf08: vf08 = SLOAD vf03(0x8)
    0xf0a: vf0a(0x100) = CONST 
    0xf0d: vf0d(0x1) = EXP vf0a(0x100), vf05(0x0)
    0xf0f: vf0f = DIV vf08, vf0d(0x1)
    0xf10: vf10(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf25: vf25 = AND vf10(0xffffffffffffffffffffffffffffffffffffffff), vf0f
    0xf26: vf26(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf3b: vf3b = AND vf26(0xffffffffffffffffffffffffffffffffffffffff), vf25
    0xf3c: vf3c(0x8fc) = CONST 
    0xf3f: vf3f = ADDRESS 
    0xf40: vf40(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf55: vf55 = AND vf40(0xffffffffffffffffffffffffffffffffffffffff), vf3f
    0xf56: vf56 = BALANCE vf55
    0xf59: vf59 = ISZERO vf56
    0xf5a: vf5a = MUL vf59, vf3c(0x8fc)
    0xf5c: vf5c(0x40) = CONST 
    0xf5e: vf5e = MLOAD vf5c(0x40)
    0xf5f: vf5f(0x0) = CONST 
    0xf61: vf61(0x40) = CONST 
    0xf63: vf63 = MLOAD vf61(0x40)
    0xf66: vf66 = SUB vf5e, vf63
    0xf6b: vf6b = CALL vf5a, vf3b, vf56, vf63, vf66, vf63, vf5f(0x0)
    0xf71: vf71 = ISZERO vf6b
    0xf72: vf72 = ISZERO vf71
    0xf73: vf73(0xf7b) = CONST 
    0xf76: JUMPI vf73(0xf7b), vf72

    Begin block 0xf77
    prev=[0xf02], succ=[]
    =================================
    0xf77: vf77(0x0) = CONST 
    0xf7a: REVERT vf77(0x0), vf77(0x0)

    Begin block 0xf7b
    prev=[0xf02], succ=[]
    =================================
    0xf7c: RETURNPRIVATE vea6arg0

}

