// ---- Gigahorse recovered facts ----
// Contract: b05_contract_149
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
    prev=[], succ=[0xd, 0x41c38]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x32c38: v32c38(0x41c38) = CONST 
    0x32c58: JUMPI v32c38(0x41c38), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x42638]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x33638: v33638(0x42638) = CONST 
    0x33658: JUMPI v33638(0x42638), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x43038]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x34038: v34038(0x43038) = CONST 
    0x34058: JUMPI v34038(0x43038), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x43a38]
    =================================
    0x4d: v4d(0x18160ddd) = CONST 
    0x52: v52 = EQ v4d(0x18160ddd), v35
    0x34a38: v34a38(0x43a38) = CONST 
    0x34a58: JUMPI v34a38(0x43a38), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x44438]
    =================================
    0x58: v58(0x2195845f) = CONST 
    0x5d: v5d = EQ v58(0x2195845f), v35
    0x35438: v35438(0x44438) = CONST 
    0x35458: JUMPI v35438(0x44438), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x44e38]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0x35e38: v35e38(0x44e38) = CONST 
    0x35e58: JUMPI v35e38(0x44e38), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x45838]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x36838: v36838(0x45838) = CONST 
    0x36858: JUMPI v36838(0x45838), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x46238]
    =================================
    0x79: v79(0x3ccfd60b) = CONST 
    0x7e: v7e = EQ v79(0x3ccfd60b), v35
    0x37238: v37238(0x46238) = CONST 
    0x37258: JUMPI v37238(0x46238), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x46c38]
    =================================
    0x84: v84(0x42966c68) = CONST 
    0x89: v89 = EQ v84(0x42966c68), v35
    0x37c38: v37c38(0x46c38) = CONST 
    0x37c58: JUMPI v37c38(0x46c38), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x47638]
    =================================
    0x8f: v8f(0x68f8fc10) = CONST 
    0x94: v94 = EQ v8f(0x68f8fc10), v35
    0x38638: v38638(0x47638) = CONST 
    0x38658: JUMPI v38638(0x47638), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x48038]
    =================================
    0x9a: v9a(0x70a08231) = CONST 
    0x9f: v9f = EQ v9a(0x70a08231), v35
    0x39038: v39038(0x48038) = CONST 
    0x39058: JUMPI v39038(0x48038), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x48a38]
    =================================
    0xa5: va5(0x8a56f3ee) = CONST 
    0xaa: vaa = EQ va5(0x8a56f3ee), v35
    0x39a38: v39a38(0x48a38) = CONST 
    0x39a58: JUMPI v39a38(0x48a38), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x49438]
    =================================
    0xb0: vb0(0x95d89b41) = CONST 
    0xb5: vb5 = EQ vb0(0x95d89b41), v35
    0x3a438: v3a438(0x49438) = CONST 
    0x3a458: JUMPI v3a438(0x49438), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x49e38]
    =================================
    0xbb: vbb(0x9b1cbccc) = CONST 
    0xc0: vc0 = EQ vbb(0x9b1cbccc), v35
    0x3ae38: v3ae38(0x49e38) = CONST 
    0x3ae58: JUMPI v3ae38(0x49e38), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x4a838]
    =================================
    0xc6: vc6(0xa9059cbb) = CONST 
    0xcb: vcb = EQ vc6(0xa9059cbb), v35
    0x3b838: v3b838(0x4a838) = CONST 
    0x3b858: JUMPI v3b838(0x4a838), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x4b238]
    =================================
    0xd1: vd1(0xc108d542) = CONST 
    0xd6: vd6 = EQ vd1(0xc108d542), v35
    0x3c238: v3c238(0x4b238) = CONST 
    0x3c258: JUMPI v3c238(0x4b238), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x4bc38]
    =================================
    0xdc: vdc(0xc489744b) = CONST 
    0xe1: ve1 = EQ vdc(0xc489744b), v35
    0x3cc38: v3cc38(0x4bc38) = CONST 
    0x3cc58: JUMPI v3cc38(0x4bc38), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x4c638]
    =================================
    0xe7: ve7(0xcbcb2e23) = CONST 
    0xec: vec = EQ ve7(0xcbcb2e23), v35
    0x3d638: v3d638(0x4c638) = CONST 
    0x3d658: JUMPI v3d638(0x4c638), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x4d038]
    =================================
    0xf2: vf2(0xd207b7aa) = CONST 
    0xf7: vf7 = EQ vf2(0xd207b7aa), v35
    0x3e038: v3e038(0x4d038) = CONST 
    0x3e058: JUMPI v3e038(0x4d038), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x4da38]
    =================================
    0xfd: vfd(0xd8a54360) = CONST 
    0x102: v102 = EQ vfd(0xd8a54360), v35
    0x3ea38: v3ea38(0x4da38) = CONST 
    0x3ea58: JUMPI v3ea38(0x4da38), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x4e438]
    =================================
    0x108: v108(0xdd62ed3e) = CONST 
    0x10d: v10d = EQ v108(0xdd62ed3e), v35
    0x3f438: v3f438(0x4e438) = CONST 
    0x3f458: JUMPI v3f438(0x4e438), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x4ee38]
    =================================
    0x113: v113(0xefca2eed) = CONST 
    0x118: v118 = EQ v113(0xefca2eed), v35
    0x3fe38: v3fe38(0x4ee38) = CONST 
    0x3fe58: JUMPI v3fe38(0x4ee38), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x4f838]
    =================================
    0x11e: v11e(0xf2fde38b) = CONST 
    0x123: v123 = EQ v11e(0xf2fde38b), v35
    0x40838: v40838(0x4f838) = CONST 
    0x40858: JUMPI v40838(0x4f838), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x41c38, 0x50238]
    =================================
    0x129: v129(0xf9f92be4) = CONST 
    0x12e: v12e = EQ v129(0xf9f92be4), v35
    0x41238: v41238(0x50238) = CONST 
    0x41258: JUMPI v41238(0x50238), v12e

    Begin block 0x41c38
    prev=[0x0, 0x128], succ=[]
    =================================
    0x41c58: v41c58(0x133) = CONST 
    0x41c78: CALLPRIVATE v41c58(0x133)

    Begin block 0x50238
    prev=[0x128], succ=[]
    =================================
    0x50258: v50258(0x8fe) = CONST 
    0x50278: CALLPRIVATE v50258(0x8fe)

    Begin block 0x4f838
    prev=[0x11d], succ=[]
    =================================
    0x4f858: v4f858(0x8bb) = CONST 
    0x4f878: CALLPRIVATE v4f858(0x8bb)

    Begin block 0x4ee38
    prev=[0x112], succ=[]
    =================================
    0x4ee58: v4ee58(0x890) = CONST 
    0x4ee78: CALLPRIVATE v4ee58(0x890)

    Begin block 0x4e438
    prev=[0x107], succ=[]
    =================================
    0x4e458: v4e458(0x819) = CONST 
    0x4e478: CALLPRIVATE v4e458(0x819)

    Begin block 0x4da38
    prev=[0xfc], succ=[]
    =================================
    0x4da58: v4da58(0x7ee) = CONST 
    0x4da78: CALLPRIVATE v4da58(0x7ee)

    Begin block 0x4d038
    prev=[0xf1], succ=[]
    =================================
    0x4d058: v4d058(0x7c3) = CONST 
    0x4d078: CALLPRIVATE v4d058(0x7c3)

    Begin block 0x4c638
    prev=[0xe6], succ=[]
    =================================
    0x4c658: v4c658(0x798) = CONST 
    0x4c678: CALLPRIVATE v4c658(0x798)

    Begin block 0x4bc38
    prev=[0xdb], succ=[]
    =================================
    0x4bc58: v4bc58(0x721) = CONST 
    0x4bc78: CALLPRIVATE v4bc58(0x721)

    Begin block 0x4b238
    prev=[0xd0], succ=[]
    =================================
    0x4b258: v4b258(0x6f2) = CONST 
    0x4b278: CALLPRIVATE v4b258(0x6f2)

    Begin block 0x4a838
    prev=[0xc5], succ=[]
    =================================
    0x4a858: v4a858(0x68d) = CONST 
    0x4a878: CALLPRIVATE v4a858(0x68d)

    Begin block 0x49e38
    prev=[0xba], succ=[]
    =================================
    0x49e58: v49e58(0x65e) = CONST 
    0x49e78: CALLPRIVATE v49e58(0x65e)

    Begin block 0x49438
    prev=[0xaf], succ=[]
    =================================
    0x49458: v49458(0x5ce) = CONST 
    0x49478: CALLPRIVATE v49458(0x5ce)

    Begin block 0x48a38
    prev=[0xa4], succ=[]
    =================================
    0x48a58: v48a58(0x581) = CONST 
    0x48a78: CALLPRIVATE v48a58(0x581)

    Begin block 0x48038
    prev=[0x99], succ=[]
    =================================
    0x48058: v48058(0x52a) = CONST 
    0x48078: CALLPRIVATE v48058(0x52a)

    Begin block 0x47638
    prev=[0x8e], succ=[]
    =================================
    0x47658: v47658(0x4dd) = CONST 
    0x47678: CALLPRIVATE v47658(0x4dd)

    Begin block 0x46c38
    prev=[0x83], succ=[]
    =================================
    0x46c58: v46c58(0x4b0) = CONST 
    0x46c78: CALLPRIVATE v46c58(0x4b0)

    Begin block 0x46238
    prev=[0x78], succ=[]
    =================================
    0x46258: v46258(0x499) = CONST 
    0x46278: CALLPRIVATE v46258(0x499)

    Begin block 0x45838
    prev=[0x6d], succ=[]
    =================================
    0x45858: v45858(0x46e) = CONST 
    0x45878: CALLPRIVATE v45858(0x46e)

    Begin block 0x44e38
    prev=[0x62], succ=[]
    =================================
    0x44e58: v44e58(0x3e9) = CONST 
    0x44e78: CALLPRIVATE v44e58(0x3e9)

    Begin block 0x44438
    prev=[0x57], succ=[]
    =================================
    0x44458: v44458(0x38e) = CONST 
    0x44478: CALLPRIVATE v44458(0x38e)

    Begin block 0x43a38
    prev=[0x4c], succ=[]
    =================================
    0x43a58: v43a58(0x363) = CONST 
    0x43a78: CALLPRIVATE v43a58(0x363)

    Begin block 0x43038
    prev=[0x41], succ=[]
    =================================
    0x43058: v43058(0x2fe) = CONST 
    0x43078: CALLPRIVATE v43058(0x2fe)

    Begin block 0x42638
    prev=[0xd], succ=[]
    =================================
    0x42658: v42658(0x26e) = CONST 
    0x42678: CALLPRIVATE v42658(0x26e)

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
    0x3e7a: v3e7a(0x255) = CONST 
    0x3e9a: JUMP v3e7a(0x255)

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
    0x487a: v487a(0x269) = CONST 
    0x489a: JUMP v487a(0x269)

    Begin block 0x269
    prev=[0x255, 0x268], succ=[]
    =================================
    0x26d: STOP 

}

function 0x1450(v1450arg0) private {
    Begin block 0x1450
    prev=[], succ=[0x14ab, 0x14af]
    =================================
    0x1451: v1451(0x0) = CONST 
    0x1454: v1454(0x1) = CONST 
    0x1456: v1456(0x0) = CONST 
    0x1459: v1459 = SLOAD v1454(0x1)
    0x145b: v145b(0x100) = CONST 
    0x145e: v145e(0x1) = EXP v145b(0x100), v1456(0x0)
    0x1460: v1460 = DIV v1459, v145e(0x1)
    0x1461: v1461(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1476: v1476 = AND v1461(0xffffffffffffffffffffffffffffffffffffffff), v1460
    0x1477: v1477(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x148c: v148c = AND v1477(0xffffffffffffffffffffffffffffffffffffffff), v1476
    0x148d: v148d = CALLER 
    0x148e: v148e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14a3: v14a3 = AND v148e(0xffffffffffffffffffffffffffffffffffffffff), v148d
    0x14a4: v14a4 = EQ v14a3, v148c
    0x14a5: v14a5 = ISZERO v14a4
    0x14a6: v14a6 = ISZERO v14a5
    0x14a7: v14a7(0x14af) = CONST 
    0x14aa: JUMPI v14a7(0x14af), v14a6

    Begin block 0x14ab
    prev=[0x1450], succ=[]
    =================================
    0x14ab: v14ab(0x0) = CONST 
    0x14ae: REVERT v14ab(0x0), v14ab(0x0)

    Begin block 0x14af
    prev=[0x1450], succ=[0x152b, 0x1534]
    =================================
    0x14b0: v14b0 = ADDRESS 
    0x14b4: v14b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c9: v14c9 = AND v14b4(0xffffffffffffffffffffffffffffffffffffffff), v14b0
    0x14ca: v14ca = BALANCE v14c9
    0x14cd: v14cd(0x1) = CONST 
    0x14cf: v14cf(0x0) = CONST 
    0x14d2: v14d2 = SLOAD v14cd(0x1)
    0x14d4: v14d4(0x100) = CONST 
    0x14d7: v14d7(0x1) = EXP v14d4(0x100), v14cf(0x0)
    0x14d9: v14d9 = DIV v14d2, v14d7(0x1)
    0x14da: v14da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ef: v14ef = AND v14da(0xffffffffffffffffffffffffffffffffffffffff), v14d9
    0x14f0: v14f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1505: v1505 = AND v14f0(0xffffffffffffffffffffffffffffffffffffffff), v14ef
    0x1506: v1506(0x8fc) = CONST 
    0x150c: v150c = ISZERO v14ca
    0x150d: v150d = MUL v150c, v1506(0x8fc)
    0x150f: v150f(0x40) = CONST 
    0x1511: v1511 = MLOAD v150f(0x40)
    0x1512: v1512(0x0) = CONST 
    0x1514: v1514(0x40) = CONST 
    0x1516: v1516 = MLOAD v1514(0x40)
    0x1519: v1519 = SUB v1511, v1516
    0x151e: v151e = CALL v150d, v1505, v14ca, v1516, v1519, v1516, v1512(0x0)
    0x1524: v1524 = ISZERO v151e
    0x1526: v1526 = ISZERO v1524
    0x1527: v1527(0x1534) = CONST 
    0x152a: JUMPI v1527(0x1534), v1526

    Begin block 0x152b
    prev=[0x14af], succ=[]
    =================================
    0x152b: v152b = RETURNDATASIZE 
    0x152c: v152c(0x0) = CONST 
    0x152f: RETURNDATACOPY v152c(0x0), v152c(0x0), v152b
    0x1530: v1530 = RETURNDATASIZE 
    0x1531: v1531(0x0) = CONST 
    0x1533: REVERT v1531(0x0), v1530

    Begin block 0x1534
    prev=[0x14af], succ=[]
    =================================
    0x1538: RETURNPRIVATE v1450arg0

}

function 0x1dee(v1deearg0, v1deearg1) private {
    Begin block 0x1dee
    prev=[], succ=[0x1e46, 0x1e4a]
    =================================
    0x1def: v1def(0x1) = CONST 
    0x1df1: v1df1(0x0) = CONST 
    0x1df4: v1df4 = SLOAD v1def(0x1)
    0x1df6: v1df6(0x100) = CONST 
    0x1df9: v1df9(0x1) = EXP v1df6(0x100), v1df1(0x0)
    0x1dfb: v1dfb = DIV v1df4, v1df9(0x1)
    0x1dfc: v1dfc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e11: v1e11 = AND v1dfc(0xffffffffffffffffffffffffffffffffffffffff), v1dfb
    0x1e12: v1e12(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e27: v1e27 = AND v1e12(0xffffffffffffffffffffffffffffffffffffffff), v1e11
    0x1e28: v1e28 = CALLER 
    0x1e29: v1e29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e3e: v1e3e = AND v1e29(0xffffffffffffffffffffffffffffffffffffffff), v1e28
    0x1e3f: v1e3f = EQ v1e3e, v1e27
    0x1e40: v1e40 = ISZERO v1e3f
    0x1e41: v1e41 = ISZERO v1e40
    0x1e42: v1e42(0x1e4a) = CONST 
    0x1e45: JUMPI v1e42(0x1e4a), v1e41

    Begin block 0x1e46
    prev=[0x1dee], succ=[]
    =================================
    0x1e46: v1e46(0x0) = CONST 
    0x1e49: REVERT v1e46(0x0), v1e46(0x0)

    Begin block 0x1e4a
    prev=[0x1dee], succ=[0x1e81, 0x1959e]
    =================================
    0x1e4b: v1e4b(0x0) = CONST 
    0x1e4d: v1e4d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e62: v1e62(0x0) = AND v1e4d(0xffffffffffffffffffffffffffffffffffffffff), v1e4b(0x0)
    0x1e64: v1e64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e79: v1e79 = AND v1e64(0xffffffffffffffffffffffffffffffffffffffff), v1deearg0
    0x1e7a: v1e7a = EQ v1e79, v1e62(0x0)
    0x1e7b: v1e7b = ISZERO v1e7a
    0x1e7c: v1e7c = ISZERO v1e7b
    0x1e7d: v1e7d(0x1959e) = CONST 
    0x1e80: JUMPI v1e7d(0x1959e), v1e7c

    Begin block 0x1e81
    prev=[0x1e4a], succ=[0x195c0]
    =================================
    0x1e82: v1e82(0x1) = CONST 
    0x1e84: v1e84(0x0) = CONST 
    0x1e86: v1e86(0x100) = CONST 
    0x1e89: v1e89(0x1) = EXP v1e86(0x100), v1e84(0x0)
    0x1e8b: v1e8b = SLOAD v1e82(0x1)
    0x1e8d: v1e8d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ea2: v1ea2(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1e8d(0xffffffffffffffffffffffffffffffffffffffff), v1e89(0x1)
    0x1ea3: v1ea3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1ea2(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ea4: v1ea4 = AND v1ea3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1e8b
    0x1ea7: v1ea7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ebc: v1ebc = AND v1ea7(0xffffffffffffffffffffffffffffffffffffffff), v1deearg0
    0x1ebd: v1ebd = MUL v1ebc, v1e89(0x1)
    0x1ebe: v1ebe = OR v1ebd, v1ea4
    0x1ec0: SSTORE v1e82(0x1), v1ebe
    0xca7a: vca7a(0x195c0) = CONST 
    0xca9a: JUMP vca7a(0x195c0)

    Begin block 0x195c0
    prev=[0x1e81], succ=[]
    =================================
    0x195c2: RETURNPRIVATE v1deearg1

    Begin block 0x1959e
    prev=[0x1e4a], succ=[]
    =================================
    0x195a0: RETURNPRIVATE v1deearg1

}

function 0x1ee5(v1ee5arg0, v1ee5arg1, v1ee5arg2) private {
    Begin block 0x1ee5
    prev=[], succ=[0x1ef7, 0x1ef8]
    =================================
    0x1ee6: v1ee6(0x0) = CONST 
    0x1eea: v1eea = ADD v1ee5arg1, v1ee5arg0
    0x1eef: v1eef = LT v1eea, v1ee5arg1
    0x1ef0: v1ef0 = ISZERO v1eef
    0x1ef1: v1ef1 = ISZERO v1ef0
    0x1ef2: v1ef2 = ISZERO v1ef1
    0x1ef3: v1ef3(0x1ef8) = CONST 
    0x1ef6: JUMPI v1ef3(0x1ef8), v1ef2

    Begin block 0x1ef7
    prev=[0x1ee5], succ=[]
    =================================
    0x1ef7: THROW 

    Begin block 0x1ef8
    prev=[0x1ee5], succ=[]
    =================================
    0x1f00: RETURNPRIVATE v1ee5arg2, v1eea

}

function 0x1f01(v1f01arg0, v1f01arg1, v1f01arg2) private {
    Begin block 0x1f01
    prev=[], succ=[0x1f0e, 0x1f0f]
    =================================
    0x1f02: v1f02(0x0) = CONST 
    0x1f06: v1f06 = GT v1f01arg0, v1f01arg1
    0x1f07: v1f07 = ISZERO v1f06
    0x1f08: v1f08 = ISZERO v1f07
    0x1f09: v1f09 = ISZERO v1f08
    0x1f0a: v1f0a(0x1f0f) = CONST 
    0x1f0d: JUMPI v1f0a(0x1f0f), v1f09

    Begin block 0x1f0e
    prev=[0x1f01], succ=[]
    =================================
    0x1f0e: THROW 

    Begin block 0x1f0f
    prev=[0x1f01], succ=[]
    =================================
    0x1f12: v1f12 = SUB v1f01arg1, v1f01arg0
    0x1f19: RETURNPRIVATE v1f01arg2, v1f12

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
    prev=[0x26e], succ=[0xc63]
    =================================
    0x27c: v27c(0x283) = CONST 
    0x27f: v27f(0xc63) = CONST 
    0x282: JUMP v27f(0xc63)

    Begin block 0xc63
    prev=[0x27a], succ=[0x283]
    =================================
    0xc64: vc64(0x40) = CONST 
    0xc67: vc67 = MLOAD vc64(0x40)
    0xc6a: vc6a = ADD vc67, vc64(0x40)
    0xc6b: vc6b(0x40) = CONST 
    0xc6d: MSTORE vc6b(0x40), vc6a
    0xc6f: vc6f(0x7) = CONST 
    0xc72: MSTORE vc67, vc6f(0x7)
    0xc73: vc73(0x20) = CONST 
    0xc75: vc75 = ADD vc73(0x20), vc67
    0xc76: vc76(0x5356436861696e00000000000000000000000000000000000000000000000000) = CONST 
    0xc98: MSTORE vc75, vc76(0x5356436861696e00000000000000000000000000000000000000000000000000)
    0xc9b: JUMP v27c(0x283)

    Begin block 0x283
    prev=[0xc63], succ=[0x2a8]
    =================================
    0x284: v284(0x40) = CONST 
    0x286: v286 = MLOAD v284(0x40)
    0x289: v289(0x20) = CONST 
    0x28b: v28b = ADD v289(0x20), v286
    0x28e: v28e = SUB v28b, v286
    0x290: MSTORE v286, v28e
    0x294: v294 = MLOAD vc67
    0x296: MSTORE v28b, v294
    0x297: v297(0x20) = CONST 
    0x299: v299 = ADD v297(0x20), v28b
    0x29d: v29d = MLOAD vc67
    0x29f: v29f(0x20) = CONST 
    0x2a1: v2a1 = ADD v29f(0x20), vc67
    0x2a6: v2a6(0x0) = CONST 
    0x527a: v527a(0x2a8) = CONST 
    0x529a: JUMP v527a(0x2a8)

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
    0x5c7a: v5c7a(0x2f0) = CONST 
    0x5c9a: JUMP v5c7a(0x2f0)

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
    0x345: v345(0xc9c) = CONST 
    0x348: v348_0 = CALLPRIVATE v345(0xc9c), v339, v32f, v30c(0x349)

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
    prev=[0x363], succ=[0xe2a]
    =================================
    0x371: v371(0x378) = CONST 
    0x374: v374(0xe2a) = CONST 
    0x377: JUMP v374(0xe2a)

    Begin block 0xe2a
    prev=[0x36f], succ=[0x378]
    =================================
    0xe2b: ve2b(0x5) = CONST 
    0xe2d: ve2d = SLOAD ve2b(0x5)
    0xe2f: JUMP v371(0x378)

    Begin block 0x378
    prev=[0xe2a], succ=[]
    =================================
    0x379: v379(0x40) = CONST 
    0x37b: v37b = MLOAD v379(0x40)
    0x37f: MSTORE v37b, ve2d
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
    prev=[0x38e], succ=[0xe30]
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
    0x3cb: v3cb(0xe30) = CONST 
    0x3ce: JUMP v3cb(0xe30)

    Begin block 0xe30
    prev=[0x39a], succ=[0xe8d, 0xe91]
    =================================
    0xe31: ve31(0x0) = CONST 
    0xe34: ve34(0x0) = CONST 
    0xe36: ve36(0x1) = CONST 
    0xe38: ve38(0x0) = CONST 
    0xe3b: ve3b = SLOAD ve36(0x1)
    0xe3d: ve3d(0x100) = CONST 
    0xe40: ve40(0x1) = EXP ve3d(0x100), ve38(0x0)
    0xe42: ve42 = DIV ve3b, ve40(0x1)
    0xe43: ve43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe58: ve58 = AND ve43(0xffffffffffffffffffffffffffffffffffffffff), ve42
    0xe59: ve59(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe6e: ve6e = AND ve59(0xffffffffffffffffffffffffffffffffffffffff), ve58
    0xe6f: ve6f = CALLER 
    0xe70: ve70(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe85: ve85 = AND ve70(0xffffffffffffffffffffffffffffffffffffffff), ve6f
    0xe86: ve86 = EQ ve85, ve6e
    0xe87: ve87 = ISZERO ve86
    0xe88: ve88 = ISZERO ve87
    0xe89: ve89(0xe91) = CONST 
    0xe8c: JUMPI ve89(0xe91), ve88

    Begin block 0xe8d
    prev=[0xe30], succ=[]
    =================================
    0xe8d: ve8d(0x0) = CONST 
    0xe90: REVERT ve8d(0x0), ve8d(0x0)

    Begin block 0xe91
    prev=[0xe30], succ=[0xf2b, 0xf2f]
    =================================
    0xe96: ve96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeab: veab = AND ve96(0xffffffffffffffffffffffffffffffffffffffff), v3bf
    0xeac: veac(0x70a08231) = CONST 
    0xeb1: veb1 = ADDRESS 
    0xeb2: veb2(0x40) = CONST 
    0xeb4: veb4 = MLOAD veb2(0x40)
    0xeb6: veb6(0xffffffff) = CONST 
    0xebb: vebb(0x70a08231) = AND veb6(0xffffffff), veac(0x70a08231)
    0xebc: vebc(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xeda: veda(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL vebc(0x100000000000000000000000000000000000000000000000000000000), vebb(0x70a08231)
    0xedc: MSTORE veb4, veda(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0xedd: vedd(0x4) = CONST 
    0xedf: vedf = ADD vedd(0x4), veb4
    0xee2: vee2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef7: vef7 = AND vee2(0xffffffffffffffffffffffffffffffffffffffff), veb1
    0xef8: vef8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf0d: vf0d = AND vef8(0xffffffffffffffffffffffffffffffffffffffff), vef7
    0xf0f: MSTORE vedf, vf0d
    0xf10: vf10(0x20) = CONST 
    0xf12: vf12 = ADD vf10(0x20), vedf
    0xf16: vf16(0x20) = CONST 
    0xf18: vf18(0x40) = CONST 
    0xf1a: vf1a = MLOAD vf18(0x40)
    0xf1d: vf1d = SUB vf12, vf1a
    0xf1f: vf1f(0x0) = CONST 
    0xf23: vf23 = EXTCODESIZE veab
    0xf24: vf24 = ISZERO vf23
    0xf26: vf26 = ISZERO vf24
    0xf27: vf27(0xf2f) = CONST 
    0xf2a: JUMPI vf27(0xf2f), vf26

    Begin block 0xf2b
    prev=[0xe91], succ=[]
    =================================
    0xf2b: vf2b(0x0) = CONST 
    0xf2e: REVERT vf2b(0x0), vf2b(0x0)

    Begin block 0xf2f
    prev=[0xe91], succ=[0xf3a, 0xf43]
    =================================
    0xf31: vf31 = GAS 
    0xf32: vf32 = CALL vf31, veab, vf1f(0x0), vf1a, vf1d, vf1a, vf16(0x20)
    0xf33: vf33 = ISZERO vf32
    0xf35: vf35 = ISZERO vf33
    0xf36: vf36(0xf43) = CONST 
    0xf39: JUMPI vf36(0xf43), vf35

    Begin block 0xf3a
    prev=[0xf2f], succ=[]
    =================================
    0xf3a: vf3a = RETURNDATASIZE 
    0xf3b: vf3b(0x0) = CONST 
    0xf3e: RETURNDATACOPY vf3b(0x0), vf3b(0x0), vf3a
    0xf3f: vf3f = RETURNDATASIZE 
    0xf40: vf40(0x0) = CONST 
    0xf42: REVERT vf40(0x0), vf3f

    Begin block 0xf43
    prev=[0xf2f], succ=[0xf55, 0xf59]
    =================================
    0xf48: vf48(0x40) = CONST 
    0xf4a: vf4a = MLOAD vf48(0x40)
    0xf4b: vf4b = RETURNDATASIZE 
    0xf4c: vf4c(0x20) = CONST 
    0xf4f: vf4f = LT vf4b, vf4c(0x20)
    0xf50: vf50 = ISZERO vf4f
    0xf51: vf51(0xf59) = CONST 
    0xf54: JUMPI vf51(0xf59), vf50

    Begin block 0xf55
    prev=[0xf43], succ=[]
    =================================
    0xf55: vf55(0x0) = CONST 
    0xf58: REVERT vf55(0x0), vf55(0x0)

    Begin block 0xf59
    prev=[0xf43], succ=[0x102d, 0x1031]
    =================================
    0xf5b: vf5b = ADD vf4a, vf4b
    0xf5f: vf5f = MLOAD vf4a
    0xf61: vf61(0x20) = CONST 
    0xf63: vf63 = ADD vf61(0x20), vf4a
    0xf6e: vf6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf83: vf83 = AND vf6e(0xffffffffffffffffffffffffffffffffffffffff), v3bf
    0xf84: vf84(0xa9059cbb) = CONST 
    0xf89: vf89(0x1) = CONST 
    0xf8b: vf8b(0x0) = CONST 
    0xf8e: vf8e = SLOAD vf89(0x1)
    0xf90: vf90(0x100) = CONST 
    0xf93: vf93(0x1) = EXP vf90(0x100), vf8b(0x0)
    0xf95: vf95 = DIV vf8e, vf93(0x1)
    0xf96: vf96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfab: vfab = AND vf96(0xffffffffffffffffffffffffffffffffffffffff), vf95
    0xfad: vfad(0x40) = CONST 
    0xfaf: vfaf = MLOAD vfad(0x40)
    0xfb1: vfb1(0xffffffff) = CONST 
    0xfb6: vfb6(0xa9059cbb) = AND vfb1(0xffffffff), vf84(0xa9059cbb)
    0xfb7: vfb7(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xfd5: vfd5(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL vfb7(0x100000000000000000000000000000000000000000000000000000000), vfb6(0xa9059cbb)
    0xfd7: MSTORE vfaf, vfd5(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xfd8: vfd8(0x4) = CONST 
    0xfda: vfda = ADD vfd8(0x4), vfaf
    0xfdd: vfdd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xff2: vff2 = AND vfdd(0xffffffffffffffffffffffffffffffffffffffff), vfab
    0xff3: vff3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1008: v1008 = AND vff3(0xffffffffffffffffffffffffffffffffffffffff), vff2
    0x100a: MSTORE vfda, v1008
    0x100b: v100b(0x20) = CONST 
    0x100d: v100d = ADD v100b(0x20), vfda
    0x1010: MSTORE v100d, vf5f
    0x1011: v1011(0x20) = CONST 
    0x1013: v1013 = ADD v1011(0x20), v100d
    0x1018: v1018(0x20) = CONST 
    0x101a: v101a(0x40) = CONST 
    0x101c: v101c = MLOAD v101a(0x40)
    0x101f: v101f = SUB v1013, v101c
    0x1021: v1021(0x0) = CONST 
    0x1025: v1025 = EXTCODESIZE vf83
    0x1026: v1026 = ISZERO v1025
    0x1028: v1028 = ISZERO v1026
    0x1029: v1029(0x1031) = CONST 
    0x102c: JUMPI v1029(0x1031), v1028

    Begin block 0x102d
    prev=[0xf59], succ=[]
    =================================
    0x102d: v102d(0x0) = CONST 
    0x1030: REVERT v102d(0x0), v102d(0x0)

    Begin block 0x1031
    prev=[0xf59], succ=[0x103c, 0x1045]
    =================================
    0x1033: v1033 = GAS 
    0x1034: v1034 = CALL v1033, vf83, v1021(0x0), v101c, v101f, v101c, v1018(0x20)
    0x1035: v1035 = ISZERO v1034
    0x1037: v1037 = ISZERO v1035
    0x1038: v1038(0x1045) = CONST 
    0x103b: JUMPI v1038(0x1045), v1037

    Begin block 0x103c
    prev=[0x1031], succ=[]
    =================================
    0x103c: v103c = RETURNDATASIZE 
    0x103d: v103d(0x0) = CONST 
    0x1040: RETURNDATACOPY v103d(0x0), v103d(0x0), v103c
    0x1041: v1041 = RETURNDATASIZE 
    0x1042: v1042(0x0) = CONST 
    0x1044: REVERT v1042(0x0), v1041

    Begin block 0x1045
    prev=[0x1031], succ=[0x1057, 0x105b]
    =================================
    0x104a: v104a(0x40) = CONST 
    0x104c: v104c = MLOAD v104a(0x40)
    0x104d: v104d = RETURNDATASIZE 
    0x104e: v104e(0x20) = CONST 
    0x1051: v1051 = LT v104d, v104e(0x20)
    0x1052: v1052 = ISZERO v1051
    0x1053: v1053(0x105b) = CONST 
    0x1056: JUMPI v1053(0x105b), v1052

    Begin block 0x1057
    prev=[0x1045], succ=[]
    =================================
    0x1057: v1057(0x0) = CONST 
    0x105a: REVERT v1057(0x0), v1057(0x0)

    Begin block 0x105b
    prev=[0x1045], succ=[0x3cf]
    =================================
    0x105d: v105d = ADD v104c, v104d
    0x1061: v1061 = MLOAD v104c
    0x1063: v1063(0x20) = CONST 
    0x1065: v1065 = ADD v1063(0x20), v104c
    0x1074: JUMP v39c(0x3cf)

    Begin block 0x3cf
    prev=[0x105b], succ=[]
    =================================
    0x3d0: v3d0(0x40) = CONST 
    0x3d2: v3d2 = MLOAD v3d0(0x40)
    0x3d5: v3d5 = ISZERO v1061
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
    prev=[0x3e9], succ=[0x1075]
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
    0x450: v450(0x1075) = CONST 
    0x453: JUMP v450(0x1075)

    Begin block 0x1075
    prev=[0x3f5], succ=[0x108b, 0x108c]
    =================================
    0x1076: v1076(0x0) = CONST 
    0x1078: v1078(0x60) = CONST 
    0x107a: v107a(0x4) = CONST 
    0x107d: v107d(0x64) = ADD v1078(0x60), v107a(0x4)
    0x107e: v107e(0x0) = CONST 
    0x1080: v1080 = CALLDATASIZE 
    0x1083: v1083 = LT v1080, v107d(0x64)
    0x1084: v1084 = ISZERO v1083
    0x1085: v1085 = ISZERO v1084
    0x1086: v1086 = ISZERO v1085
    0x1087: v1087(0x108c) = CONST 
    0x108a: JUMPI v1087(0x108c), v1086

    Begin block 0x108b
    prev=[0x1075], succ=[]
    =================================
    0x108b: THROW 

    Begin block 0x108c
    prev=[0x1075], succ=[0x10c4, 0x10c8]
    =================================
    0x108d: v108d(0x0) = CONST 
    0x108f: v108f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10a4: v10a4(0x0) = AND v108f(0xffffffffffffffffffffffffffffffffffffffff), v108d(0x0)
    0x10a6: v10a6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10bb: v10bb = AND v10a6(0xffffffffffffffffffffffffffffffffffffffff), v43a
    0x10bc: v10bc = EQ v10bb, v10a4(0x0)
    0x10bd: v10bd = ISZERO v10bc
    0x10be: v10be = ISZERO v10bd
    0x10bf: v10bf = ISZERO v10be
    0x10c0: v10c0(0x10c8) = CONST 
    0x10c3: JUMPI v10c0(0x10c8), v10bf

    Begin block 0x10c4
    prev=[0x108c], succ=[]
    =================================
    0x10c4: v10c4(0x0) = CONST 
    0x10c7: REVERT v10c4(0x0), v10c4(0x0)

    Begin block 0x10c8
    prev=[0x108c], succ=[0x1112, 0x1116]
    =================================
    0x10c9: v10c9(0x2) = CONST 
    0x10cb: v10cb(0x0) = CONST 
    0x10ce: v10ce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10e3: v10e3 = AND v10ce(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x10e4: v10e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f9: v10f9 = AND v10e4(0xffffffffffffffffffffffffffffffffffffffff), v10e3
    0x10fb: MSTORE v10cb(0x0), v10f9
    0x10fc: v10fc(0x20) = CONST 
    0x10fe: v10fe(0x20) = ADD v10fc(0x20), v10cb(0x0)
    0x1101: MSTORE v10fe(0x20), v10c9(0x2)
    0x1102: v1102(0x20) = CONST 
    0x1104: v1104(0x40) = ADD v1102(0x20), v10fe(0x20)
    0x1105: v1105(0x0) = CONST 
    0x1107: v1107 = SHA3 v1105(0x0), v1104(0x40)
    0x1108: v1108 = SLOAD v1107
    0x110a: v110a = GT v444, v1108
    0x110b: v110b = ISZERO v110a
    0x110c: v110c = ISZERO v110b
    0x110d: v110d = ISZERO v110c
    0x110e: v110e(0x1116) = CONST 
    0x1111: JUMPI v110e(0x1116), v110d

    Begin block 0x1112
    prev=[0x10c8], succ=[]
    =================================
    0x1112: v1112(0x0) = CONST 
    0x1115: REVERT v1112(0x0), v1112(0x0)

    Begin block 0x1116
    prev=[0x10c8], succ=[0x119d, 0x11a1]
    =================================
    0x1117: v1117(0x3) = CONST 
    0x1119: v1119(0x0) = CONST 
    0x111c: v111c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1131: v1131 = AND v111c(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x1132: v1132(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1147: v1147 = AND v1132(0xffffffffffffffffffffffffffffffffffffffff), v1131
    0x1149: MSTORE v1119(0x0), v1147
    0x114a: v114a(0x20) = CONST 
    0x114c: v114c(0x20) = ADD v114a(0x20), v1119(0x0)
    0x114f: MSTORE v114c(0x20), v1117(0x3)
    0x1150: v1150(0x20) = CONST 
    0x1152: v1152(0x40) = ADD v1150(0x20), v114c(0x20)
    0x1153: v1153(0x0) = CONST 
    0x1155: v1155 = SHA3 v1153(0x0), v1152(0x40)
    0x1156: v1156(0x0) = CONST 
    0x1158: v1158 = CALLER 
    0x1159: v1159(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x116e: v116e = AND v1159(0xffffffffffffffffffffffffffffffffffffffff), v1158
    0x116f: v116f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1184: v1184 = AND v116f(0xffffffffffffffffffffffffffffffffffffffff), v116e
    0x1186: MSTORE v1156(0x0), v1184
    0x1187: v1187(0x20) = CONST 
    0x1189: v1189(0x20) = ADD v1187(0x20), v1156(0x0)
    0x118c: MSTORE v1189(0x20), v1155
    0x118d: v118d(0x20) = CONST 
    0x118f: v118f(0x40) = ADD v118d(0x20), v1189(0x20)
    0x1190: v1190(0x0) = CONST 
    0x1192: v1192 = SHA3 v1190(0x0), v118f(0x40)
    0x1193: v1193 = SLOAD v1192
    0x1195: v1195 = GT v444, v1193
    0x1196: v1196 = ISZERO v1195
    0x1197: v1197 = ISZERO v1196
    0x1198: v1198 = ISZERO v1197
    0x1199: v1199(0x11a1) = CONST 
    0x119c: JUMPI v1199(0x11a1), v1198

    Begin block 0x119d
    prev=[0x1116], succ=[]
    =================================
    0x119d: v119d(0x0) = CONST 
    0x11a0: REVERT v119d(0x0), v119d(0x0)

    Begin block 0x11a1
    prev=[0x1116], succ=[0x11f3]
    =================================
    0x11a2: v11a2(0x11f3) = CONST 
    0x11a6: v11a6(0x2) = CONST 
    0x11a8: v11a8(0x0) = CONST 
    0x11ab: v11ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c0: v11c0 = AND v11ab(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x11c1: v11c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11d6: v11d6 = AND v11c1(0xffffffffffffffffffffffffffffffffffffffff), v11c0
    0x11d8: MSTORE v11a8(0x0), v11d6
    0x11d9: v11d9(0x20) = CONST 
    0x11db: v11db(0x20) = ADD v11d9(0x20), v11a8(0x0)
    0x11de: MSTORE v11db(0x20), v11a6(0x2)
    0x11df: v11df(0x20) = CONST 
    0x11e1: v11e1(0x40) = ADD v11df(0x20), v11db(0x20)
    0x11e2: v11e2(0x0) = CONST 
    0x11e4: v11e4 = SHA3 v11e2(0x0), v11e1(0x40)
    0x11e5: v11e5 = SLOAD v11e4
    0x11e6: v11e6(0x1f01) = CONST 
    0x11ec: v11ec(0xffffffff) = CONST 
    0x11f1: v11f1(0x1f01) = AND v11ec(0xffffffff), v11e6(0x1f01)
    0x11f2: v11f2_0 = CALLPRIVATE v11f1(0x1f01), v444, v11e5, v11a2(0x11f3)

    Begin block 0x11f3
    prev=[0x11a1], succ=[0x12c5]
    =================================
    0x11f4: v11f4(0x2) = CONST 
    0x11f6: v11f6(0x0) = CONST 
    0x11f9: v11f9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x120e: v120e = AND v11f9(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x120f: v120f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1224: v1224 = AND v120f(0xffffffffffffffffffffffffffffffffffffffff), v120e
    0x1226: MSTORE v11f6(0x0), v1224
    0x1227: v1227(0x20) = CONST 
    0x1229: v1229(0x20) = ADD v1227(0x20), v11f6(0x0)
    0x122c: MSTORE v1229(0x20), v11f4(0x2)
    0x122d: v122d(0x20) = CONST 
    0x122f: v122f(0x40) = ADD v122d(0x20), v1229(0x20)
    0x1230: v1230(0x0) = CONST 
    0x1232: v1232 = SHA3 v1230(0x0), v122f(0x40)
    0x1235: SSTORE v1232, v11f2_0
    0x1237: v1237(0x12c5) = CONST 
    0x123b: v123b(0x3) = CONST 
    0x123d: v123d(0x0) = CONST 
    0x1240: v1240(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1255: v1255 = AND v1240(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x1256: v1256(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x126b: v126b = AND v1256(0xffffffffffffffffffffffffffffffffffffffff), v1255
    0x126d: MSTORE v123d(0x0), v126b
    0x126e: v126e(0x20) = CONST 
    0x1270: v1270(0x20) = ADD v126e(0x20), v123d(0x0)
    0x1273: MSTORE v1270(0x20), v123b(0x3)
    0x1274: v1274(0x20) = CONST 
    0x1276: v1276(0x40) = ADD v1274(0x20), v1270(0x20)
    0x1277: v1277(0x0) = CONST 
    0x1279: v1279 = SHA3 v1277(0x0), v1276(0x40)
    0x127a: v127a(0x0) = CONST 
    0x127c: v127c = CALLER 
    0x127d: v127d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1292: v1292 = AND v127d(0xffffffffffffffffffffffffffffffffffffffff), v127c
    0x1293: v1293(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12a8: v12a8 = AND v1293(0xffffffffffffffffffffffffffffffffffffffff), v1292
    0x12aa: MSTORE v127a(0x0), v12a8
    0x12ab: v12ab(0x20) = CONST 
    0x12ad: v12ad(0x20) = ADD v12ab(0x20), v127a(0x0)
    0x12b0: MSTORE v12ad(0x20), v1279
    0x12b1: v12b1(0x20) = CONST 
    0x12b3: v12b3(0x40) = ADD v12b1(0x20), v12ad(0x20)
    0x12b4: v12b4(0x0) = CONST 
    0x12b6: v12b6 = SHA3 v12b4(0x0), v12b3(0x40)
    0x12b7: v12b7 = SLOAD v12b6
    0x12b8: v12b8(0x1f01) = CONST 
    0x12be: v12be(0xffffffff) = CONST 
    0x12c3: v12c3(0x1f01) = AND v12be(0xffffffff), v12b8(0x1f01)
    0x12c4: v12c4_0 = CALLPRIVATE v12c3(0x1f01), v444, v12b7, v1237(0x12c5)

    Begin block 0x12c5
    prev=[0x11f3], succ=[0x1397]
    =================================
    0x12c6: v12c6(0x3) = CONST 
    0x12c8: v12c8(0x0) = CONST 
    0x12cb: v12cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12e0: v12e0 = AND v12cb(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x12e1: v12e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12f6: v12f6 = AND v12e1(0xffffffffffffffffffffffffffffffffffffffff), v12e0
    0x12f8: MSTORE v12c8(0x0), v12f6
    0x12f9: v12f9(0x20) = CONST 
    0x12fb: v12fb(0x20) = ADD v12f9(0x20), v12c8(0x0)
    0x12fe: MSTORE v12fb(0x20), v12c6(0x3)
    0x12ff: v12ff(0x20) = CONST 
    0x1301: v1301(0x40) = ADD v12ff(0x20), v12fb(0x20)
    0x1302: v1302(0x0) = CONST 
    0x1304: v1304 = SHA3 v1302(0x0), v1301(0x40)
    0x1305: v1305(0x0) = CONST 
    0x1307: v1307 = CALLER 
    0x1308: v1308(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x131d: v131d = AND v1308(0xffffffffffffffffffffffffffffffffffffffff), v1307
    0x131e: v131e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1333: v1333 = AND v131e(0xffffffffffffffffffffffffffffffffffffffff), v131d
    0x1335: MSTORE v1305(0x0), v1333
    0x1336: v1336(0x20) = CONST 
    0x1338: v1338(0x20) = ADD v1336(0x20), v1305(0x0)
    0x133b: MSTORE v1338(0x20), v1304
    0x133c: v133c(0x20) = CONST 
    0x133e: v133e(0x40) = ADD v133c(0x20), v1338(0x20)
    0x133f: v133f(0x0) = CONST 
    0x1341: v1341 = SHA3 v133f(0x0), v133e(0x40)
    0x1344: SSTORE v1341, v12c4_0
    0x1346: v1346(0x1397) = CONST 
    0x134a: v134a(0x2) = CONST 
    0x134c: v134c(0x0) = CONST 
    0x134f: v134f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1364: v1364 = AND v134f(0xffffffffffffffffffffffffffffffffffffffff), v43a
    0x1365: v1365(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x137a: v137a = AND v1365(0xffffffffffffffffffffffffffffffffffffffff), v1364
    0x137c: MSTORE v134c(0x0), v137a
    0x137d: v137d(0x20) = CONST 
    0x137f: v137f(0x20) = ADD v137d(0x20), v134c(0x0)
    0x1382: MSTORE v137f(0x20), v134a(0x2)
    0x1383: v1383(0x20) = CONST 
    0x1385: v1385(0x40) = ADD v1383(0x20), v137f(0x20)
    0x1386: v1386(0x0) = CONST 
    0x1388: v1388 = SHA3 v1386(0x0), v1385(0x40)
    0x1389: v1389 = SLOAD v1388
    0x138a: v138a(0x1ee5) = CONST 
    0x1390: v1390(0xffffffff) = CONST 
    0x1395: v1395(0x1ee5) = AND v1390(0xffffffff), v138a(0x1ee5)
    0x1396: v1396_0 = CALLPRIVATE v1395(0x1ee5), v444, v1389, v1346(0x1397)

    Begin block 0x1397
    prev=[0x12c5], succ=[0x454]
    =================================
    0x1398: v1398(0x2) = CONST 
    0x139a: v139a(0x0) = CONST 
    0x139d: v139d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b2: v13b2 = AND v139d(0xffffffffffffffffffffffffffffffffffffffff), v43a
    0x13b3: v13b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13c8: v13c8 = AND v13b3(0xffffffffffffffffffffffffffffffffffffffff), v13b2
    0x13ca: MSTORE v139a(0x0), v13c8
    0x13cb: v13cb(0x20) = CONST 
    0x13cd: v13cd(0x20) = ADD v13cb(0x20), v139a(0x0)
    0x13d0: MSTORE v13cd(0x20), v1398(0x2)
    0x13d1: v13d1(0x20) = CONST 
    0x13d3: v13d3(0x40) = ADD v13d1(0x20), v13cd(0x20)
    0x13d4: v13d4(0x0) = CONST 
    0x13d6: v13d6 = SHA3 v13d4(0x0), v13d3(0x40)
    0x13d9: SSTORE v13d6, v1396_0
    0x13dc: v13dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13f1: v13f1 = AND v13dc(0xffffffffffffffffffffffffffffffffffffffff), v43a
    0x13f3: v13f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1408: v1408 = AND v13f3(0xffffffffffffffffffffffffffffffffffffffff), v41a
    0x1409: v1409(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x142b: v142b(0x40) = CONST 
    0x142d: v142d = MLOAD v142b(0x40)
    0x1431: MSTORE v142d, v444
    0x1432: v1432(0x20) = CONST 
    0x1434: v1434 = ADD v1432(0x20), v142d
    0x1438: v1438(0x40) = CONST 
    0x143a: v143a = MLOAD v1438(0x40)
    0x143d: v143d = SUB v1434, v143a
    0x143f: LOG3 v143a, v143d, v1409(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1408, v13f1
    0x1440: v1440(0x1) = CONST 
    0x144a: JUMP v3f7(0x454)

    Begin block 0x454
    prev=[0x1397], succ=[]
    =================================
    0x455: v455(0x40) = CONST 
    0x457: v457 = MLOAD v455(0x40)
    0x45a: v45a = ISZERO v1440(0x1)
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
    prev=[0x46e], succ=[0x144b]
    =================================
    0x47c: v47c(0x483) = CONST 
    0x47f: v47f(0x144b) = CONST 
    0x482: JUMP v47f(0x144b)

    Begin block 0x144b
    prev=[0x47a], succ=[0x483]
    =================================
    0x144c: v144c(0x12) = CONST 
    0x144f: JUMP v47c(0x483)

    Begin block 0x483
    prev=[0x144b], succ=[]
    =================================
    0x484: v484(0x40) = CONST 
    0x486: v486 = MLOAD v484(0x40)
    0x48a: MSTORE v486, v144c(0x12)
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
    0x4aa: v4aa(0x1450) = CONST 
    0x4ad: CALLPRIVATE v4aa(0x1450), v4a7(0x4ae)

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
    prev=[0x4b0], succ=[0x1539]
    =================================
    0x4be: v4be(0x4db) = CONST 
    0x4c1: v4c1(0x4) = CONST 
    0x4c4: v4c4 = CALLDATASIZE 
    0x4c5: v4c5 = SUB v4c4, v4c1(0x4)
    0x4c7: v4c7 = ADD v4c1(0x4), v4c5
    0x4cb: v4cb = CALLDATALOAD v4c1(0x4)
    0x4cd: v4cd(0x20) = CONST 
    0x4cf: v4cf(0x24) = ADD v4cd(0x20), v4c1(0x4)
    0x4d7: v4d7(0x1539) = CONST 
    0x4da: JUMP v4d7(0x1539)

    Begin block 0x1539
    prev=[0x4bc], succ=[0x1593, 0x1597]
    =================================
    0x153a: v153a(0x0) = CONST 
    0x153c: v153c(0x1) = CONST 
    0x153e: v153e(0x0) = CONST 
    0x1541: v1541 = SLOAD v153c(0x1)
    0x1543: v1543(0x100) = CONST 
    0x1546: v1546(0x1) = EXP v1543(0x100), v153e(0x0)
    0x1548: v1548 = DIV v1541, v1546(0x1)
    0x1549: v1549(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x155e: v155e = AND v1549(0xffffffffffffffffffffffffffffffffffffffff), v1548
    0x155f: v155f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1574: v1574 = AND v155f(0xffffffffffffffffffffffffffffffffffffffff), v155e
    0x1575: v1575 = CALLER 
    0x1576: v1576(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x158b: v158b = AND v1576(0xffffffffffffffffffffffffffffffffffffffff), v1575
    0x158c: v158c = EQ v158b, v1574
    0x158d: v158d = ISZERO v158c
    0x158e: v158e = ISZERO v158d
    0x158f: v158f(0x1597) = CONST 
    0x1592: JUMPI v158f(0x1597), v158e

    Begin block 0x1593
    prev=[0x1539], succ=[]
    =================================
    0x1593: v1593(0x0) = CONST 
    0x1596: REVERT v1593(0x0), v1593(0x0)

    Begin block 0x1597
    prev=[0x1539], succ=[0x15e1, 0x15e5]
    =================================
    0x1598: v1598(0x2) = CONST 
    0x159a: v159a(0x0) = CONST 
    0x159c: v159c = CALLER 
    0x159d: v159d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15b2: v15b2 = AND v159d(0xffffffffffffffffffffffffffffffffffffffff), v159c
    0x15b3: v15b3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15c8: v15c8 = AND v15b3(0xffffffffffffffffffffffffffffffffffffffff), v15b2
    0x15ca: MSTORE v159a(0x0), v15c8
    0x15cb: v15cb(0x20) = CONST 
    0x15cd: v15cd(0x20) = ADD v15cb(0x20), v159a(0x0)
    0x15d0: MSTORE v15cd(0x20), v1598(0x2)
    0x15d1: v15d1(0x20) = CONST 
    0x15d3: v15d3(0x40) = ADD v15d1(0x20), v15cd(0x20)
    0x15d4: v15d4(0x0) = CONST 
    0x15d6: v15d6 = SHA3 v15d4(0x0), v15d3(0x40)
    0x15d7: v15d7 = SLOAD v15d6
    0x15d9: v15d9 = GT v4cb, v15d7
    0x15da: v15da = ISZERO v15d9
    0x15db: v15db = ISZERO v15da
    0x15dc: v15dc = ISZERO v15db
    0x15dd: v15dd(0x15e5) = CONST 
    0x15e0: JUMPI v15dd(0x15e5), v15dc

    Begin block 0x15e1
    prev=[0x1597], succ=[]
    =================================
    0x15e1: v15e1(0x0) = CONST 
    0x15e4: REVERT v15e1(0x0), v15e1(0x0)

    Begin block 0x15e5
    prev=[0x1597], succ=[0x163a]
    =================================
    0x15e6: v15e6 = CALLER 
    0x15e9: v15e9(0x163a) = CONST 
    0x15ed: v15ed(0x2) = CONST 
    0x15ef: v15ef(0x0) = CONST 
    0x15f2: v15f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1607: v1607 = AND v15f2(0xffffffffffffffffffffffffffffffffffffffff), v15e6
    0x1608: v1608(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x161d: v161d = AND v1608(0xffffffffffffffffffffffffffffffffffffffff), v1607
    0x161f: MSTORE v15ef(0x0), v161d
    0x1620: v1620(0x20) = CONST 
    0x1622: v1622(0x20) = ADD v1620(0x20), v15ef(0x0)
    0x1625: MSTORE v1622(0x20), v15ed(0x2)
    0x1626: v1626(0x20) = CONST 
    0x1628: v1628(0x40) = ADD v1626(0x20), v1622(0x20)
    0x1629: v1629(0x0) = CONST 
    0x162b: v162b = SHA3 v1629(0x0), v1628(0x40)
    0x162c: v162c = SLOAD v162b
    0x162d: v162d(0x1f01) = CONST 
    0x1633: v1633(0xffffffff) = CONST 
    0x1638: v1638(0x1f01) = AND v1633(0xffffffff), v162d(0x1f01)
    0x1639: v1639_0 = CALLPRIVATE v1638(0x1f01), v4cb, v162c, v15e9(0x163a)

    Begin block 0x163a
    prev=[0x15e5], succ=[0x1692]
    =================================
    0x163b: v163b(0x2) = CONST 
    0x163d: v163d(0x0) = CONST 
    0x1640: v1640(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1655: v1655 = AND v1640(0xffffffffffffffffffffffffffffffffffffffff), v15e6
    0x1656: v1656(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x166b: v166b = AND v1656(0xffffffffffffffffffffffffffffffffffffffff), v1655
    0x166d: MSTORE v163d(0x0), v166b
    0x166e: v166e(0x20) = CONST 
    0x1670: v1670(0x20) = ADD v166e(0x20), v163d(0x0)
    0x1673: MSTORE v1670(0x20), v163b(0x2)
    0x1674: v1674(0x20) = CONST 
    0x1676: v1676(0x40) = ADD v1674(0x20), v1670(0x20)
    0x1677: v1677(0x0) = CONST 
    0x1679: v1679 = SHA3 v1677(0x0), v1676(0x40)
    0x167c: SSTORE v1679, v1639_0
    0x167e: v167e(0x1692) = CONST 
    0x1682: v1682(0x5) = CONST 
    0x1684: v1684 = SLOAD v1682(0x5)
    0x1685: v1685(0x1f01) = CONST 
    0x168b: v168b(0xffffffff) = CONST 
    0x1690: v1690(0x1f01) = AND v168b(0xffffffff), v1685(0x1f01)
    0x1691: v1691_0 = CALLPRIVATE v1690(0x1f01), v4cb, v1684, v167e(0x1692)

    Begin block 0x1692
    prev=[0x163a], succ=[0x16ad]
    =================================
    0x1693: v1693(0x5) = CONST 
    0x1697: SSTORE v1693(0x5), v1691_0
    0x1699: v1699(0x16ad) = CONST 
    0x169d: v169d(0x8) = CONST 
    0x169f: v169f = SLOAD v169d(0x8)
    0x16a0: v16a0(0x1f01) = CONST 
    0x16a6: v16a6(0xffffffff) = CONST 
    0x16ab: v16ab(0x1f01) = AND v16a6(0xffffffff), v16a0(0x1f01)
    0x16ac: v16ac_0 = CALLPRIVATE v16ab(0x1f01), v4cb, v169f, v1699(0x16ad)

    Begin block 0x16ad
    prev=[0x1692], succ=[0x4db]
    =================================
    0x16ae: v16ae(0x8) = CONST 
    0x16b2: SSTORE v16ae(0x8), v16ac_0
    0x16b5: v16b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16ca: v16ca = AND v16b5(0xffffffffffffffffffffffffffffffffffffffff), v15e6
    0x16cb: v16cb(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x16ed: v16ed(0x40) = CONST 
    0x16ef: v16ef = MLOAD v16ed(0x40)
    0x16f3: MSTORE v16ef, v4cb
    0x16f4: v16f4(0x20) = CONST 
    0x16f6: v16f6 = ADD v16f4(0x20), v16ef
    0x16fa: v16fa(0x40) = CONST 
    0x16fc: v16fc = MLOAD v16fa(0x40)
    0x16ff: v16ff = SUB v16f6, v16fc
    0x1701: LOG2 v16fc, v16ff, v16cb(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v16ca
    0x1704: JUMP v4be(0x4db)

    Begin block 0x4db
    prev=[0x16ad], succ=[]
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
    prev=[0x52a], succ=[0x1705]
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
    0x567: v567(0x1705) = CONST 
    0x56a: JUMP v567(0x1705)

    Begin block 0x1705
    prev=[0x536], succ=[0x56b]
    =================================
    0x1706: v1706(0x0) = CONST 
    0x1708: v1708(0x2) = CONST 
    0x170a: v170a(0x0) = CONST 
    0x170d: v170d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1722: v1722 = AND v170d(0xffffffffffffffffffffffffffffffffffffffff), v55b
    0x1723: v1723(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1738: v1738 = AND v1723(0xffffffffffffffffffffffffffffffffffffffff), v1722
    0x173a: MSTORE v170a(0x0), v1738
    0x173b: v173b(0x20) = CONST 
    0x173d: v173d(0x20) = ADD v173b(0x20), v170a(0x0)
    0x1740: MSTORE v173d(0x20), v1708(0x2)
    0x1741: v1741(0x20) = CONST 
    0x1743: v1743(0x40) = ADD v1741(0x20), v173d(0x20)
    0x1744: v1744(0x0) = CONST 
    0x1746: v1746 = SHA3 v1744(0x0), v1743(0x40)
    0x1747: v1747 = SLOAD v1746
    0x174d: JUMP v538(0x56b)

    Begin block 0x56b
    prev=[0x1705], succ=[]
    =================================
    0x56c: v56c(0x40) = CONST 
    0x56e: v56e = MLOAD v56c(0x40)
    0x572: MSTORE v56e, v1747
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
    prev=[0x581], succ=[0x174e]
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
    0x5c8: v5c8(0x174e) = CONST 
    0x5cb: JUMP v5c8(0x174e)

    Begin block 0x174e
    prev=[0x58d], succ=[0x17a6, 0x17aa]
    =================================
    0x174f: v174f(0x1) = CONST 
    0x1751: v1751(0x0) = CONST 
    0x1754: v1754 = SLOAD v174f(0x1)
    0x1756: v1756(0x100) = CONST 
    0x1759: v1759(0x1) = EXP v1756(0x100), v1751(0x0)
    0x175b: v175b = DIV v1754, v1759(0x1)
    0x175c: v175c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1771: v1771 = AND v175c(0xffffffffffffffffffffffffffffffffffffffff), v175b
    0x1772: v1772(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1787: v1787 = AND v1772(0xffffffffffffffffffffffffffffffffffffffff), v1771
    0x1788: v1788 = CALLER 
    0x1789: v1789(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x179e: v179e = AND v1789(0xffffffffffffffffffffffffffffffffffffffff), v1788
    0x179f: v179f = EQ v179e, v1787
    0x17a0: v17a0 = ISZERO v179f
    0x17a1: v17a1 = ISZERO v17a0
    0x17a2: v17a2(0x17aa) = CONST 
    0x17a5: JUMPI v17a2(0x17aa), v17a1

    Begin block 0x17a6
    prev=[0x174e], succ=[]
    =================================
    0x17a6: v17a6(0x0) = CONST 
    0x17a9: REVERT v17a6(0x0), v17a6(0x0)

    Begin block 0x17aa
    prev=[0x174e], succ=[0x17f4, 0x17f8]
    =================================
    0x17ab: v17ab(0x2) = CONST 
    0x17ad: v17ad(0x0) = CONST 
    0x17b0: v17b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17c5: v17c5 = AND v17b0(0xffffffffffffffffffffffffffffffffffffffff), v5bc
    0x17c6: v17c6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17db: v17db = AND v17c6(0xffffffffffffffffffffffffffffffffffffffff), v17c5
    0x17dd: MSTORE v17ad(0x0), v17db
    0x17de: v17de(0x20) = CONST 
    0x17e0: v17e0(0x20) = ADD v17de(0x20), v17ad(0x0)
    0x17e3: MSTORE v17e0(0x20), v17ab(0x2)
    0x17e4: v17e4(0x20) = CONST 
    0x17e6: v17e6(0x40) = ADD v17e4(0x20), v17e0(0x20)
    0x17e7: v17e7(0x0) = CONST 
    0x17e9: v17e9 = SHA3 v17e7(0x0), v17e6(0x40)
    0x17ea: v17ea = SLOAD v17e9
    0x17ec: v17ec = GT v59c, v17ea
    0x17ed: v17ed = ISZERO v17ec
    0x17ee: v17ee = ISZERO v17ed
    0x17ef: v17ef = ISZERO v17ee
    0x17f0: v17f0(0x17f8) = CONST 
    0x17f3: JUMPI v17f0(0x17f8), v17ef

    Begin block 0x17f4
    prev=[0x17aa], succ=[]
    =================================
    0x17f4: v17f4(0x0) = CONST 
    0x17f7: REVERT v17f4(0x0), v17f4(0x0)

    Begin block 0x17f8
    prev=[0x17aa], succ=[0x184a]
    =================================
    0x17f9: v17f9(0x184a) = CONST 
    0x17fd: v17fd(0x2) = CONST 
    0x17ff: v17ff(0x0) = CONST 
    0x1802: v1802(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1817: v1817 = AND v1802(0xffffffffffffffffffffffffffffffffffffffff), v5bc
    0x1818: v1818(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x182d: v182d = AND v1818(0xffffffffffffffffffffffffffffffffffffffff), v1817
    0x182f: MSTORE v17ff(0x0), v182d
    0x1830: v1830(0x20) = CONST 
    0x1832: v1832(0x20) = ADD v1830(0x20), v17ff(0x0)
    0x1835: MSTORE v1832(0x20), v17fd(0x2)
    0x1836: v1836(0x20) = CONST 
    0x1838: v1838(0x40) = ADD v1836(0x20), v1832(0x20)
    0x1839: v1839(0x0) = CONST 
    0x183b: v183b = SHA3 v1839(0x0), v1838(0x40)
    0x183c: v183c = SLOAD v183b
    0x183d: v183d(0x1f01) = CONST 
    0x1843: v1843(0xffffffff) = CONST 
    0x1848: v1848(0x1f01) = AND v1843(0xffffffff), v183d(0x1f01)
    0x1849: v1849_0 = CALLPRIVATE v1848(0x1f01), v59c, v183c, v17f9(0x184a)

    Begin block 0x184a
    prev=[0x17f8], succ=[0x18a2]
    =================================
    0x184b: v184b(0x2) = CONST 
    0x184d: v184d(0x0) = CONST 
    0x1850: v1850(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1865: v1865 = AND v1850(0xffffffffffffffffffffffffffffffffffffffff), v5bc
    0x1866: v1866(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x187b: v187b = AND v1866(0xffffffffffffffffffffffffffffffffffffffff), v1865
    0x187d: MSTORE v184d(0x0), v187b
    0x187e: v187e(0x20) = CONST 
    0x1880: v1880(0x20) = ADD v187e(0x20), v184d(0x0)
    0x1883: MSTORE v1880(0x20), v184b(0x2)
    0x1884: v1884(0x20) = CONST 
    0x1886: v1886(0x40) = ADD v1884(0x20), v1880(0x20)
    0x1887: v1887(0x0) = CONST 
    0x1889: v1889 = SHA3 v1887(0x0), v1886(0x40)
    0x188c: SSTORE v1889, v1849_0
    0x188e: v188e(0x18a2) = CONST 
    0x1892: v1892(0x5) = CONST 
    0x1894: v1894 = SLOAD v1892(0x5)
    0x1895: v1895(0x1f01) = CONST 
    0x189b: v189b(0xffffffff) = CONST 
    0x18a0: v18a0(0x1f01) = AND v189b(0xffffffff), v1895(0x1f01)
    0x18a1: v18a1_0 = CALLPRIVATE v18a0(0x1f01), v59c, v1894, v188e(0x18a2)

    Begin block 0x18a2
    prev=[0x184a], succ=[0x18bd]
    =================================
    0x18a3: v18a3(0x5) = CONST 
    0x18a7: SSTORE v18a3(0x5), v18a1_0
    0x18a9: v18a9(0x18bd) = CONST 
    0x18ad: v18ad(0x8) = CONST 
    0x18af: v18af = SLOAD v18ad(0x8)
    0x18b0: v18b0(0x1f01) = CONST 
    0x18b6: v18b6(0xffffffff) = CONST 
    0x18bb: v18bb(0x1f01) = AND v18b6(0xffffffff), v18b0(0x1f01)
    0x18bc: v18bc_0 = CALLPRIVATE v18bb(0x1f01), v59c, v18af, v18a9(0x18bd)

    Begin block 0x18bd
    prev=[0x18a2], succ=[0x5cc]
    =================================
    0x18be: v18be(0x8) = CONST 
    0x18c2: SSTORE v18be(0x8), v18bc_0
    0x18c5: v18c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18da: v18da = AND v18c5(0xffffffffffffffffffffffffffffffffffffffff), v5bc
    0x18db: v18db(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x18fd: v18fd(0x40) = CONST 
    0x18ff: v18ff = MLOAD v18fd(0x40)
    0x1903: MSTORE v18ff, v59c
    0x1904: v1904(0x20) = CONST 
    0x1906: v1906 = ADD v1904(0x20), v18ff
    0x190a: v190a(0x40) = CONST 
    0x190c: v190c = MLOAD v190a(0x40)
    0x190f: v190f = SUB v1906, v190c
    0x1911: LOG2 v190c, v190f, v18db(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v18da
    0x1914: JUMP v58f(0x5cc)

    Begin block 0x5cc
    prev=[0x18bd], succ=[]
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
    prev=[0x5ce], succ=[0x1915]
    =================================
    0x5dc: v5dc(0x5e3) = CONST 
    0x5df: v5df(0x1915) = CONST 
    0x5e2: JUMP v5df(0x1915)

    Begin block 0x1915
    prev=[0x5da], succ=[0x5e3]
    =================================
    0x1916: v1916(0x40) = CONST 
    0x1919: v1919 = MLOAD v1916(0x40)
    0x191c: v191c = ADD v1919, v1916(0x40)
    0x191d: v191d(0x40) = CONST 
    0x191f: MSTORE v191d(0x40), v191c
    0x1921: v1921(0x4) = CONST 
    0x1924: MSTORE v1919, v1921(0x4)
    0x1925: v1925(0x20) = CONST 
    0x1927: v1927 = ADD v1925(0x20), v1919
    0x1928: v1928(0x5356434800000000000000000000000000000000000000000000000000000000) = CONST 
    0x194a: MSTORE v1927, v1928(0x5356434800000000000000000000000000000000000000000000000000000000)
    0x194d: JUMP v5dc(0x5e3)

    Begin block 0x5e3
    prev=[0x1915], succ=[0x608]
    =================================
    0x5e4: v5e4(0x40) = CONST 
    0x5e6: v5e6 = MLOAD v5e4(0x40)
    0x5e9: v5e9(0x20) = CONST 
    0x5eb: v5eb = ADD v5e9(0x20), v5e6
    0x5ee: v5ee = SUB v5eb, v5e6
    0x5f0: MSTORE v5e6, v5ee
    0x5f4: v5f4 = MLOAD v1919
    0x5f6: MSTORE v5eb, v5f4
    0x5f7: v5f7(0x20) = CONST 
    0x5f9: v5f9 = ADD v5f7(0x20), v5eb
    0x5fd: v5fd = MLOAD v1919
    0x5ff: v5ff(0x20) = CONST 
    0x601: v601 = ADD v5ff(0x20), v1919
    0x606: v606(0x0) = CONST 
    0x667a: v667a(0x608) = CONST 
    0x669a: JUMP v667a(0x608)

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
    0x707a: v707a(0x650) = CONST 
    0x709a: JUMP v707a(0x650)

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
    prev=[0x65e], succ=[0x194e]
    =================================
    0x66c: v66c(0x673) = CONST 
    0x66f: v66f(0x194e) = CONST 
    0x672: JUMP v66f(0x194e)

    Begin block 0x194e
    prev=[0x66a], succ=[0x19a8, 0x19ac]
    =================================
    0x194f: v194f(0x0) = CONST 
    0x1951: v1951(0x1) = CONST 
    0x1953: v1953(0x0) = CONST 
    0x1956: v1956 = SLOAD v1951(0x1)
    0x1958: v1958(0x100) = CONST 
    0x195b: v195b(0x1) = EXP v1958(0x100), v1953(0x0)
    0x195d: v195d = DIV v1956, v195b(0x1)
    0x195e: v195e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1973: v1973 = AND v195e(0xffffffffffffffffffffffffffffffffffffffff), v195d
    0x1974: v1974(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1989: v1989 = AND v1974(0xffffffffffffffffffffffffffffffffffffffff), v1973
    0x198a: v198a = CALLER 
    0x198b: v198b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19a0: v19a0 = AND v198b(0xffffffffffffffffffffffffffffffffffffffff), v198a
    0x19a1: v19a1 = EQ v19a0, v1989
    0x19a2: v19a2 = ISZERO v19a1
    0x19a3: v19a3 = ISZERO v19a2
    0x19a4: v19a4(0x19ac) = CONST 
    0x19a7: JUMPI v19a4(0x19ac), v19a3

    Begin block 0x19a8
    prev=[0x194e], succ=[]
    =================================
    0x19a8: v19a8(0x0) = CONST 
    0x19ab: REVERT v19a8(0x0), v19a8(0x0)

    Begin block 0x19ac
    prev=[0x194e], succ=[0x19c4, 0x19c8]
    =================================
    0x19ad: v19ad(0xa) = CONST 
    0x19af: v19af(0x0) = CONST 
    0x19b2: v19b2 = SLOAD v19ad(0xa)
    0x19b4: v19b4(0x100) = CONST 
    0x19b7: v19b7(0x1) = EXP v19b4(0x100), v19af(0x0)
    0x19b9: v19b9 = DIV v19b2, v19b7(0x1)
    0x19ba: v19ba(0xff) = CONST 
    0x19bc: v19bc = AND v19ba(0xff), v19b9
    0x19bd: v19bd = ISZERO v19bc
    0x19be: v19be = ISZERO v19bd
    0x19bf: v19bf = ISZERO v19be
    0x19c0: v19c0(0x19c8) = CONST 
    0x19c3: JUMPI v19c0(0x19c8), v19bf

    Begin block 0x19c4
    prev=[0x19ac], succ=[]
    =================================
    0x19c4: v19c4(0x0) = CONST 
    0x19c7: REVERT v19c4(0x0), v19c4(0x0)

    Begin block 0x19c8
    prev=[0x19ac], succ=[0x673]
    =================================
    0x19c9: v19c9(0x1) = CONST 
    0x19cb: v19cb(0xa) = CONST 
    0x19cd: v19cd(0x0) = CONST 
    0x19cf: v19cf(0x100) = CONST 
    0x19d2: v19d2(0x1) = EXP v19cf(0x100), v19cd(0x0)
    0x19d4: v19d4 = SLOAD v19cb(0xa)
    0x19d6: v19d6(0xff) = CONST 
    0x19d8: v19d8(0xff) = MUL v19d6(0xff), v19d2(0x1)
    0x19d9: v19d9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v19d8(0xff)
    0x19da: v19da = AND v19d9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v19d4
    0x19dd: v19dd(0x0) = ISZERO v19c9(0x1)
    0x19de: v19de(0x1) = ISZERO v19dd(0x0)
    0x19df: v19df(0x1) = MUL v19de(0x1), v19d2(0x1)
    0x19e0: v19e0 = OR v19df(0x1), v19da
    0x19e2: SSTORE v19cb(0xa), v19e0
    0x19e4: v19e4(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc) = CONST 
    0x1a05: v1a05(0x40) = CONST 
    0x1a07: v1a07 = MLOAD v1a05(0x40)
    0x1a08: v1a08(0x40) = CONST 
    0x1a0a: v1a0a = MLOAD v1a08(0x40)
    0x1a0d: v1a0d = SUB v1a07, v1a0a
    0x1a0f: LOG1 v1a0a, v1a0d, v19e4(0x7f95d919e78bdebe8a285e6e33357c2fcb65ccf66e72d7573f9f8f6caad0c4cc)
    0x1a10: v1a10(0x1) = CONST 
    0x1a15: JUMP v66c(0x673)

    Begin block 0x673
    prev=[0x19c8], succ=[]
    =================================
    0x674: v674(0x40) = CONST 
    0x676: v676 = MLOAD v674(0x40)
    0x679: v679 = ISZERO v1a10(0x1)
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
    prev=[0x68d], succ=[0x1a16]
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
    0x6d4: v6d4(0x1a16) = CONST 
    0x6d7: JUMP v6d4(0x1a16)

    Begin block 0x1a16
    prev=[0x699], succ=[0x1a2c, 0x1a2d]
    =================================
    0x1a17: v1a17(0x0) = CONST 
    0x1a19: v1a19(0x40) = CONST 
    0x1a1b: v1a1b(0x4) = CONST 
    0x1a1e: v1a1e(0x44) = ADD v1a19(0x40), v1a1b(0x4)
    0x1a1f: v1a1f(0x0) = CONST 
    0x1a21: v1a21 = CALLDATASIZE 
    0x1a24: v1a24 = LT v1a21, v1a1e(0x44)
    0x1a25: v1a25 = ISZERO v1a24
    0x1a26: v1a26 = ISZERO v1a25
    0x1a27: v1a27 = ISZERO v1a26
    0x1a28: v1a28(0x1a2d) = CONST 
    0x1a2b: JUMPI v1a28(0x1a2d), v1a27

    Begin block 0x1a2c
    prev=[0x1a16], succ=[]
    =================================
    0x1a2c: THROW 

    Begin block 0x1a2d
    prev=[0x1a16], succ=[0x1a65, 0x1a69]
    =================================
    0x1a2e: v1a2e(0x0) = CONST 
    0x1a30: v1a30(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a45: v1a45(0x0) = AND v1a30(0xffffffffffffffffffffffffffffffffffffffff), v1a2e(0x0)
    0x1a47: v1a47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a5c: v1a5c = AND v1a47(0xffffffffffffffffffffffffffffffffffffffff), v6be
    0x1a5d: v1a5d = EQ v1a5c, v1a45(0x0)
    0x1a5e: v1a5e = ISZERO v1a5d
    0x1a5f: v1a5f = ISZERO v1a5e
    0x1a60: v1a60 = ISZERO v1a5f
    0x1a61: v1a61(0x1a69) = CONST 
    0x1a64: JUMPI v1a61(0x1a69), v1a60

    Begin block 0x1a65
    prev=[0x1a2d], succ=[]
    =================================
    0x1a65: v1a65(0x0) = CONST 
    0x1a68: REVERT v1a65(0x0), v1a65(0x0)

    Begin block 0x1a69
    prev=[0x1a2d], succ=[0x1ab3, 0x1ab7]
    =================================
    0x1a6a: v1a6a(0x2) = CONST 
    0x1a6c: v1a6c(0x0) = CONST 
    0x1a6e: v1a6e = CALLER 
    0x1a6f: v1a6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a84: v1a84 = AND v1a6f(0xffffffffffffffffffffffffffffffffffffffff), v1a6e
    0x1a85: v1a85(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a9a: v1a9a = AND v1a85(0xffffffffffffffffffffffffffffffffffffffff), v1a84
    0x1a9c: MSTORE v1a6c(0x0), v1a9a
    0x1a9d: v1a9d(0x20) = CONST 
    0x1a9f: v1a9f(0x20) = ADD v1a9d(0x20), v1a6c(0x0)
    0x1aa2: MSTORE v1a9f(0x20), v1a6a(0x2)
    0x1aa3: v1aa3(0x20) = CONST 
    0x1aa5: v1aa5(0x40) = ADD v1aa3(0x20), v1a9f(0x20)
    0x1aa6: v1aa6(0x0) = CONST 
    0x1aa8: v1aa8 = SHA3 v1aa6(0x0), v1aa5(0x40)
    0x1aa9: v1aa9 = SLOAD v1aa8
    0x1aab: v1aab = GT v6c8, v1aa9
    0x1aac: v1aac = ISZERO v1aab
    0x1aad: v1aad = ISZERO v1aac
    0x1aae: v1aae = ISZERO v1aad
    0x1aaf: v1aaf(0x1ab7) = CONST 
    0x1ab2: JUMPI v1aaf(0x1ab7), v1aae

    Begin block 0x1ab3
    prev=[0x1a69], succ=[]
    =================================
    0x1ab3: v1ab3(0x0) = CONST 
    0x1ab6: REVERT v1ab3(0x0), v1ab3(0x0)

    Begin block 0x1ab7
    prev=[0x1a69], succ=[0x1b09]
    =================================
    0x1ab8: v1ab8(0x1b09) = CONST 
    0x1abc: v1abc(0x2) = CONST 
    0x1abe: v1abe(0x0) = CONST 
    0x1ac0: v1ac0 = CALLER 
    0x1ac1: v1ac1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ad6: v1ad6 = AND v1ac1(0xffffffffffffffffffffffffffffffffffffffff), v1ac0
    0x1ad7: v1ad7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aec: v1aec = AND v1ad7(0xffffffffffffffffffffffffffffffffffffffff), v1ad6
    0x1aee: MSTORE v1abe(0x0), v1aec
    0x1aef: v1aef(0x20) = CONST 
    0x1af1: v1af1(0x20) = ADD v1aef(0x20), v1abe(0x0)
    0x1af4: MSTORE v1af1(0x20), v1abc(0x2)
    0x1af5: v1af5(0x20) = CONST 
    0x1af7: v1af7(0x40) = ADD v1af5(0x20), v1af1(0x20)
    0x1af8: v1af8(0x0) = CONST 
    0x1afa: v1afa = SHA3 v1af8(0x0), v1af7(0x40)
    0x1afb: v1afb = SLOAD v1afa
    0x1afc: v1afc(0x1f01) = CONST 
    0x1b02: v1b02(0xffffffff) = CONST 
    0x1b07: v1b07(0x1f01) = AND v1b02(0xffffffff), v1afc(0x1f01)
    0x1b08: v1b08_0 = CALLPRIVATE v1b07(0x1f01), v6c8, v1afb, v1ab8(0x1b09)

    Begin block 0x1b09
    prev=[0x1ab7], succ=[0x1b9e]
    =================================
    0x1b0a: v1b0a(0x2) = CONST 
    0x1b0c: v1b0c(0x0) = CONST 
    0x1b0e: v1b0e = CALLER 
    0x1b0f: v1b0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b24: v1b24 = AND v1b0f(0xffffffffffffffffffffffffffffffffffffffff), v1b0e
    0x1b25: v1b25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b3a: v1b3a = AND v1b25(0xffffffffffffffffffffffffffffffffffffffff), v1b24
    0x1b3c: MSTORE v1b0c(0x0), v1b3a
    0x1b3d: v1b3d(0x20) = CONST 
    0x1b3f: v1b3f(0x20) = ADD v1b3d(0x20), v1b0c(0x0)
    0x1b42: MSTORE v1b3f(0x20), v1b0a(0x2)
    0x1b43: v1b43(0x20) = CONST 
    0x1b45: v1b45(0x40) = ADD v1b43(0x20), v1b3f(0x20)
    0x1b46: v1b46(0x0) = CONST 
    0x1b48: v1b48 = SHA3 v1b46(0x0), v1b45(0x40)
    0x1b4b: SSTORE v1b48, v1b08_0
    0x1b4d: v1b4d(0x1b9e) = CONST 
    0x1b51: v1b51(0x2) = CONST 
    0x1b53: v1b53(0x0) = CONST 
    0x1b56: v1b56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b6b: v1b6b = AND v1b56(0xffffffffffffffffffffffffffffffffffffffff), v6be
    0x1b6c: v1b6c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b81: v1b81 = AND v1b6c(0xffffffffffffffffffffffffffffffffffffffff), v1b6b
    0x1b83: MSTORE v1b53(0x0), v1b81
    0x1b84: v1b84(0x20) = CONST 
    0x1b86: v1b86(0x20) = ADD v1b84(0x20), v1b53(0x0)
    0x1b89: MSTORE v1b86(0x20), v1b51(0x2)
    0x1b8a: v1b8a(0x20) = CONST 
    0x1b8c: v1b8c(0x40) = ADD v1b8a(0x20), v1b86(0x20)
    0x1b8d: v1b8d(0x0) = CONST 
    0x1b8f: v1b8f = SHA3 v1b8d(0x0), v1b8c(0x40)
    0x1b90: v1b90 = SLOAD v1b8f
    0x1b91: v1b91(0x1ee5) = CONST 
    0x1b97: v1b97(0xffffffff) = CONST 
    0x1b9c: v1b9c(0x1ee5) = AND v1b97(0xffffffff), v1b91(0x1ee5)
    0x1b9d: v1b9d_0 = CALLPRIVATE v1b9c(0x1ee5), v6c8, v1b90, v1b4d(0x1b9e)

    Begin block 0x1b9e
    prev=[0x1b09], succ=[0x6d8]
    =================================
    0x1b9f: v1b9f(0x2) = CONST 
    0x1ba1: v1ba1(0x0) = CONST 
    0x1ba4: v1ba4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bb9: v1bb9 = AND v1ba4(0xffffffffffffffffffffffffffffffffffffffff), v6be
    0x1bba: v1bba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bcf: v1bcf = AND v1bba(0xffffffffffffffffffffffffffffffffffffffff), v1bb9
    0x1bd1: MSTORE v1ba1(0x0), v1bcf
    0x1bd2: v1bd2(0x20) = CONST 
    0x1bd4: v1bd4(0x20) = ADD v1bd2(0x20), v1ba1(0x0)
    0x1bd7: MSTORE v1bd4(0x20), v1b9f(0x2)
    0x1bd8: v1bd8(0x20) = CONST 
    0x1bda: v1bda(0x40) = ADD v1bd8(0x20), v1bd4(0x20)
    0x1bdb: v1bdb(0x0) = CONST 
    0x1bdd: v1bdd = SHA3 v1bdb(0x0), v1bda(0x40)
    0x1be0: SSTORE v1bdd, v1b9d_0
    0x1be3: v1be3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bf8: v1bf8 = AND v1be3(0xffffffffffffffffffffffffffffffffffffffff), v6be
    0x1bf9: v1bf9 = CALLER 
    0x1bfa: v1bfa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c0f: v1c0f = AND v1bfa(0xffffffffffffffffffffffffffffffffffffffff), v1bf9
    0x1c10: v1c10(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1c32: v1c32(0x40) = CONST 
    0x1c34: v1c34 = MLOAD v1c32(0x40)
    0x1c38: MSTORE v1c34, v6c8
    0x1c39: v1c39(0x20) = CONST 
    0x1c3b: v1c3b = ADD v1c39(0x20), v1c34
    0x1c3f: v1c3f(0x40) = CONST 
    0x1c41: v1c41 = MLOAD v1c3f(0x40)
    0x1c44: v1c44 = SUB v1c3b, v1c41
    0x1c46: LOG3 v1c41, v1c44, v1c10(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1c0f, v1bf8
    0x1c47: v1c47(0x1) = CONST 
    0x1c50: JUMP v69b(0x6d8)

    Begin block 0x6d8
    prev=[0x1b9e], succ=[]
    =================================
    0x6d9: v6d9(0x40) = CONST 
    0x6db: v6db = MLOAD v6d9(0x40)
    0x6de: v6de = ISZERO v1c47(0x1)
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
    prev=[0x6f2], succ=[0x1c51]
    =================================
    0x700: v700(0x707) = CONST 
    0x703: v703(0x1c51) = CONST 
    0x706: JUMP v703(0x1c51)

    Begin block 0x1c51
    prev=[0x6fe], succ=[0x707]
    =================================
    0x1c52: v1c52(0xa) = CONST 
    0x1c54: v1c54(0x0) = CONST 
    0x1c57: v1c57 = SLOAD v1c52(0xa)
    0x1c59: v1c59(0x100) = CONST 
    0x1c5c: v1c5c(0x1) = EXP v1c59(0x100), v1c54(0x0)
    0x1c5e: v1c5e = DIV v1c57, v1c5c(0x1)
    0x1c5f: v1c5f(0xff) = CONST 
    0x1c61: v1c61 = AND v1c5f(0xff), v1c5e
    0x1c63: JUMP v700(0x707)

    Begin block 0x707
    prev=[0x1c51], succ=[]
    =================================
    0x708: v708(0x40) = CONST 
    0x70a: v70a = MLOAD v708(0x40)
    0x70d: v70d = ISZERO v1c61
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
    prev=[0x721], succ=[0x1c64]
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
    0x77e: v77e(0x1c64) = CONST 
    0x781: JUMP v77e(0x1c64)

    Begin block 0x1c64
    prev=[0x72d], succ=[0x1d03, 0x1d07]
    =================================
    0x1c65: v1c65(0x0) = CONST 
    0x1c68: v1c68(0x0) = CONST 
    0x1c6e: v1c6e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c83: v1c83 = AND v1c6e(0xffffffffffffffffffffffffffffffffffffffff), v752
    0x1c84: v1c84(0x70a08231) = CONST 
    0x1c8a: v1c8a(0x40) = CONST 
    0x1c8c: v1c8c = MLOAD v1c8a(0x40)
    0x1c8e: v1c8e(0xffffffff) = CONST 
    0x1c93: v1c93(0x70a08231) = AND v1c8e(0xffffffff), v1c84(0x70a08231)
    0x1c94: v1c94(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1cb2: v1cb2(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v1c94(0x100000000000000000000000000000000000000000000000000000000), v1c93(0x70a08231)
    0x1cb4: MSTORE v1c8c, v1cb2(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x1cb5: v1cb5(0x4) = CONST 
    0x1cb7: v1cb7 = ADD v1cb5(0x4), v1c8c
    0x1cba: v1cba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ccf: v1ccf = AND v1cba(0xffffffffffffffffffffffffffffffffffffffff), v772
    0x1cd0: v1cd0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ce5: v1ce5 = AND v1cd0(0xffffffffffffffffffffffffffffffffffffffff), v1ccf
    0x1ce7: MSTORE v1cb7, v1ce5
    0x1ce8: v1ce8(0x20) = CONST 
    0x1cea: v1cea = ADD v1ce8(0x20), v1cb7
    0x1cee: v1cee(0x20) = CONST 
    0x1cf0: v1cf0(0x40) = CONST 
    0x1cf2: v1cf2 = MLOAD v1cf0(0x40)
    0x1cf5: v1cf5 = SUB v1cea, v1cf2
    0x1cf7: v1cf7(0x0) = CONST 
    0x1cfb: v1cfb = EXTCODESIZE v1c83
    0x1cfc: v1cfc = ISZERO v1cfb
    0x1cfe: v1cfe = ISZERO v1cfc
    0x1cff: v1cff(0x1d07) = CONST 
    0x1d02: JUMPI v1cff(0x1d07), v1cfe

    Begin block 0x1d03
    prev=[0x1c64], succ=[]
    =================================
    0x1d03: v1d03(0x0) = CONST 
    0x1d06: REVERT v1d03(0x0), v1d03(0x0)

    Begin block 0x1d07
    prev=[0x1c64], succ=[0x1d12, 0x1d1b]
    =================================
    0x1d09: v1d09 = GAS 
    0x1d0a: v1d0a = CALL v1d09, v1c83, v1cf7(0x0), v1cf2, v1cf5, v1cf2, v1cee(0x20)
    0x1d0b: v1d0b = ISZERO v1d0a
    0x1d0d: v1d0d = ISZERO v1d0b
    0x1d0e: v1d0e(0x1d1b) = CONST 
    0x1d11: JUMPI v1d0e(0x1d1b), v1d0d

    Begin block 0x1d12
    prev=[0x1d07], succ=[]
    =================================
    0x1d12: v1d12 = RETURNDATASIZE 
    0x1d13: v1d13(0x0) = CONST 
    0x1d16: RETURNDATACOPY v1d13(0x0), v1d13(0x0), v1d12
    0x1d17: v1d17 = RETURNDATASIZE 
    0x1d18: v1d18(0x0) = CONST 
    0x1d1a: REVERT v1d18(0x0), v1d17

    Begin block 0x1d1b
    prev=[0x1d07], succ=[0x1d2d, 0x1d31]
    =================================
    0x1d20: v1d20(0x40) = CONST 
    0x1d22: v1d22 = MLOAD v1d20(0x40)
    0x1d23: v1d23 = RETURNDATASIZE 
    0x1d24: v1d24(0x20) = CONST 
    0x1d27: v1d27 = LT v1d23, v1d24(0x20)
    0x1d28: v1d28 = ISZERO v1d27
    0x1d29: v1d29(0x1d31) = CONST 
    0x1d2c: JUMPI v1d29(0x1d31), v1d28

    Begin block 0x1d2d
    prev=[0x1d1b], succ=[]
    =================================
    0x1d2d: v1d2d(0x0) = CONST 
    0x1d30: REVERT v1d2d(0x0), v1d2d(0x0)

    Begin block 0x1d31
    prev=[0x1d1b], succ=[0x782]
    =================================
    0x1d33: v1d33 = ADD v1d22, v1d23
    0x1d37: v1d37 = MLOAD v1d22
    0x1d39: v1d39(0x20) = CONST 
    0x1d3b: v1d3b = ADD v1d39(0x20), v1d22
    0x1d4e: JUMP v72f(0x782)

    Begin block 0x782
    prev=[0x1d31], succ=[]
    =================================
    0x783: v783(0x40) = CONST 
    0x785: v785 = MLOAD v783(0x40)
    0x789: MSTORE v785, v1d37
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
    prev=[0x798], succ=[0x1d4f]
    =================================
    0x7a6: v7a6(0x7ad) = CONST 
    0x7a9: v7a9(0x1d4f) = CONST 
    0x7ac: JUMP v7a9(0x1d4f)

    Begin block 0x1d4f
    prev=[0x7a4], succ=[0x7ad]
    =================================
    0x1d50: v1d50(0x7) = CONST 
    0x1d52: v1d52 = SLOAD v1d50(0x7)
    0x1d54: JUMP v7a6(0x7ad)

    Begin block 0x7ad
    prev=[0x1d4f], succ=[]
    =================================
    0x7ae: v7ae(0x40) = CONST 
    0x7b0: v7b0 = MLOAD v7ae(0x40)
    0x7b4: MSTORE v7b0, v1d52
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
    prev=[0x7c3], succ=[0x1d55]
    =================================
    0x7d1: v7d1(0x7d8) = CONST 
    0x7d4: v7d4(0x1d55) = CONST 
    0x7d7: JUMP v7d4(0x1d55)

    Begin block 0x1d55
    prev=[0x7cf], succ=[0x7d8]
    =================================
    0x1d56: v1d56(0x6) = CONST 
    0x1d58: v1d58 = SLOAD v1d56(0x6)
    0x1d5a: JUMP v7d1(0x7d8)

    Begin block 0x7d8
    prev=[0x1d55], succ=[]
    =================================
    0x7d9: v7d9(0x40) = CONST 
    0x7db: v7db = MLOAD v7d9(0x40)
    0x7df: MSTORE v7db, v1d58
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
    prev=[0x7ee], succ=[0x1d5b]
    =================================
    0x7fc: v7fc(0x803) = CONST 
    0x7ff: v7ff(0x1d5b) = CONST 
    0x802: JUMP v7ff(0x1d5b)

    Begin block 0x1d5b
    prev=[0x7fa], succ=[0x803]
    =================================
    0x1d5c: v1d5c(0x9) = CONST 
    0x1d5e: v1d5e = SLOAD v1d5c(0x9)
    0x1d60: JUMP v7fc(0x803)

    Begin block 0x803
    prev=[0x1d5b], succ=[]
    =================================
    0x804: v804(0x40) = CONST 
    0x806: v806 = MLOAD v804(0x40)
    0x80a: MSTORE v806, v1d5e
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
    prev=[0x819], succ=[0x1d61]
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
    0x876: v876(0x1d61) = CONST 
    0x879: JUMP v876(0x1d61)

    Begin block 0x1d61
    prev=[0x825], succ=[0x87a]
    =================================
    0x1d62: v1d62(0x0) = CONST 
    0x1d64: v1d64(0x3) = CONST 
    0x1d66: v1d66(0x0) = CONST 
    0x1d69: v1d69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d7e: v1d7e = AND v1d69(0xffffffffffffffffffffffffffffffffffffffff), v84a
    0x1d7f: v1d7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d94: v1d94 = AND v1d7f(0xffffffffffffffffffffffffffffffffffffffff), v1d7e
    0x1d96: MSTORE v1d66(0x0), v1d94
    0x1d97: v1d97(0x20) = CONST 
    0x1d99: v1d99(0x20) = ADD v1d97(0x20), v1d66(0x0)
    0x1d9c: MSTORE v1d99(0x20), v1d64(0x3)
    0x1d9d: v1d9d(0x20) = CONST 
    0x1d9f: v1d9f(0x40) = ADD v1d9d(0x20), v1d99(0x20)
    0x1da0: v1da0(0x0) = CONST 
    0x1da2: v1da2 = SHA3 v1da0(0x0), v1d9f(0x40)
    0x1da3: v1da3(0x0) = CONST 
    0x1da6: v1da6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dbb: v1dbb = AND v1da6(0xffffffffffffffffffffffffffffffffffffffff), v86a
    0x1dbc: v1dbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dd1: v1dd1 = AND v1dbc(0xffffffffffffffffffffffffffffffffffffffff), v1dbb
    0x1dd3: MSTORE v1da3(0x0), v1dd1
    0x1dd4: v1dd4(0x20) = CONST 
    0x1dd6: v1dd6(0x20) = ADD v1dd4(0x20), v1da3(0x0)
    0x1dd9: MSTORE v1dd6(0x20), v1da2
    0x1dda: v1dda(0x20) = CONST 
    0x1ddc: v1ddc(0x40) = ADD v1dda(0x20), v1dd6(0x20)
    0x1ddd: v1ddd(0x0) = CONST 
    0x1ddf: v1ddf = SHA3 v1ddd(0x0), v1ddc(0x40)
    0x1de0: v1de0 = SLOAD v1ddf
    0x1de7: JUMP v827(0x87a)

    Begin block 0x87a
    prev=[0x1d61], succ=[]
    =================================
    0x87b: v87b(0x40) = CONST 
    0x87d: v87d = MLOAD v87b(0x40)
    0x881: MSTORE v87d, v1de0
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
    prev=[0x890], succ=[0x1de8]
    =================================
    0x89e: v89e(0x8a5) = CONST 
    0x8a1: v8a1(0x1de8) = CONST 
    0x8a4: JUMP v8a1(0x1de8)

    Begin block 0x1de8
    prev=[0x89c], succ=[0x8a5]
    =================================
    0x1de9: v1de9(0x8) = CONST 
    0x1deb: v1deb = SLOAD v1de9(0x8)
    0x1ded: JUMP v89e(0x8a5)

    Begin block 0x8a5
    prev=[0x1de8], succ=[]
    =================================
    0x8a6: v8a6(0x40) = CONST 
    0x8a8: v8a8 = MLOAD v8a6(0x40)
    0x8ac: MSTORE v8a8, v1deb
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
    0x8f8: v8f8(0x1dee) = CONST 
    0x8fb: CALLPRIVATE v8f8(0x1dee), v8ec, v8c9(0x8fc)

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
    prev=[0x8fe], succ=[0x1ec5]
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
    0x93b: v93b(0x1ec5) = CONST 
    0x93e: JUMP v93b(0x1ec5)

    Begin block 0x1ec5
    prev=[0x90a], succ=[0x93f]
    =================================
    0x1ec6: v1ec6(0x4) = CONST 
    0x1ec8: v1ec8(0x20) = CONST 
    0x1eca: MSTORE v1ec8(0x20), v1ec6(0x4)
    0x1ecc: v1ecc(0x0) = CONST 
    0x1ece: MSTORE v1ecc(0x0), v92f
    0x1ecf: v1ecf(0x40) = CONST 
    0x1ed1: v1ed1(0x0) = CONST 
    0x1ed3: v1ed3 = SHA3 v1ed1(0x0), v1ecf(0x40)
    0x1ed4: v1ed4(0x0) = CONST 
    0x1ed8: v1ed8 = SLOAD v1ed3
    0x1eda: v1eda(0x100) = CONST 
    0x1edd: v1edd(0x1) = EXP v1eda(0x100), v1ed4(0x0)
    0x1edf: v1edf = DIV v1ed8, v1edd(0x1)
    0x1ee0: v1ee0(0xff) = CONST 
    0x1ee2: v1ee2 = AND v1ee0(0xff), v1edf
    0x1ee4: JUMP v90c(0x93f)

    Begin block 0x93f
    prev=[0x1ec5], succ=[]
    =================================
    0x940: v940(0x40) = CONST 
    0x942: v942 = MLOAD v940(0x40)
    0x945: v945 = ISZERO v1ee2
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
    0x97f: v97f(0x1ee5) = CONST 
    0x985: v985(0xffffffff) = CONST 
    0x98a: v98a(0x1ee5) = AND v985(0xffffffff), v97f(0x1ee5)
    0x98b: v98b_0 = CALLPRIVATE v98a(0x1ee5), v959arg0, v97e, v978(0x98c)

    Begin block 0x98c
    prev=[0x977], succ=[0x9a7]
    =================================
    0x98d: v98d(0x8) = CONST 
    0x991: SSTORE v98d(0x8), v98b_0
    0x993: v993(0x9a7) = CONST 
    0x997: v997(0x9) = CONST 
    0x999: v999 = SLOAD v997(0x9)
    0x99a: v99a(0x1f01) = CONST 
    0x9a0: v9a0(0xffffffff) = CONST 
    0x9a5: v9a5(0x1f01) = AND v9a0(0xffffffff), v99a(0x1f01)
    0x9a6: v9a6_0 = CALLPRIVATE v9a5(0x1f01), v959arg0, v999, v993(0x9a7)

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
    0x9f2: v9f2(0x1ee5) = CONST 
    0x9f8: v9f8(0xffffffff) = CONST 
    0x9fd: v9fd(0x1ee5) = AND v9f8(0xffffffff), v9f2(0x1ee5)
    0x9fe: v9fe_0 = CALLPRIVATE v9fd(0x1ee5), v959arg0, v9f1, v9ae(0x9ff)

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
    prev=[0xb16], succ=[0x19554]
    =================================
    0xb21: vb21(0x0) = CONST 
    0xb25: vb25(0x19554) = CONST 
    0xb28: JUMP vb25(0x19554)

    Begin block 0x19554
    prev=[0xb21], succ=[]
    =================================
    0x19559: RETURNPRIVATE vb16arg2, vb21(0x0)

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
    prev=[0xb3a], succ=[0x195e2]
    =================================
    0x7a7a: v7a7a(0x195e2) = CONST 
    0x7a9a: JUMP v7a7a(0x195e2)

    Begin block 0x195e2
    prev=[0xb44], succ=[]
    =================================
    0x195e7: RETURNPRIVATE vb16arg2, vb2c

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
    0x847a: v847a(0xbb9) = CONST 
    0x849a: JUMP v847a(0xbb9)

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
    0xbc1: vbc1(0x1) = CONST 
    0xbc4: vbc4 = MUL vb95, vbc1(0x1)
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
    0x8e7a: v8e7a(0xbd1) = CONST 
    0x8e9a: JUMP v8e7a(0xbd1)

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
    0x987a: v987a(0xbf0) = CONST 
    0x989a: JUMP v987a(0xbf0)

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
    0xbf8: vbf8(0x4) = CONST 
    0xbfb: vbfb = MUL vb95, vbf8(0x4)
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
    0xa27a: va27a(0xc08) = CONST 
    0xa29a: JUMP va27a(0xc08)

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
    0xc1c: vc1c(0x28) = CONST 
    0xc1f: vc1f = MUL vb95, vc1c(0x28)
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
    0xac7a: vac7a(0xc2c) = CONST 
    0xac9a: JUMP vac7a(0xc2c)

    Begin block 0xc2c
    prev=[0xc08, 0xc28], succ=[0xc3f]
    =================================
    0xc2c_0x0: vc2c_0 = PHI vb98(0x0), vbce, vc05, vc29
    0xc2d: vc2d(0xc3f) = CONST 
    0xc32: vc32(0x1ee5) = CONST 
    0xc38: vc38(0xffffffff) = CONST 
    0xc3d: vc3d(0x1ee5) = AND vc38(0xffffffff), vc32(0x1ee5)
    0xc3e: vc3e_0 = CALLPRIVATE vc3d(0x1ee5), vc2c_0, vb95, vc2d(0xc3f)

    Begin block 0xc3f
    prev=[0xc2c], succ=[0xc4e, 0xc52]
    =================================
    0xc42: vc42(0x9) = CONST 
    0xc44: vc44 = SLOAD vc42(0x9)
    0xc46: vc46 = GT vc3e_0, vc44
    0xc47: vc47 = ISZERO vc46
    0xc48: vc48 = ISZERO vc47
    0xc49: vc49 = ISZERO vc48
    0xc4a: vc4a(0xc52) = CONST 
    0xc4d: JUMPI vc4a(0xc52), vc49

    Begin block 0xc4e
    prev=[0xc3f], succ=[]
    =================================
    0xc4e: vc4e(0x0) = CONST 
    0xc51: REVERT vc4e(0x0), vc4e(0x0)

    Begin block 0xc52
    prev=[0xc3f], succ=[0xc5c]
    =================================
    0xc53: vc53(0xc5c) = CONST 
    0xc58: vc58(0x959) = CONST 
    0xc5b: vc5b_0 = CALLPRIVATE vc58(0x959), vc3e_0, vb4earg1, vc53(0xc5c)

    Begin block 0xc5c
    prev=[0xc52], succ=[]
    =================================
    0xc62: RETURNPRIVATE vb4earg2

}

function 0xc9c(vc9carg0, vc9carg1, vc9carg2) private {
    Begin block 0xc9c
    prev=[], succ=[0xca9, 0xd2b]
    =================================
    0xc9d: vc9d(0x0) = CONST 
    0xca1: vca1 = EQ vc9carg0, vc9d(0x0)
    0xca2: vca2 = ISZERO vca1
    0xca4: vca4 = ISZERO vca2
    0xca5: vca5(0xd2b) = CONST 
    0xca8: JUMPI vca5(0xd2b), vca4

    Begin block 0xca9
    prev=[0xc9c], succ=[0xd2b]
    =================================
    0xcaa: vcaa(0x0) = CONST 
    0xcac: vcac(0x3) = CONST 
    0xcae: vcae(0x0) = CONST 
    0xcb0: vcb0 = CALLER 
    0xcb1: vcb1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcc6: vcc6 = AND vcb1(0xffffffffffffffffffffffffffffffffffffffff), vcb0
    0xcc7: vcc7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcdc: vcdc = AND vcc7(0xffffffffffffffffffffffffffffffffffffffff), vcc6
    0xcde: MSTORE vcae(0x0), vcdc
    0xcdf: vcdf(0x20) = CONST 
    0xce1: vce1(0x20) = ADD vcdf(0x20), vcae(0x0)
    0xce4: MSTORE vce1(0x20), vcac(0x3)
    0xce5: vce5(0x20) = CONST 
    0xce7: vce7(0x40) = ADD vce5(0x20), vce1(0x20)
    0xce8: vce8(0x0) = CONST 
    0xcea: vcea = SHA3 vce8(0x0), vce7(0x40)
    0xceb: vceb(0x0) = CONST 
    0xcee: vcee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd03: vd03 = AND vcee(0xffffffffffffffffffffffffffffffffffffffff), vc9carg1
    0xd04: vd04(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd19: vd19 = AND vd04(0xffffffffffffffffffffffffffffffffffffffff), vd03
    0xd1b: MSTORE vceb(0x0), vd19
    0xd1c: vd1c(0x20) = CONST 
    0xd1e: vd1e(0x20) = ADD vd1c(0x20), vceb(0x0)
    0xd21: MSTORE vd1e(0x20), vcea
    0xd22: vd22(0x20) = CONST 
    0xd24: vd24(0x40) = ADD vd22(0x20), vd1e(0x20)
    0xd25: vd25(0x0) = CONST 
    0xd27: vd27 = SHA3 vd25(0x0), vd24(0x40)
    0xd28: vd28 = SLOAD vd27
    0xd29: vd29 = EQ vd28, vcaa(0x0)
    0xd2a: vd2a = ISZERO vd29
    0xb67a: vb67a(0xd2b) = CONST 
    0xb69a: JUMP vb67a(0xd2b)

    Begin block 0xd2b
    prev=[0xc9c, 0xca9], succ=[0xd31, 0xd39]
    =================================
    0xd2b_0x0: vd2b_0 = PHI vca2, vd2a
    0xd2c: vd2c = ISZERO vd2b_0
    0xd2d: vd2d(0xd39) = CONST 
    0xd30: JUMPI vd2d(0xd39), vd2c

    Begin block 0xd31
    prev=[0xd2b], succ=[0x19579]
    =================================
    0xd31: vd31(0x0) = CONST 
    0xd35: vd35(0x19579) = CONST 
    0xd38: JUMP vd35(0x19579)

    Begin block 0x19579
    prev=[0xd31], succ=[]
    =================================
    0x1957e: RETURNPRIVATE vc9carg2, vd31(0x0)

    Begin block 0xd39
    prev=[0xd2b], succ=[0x19607]
    =================================
    0xd3b: vd3b(0x3) = CONST 
    0xd3d: vd3d(0x0) = CONST 
    0xd3f: vd3f = CALLER 
    0xd40: vd40(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd55: vd55 = AND vd40(0xffffffffffffffffffffffffffffffffffffffff), vd3f
    0xd56: vd56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd6b: vd6b = AND vd56(0xffffffffffffffffffffffffffffffffffffffff), vd55
    0xd6d: MSTORE vd3d(0x0), vd6b
    0xd6e: vd6e(0x20) = CONST 
    0xd70: vd70(0x20) = ADD vd6e(0x20), vd3d(0x0)
    0xd73: MSTORE vd70(0x20), vd3b(0x3)
    0xd74: vd74(0x20) = CONST 
    0xd76: vd76(0x40) = ADD vd74(0x20), vd70(0x20)
    0xd77: vd77(0x0) = CONST 
    0xd79: vd79 = SHA3 vd77(0x0), vd76(0x40)
    0xd7a: vd7a(0x0) = CONST 
    0xd7d: vd7d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd92: vd92 = AND vd7d(0xffffffffffffffffffffffffffffffffffffffff), vc9carg1
    0xd93: vd93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xda8: vda8 = AND vd93(0xffffffffffffffffffffffffffffffffffffffff), vd92
    0xdaa: MSTORE vd7a(0x0), vda8
    0xdab: vdab(0x20) = CONST 
    0xdad: vdad(0x20) = ADD vdab(0x20), vd7a(0x0)
    0xdb0: MSTORE vdad(0x20), vd79
    0xdb1: vdb1(0x20) = CONST 
    0xdb3: vdb3(0x40) = ADD vdb1(0x20), vdad(0x20)
    0xdb4: vdb4(0x0) = CONST 
    0xdb6: vdb6 = SHA3 vdb4(0x0), vdb3(0x40)
    0xdb9: SSTORE vdb6, vc9carg0
    0xdbc: vdbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd1: vdd1 = AND vdbc(0xffffffffffffffffffffffffffffffffffffffff), vc9carg1
    0xdd2: vdd2 = CALLER 
    0xdd3: vdd3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xde8: vde8 = AND vdd3(0xffffffffffffffffffffffffffffffffffffffff), vdd2
    0xde9: vde9(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xe0b: ve0b(0x40) = CONST 
    0xe0d: ve0d = MLOAD ve0b(0x40)
    0xe11: MSTORE ve0d, vc9carg0
    0xe12: ve12(0x20) = CONST 
    0xe14: ve14 = ADD ve12(0x20), ve0d
    0xe18: ve18(0x40) = CONST 
    0xe1a: ve1a = MLOAD ve18(0x40)
    0xe1d: ve1d = SUB ve14, ve1a
    0xe1f: LOG3 ve1a, ve1d, vde9(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vde8, vdd1
    0xe20: ve20(0x1) = CONST 
    0xc07a: vc07a(0x19607) = CONST 
    0xc09a: JUMP vc07a(0x19607)

    Begin block 0x19607
    prev=[0xd39], succ=[]
    =================================
    0x1960c: RETURNPRIVATE vc9carg2, ve20(0x1)

}

