// ---- Gigahorse recovered facts ----
// Contract: b05_contract_056
// Public functions (28):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceMinusFeesOutstanding()  [0x24bb49d6]
//   balanceOf(address)  [0x70a08231]
//   changeDev(address)  [0x88a8c95c]
//   changeFoundation(address)  [0x65a5f1cd]
//   changeOwner(address)  [0xa6f9dae1]
//   currentTier()  [0xd679677a]
//   decimals()  [0x313ce567]
//   dev()  [0x91cca3db]
//   endTime()  [0x3197cbb6]
//   extended()  [0x6f3921ee]
//   fallback()  [0x00000000]
//   foundation()  [0x41fbb050]
//   leftInTier()  [0xf51fb6a1]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   payFees()  [0x62779e15]
//   payRate()  [0xf97e17d9]
//   restart()  [0x1ef3755d]
//   submitted()  [0x708ddf7b]
//   swap()  [0x8119c065]
//   symbol()  [0x95d89b41]
//   tier()  [0x16f4d022]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   wait()  [0x64bd7013]
// Storage (27 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: uint256[]   [from StorageOffset_Type]
//   slot 0x3, type: uint256[]   [from StorageOffset_Type]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: string   [from StorageOffset_Type]
//   slot 0x7, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x7_0_0]
//   slot 0x8, type: string   [from StorageOffset_Type]
//   slot 0x9, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x9_0_0]
//   slot 0x9, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x9_1_1]
//   slot 0x9, bytes 2-2, width 1 byte (bool/uint8-sized)   [stor0x9_2_2]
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
//   slot 0x14, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x15, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x16, bytes 0-19, width 20 bytes (address-sized)   [stor0x16_0_19]
//   slot 0x17, bytes 0-19, width 20 bytes (address-sized)   [stor0x17_0_19]
//   slot 0x18, bytes 0-19, width 20 bytes (address-sized)   [stor0x18_0_19]
// Access-guarded functions (6):
//   changeDev(address) guarded by stor0x18_0_19 [owner/access-guarded]
//   changeFoundation(address) guarded by stor0x16_0_19 [owner/access-guarded]
//   changeOwner(address) guarded by stor0x17_0_19 [owner/access-guarded]
//   fallback() guarded by CONSTANT_0x0
//   transfer(address,uint256) guarded by 0x14
//   transferFrom(address,address,uint256) guarded by 0x14
//   transferFrom(address,address,uint256) guarded by 0x15
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xb45c4]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xa2dc4: va2dc4(0xb45c4) = CONST 
    0xa2de4: JUMPI va2dc4(0xb45c4), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0xb4fc4]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x6fdde03) = CONST 
    0x3c: v3c = EQ v37(0x6fdde03), v35
    0xa37c4: va37c4(0xb4fc4) = CONST 
    0xa37e4: JUMPI va37c4(0xb4fc4), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0xb59c4]
    =================================
    0x42: v42(0x95ea7b3) = CONST 
    0x47: v47 = EQ v42(0x95ea7b3), v35
    0xa41c4: va41c4(0xb59c4) = CONST 
    0xa41e4: JUMPI va41c4(0xb59c4), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0xb63c4]
    =================================
    0x4d: v4d(0x16f4d022) = CONST 
    0x52: v52 = EQ v4d(0x16f4d022), v35
    0xa4bc4: va4bc4(0xb63c4) = CONST 
    0xa4be4: JUMPI va4bc4(0xb63c4), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0xb6dc4]
    =================================
    0x58: v58(0x18160ddd) = CONST 
    0x5d: v5d = EQ v58(0x18160ddd), v35
    0xa55c4: va55c4(0xb6dc4) = CONST 
    0xa55e4: JUMPI va55c4(0xb6dc4), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0xb77c4]
    =================================
    0x63: v63(0x1ef3755d) = CONST 
    0x68: v68 = EQ v63(0x1ef3755d), v35
    0xa5fc4: va5fc4(0xb77c4) = CONST 
    0xa5fe4: JUMPI va5fc4(0xb77c4), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0xb81c4]
    =================================
    0x6e: v6e(0x23b872dd) = CONST 
    0x73: v73 = EQ v6e(0x23b872dd), v35
    0xa69c4: va69c4(0xb81c4) = CONST 
    0xa69e4: JUMPI va69c4(0xb81c4), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0xb8bc4]
    =================================
    0x79: v79(0x24bb49d6) = CONST 
    0x7e: v7e = EQ v79(0x24bb49d6), v35
    0xa73c4: va73c4(0xb8bc4) = CONST 
    0xa73e4: JUMPI va73c4(0xb8bc4), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0xb95c4]
    =================================
    0x84: v84(0x313ce567) = CONST 
    0x89: v89 = EQ v84(0x313ce567), v35
    0xa7dc4: va7dc4(0xb95c4) = CONST 
    0xa7de4: JUMPI va7dc4(0xb95c4), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0xb9fc4]
    =================================
    0x8f: v8f(0x3197cbb6) = CONST 
    0x94: v94 = EQ v8f(0x3197cbb6), v35
    0xa87c4: va87c4(0xb9fc4) = CONST 
    0xa87e4: JUMPI va87c4(0xb9fc4), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0xba9c4]
    =================================
    0x9a: v9a(0x41fbb050) = CONST 
    0x9f: v9f = EQ v9a(0x41fbb050), v35
    0xa91c4: va91c4(0xba9c4) = CONST 
    0xa91e4: JUMPI va91c4(0xba9c4), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0xbb3c4]
    =================================
    0xa5: va5(0x62779e15) = CONST 
    0xaa: vaa = EQ va5(0x62779e15), v35
    0xa9bc4: va9bc4(0xbb3c4) = CONST 
    0xa9be4: JUMPI va9bc4(0xbb3c4), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0xbbdc4]
    =================================
    0xb0: vb0(0x64bd7013) = CONST 
    0xb5: vb5 = EQ vb0(0x64bd7013), v35
    0xaa5c4: vaa5c4(0xbbdc4) = CONST 
    0xaa5e4: JUMPI vaa5c4(0xbbdc4), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0xbc7c4]
    =================================
    0xbb: vbb(0x65a5f1cd) = CONST 
    0xc0: vc0 = EQ vbb(0x65a5f1cd), v35
    0xaafc4: vaafc4(0xbc7c4) = CONST 
    0xaafe4: JUMPI vaafc4(0xbc7c4), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0xbd1c4]
    =================================
    0xc6: vc6(0x6f3921ee) = CONST 
    0xcb: vcb = EQ vc6(0x6f3921ee), v35
    0xab9c4: vab9c4(0xbd1c4) = CONST 
    0xab9e4: JUMPI vab9c4(0xbd1c4), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0xbdbc4]
    =================================
    0xd1: vd1(0x708ddf7b) = CONST 
    0xd6: vd6 = EQ vd1(0x708ddf7b), v35
    0xac3c4: vac3c4(0xbdbc4) = CONST 
    0xac3e4: JUMPI vac3c4(0xbdbc4), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0xbe5c4]
    =================================
    0xdc: vdc(0x70a08231) = CONST 
    0xe1: ve1 = EQ vdc(0x70a08231), v35
    0xacdc4: vacdc4(0xbe5c4) = CONST 
    0xacde4: JUMPI vacdc4(0xbe5c4), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0xbefc4]
    =================================
    0xe7: ve7(0x8119c065) = CONST 
    0xec: vec = EQ ve7(0x8119c065), v35
    0xad7c4: vad7c4(0xbefc4) = CONST 
    0xad7e4: JUMPI vad7c4(0xbefc4), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0xbf9c4]
    =================================
    0xf2: vf2(0x88a8c95c) = CONST 
    0xf7: vf7 = EQ vf2(0x88a8c95c), v35
    0xae1c4: vae1c4(0xbf9c4) = CONST 
    0xae1e4: JUMPI vae1c4(0xbf9c4), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0xc03c4]
    =================================
    0xfd: vfd(0x8da5cb5b) = CONST 
    0x102: v102 = EQ vfd(0x8da5cb5b), v35
    0xaebc4: vaebc4(0xc03c4) = CONST 
    0xaebe4: JUMPI vaebc4(0xc03c4), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0xc0dc4]
    =================================
    0x108: v108(0x91cca3db) = CONST 
    0x10d: v10d = EQ v108(0x91cca3db), v35
    0xaf5c4: vaf5c4(0xc0dc4) = CONST 
    0xaf5e4: JUMPI vaf5c4(0xc0dc4), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x11d, 0xc17c4]
    =================================
    0x113: v113(0x95d89b41) = CONST 
    0x118: v118 = EQ v113(0x95d89b41), v35
    0xaffc4: vaffc4(0xc17c4) = CONST 
    0xaffe4: JUMPI vaffc4(0xc17c4), v118

    Begin block 0x11d
    prev=[0x112], succ=[0x128, 0xc21c4]
    =================================
    0x11e: v11e(0xa6f9dae1) = CONST 
    0x123: v123 = EQ v11e(0xa6f9dae1), v35
    0xb09c4: vb09c4(0xc21c4) = CONST 
    0xb09e4: JUMPI vb09c4(0xc21c4), v123

    Begin block 0x128
    prev=[0x11d], succ=[0x133, 0xc2bc4]
    =================================
    0x129: v129(0xa9059cbb) = CONST 
    0x12e: v12e = EQ v129(0xa9059cbb), v35
    0xb13c4: vb13c4(0xc2bc4) = CONST 
    0xb13e4: JUMPI vb13c4(0xc2bc4), v12e

    Begin block 0x133
    prev=[0x128], succ=[0x13e, 0xc35c4]
    =================================
    0x134: v134(0xd679677a) = CONST 
    0x139: v139 = EQ v134(0xd679677a), v35
    0xb1dc4: vb1dc4(0xc35c4) = CONST 
    0xb1de4: JUMPI vb1dc4(0xc35c4), v139

    Begin block 0x13e
    prev=[0x133], succ=[0x149, 0xc3fc4]
    =================================
    0x13f: v13f(0xdd62ed3e) = CONST 
    0x144: v144 = EQ v13f(0xdd62ed3e), v35
    0xb27c4: vb27c4(0xc3fc4) = CONST 
    0xb27e4: JUMPI vb27c4(0xc3fc4), v144

    Begin block 0x149
    prev=[0x13e], succ=[0x154, 0xc49c4]
    =================================
    0x14a: v14a(0xf51fb6a1) = CONST 
    0x14f: v14f = EQ v14a(0xf51fb6a1), v35
    0xb31c4: vb31c4(0xc49c4) = CONST 
    0xb31e4: JUMPI vb31c4(0xc49c4), v14f

    Begin block 0x154
    prev=[0x149], succ=[0xb45c4, 0xc53c4]
    =================================
    0x155: v155(0xf97e17d9) = CONST 
    0x15a: v15a = EQ v155(0xf97e17d9), v35
    0xb3bc4: vb3bc4(0xc53c4) = CONST 
    0xb3be4: JUMPI vb3bc4(0xc53c4), v15a

    Begin block 0xb45c4
    prev=[0x0, 0x154], succ=[]
    =================================
    0xb45e4: vb45e4(0x15f) = CONST 
    0xb4604: CALLPRIVATE vb45e4(0x15f)

    Begin block 0xc53c4
    prev=[0x154], succ=[]
    =================================
    0xc53e4: vc53e4(0x9ce) = CONST 
    0xc5404: CALLPRIVATE vc53e4(0x9ce)

    Begin block 0xc49c4
    prev=[0x149], succ=[]
    =================================
    0xc49e4: vc49e4(0x9a3) = CONST 
    0xc4a04: CALLPRIVATE vc49e4(0x9a3)

    Begin block 0xc3fc4
    prev=[0x13e], succ=[]
    =================================
    0xc3fe4: vc3fe4(0x92c) = CONST 
    0xc4004: CALLPRIVATE vc3fe4(0x92c)

    Begin block 0xc35c4
    prev=[0x133], succ=[]
    =================================
    0xc35e4: vc35e4(0x901) = CONST 
    0xc3604: CALLPRIVATE vc35e4(0x901)

    Begin block 0xc2bc4
    prev=[0x128], succ=[]
    =================================
    0xc2be4: vc2be4(0x89c) = CONST 
    0xc2c04: CALLPRIVATE vc2be4(0x89c)

    Begin block 0xc21c4
    prev=[0x11d], succ=[]
    =================================
    0xc21e4: vc21e4(0x859) = CONST 
    0xc2204: CALLPRIVATE vc21e4(0x859)

    Begin block 0xc17c4
    prev=[0x112], succ=[]
    =================================
    0xc17e4: vc17e4(0x7c9) = CONST 
    0xc1804: CALLPRIVATE vc17e4(0x7c9)

    Begin block 0xc0dc4
    prev=[0x107], succ=[]
    =================================
    0xc0de4: vc0de4(0x772) = CONST 
    0xc0e04: CALLPRIVATE vc0de4(0x772)

    Begin block 0xc03c4
    prev=[0xfc], succ=[]
    =================================
    0xc03e4: vc03e4(0x71b) = CONST 
    0xc0404: CALLPRIVATE vc03e4(0x71b)

    Begin block 0xbf9c4
    prev=[0xf1], succ=[]
    =================================
    0xbf9e4: vbf9e4(0x6d8) = CONST 
    0xbfa04: CALLPRIVATE vbf9e4(0x6d8)

    Begin block 0xbefc4
    prev=[0xe6], succ=[]
    =================================
    0xbefe4: vbefe4(0x6a9) = CONST 
    0xbf004: CALLPRIVATE vbefe4(0x6a9)

    Begin block 0xbe5c4
    prev=[0xdb], succ=[]
    =================================
    0xbe5e4: vbe5e4(0x652) = CONST 
    0xbe604: CALLPRIVATE vbe5e4(0x652)

    Begin block 0xbdbc4
    prev=[0xd0], succ=[]
    =================================
    0xbdbe4: vbdbe4(0x627) = CONST 
    0xbdc04: CALLPRIVATE vbdbe4(0x627)

    Begin block 0xbd1c4
    prev=[0xc5], succ=[]
    =================================
    0xbd1e4: vbd1e4(0x5f8) = CONST 
    0xbd204: CALLPRIVATE vbd1e4(0x5f8)

    Begin block 0xbc7c4
    prev=[0xba], succ=[]
    =================================
    0xbc7e4: vbc7e4(0x5b5) = CONST 
    0xbc804: CALLPRIVATE vbc7e4(0x5b5)

    Begin block 0xbbdc4
    prev=[0xaf], succ=[]
    =================================
    0xbbde4: vbbde4(0x586) = CONST 
    0xbbe04: CALLPRIVATE vbbde4(0x586)

    Begin block 0xbb3c4
    prev=[0xa4], succ=[]
    =================================
    0xbb3e4: vbb3e4(0x56f) = CONST 
    0xbb404: CALLPRIVATE vbb3e4(0x56f)

    Begin block 0xba9c4
    prev=[0x99], succ=[]
    =================================
    0xba9e4: vba9e4(0x518) = CONST 
    0xbaa04: CALLPRIVATE vba9e4(0x518)

    Begin block 0xb9fc4
    prev=[0x8e], succ=[]
    =================================
    0xb9fe4: vb9fe4(0x4ed) = CONST 
    0xba004: CALLPRIVATE vb9fe4(0x4ed)

    Begin block 0xb95c4
    prev=[0x83], succ=[]
    =================================
    0xb95e4: vb95e4(0x4bc) = CONST 
    0xb9604: CALLPRIVATE vb95e4(0x4bc)

    Begin block 0xb8bc4
    prev=[0x78], succ=[]
    =================================
    0xb8be4: vb8be4(0x491) = CONST 
    0xb8c04: CALLPRIVATE vb8be4(0x491)

    Begin block 0xb81c4
    prev=[0x6d], succ=[]
    =================================
    0xb81e4: vb81e4(0x40c) = CONST 
    0xb8204: CALLPRIVATE vb81e4(0x40c)

    Begin block 0xb77c4
    prev=[0x62], succ=[]
    =================================
    0xb77e4: vb77e4(0x3f5) = CONST 
    0xb7804: CALLPRIVATE vb77e4(0x3f5)

    Begin block 0xb6dc4
    prev=[0x57], succ=[]
    =================================
    0xb6de4: vb6de4(0x3ca) = CONST 
    0xb6e04: CALLPRIVATE vb6de4(0x3ca)

    Begin block 0xb63c4
    prev=[0x4c], succ=[]
    =================================
    0xb63e4: vb63e4(0x39f) = CONST 
    0xb6404: CALLPRIVATE vb63e4(0x39f)

    Begin block 0xb59c4
    prev=[0x41], succ=[]
    =================================
    0xb59e4: vb59e4(0x33a) = CONST 
    0xb5a04: CALLPRIVATE vb59e4(0x33a)

    Begin block 0xb4fc4
    prev=[0xd], succ=[]
    =================================
    0xb4fe4: vb4fe4(0x2aa) = CONST 
    0xb5004: CALLPRIVATE vb4fe4(0x2aa)

}

function 0x1010(v1010arg0) private {
    Begin block 0x1010
    prev=[], succ=[0x101a]
    =================================
    0x1011: v1011(0x0) = CONST 
    0x1013: v1013(0x101a) = CONST 
    0x1016: v1016(0x1ad2) = CONST 
    0x1019: CALLPRIVATE v1016(0x1ad2), v1013(0x101a)

    Begin block 0x101a
    prev=[0x1010], succ=[0x1030, 0x1031]
    =================================
    0x101b: v101b(0x2710) = CONST 
    0x101e: v101e(0x212) = CONST 
    0x1021: v1021(0x11) = CONST 
    0x1023: v1023 = SLOAD v1021(0x11)
    0x1024: v1024(0x4) = CONST 
    0x1026: v1026 = SLOAD v1024(0x4)
    0x1027: v1027 = SUB v1026, v1023
    0x1028: v1028 = MUL v1027, v101e(0x212)
    0x102a: v102a(0x0) = ISZERO v101b(0x2710)
    0x102b: v102b(0x1) = ISZERO v102a(0x0)
    0x102c: v102c(0x1031) = CONST 
    0x102f: JUMPI v102c(0x1031), v102b(0x1)

    Begin block 0x1030
    prev=[0x101a], succ=[]
    =================================
    0x1030: THROW 

    Begin block 0x1031
    prev=[0x101a], succ=[0x105b, 0x2a78a]
    =================================
    0x1032: v1032 = DIV v1028, v101b(0x2710)
    0x1033: v1033(0x12) = CONST 
    0x1035: v1035 = SLOAD v1033(0x12)
    0x1036: v1036 = ADD v1035, v1032
    0x1039: v1039(0x4) = CONST 
    0x103b: v103b = SLOAD v1039(0x4)
    0x103c: v103c(0x11) = CONST 
    0x1040: SSTORE v103c(0x11), v103b
    0x1042: v1042(0x0) = CONST 
    0x1044: v1044(0x13) = CONST 
    0x1048: SSTORE v1044(0x13), v1042(0x0)
    0x104a: v104a(0x0) = CONST 
    0x104c: v104c(0x12) = CONST 
    0x1050: SSTORE v104c(0x12), v104a(0x0)
    0x1052: v1052(0x0) = CONST 
    0x1055: v1055 = GT v1036, v1052(0x0)
    0x1056: v1056 = ISZERO v1055
    0x1057: v1057(0x2a78a) = CONST 
    0x105a: JUMPI v1057(0x2a78a), v1056

    Begin block 0x105b
    prev=[0x1031], succ=[0x10a1, 0x10a2]
    =================================
    0x105b: v105b(0x16) = CONST 
    0x105d: v105d(0x0) = CONST 
    0x1060: v1060 = SLOAD v105b(0x16)
    0x1062: v1062(0x100) = CONST 
    0x1065: v1065(0x1) = EXP v1062(0x100), v105d(0x0)
    0x1067: v1067 = DIV v1060, v1065(0x1)
    0x1068: v1068(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x107d: v107d = AND v1068(0xffffffffffffffffffffffffffffffffffffffff), v1067
    0x107e: v107e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1093: v1093 = AND v107e(0xffffffffffffffffffffffffffffffffffffffff), v107d
    0x1094: v1094(0x8fc) = CONST 
    0x1097: v1097(0x2) = CONST 
    0x109b: v109b(0x0) = ISZERO v1097(0x2)
    0x109c: v109c(0x1) = ISZERO v109b(0x0)
    0x109d: v109d(0x10a2) = CONST 
    0x10a0: JUMPI v109d(0x10a2), v109c(0x1)

    Begin block 0x10a1
    prev=[0x105b], succ=[]
    =================================
    0x10a1: THROW 

    Begin block 0x10a2
    prev=[0x105b], succ=[0x10c5, 0x10ce]
    =================================
    0x10a3: v10a3 = DIV v1036, v1097(0x2)
    0x10a6: v10a6 = ISZERO v10a3
    0x10a7: v10a7 = MUL v10a6, v1094(0x8fc)
    0x10a9: v10a9(0x40) = CONST 
    0x10ab: v10ab = MLOAD v10a9(0x40)
    0x10ac: v10ac(0x0) = CONST 
    0x10ae: v10ae(0x40) = CONST 
    0x10b0: v10b0 = MLOAD v10ae(0x40)
    0x10b3: v10b3 = SUB v10ab, v10b0
    0x10b8: v10b8 = CALL v10a7, v1093, v10a3, v10b0, v10b3, v10b0, v10ac(0x0)
    0x10be: v10be = ISZERO v10b8
    0x10c0: v10c0 = ISZERO v10be
    0x10c1: v10c1(0x10ce) = CONST 
    0x10c4: JUMPI v10c1(0x10ce), v10c0

    Begin block 0x10c5
    prev=[0x10a2], succ=[]
    =================================
    0x10c5: v10c5 = RETURNDATASIZE 
    0x10c6: v10c6(0x0) = CONST 
    0x10c9: RETURNDATACOPY v10c6(0x0), v10c6(0x0), v10c5
    0x10ca: v10ca = RETURNDATASIZE 
    0x10cb: v10cb(0x0) = CONST 
    0x10cd: REVERT v10cb(0x0), v10ca

    Begin block 0x10ce
    prev=[0x10a2], succ=[0x1116, 0x1117]
    =================================
    0x10d0: v10d0(0x17) = CONST 
    0x10d2: v10d2(0x0) = CONST 
    0x10d5: v10d5 = SLOAD v10d0(0x17)
    0x10d7: v10d7(0x100) = CONST 
    0x10da: v10da(0x1) = EXP v10d7(0x100), v10d2(0x0)
    0x10dc: v10dc = DIV v10d5, v10da(0x1)
    0x10dd: v10dd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f2: v10f2 = AND v10dd(0xffffffffffffffffffffffffffffffffffffffff), v10dc
    0x10f3: v10f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1108: v1108 = AND v10f3(0xffffffffffffffffffffffffffffffffffffffff), v10f2
    0x1109: v1109(0x8fc) = CONST 
    0x110c: v110c(0x4) = CONST 
    0x1110: v1110(0x0) = ISZERO v110c(0x4)
    0x1111: v1111(0x1) = ISZERO v1110(0x0)
    0x1112: v1112(0x1117) = CONST 
    0x1115: JUMPI v1112(0x1117), v1111(0x1)

    Begin block 0x1116
    prev=[0x10ce], succ=[]
    =================================
    0x1116: THROW 

    Begin block 0x1117
    prev=[0x10ce], succ=[0x113a, 0x1143]
    =================================
    0x1118: v1118 = DIV v1036, v110c(0x4)
    0x111b: v111b = ISZERO v1118
    0x111c: v111c = MUL v111b, v1109(0x8fc)
    0x111e: v111e(0x40) = CONST 
    0x1120: v1120 = MLOAD v111e(0x40)
    0x1121: v1121(0x0) = CONST 
    0x1123: v1123(0x40) = CONST 
    0x1125: v1125 = MLOAD v1123(0x40)
    0x1128: v1128 = SUB v1120, v1125
    0x112d: v112d = CALL v111c, v1108, v1118, v1125, v1128, v1125, v1121(0x0)
    0x1133: v1133 = ISZERO v112d
    0x1135: v1135 = ISZERO v1133
    0x1136: v1136(0x1143) = CONST 
    0x1139: JUMPI v1136(0x1143), v1135

    Begin block 0x113a
    prev=[0x1117], succ=[]
    =================================
    0x113a: v113a = RETURNDATASIZE 
    0x113b: v113b(0x0) = CONST 
    0x113e: RETURNDATACOPY v113b(0x0), v113b(0x0), v113a
    0x113f: v113f = RETURNDATASIZE 
    0x1140: v1140(0x0) = CONST 
    0x1142: REVERT v1140(0x0), v113f

    Begin block 0x1143
    prev=[0x1117], succ=[0x118b, 0x118c]
    =================================
    0x1145: v1145(0x18) = CONST 
    0x1147: v1147(0x0) = CONST 
    0x114a: v114a = SLOAD v1145(0x18)
    0x114c: v114c(0x100) = CONST 
    0x114f: v114f(0x1) = EXP v114c(0x100), v1147(0x0)
    0x1151: v1151 = DIV v114a, v114f(0x1)
    0x1152: v1152(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1167: v1167 = AND v1152(0xffffffffffffffffffffffffffffffffffffffff), v1151
    0x1168: v1168(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x117d: v117d = AND v1168(0xffffffffffffffffffffffffffffffffffffffff), v1167
    0x117e: v117e(0x8fc) = CONST 
    0x1181: v1181(0x4) = CONST 
    0x1185: v1185(0x0) = ISZERO v1181(0x4)
    0x1186: v1186(0x1) = ISZERO v1185(0x0)
    0x1187: v1187(0x118c) = CONST 
    0x118a: JUMPI v1187(0x118c), v1186(0x1)

    Begin block 0x118b
    prev=[0x1143], succ=[]
    =================================
    0x118b: THROW 

    Begin block 0x118c
    prev=[0x1143], succ=[0x11af, 0x11b8]
    =================================
    0x118d: v118d = DIV v1036, v1181(0x4)
    0x1190: v1190 = ISZERO v118d
    0x1191: v1191 = MUL v1190, v117e(0x8fc)
    0x1193: v1193(0x40) = CONST 
    0x1195: v1195 = MLOAD v1193(0x40)
    0x1196: v1196(0x0) = CONST 
    0x1198: v1198(0x40) = CONST 
    0x119a: v119a = MLOAD v1198(0x40)
    0x119d: v119d = SUB v1195, v119a
    0x11a2: v11a2 = CALL v1191, v117d, v118d, v119a, v119d, v119a, v1196(0x0)
    0x11a8: v11a8 = ISZERO v11a2
    0x11aa: v11aa = ISZERO v11a8
    0x11ab: v11ab(0x11b8) = CONST 
    0x11ae: JUMPI v11ab(0x11b8), v11aa

    Begin block 0x11af
    prev=[0x118c], succ=[]
    =================================
    0x11af: v11af = RETURNDATASIZE 
    0x11b0: v11b0(0x0) = CONST 
    0x11b3: RETURNDATACOPY v11b0(0x0), v11b0(0x0), v11af
    0x11b4: v11b4 = RETURNDATASIZE 
    0x11b5: v11b5(0x0) = CONST 
    0x11b7: REVERT v11b5(0x0), v11b4

    Begin block 0x11b8
    prev=[0x118c], succ=[0x3df44]
    =================================
    0xbd6e: vbd6e(0x3df44) = CONST 
    0xbd8e: JUMP vbd6e(0x3df44)

    Begin block 0x3df44
    prev=[0x11b8], succ=[]
    =================================
    0x3df46: RETURNPRIVATE v1010arg0

    Begin block 0x2a78a
    prev=[0x1031], succ=[]
    =================================
    0x2a78c: RETURNPRIVATE v1010arg0

}

function 0x13d5(v13d5arg0) private {
    Begin block 0x13d5
    prev=[], succ=[0x1425, 0x2a7ac]
    =================================
    0x13d6: v13d6(0x8) = CONST 
    0x13d9: v13d9 = SLOAD v13d6(0x8)
    0x13da: v13da(0x1) = CONST 
    0x13dd: v13dd(0x1) = CONST 
    0x13df: v13df = AND v13dd(0x1), v13d9
    0x13e0: v13e0 = ISZERO v13df
    0x13e1: v13e1(0x100) = CONST 
    0x13e4: v13e4 = MUL v13e1(0x100), v13e0
    0x13e5: v13e5 = SUB v13e4, v13da(0x1)
    0x13e6: v13e6 = AND v13e5, v13d9
    0x13e7: v13e7(0x2) = CONST 
    0x13ea: v13ea = DIV v13e6, v13e7(0x2)
    0x13ec: v13ec(0x1f) = CONST 
    0x13ee: v13ee = ADD v13ec(0x1f), v13ea
    0x13ef: v13ef(0x20) = CONST 
    0x13f3: v13f3 = DIV v13ee, v13ef(0x20)
    0x13f4: v13f4 = MUL v13f3, v13ef(0x20)
    0x13f5: v13f5(0x20) = CONST 
    0x13f7: v13f7 = ADD v13f5(0x20), v13f4
    0x13f8: v13f8(0x40) = CONST 
    0x13fa: v13fa = MLOAD v13f8(0x40)
    0x13fd: v13fd = ADD v13fa, v13f7
    0x13fe: v13fe(0x40) = CONST 
    0x1400: MSTORE v13fe(0x40), v13fd
    0x1407: MSTORE v13fa, v13ea
    0x1408: v1408(0x20) = CONST 
    0x140a: v140a = ADD v1408(0x20), v13fa
    0x140d: v140d = SLOAD v13d6(0x8)
    0x140e: v140e(0x1) = CONST 
    0x1411: v1411(0x1) = CONST 
    0x1413: v1413 = AND v1411(0x1), v140d
    0x1414: v1414 = ISZERO v1413
    0x1415: v1415(0x100) = CONST 
    0x1418: v1418 = MUL v1415(0x100), v1414
    0x1419: v1419 = SUB v1418, v140e(0x1)
    0x141a: v141a = AND v1419, v140d
    0x141b: v141b(0x2) = CONST 
    0x141e: v141e = DIV v141a, v141b(0x2)
    0x1420: v1420 = ISZERO v141e
    0x1421: v1421(0x2a7ac) = CONST 
    0x1424: JUMPI v1421(0x2a7ac), v1420

    Begin block 0x1425
    prev=[0x13d5], succ=[0x142d, 0x1440]
    =================================
    0x1426: v1426(0x1f) = CONST 
    0x1428: v1428 = LT v1426(0x1f), v141e
    0x1429: v1429(0x1440) = CONST 
    0x142c: JUMPI v1429(0x1440), v1428

    Begin block 0x142d
    prev=[0x1425], succ=[0x2a7d3]
    =================================
    0x142d: v142d(0x100) = CONST 
    0x1432: v1432 = SLOAD v13d6(0x8)
    0x1433: v1433 = DIV v1432, v142d(0x100)
    0x1434: v1434 = MUL v1433, v142d(0x100)
    0x1436: MSTORE v140a, v1434
    0x1438: v1438(0x20) = CONST 
    0x143a: v143a = ADD v1438(0x20), v140a
    0x143c: v143c(0x2a7d3) = CONST 
    0x143f: JUMP v143c(0x2a7d3)

    Begin block 0x2a7d3
    prev=[0x142d], succ=[]
    =================================
    0x2a7da: RETURNPRIVATE v13d5arg0, v13fa, v13d5arg0

    Begin block 0x1440
    prev=[0x1425], succ=[0x144e]
    =================================
    0x1442: v1442 = ADD v140a, v141e
    0x1445: v1445(0x0) = CONST 
    0x1447: MSTORE v1445(0x0), v13d6(0x8)
    0x1448: v1448(0x20) = CONST 
    0x144a: v144a(0x0) = CONST 
    0x144c: v144c = SHA3 v144a(0x0), v1448(0x20)
    0xc76e: vc76e(0x144e) = CONST 
    0xc78e: JUMP vc76e(0x144e)

    Begin block 0x144e
    prev=[0x1440, 0x144e], succ=[0x144e, 0x1462]
    =================================
    0x144e_0x0: v144e_0 = PHI v140a, v145a
    0x144e_0x1: v144e_1 = PHI v144c, v1456
    0x1450: v1450 = SLOAD v144e_1
    0x1452: MSTORE v144e_0, v1450
    0x1454: v1454(0x1) = CONST 
    0x1456: v1456 = ADD v1454(0x1), v144e_1
    0x1458: v1458(0x20) = CONST 
    0x145a: v145a = ADD v1458(0x20), v144e_0
    0x145d: v145d = GT v1442, v145a
    0x145e: v145e(0x144e) = CONST 
    0x1461: JUMPI v145e(0x144e), v145d

    Begin block 0x1462
    prev=[0x144e], succ=[0x3df66]
    =================================
    0x1464: v1464 = SUB v145a, v1442
    0x1465: v1465(0x1f) = CONST 
    0x1467: v1467 = AND v1465(0x1f), v1464
    0x1469: v1469 = ADD v1442, v1467
    0xd16e: vd16e(0x3df66) = CONST 
    0xd18e: JUMP vd16e(0x3df66)

    Begin block 0x3df66
    prev=[0x1462], succ=[]
    =================================
    0x3df6d: RETURNPRIVATE v13d5arg0, v13fa, v13d5arg0

    Begin block 0x2a7ac
    prev=[0x13d5], succ=[]
    =================================
    0x2a7b3: RETURNPRIVATE v13d5arg0, v13fa, v13d5arg0

}

function fallback()() public {
    Begin block 0x15f
    prev=[], succ=[0x198, 0x19f]
    =================================
    0x160: v160(0x0) = CONST 
    0x163: v163(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x178: v178(0x0) = AND v163(0xffffffffffffffffffffffffffffffffffffffff), v160(0x0)
    0x179: v179 = CALLER 
    0x17a: v17a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18f: v18f = AND v17a(0xffffffffffffffffffffffffffffffffffffffff), v179
    0x190: v190 = EQ v18f, v178(0x0)
    0x191: v191 = ISZERO v190
    0x193: v193 = ISZERO v191
    0x194: v194(0x19f) = CONST 
    0x197: JUMPI v194(0x19f), v193

    Begin block 0x198
    prev=[0x15f], succ=[0x19f]
    =================================
    0x199: v199(0x5) = CONST 
    0x19c: v19c = SLOAD v199(0x5)
    0x19d: v19d = EQ v19c, v199(0x5)
    0x19e: v19e = ISZERO v19d
    0x3b6e: v3b6e(0x19f) = CONST 
    0x3b8e: JUMP v3b6e(0x19f)

    Begin block 0x19f
    prev=[0x15f, 0x198], succ=[0x1a6, 0x1be]
    =================================
    0x19f_0x0: v19f_0 = PHI v191, v19e
    0x1a1: v1a1 = ISZERO v19f_0
    0x1a2: v1a2(0x1be) = CONST 
    0x1a5: JUMPI v1a2(0x1be), v1a1

    Begin block 0x1a6
    prev=[0x19f], succ=[0x1be]
    =================================
    0x1a7: v1a7(0x0) = CONST 
    0x1a9: v1a9(0x1) = ISZERO v1a7(0x0)
    0x1aa: v1aa(0x0) = ISZERO v1a9(0x1)
    0x1ab: v1ab(0x9) = CONST 
    0x1ad: v1ad(0x0) = CONST 
    0x1b0: v1b0 = SLOAD v1ab(0x9)
    0x1b2: v1b2(0x100) = CONST 
    0x1b5: v1b5(0x1) = EXP v1b2(0x100), v1ad(0x0)
    0x1b7: v1b7 = DIV v1b0, v1b5(0x1)
    0x1b8: v1b8(0xff) = CONST 
    0x1ba: v1ba = AND v1b8(0xff), v1b7
    0x1bb: v1bb = ISZERO v1ba
    0x1bc: v1bc = ISZERO v1bb
    0x1bd: v1bd = EQ v1bc, v1aa(0x0)
    0x456e: v456e(0x1be) = CONST 
    0x458e: JUMP v456e(0x1be)

    Begin block 0x1be
    prev=[0x19f, 0x1a6], succ=[0x1c5, 0x1dd]
    =================================
    0x1be_0x0: v1be_0 = PHI v191, v19e, v1bd
    0x1c0: v1c0 = ISZERO v1be_0
    0x1c1: v1c1(0x1dd) = CONST 
    0x1c4: JUMPI v1c1(0x1dd), v1c0

    Begin block 0x1c5
    prev=[0x1be], succ=[0x1dd]
    =================================
    0x1c6: v1c6(0x0) = CONST 
    0x1c8: v1c8(0x1) = ISZERO v1c6(0x0)
    0x1c9: v1c9(0x0) = ISZERO v1c8(0x1)
    0x1ca: v1ca(0x9) = CONST 
    0x1cc: v1cc(0x1) = CONST 
    0x1cf: v1cf = SLOAD v1ca(0x9)
    0x1d1: v1d1(0x100) = CONST 
    0x1d4: v1d4(0x100) = EXP v1d1(0x100), v1cc(0x1)
    0x1d6: v1d6 = DIV v1cf, v1d4(0x100)
    0x1d7: v1d7(0xff) = CONST 
    0x1d9: v1d9 = AND v1d7(0xff), v1d6
    0x1da: v1da = ISZERO v1d9
    0x1db: v1db = ISZERO v1da
    0x1dc: v1dc = EQ v1db, v1c9(0x0)
    0x4f6e: v4f6e(0x1dd) = CONST 
    0x4f8e: JUMP v4f6e(0x1dd)

    Begin block 0x1dd
    prev=[0x1be, 0x1c5], succ=[0x1e4, 0x1e8]
    =================================
    0x1dd_0x0: v1dd_0 = PHI v191, v19e, v1bd, v1dc
    0x1de: v1de = ISZERO v1dd_0
    0x1df: v1df = ISZERO v1de
    0x1e0: v1e0(0x1e8) = CONST 
    0x1e3: JUMPI v1e0(0x1e8), v1df

    Begin block 0x1e4
    prev=[0x1dd], succ=[]
    =================================
    0x1e4: v1e4(0x0) = CONST 
    0x1e7: REVERT v1e4(0x0), v1e4(0x0)

    Begin block 0x1e8
    prev=[0x1dd], succ=[0x9f9]
    =================================
    0x1e9: v1e9(0x1f2) = CONST 
    0x1ec: v1ec = CALLER 
    0x1ed: v1ed = CALLVALUE 
    0x1ee: v1ee(0x9f9) = CONST 
    0x1f1: JUMP v1ee(0x9f9)

    Begin block 0x9f9
    prev=[0x1e8], succ=[0xa11, 0xa67]
    =================================
    0x9fa: v9fa(0x0) = CONST 
    0x9fd: v9fd(0x0) = CONST 
    0xa01: va01(0x4) = CONST 
    0xa03: va03 = SLOAD va01(0x4)
    0xa04: va04 = ADD va03, v1ed
    0xa07: va07(0x0) = CONST 
    0xa09: va09 = SLOAD va07(0x0)
    0xa0b: va0b = GT va04, va09
    0xa0c: va0c = ISZERO va0b
    0xa0d: va0d(0xa67) = CONST 
    0xa10: JUMPI va0d(0xa67), va0c

    Begin block 0xa11
    prev=[0x9f9], succ=[0xa5c, 0xa65]
    =================================
    0xa11: va11(0x1) = CONST 
    0xa13: va13(0x0) = CONST 
    0xa15: va15 = SLOAD va13(0x0)
    0xa17: va17 = SUB va04, va15
    0xa18: va18 = SUB va17, va11(0x1)
    0xa1d: va1d = SUB v1ed, va18
    0xa21: va21(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa36: va36 = AND va21(0xffffffffffffffffffffffffffffffffffffffff), v1ec
    0xa37: va37(0x8fc) = CONST 
    0xa3d: va3d = ISZERO va18
    0xa3e: va3e = MUL va3d, va37(0x8fc)
    0xa40: va40(0x40) = CONST 
    0xa42: va42 = MLOAD va40(0x40)
    0xa43: va43(0x0) = CONST 
    0xa45: va45(0x40) = CONST 
    0xa47: va47 = MLOAD va45(0x40)
    0xa4a: va4a = SUB va42, va47
    0xa4f: va4f = CALL va3e, va36, va18, va47, va4a, va47, va43(0x0)
    0xa55: va55 = ISZERO va4f
    0xa57: va57 = ISZERO va55
    0xa58: va58(0xa65) = CONST 
    0xa5b: JUMPI va58(0xa65), va57

    Begin block 0xa5c
    prev=[0xa11], succ=[]
    =================================
    0xa5c: va5c = RETURNDATASIZE 
    0xa5d: va5d(0x0) = CONST 
    0xa60: RETURNDATACOPY va5d(0x0), va5d(0x0), va5c
    0xa61: va61 = RETURNDATASIZE 
    0xa62: va62(0x0) = CONST 
    0xa64: REVERT va62(0x0), va61

    Begin block 0xa65
    prev=[0xa11], succ=[0xa67]
    =================================
    0x816e: v816e(0xa67) = CONST 
    0x818e: JUMP v816e(0xa67)

    Begin block 0xa67
    prev=[0x9f9, 0xa65], succ=[0xa86]
    =================================
    0xa67_0x1: va67_1 = PHI v9fd(0x0), va18
    0xa67_0x4: va67_4 = PHI v1ed, va1d
    0xa69: va69(0x4) = CONST 
    0xa6b: va6b(0x0) = CONST 
    0xa6f: va6f = SLOAD va69(0x4)
    0xa70: va70 = ADD va6f, va67_4
    0xa76: SSTORE va69(0x4), va70
    0xa7a: va7a = SUB va04, va67_1
    0xa7d: va7d(0xa86) = CONST 
    0xa82: va82(0x18ee) = CONST 
    0xa85: va85_0 = CALLPRIVATE va82(0x18ee), va67_4, va7a, va7d(0xa86)

    Begin block 0xa86
    prev=[0xa67], succ=[0x1f2]
    =================================
    0xa8a: va8a(0x14) = CONST 
    0xa8c: va8c(0x0) = CONST 
    0xa8f: va8f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa4: vaa4 = AND va8f(0xffffffffffffffffffffffffffffffffffffffff), v1ec
    0xaa5: vaa5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaba: vaba = AND vaa5(0xffffffffffffffffffffffffffffffffffffffff), vaa4
    0xabc: MSTORE va8c(0x0), vaba
    0xabd: vabd(0x20) = CONST 
    0xabf: vabf(0x20) = ADD vabd(0x20), va8c(0x0)
    0xac2: MSTORE vabf(0x20), va8a(0x14)
    0xac3: vac3(0x20) = CONST 
    0xac5: vac5(0x40) = ADD vac3(0x20), vabf(0x20)
    0xac6: vac6(0x0) = CONST 
    0xac8: vac8 = SHA3 vac6(0x0), vac5(0x40)
    0xac9: vac9(0x0) = CONST 
    0xacd: vacd = SLOAD vac8
    0xace: vace = ADD vacd, va85_0
    0xad4: SSTORE vac8, vace
    0xad7: vad7(0x1) = CONST 
    0xad9: vad9(0x0) = CONST 
    0xadd: vadd = SLOAD vad7(0x1)
    0xade: vade = ADD vadd, va85_0
    0xae4: SSTORE vad7(0x1), vade
    0xaf0: JUMP v1e9(0x1f2)

    Begin block 0x1f2
    prev=[0xa86], succ=[]
    =================================
    0x1f5: v1f5 = CALLER 
    0x1f6: v1f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20b: v20b = AND v1f6(0xffffffffffffffffffffffffffffffffffffffff), v1f5
    0x20c: v20c(0x3ad10ba9777a3bc21180a465e5459861d07cbdb271af9a0f10c993b365b760f8) = CONST 
    0x22e: v22e(0x40) = CONST 
    0x230: v230 = MLOAD v22e(0x40)
    0x234: MSTORE v230, va85_0
    0x235: v235(0x20) = CONST 
    0x237: v237 = ADD v235(0x20), v230
    0x23b: v23b(0x40) = CONST 
    0x23d: v23d = MLOAD v23b(0x40)
    0x240: v240 = SUB v237, v23d
    0x242: LOG2 v23d, v240, v20c(0x3ad10ba9777a3bc21180a465e5459861d07cbdb271af9a0f10c993b365b760f8), v20b
    0x243: v243 = CALLER 
    0x244: v244(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x259: v259 = AND v244(0xffffffffffffffffffffffffffffffffffffffff), v243
    0x25a: v25a = ADDRESS 
    0x25b: v25b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x270: v270 = AND v25b(0xffffffffffffffffffffffffffffffffffffffff), v25a
    0x271: v271(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x293: v293(0x40) = CONST 
    0x295: v295 = MLOAD v293(0x40)
    0x299: MSTORE v295, va85_0
    0x29a: v29a(0x20) = CONST 
    0x29c: v29c = ADD v29a(0x20), v295
    0x2a0: v2a0(0x40) = CONST 
    0x2a2: v2a2 = MLOAD v2a0(0x40)
    0x2a5: v2a5 = SUB v29c, v2a2
    0x2a7: LOG3 v2a2, v2a5, v271(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v270, v259
    0x2a9: STOP 

}

function 0x1805(v1805arg0) private {
    Begin block 0x1805
    prev=[], succ=[0x1812, 0x181a]
    =================================
    0x1806: v1806(0x0) = CONST 
    0x1808: v1808(0x5) = CONST 
    0x180b: v180b = SLOAD v1808(0x5)
    0x180c: v180c = EQ v180b, v1808(0x5)
    0x180d: v180d = ISZERO v180c
    0x180e: v180e(0x181a) = CONST 
    0x1811: JUMPI v180e(0x181a), v180d

    Begin block 0x1812
    prev=[0x1805], succ=[0x2a7fa]
    =================================
    0x1812: v1812(0x5) = CONST 
    0x1816: v1816(0x2a7fa) = CONST 
    0x1819: JUMP v1816(0x2a7fa)

    Begin block 0x2a7fa
    prev=[0x1812], succ=[]
    =================================
    0x2a7fc: RETURNPRIVATE v1805arg0, v1812(0x5)

    Begin block 0x181a
    prev=[0x1805], succ=[0x3df8d]
    =================================
    0x181b: v181b(0x1) = CONST 
    0x181d: v181d(0x5) = CONST 
    0x181f: v181f = SLOAD v181d(0x5)
    0x1820: v1820 = ADD v181f, v181b(0x1)
    0xef6e: vef6e(0x3df8d) = CONST 
    0xef8e: JUMP vef6e(0x3df8d)

    Begin block 0x3df8d
    prev=[0x181a], succ=[]
    =================================
    0x3df8f: RETURNPRIVATE v1805arg0, v1820

}

function 0x18ad(v18adarg0) private {
    Begin block 0x18ad
    prev=[], succ=[0x18ba, 0x18c2]
    =================================
    0x18ae: v18ae(0x0) = CONST 
    0x18b0: v18b0(0x5) = CONST 
    0x18b3: v18b3 = SLOAD v18b0(0x5)
    0x18b4: v18b4 = EQ v18b3, v18b0(0x5)
    0x18b5: v18b5 = ISZERO v18b4
    0x18b6: v18b6(0x18c2) = CONST 
    0x18b9: JUMPI v18b6(0x18c2), v18b5

    Begin block 0x18ba
    prev=[0x18ad], succ=[0x2a81c]
    =================================
    0x18ba: v18ba(0x0) = CONST 
    0x18be: v18be(0x2a81c) = CONST 
    0x18c1: JUMP v18be(0x2a81c)

    Begin block 0x2a81c
    prev=[0x18ba], succ=[]
    =================================
    0x2a81e: RETURNPRIVATE v18adarg0, v18ba(0x0)

    Begin block 0x18c2
    prev=[0x18ad], succ=[0x18d5, 0x18d6]
    =================================
    0x18c3: v18c3(0x4) = CONST 
    0x18c5: v18c5 = SLOAD v18c3(0x4)
    0x18c6: v18c6(0x2) = CONST 
    0x18c8: v18c8(0x5) = CONST 
    0x18ca: v18ca = SLOAD v18c8(0x5)
    0x18cc: v18cc = SLOAD v18c6(0x2)
    0x18ce: v18ce = LT v18ca, v18cc
    0x18cf: v18cf = ISZERO v18ce
    0x18d0: v18d0 = ISZERO v18cf
    0x18d1: v18d1(0x18d6) = CONST 
    0x18d4: JUMPI v18d1(0x18d6), v18d0

    Begin block 0x18d5
    prev=[0x18c2], succ=[]
    =================================
    0x18d5: THROW 

    Begin block 0x18d6
    prev=[0x18c2], succ=[0x3dfaf]
    =================================
    0x18d8: v18d8(0x0) = CONST 
    0x18da: MSTORE v18d8(0x0), v18c6(0x2)
    0x18db: v18db(0x20) = CONST 
    0x18dd: v18dd(0x0) = CONST 
    0x18df: v18df = SHA3 v18dd(0x0), v18db(0x20)
    0x18e0: v18e0 = ADD v18df, v18ca
    0x18e1: v18e1 = SLOAD v18e0
    0x18e2: v18e2 = SUB v18e1, v18c5
    0xf96e: vf96e(0x3dfaf) = CONST 
    0xf98e: JUMP vf96e(0x3dfaf)

    Begin block 0x3dfaf
    prev=[0x18d6], succ=[]
    =================================
    0x3dfb1: RETURNPRIVATE v18adarg0, v18e2

}

function 0x18ee(v18eearg0, v18eearg1, v18eearg2) private {
    Begin block 0x18ee
    prev=[], succ=[0x18fe, 0x1902]
    =================================
    0x18ef: v18ef(0x0) = CONST 
    0x18f2: v18f2(0x0) = CONST 
    0x18f4: v18f4(0x5) = CONST 
    0x18f7: v18f7 = SLOAD v18f4(0x5)
    0x18f8: v18f8 = EQ v18f7, v18f4(0x5)
    0x18f9: v18f9 = ISZERO v18f8
    0x18fa: v18fa(0x1902) = CONST 
    0x18fd: JUMPI v18fa(0x1902), v18f9

    Begin block 0x18fe
    prev=[0x18ee], succ=[0x1902]
    =================================
    0x18fe: v18fe(0x0) = CONST 
    0x1036e: v1036e(0x1902) = CONST 
    0x1038e: JUMP v1036e(0x1902)

    Begin block 0x1902
    prev=[0x18ee, 0x18fe], succ=[0x1912, 0x1913]
    =================================
    0x1903: v1903(0x2) = CONST 
    0x1905: v1905(0x5) = CONST 
    0x1907: v1907 = SLOAD v1905(0x5)
    0x1909: v1909 = SLOAD v1903(0x2)
    0x190b: v190b = LT v1907, v1909
    0x190c: v190c = ISZERO v190b
    0x190d: v190d = ISZERO v190c
    0x190e: v190e(0x1913) = CONST 
    0x1911: JUMPI v190e(0x1913), v190d

    Begin block 0x1912
    prev=[0x1902], succ=[]
    =================================
    0x1912: THROW 

    Begin block 0x1913
    prev=[0x1902], succ=[0x1926, 0x198e]
    =================================
    0x1915: v1915(0x0) = CONST 
    0x1917: MSTORE v1915(0x0), v1903(0x2)
    0x1918: v1918(0x20) = CONST 
    0x191a: v191a(0x0) = CONST 
    0x191c: v191c = SHA3 v191a(0x0), v1918(0x20)
    0x191d: v191d = ADD v191c, v1907
    0x191e: v191e = SLOAD v191d
    0x1920: v1920 = GT v18eearg1, v191e
    0x1921: v1921 = ISZERO v1920
    0x1922: v1922(0x198e) = CONST 
    0x1925: JUMPI v1922(0x198e), v1921

    Begin block 0x1926
    prev=[0x1913], succ=[0x1935, 0x1936]
    =================================
    0x1926: v1926(0x2) = CONST 
    0x1928: v1928(0x5) = CONST 
    0x192a: v192a = SLOAD v1928(0x5)
    0x192c: v192c = SLOAD v1926(0x2)
    0x192e: v192e = LT v192a, v192c
    0x192f: v192f = ISZERO v192e
    0x1930: v1930 = ISZERO v192f
    0x1931: v1931(0x1936) = CONST 
    0x1934: JUMPI v1931(0x1936), v1930

    Begin block 0x1935
    prev=[0x1926], succ=[]
    =================================
    0x1935: THROW 

    Begin block 0x1936
    prev=[0x1926], succ=[0x195a, 0x195b]
    =================================
    0x1938: v1938(0x0) = CONST 
    0x193a: MSTORE v1938(0x0), v1926(0x2)
    0x193b: v193b(0x20) = CONST 
    0x193d: v193d(0x0) = CONST 
    0x193f: v193f = SHA3 v193d(0x0), v193b(0x20)
    0x1940: v1940 = ADD v193f, v192a
    0x1941: v1941 = SLOAD v1940
    0x1943: v1943 = SUB v18eearg1, v1941
    0x1948: v1948 = SUB v18eearg0, v1943
    0x194b: v194b(0x3) = CONST 
    0x194d: v194d(0x5) = CONST 
    0x194f: v194f = SLOAD v194d(0x5)
    0x1951: v1951 = SLOAD v194b(0x3)
    0x1953: v1953 = LT v194f, v1951
    0x1954: v1954 = ISZERO v1953
    0x1955: v1955 = ISZERO v1954
    0x1956: v1956(0x195b) = CONST 
    0x1959: JUMPI v1956(0x195b), v1955

    Begin block 0x195a
    prev=[0x1936], succ=[]
    =================================
    0x195a: THROW 

    Begin block 0x195b
    prev=[0x1936], succ=[0x1985]
    =================================
    0x195d: v195d(0x0) = CONST 
    0x195f: MSTORE v195d(0x0), v194b(0x3)
    0x1960: v1960(0x20) = CONST 
    0x1962: v1962(0x0) = CONST 
    0x1964: v1964 = SHA3 v1962(0x0), v1960(0x20)
    0x1965: v1965 = ADD v1964, v194f
    0x1966: v1966 = SLOAD v1965
    0x1968: v1968 = MUL v1948, v1966
    0x196b: v196b(0x1) = CONST 
    0x196d: v196d(0x5) = CONST 
    0x196f: v196f(0x0) = CONST 
    0x1973: v1973 = SLOAD v196d(0x5)
    0x1974: v1974 = ADD v1973, v196b(0x1)
    0x197a: SSTORE v196d(0x5), v1974
    0x197c: v197c(0x1985) = CONST 
    0x1981: v1981(0x18ee) = CONST 
    0x1984: v1984_0 = CALLPRIVATE v1981(0x18ee), v1943, v18eearg1, v197c(0x1985)

    Begin block 0x1985
    prev=[0x195b], succ=[0x2a83e]
    =================================
    0x1987: v1987 = ADD v1968, v1984_0
    0x198a: v198a(0x2a83e) = CONST 
    0x198d: JUMP v198a(0x2a83e)

    Begin block 0x2a83e
    prev=[0x1985], succ=[]
    =================================
    0x2a848: RETURNPRIVATE v18eearg2, v1987

    Begin block 0x198e
    prev=[0x1913], succ=[0x199e, 0x199f]
    =================================
    0x198f: v198f(0x3) = CONST 
    0x1991: v1991(0x5) = CONST 
    0x1993: v1993 = SLOAD v1991(0x5)
    0x1995: v1995 = SLOAD v198f(0x3)
    0x1997: v1997 = LT v1993, v1995
    0x1998: v1998 = ISZERO v1997
    0x1999: v1999 = ISZERO v1998
    0x199a: v199a(0x199f) = CONST 
    0x199d: JUMPI v199a(0x199f), v1999

    Begin block 0x199e
    prev=[0x198e], succ=[]
    =================================
    0x199e: THROW 

    Begin block 0x199f
    prev=[0x198e], succ=[0x3dfd1]
    =================================
    0x19a1: v19a1(0x0) = CONST 
    0x19a3: MSTORE v19a1(0x0), v198f(0x3)
    0x19a4: v19a4(0x20) = CONST 
    0x19a6: v19a6(0x0) = CONST 
    0x19a8: v19a8 = SHA3 v19a6(0x0), v19a4(0x20)
    0x19a9: v19a9 = ADD v19a8, v1993
    0x19aa: v19aa = SLOAD v19a9
    0x19ac: v19ac = MUL v18eearg0, v19aa
    0x10d6e: v10d6e(0x3dfd1) = CONST 
    0x10d8e: JUMP v10d6e(0x3dfd1)

    Begin block 0x3dfd1
    prev=[0x199f], succ=[]
    =================================
    0x3dfdb: RETURNPRIVATE v18eearg2, v19ac

}

function 0x1ad2(v1ad2arg0) private {
    Begin block 0x1ad2
    prev=[], succ=[0x1ade, 0x2a868]
    =================================
    0x1ad3: v1ad3(0xa) = CONST 
    0x1ad5: v1ad5 = SLOAD v1ad3(0xa)
    0x1ad6: v1ad6 = TIMESTAMP 
    0x1ad7: v1ad7 = LT v1ad6, v1ad5
    0x1ad8: v1ad8 = ISZERO v1ad7
    0x1ad9: v1ad9 = ISZERO v1ad8
    0x1ada: v1ada(0x2a868) = CONST 
    0x1add: JUMPI v1ada(0x2a868), v1ad9

    Begin block 0x1ade
    prev=[0x1ad2], succ=[0x1af5, 0x1b07]
    =================================
    0x1ade: v1ade(0x9) = CONST 
    0x1ae0: v1ae0(0x0) = CONST 
    0x1ae3: v1ae3 = SLOAD v1ade(0x9)
    0x1ae5: v1ae5(0x100) = CONST 
    0x1ae8: v1ae8(0x1) = EXP v1ae5(0x100), v1ae0(0x0)
    0x1aea: v1aea = DIV v1ae3, v1ae8(0x1)
    0x1aeb: v1aeb(0xff) = CONST 
    0x1aed: v1aed = AND v1aeb(0xff), v1aea
    0x1aee: v1aee = ISZERO v1aed
    0x1af0: v1af0 = ISZERO v1aee
    0x1af1: v1af1(0x1b07) = CONST 
    0x1af4: JUMPI v1af1(0x1b07), v1af0

    Begin block 0x1af5
    prev=[0x1ade], succ=[0x1b07]
    =================================
    0x1af6: v1af6(0x9) = CONST 
    0x1af8: v1af8(0x1) = CONST 
    0x1afb: v1afb = SLOAD v1af6(0x9)
    0x1afd: v1afd(0x100) = CONST 
    0x1b00: v1b00(0x100) = EXP v1afd(0x100), v1af8(0x1)
    0x1b02: v1b02 = DIV v1afb, v1b00(0x100)
    0x1b03: v1b03(0xff) = CONST 
    0x1b05: v1b05 = AND v1b03(0xff), v1b02
    0x1b06: v1b06 = ISZERO v1b05
    0x1176e: v1176e(0x1b07) = CONST 
    0x1178e: JUMP v1176e(0x1b07)

    Begin block 0x1b07
    prev=[0x1ade, 0x1af5], succ=[0x1b0d, 0x1c67]
    =================================
    0x1b07_0x0: v1b07_0 = PHI v1aee, v1b06
    0x1b08: v1b08 = ISZERO v1b07_0
    0x1b09: v1b09(0x1c67) = CONST 
    0x1b0c: JUMPI v1b09(0x1c67), v1b08

    Begin block 0x1b0d
    prev=[0x1b07], succ=[0x1b22, 0x1b83]
    =================================
    0x1b0d: v1b0d(0x9) = CONST 
    0x1b0f: v1b0f(0x2) = CONST 
    0x1b12: v1b12 = SLOAD v1b0d(0x9)
    0x1b14: v1b14(0x100) = CONST 
    0x1b17: v1b17(0x10000) = EXP v1b14(0x100), v1b0f(0x2)
    0x1b19: v1b19 = DIV v1b12, v1b17(0x10000)
    0x1b1a: v1b1a(0xff) = CONST 
    0x1b1c: v1b1c = AND v1b1a(0xff), v1b19
    0x1b1d: v1b1d = ISZERO v1b1c
    0x1b1e: v1b1e(0x1b83) = CONST 
    0x1b21: JUMPI v1b1e(0x1b83), v1b1d

    Begin block 0x1b22
    prev=[0x1b0d], succ=[0x1c62]
    =================================
    0x1b22: v1b22(0x1) = CONST 
    0x1b24: v1b24(0x9) = CONST 
    0x1b26: v1b26(0x1) = CONST 
    0x1b28: v1b28(0x100) = CONST 
    0x1b2b: v1b2b(0x100) = EXP v1b28(0x100), v1b26(0x1)
    0x1b2d: v1b2d = SLOAD v1b24(0x9)
    0x1b2f: v1b2f(0xff) = CONST 
    0x1b31: v1b31(0xff00) = MUL v1b2f(0xff), v1b2b(0x100)
    0x1b32: v1b32(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v1b31(0xff00)
    0x1b33: v1b33 = AND v1b32(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v1b2d
    0x1b36: v1b36(0x0) = ISZERO v1b22(0x1)
    0x1b37: v1b37(0x1) = ISZERO v1b36(0x0)
    0x1b38: v1b38(0x100) = MUL v1b37(0x1), v1b2b(0x100)
    0x1b39: v1b39 = OR v1b38(0x100), v1b33
    0x1b3b: SSTORE v1b24(0x9), v1b39
    0x1b3d: v1b3d(0xe) = CONST 
    0x1b3f: v1b3f = SLOAD v1b3d(0xe)
    0x1b40: v1b40(0xa) = CONST 
    0x1b44: SSTORE v1b40(0xa), v1b3f
    0x1b46: v1b46(0x24f7a980d4f032f59e7197d51a3cd619f138504a9b0da6fee19a08985863775e) = CONST 
    0x1b67: v1b67(0xa) = CONST 
    0x1b69: v1b69 = SLOAD v1b67(0xa)
    0x1b6a: v1b6a(0x40) = CONST 
    0x1b6c: v1b6c = MLOAD v1b6a(0x40)
    0x1b70: MSTORE v1b6c, v1b69
    0x1b71: v1b71(0x20) = CONST 
    0x1b73: v1b73 = ADD v1b71(0x20), v1b6c
    0x1b77: v1b77(0x40) = CONST 
    0x1b79: v1b79 = MLOAD v1b77(0x40)
    0x1b7c: v1b7c = SUB v1b73, v1b79
    0x1b7e: LOG1 v1b79, v1b7c, v1b46(0x24f7a980d4f032f59e7197d51a3cd619f138504a9b0da6fee19a08985863775e)
    0x1b7f: v1b7f(0x1c62) = CONST 
    0x1b82: JUMP v1b7f(0x1c62)

    Begin block 0x1c62
    prev=[0x1b22, 0x1c61], succ=[0x2a889]
    =================================
    0x1c63: v1c63(0x2a889) = CONST 
    0x1c66: JUMP v1c63(0x2a889)

    Begin block 0x2a889
    prev=[0x1c62], succ=[0x516b0]
    =================================
    0x3dedd: v3dedd(0x516b0) = CONST 
    0x3defd: JUMP v3dedd(0x516b0)

    Begin block 0x516b0
    prev=[0x2a889], succ=[]
    =================================
    0x516b1: RETURNPRIVATE v1ad2arg0

    Begin block 0x1b83
    prev=[0x1b0d], succ=[0x1b8e, 0x1bef]
    =================================
    0x1b84: v1b84(0x5) = CONST 
    0x1b87: v1b87 = SLOAD v1b84(0x5)
    0x1b88: v1b88 = EQ v1b87, v1b84(0x5)
    0x1b89: v1b89 = ISZERO v1b88
    0x1b8a: v1b8a(0x1bef) = CONST 
    0x1b8d: JUMPI v1b8a(0x1bef), v1b89

    Begin block 0x1b8e
    prev=[0x1b83], succ=[0x1c61]
    =================================
    0x1b8e: v1b8e(0x1) = CONST 
    0x1b90: v1b90(0x9) = CONST 
    0x1b92: v1b92(0x1) = CONST 
    0x1b94: v1b94(0x100) = CONST 
    0x1b97: v1b97(0x100) = EXP v1b94(0x100), v1b92(0x1)
    0x1b99: v1b99 = SLOAD v1b90(0x9)
    0x1b9b: v1b9b(0xff) = CONST 
    0x1b9d: v1b9d(0xff00) = MUL v1b9b(0xff), v1b97(0x100)
    0x1b9e: v1b9e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v1b9d(0xff00)
    0x1b9f: v1b9f = AND v1b9e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v1b99
    0x1ba2: v1ba2(0x0) = ISZERO v1b8e(0x1)
    0x1ba3: v1ba3(0x1) = ISZERO v1ba2(0x0)
    0x1ba4: v1ba4(0x100) = MUL v1ba3(0x1), v1b97(0x100)
    0x1ba5: v1ba5 = OR v1ba4(0x100), v1b9f
    0x1ba7: SSTORE v1b90(0x9), v1ba5
    0x1ba9: v1ba9(0xb) = CONST 
    0x1bab: v1bab = SLOAD v1ba9(0xb)
    0x1bac: v1bac(0xa) = CONST 
    0x1bb0: SSTORE v1bac(0xa), v1bab
    0x1bb2: v1bb2(0x24f7a980d4f032f59e7197d51a3cd619f138504a9b0da6fee19a08985863775e) = CONST 
    0x1bd3: v1bd3(0xa) = CONST 
    0x1bd5: v1bd5 = SLOAD v1bd3(0xa)
    0x1bd6: v1bd6(0x40) = CONST 
    0x1bd8: v1bd8 = MLOAD v1bd6(0x40)
    0x1bdc: MSTORE v1bd8, v1bd5
    0x1bdd: v1bdd(0x20) = CONST 
    0x1bdf: v1bdf = ADD v1bdd(0x20), v1bd8
    0x1be3: v1be3(0x40) = CONST 
    0x1be5: v1be5 = MLOAD v1be3(0x40)
    0x1be8: v1be8 = SUB v1bdf, v1be5
    0x1bea: LOG1 v1be5, v1be8, v1bb2(0x24f7a980d4f032f59e7197d51a3cd619f138504a9b0da6fee19a08985863775e)
    0x1beb: v1beb(0x1c61) = CONST 
    0x1bee: JUMP v1beb(0x1c61)

    Begin block 0x1c61
    prev=[0x1b8e, 0x1bef], succ=[0x1c62]
    =================================
    0x12b6e: v12b6e(0x1c62) = CONST 
    0x12b8e: JUMP v12b6e(0x1c62)

    Begin block 0x1bef
    prev=[0x1b83], succ=[0x1c61]
    =================================
    0x1bf0: v1bf0(0xd) = CONST 
    0x1bf2: v1bf2 = SLOAD v1bf0(0xd)
    0x1bf3: v1bf3(0xa) = CONST 
    0x1bf7: SSTORE v1bf3(0xa), v1bf2
    0x1bf9: v1bf9(0x1) = CONST 
    0x1bfb: v1bfb(0x9) = CONST 
    0x1bfd: v1bfd(0x2) = CONST 
    0x1bff: v1bff(0x100) = CONST 
    0x1c02: v1c02(0x10000) = EXP v1bff(0x100), v1bfd(0x2)
    0x1c04: v1c04 = SLOAD v1bfb(0x9)
    0x1c06: v1c06(0xff) = CONST 
    0x1c08: v1c08(0xff0000) = MUL v1c06(0xff), v1c02(0x10000)
    0x1c09: v1c09(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffff) = NOT v1c08(0xff0000)
    0x1c0a: v1c0a = AND v1c09(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffff), v1c04
    0x1c0d: v1c0d(0x0) = ISZERO v1bf9(0x1)
    0x1c0e: v1c0e(0x1) = ISZERO v1c0d(0x0)
    0x1c0f: v1c0f(0x10000) = MUL v1c0e(0x1), v1c02(0x10000)
    0x1c10: v1c10 = OR v1c0f(0x10000), v1c0a
    0x1c12: SSTORE v1bfb(0x9), v1c10
    0x1c14: v1c14(0xd157e8167dfe7e28a6a152fd1fa166e7e3404cf58c49c769442efce28d387e00) = CONST 
    0x1c35: v1c35(0xa) = CONST 
    0x1c37: v1c37 = SLOAD v1c35(0xa)
    0x1c38: v1c38(0xb) = CONST 
    0x1c3a: v1c3a = SLOAD v1c38(0xb)
    0x1c3b: v1c3b(0xc) = CONST 
    0x1c3d: v1c3d = SLOAD v1c3b(0xc)
    0x1c3e: v1c3e(0x40) = CONST 
    0x1c40: v1c40 = MLOAD v1c3e(0x40)
    0x1c44: MSTORE v1c40, v1c37
    0x1c45: v1c45(0x20) = CONST 
    0x1c47: v1c47 = ADD v1c45(0x20), v1c40
    0x1c4a: MSTORE v1c47, v1c3a
    0x1c4b: v1c4b(0x20) = CONST 
    0x1c4d: v1c4d = ADD v1c4b(0x20), v1c47
    0x1c50: MSTORE v1c4d, v1c3d
    0x1c51: v1c51(0x20) = CONST 
    0x1c53: v1c53 = ADD v1c51(0x20), v1c4d
    0x1c59: v1c59(0x40) = CONST 
    0x1c5b: v1c5b = MLOAD v1c59(0x40)
    0x1c5e: v1c5e = SUB v1c53, v1c5b
    0x1c60: LOG1 v1c5b, v1c5e, v1c14(0xd157e8167dfe7e28a6a152fd1fa166e7e3404cf58c49c769442efce28d387e00)
    0x1216e: v1216e(0x1c61) = CONST 
    0x1218e: JUMP v1216e(0x1c61)

    Begin block 0x1c67
    prev=[0x1b07], succ=[0x1c7d, 0x1d19]
    =================================
    0x1c68: v1c68(0x9) = CONST 
    0x1c6a: v1c6a(0x1) = CONST 
    0x1c6d: v1c6d = SLOAD v1c68(0x9)
    0x1c6f: v1c6f(0x100) = CONST 
    0x1c72: v1c72(0x100) = EXP v1c6f(0x100), v1c6a(0x1)
    0x1c74: v1c74 = DIV v1c6d, v1c72(0x100)
    0x1c75: v1c75(0xff) = CONST 
    0x1c77: v1c77 = AND v1c75(0xff), v1c74
    0x1c78: v1c78 = ISZERO v1c77
    0x1c79: v1c79(0x1d19) = CONST 
    0x1c7c: JUMPI v1c79(0x1d19), v1c78

    Begin block 0x1c7d
    prev=[0x1c67], succ=[0x1cc8, 0x1cd5]
    =================================
    0x1c7d: v1c7d(0x1) = CONST 
    0x1c7f: v1c7f(0x9) = CONST 
    0x1c81: v1c81(0x0) = CONST 
    0x1c83: v1c83(0x100) = CONST 
    0x1c86: v1c86(0x1) = EXP v1c83(0x100), v1c81(0x0)
    0x1c88: v1c88 = SLOAD v1c7f(0x9)
    0x1c8a: v1c8a(0xff) = CONST 
    0x1c8c: v1c8c(0xff) = MUL v1c8a(0xff), v1c86(0x1)
    0x1c8d: v1c8d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1c8c(0xff)
    0x1c8e: v1c8e = AND v1c8d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1c88
    0x1c91: v1c91(0x0) = ISZERO v1c7d(0x1)
    0x1c92: v1c92(0x1) = ISZERO v1c91(0x0)
    0x1c93: v1c93(0x1) = MUL v1c92(0x1), v1c86(0x1)
    0x1c94: v1c94 = OR v1c93(0x1), v1c8e
    0x1c96: SSTORE v1c7f(0x9), v1c94
    0x1c98: v1c98(0x0) = CONST 
    0x1c9a: v1c9a(0x9) = CONST 
    0x1c9c: v1c9c(0x1) = CONST 
    0x1c9e: v1c9e(0x100) = CONST 
    0x1ca1: v1ca1(0x100) = EXP v1c9e(0x100), v1c9c(0x1)
    0x1ca3: v1ca3 = SLOAD v1c9a(0x9)
    0x1ca5: v1ca5(0xff) = CONST 
    0x1ca7: v1ca7(0xff00) = MUL v1ca5(0xff), v1ca1(0x100)
    0x1ca8: v1ca8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v1ca7(0xff00)
    0x1ca9: v1ca9 = AND v1ca8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v1ca3
    0x1cac: v1cac(0x1) = ISZERO v1c98(0x0)
    0x1cad: v1cad(0x0) = ISZERO v1cac(0x1)
    0x1cae: v1cae(0x0) = MUL v1cad(0x0), v1ca1(0x100)
    0x1caf: v1caf = OR v1cae(0x0), v1ca9
    0x1cb1: SSTORE v1c9a(0x9), v1caf
    0x1cb3: v1cb3(0x9) = CONST 
    0x1cb5: v1cb5(0x2) = CONST 
    0x1cb8: v1cb8 = SLOAD v1cb3(0x9)
    0x1cba: v1cba(0x100) = CONST 
    0x1cbd: v1cbd(0x10000) = EXP v1cba(0x100), v1cb5(0x2)
    0x1cbf: v1cbf = DIV v1cb8, v1cbd(0x10000)
    0x1cc0: v1cc0(0xff) = CONST 
    0x1cc2: v1cc2 = AND v1cc0(0xff), v1cbf
    0x1cc3: v1cc3 = ISZERO v1cc2
    0x1cc4: v1cc4(0x1cd5) = CONST 
    0x1cc7: JUMPI v1cc4(0x1cd5), v1cc3

    Begin block 0x1cc8
    prev=[0x1c7d], succ=[0x1cdf]
    =================================
    0x1cc8: v1cc8(0xf) = CONST 
    0x1cca: v1cca = SLOAD v1cc8(0xf)
    0x1ccb: v1ccb(0xa) = CONST 
    0x1ccf: SSTORE v1ccb(0xa), v1cca
    0x1cd1: v1cd1(0x1cdf) = CONST 
    0x1cd4: JUMP v1cd1(0x1cdf)

    Begin block 0x1cdf
    prev=[0x1cc8, 0x1cd5], succ=[0x1d19]
    =================================
    0x1ce0: v1ce0(0x4ebcdc2b14eacac39cf3ffaa28fc33f98e82cb4ce5d3002187b611b4d7a8b398) = CONST 
    0x1d01: v1d01(0xa) = CONST 
    0x1d03: v1d03 = SLOAD v1d01(0xa)
    0x1d04: v1d04(0x40) = CONST 
    0x1d06: v1d06 = MLOAD v1d04(0x40)
    0x1d0a: MSTORE v1d06, v1d03
    0x1d0b: v1d0b(0x20) = CONST 
    0x1d0d: v1d0d = ADD v1d0b(0x20), v1d06
    0x1d11: v1d11(0x40) = CONST 
    0x1d13: v1d13 = MLOAD v1d11(0x40)
    0x1d16: v1d16 = SUB v1d0d, v1d13
    0x1d18: LOG1 v1d13, v1d16, v1ce0(0x4ebcdc2b14eacac39cf3ffaa28fc33f98e82cb4ce5d3002187b611b4d7a8b398)
    0x13f6e: v13f6e(0x1d19) = CONST 
    0x13f8e: JUMP v13f6e(0x1d19)

    Begin block 0x1d19
    prev=[0x1c67, 0x1cdf], succ=[0x3dffb]
    =================================
    0x1496e: v1496e(0x3dffb) = CONST 
    0x1498e: JUMP v1496e(0x3dffb)

    Begin block 0x3dffb
    prev=[0x1d19], succ=[0x516d1]
    =================================
    0x5164f: v5164f(0x516d1) = CONST 
    0x5166f: JUMP v5164f(0x516d1)

    Begin block 0x516d1
    prev=[0x3dffb], succ=[]
    =================================
    0x516d2: RETURNPRIVATE v1ad2arg0

    Begin block 0x1cd5
    prev=[0x1c7d], succ=[0x1cdf]
    =================================
    0x1cd6: v1cd6(0xc) = CONST 
    0x1cd8: v1cd8 = SLOAD v1cd6(0xc)
    0x1cd9: v1cd9(0xa) = CONST 
    0x1cdd: SSTORE v1cd9(0xa), v1cd8
    0x1356e: v1356e(0x1cdf) = CONST 
    0x1358e: JUMP v1356e(0x1cdf)

    Begin block 0x2a868
    prev=[0x1ad2], succ=[]
    =================================
    0x2a869: RETURNPRIVATE v1ad2arg0

}

function name()() public {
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
    prev=[0x2aa], succ=[0x2bf]
    =================================
    0x2b8: v2b8(0x2bf) = CONST 
    0x2bb: v2bb(0xaf1) = CONST 
    0x2be: v2be_0, v2be_1 = CALLPRIVATE v2bb(0xaf1), v2b8(0x2bf)

    Begin block 0x2bf
    prev=[0x2b6], succ=[0x2e4]
    =================================
    0x2c0: v2c0(0x40) = CONST 
    0x2c2: v2c2 = MLOAD v2c0(0x40)
    0x2c5: v2c5(0x20) = CONST 
    0x2c7: v2c7 = ADD v2c5(0x20), v2c2
    0x2ca: v2ca = SUB v2c7, v2c2
    0x2cc: MSTORE v2c2, v2ca
    0x2d0: v2d0 = MLOAD v2be_0
    0x2d2: MSTORE v2c7, v2d0
    0x2d3: v2d3(0x20) = CONST 
    0x2d5: v2d5 = ADD v2d3(0x20), v2c7
    0x2d9: v2d9 = MLOAD v2be_0
    0x2db: v2db(0x20) = CONST 
    0x2dd: v2dd = ADD v2db(0x20), v2be_0
    0x2e2: v2e2(0x0) = CONST 
    0x596e: v596e(0x2e4) = CONST 
    0x598e: JUMP v596e(0x2e4)

    Begin block 0x2e4
    prev=[0x2bf, 0x2ed], succ=[0x2ed, 0x2ff]
    =================================
    0x2e4_0x0: v2e4_0 = PHI v2e2(0x0), v2f8
    0x2e7: v2e7 = LT v2e4_0, v2d9
    0x2e8: v2e8 = ISZERO v2e7
    0x2e9: v2e9(0x2ff) = CONST 
    0x2ec: JUMPI v2e9(0x2ff), v2e8

    Begin block 0x2ed
    prev=[0x2e4], succ=[0x2e4]
    =================================
    0x2ed_0x0: v2ed_0 = PHI v2e2(0x0), v2f8
    0x2ef: v2ef = ADD v2dd, v2ed_0
    0x2f0: v2f0 = MLOAD v2ef
    0x2f3: v2f3 = ADD v2d5, v2ed_0
    0x2f4: MSTORE v2f3, v2f0
    0x2f5: v2f5(0x20) = CONST 
    0x2f8: v2f8 = ADD v2ed_0, v2f5(0x20)
    0x2fb: v2fb(0x2e4) = CONST 
    0x2fe: JUMP v2fb(0x2e4)

    Begin block 0x2ff
    prev=[0x2e4], succ=[0x313, 0x32c]
    =================================
    0x308: v308 = ADD v2d9, v2d5
    0x30a: v30a(0x1f) = CONST 
    0x30c: v30c = AND v30a(0x1f), v2d9
    0x30e: v30e = ISZERO v30c
    0x30f: v30f(0x32c) = CONST 
    0x312: JUMPI v30f(0x32c), v30e

    Begin block 0x313
    prev=[0x2ff], succ=[0x32c]
    =================================
    0x315: v315 = SUB v308, v30c
    0x317: v317 = MLOAD v315
    0x318: v318(0x1) = CONST 
    0x31b: v31b(0x20) = CONST 
    0x31d: v31d = SUB v31b(0x20), v30c
    0x31e: v31e(0x100) = CONST 
    0x321: v321 = EXP v31e(0x100), v31d
    0x322: v322 = SUB v321, v318(0x1)
    0x323: v323 = NOT v322
    0x324: v324 = AND v323, v317
    0x326: MSTORE v315, v324
    0x327: v327(0x20) = CONST 
    0x329: v329 = ADD v327(0x20), v315
    0x636e: v636e(0x32c) = CONST 
    0x638e: JUMP v636e(0x32c)

    Begin block 0x32c
    prev=[0x2ff, 0x313], succ=[]
    =================================
    0x32c_0x1: v32c_1 = PHI v308, v329
    0x332: v332(0x40) = CONST 
    0x334: v334 = MLOAD v332(0x40)
    0x337: v337 = SUB v32c_1, v334
    0x339: RETURN v334, v337

}

function approve(address,uint256)() public {
    Begin block 0x33a
    prev=[], succ=[0x342, 0x346]
    =================================
    0x33b: v33b = CALLVALUE 
    0x33d: v33d = ISZERO v33b
    0x33e: v33e(0x346) = CONST 
    0x341: JUMPI v33e(0x346), v33d

    Begin block 0x342
    prev=[0x33a], succ=[]
    =================================
    0x342: v342(0x0) = CONST 
    0x345: REVERT v342(0x0), v342(0x0)

    Begin block 0x346
    prev=[0x33a], succ=[0xb8f]
    =================================
    0x348: v348(0x385) = CONST 
    0x34b: v34b(0x4) = CONST 
    0x34e: v34e = CALLDATASIZE 
    0x34f: v34f = SUB v34e, v34b(0x4)
    0x351: v351 = ADD v34b(0x4), v34f
    0x355: v355 = CALLDATALOAD v34b(0x4)
    0x356: v356(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36b: v36b = AND v356(0xffffffffffffffffffffffffffffffffffffffff), v355
    0x36d: v36d(0x20) = CONST 
    0x36f: v36f(0x24) = ADD v36d(0x20), v34b(0x4)
    0x375: v375 = CALLDATALOAD v36f(0x24)
    0x377: v377(0x20) = CONST 
    0x379: v379(0x44) = ADD v377(0x20), v36f(0x24)
    0x381: v381(0xb8f) = CONST 
    0x384: JUMP v381(0xb8f)

    Begin block 0xb8f
    prev=[0x346], succ=[0x385]
    =================================
    0xb90: vb90(0x0) = CONST 
    0xb93: vb93(0x15) = CONST 
    0xb95: vb95(0x0) = CONST 
    0xb97: vb97 = CALLER 
    0xb98: vb98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbad: vbad = AND vb98(0xffffffffffffffffffffffffffffffffffffffff), vb97
    0xbae: vbae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc3: vbc3 = AND vbae(0xffffffffffffffffffffffffffffffffffffffff), vbad
    0xbc5: MSTORE vb95(0x0), vbc3
    0xbc6: vbc6(0x20) = CONST 
    0xbc8: vbc8(0x20) = ADD vbc6(0x20), vb95(0x0)
    0xbcb: MSTORE vbc8(0x20), vb93(0x15)
    0xbcc: vbcc(0x20) = CONST 
    0xbce: vbce(0x40) = ADD vbcc(0x20), vbc8(0x20)
    0xbcf: vbcf(0x0) = CONST 
    0xbd1: vbd1 = SHA3 vbcf(0x0), vbce(0x40)
    0xbd2: vbd2(0x0) = CONST 
    0xbd5: vbd5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbea: vbea = AND vbd5(0xffffffffffffffffffffffffffffffffffffffff), v36b
    0xbeb: vbeb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc00: vc00 = AND vbeb(0xffffffffffffffffffffffffffffffffffffffff), vbea
    0xc02: MSTORE vbd2(0x0), vc00
    0xc03: vc03(0x20) = CONST 
    0xc05: vc05(0x20) = ADD vc03(0x20), vbd2(0x0)
    0xc08: MSTORE vc05(0x20), vbd1
    0xc09: vc09(0x20) = CONST 
    0xc0b: vc0b(0x40) = ADD vc09(0x20), vc05(0x20)
    0xc0c: vc0c(0x0) = CONST 
    0xc0e: vc0e = SHA3 vc0c(0x0), vc0b(0x40)
    0xc11: SSTORE vc0e, v375
    0xc14: vc14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc29: vc29 = AND vc14(0xffffffffffffffffffffffffffffffffffffffff), v36b
    0xc2a: vc2a = CALLER 
    0xc2b: vc2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc40: vc40 = AND vc2b(0xffffffffffffffffffffffffffffffffffffffff), vc2a
    0xc41: vc41(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xc63: vc63(0x40) = CONST 
    0xc65: vc65 = MLOAD vc63(0x40)
    0xc69: MSTORE vc65, v375
    0xc6a: vc6a(0x20) = CONST 
    0xc6c: vc6c = ADD vc6a(0x20), vc65
    0xc70: vc70(0x40) = CONST 
    0xc72: vc72 = MLOAD vc70(0x40)
    0xc75: vc75 = SUB vc6c, vc72
    0xc77: LOG3 vc72, vc75, vc41(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vc40, vc29
    0xc78: vc78(0x1) = CONST 
    0xc80: JUMP v348(0x385)

    Begin block 0x385
    prev=[0xb8f], succ=[]
    =================================
    0x386: v386(0x40) = CONST 
    0x388: v388 = MLOAD v386(0x40)
    0x38b: v38b = ISZERO vc78(0x1)
    0x38c: v38c = ISZERO v38b
    0x38d: v38d = ISZERO v38c
    0x38e: v38e = ISZERO v38d
    0x390: MSTORE v388, v38e
    0x391: v391(0x20) = CONST 
    0x393: v393 = ADD v391(0x20), v388
    0x397: v397(0x40) = CONST 
    0x399: v399 = MLOAD v397(0x40)
    0x39c: v39c = SUB v393, v399
    0x39e: RETURN v399, v39c

}

function tier()() public {
    Begin block 0x39f
    prev=[], succ=[0x3a7, 0x3ab]
    =================================
    0x3a0: v3a0 = CALLVALUE 
    0x3a2: v3a2 = ISZERO v3a0
    0x3a3: v3a3(0x3ab) = CONST 
    0x3a6: JUMPI v3a3(0x3ab), v3a2

    Begin block 0x3a7
    prev=[0x39f], succ=[]
    =================================
    0x3a7: v3a7(0x0) = CONST 
    0x3aa: REVERT v3a7(0x0), v3a7(0x0)

    Begin block 0x3ab
    prev=[0x39f], succ=[0xc81]
    =================================
    0x3ad: v3ad(0x3b4) = CONST 
    0x3b0: v3b0(0xc81) = CONST 
    0x3b3: JUMP v3b0(0xc81)

    Begin block 0xc81
    prev=[0x3ab], succ=[0x3b4]
    =================================
    0xc82: vc82(0x5) = CONST 
    0xc84: vc84 = SLOAD vc82(0x5)
    0xc86: JUMP v3ad(0x3b4)

    Begin block 0x3b4
    prev=[0xc81], succ=[]
    =================================
    0x3b5: v3b5(0x40) = CONST 
    0x3b7: v3b7 = MLOAD v3b5(0x40)
    0x3bb: MSTORE v3b7, vc84
    0x3bc: v3bc(0x20) = CONST 
    0x3be: v3be = ADD v3bc(0x20), v3b7
    0x3c2: v3c2(0x40) = CONST 
    0x3c4: v3c4 = MLOAD v3c2(0x40)
    0x3c7: v3c7 = SUB v3be, v3c4
    0x3c9: RETURN v3c4, v3c7

}

function totalSupply()() public {
    Begin block 0x3ca
    prev=[], succ=[0x3d2, 0x3d6]
    =================================
    0x3cb: v3cb = CALLVALUE 
    0x3cd: v3cd = ISZERO v3cb
    0x3ce: v3ce(0x3d6) = CONST 
    0x3d1: JUMPI v3ce(0x3d6), v3cd

    Begin block 0x3d2
    prev=[0x3ca], succ=[]
    =================================
    0x3d2: v3d2(0x0) = CONST 
    0x3d5: REVERT v3d2(0x0), v3d2(0x0)

    Begin block 0x3d6
    prev=[0x3ca], succ=[0xc87]
    =================================
    0x3d8: v3d8(0x3df) = CONST 
    0x3db: v3db(0xc87) = CONST 
    0x3de: JUMP v3db(0xc87)

    Begin block 0xc87
    prev=[0x3d6], succ=[0x3df]
    =================================
    0xc88: vc88(0x0) = CONST 
    0xc8a: vc8a(0x1) = CONST 
    0xc8c: vc8c = SLOAD vc8a(0x1)
    0xc90: JUMP v3d8(0x3df)

    Begin block 0x3df
    prev=[0xc87], succ=[]
    =================================
    0x3e0: v3e0(0x40) = CONST 
    0x3e2: v3e2 = MLOAD v3e0(0x40)
    0x3e6: MSTORE v3e2, vc8c
    0x3e7: v3e7(0x20) = CONST 
    0x3e9: v3e9 = ADD v3e7(0x20), v3e2
    0x3ed: v3ed(0x40) = CONST 
    0x3ef: v3ef = MLOAD v3ed(0x40)
    0x3f2: v3f2 = SUB v3e9, v3ef
    0x3f4: RETURN v3ef, v3f2

}

function restart()() public {
    Begin block 0x3f5
    prev=[], succ=[0x3fd, 0x401]
    =================================
    0x3f6: v3f6 = CALLVALUE 
    0x3f8: v3f8 = ISZERO v3f6
    0x3f9: v3f9(0x401) = CONST 
    0x3fc: JUMPI v3f9(0x401), v3f8

    Begin block 0x3fd
    prev=[0x3f5], succ=[]
    =================================
    0x3fd: v3fd(0x0) = CONST 
    0x400: REVERT v3fd(0x0), v3fd(0x0)

    Begin block 0x401
    prev=[0x3f5], succ=[0x40a]
    =================================
    0x403: v403(0x40a) = CONST 
    0x406: v406(0xc91) = CONST 
    0x409: CALLPRIVATE v406(0xc91), v403(0x40a)

    Begin block 0x40a
    prev=[0x401], succ=[]
    =================================
    0x40b: STOP 

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x40c
    prev=[], succ=[0x414, 0x418]
    =================================
    0x40d: v40d = CALLVALUE 
    0x40f: v40f = ISZERO v40d
    0x410: v410(0x418) = CONST 
    0x413: JUMPI v410(0x418), v40f

    Begin block 0x414
    prev=[0x40c], succ=[]
    =================================
    0x414: v414(0x0) = CONST 
    0x417: REVERT v414(0x0), v414(0x0)

    Begin block 0x418
    prev=[0x40c], succ=[0xcfb]
    =================================
    0x41a: v41a(0x477) = CONST 
    0x41d: v41d(0x4) = CONST 
    0x420: v420 = CALLDATASIZE 
    0x421: v421 = SUB v420, v41d(0x4)
    0x423: v423 = ADD v41d(0x4), v421
    0x427: v427 = CALLDATALOAD v41d(0x4)
    0x428: v428(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43d: v43d = AND v428(0xffffffffffffffffffffffffffffffffffffffff), v427
    0x43f: v43f(0x20) = CONST 
    0x441: v441(0x24) = ADD v43f(0x20), v41d(0x4)
    0x447: v447 = CALLDATALOAD v441(0x24)
    0x448: v448(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x45d: v45d = AND v448(0xffffffffffffffffffffffffffffffffffffffff), v447
    0x45f: v45f(0x20) = CONST 
    0x461: v461(0x44) = ADD v45f(0x20), v441(0x24)
    0x467: v467 = CALLDATALOAD v461(0x44)
    0x469: v469(0x20) = CONST 
    0x46b: v46b(0x64) = ADD v469(0x20), v461(0x44)
    0x473: v473(0xcfb) = CONST 
    0x476: JUMP v473(0xcfb)

    Begin block 0xcfb
    prev=[0x418], succ=[0xdc7, 0xdcc]
    =================================
    0xcfc: vcfc(0x0) = CONST 
    0xcff: vcff(0x15) = CONST 
    0xd01: vd01(0x0) = CONST 
    0xd04: vd04(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd19: vd19 = AND vd04(0xffffffffffffffffffffffffffffffffffffffff), v43d
    0xd1a: vd1a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd2f: vd2f = AND vd1a(0xffffffffffffffffffffffffffffffffffffffff), vd19
    0xd31: MSTORE vd01(0x0), vd2f
    0xd32: vd32(0x20) = CONST 
    0xd34: vd34(0x20) = ADD vd32(0x20), vd01(0x0)
    0xd37: MSTORE vd34(0x20), vcff(0x15)
    0xd38: vd38(0x20) = CONST 
    0xd3a: vd3a(0x40) = ADD vd38(0x20), vd34(0x20)
    0xd3b: vd3b(0x0) = CONST 
    0xd3d: vd3d = SHA3 vd3b(0x0), vd3a(0x40)
    0xd3e: vd3e(0x0) = CONST 
    0xd40: vd40 = CALLER 
    0xd41: vd41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd56: vd56 = AND vd41(0xffffffffffffffffffffffffffffffffffffffff), vd40
    0xd57: vd57(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd6c: vd6c = AND vd57(0xffffffffffffffffffffffffffffffffffffffff), vd56
    0xd6e: MSTORE vd3e(0x0), vd6c
    0xd6f: vd6f(0x20) = CONST 
    0xd71: vd71(0x20) = ADD vd6f(0x20), vd3e(0x0)
    0xd74: MSTORE vd71(0x20), vd3d
    0xd75: vd75(0x20) = CONST 
    0xd77: vd77(0x40) = ADD vd75(0x20), vd71(0x20)
    0xd78: vd78(0x0) = CONST 
    0xd7a: vd7a = SHA3 vd78(0x0), vd77(0x40)
    0xd7b: vd7b = SLOAD vd7a
    0xd7f: vd7f(0x14) = CONST 
    0xd81: vd81(0x0) = CONST 
    0xd84: vd84(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd99: vd99 = AND vd84(0xffffffffffffffffffffffffffffffffffffffff), v43d
    0xd9a: vd9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdaf: vdaf = AND vd9a(0xffffffffffffffffffffffffffffffffffffffff), vd99
    0xdb1: MSTORE vd81(0x0), vdaf
    0xdb2: vdb2(0x20) = CONST 
    0xdb4: vdb4(0x20) = ADD vdb2(0x20), vd81(0x0)
    0xdb7: MSTORE vdb4(0x20), vd7f(0x14)
    0xdb8: vdb8(0x20) = CONST 
    0xdba: vdba(0x40) = ADD vdb8(0x20), vdb4(0x20)
    0xdbb: vdbb(0x0) = CONST 
    0xdbd: vdbd = SHA3 vdbb(0x0), vdba(0x40)
    0xdbe: vdbe = SLOAD vdbd
    0xdbf: vdbf = LT vdbe, v467
    0xdc0: vdc0 = ISZERO vdbf
    0xdc2: vdc2 = ISZERO vdc0
    0xdc3: vdc3(0xdcc) = CONST 
    0xdc6: JUMPI vdc3(0xdcc), vdc2

    Begin block 0xdc7
    prev=[0xcfb], succ=[0xdcc]
    =================================
    0xdca: vdca = LT vd7b, v467
    0xdcb: vdcb = ISZERO vdca
    0xa96e: va96e(0xdcc) = CONST 
    0xa98e: JUMP va96e(0xdcc)

    Begin block 0xdcc
    prev=[0xcfb, 0xdc7], succ=[0xdd3, 0xdd7]
    =================================
    0xdcc_0x0: vdcc_0 = PHI vdc0, vdcb
    0xdcd: vdcd = ISZERO vdcc_0
    0xdce: vdce = ISZERO vdcd
    0xdcf: vdcf(0xdd7) = CONST 
    0xdd2: JUMPI vdcf(0xdd7), vdce

    Begin block 0xdd3
    prev=[0xdcc], succ=[]
    =================================
    0xdd3: vdd3(0x0) = CONST 
    0xdd6: REVERT vdd3(0x0), vdd3(0x0)

    Begin block 0xdd7
    prev=[0xdcc], succ=[0xe9a, 0xf24]
    =================================
    0xdd9: vdd9(0x14) = CONST 
    0xddb: vddb(0x0) = CONST 
    0xdde: vdde(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdf3: vdf3 = AND vdde(0xffffffffffffffffffffffffffffffffffffffff), v45d
    0xdf4: vdf4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe09: ve09 = AND vdf4(0xffffffffffffffffffffffffffffffffffffffff), vdf3
    0xe0b: MSTORE vddb(0x0), ve09
    0xe0c: ve0c(0x20) = CONST 
    0xe0e: ve0e(0x20) = ADD ve0c(0x20), vddb(0x0)
    0xe11: MSTORE ve0e(0x20), vdd9(0x14)
    0xe12: ve12(0x20) = CONST 
    0xe14: ve14(0x40) = ADD ve12(0x20), ve0e(0x20)
    0xe15: ve15(0x0) = CONST 
    0xe17: ve17 = SHA3 ve15(0x0), ve14(0x40)
    0xe18: ve18(0x0) = CONST 
    0xe1c: ve1c = SLOAD ve17
    0xe1d: ve1d = ADD ve1c, v467
    0xe23: SSTORE ve17, ve1d
    0xe26: ve26(0x14) = CONST 
    0xe28: ve28(0x0) = CONST 
    0xe2b: ve2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe40: ve40 = AND ve2b(0xffffffffffffffffffffffffffffffffffffffff), v43d
    0xe41: ve41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe56: ve56 = AND ve41(0xffffffffffffffffffffffffffffffffffffffff), ve40
    0xe58: MSTORE ve28(0x0), ve56
    0xe59: ve59(0x20) = CONST 
    0xe5b: ve5b(0x20) = ADD ve59(0x20), ve28(0x0)
    0xe5e: MSTORE ve5b(0x20), ve26(0x14)
    0xe5f: ve5f(0x20) = CONST 
    0xe61: ve61(0x40) = ADD ve5f(0x20), ve5b(0x20)
    0xe62: ve62(0x0) = CONST 
    0xe64: ve64 = SHA3 ve62(0x0), ve61(0x40)
    0xe65: ve65(0x0) = CONST 
    0xe69: ve69 = SLOAD ve64
    0xe6a: ve6a = SUB ve69, v467
    0xe70: SSTORE ve64, ve6a
    0xe72: ve72(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe94: ve94 = LT vd7b, ve72(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0xe95: ve95 = ISZERO ve94
    0xe96: ve96(0xf24) = CONST 
    0xe99: JUMPI ve96(0xf24), ve95

    Begin block 0xe9a
    prev=[0xdd7], succ=[0xf24]
    =================================
    0xe9b: ve9b(0x15) = CONST 
    0xe9d: ve9d(0x0) = CONST 
    0xea0: vea0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeb5: veb5 = AND vea0(0xffffffffffffffffffffffffffffffffffffffff), v43d
    0xeb6: veb6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xecb: vecb = AND veb6(0xffffffffffffffffffffffffffffffffffffffff), veb5
    0xecd: MSTORE ve9d(0x0), vecb
    0xece: vece(0x20) = CONST 
    0xed0: ved0(0x20) = ADD vece(0x20), ve9d(0x0)
    0xed3: MSTORE ved0(0x20), ve9b(0x15)
    0xed4: ved4(0x20) = CONST 
    0xed6: ved6(0x40) = ADD ved4(0x20), ved0(0x20)
    0xed7: ved7(0x0) = CONST 
    0xed9: ved9 = SHA3 ved7(0x0), ved6(0x40)
    0xeda: veda(0x0) = CONST 
    0xedc: vedc = CALLER 
    0xedd: vedd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef2: vef2 = AND vedd(0xffffffffffffffffffffffffffffffffffffffff), vedc
    0xef3: vef3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf08: vf08 = AND vef3(0xffffffffffffffffffffffffffffffffffffffff), vef2
    0xf0a: MSTORE veda(0x0), vf08
    0xf0b: vf0b(0x20) = CONST 
    0xf0d: vf0d(0x20) = ADD vf0b(0x20), veda(0x0)
    0xf10: MSTORE vf0d(0x20), ved9
    0xf11: vf11(0x20) = CONST 
    0xf13: vf13(0x40) = ADD vf11(0x20), vf0d(0x20)
    0xf14: vf14(0x0) = CONST 
    0xf16: vf16 = SHA3 vf14(0x0), vf13(0x40)
    0xf17: vf17(0x0) = CONST 
    0xf1b: vf1b = SLOAD vf16
    0xf1c: vf1c = SUB vf1b, v467
    0xf22: SSTORE vf16, vf1c
    0xb36e: vb36e(0xf24) = CONST 
    0xb38e: JUMP vb36e(0xf24)

    Begin block 0xf24
    prev=[0xdd7, 0xe9a], succ=[0x477]
    =================================
    0xf26: vf26(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf3b: vf3b = AND vf26(0xffffffffffffffffffffffffffffffffffffffff), v45d
    0xf3d: vf3d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf52: vf52 = AND vf3d(0xffffffffffffffffffffffffffffffffffffffff), v43d
    0xf53: vf53(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xf75: vf75(0x40) = CONST 
    0xf77: vf77 = MLOAD vf75(0x40)
    0xf7b: MSTORE vf77, v467
    0xf7c: vf7c(0x20) = CONST 
    0xf7e: vf7e = ADD vf7c(0x20), vf77
    0xf82: vf82(0x40) = CONST 
    0xf84: vf84 = MLOAD vf82(0x40)
    0xf87: vf87 = SUB vf7e, vf84
    0xf89: LOG3 vf84, vf87, vf53(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vf52, vf3b
    0xf8a: vf8a(0x1) = CONST 
    0xf94: JUMP v41a(0x477)

    Begin block 0x477
    prev=[0xf24], succ=[]
    =================================
    0x478: v478(0x40) = CONST 
    0x47a: v47a = MLOAD v478(0x40)
    0x47d: v47d = ISZERO vf8a(0x1)
    0x47e: v47e = ISZERO v47d
    0x47f: v47f = ISZERO v47e
    0x480: v480 = ISZERO v47f
    0x482: MSTORE v47a, v480
    0x483: v483(0x20) = CONST 
    0x485: v485 = ADD v483(0x20), v47a
    0x489: v489(0x40) = CONST 
    0x48b: v48b = MLOAD v489(0x40)
    0x48e: v48e = SUB v485, v48b
    0x490: RETURN v48b, v48e

}

function balanceMinusFeesOutstanding()() public {
    Begin block 0x491
    prev=[], succ=[0x499, 0x49d]
    =================================
    0x492: v492 = CALLVALUE 
    0x494: v494 = ISZERO v492
    0x495: v495(0x49d) = CONST 
    0x498: JUMPI v495(0x49d), v494

    Begin block 0x499
    prev=[0x491], succ=[]
    =================================
    0x499: v499(0x0) = CONST 
    0x49c: REVERT v499(0x0), v499(0x0)

    Begin block 0x49d
    prev=[0x491], succ=[0xf95]
    =================================
    0x49f: v49f(0x4a6) = CONST 
    0x4a2: v4a2(0xf95) = CONST 
    0x4a5: JUMP v4a2(0xf95)

    Begin block 0xf95
    prev=[0x49d], succ=[0xfad, 0xfae]
    =================================
    0xf96: vf96(0x0) = CONST 
    0xf98: vf98(0x2710) = CONST 
    0xf9b: vf9b(0x212) = CONST 
    0xf9e: vf9e(0x11) = CONST 
    0xfa0: vfa0 = SLOAD vf9e(0x11)
    0xfa1: vfa1(0x4) = CONST 
    0xfa3: vfa3 = SLOAD vfa1(0x4)
    0xfa4: vfa4 = SUB vfa3, vfa0
    0xfa5: vfa5 = MUL vfa4, vf9b(0x212)
    0xfa7: vfa7(0x0) = ISZERO vf98(0x2710)
    0xfa8: vfa8(0x1) = ISZERO vfa7(0x0)
    0xfa9: vfa9(0xfae) = CONST 
    0xfac: JUMPI vfa9(0xfae), vfa8(0x1)

    Begin block 0xfad
    prev=[0xf95], succ=[]
    =================================
    0xfad: THROW 

    Begin block 0xfae
    prev=[0xf95], succ=[0x4a6]
    =================================
    0xfaf: vfaf = DIV vfa5, vf98(0x2710)
    0xfb0: vfb0(0x12) = CONST 
    0xfb2: vfb2 = SLOAD vfb0(0x12)
    0xfb3: vfb3 = ADD vfb2, vfaf
    0xfb4: vfb4 = ADDRESS 
    0xfb5: vfb5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfca: vfca = AND vfb5(0xffffffffffffffffffffffffffffffffffffffff), vfb4
    0xfcb: vfcb = BALANCE vfca
    0xfcc: vfcc = SUB vfcb, vfb3
    0xfd0: JUMP v49f(0x4a6)

    Begin block 0x4a6
    prev=[0xfae], succ=[]
    =================================
    0x4a7: v4a7(0x40) = CONST 
    0x4a9: v4a9 = MLOAD v4a7(0x40)
    0x4ad: MSTORE v4a9, vfcc
    0x4ae: v4ae(0x20) = CONST 
    0x4b0: v4b0 = ADD v4ae(0x20), v4a9
    0x4b4: v4b4(0x40) = CONST 
    0x4b6: v4b6 = MLOAD v4b4(0x40)
    0x4b9: v4b9 = SUB v4b0, v4b6
    0x4bb: RETURN v4b6, v4b9

}

function decimals()() public {
    Begin block 0x4bc
    prev=[], succ=[0x4c4, 0x4c8]
    =================================
    0x4bd: v4bd = CALLVALUE 
    0x4bf: v4bf = ISZERO v4bd
    0x4c0: v4c0(0x4c8) = CONST 
    0x4c3: JUMPI v4c0(0x4c8), v4bf

    Begin block 0x4c4
    prev=[0x4bc], succ=[]
    =================================
    0x4c4: v4c4(0x0) = CONST 
    0x4c7: REVERT v4c4(0x0), v4c4(0x0)

    Begin block 0x4c8
    prev=[0x4bc], succ=[0xfd1]
    =================================
    0x4ca: v4ca(0x4d1) = CONST 
    0x4cd: v4cd(0xfd1) = CONST 
    0x4d0: JUMP v4cd(0xfd1)

    Begin block 0xfd1
    prev=[0x4c8], succ=[0x4d1]
    =================================
    0xfd2: vfd2(0x7) = CONST 
    0xfd4: vfd4(0x0) = CONST 
    0xfd7: vfd7 = SLOAD vfd2(0x7)
    0xfd9: vfd9(0x100) = CONST 
    0xfdc: vfdc(0x1) = EXP vfd9(0x100), vfd4(0x0)
    0xfde: vfde = DIV vfd7, vfdc(0x1)
    0xfdf: vfdf(0xff) = CONST 
    0xfe1: vfe1 = AND vfdf(0xff), vfde
    0xfe3: JUMP v4ca(0x4d1)

    Begin block 0x4d1
    prev=[0xfd1], succ=[]
    =================================
    0x4d2: v4d2(0x40) = CONST 
    0x4d4: v4d4 = MLOAD v4d2(0x40)
    0x4d7: v4d7(0xff) = CONST 
    0x4d9: v4d9 = AND v4d7(0xff), vfe1
    0x4da: v4da(0xff) = CONST 
    0x4dc: v4dc = AND v4da(0xff), v4d9
    0x4de: MSTORE v4d4, v4dc
    0x4df: v4df(0x20) = CONST 
    0x4e1: v4e1 = ADD v4df(0x20), v4d4
    0x4e5: v4e5(0x40) = CONST 
    0x4e7: v4e7 = MLOAD v4e5(0x40)
    0x4ea: v4ea = SUB v4e1, v4e7
    0x4ec: RETURN v4e7, v4ea

}

function endTime()() public {
    Begin block 0x4ed
    prev=[], succ=[0x4f5, 0x4f9]
    =================================
    0x4ee: v4ee = CALLVALUE 
    0x4f0: v4f0 = ISZERO v4ee
    0x4f1: v4f1(0x4f9) = CONST 
    0x4f4: JUMPI v4f1(0x4f9), v4f0

    Begin block 0x4f5
    prev=[0x4ed], succ=[]
    =================================
    0x4f5: v4f5(0x0) = CONST 
    0x4f8: REVERT v4f5(0x0), v4f5(0x0)

    Begin block 0x4f9
    prev=[0x4ed], succ=[0xfe4]
    =================================
    0x4fb: v4fb(0x502) = CONST 
    0x4fe: v4fe(0xfe4) = CONST 
    0x501: JUMP v4fe(0xfe4)

    Begin block 0xfe4
    prev=[0x4f9], succ=[0x502]
    =================================
    0xfe5: vfe5(0xa) = CONST 
    0xfe7: vfe7 = SLOAD vfe5(0xa)
    0xfe9: JUMP v4fb(0x502)

    Begin block 0x502
    prev=[0xfe4], succ=[]
    =================================
    0x503: v503(0x40) = CONST 
    0x505: v505 = MLOAD v503(0x40)
    0x509: MSTORE v505, vfe7
    0x50a: v50a(0x20) = CONST 
    0x50c: v50c = ADD v50a(0x20), v505
    0x510: v510(0x40) = CONST 
    0x512: v512 = MLOAD v510(0x40)
    0x515: v515 = SUB v50c, v512
    0x517: RETURN v512, v515

}

function foundation()() public {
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
    prev=[0x518], succ=[0xfea]
    =================================
    0x526: v526(0x52d) = CONST 
    0x529: v529(0xfea) = CONST 
    0x52c: JUMP v529(0xfea)

    Begin block 0xfea
    prev=[0x524], succ=[0x52d]
    =================================
    0xfeb: vfeb(0x16) = CONST 
    0xfed: vfed(0x0) = CONST 
    0xff0: vff0 = SLOAD vfeb(0x16)
    0xff2: vff2(0x100) = CONST 
    0xff5: vff5(0x1) = EXP vff2(0x100), vfed(0x0)
    0xff7: vff7 = DIV vff0, vff5(0x1)
    0xff8: vff8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x100d: v100d = AND vff8(0xffffffffffffffffffffffffffffffffffffffff), vff7
    0x100f: JUMP v526(0x52d)

    Begin block 0x52d
    prev=[0xfea], succ=[]
    =================================
    0x52e: v52e(0x40) = CONST 
    0x530: v530 = MLOAD v52e(0x40)
    0x533: v533(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x548: v548 = AND v533(0xffffffffffffffffffffffffffffffffffffffff), v100d
    0x549: v549(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x55e: v55e = AND v549(0xffffffffffffffffffffffffffffffffffffffff), v548
    0x560: MSTORE v530, v55e
    0x561: v561(0x20) = CONST 
    0x563: v563 = ADD v561(0x20), v530
    0x567: v567(0x40) = CONST 
    0x569: v569 = MLOAD v567(0x40)
    0x56c: v56c = SUB v563, v569
    0x56e: RETURN v569, v56c

}

function payFees()() public {
    Begin block 0x56f
    prev=[], succ=[0x577, 0x57b]
    =================================
    0x570: v570 = CALLVALUE 
    0x572: v572 = ISZERO v570
    0x573: v573(0x57b) = CONST 
    0x576: JUMPI v573(0x57b), v572

    Begin block 0x577
    prev=[0x56f], succ=[]
    =================================
    0x577: v577(0x0) = CONST 
    0x57a: REVERT v577(0x0), v577(0x0)

    Begin block 0x57b
    prev=[0x56f], succ=[0x584]
    =================================
    0x57d: v57d(0x584) = CONST 
    0x580: v580(0x1010) = CONST 
    0x583: CALLPRIVATE v580(0x1010), v57d(0x584)

    Begin block 0x584
    prev=[0x57b], succ=[]
    =================================
    0x585: STOP 

}

function wait()() public {
    Begin block 0x586
    prev=[], succ=[0x58e, 0x592]
    =================================
    0x587: v587 = CALLVALUE 
    0x589: v589 = ISZERO v587
    0x58a: v58a(0x592) = CONST 
    0x58d: JUMPI v58a(0x592), v589

    Begin block 0x58e
    prev=[0x586], succ=[]
    =================================
    0x58e: v58e(0x0) = CONST 
    0x591: REVERT v58e(0x0), v58e(0x0)

    Begin block 0x592
    prev=[0x586], succ=[0x11bd]
    =================================
    0x594: v594(0x59b) = CONST 
    0x597: v597(0x11bd) = CONST 
    0x59a: JUMP v597(0x11bd)

    Begin block 0x11bd
    prev=[0x592], succ=[0x59b]
    =================================
    0x11be: v11be(0x9) = CONST 
    0x11c0: v11c0(0x1) = CONST 
    0x11c3: v11c3 = SLOAD v11be(0x9)
    0x11c5: v11c5(0x100) = CONST 
    0x11c8: v11c8(0x100) = EXP v11c5(0x100), v11c0(0x1)
    0x11ca: v11ca = DIV v11c3, v11c8(0x100)
    0x11cb: v11cb(0xff) = CONST 
    0x11cd: v11cd = AND v11cb(0xff), v11ca
    0x11cf: JUMP v594(0x59b)

    Begin block 0x59b
    prev=[0x11bd], succ=[]
    =================================
    0x59c: v59c(0x40) = CONST 
    0x59e: v59e = MLOAD v59c(0x40)
    0x5a1: v5a1 = ISZERO v11cd
    0x5a2: v5a2 = ISZERO v5a1
    0x5a3: v5a3 = ISZERO v5a2
    0x5a4: v5a4 = ISZERO v5a3
    0x5a6: MSTORE v59e, v5a4
    0x5a7: v5a7(0x20) = CONST 
    0x5a9: v5a9 = ADD v5a7(0x20), v59e
    0x5ad: v5ad(0x40) = CONST 
    0x5af: v5af = MLOAD v5ad(0x40)
    0x5b2: v5b2 = SUB v5a9, v5af
    0x5b4: RETURN v5af, v5b2

}

function changeFoundation(address)() public {
    Begin block 0x5b5
    prev=[], succ=[0x5bd, 0x5c1]
    =================================
    0x5b6: v5b6 = CALLVALUE 
    0x5b8: v5b8 = ISZERO v5b6
    0x5b9: v5b9(0x5c1) = CONST 
    0x5bc: JUMPI v5b9(0x5c1), v5b8

    Begin block 0x5bd
    prev=[0x5b5], succ=[]
    =================================
    0x5bd: v5bd(0x0) = CONST 
    0x5c0: REVERT v5bd(0x0), v5bd(0x0)

    Begin block 0x5c1
    prev=[0x5b5], succ=[0x11d0]
    =================================
    0x5c3: v5c3(0x5f6) = CONST 
    0x5c6: v5c6(0x4) = CONST 
    0x5c9: v5c9 = CALLDATASIZE 
    0x5ca: v5ca = SUB v5c9, v5c6(0x4)
    0x5cc: v5cc = ADD v5c6(0x4), v5ca
    0x5d0: v5d0 = CALLDATALOAD v5c6(0x4)
    0x5d1: v5d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5e6: v5e6 = AND v5d1(0xffffffffffffffffffffffffffffffffffffffff), v5d0
    0x5e8: v5e8(0x20) = CONST 
    0x5ea: v5ea(0x24) = ADD v5e8(0x20), v5c6(0x4)
    0x5f2: v5f2(0x11d0) = CONST 
    0x5f5: JUMP v5f2(0x11d0)

    Begin block 0x11d0
    prev=[0x5c1], succ=[0x1228, 0x122c]
    =================================
    0x11d1: v11d1(0x16) = CONST 
    0x11d3: v11d3(0x0) = CONST 
    0x11d6: v11d6 = SLOAD v11d1(0x16)
    0x11d8: v11d8(0x100) = CONST 
    0x11db: v11db(0x1) = EXP v11d8(0x100), v11d3(0x0)
    0x11dd: v11dd = DIV v11d6, v11db(0x1)
    0x11de: v11de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11f3: v11f3 = AND v11de(0xffffffffffffffffffffffffffffffffffffffff), v11dd
    0x11f4: v11f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1209: v1209 = AND v11f4(0xffffffffffffffffffffffffffffffffffffffff), v11f3
    0x120a: v120a = CALLER 
    0x120b: v120b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1220: v1220 = AND v120b(0xffffffffffffffffffffffffffffffffffffffff), v120a
    0x1221: v1221 = EQ v1220, v1209
    0x1222: v1222 = ISZERO v1221
    0x1223: v1223 = ISZERO v1222
    0x1224: v1224(0x122c) = CONST 
    0x1227: JUMPI v1224(0x122c), v1223

    Begin block 0x1228
    prev=[0x11d0], succ=[]
    =================================
    0x1228: v1228(0x0) = CONST 
    0x122b: REVERT v1228(0x0), v1228(0x0)

    Begin block 0x122c
    prev=[0x11d0], succ=[0x5f6]
    =================================
    0x122e: v122e(0x16) = CONST 
    0x1230: v1230(0x0) = CONST 
    0x1232: v1232(0x100) = CONST 
    0x1235: v1235(0x1) = EXP v1232(0x100), v1230(0x0)
    0x1237: v1237 = SLOAD v122e(0x16)
    0x1239: v1239(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x124e: v124e(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1239(0xffffffffffffffffffffffffffffffffffffffff), v1235(0x1)
    0x124f: v124f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v124e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1250: v1250 = AND v124f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1237
    0x1253: v1253(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1268: v1268 = AND v1253(0xffffffffffffffffffffffffffffffffffffffff), v5e6
    0x1269: v1269 = MUL v1268, v1235(0x1)
    0x126a: v126a = OR v1269, v1250
    0x126c: SSTORE v122e(0x16), v126a
    0x126f: JUMP v5c3(0x5f6)

    Begin block 0x5f6
    prev=[0x122c], succ=[]
    =================================
    0x5f7: STOP 

}

function extended()() public {
    Begin block 0x5f8
    prev=[], succ=[0x600, 0x604]
    =================================
    0x5f9: v5f9 = CALLVALUE 
    0x5fb: v5fb = ISZERO v5f9
    0x5fc: v5fc(0x604) = CONST 
    0x5ff: JUMPI v5fc(0x604), v5fb

    Begin block 0x600
    prev=[0x5f8], succ=[]
    =================================
    0x600: v600(0x0) = CONST 
    0x603: REVERT v600(0x0), v600(0x0)

    Begin block 0x604
    prev=[0x5f8], succ=[0x1270]
    =================================
    0x606: v606(0x60d) = CONST 
    0x609: v609(0x1270) = CONST 
    0x60c: JUMP v609(0x1270)

    Begin block 0x1270
    prev=[0x604], succ=[0x60d]
    =================================
    0x1271: v1271(0x9) = CONST 
    0x1273: v1273(0x2) = CONST 
    0x1276: v1276 = SLOAD v1271(0x9)
    0x1278: v1278(0x100) = CONST 
    0x127b: v127b(0x10000) = EXP v1278(0x100), v1273(0x2)
    0x127d: v127d = DIV v1276, v127b(0x10000)
    0x127e: v127e(0xff) = CONST 
    0x1280: v1280 = AND v127e(0xff), v127d
    0x1282: JUMP v606(0x60d)

    Begin block 0x60d
    prev=[0x1270], succ=[]
    =================================
    0x60e: v60e(0x40) = CONST 
    0x610: v610 = MLOAD v60e(0x40)
    0x613: v613 = ISZERO v1280
    0x614: v614 = ISZERO v613
    0x615: v615 = ISZERO v614
    0x616: v616 = ISZERO v615
    0x618: MSTORE v610, v616
    0x619: v619(0x20) = CONST 
    0x61b: v61b = ADD v619(0x20), v610
    0x61f: v61f(0x40) = CONST 
    0x621: v621 = MLOAD v61f(0x40)
    0x624: v624 = SUB v61b, v621
    0x626: RETURN v621, v624

}

function submitted()() public {
    Begin block 0x627
    prev=[], succ=[0x62f, 0x633]
    =================================
    0x628: v628 = CALLVALUE 
    0x62a: v62a = ISZERO v628
    0x62b: v62b(0x633) = CONST 
    0x62e: JUMPI v62b(0x633), v62a

    Begin block 0x62f
    prev=[0x627], succ=[]
    =================================
    0x62f: v62f(0x0) = CONST 
    0x632: REVERT v62f(0x0), v62f(0x0)

    Begin block 0x633
    prev=[0x627], succ=[0x1283]
    =================================
    0x635: v635(0x63c) = CONST 
    0x638: v638(0x1283) = CONST 
    0x63b: JUMP v638(0x1283)

    Begin block 0x1283
    prev=[0x633], succ=[0x63c]
    =================================
    0x1284: v1284(0x0) = CONST 
    0x1286: v1286(0x4) = CONST 
    0x1288: v1288 = SLOAD v1286(0x4)
    0x128c: JUMP v635(0x63c)

    Begin block 0x63c
    prev=[0x1283], succ=[]
    =================================
    0x63d: v63d(0x40) = CONST 
    0x63f: v63f = MLOAD v63d(0x40)
    0x643: MSTORE v63f, v1288
    0x644: v644(0x20) = CONST 
    0x646: v646 = ADD v644(0x20), v63f
    0x64a: v64a(0x40) = CONST 
    0x64c: v64c = MLOAD v64a(0x40)
    0x64f: v64f = SUB v646, v64c
    0x651: RETURN v64c, v64f

}

function balanceOf(address)() public {
    Begin block 0x652
    prev=[], succ=[0x65a, 0x65e]
    =================================
    0x653: v653 = CALLVALUE 
    0x655: v655 = ISZERO v653
    0x656: v656(0x65e) = CONST 
    0x659: JUMPI v656(0x65e), v655

    Begin block 0x65a
    prev=[0x652], succ=[]
    =================================
    0x65a: v65a(0x0) = CONST 
    0x65d: REVERT v65a(0x0), v65a(0x0)

    Begin block 0x65e
    prev=[0x652], succ=[0x128d]
    =================================
    0x660: v660(0x693) = CONST 
    0x663: v663(0x4) = CONST 
    0x666: v666 = CALLDATASIZE 
    0x667: v667 = SUB v666, v663(0x4)
    0x669: v669 = ADD v663(0x4), v667
    0x66d: v66d = CALLDATALOAD v663(0x4)
    0x66e: v66e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x683: v683 = AND v66e(0xffffffffffffffffffffffffffffffffffffffff), v66d
    0x685: v685(0x20) = CONST 
    0x687: v687(0x24) = ADD v685(0x20), v663(0x4)
    0x68f: v68f(0x128d) = CONST 
    0x692: JUMP v68f(0x128d)

    Begin block 0x128d
    prev=[0x65e], succ=[0x693]
    =================================
    0x128e: v128e(0x0) = CONST 
    0x1290: v1290(0x14) = CONST 
    0x1292: v1292(0x0) = CONST 
    0x1295: v1295(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12aa: v12aa = AND v1295(0xffffffffffffffffffffffffffffffffffffffff), v683
    0x12ab: v12ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12c0: v12c0 = AND v12ab(0xffffffffffffffffffffffffffffffffffffffff), v12aa
    0x12c2: MSTORE v1292(0x0), v12c0
    0x12c3: v12c3(0x20) = CONST 
    0x12c5: v12c5(0x20) = ADD v12c3(0x20), v1292(0x0)
    0x12c8: MSTORE v12c5(0x20), v1290(0x14)
    0x12c9: v12c9(0x20) = CONST 
    0x12cb: v12cb(0x40) = ADD v12c9(0x20), v12c5(0x20)
    0x12cc: v12cc(0x0) = CONST 
    0x12ce: v12ce = SHA3 v12cc(0x0), v12cb(0x40)
    0x12cf: v12cf = SLOAD v12ce
    0x12d5: JUMP v660(0x693)

    Begin block 0x693
    prev=[0x128d], succ=[]
    =================================
    0x694: v694(0x40) = CONST 
    0x696: v696 = MLOAD v694(0x40)
    0x69a: MSTORE v696, v12cf
    0x69b: v69b(0x20) = CONST 
    0x69d: v69d = ADD v69b(0x20), v696
    0x6a1: v6a1(0x40) = CONST 
    0x6a3: v6a3 = MLOAD v6a1(0x40)
    0x6a6: v6a6 = SUB v69d, v6a3
    0x6a8: RETURN v6a3, v6a6

}

function swap()() public {
    Begin block 0x6a9
    prev=[], succ=[0x6b1, 0x6b5]
    =================================
    0x6aa: v6aa = CALLVALUE 
    0x6ac: v6ac = ISZERO v6aa
    0x6ad: v6ad(0x6b5) = CONST 
    0x6b0: JUMPI v6ad(0x6b5), v6ac

    Begin block 0x6b1
    prev=[0x6a9], succ=[]
    =================================
    0x6b1: v6b1(0x0) = CONST 
    0x6b4: REVERT v6b1(0x0), v6b1(0x0)

    Begin block 0x6b5
    prev=[0x6a9], succ=[0x12d6]
    =================================
    0x6b7: v6b7(0x6be) = CONST 
    0x6ba: v6ba(0x12d6) = CONST 
    0x6bd: JUMP v6ba(0x12d6)

    Begin block 0x12d6
    prev=[0x6b5], succ=[0x6be]
    =================================
    0x12d7: v12d7(0x9) = CONST 
    0x12d9: v12d9(0x0) = CONST 
    0x12dc: v12dc = SLOAD v12d7(0x9)
    0x12de: v12de(0x100) = CONST 
    0x12e1: v12e1(0x1) = EXP v12de(0x100), v12d9(0x0)
    0x12e3: v12e3 = DIV v12dc, v12e1(0x1)
    0x12e4: v12e4(0xff) = CONST 
    0x12e6: v12e6 = AND v12e4(0xff), v12e3
    0x12e8: JUMP v6b7(0x6be)

    Begin block 0x6be
    prev=[0x12d6], succ=[]
    =================================
    0x6bf: v6bf(0x40) = CONST 
    0x6c1: v6c1 = MLOAD v6bf(0x40)
    0x6c4: v6c4 = ISZERO v12e6
    0x6c5: v6c5 = ISZERO v6c4
    0x6c6: v6c6 = ISZERO v6c5
    0x6c7: v6c7 = ISZERO v6c6
    0x6c9: MSTORE v6c1, v6c7
    0x6ca: v6ca(0x20) = CONST 
    0x6cc: v6cc = ADD v6ca(0x20), v6c1
    0x6d0: v6d0(0x40) = CONST 
    0x6d2: v6d2 = MLOAD v6d0(0x40)
    0x6d5: v6d5 = SUB v6cc, v6d2
    0x6d7: RETURN v6d2, v6d5

}

function changeDev(address)() public {
    Begin block 0x6d8
    prev=[], succ=[0x6e0, 0x6e4]
    =================================
    0x6d9: v6d9 = CALLVALUE 
    0x6db: v6db = ISZERO v6d9
    0x6dc: v6dc(0x6e4) = CONST 
    0x6df: JUMPI v6dc(0x6e4), v6db

    Begin block 0x6e0
    prev=[0x6d8], succ=[]
    =================================
    0x6e0: v6e0(0x0) = CONST 
    0x6e3: REVERT v6e0(0x0), v6e0(0x0)

    Begin block 0x6e4
    prev=[0x6d8], succ=[0x12e9]
    =================================
    0x6e6: v6e6(0x719) = CONST 
    0x6e9: v6e9(0x4) = CONST 
    0x6ec: v6ec = CALLDATASIZE 
    0x6ed: v6ed = SUB v6ec, v6e9(0x4)
    0x6ef: v6ef = ADD v6e9(0x4), v6ed
    0x6f3: v6f3 = CALLDATALOAD v6e9(0x4)
    0x6f4: v6f4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x709: v709 = AND v6f4(0xffffffffffffffffffffffffffffffffffffffff), v6f3
    0x70b: v70b(0x20) = CONST 
    0x70d: v70d(0x24) = ADD v70b(0x20), v6e9(0x4)
    0x715: v715(0x12e9) = CONST 
    0x718: JUMP v715(0x12e9)

    Begin block 0x12e9
    prev=[0x6e4], succ=[0x1341, 0x1345]
    =================================
    0x12ea: v12ea(0x18) = CONST 
    0x12ec: v12ec(0x0) = CONST 
    0x12ef: v12ef = SLOAD v12ea(0x18)
    0x12f1: v12f1(0x100) = CONST 
    0x12f4: v12f4(0x1) = EXP v12f1(0x100), v12ec(0x0)
    0x12f6: v12f6 = DIV v12ef, v12f4(0x1)
    0x12f7: v12f7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x130c: v130c = AND v12f7(0xffffffffffffffffffffffffffffffffffffffff), v12f6
    0x130d: v130d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1322: v1322 = AND v130d(0xffffffffffffffffffffffffffffffffffffffff), v130c
    0x1323: v1323 = CALLER 
    0x1324: v1324(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1339: v1339 = AND v1324(0xffffffffffffffffffffffffffffffffffffffff), v1323
    0x133a: v133a = EQ v1339, v1322
    0x133b: v133b = ISZERO v133a
    0x133c: v133c = ISZERO v133b
    0x133d: v133d(0x1345) = CONST 
    0x1340: JUMPI v133d(0x1345), v133c

    Begin block 0x1341
    prev=[0x12e9], succ=[]
    =================================
    0x1341: v1341(0x0) = CONST 
    0x1344: REVERT v1341(0x0), v1341(0x0)

    Begin block 0x1345
    prev=[0x12e9], succ=[0x719]
    =================================
    0x1347: v1347(0x18) = CONST 
    0x1349: v1349(0x0) = CONST 
    0x134b: v134b(0x100) = CONST 
    0x134e: v134e(0x1) = EXP v134b(0x100), v1349(0x0)
    0x1350: v1350 = SLOAD v1347(0x18)
    0x1352: v1352(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1367: v1367(0xffffffffffffffffffffffffffffffffffffffff) = MUL v1352(0xffffffffffffffffffffffffffffffffffffffff), v134e(0x1)
    0x1368: v1368(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1367(0xffffffffffffffffffffffffffffffffffffffff)
    0x1369: v1369 = AND v1368(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1350
    0x136c: v136c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1381: v1381 = AND v136c(0xffffffffffffffffffffffffffffffffffffffff), v709
    0x1382: v1382 = MUL v1381, v134e(0x1)
    0x1383: v1383 = OR v1382, v1369
    0x1385: SSTORE v1347(0x18), v1383
    0x1388: JUMP v6e6(0x719)

    Begin block 0x719
    prev=[0x1345], succ=[]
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
    prev=[0x71b], succ=[0x1389]
    =================================
    0x729: v729(0x730) = CONST 
    0x72c: v72c(0x1389) = CONST 
    0x72f: JUMP v72c(0x1389)

    Begin block 0x1389
    prev=[0x727], succ=[0x730]
    =================================
    0x138a: v138a(0x17) = CONST 
    0x138c: v138c(0x0) = CONST 
    0x138f: v138f = SLOAD v138a(0x17)
    0x1391: v1391(0x100) = CONST 
    0x1394: v1394(0x1) = EXP v1391(0x100), v138c(0x0)
    0x1396: v1396 = DIV v138f, v1394(0x1)
    0x1397: v1397(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ac: v13ac = AND v1397(0xffffffffffffffffffffffffffffffffffffffff), v1396
    0x13ae: JUMP v729(0x730)

    Begin block 0x730
    prev=[0x1389], succ=[]
    =================================
    0x731: v731(0x40) = CONST 
    0x733: v733 = MLOAD v731(0x40)
    0x736: v736(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x74b: v74b = AND v736(0xffffffffffffffffffffffffffffffffffffffff), v13ac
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

function dev()() public {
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
    prev=[0x772], succ=[0x13af]
    =================================
    0x780: v780(0x787) = CONST 
    0x783: v783(0x13af) = CONST 
    0x786: JUMP v783(0x13af)

    Begin block 0x13af
    prev=[0x77e], succ=[0x787]
    =================================
    0x13b0: v13b0(0x18) = CONST 
    0x13b2: v13b2(0x0) = CONST 
    0x13b5: v13b5 = SLOAD v13b0(0x18)
    0x13b7: v13b7(0x100) = CONST 
    0x13ba: v13ba(0x1) = EXP v13b7(0x100), v13b2(0x0)
    0x13bc: v13bc = DIV v13b5, v13ba(0x1)
    0x13bd: v13bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13d2: v13d2 = AND v13bd(0xffffffffffffffffffffffffffffffffffffffff), v13bc
    0x13d4: JUMP v780(0x787)

    Begin block 0x787
    prev=[0x13af], succ=[]
    =================================
    0x788: v788(0x40) = CONST 
    0x78a: v78a = MLOAD v788(0x40)
    0x78d: v78d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7a2: v7a2 = AND v78d(0xffffffffffffffffffffffffffffffffffffffff), v13d2
    0x7a3: v7a3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7b8: v7b8 = AND v7a3(0xffffffffffffffffffffffffffffffffffffffff), v7a2
    0x7ba: MSTORE v78a, v7b8
    0x7bb: v7bb(0x20) = CONST 
    0x7bd: v7bd = ADD v7bb(0x20), v78a
    0x7c1: v7c1(0x40) = CONST 
    0x7c3: v7c3 = MLOAD v7c1(0x40)
    0x7c6: v7c6 = SUB v7bd, v7c3
    0x7c8: RETURN v7c3, v7c6

}

function symbol()() public {
    Begin block 0x7c9
    prev=[], succ=[0x7d1, 0x7d5]
    =================================
    0x7ca: v7ca = CALLVALUE 
    0x7cc: v7cc = ISZERO v7ca
    0x7cd: v7cd(0x7d5) = CONST 
    0x7d0: JUMPI v7cd(0x7d5), v7cc

    Begin block 0x7d1
    prev=[0x7c9], succ=[]
    =================================
    0x7d1: v7d1(0x0) = CONST 
    0x7d4: REVERT v7d1(0x0), v7d1(0x0)

    Begin block 0x7d5
    prev=[0x7c9], succ=[0x7de]
    =================================
    0x7d7: v7d7(0x7de) = CONST 
    0x7da: v7da(0x13d5) = CONST 
    0x7dd: v7dd_0, v7dd_1 = CALLPRIVATE v7da(0x13d5), v7d7(0x7de)

    Begin block 0x7de
    prev=[0x7d5], succ=[0x803]
    =================================
    0x7df: v7df(0x40) = CONST 
    0x7e1: v7e1 = MLOAD v7df(0x40)
    0x7e4: v7e4(0x20) = CONST 
    0x7e6: v7e6 = ADD v7e4(0x20), v7e1
    0x7e9: v7e9 = SUB v7e6, v7e1
    0x7eb: MSTORE v7e1, v7e9
    0x7ef: v7ef = MLOAD v7dd_0
    0x7f1: MSTORE v7e6, v7ef
    0x7f2: v7f2(0x20) = CONST 
    0x7f4: v7f4 = ADD v7f2(0x20), v7e6
    0x7f8: v7f8 = MLOAD v7dd_0
    0x7fa: v7fa(0x20) = CONST 
    0x7fc: v7fc = ADD v7fa(0x20), v7dd_0
    0x801: v801(0x0) = CONST 
    0x6d6e: v6d6e(0x803) = CONST 
    0x6d8e: JUMP v6d6e(0x803)

    Begin block 0x803
    prev=[0x7de, 0x80c], succ=[0x80c, 0x81e]
    =================================
    0x803_0x0: v803_0 = PHI v801(0x0), v817
    0x806: v806 = LT v803_0, v7f8
    0x807: v807 = ISZERO v806
    0x808: v808(0x81e) = CONST 
    0x80b: JUMPI v808(0x81e), v807

    Begin block 0x80c
    prev=[0x803], succ=[0x803]
    =================================
    0x80c_0x0: v80c_0 = PHI v801(0x0), v817
    0x80e: v80e = ADD v7fc, v80c_0
    0x80f: v80f = MLOAD v80e
    0x812: v812 = ADD v7f4, v80c_0
    0x813: MSTORE v812, v80f
    0x814: v814(0x20) = CONST 
    0x817: v817 = ADD v80c_0, v814(0x20)
    0x81a: v81a(0x803) = CONST 
    0x81d: JUMP v81a(0x803)

    Begin block 0x81e
    prev=[0x803], succ=[0x832, 0x84b]
    =================================
    0x827: v827 = ADD v7f8, v7f4
    0x829: v829(0x1f) = CONST 
    0x82b: v82b = AND v829(0x1f), v7f8
    0x82d: v82d = ISZERO v82b
    0x82e: v82e(0x84b) = CONST 
    0x831: JUMPI v82e(0x84b), v82d

    Begin block 0x832
    prev=[0x81e], succ=[0x84b]
    =================================
    0x834: v834 = SUB v827, v82b
    0x836: v836 = MLOAD v834
    0x837: v837(0x1) = CONST 
    0x83a: v83a(0x20) = CONST 
    0x83c: v83c = SUB v83a(0x20), v82b
    0x83d: v83d(0x100) = CONST 
    0x840: v840 = EXP v83d(0x100), v83c
    0x841: v841 = SUB v840, v837(0x1)
    0x842: v842 = NOT v841
    0x843: v843 = AND v842, v836
    0x845: MSTORE v834, v843
    0x846: v846(0x20) = CONST 
    0x848: v848 = ADD v846(0x20), v834
    0x776e: v776e(0x84b) = CONST 
    0x778e: JUMP v776e(0x84b)

    Begin block 0x84b
    prev=[0x81e, 0x832], succ=[]
    =================================
    0x84b_0x1: v84b_1 = PHI v827, v848
    0x851: v851(0x40) = CONST 
    0x853: v853 = MLOAD v851(0x40)
    0x856: v856 = SUB v84b_1, v853
    0x858: RETURN v853, v856

}

function changeOwner(address)() public {
    Begin block 0x859
    prev=[], succ=[0x861, 0x865]
    =================================
    0x85a: v85a = CALLVALUE 
    0x85c: v85c = ISZERO v85a
    0x85d: v85d(0x865) = CONST 
    0x860: JUMPI v85d(0x865), v85c

    Begin block 0x861
    prev=[0x859], succ=[]
    =================================
    0x861: v861(0x0) = CONST 
    0x864: REVERT v861(0x0), v861(0x0)

    Begin block 0x865
    prev=[0x859], succ=[0x1473]
    =================================
    0x867: v867(0x89a) = CONST 
    0x86a: v86a(0x4) = CONST 
    0x86d: v86d = CALLDATASIZE 
    0x86e: v86e = SUB v86d, v86a(0x4)
    0x870: v870 = ADD v86a(0x4), v86e
    0x874: v874 = CALLDATALOAD v86a(0x4)
    0x875: v875(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x88a: v88a = AND v875(0xffffffffffffffffffffffffffffffffffffffff), v874
    0x88c: v88c(0x20) = CONST 
    0x88e: v88e(0x24) = ADD v88c(0x20), v86a(0x4)
    0x896: v896(0x1473) = CONST 
    0x899: JUMP v896(0x1473)

    Begin block 0x1473
    prev=[0x865], succ=[0x14cb, 0x14cf]
    =================================
    0x1474: v1474(0x17) = CONST 
    0x1476: v1476(0x0) = CONST 
    0x1479: v1479 = SLOAD v1474(0x17)
    0x147b: v147b(0x100) = CONST 
    0x147e: v147e(0x1) = EXP v147b(0x100), v1476(0x0)
    0x1480: v1480 = DIV v1479, v147e(0x1)
    0x1481: v1481(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1496: v1496 = AND v1481(0xffffffffffffffffffffffffffffffffffffffff), v1480
    0x1497: v1497(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ac: v14ac = AND v1497(0xffffffffffffffffffffffffffffffffffffffff), v1496
    0x14ad: v14ad = CALLER 
    0x14ae: v14ae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c3: v14c3 = AND v14ae(0xffffffffffffffffffffffffffffffffffffffff), v14ad
    0x14c4: v14c4 = EQ v14c3, v14ac
    0x14c5: v14c5 = ISZERO v14c4
    0x14c6: v14c6 = ISZERO v14c5
    0x14c7: v14c7(0x14cf) = CONST 
    0x14ca: JUMPI v14c7(0x14cf), v14c6

    Begin block 0x14cb
    prev=[0x1473], succ=[]
    =================================
    0x14cb: v14cb(0x0) = CONST 
    0x14ce: REVERT v14cb(0x0), v14cb(0x0)

    Begin block 0x14cf
    prev=[0x1473], succ=[0x89a]
    =================================
    0x14d1: v14d1(0x17) = CONST 
    0x14d3: v14d3(0x0) = CONST 
    0x14d5: v14d5(0x100) = CONST 
    0x14d8: v14d8(0x1) = EXP v14d5(0x100), v14d3(0x0)
    0x14da: v14da = SLOAD v14d1(0x17)
    0x14dc: v14dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14f1: v14f1(0xffffffffffffffffffffffffffffffffffffffff) = MUL v14dc(0xffffffffffffffffffffffffffffffffffffffff), v14d8(0x1)
    0x14f2: v14f2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v14f1(0xffffffffffffffffffffffffffffffffffffffff)
    0x14f3: v14f3 = AND v14f2(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v14da
    0x14f6: v14f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x150b: v150b = AND v14f6(0xffffffffffffffffffffffffffffffffffffffff), v88a
    0x150c: v150c = MUL v150b, v14d8(0x1)
    0x150d: v150d = OR v150c, v14f3
    0x150f: SSTORE v14d1(0x17), v150d
    0x1512: JUMP v867(0x89a)

    Begin block 0x89a
    prev=[0x14cf], succ=[]
    =================================
    0x89b: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x89c
    prev=[], succ=[0x8a4, 0x8a8]
    =================================
    0x89d: v89d = CALLVALUE 
    0x89f: v89f = ISZERO v89d
    0x8a0: v8a0(0x8a8) = CONST 
    0x8a3: JUMPI v8a0(0x8a8), v89f

    Begin block 0x8a4
    prev=[0x89c], succ=[]
    =================================
    0x8a4: v8a4(0x0) = CONST 
    0x8a7: REVERT v8a4(0x0), v8a4(0x0)

    Begin block 0x8a8
    prev=[0x89c], succ=[0x1513]
    =================================
    0x8aa: v8aa(0x8e7) = CONST 
    0x8ad: v8ad(0x4) = CONST 
    0x8b0: v8b0 = CALLDATASIZE 
    0x8b1: v8b1 = SUB v8b0, v8ad(0x4)
    0x8b3: v8b3 = ADD v8ad(0x4), v8b1
    0x8b7: v8b7 = CALLDATALOAD v8ad(0x4)
    0x8b8: v8b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8cd: v8cd = AND v8b8(0xffffffffffffffffffffffffffffffffffffffff), v8b7
    0x8cf: v8cf(0x20) = CONST 
    0x8d1: v8d1(0x24) = ADD v8cf(0x20), v8ad(0x4)
    0x8d7: v8d7 = CALLDATALOAD v8d1(0x24)
    0x8d9: v8d9(0x20) = CONST 
    0x8db: v8db(0x44) = ADD v8d9(0x20), v8d1(0x24)
    0x8e3: v8e3(0x1513) = CONST 
    0x8e6: JUMP v8e3(0x1513)

    Begin block 0x1513
    prev=[0x8a8], succ=[0x1560, 0x1564]
    =================================
    0x1514: v1514(0x0) = CONST 
    0x1518: v1518(0x14) = CONST 
    0x151a: v151a(0x0) = CONST 
    0x151c: v151c = CALLER 
    0x151d: v151d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1532: v1532 = AND v151d(0xffffffffffffffffffffffffffffffffffffffff), v151c
    0x1533: v1533(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1548: v1548 = AND v1533(0xffffffffffffffffffffffffffffffffffffffff), v1532
    0x154a: MSTORE v151a(0x0), v1548
    0x154b: v154b(0x20) = CONST 
    0x154d: v154d(0x20) = ADD v154b(0x20), v151a(0x0)
    0x1550: MSTORE v154d(0x20), v1518(0x14)
    0x1551: v1551(0x20) = CONST 
    0x1553: v1553(0x40) = ADD v1551(0x20), v154d(0x20)
    0x1554: v1554(0x0) = CONST 
    0x1556: v1556 = SHA3 v1554(0x0), v1553(0x40)
    0x1557: v1557 = SLOAD v1556
    0x1558: v1558 = LT v1557, v8d7
    0x1559: v1559 = ISZERO v1558
    0x155a: v155a = ISZERO v1559
    0x155b: v155b = ISZERO v155a
    0x155c: v155c(0x1564) = CONST 
    0x155f: JUMPI v155c(0x1564), v155b

    Begin block 0x1560
    prev=[0x1513], succ=[]
    =================================
    0x1560: v1560(0x0) = CONST 
    0x1563: REVERT v1560(0x0), v1560(0x0)

    Begin block 0x1564
    prev=[0x1513], succ=[0x156c]
    =================================
    0x1565: v1565(0x156c) = CONST 
    0x1568: v1568(0x1ad2) = CONST 
    0x156b: CALLPRIVATE v1568(0x1ad2), v1565(0x156c)

    Begin block 0x156c
    prev=[0x1564], succ=[0x15a1, 0x16fa]
    =================================
    0x156d: v156d = ADDRESS 
    0x156e: v156e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1583: v1583 = AND v156e(0xffffffffffffffffffffffffffffffffffffffff), v156d
    0x1585: v1585(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x159a: v159a = AND v1585(0xffffffffffffffffffffffffffffffffffffffff), v8cd
    0x159b: v159b = EQ v159a, v1583
    0x159c: v159c = ISZERO v159b
    0x159d: v159d(0x16fa) = CONST 
    0x15a0: JUMPI v159d(0x16fa), v159c

    Begin block 0x15a1
    prev=[0x156c], succ=[0x15b7, 0x15bb]
    =================================
    0x15a1: v15a1(0x9) = CONST 
    0x15a3: v15a3(0x0) = CONST 
    0x15a6: v15a6 = SLOAD v15a1(0x9)
    0x15a8: v15a8(0x100) = CONST 
    0x15ab: v15ab(0x1) = EXP v15a8(0x100), v15a3(0x0)
    0x15ad: v15ad = DIV v15a6, v15ab(0x1)
    0x15ae: v15ae(0xff) = CONST 
    0x15b0: v15b0 = AND v15ae(0xff), v15ad
    0x15b1: v15b1 = ISZERO v15b0
    0x15b2: v15b2 = ISZERO v15b1
    0x15b3: v15b3(0x15bb) = CONST 
    0x15b6: JUMPI v15b3(0x15bb), v15b2

    Begin block 0x15b7
    prev=[0x15a1], succ=[]
    =================================
    0x15b7: v15b7(0x0) = CONST 
    0x15ba: REVERT v15b7(0x0), v15b7(0x0)

    Begin block 0x15bb
    prev=[0x15a1], succ=[0x15c7, 0x15cf]
    =================================
    0x15bc: v15bc(0x0) = CONST 
    0x15be: v15be(0x10) = CONST 
    0x15c0: v15c0 = SLOAD v15be(0x10)
    0x15c1: v15c1 = EQ v15c0, v15bc(0x0)
    0x15c2: v15c2 = ISZERO v15c1
    0x15c3: v15c3(0x15cf) = CONST 
    0x15c6: JUMPI v15c3(0x15cf), v15c2

    Begin block 0x15c7
    prev=[0x15bb], succ=[0x1d1d]
    =================================
    0x15c7: v15c7(0x15ce) = CONST 
    0x15ca: v15ca(0x1d1d) = CONST 
    0x15cd: JUMP v15ca(0x1d1d)

    Begin block 0x1d1d
    prev=[0x15c7], succ=[0x1d35, 0x1d36]
    =================================
    0x1d1e: v1d1e(0x0) = CONST 
    0x1d20: v1d20(0x2710) = CONST 
    0x1d23: v1d23(0x212) = CONST 
    0x1d26: v1d26(0x11) = CONST 
    0x1d28: v1d28 = SLOAD v1d26(0x11)
    0x1d29: v1d29(0x4) = CONST 
    0x1d2b: v1d2b = SLOAD v1d29(0x4)
    0x1d2c: v1d2c = SUB v1d2b, v1d28
    0x1d2d: v1d2d = MUL v1d2c, v1d23(0x212)
    0x1d2f: v1d2f(0x0) = ISZERO v1d20(0x2710)
    0x1d30: v1d30(0x1) = ISZERO v1d2f(0x0)
    0x1d31: v1d31(0x1d36) = CONST 
    0x1d34: JUMPI v1d31(0x1d36), v1d30(0x1)

    Begin block 0x1d35
    prev=[0x1d1d], succ=[]
    =================================
    0x1d35: THROW 

    Begin block 0x1d36
    prev=[0x1d1d], succ=[0x1d55, 0x1d56]
    =================================
    0x1d37: v1d37 = DIV v1d2d, v1d20(0x2710)
    0x1d38: v1d38(0x12) = CONST 
    0x1d3a: v1d3a = SLOAD v1d38(0x12)
    0x1d3b: v1d3b = ADD v1d3a, v1d37
    0x1d3c: v1d3c(0x13) = CONST 
    0x1d40: SSTORE v1d3c(0x13), v1d3b
    0x1d42: v1d42(0xde0b6b3a7640000) = CONST 
    0x1d4b: v1d4b(0x1) = CONST 
    0x1d4d: v1d4d = SLOAD v1d4b(0x1)
    0x1d4f: v1d4f(0x0) = ISZERO v1d42(0xde0b6b3a7640000)
    0x1d50: v1d50(0x1) = ISZERO v1d4f(0x0)
    0x1d51: v1d51(0x1d56) = CONST 
    0x1d54: JUMPI v1d51(0x1d56), v1d50(0x1)

    Begin block 0x1d55
    prev=[0x1d36], succ=[]
    =================================
    0x1d55: THROW 

    Begin block 0x1d56
    prev=[0x1d36], succ=[0x1d87, 0x1d88]
    =================================
    0x1d57: v1d57 = DIV v1d4d, v1d42(0xde0b6b3a7640000)
    0x1d5a: v1d5a(0x13) = CONST 
    0x1d5c: v1d5c = SLOAD v1d5a(0x13)
    0x1d5d: v1d5d = ADDRESS 
    0x1d5e: v1d5e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d73: v1d73 = AND v1d5e(0xffffffffffffffffffffffffffffffffffffffff), v1d5d
    0x1d74: v1d74 = BALANCE v1d73
    0x1d75: v1d75 = SUB v1d74, v1d5c
    0x1d76: v1d76(0x10) = CONST 
    0x1d7a: SSTORE v1d76(0x10), v1d75
    0x1d7d: v1d7d(0x10) = CONST 
    0x1d7f: v1d7f = SLOAD v1d7d(0x10)
    0x1d81: v1d81 = ISZERO v1d57
    0x1d82: v1d82 = ISZERO v1d81
    0x1d83: v1d83(0x1d88) = CONST 
    0x1d86: JUMPI v1d83(0x1d88), v1d82

    Begin block 0x1d87
    prev=[0x1d56], succ=[]
    =================================
    0x1d87: THROW 

    Begin block 0x1d88
    prev=[0x1d56], succ=[0x15ce]
    =================================
    0x1d89: v1d89 = DIV v1d7f, v1d57
    0x1d8a: v1d8a(0x10) = CONST 
    0x1d8e: SSTORE v1d8a(0x10), v1d89
    0x1d91: JUMP v15c7(0x15ce)

    Begin block 0x15ce
    prev=[0x1d88], succ=[0x15cf]
    =================================
    0xdb6e: vdb6e(0x15cf) = CONST 
    0xdb8e: JUMP vdb6e(0x15cf)

    Begin block 0x15cf
    prev=[0x15bb, 0x15ce], succ=[0x15e8, 0x15e9]
    =================================
    0x15d0: v15d0(0x10) = CONST 
    0x15d2: v15d2 = SLOAD v15d0(0x10)
    0x15d4: v15d4 = MUL v8d7, v15d2
    0x15d7: v15d7(0xde0b6b3a7640000) = CONST 
    0x15e2: v15e2(0x0) = ISZERO v15d7(0xde0b6b3a7640000)
    0x15e3: v15e3(0x1) = ISZERO v15e2(0x0)
    0x15e4: v15e4(0x15e9) = CONST 
    0x15e7: JUMPI v15e4(0x15e9), v15e3(0x1)

    Begin block 0x15e8
    prev=[0x15cf], succ=[]
    =================================
    0x15e8: THROW 

    Begin block 0x15e9
    prev=[0x15cf], succ=[0x16eb, 0x16f4]
    =================================
    0x15ea: v15ea = DIV v15d4, v15d7(0xde0b6b3a7640000)
    0x15ee: v15ee(0x14) = CONST 
    0x15f0: v15f0(0x0) = CONST 
    0x15f2: v15f2 = CALLER 
    0x15f3: v15f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1608: v1608 = AND v15f3(0xffffffffffffffffffffffffffffffffffffffff), v15f2
    0x1609: v1609(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x161e: v161e = AND v1609(0xffffffffffffffffffffffffffffffffffffffff), v1608
    0x1620: MSTORE v15f0(0x0), v161e
    0x1621: v1621(0x20) = CONST 
    0x1623: v1623(0x20) = ADD v1621(0x20), v15f0(0x0)
    0x1626: MSTORE v1623(0x20), v15ee(0x14)
    0x1627: v1627(0x20) = CONST 
    0x1629: v1629(0x40) = ADD v1627(0x20), v1623(0x20)
    0x162a: v162a(0x0) = CONST 
    0x162c: v162c = SHA3 v162a(0x0), v1629(0x40)
    0x162d: v162d(0x0) = CONST 
    0x1631: v1631 = SLOAD v162c
    0x1632: v1632 = SUB v1631, v8d7
    0x1638: SSTORE v162c, v1632
    0x163b: v163b(0x1) = CONST 
    0x163d: v163d(0x0) = CONST 
    0x1641: v1641 = SLOAD v163b(0x1)
    0x1642: v1642 = SUB v1641, v8d7
    0x1648: SSTORE v163b(0x1), v1642
    0x164b: v164b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1660: v1660 = AND v164b(0xffffffffffffffffffffffffffffffffffffffff), v8cd
    0x1661: v1661 = CALLER 
    0x1662: v1662(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1677: v1677 = AND v1662(0xffffffffffffffffffffffffffffffffffffffff), v1661
    0x1678: v1678(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x169a: v169a(0x40) = CONST 
    0x169c: v169c = MLOAD v169a(0x40)
    0x16a0: MSTORE v169c, v8d7
    0x16a1: v16a1(0x20) = CONST 
    0x16a3: v16a3 = ADD v16a1(0x20), v169c
    0x16a7: v16a7(0x40) = CONST 
    0x16a9: v16a9 = MLOAD v16a7(0x40)
    0x16ac: v16ac = SUB v16a3, v16a9
    0x16ae: LOG3 v16a9, v16ac, v1678(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1677, v1660
    0x16af: v16af = CALLER 
    0x16b0: v16b0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16c5: v16c5 = AND v16b0(0xffffffffffffffffffffffffffffffffffffffff), v16af
    0x16c6: v16c6(0x8fc) = CONST 
    0x16cc: v16cc = ISZERO v15ea
    0x16cd: v16cd = MUL v16cc, v16c6(0x8fc)
    0x16cf: v16cf(0x40) = CONST 
    0x16d1: v16d1 = MLOAD v16cf(0x40)
    0x16d2: v16d2(0x0) = CONST 
    0x16d4: v16d4(0x40) = CONST 
    0x16d6: v16d6 = MLOAD v16d4(0x40)
    0x16d9: v16d9 = SUB v16d1, v16d6
    0x16de: v16de = CALL v16cd, v16c5, v15ea, v16d6, v16d9, v16d6, v16d2(0x0)
    0x16e4: v16e4 = ISZERO v16de
    0x16e6: v16e6 = ISZERO v16e4
    0x16e7: v16e7(0x16f4) = CONST 
    0x16ea: JUMPI v16e7(0x16f4), v16e6

    Begin block 0x16eb
    prev=[0x15e9], succ=[]
    =================================
    0x16eb: v16eb = RETURNDATASIZE 
    0x16ec: v16ec(0x0) = CONST 
    0x16ef: RETURNDATACOPY v16ec(0x0), v16ec(0x0), v16eb
    0x16f0: v16f0 = RETURNDATASIZE 
    0x16f1: v16f1(0x0) = CONST 
    0x16f3: REVERT v16f1(0x0), v16f0

    Begin block 0x16f4
    prev=[0x15e9], succ=[0x17fa]
    =================================
    0x16f6: v16f6(0x17fa) = CONST 
    0x16f9: JUMP v16f6(0x17fa)

    Begin block 0x17fa
    prev=[0x16f4, 0x16fa], succ=[0x8e7]
    =================================
    0x17fb: v17fb(0x1) = CONST 
    0x1804: JUMP v8aa(0x8e7)

    Begin block 0x8e7
    prev=[0x17fa], succ=[]
    =================================
    0x8e8: v8e8(0x40) = CONST 
    0x8ea: v8ea = MLOAD v8e8(0x40)
    0x8ed: v8ed = ISZERO v17fb(0x1)
    0x8ee: v8ee = ISZERO v8ed
    0x8ef: v8ef = ISZERO v8ee
    0x8f0: v8f0 = ISZERO v8ef
    0x8f2: MSTORE v8ea, v8f0
    0x8f3: v8f3(0x20) = CONST 
    0x8f5: v8f5 = ADD v8f3(0x20), v8ea
    0x8f9: v8f9(0x40) = CONST 
    0x8fb: v8fb = MLOAD v8f9(0x40)
    0x8fe: v8fe = SUB v8f5, v8fb
    0x900: RETURN v8fb, v8fe

    Begin block 0x16fa
    prev=[0x156c], succ=[0x17fa]
    =================================
    0x16fc: v16fc(0x14) = CONST 
    0x16fe: v16fe(0x0) = CONST 
    0x1700: v1700 = CALLER 
    0x1701: v1701(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1716: v1716 = AND v1701(0xffffffffffffffffffffffffffffffffffffffff), v1700
    0x1717: v1717(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x172c: v172c = AND v1717(0xffffffffffffffffffffffffffffffffffffffff), v1716
    0x172e: MSTORE v16fe(0x0), v172c
    0x172f: v172f(0x20) = CONST 
    0x1731: v1731(0x20) = ADD v172f(0x20), v16fe(0x0)
    0x1734: MSTORE v1731(0x20), v16fc(0x14)
    0x1735: v1735(0x20) = CONST 
    0x1737: v1737(0x40) = ADD v1735(0x20), v1731(0x20)
    0x1738: v1738(0x0) = CONST 
    0x173a: v173a = SHA3 v1738(0x0), v1737(0x40)
    0x173b: v173b(0x0) = CONST 
    0x173f: v173f = SLOAD v173a
    0x1740: v1740 = SUB v173f, v8d7
    0x1746: SSTORE v173a, v1740
    0x1749: v1749(0x14) = CONST 
    0x174b: v174b(0x0) = CONST 
    0x174e: v174e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1763: v1763 = AND v174e(0xffffffffffffffffffffffffffffffffffffffff), v8cd
    0x1764: v1764(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1779: v1779 = AND v1764(0xffffffffffffffffffffffffffffffffffffffff), v1763
    0x177b: MSTORE v174b(0x0), v1779
    0x177c: v177c(0x20) = CONST 
    0x177e: v177e(0x20) = ADD v177c(0x20), v174b(0x0)
    0x1781: MSTORE v177e(0x20), v1749(0x14)
    0x1782: v1782(0x20) = CONST 
    0x1784: v1784(0x40) = ADD v1782(0x20), v177e(0x20)
    0x1785: v1785(0x0) = CONST 
    0x1787: v1787 = SHA3 v1785(0x0), v1784(0x40)
    0x1788: v1788(0x0) = CONST 
    0x178c: v178c = SLOAD v1787
    0x178d: v178d = ADD v178c, v8d7
    0x1793: SSTORE v1787, v178d
    0x1796: v1796(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ab: v17ab = AND v1796(0xffffffffffffffffffffffffffffffffffffffff), v8cd
    0x17ac: v17ac = CALLER 
    0x17ad: v17ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17c2: v17c2 = AND v17ad(0xffffffffffffffffffffffffffffffffffffffff), v17ac
    0x17c3: v17c3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x17e5: v17e5(0x40) = CONST 
    0x17e7: v17e7 = MLOAD v17e5(0x40)
    0x17eb: MSTORE v17e7, v8d7
    0x17ec: v17ec(0x20) = CONST 
    0x17ee: v17ee = ADD v17ec(0x20), v17e7
    0x17f2: v17f2(0x40) = CONST 
    0x17f4: v17f4 = MLOAD v17f2(0x40)
    0x17f7: v17f7 = SUB v17ee, v17f4
    0x17f9: LOG3 v17f4, v17f7, v17c3(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v17c2, v17ab
    0xe56e: ve56e(0x17fa) = CONST 
    0xe58e: JUMP ve56e(0x17fa)

}

function currentTier()() public {
    Begin block 0x901
    prev=[], succ=[0x909, 0x90d]
    =================================
    0x902: v902 = CALLVALUE 
    0x904: v904 = ISZERO v902
    0x905: v905(0x90d) = CONST 
    0x908: JUMPI v905(0x90d), v904

    Begin block 0x909
    prev=[0x901], succ=[]
    =================================
    0x909: v909(0x0) = CONST 
    0x90c: REVERT v909(0x0), v909(0x0)

    Begin block 0x90d
    prev=[0x901], succ=[0x916]
    =================================
    0x90f: v90f(0x916) = CONST 
    0x912: v912(0x1805) = CONST 
    0x915: v915_0 = CALLPRIVATE v912(0x1805), v90f(0x916)

    Begin block 0x916
    prev=[0x90d], succ=[]
    =================================
    0x917: v917(0x40) = CONST 
    0x919: v919 = MLOAD v917(0x40)
    0x91d: MSTORE v919, v915_0
    0x91e: v91e(0x20) = CONST 
    0x920: v920 = ADD v91e(0x20), v919
    0x924: v924(0x40) = CONST 
    0x926: v926 = MLOAD v924(0x40)
    0x929: v929 = SUB v920, v926
    0x92b: RETURN v926, v929

}

function allowance(address,address)() public {
    Begin block 0x92c
    prev=[], succ=[0x934, 0x938]
    =================================
    0x92d: v92d = CALLVALUE 
    0x92f: v92f = ISZERO v92d
    0x930: v930(0x938) = CONST 
    0x933: JUMPI v930(0x938), v92f

    Begin block 0x934
    prev=[0x92c], succ=[]
    =================================
    0x934: v934(0x0) = CONST 
    0x937: REVERT v934(0x0), v934(0x0)

    Begin block 0x938
    prev=[0x92c], succ=[0x1826]
    =================================
    0x93a: v93a(0x98d) = CONST 
    0x93d: v93d(0x4) = CONST 
    0x940: v940 = CALLDATASIZE 
    0x941: v941 = SUB v940, v93d(0x4)
    0x943: v943 = ADD v93d(0x4), v941
    0x947: v947 = CALLDATALOAD v93d(0x4)
    0x948: v948(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x95d: v95d = AND v948(0xffffffffffffffffffffffffffffffffffffffff), v947
    0x95f: v95f(0x20) = CONST 
    0x961: v961(0x24) = ADD v95f(0x20), v93d(0x4)
    0x967: v967 = CALLDATALOAD v961(0x24)
    0x968: v968(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x97d: v97d = AND v968(0xffffffffffffffffffffffffffffffffffffffff), v967
    0x97f: v97f(0x20) = CONST 
    0x981: v981(0x44) = ADD v97f(0x20), v961(0x24)
    0x989: v989(0x1826) = CONST 
    0x98c: JUMP v989(0x1826)

    Begin block 0x1826
    prev=[0x938], succ=[0x98d]
    =================================
    0x1827: v1827(0x0) = CONST 
    0x1829: v1829(0x15) = CONST 
    0x182b: v182b(0x0) = CONST 
    0x182e: v182e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1843: v1843 = AND v182e(0xffffffffffffffffffffffffffffffffffffffff), v95d
    0x1844: v1844(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1859: v1859 = AND v1844(0xffffffffffffffffffffffffffffffffffffffff), v1843
    0x185b: MSTORE v182b(0x0), v1859
    0x185c: v185c(0x20) = CONST 
    0x185e: v185e(0x20) = ADD v185c(0x20), v182b(0x0)
    0x1861: MSTORE v185e(0x20), v1829(0x15)
    0x1862: v1862(0x20) = CONST 
    0x1864: v1864(0x40) = ADD v1862(0x20), v185e(0x20)
    0x1865: v1865(0x0) = CONST 
    0x1867: v1867 = SHA3 v1865(0x0), v1864(0x40)
    0x1868: v1868(0x0) = CONST 
    0x186b: v186b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1880: v1880 = AND v186b(0xffffffffffffffffffffffffffffffffffffffff), v97d
    0x1881: v1881(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1896: v1896 = AND v1881(0xffffffffffffffffffffffffffffffffffffffff), v1880
    0x1898: MSTORE v1868(0x0), v1896
    0x1899: v1899(0x20) = CONST 
    0x189b: v189b(0x20) = ADD v1899(0x20), v1868(0x0)
    0x189e: MSTORE v189b(0x20), v1867
    0x189f: v189f(0x20) = CONST 
    0x18a1: v18a1(0x40) = ADD v189f(0x20), v189b(0x20)
    0x18a2: v18a2(0x0) = CONST 
    0x18a4: v18a4 = SHA3 v18a2(0x0), v18a1(0x40)
    0x18a5: v18a5 = SLOAD v18a4
    0x18ac: JUMP v93a(0x98d)

    Begin block 0x98d
    prev=[0x1826], succ=[]
    =================================
    0x98e: v98e(0x40) = CONST 
    0x990: v990 = MLOAD v98e(0x40)
    0x994: MSTORE v990, v18a5
    0x995: v995(0x20) = CONST 
    0x997: v997 = ADD v995(0x20), v990
    0x99b: v99b(0x40) = CONST 
    0x99d: v99d = MLOAD v99b(0x40)
    0x9a0: v9a0 = SUB v997, v99d
    0x9a2: RETURN v99d, v9a0

}

function leftInTier()() public {
    Begin block 0x9a3
    prev=[], succ=[0x9ab, 0x9af]
    =================================
    0x9a4: v9a4 = CALLVALUE 
    0x9a6: v9a6 = ISZERO v9a4
    0x9a7: v9a7(0x9af) = CONST 
    0x9aa: JUMPI v9a7(0x9af), v9a6

    Begin block 0x9ab
    prev=[0x9a3], succ=[]
    =================================
    0x9ab: v9ab(0x0) = CONST 
    0x9ae: REVERT v9ab(0x0), v9ab(0x0)

    Begin block 0x9af
    prev=[0x9a3], succ=[0x9b8]
    =================================
    0x9b1: v9b1(0x9b8) = CONST 
    0x9b4: v9b4(0x18ad) = CONST 
    0x9b7: v9b7_0 = CALLPRIVATE v9b4(0x18ad), v9b1(0x9b8)

    Begin block 0x9b8
    prev=[0x9af], succ=[]
    =================================
    0x9b9: v9b9(0x40) = CONST 
    0x9bb: v9bb = MLOAD v9b9(0x40)
    0x9bf: MSTORE v9bb, v9b7_0
    0x9c0: v9c0(0x20) = CONST 
    0x9c2: v9c2 = ADD v9c0(0x20), v9bb
    0x9c6: v9c6(0x40) = CONST 
    0x9c8: v9c8 = MLOAD v9c6(0x40)
    0x9cb: v9cb = SUB v9c2, v9c8
    0x9cd: RETURN v9c8, v9cb

}

function payRate()() public {
    Begin block 0x9ce
    prev=[], succ=[0x9d6, 0x9da]
    =================================
    0x9cf: v9cf = CALLVALUE 
    0x9d1: v9d1 = ISZERO v9cf
    0x9d2: v9d2(0x9da) = CONST 
    0x9d5: JUMPI v9d2(0x9da), v9d1

    Begin block 0x9d6
    prev=[0x9ce], succ=[]
    =================================
    0x9d6: v9d6(0x0) = CONST 
    0x9d9: REVERT v9d6(0x0), v9d6(0x0)

    Begin block 0x9da
    prev=[0x9ce], succ=[0x18e8]
    =================================
    0x9dc: v9dc(0x9e3) = CONST 
    0x9df: v9df(0x18e8) = CONST 
    0x9e2: JUMP v9df(0x18e8)

    Begin block 0x18e8
    prev=[0x9da], succ=[0x9e3]
    =================================
    0x18e9: v18e9(0x10) = CONST 
    0x18eb: v18eb = SLOAD v18e9(0x10)
    0x18ed: JUMP v9dc(0x9e3)

    Begin block 0x9e3
    prev=[0x18e8], succ=[]
    =================================
    0x9e4: v9e4(0x40) = CONST 
    0x9e6: v9e6 = MLOAD v9e4(0x40)
    0x9ea: MSTORE v9e6, v18eb
    0x9eb: v9eb(0x20) = CONST 
    0x9ed: v9ed = ADD v9eb(0x20), v9e6
    0x9f1: v9f1(0x40) = CONST 
    0x9f3: v9f3 = MLOAD v9f1(0x40)
    0x9f6: v9f6 = SUB v9ed, v9f3
    0x9f8: RETURN v9f3, v9f6

}

function 0xaf1(vaf1arg0) private {
    Begin block 0xaf1
    prev=[], succ=[0xb41, 0x2a73c]
    =================================
    0xaf2: vaf2(0x6) = CONST 
    0xaf5: vaf5 = SLOAD vaf2(0x6)
    0xaf6: vaf6(0x1) = CONST 
    0xaf9: vaf9(0x1) = CONST 
    0xafb: vafb = AND vaf9(0x1), vaf5
    0xafc: vafc = ISZERO vafb
    0xafd: vafd(0x100) = CONST 
    0xb00: vb00 = MUL vafd(0x100), vafc
    0xb01: vb01 = SUB vb00, vaf6(0x1)
    0xb02: vb02 = AND vb01, vaf5
    0xb03: vb03(0x2) = CONST 
    0xb06: vb06 = DIV vb02, vb03(0x2)
    0xb08: vb08(0x1f) = CONST 
    0xb0a: vb0a = ADD vb08(0x1f), vb06
    0xb0b: vb0b(0x20) = CONST 
    0xb0f: vb0f = DIV vb0a, vb0b(0x20)
    0xb10: vb10 = MUL vb0f, vb0b(0x20)
    0xb11: vb11(0x20) = CONST 
    0xb13: vb13 = ADD vb11(0x20), vb10
    0xb14: vb14(0x40) = CONST 
    0xb16: vb16 = MLOAD vb14(0x40)
    0xb19: vb19 = ADD vb16, vb13
    0xb1a: vb1a(0x40) = CONST 
    0xb1c: MSTORE vb1a(0x40), vb19
    0xb23: MSTORE vb16, vb06
    0xb24: vb24(0x20) = CONST 
    0xb26: vb26 = ADD vb24(0x20), vb16
    0xb29: vb29 = SLOAD vaf2(0x6)
    0xb2a: vb2a(0x1) = CONST 
    0xb2d: vb2d(0x1) = CONST 
    0xb2f: vb2f = AND vb2d(0x1), vb29
    0xb30: vb30 = ISZERO vb2f
    0xb31: vb31(0x100) = CONST 
    0xb34: vb34 = MUL vb31(0x100), vb30
    0xb35: vb35 = SUB vb34, vb2a(0x1)
    0xb36: vb36 = AND vb35, vb29
    0xb37: vb37(0x2) = CONST 
    0xb3a: vb3a = DIV vb36, vb37(0x2)
    0xb3c: vb3c = ISZERO vb3a
    0xb3d: vb3d(0x2a73c) = CONST 
    0xb40: JUMPI vb3d(0x2a73c), vb3c

    Begin block 0xb41
    prev=[0xaf1], succ=[0xb49, 0xb5c]
    =================================
    0xb42: vb42(0x1f) = CONST 
    0xb44: vb44 = LT vb42(0x1f), vb3a
    0xb45: vb45(0xb5c) = CONST 
    0xb48: JUMPI vb45(0xb5c), vb44

    Begin block 0xb49
    prev=[0xb41], succ=[0x2a763]
    =================================
    0xb49: vb49(0x100) = CONST 
    0xb4e: vb4e = SLOAD vaf2(0x6)
    0xb4f: vb4f = DIV vb4e, vb49(0x100)
    0xb50: vb50 = MUL vb4f, vb49(0x100)
    0xb52: MSTORE vb26, vb50
    0xb54: vb54(0x20) = CONST 
    0xb56: vb56 = ADD vb54(0x20), vb26
    0xb58: vb58(0x2a763) = CONST 
    0xb5b: JUMP vb58(0x2a763)

    Begin block 0x2a763
    prev=[0xb49], succ=[]
    =================================
    0x2a76a: RETURNPRIVATE vaf1arg0, vb16, vaf1arg0

    Begin block 0xb5c
    prev=[0xb41], succ=[0xb6a]
    =================================
    0xb5e: vb5e = ADD vb26, vb3a
    0xb61: vb61(0x0) = CONST 
    0xb63: MSTORE vb61(0x0), vaf2(0x6)
    0xb64: vb64(0x20) = CONST 
    0xb66: vb66(0x0) = CONST 
    0xb68: vb68 = SHA3 vb66(0x0), vb64(0x20)
    0x8b6e: v8b6e(0xb6a) = CONST 
    0x8b8e: JUMP v8b6e(0xb6a)

    Begin block 0xb6a
    prev=[0xb5c, 0xb6a], succ=[0xb6a, 0xb7e]
    =================================
    0xb6a_0x0: vb6a_0 = PHI vb26, vb76
    0xb6a_0x1: vb6a_1 = PHI vb68, vb72
    0xb6c: vb6c = SLOAD vb6a_1
    0xb6e: MSTORE vb6a_0, vb6c
    0xb70: vb70(0x1) = CONST 
    0xb72: vb72 = ADD vb70(0x1), vb6a_1
    0xb74: vb74(0x20) = CONST 
    0xb76: vb76 = ADD vb74(0x20), vb6a_0
    0xb79: vb79 = GT vb5e, vb76
    0xb7a: vb7a(0xb6a) = CONST 
    0xb7d: JUMPI vb7a(0xb6a), vb79

    Begin block 0xb7e
    prev=[0xb6a], succ=[0x3df1d]
    =================================
    0xb80: vb80 = SUB vb76, vb5e
    0xb81: vb81(0x1f) = CONST 
    0xb83: vb83 = AND vb81(0x1f), vb80
    0xb85: vb85 = ADD vb5e, vb83
    0x956e: v956e(0x3df1d) = CONST 
    0x958e: JUMP v956e(0x3df1d)

    Begin block 0x3df1d
    prev=[0xb7e], succ=[]
    =================================
    0x3df24: RETURNPRIVATE vaf1arg0, vb16, vaf1arg0

    Begin block 0x2a73c
    prev=[0xaf1], succ=[]
    =================================
    0x2a743: RETURNPRIVATE vaf1arg0, vb16, vaf1arg0

}

function 0xc91(vc91arg0) private {
    Begin block 0xc91
    prev=[], succ=[0xca8, 0xcaf]
    =================================
    0xc92: vc92(0x9) = CONST 
    0xc94: vc94(0x0) = CONST 
    0xc97: vc97 = SLOAD vc92(0x9)
    0xc99: vc99(0x100) = CONST 
    0xc9c: vc9c(0x1) = EXP vc99(0x100), vc94(0x0)
    0xc9e: vc9e = DIV vc97, vc9c(0x1)
    0xc9f: vc9f(0xff) = CONST 
    0xca1: vca1 = AND vc9f(0xff), vc9e
    0xca3: vca3 = ISZERO vca1
    0xca4: vca4(0xcaf) = CONST 
    0xca7: JUMPI vca4(0xcaf), vca3

    Begin block 0xca8
    prev=[0xc91], succ=[0xcaf]
    =================================
    0xca9: vca9(0xa) = CONST 
    0xcab: vcab = SLOAD vca9(0xa)
    0xcac: vcac = TIMESTAMP 
    0xcad: vcad = LT vcac, vcab
    0xcae: vcae = ISZERO vcad
    0x9f6e: v9f6e(0xcaf) = CONST 
    0x9f8e: JUMP v9f6e(0xcaf)

    Begin block 0xcaf
    prev=[0xc91, 0xca8], succ=[0xcb6, 0xcba]
    =================================
    0xcaf_0x0: vcaf_0 = PHI vca1, vcae
    0xcb0: vcb0 = ISZERO vcaf_0
    0xcb1: vcb1 = ISZERO vcb0
    0xcb2: vcb2(0xcba) = CONST 
    0xcb5: JUMPI vcb2(0xcba), vcb1

    Begin block 0xcb6
    prev=[0xcaf], succ=[]
    =================================
    0xcb6: vcb6(0x0) = CONST 
    0xcb9: REVERT vcb6(0x0), vcb6(0x0)

    Begin block 0xcba
    prev=[0xcaf], succ=[0xce1, 0xce2]
    =================================
    0xcbb: vcbb(0x2710) = CONST 
    0xcbe: vcbe(0x7d0) = CONST 
    0xcc1: vcc1 = ADDRESS 
    0xcc2: vcc2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcd7: vcd7 = AND vcc2(0xffffffffffffffffffffffffffffffffffffffff), vcc1
    0xcd8: vcd8 = BALANCE vcd7
    0xcd9: vcd9 = MUL vcd8, vcbe(0x7d0)
    0xcdb: vcdb(0x0) = ISZERO vcbb(0x2710)
    0xcdc: vcdc(0x1) = ISZERO vcdb(0x0)
    0xcdd: vcdd(0xce2) = CONST 
    0xce0: JUMPI vcdd(0xce2), vcdc(0x1)

    Begin block 0xce1
    prev=[0xcba], succ=[]
    =================================
    0xce1: THROW 

    Begin block 0xce2
    prev=[0xcba], succ=[0xcf1]
    =================================
    0xce3: vce3 = DIV vcd9, vcbb(0x2710)
    0xce4: vce4(0x12) = CONST 
    0xce8: SSTORE vce4(0x12), vce3
    0xcea: vcea(0xcf1) = CONST 
    0xced: vced(0x1010) = CONST 
    0xcf0: CALLPRIVATE vced(0x1010), vcea(0xcf1)

    Begin block 0xcf1
    prev=[0xce2], succ=[0x19ba]
    =================================
    0xcf2: vcf2(0xcf9) = CONST 
    0xcf5: vcf5(0x19ba) = CONST 
    0xcf8: JUMP vcf5(0x19ba)

    Begin block 0x19ba
    prev=[0xcf1], succ=[0xcf9]
    =================================
    0x19bb: v19bb(0x0) = CONST 
    0x19bd: v19bd(0x9) = CONST 
    0x19bf: v19bf(0x0) = CONST 
    0x19c1: v19c1(0x100) = CONST 
    0x19c4: v19c4(0x1) = EXP v19c1(0x100), v19bf(0x0)
    0x19c6: v19c6 = SLOAD v19bd(0x9)
    0x19c8: v19c8(0xff) = CONST 
    0x19ca: v19ca(0xff) = MUL v19c8(0xff), v19c4(0x1)
    0x19cb: v19cb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v19ca(0xff)
    0x19cc: v19cc = AND v19cb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v19c6
    0x19cf: v19cf(0x1) = ISZERO v19bb(0x0)
    0x19d0: v19d0(0x0) = ISZERO v19cf(0x1)
    0x19d1: v19d1(0x0) = MUL v19d0(0x0), v19c4(0x1)
    0x19d2: v19d2 = OR v19d1(0x0), v19cc
    0x19d4: SSTORE v19bd(0x9), v19d2
    0x19d6: v19d6(0x0) = CONST 
    0x19d8: v19d8(0x9) = CONST 
    0x19da: v19da(0x1) = CONST 
    0x19dc: v19dc(0x100) = CONST 
    0x19df: v19df(0x100) = EXP v19dc(0x100), v19da(0x1)
    0x19e1: v19e1 = SLOAD v19d8(0x9)
    0x19e3: v19e3(0xff) = CONST 
    0x19e5: v19e5(0xff00) = MUL v19e3(0xff), v19df(0x100)
    0x19e6: v19e6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v19e5(0xff00)
    0x19e7: v19e7 = AND v19e6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v19e1
    0x19ea: v19ea(0x1) = ISZERO v19d6(0x0)
    0x19eb: v19eb(0x0) = ISZERO v19ea(0x1)
    0x19ec: v19ec(0x0) = MUL v19eb(0x0), v19df(0x100)
    0x19ed: v19ed = OR v19ec(0x0), v19e7
    0x19ef: SSTORE v19d8(0x9), v19ed
    0x19f1: v19f1(0x0) = CONST 
    0x19f3: v19f3(0x9) = CONST 
    0x19f5: v19f5(0x2) = CONST 
    0x19f7: v19f7(0x100) = CONST 
    0x19fa: v19fa(0x10000) = EXP v19f7(0x100), v19f5(0x2)
    0x19fc: v19fc = SLOAD v19f3(0x9)
    0x19fe: v19fe(0xff) = CONST 
    0x1a00: v1a00(0xff0000) = MUL v19fe(0xff), v19fa(0x10000)
    0x1a01: v1a01(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffff) = NOT v1a00(0xff0000)
    0x1a02: v1a02 = AND v1a01(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ffff), v19fc
    0x1a05: v1a05(0x1) = ISZERO v19f1(0x0)
    0x1a06: v1a06(0x0) = ISZERO v1a05(0x1)
    0x1a07: v1a07(0x0) = MUL v1a06(0x0), v19fa(0x10000)
    0x1a08: v1a08 = OR v1a07(0x0), v1a02
    0x1a0a: SSTORE v19f3(0x9), v1a08
    0x1a0c: v1a0c(0x69780) = CONST 
    0x1a10: v1a10 = TIMESTAMP 
    0x1a11: v1a11 = ADD v1a10, v1a0c(0x69780)
    0x1a12: v1a12(0xa) = CONST 
    0x1a16: SSTORE v1a12(0xa), v1a11
    0x1a18: v1a18(0x15180) = CONST 
    0x1a1c: v1a1c(0xa) = CONST 
    0x1a1e: v1a1e = SLOAD v1a1c(0xa)
    0x1a1f: v1a1f = ADD v1a1e, v1a18(0x15180)
    0x1a20: v1a20(0xb) = CONST 
    0x1a24: SSTORE v1a20(0xb), v1a1f
    0x1a26: v1a26(0x15180) = CONST 
    0x1a2a: v1a2a(0xb) = CONST 
    0x1a2c: v1a2c = SLOAD v1a2a(0xb)
    0x1a2d: v1a2d = ADD v1a2c, v1a26(0x15180)
    0x1a2e: v1a2e(0xc) = CONST 
    0x1a32: SSTORE v1a2e(0xc), v1a2d
    0x1a34: v1a34(0x93a80) = CONST 
    0x1a38: v1a38 = TIMESTAMP 
    0x1a39: v1a39 = ADD v1a38, v1a34(0x93a80)
    0x1a3a: v1a3a(0xd) = CONST 
    0x1a3e: SSTORE v1a3a(0xd), v1a39
    0x1a40: v1a40(0x69780) = CONST 
    0x1a44: v1a44(0xd) = CONST 
    0x1a46: v1a46 = SLOAD v1a44(0xd)
    0x1a47: v1a47 = ADD v1a46, v1a40(0x69780)
    0x1a48: v1a48(0xe) = CONST 
    0x1a4c: SSTORE v1a48(0xe), v1a47
    0x1a4e: v1a4e(0x15180) = CONST 
    0x1a52: v1a52(0xe) = CONST 
    0x1a54: v1a54 = SLOAD v1a52(0xe)
    0x1a55: v1a55 = ADD v1a54, v1a4e(0x15180)
    0x1a56: v1a56(0xf) = CONST 
    0x1a5a: SSTORE v1a56(0xf), v1a55
    0x1a5c: v1a5c(0x0) = CONST 
    0x1a5e: v1a5e(0x11) = CONST 
    0x1a62: SSTORE v1a5e(0x11), v1a5c(0x0)
    0x1a64: v1a64(0x0) = CONST 
    0x1a66: v1a66(0x4) = CONST 
    0x1a6a: SSTORE v1a66(0x4), v1a64(0x0)
    0x1a6c: v1a6c(0x0) = CONST 
    0x1a6e: v1a6e(0x13) = CONST 
    0x1a72: SSTORE v1a6e(0x13), v1a6c(0x0)
    0x1a74: v1a74(0x0) = CONST 
    0x1a76: v1a76(0x10) = CONST 
    0x1a7a: SSTORE v1a76(0x10), v1a74(0x0)
    0x1a7c: v1a7c(0x0) = CONST 
    0x1a7e: v1a7e(0x5) = CONST 
    0x1a82: SSTORE v1a7e(0x5), v1a7c(0x0)
    0x1a84: v1a84(0x938e6fcc245d7476cacd79a5032e14b706e6a7ead38fab7a0d73c4feaded40eb) = CONST 
    0x1aa5: v1aa5(0xa) = CONST 
    0x1aa7: v1aa7 = SLOAD v1aa5(0xa)
    0x1aa8: v1aa8(0xb) = CONST 
    0x1aaa: v1aaa = SLOAD v1aa8(0xb)
    0x1aab: v1aab(0xc) = CONST 
    0x1aad: v1aad = SLOAD v1aab(0xc)
    0x1aae: v1aae(0x40) = CONST 
    0x1ab0: v1ab0 = MLOAD v1aae(0x40)
    0x1ab4: MSTORE v1ab0, v1aa7
    0x1ab5: v1ab5(0x20) = CONST 
    0x1ab7: v1ab7 = ADD v1ab5(0x20), v1ab0
    0x1aba: MSTORE v1ab7, v1aaa
    0x1abb: v1abb(0x20) = CONST 
    0x1abd: v1abd = ADD v1abb(0x20), v1ab7
    0x1ac0: MSTORE v1abd, v1aad
    0x1ac1: v1ac1(0x20) = CONST 
    0x1ac3: v1ac3 = ADD v1ac1(0x20), v1abd
    0x1ac9: v1ac9(0x40) = CONST 
    0x1acb: v1acb = MLOAD v1ac9(0x40)
    0x1ace: v1ace = SUB v1ac3, v1acb
    0x1ad0: LOG1 v1acb, v1ace, v1a84(0x938e6fcc245d7476cacd79a5032e14b706e6a7ead38fab7a0d73c4feaded40eb)
    0x1ad1: JUMP vcf2(0xcf9)

    Begin block 0xcf9
    prev=[0x19ba], succ=[]
    =================================
    0xcfa: RETURNPRIVATE vc91arg0

}

