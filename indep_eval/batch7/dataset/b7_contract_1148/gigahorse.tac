// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1148
// Public functions (31):
//   acceptOwnership()  [0x79ba5097]
//   addSupport(address)  [0xbc201a9d]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   cancelMigration()  [0x10639ea0]
//   closeICO()  [0x54238645]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   manualMigrate(address)  [0x25cb366d]
//   migrate()  [0x8fd3ab80]
//   migrationAgent()  [0x8328dbcd]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   pendingOwner()  [0xe30c3978]
//   refundTokens(address,uint256)  [0x549c6bbb]
//   removeSupport(address)  [0x3160d63b]
//   setMigrationAgent(address)  [0x75e2ff65]
//   setTokensPerEther(uint256)  [0x904bd6d0]
//   startICO()  [0x7fa8c158]
//   startMigration()  [0x18264f33]
//   state()  [0xc19d93fb]
//   supportAccounts(address)  [0x7f05c3a6]
//   symbol()  [0x95d89b41]
//   tokensPerEther()  [0xf856d605]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   withdrawEther(uint256)  [0x3bed33ce]
//   withdrawTokens(uint256)  [0x315a095d]
// Storage (15 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x7_0_0]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-19, width 20 bytes (address-sized)   [stor0xb_0_19]
//   slot 0xc, type: string   [from StorageOffset_Type]
//   slot 0xd, type: string   [from StorageOffset_Type]
//   slot 0xe, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xe_0_0]
//   slot 0xf, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (16):
//   acceptOwnership() guarded by stor0x2_0_19 [owner/access-guarded]
//   addSupport(address) guarded by stor0x1_0_19 [owner/access-guarded]
//   approve(address,uint256) guarded by 0x3
//   approve(address,uint256) guarded by 0x6
//   approve(address,uint256) guarded by 0xf
//   approve(address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   cancelMigration() guarded by stor0x1_0_19 [owner/access-guarded]
//   closeICO() guarded by stor0x1_0_19 [owner/access-guarded]
//   fallback() guarded by CONSTANT_0x0
//   refundTokens(address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   removeSupport(address) guarded by stor0x1_0_19 [owner/access-guarded]
//   setMigrationAgent(address) guarded by stor0x1_0_19 [owner/access-guarded]
//   setTokensPerEther(uint256) guarded by 0x3
//   setTokensPerEther(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   startICO() guarded by 0x3
//   startICO() guarded by stor0x1_0_19 [owner/access-guarded]
//   startMigration() guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x3
//   transfer(address,uint256) guarded by 0x6
//   transfer(address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   transferFrom(address,address,uint256) guarded by 0xf
//   transferOwnership(address) guarded by stor0x1_0_19 [owner/access-guarded]
//   withdrawTokens(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x5ea44]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x4b444: v4b444(0x5ea44) = CONST 
    0x4b464: JUMPI v4b444(0x5ea44), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x5f444]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0x4be44: v4be44(0x5f444) = CONST 
    0x4be64: JUMPI v4be44(0x5f444), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x5fe44]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0x4c844: v4c844(0x5fe44) = CONST 
    0x4c864: JUMPI v4c844(0x5fe44), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x60844]
    =================================
    0x4d: v4d(0x10639ea0) = CONST 
    0x52: v52 = EQ v4d(0x10639ea0), v35
    0x4d244: v4d244(0x60844) = CONST 
    0x4d264: JUMPI v4d244(0x60844), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x61244]
    =================================
    0x58: v58(0x18160ddd) = CONST 
    0x5d: v5d = EQ v58(0x18160ddd), v35
    0x4dc44: v4dc44(0x61244) = CONST 
    0x4dc64: JUMPI v4dc44(0x61244), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x61c44]
    =================================
    0x63: v63(0x18264f33) = CONST 
    0x68: v68 = EQ v63(0x18264f33), v35
    0x4e644: v4e644(0x61c44) = CONST 
    0x4e664: JUMPI v4e644(0x61c44), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x62644]
    =================================
    0x6e: v6e(0x23b872dd) = CONST 
    0x73: v73 = EQ v6e(0x23b872dd), v35
    0x4f044: v4f044(0x62644) = CONST 
    0x4f064: JUMPI v4f044(0x62644), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x63044]
    =================================
    0x79: v79(0x25cb366d) = CONST 
    0x7e: v7e = EQ v79(0x25cb366d), v35
    0x4fa44: v4fa44(0x63044) = CONST 
    0x4fa64: JUMPI v4fa44(0x63044), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x63a44]
    =================================
    0x84: v84(0x313ce567) = CONST 
    0x89: v89 = EQ v84(0x313ce567), v35
    0x50444: v50444(0x63a44) = CONST 
    0x50464: JUMPI v50444(0x63a44), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x64444]
    =================================
    0x8f: v8f(0x315a095d) = CONST 
    0x94: v94 = EQ v8f(0x315a095d), v35
    0x50e44: v50e44(0x64444) = CONST 
    0x50e64: JUMPI v50e44(0x64444), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x64e44]
    =================================
    0x9a: v9a(0x3160d63b) = CONST 
    0x9f: v9f = EQ v9a(0x3160d63b), v35
    0x51844: v51844(0x64e44) = CONST 
    0x51864: JUMPI v51844(0x64e44), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x65844]
    =================================
    0xa5: va5(0x3bed33ce) = CONST 
    0xaa: vaa = EQ va5(0x3bed33ce), v35
    0x52244: v52244(0x65844) = CONST 
    0x52264: JUMPI v52244(0x65844), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x66244]
    =================================
    0xb0: vb0(0x54238645) = CONST 
    0xb5: vb5 = EQ vb0(0x54238645), v35
    0x52c44: v52c44(0x66244) = CONST 
    0x52c64: JUMPI v52c44(0x66244), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x66c44]
    =================================
    0xbb: vbb(0x549c6bbb) = CONST 
    0xc0: vc0 = EQ vbb(0x549c6bbb), v35
    0x53644: v53644(0x66c44) = CONST 
    0x53664: JUMPI v53644(0x66c44), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x67644]
    =================================
    0xc6: vc6(0x70a08231) = CONST 
    0xcb: vcb = EQ vc6(0x70a08231), v35
    0x54044: v54044(0x67644) = CONST 
    0x54064: JUMPI v54044(0x67644), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x68044]
    =================================
    0xd1: vd1(0x75e2ff65) = CONST 
    0xd6: vd6 = EQ vd1(0x75e2ff65), v35
    0x54a44: v54a44(0x68044) = CONST 
    0x54a64: JUMPI v54a44(0x68044), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x68a44]
    =================================
    0xdc: vdc(0x79ba5097) = CONST 
    0xe1: ve1 = EQ vdc(0x79ba5097), v35
    0x55444: v55444(0x68a44) = CONST 
    0x55464: JUMPI v55444(0x68a44), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x69444]
    =================================
    0xe7: ve7(0x7f05c3a6) = CONST 
    0xec: vec = EQ ve7(0x7f05c3a6), v35
    0x55e44: v55e44(0x69444) = CONST 
    0x55e64: JUMPI v55e44(0x69444), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x69e44]
    =================================
    0xf2: vf2(0x7fa8c158) = CONST 
    0xf7: vf7 = EQ vf2(0x7fa8c158), v35
    0x56844: v56844(0x69e44) = CONST 
    0x56864: JUMPI v56844(0x69e44), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x6a844]
    =================================
    0xfd: vfd(0x8328dbcd) = CONST 
    0x102: v102 = EQ vfd(0x8328dbcd), v35
    0x57244: v57244(0x6a844) = CONST 
    0x57264: JUMPI v57244(0x6a844), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x6b244]
    =================================
    0x108: v108(0x8da5cb5b) = CONST 
    0x10d: v10d = EQ v108(0x8da5cb5b), v35
    0x57c44: v57c44(0x6b244) = CONST 
    0x57c64: JUMPI v57c44(0x6b244), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0x6bc44]
    =================================
    0x113: v113(0x8fd3ab80) = CONST 
    0x118: v118 = EQ v113(0x8fd3ab80), v35
    0x58644: v58644(0x6bc44) = CONST 
    0x58664: JUMPI v58644(0x6bc44), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0x6c644]
    =================================
    0x11e: v11e(0x904bd6d0) = CONST 
    0x123: v123 = EQ v11e(0x904bd6d0), v35
    0x59044: v59044(0x6c644) = CONST 
    0x59064: JUMPI v59044(0x6c644), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0x6d044]
    =================================
    0x129: v129(0x95d89b41) = CONST 
    0x12e: v12e = EQ v129(0x95d89b41), v35
    0x59a44: v59a44(0x6d044) = CONST 
    0x59a64: JUMPI v59a44(0x6d044), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0x6da44]
    =================================
    0x134: v134(0xa9059cbb) = CONST 
    0x139: v139 = EQ v134(0xa9059cbb), v35
    0x5a444: v5a444(0x6da44) = CONST 
    0x5a464: JUMPI v5a444(0x6da44), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0x6e444]
    =================================
    0x13f: v13f(0xbc201a9d) = CONST 
    0x144: v144 = EQ v13f(0xbc201a9d), v35
    0x5ae44: v5ae44(0x6e444) = CONST 
    0x5ae64: JUMPI v5ae44(0x6e444), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0x6ee44]
    =================================
    0x14a: v14a(0xc19d93fb) = CONST 
    0x14f: v14f = EQ v14a(0xc19d93fb), v35
    0x5b844: v5b844(0x6ee44) = CONST 
    0x5b864: JUMPI v5b844(0x6ee44), v14f

    Begin block 0x154
    prev=[0x149], succ=[0x15f, 0x6f844]
    =================================
    0x155: v155(0xdd62ed3e) = CONST 
    0x15a: v15a = EQ v155(0xdd62ed3e), v35
    0x5c244: v5c244(0x6f844) = CONST 
    0x5c264: JUMPI v5c244(0x6f844), v15a

    Begin block 0x15f
    prev=[0x154], succ=[0x16a, 0x70244]
    =================================
    0x160: v160(0xe30c3978) = CONST 
    0x165: v165 = EQ v160(0xe30c3978), v35
    0x5cc44: v5cc44(0x70244) = CONST 
    0x5cc64: JUMPI v5cc44(0x70244), v165

    Begin block 0x16a
    prev=[0x15f], succ=[0x175, 0x70c44]
    =================================
    0x16b: v16b(0xf2fde38b) = CONST 
    0x170: v170 = EQ v16b(0xf2fde38b), v35
    0x5d644: v5d644(0x70c44) = CONST 
    0x5d664: JUMPI v5d644(0x70c44), v170

    Begin block 0x175
    prev=[0x16a], succ=[0x5ea44, 0x71644]
    =================================
    0x176: v176(0xf856d605) = CONST 
    0x17b: v17b = EQ v176(0xf856d605), v35
    0x5e044: v5e044(0x71644) = CONST 
    0x5e064: JUMPI v5e044(0x71644), v17b

    Begin block 0x5ea44
    prev=[0x0, 0x175], succ=[]
    =================================
    0x5ea64: v5ea64(0x180) = CONST 
    0x5ea84: CALLPRIVATE v5ea64(0x180)

    Begin block 0x71644
    prev=[0x175], succ=[]
    =================================
    0x71664: v71664(0xc19) = CONST 
    0x71684: CALLPRIVATE v71664(0xc19)

    Begin block 0x70c44
    prev=[0x16a], succ=[]
    =================================
    0x70c64: v70c64(0xbe0) = CONST 
    0x70c84: CALLPRIVATE v70c64(0xbe0)

    Begin block 0x70244
    prev=[0x15f], succ=[]
    =================================
    0x70264: v70264(0xb8b) = CONST 
    0x70284: CALLPRIVATE v70264(0xb8b)

    Begin block 0x6f844
    prev=[0x154], succ=[]
    =================================
    0x6f864: v6f864(0xb1f) = CONST 
    0x6f884: CALLPRIVATE v6f864(0xb1f)

    Begin block 0x6ee44
    prev=[0x149], succ=[]
    =================================
    0x6ee64: v6ee64(0xae8) = CONST 
    0x6ee84: CALLPRIVATE v6ee64(0xae8)

    Begin block 0x6e444
    prev=[0x13e], succ=[]
    =================================
    0x6e464: v6e464(0xaaf) = CONST 
    0x6e484: CALLPRIVATE v6e464(0xaaf)

    Begin block 0x6da44
    prev=[0x133], succ=[]
    =================================
    0x6da64: v6da64(0xa55) = CONST 
    0x6da84: CALLPRIVATE v6da64(0xa55)

    Begin block 0x6d044
    prev=[0x128], succ=[]
    =================================
    0x6d064: v6d064(0x9c7) = CONST 
    0x6d084: CALLPRIVATE v6d064(0x9c7)

    Begin block 0x6c644
    prev=[0x11d], succ=[]
    =================================
    0x6c664: v6c664(0x9a4) = CONST 
    0x6c684: CALLPRIVATE v6c664(0x9a4)

    Begin block 0x6bc44
    prev=[0x112], succ=[]
    =================================
    0x6bc64: v6bc64(0x98f) = CONST 
    0x6bc84: CALLPRIVATE v6bc64(0x98f)

    Begin block 0x6b244
    prev=[0x107], succ=[]
    =================================
    0x6b264: v6b264(0x93a) = CONST 
    0x6b284: CALLPRIVATE v6b264(0x93a)

    Begin block 0x6a844
    prev=[0xfc], succ=[]
    =================================
    0x6a864: v6a864(0x8e5) = CONST 
    0x6a884: CALLPRIVATE v6a864(0x8e5)

    Begin block 0x69e44
    prev=[0xf1], succ=[]
    =================================
    0x69e64: v69e64(0x8d0) = CONST 
    0x69e84: CALLPRIVATE v69e64(0x8d0)

    Begin block 0x69444
    prev=[0xe6], succ=[]
    =================================
    0x69464: v69464(0x87f) = CONST 
    0x69484: CALLPRIVATE v69464(0x87f)

    Begin block 0x68a44
    prev=[0xdb], succ=[]
    =================================
    0x68a64: v68a64(0x86a) = CONST 
    0x68a84: CALLPRIVATE v68a64(0x86a)

    Begin block 0x68044
    prev=[0xd0], succ=[]
    =================================
    0x68064: v68064(0x831) = CONST 
    0x68084: CALLPRIVATE v68064(0x831)

    Begin block 0x67644
    prev=[0xc5], succ=[]
    =================================
    0x67664: v67664(0x7e4) = CONST 
    0x67684: CALLPRIVATE v67664(0x7e4)

    Begin block 0x66c44
    prev=[0xba], succ=[]
    =================================
    0x66c64: v66c64(0x7a2) = CONST 
    0x66c84: CALLPRIVATE v66c64(0x7a2)

    Begin block 0x66244
    prev=[0xaf], succ=[]
    =================================
    0x66264: v66264(0x78d) = CONST 
    0x66284: CALLPRIVATE v66264(0x78d)

    Begin block 0x65844
    prev=[0xa4], succ=[]
    =================================
    0x65864: v65864(0x76a) = CONST 
    0x65884: CALLPRIVATE v65864(0x76a)

    Begin block 0x64e44
    prev=[0x99], succ=[]
    =================================
    0x64e64: v64e64(0x731) = CONST 
    0x64e84: CALLPRIVATE v64e64(0x731)

    Begin block 0x64444
    prev=[0x8e], succ=[]
    =================================
    0x64464: v64464(0x70e) = CONST 
    0x64484: CALLPRIVATE v64464(0x70e)

    Begin block 0x63a44
    prev=[0x83], succ=[]
    =================================
    0x63a64: v63a64(0x6df) = CONST 
    0x63a84: CALLPRIVATE v63a64(0x6df)

    Begin block 0x63044
    prev=[0x78], succ=[]
    =================================
    0x63064: v63064(0x6a6) = CONST 
    0x63084: CALLPRIVATE v63064(0x6a6)

    Begin block 0x62644
    prev=[0x6d], succ=[]
    =================================
    0x62664: v62664(0x62d) = CONST 
    0x62684: CALLPRIVATE v62664(0x62d)

    Begin block 0x61c44
    prev=[0x62], succ=[]
    =================================
    0x61c64: v61c64(0x618) = CONST 
    0x61c84: CALLPRIVATE v61c64(0x618)

    Begin block 0x61244
    prev=[0x57], succ=[]
    =================================
    0x61264: v61264(0x5ef) = CONST 
    0x61284: CALLPRIVATE v61264(0x5ef)

    Begin block 0x60844
    prev=[0x4c], succ=[]
    =================================
    0x60864: v60864(0x5da) = CONST 
    0x60884: CALLPRIVATE v60864(0x5da)

    Begin block 0x5fe44
    prev=[0x41], succ=[]
    =================================
    0x5fe64: v5fe64(0x580) = CONST 
    0x5fe84: CALLPRIVATE v5fe64(0x580)

    Begin block 0x5f444
    prev=[0xd], succ=[]
    =================================
    0x5f464: v5f464(0x4f2) = CONST 
    0x5f484: CALLPRIVATE v5f464(0x4f2)

}

function fallback()() public {
    Begin block 0x180
    prev=[], succ=[0x1bb, 0x1bf]
    =================================
    0x181: v181(0x0) = CONST 
    0x184: v184(0x0) = CONST 
    0x186: v186(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19b: v19b(0x0) = AND v186(0xffffffffffffffffffffffffffffffffffffffff), v184(0x0)
    0x19c: v19c = CALLER 
    0x19d: v19d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b2: v1b2 = AND v19d(0xffffffffffffffffffffffffffffffffffffffff), v19c
    0x1b3: v1b3 = EQ v1b2, v19b(0x0)
    0x1b4: v1b4 = ISZERO v1b3
    0x1b5: v1b5 = ISZERO v1b4
    0x1b6: v1b6 = ISZERO v1b5
    0x1b7: v1b7(0x1bf) = CONST 
    0x1ba: JUMPI v1b7(0x1bf), v1b6

    Begin block 0x1bb
    prev=[0x180], succ=[]
    =================================
    0x1bb: v1bb(0x0) = CONST 
    0x1be: REVERT v1bb(0x0), v1bb(0x0)

    Begin block 0x1bf
    prev=[0x180], succ=[0x1cb, 0x1cc]
    =================================
    0x1c0: v1c0(0x1) = CONST 
    0x1c2: v1c2(0x3) = CONST 
    0x1c5: v1c5(0x0) = GT v1c0(0x1), v1c2(0x3)
    0x1c6: v1c6(0x1) = ISZERO v1c5(0x0)
    0x1c7: v1c7(0x1cc) = CONST 
    0x1ca: JUMPI v1c7(0x1cc), v1c6(0x1)

    Begin block 0x1cb
    prev=[0x1bf], succ=[]
    =================================
    0x1cb: THROW 

    Begin block 0x1cc
    prev=[0x1bf], succ=[0x1e6, 0x1e7]
    =================================
    0x1cd: v1cd(0x7) = CONST 
    0x1cf: v1cf(0x0) = CONST 
    0x1d2: v1d2 = SLOAD v1cd(0x7)
    0x1d4: v1d4(0x100) = CONST 
    0x1d7: v1d7(0x1) = EXP v1d4(0x100), v1cf(0x0)
    0x1d9: v1d9 = DIV v1d2, v1d7(0x1)
    0x1da: v1da(0xff) = CONST 
    0x1dc: v1dc = AND v1da(0xff), v1d9
    0x1dd: v1dd(0x3) = CONST 
    0x1e0: v1e0 = GT v1dc, v1dd(0x3)
    0x1e1: v1e1 = ISZERO v1e0
    0x1e2: v1e2(0x1e7) = CONST 
    0x1e5: JUMPI v1e2(0x1e7), v1e1

    Begin block 0x1e6
    prev=[0x1cc], succ=[]
    =================================
    0x1e6: THROW 

    Begin block 0x1e7
    prev=[0x1cc], succ=[0x1ee, 0x217]
    =================================
    0x1e8: v1e8 = EQ v1dc, v1c0(0x1)
    0x1ea: v1ea(0x217) = CONST 
    0x1ed: JUMPI v1ea(0x217), v1e8

    Begin block 0x1ee
    prev=[0x1e7], succ=[0x1f9, 0x1fa]
    =================================
    0x1ef: v1ef(0x3) = CONST 
    0x1f3: v1f3(0x0) = GT v1ef(0x3), v1ef(0x3)
    0x1f4: v1f4(0x1) = ISZERO v1f3(0x0)
    0x1f5: v1f5(0x1fa) = CONST 
    0x1f8: JUMPI v1f5(0x1fa), v1f4(0x1)

    Begin block 0x1f9
    prev=[0x1ee], succ=[]
    =================================
    0x1f9: THROW 

    Begin block 0x1fa
    prev=[0x1ee], succ=[0x214, 0x215]
    =================================
    0x1fb: v1fb(0x7) = CONST 
    0x1fd: v1fd(0x0) = CONST 
    0x200: v200 = SLOAD v1fb(0x7)
    0x202: v202(0x100) = CONST 
    0x205: v205(0x1) = EXP v202(0x100), v1fd(0x0)
    0x207: v207 = DIV v200, v205(0x1)
    0x208: v208(0xff) = CONST 
    0x20a: v20a = AND v208(0xff), v207
    0x20b: v20b(0x3) = CONST 
    0x20e: v20e = GT v20a, v20b(0x3)
    0x20f: v20f = ISZERO v20e
    0x210: v210(0x215) = CONST 
    0x213: JUMPI v210(0x215), v20f

    Begin block 0x214
    prev=[0x1fa], succ=[]
    =================================
    0x214: THROW 

    Begin block 0x215
    prev=[0x1fa], succ=[0x217]
    =================================
    0x216: v216 = EQ v20a, v1ef(0x3)
    0x6474: v6474(0x217) = CONST 
    0x6494: JUMP v6474(0x217)

    Begin block 0x217
    prev=[0x1e7, 0x215], succ=[0x21e, 0x222]
    =================================
    0x217_0x0: v217_0 = PHI v1e8, v216
    0x218: v218 = ISZERO v217_0
    0x219: v219 = ISZERO v218
    0x21a: v21a(0x222) = CONST 
    0x21d: JUMPI v21a(0x222), v219

    Begin block 0x21e
    prev=[0x217], succ=[]
    =================================
    0x21e: v21e(0x0) = CONST 
    0x221: REVERT v21e(0x0), v21e(0x0)

    Begin block 0x222
    prev=[0x217], succ=[0x22e, 0x22f]
    =================================
    0x223: v223(0x1) = CONST 
    0x225: v225(0x3) = CONST 
    0x228: v228(0x0) = GT v223(0x1), v225(0x3)
    0x229: v229(0x1) = ISZERO v228(0x0)
    0x22a: v22a(0x22f) = CONST 
    0x22d: JUMPI v22a(0x22f), v229(0x1)

    Begin block 0x22e
    prev=[0x222], succ=[]
    =================================
    0x22e: THROW 

    Begin block 0x22f
    prev=[0x222], succ=[0x249, 0x24a]
    =================================
    0x230: v230(0x7) = CONST 
    0x232: v232(0x0) = CONST 
    0x235: v235 = SLOAD v230(0x7)
    0x237: v237(0x100) = CONST 
    0x23a: v23a(0x1) = EXP v237(0x100), v232(0x0)
    0x23c: v23c = DIV v235, v23a(0x1)
    0x23d: v23d(0xff) = CONST 
    0x23f: v23f = AND v23d(0xff), v23c
    0x240: v240(0x3) = CONST 
    0x243: v243 = GT v23f, v240(0x3)
    0x244: v244 = ISZERO v243
    0x245: v245(0x24a) = CONST 
    0x248: JUMPI v245(0x24a), v244

    Begin block 0x249
    prev=[0x22f], succ=[]
    =================================
    0x249: THROW 

    Begin block 0x24a
    prev=[0x22f], succ=[0x251, 0x4d6]
    =================================
    0x24b: v24b = EQ v23f, v223(0x1)
    0x24c: v24c = ISZERO v24b
    0x24d: v24d(0x4d6) = CONST 
    0x250: JUMPI v24d(0x4d6), v24c

    Begin block 0x251
    prev=[0x24a], succ=[0x262, 0x266]
    =================================
    0x251: v251(0x2386f26fc10000) = CONST 
    0x259: v259 = CALLVALUE 
    0x25a: v25a = LT v259, v251(0x2386f26fc10000)
    0x25b: v25b = ISZERO v25a
    0x25c: v25c = ISZERO v25b
    0x25d: v25d = ISZERO v25c
    0x25e: v25e(0x266) = CONST 
    0x261: JUMPI v25e(0x266), v25d

    Begin block 0x262
    prev=[0x251], succ=[]
    =================================
    0x262: v262(0x0) = CONST 
    0x265: REVERT v262(0x0), v262(0x0)

    Begin block 0x266
    prev=[0x251], succ=[0x27c, 0x27d]
    =================================
    0x267: v267(0xde0b6b3a7640000) = CONST 
    0x270: v270(0xa) = CONST 
    0x272: v272 = SLOAD v270(0xa)
    0x273: v273 = CALLVALUE 
    0x274: v274 = MUL v273, v272
    0x276: v276(0x0) = ISZERO v267(0xde0b6b3a7640000)
    0x277: v277(0x1) = ISZERO v276(0x0)
    0x278: v278(0x27d) = CONST 
    0x27b: JUMPI v278(0x27d), v277(0x1)

    Begin block 0x27c
    prev=[0x266], succ=[]
    =================================
    0x27c: THROW 

    Begin block 0x27d
    prev=[0x266], succ=[0x2ca, 0x2ce]
    =================================
    0x27e: v27e = DIV v274, v267(0xde0b6b3a7640000)
    0x282: v282(0x6) = CONST 
    0x284: v284(0x0) = CONST 
    0x286: v286 = ADDRESS 
    0x287: v287(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29c: v29c = AND v287(0xffffffffffffffffffffffffffffffffffffffff), v286
    0x29d: v29d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b2: v2b2 = AND v29d(0xffffffffffffffffffffffffffffffffffffffff), v29c
    0x2b4: MSTORE v284(0x0), v2b2
    0x2b5: v2b5(0x20) = CONST 
    0x2b7: v2b7(0x20) = ADD v2b5(0x20), v284(0x0)
    0x2ba: MSTORE v2b7(0x20), v282(0x6)
    0x2bb: v2bb(0x20) = CONST 
    0x2bd: v2bd(0x40) = ADD v2bb(0x20), v2b7(0x20)
    0x2be: v2be(0x0) = CONST 
    0x2c0: v2c0 = SHA3 v2be(0x0), v2bd(0x40)
    0x2c1: v2c1 = SLOAD v2c0
    0x2c2: v2c2 = LT v2c1, v27e
    0x2c3: v2c3 = ISZERO v2c2
    0x2c4: v2c4 = ISZERO v2c3
    0x2c5: v2c5 = ISZERO v2c4
    0x2c6: v2c6(0x2ce) = CONST 
    0x2c9: JUMPI v2c6(0x2ce), v2c5

    Begin block 0x2ca
    prev=[0x27d], succ=[]
    =================================
    0x2ca: v2ca(0x0) = CONST 
    0x2cd: REVERT v2ca(0x0), v2ca(0x0)

    Begin block 0x2ce
    prev=[0x27d], succ=[0x320]
    =================================
    0x2cf: v2cf(0x320) = CONST 
    0x2d3: v2d3(0x6) = CONST 
    0x2d5: v2d5(0x0) = CONST 
    0x2d7: v2d7 = ADDRESS 
    0x2d8: v2d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ed: v2ed = AND v2d8(0xffffffffffffffffffffffffffffffffffffffff), v2d7
    0x2ee: v2ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x303: v303 = AND v2ee(0xffffffffffffffffffffffffffffffffffffffff), v2ed
    0x305: MSTORE v2d5(0x0), v303
    0x306: v306(0x20) = CONST 
    0x308: v308(0x20) = ADD v306(0x20), v2d5(0x0)
    0x30b: MSTORE v308(0x20), v2d3(0x6)
    0x30c: v30c(0x20) = CONST 
    0x30e: v30e(0x40) = ADD v30c(0x20), v308(0x20)
    0x30f: v30f(0x0) = CONST 
    0x311: v311 = SHA3 v30f(0x0), v30e(0x40)
    0x312: v312 = SLOAD v311
    0x313: v313(0xc42) = CONST 
    0x319: v319(0xffffffff) = CONST 
    0x31e: v31e(0xc42) = AND v319(0xffffffff), v313(0xc42)
    0x31f: v31f_0 = CALLPRIVATE v31e(0xc42), v27e, v312, v2cf(0x320)

    Begin block 0x320
    prev=[0x2ce], succ=[0x3b5]
    =================================
    0x321: v321(0x6) = CONST 
    0x323: v323(0x0) = CONST 
    0x325: v325 = ADDRESS 
    0x326: v326(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x33b: v33b = AND v326(0xffffffffffffffffffffffffffffffffffffffff), v325
    0x33c: v33c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x351: v351 = AND v33c(0xffffffffffffffffffffffffffffffffffffffff), v33b
    0x353: MSTORE v323(0x0), v351
    0x354: v354(0x20) = CONST 
    0x356: v356(0x20) = ADD v354(0x20), v323(0x0)
    0x359: MSTORE v356(0x20), v321(0x6)
    0x35a: v35a(0x20) = CONST 
    0x35c: v35c(0x40) = ADD v35a(0x20), v356(0x20)
    0x35d: v35d(0x0) = CONST 
    0x35f: v35f = SHA3 v35d(0x0), v35c(0x40)
    0x362: SSTORE v35f, v31f_0
    0x364: v364(0x3b5) = CONST 
    0x368: v368(0x6) = CONST 
    0x36a: v36a(0x0) = CONST 
    0x36c: v36c = CALLER 
    0x36d: v36d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x382: v382 = AND v36d(0xffffffffffffffffffffffffffffffffffffffff), v36c
    0x383: v383(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x398: v398 = AND v383(0xffffffffffffffffffffffffffffffffffffffff), v382
    0x39a: MSTORE v36a(0x0), v398
    0x39b: v39b(0x20) = CONST 
    0x39d: v39d(0x20) = ADD v39b(0x20), v36a(0x0)
    0x3a0: MSTORE v39d(0x20), v368(0x6)
    0x3a1: v3a1(0x20) = CONST 
    0x3a3: v3a3(0x40) = ADD v3a1(0x20), v39d(0x20)
    0x3a4: v3a4(0x0) = CONST 
    0x3a6: v3a6 = SHA3 v3a4(0x0), v3a3(0x40)
    0x3a7: v3a7 = SLOAD v3a6
    0x3a8: v3a8(0xc5b) = CONST 
    0x3ae: v3ae(0xffffffff) = CONST 
    0x3b3: v3b3(0xc5b) = AND v3ae(0xffffffff), v3a8(0xc5b)
    0x3b4: v3b4_0 = CALLPRIVATE v3b3(0xc5b), v27e, v3a7, v364(0x3b5)

    Begin block 0x3b5
    prev=[0x320], succ=[0x46b, 0x46c]
    =================================
    0x3b6: v3b6(0x6) = CONST 
    0x3b8: v3b8(0x0) = CONST 
    0x3ba: v3ba = CALLER 
    0x3bb: v3bb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d0: v3d0 = AND v3bb(0xffffffffffffffffffffffffffffffffffffffff), v3ba
    0x3d1: v3d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e6: v3e6 = AND v3d1(0xffffffffffffffffffffffffffffffffffffffff), v3d0
    0x3e8: MSTORE v3b8(0x0), v3e6
    0x3e9: v3e9(0x20) = CONST 
    0x3eb: v3eb(0x20) = ADD v3e9(0x20), v3b8(0x0)
    0x3ee: MSTORE v3eb(0x20), v3b6(0x6)
    0x3ef: v3ef(0x20) = CONST 
    0x3f1: v3f1(0x40) = ADD v3ef(0x20), v3eb(0x20)
    0x3f2: v3f2(0x0) = CONST 
    0x3f4: v3f4 = SHA3 v3f2(0x0), v3f1(0x40)
    0x3f7: SSTORE v3f4, v3b4_0
    0x3f9: v3f9 = CALLER 
    0x3fa: v3fa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x40f: v40f = AND v3fa(0xffffffffffffffffffffffffffffffffffffffff), v3f9
    0x410: v410 = ADDRESS 
    0x411: v411(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x426: v426 = AND v411(0xffffffffffffffffffffffffffffffffffffffff), v410
    0x427: v427(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x449: v449(0x40) = CONST 
    0x44b: v44b = MLOAD v449(0x40)
    0x44f: MSTORE v44b, v27e
    0x450: v450(0x20) = CONST 
    0x452: v452 = ADD v450(0x20), v44b
    0x456: v456(0x40) = CONST 
    0x458: v458 = MLOAD v456(0x40)
    0x45b: v45b = SUB v452, v458
    0x45d: LOG3 v458, v45b, v427(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v426, v40f
    0x45e: v45e(0x64) = CONST 
    0x460: v460(0x19) = CONST 
    0x462: v462 = CALLVALUE 
    0x463: v463 = MUL v462, v460(0x19)
    0x465: v465(0x0) = ISZERO v45e(0x64)
    0x466: v466(0x1) = ISZERO v465(0x0)
    0x467: v467(0x46c) = CONST 
    0x46a: JUMPI v467(0x46c), v466(0x1)

    Begin block 0x46b
    prev=[0x3b5], succ=[]
    =================================
    0x46b: THROW 

    Begin block 0x46c
    prev=[0x3b5], succ=[0x4cd, 0x4d1]
    =================================
    0x46d: v46d = DIV v463, v45e(0x64)
    0x470: v470(0xb) = CONST 
    0x472: v472(0x0) = CONST 
    0x475: v475 = SLOAD v470(0xb)
    0x477: v477(0x100) = CONST 
    0x47a: v47a(0x1) = EXP v477(0x100), v472(0x0)
    0x47c: v47c = DIV v475, v47a(0x1)
    0x47d: v47d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x492: v492 = AND v47d(0xffffffffffffffffffffffffffffffffffffffff), v47c
    0x493: v493(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a8: v4a8 = AND v493(0xffffffffffffffffffffffffffffffffffffffff), v492
    0x4a9: v4a9(0x8fc) = CONST 
    0x4af: v4af = ISZERO v46d
    0x4b0: v4b0 = MUL v4af, v4a9(0x8fc)
    0x4b2: v4b2(0x40) = CONST 
    0x4b4: v4b4 = MLOAD v4b2(0x40)
    0x4b5: v4b5(0x0) = CONST 
    0x4b7: v4b7(0x40) = CONST 
    0x4b9: v4b9 = MLOAD v4b7(0x40)
    0x4bc: v4bc = SUB v4b4, v4b9
    0x4c1: v4c1 = CALL v4b0, v4a8, v46d, v4b9, v4bc, v4b9, v4b5(0x0)
    0x4c7: v4c7 = ISZERO v4c1
    0x4c8: v4c8 = ISZERO v4c7
    0x4c9: v4c9(0x4d1) = CONST 
    0x4cc: JUMPI v4c9(0x4d1), v4c8

    Begin block 0x4cd
    prev=[0x46c], succ=[]
    =================================
    0x4cd: v4cd(0x0) = CONST 
    0x4d0: REVERT v4cd(0x0), v4cd(0x0)

    Begin block 0x4d1
    prev=[0x46c], succ=[0x4ee]
    =================================
    0x4d2: v4d2(0x4ee) = CONST 
    0x4d5: JUMP v4d2(0x4ee)

    Begin block 0x4ee
    prev=[0x4d1, 0x4ed], succ=[]
    =================================
    0x4f1: STOP 

    Begin block 0x4d6
    prev=[0x24a], succ=[0x4e1, 0x4e5]
    =================================
    0x4d7: v4d7(0x0) = CONST 
    0x4d9: v4d9 = CALLVALUE 
    0x4da: v4da = EQ v4d9, v4d7(0x0)
    0x4db: v4db = ISZERO v4da
    0x4dc: v4dc = ISZERO v4db
    0x4dd: v4dd(0x4e5) = CONST 
    0x4e0: JUMPI v4dd(0x4e5), v4dc

    Begin block 0x4e1
    prev=[0x4d6], succ=[]
    =================================
    0x4e1: v4e1(0x0) = CONST 
    0x4e4: REVERT v4e1(0x0), v4e1(0x0)

    Begin block 0x4e5
    prev=[0x4d6], succ=[0x4ed]
    =================================
    0x4e6: v4e6(0x4ed) = CONST 
    0x4e9: v4e9(0xc79) = CONST 
    0x4ec: CALLPRIVATE v4e9(0xc79), v4e6(0x4ed)

    Begin block 0x4ed
    prev=[0x4e5], succ=[0x4ee]
    =================================
    0x6e74: v6e74(0x4ee) = CONST 
    0x6e94: JUMP v6e74(0x4ee)

}

function 0x190d(v190darg0, v190darg1) private {
    Begin block 0x190d
    prev=[], succ=[0x1966, 0x19b4]
    =================================
    0x190e: v190e(0x0) = CONST 
    0x1910: v1910(0x1) = CONST 
    0x1912: v1912(0x0) = CONST 
    0x1915: v1915 = SLOAD v1910(0x1)
    0x1917: v1917(0x100) = CONST 
    0x191a: v191a(0x1) = EXP v1917(0x100), v1912(0x0)
    0x191c: v191c = DIV v1915, v191a(0x1)
    0x191d: v191d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1932: v1932 = AND v191d(0xffffffffffffffffffffffffffffffffffffffff), v191c
    0x1933: v1933(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1948: v1948 = AND v1933(0xffffffffffffffffffffffffffffffffffffffff), v1932
    0x1949: v1949 = CALLER 
    0x194a: v194a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x195f: v195f = AND v194a(0xffffffffffffffffffffffffffffffffffffffff), v1949
    0x1960: v1960 = EQ v195f, v1948
    0x1962: v1962(0x19b4) = CONST 
    0x1965: JUMPI v1962(0x19b4), v1960

    Begin block 0x1966
    prev=[0x190d], succ=[0x19b4]
    =================================
    0x1967: v1967(0x3) = CONST 
    0x1969: v1969(0x0) = CONST 
    0x196b: v196b = CALLER 
    0x196c: v196c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1981: v1981 = AND v196c(0xffffffffffffffffffffffffffffffffffffffff), v196b
    0x1982: v1982(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1997: v1997 = AND v1982(0xffffffffffffffffffffffffffffffffffffffff), v1981
    0x1999: MSTORE v1969(0x0), v1997
    0x199a: v199a(0x20) = CONST 
    0x199c: v199c(0x20) = ADD v199a(0x20), v1969(0x0)
    0x199f: MSTORE v199c(0x20), v1967(0x3)
    0x19a0: v19a0(0x20) = CONST 
    0x19a2: v19a2(0x40) = ADD v19a0(0x20), v199c(0x20)
    0x19a3: v19a3(0x0) = CONST 
    0x19a5: v19a5 = SHA3 v19a3(0x0), v19a2(0x40)
    0x19a6: v19a6(0x0) = CONST 
    0x19a9: v19a9 = SLOAD v19a5
    0x19ab: v19ab(0x100) = CONST 
    0x19ae: v19ae(0x1) = EXP v19ab(0x100), v19a6(0x0)
    0x19b0: v19b0 = DIV v19a9, v19ae(0x1)
    0x19b1: v19b1(0xff) = CONST 
    0x19b3: v19b3 = AND v19b1(0xff), v19b0
    0xd274: vd274(0x19b4) = CONST 
    0xd294: JUMP vd274(0x19b4)

    Begin block 0x19b4
    prev=[0x190d, 0x1966], succ=[0x19bb, 0x19bf]
    =================================
    0x19b4_0x0: v19b4_0 = PHI v1960, v19b3
    0x19b5: v19b5 = ISZERO v19b4_0
    0x19b6: v19b6 = ISZERO v19b5
    0x19b7: v19b7(0x19bf) = CONST 
    0x19ba: JUMPI v19b7(0x19bf), v19b6

    Begin block 0x19bb
    prev=[0x19b4], succ=[]
    =================================
    0x19bb: v19bb(0x0) = CONST 
    0x19be: REVERT v19bb(0x0), v19bb(0x0)

    Begin block 0x19bf
    prev=[0x19b4], succ=[0x19ca, 0x19cb]
    =================================
    0x19c0: v19c0(0x3) = CONST 
    0x19c4: v19c4(0x0) = GT v19c0(0x3), v19c0(0x3)
    0x19c5: v19c5(0x1) = ISZERO v19c4(0x0)
    0x19c6: v19c6(0x19cb) = CONST 
    0x19c9: JUMPI v19c6(0x19cb), v19c5(0x1)

    Begin block 0x19ca
    prev=[0x19bf], succ=[]
    =================================
    0x19ca: THROW 

    Begin block 0x19cb
    prev=[0x19bf], succ=[0x19e5, 0x19e6]
    =================================
    0x19cc: v19cc(0x7) = CONST 
    0x19ce: v19ce(0x0) = CONST 
    0x19d1: v19d1 = SLOAD v19cc(0x7)
    0x19d3: v19d3(0x100) = CONST 
    0x19d6: v19d6(0x1) = EXP v19d3(0x100), v19ce(0x0)
    0x19d8: v19d8 = DIV v19d1, v19d6(0x1)
    0x19d9: v19d9(0xff) = CONST 
    0x19db: v19db = AND v19d9(0xff), v19d8
    0x19dc: v19dc(0x3) = CONST 
    0x19df: v19df = GT v19db, v19dc(0x3)
    0x19e0: v19e0 = ISZERO v19df
    0x19e1: v19e1(0x19e6) = CONST 
    0x19e4: JUMPI v19e1(0x19e6), v19e0

    Begin block 0x19e5
    prev=[0x19cb], succ=[]
    =================================
    0x19e5: THROW 

    Begin block 0x19e6
    prev=[0x19cb], succ=[0x19ee, 0x19f2]
    =================================
    0x19e7: v19e7 = EQ v19db, v19c0(0x3)
    0x19e8: v19e8 = ISZERO v19e7
    0x19e9: v19e9 = ISZERO v19e8
    0x19ea: v19ea(0x19f2) = CONST 
    0x19ed: JUMPI v19ea(0x19f2), v19e9

    Begin block 0x19ee
    prev=[0x19e6], succ=[]
    =================================
    0x19ee: v19ee(0x0) = CONST 
    0x19f1: REVERT v19ee(0x0), v19ee(0x0)

    Begin block 0x19f2
    prev=[0x19e6], succ=[0x1a29, 0x1a2d]
    =================================
    0x19f3: v19f3 = ADDRESS 
    0x19f4: v19f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a09: v1a09 = AND v19f4(0xffffffffffffffffffffffffffffffffffffffff), v19f3
    0x1a0b: v1a0b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a20: v1a20 = AND v1a0b(0xffffffffffffffffffffffffffffffffffffffff), v190darg0
    0x1a21: v1a21 = EQ v1a20, v1a09
    0x1a22: v1a22 = ISZERO v1a21
    0x1a23: v1a23 = ISZERO v1a22
    0x1a24: v1a24 = ISZERO v1a23
    0x1a25: v1a25(0x1a2d) = CONST 
    0x1a28: JUMPI v1a25(0x1a2d), v1a24

    Begin block 0x1a29
    prev=[0x19f2], succ=[]
    =================================
    0x1a29: v1a29(0x0) = CONST 
    0x1a2c: REVERT v1a29(0x0), v1a29(0x0)

    Begin block 0x1a2d
    prev=[0x19f2], succ=[0x1a77, 0x1a7b]
    =================================
    0x1a2e: v1a2e(0x0) = CONST 
    0x1a30: v1a30(0x6) = CONST 
    0x1a32: v1a32(0x0) = CONST 
    0x1a35: v1a35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a4a: v1a4a = AND v1a35(0xffffffffffffffffffffffffffffffffffffffff), v190darg0
    0x1a4b: v1a4b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a60: v1a60 = AND v1a4b(0xffffffffffffffffffffffffffffffffffffffff), v1a4a
    0x1a62: MSTORE v1a32(0x0), v1a60
    0x1a63: v1a63(0x20) = CONST 
    0x1a65: v1a65(0x20) = ADD v1a63(0x20), v1a32(0x0)
    0x1a68: MSTORE v1a65(0x20), v1a30(0x6)
    0x1a69: v1a69(0x20) = CONST 
    0x1a6b: v1a6b(0x40) = ADD v1a69(0x20), v1a65(0x20)
    0x1a6c: v1a6c(0x0) = CONST 
    0x1a6e: v1a6e = SHA3 v1a6c(0x0), v1a6b(0x40)
    0x1a6f: v1a6f = SLOAD v1a6e
    0x1a70: v1a70 = GT v1a6f, v1a2e(0x0)
    0x1a71: v1a71 = ISZERO v1a70
    0x1a72: v1a72 = ISZERO v1a71
    0x1a73: v1a73(0x1a7b) = CONST 
    0x1a76: JUMPI v1a73(0x1a7b), v1a72

    Begin block 0x1a77
    prev=[0x1a2d], succ=[]
    =================================
    0x1a77: v1a77(0x0) = CONST 
    0x1a7a: REVERT v1a77(0x0), v1a77(0x0)

    Begin block 0x1a7b
    prev=[0x1a2d], succ=[0x1b0f]
    =================================
    0x1a7c: v1a7c(0x6) = CONST 
    0x1a7e: v1a7e(0x0) = CONST 
    0x1a81: v1a81(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1a96: v1a96 = AND v1a81(0xffffffffffffffffffffffffffffffffffffffff), v190darg0
    0x1a97: v1a97(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1aac: v1aac = AND v1a97(0xffffffffffffffffffffffffffffffffffffffff), v1a96
    0x1aae: MSTORE v1a7e(0x0), v1aac
    0x1aaf: v1aaf(0x20) = CONST 
    0x1ab1: v1ab1(0x20) = ADD v1aaf(0x20), v1a7e(0x0)
    0x1ab4: MSTORE v1ab1(0x20), v1a7c(0x6)
    0x1ab5: v1ab5(0x20) = CONST 
    0x1ab7: v1ab7(0x40) = ADD v1ab5(0x20), v1ab1(0x20)
    0x1ab8: v1ab8(0x0) = CONST 
    0x1aba: v1aba = SHA3 v1ab8(0x0), v1ab7(0x40)
    0x1abb: v1abb = SLOAD v1aba
    0x1abe: v1abe(0x1b0f) = CONST 
    0x1ac2: v1ac2(0x6) = CONST 
    0x1ac4: v1ac4(0x0) = CONST 
    0x1ac7: v1ac7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1adc: v1adc = AND v1ac7(0xffffffffffffffffffffffffffffffffffffffff), v190darg0
    0x1add: v1add(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1af2: v1af2 = AND v1add(0xffffffffffffffffffffffffffffffffffffffff), v1adc
    0x1af4: MSTORE v1ac4(0x0), v1af2
    0x1af5: v1af5(0x20) = CONST 
    0x1af7: v1af7(0x20) = ADD v1af5(0x20), v1ac4(0x0)
    0x1afa: MSTORE v1af7(0x20), v1ac2(0x6)
    0x1afb: v1afb(0x20) = CONST 
    0x1afd: v1afd(0x40) = ADD v1afb(0x20), v1af7(0x20)
    0x1afe: v1afe(0x0) = CONST 
    0x1b00: v1b00 = SHA3 v1afe(0x0), v1afd(0x40)
    0x1b01: v1b01 = SLOAD v1b00
    0x1b02: v1b02(0xc42) = CONST 
    0x1b08: v1b08(0xffffffff) = CONST 
    0x1b0d: v1b0d(0xc42) = AND v1b08(0xffffffff), v1b02(0xc42)
    0x1b0e: v1b0e_0 = CALLPRIVATE v1b0d(0xc42), v1abb, v1b01, v1abe(0x1b0f)

    Begin block 0x1b0f
    prev=[0x1a7b], succ=[0x1b67]
    =================================
    0x1b10: v1b10(0x6) = CONST 
    0x1b12: v1b12(0x0) = CONST 
    0x1b15: v1b15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b2a: v1b2a = AND v1b15(0xffffffffffffffffffffffffffffffffffffffff), v190darg0
    0x1b2b: v1b2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b40: v1b40 = AND v1b2b(0xffffffffffffffffffffffffffffffffffffffff), v1b2a
    0x1b42: MSTORE v1b12(0x0), v1b40
    0x1b43: v1b43(0x20) = CONST 
    0x1b45: v1b45(0x20) = ADD v1b43(0x20), v1b12(0x0)
    0x1b48: MSTORE v1b45(0x20), v1b10(0x6)
    0x1b49: v1b49(0x20) = CONST 
    0x1b4b: v1b4b(0x40) = ADD v1b49(0x20), v1b45(0x20)
    0x1b4c: v1b4c(0x0) = CONST 
    0x1b4e: v1b4e = SHA3 v1b4c(0x0), v1b4b(0x40)
    0x1b51: SSTORE v1b4e, v1b0e_0
    0x1b53: v1b53(0x1b67) = CONST 
    0x1b57: v1b57(0x0) = CONST 
    0x1b59: v1b59 = SLOAD v1b57(0x0)
    0x1b5a: v1b5a(0xc42) = CONST 
    0x1b60: v1b60(0xffffffff) = CONST 
    0x1b65: v1b65(0xc42) = AND v1b60(0xffffffff), v1b5a(0xc42)
    0x1b66: v1b66_0 = CALLPRIVATE v1b65(0xc42), v1abb, v1b59, v1b53(0x1b67)

    Begin block 0x1b67
    prev=[0x1b0f], succ=[0x1c7b, 0x1c7f]
    =================================
    0x1b68: v1b68(0x0) = CONST 
    0x1b6c: SSTORE v1b68(0x0), v1b66_0
    0x1b6f: v1b6f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b84: v1b84 = AND v1b6f(0xffffffffffffffffffffffffffffffffffffffff), v190darg0
    0x1b85: v1b85(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x1ba7: v1ba7(0x40) = CONST 
    0x1ba9: v1ba9 = MLOAD v1ba7(0x40)
    0x1bad: MSTORE v1ba9, v1abb
    0x1bae: v1bae(0x20) = CONST 
    0x1bb0: v1bb0 = ADD v1bae(0x20), v1ba9
    0x1bb4: v1bb4(0x40) = CONST 
    0x1bb6: v1bb6 = MLOAD v1bb4(0x40)
    0x1bb9: v1bb9 = SUB v1bb0, v1bb6
    0x1bbb: LOG2 v1bb6, v1bb9, v1b85(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v1b84
    0x1bbc: v1bbc(0x5) = CONST 
    0x1bbe: v1bbe(0x0) = CONST 
    0x1bc1: v1bc1 = SLOAD v1bbc(0x5)
    0x1bc3: v1bc3(0x100) = CONST 
    0x1bc6: v1bc6(0x1) = EXP v1bc3(0x100), v1bbe(0x0)
    0x1bc8: v1bc8 = DIV v1bc1, v1bc6(0x1)
    0x1bc9: v1bc9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bde: v1bde = AND v1bc9(0xffffffffffffffffffffffffffffffffffffffff), v1bc8
    0x1bdf: v1bdf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bf4: v1bf4 = AND v1bdf(0xffffffffffffffffffffffffffffffffffffffff), v1bde
    0x1bf5: v1bf5(0x7a3130e3) = CONST 
    0x1bfc: v1bfc(0x40) = CONST 
    0x1bfe: v1bfe = MLOAD v1bfc(0x40)
    0x1c00: v1c00(0xffffffff) = CONST 
    0x1c05: v1c05(0x7a3130e3) = AND v1c00(0xffffffff), v1bf5(0x7a3130e3)
    0x1c06: v1c06(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x1c24: v1c24(0x7a3130e300000000000000000000000000000000000000000000000000000000) = MUL v1c06(0x100000000000000000000000000000000000000000000000000000000), v1c05(0x7a3130e3)
    0x1c26: MSTORE v1bfe, v1c24(0x7a3130e300000000000000000000000000000000000000000000000000000000)
    0x1c27: v1c27(0x4) = CONST 
    0x1c29: v1c29 = ADD v1c27(0x4), v1bfe
    0x1c2c: v1c2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c41: v1c41 = AND v1c2c(0xffffffffffffffffffffffffffffffffffffffff), v190darg0
    0x1c42: v1c42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c57: v1c57 = AND v1c42(0xffffffffffffffffffffffffffffffffffffffff), v1c41
    0x1c59: MSTORE v1c29, v1c57
    0x1c5a: v1c5a(0x20) = CONST 
    0x1c5c: v1c5c = ADD v1c5a(0x20), v1c29
    0x1c5f: MSTORE v1c5c, v1abb
    0x1c60: v1c60(0x20) = CONST 
    0x1c62: v1c62 = ADD v1c60(0x20), v1c5c
    0x1c67: v1c67(0x0) = CONST 
    0x1c69: v1c69(0x40) = CONST 
    0x1c6b: v1c6b = MLOAD v1c69(0x40)
    0x1c6e: v1c6e = SUB v1c62, v1c6b
    0x1c70: v1c70(0x0) = CONST 
    0x1c74: v1c74 = EXTCODESIZE v1bf4
    0x1c75: v1c75 = ISZERO v1c74
    0x1c76: v1c76 = ISZERO v1c75
    0x1c77: v1c77(0x1c7f) = CONST 
    0x1c7a: JUMPI v1c77(0x1c7f), v1c76

    Begin block 0x1c7b
    prev=[0x1b67], succ=[]
    =================================
    0x1c7b: v1c7b(0x0) = CONST 
    0x1c7e: REVERT v1c7b(0x0), v1c7b(0x0)

    Begin block 0x1c7f
    prev=[0x1b67], succ=[0x1c8c, 0x1c90]
    =================================
    0x1c80: v1c80(0x2c6) = CONST 
    0x1c83: v1c83 = GAS 
    0x1c84: v1c84 = SUB v1c83, v1c80(0x2c6)
    0x1c85: v1c85 = CALL v1c84, v1bf4, v1c70(0x0), v1c6b, v1c6e, v1c6b, v1c67(0x0)
    0x1c86: v1c86 = ISZERO v1c85
    0x1c87: v1c87 = ISZERO v1c86
    0x1c88: v1c88(0x1c90) = CONST 
    0x1c8b: JUMPI v1c88(0x1c90), v1c87

    Begin block 0x1c8c
    prev=[0x1c7f], succ=[]
    =================================
    0x1c8c: v1c8c(0x0) = CONST 
    0x1c8f: REVERT v1c8c(0x0), v1c8c(0x0)

    Begin block 0x1c90
    prev=[0x1c7f], succ=[]
    =================================
    0x1c96: RETURNPRIVATE v190darg1

}

function 0x20e6(v20e6arg0, v20e6arg1) private {
    Begin block 0x20e6
    prev=[], succ=[0x213e, 0x2142]
    =================================
    0x20e7: v20e7(0x1) = CONST 
    0x20e9: v20e9(0x0) = CONST 
    0x20ec: v20ec = SLOAD v20e7(0x1)
    0x20ee: v20ee(0x100) = CONST 
    0x20f1: v20f1(0x1) = EXP v20ee(0x100), v20e9(0x0)
    0x20f3: v20f3 = DIV v20ec, v20f1(0x1)
    0x20f4: v20f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2109: v2109 = AND v20f4(0xffffffffffffffffffffffffffffffffffffffff), v20f3
    0x210a: v210a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x211f: v211f = AND v210a(0xffffffffffffffffffffffffffffffffffffffff), v2109
    0x2120: v2120 = CALLER 
    0x2121: v2121(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2136: v2136 = AND v2121(0xffffffffffffffffffffffffffffffffffffffff), v2120
    0x2137: v2137 = EQ v2136, v211f
    0x2138: v2138 = ISZERO v2137
    0x2139: v2139 = ISZERO v2138
    0x213a: v213a(0x2142) = CONST 
    0x213d: JUMPI v213a(0x2142), v2139

    Begin block 0x213e
    prev=[0x20e6], succ=[]
    =================================
    0x213e: v213e(0x0) = CONST 
    0x2141: REVERT v213e(0x0), v213e(0x0)

    Begin block 0x2142
    prev=[0x20e6], succ=[0x2164, 0x2168]
    =================================
    0x2144: v2144 = ADDRESS 
    0x2145: v2145(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x215a: v215a = AND v2145(0xffffffffffffffffffffffffffffffffffffffff), v2144
    0x215b: v215b = BALANCE v215a
    0x215c: v215c = LT v215b, v20e6arg0
    0x215d: v215d = ISZERO v215c
    0x215e: v215e = ISZERO v215d
    0x215f: v215f = ISZERO v215e
    0x2160: v2160(0x2168) = CONST 
    0x2163: JUMPI v2160(0x2168), v215f

    Begin block 0x2164
    prev=[0x2142], succ=[]
    =================================
    0x2164: v2164(0x0) = CONST 
    0x2167: REVERT v2164(0x0), v2164(0x0)

    Begin block 0x2168
    prev=[0x2142], succ=[0x21c6, 0x21ca]
    =================================
    0x2169: v2169(0x1) = CONST 
    0x216b: v216b(0x0) = CONST 
    0x216e: v216e = SLOAD v2169(0x1)
    0x2170: v2170(0x100) = CONST 
    0x2173: v2173(0x1) = EXP v2170(0x100), v216b(0x0)
    0x2175: v2175 = DIV v216e, v2173(0x1)
    0x2176: v2176(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x218b: v218b = AND v2176(0xffffffffffffffffffffffffffffffffffffffff), v2175
    0x218c: v218c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21a1: v21a1 = AND v218c(0xffffffffffffffffffffffffffffffffffffffff), v218b
    0x21a2: v21a2(0x8fc) = CONST 
    0x21a8: v21a8 = ISZERO v20e6arg0
    0x21a9: v21a9 = MUL v21a8, v21a2(0x8fc)
    0x21ab: v21ab(0x40) = CONST 
    0x21ad: v21ad = MLOAD v21ab(0x40)
    0x21ae: v21ae(0x0) = CONST 
    0x21b0: v21b0(0x40) = CONST 
    0x21b2: v21b2 = MLOAD v21b0(0x40)
    0x21b5: v21b5 = SUB v21ad, v21b2
    0x21ba: v21ba = CALL v21a9, v21a1, v20e6arg0, v21b2, v21b5, v21b2, v21ae(0x0)
    0x21c0: v21c0 = ISZERO v21ba
    0x21c1: v21c1 = ISZERO v21c0
    0x21c2: v21c2(0x21ca) = CONST 
    0x21c5: JUMPI v21c2(0x21ca), v21c1

    Begin block 0x21c6
    prev=[0x2168], succ=[]
    =================================
    0x21c6: v21c6(0x0) = CONST 
    0x21c9: REVERT v21c6(0x0), v21c6(0x0)

    Begin block 0x21ca
    prev=[0x2168], succ=[]
    =================================
    0x21cc: RETURNPRIVATE v20e6arg1

}

function 0x2b05(v2b05arg0) private {
    Begin block 0x2b05
    prev=[], succ=[0x2b55, 0x25996]
    =================================
    0x2b06: v2b06(0xd) = CONST 
    0x2b09: v2b09 = SLOAD v2b06(0xd)
    0x2b0a: v2b0a(0x1) = CONST 
    0x2b0d: v2b0d(0x1) = CONST 
    0x2b0f: v2b0f = AND v2b0d(0x1), v2b09
    0x2b10: v2b10 = ISZERO v2b0f
    0x2b11: v2b11(0x100) = CONST 
    0x2b14: v2b14 = MUL v2b11(0x100), v2b10
    0x2b15: v2b15 = SUB v2b14, v2b0a(0x1)
    0x2b16: v2b16 = AND v2b15, v2b09
    0x2b17: v2b17(0x2) = CONST 
    0x2b1a: v2b1a = DIV v2b16, v2b17(0x2)
    0x2b1c: v2b1c(0x1f) = CONST 
    0x2b1e: v2b1e = ADD v2b1c(0x1f), v2b1a
    0x2b1f: v2b1f(0x20) = CONST 
    0x2b23: v2b23 = DIV v2b1e, v2b1f(0x20)
    0x2b24: v2b24 = MUL v2b23, v2b1f(0x20)
    0x2b25: v2b25(0x20) = CONST 
    0x2b27: v2b27 = ADD v2b25(0x20), v2b24
    0x2b28: v2b28(0x40) = CONST 
    0x2b2a: v2b2a = MLOAD v2b28(0x40)
    0x2b2d: v2b2d = ADD v2b2a, v2b27
    0x2b2e: v2b2e(0x40) = CONST 
    0x2b30: MSTORE v2b2e(0x40), v2b2d
    0x2b37: MSTORE v2b2a, v2b1a
    0x2b38: v2b38(0x20) = CONST 
    0x2b3a: v2b3a = ADD v2b38(0x20), v2b2a
    0x2b3d: v2b3d = SLOAD v2b06(0xd)
    0x2b3e: v2b3e(0x1) = CONST 
    0x2b41: v2b41(0x1) = CONST 
    0x2b43: v2b43 = AND v2b41(0x1), v2b3d
    0x2b44: v2b44 = ISZERO v2b43
    0x2b45: v2b45(0x100) = CONST 
    0x2b48: v2b48 = MUL v2b45(0x100), v2b44
    0x2b49: v2b49 = SUB v2b48, v2b3e(0x1)
    0x2b4a: v2b4a = AND v2b49, v2b3d
    0x2b4b: v2b4b(0x2) = CONST 
    0x2b4e: v2b4e = DIV v2b4a, v2b4b(0x2)
    0x2b50: v2b50 = ISZERO v2b4e
    0x2b51: v2b51(0x25996) = CONST 
    0x2b54: JUMPI v2b51(0x25996), v2b50

    Begin block 0x2b55
    prev=[0x2b05], succ=[0x2b5d, 0x2b70]
    =================================
    0x2b56: v2b56(0x1f) = CONST 
    0x2b58: v2b58 = LT v2b56(0x1f), v2b4e
    0x2b59: v2b59(0x2b70) = CONST 
    0x2b5c: JUMPI v2b59(0x2b70), v2b58

    Begin block 0x2b5d
    prev=[0x2b55], succ=[0x259bd]
    =================================
    0x2b5d: v2b5d(0x100) = CONST 
    0x2b62: v2b62 = SLOAD v2b06(0xd)
    0x2b63: v2b63 = DIV v2b62, v2b5d(0x100)
    0x2b64: v2b64 = MUL v2b63, v2b5d(0x100)
    0x2b66: MSTORE v2b3a, v2b64
    0x2b68: v2b68(0x20) = CONST 
    0x2b6a: v2b6a = ADD v2b68(0x20), v2b3a
    0x2b6c: v2b6c(0x259bd) = CONST 
    0x2b6f: JUMP v2b6c(0x259bd)

    Begin block 0x259bd
    prev=[0x2b5d], succ=[]
    =================================
    0x259c4: RETURNPRIVATE v2b05arg0, v2b2a, v2b05arg0

    Begin block 0x2b70
    prev=[0x2b55], succ=[0x2b7e]
    =================================
    0x2b72: v2b72 = ADD v2b3a, v2b4e
    0x2b75: v2b75(0x0) = CONST 
    0x2b77: MSTORE v2b75(0x0), v2b06(0xd)
    0x2b78: v2b78(0x20) = CONST 
    0x2b7a: v2b7a(0x0) = CONST 
    0x2b7c: v2b7c = SHA3 v2b7a(0x0), v2b78(0x20)
    0x10e74: v10e74(0x2b7e) = CONST 
    0x10e94: JUMP v10e74(0x2b7e)

    Begin block 0x2b7e
    prev=[0x2b70, 0x2b7e], succ=[0x2b7e, 0x2b92]
    =================================
    0x2b7e_0x0: v2b7e_0 = PHI v2b3a, v2b8a
    0x2b7e_0x1: v2b7e_1 = PHI v2b7c, v2b86
    0x2b80: v2b80 = SLOAD v2b7e_1
    0x2b82: MSTORE v2b7e_0, v2b80
    0x2b84: v2b84(0x1) = CONST 
    0x2b86: v2b86 = ADD v2b84(0x1), v2b7e_1
    0x2b88: v2b88(0x20) = CONST 
    0x2b8a: v2b8a = ADD v2b88(0x20), v2b7e_0
    0x2b8d: v2b8d = GT v2b72, v2b8a
    0x2b8e: v2b8e(0x2b7e) = CONST 
    0x2b91: JUMPI v2b8e(0x2b7e), v2b8d

    Begin block 0x2b92
    prev=[0x2b7e], succ=[0x25a0b]
    =================================
    0x2b94: v2b94 = SUB v2b8a, v2b72
    0x2b95: v2b95(0x1f) = CONST 
    0x2b97: v2b97 = AND v2b95(0x1f), v2b94
    0x2b99: v2b99 = ADD v2b72, v2b97
    0x11874: v11874(0x25a0b) = CONST 
    0x11894: JUMP v11874(0x25a0b)

    Begin block 0x25a0b
    prev=[0x2b92], succ=[]
    =================================
    0x25a12: RETURNPRIVATE v2b05arg0, v2b2a, v2b05arg0

    Begin block 0x25996
    prev=[0x2b05], succ=[]
    =================================
    0x2599d: RETURNPRIVATE v2b05arg0, v2b2a, v2b05arg0

}

function name()() public {
    Begin block 0x4f2
    prev=[], succ=[0x4f9, 0x4fd]
    =================================
    0x4f3: v4f3 = CALLVALUE 
    0x4f4: v4f4 = ISZERO v4f3
    0x4f5: v4f5(0x4fd) = CONST 
    0x4f8: JUMPI v4f5(0x4fd), v4f4

    Begin block 0x4f9
    prev=[0x4f2], succ=[]
    =================================
    0x4f9: v4f9(0x0) = CONST 
    0x4fc: REVERT v4f9(0x0), v4f9(0x0)

    Begin block 0x4fd
    prev=[0x4f2], succ=[0x505]
    =================================
    0x4fe: v4fe(0x505) = CONST 
    0x501: v501(0xf17) = CONST 
    0x504: v504_0, v504_1 = CALLPRIVATE v501(0xf17), v4fe(0x505)

    Begin block 0x505
    prev=[0x4fd], succ=[0x52a]
    =================================
    0x506: v506(0x40) = CONST 
    0x508: v508 = MLOAD v506(0x40)
    0x50b: v50b(0x20) = CONST 
    0x50d: v50d = ADD v50b(0x20), v508
    0x510: v510 = SUB v50d, v508
    0x512: MSTORE v508, v510
    0x516: v516 = MLOAD v504_0
    0x518: MSTORE v50d, v516
    0x519: v519(0x20) = CONST 
    0x51b: v51b = ADD v519(0x20), v50d
    0x51f: v51f = MLOAD v504_0
    0x521: v521(0x20) = CONST 
    0x523: v523 = ADD v521(0x20), v504_0
    0x528: v528(0x0) = CONST 
    0x7874: v7874(0x52a) = CONST 
    0x7894: JUMP v7874(0x52a)

    Begin block 0x52a
    prev=[0x505, 0x533], succ=[0x533, 0x545]
    =================================
    0x52a_0x0: v52a_0 = PHI v528(0x0), v53e
    0x52d: v52d = LT v52a_0, v51f
    0x52e: v52e = ISZERO v52d
    0x52f: v52f(0x545) = CONST 
    0x532: JUMPI v52f(0x545), v52e

    Begin block 0x533
    prev=[0x52a], succ=[0x52a]
    =================================
    0x533_0x0: v533_0 = PHI v528(0x0), v53e
    0x535: v535 = ADD v523, v533_0
    0x536: v536 = MLOAD v535
    0x539: v539 = ADD v51b, v533_0
    0x53a: MSTORE v539, v536
    0x53b: v53b(0x20) = CONST 
    0x53e: v53e = ADD v533_0, v53b(0x20)
    0x541: v541(0x52a) = CONST 
    0x544: JUMP v541(0x52a)

    Begin block 0x545
    prev=[0x52a], succ=[0x559, 0x572]
    =================================
    0x54e: v54e = ADD v51f, v51b
    0x550: v550(0x1f) = CONST 
    0x552: v552 = AND v550(0x1f), v51f
    0x554: v554 = ISZERO v552
    0x555: v555(0x572) = CONST 
    0x558: JUMPI v555(0x572), v554

    Begin block 0x559
    prev=[0x545], succ=[0x572]
    =================================
    0x55b: v55b = SUB v54e, v552
    0x55d: v55d = MLOAD v55b
    0x55e: v55e(0x1) = CONST 
    0x561: v561(0x20) = CONST 
    0x563: v563 = SUB v561(0x20), v552
    0x564: v564(0x100) = CONST 
    0x567: v567 = EXP v564(0x100), v563
    0x568: v568 = SUB v567, v55e(0x1)
    0x569: v569 = NOT v568
    0x56a: v56a = AND v569, v55d
    0x56c: MSTORE v55b, v56a
    0x56d: v56d(0x20) = CONST 
    0x56f: v56f = ADD v56d(0x20), v55b
    0x8274: v8274(0x572) = CONST 
    0x8294: JUMP v8274(0x572)

    Begin block 0x572
    prev=[0x545, 0x559], succ=[]
    =================================
    0x572_0x1: v572_1 = PHI v54e, v56f
    0x578: v578(0x40) = CONST 
    0x57a: v57a = MLOAD v578(0x40)
    0x57d: v57d = SUB v572_1, v57a
    0x57f: RETURN v57a, v57d

}

function approve(address,uint256)() public {
    Begin block 0x580
    prev=[], succ=[0x587, 0x58b]
    =================================
    0x581: v581 = CALLVALUE 
    0x582: v582 = ISZERO v581
    0x583: v583(0x58b) = CONST 
    0x586: JUMPI v583(0x58b), v582

    Begin block 0x587
    prev=[0x580], succ=[]
    =================================
    0x587: v587(0x0) = CONST 
    0x58a: REVERT v587(0x0), v587(0x0)

    Begin block 0x58b
    prev=[0x580], succ=[0xfb5]
    =================================
    0x58c: v58c(0x5c0) = CONST 
    0x58f: v58f(0x4) = CONST 
    0x593: v593 = CALLDATALOAD v58f(0x4)
    0x594: v594(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5a9: v5a9 = AND v594(0xffffffffffffffffffffffffffffffffffffffff), v593
    0x5ab: v5ab(0x20) = CONST 
    0x5ad: v5ad(0x24) = ADD v5ab(0x20), v58f(0x4)
    0x5b2: v5b2 = CALLDATALOAD v5ad(0x24)
    0x5b4: v5b4(0x20) = CONST 
    0x5b6: v5b6(0x44) = ADD v5b4(0x20), v5ad(0x24)
    0x5bc: v5bc(0xfb5) = CONST 
    0x5bf: JUMP v5bc(0xfb5)

    Begin block 0xfb5
    prev=[0x58b], succ=[0x1001, 0x1005]
    =================================
    0xfb6: vfb6(0x0) = CONST 
    0xfb9: vfb9(0x6) = CONST 
    0xfbb: vfbb(0x0) = CONST 
    0xfbd: vfbd = CALLER 
    0xfbe: vfbe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfd3: vfd3 = AND vfbe(0xffffffffffffffffffffffffffffffffffffffff), vfbd
    0xfd4: vfd4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfe9: vfe9 = AND vfd4(0xffffffffffffffffffffffffffffffffffffffff), vfd3
    0xfeb: MSTORE vfbb(0x0), vfe9
    0xfec: vfec(0x20) = CONST 
    0xfee: vfee(0x20) = ADD vfec(0x20), vfbb(0x0)
    0xff1: MSTORE vfee(0x20), vfb9(0x6)
    0xff2: vff2(0x20) = CONST 
    0xff4: vff4(0x40) = ADD vff2(0x20), vfee(0x20)
    0xff5: vff5(0x0) = CONST 
    0xff7: vff7 = SHA3 vff5(0x0), vff4(0x40)
    0xff8: vff8 = SLOAD vff7
    0xff9: vff9 = LT vff8, v5b2
    0xffa: vffa = ISZERO vff9
    0xffb: vffb = ISZERO vffa
    0xffc: vffc = ISZERO vffb
    0xffd: vffd(0x1005) = CONST 
    0x1000: JUMPI vffd(0x1005), vffc

    Begin block 0x1001
    prev=[0xfb5], succ=[]
    =================================
    0x1001: v1001(0x0) = CONST 
    0x1004: REVERT v1001(0x0), v1001(0x0)

    Begin block 0x1005
    prev=[0xfb5], succ=[0x103d, 0x1041]
    =================================
    0x1006: v1006(0x0) = CONST 
    0x1008: v1008(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x101d: v101d(0x0) = AND v1008(0xffffffffffffffffffffffffffffffffffffffff), v1006(0x0)
    0x101f: v101f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1034: v1034 = AND v101f(0xffffffffffffffffffffffffffffffffffffffff), v5a9
    0x1035: v1035 = EQ v1034, v101d(0x0)
    0x1036: v1036 = ISZERO v1035
    0x1037: v1037 = ISZERO v1036
    0x1038: v1038 = ISZERO v1037
    0x1039: v1039(0x1041) = CONST 
    0x103c: JUMPI v1039(0x1041), v1038

    Begin block 0x103d
    prev=[0x1005], succ=[]
    =================================
    0x103d: v103d(0x0) = CONST 
    0x1040: REVERT v103d(0x0), v103d(0x0)

    Begin block 0x1041
    prev=[0x1005], succ=[0x104c, 0x109e]
    =================================
    0x1042: v1042(0x8) = CONST 
    0x1044: v1044 = SLOAD v1042(0x8)
    0x1045: v1045 = TIMESTAMP 
    0x1046: v1046 = GT v1045, v1044
    0x1048: v1048(0x109e) = CONST 
    0x104b: JUMPI v1048(0x109e), v1046

    Begin block 0x104c
    prev=[0x1041], succ=[0x109e]
    =================================
    0x104d: v104d(0x1) = CONST 
    0x104f: v104f(0x0) = CONST 
    0x1052: v1052 = SLOAD v104d(0x1)
    0x1054: v1054(0x100) = CONST 
    0x1057: v1057(0x1) = EXP v1054(0x100), v104f(0x0)
    0x1059: v1059 = DIV v1052, v1057(0x1)
    0x105a: v105a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x106f: v106f = AND v105a(0xffffffffffffffffffffffffffffffffffffffff), v1059
    0x1070: v1070(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1085: v1085 = AND v1070(0xffffffffffffffffffffffffffffffffffffffff), v106f
    0x1086: v1086 = CALLER 
    0x1087: v1087(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x109c: v109c = AND v1087(0xffffffffffffffffffffffffffffffffffffffff), v1086
    0x109d: v109d = EQ v109c, v1085
    0xb474: vb474(0x109e) = CONST 
    0xb494: JUMP vb474(0x109e)

    Begin block 0x109e
    prev=[0x1041, 0x104c], succ=[0x10a4, 0x10f2]
    =================================
    0x109e_0x0: v109e_0 = PHI v1046, v109d
    0x10a0: v10a0(0x10f2) = CONST 
    0x10a3: JUMPI v10a0(0x10f2), v109e_0

    Begin block 0x10a4
    prev=[0x109e], succ=[0x10f2]
    =================================
    0x10a5: v10a5(0x3) = CONST 
    0x10a7: v10a7(0x0) = CONST 
    0x10a9: v10a9 = CALLER 
    0x10aa: v10aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10bf: v10bf = AND v10aa(0xffffffffffffffffffffffffffffffffffffffff), v10a9
    0x10c0: v10c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10d5: v10d5 = AND v10c0(0xffffffffffffffffffffffffffffffffffffffff), v10bf
    0x10d7: MSTORE v10a7(0x0), v10d5
    0x10d8: v10d8(0x20) = CONST 
    0x10da: v10da(0x20) = ADD v10d8(0x20), v10a7(0x0)
    0x10dd: MSTORE v10da(0x20), v10a5(0x3)
    0x10de: v10de(0x20) = CONST 
    0x10e0: v10e0(0x40) = ADD v10de(0x20), v10da(0x20)
    0x10e1: v10e1(0x0) = CONST 
    0x10e3: v10e3 = SHA3 v10e1(0x0), v10e0(0x40)
    0x10e4: v10e4(0x0) = CONST 
    0x10e7: v10e7 = SLOAD v10e3
    0x10e9: v10e9(0x100) = CONST 
    0x10ec: v10ec(0x1) = EXP v10e9(0x100), v10e4(0x0)
    0x10ee: v10ee = DIV v10e7, v10ec(0x1)
    0x10ef: v10ef(0xff) = CONST 
    0x10f1: v10f1 = AND v10ef(0xff), v10ee
    0xbe74: vbe74(0x10f2) = CONST 
    0xbe94: JUMP vbe74(0x10f2)

    Begin block 0x10f2
    prev=[0x109e, 0x10a4], succ=[0x10f9, 0x10fd]
    =================================
    0x10f2_0x0: v10f2_0 = PHI v1046, v109d, v10f1
    0x10f3: v10f3 = ISZERO v10f2_0
    0x10f4: v10f4 = ISZERO v10f3
    0x10f5: v10f5(0x10fd) = CONST 
    0x10f8: JUMPI v10f5(0x10fd), v10f4

    Begin block 0x10f9
    prev=[0x10f2], succ=[]
    =================================
    0x10f9: v10f9(0x0) = CONST 
    0x10fc: REVERT v10f9(0x0), v10f9(0x0)

    Begin block 0x10fd
    prev=[0x10f2], succ=[0x1107, 0x1188]
    =================================
    0x10fe: v10fe(0x0) = CONST 
    0x1101: v1101 = EQ v5b2, v10fe(0x0)
    0x1103: v1103(0x1188) = CONST 
    0x1106: JUMPI v1103(0x1188), v1101

    Begin block 0x1107
    prev=[0x10fd], succ=[0x1188]
    =================================
    0x1108: v1108(0x0) = CONST 
    0x110a: v110a(0xf) = CONST 
    0x110c: v110c(0x0) = CONST 
    0x110e: v110e = CALLER 
    0x110f: v110f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1124: v1124 = AND v110f(0xffffffffffffffffffffffffffffffffffffffff), v110e
    0x1125: v1125(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x113a: v113a = AND v1125(0xffffffffffffffffffffffffffffffffffffffff), v1124
    0x113c: MSTORE v110c(0x0), v113a
    0x113d: v113d(0x20) = CONST 
    0x113f: v113f(0x20) = ADD v113d(0x20), v110c(0x0)
    0x1142: MSTORE v113f(0x20), v110a(0xf)
    0x1143: v1143(0x20) = CONST 
    0x1145: v1145(0x40) = ADD v1143(0x20), v113f(0x20)
    0x1146: v1146(0x0) = CONST 
    0x1148: v1148 = SHA3 v1146(0x0), v1145(0x40)
    0x1149: v1149(0x0) = CONST 
    0x114c: v114c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1161: v1161 = AND v114c(0xffffffffffffffffffffffffffffffffffffffff), v5a9
    0x1162: v1162(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1177: v1177 = AND v1162(0xffffffffffffffffffffffffffffffffffffffff), v1161
    0x1179: MSTORE v1149(0x0), v1177
    0x117a: v117a(0x20) = CONST 
    0x117c: v117c(0x20) = ADD v117a(0x20), v1149(0x0)
    0x117f: MSTORE v117c(0x20), v1148
    0x1180: v1180(0x20) = CONST 
    0x1182: v1182(0x40) = ADD v1180(0x20), v117c(0x20)
    0x1183: v1183(0x0) = CONST 
    0x1185: v1185 = SHA3 v1183(0x0), v1182(0x40)
    0x1186: v1186 = SLOAD v1185
    0x1187: v1187 = EQ v1186, v1108(0x0)
    0xc874: vc874(0x1188) = CONST 
    0xc894: JUMP vc874(0x1188)

    Begin block 0x1188
    prev=[0x10fd, 0x1107], succ=[0x118f, 0x1193]
    =================================
    0x1188_0x0: v1188_0 = PHI v1101, v1187
    0x1189: v1189 = ISZERO v1188_0
    0x118a: v118a = ISZERO v1189
    0x118b: v118b(0x1193) = CONST 
    0x118e: JUMPI v118b(0x1193), v118a

    Begin block 0x118f
    prev=[0x1188], succ=[]
    =================================
    0x118f: v118f(0x0) = CONST 
    0x1192: REVERT v118f(0x0), v118f(0x0)

    Begin block 0x1193
    prev=[0x1188], succ=[0x5c0]
    =================================
    0x1195: v1195(0xf) = CONST 
    0x1197: v1197(0x0) = CONST 
    0x1199: v1199 = CALLER 
    0x119a: v119a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11af: v11af = AND v119a(0xffffffffffffffffffffffffffffffffffffffff), v1199
    0x11b0: v11b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c5: v11c5 = AND v11b0(0xffffffffffffffffffffffffffffffffffffffff), v11af
    0x11c7: MSTORE v1197(0x0), v11c5
    0x11c8: v11c8(0x20) = CONST 
    0x11ca: v11ca(0x20) = ADD v11c8(0x20), v1197(0x0)
    0x11cd: MSTORE v11ca(0x20), v1195(0xf)
    0x11ce: v11ce(0x20) = CONST 
    0x11d0: v11d0(0x40) = ADD v11ce(0x20), v11ca(0x20)
    0x11d1: v11d1(0x0) = CONST 
    0x11d3: v11d3 = SHA3 v11d1(0x0), v11d0(0x40)
    0x11d4: v11d4(0x0) = CONST 
    0x11d7: v11d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11ec: v11ec = AND v11d7(0xffffffffffffffffffffffffffffffffffffffff), v5a9
    0x11ed: v11ed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1202: v1202 = AND v11ed(0xffffffffffffffffffffffffffffffffffffffff), v11ec
    0x1204: MSTORE v11d4(0x0), v1202
    0x1205: v1205(0x20) = CONST 
    0x1207: v1207(0x20) = ADD v1205(0x20), v11d4(0x0)
    0x120a: MSTORE v1207(0x20), v11d3
    0x120b: v120b(0x20) = CONST 
    0x120d: v120d(0x40) = ADD v120b(0x20), v1207(0x20)
    0x120e: v120e(0x0) = CONST 
    0x1210: v1210 = SHA3 v120e(0x0), v120d(0x40)
    0x1213: SSTORE v1210, v5b2
    0x1216: v1216(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x122b: v122b = AND v1216(0xffffffffffffffffffffffffffffffffffffffff), v5a9
    0x122c: v122c = CALLER 
    0x122d: v122d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1242: v1242 = AND v122d(0xffffffffffffffffffffffffffffffffffffffff), v122c
    0x1243: v1243(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1265: v1265(0x40) = CONST 
    0x1267: v1267 = MLOAD v1265(0x40)
    0x126b: MSTORE v1267, v5b2
    0x126c: v126c(0x20) = CONST 
    0x126e: v126e = ADD v126c(0x20), v1267
    0x1272: v1272(0x40) = CONST 
    0x1274: v1274 = MLOAD v1272(0x40)
    0x1277: v1277 = SUB v126e, v1274
    0x1279: LOG3 v1274, v1277, v1243(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1242, v122b
    0x127a: v127a(0x1) = CONST 
    0x1282: JUMP v58c(0x5c0)

    Begin block 0x5c0
    prev=[0x1193], succ=[]
    =================================
    0x5c1: v5c1(0x40) = CONST 
    0x5c3: v5c3 = MLOAD v5c1(0x40)
    0x5c6: v5c6 = ISZERO v127a(0x1)
    0x5c7: v5c7 = ISZERO v5c6
    0x5c8: v5c8 = ISZERO v5c7
    0x5c9: v5c9 = ISZERO v5c8
    0x5cb: MSTORE v5c3, v5c9
    0x5cc: v5cc(0x20) = CONST 
    0x5ce: v5ce = ADD v5cc(0x20), v5c3
    0x5d2: v5d2(0x40) = CONST 
    0x5d4: v5d4 = MLOAD v5d2(0x40)
    0x5d7: v5d7 = SUB v5ce, v5d4
    0x5d9: RETURN v5d4, v5d7

}

function cancelMigration()() public {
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
    prev=[0x5da], succ=[0x1283]
    =================================
    0x5e6: v5e6(0x5ed) = CONST 
    0x5e9: v5e9(0x1283) = CONST 
    0x5ec: JUMP v5e9(0x1283)

    Begin block 0x1283
    prev=[0x5e5], succ=[0x12db, 0x12df]
    =================================
    0x1284: v1284(0x1) = CONST 
    0x1286: v1286(0x0) = CONST 
    0x1289: v1289 = SLOAD v1284(0x1)
    0x128b: v128b(0x100) = CONST 
    0x128e: v128e(0x1) = EXP v128b(0x100), v1286(0x0)
    0x1290: v1290 = DIV v1289, v128e(0x1)
    0x1291: v1291(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12a6: v12a6 = AND v1291(0xffffffffffffffffffffffffffffffffffffffff), v1290
    0x12a7: v12a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12bc: v12bc = AND v12a7(0xffffffffffffffffffffffffffffffffffffffff), v12a6
    0x12bd: v12bd = CALLER 
    0x12be: v12be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12d3: v12d3 = AND v12be(0xffffffffffffffffffffffffffffffffffffffff), v12bd
    0x12d4: v12d4 = EQ v12d3, v12bc
    0x12d5: v12d5 = ISZERO v12d4
    0x12d6: v12d6 = ISZERO v12d5
    0x12d7: v12d7(0x12df) = CONST 
    0x12da: JUMPI v12d7(0x12df), v12d6

    Begin block 0x12db
    prev=[0x1283], succ=[]
    =================================
    0x12db: v12db(0x0) = CONST 
    0x12de: REVERT v12db(0x0), v12db(0x0)

    Begin block 0x12df
    prev=[0x1283], succ=[0x12ea, 0x12eb]
    =================================
    0x12e0: v12e0(0x3) = CONST 
    0x12e4: v12e4(0x0) = GT v12e0(0x3), v12e0(0x3)
    0x12e5: v12e5(0x1) = ISZERO v12e4(0x0)
    0x12e6: v12e6(0x12eb) = CONST 
    0x12e9: JUMPI v12e6(0x12eb), v12e5(0x1)

    Begin block 0x12ea
    prev=[0x12df], succ=[]
    =================================
    0x12ea: THROW 

    Begin block 0x12eb
    prev=[0x12df], succ=[0x1305, 0x1306]
    =================================
    0x12ec: v12ec(0x7) = CONST 
    0x12ee: v12ee(0x0) = CONST 
    0x12f1: v12f1 = SLOAD v12ec(0x7)
    0x12f3: v12f3(0x100) = CONST 
    0x12f6: v12f6(0x1) = EXP v12f3(0x100), v12ee(0x0)
    0x12f8: v12f8 = DIV v12f1, v12f6(0x1)
    0x12f9: v12f9(0xff) = CONST 
    0x12fb: v12fb = AND v12f9(0xff), v12f8
    0x12fc: v12fc(0x3) = CONST 
    0x12ff: v12ff = GT v12fb, v12fc(0x3)
    0x1300: v1300 = ISZERO v12ff
    0x1301: v1301(0x1306) = CONST 
    0x1304: JUMPI v1301(0x1306), v1300

    Begin block 0x1305
    prev=[0x12eb], succ=[]
    =================================
    0x1305: THROW 

    Begin block 0x1306
    prev=[0x12eb], succ=[0x130e, 0x1312]
    =================================
    0x1307: v1307 = EQ v12fb, v12e0(0x3)
    0x1308: v1308 = ISZERO v1307
    0x1309: v1309 = ISZERO v1308
    0x130a: v130a(0x1312) = CONST 
    0x130d: JUMPI v130a(0x1312), v1309

    Begin block 0x130e
    prev=[0x1306], succ=[]
    =================================
    0x130e: v130e(0x0) = CONST 
    0x1311: REVERT v130e(0x0), v130e(0x0)

    Begin block 0x1312
    prev=[0x1306], succ=[0x1320, 0x1324]
    =================================
    0x1313: v1313(0x4) = CONST 
    0x1315: v1315 = SLOAD v1313(0x4)
    0x1316: v1316(0x0) = CONST 
    0x1318: v1318 = SLOAD v1316(0x0)
    0x1319: v1319 = EQ v1318, v1315
    0x131a: v131a = ISZERO v1319
    0x131b: v131b = ISZERO v131a
    0x131c: v131c(0x1324) = CONST 
    0x131f: JUMPI v131c(0x1324), v131b

    Begin block 0x1320
    prev=[0x1312], succ=[]
    =================================
    0x1320: v1320(0x0) = CONST 
    0x1323: REVERT v1320(0x0), v1320(0x0)

    Begin block 0x1324
    prev=[0x1312], succ=[0x1384, 0x1385]
    =================================
    0x1325: v1325(0x0) = CONST 
    0x1327: v1327(0x5) = CONST 
    0x1329: v1329(0x0) = CONST 
    0x132b: v132b(0x100) = CONST 
    0x132e: v132e(0x1) = EXP v132b(0x100), v1329(0x0)
    0x1330: v1330 = SLOAD v1327(0x5)
    0x1332: v1332(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1347: v1347(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1332(0xffffffffffffffffffffffffffffffffffffffff), v132e(0x1)
    0x1348: v1348(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1347(0xffffffffffffffffffffffffffffffffffffffff)
    0x1349: v1349 = AND v1348(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1330
    0x134c: v134c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1361: v1361(0x0) = AND v134c(0xffffffffffffffffffffffffffffffffffffffff), v1325(0x0)
    0x1362: v1362(0x0) = MUL v1361(0x0), v132e(0x1)
    0x1363: v1363 = OR v1362(0x0), v1349
    0x1365: SSTORE v1327(0x5), v1363
    0x1367: v1367(0x2) = CONST 
    0x1369: v1369(0x7) = CONST 
    0x136b: v136b(0x0) = CONST 
    0x136d: v136d(0x100) = CONST 
    0x1370: v1370(0x1) = EXP v136d(0x100), v136b(0x0)
    0x1372: v1372 = SLOAD v1369(0x7)
    0x1374: v1374(0xff) = CONST 
    0x1376: v1376(0xff) = MUL v1374(0xff), v1370(0x1)
    0x1377: v1377(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1376(0xff)
    0x1378: v1378 = AND v1377(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1372
    0x137b: v137b(0x3) = CONST 
    0x137e: v137e(0x0) = GT v1367(0x2), v137b(0x3)
    0x137f: v137f(0x1) = ISZERO v137e(0x0)
    0x1380: v1380(0x1385) = CONST 
    0x1383: JUMPI v1380(0x1385), v137f(0x1)

    Begin block 0x1384
    prev=[0x1324], succ=[]
    =================================
    0x1384: THROW 

    Begin block 0x1385
    prev=[0x1324], succ=[0x13ca, 0x13cb]
    =================================
    0x1386: v1386 = MUL v1367(0x2), v1370(0x1)
    0x1387: v1387 = OR v1386, v1378
    0x1389: SSTORE v1369(0x7), v1387
    0x138b: v138b(0xc9393c620dc0ed7b95591e2354866fb78b5ebff006e01bdd4cbcfb9f6024b483) = CONST 
    0x13ac: v13ac(0x7) = CONST 
    0x13ae: v13ae(0x0) = CONST 
    0x13b1: v13b1 = SLOAD v13ac(0x7)
    0x13b3: v13b3(0x100) = CONST 
    0x13b6: v13b6(0x1) = EXP v13b3(0x100), v13ae(0x0)
    0x13b8: v13b8 = DIV v13b1, v13b6(0x1)
    0x13b9: v13b9(0xff) = CONST 
    0x13bb: v13bb = AND v13b9(0xff), v13b8
    0x13bc: v13bc(0x40) = CONST 
    0x13be: v13be = MLOAD v13bc(0x40)
    0x13c1: v13c1(0x3) = CONST 
    0x13c4: v13c4 = GT v13bb, v13c1(0x3)
    0x13c5: v13c5 = ISZERO v13c4
    0x13c6: v13c6(0x13cb) = CONST 
    0x13c9: JUMPI v13c6(0x13cb), v13c5

    Begin block 0x13ca
    prev=[0x1385], succ=[]
    =================================
    0x13ca: THROW 

    Begin block 0x13cb
    prev=[0x1385], succ=[0x5ed]
    =================================
    0x13cc: v13cc(0xff) = CONST 
    0x13ce: v13ce = AND v13cc(0xff), v13bb
    0x13d0: MSTORE v13be, v13ce
    0x13d1: v13d1(0x20) = CONST 
    0x13d3: v13d3 = ADD v13d1(0x20), v13be
    0x13d7: v13d7(0x40) = CONST 
    0x13d9: v13d9 = MLOAD v13d7(0x40)
    0x13dc: v13dc = SUB v13d3, v13d9
    0x13de: LOG1 v13d9, v13dc, v138b(0xc9393c620dc0ed7b95591e2354866fb78b5ebff006e01bdd4cbcfb9f6024b483)
    0x13df: JUMP v5e6(0x5ed)

    Begin block 0x5ed
    prev=[0x13cb], succ=[]
    =================================
    0x5ee: STOP 

}

function totalSupply()() public {
    Begin block 0x5ef
    prev=[], succ=[0x5f6, 0x5fa]
    =================================
    0x5f0: v5f0 = CALLVALUE 
    0x5f1: v5f1 = ISZERO v5f0
    0x5f2: v5f2(0x5fa) = CONST 
    0x5f5: JUMPI v5f2(0x5fa), v5f1

    Begin block 0x5f6
    prev=[0x5ef], succ=[]
    =================================
    0x5f6: v5f6(0x0) = CONST 
    0x5f9: REVERT v5f6(0x0), v5f6(0x0)

    Begin block 0x5fa
    prev=[0x5ef], succ=[0x13e0]
    =================================
    0x5fb: v5fb(0x602) = CONST 
    0x5fe: v5fe(0x13e0) = CONST 
    0x601: JUMP v5fe(0x13e0)

    Begin block 0x13e0
    prev=[0x5fa], succ=[0x602]
    =================================
    0x13e1: v13e1(0x0) = CONST 
    0x13e3: v13e3 = SLOAD v13e1(0x0)
    0x13e5: JUMP v5fb(0x602)

    Begin block 0x602
    prev=[0x13e0], succ=[]
    =================================
    0x603: v603(0x40) = CONST 
    0x605: v605 = MLOAD v603(0x40)
    0x609: MSTORE v605, v13e3
    0x60a: v60a(0x20) = CONST 
    0x60c: v60c = ADD v60a(0x20), v605
    0x610: v610(0x40) = CONST 
    0x612: v612 = MLOAD v610(0x40)
    0x615: v615 = SUB v60c, v612
    0x617: RETURN v612, v615

}

function startMigration()() public {
    Begin block 0x618
    prev=[], succ=[0x61f, 0x623]
    =================================
    0x619: v619 = CALLVALUE 
    0x61a: v61a = ISZERO v619
    0x61b: v61b(0x623) = CONST 
    0x61e: JUMPI v61b(0x623), v61a

    Begin block 0x61f
    prev=[0x618], succ=[]
    =================================
    0x61f: v61f(0x0) = CONST 
    0x622: REVERT v61f(0x0), v61f(0x0)

    Begin block 0x623
    prev=[0x618], succ=[0x13e6]
    =================================
    0x624: v624(0x62b) = CONST 
    0x627: v627(0x13e6) = CONST 
    0x62a: JUMP v627(0x13e6)

    Begin block 0x13e6
    prev=[0x623], succ=[0x143e, 0x1442]
    =================================
    0x13e7: v13e7(0x1) = CONST 
    0x13e9: v13e9(0x0) = CONST 
    0x13ec: v13ec = SLOAD v13e7(0x1)
    0x13ee: v13ee(0x100) = CONST 
    0x13f1: v13f1(0x1) = EXP v13ee(0x100), v13e9(0x0)
    0x13f3: v13f3 = DIV v13ec, v13f1(0x1)
    0x13f4: v13f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1409: v1409 = AND v13f4(0xffffffffffffffffffffffffffffffffffffffff), v13f3
    0x140a: v140a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x141f: v141f = AND v140a(0xffffffffffffffffffffffffffffffffffffffff), v1409
    0x1420: v1420 = CALLER 
    0x1421: v1421(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1436: v1436 = AND v1421(0xffffffffffffffffffffffffffffffffffffffff), v1420
    0x1437: v1437 = EQ v1436, v141f
    0x1438: v1438 = ISZERO v1437
    0x1439: v1439 = ISZERO v1438
    0x143a: v143a(0x1442) = CONST 
    0x143d: JUMPI v143a(0x1442), v1439

    Begin block 0x143e
    prev=[0x13e6], succ=[]
    =================================
    0x143e: v143e(0x0) = CONST 
    0x1441: REVERT v143e(0x0), v143e(0x0)

    Begin block 0x1442
    prev=[0x13e6], succ=[0x149c, 0x14a0]
    =================================
    0x1443: v1443(0x0) = CONST 
    0x1445: v1445(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x145a: v145a(0x0) = AND v1445(0xffffffffffffffffffffffffffffffffffffffff), v1443(0x0)
    0x145b: v145b(0x5) = CONST 
    0x145d: v145d(0x0) = CONST 
    0x1460: v1460 = SLOAD v145b(0x5)
    0x1462: v1462(0x100) = CONST 
    0x1465: v1465(0x1) = EXP v1462(0x100), v145d(0x0)
    0x1467: v1467 = DIV v1460, v1465(0x1)
    0x1468: v1468(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x147d: v147d = AND v1468(0xffffffffffffffffffffffffffffffffffffffff), v1467
    0x147e: v147e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1493: v1493 = AND v147e(0xffffffffffffffffffffffffffffffffffffffff), v147d
    0x1494: v1494 = EQ v1493, v145a(0x0)
    0x1495: v1495 = ISZERO v1494
    0x1496: v1496 = ISZERO v1495
    0x1497: v1497 = ISZERO v1496
    0x1498: v1498(0x14a0) = CONST 
    0x149b: JUMPI v1498(0x14a0), v1497

    Begin block 0x149c
    prev=[0x1442], succ=[]
    =================================
    0x149c: v149c(0x0) = CONST 
    0x149f: REVERT v149c(0x0), v149c(0x0)

    Begin block 0x14a0
    prev=[0x1442], succ=[0x14ac, 0x14ad]
    =================================
    0x14a1: v14a1(0x2) = CONST 
    0x14a3: v14a3(0x3) = CONST 
    0x14a6: v14a6(0x0) = GT v14a1(0x2), v14a3(0x3)
    0x14a7: v14a7(0x1) = ISZERO v14a6(0x0)
    0x14a8: v14a8(0x14ad) = CONST 
    0x14ab: JUMPI v14a8(0x14ad), v14a7(0x1)

    Begin block 0x14ac
    prev=[0x14a0], succ=[]
    =================================
    0x14ac: THROW 

    Begin block 0x14ad
    prev=[0x14a0], succ=[0x14c7, 0x14c8]
    =================================
    0x14ae: v14ae(0x7) = CONST 
    0x14b0: v14b0(0x0) = CONST 
    0x14b3: v14b3 = SLOAD v14ae(0x7)
    0x14b5: v14b5(0x100) = CONST 
    0x14b8: v14b8(0x1) = EXP v14b5(0x100), v14b0(0x0)
    0x14ba: v14ba = DIV v14b3, v14b8(0x1)
    0x14bb: v14bb(0xff) = CONST 
    0x14bd: v14bd = AND v14bb(0xff), v14ba
    0x14be: v14be(0x3) = CONST 
    0x14c1: v14c1 = GT v14bd, v14be(0x3)
    0x14c2: v14c2 = ISZERO v14c1
    0x14c3: v14c3(0x14c8) = CONST 
    0x14c6: JUMPI v14c3(0x14c8), v14c2

    Begin block 0x14c7
    prev=[0x14ad], succ=[]
    =================================
    0x14c7: THROW 

    Begin block 0x14c8
    prev=[0x14ad], succ=[0x14d0, 0x14d4]
    =================================
    0x14c9: v14c9 = EQ v14bd, v14a1(0x2)
    0x14ca: v14ca = ISZERO v14c9
    0x14cb: v14cb = ISZERO v14ca
    0x14cc: v14cc(0x14d4) = CONST 
    0x14cf: JUMPI v14cc(0x14d4), v14cb

    Begin block 0x14d0
    prev=[0x14c8], succ=[]
    =================================
    0x14d0: v14d0(0x0) = CONST 
    0x14d3: REVERT v14d0(0x0), v14d0(0x0)

    Begin block 0x14d4
    prev=[0x14c8], succ=[0x14f2, 0x14f3]
    =================================
    0x14d5: v14d5(0x3) = CONST 
    0x14d7: v14d7(0x7) = CONST 
    0x14d9: v14d9(0x0) = CONST 
    0x14db: v14db(0x100) = CONST 
    0x14de: v14de(0x1) = EXP v14db(0x100), v14d9(0x0)
    0x14e0: v14e0 = SLOAD v14d7(0x7)
    0x14e2: v14e2(0xff) = CONST 
    0x14e4: v14e4(0xff) = MUL v14e2(0xff), v14de(0x1)
    0x14e5: v14e5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v14e4(0xff)
    0x14e6: v14e6 = AND v14e5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v14e0
    0x14e9: v14e9(0x3) = CONST 
    0x14ec: v14ec(0x0) = GT v14d5(0x3), v14e9(0x3)
    0x14ed: v14ed(0x1) = ISZERO v14ec(0x0)
    0x14ee: v14ee(0x14f3) = CONST 
    0x14f1: JUMPI v14ee(0x14f3), v14ed(0x1)

    Begin block 0x14f2
    prev=[0x14d4], succ=[]
    =================================
    0x14f2: THROW 

    Begin block 0x14f3
    prev=[0x14d4], succ=[0x1538, 0x1539]
    =================================
    0x14f4: v14f4 = MUL v14d5(0x3), v14de(0x1)
    0x14f5: v14f5 = OR v14f4, v14e6
    0x14f7: SSTORE v14d7(0x7), v14f5
    0x14f9: v14f9(0xc9393c620dc0ed7b95591e2354866fb78b5ebff006e01bdd4cbcfb9f6024b483) = CONST 
    0x151a: v151a(0x7) = CONST 
    0x151c: v151c(0x0) = CONST 
    0x151f: v151f = SLOAD v151a(0x7)
    0x1521: v1521(0x100) = CONST 
    0x1524: v1524(0x1) = EXP v1521(0x100), v151c(0x0)
    0x1526: v1526 = DIV v151f, v1524(0x1)
    0x1527: v1527(0xff) = CONST 
    0x1529: v1529 = AND v1527(0xff), v1526
    0x152a: v152a(0x40) = CONST 
    0x152c: v152c = MLOAD v152a(0x40)
    0x152f: v152f(0x3) = CONST 
    0x1532: v1532 = GT v1529, v152f(0x3)
    0x1533: v1533 = ISZERO v1532
    0x1534: v1534(0x1539) = CONST 
    0x1537: JUMPI v1534(0x1539), v1533

    Begin block 0x1538
    prev=[0x14f3], succ=[]
    =================================
    0x1538: THROW 

    Begin block 0x1539
    prev=[0x14f3], succ=[0x62b]
    =================================
    0x153a: v153a(0xff) = CONST 
    0x153c: v153c = AND v153a(0xff), v1529
    0x153e: MSTORE v152c, v153c
    0x153f: v153f(0x20) = CONST 
    0x1541: v1541 = ADD v153f(0x20), v152c
    0x1545: v1545(0x40) = CONST 
    0x1547: v1547 = MLOAD v1545(0x40)
    0x154a: v154a = SUB v1541, v1547
    0x154c: LOG1 v1547, v154a, v14f9(0xc9393c620dc0ed7b95591e2354866fb78b5ebff006e01bdd4cbcfb9f6024b483)
    0x154d: JUMP v624(0x62b)

    Begin block 0x62b
    prev=[0x1539], succ=[]
    =================================
    0x62c: STOP 

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x62d
    prev=[], succ=[0x634, 0x638]
    =================================
    0x62e: v62e = CALLVALUE 
    0x62f: v62f = ISZERO v62e
    0x630: v630(0x638) = CONST 
    0x633: JUMPI v630(0x638), v62f

    Begin block 0x634
    prev=[0x62d], succ=[]
    =================================
    0x634: v634(0x0) = CONST 
    0x637: REVERT v634(0x0), v634(0x0)

    Begin block 0x638
    prev=[0x62d], succ=[0x154e]
    =================================
    0x639: v639(0x68c) = CONST 
    0x63c: v63c(0x4) = CONST 
    0x640: v640 = CALLDATALOAD v63c(0x4)
    0x641: v641(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x656: v656 = AND v641(0xffffffffffffffffffffffffffffffffffffffff), v640
    0x658: v658(0x20) = CONST 
    0x65a: v65a(0x24) = ADD v658(0x20), v63c(0x4)
    0x65f: v65f = CALLDATALOAD v65a(0x24)
    0x660: v660(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x675: v675 = AND v660(0xffffffffffffffffffffffffffffffffffffffff), v65f
    0x677: v677(0x20) = CONST 
    0x679: v679(0x44) = ADD v677(0x20), v65a(0x24)
    0x67e: v67e = CALLDATALOAD v679(0x44)
    0x680: v680(0x20) = CONST 
    0x682: v682(0x64) = ADD v680(0x20), v679(0x44)
    0x688: v688(0x154e) = CONST 
    0x68b: JUMP v688(0x154e)

    Begin block 0x154e
    prev=[0x638], succ=[0x1587, 0x158b]
    =================================
    0x154f: v154f(0x0) = CONST 
    0x1552: v1552(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1567: v1567(0x0) = AND v1552(0xffffffffffffffffffffffffffffffffffffffff), v154f(0x0)
    0x1569: v1569(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x157e: v157e = AND v1569(0xffffffffffffffffffffffffffffffffffffffff), v675
    0x157f: v157f = EQ v157e, v1567(0x0)
    0x1580: v1580 = ISZERO v157f
    0x1581: v1581 = ISZERO v1580
    0x1582: v1582 = ISZERO v1581
    0x1583: v1583(0x158b) = CONST 
    0x1586: JUMPI v1583(0x158b), v1582

    Begin block 0x1587
    prev=[0x154e], succ=[]
    =================================
    0x1587: v1587(0x0) = CONST 
    0x158a: REVERT v1587(0x0), v1587(0x0)

    Begin block 0x158b
    prev=[0x154e], succ=[0x15d5, 0x15d9]
    =================================
    0x158d: v158d(0x6) = CONST 
    0x158f: v158f(0x0) = CONST 
    0x1592: v1592(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a7: v15a7 = AND v1592(0xffffffffffffffffffffffffffffffffffffffff), v656
    0x15a8: v15a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15bd: v15bd = AND v15a8(0xffffffffffffffffffffffffffffffffffffffff), v15a7
    0x15bf: MSTORE v158f(0x0), v15bd
    0x15c0: v15c0(0x20) = CONST 
    0x15c2: v15c2(0x20) = ADD v15c0(0x20), v158f(0x0)
    0x15c5: MSTORE v15c2(0x20), v158d(0x6)
    0x15c6: v15c6(0x20) = CONST 
    0x15c8: v15c8(0x40) = ADD v15c6(0x20), v15c2(0x20)
    0x15c9: v15c9(0x0) = CONST 
    0x15cb: v15cb = SHA3 v15c9(0x0), v15c8(0x40)
    0x15cc: v15cc = SLOAD v15cb
    0x15cd: v15cd = LT v15cc, v67e
    0x15ce: v15ce = ISZERO v15cd
    0x15cf: v15cf = ISZERO v15ce
    0x15d0: v15d0 = ISZERO v15cf
    0x15d1: v15d1(0x15d9) = CONST 
    0x15d4: JUMPI v15d1(0x15d9), v15d0

    Begin block 0x15d5
    prev=[0x158b], succ=[]
    =================================
    0x15d5: v15d5(0x0) = CONST 
    0x15d8: REVERT v15d5(0x0), v15d5(0x0)

    Begin block 0x15d9
    prev=[0x158b], succ=[0x1660, 0x1664]
    =================================
    0x15db: v15db(0xf) = CONST 
    0x15dd: v15dd(0x0) = CONST 
    0x15e0: v15e0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15f5: v15f5 = AND v15e0(0xffffffffffffffffffffffffffffffffffffffff), v656
    0x15f6: v15f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x160b: v160b = AND v15f6(0xffffffffffffffffffffffffffffffffffffffff), v15f5
    0x160d: MSTORE v15dd(0x0), v160b
    0x160e: v160e(0x20) = CONST 
    0x1610: v1610(0x20) = ADD v160e(0x20), v15dd(0x0)
    0x1613: MSTORE v1610(0x20), v15db(0xf)
    0x1614: v1614(0x20) = CONST 
    0x1616: v1616(0x40) = ADD v1614(0x20), v1610(0x20)
    0x1617: v1617(0x0) = CONST 
    0x1619: v1619 = SHA3 v1617(0x0), v1616(0x40)
    0x161a: v161a(0x0) = CONST 
    0x161c: v161c = CALLER 
    0x161d: v161d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1632: v1632 = AND v161d(0xffffffffffffffffffffffffffffffffffffffff), v161c
    0x1633: v1633(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1648: v1648 = AND v1633(0xffffffffffffffffffffffffffffffffffffffff), v1632
    0x164a: MSTORE v161a(0x0), v1648
    0x164b: v164b(0x20) = CONST 
    0x164d: v164d(0x20) = ADD v164b(0x20), v161a(0x0)
    0x1650: MSTORE v164d(0x20), v1619
    0x1651: v1651(0x20) = CONST 
    0x1653: v1653(0x40) = ADD v1651(0x20), v164d(0x20)
    0x1654: v1654(0x0) = CONST 
    0x1656: v1656 = SHA3 v1654(0x0), v1653(0x40)
    0x1657: v1657 = SLOAD v1656
    0x1658: v1658 = LT v1657, v67e
    0x1659: v1659 = ISZERO v1658
    0x165a: v165a = ISZERO v1659
    0x165b: v165b = ISZERO v165a
    0x165c: v165c(0x1664) = CONST 
    0x165f: JUMPI v165c(0x1664), v165b

    Begin block 0x1660
    prev=[0x15d9], succ=[]
    =================================
    0x1660: v1660(0x0) = CONST 
    0x1663: REVERT v1660(0x0), v1660(0x0)

    Begin block 0x1664
    prev=[0x15d9], succ=[0x16b6]
    =================================
    0x1665: v1665(0x16b6) = CONST 
    0x1669: v1669(0x6) = CONST 
    0x166b: v166b(0x0) = CONST 
    0x166e: v166e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1683: v1683 = AND v166e(0xffffffffffffffffffffffffffffffffffffffff), v656
    0x1684: v1684(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1699: v1699 = AND v1684(0xffffffffffffffffffffffffffffffffffffffff), v1683
    0x169b: MSTORE v166b(0x0), v1699
    0x169c: v169c(0x20) = CONST 
    0x169e: v169e(0x20) = ADD v169c(0x20), v166b(0x0)
    0x16a1: MSTORE v169e(0x20), v1669(0x6)
    0x16a2: v16a2(0x20) = CONST 
    0x16a4: v16a4(0x40) = ADD v16a2(0x20), v169e(0x20)
    0x16a5: v16a5(0x0) = CONST 
    0x16a7: v16a7 = SHA3 v16a5(0x0), v16a4(0x40)
    0x16a8: v16a8 = SLOAD v16a7
    0x16a9: v16a9(0xc42) = CONST 
    0x16af: v16af(0xffffffff) = CONST 
    0x16b4: v16b4(0xc42) = AND v16af(0xffffffff), v16a9(0xc42)
    0x16b5: v16b5_0 = CALLPRIVATE v16b4(0xc42), v67e, v16a8, v1665(0x16b6)

    Begin block 0x16b6
    prev=[0x1664], succ=[0x174b]
    =================================
    0x16b7: v16b7(0x6) = CONST 
    0x16b9: v16b9(0x0) = CONST 
    0x16bc: v16bc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16d1: v16d1 = AND v16bc(0xffffffffffffffffffffffffffffffffffffffff), v656
    0x16d2: v16d2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16e7: v16e7 = AND v16d2(0xffffffffffffffffffffffffffffffffffffffff), v16d1
    0x16e9: MSTORE v16b9(0x0), v16e7
    0x16ea: v16ea(0x20) = CONST 
    0x16ec: v16ec(0x20) = ADD v16ea(0x20), v16b9(0x0)
    0x16ef: MSTORE v16ec(0x20), v16b7(0x6)
    0x16f0: v16f0(0x20) = CONST 
    0x16f2: v16f2(0x40) = ADD v16f0(0x20), v16ec(0x20)
    0x16f3: v16f3(0x0) = CONST 
    0x16f5: v16f5 = SHA3 v16f3(0x0), v16f2(0x40)
    0x16f8: SSTORE v16f5, v16b5_0
    0x16fa: v16fa(0x174b) = CONST 
    0x16fe: v16fe(0x6) = CONST 
    0x1700: v1700(0x0) = CONST 
    0x1703: v1703(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1718: v1718 = AND v1703(0xffffffffffffffffffffffffffffffffffffffff), v675
    0x1719: v1719(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x172e: v172e = AND v1719(0xffffffffffffffffffffffffffffffffffffffff), v1718
    0x1730: MSTORE v1700(0x0), v172e
    0x1731: v1731(0x20) = CONST 
    0x1733: v1733(0x20) = ADD v1731(0x20), v1700(0x0)
    0x1736: MSTORE v1733(0x20), v16fe(0x6)
    0x1737: v1737(0x20) = CONST 
    0x1739: v1739(0x40) = ADD v1737(0x20), v1733(0x20)
    0x173a: v173a(0x0) = CONST 
    0x173c: v173c = SHA3 v173a(0x0), v1739(0x40)
    0x173d: v173d = SLOAD v173c
    0x173e: v173e(0xc5b) = CONST 
    0x1744: v1744(0xffffffff) = CONST 
    0x1749: v1749(0xc5b) = AND v1744(0xffffffff), v173e(0xc5b)
    0x174a: v174a_0 = CALLPRIVATE v1749(0xc5b), v67e, v173d, v16fa(0x174b)

    Begin block 0x174b
    prev=[0x16b6], succ=[0x181d]
    =================================
    0x174c: v174c(0x6) = CONST 
    0x174e: v174e(0x0) = CONST 
    0x1751: v1751(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1766: v1766 = AND v1751(0xffffffffffffffffffffffffffffffffffffffff), v675
    0x1767: v1767(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x177c: v177c = AND v1767(0xffffffffffffffffffffffffffffffffffffffff), v1766
    0x177e: MSTORE v174e(0x0), v177c
    0x177f: v177f(0x20) = CONST 
    0x1781: v1781(0x20) = ADD v177f(0x20), v174e(0x0)
    0x1784: MSTORE v1781(0x20), v174c(0x6)
    0x1785: v1785(0x20) = CONST 
    0x1787: v1787(0x40) = ADD v1785(0x20), v1781(0x20)
    0x1788: v1788(0x0) = CONST 
    0x178a: v178a = SHA3 v1788(0x0), v1787(0x40)
    0x178d: SSTORE v178a, v174a_0
    0x178f: v178f(0x181d) = CONST 
    0x1793: v1793(0xf) = CONST 
    0x1795: v1795(0x0) = CONST 
    0x1798: v1798(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ad: v17ad = AND v1798(0xffffffffffffffffffffffffffffffffffffffff), v656
    0x17ae: v17ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17c3: v17c3 = AND v17ae(0xffffffffffffffffffffffffffffffffffffffff), v17ad
    0x17c5: MSTORE v1795(0x0), v17c3
    0x17c6: v17c6(0x20) = CONST 
    0x17c8: v17c8(0x20) = ADD v17c6(0x20), v1795(0x0)
    0x17cb: MSTORE v17c8(0x20), v1793(0xf)
    0x17cc: v17cc(0x20) = CONST 
    0x17ce: v17ce(0x40) = ADD v17cc(0x20), v17c8(0x20)
    0x17cf: v17cf(0x0) = CONST 
    0x17d1: v17d1 = SHA3 v17cf(0x0), v17ce(0x40)
    0x17d2: v17d2(0x0) = CONST 
    0x17d4: v17d4 = CALLER 
    0x17d5: v17d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ea: v17ea = AND v17d5(0xffffffffffffffffffffffffffffffffffffffff), v17d4
    0x17eb: v17eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1800: v1800 = AND v17eb(0xffffffffffffffffffffffffffffffffffffffff), v17ea
    0x1802: MSTORE v17d2(0x0), v1800
    0x1803: v1803(0x20) = CONST 
    0x1805: v1805(0x20) = ADD v1803(0x20), v17d2(0x0)
    0x1808: MSTORE v1805(0x20), v17d1
    0x1809: v1809(0x20) = CONST 
    0x180b: v180b(0x40) = ADD v1809(0x20), v1805(0x20)
    0x180c: v180c(0x0) = CONST 
    0x180e: v180e = SHA3 v180c(0x0), v180b(0x40)
    0x180f: v180f = SLOAD v180e
    0x1810: v1810(0xc42) = CONST 
    0x1816: v1816(0xffffffff) = CONST 
    0x181b: v181b(0xc42) = AND v1816(0xffffffff), v1810(0xc42)
    0x181c: v181c_0 = CALLPRIVATE v181b(0xc42), v67e, v180f, v178f(0x181d)

    Begin block 0x181d
    prev=[0x174b], succ=[0x68c]
    =================================
    0x181e: v181e(0xf) = CONST 
    0x1820: v1820(0x0) = CONST 
    0x1823: v1823(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1838: v1838 = AND v1823(0xffffffffffffffffffffffffffffffffffffffff), v656
    0x1839: v1839(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x184e: v184e = AND v1839(0xffffffffffffffffffffffffffffffffffffffff), v1838
    0x1850: MSTORE v1820(0x0), v184e
    0x1851: v1851(0x20) = CONST 
    0x1853: v1853(0x20) = ADD v1851(0x20), v1820(0x0)
    0x1856: MSTORE v1853(0x20), v181e(0xf)
    0x1857: v1857(0x20) = CONST 
    0x1859: v1859(0x40) = ADD v1857(0x20), v1853(0x20)
    0x185a: v185a(0x0) = CONST 
    0x185c: v185c = SHA3 v185a(0x0), v1859(0x40)
    0x185d: v185d(0x0) = CONST 
    0x185f: v185f = CALLER 
    0x1860: v1860(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1875: v1875 = AND v1860(0xffffffffffffffffffffffffffffffffffffffff), v185f
    0x1876: v1876(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x188b: v188b = AND v1876(0xffffffffffffffffffffffffffffffffffffffff), v1875
    0x188d: MSTORE v185d(0x0), v188b
    0x188e: v188e(0x20) = CONST 
    0x1890: v1890(0x20) = ADD v188e(0x20), v185d(0x0)
    0x1893: MSTORE v1890(0x20), v185c
    0x1894: v1894(0x20) = CONST 
    0x1896: v1896(0x40) = ADD v1894(0x20), v1890(0x20)
    0x1897: v1897(0x0) = CONST 
    0x1899: v1899 = SHA3 v1897(0x0), v1896(0x40)
    0x189c: SSTORE v1899, v181c_0
    0x189f: v189f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18b4: v18b4 = AND v189f(0xffffffffffffffffffffffffffffffffffffffff), v675
    0x18b6: v18b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18cb: v18cb = AND v18b6(0xffffffffffffffffffffffffffffffffffffffff), v656
    0x18cc: v18cc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x18ee: v18ee(0x40) = CONST 
    0x18f0: v18f0 = MLOAD v18ee(0x40)
    0x18f4: MSTORE v18f0, v67e
    0x18f5: v18f5(0x20) = CONST 
    0x18f7: v18f7 = ADD v18f5(0x20), v18f0
    0x18fb: v18fb(0x40) = CONST 
    0x18fd: v18fd = MLOAD v18fb(0x40)
    0x1900: v1900 = SUB v18f7, v18fd
    0x1902: LOG3 v18fd, v1900, v18cc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v18cb, v18b4
    0x1903: v1903(0x1) = CONST 
    0x190c: JUMP v639(0x68c)

    Begin block 0x68c
    prev=[0x181d], succ=[]
    =================================
    0x68d: v68d(0x40) = CONST 
    0x68f: v68f = MLOAD v68d(0x40)
    0x692: v692 = ISZERO v1903(0x1)
    0x693: v693 = ISZERO v692
    0x694: v694 = ISZERO v693
    0x695: v695 = ISZERO v694
    0x697: MSTORE v68f, v695
    0x698: v698(0x20) = CONST 
    0x69a: v69a = ADD v698(0x20), v68f
    0x69e: v69e(0x40) = CONST 
    0x6a0: v6a0 = MLOAD v69e(0x40)
    0x6a3: v6a3 = SUB v69a, v6a0
    0x6a5: RETURN v6a0, v6a3

}

function manualMigrate(address)() public {
    Begin block 0x6a6
    prev=[], succ=[0x6ad, 0x6b1]
    =================================
    0x6a7: v6a7 = CALLVALUE 
    0x6a8: v6a8 = ISZERO v6a7
    0x6a9: v6a9(0x6b1) = CONST 
    0x6ac: JUMPI v6a9(0x6b1), v6a8

    Begin block 0x6ad
    prev=[0x6a6], succ=[]
    =================================
    0x6ad: v6ad(0x0) = CONST 
    0x6b0: REVERT v6ad(0x0), v6ad(0x0)

    Begin block 0x6b1
    prev=[0x6a6], succ=[0x6dd]
    =================================
    0x6b2: v6b2(0x6dd) = CONST 
    0x6b5: v6b5(0x4) = CONST 
    0x6b9: v6b9 = CALLDATALOAD v6b5(0x4)
    0x6ba: v6ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6cf: v6cf = AND v6ba(0xffffffffffffffffffffffffffffffffffffffff), v6b9
    0x6d1: v6d1(0x20) = CONST 
    0x6d3: v6d3(0x24) = ADD v6d1(0x20), v6b5(0x4)
    0x6d9: v6d9(0x190d) = CONST 
    0x6dc: CALLPRIVATE v6d9(0x190d), v6cf, v6b2(0x6dd)

    Begin block 0x6dd
    prev=[0x6b1], succ=[]
    =================================
    0x6de: STOP 

}

function decimals()() public {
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
    prev=[0x6df], succ=[0x1c97]
    =================================
    0x6eb: v6eb(0x6f2) = CONST 
    0x6ee: v6ee(0x1c97) = CONST 
    0x6f1: JUMP v6ee(0x1c97)

    Begin block 0x1c97
    prev=[0x6ea], succ=[0x6f2]
    =================================
    0x1c98: v1c98(0xe) = CONST 
    0x1c9a: v1c9a(0x0) = CONST 
    0x1c9d: v1c9d = SLOAD v1c98(0xe)
    0x1c9f: v1c9f(0x100) = CONST 
    0x1ca2: v1ca2(0x1) = EXP v1c9f(0x100), v1c9a(0x0)
    0x1ca4: v1ca4 = DIV v1c9d, v1ca2(0x1)
    0x1ca5: v1ca5(0xff) = CONST 
    0x1ca7: v1ca7 = AND v1ca5(0xff), v1ca4
    0x1ca9: JUMP v6eb(0x6f2)

    Begin block 0x6f2
    prev=[0x1c97], succ=[]
    =================================
    0x6f3: v6f3(0x40) = CONST 
    0x6f5: v6f5 = MLOAD v6f3(0x40)
    0x6f8: v6f8(0xff) = CONST 
    0x6fa: v6fa = AND v6f8(0xff), v1ca7
    0x6fb: v6fb(0xff) = CONST 
    0x6fd: v6fd = AND v6fb(0xff), v6fa
    0x6ff: MSTORE v6f5, v6fd
    0x700: v700(0x20) = CONST 
    0x702: v702 = ADD v700(0x20), v6f5
    0x706: v706(0x40) = CONST 
    0x708: v708 = MLOAD v706(0x40)
    0x70b: v70b = SUB v702, v708
    0x70d: RETURN v708, v70b

}

function withdrawTokens(uint256)() public {
    Begin block 0x70e
    prev=[], succ=[0x715, 0x719]
    =================================
    0x70f: v70f = CALLVALUE 
    0x710: v710 = ISZERO v70f
    0x711: v711(0x719) = CONST 
    0x714: JUMPI v711(0x719), v710

    Begin block 0x715
    prev=[0x70e], succ=[]
    =================================
    0x715: v715(0x0) = CONST 
    0x718: REVERT v715(0x0), v715(0x0)

    Begin block 0x719
    prev=[0x70e], succ=[0x1caa]
    =================================
    0x71a: v71a(0x72f) = CONST 
    0x71d: v71d(0x4) = CONST 
    0x721: v721 = CALLDATALOAD v71d(0x4)
    0x723: v723(0x20) = CONST 
    0x725: v725(0x24) = ADD v723(0x20), v71d(0x4)
    0x72b: v72b(0x1caa) = CONST 
    0x72e: JUMP v72b(0x1caa)

    Begin block 0x1caa
    prev=[0x719], succ=[0x1d02, 0x1d06]
    =================================
    0x1cab: v1cab(0x1) = CONST 
    0x1cad: v1cad(0x0) = CONST 
    0x1cb0: v1cb0 = SLOAD v1cab(0x1)
    0x1cb2: v1cb2(0x100) = CONST 
    0x1cb5: v1cb5(0x1) = EXP v1cb2(0x100), v1cad(0x0)
    0x1cb7: v1cb7 = DIV v1cb0, v1cb5(0x1)
    0x1cb8: v1cb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ccd: v1ccd = AND v1cb8(0xffffffffffffffffffffffffffffffffffffffff), v1cb7
    0x1cce: v1cce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ce3: v1ce3 = AND v1cce(0xffffffffffffffffffffffffffffffffffffffff), v1ccd
    0x1ce4: v1ce4 = CALLER 
    0x1ce5: v1ce5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cfa: v1cfa = AND v1ce5(0xffffffffffffffffffffffffffffffffffffffff), v1ce4
    0x1cfb: v1cfb = EQ v1cfa, v1ce3
    0x1cfc: v1cfc = ISZERO v1cfb
    0x1cfd: v1cfd = ISZERO v1cfc
    0x1cfe: v1cfe(0x1d06) = CONST 
    0x1d01: JUMPI v1cfe(0x1d06), v1cfd

    Begin block 0x1d02
    prev=[0x1caa], succ=[]
    =================================
    0x1d02: v1d02(0x0) = CONST 
    0x1d05: REVERT v1d02(0x0), v1d02(0x0)

    Begin block 0x1d06
    prev=[0x1caa], succ=[0x1d12, 0x1d13]
    =================================
    0x1d07: v1d07(0x2) = CONST 
    0x1d09: v1d09(0x3) = CONST 
    0x1d0c: v1d0c(0x0) = GT v1d07(0x2), v1d09(0x3)
    0x1d0d: v1d0d(0x1) = ISZERO v1d0c(0x0)
    0x1d0e: v1d0e(0x1d13) = CONST 
    0x1d11: JUMPI v1d0e(0x1d13), v1d0d(0x1)

    Begin block 0x1d12
    prev=[0x1d06], succ=[]
    =================================
    0x1d12: THROW 

    Begin block 0x1d13
    prev=[0x1d06], succ=[0x1d2d, 0x1d2e]
    =================================
    0x1d14: v1d14(0x7) = CONST 
    0x1d16: v1d16(0x0) = CONST 
    0x1d19: v1d19 = SLOAD v1d14(0x7)
    0x1d1b: v1d1b(0x100) = CONST 
    0x1d1e: v1d1e(0x1) = EXP v1d1b(0x100), v1d16(0x0)
    0x1d20: v1d20 = DIV v1d19, v1d1e(0x1)
    0x1d21: v1d21(0xff) = CONST 
    0x1d23: v1d23 = AND v1d21(0xff), v1d20
    0x1d24: v1d24(0x3) = CONST 
    0x1d27: v1d27 = GT v1d23, v1d24(0x3)
    0x1d28: v1d28 = ISZERO v1d27
    0x1d29: v1d29(0x1d2e) = CONST 
    0x1d2c: JUMPI v1d29(0x1d2e), v1d28

    Begin block 0x1d2d
    prev=[0x1d13], succ=[]
    =================================
    0x1d2d: THROW 

    Begin block 0x1d2e
    prev=[0x1d13], succ=[0x1d35, 0x1d5e]
    =================================
    0x1d2f: v1d2f = EQ v1d23, v1d07(0x2)
    0x1d31: v1d31(0x1d5e) = CONST 
    0x1d34: JUMPI v1d31(0x1d5e), v1d2f

    Begin block 0x1d35
    prev=[0x1d2e], succ=[0x1d40, 0x1d41]
    =================================
    0x1d36: v1d36(0x3) = CONST 
    0x1d3a: v1d3a(0x0) = GT v1d36(0x3), v1d36(0x3)
    0x1d3b: v1d3b(0x1) = ISZERO v1d3a(0x0)
    0x1d3c: v1d3c(0x1d41) = CONST 
    0x1d3f: JUMPI v1d3c(0x1d41), v1d3b(0x1)

    Begin block 0x1d40
    prev=[0x1d35], succ=[]
    =================================
    0x1d40: THROW 

    Begin block 0x1d41
    prev=[0x1d35], succ=[0x1d5b, 0x1d5c]
    =================================
    0x1d42: v1d42(0x7) = CONST 
    0x1d44: v1d44(0x0) = CONST 
    0x1d47: v1d47 = SLOAD v1d42(0x7)
    0x1d49: v1d49(0x100) = CONST 
    0x1d4c: v1d4c(0x1) = EXP v1d49(0x100), v1d44(0x0)
    0x1d4e: v1d4e = DIV v1d47, v1d4c(0x1)
    0x1d4f: v1d4f(0xff) = CONST 
    0x1d51: v1d51 = AND v1d4f(0xff), v1d4e
    0x1d52: v1d52(0x3) = CONST 
    0x1d55: v1d55 = GT v1d51, v1d52(0x3)
    0x1d56: v1d56 = ISZERO v1d55
    0x1d57: v1d57(0x1d5c) = CONST 
    0x1d5a: JUMPI v1d57(0x1d5c), v1d56

    Begin block 0x1d5b
    prev=[0x1d41], succ=[]
    =================================
    0x1d5b: THROW 

    Begin block 0x1d5c
    prev=[0x1d41], succ=[0x1d5e]
    =================================
    0x1d5d: v1d5d = EQ v1d51, v1d36(0x3)
    0xdc74: vdc74(0x1d5e) = CONST 
    0xdc94: JUMP vdc74(0x1d5e)

    Begin block 0x1d5e
    prev=[0x1d2e, 0x1d5c], succ=[0x1d65, 0x1d69]
    =================================
    0x1d5e_0x0: v1d5e_0 = PHI v1d2f, v1d5d
    0x1d5f: v1d5f = ISZERO v1d5e_0
    0x1d60: v1d60 = ISZERO v1d5f
    0x1d61: v1d61(0x1d69) = CONST 
    0x1d64: JUMPI v1d61(0x1d69), v1d60

    Begin block 0x1d65
    prev=[0x1d5e], succ=[]
    =================================
    0x1d65: v1d65(0x0) = CONST 
    0x1d68: REVERT v1d65(0x0), v1d65(0x0)

    Begin block 0x1d69
    prev=[0x1d5e], succ=[0x1db3, 0x1df7]
    =================================
    0x1d6a: v1d6a(0x0) = CONST 
    0x1d6c: v1d6c(0x6) = CONST 
    0x1d6e: v1d6e(0x0) = CONST 
    0x1d70: v1d70 = ADDRESS 
    0x1d71: v1d71(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d86: v1d86 = AND v1d71(0xffffffffffffffffffffffffffffffffffffffff), v1d70
    0x1d87: v1d87(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d9c: v1d9c = AND v1d87(0xffffffffffffffffffffffffffffffffffffffff), v1d86
    0x1d9e: MSTORE v1d6e(0x0), v1d9c
    0x1d9f: v1d9f(0x20) = CONST 
    0x1da1: v1da1(0x20) = ADD v1d9f(0x20), v1d6e(0x0)
    0x1da4: MSTORE v1da1(0x20), v1d6c(0x6)
    0x1da5: v1da5(0x20) = CONST 
    0x1da7: v1da7(0x40) = ADD v1da5(0x20), v1da1(0x20)
    0x1da8: v1da8(0x0) = CONST 
    0x1daa: v1daa = SHA3 v1da8(0x0), v1da7(0x40)
    0x1dab: v1dab = SLOAD v1daa
    0x1dac: v1dac = GT v1dab, v1d6a(0x0)
    0x1dae: v1dae = ISZERO v1dac
    0x1daf: v1daf(0x1df7) = CONST 
    0x1db2: JUMPI v1daf(0x1df7), v1dae

    Begin block 0x1db3
    prev=[0x1d69], succ=[0x1df7]
    =================================
    0x1db5: v1db5(0x6) = CONST 
    0x1db7: v1db7(0x0) = CONST 
    0x1db9: v1db9 = ADDRESS 
    0x1dba: v1dba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dcf: v1dcf = AND v1dba(0xffffffffffffffffffffffffffffffffffffffff), v1db9
    0x1dd0: v1dd0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1de5: v1de5 = AND v1dd0(0xffffffffffffffffffffffffffffffffffffffff), v1dcf
    0x1de7: MSTORE v1db7(0x0), v1de5
    0x1de8: v1de8(0x20) = CONST 
    0x1dea: v1dea(0x20) = ADD v1de8(0x20), v1db7(0x0)
    0x1ded: MSTORE v1dea(0x20), v1db5(0x6)
    0x1dee: v1dee(0x20) = CONST 
    0x1df0: v1df0(0x40) = ADD v1dee(0x20), v1dea(0x20)
    0x1df1: v1df1(0x0) = CONST 
    0x1df3: v1df3 = SHA3 v1df1(0x0), v1df0(0x40)
    0x1df4: v1df4 = SLOAD v1df3
    0x1df5: v1df5 = LT v1df4, v721
    0x1df6: v1df6 = ISZERO v1df5
    0xe674: ve674(0x1df7) = CONST 
    0xe694: JUMP ve674(0x1df7)

    Begin block 0x1df7
    prev=[0x1d69, 0x1db3], succ=[0x1dfe, 0x1e02]
    =================================
    0x1df7_0x0: v1df7_0 = PHI v1dac, v1df6
    0x1df8: v1df8 = ISZERO v1df7_0
    0x1df9: v1df9 = ISZERO v1df8
    0x1dfa: v1dfa(0x1e02) = CONST 
    0x1dfd: JUMPI v1dfa(0x1e02), v1df9

    Begin block 0x1dfe
    prev=[0x1df7], succ=[]
    =================================
    0x1dfe: v1dfe(0x0) = CONST 
    0x1e01: REVERT v1dfe(0x0), v1dfe(0x0)

    Begin block 0x1e02
    prev=[0x1df7], succ=[0x1e54]
    =================================
    0x1e03: v1e03(0x1e54) = CONST 
    0x1e07: v1e07(0x6) = CONST 
    0x1e09: v1e09(0x0) = CONST 
    0x1e0b: v1e0b = ADDRESS 
    0x1e0c: v1e0c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e21: v1e21 = AND v1e0c(0xffffffffffffffffffffffffffffffffffffffff), v1e0b
    0x1e22: v1e22(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e37: v1e37 = AND v1e22(0xffffffffffffffffffffffffffffffffffffffff), v1e21
    0x1e39: MSTORE v1e09(0x0), v1e37
    0x1e3a: v1e3a(0x20) = CONST 
    0x1e3c: v1e3c(0x20) = ADD v1e3a(0x20), v1e09(0x0)
    0x1e3f: MSTORE v1e3c(0x20), v1e07(0x6)
    0x1e40: v1e40(0x20) = CONST 
    0x1e42: v1e42(0x40) = ADD v1e40(0x20), v1e3c(0x20)
    0x1e43: v1e43(0x0) = CONST 
    0x1e45: v1e45 = SHA3 v1e43(0x0), v1e42(0x40)
    0x1e46: v1e46 = SLOAD v1e45
    0x1e47: v1e47(0xc42) = CONST 
    0x1e4d: v1e4d(0xffffffff) = CONST 
    0x1e52: v1e52(0xc42) = AND v1e4d(0xffffffff), v1e47(0xc42)
    0x1e53: v1e53_0 = CALLPRIVATE v1e52(0xc42), v721, v1e46, v1e03(0x1e54)

    Begin block 0x1e54
    prev=[0x1e02], succ=[0x1ee9]
    =================================
    0x1e55: v1e55(0x6) = CONST 
    0x1e57: v1e57(0x0) = CONST 
    0x1e59: v1e59 = ADDRESS 
    0x1e5a: v1e5a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e6f: v1e6f = AND v1e5a(0xffffffffffffffffffffffffffffffffffffffff), v1e59
    0x1e70: v1e70(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e85: v1e85 = AND v1e70(0xffffffffffffffffffffffffffffffffffffffff), v1e6f
    0x1e87: MSTORE v1e57(0x0), v1e85
    0x1e88: v1e88(0x20) = CONST 
    0x1e8a: v1e8a(0x20) = ADD v1e88(0x20), v1e57(0x0)
    0x1e8d: MSTORE v1e8a(0x20), v1e55(0x6)
    0x1e8e: v1e8e(0x20) = CONST 
    0x1e90: v1e90(0x40) = ADD v1e8e(0x20), v1e8a(0x20)
    0x1e91: v1e91(0x0) = CONST 
    0x1e93: v1e93 = SHA3 v1e91(0x0), v1e90(0x40)
    0x1e96: SSTORE v1e93, v1e53_0
    0x1e98: v1e98(0x1ee9) = CONST 
    0x1e9c: v1e9c(0x6) = CONST 
    0x1e9e: v1e9e(0x0) = CONST 
    0x1ea0: v1ea0 = CALLER 
    0x1ea1: v1ea1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1eb6: v1eb6 = AND v1ea1(0xffffffffffffffffffffffffffffffffffffffff), v1ea0
    0x1eb7: v1eb7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ecc: v1ecc = AND v1eb7(0xffffffffffffffffffffffffffffffffffffffff), v1eb6
    0x1ece: MSTORE v1e9e(0x0), v1ecc
    0x1ecf: v1ecf(0x20) = CONST 
    0x1ed1: v1ed1(0x20) = ADD v1ecf(0x20), v1e9e(0x0)
    0x1ed4: MSTORE v1ed1(0x20), v1e9c(0x6)
    0x1ed5: v1ed5(0x20) = CONST 
    0x1ed7: v1ed7(0x40) = ADD v1ed5(0x20), v1ed1(0x20)
    0x1ed8: v1ed8(0x0) = CONST 
    0x1eda: v1eda = SHA3 v1ed8(0x0), v1ed7(0x40)
    0x1edb: v1edb = SLOAD v1eda
    0x1edc: v1edc(0xc5b) = CONST 
    0x1ee2: v1ee2(0xffffffff) = CONST 
    0x1ee7: v1ee7(0xc5b) = AND v1ee2(0xffffffff), v1edc(0xc5b)
    0x1ee8: v1ee8_0 = CALLPRIVATE v1ee7(0xc5b), v721, v1edb, v1e98(0x1ee9)

    Begin block 0x1ee9
    prev=[0x1e54], succ=[0x72f]
    =================================
    0x1eea: v1eea(0x6) = CONST 
    0x1eec: v1eec(0x0) = CONST 
    0x1eee: v1eee = CALLER 
    0x1eef: v1eef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f04: v1f04 = AND v1eef(0xffffffffffffffffffffffffffffffffffffffff), v1eee
    0x1f05: v1f05(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f1a: v1f1a = AND v1f05(0xffffffffffffffffffffffffffffffffffffffff), v1f04
    0x1f1c: MSTORE v1eec(0x0), v1f1a
    0x1f1d: v1f1d(0x20) = CONST 
    0x1f1f: v1f1f(0x20) = ADD v1f1d(0x20), v1eec(0x0)
    0x1f22: MSTORE v1f1f(0x20), v1eea(0x6)
    0x1f23: v1f23(0x20) = CONST 
    0x1f25: v1f25(0x40) = ADD v1f23(0x20), v1f1f(0x20)
    0x1f26: v1f26(0x0) = CONST 
    0x1f28: v1f28 = SHA3 v1f26(0x0), v1f25(0x40)
    0x1f2b: SSTORE v1f28, v1ee8_0
    0x1f2d: v1f2d = CALLER 
    0x1f2e: v1f2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f43: v1f43 = AND v1f2e(0xffffffffffffffffffffffffffffffffffffffff), v1f2d
    0x1f44: v1f44 = ADDRESS 
    0x1f45: v1f45(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f5a: v1f5a = AND v1f45(0xffffffffffffffffffffffffffffffffffffffff), v1f44
    0x1f5b: v1f5b(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1f7d: v1f7d(0x40) = CONST 
    0x1f7f: v1f7f = MLOAD v1f7d(0x40)
    0x1f83: MSTORE v1f7f, v721
    0x1f84: v1f84(0x20) = CONST 
    0x1f86: v1f86 = ADD v1f84(0x20), v1f7f
    0x1f8a: v1f8a(0x40) = CONST 
    0x1f8c: v1f8c = MLOAD v1f8a(0x40)
    0x1f8f: v1f8f = SUB v1f86, v1f8c
    0x1f91: LOG3 v1f8c, v1f8f, v1f5b(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1f5a, v1f43
    0x1f93: JUMP v71a(0x72f)

    Begin block 0x72f
    prev=[0x1ee9], succ=[]
    =================================
    0x730: STOP 

}

function removeSupport(address)() public {
    Begin block 0x731
    prev=[], succ=[0x738, 0x73c]
    =================================
    0x732: v732 = CALLVALUE 
    0x733: v733 = ISZERO v732
    0x734: v734(0x73c) = CONST 
    0x737: JUMPI v734(0x73c), v733

    Begin block 0x738
    prev=[0x731], succ=[]
    =================================
    0x738: v738(0x0) = CONST 
    0x73b: REVERT v738(0x0), v738(0x0)

    Begin block 0x73c
    prev=[0x731], succ=[0x1f94]
    =================================
    0x73d: v73d(0x768) = CONST 
    0x740: v740(0x4) = CONST 
    0x744: v744 = CALLDATALOAD v740(0x4)
    0x745: v745(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x75a: v75a = AND v745(0xffffffffffffffffffffffffffffffffffffffff), v744
    0x75c: v75c(0x20) = CONST 
    0x75e: v75e(0x24) = ADD v75c(0x20), v740(0x4)
    0x764: v764(0x1f94) = CONST 
    0x767: JUMP v764(0x1f94)

    Begin block 0x1f94
    prev=[0x73c], succ=[0x1fec, 0x1ff0]
    =================================
    0x1f95: v1f95(0x1) = CONST 
    0x1f97: v1f97(0x0) = CONST 
    0x1f9a: v1f9a = SLOAD v1f95(0x1)
    0x1f9c: v1f9c(0x100) = CONST 
    0x1f9f: v1f9f(0x1) = EXP v1f9c(0x100), v1f97(0x0)
    0x1fa1: v1fa1 = DIV v1f9a, v1f9f(0x1)
    0x1fa2: v1fa2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fb7: v1fb7 = AND v1fa2(0xffffffffffffffffffffffffffffffffffffffff), v1fa1
    0x1fb8: v1fb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fcd: v1fcd = AND v1fb8(0xffffffffffffffffffffffffffffffffffffffff), v1fb7
    0x1fce: v1fce = CALLER 
    0x1fcf: v1fcf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fe4: v1fe4 = AND v1fcf(0xffffffffffffffffffffffffffffffffffffffff), v1fce
    0x1fe5: v1fe5 = EQ v1fe4, v1fcd
    0x1fe6: v1fe6 = ISZERO v1fe5
    0x1fe7: v1fe7 = ISZERO v1fe6
    0x1fe8: v1fe8(0x1ff0) = CONST 
    0x1feb: JUMPI v1fe8(0x1ff0), v1fe7

    Begin block 0x1fec
    prev=[0x1f94], succ=[]
    =================================
    0x1fec: v1fec(0x0) = CONST 
    0x1fef: REVERT v1fec(0x0), v1fec(0x0)

    Begin block 0x1ff0
    prev=[0x1f94], succ=[0x2044, 0x2048]
    =================================
    0x1ff1: v1ff1(0x3) = CONST 
    0x1ff3: v1ff3(0x0) = CONST 
    0x1ff6: v1ff6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x200b: v200b = AND v1ff6(0xffffffffffffffffffffffffffffffffffffffff), v75a
    0x200c: v200c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2021: v2021 = AND v200c(0xffffffffffffffffffffffffffffffffffffffff), v200b
    0x2023: MSTORE v1ff3(0x0), v2021
    0x2024: v2024(0x20) = CONST 
    0x2026: v2026(0x20) = ADD v2024(0x20), v1ff3(0x0)
    0x2029: MSTORE v2026(0x20), v1ff1(0x3)
    0x202a: v202a(0x20) = CONST 
    0x202c: v202c(0x40) = ADD v202a(0x20), v2026(0x20)
    0x202d: v202d(0x0) = CONST 
    0x202f: v202f = SHA3 v202d(0x0), v202c(0x40)
    0x2030: v2030(0x0) = CONST 
    0x2033: v2033 = SLOAD v202f
    0x2035: v2035(0x100) = CONST 
    0x2038: v2038(0x1) = EXP v2035(0x100), v2030(0x0)
    0x203a: v203a = DIV v2033, v2038(0x1)
    0x203b: v203b(0xff) = CONST 
    0x203d: v203d = AND v203b(0xff), v203a
    0x203e: v203e = ISZERO v203d
    0x203f: v203f = ISZERO v203e
    0x2040: v2040(0x2048) = CONST 
    0x2043: JUMPI v2040(0x2048), v203f

    Begin block 0x2044
    prev=[0x1ff0], succ=[]
    =================================
    0x2044: v2044(0x0) = CONST 
    0x2047: REVERT v2044(0x0), v2044(0x0)

    Begin block 0x2048
    prev=[0x1ff0], succ=[0x768]
    =================================
    0x2049: v2049(0x0) = CONST 
    0x204b: v204b(0x3) = CONST 
    0x204d: v204d(0x0) = CONST 
    0x2050: v2050(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2065: v2065 = AND v2050(0xffffffffffffffffffffffffffffffffffffffff), v75a
    0x2066: v2066(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x207b: v207b = AND v2066(0xffffffffffffffffffffffffffffffffffffffff), v2065
    0x207d: MSTORE v204d(0x0), v207b
    0x207e: v207e(0x20) = CONST 
    0x2080: v2080(0x20) = ADD v207e(0x20), v204d(0x0)
    0x2083: MSTORE v2080(0x20), v204b(0x3)
    0x2084: v2084(0x20) = CONST 
    0x2086: v2086(0x40) = ADD v2084(0x20), v2080(0x20)
    0x2087: v2087(0x0) = CONST 
    0x2089: v2089 = SHA3 v2087(0x0), v2086(0x40)
    0x208a: v208a(0x0) = CONST 
    0x208c: v208c(0x100) = CONST 
    0x208f: v208f(0x1) = EXP v208c(0x100), v208a(0x0)
    0x2091: v2091 = SLOAD v2089
    0x2093: v2093(0xff) = CONST 
    0x2095: v2095(0xff) = MUL v2093(0xff), v208f(0x1)
    0x2096: v2096(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v2095(0xff)
    0x2097: v2097 = AND v2096(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v2091
    0x209a: v209a(0x1) = ISZERO v2049(0x0)
    0x209b: v209b(0x0) = ISZERO v209a(0x1)
    0x209c: v209c(0x0) = MUL v209b(0x0), v208f(0x1)
    0x209d: v209d = OR v209c(0x0), v2097
    0x209f: SSTORE v2089, v209d
    0x20a2: v20a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20b7: v20b7 = AND v20a2(0xffffffffffffffffffffffffffffffffffffffff), v75a
    0x20b8: v20b8(0x570468f0651f7f576cb27a02931736022a18f61f8df2a29566edfeef02da38af) = CONST 
    0x20d9: v20d9(0x40) = CONST 
    0x20db: v20db = MLOAD v20d9(0x40)
    0x20dc: v20dc(0x40) = CONST 
    0x20de: v20de = MLOAD v20dc(0x40)
    0x20e1: v20e1 = SUB v20db, v20de
    0x20e3: LOG2 v20de, v20e1, v20b8(0x570468f0651f7f576cb27a02931736022a18f61f8df2a29566edfeef02da38af), v20b7
    0x20e5: JUMP v73d(0x768)

    Begin block 0x768
    prev=[0x2048], succ=[]
    =================================
    0x769: STOP 

}

function withdrawEther(uint256)() public {
    Begin block 0x76a
    prev=[], succ=[0x771, 0x775]
    =================================
    0x76b: v76b = CALLVALUE 
    0x76c: v76c = ISZERO v76b
    0x76d: v76d(0x775) = CONST 
    0x770: JUMPI v76d(0x775), v76c

    Begin block 0x771
    prev=[0x76a], succ=[]
    =================================
    0x771: v771(0x0) = CONST 
    0x774: REVERT v771(0x0), v771(0x0)

    Begin block 0x775
    prev=[0x76a], succ=[0x78b]
    =================================
    0x776: v776(0x78b) = CONST 
    0x779: v779(0x4) = CONST 
    0x77d: v77d = CALLDATALOAD v779(0x4)
    0x77f: v77f(0x20) = CONST 
    0x781: v781(0x24) = ADD v77f(0x20), v779(0x4)
    0x787: v787(0x20e6) = CONST 
    0x78a: CALLPRIVATE v787(0x20e6), v77d, v776(0x78b)

    Begin block 0x78b
    prev=[0x775], succ=[]
    =================================
    0x78c: STOP 

}

function closeICO()() public {
    Begin block 0x78d
    prev=[], succ=[0x794, 0x798]
    =================================
    0x78e: v78e = CALLVALUE 
    0x78f: v78f = ISZERO v78e
    0x790: v790(0x798) = CONST 
    0x793: JUMPI v790(0x798), v78f

    Begin block 0x794
    prev=[0x78d], succ=[]
    =================================
    0x794: v794(0x0) = CONST 
    0x797: REVERT v794(0x0), v794(0x0)

    Begin block 0x798
    prev=[0x78d], succ=[0x21cd]
    =================================
    0x799: v799(0x7a0) = CONST 
    0x79c: v79c(0x21cd) = CONST 
    0x79f: JUMP v79c(0x21cd)

    Begin block 0x21cd
    prev=[0x798], succ=[0x2225, 0x2229]
    =================================
    0x21ce: v21ce(0x1) = CONST 
    0x21d0: v21d0(0x0) = CONST 
    0x21d3: v21d3 = SLOAD v21ce(0x1)
    0x21d5: v21d5(0x100) = CONST 
    0x21d8: v21d8(0x1) = EXP v21d5(0x100), v21d0(0x0)
    0x21da: v21da = DIV v21d3, v21d8(0x1)
    0x21db: v21db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21f0: v21f0 = AND v21db(0xffffffffffffffffffffffffffffffffffffffff), v21da
    0x21f1: v21f1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2206: v2206 = AND v21f1(0xffffffffffffffffffffffffffffffffffffffff), v21f0
    0x2207: v2207 = CALLER 
    0x2208: v2208(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x221d: v221d = AND v2208(0xffffffffffffffffffffffffffffffffffffffff), v2207
    0x221e: v221e = EQ v221d, v2206
    0x221f: v221f = ISZERO v221e
    0x2220: v2220 = ISZERO v221f
    0x2221: v2221(0x2229) = CONST 
    0x2224: JUMPI v2221(0x2229), v2220

    Begin block 0x2225
    prev=[0x21cd], succ=[]
    =================================
    0x2225: v2225(0x0) = CONST 
    0x2228: REVERT v2225(0x0), v2225(0x0)

    Begin block 0x2229
    prev=[0x21cd], succ=[0x2235, 0x2236]
    =================================
    0x222a: v222a(0x1) = CONST 
    0x222c: v222c(0x3) = CONST 
    0x222f: v222f(0x0) = GT v222a(0x1), v222c(0x3)
    0x2230: v2230(0x1) = ISZERO v222f(0x0)
    0x2231: v2231(0x2236) = CONST 
    0x2234: JUMPI v2231(0x2236), v2230(0x1)

    Begin block 0x2235
    prev=[0x2229], succ=[]
    =================================
    0x2235: THROW 

    Begin block 0x2236
    prev=[0x2229], succ=[0x2250, 0x2251]
    =================================
    0x2237: v2237(0x7) = CONST 
    0x2239: v2239(0x0) = CONST 
    0x223c: v223c = SLOAD v2237(0x7)
    0x223e: v223e(0x100) = CONST 
    0x2241: v2241(0x1) = EXP v223e(0x100), v2239(0x0)
    0x2243: v2243 = DIV v223c, v2241(0x1)
    0x2244: v2244(0xff) = CONST 
    0x2246: v2246 = AND v2244(0xff), v2243
    0x2247: v2247(0x3) = CONST 
    0x224a: v224a = GT v2246, v2247(0x3)
    0x224b: v224b = ISZERO v224a
    0x224c: v224c(0x2251) = CONST 
    0x224f: JUMPI v224c(0x2251), v224b

    Begin block 0x2250
    prev=[0x2236], succ=[]
    =================================
    0x2250: THROW 

    Begin block 0x2251
    prev=[0x2236], succ=[0x2259, 0x225d]
    =================================
    0x2252: v2252 = EQ v2246, v222a(0x1)
    0x2253: v2253 = ISZERO v2252
    0x2254: v2254 = ISZERO v2253
    0x2255: v2255(0x225d) = CONST 
    0x2258: JUMPI v2255(0x225d), v2254

    Begin block 0x2259
    prev=[0x2251], succ=[]
    =================================
    0x2259: v2259(0x0) = CONST 
    0x225c: REVERT v2259(0x0), v2259(0x0)

    Begin block 0x225d
    prev=[0x2251], succ=[0x227b, 0x227c]
    =================================
    0x225e: v225e(0x2) = CONST 
    0x2260: v2260(0x7) = CONST 
    0x2262: v2262(0x0) = CONST 
    0x2264: v2264(0x100) = CONST 
    0x2267: v2267(0x1) = EXP v2264(0x100), v2262(0x0)
    0x2269: v2269 = SLOAD v2260(0x7)
    0x226b: v226b(0xff) = CONST 
    0x226d: v226d(0xff) = MUL v226b(0xff), v2267(0x1)
    0x226e: v226e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v226d(0xff)
    0x226f: v226f = AND v226e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v2269
    0x2272: v2272(0x3) = CONST 
    0x2275: v2275(0x0) = GT v225e(0x2), v2272(0x3)
    0x2276: v2276(0x1) = ISZERO v2275(0x0)
    0x2277: v2277(0x227c) = CONST 
    0x227a: JUMPI v2277(0x227c), v2276(0x1)

    Begin block 0x227b
    prev=[0x225d], succ=[]
    =================================
    0x227b: THROW 

    Begin block 0x227c
    prev=[0x225d], succ=[0x22c1, 0x22c2]
    =================================
    0x227d: v227d = MUL v225e(0x2), v2267(0x1)
    0x227e: v227e = OR v227d, v226f
    0x2280: SSTORE v2260(0x7), v227e
    0x2282: v2282(0xc9393c620dc0ed7b95591e2354866fb78b5ebff006e01bdd4cbcfb9f6024b483) = CONST 
    0x22a3: v22a3(0x7) = CONST 
    0x22a5: v22a5(0x0) = CONST 
    0x22a8: v22a8 = SLOAD v22a3(0x7)
    0x22aa: v22aa(0x100) = CONST 
    0x22ad: v22ad(0x1) = EXP v22aa(0x100), v22a5(0x0)
    0x22af: v22af = DIV v22a8, v22ad(0x1)
    0x22b0: v22b0(0xff) = CONST 
    0x22b2: v22b2 = AND v22b0(0xff), v22af
    0x22b3: v22b3(0x40) = CONST 
    0x22b5: v22b5 = MLOAD v22b3(0x40)
    0x22b8: v22b8(0x3) = CONST 
    0x22bb: v22bb = GT v22b2, v22b8(0x3)
    0x22bc: v22bc = ISZERO v22bb
    0x22bd: v22bd(0x22c2) = CONST 
    0x22c0: JUMPI v22bd(0x22c2), v22bc

    Begin block 0x22c1
    prev=[0x227c], succ=[]
    =================================
    0x22c1: THROW 

    Begin block 0x22c2
    prev=[0x227c], succ=[0x7a0]
    =================================
    0x22c3: v22c3(0xff) = CONST 
    0x22c5: v22c5 = AND v22c3(0xff), v22b2
    0x22c7: MSTORE v22b5, v22c5
    0x22c8: v22c8(0x20) = CONST 
    0x22ca: v22ca = ADD v22c8(0x20), v22b5
    0x22ce: v22ce(0x40) = CONST 
    0x22d0: v22d0 = MLOAD v22ce(0x40)
    0x22d3: v22d3 = SUB v22ca, v22d0
    0x22d5: LOG1 v22d0, v22d3, v2282(0xc9393c620dc0ed7b95591e2354866fb78b5ebff006e01bdd4cbcfb9f6024b483)
    0x22d6: JUMP v799(0x7a0)

    Begin block 0x7a0
    prev=[0x22c2], succ=[]
    =================================
    0x7a1: STOP 

}

function refundTokens(address,uint256)() public {
    Begin block 0x7a2
    prev=[], succ=[0x7a9, 0x7ad]
    =================================
    0x7a3: v7a3 = CALLVALUE 
    0x7a4: v7a4 = ISZERO v7a3
    0x7a5: v7a5(0x7ad) = CONST 
    0x7a8: JUMPI v7a5(0x7ad), v7a4

    Begin block 0x7a9
    prev=[0x7a2], succ=[]
    =================================
    0x7a9: v7a9(0x0) = CONST 
    0x7ac: REVERT v7a9(0x0), v7a9(0x0)

    Begin block 0x7ad
    prev=[0x7a2], succ=[0x22d7]
    =================================
    0x7ae: v7ae(0x7e2) = CONST 
    0x7b1: v7b1(0x4) = CONST 
    0x7b5: v7b5 = CALLDATALOAD v7b1(0x4)
    0x7b6: v7b6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7cb: v7cb = AND v7b6(0xffffffffffffffffffffffffffffffffffffffff), v7b5
    0x7cd: v7cd(0x20) = CONST 
    0x7cf: v7cf(0x24) = ADD v7cd(0x20), v7b1(0x4)
    0x7d4: v7d4 = CALLDATALOAD v7cf(0x24)
    0x7d6: v7d6(0x20) = CONST 
    0x7d8: v7d8(0x44) = ADD v7d6(0x20), v7cf(0x24)
    0x7de: v7de(0x22d7) = CONST 
    0x7e1: JUMP v7de(0x22d7)

    Begin block 0x22d7
    prev=[0x7ad], succ=[0x232f, 0x2333]
    =================================
    0x22d8: v22d8(0x1) = CONST 
    0x22da: v22da(0x0) = CONST 
    0x22dd: v22dd = SLOAD v22d8(0x1)
    0x22df: v22df(0x100) = CONST 
    0x22e2: v22e2(0x1) = EXP v22df(0x100), v22da(0x0)
    0x22e4: v22e4 = DIV v22dd, v22e2(0x1)
    0x22e5: v22e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22fa: v22fa = AND v22e5(0xffffffffffffffffffffffffffffffffffffffff), v22e4
    0x22fb: v22fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2310: v2310 = AND v22fb(0xffffffffffffffffffffffffffffffffffffffff), v22fa
    0x2311: v2311 = CALLER 
    0x2312: v2312(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2327: v2327 = AND v2312(0xffffffffffffffffffffffffffffffffffffffff), v2311
    0x2328: v2328 = EQ v2327, v2310
    0x2329: v2329 = ISZERO v2328
    0x232a: v232a = ISZERO v2329
    0x232b: v232b(0x2333) = CONST 
    0x232e: JUMPI v232b(0x2333), v232a

    Begin block 0x232f
    prev=[0x22d7], succ=[]
    =================================
    0x232f: v232f(0x0) = CONST 
    0x2332: REVERT v232f(0x0), v232f(0x0)

    Begin block 0x2333
    prev=[0x22d7], succ=[0x233f, 0x2340]
    =================================
    0x2334: v2334(0x1) = CONST 
    0x2336: v2336(0x3) = CONST 
    0x2339: v2339(0x0) = GT v2334(0x1), v2336(0x3)
    0x233a: v233a(0x1) = ISZERO v2339(0x0)
    0x233b: v233b(0x2340) = CONST 
    0x233e: JUMPI v233b(0x2340), v233a(0x1)

    Begin block 0x233f
    prev=[0x2333], succ=[]
    =================================
    0x233f: THROW 

    Begin block 0x2340
    prev=[0x2333], succ=[0x235a, 0x235b]
    =================================
    0x2341: v2341(0x7) = CONST 
    0x2343: v2343(0x0) = CONST 
    0x2346: v2346 = SLOAD v2341(0x7)
    0x2348: v2348(0x100) = CONST 
    0x234b: v234b(0x1) = EXP v2348(0x100), v2343(0x0)
    0x234d: v234d = DIV v2346, v234b(0x1)
    0x234e: v234e(0xff) = CONST 
    0x2350: v2350 = AND v234e(0xff), v234d
    0x2351: v2351(0x3) = CONST 
    0x2354: v2354 = GT v2350, v2351(0x3)
    0x2355: v2355 = ISZERO v2354
    0x2356: v2356(0x235b) = CONST 
    0x2359: JUMPI v2356(0x235b), v2355

    Begin block 0x235a
    prev=[0x2340], succ=[]
    =================================
    0x235a: THROW 

    Begin block 0x235b
    prev=[0x2340], succ=[0x2363, 0x2367]
    =================================
    0x235c: v235c = EQ v2350, v2334(0x1)
    0x235d: v235d = ISZERO v235c
    0x235e: v235e = ISZERO v235d
    0x235f: v235f(0x2367) = CONST 
    0x2362: JUMPI v235f(0x2367), v235e

    Begin block 0x2363
    prev=[0x235b], succ=[]
    =================================
    0x2363: v2363(0x0) = CONST 
    0x2366: REVERT v2363(0x0), v2363(0x0)

    Begin block 0x2367
    prev=[0x235b], succ=[0x23b1, 0x23b5]
    =================================
    0x2369: v2369(0x6) = CONST 
    0x236b: v236b(0x0) = CONST 
    0x236e: v236e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2383: v2383 = AND v236e(0xffffffffffffffffffffffffffffffffffffffff), v7cb
    0x2384: v2384(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2399: v2399 = AND v2384(0xffffffffffffffffffffffffffffffffffffffff), v2383
    0x239b: MSTORE v236b(0x0), v2399
    0x239c: v239c(0x20) = CONST 
    0x239e: v239e(0x20) = ADD v239c(0x20), v236b(0x0)
    0x23a1: MSTORE v239e(0x20), v2369(0x6)
    0x23a2: v23a2(0x20) = CONST 
    0x23a4: v23a4(0x40) = ADD v23a2(0x20), v239e(0x20)
    0x23a5: v23a5(0x0) = CONST 
    0x23a7: v23a7 = SHA3 v23a5(0x0), v23a4(0x40)
    0x23a8: v23a8 = SLOAD v23a7
    0x23a9: v23a9 = LT v23a8, v7d4
    0x23aa: v23aa = ISZERO v23a9
    0x23ab: v23ab = ISZERO v23aa
    0x23ac: v23ac = ISZERO v23ab
    0x23ad: v23ad(0x23b5) = CONST 
    0x23b0: JUMPI v23ad(0x23b5), v23ac

    Begin block 0x23b1
    prev=[0x2367], succ=[]
    =================================
    0x23b1: v23b1(0x0) = CONST 
    0x23b4: REVERT v23b1(0x0), v23b1(0x0)

    Begin block 0x23b5
    prev=[0x2367], succ=[0x2407]
    =================================
    0x23b6: v23b6(0x2407) = CONST 
    0x23ba: v23ba(0x6) = CONST 
    0x23bc: v23bc(0x0) = CONST 
    0x23bf: v23bf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23d4: v23d4 = AND v23bf(0xffffffffffffffffffffffffffffffffffffffff), v7cb
    0x23d5: v23d5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x23ea: v23ea = AND v23d5(0xffffffffffffffffffffffffffffffffffffffff), v23d4
    0x23ec: MSTORE v23bc(0x0), v23ea
    0x23ed: v23ed(0x20) = CONST 
    0x23ef: v23ef(0x20) = ADD v23ed(0x20), v23bc(0x0)
    0x23f2: MSTORE v23ef(0x20), v23ba(0x6)
    0x23f3: v23f3(0x20) = CONST 
    0x23f5: v23f5(0x40) = ADD v23f3(0x20), v23ef(0x20)
    0x23f6: v23f6(0x0) = CONST 
    0x23f8: v23f8 = SHA3 v23f6(0x0), v23f5(0x40)
    0x23f9: v23f9 = SLOAD v23f8
    0x23fa: v23fa(0xc42) = CONST 
    0x2400: v2400(0xffffffff) = CONST 
    0x2405: v2405(0xc42) = AND v2400(0xffffffff), v23fa(0xc42)
    0x2406: v2406_0 = CALLPRIVATE v2405(0xc42), v7d4, v23f9, v23b6(0x2407)

    Begin block 0x2407
    prev=[0x23b5], succ=[0x249c]
    =================================
    0x2408: v2408(0x6) = CONST 
    0x240a: v240a(0x0) = CONST 
    0x240d: v240d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2422: v2422 = AND v240d(0xffffffffffffffffffffffffffffffffffffffff), v7cb
    0x2423: v2423(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2438: v2438 = AND v2423(0xffffffffffffffffffffffffffffffffffffffff), v2422
    0x243a: MSTORE v240a(0x0), v2438
    0x243b: v243b(0x20) = CONST 
    0x243d: v243d(0x20) = ADD v243b(0x20), v240a(0x0)
    0x2440: MSTORE v243d(0x20), v2408(0x6)
    0x2441: v2441(0x20) = CONST 
    0x2443: v2443(0x40) = ADD v2441(0x20), v243d(0x20)
    0x2444: v2444(0x0) = CONST 
    0x2446: v2446 = SHA3 v2444(0x0), v2443(0x40)
    0x2449: SSTORE v2446, v2406_0
    0x244b: v244b(0x249c) = CONST 
    0x244f: v244f(0x6) = CONST 
    0x2451: v2451(0x0) = CONST 
    0x2453: v2453 = ADDRESS 
    0x2454: v2454(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2469: v2469 = AND v2454(0xffffffffffffffffffffffffffffffffffffffff), v2453
    0x246a: v246a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x247f: v247f = AND v246a(0xffffffffffffffffffffffffffffffffffffffff), v2469
    0x2481: MSTORE v2451(0x0), v247f
    0x2482: v2482(0x20) = CONST 
    0x2484: v2484(0x20) = ADD v2482(0x20), v2451(0x0)
    0x2487: MSTORE v2484(0x20), v244f(0x6)
    0x2488: v2488(0x20) = CONST 
    0x248a: v248a(0x40) = ADD v2488(0x20), v2484(0x20)
    0x248b: v248b(0x0) = CONST 
    0x248d: v248d = SHA3 v248b(0x0), v248a(0x40)
    0x248e: v248e = SLOAD v248d
    0x248f: v248f(0xc5b) = CONST 
    0x2495: v2495(0xffffffff) = CONST 
    0x249a: v249a(0xc5b) = AND v2495(0xffffffff), v248f(0xc5b)
    0x249b: v249b_0 = CALLPRIVATE v249a(0xc5b), v7d4, v248e, v244b(0x249c)

    Begin block 0x249c
    prev=[0x2407], succ=[0x7e2]
    =================================
    0x249d: v249d(0x6) = CONST 
    0x249f: v249f(0x0) = CONST 
    0x24a1: v24a1 = ADDRESS 
    0x24a2: v24a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24b7: v24b7 = AND v24a2(0xffffffffffffffffffffffffffffffffffffffff), v24a1
    0x24b8: v24b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24cd: v24cd = AND v24b8(0xffffffffffffffffffffffffffffffffffffffff), v24b7
    0x24cf: MSTORE v249f(0x0), v24cd
    0x24d0: v24d0(0x20) = CONST 
    0x24d2: v24d2(0x20) = ADD v24d0(0x20), v249f(0x0)
    0x24d5: MSTORE v24d2(0x20), v249d(0x6)
    0x24d6: v24d6(0x20) = CONST 
    0x24d8: v24d8(0x40) = ADD v24d6(0x20), v24d2(0x20)
    0x24d9: v24d9(0x0) = CONST 
    0x24db: v24db = SHA3 v24d9(0x0), v24d8(0x40)
    0x24de: SSTORE v24db, v249b_0
    0x24e0: v24e0 = ADDRESS 
    0x24e1: v24e1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24f6: v24f6 = AND v24e1(0xffffffffffffffffffffffffffffffffffffffff), v24e0
    0x24f8: v24f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x250d: v250d = AND v24f8(0xffffffffffffffffffffffffffffffffffffffff), v7cb
    0x250e: v250e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x2530: v2530(0x40) = CONST 
    0x2532: v2532 = MLOAD v2530(0x40)
    0x2536: MSTORE v2532, v7d4
    0x2537: v2537(0x20) = CONST 
    0x2539: v2539 = ADD v2537(0x20), v2532
    0x253d: v253d(0x40) = CONST 
    0x253f: v253f = MLOAD v253d(0x40)
    0x2542: v2542 = SUB v2539, v253f
    0x2544: LOG3 v253f, v2542, v250e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v250d, v24f6
    0x2547: JUMP v7ae(0x7e2)

    Begin block 0x7e2
    prev=[0x249c], succ=[]
    =================================
    0x7e3: STOP 

}

function balanceOf(address)() public {
    Begin block 0x7e4
    prev=[], succ=[0x7eb, 0x7ef]
    =================================
    0x7e5: v7e5 = CALLVALUE 
    0x7e6: v7e6 = ISZERO v7e5
    0x7e7: v7e7(0x7ef) = CONST 
    0x7ea: JUMPI v7e7(0x7ef), v7e6

    Begin block 0x7eb
    prev=[0x7e4], succ=[]
    =================================
    0x7eb: v7eb(0x0) = CONST 
    0x7ee: REVERT v7eb(0x0), v7eb(0x0)

    Begin block 0x7ef
    prev=[0x7e4], succ=[0x2548]
    =================================
    0x7f0: v7f0(0x81b) = CONST 
    0x7f3: v7f3(0x4) = CONST 
    0x7f7: v7f7 = CALLDATALOAD v7f3(0x4)
    0x7f8: v7f8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x80d: v80d = AND v7f8(0xffffffffffffffffffffffffffffffffffffffff), v7f7
    0x80f: v80f(0x20) = CONST 
    0x811: v811(0x24) = ADD v80f(0x20), v7f3(0x4)
    0x817: v817(0x2548) = CONST 
    0x81a: JUMP v817(0x2548)

    Begin block 0x2548
    prev=[0x7ef], succ=[0x81b]
    =================================
    0x2549: v2549(0x0) = CONST 
    0x254b: v254b(0x6) = CONST 
    0x254d: v254d(0x0) = CONST 
    0x2550: v2550(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2565: v2565 = AND v2550(0xffffffffffffffffffffffffffffffffffffffff), v80d
    0x2566: v2566(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x257b: v257b = AND v2566(0xffffffffffffffffffffffffffffffffffffffff), v2565
    0x257d: MSTORE v254d(0x0), v257b
    0x257e: v257e(0x20) = CONST 
    0x2580: v2580(0x20) = ADD v257e(0x20), v254d(0x0)
    0x2583: MSTORE v2580(0x20), v254b(0x6)
    0x2584: v2584(0x20) = CONST 
    0x2586: v2586(0x40) = ADD v2584(0x20), v2580(0x20)
    0x2587: v2587(0x0) = CONST 
    0x2589: v2589 = SHA3 v2587(0x0), v2586(0x40)
    0x258a: v258a = SLOAD v2589
    0x2590: JUMP v7f0(0x81b)

    Begin block 0x81b
    prev=[0x2548], succ=[]
    =================================
    0x81c: v81c(0x40) = CONST 
    0x81e: v81e = MLOAD v81c(0x40)
    0x822: MSTORE v81e, v258a
    0x823: v823(0x20) = CONST 
    0x825: v825 = ADD v823(0x20), v81e
    0x829: v829(0x40) = CONST 
    0x82b: v82b = MLOAD v829(0x40)
    0x82e: v82e = SUB v825, v82b
    0x830: RETURN v82b, v82e

}

function setMigrationAgent(address)() public {
    Begin block 0x831
    prev=[], succ=[0x838, 0x83c]
    =================================
    0x832: v832 = CALLVALUE 
    0x833: v833 = ISZERO v832
    0x834: v834(0x83c) = CONST 
    0x837: JUMPI v834(0x83c), v833

    Begin block 0x838
    prev=[0x831], succ=[]
    =================================
    0x838: v838(0x0) = CONST 
    0x83b: REVERT v838(0x0), v838(0x0)

    Begin block 0x83c
    prev=[0x831], succ=[0x2591]
    =================================
    0x83d: v83d(0x868) = CONST 
    0x840: v840(0x4) = CONST 
    0x844: v844 = CALLDATALOAD v840(0x4)
    0x845: v845(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x85a: v85a = AND v845(0xffffffffffffffffffffffffffffffffffffffff), v844
    0x85c: v85c(0x20) = CONST 
    0x85e: v85e(0x24) = ADD v85c(0x20), v840(0x4)
    0x864: v864(0x2591) = CONST 
    0x867: JUMP v864(0x2591)

    Begin block 0x2591
    prev=[0x83c], succ=[0x25e9, 0x25ed]
    =================================
    0x2592: v2592(0x1) = CONST 
    0x2594: v2594(0x0) = CONST 
    0x2597: v2597 = SLOAD v2592(0x1)
    0x2599: v2599(0x100) = CONST 
    0x259c: v259c(0x1) = EXP v2599(0x100), v2594(0x0)
    0x259e: v259e = DIV v2597, v259c(0x1)
    0x259f: v259f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25b4: v25b4 = AND v259f(0xffffffffffffffffffffffffffffffffffffffff), v259e
    0x25b5: v25b5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25ca: v25ca = AND v25b5(0xffffffffffffffffffffffffffffffffffffffff), v25b4
    0x25cb: v25cb = CALLER 
    0x25cc: v25cc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25e1: v25e1 = AND v25cc(0xffffffffffffffffffffffffffffffffffffffff), v25cb
    0x25e2: v25e2 = EQ v25e1, v25ca
    0x25e3: v25e3 = ISZERO v25e2
    0x25e4: v25e4 = ISZERO v25e3
    0x25e5: v25e5(0x25ed) = CONST 
    0x25e8: JUMPI v25e5(0x25ed), v25e4

    Begin block 0x25e9
    prev=[0x2591], succ=[]
    =================================
    0x25e9: v25e9(0x0) = CONST 
    0x25ec: REVERT v25e9(0x0), v25e9(0x0)

    Begin block 0x25ed
    prev=[0x2591], succ=[0x25f9, 0x25fa]
    =================================
    0x25ee: v25ee(0x2) = CONST 
    0x25f0: v25f0(0x3) = CONST 
    0x25f3: v25f3(0x0) = GT v25ee(0x2), v25f0(0x3)
    0x25f4: v25f4(0x1) = ISZERO v25f3(0x0)
    0x25f5: v25f5(0x25fa) = CONST 
    0x25f8: JUMPI v25f5(0x25fa), v25f4(0x1)

    Begin block 0x25f9
    prev=[0x25ed], succ=[]
    =================================
    0x25f9: THROW 

    Begin block 0x25fa
    prev=[0x25ed], succ=[0x2614, 0x2615]
    =================================
    0x25fb: v25fb(0x7) = CONST 
    0x25fd: v25fd(0x0) = CONST 
    0x2600: v2600 = SLOAD v25fb(0x7)
    0x2602: v2602(0x100) = CONST 
    0x2605: v2605(0x1) = EXP v2602(0x100), v25fd(0x0)
    0x2607: v2607 = DIV v2600, v2605(0x1)
    0x2608: v2608(0xff) = CONST 
    0x260a: v260a = AND v2608(0xff), v2607
    0x260b: v260b(0x3) = CONST 
    0x260e: v260e = GT v260a, v260b(0x3)
    0x260f: v260f = ISZERO v260e
    0x2610: v2610(0x2615) = CONST 
    0x2613: JUMPI v2610(0x2615), v260f

    Begin block 0x2614
    prev=[0x25fa], succ=[]
    =================================
    0x2614: THROW 

    Begin block 0x2615
    prev=[0x25fa], succ=[0x261d, 0x2621]
    =================================
    0x2616: v2616 = EQ v260a, v25ee(0x2)
    0x2617: v2617 = ISZERO v2616
    0x2618: v2618 = ISZERO v2617
    0x2619: v2619(0x2621) = CONST 
    0x261c: JUMPI v2619(0x2621), v2618

    Begin block 0x261d
    prev=[0x2615], succ=[]
    =================================
    0x261d: v261d(0x0) = CONST 
    0x2620: REVERT v261d(0x0), v261d(0x0)

    Begin block 0x2621
    prev=[0x2615], succ=[0x868]
    =================================
    0x2623: v2623(0x5) = CONST 
    0x2625: v2625(0x0) = CONST 
    0x2627: v2627(0x100) = CONST 
    0x262a: v262a(0x1) = EXP v2627(0x100), v2625(0x0)
    0x262c: v262c = SLOAD v2623(0x5)
    0x262e: v262e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2643: v2643(0xffffffffffffffffffffffffffffffffffffffff) = MUL v262e(0xffffffffffffffffffffffffffffffffffffffff), v262a(0x1)
    0x2644: v2644(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v2643(0xffffffffffffffffffffffffffffffffffffffff)
    0x2645: v2645 = AND v2644(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v262c
    0x2648: v2648(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x265d: v265d = AND v2648(0xffffffffffffffffffffffffffffffffffffffff), v85a
    0x265e: v265e = MUL v265d, v262a(0x1)
    0x265f: v265f = OR v265e, v2645
    0x2661: SSTORE v2623(0x5), v265f
    0x2664: JUMP v83d(0x868)

    Begin block 0x868
    prev=[0x2621], succ=[]
    =================================
    0x869: STOP 

}

function acceptOwnership()() public {
    Begin block 0x86a
    prev=[], succ=[0x871, 0x875]
    =================================
    0x86b: v86b = CALLVALUE 
    0x86c: v86c = ISZERO v86b
    0x86d: v86d(0x875) = CONST 
    0x870: JUMPI v86d(0x875), v86c

    Begin block 0x871
    prev=[0x86a], succ=[]
    =================================
    0x871: v871(0x0) = CONST 
    0x874: REVERT v871(0x0), v871(0x0)

    Begin block 0x875
    prev=[0x86a], succ=[0x2665]
    =================================
    0x876: v876(0x87d) = CONST 
    0x879: v879(0x2665) = CONST 
    0x87c: JUMP v879(0x2665)

    Begin block 0x2665
    prev=[0x875], succ=[0x26bd, 0x26c1]
    =================================
    0x2666: v2666(0x2) = CONST 
    0x2668: v2668(0x0) = CONST 
    0x266b: v266b = SLOAD v2666(0x2)
    0x266d: v266d(0x100) = CONST 
    0x2670: v2670(0x1) = EXP v266d(0x100), v2668(0x0)
    0x2672: v2672 = DIV v266b, v2670(0x1)
    0x2673: v2673(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2688: v2688 = AND v2673(0xffffffffffffffffffffffffffffffffffffffff), v2672
    0x2689: v2689(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x269e: v269e = AND v2689(0xffffffffffffffffffffffffffffffffffffffff), v2688
    0x269f: v269f = CALLER 
    0x26a0: v26a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26b5: v26b5 = AND v26a0(0xffffffffffffffffffffffffffffffffffffffff), v269f
    0x26b6: v26b6 = EQ v26b5, v269e
    0x26b7: v26b7 = ISZERO v26b6
    0x26b8: v26b8 = ISZERO v26b7
    0x26b9: v26b9(0x26c1) = CONST 
    0x26bc: JUMPI v26b9(0x26c1), v26b8

    Begin block 0x26bd
    prev=[0x2665], succ=[]
    =================================
    0x26bd: v26bd(0x0) = CONST 
    0x26c0: REVERT v26bd(0x0), v26bd(0x0)

    Begin block 0x26c1
    prev=[0x2665], succ=[0x87d]
    =================================
    0x26c2: v26c2(0x2) = CONST 
    0x26c4: v26c4(0x0) = CONST 
    0x26c7: v26c7 = SLOAD v26c2(0x2)
    0x26c9: v26c9(0x100) = CONST 
    0x26cc: v26cc(0x1) = EXP v26c9(0x100), v26c4(0x0)
    0x26ce: v26ce = DIV v26c7, v26cc(0x1)
    0x26cf: v26cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26e4: v26e4 = AND v26cf(0xffffffffffffffffffffffffffffffffffffffff), v26ce
    0x26e5: v26e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26fa: v26fa = AND v26e5(0xffffffffffffffffffffffffffffffffffffffff), v26e4
    0x26fb: v26fb(0x1) = CONST 
    0x26fd: v26fd(0x0) = CONST 
    0x2700: v2700 = SLOAD v26fb(0x1)
    0x2702: v2702(0x100) = CONST 
    0x2705: v2705(0x1) = EXP v2702(0x100), v26fd(0x0)
    0x2707: v2707 = DIV v2700, v2705(0x1)
    0x2708: v2708(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x271d: v271d = AND v2708(0xffffffffffffffffffffffffffffffffffffffff), v2707
    0x271e: v271e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2733: v2733 = AND v271e(0xffffffffffffffffffffffffffffffffffffffff), v271d
    0x2734: v2734(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x2755: v2755(0x40) = CONST 
    0x2757: v2757 = MLOAD v2755(0x40)
    0x2758: v2758(0x40) = CONST 
    0x275a: v275a = MLOAD v2758(0x40)
    0x275d: v275d = SUB v2757, v275a
    0x275f: LOG3 v275a, v275d, v2734(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v2733, v26fa
    0x2760: v2760(0x2) = CONST 
    0x2762: v2762(0x0) = CONST 
    0x2765: v2765 = SLOAD v2760(0x2)
    0x2767: v2767(0x100) = CONST 
    0x276a: v276a(0x1) = EXP v2767(0x100), v2762(0x0)
    0x276c: v276c = DIV v2765, v276a(0x1)
    0x276d: v276d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2782: v2782 = AND v276d(0xffffffffffffffffffffffffffffffffffffffff), v276c
    0x2783: v2783(0x1) = CONST 
    0x2785: v2785(0x0) = CONST 
    0x2787: v2787(0x100) = CONST 
    0x278a: v278a(0x1) = EXP v2787(0x100), v2785(0x0)
    0x278c: v278c = SLOAD v2783(0x1)
    0x278e: v278e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27a3: v27a3(0xffffffffffffffffffffffffffffffffffffffff) = MUL v278e(0xffffffffffffffffffffffffffffffffffffffff), v278a(0x1)
    0x27a4: v27a4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v27a3(0xffffffffffffffffffffffffffffffffffffffff)
    0x27a5: v27a5 = AND v27a4(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v278c
    0x27a8: v27a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27bd: v27bd = AND v27a8(0xffffffffffffffffffffffffffffffffffffffff), v2782
    0x27be: v27be = MUL v27bd, v278a(0x1)
    0x27bf: v27bf = OR v27be, v27a5
    0x27c1: SSTORE v2783(0x1), v27bf
    0x27c3: v27c3(0x0) = CONST 
    0x27c5: v27c5(0x2) = CONST 
    0x27c7: v27c7(0x0) = CONST 
    0x27c9: v27c9(0x100) = CONST 
    0x27cc: v27cc(0x1) = EXP v27c9(0x100), v27c7(0x0)
    0x27ce: v27ce = SLOAD v27c5(0x2)
    0x27d0: v27d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27e5: v27e5(0xffffffffffffffffffffffffffffffffffffffff) = MUL v27d0(0xffffffffffffffffffffffffffffffffffffffff), v27cc(0x1)
    0x27e6: v27e6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v27e5(0xffffffffffffffffffffffffffffffffffffffff)
    0x27e7: v27e7 = AND v27e6(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v27ce
    0x27ea: v27ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27ff: v27ff(0x0) = AND v27ea(0xffffffffffffffffffffffffffffffffffffffff), v27c3(0x0)
    0x2800: v2800(0x0) = MUL v27ff(0x0), v27cc(0x1)
    0x2801: v2801 = OR v2800(0x0), v27e7
    0x2803: SSTORE v27c5(0x2), v2801
    0x2805: JUMP v876(0x87d)

    Begin block 0x87d
    prev=[0x26c1], succ=[]
    =================================
    0x87e: STOP 

}

function supportAccounts(address)() public {
    Begin block 0x87f
    prev=[], succ=[0x886, 0x88a]
    =================================
    0x880: v880 = CALLVALUE 
    0x881: v881 = ISZERO v880
    0x882: v882(0x88a) = CONST 
    0x885: JUMPI v882(0x88a), v881

    Begin block 0x886
    prev=[0x87f], succ=[]
    =================================
    0x886: v886(0x0) = CONST 
    0x889: REVERT v886(0x0), v886(0x0)

    Begin block 0x88a
    prev=[0x87f], succ=[0x2806]
    =================================
    0x88b: v88b(0x8b6) = CONST 
    0x88e: v88e(0x4) = CONST 
    0x892: v892 = CALLDATALOAD v88e(0x4)
    0x893: v893(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8a8: v8a8 = AND v893(0xffffffffffffffffffffffffffffffffffffffff), v892
    0x8aa: v8aa(0x20) = CONST 
    0x8ac: v8ac(0x24) = ADD v8aa(0x20), v88e(0x4)
    0x8b2: v8b2(0x2806) = CONST 
    0x8b5: JUMP v8b2(0x2806)

    Begin block 0x2806
    prev=[0x88a], succ=[0x8b6]
    =================================
    0x2807: v2807(0x3) = CONST 
    0x2809: v2809(0x20) = CONST 
    0x280b: MSTORE v2809(0x20), v2807(0x3)
    0x280d: v280d(0x0) = CONST 
    0x280f: MSTORE v280d(0x0), v8a8
    0x2810: v2810(0x40) = CONST 
    0x2812: v2812(0x0) = CONST 
    0x2814: v2814 = SHA3 v2812(0x0), v2810(0x40)
    0x2815: v2815(0x0) = CONST 
    0x2819: v2819 = SLOAD v2814
    0x281b: v281b(0x100) = CONST 
    0x281e: v281e(0x1) = EXP v281b(0x100), v2815(0x0)
    0x2820: v2820 = DIV v2819, v281e(0x1)
    0x2821: v2821(0xff) = CONST 
    0x2823: v2823 = AND v2821(0xff), v2820
    0x2825: JUMP v88b(0x8b6)

    Begin block 0x8b6
    prev=[0x2806], succ=[]
    =================================
    0x8b7: v8b7(0x40) = CONST 
    0x8b9: v8b9 = MLOAD v8b7(0x40)
    0x8bc: v8bc = ISZERO v2823
    0x8bd: v8bd = ISZERO v8bc
    0x8be: v8be = ISZERO v8bd
    0x8bf: v8bf = ISZERO v8be
    0x8c1: MSTORE v8b9, v8bf
    0x8c2: v8c2(0x20) = CONST 
    0x8c4: v8c4 = ADD v8c2(0x20), v8b9
    0x8c8: v8c8(0x40) = CONST 
    0x8ca: v8ca = MLOAD v8c8(0x40)
    0x8cd: v8cd = SUB v8c4, v8ca
    0x8cf: RETURN v8ca, v8cd

}

function startICO()() public {
    Begin block 0x8d0
    prev=[], succ=[0x8d7, 0x8db]
    =================================
    0x8d1: v8d1 = CALLVALUE 
    0x8d2: v8d2 = ISZERO v8d1
    0x8d3: v8d3(0x8db) = CONST 
    0x8d6: JUMPI v8d3(0x8db), v8d2

    Begin block 0x8d7
    prev=[0x8d0], succ=[]
    =================================
    0x8d7: v8d7(0x0) = CONST 
    0x8da: REVERT v8d7(0x0), v8d7(0x0)

    Begin block 0x8db
    prev=[0x8d0], succ=[0x2826]
    =================================
    0x8dc: v8dc(0x8e3) = CONST 
    0x8df: v8df(0x2826) = CONST 
    0x8e2: JUMP v8df(0x2826)

    Begin block 0x2826
    prev=[0x8db], succ=[0x287d, 0x28cb]
    =================================
    0x2827: v2827(0x1) = CONST 
    0x2829: v2829(0x0) = CONST 
    0x282c: v282c = SLOAD v2827(0x1)
    0x282e: v282e(0x100) = CONST 
    0x2831: v2831(0x1) = EXP v282e(0x100), v2829(0x0)
    0x2833: v2833 = DIV v282c, v2831(0x1)
    0x2834: v2834(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2849: v2849 = AND v2834(0xffffffffffffffffffffffffffffffffffffffff), v2833
    0x284a: v284a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x285f: v285f = AND v284a(0xffffffffffffffffffffffffffffffffffffffff), v2849
    0x2860: v2860 = CALLER 
    0x2861: v2861(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2876: v2876 = AND v2861(0xffffffffffffffffffffffffffffffffffffffff), v2860
    0x2877: v2877 = EQ v2876, v285f
    0x2879: v2879(0x28cb) = CONST 
    0x287c: JUMPI v2879(0x28cb), v2877

    Begin block 0x287d
    prev=[0x2826], succ=[0x28cb]
    =================================
    0x287e: v287e(0x3) = CONST 
    0x2880: v2880(0x0) = CONST 
    0x2882: v2882 = CALLER 
    0x2883: v2883(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2898: v2898 = AND v2883(0xffffffffffffffffffffffffffffffffffffffff), v2882
    0x2899: v2899(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28ae: v28ae = AND v2899(0xffffffffffffffffffffffffffffffffffffffff), v2898
    0x28b0: MSTORE v2880(0x0), v28ae
    0x28b1: v28b1(0x20) = CONST 
    0x28b3: v28b3(0x20) = ADD v28b1(0x20), v2880(0x0)
    0x28b6: MSTORE v28b3(0x20), v287e(0x3)
    0x28b7: v28b7(0x20) = CONST 
    0x28b9: v28b9(0x40) = ADD v28b7(0x20), v28b3(0x20)
    0x28ba: v28ba(0x0) = CONST 
    0x28bc: v28bc = SHA3 v28ba(0x0), v28b9(0x40)
    0x28bd: v28bd(0x0) = CONST 
    0x28c0: v28c0 = SLOAD v28bc
    0x28c2: v28c2(0x100) = CONST 
    0x28c5: v28c5(0x1) = EXP v28c2(0x100), v28bd(0x0)
    0x28c7: v28c7 = DIV v28c0, v28c5(0x1)
    0x28c8: v28c8(0xff) = CONST 
    0x28ca: v28ca = AND v28c8(0xff), v28c7
    0xf074: vf074(0x28cb) = CONST 
    0xf094: JUMP vf074(0x28cb)

    Begin block 0x28cb
    prev=[0x2826, 0x287d], succ=[0x28d2, 0x28d6]
    =================================
    0x28cb_0x0: v28cb_0 = PHI v2877, v28ca
    0x28cc: v28cc = ISZERO v28cb_0
    0x28cd: v28cd = ISZERO v28cc
    0x28ce: v28ce(0x28d6) = CONST 
    0x28d1: JUMPI v28ce(0x28d6), v28cd

    Begin block 0x28d2
    prev=[0x28cb], succ=[]
    =================================
    0x28d2: v28d2(0x0) = CONST 
    0x28d5: REVERT v28d2(0x0), v28d2(0x0)

    Begin block 0x28d6
    prev=[0x28cb], succ=[0x28e2, 0x28e3]
    =================================
    0x28d7: v28d7(0x0) = CONST 
    0x28d9: v28d9(0x3) = CONST 
    0x28dc: v28dc(0x0) = GT v28d7(0x0), v28d9(0x3)
    0x28dd: v28dd(0x1) = ISZERO v28dc(0x0)
    0x28de: v28de(0x28e3) = CONST 
    0x28e1: JUMPI v28de(0x28e3), v28dd(0x1)

    Begin block 0x28e2
    prev=[0x28d6], succ=[]
    =================================
    0x28e2: THROW 

    Begin block 0x28e3
    prev=[0x28d6], succ=[0x28fd, 0x28fe]
    =================================
    0x28e4: v28e4(0x7) = CONST 
    0x28e6: v28e6(0x0) = CONST 
    0x28e9: v28e9 = SLOAD v28e4(0x7)
    0x28eb: v28eb(0x100) = CONST 
    0x28ee: v28ee(0x1) = EXP v28eb(0x100), v28e6(0x0)
    0x28f0: v28f0 = DIV v28e9, v28ee(0x1)
    0x28f1: v28f1(0xff) = CONST 
    0x28f3: v28f3 = AND v28f1(0xff), v28f0
    0x28f4: v28f4(0x3) = CONST 
    0x28f7: v28f7 = GT v28f3, v28f4(0x3)
    0x28f8: v28f8 = ISZERO v28f7
    0x28f9: v28f9(0x28fe) = CONST 
    0x28fc: JUMPI v28f9(0x28fe), v28f8

    Begin block 0x28fd
    prev=[0x28e3], succ=[]
    =================================
    0x28fd: THROW 

    Begin block 0x28fe
    prev=[0x28e3], succ=[0x2906, 0x290a]
    =================================
    0x28ff: v28ff = EQ v28f3, v28d7(0x0)
    0x2900: v2900 = ISZERO v28ff
    0x2901: v2901 = ISZERO v2900
    0x2902: v2902(0x290a) = CONST 
    0x2905: JUMPI v2902(0x290a), v2901

    Begin block 0x2906
    prev=[0x28fe], succ=[]
    =================================
    0x2906: v2906(0x0) = CONST 
    0x2909: REVERT v2906(0x0), v2906(0x0)

    Begin block 0x290a
    prev=[0x28fe], succ=[0x2928, 0x2929]
    =================================
    0x290b: v290b(0x1) = CONST 
    0x290d: v290d(0x7) = CONST 
    0x290f: v290f(0x0) = CONST 
    0x2911: v2911(0x100) = CONST 
    0x2914: v2914(0x1) = EXP v2911(0x100), v290f(0x0)
    0x2916: v2916 = SLOAD v290d(0x7)
    0x2918: v2918(0xff) = CONST 
    0x291a: v291a(0xff) = MUL v2918(0xff), v2914(0x1)
    0x291b: v291b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v291a(0xff)
    0x291c: v291c = AND v291b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v2916
    0x291f: v291f(0x3) = CONST 
    0x2922: v2922(0x0) = GT v290b(0x1), v291f(0x3)
    0x2923: v2923(0x1) = ISZERO v2922(0x0)
    0x2924: v2924(0x2929) = CONST 
    0x2927: JUMPI v2924(0x2929), v2923(0x1)

    Begin block 0x2928
    prev=[0x290a], succ=[]
    =================================
    0x2928: THROW 

    Begin block 0x2929
    prev=[0x290a], succ=[0x296e, 0x296f]
    =================================
    0x292a: v292a = MUL v290b(0x1), v2914(0x1)
    0x292b: v292b = OR v292a, v291c
    0x292d: SSTORE v290d(0x7), v292b
    0x292f: v292f(0xc9393c620dc0ed7b95591e2354866fb78b5ebff006e01bdd4cbcfb9f6024b483) = CONST 
    0x2950: v2950(0x7) = CONST 
    0x2952: v2952(0x0) = CONST 
    0x2955: v2955 = SLOAD v2950(0x7)
    0x2957: v2957(0x100) = CONST 
    0x295a: v295a(0x1) = EXP v2957(0x100), v2952(0x0)
    0x295c: v295c = DIV v2955, v295a(0x1)
    0x295d: v295d(0xff) = CONST 
    0x295f: v295f = AND v295d(0xff), v295c
    0x2960: v2960(0x40) = CONST 
    0x2962: v2962 = MLOAD v2960(0x40)
    0x2965: v2965(0x3) = CONST 
    0x2968: v2968 = GT v295f, v2965(0x3)
    0x2969: v2969 = ISZERO v2968
    0x296a: v296a(0x296f) = CONST 
    0x296d: JUMPI v296a(0x296f), v2969

    Begin block 0x296e
    prev=[0x2929], succ=[]
    =================================
    0x296e: THROW 

    Begin block 0x296f
    prev=[0x2929], succ=[0x8e3]
    =================================
    0x2970: v2970(0xff) = CONST 
    0x2972: v2972 = AND v2970(0xff), v295f
    0x2974: MSTORE v2962, v2972
    0x2975: v2975(0x20) = CONST 
    0x2977: v2977 = ADD v2975(0x20), v2962
    0x297b: v297b(0x40) = CONST 
    0x297d: v297d = MLOAD v297b(0x40)
    0x2980: v2980 = SUB v2977, v297d
    0x2982: LOG1 v297d, v2980, v292f(0xc9393c620dc0ed7b95591e2354866fb78b5ebff006e01bdd4cbcfb9f6024b483)
    0x2983: JUMP v8dc(0x8e3)

    Begin block 0x8e3
    prev=[0x296f], succ=[]
    =================================
    0x8e4: STOP 

}

function migrationAgent()() public {
    Begin block 0x8e5
    prev=[], succ=[0x8ec, 0x8f0]
    =================================
    0x8e6: v8e6 = CALLVALUE 
    0x8e7: v8e7 = ISZERO v8e6
    0x8e8: v8e8(0x8f0) = CONST 
    0x8eb: JUMPI v8e8(0x8f0), v8e7

    Begin block 0x8ec
    prev=[0x8e5], succ=[]
    =================================
    0x8ec: v8ec(0x0) = CONST 
    0x8ef: REVERT v8ec(0x0), v8ec(0x0)

    Begin block 0x8f0
    prev=[0x8e5], succ=[0x2984]
    =================================
    0x8f1: v8f1(0x8f8) = CONST 
    0x8f4: v8f4(0x2984) = CONST 
    0x8f7: JUMP v8f4(0x2984)

    Begin block 0x2984
    prev=[0x8f0], succ=[0x8f8]
    =================================
    0x2985: v2985(0x5) = CONST 
    0x2987: v2987(0x0) = CONST 
    0x298a: v298a = SLOAD v2985(0x5)
    0x298c: v298c(0x100) = CONST 
    0x298f: v298f(0x1) = EXP v298c(0x100), v2987(0x0)
    0x2991: v2991 = DIV v298a, v298f(0x1)
    0x2992: v2992(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29a7: v29a7 = AND v2992(0xffffffffffffffffffffffffffffffffffffffff), v2991
    0x29a9: JUMP v8f1(0x8f8)

    Begin block 0x8f8
    prev=[0x2984], succ=[]
    =================================
    0x8f9: v8f9(0x40) = CONST 
    0x8fb: v8fb = MLOAD v8f9(0x40)
    0x8fe: v8fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x913: v913 = AND v8fe(0xffffffffffffffffffffffffffffffffffffffff), v29a7
    0x914: v914(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x929: v929 = AND v914(0xffffffffffffffffffffffffffffffffffffffff), v913
    0x92b: MSTORE v8fb, v929
    0x92c: v92c(0x20) = CONST 
    0x92e: v92e = ADD v92c(0x20), v8fb
    0x932: v932(0x40) = CONST 
    0x934: v934 = MLOAD v932(0x40)
    0x937: v937 = SUB v92e, v934
    0x939: RETURN v934, v937

}

function owner()() public {
    Begin block 0x93a
    prev=[], succ=[0x941, 0x945]
    =================================
    0x93b: v93b = CALLVALUE 
    0x93c: v93c = ISZERO v93b
    0x93d: v93d(0x945) = CONST 
    0x940: JUMPI v93d(0x945), v93c

    Begin block 0x941
    prev=[0x93a], succ=[]
    =================================
    0x941: v941(0x0) = CONST 
    0x944: REVERT v941(0x0), v941(0x0)

    Begin block 0x945
    prev=[0x93a], succ=[0x29aa]
    =================================
    0x946: v946(0x94d) = CONST 
    0x949: v949(0x29aa) = CONST 
    0x94c: JUMP v949(0x29aa)

    Begin block 0x29aa
    prev=[0x945], succ=[0x94d]
    =================================
    0x29ab: v29ab(0x1) = CONST 
    0x29ad: v29ad(0x0) = CONST 
    0x29b0: v29b0 = SLOAD v29ab(0x1)
    0x29b2: v29b2(0x100) = CONST 
    0x29b5: v29b5(0x1) = EXP v29b2(0x100), v29ad(0x0)
    0x29b7: v29b7 = DIV v29b0, v29b5(0x1)
    0x29b8: v29b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29cd: v29cd = AND v29b8(0xffffffffffffffffffffffffffffffffffffffff), v29b7
    0x29cf: JUMP v946(0x94d)

    Begin block 0x94d
    prev=[0x29aa], succ=[]
    =================================
    0x94e: v94e(0x40) = CONST 
    0x950: v950 = MLOAD v94e(0x40)
    0x953: v953(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x968: v968 = AND v953(0xffffffffffffffffffffffffffffffffffffffff), v29cd
    0x969: v969(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x97e: v97e = AND v969(0xffffffffffffffffffffffffffffffffffffffff), v968
    0x980: MSTORE v950, v97e
    0x981: v981(0x20) = CONST 
    0x983: v983 = ADD v981(0x20), v950
    0x987: v987(0x40) = CONST 
    0x989: v989 = MLOAD v987(0x40)
    0x98c: v98c = SUB v983, v989
    0x98e: RETURN v989, v98c

}

function migrate()() public {
    Begin block 0x98f
    prev=[], succ=[0x996, 0x99a]
    =================================
    0x990: v990 = CALLVALUE 
    0x991: v991 = ISZERO v990
    0x992: v992(0x99a) = CONST 
    0x995: JUMPI v992(0x99a), v991

    Begin block 0x996
    prev=[0x98f], succ=[]
    =================================
    0x996: v996(0x0) = CONST 
    0x999: REVERT v996(0x0), v996(0x0)

    Begin block 0x99a
    prev=[0x98f], succ=[0x9a2]
    =================================
    0x99b: v99b(0x9a2) = CONST 
    0x99e: v99e(0xc79) = CONST 
    0x9a1: CALLPRIVATE v99e(0xc79), v99b(0x9a2)

    Begin block 0x9a2
    prev=[0x99a], succ=[]
    =================================
    0x9a3: STOP 

}

function setTokensPerEther(uint256)() public {
    Begin block 0x9a4
    prev=[], succ=[0x9ab, 0x9af]
    =================================
    0x9a5: v9a5 = CALLVALUE 
    0x9a6: v9a6 = ISZERO v9a5
    0x9a7: v9a7(0x9af) = CONST 
    0x9aa: JUMPI v9a7(0x9af), v9a6

    Begin block 0x9ab
    prev=[0x9a4], succ=[]
    =================================
    0x9ab: v9ab(0x0) = CONST 
    0x9ae: REVERT v9ab(0x0), v9ab(0x0)

    Begin block 0x9af
    prev=[0x9a4], succ=[0x29d0]
    =================================
    0x9b0: v9b0(0x9c5) = CONST 
    0x9b3: v9b3(0x4) = CONST 
    0x9b7: v9b7 = CALLDATALOAD v9b3(0x4)
    0x9b9: v9b9(0x20) = CONST 
    0x9bb: v9bb(0x24) = ADD v9b9(0x20), v9b3(0x4)
    0x9c1: v9c1(0x29d0) = CONST 
    0x9c4: JUMP v9c1(0x29d0)

    Begin block 0x29d0
    prev=[0x9af], succ=[0x2a27, 0x2a75]
    =================================
    0x29d1: v29d1(0x1) = CONST 
    0x29d3: v29d3(0x0) = CONST 
    0x29d6: v29d6 = SLOAD v29d1(0x1)
    0x29d8: v29d8(0x100) = CONST 
    0x29db: v29db(0x1) = EXP v29d8(0x100), v29d3(0x0)
    0x29dd: v29dd = DIV v29d6, v29db(0x1)
    0x29de: v29de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29f3: v29f3 = AND v29de(0xffffffffffffffffffffffffffffffffffffffff), v29dd
    0x29f4: v29f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a09: v2a09 = AND v29f4(0xffffffffffffffffffffffffffffffffffffffff), v29f3
    0x2a0a: v2a0a = CALLER 
    0x2a0b: v2a0b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a20: v2a20 = AND v2a0b(0xffffffffffffffffffffffffffffffffffffffff), v2a0a
    0x2a21: v2a21 = EQ v2a20, v2a09
    0x2a23: v2a23(0x2a75) = CONST 
    0x2a26: JUMPI v2a23(0x2a75), v2a21

    Begin block 0x2a27
    prev=[0x29d0], succ=[0x2a75]
    =================================
    0x2a28: v2a28(0x3) = CONST 
    0x2a2a: v2a2a(0x0) = CONST 
    0x2a2c: v2a2c = CALLER 
    0x2a2d: v2a2d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a42: v2a42 = AND v2a2d(0xffffffffffffffffffffffffffffffffffffffff), v2a2c
    0x2a43: v2a43(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a58: v2a58 = AND v2a43(0xffffffffffffffffffffffffffffffffffffffff), v2a42
    0x2a5a: MSTORE v2a2a(0x0), v2a58
    0x2a5b: v2a5b(0x20) = CONST 
    0x2a5d: v2a5d(0x20) = ADD v2a5b(0x20), v2a2a(0x0)
    0x2a60: MSTORE v2a5d(0x20), v2a28(0x3)
    0x2a61: v2a61(0x20) = CONST 
    0x2a63: v2a63(0x40) = ADD v2a61(0x20), v2a5d(0x20)
    0x2a64: v2a64(0x0) = CONST 
    0x2a66: v2a66 = SHA3 v2a64(0x0), v2a63(0x40)
    0x2a67: v2a67(0x0) = CONST 
    0x2a6a: v2a6a = SLOAD v2a66
    0x2a6c: v2a6c(0x100) = CONST 
    0x2a6f: v2a6f(0x1) = EXP v2a6c(0x100), v2a67(0x0)
    0x2a71: v2a71 = DIV v2a6a, v2a6f(0x1)
    0x2a72: v2a72(0xff) = CONST 
    0x2a74: v2a74 = AND v2a72(0xff), v2a71
    0xfa74: vfa74(0x2a75) = CONST 
    0xfa94: JUMP vfa74(0x2a75)

    Begin block 0x2a75
    prev=[0x29d0, 0x2a27], succ=[0x2a7c, 0x2a80]
    =================================
    0x2a75_0x0: v2a75_0 = PHI v2a21, v2a74
    0x2a76: v2a76 = ISZERO v2a75_0
    0x2a77: v2a77 = ISZERO v2a76
    0x2a78: v2a78(0x2a80) = CONST 
    0x2a7b: JUMPI v2a78(0x2a80), v2a77

    Begin block 0x2a7c
    prev=[0x2a75], succ=[]
    =================================
    0x2a7c: v2a7c(0x0) = CONST 
    0x2a7f: REVERT v2a7c(0x0), v2a7c(0x0)

    Begin block 0x2a80
    prev=[0x2a75], succ=[0x2a8c, 0x2a8d]
    =================================
    0x2a81: v2a81(0x1) = CONST 
    0x2a83: v2a83(0x3) = CONST 
    0x2a86: v2a86(0x0) = GT v2a81(0x1), v2a83(0x3)
    0x2a87: v2a87(0x1) = ISZERO v2a86(0x0)
    0x2a88: v2a88(0x2a8d) = CONST 
    0x2a8b: JUMPI v2a88(0x2a8d), v2a87(0x1)

    Begin block 0x2a8c
    prev=[0x2a80], succ=[]
    =================================
    0x2a8c: THROW 

    Begin block 0x2a8d
    prev=[0x2a80], succ=[0x2aa7, 0x2aa8]
    =================================
    0x2a8e: v2a8e(0x7) = CONST 
    0x2a90: v2a90(0x0) = CONST 
    0x2a93: v2a93 = SLOAD v2a8e(0x7)
    0x2a95: v2a95(0x100) = CONST 
    0x2a98: v2a98(0x1) = EXP v2a95(0x100), v2a90(0x0)
    0x2a9a: v2a9a = DIV v2a93, v2a98(0x1)
    0x2a9b: v2a9b(0xff) = CONST 
    0x2a9d: v2a9d = AND v2a9b(0xff), v2a9a
    0x2a9e: v2a9e(0x3) = CONST 
    0x2aa1: v2aa1 = GT v2a9d, v2a9e(0x3)
    0x2aa2: v2aa2 = ISZERO v2aa1
    0x2aa3: v2aa3(0x2aa8) = CONST 
    0x2aa6: JUMPI v2aa3(0x2aa8), v2aa2

    Begin block 0x2aa7
    prev=[0x2a8d], succ=[]
    =================================
    0x2aa7: THROW 

    Begin block 0x2aa8
    prev=[0x2a8d], succ=[0x2aaf, 0x2ad9]
    =================================
    0x2aa9: v2aa9 = EQ v2a9d, v2a81(0x1)
    0x2aab: v2aab(0x2ad9) = CONST 
    0x2aae: JUMPI v2aab(0x2ad9), v2aa9

    Begin block 0x2aaf
    prev=[0x2aa8], succ=[0x2abb, 0x2abc]
    =================================
    0x2ab0: v2ab0(0x0) = CONST 
    0x2ab2: v2ab2(0x3) = CONST 
    0x2ab5: v2ab5(0x0) = GT v2ab0(0x0), v2ab2(0x3)
    0x2ab6: v2ab6(0x1) = ISZERO v2ab5(0x0)
    0x2ab7: v2ab7(0x2abc) = CONST 
    0x2aba: JUMPI v2ab7(0x2abc), v2ab6(0x1)

    Begin block 0x2abb
    prev=[0x2aaf], succ=[]
    =================================
    0x2abb: THROW 

    Begin block 0x2abc
    prev=[0x2aaf], succ=[0x2ad6, 0x2ad7]
    =================================
    0x2abd: v2abd(0x7) = CONST 
    0x2abf: v2abf(0x0) = CONST 
    0x2ac2: v2ac2 = SLOAD v2abd(0x7)
    0x2ac4: v2ac4(0x100) = CONST 
    0x2ac7: v2ac7(0x1) = EXP v2ac4(0x100), v2abf(0x0)
    0x2ac9: v2ac9 = DIV v2ac2, v2ac7(0x1)
    0x2aca: v2aca(0xff) = CONST 
    0x2acc: v2acc = AND v2aca(0xff), v2ac9
    0x2acd: v2acd(0x3) = CONST 
    0x2ad0: v2ad0 = GT v2acc, v2acd(0x3)
    0x2ad1: v2ad1 = ISZERO v2ad0
    0x2ad2: v2ad2(0x2ad7) = CONST 
    0x2ad5: JUMPI v2ad2(0x2ad7), v2ad1

    Begin block 0x2ad6
    prev=[0x2abc], succ=[]
    =================================
    0x2ad6: THROW 

    Begin block 0x2ad7
    prev=[0x2abc], succ=[0x2ad9]
    =================================
    0x2ad8: v2ad8 = EQ v2acc, v2ab0(0x0)
    0x10474: v10474(0x2ad9) = CONST 
    0x10494: JUMP v10474(0x2ad9)

    Begin block 0x2ad9
    prev=[0x2aa8, 0x2ad7], succ=[0x2ae0, 0x2ae4]
    =================================
    0x2ad9_0x0: v2ad9_0 = PHI v2aa9, v2ad8
    0x2ada: v2ada = ISZERO v2ad9_0
    0x2adb: v2adb = ISZERO v2ada
    0x2adc: v2adc(0x2ae4) = CONST 
    0x2adf: JUMPI v2adc(0x2ae4), v2adb

    Begin block 0x2ae0
    prev=[0x2ad9], succ=[]
    =================================
    0x2ae0: v2ae0(0x0) = CONST 
    0x2ae3: REVERT v2ae0(0x0), v2ae0(0x0)

    Begin block 0x2ae4
    prev=[0x2ad9], succ=[0x2af7, 0x2afb]
    =================================
    0x2ae5: v2ae5(0x56bc75e2d63100000) = CONST 
    0x2af0: v2af0 = GT v9b7, v2ae5(0x56bc75e2d63100000)
    0x2af1: v2af1 = ISZERO v2af0
    0x2af2: v2af2 = ISZERO v2af1
    0x2af3: v2af3(0x2afb) = CONST 
    0x2af6: JUMPI v2af3(0x2afb), v2af2

    Begin block 0x2af7
    prev=[0x2ae4], succ=[]
    =================================
    0x2af7: v2af7(0x0) = CONST 
    0x2afa: REVERT v2af7(0x0), v2af7(0x0)

    Begin block 0x2afb
    prev=[0x2ae4], succ=[0x9c5]
    =================================
    0x2afd: v2afd(0xa) = CONST 
    0x2b01: SSTORE v2afd(0xa), v9b7
    0x2b04: JUMP v9b0(0x9c5)

    Begin block 0x9c5
    prev=[0x2afb], succ=[]
    =================================
    0x9c6: STOP 

}

function symbol()() public {
    Begin block 0x9c7
    prev=[], succ=[0x9ce, 0x9d2]
    =================================
    0x9c8: v9c8 = CALLVALUE 
    0x9c9: v9c9 = ISZERO v9c8
    0x9ca: v9ca(0x9d2) = CONST 
    0x9cd: JUMPI v9ca(0x9d2), v9c9

    Begin block 0x9ce
    prev=[0x9c7], succ=[]
    =================================
    0x9ce: v9ce(0x0) = CONST 
    0x9d1: REVERT v9ce(0x0), v9ce(0x0)

    Begin block 0x9d2
    prev=[0x9c7], succ=[0x9da]
    =================================
    0x9d3: v9d3(0x9da) = CONST 
    0x9d6: v9d6(0x2b05) = CONST 
    0x9d9: v9d9_0, v9d9_1 = CALLPRIVATE v9d6(0x2b05), v9d3(0x9da)

    Begin block 0x9da
    prev=[0x9d2], succ=[0x9ff]
    =================================
    0x9db: v9db(0x40) = CONST 
    0x9dd: v9dd = MLOAD v9db(0x40)
    0x9e0: v9e0(0x20) = CONST 
    0x9e2: v9e2 = ADD v9e0(0x20), v9dd
    0x9e5: v9e5 = SUB v9e2, v9dd
    0x9e7: MSTORE v9dd, v9e5
    0x9eb: v9eb = MLOAD v9d9_0
    0x9ed: MSTORE v9e2, v9eb
    0x9ee: v9ee(0x20) = CONST 
    0x9f0: v9f0 = ADD v9ee(0x20), v9e2
    0x9f4: v9f4 = MLOAD v9d9_0
    0x9f6: v9f6(0x20) = CONST 
    0x9f8: v9f8 = ADD v9f6(0x20), v9d9_0
    0x9fd: v9fd(0x0) = CONST 
    0x8c74: v8c74(0x9ff) = CONST 
    0x8c94: JUMP v8c74(0x9ff)

    Begin block 0x9ff
    prev=[0x9da, 0xa08], succ=[0xa08, 0xa1a]
    =================================
    0x9ff_0x0: v9ff_0 = PHI v9fd(0x0), va13
    0xa02: va02 = LT v9ff_0, v9f4
    0xa03: va03 = ISZERO va02
    0xa04: va04(0xa1a) = CONST 
    0xa07: JUMPI va04(0xa1a), va03

    Begin block 0xa08
    prev=[0x9ff], succ=[0x9ff]
    =================================
    0xa08_0x0: va08_0 = PHI v9fd(0x0), va13
    0xa0a: va0a = ADD v9f8, va08_0
    0xa0b: va0b = MLOAD va0a
    0xa0e: va0e = ADD v9f0, va08_0
    0xa0f: MSTORE va0e, va0b
    0xa10: va10(0x20) = CONST 
    0xa13: va13 = ADD va08_0, va10(0x20)
    0xa16: va16(0x9ff) = CONST 
    0xa19: JUMP va16(0x9ff)

    Begin block 0xa1a
    prev=[0x9ff], succ=[0xa2e, 0xa47]
    =================================
    0xa23: va23 = ADD v9f4, v9f0
    0xa25: va25(0x1f) = CONST 
    0xa27: va27 = AND va25(0x1f), v9f4
    0xa29: va29 = ISZERO va27
    0xa2a: va2a(0xa47) = CONST 
    0xa2d: JUMPI va2a(0xa47), va29

    Begin block 0xa2e
    prev=[0xa1a], succ=[0xa47]
    =================================
    0xa30: va30 = SUB va23, va27
    0xa32: va32 = MLOAD va30
    0xa33: va33(0x1) = CONST 
    0xa36: va36(0x20) = CONST 
    0xa38: va38 = SUB va36(0x20), va27
    0xa39: va39(0x100) = CONST 
    0xa3c: va3c = EXP va39(0x100), va38
    0xa3d: va3d = SUB va3c, va33(0x1)
    0xa3e: va3e = NOT va3d
    0xa3f: va3f = AND va3e, va32
    0xa41: MSTORE va30, va3f
    0xa42: va42(0x20) = CONST 
    0xa44: va44 = ADD va42(0x20), va30
    0x9674: v9674(0xa47) = CONST 
    0x9694: JUMP v9674(0xa47)

    Begin block 0xa47
    prev=[0xa1a, 0xa2e], succ=[]
    =================================
    0xa47_0x1: va47_1 = PHI va23, va44
    0xa4d: va4d(0x40) = CONST 
    0xa4f: va4f = MLOAD va4d(0x40)
    0xa52: va52 = SUB va47_1, va4f
    0xa54: RETURN va4f, va52

}

function transfer(address,uint256)() public {
    Begin block 0xa55
    prev=[], succ=[0xa5c, 0xa60]
    =================================
    0xa56: va56 = CALLVALUE 
    0xa57: va57 = ISZERO va56
    0xa58: va58(0xa60) = CONST 
    0xa5b: JUMPI va58(0xa60), va57

    Begin block 0xa5c
    prev=[0xa55], succ=[]
    =================================
    0xa5c: va5c(0x0) = CONST 
    0xa5f: REVERT va5c(0x0), va5c(0x0)

    Begin block 0xa60
    prev=[0xa55], succ=[0x2ba3]
    =================================
    0xa61: va61(0xa95) = CONST 
    0xa64: va64(0x4) = CONST 
    0xa68: va68 = CALLDATALOAD va64(0x4)
    0xa69: va69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa7e: va7e = AND va69(0xffffffffffffffffffffffffffffffffffffffff), va68
    0xa80: va80(0x20) = CONST 
    0xa82: va82(0x24) = ADD va80(0x20), va64(0x4)
    0xa87: va87 = CALLDATALOAD va82(0x24)
    0xa89: va89(0x20) = CONST 
    0xa8b: va8b(0x44) = ADD va89(0x20), va82(0x24)
    0xa91: va91(0x2ba3) = CONST 
    0xa94: JUMP va91(0x2ba3)

    Begin block 0x2ba3
    prev=[0xa60], succ=[0x2bdc, 0x2be0]
    =================================
    0x2ba4: v2ba4(0x0) = CONST 
    0x2ba7: v2ba7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2bbc: v2bbc(0x0) = AND v2ba7(0xffffffffffffffffffffffffffffffffffffffff), v2ba4(0x0)
    0x2bbe: v2bbe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2bd3: v2bd3 = AND v2bbe(0xffffffffffffffffffffffffffffffffffffffff), va7e
    0x2bd4: v2bd4 = EQ v2bd3, v2bbc(0x0)
    0x2bd5: v2bd5 = ISZERO v2bd4
    0x2bd6: v2bd6 = ISZERO v2bd5
    0x2bd7: v2bd7 = ISZERO v2bd6
    0x2bd8: v2bd8(0x2be0) = CONST 
    0x2bdb: JUMPI v2bd8(0x2be0), v2bd7

    Begin block 0x2bdc
    prev=[0x2ba3], succ=[]
    =================================
    0x2bdc: v2bdc(0x0) = CONST 
    0x2bdf: REVERT v2bdc(0x0), v2bdc(0x0)

    Begin block 0x2be0
    prev=[0x2ba3], succ=[0x2c2a, 0x2c2e]
    =================================
    0x2be2: v2be2(0x6) = CONST 
    0x2be4: v2be4(0x0) = CONST 
    0x2be6: v2be6 = CALLER 
    0x2be7: v2be7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2bfc: v2bfc = AND v2be7(0xffffffffffffffffffffffffffffffffffffffff), v2be6
    0x2bfd: v2bfd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c12: v2c12 = AND v2bfd(0xffffffffffffffffffffffffffffffffffffffff), v2bfc
    0x2c14: MSTORE v2be4(0x0), v2c12
    0x2c15: v2c15(0x20) = CONST 
    0x2c17: v2c17(0x20) = ADD v2c15(0x20), v2be4(0x0)
    0x2c1a: MSTORE v2c17(0x20), v2be2(0x6)
    0x2c1b: v2c1b(0x20) = CONST 
    0x2c1d: v2c1d(0x40) = ADD v2c1b(0x20), v2c17(0x20)
    0x2c1e: v2c1e(0x0) = CONST 
    0x2c20: v2c20 = SHA3 v2c1e(0x0), v2c1d(0x40)
    0x2c21: v2c21 = SLOAD v2c20
    0x2c22: v2c22 = LT v2c21, va87
    0x2c23: v2c23 = ISZERO v2c22
    0x2c24: v2c24 = ISZERO v2c23
    0x2c25: v2c25 = ISZERO v2c24
    0x2c26: v2c26(0x2c2e) = CONST 
    0x2c29: JUMPI v2c26(0x2c2e), v2c25

    Begin block 0x2c2a
    prev=[0x2be0], succ=[]
    =================================
    0x2c2a: v2c2a(0x0) = CONST 
    0x2c2d: REVERT v2c2a(0x0), v2c2a(0x0)

    Begin block 0x2c2e
    prev=[0x2be0], succ=[0x2c39, 0x2c8b]
    =================================
    0x2c2f: v2c2f(0x8) = CONST 
    0x2c31: v2c31 = SLOAD v2c2f(0x8)
    0x2c32: v2c32 = TIMESTAMP 
    0x2c33: v2c33 = GT v2c32, v2c31
    0x2c35: v2c35(0x2c8b) = CONST 
    0x2c38: JUMPI v2c35(0x2c8b), v2c33

    Begin block 0x2c39
    prev=[0x2c2e], succ=[0x2c8b]
    =================================
    0x2c3a: v2c3a(0x1) = CONST 
    0x2c3c: v2c3c(0x0) = CONST 
    0x2c3f: v2c3f = SLOAD v2c3a(0x1)
    0x2c41: v2c41(0x100) = CONST 
    0x2c44: v2c44(0x1) = EXP v2c41(0x100), v2c3c(0x0)
    0x2c46: v2c46 = DIV v2c3f, v2c44(0x1)
    0x2c47: v2c47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c5c: v2c5c = AND v2c47(0xffffffffffffffffffffffffffffffffffffffff), v2c46
    0x2c5d: v2c5d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c72: v2c72 = AND v2c5d(0xffffffffffffffffffffffffffffffffffffffff), v2c5c
    0x2c73: v2c73 = CALLER 
    0x2c74: v2c74(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c89: v2c89 = AND v2c74(0xffffffffffffffffffffffffffffffffffffffff), v2c73
    0x2c8a: v2c8a = EQ v2c89, v2c72
    0x12274: v12274(0x2c8b) = CONST 
    0x12294: JUMP v12274(0x2c8b)

    Begin block 0x2c8b
    prev=[0x2c2e, 0x2c39], succ=[0x2c91, 0x2cdf]
    =================================
    0x2c8b_0x0: v2c8b_0 = PHI v2c33, v2c8a
    0x2c8d: v2c8d(0x2cdf) = CONST 
    0x2c90: JUMPI v2c8d(0x2cdf), v2c8b_0

    Begin block 0x2c91
    prev=[0x2c8b], succ=[0x2cdf]
    =================================
    0x2c92: v2c92(0x3) = CONST 
    0x2c94: v2c94(0x0) = CONST 
    0x2c96: v2c96 = CALLER 
    0x2c97: v2c97(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2cac: v2cac = AND v2c97(0xffffffffffffffffffffffffffffffffffffffff), v2c96
    0x2cad: v2cad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2cc2: v2cc2 = AND v2cad(0xffffffffffffffffffffffffffffffffffffffff), v2cac
    0x2cc4: MSTORE v2c94(0x0), v2cc2
    0x2cc5: v2cc5(0x20) = CONST 
    0x2cc7: v2cc7(0x20) = ADD v2cc5(0x20), v2c94(0x0)
    0x2cca: MSTORE v2cc7(0x20), v2c92(0x3)
    0x2ccb: v2ccb(0x20) = CONST 
    0x2ccd: v2ccd(0x40) = ADD v2ccb(0x20), v2cc7(0x20)
    0x2cce: v2cce(0x0) = CONST 
    0x2cd0: v2cd0 = SHA3 v2cce(0x0), v2ccd(0x40)
    0x2cd1: v2cd1(0x0) = CONST 
    0x2cd4: v2cd4 = SLOAD v2cd0
    0x2cd6: v2cd6(0x100) = CONST 
    0x2cd9: v2cd9(0x1) = EXP v2cd6(0x100), v2cd1(0x0)
    0x2cdb: v2cdb = DIV v2cd4, v2cd9(0x1)
    0x2cdc: v2cdc(0xff) = CONST 
    0x2cde: v2cde = AND v2cdc(0xff), v2cdb
    0x12c74: v12c74(0x2cdf) = CONST 
    0x12c94: JUMP v12c74(0x2cdf)

    Begin block 0x2cdf
    prev=[0x2c8b, 0x2c91], succ=[0x2ce6, 0x2cea]
    =================================
    0x2cdf_0x0: v2cdf_0 = PHI v2c33, v2c8a, v2cde
    0x2ce0: v2ce0 = ISZERO v2cdf_0
    0x2ce1: v2ce1 = ISZERO v2ce0
    0x2ce2: v2ce2(0x2cea) = CONST 
    0x2ce5: JUMPI v2ce2(0x2cea), v2ce1

    Begin block 0x2ce6
    prev=[0x2cdf], succ=[]
    =================================
    0x2ce6: v2ce6(0x0) = CONST 
    0x2ce9: REVERT v2ce6(0x0), v2ce6(0x0)

    Begin block 0x2cea
    prev=[0x2cdf], succ=[0x2d3c]
    =================================
    0x2ceb: v2ceb(0x2d3c) = CONST 
    0x2cef: v2cef(0x6) = CONST 
    0x2cf1: v2cf1(0x0) = CONST 
    0x2cf3: v2cf3 = CALLER 
    0x2cf4: v2cf4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d09: v2d09 = AND v2cf4(0xffffffffffffffffffffffffffffffffffffffff), v2cf3
    0x2d0a: v2d0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d1f: v2d1f = AND v2d0a(0xffffffffffffffffffffffffffffffffffffffff), v2d09
    0x2d21: MSTORE v2cf1(0x0), v2d1f
    0x2d22: v2d22(0x20) = CONST 
    0x2d24: v2d24(0x20) = ADD v2d22(0x20), v2cf1(0x0)
    0x2d27: MSTORE v2d24(0x20), v2cef(0x6)
    0x2d28: v2d28(0x20) = CONST 
    0x2d2a: v2d2a(0x40) = ADD v2d28(0x20), v2d24(0x20)
    0x2d2b: v2d2b(0x0) = CONST 
    0x2d2d: v2d2d = SHA3 v2d2b(0x0), v2d2a(0x40)
    0x2d2e: v2d2e = SLOAD v2d2d
    0x2d2f: v2d2f(0xc42) = CONST 
    0x2d35: v2d35(0xffffffff) = CONST 
    0x2d3a: v2d3a(0xc42) = AND v2d35(0xffffffff), v2d2f(0xc42)
    0x2d3b: v2d3b_0 = CALLPRIVATE v2d3a(0xc42), va87, v2d2e, v2ceb(0x2d3c)

    Begin block 0x2d3c
    prev=[0x2cea], succ=[0x2dd1]
    =================================
    0x2d3d: v2d3d(0x6) = CONST 
    0x2d3f: v2d3f(0x0) = CONST 
    0x2d41: v2d41 = CALLER 
    0x2d42: v2d42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d57: v2d57 = AND v2d42(0xffffffffffffffffffffffffffffffffffffffff), v2d41
    0x2d58: v2d58(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d6d: v2d6d = AND v2d58(0xffffffffffffffffffffffffffffffffffffffff), v2d57
    0x2d6f: MSTORE v2d3f(0x0), v2d6d
    0x2d70: v2d70(0x20) = CONST 
    0x2d72: v2d72(0x20) = ADD v2d70(0x20), v2d3f(0x0)
    0x2d75: MSTORE v2d72(0x20), v2d3d(0x6)
    0x2d76: v2d76(0x20) = CONST 
    0x2d78: v2d78(0x40) = ADD v2d76(0x20), v2d72(0x20)
    0x2d79: v2d79(0x0) = CONST 
    0x2d7b: v2d7b = SHA3 v2d79(0x0), v2d78(0x40)
    0x2d7e: SSTORE v2d7b, v2d3b_0
    0x2d80: v2d80(0x2dd1) = CONST 
    0x2d84: v2d84(0x6) = CONST 
    0x2d86: v2d86(0x0) = CONST 
    0x2d89: v2d89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d9e: v2d9e = AND v2d89(0xffffffffffffffffffffffffffffffffffffffff), va7e
    0x2d9f: v2d9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2db4: v2db4 = AND v2d9f(0xffffffffffffffffffffffffffffffffffffffff), v2d9e
    0x2db6: MSTORE v2d86(0x0), v2db4
    0x2db7: v2db7(0x20) = CONST 
    0x2db9: v2db9(0x20) = ADD v2db7(0x20), v2d86(0x0)
    0x2dbc: MSTORE v2db9(0x20), v2d84(0x6)
    0x2dbd: v2dbd(0x20) = CONST 
    0x2dbf: v2dbf(0x40) = ADD v2dbd(0x20), v2db9(0x20)
    0x2dc0: v2dc0(0x0) = CONST 
    0x2dc2: v2dc2 = SHA3 v2dc0(0x0), v2dbf(0x40)
    0x2dc3: v2dc3 = SLOAD v2dc2
    0x2dc4: v2dc4(0xc5b) = CONST 
    0x2dca: v2dca(0xffffffff) = CONST 
    0x2dcf: v2dcf(0xc5b) = AND v2dca(0xffffffff), v2dc4(0xc5b)
    0x2dd0: v2dd0_0 = CALLPRIVATE v2dcf(0xc5b), va87, v2dc3, v2d80(0x2dd1)

    Begin block 0x2dd1
    prev=[0x2d3c], succ=[0xa95]
    =================================
    0x2dd2: v2dd2(0x6) = CONST 
    0x2dd4: v2dd4(0x0) = CONST 
    0x2dd7: v2dd7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2dec: v2dec = AND v2dd7(0xffffffffffffffffffffffffffffffffffffffff), va7e
    0x2ded: v2ded(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e02: v2e02 = AND v2ded(0xffffffffffffffffffffffffffffffffffffffff), v2dec
    0x2e04: MSTORE v2dd4(0x0), v2e02
    0x2e05: v2e05(0x20) = CONST 
    0x2e07: v2e07(0x20) = ADD v2e05(0x20), v2dd4(0x0)
    0x2e0a: MSTORE v2e07(0x20), v2dd2(0x6)
    0x2e0b: v2e0b(0x20) = CONST 
    0x2e0d: v2e0d(0x40) = ADD v2e0b(0x20), v2e07(0x20)
    0x2e0e: v2e0e(0x0) = CONST 
    0x2e10: v2e10 = SHA3 v2e0e(0x0), v2e0d(0x40)
    0x2e13: SSTORE v2e10, v2dd0_0
    0x2e16: v2e16(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e2b: v2e2b = AND v2e16(0xffffffffffffffffffffffffffffffffffffffff), va7e
    0x2e2c: v2e2c = CALLER 
    0x2e2d: v2e2d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e42: v2e42 = AND v2e2d(0xffffffffffffffffffffffffffffffffffffffff), v2e2c
    0x2e43: v2e43(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x2e65: v2e65(0x40) = CONST 
    0x2e67: v2e67 = MLOAD v2e65(0x40)
    0x2e6b: MSTORE v2e67, va87
    0x2e6c: v2e6c(0x20) = CONST 
    0x2e6e: v2e6e = ADD v2e6c(0x20), v2e67
    0x2e72: v2e72(0x40) = CONST 
    0x2e74: v2e74 = MLOAD v2e72(0x40)
    0x2e77: v2e77 = SUB v2e6e, v2e74
    0x2e79: LOG3 v2e74, v2e77, v2e43(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v2e42, v2e2b
    0x2e7a: v2e7a(0x1) = CONST 
    0x2e82: JUMP va61(0xa95)

    Begin block 0xa95
    prev=[0x2dd1], succ=[]
    =================================
    0xa96: va96(0x40) = CONST 
    0xa98: va98 = MLOAD va96(0x40)
    0xa9b: va9b = ISZERO v2e7a(0x1)
    0xa9c: va9c = ISZERO va9b
    0xa9d: va9d = ISZERO va9c
    0xa9e: va9e = ISZERO va9d
    0xaa0: MSTORE va98, va9e
    0xaa1: vaa1(0x20) = CONST 
    0xaa3: vaa3 = ADD vaa1(0x20), va98
    0xaa7: vaa7(0x40) = CONST 
    0xaa9: vaa9 = MLOAD vaa7(0x40)
    0xaac: vaac = SUB vaa3, vaa9
    0xaae: RETURN vaa9, vaac

}

function addSupport(address)() public {
    Begin block 0xaaf
    prev=[], succ=[0xab6, 0xaba]
    =================================
    0xab0: vab0 = CALLVALUE 
    0xab1: vab1 = ISZERO vab0
    0xab2: vab2(0xaba) = CONST 
    0xab5: JUMPI vab2(0xaba), vab1

    Begin block 0xab6
    prev=[0xaaf], succ=[]
    =================================
    0xab6: vab6(0x0) = CONST 
    0xab9: REVERT vab6(0x0), vab6(0x0)

    Begin block 0xaba
    prev=[0xaaf], succ=[0x2e83]
    =================================
    0xabb: vabb(0xae6) = CONST 
    0xabe: vabe(0x4) = CONST 
    0xac2: vac2 = CALLDATALOAD vabe(0x4)
    0xac3: vac3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xad8: vad8 = AND vac3(0xffffffffffffffffffffffffffffffffffffffff), vac2
    0xada: vada(0x20) = CONST 
    0xadc: vadc(0x24) = ADD vada(0x20), vabe(0x4)
    0xae2: vae2(0x2e83) = CONST 
    0xae5: JUMP vae2(0x2e83)

    Begin block 0x2e83
    prev=[0xaba], succ=[0x2edb, 0x2edf]
    =================================
    0x2e84: v2e84(0x1) = CONST 
    0x2e86: v2e86(0x0) = CONST 
    0x2e89: v2e89 = SLOAD v2e84(0x1)
    0x2e8b: v2e8b(0x100) = CONST 
    0x2e8e: v2e8e(0x1) = EXP v2e8b(0x100), v2e86(0x0)
    0x2e90: v2e90 = DIV v2e89, v2e8e(0x1)
    0x2e91: v2e91(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ea6: v2ea6 = AND v2e91(0xffffffffffffffffffffffffffffffffffffffff), v2e90
    0x2ea7: v2ea7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ebc: v2ebc = AND v2ea7(0xffffffffffffffffffffffffffffffffffffffff), v2ea6
    0x2ebd: v2ebd = CALLER 
    0x2ebe: v2ebe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ed3: v2ed3 = AND v2ebe(0xffffffffffffffffffffffffffffffffffffffff), v2ebd
    0x2ed4: v2ed4 = EQ v2ed3, v2ebc
    0x2ed5: v2ed5 = ISZERO v2ed4
    0x2ed6: v2ed6 = ISZERO v2ed5
    0x2ed7: v2ed7(0x2edf) = CONST 
    0x2eda: JUMPI v2ed7(0x2edf), v2ed6

    Begin block 0x2edb
    prev=[0x2e83], succ=[]
    =================================
    0x2edb: v2edb(0x0) = CONST 
    0x2ede: REVERT v2edb(0x0), v2edb(0x0)

    Begin block 0x2edf
    prev=[0x2e83], succ=[0x2f17, 0x2f1b]
    =================================
    0x2ee0: v2ee0(0x0) = CONST 
    0x2ee2: v2ee2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ef7: v2ef7(0x0) = AND v2ee2(0xffffffffffffffffffffffffffffffffffffffff), v2ee0(0x0)
    0x2ef9: v2ef9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f0e: v2f0e = AND v2ef9(0xffffffffffffffffffffffffffffffffffffffff), vad8
    0x2f0f: v2f0f = EQ v2f0e, v2ef7(0x0)
    0x2f10: v2f10 = ISZERO v2f0f
    0x2f11: v2f11 = ISZERO v2f10
    0x2f12: v2f12 = ISZERO v2f11
    0x2f13: v2f13(0x2f1b) = CONST 
    0x2f16: JUMPI v2f13(0x2f1b), v2f12

    Begin block 0x2f17
    prev=[0x2edf], succ=[]
    =================================
    0x2f17: v2f17(0x0) = CONST 
    0x2f1a: REVERT v2f17(0x0), v2f17(0x0)

    Begin block 0x2f1b
    prev=[0x2edf], succ=[0x2f74, 0x2f78]
    =================================
    0x2f1c: v2f1c(0x1) = CONST 
    0x2f1e: v2f1e(0x0) = CONST 
    0x2f21: v2f21 = SLOAD v2f1c(0x1)
    0x2f23: v2f23(0x100) = CONST 
    0x2f26: v2f26(0x1) = EXP v2f23(0x100), v2f1e(0x0)
    0x2f28: v2f28 = DIV v2f21, v2f26(0x1)
    0x2f29: v2f29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f3e: v2f3e = AND v2f29(0xffffffffffffffffffffffffffffffffffffffff), v2f28
    0x2f3f: v2f3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f54: v2f54 = AND v2f3f(0xffffffffffffffffffffffffffffffffffffffff), v2f3e
    0x2f56: v2f56(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f6b: v2f6b = AND v2f56(0xffffffffffffffffffffffffffffffffffffffff), vad8
    0x2f6c: v2f6c = EQ v2f6b, v2f54
    0x2f6d: v2f6d = ISZERO v2f6c
    0x2f6e: v2f6e = ISZERO v2f6d
    0x2f6f: v2f6f = ISZERO v2f6e
    0x2f70: v2f70(0x2f78) = CONST 
    0x2f73: JUMPI v2f70(0x2f78), v2f6f

    Begin block 0x2f74
    prev=[0x2f1b], succ=[]
    =================================
    0x2f74: v2f74(0x0) = CONST 
    0x2f77: REVERT v2f74(0x0), v2f74(0x0)

    Begin block 0x2f78
    prev=[0x2f1b], succ=[0x2fcd, 0x2fd1]
    =================================
    0x2f79: v2f79(0x3) = CONST 
    0x2f7b: v2f7b(0x0) = CONST 
    0x2f7e: v2f7e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f93: v2f93 = AND v2f7e(0xffffffffffffffffffffffffffffffffffffffff), vad8
    0x2f94: v2f94(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fa9: v2fa9 = AND v2f94(0xffffffffffffffffffffffffffffffffffffffff), v2f93
    0x2fab: MSTORE v2f7b(0x0), v2fa9
    0x2fac: v2fac(0x20) = CONST 
    0x2fae: v2fae(0x20) = ADD v2fac(0x20), v2f7b(0x0)
    0x2fb1: MSTORE v2fae(0x20), v2f79(0x3)
    0x2fb2: v2fb2(0x20) = CONST 
    0x2fb4: v2fb4(0x40) = ADD v2fb2(0x20), v2fae(0x20)
    0x2fb5: v2fb5(0x0) = CONST 
    0x2fb7: v2fb7 = SHA3 v2fb5(0x0), v2fb4(0x40)
    0x2fb8: v2fb8(0x0) = CONST 
    0x2fbb: v2fbb = SLOAD v2fb7
    0x2fbd: v2fbd(0x100) = CONST 
    0x2fc0: v2fc0(0x1) = EXP v2fbd(0x100), v2fb8(0x0)
    0x2fc2: v2fc2 = DIV v2fbb, v2fc0(0x1)
    0x2fc3: v2fc3(0xff) = CONST 
    0x2fc5: v2fc5 = AND v2fc3(0xff), v2fc2
    0x2fc6: v2fc6 = ISZERO v2fc5
    0x2fc7: v2fc7 = ISZERO v2fc6
    0x2fc8: v2fc8 = ISZERO v2fc7
    0x2fc9: v2fc9(0x2fd1) = CONST 
    0x2fcc: JUMPI v2fc9(0x2fd1), v2fc8

    Begin block 0x2fcd
    prev=[0x2f78], succ=[]
    =================================
    0x2fcd: v2fcd(0x0) = CONST 
    0x2fd0: REVERT v2fcd(0x0), v2fcd(0x0)

    Begin block 0x2fd1
    prev=[0x2f78], succ=[0xae6]
    =================================
    0x2fd2: v2fd2(0x1) = CONST 
    0x2fd4: v2fd4(0x3) = CONST 
    0x2fd6: v2fd6(0x0) = CONST 
    0x2fd9: v2fd9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fee: v2fee = AND v2fd9(0xffffffffffffffffffffffffffffffffffffffff), vad8
    0x2fef: v2fef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3004: v3004 = AND v2fef(0xffffffffffffffffffffffffffffffffffffffff), v2fee
    0x3006: MSTORE v2fd6(0x0), v3004
    0x3007: v3007(0x20) = CONST 
    0x3009: v3009(0x20) = ADD v3007(0x20), v2fd6(0x0)
    0x300c: MSTORE v3009(0x20), v2fd4(0x3)
    0x300d: v300d(0x20) = CONST 
    0x300f: v300f(0x40) = ADD v300d(0x20), v3009(0x20)
    0x3010: v3010(0x0) = CONST 
    0x3012: v3012 = SHA3 v3010(0x0), v300f(0x40)
    0x3013: v3013(0x0) = CONST 
    0x3015: v3015(0x100) = CONST 
    0x3018: v3018(0x1) = EXP v3015(0x100), v3013(0x0)
    0x301a: v301a = SLOAD v3012
    0x301c: v301c(0xff) = CONST 
    0x301e: v301e(0xff) = MUL v301c(0xff), v3018(0x1)
    0x301f: v301f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v301e(0xff)
    0x3020: v3020 = AND v301f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v301a
    0x3023: v3023(0x0) = ISZERO v2fd2(0x1)
    0x3024: v3024(0x1) = ISZERO v3023(0x0)
    0x3025: v3025(0x1) = MUL v3024(0x1), v3018(0x1)
    0x3026: v3026 = OR v3025(0x1), v3020
    0x3028: SSTORE v3012, v3026
    0x302b: v302b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3040: v3040 = AND v302b(0xffffffffffffffffffffffffffffffffffffffff), vad8
    0x3041: v3041(0x6aedf1d160e0b4c37e6411c49afda196511329e9a8c7dfd863cdccc1ec9bf806) = CONST 
    0x3062: v3062(0x40) = CONST 
    0x3064: v3064 = MLOAD v3062(0x40)
    0x3065: v3065(0x40) = CONST 
    0x3067: v3067 = MLOAD v3065(0x40)
    0x306a: v306a = SUB v3064, v3067
    0x306c: LOG2 v3067, v306a, v3041(0x6aedf1d160e0b4c37e6411c49afda196511329e9a8c7dfd863cdccc1ec9bf806), v3040
    0x306e: JUMP vabb(0xae6)

    Begin block 0xae6
    prev=[0x2fd1], succ=[]
    =================================
    0xae7: STOP 

}

function state()() public {
    Begin block 0xae8
    prev=[], succ=[0xaef, 0xaf3]
    =================================
    0xae9: vae9 = CALLVALUE 
    0xaea: vaea = ISZERO vae9
    0xaeb: vaeb(0xaf3) = CONST 
    0xaee: JUMPI vaeb(0xaf3), vaea

    Begin block 0xaef
    prev=[0xae8], succ=[]
    =================================
    0xaef: vaef(0x0) = CONST 
    0xaf2: REVERT vaef(0x0), vaef(0x0)

    Begin block 0xaf3
    prev=[0xae8], succ=[0x306f]
    =================================
    0xaf4: vaf4(0xafb) = CONST 
    0xaf7: vaf7(0x306f) = CONST 
    0xafa: JUMP vaf7(0x306f)

    Begin block 0x306f
    prev=[0xaf3], succ=[0xafb]
    =================================
    0x3070: v3070(0x7) = CONST 
    0x3072: v3072(0x0) = CONST 
    0x3075: v3075 = SLOAD v3070(0x7)
    0x3077: v3077(0x100) = CONST 
    0x307a: v307a(0x1) = EXP v3077(0x100), v3072(0x0)
    0x307c: v307c = DIV v3075, v307a(0x1)
    0x307d: v307d(0xff) = CONST 
    0x307f: v307f = AND v307d(0xff), v307c
    0x3081: JUMP vaf4(0xafb)

    Begin block 0xafb
    prev=[0x306f], succ=[0xb0a, 0xb0b]
    =================================
    0xafc: vafc(0x40) = CONST 
    0xafe: vafe = MLOAD vafc(0x40)
    0xb01: vb01(0x3) = CONST 
    0xb04: vb04 = GT v307f, vb01(0x3)
    0xb05: vb05 = ISZERO vb04
    0xb06: vb06(0xb0b) = CONST 
    0xb09: JUMPI vb06(0xb0b), vb05

    Begin block 0xb0a
    prev=[0xafb], succ=[]
    =================================
    0xb0a: THROW 

    Begin block 0xb0b
    prev=[0xafb], succ=[]
    =================================
    0xb0c: vb0c(0xff) = CONST 
    0xb0e: vb0e = AND vb0c(0xff), v307f
    0xb10: MSTORE vafe, vb0e
    0xb11: vb11(0x20) = CONST 
    0xb13: vb13 = ADD vb11(0x20), vafe
    0xb17: vb17(0x40) = CONST 
    0xb19: vb19 = MLOAD vb17(0x40)
    0xb1c: vb1c = SUB vb13, vb19
    0xb1e: RETURN vb19, vb1c

}

function allowance(address,address)() public {
    Begin block 0xb1f
    prev=[], succ=[0xb26, 0xb2a]
    =================================
    0xb20: vb20 = CALLVALUE 
    0xb21: vb21 = ISZERO vb20
    0xb22: vb22(0xb2a) = CONST 
    0xb25: JUMPI vb22(0xb2a), vb21

    Begin block 0xb26
    prev=[0xb1f], succ=[]
    =================================
    0xb26: vb26(0x0) = CONST 
    0xb29: REVERT vb26(0x0), vb26(0x0)

    Begin block 0xb2a
    prev=[0xb1f], succ=[0x3082]
    =================================
    0xb2b: vb2b(0xb75) = CONST 
    0xb2e: vb2e(0x4) = CONST 
    0xb32: vb32 = CALLDATALOAD vb2e(0x4)
    0xb33: vb33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb48: vb48 = AND vb33(0xffffffffffffffffffffffffffffffffffffffff), vb32
    0xb4a: vb4a(0x20) = CONST 
    0xb4c: vb4c(0x24) = ADD vb4a(0x20), vb2e(0x4)
    0xb51: vb51 = CALLDATALOAD vb4c(0x24)
    0xb52: vb52(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb67: vb67 = AND vb52(0xffffffffffffffffffffffffffffffffffffffff), vb51
    0xb69: vb69(0x20) = CONST 
    0xb6b: vb6b(0x44) = ADD vb69(0x20), vb4c(0x24)
    0xb71: vb71(0x3082) = CONST 
    0xb74: JUMP vb71(0x3082)

    Begin block 0x3082
    prev=[0xb2a], succ=[0xb75]
    =================================
    0x3083: v3083(0x0) = CONST 
    0x3085: v3085(0xf) = CONST 
    0x3087: v3087(0x0) = CONST 
    0x308a: v308a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x309f: v309f = AND v308a(0xffffffffffffffffffffffffffffffffffffffff), vb48
    0x30a0: v30a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30b5: v30b5 = AND v30a0(0xffffffffffffffffffffffffffffffffffffffff), v309f
    0x30b7: MSTORE v3087(0x0), v30b5
    0x30b8: v30b8(0x20) = CONST 
    0x30ba: v30ba(0x20) = ADD v30b8(0x20), v3087(0x0)
    0x30bd: MSTORE v30ba(0x20), v3085(0xf)
    0x30be: v30be(0x20) = CONST 
    0x30c0: v30c0(0x40) = ADD v30be(0x20), v30ba(0x20)
    0x30c1: v30c1(0x0) = CONST 
    0x30c3: v30c3 = SHA3 v30c1(0x0), v30c0(0x40)
    0x30c4: v30c4(0x0) = CONST 
    0x30c7: v30c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30dc: v30dc = AND v30c7(0xffffffffffffffffffffffffffffffffffffffff), vb67
    0x30dd: v30dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30f2: v30f2 = AND v30dd(0xffffffffffffffffffffffffffffffffffffffff), v30dc
    0x30f4: MSTORE v30c4(0x0), v30f2
    0x30f5: v30f5(0x20) = CONST 
    0x30f7: v30f7(0x20) = ADD v30f5(0x20), v30c4(0x0)
    0x30fa: MSTORE v30f7(0x20), v30c3
    0x30fb: v30fb(0x20) = CONST 
    0x30fd: v30fd(0x40) = ADD v30fb(0x20), v30f7(0x20)
    0x30fe: v30fe(0x0) = CONST 
    0x3100: v3100 = SHA3 v30fe(0x0), v30fd(0x40)
    0x3101: v3101 = SLOAD v3100
    0x3108: JUMP vb2b(0xb75)

    Begin block 0xb75
    prev=[0x3082], succ=[]
    =================================
    0xb76: vb76(0x40) = CONST 
    0xb78: vb78 = MLOAD vb76(0x40)
    0xb7c: MSTORE vb78, v3101
    0xb7d: vb7d(0x20) = CONST 
    0xb7f: vb7f = ADD vb7d(0x20), vb78
    0xb83: vb83(0x40) = CONST 
    0xb85: vb85 = MLOAD vb83(0x40)
    0xb88: vb88 = SUB vb7f, vb85
    0xb8a: RETURN vb85, vb88

}

function pendingOwner()() public {
    Begin block 0xb8b
    prev=[], succ=[0xb92, 0xb96]
    =================================
    0xb8c: vb8c = CALLVALUE 
    0xb8d: vb8d = ISZERO vb8c
    0xb8e: vb8e(0xb96) = CONST 
    0xb91: JUMPI vb8e(0xb96), vb8d

    Begin block 0xb92
    prev=[0xb8b], succ=[]
    =================================
    0xb92: vb92(0x0) = CONST 
    0xb95: REVERT vb92(0x0), vb92(0x0)

    Begin block 0xb96
    prev=[0xb8b], succ=[0x3109]
    =================================
    0xb97: vb97(0xb9e) = CONST 
    0xb9a: vb9a(0x3109) = CONST 
    0xb9d: JUMP vb9a(0x3109)

    Begin block 0x3109
    prev=[0xb96], succ=[0xb9e]
    =================================
    0x310a: v310a(0x2) = CONST 
    0x310c: v310c(0x0) = CONST 
    0x310f: v310f = SLOAD v310a(0x2)
    0x3111: v3111(0x100) = CONST 
    0x3114: v3114(0x1) = EXP v3111(0x100), v310c(0x0)
    0x3116: v3116 = DIV v310f, v3114(0x1)
    0x3117: v3117(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x312c: v312c = AND v3117(0xffffffffffffffffffffffffffffffffffffffff), v3116
    0x312e: JUMP vb97(0xb9e)

    Begin block 0xb9e
    prev=[0x3109], succ=[]
    =================================
    0xb9f: vb9f(0x40) = CONST 
    0xba1: vba1 = MLOAD vb9f(0x40)
    0xba4: vba4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbb9: vbb9 = AND vba4(0xffffffffffffffffffffffffffffffffffffffff), v312c
    0xbba: vbba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbcf: vbcf = AND vbba(0xffffffffffffffffffffffffffffffffffffffff), vbb9
    0xbd1: MSTORE vba1, vbcf
    0xbd2: vbd2(0x20) = CONST 
    0xbd4: vbd4 = ADD vbd2(0x20), vba1
    0xbd8: vbd8(0x40) = CONST 
    0xbda: vbda = MLOAD vbd8(0x40)
    0xbdd: vbdd = SUB vbd4, vbda
    0xbdf: RETURN vbda, vbdd

}

function transferOwnership(address)() public {
    Begin block 0xbe0
    prev=[], succ=[0xbe7, 0xbeb]
    =================================
    0xbe1: vbe1 = CALLVALUE 
    0xbe2: vbe2 = ISZERO vbe1
    0xbe3: vbe3(0xbeb) = CONST 
    0xbe6: JUMPI vbe3(0xbeb), vbe2

    Begin block 0xbe7
    prev=[0xbe0], succ=[]
    =================================
    0xbe7: vbe7(0x0) = CONST 
    0xbea: REVERT vbe7(0x0), vbe7(0x0)

    Begin block 0xbeb
    prev=[0xbe0], succ=[0x312f]
    =================================
    0xbec: vbec(0xc17) = CONST 
    0xbef: vbef(0x4) = CONST 
    0xbf3: vbf3 = CALLDATALOAD vbef(0x4)
    0xbf4: vbf4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc09: vc09 = AND vbf4(0xffffffffffffffffffffffffffffffffffffffff), vbf3
    0xc0b: vc0b(0x20) = CONST 
    0xc0d: vc0d(0x24) = ADD vc0b(0x20), vbef(0x4)
    0xc13: vc13(0x312f) = CONST 
    0xc16: JUMP vc13(0x312f)

    Begin block 0x312f
    prev=[0xbeb], succ=[0x3187, 0x318b]
    =================================
    0x3130: v3130(0x1) = CONST 
    0x3132: v3132(0x0) = CONST 
    0x3135: v3135 = SLOAD v3130(0x1)
    0x3137: v3137(0x100) = CONST 
    0x313a: v313a(0x1) = EXP v3137(0x100), v3132(0x0)
    0x313c: v313c = DIV v3135, v313a(0x1)
    0x313d: v313d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3152: v3152 = AND v313d(0xffffffffffffffffffffffffffffffffffffffff), v313c
    0x3153: v3153(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3168: v3168 = AND v3153(0xffffffffffffffffffffffffffffffffffffffff), v3152
    0x3169: v3169 = CALLER 
    0x316a: v316a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x317f: v317f = AND v316a(0xffffffffffffffffffffffffffffffffffffffff), v3169
    0x3180: v3180 = EQ v317f, v3168
    0x3181: v3181 = ISZERO v3180
    0x3182: v3182 = ISZERO v3181
    0x3183: v3183(0x318b) = CONST 
    0x3186: JUMPI v3183(0x318b), v3182

    Begin block 0x3187
    prev=[0x312f], succ=[]
    =================================
    0x3187: v3187(0x0) = CONST 
    0x318a: REVERT v3187(0x0), v3187(0x0)

    Begin block 0x318b
    prev=[0x312f], succ=[0x31c3, 0x31c7]
    =================================
    0x318c: v318c(0x0) = CONST 
    0x318e: v318e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31a3: v31a3(0x0) = AND v318e(0xffffffffffffffffffffffffffffffffffffffff), v318c(0x0)
    0x31a5: v31a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31ba: v31ba = AND v31a5(0xffffffffffffffffffffffffffffffffffffffff), vc09
    0x31bb: v31bb = EQ v31ba, v31a3(0x0)
    0x31bc: v31bc = ISZERO v31bb
    0x31bd: v31bd = ISZERO v31bc
    0x31be: v31be = ISZERO v31bd
    0x31bf: v31bf(0x31c7) = CONST 
    0x31c2: JUMPI v31bf(0x31c7), v31be

    Begin block 0x31c3
    prev=[0x318b], succ=[]
    =================================
    0x31c3: v31c3(0x0) = CONST 
    0x31c6: REVERT v31c3(0x0), v31c3(0x0)

    Begin block 0x31c7
    prev=[0x318b], succ=[0xc17]
    =================================
    0x31c9: v31c9(0x2) = CONST 
    0x31cb: v31cb(0x0) = CONST 
    0x31cd: v31cd(0x100) = CONST 
    0x31d0: v31d0(0x1) = EXP v31cd(0x100), v31cb(0x0)
    0x31d2: v31d2 = SLOAD v31c9(0x2)
    0x31d4: v31d4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31e9: v31e9(0xffffffffffffffffffffffffffffffffffffffff) = MUL v31d4(0xffffffffffffffffffffffffffffffffffffffff), v31d0(0x1)
    0x31ea: v31ea(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v31e9(0xffffffffffffffffffffffffffffffffffffffff)
    0x31eb: v31eb = AND v31ea(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v31d2
    0x31ee: v31ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3203: v3203 = AND v31ee(0xffffffffffffffffffffffffffffffffffffffff), vc09
    0x3204: v3204 = MUL v3203, v31d0(0x1)
    0x3205: v3205 = OR v3204, v31eb
    0x3207: SSTORE v31c9(0x2), v3205
    0x320a: JUMP vbec(0xc17)

    Begin block 0xc17
    prev=[0x31c7], succ=[]
    =================================
    0xc18: STOP 

}

function tokensPerEther()() public {
    Begin block 0xc19
    prev=[], succ=[0xc20, 0xc24]
    =================================
    0xc1a: vc1a = CALLVALUE 
    0xc1b: vc1b = ISZERO vc1a
    0xc1c: vc1c(0xc24) = CONST 
    0xc1f: JUMPI vc1c(0xc24), vc1b

    Begin block 0xc20
    prev=[0xc19], succ=[]
    =================================
    0xc20: vc20(0x0) = CONST 
    0xc23: REVERT vc20(0x0), vc20(0x0)

    Begin block 0xc24
    prev=[0xc19], succ=[0x320b]
    =================================
    0xc25: vc25(0xc2c) = CONST 
    0xc28: vc28(0x320b) = CONST 
    0xc2b: JUMP vc28(0x320b)

    Begin block 0x320b
    prev=[0xc24], succ=[0xc2c]
    =================================
    0x320c: v320c(0xa) = CONST 
    0x320e: v320e = SLOAD v320c(0xa)
    0x3210: JUMP vc25(0xc2c)

    Begin block 0xc2c
    prev=[0x320b], succ=[]
    =================================
    0xc2d: vc2d(0x40) = CONST 
    0xc2f: vc2f = MLOAD vc2d(0x40)
    0xc33: MSTORE vc2f, v320e
    0xc34: vc34(0x20) = CONST 
    0xc36: vc36 = ADD vc34(0x20), vc2f
    0xc3a: vc3a(0x40) = CONST 
    0xc3c: vc3c = MLOAD vc3a(0x40)
    0xc3f: vc3f = SUB vc36, vc3c
    0xc41: RETURN vc3c, vc3f

}

function 0xc42(vc42arg0, vc42arg1, vc42arg2) private {
    Begin block 0xc42
    prev=[], succ=[0xc4f, 0xc50]
    =================================
    0xc43: vc43(0x0) = CONST 
    0xc47: vc47 = GT vc42arg0, vc42arg1
    0xc48: vc48 = ISZERO vc47
    0xc49: vc49 = ISZERO vc48
    0xc4a: vc4a = ISZERO vc49
    0xc4b: vc4b(0xc50) = CONST 
    0xc4e: JUMPI vc4b(0xc50), vc4a

    Begin block 0xc4f
    prev=[0xc42], succ=[]
    =================================
    0xc4f: THROW 

    Begin block 0xc50
    prev=[0xc42], succ=[]
    =================================
    0xc53: vc53 = SUB vc42arg1, vc42arg0
    0xc5a: RETURNPRIVATE vc42arg2, vc53

}

function 0xc5b(vc5barg0, vc5barg1, vc5barg2) private {
    Begin block 0xc5b
    prev=[], succ=[0xc6e, 0xc6f]
    =================================
    0xc5c: vc5c(0x0) = CONST 
    0xc61: vc61 = ADD vc5barg1, vc5barg0
    0xc66: vc66 = LT vc61, vc5barg1
    0xc67: vc67 = ISZERO vc66
    0xc68: vc68 = ISZERO vc67
    0xc69: vc69 = ISZERO vc68
    0xc6a: vc6a(0xc6f) = CONST 
    0xc6d: JUMPI vc6a(0xc6f), vc69

    Begin block 0xc6e
    prev=[0xc5b], succ=[]
    =================================
    0xc6e: THROW 

    Begin block 0xc6f
    prev=[0xc5b], succ=[]
    =================================
    0xc78: RETURNPRIVATE vc5barg2, vc61

}

function 0xc79(vc79arg0) private {
    Begin block 0xc79
    prev=[], succ=[0xc86, 0xc87]
    =================================
    0xc7a: vc7a(0x0) = CONST 
    0xc7c: vc7c(0x3) = CONST 
    0xc80: vc80(0x0) = GT vc7c(0x3), vc7c(0x3)
    0xc81: vc81(0x1) = ISZERO vc80(0x0)
    0xc82: vc82(0xc87) = CONST 
    0xc85: JUMPI vc82(0xc87), vc81(0x1)

    Begin block 0xc86
    prev=[0xc79], succ=[]
    =================================
    0xc86: THROW 

    Begin block 0xc87
    prev=[0xc79], succ=[0xca1, 0xca2]
    =================================
    0xc88: vc88(0x7) = CONST 
    0xc8a: vc8a(0x0) = CONST 
    0xc8d: vc8d = SLOAD vc88(0x7)
    0xc8f: vc8f(0x100) = CONST 
    0xc92: vc92(0x1) = EXP vc8f(0x100), vc8a(0x0)
    0xc94: vc94 = DIV vc8d, vc92(0x1)
    0xc95: vc95(0xff) = CONST 
    0xc97: vc97 = AND vc95(0xff), vc94
    0xc98: vc98(0x3) = CONST 
    0xc9b: vc9b = GT vc97, vc98(0x3)
    0xc9c: vc9c = ISZERO vc9b
    0xc9d: vc9d(0xca2) = CONST 
    0xca0: JUMPI vc9d(0xca2), vc9c

    Begin block 0xca1
    prev=[0xc87], succ=[]
    =================================
    0xca1: THROW 

    Begin block 0xca2
    prev=[0xc87], succ=[0xcaa, 0xcae]
    =================================
    0xca3: vca3 = EQ vc97, vc7c(0x3)
    0xca4: vca4 = ISZERO vca3
    0xca5: vca5 = ISZERO vca4
    0xca6: vca6(0xcae) = CONST 
    0xca9: JUMPI vca6(0xcae), vca5

    Begin block 0xcaa
    prev=[0xca2], succ=[]
    =================================
    0xcaa: vcaa(0x0) = CONST 
    0xcad: REVERT vcaa(0x0), vcaa(0x0)

    Begin block 0xcae
    prev=[0xca2], succ=[0xcf8, 0xcfc]
    =================================
    0xcaf: vcaf(0x0) = CONST 
    0xcb1: vcb1(0x6) = CONST 
    0xcb3: vcb3(0x0) = CONST 
    0xcb5: vcb5 = CALLER 
    0xcb6: vcb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xccb: vccb = AND vcb6(0xffffffffffffffffffffffffffffffffffffffff), vcb5
    0xccc: vccc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce1: vce1 = AND vccc(0xffffffffffffffffffffffffffffffffffffffff), vccb
    0xce3: MSTORE vcb3(0x0), vce1
    0xce4: vce4(0x20) = CONST 
    0xce6: vce6(0x20) = ADD vce4(0x20), vcb3(0x0)
    0xce9: MSTORE vce6(0x20), vcb1(0x6)
    0xcea: vcea(0x20) = CONST 
    0xcec: vcec(0x40) = ADD vcea(0x20), vce6(0x20)
    0xced: vced(0x0) = CONST 
    0xcef: vcef = SHA3 vced(0x0), vcec(0x40)
    0xcf0: vcf0 = SLOAD vcef
    0xcf1: vcf1 = GT vcf0, vcaf(0x0)
    0xcf2: vcf2 = ISZERO vcf1
    0xcf3: vcf3 = ISZERO vcf2
    0xcf4: vcf4(0xcfc) = CONST 
    0xcf7: JUMPI vcf4(0xcfc), vcf3

    Begin block 0xcf8
    prev=[0xcae], succ=[]
    =================================
    0xcf8: vcf8(0x0) = CONST 
    0xcfb: REVERT vcf8(0x0), vcf8(0x0)

    Begin block 0xcfc
    prev=[0xcae], succ=[0xd90]
    =================================
    0xcfd: vcfd(0x6) = CONST 
    0xcff: vcff(0x0) = CONST 
    0xd01: vd01 = CALLER 
    0xd02: vd02(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd17: vd17 = AND vd02(0xffffffffffffffffffffffffffffffffffffffff), vd01
    0xd18: vd18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd2d: vd2d = AND vd18(0xffffffffffffffffffffffffffffffffffffffff), vd17
    0xd2f: MSTORE vcff(0x0), vd2d
    0xd30: vd30(0x20) = CONST 
    0xd32: vd32(0x20) = ADD vd30(0x20), vcff(0x0)
    0xd35: MSTORE vd32(0x20), vcfd(0x6)
    0xd36: vd36(0x20) = CONST 
    0xd38: vd38(0x40) = ADD vd36(0x20), vd32(0x20)
    0xd39: vd39(0x0) = CONST 
    0xd3b: vd3b = SHA3 vd39(0x0), vd38(0x40)
    0xd3c: vd3c = SLOAD vd3b
    0xd3f: vd3f(0xd90) = CONST 
    0xd43: vd43(0x6) = CONST 
    0xd45: vd45(0x0) = CONST 
    0xd47: vd47 = CALLER 
    0xd48: vd48(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd5d: vd5d = AND vd48(0xffffffffffffffffffffffffffffffffffffffff), vd47
    0xd5e: vd5e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd73: vd73 = AND vd5e(0xffffffffffffffffffffffffffffffffffffffff), vd5d
    0xd75: MSTORE vd45(0x0), vd73
    0xd76: vd76(0x20) = CONST 
    0xd78: vd78(0x20) = ADD vd76(0x20), vd45(0x0)
    0xd7b: MSTORE vd78(0x20), vd43(0x6)
    0xd7c: vd7c(0x20) = CONST 
    0xd7e: vd7e(0x40) = ADD vd7c(0x20), vd78(0x20)
    0xd7f: vd7f(0x0) = CONST 
    0xd81: vd81 = SHA3 vd7f(0x0), vd7e(0x40)
    0xd82: vd82 = SLOAD vd81
    0xd83: vd83(0xc42) = CONST 
    0xd89: vd89(0xffffffff) = CONST 
    0xd8e: vd8e(0xc42) = AND vd89(0xffffffff), vd83(0xc42)
    0xd8f: vd8f_0 = CALLPRIVATE vd8e(0xc42), vd3c, vd82, vd3f(0xd90)

    Begin block 0xd90
    prev=[0xcfc], succ=[0xde8]
    =================================
    0xd91: vd91(0x6) = CONST 
    0xd93: vd93(0x0) = CONST 
    0xd95: vd95 = CALLER 
    0xd96: vd96(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdab: vdab = AND vd96(0xffffffffffffffffffffffffffffffffffffffff), vd95
    0xdac: vdac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdc1: vdc1 = AND vdac(0xffffffffffffffffffffffffffffffffffffffff), vdab
    0xdc3: MSTORE vd93(0x0), vdc1
    0xdc4: vdc4(0x20) = CONST 
    0xdc6: vdc6(0x20) = ADD vdc4(0x20), vd93(0x0)
    0xdc9: MSTORE vdc6(0x20), vd91(0x6)
    0xdca: vdca(0x20) = CONST 
    0xdcc: vdcc(0x40) = ADD vdca(0x20), vdc6(0x20)
    0xdcd: vdcd(0x0) = CONST 
    0xdcf: vdcf = SHA3 vdcd(0x0), vdcc(0x40)
    0xdd2: SSTORE vdcf, vd8f_0
    0xdd4: vdd4(0xde8) = CONST 
    0xdd8: vdd8(0x0) = CONST 
    0xdda: vdda = SLOAD vdd8(0x0)
    0xddb: vddb(0xc42) = CONST 
    0xde1: vde1(0xffffffff) = CONST 
    0xde6: vde6(0xc42) = AND vde1(0xffffffff), vddb(0xc42)
    0xde7: vde7_0 = CALLPRIVATE vde6(0xc42), vd3c, vdda, vdd4(0xde8)

    Begin block 0xde8
    prev=[0xd90], succ=[0xefc, 0xf00]
    =================================
    0xde9: vde9(0x0) = CONST 
    0xded: SSTORE vde9(0x0), vde7_0
    0xdef: vdef = CALLER 
    0xdf0: vdf0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe05: ve05 = AND vdf0(0xffffffffffffffffffffffffffffffffffffffff), vdef
    0xe06: ve06(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xe28: ve28(0x40) = CONST 
    0xe2a: ve2a = MLOAD ve28(0x40)
    0xe2e: MSTORE ve2a, vd3c
    0xe2f: ve2f(0x20) = CONST 
    0xe31: ve31 = ADD ve2f(0x20), ve2a
    0xe35: ve35(0x40) = CONST 
    0xe37: ve37 = MLOAD ve35(0x40)
    0xe3a: ve3a = SUB ve31, ve37
    0xe3c: LOG2 ve37, ve3a, ve06(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), ve05
    0xe3d: ve3d(0x5) = CONST 
    0xe3f: ve3f(0x0) = CONST 
    0xe42: ve42 = SLOAD ve3d(0x5)
    0xe44: ve44(0x100) = CONST 
    0xe47: ve47(0x1) = EXP ve44(0x100), ve3f(0x0)
    0xe49: ve49 = DIV ve42, ve47(0x1)
    0xe4a: ve4a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5f: ve5f = AND ve4a(0xffffffffffffffffffffffffffffffffffffffff), ve49
    0xe60: ve60(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe75: ve75 = AND ve60(0xffffffffffffffffffffffffffffffffffffffff), ve5f
    0xe76: ve76(0x7a3130e3) = CONST 
    0xe7b: ve7b = CALLER 
    0xe7d: ve7d(0x40) = CONST 
    0xe7f: ve7f = MLOAD ve7d(0x40)
    0xe81: ve81(0xffffffff) = CONST 
    0xe86: ve86(0x7a3130e3) = AND ve81(0xffffffff), ve76(0x7a3130e3)
    0xe87: ve87(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0xea5: vea5(0x7a3130e300000000000000000000000000000000000000000000000000000000) = MUL ve87(0x100000000000000000000000000000000000000000000000000000000), ve86(0x7a3130e3)
    0xea7: MSTORE ve7f, vea5(0x7a3130e300000000000000000000000000000000000000000000000000000000)
    0xea8: vea8(0x4) = CONST 
    0xeaa: veaa = ADD vea8(0x4), ve7f
    0xead: vead(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xec2: vec2 = AND vead(0xffffffffffffffffffffffffffffffffffffffff), ve7b
    0xec3: vec3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xed8: ved8 = AND vec3(0xffffffffffffffffffffffffffffffffffffffff), vec2
    0xeda: MSTORE veaa, ved8
    0xedb: vedb(0x20) = CONST 
    0xedd: vedd = ADD vedb(0x20), veaa
    0xee0: MSTORE vedd, vd3c
    0xee1: vee1(0x20) = CONST 
    0xee3: vee3 = ADD vee1(0x20), vedd
    0xee8: vee8(0x0) = CONST 
    0xeea: veea(0x40) = CONST 
    0xeec: veec = MLOAD veea(0x40)
    0xeef: veef = SUB vee3, veec
    0xef1: vef1(0x0) = CONST 
    0xef5: vef5 = EXTCODESIZE ve75
    0xef6: vef6 = ISZERO vef5
    0xef7: vef7 = ISZERO vef6
    0xef8: vef8(0xf00) = CONST 
    0xefb: JUMPI vef8(0xf00), vef7

    Begin block 0xefc
    prev=[0xde8], succ=[]
    =================================
    0xefc: vefc(0x0) = CONST 
    0xeff: REVERT vefc(0x0), vefc(0x0)

    Begin block 0xf00
    prev=[0xde8], succ=[0xf0d, 0xf11]
    =================================
    0xf01: vf01(0x2c6) = CONST 
    0xf04: vf04 = GAS 
    0xf05: vf05 = SUB vf04, vf01(0x2c6)
    0xf06: vf06 = CALL vf05, ve75, vef1(0x0), veec, veef, veec, vee8(0x0)
    0xf07: vf07 = ISZERO vf06
    0xf08: vf08 = ISZERO vf07
    0xf09: vf09(0xf11) = CONST 
    0xf0c: JUMPI vf09(0xf11), vf08

    Begin block 0xf0d
    prev=[0xf00], succ=[]
    =================================
    0xf0d: vf0d(0x0) = CONST 
    0xf10: REVERT vf0d(0x0), vf0d(0x0)

    Begin block 0xf11
    prev=[0xf00], succ=[]
    =================================
    0xf16: RETURNPRIVATE vc79arg0

}

function 0xf17(vf17arg0) private {
    Begin block 0xf17
    prev=[], succ=[0xf67, 0x25948]
    =================================
    0xf18: vf18(0xc) = CONST 
    0xf1b: vf1b = SLOAD vf18(0xc)
    0xf1c: vf1c(0x1) = CONST 
    0xf1f: vf1f(0x1) = CONST 
    0xf21: vf21 = AND vf1f(0x1), vf1b
    0xf22: vf22 = ISZERO vf21
    0xf23: vf23(0x100) = CONST 
    0xf26: vf26 = MUL vf23(0x100), vf22
    0xf27: vf27 = SUB vf26, vf1c(0x1)
    0xf28: vf28 = AND vf27, vf1b
    0xf29: vf29(0x2) = CONST 
    0xf2c: vf2c = DIV vf28, vf29(0x2)
    0xf2e: vf2e(0x1f) = CONST 
    0xf30: vf30 = ADD vf2e(0x1f), vf2c
    0xf31: vf31(0x20) = CONST 
    0xf35: vf35 = DIV vf30, vf31(0x20)
    0xf36: vf36 = MUL vf35, vf31(0x20)
    0xf37: vf37(0x20) = CONST 
    0xf39: vf39 = ADD vf37(0x20), vf36
    0xf3a: vf3a(0x40) = CONST 
    0xf3c: vf3c = MLOAD vf3a(0x40)
    0xf3f: vf3f = ADD vf3c, vf39
    0xf40: vf40(0x40) = CONST 
    0xf42: MSTORE vf40(0x40), vf3f
    0xf49: MSTORE vf3c, vf2c
    0xf4a: vf4a(0x20) = CONST 
    0xf4c: vf4c = ADD vf4a(0x20), vf3c
    0xf4f: vf4f = SLOAD vf18(0xc)
    0xf50: vf50(0x1) = CONST 
    0xf53: vf53(0x1) = CONST 
    0xf55: vf55 = AND vf53(0x1), vf4f
    0xf56: vf56 = ISZERO vf55
    0xf57: vf57(0x100) = CONST 
    0xf5a: vf5a = MUL vf57(0x100), vf56
    0xf5b: vf5b = SUB vf5a, vf50(0x1)
    0xf5c: vf5c = AND vf5b, vf4f
    0xf5d: vf5d(0x2) = CONST 
    0xf60: vf60 = DIV vf5c, vf5d(0x2)
    0xf62: vf62 = ISZERO vf60
    0xf63: vf63(0x25948) = CONST 
    0xf66: JUMPI vf63(0x25948), vf62

    Begin block 0xf67
    prev=[0xf17], succ=[0xf6f, 0xf82]
    =================================
    0xf68: vf68(0x1f) = CONST 
    0xf6a: vf6a = LT vf68(0x1f), vf60
    0xf6b: vf6b(0xf82) = CONST 
    0xf6e: JUMPI vf6b(0xf82), vf6a

    Begin block 0xf6f
    prev=[0xf67], succ=[0x2596f]
    =================================
    0xf6f: vf6f(0x100) = CONST 
    0xf74: vf74 = SLOAD vf18(0xc)
    0xf75: vf75 = DIV vf74, vf6f(0x100)
    0xf76: vf76 = MUL vf75, vf6f(0x100)
    0xf78: MSTORE vf4c, vf76
    0xf7a: vf7a(0x20) = CONST 
    0xf7c: vf7c = ADD vf7a(0x20), vf4c
    0xf7e: vf7e(0x2596f) = CONST 
    0xf81: JUMP vf7e(0x2596f)

    Begin block 0x2596f
    prev=[0xf6f], succ=[]
    =================================
    0x25976: RETURNPRIVATE vf17arg0, vf3c, vf17arg0

    Begin block 0xf82
    prev=[0xf67], succ=[0xf90]
    =================================
    0xf84: vf84 = ADD vf4c, vf60
    0xf87: vf87(0x0) = CONST 
    0xf89: MSTORE vf87(0x0), vf18(0xc)
    0xf8a: vf8a(0x20) = CONST 
    0xf8c: vf8c(0x0) = CONST 
    0xf8e: vf8e = SHA3 vf8c(0x0), vf8a(0x20)
    0xa074: va074(0xf90) = CONST 
    0xa094: JUMP va074(0xf90)

    Begin block 0xf90
    prev=[0xf82, 0xf90], succ=[0xf90, 0xfa4]
    =================================
    0xf90_0x0: vf90_0 = PHI vf4c, vf9c
    0xf90_0x1: vf90_1 = PHI vf8e, vf98
    0xf92: vf92 = SLOAD vf90_1
    0xf94: MSTORE vf90_0, vf92
    0xf96: vf96(0x1) = CONST 
    0xf98: vf98 = ADD vf96(0x1), vf90_1
    0xf9a: vf9a(0x20) = CONST 
    0xf9c: vf9c = ADD vf9a(0x20), vf90_0
    0xf9f: vf9f = GT vf84, vf9c
    0xfa0: vfa0(0xf90) = CONST 
    0xfa3: JUMPI vfa0(0xf90), vf9f

    Begin block 0xfa4
    prev=[0xf90], succ=[0x259e4]
    =================================
    0xfa6: vfa6 = SUB vf9c, vf84
    0xfa7: vfa7(0x1f) = CONST 
    0xfa9: vfa9 = AND vfa7(0x1f), vfa6
    0xfab: vfab = ADD vf84, vfa9
    0xaa74: vaa74(0x259e4) = CONST 
    0xaa94: JUMP vaa74(0x259e4)

    Begin block 0x259e4
    prev=[0xfa4], succ=[]
    =================================
    0x259eb: RETURNPRIVATE vf17arg0, vf3c, vf17arg0

    Begin block 0x25948
    prev=[0xf17], succ=[]
    =================================
    0x2594f: RETURNPRIVATE vf17arg0, vf3c, vf17arg0

}

