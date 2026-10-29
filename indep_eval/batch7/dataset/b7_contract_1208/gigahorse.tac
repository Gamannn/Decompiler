// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1208
// Public functions (56):
//   AddModerator(address)  [0x6c81fd6d]
//   ChangeOwner(address)  [0xf2853292]
//   RemoveModerator(address)  [0xb85d6275]
//   STAT_COUNT()  [0xd98e14bd]
//   STAT_MAX()  [0x4e3dc2f1]
//   UpdateMaintaining(bool)  [0x48ef5aa8]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   battleContract()  [0x423b1ca3]
//   burnMonster(uint64)  [0x81b23042]
//   catchMonster(address,uint32,string)  [0xc0845e8a]
//   clearApproval(uint256)  [0x7fdd5403]
//   dataContract()  [0xd668818]
//   fallback()  [0x00000000]
//   gapFactor()  [0xc10be521]
//   genLevelExp()  [0x33ced321]
//   getApproved(uint256)  [0x81812fc]
//   getLevel(uint32)  [0xb2cad9b7]
//   getMonsterBaseStats(uint64)  [0xd29cbd60]
//   getMonsterCP(uint64)  [0x672859b]
//   getMonsterClassBasic(uint32)  [0x94f6ba1c]
//   getMonsterCurrentStats(uint64)  [0x3c6e5927]
//   getPrice(uint32)  [0xda26663a]
//   getRandom(address,uint256,uint256,uint256)  [0xa92b264]
//   isApprovable(address,uint256)  [0x8a0520fb]
//   isApprovedForAll(address,address)  [0xe985e9c5]
//   isMaintaining()  [0xee4e4416]
//   levelExps(uint8)  [0x78b475a8]
//   mintMonster(uint32,address,string)  [0x963d4b7]
//   moderators(address)  [0x14d0f1ba]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   ownerOf(uint256)  [0x6352211e]
//   priceIncreasingRatio()  [0xe19bb964]
//   renameMonster(uint64,string)  [0x8d1d22d8]
//   safeTransferFrom(address,address,uint256)  [0x42842e0e]
//   safeTransferFrom(address,address,uint256,bytes)  [0xb88d4fde]
//   setAddressWhitelist(address,bool)  [0xaf4c14ee]
//   setApprovalForAll(address,bool)  [0xa22cb465]
//   setClassWhitelist(uint32,bool)  [0x4661bb98]
//   setFactor(uint256)  [0x817e9d31]
//   setOperationContracts(address,address,address)  [0xafd548d]
//   setPriceIncreasingRatio(uint16)  [0x57918052]
//   setTokenURI(uint256,string)  [0x162094c4]
//   supportsInterface(bytes4)  [0x1ffc9a7]
//   symbol()  [0x95d89b41]
//   tokenByIndex(uint256)  [0x4f6ccce7]
//   tokenOfOwnerByIndex(address,uint256)  [0x2f745c59]
//   tokenURI(uint256)  [0xc87b56dd]
//   totalModerators()  [0x4efb023e]
//   totalSupply()  [0x18160ddd]
//   tradeContract()  [0xffa640d8]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   triggerTransferEvent(address,address,uint256)  [0xc463b008]
//   withdrawEther(address,uint256)  [0x522f6815]
// Storage (19 entries):
//   slot 0x0, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x1, bytes 20-21, width 2 bytes   [stor0x1_20_21]
//   slot 0x2, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x3, bytes 1-20, width 20 bytes (address-sized)   [stor0x3_1_20]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x5, bytes 0-19, width 20 bytes (address-sized)   [stor0x5_0_19]
//   slot 0x6, type: mapping (uint256 => address)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => bool))   [from StorageOffset_Type]
//   slot 0x8, type: string   [from StorageOffset_Type]
//   slot 0x9, type: string   [from StorageOffset_Type]
//   slot 0xa, type: mapping (uint256 => string)   [from StorageOffset_Type]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, type: mapping (uint256 => uint32)   [from StorageOffset_Type]
//   slot 0xd, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0xe, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0xf, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xf]
//   slot 0x10, bytes 0-1, width 2 bytes   [stor0x10_0_1]
// Access-guarded functions (9):
//   UpdateMaintaining(bool) guarded by stor0x1_0_19 [owner/access-guarded]
//   catchMonster(address,uint32,string) guarded by 0xe
//   mintMonster(uint32,address,string) guarded by 0x2
//   mintMonster(uint32,address,string) guarded by stor0x1_0_19 [owner/access-guarded]
//   setAddressWhitelist(address,bool) guarded by 0x2
//   setAddressWhitelist(address,bool) guarded by stor0x1_0_19 [owner/access-guarded]
//   setClassWhitelist(uint32,bool) guarded by 0x2
//   setClassWhitelist(uint32,bool) guarded by stor0x1_0_19 [owner/access-guarded]
//   setFactor(uint256) guarded by 0x2
//   setFactor(uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   setOperationContracts(address,address,address) guarded by 0x2
//   setOperationContracts(address,address,address) guarded by stor0x1_0_19 [owner/access-guarded]
//   setPriceIncreasingRatio(uint16) guarded by 0x2
//   setPriceIncreasingRatio(uint16) guarded by stor0x1_0_19 [owner/access-guarded]
//   triggerTransferEvent(address,address,uint256) guarded by 0x2
//   triggerTransferEvent(address,address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1b95f6]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1965f6: v1965f6(0x1b95f6) = CONST 
    0x196616: JUMPI v1965f6(0x1b95f6), v8

    Begin block 0xd
    prev=[0x0], succ=[0x27, 0x1b9ff6]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x1ffc9a7) = CONST 
    0x22: v22 = EQ v1b, v1c(0x1ffc9a7)
    0x196ff6: v196ff6(0x1b9ff6) = CONST 
    0x197016: JUMPI v196ff6(0x1b9ff6), v22

    Begin block 0x27
    prev=[0xd], succ=[0x32, 0x1ba9f6]
    =================================
    0x28: v28(0x672859b) = CONST 
    0x2d: v2d = EQ v28(0x672859b), v1b
    0x1979f6: v1979f6(0x1ba9f6) = CONST 
    0x197a16: JUMPI v1979f6(0x1ba9f6), v2d

    Begin block 0x32
    prev=[0x27], succ=[0x3d, 0x1bb3f6]
    =================================
    0x33: v33(0x6fdde03) = CONST 
    0x38: v38 = EQ v33(0x6fdde03), v1b
    0x1983f6: v1983f6(0x1bb3f6) = CONST 
    0x198416: JUMPI v1983f6(0x1bb3f6), v38

    Begin block 0x3d
    prev=[0x32], succ=[0x48, 0x1bbdf6]
    =================================
    0x3e: v3e(0x81812fc) = CONST 
    0x43: v43 = EQ v3e(0x81812fc), v1b
    0x198df6: v198df6(0x1bbdf6) = CONST 
    0x198e16: JUMPI v198df6(0x1bbdf6), v43

    Begin block 0x48
    prev=[0x3d], succ=[0x53, 0x1bc7f6]
    =================================
    0x49: v49(0x95ea7b3) = CONST 
    0x4e: v4e = EQ v49(0x95ea7b3), v1b
    0x1997f6: v1997f6(0x1bc7f6) = CONST 
    0x199816: JUMPI v1997f6(0x1bc7f6), v4e

    Begin block 0x53
    prev=[0x48], succ=[0x5e, 0x1bd1f6]
    =================================
    0x54: v54(0x963d4b7) = CONST 
    0x59: v59 = EQ v54(0x963d4b7), v1b
    0x19a1f6: v19a1f6(0x1bd1f6) = CONST 
    0x19a216: JUMPI v19a1f6(0x1bd1f6), v59

    Begin block 0x5e
    prev=[0x53], succ=[0x69, 0x1bdbf6]
    =================================
    0x5f: v5f(0xa92b264) = CONST 
    0x64: v64 = EQ v5f(0xa92b264), v1b
    0x19abf6: v19abf6(0x1bdbf6) = CONST 
    0x19ac16: JUMPI v19abf6(0x1bdbf6), v64

    Begin block 0x69
    prev=[0x5e], succ=[0x74, 0x1be5f6]
    =================================
    0x6a: v6a(0xafd548d) = CONST 
    0x6f: v6f = EQ v6a(0xafd548d), v1b
    0x19b5f6: v19b5f6(0x1be5f6) = CONST 
    0x19b616: JUMPI v19b5f6(0x1be5f6), v6f

    Begin block 0x74
    prev=[0x69], succ=[0x7f, 0x1beff6]
    =================================
    0x75: v75(0xd668818) = CONST 
    0x7a: v7a = EQ v75(0xd668818), v1b
    0x19bff6: v19bff6(0x1beff6) = CONST 
    0x19c016: JUMPI v19bff6(0x1beff6), v7a

    Begin block 0x7f
    prev=[0x74], succ=[0x8a, 0x1bf9f6]
    =================================
    0x80: v80(0x14d0f1ba) = CONST 
    0x85: v85 = EQ v80(0x14d0f1ba), v1b
    0x19c9f6: v19c9f6(0x1bf9f6) = CONST 
    0x19ca16: JUMPI v19c9f6(0x1bf9f6), v85

    Begin block 0x8a
    prev=[0x7f], succ=[0x95, 0x1c03f6]
    =================================
    0x8b: v8b(0x162094c4) = CONST 
    0x90: v90 = EQ v8b(0x162094c4), v1b
    0x19d3f6: v19d3f6(0x1c03f6) = CONST 
    0x19d416: JUMPI v19d3f6(0x1c03f6), v90

    Begin block 0x95
    prev=[0x8a], succ=[0xa0, 0x1c0df6]
    =================================
    0x96: v96(0x18160ddd) = CONST 
    0x9b: v9b = EQ v96(0x18160ddd), v1b
    0x19ddf6: v19ddf6(0x1c0df6) = CONST 
    0x19de16: JUMPI v19ddf6(0x1c0df6), v9b

    Begin block 0xa0
    prev=[0x95], succ=[0xab, 0x1c17f6]
    =================================
    0xa1: va1(0x23b872dd) = CONST 
    0xa6: va6 = EQ va1(0x23b872dd), v1b
    0x19e7f6: v19e7f6(0x1c17f6) = CONST 
    0x19e816: JUMPI v19e7f6(0x1c17f6), va6

    Begin block 0xab
    prev=[0xa0], succ=[0xb6, 0x1c21f6]
    =================================
    0xac: vac(0x2f745c59) = CONST 
    0xb1: vb1 = EQ vac(0x2f745c59), v1b
    0x19f1f6: v19f1f6(0x1c21f6) = CONST 
    0x19f216: JUMPI v19f1f6(0x1c21f6), vb1

    Begin block 0xb6
    prev=[0xab], succ=[0xc1, 0x1c2bf6]
    =================================
    0xb7: vb7(0x33ced321) = CONST 
    0xbc: vbc = EQ vb7(0x33ced321), v1b
    0x19fbf6: v19fbf6(0x1c2bf6) = CONST 
    0x19fc16: JUMPI v19fbf6(0x1c2bf6), vbc

    Begin block 0xc1
    prev=[0xb6], succ=[0xcc, 0x1c35f6]
    =================================
    0xc2: vc2(0x3c6e5927) = CONST 
    0xc7: vc7 = EQ vc2(0x3c6e5927), v1b
    0x1a05f6: v1a05f6(0x1c35f6) = CONST 
    0x1a0616: JUMPI v1a05f6(0x1c35f6), vc7

    Begin block 0xcc
    prev=[0xc1], succ=[0xd7, 0x1c3ff6]
    =================================
    0xcd: vcd(0x423b1ca3) = CONST 
    0xd2: vd2 = EQ vcd(0x423b1ca3), v1b
    0x1a0ff6: v1a0ff6(0x1c3ff6) = CONST 
    0x1a1016: JUMPI v1a0ff6(0x1c3ff6), vd2

    Begin block 0xd7
    prev=[0xcc], succ=[0xe2, 0x1c49f6]
    =================================
    0xd8: vd8(0x42842e0e) = CONST 
    0xdd: vdd = EQ vd8(0x42842e0e), v1b
    0x1a19f6: v1a19f6(0x1c49f6) = CONST 
    0x1a1a16: JUMPI v1a19f6(0x1c49f6), vdd

    Begin block 0xe2
    prev=[0xd7], succ=[0xed, 0x1c53f6]
    =================================
    0xe3: ve3(0x4661bb98) = CONST 
    0xe8: ve8 = EQ ve3(0x4661bb98), v1b
    0x1a23f6: v1a23f6(0x1c53f6) = CONST 
    0x1a2416: JUMPI v1a23f6(0x1c53f6), ve8

    Begin block 0xed
    prev=[0xe2], succ=[0xf8, 0x1c5df6]
    =================================
    0xee: vee(0x48ef5aa8) = CONST 
    0xf3: vf3 = EQ vee(0x48ef5aa8), v1b
    0x1a2df6: v1a2df6(0x1c5df6) = CONST 
    0x1a2e16: JUMPI v1a2df6(0x1c5df6), vf3

    Begin block 0xf8
    prev=[0xed], succ=[0x103, 0x1c67f6]
    =================================
    0xf9: vf9(0x4e3dc2f1) = CONST 
    0xfe: vfe = EQ vf9(0x4e3dc2f1), v1b
    0x1a37f6: v1a37f6(0x1c67f6) = CONST 
    0x1a3816: JUMPI v1a37f6(0x1c67f6), vfe

    Begin block 0x103
    prev=[0xf8], succ=[0x10e, 0x1c71f6]
    =================================
    0x104: v104(0x4efb023e) = CONST 
    0x109: v109 = EQ v104(0x4efb023e), v1b
    0x1a41f6: v1a41f6(0x1c71f6) = CONST 
    0x1a4216: JUMPI v1a41f6(0x1c71f6), v109

    Begin block 0x10e
    prev=[0x103], succ=[0x119, 0x1c7bf6]
    =================================
    0x10f: v10f(0x4f6ccce7) = CONST 
    0x114: v114 = EQ v10f(0x4f6ccce7), v1b
    0x1a4bf6: v1a4bf6(0x1c7bf6) = CONST 
    0x1a4c16: JUMPI v1a4bf6(0x1c7bf6), v114

    Begin block 0x119
    prev=[0x10e], succ=[0x124, 0x1c85f6]
    =================================
    0x11a: v11a(0x522f6815) = CONST 
    0x11f: v11f = EQ v11a(0x522f6815), v1b
    0x1a55f6: v1a55f6(0x1c85f6) = CONST 
    0x1a5616: JUMPI v1a55f6(0x1c85f6), v11f

    Begin block 0x124
    prev=[0x119], succ=[0x12f, 0x1c8ff6]
    =================================
    0x125: v125(0x57918052) = CONST 
    0x12a: v12a = EQ v125(0x57918052), v1b
    0x1a5ff6: v1a5ff6(0x1c8ff6) = CONST 
    0x1a6016: JUMPI v1a5ff6(0x1c8ff6), v12a

    Begin block 0x12f
    prev=[0x124], succ=[0x13a, 0x1c99f6]
    =================================
    0x130: v130(0x6352211e) = CONST 
    0x135: v135 = EQ v130(0x6352211e), v1b
    0x1a69f6: v1a69f6(0x1c99f6) = CONST 
    0x1a6a16: JUMPI v1a69f6(0x1c99f6), v135

    Begin block 0x13a
    prev=[0x12f], succ=[0x145, 0x1ca3f6]
    =================================
    0x13b: v13b(0x6c81fd6d) = CONST 
    0x140: v140 = EQ v13b(0x6c81fd6d), v1b
    0x1a73f6: v1a73f6(0x1ca3f6) = CONST 
    0x1a7416: JUMPI v1a73f6(0x1ca3f6), v140

    Begin block 0x145
    prev=[0x13a], succ=[0x150, 0x1cadf6]
    =================================
    0x146: v146(0x70a08231) = CONST 
    0x14b: v14b = EQ v146(0x70a08231), v1b
    0x1a7df6: v1a7df6(0x1cadf6) = CONST 
    0x1a7e16: JUMPI v1a7df6(0x1cadf6), v14b

    Begin block 0x150
    prev=[0x145], succ=[0x15b, 0x1cb7f6]
    =================================
    0x151: v151(0x78b475a8) = CONST 
    0x156: v156 = EQ v151(0x78b475a8), v1b
    0x1a87f6: v1a87f6(0x1cb7f6) = CONST 
    0x1a8816: JUMPI v1a87f6(0x1cb7f6), v156

    Begin block 0x15b
    prev=[0x150], succ=[0x166, 0x1cc1f6]
    =================================
    0x15c: v15c(0x7fdd5403) = CONST 
    0x161: v161 = EQ v15c(0x7fdd5403), v1b
    0x1a91f6: v1a91f6(0x1cc1f6) = CONST 
    0x1a9216: JUMPI v1a91f6(0x1cc1f6), v161

    Begin block 0x166
    prev=[0x15b], succ=[0x171, 0x1ccbf6]
    =================================
    0x167: v167(0x817e9d31) = CONST 
    0x16c: v16c = EQ v167(0x817e9d31), v1b
    0x1a9bf6: v1a9bf6(0x1ccbf6) = CONST 
    0x1a9c16: JUMPI v1a9bf6(0x1ccbf6), v16c

    Begin block 0x171
    prev=[0x166], succ=[0x17c, 0x1cd5f6]
    =================================
    0x172: v172(0x81b23042) = CONST 
    0x177: v177 = EQ v172(0x81b23042), v1b
    0x1aa5f6: v1aa5f6(0x1cd5f6) = CONST 
    0x1aa616: JUMPI v1aa5f6(0x1cd5f6), v177

    Begin block 0x17c
    prev=[0x171], succ=[0x187, 0x1cdff6]
    =================================
    0x17d: v17d(0x8a0520fb) = CONST 
    0x182: v182 = EQ v17d(0x8a0520fb), v1b
    0x1aaff6: v1aaff6(0x1cdff6) = CONST 
    0x1ab016: JUMPI v1aaff6(0x1cdff6), v182

    Begin block 0x187
    prev=[0x17c], succ=[0x192, 0x1ce9f6]
    =================================
    0x188: v188(0x8d1d22d8) = CONST 
    0x18d: v18d = EQ v188(0x8d1d22d8), v1b
    0x1ab9f6: v1ab9f6(0x1ce9f6) = CONST 
    0x1aba16: JUMPI v1ab9f6(0x1ce9f6), v18d

    Begin block 0x192
    prev=[0x187], succ=[0x19d, 0x1cf3f6]
    =================================
    0x193: v193(0x8da5cb5b) = CONST 
    0x198: v198 = EQ v193(0x8da5cb5b), v1b
    0x1ac3f6: v1ac3f6(0x1cf3f6) = CONST 
    0x1ac416: JUMPI v1ac3f6(0x1cf3f6), v198

    Begin block 0x19d
    prev=[0x192], succ=[0x1a8, 0x1cfdf6]
    =================================
    0x19e: v19e(0x94f6ba1c) = CONST 
    0x1a3: v1a3 = EQ v19e(0x94f6ba1c), v1b
    0x1acdf6: v1acdf6(0x1cfdf6) = CONST 
    0x1ace16: JUMPI v1acdf6(0x1cfdf6), v1a3

    Begin block 0x1a8
    prev=[0x19d], succ=[0x1b3, 0x1d07f6]
    =================================
    0x1a9: v1a9(0x95d89b41) = CONST 
    0x1ae: v1ae = EQ v1a9(0x95d89b41), v1b
    0x1ad7f6: v1ad7f6(0x1d07f6) = CONST 
    0x1ad816: JUMPI v1ad7f6(0x1d07f6), v1ae

    Begin block 0x1b3
    prev=[0x1a8], succ=[0x1be, 0x1d11f6]
    =================================
    0x1b4: v1b4(0xa22cb465) = CONST 
    0x1b9: v1b9 = EQ v1b4(0xa22cb465), v1b
    0x1ae1f6: v1ae1f6(0x1d11f6) = CONST 
    0x1ae216: JUMPI v1ae1f6(0x1d11f6), v1b9

    Begin block 0x1be
    prev=[0x1b3], succ=[0x1c9, 0x1d1bf6]
    =================================
    0x1bf: v1bf(0xa9059cbb) = CONST 
    0x1c4: v1c4 = EQ v1bf(0xa9059cbb), v1b
    0x1aebf6: v1aebf6(0x1d1bf6) = CONST 
    0x1aec16: JUMPI v1aebf6(0x1d1bf6), v1c4

    Begin block 0x1c9
    prev=[0x1be], succ=[0x1d4, 0x1d25f6]
    =================================
    0x1ca: v1ca(0xaf4c14ee) = CONST 
    0x1cf: v1cf = EQ v1ca(0xaf4c14ee), v1b
    0x1af5f6: v1af5f6(0x1d25f6) = CONST 
    0x1af616: JUMPI v1af5f6(0x1d25f6), v1cf

    Begin block 0x1d4
    prev=[0x1c9], succ=[0x1df, 0x1d2ff6]
    =================================
    0x1d5: v1d5(0xb2cad9b7) = CONST 
    0x1da: v1da = EQ v1d5(0xb2cad9b7), v1b
    0x1afff6: v1afff6(0x1d2ff6) = CONST 
    0x1b0016: JUMPI v1afff6(0x1d2ff6), v1da

    Begin block 0x1df
    prev=[0x1d4], succ=[0x1ea, 0x1d39f6]
    =================================
    0x1e0: v1e0(0xb85d6275) = CONST 
    0x1e5: v1e5 = EQ v1e0(0xb85d6275), v1b
    0x1b09f6: v1b09f6(0x1d39f6) = CONST 
    0x1b0a16: JUMPI v1b09f6(0x1d39f6), v1e5

    Begin block 0x1ea
    prev=[0x1df], succ=[0x1f5, 0x1d43f6]
    =================================
    0x1eb: v1eb(0xb88d4fde) = CONST 
    0x1f0: v1f0 = EQ v1eb(0xb88d4fde), v1b
    0x1b13f6: v1b13f6(0x1d43f6) = CONST 
    0x1b1416: JUMPI v1b13f6(0x1d43f6), v1f0

    Begin block 0x1f5
    prev=[0x1ea], succ=[0x200, 0x1d4df6]
    =================================
    0x1f6: v1f6(0xc0845e8a) = CONST 
    0x1fb: v1fb = EQ v1f6(0xc0845e8a), v1b
    0x1b1df6: v1b1df6(0x1d4df6) = CONST 
    0x1b1e16: JUMPI v1b1df6(0x1d4df6), v1fb

    Begin block 0x200
    prev=[0x1f5], succ=[0x20b, 0x1d57f6]
    =================================
    0x201: v201(0xc10be521) = CONST 
    0x206: v206 = EQ v201(0xc10be521), v1b
    0x1b27f6: v1b27f6(0x1d57f6) = CONST 
    0x1b2816: JUMPI v1b27f6(0x1d57f6), v206

    Begin block 0x20b
    prev=[0x200], succ=[0x216, 0x1d61f6]
    =================================
    0x20c: v20c(0xc463b008) = CONST 
    0x211: v211 = EQ v20c(0xc463b008), v1b
    0x1b31f6: v1b31f6(0x1d61f6) = CONST 
    0x1b3216: JUMPI v1b31f6(0x1d61f6), v211

    Begin block 0x216
    prev=[0x20b], succ=[0x221, 0x1d6bf6]
    =================================
    0x217: v217(0xc87b56dd) = CONST 
    0x21c: v21c = EQ v217(0xc87b56dd), v1b
    0x1b3bf6: v1b3bf6(0x1d6bf6) = CONST 
    0x1b3c16: JUMPI v1b3bf6(0x1d6bf6), v21c

    Begin block 0x221
    prev=[0x216], succ=[0x22c, 0x1d75f6]
    =================================
    0x222: v222(0xd29cbd60) = CONST 
    0x227: v227 = EQ v222(0xd29cbd60), v1b
    0x1b45f6: v1b45f6(0x1d75f6) = CONST 
    0x1b4616: JUMPI v1b45f6(0x1d75f6), v227

    Begin block 0x22c
    prev=[0x221], succ=[0x237, 0x1d7ff6]
    =================================
    0x22d: v22d(0xd98e14bd) = CONST 
    0x232: v232 = EQ v22d(0xd98e14bd), v1b
    0x1b4ff6: v1b4ff6(0x1d7ff6) = CONST 
    0x1b5016: JUMPI v1b4ff6(0x1d7ff6), v232

    Begin block 0x237
    prev=[0x22c], succ=[0x242, 0x1d89f6]
    =================================
    0x238: v238(0xda26663a) = CONST 
    0x23d: v23d = EQ v238(0xda26663a), v1b
    0x1b59f6: v1b59f6(0x1d89f6) = CONST 
    0x1b5a16: JUMPI v1b59f6(0x1d89f6), v23d

    Begin block 0x242
    prev=[0x237], succ=[0x24d, 0x1d93f6]
    =================================
    0x243: v243(0xe19bb964) = CONST 
    0x248: v248 = EQ v243(0xe19bb964), v1b
    0x1b63f6: v1b63f6(0x1d93f6) = CONST 
    0x1b6416: JUMPI v1b63f6(0x1d93f6), v248

    Begin block 0x24d
    prev=[0x242], succ=[0x258, 0x1d9df6]
    =================================
    0x24e: v24e(0xe985e9c5) = CONST 
    0x253: v253 = EQ v24e(0xe985e9c5), v1b
    0x1b6df6: v1b6df6(0x1d9df6) = CONST 
    0x1b6e16: JUMPI v1b6df6(0x1d9df6), v253

    Begin block 0x258
    prev=[0x24d], succ=[0x263, 0x1da7f6]
    =================================
    0x259: v259(0xee4e4416) = CONST 
    0x25e: v25e = EQ v259(0xee4e4416), v1b
    0x1b77f6: v1b77f6(0x1da7f6) = CONST 
    0x1b7816: JUMPI v1b77f6(0x1da7f6), v25e

    Begin block 0x263
    prev=[0x258], succ=[0x26e, 0x1db1f6]
    =================================
    0x264: v264(0xf2853292) = CONST 
    0x269: v269 = EQ v264(0xf2853292), v1b
    0x1b81f6: v1b81f6(0x1db1f6) = CONST 
    0x1b8216: JUMPI v1b81f6(0x1db1f6), v269

    Begin block 0x26e
    prev=[0x263], succ=[0x1b95f6, 0x1dbbf6]
    =================================
    0x26f: v26f(0xffa640d8) = CONST 
    0x274: v274 = EQ v26f(0xffa640d8), v1b
    0x1b8bf6: v1b8bf6(0x1dbbf6) = CONST 
    0x1b8c16: JUMPI v1b8bf6(0x1dbbf6), v274

    Begin block 0x1b95f6
    prev=[0x0, 0x26e], succ=[]
    =================================
    0x1b9616: v1b9616(0x279) = CONST 
    0x1b9636: CALLPRIVATE v1b9616(0x279)

    Begin block 0x1dbbf6
    prev=[0x26e], succ=[]
    =================================
    0x1dbc16: v1dbc16(0xaef) = CONST 
    0x1dbc36: CALLPRIVATE v1dbc16(0xaef)

    Begin block 0x1db1f6
    prev=[0x263], succ=[]
    =================================
    0x1db216: v1db216(0xace) = CONST 
    0x1db236: CALLPRIVATE v1db216(0xace)

    Begin block 0x1da7f6
    prev=[0x258], succ=[]
    =================================
    0x1da816: v1da816(0xab9) = CONST 
    0x1da836: CALLPRIVATE v1da816(0xab9)

    Begin block 0x1d9df6
    prev=[0x24d], succ=[]
    =================================
    0x1d9e16: v1d9e16(0xa92) = CONST 
    0x1d9e36: CALLPRIVATE v1d9e16(0xa92)

    Begin block 0x1d93f6
    prev=[0x242], succ=[]
    =================================
    0x1d9416: v1d9416(0xa7d) = CONST 
    0x1d9436: CALLPRIVATE v1d9416(0xa7d)

    Begin block 0x1d89f6
    prev=[0x237], succ=[]
    =================================
    0x1d8a16: v1d8a16(0xa44) = CONST 
    0x1d8a36: CALLPRIVATE v1d8a16(0xa44)

    Begin block 0x1d7ff6
    prev=[0x22c], succ=[]
    =================================
    0x1d8016: v1d8016(0xa2f) = CONST 
    0x1d8036: CALLPRIVATE v1d8016(0xa2f)

    Begin block 0x1d75f6
    prev=[0x221], succ=[]
    =================================
    0x1d7616: v1d7616(0x9da) = CONST 
    0x1d7636: CALLPRIVATE v1d7616(0x9da)

    Begin block 0x1d6bf6
    prev=[0x216], succ=[]
    =================================
    0x1d6c16: v1d6c16(0x9c2) = CONST 
    0x1d6c36: CALLPRIVATE v1d6c16(0x9c2)

    Begin block 0x1d61f6
    prev=[0x20b], succ=[]
    =================================
    0x1d6216: v1d6216(0x998) = CONST 
    0x1d6236: CALLPRIVATE v1d6216(0x998)

    Begin block 0x1d57f6
    prev=[0x200], succ=[]
    =================================
    0x1d5816: v1d5816(0x983) = CONST 
    0x1d5836: CALLPRIVATE v1d5816(0x983)

    Begin block 0x1d4df6
    prev=[0x1f5], succ=[]
    =================================
    0x1d4e16: v1d4e16(0x959) = CONST 
    0x1d4e36: CALLPRIVATE v1d4e16(0x959)

    Begin block 0x1d43f6
    prev=[0x1ea], succ=[]
    =================================
    0x1d4416: v1d4416(0x920) = CONST 
    0x1d4436: CALLPRIVATE v1d4416(0x920)

    Begin block 0x1d39f6
    prev=[0x1df], succ=[]
    =================================
    0x1d3a16: v1d3a16(0x8ff) = CONST 
    0x1d3a36: CALLPRIVATE v1d3a16(0x8ff)

    Begin block 0x1d2ff6
    prev=[0x1d4], succ=[]
    =================================
    0x1d3016: v1d3016(0x8e1) = CONST 
    0x1d3036: CALLPRIVATE v1d3016(0x8e1)

    Begin block 0x1d25f6
    prev=[0x1c9], succ=[]
    =================================
    0x1d2616: v1d2616(0x8bb) = CONST 
    0x1d2636: CALLPRIVATE v1d2616(0x8bb)

    Begin block 0x1d1bf6
    prev=[0x1be], succ=[]
    =================================
    0x1d1c16: v1d1c16(0x897) = CONST 
    0x1d1c36: CALLPRIVATE v1d1c16(0x897)

    Begin block 0x1d11f6
    prev=[0x1b3], succ=[]
    =================================
    0x1d1216: v1d1216(0x871) = CONST 
    0x1d1236: CALLPRIVATE v1d1216(0x871)

    Begin block 0x1d07f6
    prev=[0x1a8], succ=[]
    =================================
    0x1d0816: v1d0816(0x85c) = CONST 
    0x1d0836: CALLPRIVATE v1d0816(0x85c)

    Begin block 0x1cfdf6
    prev=[0x19d], succ=[]
    =================================
    0x1cfe16: v1cfe16(0x816) = CONST 
    0x1cfe36: CALLPRIVATE v1cfe16(0x816)

    Begin block 0x1cf3f6
    prev=[0x192], succ=[]
    =================================
    0x1cf416: v1cf416(0x801) = CONST 
    0x1cf436: CALLPRIVATE v1cf416(0x801)

    Begin block 0x1ce9f6
    prev=[0x187], succ=[]
    =================================
    0x1cea16: v1cea16(0x7d3) = CONST 
    0x1cea36: CALLPRIVATE v1cea16(0x7d3)

    Begin block 0x1cdff6
    prev=[0x17c], succ=[]
    =================================
    0x1ce016: v1ce016(0x7af) = CONST 
    0x1ce036: CALLPRIVATE v1ce016(0x7af)

    Begin block 0x1cd5f6
    prev=[0x171], succ=[]
    =================================
    0x1cd616: v1cd616(0x78d) = CONST 
    0x1cd636: CALLPRIVATE v1cd616(0x78d)

    Begin block 0x1ccbf6
    prev=[0x166], succ=[]
    =================================
    0x1ccc16: v1ccc16(0x775) = CONST 
    0x1ccc36: CALLPRIVATE v1ccc16(0x775)

    Begin block 0x1cc1f6
    prev=[0x15b], succ=[]
    =================================
    0x1cc216: v1cc216(0x75d) = CONST 
    0x1cc236: CALLPRIVATE v1cc216(0x75d)

    Begin block 0x1cb7f6
    prev=[0x150], succ=[]
    =================================
    0x1cb816: v1cb816(0x729) = CONST 
    0x1cb836: CALLPRIVATE v1cb816(0x729)

    Begin block 0x1cadf6
    prev=[0x145], succ=[]
    =================================
    0x1cae16: v1cae16(0x708) = CONST 
    0x1cae36: CALLPRIVATE v1cae16(0x708)

    Begin block 0x1ca3f6
    prev=[0x13a], succ=[]
    =================================
    0x1ca416: v1ca416(0x6e7) = CONST 
    0x1ca436: CALLPRIVATE v1ca416(0x6e7)

    Begin block 0x1c99f6
    prev=[0x12f], succ=[]
    =================================
    0x1c9a16: v1c9a16(0x6cf) = CONST 
    0x1c9a36: CALLPRIVATE v1c9a16(0x6cf)

    Begin block 0x1c8ff6
    prev=[0x124], succ=[]
    =================================
    0x1c9016: v1c9016(0x6b3) = CONST 
    0x1c9036: CALLPRIVATE v1c9016(0x6b3)

    Begin block 0x1c85f6
    prev=[0x119], succ=[]
    =================================
    0x1c8616: v1c8616(0x68f) = CONST 
    0x1c8636: CALLPRIVATE v1c8616(0x68f)

    Begin block 0x1c7bf6
    prev=[0x10e], succ=[]
    =================================
    0x1c7c16: v1c7c16(0x677) = CONST 
    0x1c7c36: CALLPRIVATE v1c7c16(0x677)

    Begin block 0x1c71f6
    prev=[0x103], succ=[]
    =================================
    0x1c7216: v1c7216(0x64b) = CONST 
    0x1c7236: CALLPRIVATE v1c7216(0x64b)

    Begin block 0x1c67f6
    prev=[0xf8], succ=[]
    =================================
    0x1c6816: v1c6816(0x620) = CONST 
    0x1c6836: CALLPRIVATE v1c6816(0x620)

    Begin block 0x1c5df6
    prev=[0xed], succ=[]
    =================================
    0x1c5e16: v1c5e16(0x606) = CONST 
    0x1c5e36: CALLPRIVATE v1c5e16(0x606)

    Begin block 0x1c53f6
    prev=[0xe2], succ=[]
    =================================
    0x1c5416: v1c5416(0x5e3) = CONST 
    0x1c5436: CALLPRIVATE v1c5416(0x5e3)

    Begin block 0x1c49f6
    prev=[0xd7], succ=[]
    =================================
    0x1c4a16: v1c4a16(0x5b9) = CONST 
    0x1c4a36: CALLPRIVATE v1c4a16(0x5b9)

    Begin block 0x1c3ff6
    prev=[0xcc], succ=[]
    =================================
    0x1c4016: v1c4016(0x5a4) = CONST 
    0x1c4036: CALLPRIVATE v1c4016(0x5a4)

    Begin block 0x1c35f6
    prev=[0xc1], succ=[]
    =================================
    0x1c3616: v1c3616(0x541) = CONST 
    0x1c3636: CALLPRIVATE v1c3616(0x541)

    Begin block 0x1c2bf6
    prev=[0xb6], succ=[]
    =================================
    0x1c2c16: v1c2c16(0x52c) = CONST 
    0x1c2c36: CALLPRIVATE v1c2c16(0x52c)

    Begin block 0x1c21f6
    prev=[0xab], succ=[]
    =================================
    0x1c2216: v1c2216(0x508) = CONST 
    0x1c2236: CALLPRIVATE v1c2216(0x508)

    Begin block 0x1c17f6
    prev=[0xa0], succ=[]
    =================================
    0x1c1816: v1c1816(0x4de) = CONST 
    0x1c1836: CALLPRIVATE v1c1816(0x4de)

    Begin block 0x1c0df6
    prev=[0x95], succ=[]
    =================================
    0x1c0e16: v1c0e16(0x4c9) = CONST 
    0x1c0e36: CALLPRIVATE v1c0e16(0x4c9)

    Begin block 0x1c03f6
    prev=[0x8a], succ=[]
    =================================
    0x1c0416: v1c0416(0x4a5) = CONST 
    0x1c0436: CALLPRIVATE v1c0416(0x4a5)

    Begin block 0x1bf9f6
    prev=[0x7f], succ=[]
    =================================
    0x1bfa16: v1bfa16(0x484) = CONST 
    0x1bfa36: CALLPRIVATE v1bfa16(0x484)

    Begin block 0x1beff6
    prev=[0x74], succ=[]
    =================================
    0x1bf016: v1bf016(0x46f) = CONST 
    0x1bf036: CALLPRIVATE v1bf016(0x46f)

    Begin block 0x1be5f6
    prev=[0x69], succ=[]
    =================================
    0x1be616: v1be616(0x442) = CONST 
    0x1be636: CALLPRIVATE v1be616(0x442)

    Begin block 0x1bdbf6
    prev=[0x5e], succ=[]
    =================================
    0x1bdc16: v1bdc16(0x418) = CONST 
    0x1bdc36: CALLPRIVATE v1bdc16(0x418)

    Begin block 0x1bd1f6
    prev=[0x53], succ=[]
    =================================
    0x1bd216: v1bd216(0x3e1) = CONST 
    0x1bd236: CALLPRIVATE v1bd216(0x3e1)

    Begin block 0x1bc7f6
    prev=[0x48], succ=[]
    =================================
    0x1bc816: v1bc816(0x3bb) = CONST 
    0x1bc836: CALLPRIVATE v1bc816(0x3bb)

    Begin block 0x1bbdf6
    prev=[0x3d], succ=[]
    =================================
    0x1bbe16: v1bbe16(0x387) = CONST 
    0x1bbe36: CALLPRIVATE v1bbe16(0x387)

    Begin block 0x1bb3f6
    prev=[0x32], succ=[]
    =================================
    0x1bb416: v1bb416(0x2fd) = CONST 
    0x1bb436: CALLPRIVATE v1bb416(0x2fd)

    Begin block 0x1ba9f6
    prev=[0x27], succ=[]
    =================================
    0x1baa16: v1baa16(0x2c9) = CONST 
    0x1baa36: CALLPRIVATE v1baa16(0x2c9)

    Begin block 0x1b9ff6
    prev=[0xd], succ=[]
    =================================
    0x1ba016: v1ba016(0x27e) = CONST 
    0x1ba036: CALLPRIVATE v1ba016(0x27e)

}

function 0x157a(v157aarg0, v157aarg1, v157aarg2, v157aarg3, v157aarg4) private {
    Begin block 0x157a
    prev=[], succ=[0x15d8]
    =================================
    0x157b: v157b(0x40) = CONST 
    0x157e: v157e = MLOAD v157b(0x40)
    0x1580: v1580 = BLOCKHASH v157aarg2
    0x1581: v1581(0x20) = CONST 
    0x1585: v1585 = ADD v157e, v1581(0x20)
    0x1589: MSTORE v1585, v1580
    0x158a: v158a(0x1000000000000000000000000) = CONST 
    0x1598: v1598(0x1) = CONST 
    0x159a: v159a(0xa0) = CONST 
    0x159c: v159c(0x2) = CONST 
    0x159e: v159e(0x10000000000000000000000000000000000000000) = EXP v159c(0x2), v159a(0xa0)
    0x159f: v159f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v159e(0x10000000000000000000000000000000000000000), v1598(0x1)
    0x15a1: v15a1 = AND v157aarg3, v159f(0xffffffffffffffffffffffffffffffffffffffff)
    0x15a2: v15a2 = MUL v15a1, v158a(0x1000000000000000000000000)
    0x15a5: v15a5 = ADD v157b(0x40), v157e
    0x15a6: MSTORE v15a5, v15a2
    0x15a7: v15a7(0x54) = CONST 
    0x15aa: v15aa = ADD v157e, v15a7(0x54)
    0x15ad: MSTORE v15aa, v157aarg1
    0x15ae: v15ae(0x74) = CONST 
    0x15b2: v15b2 = ADD v157e, v15ae(0x74)
    0x15b5: MSTORE v15b2, v157aarg0
    0x15b7: v15b7 = MLOAD v157b(0x40)
    0x15ba: v15ba = SUB v157e, v15b7
    0x15bd: v15bd = ADD v15ae(0x74), v15ba
    0x15bf: MSTORE v15b7, v15bd
    0x15c0: v15c0(0x94) = CONST 
    0x15c4: v15c4 = ADD v157e, v15c0(0x94)
    0x15c8: MSTORE v157b(0x40), v15c4
    0x15ca: v15ca = MLOAD v15b7
    0x15cb: v15cb(0x0) = CONST 
    0x15d3: v15d3 = ADD v15b7, v1581(0x20)
    0xe51c: ve51c(0x15d8) = CONST 
    0xe53c: JUMP ve51c(0x15d8)

    Begin block 0x15d8
    prev=[0x157a, 0x15e1], succ=[0x15e1, 0x15f7]
    =================================
    0x15d8_0x2: v15d8_2 = PHI v15ca, v15ea
    0x15d9: v15d9(0x20) = CONST 
    0x15dc: v15dc = LT v15d8_2, v15d9(0x20)
    0x15dd: v15dd(0x15f7) = CONST 
    0x15e0: JUMPI v15dd(0x15f7), v15dc

    Begin block 0x15e1
    prev=[0x15d8], succ=[0x15d8]
    =================================
    0x15e1_0x0: v15e1_0 = PHI v15d3, v15f2
    0x15e1_0x1: v15e1_1 = PHI v15c4, v15f0
    0x15e1_0x2: v15e1_2 = PHI v15ca, v15ea
    0x15e2: v15e2 = MLOAD v15e1_0
    0x15e4: MSTORE v15e1_1, v15e2
    0x15e5: v15e5(0x1f) = CONST 
    0x15e7: v15e7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v15e5(0x1f)
    0x15ea: v15ea = ADD v15e1_2, v15e7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x15ec: v15ec(0x20) = CONST 
    0x15f0: v15f0 = ADD v15ec(0x20), v15e1_1
    0x15f2: v15f2 = ADD v15ec(0x20), v15e1_0
    0x15f3: v15f3(0x15d8) = CONST 
    0x15f6: JUMP v15f3(0x15d8)

    Begin block 0x15f7
    prev=[0x15d8], succ=[]
    =================================
    0x15f7_0x0: v15f7_0 = PHI v15d3, v15f2
    0x15f7_0x1: v15f7_1 = PHI v15c4, v15f0
    0x15f7_0x2: v15f7_2 = PHI v15ca, v15ea
    0x15f8: v15f8 = MLOAD v15f7_0
    0x15fa: v15fa = MLOAD v15f7_1
    0x15fb: v15fb(0x20) = CONST 
    0x1600: v1600 = SUB v15fb(0x20), v15f7_2
    0x1601: v1601(0x100) = CONST 
    0x1604: v1604 = EXP v1601(0x100), v1600
    0x1605: v1605(0x0) = CONST 
    0x1607: v1607(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1605(0x0)
    0x1608: v1608 = ADD v1607(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v1604
    0x160a: v160a = NOT v1608
    0x160d: v160d = AND v15f8, v160a
    0x160f: v160f = AND v15fa, v1608
    0x1613: v1613 = OR v160f, v160d
    0x1615: MSTORE v15f7_1, v1613
    0x1616: v1616(0x40) = CONST 
    0x1618: v1618 = MLOAD v1616(0x40)
    0x161a: v161a = ADD v15c4, v15ca
    0x161d: v161d = SUB v161a, v1618
    0x1620: v1620 = SHA3 v1618, v161d
    0x162b: RETURNPRIVATE v157aarg4, v1620

}

function 0x16ef(v16efarg0, v16efarg1, v16efarg2, v16efarg3) private {
    Begin block 0x16ef
    prev=[], succ=[0x1703, 0x171c]
    =================================
    0x16f0: v16f0(0x1) = CONST 
    0x16f2: v16f2 = SLOAD v16f0(0x1)
    0x16f3: v16f3(0x1) = CONST 
    0x16f5: v16f5(0xa0) = CONST 
    0x16f7: v16f7(0x2) = CONST 
    0x16f9: v16f9(0x10000000000000000000000000000000000000000) = EXP v16f7(0x2), v16f5(0xa0)
    0x16fa: v16fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16f9(0x10000000000000000000000000000000000000000), v16f3(0x1)
    0x16fb: v16fb = AND v16fa(0xffffffffffffffffffffffffffffffffffffffff), v16f2
    0x16fc: v16fc = CALLER 
    0x16fd: v16fd = EQ v16fc, v16fb
    0x16ff: v16ff(0x171c) = CONST 
    0x1702: JUMPI v16ff(0x171c), v16fd

    Begin block 0x1703
    prev=[0x16ef], succ=[0x171c]
    =================================
    0x1704: v1704 = CALLER 
    0x1705: v1705(0x0) = CONST 
    0x1709: MSTORE v1705(0x0), v1704
    0x170a: v170a(0x2) = CONST 
    0x170c: v170c(0x20) = CONST 
    0x170e: MSTORE v170c(0x20), v170a(0x2)
    0x170f: v170f(0x40) = CONST 
    0x1712: v1712 = SHA3 v1705(0x0), v170f(0x40)
    0x1713: v1713 = SLOAD v1712
    0x1714: v1714(0xff) = CONST 
    0x1716: v1716 = AND v1714(0xff), v1713
    0x1717: v1717 = ISZERO v1716
    0x1718: v1718 = ISZERO v1717
    0x1719: v1719(0x1) = CONST 
    0x171b: v171b = EQ v1719(0x1), v1718
    0xf91c: vf91c(0x171c) = CONST 
    0xf93c: JUMP vf91c(0x171c)

    Begin block 0x171c
    prev=[0x16ef, 0x1703], succ=[0x1723, 0x1727]
    =================================
    0x171c_0x0: v171c_0 = PHI v16fd, v171b
    0x171d: v171d = ISZERO v171c_0
    0x171e: v171e = ISZERO v171d
    0x171f: v171f(0x1727) = CONST 
    0x1722: JUMPI v171f(0x1727), v171e

    Begin block 0x1723
    prev=[0x171c], succ=[]
    =================================
    0x1723: v1723(0x0) = CONST 
    0x1726: REVERT v1723(0x0), v1723(0x0)

    Begin block 0x1727
    prev=[0x171c], succ=[0x659e5]
    =================================
    0x1728: v1728(0x659e5) = CONST 
    0x1730: v1730(0x1f) = CONST 
    0x1732: v1732 = ADD v1730(0x1f), v16efarg0
    0x1733: v1733(0x20) = CONST 
    0x1737: v1737 = DIV v1732, v1733(0x20)
    0x1738: v1738 = MUL v1737, v1733(0x20)
    0x1739: v1739(0x20) = CONST 
    0x173b: v173b = ADD v1739(0x20), v1738
    0x173c: v173c(0x40) = CONST 
    0x173e: v173e = MLOAD v173c(0x40)
    0x1741: v1741 = ADD v173e, v173b
    0x1742: v1742(0x40) = CONST 
    0x1744: MSTORE v1742(0x40), v1741
    0x174c: MSTORE v173e, v16efarg0
    0x174d: v174d(0x20) = CONST 
    0x174f: v174f = ADD v174d(0x20), v173e
    0x1755: CALLDATACOPY v174f, v16efarg1, v16efarg0
    0x1757: v1757(0x354d) = CONST 
    0x1760: CALLPRIVATE v1757(0x354d), v173e, v16efarg2, v1728(0x659e5)

    Begin block 0x659e5
    prev=[0x1727], succ=[]
    =================================
    0x659e9: RETURNPRIVATE v16efarg3

}

function 0x1766(v1766arg0) private {
    Begin block 0x1766
    prev=[], succ=[0x17bb, 0x17bf]
    =================================
    0x1767: v1767(0x0) = CONST 
    0x176a: v176a(0x3) = CONST 
    0x176c: v176c(0x1) = CONST 
    0x176f: v176f = SLOAD v176a(0x3)
    0x1771: v1771(0x100) = CONST 
    0x1774: v1774(0x100) = EXP v1771(0x100), v176c(0x1)
    0x1776: v1776 = DIV v176f, v1774(0x100)
    0x1777: v1777(0x1) = CONST 
    0x1779: v1779(0xa0) = CONST 
    0x177b: v177b(0x2) = CONST 
    0x177d: v177d(0x10000000000000000000000000000000000000000) = EXP v177b(0x2), v1779(0xa0)
    0x177e: v177e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v177d(0x10000000000000000000000000000000000000000), v1777(0x1)
    0x177f: v177f = AND v177e(0xffffffffffffffffffffffffffffffffffffffff), v1776
    0x1783: v1783(0x1) = CONST 
    0x1785: v1785(0xa0) = CONST 
    0x1787: v1787(0x2) = CONST 
    0x1789: v1789(0x10000000000000000000000000000000000000000) = EXP v1787(0x2), v1785(0xa0)
    0x178a: v178a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1789(0x10000000000000000000000000000000000000000), v1783(0x1)
    0x178b: v178b = AND v178a(0xffffffffffffffffffffffffffffffffffffffff), v177f
    0x178c: v178c(0x7a09defe) = CONST 
    0x1791: v1791(0x40) = CONST 
    0x1793: v1793 = MLOAD v1791(0x40)
    0x1795: v1795(0xffffffff) = CONST 
    0x179a: v179a(0x7a09defe) = AND v1795(0xffffffff), v178c(0x7a09defe)
    0x179b: v179b(0xe0) = CONST 
    0x179d: v179d(0x2) = CONST 
    0x179f: v179f(0x100000000000000000000000000000000000000000000000000000000) = EXP v179d(0x2), v179b(0xe0)
    0x17a0: v17a0(0x7a09defe00000000000000000000000000000000000000000000000000000000) = MUL v179f(0x100000000000000000000000000000000000000000000000000000000), v179a(0x7a09defe)
    0x17a2: MSTORE v1793, v17a0(0x7a09defe00000000000000000000000000000000000000000000000000000000)
    0x17a3: v17a3(0x4) = CONST 
    0x17a5: v17a5 = ADD v17a3(0x4), v1793
    0x17a6: v17a6(0x20) = CONST 
    0x17a8: v17a8(0x40) = CONST 
    0x17aa: v17aa = MLOAD v17a8(0x40)
    0x17ad: v17ad = SUB v17a5, v17aa
    0x17af: v17af(0x0) = CONST 
    0x17b3: v17b3 = EXTCODESIZE v178b
    0x17b4: v17b4 = ISZERO v17b3
    0x17b6: v17b6 = ISZERO v17b4
    0x17b7: v17b7(0x17bf) = CONST 
    0x17ba: JUMPI v17b7(0x17bf), v17b6

    Begin block 0x17bb
    prev=[0x1766], succ=[]
    =================================
    0x17bb: v17bb(0x0) = CONST 
    0x17be: REVERT v17bb(0x0), v17bb(0x0)

    Begin block 0x17bf
    prev=[0x1766], succ=[0x17ca, 0x17d3]
    =================================
    0x17c1: v17c1 = GAS 
    0x17c2: v17c2 = CALL v17c1, v178b, v17af(0x0), v17aa, v17ad, v17aa, v17a6(0x20)
    0x17c3: v17c3 = ISZERO v17c2
    0x17c5: v17c5 = ISZERO v17c3
    0x17c6: v17c6(0x17d3) = CONST 
    0x17c9: JUMPI v17c6(0x17d3), v17c5

    Begin block 0x17ca
    prev=[0x17bf], succ=[]
    =================================
    0x17ca: v17ca = RETURNDATASIZE 
    0x17cb: v17cb(0x0) = CONST 
    0x17ce: RETURNDATACOPY v17cb(0x0), v17cb(0x0), v17ca
    0x17cf: v17cf = RETURNDATASIZE 
    0x17d0: v17d0(0x0) = CONST 
    0x17d2: REVERT v17d0(0x0), v17cf

    Begin block 0x17d3
    prev=[0x17bf], succ=[0x17e5, 0x17e9]
    =================================
    0x17d8: v17d8(0x40) = CONST 
    0x17da: v17da = MLOAD v17d8(0x40)
    0x17db: v17db = RETURNDATASIZE 
    0x17dc: v17dc(0x20) = CONST 
    0x17df: v17df = LT v17db, v17dc(0x20)
    0x17e0: v17e0 = ISZERO v17df
    0x17e1: v17e1(0x17e9) = CONST 
    0x17e4: JUMPI v17e1(0x17e9), v17e0

    Begin block 0x17e5
    prev=[0x17d3], succ=[]
    =================================
    0x17e5: v17e5(0x0) = CONST 
    0x17e8: REVERT v17e5(0x0), v17e5(0x0)

    Begin block 0x17e9
    prev=[0x17d3], succ=[0xb5b83]
    =================================
    0x17eb: v17eb = MLOAD v17da
    0x17ec: v17ec(0xffffffffffffffff) = CONST 
    0x17f5: v17f5 = AND v17ec(0xffffffffffffffff), v17eb
    0x1031c: v1031c(0xb5b83) = CONST 
    0x1033c: JUMP v1031c(0xb5b83)

    Begin block 0xb5b83
    prev=[0x17e9], succ=[]
    =================================
    0xb5b86: RETURNPRIVATE v1766arg0, v17f5

}

function 0x17fc(v17fcarg0, v17fcarg1, v17fcarg2, v17fcarg3) private {
    Begin block 0x17fc
    prev=[], succ=[0x1806]
    =================================
    0x17fd: v17fd(0x0) = CONST 
    0x17ff: v17ff(0x1806) = CONST 
    0x1802: v1802(0x3ee1) = CONST 
    0x1805: v1805_0 = CALLPRIVATE v1802(0x3ee1), v17ff(0x1806)

    Begin block 0x1806
    prev=[0x17fc], succ=[0x1862, 0x1866]
    =================================
    0x1807: v1807(0x3) = CONST 
    0x1809: v1809 = SLOAD v1807(0x3)
    0x180a: v180a(0x40) = CONST 
    0x180d: v180d = MLOAD v180a(0x40)
    0x180e: v180e(0xe5) = CONST 
    0x1810: v1810(0x2) = CONST 
    0x1812: v1812(0x2000000000000000000000000000000000000000000000000000000000) = EXP v1810(0x2), v180e(0xe5)
    0x1813: v1813(0x390123) = CONST 
    0x1817: v1817(0x720246000000000000000000000000000000000000000000000000000000000) = MUL v1813(0x390123), v1812(0x2000000000000000000000000000000000000000000000000000000000)
    0x1819: MSTORE v180d, v1817(0x720246000000000000000000000000000000000000000000000000000000000)
    0x181a: v181a(0xffffffffffffffff) = CONST 
    0x1824: v1824 = AND v17fcarg0, v181a(0xffffffffffffffff)
    0x1825: v1825(0x4) = CONST 
    0x1828: v1828 = ADD v180d, v1825(0x4)
    0x1829: MSTORE v1828, v1824
    0x182b: v182b = MLOAD v180a(0x40)
    0x182c: v182c(0x100) = CONST 
    0x1831: v1831 = DIV v1809, v182c(0x100)
    0x1832: v1832(0x1) = CONST 
    0x1834: v1834(0xa0) = CONST 
    0x1836: v1836(0x2) = CONST 
    0x1838: v1838(0x10000000000000000000000000000000000000000) = EXP v1836(0x2), v1834(0xa0)
    0x1839: v1839(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1838(0x10000000000000000000000000000000000000000), v1832(0x1)
    0x183a: v183a = AND v1839(0xffffffffffffffffffffffffffffffffffffffff), v1831
    0x183f: v183f(0x7202460) = CONST 
    0x1845: v1845(0x24) = CONST 
    0x1849: v1849 = ADD v180d, v1845(0x24)
    0x184b: v184b(0xe0) = CONST 
    0x1853: v1853 = SUB v180d, v182b
    0x1854: v1854 = ADD v1853, v1845(0x24)
    0x1856: v1856(0x0) = CONST 
    0x185a: v185a = EXTCODESIZE v183a
    0x185b: v185b = ISZERO v185a
    0x185d: v185d = ISZERO v185b
    0x185e: v185e(0x1866) = CONST 
    0x1861: JUMPI v185e(0x1866), v185d

    Begin block 0x1862
    prev=[0x1806], succ=[]
    =================================
    0x1862: v1862(0x0) = CONST 
    0x1865: REVERT v1862(0x0), v1862(0x0)

    Begin block 0x1866
    prev=[0x1806], succ=[0x1871, 0x187a]
    =================================
    0x1868: v1868 = GAS 
    0x1869: v1869 = CALL v1868, v183a, v1856(0x0), v182b, v1854, v182b, v184b(0xe0)
    0x186a: v186a = ISZERO v1869
    0x186c: v186c = ISZERO v186a
    0x186d: v186d(0x187a) = CONST 
    0x1870: JUMPI v186d(0x187a), v186c

    Begin block 0x1871
    prev=[0x1866], succ=[]
    =================================
    0x1871: v1871 = RETURNDATASIZE 
    0x1872: v1872(0x0) = CONST 
    0x1875: RETURNDATACOPY v1872(0x0), v1872(0x0), v1871
    0x1876: v1876 = RETURNDATASIZE 
    0x1877: v1877(0x0) = CONST 
    0x1879: REVERT v1877(0x0), v1876

    Begin block 0x187a
    prev=[0x1866], succ=[0x188c, 0x1890]
    =================================
    0x187f: v187f(0x40) = CONST 
    0x1881: v1881 = MLOAD v187f(0x40)
    0x1882: v1882 = RETURNDATASIZE 
    0x1883: v1883(0xe0) = CONST 
    0x1886: v1886 = LT v1882, v1883(0xe0)
    0x1887: v1887 = ISZERO v1886
    0x1888: v1888(0x1890) = CONST 
    0x188b: JUMPI v1888(0x1890), v1887

    Begin block 0x188c
    prev=[0x187a], succ=[]
    =================================
    0x188c: v188c(0x0) = CONST 
    0x188f: REVERT v188c(0x0), v188c(0x0)

    Begin block 0x1890
    prev=[0x187a], succ=[0x1900, 0x1904]
    =================================
    0x1893: v1893 = MLOAD v1881
    0x1894: v1894(0x20) = CONST 
    0x1898: v1898 = ADD v1881, v1894(0x20)
    0x1899: v1899 = MLOAD v1898
    0x189a: v189a(0x40) = CONST 
    0x189e: v189e = ADD v1881, v189a(0x40)
    0x189f: v189f = MLOAD v189e
    0x18a0: v18a0(0x60) = CONST 
    0x18a3: v18a3 = ADD v1881, v18a0(0x60)
    0x18a4: v18a4 = MLOAD v18a3
    0x18a5: v18a5(0x80) = CONST 
    0x18a9: v18a9 = ADD v1881, v18a5(0x80)
    0x18aa: v18aa = MLOAD v18a9
    0x18ab: v18ab(0xa0) = CONST 
    0x18af: v18af = ADD v1881, v18ab(0xa0)
    0x18b0: v18b0 = MLOAD v18af
    0x18b1: v18b1(0xc0) = CONST 
    0x18b5: v18b5 = ADD v18b1(0xc0), v1881
    0x18b6: v18b6 = MLOAD v18b5
    0x18b7: v18b7(0xe0) = CONST 
    0x18ba: v18ba = ADD v1805_0, v18b7(0xe0)
    0x18bb: MSTORE v18ba, v18b6
    0x18bc: v18bc(0xffffffff) = CONST 
    0x18c3: v18c3 = AND v18bc(0xffffffff), v18b0
    0x18c6: v18c6 = ADD v1805_0, v18b1(0xc0)
    0x18ca: MSTORE v18c6, v18c3
    0x18cd: v18cd = AND v18bc(0xffffffff), v18aa
    0x18d0: v18d0 = ADD v1805_0, v18ab(0xa0)
    0x18d1: MSTORE v18d0, v18cd
    0x18d4: v18d4 = AND v18bc(0xffffffff), v18a4
    0x18d7: v18d7 = ADD v1805_0, v18a5(0x80)
    0x18d8: MSTORE v18d7, v18d4
    0x18d9: v18d9(0x1) = CONST 
    0x18db: v18db(0xa0) = CONST 
    0x18dd: v18dd(0x2) = CONST 
    0x18df: v18df(0x10000000000000000000000000000000000000000) = EXP v18dd(0x2), v18db(0xa0)
    0x18e0: v18e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18df(0x10000000000000000000000000000000000000000), v18d9(0x1)
    0x18e1: v18e1 = AND v18e0(0xffffffffffffffffffffffffffffffffffffffff), v189f
    0x18e4: v18e4 = ADD v1805_0, v189a(0x40)
    0x18e7: MSTORE v18e4, v18e1
    0x18e9: v18e9 = AND v18bc(0xffffffff), v1899
    0x18ec: v18ec = ADD v1805_0, v1894(0x20)
    0x18ed: MSTORE v18ec, v18e9
    0x18ee: v18ee(0xffffffffffffffff) = CONST 
    0x18f7: v18f7 = AND v18ee(0xffffffffffffffff), v1893
    0x18f9: MSTORE v1805_0, v18f7
    0x18fa: v18fa = ISZERO v18e1
    0x18fb: v18fb = ISZERO v18fa
    0x18fc: v18fc(0x1904) = CONST 
    0x18ff: JUMPI v18fc(0x1904), v18fb

    Begin block 0x1900
    prev=[0x1890], succ=[]
    =================================
    0x1900: v1900(0x0) = CONST 
    0x1903: REVERT v1900(0x0), v1900(0x0)

    Begin block 0x1904
    prev=[0x1890], succ=[0x1912]
    =================================
    0x1905: v1905(0x1912) = CONST 
    0x190a: v190a(0x40) = CONST 
    0x190c: v190c = ADD v190a(0x40), v1805_0
    0x190d: v190d = MLOAD v190c
    0x190e: v190e(0x356c) = CONST 
    0x1911: CALLPRIVATE v190e(0x356c), v190d, v17fcarg0, v1905(0x1912)

    Begin block 0x1912
    prev=[0x1904], succ=[0x1932, 0x1936]
    =================================
    0x1914: v1914(0x1) = CONST 
    0x1916: v1916(0xa0) = CONST 
    0x1918: v1918(0x2) = CONST 
    0x191a: v191a(0x10000000000000000000000000000000000000000) = EXP v1918(0x2), v1916(0xa0)
    0x191b: v191b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v191a(0x10000000000000000000000000000000000000000), v1914(0x1)
    0x191c: v191c = AND v191b(0xffffffffffffffffffffffffffffffffffffffff), v17fcarg2
    0x191e: v191e(0x40) = CONST 
    0x1920: v1920 = ADD v191e(0x40), v1805_0
    0x1921: v1921 = MLOAD v1920
    0x1922: v1922(0x1) = CONST 
    0x1924: v1924(0xa0) = CONST 
    0x1926: v1926(0x2) = CONST 
    0x1928: v1928(0x10000000000000000000000000000000000000000) = EXP v1926(0x2), v1924(0xa0)
    0x1929: v1929(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1928(0x10000000000000000000000000000000000000000), v1922(0x1)
    0x192a: v192a = AND v1929(0xffffffffffffffffffffffffffffffffffffffff), v1921
    0x192b: v192b = EQ v192a, v191c
    0x192c: v192c = ISZERO v192b
    0x192d: v192d = ISZERO v192c
    0x192e: v192e(0x1936) = CONST 
    0x1931: JUMPI v192e(0x1936), v192d

    Begin block 0x1932
    prev=[0x1912], succ=[]
    =================================
    0x1932: v1932(0x0) = CONST 
    0x1935: REVERT v1932(0x0), v1932(0x0)

    Begin block 0x1936
    prev=[0x1912], succ=[0x1947, 0x194b]
    =================================
    0x1937: v1937(0x1) = CONST 
    0x1939: v1939(0xa0) = CONST 
    0x193b: v193b(0x2) = CONST 
    0x193d: v193d(0x10000000000000000000000000000000000000000) = EXP v193b(0x2), v1939(0xa0)
    0x193e: v193e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v193d(0x10000000000000000000000000000000000000000), v1937(0x1)
    0x1940: v1940 = AND v17fcarg1, v193e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1941: v1941 = ISZERO v1940
    0x1942: v1942 = ISZERO v1941
    0x1943: v1943(0x194b) = CONST 
    0x1946: JUMPI v1943(0x194b), v1942

    Begin block 0x1947
    prev=[0x1936], succ=[]
    =================================
    0x1947: v1947(0x0) = CONST 
    0x194a: REVERT v1947(0x0), v1947(0x0)

    Begin block 0x194b
    prev=[0x1936], succ=[0x65a09]
    =================================
    0x194c: v194c(0x65a09) = CONST 
    0x1950: v1950(0x40) = CONST 
    0x1952: v1952 = ADD v1950(0x40), v1805_0
    0x1953: v1953 = MLOAD v1952
    0x1956: v1956(0x370e) = CONST 
    0x1959: CALLPRIVATE v1956(0x370e), v17fcarg0, v17fcarg1, v1953, v194c(0x65a09)

    Begin block 0x65a09
    prev=[0x194b], succ=[]
    =================================
    0x65a0f: RETURNPRIVATE v17fcarg3

}

function 0x1a2e(v1a2earg0) private {
    Begin block 0x1a2e
    prev=[], succ=[0x1a49, 0x1a62]
    =================================
    0x1a2f: v1a2f(0x1) = CONST 
    0x1a31: v1a31 = SLOAD v1a2f(0x1)
    0x1a32: v1a32(0x0) = CONST 
    0x1a39: v1a39(0x1) = CONST 
    0x1a3b: v1a3b(0xa0) = CONST 
    0x1a3d: v1a3d(0x2) = CONST 
    0x1a3f: v1a3f(0x10000000000000000000000000000000000000000) = EXP v1a3d(0x2), v1a3b(0xa0)
    0x1a40: v1a40(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a3f(0x10000000000000000000000000000000000000000), v1a39(0x1)
    0x1a41: v1a41 = AND v1a40(0xffffffffffffffffffffffffffffffffffffffff), v1a31
    0x1a42: v1a42 = CALLER 
    0x1a43: v1a43 = EQ v1a42, v1a41
    0x1a45: v1a45(0x1a62) = CONST 
    0x1a48: JUMPI v1a45(0x1a62), v1a43

    Begin block 0x1a49
    prev=[0x1a2e], succ=[0x1a62]
    =================================
    0x1a4a: v1a4a = CALLER 
    0x1a4b: v1a4b(0x0) = CONST 
    0x1a4f: MSTORE v1a4b(0x0), v1a4a
    0x1a50: v1a50(0x2) = CONST 
    0x1a52: v1a52(0x20) = CONST 
    0x1a54: MSTORE v1a52(0x20), v1a50(0x2)
    0x1a55: v1a55(0x40) = CONST 
    0x1a58: v1a58 = SHA3 v1a4b(0x0), v1a55(0x40)
    0x1a59: v1a59 = SLOAD v1a58
    0x1a5a: v1a5a(0xff) = CONST 
    0x1a5c: v1a5c = AND v1a5a(0xff), v1a59
    0x1a5d: v1a5d = ISZERO v1a5c
    0x1a5e: v1a5e = ISZERO v1a5d
    0x1a5f: v1a5f(0x1) = CONST 
    0x1a61: v1a61 = EQ v1a5f(0x1), v1a5e
    0x10d1c: v10d1c(0x1a62) = CONST 
    0x10d3c: JUMP v10d1c(0x1a62)

    Begin block 0x1a62
    prev=[0x1a2e, 0x1a49], succ=[0x1a69, 0x1a6d]
    =================================
    0x1a62_0x0: v1a62_0 = PHI v1a43, v1a61
    0x1a63: v1a63 = ISZERO v1a62_0
    0x1a64: v1a64 = ISZERO v1a63
    0x1a65: v1a65(0x1a6d) = CONST 
    0x1a68: JUMPI v1a65(0x1a6d), v1a64

    Begin block 0x1a69
    prev=[0x1a62], succ=[]
    =================================
    0x1a69: v1a69(0x0) = CONST 
    0x1a6c: REVERT v1a69(0x0), v1a69(0x0)

    Begin block 0x1a6d
    prev=[0x1a62], succ=[0x1a78]
    =================================
    0x1a6f: v1a6f(0x1) = CONST 
    0x1a73: v1a73(0x64) = CONST 
    0x1171c: v1171c(0x1a78) = CONST 
    0x1173c: JUMP v1171c(0x1a78)

    Begin block 0x1a78
    prev=[0x1a6d, 0x1a84], succ=[0x1a84, 0x65a2f]
    =================================
    0x1a78_0x2: v1a78_2 = PHI v1a6f(0x1), v1ab2
    0x1a79: v1a79(0x64) = CONST 
    0x1a7b: v1a7b(0xff) = CONST 
    0x1a7e: v1a7e = AND v1a78_2, v1a7b(0xff)
    0x1a7f: v1a7f = GT v1a7e, v1a79(0x64)
    0x1a80: v1a80(0x65a2f) = CONST 
    0x1a83: JUMPI v1a80(0x65a2f), v1a7f

    Begin block 0x1a84
    prev=[0x1a78], succ=[0x1a78]
    =================================
    0x1a84: v1a84(0xff) = CONST 
    0x1a84_0x0: v1a84_0 = PHI v1a73(0x64), v1ac4
    0x1a84_0x1: v1a84_1 = PHI v1a73(0x64), v1abf
    0x1a84_0x2: v1a84_2 = PHI v1a6f(0x1), v1ab2
    0x1a87: v1a87 = AND v1a84_2, v1a84(0xff)
    0x1a88: v1a88(0x0) = CONST 
    0x1a8c: MSTORE v1a88(0x0), v1a87
    0x1a8d: v1a8d(0xc) = CONST 
    0x1a8f: v1a8f(0x20) = CONST 
    0x1a91: MSTORE v1a8f(0x20), v1a8d(0xc)
    0x1a92: v1a92(0x40) = CONST 
    0x1a95: v1a95 = SHA3 v1a88(0x0), v1a92(0x40)
    0x1a97: v1a97 = SLOAD v1a95
    0x1a98: v1a98(0xffffffff) = CONST 
    0x1a9d: v1a9d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00000000) = NOT v1a98(0xffffffff)
    0x1a9e: v1a9e = AND v1a9d(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff00000000), v1a97
    0x1a9f: v1a9f(0xffffffff) = CONST 
    0x1aa6: v1aa6 = AND v1a9f(0xffffffff), v1a84_0
    0x1aaa: v1aaa = OR v1aa6, v1a9e
    0x1aad: SSTORE v1a95, v1aaa
    0x1aae: v1aae(0x1) = CONST 
    0x1ab2: v1ab2 = ADD v1a84_2, v1aae(0x1)
    0x1ab4: v1ab4(0xa) = CONST 
    0x1ab7: v1ab7(0xb) = CONST 
    0x1aba: v1aba = MUL v1a84_1, v1ab7(0xb)
    0x1abb: v1abb = AND v1aba, v1a9f(0xffffffff)
    0x1abc: v1abc = DIV v1abb, v1ab4(0xa)
    0x1abd: v1abd(0x5) = CONST 
    0x1abf: v1abf = ADD v1abd(0x5), v1abc
    0x1ac4: v1ac4 = ADD v1a84_0, v1abf
    0x1ac7: v1ac7(0x1a78) = CONST 
    0x1aca: JUMP v1ac7(0x1a78)

    Begin block 0x65a2f
    prev=[0x1a78], succ=[]
    =================================
    0x65a33: RETURNPRIVATE v1a2earg0

}

function 0x1df5(v1df5arg0, v1df5arg1, v1df5arg2, v1df5arg3) private {
    Begin block 0x1df5
    prev=[], succ=[0x65a53]
    =================================
    0x1df6: v1df6(0x65a53) = CONST 
    0x1dfc: v1dfc(0x20) = CONST 
    0x1dfe: v1dfe(0x40) = CONST 
    0x1e00: v1e00 = MLOAD v1dfe(0x40)
    0x1e03: v1e03 = ADD v1e00, v1dfc(0x20)
    0x1e04: v1e04(0x40) = CONST 
    0x1e06: MSTORE v1e04(0x40), v1e03
    0x1e08: v1e08(0x0) = CONST 
    0x1e0b: MSTORE v1e00, v1e08(0x0)
    0x1e0d: v1e0d(0x3871) = CONST 
    0x1e10: CALLPRIVATE v1e0d(0x3871), v1e00, v1df5arg0, v1df5arg1, v1df5arg2, v1df6(0x65a53)

    Begin block 0x65a53
    prev=[0x1df5], succ=[]
    =================================
    0x65a57: RETURNPRIVATE v1df5arg3

}

function 0x1ec5(v1ec5arg0, v1ec5arg1, v1ec5arg2) private {
    Begin block 0x1ec5
    prev=[], succ=[0x1ed8, 0x1edc]
    =================================
    0x1ec6: v1ec6(0x1) = CONST 
    0x1ec8: v1ec8 = SLOAD v1ec6(0x1)
    0x1ec9: v1ec9(0x1) = CONST 
    0x1ecb: v1ecb(0xa0) = CONST 
    0x1ecd: v1ecd(0x2) = CONST 
    0x1ecf: v1ecf(0x10000000000000000000000000000000000000000) = EXP v1ecd(0x2), v1ecb(0xa0)
    0x1ed0: v1ed0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ecf(0x10000000000000000000000000000000000000000), v1ec9(0x1)
    0x1ed1: v1ed1 = AND v1ed0(0xffffffffffffffffffffffffffffffffffffffff), v1ec8
    0x1ed2: v1ed2 = CALLER 
    0x1ed3: v1ed3 = EQ v1ed2, v1ed1
    0x1ed4: v1ed4(0x1edc) = CONST 
    0x1ed7: JUMPI v1ed4(0x1edc), v1ed3

    Begin block 0x1ed8
    prev=[0x1ec5], succ=[]
    =================================
    0x1ed8: v1ed8(0x0) = CONST 
    0x1edb: REVERT v1ed8(0x0), v1ed8(0x0)

    Begin block 0x1edc
    prev=[0x1ec5], succ=[0x1ee6, 0x1eea]
    =================================
    0x1edd: v1edd = ADDRESS 
    0x1ede: v1ede = BALANCE v1edd
    0x1ee0: v1ee0 = GT v1ec5arg0, v1ede
    0x1ee1: v1ee1 = ISZERO v1ee0
    0x1ee2: v1ee2(0x1eea) = CONST 
    0x1ee5: JUMPI v1ee2(0x1eea), v1ee1

    Begin block 0x1ee6
    prev=[0x1edc], succ=[]
    =================================
    0x1ee6: v1ee6(0x0) = CONST 
    0x1ee9: REVERT v1ee6(0x0), v1ee6(0x0)

    Begin block 0x1eea
    prev=[0x1edc], succ=[0x1f17, 0x65a77]
    =================================
    0x1eeb: v1eeb(0x40) = CONST 
    0x1eed: v1eed = MLOAD v1eeb(0x40)
    0x1eee: v1eee(0x1) = CONST 
    0x1ef0: v1ef0(0xa0) = CONST 
    0x1ef2: v1ef2(0x2) = CONST 
    0x1ef4: v1ef4(0x10000000000000000000000000000000000000000) = EXP v1ef2(0x2), v1ef0(0xa0)
    0x1ef5: v1ef5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ef4(0x10000000000000000000000000000000000000000), v1eee(0x1)
    0x1ef7: v1ef7 = AND v1ec5arg1, v1ef5(0xffffffffffffffffffffffffffffffffffffffff)
    0x1efa: v1efa = ISZERO v1ec5arg0
    0x1efb: v1efb(0x8fc) = CONST 
    0x1efe: v1efe = MUL v1efb(0x8fc), v1efa
    0x1f02: v1f02(0x0) = CONST 
    0x1f0a: v1f0a = CALL v1efe, v1ef7, v1ec5arg0, v1eed, v1f02(0x0), v1eed, v1f02(0x0)
    0x1f10: v1f10 = ISZERO v1f0a
    0x1f12: v1f12 = ISZERO v1f10
    0x1f13: v1f13(0x65a77) = CONST 
    0x1f16: JUMPI v1f13(0x65a77), v1f12

    Begin block 0x1f17
    prev=[0x1eea], succ=[]
    =================================
    0x1f17: v1f17 = RETURNDATASIZE 
    0x1f18: v1f18(0x0) = CONST 
    0x1f1b: RETURNDATACOPY v1f18(0x0), v1f18(0x0), v1f17
    0x1f1c: v1f1c = RETURNDATASIZE 
    0x1f1d: v1f1d(0x0) = CONST 
    0x1f1f: REVERT v1f1d(0x0), v1f1c

    Begin block 0x65a77
    prev=[0x1eea], succ=[]
    =================================
    0x65a7b: RETURNPRIVATE v1ec5arg2

}

function 0x1f70(v1f70arg0, v1f70arg1) private {
    Begin block 0x1f70
    prev=[], succ=[0x1f7b]
    =================================
    0x1f71: v1f71(0x0) = CONST 
    0x1f74: v1f74(0x1f7b) = CONST 
    0x1f77: v1f77(0x3ee1) = CONST 
    0x1f7a: v1f7a_0 = CALLPRIVATE v1f77(0x3ee1), v1f74(0x1f7b)

    Begin block 0x1f7b
    prev=[0x1f70], succ=[0x1fd7, 0x1fdb]
    =================================
    0x1f7c: v1f7c(0x3) = CONST 
    0x1f7e: v1f7e = SLOAD v1f7c(0x3)
    0x1f7f: v1f7f(0x40) = CONST 
    0x1f82: v1f82 = MLOAD v1f7f(0x40)
    0x1f83: v1f83(0xe5) = CONST 
    0x1f85: v1f85(0x2) = CONST 
    0x1f87: v1f87(0x2000000000000000000000000000000000000000000000000000000000) = EXP v1f85(0x2), v1f83(0xe5)
    0x1f88: v1f88(0x390123) = CONST 
    0x1f8c: v1f8c(0x720246000000000000000000000000000000000000000000000000000000000) = MUL v1f88(0x390123), v1f87(0x2000000000000000000000000000000000000000000000000000000000)
    0x1f8e: MSTORE v1f82, v1f8c(0x720246000000000000000000000000000000000000000000000000000000000)
    0x1f8f: v1f8f(0xffffffffffffffff) = CONST 
    0x1f99: v1f99 = AND v1f70arg0, v1f8f(0xffffffffffffffff)
    0x1f9a: v1f9a(0x4) = CONST 
    0x1f9d: v1f9d = ADD v1f82, v1f9a(0x4)
    0x1f9e: MSTORE v1f9d, v1f99
    0x1fa0: v1fa0 = MLOAD v1f7f(0x40)
    0x1fa1: v1fa1(0x100) = CONST 
    0x1fa6: v1fa6 = DIV v1f7e, v1fa1(0x100)
    0x1fa7: v1fa7(0x1) = CONST 
    0x1fa9: v1fa9(0xa0) = CONST 
    0x1fab: v1fab(0x2) = CONST 
    0x1fad: v1fad(0x10000000000000000000000000000000000000000) = EXP v1fab(0x2), v1fa9(0xa0)
    0x1fae: v1fae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1fad(0x10000000000000000000000000000000000000000), v1fa7(0x1)
    0x1faf: v1faf = AND v1fae(0xffffffffffffffffffffffffffffffffffffffff), v1fa6
    0x1fb4: v1fb4(0x7202460) = CONST 
    0x1fba: v1fba(0x24) = CONST 
    0x1fbe: v1fbe = ADD v1f82, v1fba(0x24)
    0x1fc0: v1fc0(0xe0) = CONST 
    0x1fc8: v1fc8 = SUB v1f82, v1fa0
    0x1fc9: v1fc9 = ADD v1fc8, v1fba(0x24)
    0x1fcb: v1fcb(0x0) = CONST 
    0x1fcf: v1fcf = EXTCODESIZE v1faf
    0x1fd0: v1fd0 = ISZERO v1fcf
    0x1fd2: v1fd2 = ISZERO v1fd0
    0x1fd3: v1fd3(0x1fdb) = CONST 
    0x1fd6: JUMPI v1fd3(0x1fdb), v1fd2

    Begin block 0x1fd7
    prev=[0x1f7b], succ=[]
    =================================
    0x1fd7: v1fd7(0x0) = CONST 
    0x1fda: REVERT v1fd7(0x0), v1fd7(0x0)

    Begin block 0x1fdb
    prev=[0x1f7b], succ=[0x1fe6, 0x1fef]
    =================================
    0x1fdd: v1fdd = GAS 
    0x1fde: v1fde = CALL v1fdd, v1faf, v1fcb(0x0), v1fa0, v1fc9, v1fa0, v1fc0(0xe0)
    0x1fdf: v1fdf = ISZERO v1fde
    0x1fe1: v1fe1 = ISZERO v1fdf
    0x1fe2: v1fe2(0x1fef) = CONST 
    0x1fe5: JUMPI v1fe2(0x1fef), v1fe1

    Begin block 0x1fe6
    prev=[0x1fdb], succ=[]
    =================================
    0x1fe6: v1fe6 = RETURNDATASIZE 
    0x1fe7: v1fe7(0x0) = CONST 
    0x1fea: RETURNDATACOPY v1fe7(0x0), v1fe7(0x0), v1fe6
    0x1feb: v1feb = RETURNDATASIZE 
    0x1fec: v1fec(0x0) = CONST 
    0x1fee: REVERT v1fec(0x0), v1feb

    Begin block 0x1fef
    prev=[0x1fdb], succ=[0x2001, 0x2005]
    =================================
    0x1ff4: v1ff4(0x40) = CONST 
    0x1ff6: v1ff6 = MLOAD v1ff4(0x40)
    0x1ff7: v1ff7 = RETURNDATASIZE 
    0x1ff8: v1ff8(0xe0) = CONST 
    0x1ffb: v1ffb = LT v1ff7, v1ff8(0xe0)
    0x1ffc: v1ffc = ISZERO v1ffb
    0x1ffd: v1ffd(0x2005) = CONST 
    0x2000: JUMPI v1ffd(0x2005), v1ffc

    Begin block 0x2001
    prev=[0x1fef], succ=[]
    =================================
    0x2001: v2001(0x0) = CONST 
    0x2004: REVERT v2001(0x0), v2001(0x0)

    Begin block 0x2005
    prev=[0x1fef], succ=[0x2071, 0x65a9b]
    =================================
    0x2008: v2008 = MLOAD v1ff6
    0x2009: v2009(0x20) = CONST 
    0x200d: v200d = ADD v1ff6, v2009(0x20)
    0x200e: v200e = MLOAD v200d
    0x200f: v200f(0x40) = CONST 
    0x2012: v2012 = ADD v1ff6, v200f(0x40)
    0x2013: v2013 = MLOAD v2012
    0x2014: v2014(0x60) = CONST 
    0x2017: v2017 = ADD v1ff6, v2014(0x60)
    0x2018: v2018 = MLOAD v2017
    0x2019: v2019(0x80) = CONST 
    0x201d: v201d = ADD v1ff6, v2019(0x80)
    0x201e: v201e = MLOAD v201d
    0x201f: v201f(0xa0) = CONST 
    0x2023: v2023 = ADD v1ff6, v201f(0xa0)
    0x2024: v2024 = MLOAD v2023
    0x2025: v2025(0xc0) = CONST 
    0x2029: v2029 = ADD v2025(0xc0), v1ff6
    0x202a: v202a = MLOAD v2029
    0x202b: v202b(0xe0) = CONST 
    0x202e: v202e = ADD v1f7a_0, v202b(0xe0)
    0x202f: MSTORE v202e, v202a
    0x2030: v2030(0xffffffff) = CONST 
    0x2037: v2037 = AND v2030(0xffffffff), v2024
    0x203a: v203a = ADD v1f7a_0, v2025(0xc0)
    0x203e: MSTORE v203a, v2037
    0x2041: v2041 = AND v2030(0xffffffff), v201e
    0x2044: v2044 = ADD v1f7a_0, v201f(0xa0)
    0x2045: MSTORE v2044, v2041
    0x2048: v2048 = AND v2030(0xffffffff), v2018
    0x204b: v204b = ADD v1f7a_0, v2019(0x80)
    0x204c: MSTORE v204b, v2048
    0x204e: v204e = AND v2030(0xffffffff), v200e
    0x2051: v2051 = ADD v1f7a_0, v2009(0x20)
    0x2052: MSTORE v2051, v204e
    0x2053: v2053(0xffffffffffffffff) = CONST 
    0x205c: v205c = AND v2053(0xffffffffffffffff), v2008
    0x205e: MSTORE v1f7a_0, v205c
    0x2061: v2061(0x1) = CONST 
    0x2063: v2063(0xa0) = CONST 
    0x2065: v2065(0x2) = CONST 
    0x2067: v2067(0x10000000000000000000000000000000000000000) = EXP v2065(0x2), v2063(0xa0)
    0x2068: v2068(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2067(0x10000000000000000000000000000000000000000), v2061(0x1)
    0x206a: v206a = AND v2013, v2068(0xffffffffffffffffffffffffffffffffffffffff)
    0x206b: v206b = ISZERO v206a
    0x206c: v206c = ISZERO v206b
    0x206d: v206d(0x65a9b) = CONST 
    0x2070: JUMPI v206d(0x65a9b), v206c

    Begin block 0x2071
    prev=[0x2005], succ=[]
    =================================
    0x2071: v2071(0x0) = CONST 
    0x2074: REVERT v2071(0x0), v2071(0x0)

    Begin block 0x65a9b
    prev=[0x2005], succ=[]
    =================================
    0x65aa1: RETURNPRIVATE v1f70arg1, v2013

}

function 0x2075(v2075arg0, v2075arg1) private {
    Begin block 0x2075
    prev=[], succ=[0x2088, 0x208c]
    =================================
    0x2076: v2076(0x1) = CONST 
    0x2078: v2078 = SLOAD v2076(0x1)
    0x2079: v2079(0x1) = CONST 
    0x207b: v207b(0xa0) = CONST 
    0x207d: v207d(0x2) = CONST 
    0x207f: v207f(0x10000000000000000000000000000000000000000) = EXP v207d(0x2), v207b(0xa0)
    0x2080: v2080(0xffffffffffffffffffffffffffffffffffffffff) = SUB v207f(0x10000000000000000000000000000000000000000), v2079(0x1)
    0x2081: v2081 = AND v2080(0xffffffffffffffffffffffffffffffffffffffff), v2078
    0x2082: v2082 = CALLER 
    0x2083: v2083 = EQ v2082, v2081
    0x2084: v2084(0x208c) = CONST 
    0x2087: JUMPI v2084(0x208c), v2083

    Begin block 0x2088
    prev=[0x2075], succ=[]
    =================================
    0x2088: v2088(0x0) = CONST 
    0x208b: REVERT v2088(0x0), v2088(0x0)

    Begin block 0x208c
    prev=[0x2075], succ=[0x20af, 0x65ac1]
    =================================
    0x208d: v208d(0x1) = CONST 
    0x208f: v208f(0xa0) = CONST 
    0x2091: v2091(0x2) = CONST 
    0x2093: v2093(0x10000000000000000000000000000000000000000) = EXP v2091(0x2), v208f(0xa0)
    0x2094: v2094(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2093(0x10000000000000000000000000000000000000000), v208d(0x1)
    0x2096: v2096 = AND v2075arg0, v2094(0xffffffffffffffffffffffffffffffffffffffff)
    0x2097: v2097(0x0) = CONST 
    0x209b: MSTORE v2097(0x0), v2096
    0x209c: v209c(0x2) = CONST 
    0x209e: v209e(0x20) = CONST 
    0x20a0: MSTORE v209e(0x20), v209c(0x2)
    0x20a1: v20a1(0x40) = CONST 
    0x20a4: v20a4 = SHA3 v2097(0x0), v20a1(0x40)
    0x20a5: v20a5 = SLOAD v20a4
    0x20a6: v20a6(0xff) = CONST 
    0x20a8: v20a8 = AND v20a6(0xff), v20a5
    0x20a9: v20a9 = ISZERO v20a8
    0x20aa: v20aa = ISZERO v20a9
    0x20ab: v20ab(0x65ac1) = CONST 
    0x20ae: JUMPI v20ab(0x65ac1), v20aa

    Begin block 0x20af
    prev=[0x208c], succ=[0xb5ba6]
    =================================
    0x20af: v20af(0x1) = CONST 
    0x20b1: v20b1(0xa0) = CONST 
    0x20b3: v20b3(0x2) = CONST 
    0x20b5: v20b5(0x10000000000000000000000000000000000000000) = EXP v20b3(0x2), v20b1(0xa0)
    0x20b6: v20b6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v20b5(0x10000000000000000000000000000000000000000), v20af(0x1)
    0x20b8: v20b8 = AND v2075arg0, v20b6(0xffffffffffffffffffffffffffffffffffffffff)
    0x20b9: v20b9(0x0) = CONST 
    0x20bd: MSTORE v20b9(0x0), v20b8
    0x20be: v20be(0x2) = CONST 
    0x20c0: v20c0(0x20) = CONST 
    0x20c2: MSTORE v20c0(0x20), v20be(0x2)
    0x20c3: v20c3(0x40) = CONST 
    0x20c6: v20c6 = SHA3 v20b9(0x0), v20c3(0x40)
    0x20c8: v20c8 = SLOAD v20c6
    0x20c9: v20c9(0xff) = CONST 
    0x20cb: v20cb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v20c9(0xff)
    0x20cc: v20cc = AND v20cb(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v20c8
    0x20cd: v20cd(0x1) = CONST 
    0x20d1: v20d1 = OR v20cd(0x1), v20cc
    0x20d4: SSTORE v20c6, v20d1
    0x20d6: v20d6 = SLOAD v20cd(0x1)
    0x20d7: v20d7(0xffff) = CONST 
    0x20da: v20da(0x10000000000000000000000000000000000000000) = CONST 
    0x20f2: v20f2 = DIV v20d6, v20da(0x10000000000000000000000000000000000000000)
    0x20f4: v20f4 = AND v20d7(0xffff), v20f2
    0x20f6: v20f6 = ADD v20cd(0x1), v20f4
    0x20f9: v20f9 = AND v20d7(0xffff), v20f6
    0x20fa: v20fa = MUL v20f9, v20da(0x10000000000000000000000000000000000000000)
    0x20fb: v20fb(0xffff0000000000000000000000000000000000000000) = CONST 
    0x2112: v2112(0xffffffffffffffffffff0000ffffffffffffffffffffffffffffffffffffffff) = NOT v20fb(0xffff0000000000000000000000000000000000000000)
    0x2115: v2115 = AND v20d6, v2112(0xffffffffffffffffffff0000ffffffffffffffffffffffffffffffffffffffff)
    0x2116: v2116 = OR v2115, v20fa
    0x2118: SSTORE v20cd(0x1), v2116
    0x1491c: v1491c(0xb5ba6) = CONST 
    0x1493c: JUMP v1491c(0xb5ba6)

    Begin block 0xb5ba6
    prev=[0x20af], succ=[]
    =================================
    0xb5ba8: RETURNPRIVATE v2075arg1

    Begin block 0x65ac1
    prev=[0x208c], succ=[]
    =================================
    0x65ac3: RETURNPRIVATE v2075arg1

}

function 0x21ef(v21efarg0, v21efarg1) private {
    Begin block 0x21ef
    prev=[], succ=[0x2203, 0x221c]
    =================================
    0x21f0: v21f0(0x1) = CONST 
    0x21f2: v21f2 = SLOAD v21f0(0x1)
    0x21f3: v21f3(0x1) = CONST 
    0x21f5: v21f5(0xa0) = CONST 
    0x21f7: v21f7(0x2) = CONST 
    0x21f9: v21f9(0x10000000000000000000000000000000000000000) = EXP v21f7(0x2), v21f5(0xa0)
    0x21fa: v21fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v21f9(0x10000000000000000000000000000000000000000), v21f3(0x1)
    0x21fb: v21fb = AND v21fa(0xffffffffffffffffffffffffffffffffffffffff), v21f2
    0x21fc: v21fc = CALLER 
    0x21fd: v21fd = EQ v21fc, v21fb
    0x21ff: v21ff(0x221c) = CONST 
    0x2202: JUMPI v21ff(0x221c), v21fd

    Begin block 0x2203
    prev=[0x21ef], succ=[0x221c]
    =================================
    0x2204: v2204 = CALLER 
    0x2205: v2205(0x0) = CONST 
    0x2209: MSTORE v2205(0x0), v2204
    0x220a: v220a(0x2) = CONST 
    0x220c: v220c(0x20) = CONST 
    0x220e: MSTORE v220c(0x20), v220a(0x2)
    0x220f: v220f(0x40) = CONST 
    0x2212: v2212 = SHA3 v2205(0x0), v220f(0x40)
    0x2213: v2213 = SLOAD v2212
    0x2214: v2214(0xff) = CONST 
    0x2216: v2216 = AND v2214(0xff), v2213
    0x2217: v2217 = ISZERO v2216
    0x2218: v2218 = ISZERO v2217
    0x2219: v2219(0x1) = CONST 
    0x221b: v221b = EQ v2219(0x1), v2218
    0x1531c: v1531c(0x221c) = CONST 
    0x1533c: JUMP v1531c(0x221c)

    Begin block 0x221c
    prev=[0x21ef, 0x2203], succ=[0x2223, 0x2227]
    =================================
    0x221c_0x0: v221c_0 = PHI v21fd, v221b
    0x221d: v221d = ISZERO v221c_0
    0x221e: v221e = ISZERO v221d
    0x221f: v221f(0x2227) = CONST 
    0x2222: JUMPI v221f(0x2227), v221e

    Begin block 0x2223
    prev=[0x221c], succ=[]
    =================================
    0x2223: v2223(0x0) = CONST 
    0x2226: REVERT v2223(0x0), v2223(0x0)

    Begin block 0x2227
    prev=[0x221c], succ=[0x65ae3]
    =================================
    0x2228: v2228(0x65ae3) = CONST 
    0x222c: v222c(0x3b4b) = CONST 
    0x222f: CALLPRIVATE v222c(0x3b4b), v21efarg0, v2228(0x65ae3)

    Begin block 0x65ae3
    prev=[0x2227], succ=[]
    =================================
    0x65ae5: RETURNPRIVATE v21efarg1

}

function 0x226d(v226darg0, v226darg1) private {
    Begin block 0x226d
    prev=[], succ=[0x2281, 0x229a]
    =================================
    0x226e: v226e(0x1) = CONST 
    0x2270: v2270 = SLOAD v226e(0x1)
    0x2271: v2271(0x1) = CONST 
    0x2273: v2273(0xa0) = CONST 
    0x2275: v2275(0x2) = CONST 
    0x2277: v2277(0x10000000000000000000000000000000000000000) = EXP v2275(0x2), v2273(0xa0)
    0x2278: v2278(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2277(0x10000000000000000000000000000000000000000), v2271(0x1)
    0x2279: v2279 = AND v2278(0xffffffffffffffffffffffffffffffffffffffff), v2270
    0x227a: v227a = CALLER 
    0x227b: v227b = EQ v227a, v2279
    0x227d: v227d(0x229a) = CONST 
    0x2280: JUMPI v227d(0x229a), v227b

    Begin block 0x2281
    prev=[0x226d], succ=[0x229a]
    =================================
    0x2282: v2282 = CALLER 
    0x2283: v2283(0x0) = CONST 
    0x2287: MSTORE v2283(0x0), v2282
    0x2288: v2288(0x2) = CONST 
    0x228a: v228a(0x20) = CONST 
    0x228c: MSTORE v228a(0x20), v2288(0x2)
    0x228d: v228d(0x40) = CONST 
    0x2290: v2290 = SHA3 v2283(0x0), v228d(0x40)
    0x2291: v2291 = SLOAD v2290
    0x2292: v2292(0xff) = CONST 
    0x2294: v2294 = AND v2292(0xff), v2291
    0x2295: v2295 = ISZERO v2294
    0x2296: v2296 = ISZERO v2295
    0x2297: v2297(0x1) = CONST 
    0x2299: v2299 = EQ v2297(0x1), v2296
    0x1671c: v1671c(0x229a) = CONST 
    0x1673c: JUMP v1671c(0x229a)

    Begin block 0x229a
    prev=[0x226d, 0x2281], succ=[0x22a1, 0x22a5]
    =================================
    0x229a_0x0: v229a_0 = PHI v227b, v2299
    0x229b: v229b = ISZERO v229a_0
    0x229c: v229c = ISZERO v229b
    0x229d: v229d(0x22a5) = CONST 
    0x22a0: JUMPI v229d(0x22a5), v229c

    Begin block 0x22a1
    prev=[0x229a], succ=[]
    =================================
    0x22a1: v22a1(0x0) = CONST 
    0x22a4: REVERT v22a1(0x0), v22a1(0x0)

    Begin block 0x22a5
    prev=[0x229a], succ=[0x65b05]
    =================================
    0x22a6: v22a6(0x65b05) = CONST 
    0x22aa: v22aa(0xffffffffffffffff) = CONST 
    0x22b3: v22b3 = AND v22aa(0xffffffffffffffff), v226darg0
    0x22b4: v22b4(0x3b93) = CONST 
    0x22b7: CALLPRIVATE v22b4(0x3b93), v22b3, v22a6(0x65b05)

    Begin block 0x65b05
    prev=[0x22a5], succ=[]
    =================================
    0x65b07: RETURNPRIVATE v226darg1

}

function 0x22b8(v22b8arg0, v22b8arg1, v22b8arg2) private {
    Begin block 0x22b8
    prev=[], succ=[0x22c3]
    =================================
    0x22b9: v22b9(0x0) = CONST 
    0x22bc: v22bc(0x22c3) = CONST 
    0x22bf: v22bf(0x3ee1) = CONST 
    0x22c2: v22c2_0 = CALLPRIVATE v22bf(0x3ee1), v22bc(0x22c3)

    Begin block 0x22c3
    prev=[0x22b8], succ=[0x2337, 0x233b]
    =================================
    0x22c4: v22c4(0x0) = CONST 
    0x22c7: v22c7(0x3) = CONST 
    0x22c9: v22c9(0x1) = CONST 
    0x22cc: v22cc = SLOAD v22c7(0x3)
    0x22ce: v22ce(0x100) = CONST 
    0x22d1: v22d1(0x100) = EXP v22ce(0x100), v22c9(0x1)
    0x22d3: v22d3 = DIV v22cc, v22d1(0x100)
    0x22d4: v22d4(0x1) = CONST 
    0x22d6: v22d6(0xa0) = CONST 
    0x22d8: v22d8(0x2) = CONST 
    0x22da: v22da(0x10000000000000000000000000000000000000000) = EXP v22d8(0x2), v22d6(0xa0)
    0x22db: v22db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v22da(0x10000000000000000000000000000000000000000), v22d4(0x1)
    0x22dc: v22dc = AND v22db(0xffffffffffffffffffffffffffffffffffffffff), v22d3
    0x22e0: v22e0(0x1) = CONST 
    0x22e2: v22e2(0xa0) = CONST 
    0x22e4: v22e4(0x2) = CONST 
    0x22e6: v22e6(0x10000000000000000000000000000000000000000) = EXP v22e4(0x2), v22e2(0xa0)
    0x22e7: v22e7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v22e6(0x10000000000000000000000000000000000000000), v22e0(0x1)
    0x22e8: v22e8 = AND v22e7(0xffffffffffffffffffffffffffffffffffffffff), v22dc
    0x22e9: v22e9(0x7202460) = CONST 
    0x22ef: v22ef(0x40) = CONST 
    0x22f1: v22f1 = MLOAD v22ef(0x40)
    0x22f3: v22f3(0xffffffff) = CONST 
    0x22f8: v22f8(0x7202460) = AND v22f3(0xffffffff), v22e9(0x7202460)
    0x22f9: v22f9(0xe0) = CONST 
    0x22fb: v22fb(0x2) = CONST 
    0x22fd: v22fd(0x100000000000000000000000000000000000000000000000000000000) = EXP v22fb(0x2), v22f9(0xe0)
    0x22fe: v22fe(0x720246000000000000000000000000000000000000000000000000000000000) = MUL v22fd(0x100000000000000000000000000000000000000000000000000000000), v22f8(0x7202460)
    0x2300: MSTORE v22f1, v22fe(0x720246000000000000000000000000000000000000000000000000000000000)
    0x2301: v2301(0x4) = CONST 
    0x2303: v2303 = ADD v2301(0x4), v22f1
    0x2306: v2306(0xffffffffffffffff) = CONST 
    0x230f: v230f = AND v2306(0xffffffffffffffff), v22b8arg0
    0x2310: v2310(0xffffffffffffffff) = CONST 
    0x2319: v2319 = AND v2310(0xffffffffffffffff), v230f
    0x231b: MSTORE v2303, v2319
    0x231c: v231c(0x20) = CONST 
    0x231e: v231e = ADD v231c(0x20), v2303
    0x2322: v2322(0xe0) = CONST 
    0x2324: v2324(0x40) = CONST 
    0x2326: v2326 = MLOAD v2324(0x40)
    0x2329: v2329 = SUB v231e, v2326
    0x232b: v232b(0x0) = CONST 
    0x232f: v232f = EXTCODESIZE v22e8
    0x2330: v2330 = ISZERO v232f
    0x2332: v2332 = ISZERO v2330
    0x2333: v2333(0x233b) = CONST 
    0x2336: JUMPI v2333(0x233b), v2332

    Begin block 0x2337
    prev=[0x22c3], succ=[]
    =================================
    0x2337: v2337(0x0) = CONST 
    0x233a: REVERT v2337(0x0), v2337(0x0)

    Begin block 0x233b
    prev=[0x22c3], succ=[0x2346, 0x234f]
    =================================
    0x233d: v233d = GAS 
    0x233e: v233e = CALL v233d, v22e8, v232b(0x0), v2326, v2329, v2326, v2322(0xe0)
    0x233f: v233f = ISZERO v233e
    0x2341: v2341 = ISZERO v233f
    0x2342: v2342(0x234f) = CONST 
    0x2345: JUMPI v2342(0x234f), v2341

    Begin block 0x2346
    prev=[0x233b], succ=[]
    =================================
    0x2346: v2346 = RETURNDATASIZE 
    0x2347: v2347(0x0) = CONST 
    0x234a: RETURNDATACOPY v2347(0x0), v2347(0x0), v2346
    0x234b: v234b = RETURNDATASIZE 
    0x234c: v234c(0x0) = CONST 
    0x234e: REVERT v234c(0x0), v234b

    Begin block 0x234f
    prev=[0x233b], succ=[0x2361, 0x2365]
    =================================
    0x2354: v2354(0x40) = CONST 
    0x2356: v2356 = MLOAD v2354(0x40)
    0x2357: v2357 = RETURNDATASIZE 
    0x2358: v2358(0xe0) = CONST 
    0x235b: v235b = LT v2357, v2358(0xe0)
    0x235c: v235c = ISZERO v235b
    0x235d: v235d(0x2365) = CONST 
    0x2360: JUMPI v235d(0x2365), v235c

    Begin block 0x2361
    prev=[0x234f], succ=[]
    =================================
    0x2361: v2361(0x0) = CONST 
    0x2364: REVERT v2361(0x0), v2361(0x0)

    Begin block 0x2365
    prev=[0x234f], succ=[0x23dd, 0x23e5]
    =================================
    0x2368: v2368 = MLOAD v2356
    0x2369: v2369(0x20) = CONST 
    0x236d: v236d = ADD v2356, v2369(0x20)
    0x236e: v236e = MLOAD v236d
    0x236f: v236f(0x40) = CONST 
    0x2373: v2373 = ADD v2356, v236f(0x40)
    0x2374: v2374 = MLOAD v2373
    0x2375: v2375(0x60) = CONST 
    0x2378: v2378 = ADD v2356, v2375(0x60)
    0x2379: v2379 = MLOAD v2378
    0x237a: v237a(0x80) = CONST 
    0x237e: v237e = ADD v2356, v237a(0x80)
    0x237f: v237f = MLOAD v237e
    0x2380: v2380(0xa0) = CONST 
    0x2384: v2384 = ADD v2356, v2380(0xa0)
    0x2385: v2385 = MLOAD v2384
    0x2386: v2386(0xc0) = CONST 
    0x238a: v238a = ADD v2386(0xc0), v2356
    0x238b: v238b = MLOAD v238a
    0x238c: v238c(0xe0) = CONST 
    0x238f: v238f = ADD v22c2_0, v238c(0xe0)
    0x2390: MSTORE v238f, v238b
    0x2391: v2391(0xffffffff) = CONST 
    0x2398: v2398 = AND v2391(0xffffffff), v2385
    0x239b: v239b = ADD v22c2_0, v2386(0xc0)
    0x239f: MSTORE v239b, v2398
    0x23a2: v23a2 = AND v2391(0xffffffff), v237f
    0x23a5: v23a5 = ADD v22c2_0, v2380(0xa0)
    0x23a6: MSTORE v23a5, v23a2
    0x23a9: v23a9 = AND v2391(0xffffffff), v2379
    0x23ac: v23ac = ADD v22c2_0, v237a(0x80)
    0x23ad: MSTORE v23ac, v23a9
    0x23ae: v23ae(0x1) = CONST 
    0x23b0: v23b0(0xa0) = CONST 
    0x23b2: v23b2(0x2) = CONST 
    0x23b4: v23b4(0x10000000000000000000000000000000000000000) = EXP v23b2(0x2), v23b0(0xa0)
    0x23b5: v23b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23b4(0x10000000000000000000000000000000000000000), v23ae(0x1)
    0x23b6: v23b6 = AND v23b5(0xffffffffffffffffffffffffffffffffffffffff), v2374
    0x23b9: v23b9 = ADD v22c2_0, v236f(0x40)
    0x23ba: MSTORE v23b9, v23b6
    0x23be: v23be = AND v236e, v2391(0xffffffff)
    0x23c1: v23c1 = ADD v22c2_0, v2369(0x20)
    0x23c5: MSTORE v23c1, v23be
    0x23c6: v23c6(0xffffffffffffffff) = CONST 
    0x23d1: v23d1 = AND v23c6(0xffffffffffffffff), v2368
    0x23d4: MSTORE v22c2_0, v23d1
    0x23d7: v23d7 = AND v22b8arg0, v23c6(0xffffffffffffffff)
    0x23d8: v23d8 = EQ v23d7, v23d1
    0x23d9: v23d9(0x23e5) = CONST 
    0x23dc: JUMPI v23d9(0x23e5), v23d8

    Begin block 0x23dd
    prev=[0x2365], succ=[0x65b27]
    =================================
    0x23dd: v23dd(0x0) = CONST 
    0x23e1: v23e1(0x65b27) = CONST 
    0x23e4: JUMP v23e1(0x65b27)

    Begin block 0x65b27
    prev=[0x23dd], succ=[]
    =================================
    0x65b30: RETURNPRIVATE v22b8arg2, v23dd(0x0)

    Begin block 0x23e5
    prev=[0x2365], succ=[0x2405, 0x240d]
    =================================
    0x23e7: v23e7(0x1) = CONST 
    0x23e9: v23e9(0xa0) = CONST 
    0x23eb: v23eb(0x2) = CONST 
    0x23ed: v23ed(0x10000000000000000000000000000000000000000) = EXP v23eb(0x2), v23e9(0xa0)
    0x23ee: v23ee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23ed(0x10000000000000000000000000000000000000000), v23e7(0x1)
    0x23ef: v23ef = AND v23ee(0xffffffffffffffffffffffffffffffffffffffff), v22b8arg1
    0x23f1: v23f1(0x40) = CONST 
    0x23f3: v23f3 = ADD v23f1(0x40), v22c2_0
    0x23f4: v23f4 = MLOAD v23f3
    0x23f5: v23f5(0x1) = CONST 
    0x23f7: v23f7(0xa0) = CONST 
    0x23f9: v23f9(0x2) = CONST 
    0x23fb: v23fb(0x10000000000000000000000000000000000000000) = EXP v23f9(0x2), v23f7(0xa0)
    0x23fc: v23fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v23fb(0x10000000000000000000000000000000000000000), v23f5(0x1)
    0x23fd: v23fd = AND v23fc(0xffffffffffffffffffffffffffffffffffffffff), v23f4
    0x23fe: v23fe = EQ v23fd, v23ef
    0x23ff: v23ff = ISZERO v23fe
    0x2400: v2400 = ISZERO v23ff
    0x2401: v2401(0x240d) = CONST 
    0x2404: JUMPI v2401(0x240d), v2400

    Begin block 0x2405
    prev=[0x23e5], succ=[0x65b50]
    =================================
    0x2405: v2405(0x0) = CONST 
    0x2409: v2409(0x65b50) = CONST 
    0x240c: JUMP v2409(0x65b50)

    Begin block 0x65b50
    prev=[0x2405], succ=[]
    =================================
    0x65b59: RETURNPRIVATE v22b8arg2, v2405(0x0)

    Begin block 0x240d
    prev=[0x23e5], succ=[0x2474, 0x2478]
    =================================
    0x2410: v2410(0x4) = CONST 
    0x2413: v2413 = SLOAD v2410(0x4)
    0x2414: v2414(0x5) = CONST 
    0x2416: v2416 = SLOAD v2414(0x5)
    0x2418: v2418 = MLOAD v22c2_0
    0x2419: v2419(0x40) = CONST 
    0x241c: v241c = MLOAD v2419(0x40)
    0x241d: v241d(0xe0) = CONST 
    0x241f: v241f(0x2) = CONST 
    0x2421: v2421(0x100000000000000000000000000000000000000000000000000000000) = EXP v241f(0x2), v241d(0xe0)
    0x2422: v2422(0x35f097f3) = CONST 
    0x2427: v2427(0x35f097f300000000000000000000000000000000000000000000000000000000) = MUL v2422(0x35f097f3), v2421(0x100000000000000000000000000000000000000000000000000000000)
    0x2429: MSTORE v241c, v2427(0x35f097f300000000000000000000000000000000000000000000000000000000)
    0x242a: v242a(0xffffffffffffffff) = CONST 
    0x2435: v2435 = AND v2418, v242a(0xffffffffffffffff)
    0x2438: v2438 = ADD v241c, v2410(0x4)
    0x243c: MSTORE v2438, v2435
    0x243e: v243e = MLOAD v2419(0x40)
    0x243f: v243f(0x1) = CONST 
    0x2441: v2441(0xa0) = CONST 
    0x2443: v2443(0x2) = CONST 
    0x2445: v2445(0x10000000000000000000000000000000000000000) = EXP v2443(0x2), v2441(0xa0)
    0x2446: v2446(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2445(0x10000000000000000000000000000000000000000), v243f(0x1)
    0x2449: v2449 = AND v2446(0xffffffffffffffffffffffffffffffffffffffff), v2413
    0x244e: v244e = AND v2446(0xffffffffffffffffffffffffffffffffffffffff), v2416
    0x2452: v2452(0x35f097f3) = CONST 
    0x2458: v2458(0x24) = CONST 
    0x245c: v245c = ADD v241c, v2458(0x24)
    0x245e: v245e(0x20) = CONST 
    0x2465: v2465 = SUB v241c, v243e
    0x2466: v2466 = ADD v2465, v2458(0x24)
    0x2468: v2468(0x0) = CONST 
    0x246c: v246c = EXTCODESIZE v2449
    0x246d: v246d = ISZERO v246c
    0x246f: v246f = ISZERO v246d
    0x2470: v2470(0x2478) = CONST 
    0x2473: JUMPI v2470(0x2478), v246f

    Begin block 0x2474
    prev=[0x240d], succ=[]
    =================================
    0x2474: v2474(0x0) = CONST 
    0x2477: REVERT v2474(0x0), v2474(0x0)

    Begin block 0x2478
    prev=[0x240d], succ=[0x2483, 0x248c]
    =================================
    0x247a: v247a = GAS 
    0x247b: v247b = CALL v247a, v2449, v2468(0x0), v243e, v2466, v243e, v245e(0x20)
    0x247c: v247c = ISZERO v247b
    0x247e: v247e = ISZERO v247c
    0x247f: v247f(0x248c) = CONST 
    0x2482: JUMPI v247f(0x248c), v247e

    Begin block 0x2483
    prev=[0x2478], succ=[]
    =================================
    0x2483: v2483 = RETURNDATASIZE 
    0x2484: v2484(0x0) = CONST 
    0x2487: RETURNDATACOPY v2484(0x0), v2484(0x0), v2483
    0x2488: v2488 = RETURNDATASIZE 
    0x2489: v2489(0x0) = CONST 
    0x248b: REVERT v2489(0x0), v2488

    Begin block 0x248c
    prev=[0x2478], succ=[0x249e, 0x24a2]
    =================================
    0x2491: v2491(0x40) = CONST 
    0x2493: v2493 = MLOAD v2491(0x40)
    0x2494: v2494 = RETURNDATASIZE 
    0x2495: v2495(0x20) = CONST 
    0x2498: v2498 = LT v2494, v2495(0x20)
    0x2499: v2499 = ISZERO v2498
    0x249a: v249a(0x24a2) = CONST 
    0x249d: JUMPI v249a(0x24a2), v2499

    Begin block 0x249e
    prev=[0x248c], succ=[]
    =================================
    0x249e: v249e(0x0) = CONST 
    0x24a1: REVERT v249e(0x0), v249e(0x0)

    Begin block 0x24a2
    prev=[0x248c], succ=[0x24ac, 0x65b79]
    =================================
    0x24a4: v24a4 = MLOAD v2493
    0x24a5: v24a5 = ISZERO v24a4
    0x24a7: v24a7 = ISZERO v24a5
    0x24a8: v24a8(0x65b79) = CONST 
    0x24ab: JUMPI v24a8(0x65b79), v24a7

    Begin block 0x24ac
    prev=[0x24a2], succ=[0x24ff, 0x2503]
    =================================
    0x24ae: v24ae = MLOAD v22c2_0
    0x24af: v24af(0x40) = CONST 
    0x24b2: v24b2 = MLOAD v24af(0x40)
    0x24b3: v24b3(0xe2) = CONST 
    0x24b5: v24b5(0x2) = CONST 
    0x24b7: v24b7(0x400000000000000000000000000000000000000000000000000000000) = EXP v24b5(0x2), v24b3(0xe2)
    0x24b8: v24b8(0x2a11e9c7) = CONST 
    0x24bd: v24bd(0xa847a71c00000000000000000000000000000000000000000000000000000000) = MUL v24b8(0x2a11e9c7), v24b7(0x400000000000000000000000000000000000000000000000000000000)
    0x24bf: MSTORE v24b2, v24bd(0xa847a71c00000000000000000000000000000000000000000000000000000000)
    0x24c0: v24c0(0xffffffffffffffff) = CONST 
    0x24cb: v24cb = AND v24ae, v24c0(0xffffffffffffffff)
    0x24cc: v24cc(0x4) = CONST 
    0x24cf: v24cf = ADD v24b2, v24cc(0x4)
    0x24d0: MSTORE v24cf, v24cb
    0x24d1: v24d1 = MLOAD v24af(0x40)
    0x24d2: v24d2(0x1) = CONST 
    0x24d4: v24d4(0xa0) = CONST 
    0x24d6: v24d6(0x2) = CONST 
    0x24d8: v24d8(0x10000000000000000000000000000000000000000) = EXP v24d6(0x2), v24d4(0xa0)
    0x24d9: v24d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v24d8(0x10000000000000000000000000000000000000000), v24d2(0x1)
    0x24db: v24db = AND v244e, v24d9(0xffffffffffffffffffffffffffffffffffffffff)
    0x24dd: v24dd(0xa847a71c) = CONST 
    0x24e3: v24e3(0x24) = CONST 
    0x24e7: v24e7 = ADD v24b2, v24e3(0x24)
    0x24e9: v24e9(0x20) = CONST 
    0x24f0: v24f0 = SUB v24b2, v24d1
    0x24f1: v24f1 = ADD v24f0, v24e3(0x24)
    0x24f3: v24f3(0x0) = CONST 
    0x24f7: v24f7 = EXTCODESIZE v24db
    0x24f8: v24f8 = ISZERO v24f7
    0x24fa: v24fa = ISZERO v24f8
    0x24fb: v24fb(0x2503) = CONST 
    0x24fe: JUMPI v24fb(0x2503), v24fa

    Begin block 0x24ff
    prev=[0x24ac], succ=[]
    =================================
    0x24ff: v24ff(0x0) = CONST 
    0x2502: REVERT v24ff(0x0), v24ff(0x0)

    Begin block 0x2503
    prev=[0x24ac], succ=[0x250e, 0x2517]
    =================================
    0x2505: v2505 = GAS 
    0x2506: v2506 = CALL v2505, v24db, v24f3(0x0), v24d1, v24f1, v24d1, v24e9(0x20)
    0x2507: v2507 = ISZERO v2506
    0x2509: v2509 = ISZERO v2507
    0x250a: v250a(0x2517) = CONST 
    0x250d: JUMPI v250a(0x2517), v2509

    Begin block 0x250e
    prev=[0x2503], succ=[]
    =================================
    0x250e: v250e = RETURNDATASIZE 
    0x250f: v250f(0x0) = CONST 
    0x2512: RETURNDATACOPY v250f(0x0), v250f(0x0), v250e
    0x2513: v2513 = RETURNDATASIZE 
    0x2514: v2514(0x0) = CONST 
    0x2516: REVERT v2514(0x0), v2513

    Begin block 0x2517
    prev=[0x2503], succ=[0x2529, 0x252d]
    =================================
    0x251c: v251c(0x40) = CONST 
    0x251e: v251e = MLOAD v251c(0x40)
    0x251f: v251f = RETURNDATASIZE 
    0x2520: v2520(0x20) = CONST 
    0x2523: v2523 = LT v251f, v2520(0x20)
    0x2524: v2524 = ISZERO v2523
    0x2525: v2525(0x252d) = CONST 
    0x2528: JUMPI v2525(0x252d), v2524

    Begin block 0x2529
    prev=[0x2517], succ=[]
    =================================
    0x2529: v2529(0x0) = CONST 
    0x252c: REVERT v2529(0x0), v2529(0x0)

    Begin block 0x252d
    prev=[0x2517], succ=[0xb5bc8]
    =================================
    0x252f: v252f = MLOAD v251e
    0x2530: v2530 = ISZERO v252f
    0x1711c: v1711c(0xb5bc8) = CONST 
    0x1713c: JUMP v1711c(0xb5bc8)

    Begin block 0xb5bc8
    prev=[0x252d], succ=[0xcb2e2]
    =================================
    0xcb1b3: vcb1b3(0xcb2e2) = CONST 
    0xcb1d3: JUMP vcb1b3(0xcb2e2)

    Begin block 0xcb2e2
    prev=[0xb5bc8], succ=[]
    =================================
    0xcb2eb: RETURNPRIVATE v22b8arg2, v2530

    Begin block 0x65b79
    prev=[0x24a2], succ=[0xcb2b9]
    =================================
    0x7b164: v7b164(0xcb2b9) = CONST 
    0x7b184: JUMP v7b164(0xcb2b9)

    Begin block 0xcb2b9
    prev=[0x65b79], succ=[]
    =================================
    0xcb2c2: RETURNPRIVATE v22b8arg2, v24a5

}

function 0x253e(v253earg0, v253earg1, v253earg2, v253earg3) private {
    Begin block 0x253e
    prev=[], succ=[0x2548]
    =================================
    0x253f: v253f(0x0) = CONST 
    0x2541: v2541(0x2548) = CONST 
    0x2544: v2544(0x3ee1) = CONST 
    0x2547: v2547_0 = CALLPRIVATE v2544(0x3ee1), v2541(0x2548)

    Begin block 0x2548
    prev=[0x253e], succ=[0x2554, 0x2558]
    =================================
    0x2549: v2549(0x3) = CONST 
    0x254b: v254b = SLOAD v2549(0x3)
    0x254c: v254c(0xff) = CONST 
    0x254e: v254e = AND v254c(0xff), v254b
    0x254f: v254f = ISZERO v254e
    0x2550: v2550(0x2558) = CONST 
    0x2553: JUMPI v2550(0x2558), v254f

    Begin block 0x2554
    prev=[0x2548], succ=[]
    =================================
    0x2554: v2554(0x0) = CONST 
    0x2557: REVERT v2554(0x0), v2554(0x0)

    Begin block 0x2558
    prev=[0x2548], succ=[0x25b4, 0x25b8]
    =================================
    0x2559: v2559(0x3) = CONST 
    0x255b: v255b = SLOAD v2559(0x3)
    0x255c: v255c(0x40) = CONST 
    0x255f: v255f = MLOAD v255c(0x40)
    0x2560: v2560(0xe5) = CONST 
    0x2562: v2562(0x2) = CONST 
    0x2564: v2564(0x2000000000000000000000000000000000000000000000000000000000) = EXP v2562(0x2), v2560(0xe5)
    0x2565: v2565(0x390123) = CONST 
    0x2569: v2569(0x720246000000000000000000000000000000000000000000000000000000000) = MUL v2565(0x390123), v2564(0x2000000000000000000000000000000000000000000000000000000000)
    0x256b: MSTORE v255f, v2569(0x720246000000000000000000000000000000000000000000000000000000000)
    0x256c: v256c(0xffffffffffffffff) = CONST 
    0x2576: v2576 = AND v253earg2, v256c(0xffffffffffffffff)
    0x2577: v2577(0x4) = CONST 
    0x257a: v257a = ADD v255f, v2577(0x4)
    0x257b: MSTORE v257a, v2576
    0x257d: v257d = MLOAD v255c(0x40)
    0x257e: v257e(0x100) = CONST 
    0x2583: v2583 = DIV v255b, v257e(0x100)
    0x2584: v2584(0x1) = CONST 
    0x2586: v2586(0xa0) = CONST 
    0x2588: v2588(0x2) = CONST 
    0x258a: v258a(0x10000000000000000000000000000000000000000) = EXP v2588(0x2), v2586(0xa0)
    0x258b: v258b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v258a(0x10000000000000000000000000000000000000000), v2584(0x1)
    0x258c: v258c = AND v258b(0xffffffffffffffffffffffffffffffffffffffff), v2583
    0x2591: v2591(0x7202460) = CONST 
    0x2597: v2597(0x24) = CONST 
    0x259b: v259b = ADD v255f, v2597(0x24)
    0x259d: v259d(0xe0) = CONST 
    0x25a5: v25a5 = SUB v255f, v257d
    0x25a6: v25a6 = ADD v25a5, v2597(0x24)
    0x25a8: v25a8(0x0) = CONST 
    0x25ac: v25ac = EXTCODESIZE v258c
    0x25ad: v25ad = ISZERO v25ac
    0x25af: v25af = ISZERO v25ad
    0x25b0: v25b0(0x25b8) = CONST 
    0x25b3: JUMPI v25b0(0x25b8), v25af

    Begin block 0x25b4
    prev=[0x2558], succ=[]
    =================================
    0x25b4: v25b4(0x0) = CONST 
    0x25b7: REVERT v25b4(0x0), v25b4(0x0)

    Begin block 0x25b8
    prev=[0x2558], succ=[0x25c3, 0x25cc]
    =================================
    0x25ba: v25ba = GAS 
    0x25bb: v25bb = CALL v25ba, v258c, v25a8(0x0), v257d, v25a6, v257d, v259d(0xe0)
    0x25bc: v25bc = ISZERO v25bb
    0x25be: v25be = ISZERO v25bc
    0x25bf: v25bf(0x25cc) = CONST 
    0x25c2: JUMPI v25bf(0x25cc), v25be

    Begin block 0x25c3
    prev=[0x25b8], succ=[]
    =================================
    0x25c3: v25c3 = RETURNDATASIZE 
    0x25c4: v25c4(0x0) = CONST 
    0x25c7: RETURNDATACOPY v25c4(0x0), v25c4(0x0), v25c3
    0x25c8: v25c8 = RETURNDATASIZE 
    0x25c9: v25c9(0x0) = CONST 
    0x25cb: REVERT v25c9(0x0), v25c8

    Begin block 0x25cc
    prev=[0x25b8], succ=[0x25de, 0x25e2]
    =================================
    0x25d1: v25d1(0x40) = CONST 
    0x25d3: v25d3 = MLOAD v25d1(0x40)
    0x25d4: v25d4 = RETURNDATASIZE 
    0x25d5: v25d5(0xe0) = CONST 
    0x25d8: v25d8 = LT v25d4, v25d5(0xe0)
    0x25d9: v25d9 = ISZERO v25d8
    0x25da: v25da(0x25e2) = CONST 
    0x25dd: JUMPI v25da(0x25e2), v25d9

    Begin block 0x25de
    prev=[0x25cc], succ=[]
    =================================
    0x25de: v25de(0x0) = CONST 
    0x25e1: REVERT v25de(0x0), v25de(0x0)

    Begin block 0x25e2
    prev=[0x25cc], succ=[0x265c, 0x266e]
    =================================
    0x25e5: v25e5 = MLOAD v25d3
    0x25e6: v25e6(0x20) = CONST 
    0x25ea: v25ea = ADD v25d3, v25e6(0x20)
    0x25eb: v25eb = MLOAD v25ea
    0x25ec: v25ec(0x40) = CONST 
    0x25f0: v25f0 = ADD v25d3, v25ec(0x40)
    0x25f1: v25f1 = MLOAD v25f0
    0x25f2: v25f2(0x60) = CONST 
    0x25f5: v25f5 = ADD v25d3, v25f2(0x60)
    0x25f6: v25f6 = MLOAD v25f5
    0x25f7: v25f7(0x80) = CONST 
    0x25fb: v25fb = ADD v25d3, v25f7(0x80)
    0x25fc: v25fc = MLOAD v25fb
    0x25fd: v25fd(0xa0) = CONST 
    0x2601: v2601 = ADD v25d3, v25fd(0xa0)
    0x2602: v2602 = MLOAD v2601
    0x2603: v2603(0xc0) = CONST 
    0x2607: v2607 = ADD v2603(0xc0), v25d3
    0x2608: v2608 = MLOAD v2607
    0x2609: v2609(0xe0) = CONST 
    0x260c: v260c = ADD v2547_0, v2609(0xe0)
    0x260d: MSTORE v260c, v2608
    0x260e: v260e(0xffffffff) = CONST 
    0x2615: v2615 = AND v260e(0xffffffff), v2602
    0x2618: v2618 = ADD v2547_0, v2603(0xc0)
    0x261c: MSTORE v2618, v2615
    0x261f: v261f = AND v260e(0xffffffff), v25fc
    0x2622: v2622 = ADD v2547_0, v25fd(0xa0)
    0x2623: MSTORE v2622, v261f
    0x2626: v2626 = AND v260e(0xffffffff), v25f6
    0x2629: v2629 = ADD v2547_0, v25f7(0x80)
    0x262a: MSTORE v2629, v2626
    0x262b: v262b(0x1) = CONST 
    0x262d: v262d(0xa0) = CONST 
    0x262f: v262f(0x2) = CONST 
    0x2631: v2631(0x10000000000000000000000000000000000000000) = EXP v262f(0x2), v262d(0xa0)
    0x2632: v2632(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2631(0x10000000000000000000000000000000000000000), v262b(0x1)
    0x2633: v2633 = AND v2632(0xffffffffffffffffffffffffffffffffffffffff), v25f1
    0x2636: v2636 = ADD v2547_0, v25ec(0x40)
    0x2637: MSTORE v2636, v2633
    0x263b: v263b = AND v25eb, v260e(0xffffffff)
    0x263e: v263e = ADD v2547_0, v25e6(0x20)
    0x2642: MSTORE v263e, v263b
    0x2643: v2643(0xffffffffffffffff) = CONST 
    0x264e: v264e = AND v2643(0xffffffffffffffff), v25e5
    0x2651: MSTORE v2547_0, v264e
    0x2654: v2654 = AND v253earg2, v2643(0xffffffffffffffff)
    0x2655: v2655 = EQ v2654, v264e
    0x2656: v2656 = ISZERO v2655
    0x2658: v2658(0x266e) = CONST 
    0x265b: JUMPI v2658(0x266e), v2656

    Begin block 0x265c
    prev=[0x25e2], succ=[0x266e]
    =================================
    0x265d: v265d(0x40) = CONST 
    0x2660: v2660 = ADD v2547_0, v265d(0x40)
    0x2661: v2661 = MLOAD v2660
    0x2662: v2662(0x1) = CONST 
    0x2664: v2664(0xa0) = CONST 
    0x2666: v2666(0x2) = CONST 
    0x2668: v2668(0x10000000000000000000000000000000000000000) = EXP v2666(0x2), v2664(0xa0)
    0x2669: v2669(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2668(0x10000000000000000000000000000000000000000), v2662(0x1)
    0x266a: v266a = AND v2669(0xffffffffffffffffffffffffffffffffffffffff), v2661
    0x266b: v266b = CALLER 
    0x266c: v266c = EQ v266b, v266a
    0x266d: v266d = ISZERO v266c
    0x1851c: v1851c(0x266e) = CONST 
    0x1853c: JUMP v1851c(0x266e)

    Begin block 0x266e
    prev=[0x25e2, 0x265c], succ=[0x2674, 0x2678]
    =================================
    0x266e_0x0: v266e_0 = PHI v2656, v266d
    0x266f: v266f = ISZERO v266e_0
    0x2670: v2670(0x2678) = CONST 
    0x2673: JUMPI v2670(0x2678), v266f

    Begin block 0x2674
    prev=[0x266e], succ=[]
    =================================
    0x2674: v2674(0x0) = CONST 
    0x2677: REVERT v2674(0x0), v2674(0x0)

    Begin block 0x2678
    prev=[0x266e], succ=[0x2735, 0x2739]
    =================================
    0x2679: v2679(0x80) = CONST 
    0x267c: v267c = ADD v2547_0, v2679(0x80)
    0x267d: v267d = MLOAD v267c
    0x267e: v267e(0xa0) = CONST 
    0x2682: v2682 = ADD v2547_0, v267e(0xa0)
    0x2683: v2683 = MLOAD v2682
    0x2684: v2684(0xc0) = CONST 
    0x2687: v2687 = ADD v2547_0, v2684(0xc0)
    0x2688: v2688 = MLOAD v2687
    0x2689: v2689(0x40) = CONST 
    0x268b: v268b = MLOAD v2689(0x40)
    0x268c: v268c(0x32666a3100000000000000000000000000000000000000000000000000000000) = CONST 
    0x26ae: MSTORE v268b, v268c(0x32666a3100000000000000000000000000000000000000000000000000000000)
    0x26af: v26af(0xffffffffffffffff) = CONST 
    0x26b9: v26b9 = AND v253earg2, v26af(0xffffffffffffffff)
    0x26ba: v26ba(0x4) = CONST 
    0x26bd: v26bd = ADD v268b, v26ba(0x4)
    0x26c0: MSTORE v26bd, v26b9
    0x26c1: v26c1(0xffffffff) = CONST 
    0x26c8: v26c8 = AND v267d, v26c1(0xffffffff)
    0x26c9: v26c9(0x44) = CONST 
    0x26cc: v26cc = ADD v268b, v26c9(0x44)
    0x26cd: MSTORE v26cc, v26c8
    0x26d0: v26d0 = AND v2683, v26c1(0xffffffff)
    0x26d1: v26d1(0x64) = CONST 
    0x26d4: v26d4 = ADD v268b, v26d1(0x64)
    0x26d5: MSTORE v26d4, v26d0
    0x26d7: v26d7 = AND v2688, v26c1(0xffffffff)
    0x26d8: v26d8(0x84) = CONST 
    0x26db: v26db = ADD v268b, v26d8(0x84)
    0x26dc: MSTORE v26db, v26d7
    0x26dd: v26dd(0x24) = CONST 
    0x26e0: v26e0 = ADD v268b, v26dd(0x24)
    0x26e3: MSTORE v26e0, v267e(0xa0)
    0x26e4: v26e4(0xa4) = CONST 
    0x26e7: v26e7 = ADD v268b, v26e4(0xa4)
    0x26ea: MSTORE v26e7, v253earg0
    0x26eb: v26eb(0x1) = CONST 
    0x26ed: v26ed(0xa0) = CONST 
    0x26ef: v26ef(0x2) = CONST 
    0x26f1: v26f1(0x10000000000000000000000000000000000000000) = EXP v26ef(0x2), v26ed(0xa0)
    0x26f2: v26f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v26f1(0x10000000000000000000000000000000000000000), v26eb(0x1)
    0x26f4: v26f4 = AND v258c, v26f2(0xffffffffffffffffffffffffffffffffffffffff)
    0x26f6: v26f6(0x32666a31) = CONST 
    0x2709: v2709(0xc4) = CONST 
    0x270b: v270b = ADD v2709(0xc4), v268b
    0x2711: CALLDATACOPY v270b, v253earg1, v253earg0
    0x2713: v2713 = ADD v270b, v253earg0
    0x2720: v2720(0x0) = CONST 
    0x2722: v2722(0x40) = CONST 
    0x2724: v2724 = MLOAD v2722(0x40)
    0x2727: v2727 = SUB v2713, v2724
    0x2729: v2729(0x0) = CONST 
    0x272d: v272d = EXTCODESIZE v26f4
    0x272e: v272e = ISZERO v272d
    0x2730: v2730 = ISZERO v272e
    0x2731: v2731(0x2739) = CONST 
    0x2734: JUMPI v2731(0x2739), v2730

    Begin block 0x2735
    prev=[0x2678], succ=[]
    =================================
    0x2735: v2735(0x0) = CONST 
    0x2738: REVERT v2735(0x0), v2735(0x0)

    Begin block 0x2739
    prev=[0x2678], succ=[0x2744, 0x274d]
    =================================
    0x273b: v273b = GAS 
    0x273c: v273c = CALL v273b, v26f4, v2729(0x0), v2724, v2727, v2724, v2720(0x0)
    0x273d: v273d = ISZERO v273c
    0x273f: v273f = ISZERO v273d
    0x2740: v2740(0x274d) = CONST 
    0x2743: JUMPI v2740(0x274d), v273f

    Begin block 0x2744
    prev=[0x2739], succ=[]
    =================================
    0x2744: v2744 = RETURNDATASIZE 
    0x2745: v2745(0x0) = CONST 
    0x2748: RETURNDATACOPY v2745(0x0), v2745(0x0), v2744
    0x2749: v2749 = RETURNDATASIZE 
    0x274a: v274a(0x0) = CONST 
    0x274c: REVERT v274a(0x0), v2749

    Begin block 0x274d
    prev=[0x2739], succ=[]
    =================================
    0x2757: RETURNPRIVATE v253earg3

}

function fallback()() public {
    Begin block 0x279
    prev=[], succ=[]
    =================================
    0x27a: v27a(0x0) = CONST 
    0x27d: REVERT v27a(0x0), v27a(0x0)

}

function supportsInterface(bytes4)() public {
    Begin block 0x27e
    prev=[], succ=[0x286, 0x28a]
    =================================
    0x27f: v27f = CALLVALUE 
    0x281: v281 = ISZERO v27f
    0x282: v282(0x28a) = CONST 
    0x285: JUMPI v282(0x28a), v281

    Begin block 0x286
    prev=[0x27e], succ=[]
    =================================
    0x286: v286(0x0) = CONST 
    0x289: REVERT v286(0x0), v286(0x0)

    Begin block 0x28a
    prev=[0x27e], succ=[0xb04]
    =================================
    0x28c: v28c(0x4d698) = CONST 
    0x28f: v28f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ac: v2ac(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v28f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x2ad: v2ad(0x4) = CONST 
    0x2af: v2af = CALLDATALOAD v2ad(0x4)
    0x2b0: v2b0 = AND v2af, v2ac(0xffffffff00000000000000000000000000000000000000000000000000000000)
    0x2b1: v2b1(0xb04) = CONST 
    0x2b4: JUMP v2b1(0xb04)

    Begin block 0xb04
    prev=[0x28a], succ=[0x4d698]
    =================================
    0xb05: vb05(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb22: vb22(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT vb05(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0xb23: vb23 = AND vb22(0xffffffff00000000000000000000000000000000000000000000000000000000), v2b0
    0xb24: vb24(0x0) = CONST 
    0xb28: MSTORE vb24(0x0), vb23
    0xb29: vb29(0x20) = CONST 
    0xb2d: MSTORE vb29(0x20), vb24(0x0)
    0xb2e: vb2e(0x40) = CONST 
    0xb31: vb31 = SHA3 vb24(0x0), vb2e(0x40)
    0xb32: vb32 = SLOAD vb31
    0xb33: vb33(0xff) = CONST 
    0xb35: vb35 = AND vb33(0xff), vb32
    0xb37: JUMP v28c(0x4d698)

    Begin block 0x4d698
    prev=[0xb04], succ=[]
    =================================
    0x4d699: v4d699(0x40) = CONST 
    0x4d69c: v4d69c = MLOAD v4d699(0x40)
    0x4d69e: v4d69e = ISZERO vb35
    0x4d69f: v4d69f = ISZERO v4d69e
    0x4d6a1: MSTORE v4d69c, v4d69f
    0x4d6a2: v4d6a2 = MLOAD v4d699(0x40)
    0x4d6a6: v4d6a6 = SUB v4d69c, v4d6a2
    0x4d6a7: v4d6a7(0x20) = CONST 
    0x4d6a9: v4d6a9 = ADD v4d6a7(0x20), v4d6a6
    0x4d6ab: RETURN v4d6a2, v4d6a9

}

function 0x2866(v2866arg0) private {
    Begin block 0x2866
    prev=[], succ=[0x28ac, 0x7b1a4]
    =================================
    0x2867: v2867(0x9) = CONST 
    0x286a: v286a = SLOAD v2867(0x9)
    0x286b: v286b(0x40) = CONST 
    0x286e: v286e = MLOAD v286b(0x40)
    0x286f: v286f(0x20) = CONST 
    0x2871: v2871(0x1f) = CONST 
    0x2873: v2873(0x2) = CONST 
    0x2875: v2875(0x0) = CONST 
    0x2877: v2877(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v2875(0x0)
    0x2878: v2878(0x100) = CONST 
    0x287b: v287b(0x1) = CONST 
    0x287e: v287e = AND v286a, v287b(0x1)
    0x287f: v287f = ISZERO v287e
    0x2880: v2880 = MUL v287f, v2878(0x100)
    0x2881: v2881 = ADD v2880, v2877(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x2884: v2884 = AND v286a, v2881
    0x2888: v2888 = DIV v2884, v2873(0x2)
    0x288b: v288b = ADD v2888, v2871(0x1f)
    0x288e: v288e = DIV v288b, v286f(0x20)
    0x2890: v2890 = MUL v286f(0x20), v288e
    0x2892: v2892 = ADD v286e, v2890
    0x2894: v2894 = ADD v286f(0x20), v2892
    0x2897: MSTORE v286b(0x40), v2894
    0x289a: MSTORE v286e, v2888
    0x289b: v289b(0x60) = CONST 
    0x28a3: v28a3 = ADD v286e, v286f(0x20)
    0x28a7: v28a7 = ISZERO v2888
    0x28a8: v28a8(0x7b1a4) = CONST 
    0x28ab: JUMPI v28a8(0x7b1a4), v28a7

    Begin block 0x28ac
    prev=[0x2866], succ=[0x28b4, 0xe5f0x2866]
    =================================
    0x28ad: v28ad(0x1f) = CONST 
    0x28af: v28af = LT v28ad(0x1f), v2888
    0x28b0: v28b0(0xe5f) = CONST 
    0x28b3: JUMPI v28b0(0xe5f), v28af

    Begin block 0x28b4
    prev=[0x28ac], succ=[0x7b1cd]
    =================================
    0x28b4: v28b4(0x100) = CONST 
    0x28b9: v28b9 = SLOAD v2867(0x9)
    0x28ba: v28ba = DIV v28b9, v28b4(0x100)
    0x28bb: v28bb = MUL v28ba, v28b4(0x100)
    0x28bd: MSTORE v28a3, v28bb
    0x28bf: v28bf(0x20) = CONST 
    0x28c1: v28c1 = ADD v28bf(0x20), v28a3
    0x28c3: v28c3(0x7b1cd) = CONST 
    0x28c6: JUMP v28c3(0x7b1cd)

    Begin block 0x7b1cd
    prev=[0x28b4], succ=[]
    =================================
    0x7b1d6: RETURNPRIVATE v2866arg0, v286e

    Begin block 0xe5f0x2866
    prev=[0x28ac], succ=[0xe6d0x2866]
    =================================
    0xe610x2866: v2866e61 = ADD v28a3, v2888
    0xe640x2866: v2866e64(0x0) = CONST 
    0xe660x2866: MSTORE v2866e64(0x0), v2867(0x9)
    0xe670x2866: v2866e67(0x20) = CONST 
    0xe690x2866: v2866e69(0x0) = CONST 
    0xe6b0x2866: v2866e6b = SHA3 v2866e69(0x0), v2866e67(0x20)
    0xa91c0x2866: v2866a91c(0xe6d) = CONST 
    0xa93c0x2866: JUMP v2866a91c(0xe6d)

    Begin block 0xe6d0x2866
    prev=[0xe6d0x2866, 0xe5f0x2866], succ=[0xe6d0x2866, 0xe810x2866]
    =================================
    0xe6d0x2866_0x0: ve6d2866_0 = PHI v28a3, v2866e79
    0xe6d0x2866_0x1: ve6d2866_1 = PHI v2866e75, v2866e6b
    0xe6f0x2866: v2866e6f = SLOAD ve6d2866_1
    0xe710x2866: MSTORE ve6d2866_0, v2866e6f
    0xe730x2866: v2866e73(0x1) = CONST 
    0xe750x2866: v2866e75 = ADD v2866e73(0x1), ve6d2866_1
    0xe770x2866: v2866e77(0x20) = CONST 
    0xe790x2866: v2866e79 = ADD v2866e77(0x20), ve6d2866_0
    0xe7c0x2866: v2866e7c = GT v2866e61, v2866e79
    0xe7d0x2866: v2866e7d(0xe6d) = CONST 
    0xe800x2866: JUMPI v2866e7d(0xe6d), v2866e7c

    Begin block 0xe810x2866
    prev=[0xe6d0x2866], succ=[0xb5b340x2866]
    =================================
    0xe830x2866: v2866e83 = SUB v2866e79, v2866e61
    0xe840x2866: v2866e84(0x1f) = CONST 
    0xe860x2866: v2866e86 = AND v2866e84(0x1f), v2866e83
    0xe880x2866: v2866e88 = ADD v2866e61, v2866e86
    0xb31c0x2866: v2866b31c(0xb5b34) = CONST 
    0xb33c0x2866: JUMP v2866b31c(0xb5b34)

    Begin block 0xb5b340x2866
    prev=[0xe810x2866], succ=[]
    =================================
    0xb5b3d0x2866: RETURNPRIVATE v2866arg0, v286e

    Begin block 0x7b1a4
    prev=[0x2866], succ=[]
    =================================
    0x7b1ad: RETURNPRIVATE v2866arg0, v286e

}

function 0x294a(v294aarg0, v294aarg1, v294aarg2) private {
    Begin block 0x294a
    prev=[], succ=[0x2954]
    =================================
    0x294b: v294b(0x0) = CONST 
    0x294d: v294d(0x2954) = CONST 
    0x2950: v2950(0x3ee1) = CONST 
    0x2953: v2953_0 = CALLPRIVATE v2950(0x3ee1), v294d(0x2954)

    Begin block 0x2954
    prev=[0x294a], succ=[0x29b0, 0x29b4]
    =================================
    0x2955: v2955(0x3) = CONST 
    0x2957: v2957 = SLOAD v2955(0x3)
    0x2958: v2958(0x40) = CONST 
    0x295b: v295b = MLOAD v2958(0x40)
    0x295c: v295c(0xe5) = CONST 
    0x295e: v295e(0x2) = CONST 
    0x2960: v2960(0x2000000000000000000000000000000000000000000000000000000000) = EXP v295e(0x2), v295c(0xe5)
    0x2961: v2961(0x390123) = CONST 
    0x2965: v2965(0x720246000000000000000000000000000000000000000000000000000000000) = MUL v2961(0x390123), v2960(0x2000000000000000000000000000000000000000000000000000000000)
    0x2967: MSTORE v295b, v2965(0x720246000000000000000000000000000000000000000000000000000000000)
    0x2968: v2968(0xffffffffffffffff) = CONST 
    0x2972: v2972 = AND v294aarg0, v2968(0xffffffffffffffff)
    0x2973: v2973(0x4) = CONST 
    0x2976: v2976 = ADD v295b, v2973(0x4)
    0x2977: MSTORE v2976, v2972
    0x2979: v2979 = MLOAD v2958(0x40)
    0x297a: v297a(0x100) = CONST 
    0x297f: v297f = DIV v2957, v297a(0x100)
    0x2980: v2980(0x1) = CONST 
    0x2982: v2982(0xa0) = CONST 
    0x2984: v2984(0x2) = CONST 
    0x2986: v2986(0x10000000000000000000000000000000000000000) = EXP v2984(0x2), v2982(0xa0)
    0x2987: v2987(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2986(0x10000000000000000000000000000000000000000), v2980(0x1)
    0x2988: v2988 = AND v2987(0xffffffffffffffffffffffffffffffffffffffff), v297f
    0x298d: v298d(0x7202460) = CONST 
    0x2993: v2993(0x24) = CONST 
    0x2997: v2997 = ADD v295b, v2993(0x24)
    0x2999: v2999(0xe0) = CONST 
    0x29a1: v29a1 = SUB v295b, v2979
    0x29a2: v29a2 = ADD v29a1, v2993(0x24)
    0x29a4: v29a4(0x0) = CONST 
    0x29a8: v29a8 = EXTCODESIZE v2988
    0x29a9: v29a9 = ISZERO v29a8
    0x29ab: v29ab = ISZERO v29a9
    0x29ac: v29ac(0x29b4) = CONST 
    0x29af: JUMPI v29ac(0x29b4), v29ab

    Begin block 0x29b0
    prev=[0x2954], succ=[]
    =================================
    0x29b0: v29b0(0x0) = CONST 
    0x29b3: REVERT v29b0(0x0), v29b0(0x0)

    Begin block 0x29b4
    prev=[0x2954], succ=[0x29bf, 0x29c8]
    =================================
    0x29b6: v29b6 = GAS 
    0x29b7: v29b7 = CALL v29b6, v2988, v29a4(0x0), v2979, v29a2, v2979, v2999(0xe0)
    0x29b8: v29b8 = ISZERO v29b7
    0x29ba: v29ba = ISZERO v29b8
    0x29bb: v29bb(0x29c8) = CONST 
    0x29be: JUMPI v29bb(0x29c8), v29ba

    Begin block 0x29bf
    prev=[0x29b4], succ=[]
    =================================
    0x29bf: v29bf = RETURNDATASIZE 
    0x29c0: v29c0(0x0) = CONST 
    0x29c3: RETURNDATACOPY v29c0(0x0), v29c0(0x0), v29bf
    0x29c4: v29c4 = RETURNDATASIZE 
    0x29c5: v29c5(0x0) = CONST 
    0x29c7: REVERT v29c5(0x0), v29c4

    Begin block 0x29c8
    prev=[0x29b4], succ=[0x29da, 0x29de]
    =================================
    0x29cd: v29cd(0x40) = CONST 
    0x29cf: v29cf = MLOAD v29cd(0x40)
    0x29d0: v29d0 = RETURNDATASIZE 
    0x29d1: v29d1(0xe0) = CONST 
    0x29d4: v29d4 = LT v29d0, v29d1(0xe0)
    0x29d5: v29d5 = ISZERO v29d4
    0x29d6: v29d6(0x29de) = CONST 
    0x29d9: JUMPI v29d6(0x29de), v29d5

    Begin block 0x29da
    prev=[0x29c8], succ=[]
    =================================
    0x29da: v29da(0x0) = CONST 
    0x29dd: REVERT v29da(0x0), v29da(0x0)

    Begin block 0x29de
    prev=[0x29c8], succ=[0x2a4e, 0x2a52]
    =================================
    0x29e1: v29e1 = MLOAD v29cf
    0x29e2: v29e2(0x20) = CONST 
    0x29e6: v29e6 = ADD v29cf, v29e2(0x20)
    0x29e7: v29e7 = MLOAD v29e6
    0x29e8: v29e8(0x40) = CONST 
    0x29ec: v29ec = ADD v29cf, v29e8(0x40)
    0x29ed: v29ed = MLOAD v29ec
    0x29ee: v29ee(0x60) = CONST 
    0x29f1: v29f1 = ADD v29cf, v29ee(0x60)
    0x29f2: v29f2 = MLOAD v29f1
    0x29f3: v29f3(0x80) = CONST 
    0x29f7: v29f7 = ADD v29cf, v29f3(0x80)
    0x29f8: v29f8 = MLOAD v29f7
    0x29f9: v29f9(0xa0) = CONST 
    0x29fd: v29fd = ADD v29cf, v29f9(0xa0)
    0x29fe: v29fe = MLOAD v29fd
    0x29ff: v29ff(0xc0) = CONST 
    0x2a03: v2a03 = ADD v29ff(0xc0), v29cf
    0x2a04: v2a04 = MLOAD v2a03
    0x2a05: v2a05(0xe0) = CONST 
    0x2a08: v2a08 = ADD v2953_0, v2a05(0xe0)
    0x2a09: MSTORE v2a08, v2a04
    0x2a0a: v2a0a(0xffffffff) = CONST 
    0x2a11: v2a11 = AND v2a0a(0xffffffff), v29fe
    0x2a14: v2a14 = ADD v2953_0, v29ff(0xc0)
    0x2a18: MSTORE v2a14, v2a11
    0x2a1b: v2a1b = AND v2a0a(0xffffffff), v29f8
    0x2a1e: v2a1e = ADD v2953_0, v29f9(0xa0)
    0x2a1f: MSTORE v2a1e, v2a1b
    0x2a22: v2a22 = AND v2a0a(0xffffffff), v29f2
    0x2a25: v2a25 = ADD v2953_0, v29f3(0x80)
    0x2a26: MSTORE v2a25, v2a22
    0x2a27: v2a27(0x1) = CONST 
    0x2a29: v2a29(0xa0) = CONST 
    0x2a2b: v2a2b(0x2) = CONST 
    0x2a2d: v2a2d(0x10000000000000000000000000000000000000000) = EXP v2a2b(0x2), v2a29(0xa0)
    0x2a2e: v2a2e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a2d(0x10000000000000000000000000000000000000000), v2a27(0x1)
    0x2a2f: v2a2f = AND v2a2e(0xffffffffffffffffffffffffffffffffffffffff), v29ed
    0x2a32: v2a32 = ADD v2953_0, v29e8(0x40)
    0x2a35: MSTORE v2a32, v2a2f
    0x2a37: v2a37 = AND v2a0a(0xffffffff), v29e7
    0x2a3a: v2a3a = ADD v2953_0, v29e2(0x20)
    0x2a3b: MSTORE v2a3a, v2a37
    0x2a3c: v2a3c(0xffffffffffffffff) = CONST 
    0x2a45: v2a45 = AND v2a3c(0xffffffffffffffff), v29e1
    0x2a47: MSTORE v2953_0, v2a45
    0x2a48: v2a48 = ISZERO v2a2f
    0x2a49: v2a49 = ISZERO v2a48
    0x2a4a: v2a4a(0x2a52) = CONST 
    0x2a4d: JUMPI v2a4a(0x2a52), v2a49

    Begin block 0x2a4e
    prev=[0x29de], succ=[]
    =================================
    0x2a4e: v2a4e(0x0) = CONST 
    0x2a51: REVERT v2a4e(0x0), v2a4e(0x0)

    Begin block 0x2a52
    prev=[0x29de], succ=[0x2a60]
    =================================
    0x2a53: v2a53(0x2a60) = CONST 
    0x2a58: v2a58(0x40) = CONST 
    0x2a5a: v2a5a = ADD v2a58(0x40), v2953_0
    0x2a5b: v2a5b = MLOAD v2a5a
    0x2a5c: v2a5c(0x356c) = CONST 
    0x2a5f: CALLPRIVATE v2a5c(0x356c), v2a5b, v294aarg0, v2a53(0x2a60)

    Begin block 0x2a60
    prev=[0x2a52], succ=[0x2a75, 0x2a79]
    =================================
    0x2a61: v2a61(0x40) = CONST 
    0x2a64: v2a64 = ADD v2953_0, v2a61(0x40)
    0x2a65: v2a65 = MLOAD v2a64
    0x2a66: v2a66(0x1) = CONST 
    0x2a68: v2a68(0xa0) = CONST 
    0x2a6a: v2a6a(0x2) = CONST 
    0x2a6c: v2a6c(0x10000000000000000000000000000000000000000) = EXP v2a6a(0x2), v2a68(0xa0)
    0x2a6d: v2a6d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a6c(0x10000000000000000000000000000000000000000), v2a66(0x1)
    0x2a6e: v2a6e = AND v2a6d(0xffffffffffffffffffffffffffffffffffffffff), v2a65
    0x2a6f: v2a6f = CALLER 
    0x2a70: v2a70 = EQ v2a6f, v2a6e
    0x2a71: v2a71(0x2a79) = CONST 
    0x2a74: JUMPI v2a71(0x2a79), v2a70

    Begin block 0x2a75
    prev=[0x2a60], succ=[]
    =================================
    0x2a75: v2a75(0x0) = CONST 
    0x2a78: REVERT v2a75(0x0), v2a75(0x0)

    Begin block 0x2a79
    prev=[0x2a60], succ=[0x2a8a, 0x2a8e]
    =================================
    0x2a7a: v2a7a(0x1) = CONST 
    0x2a7c: v2a7c(0xa0) = CONST 
    0x2a7e: v2a7e(0x2) = CONST 
    0x2a80: v2a80(0x10000000000000000000000000000000000000000) = EXP v2a7e(0x2), v2a7c(0xa0)
    0x2a81: v2a81(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a80(0x10000000000000000000000000000000000000000), v2a7a(0x1)
    0x2a83: v2a83 = AND v294aarg1, v2a81(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a84: v2a84 = ISZERO v2a83
    0x2a85: v2a85 = ISZERO v2a84
    0x2a86: v2a86(0x2a8e) = CONST 
    0x2a89: JUMPI v2a86(0x2a8e), v2a85

    Begin block 0x2a8a
    prev=[0x2a79], succ=[]
    =================================
    0x2a8a: v2a8a(0x0) = CONST 
    0x2a8d: REVERT v2a8a(0x0), v2a8a(0x0)

    Begin block 0x2a8e
    prev=[0x2a79], succ=[0x7b1f6]
    =================================
    0x2a8f: v2a8f(0x7b1f6) = CONST 
    0x2a93: v2a93(0x40) = CONST 
    0x2a95: v2a95 = ADD v2a93(0x40), v2953_0
    0x2a96: v2a96 = MLOAD v2a95
    0x2a99: v2a99(0x370e) = CONST 
    0x2a9c: CALLPRIVATE v2a99(0x370e), v294aarg0, v294aarg1, v2a96, v2a8f(0x7b1f6)

    Begin block 0x7b1f6
    prev=[0x2a8e], succ=[]
    =================================
    0x7b1fb: RETURNPRIVATE v294aarg2

}

function 0x2b06(v2b06arg0, v2b06arg1) private {
    Begin block 0x2b06
    prev=[], succ=[0x2b0e]
    =================================
    0x2b07: v2b07(0x0) = CONST 
    0x2b09: v2b09(0x1) = CONST 
    0x2b0b: v2b0b(0x64) = CONST 
    0x1991c: v1991c(0x2b0e) = CONST 
    0x1993c: JUMP v1991c(0x2b0e)

    Begin block 0x2b0e
    prev=[0x2b06, 0x2b5b], succ=[0x2b1d, 0x2b60]
    =================================
    0x2b0e_0x1: v2b0e_1 = PHI v2b0b(0x64), v2b25
    0x2b0e_0x2: v2b0e_2 = PHI v2b09(0x1), v2b58
    0x2b10: v2b10(0xff) = CONST 
    0x2b12: v2b12 = AND v2b10(0xff), v2b0e_1
    0x2b14: v2b14(0xff) = CONST 
    0x2b16: v2b16 = AND v2b14(0xff), v2b0e_2
    0x2b17: v2b17 = LT v2b16, v2b12
    0x2b18: v2b18 = ISZERO v2b17
    0x2b19: v2b19(0x2b60) = CONST 
    0x2b1c: JUMPI v2b19(0x2b60), v2b18

    Begin block 0x2b1d
    prev=[0x2b0e], succ=[0x2b4d, 0x2b54]
    =================================
    0x2b1d: v2b1d(0x2) = CONST 
    0x2b1d_0x1: v2b1d_1 = PHI v2b0b(0x64), v2b25
    0x2b1d_0x2: v2b1d_2 = PHI v2b09(0x1), v2b58
    0x2b1f: v2b1f(0xff) = CONST 
    0x2b23: v2b23 = ADD v2b1d_1, v2b1d_2
    0x2b24: v2b24 = AND v2b23, v2b1f(0xff)
    0x2b25: v2b25 = DIV v2b24, v2b1d(0x2)
    0x2b26: v2b26(0xff) = CONST 
    0x2b29: v2b29 = AND v2b25, v2b26(0xff)
    0x2b2a: v2b2a(0x0) = CONST 
    0x2b2e: MSTORE v2b2a(0x0), v2b29
    0x2b2f: v2b2f(0xc) = CONST 
    0x2b31: v2b31(0x20) = CONST 
    0x2b33: MSTORE v2b31(0x20), v2b2f(0xc)
    0x2b34: v2b34(0x40) = CONST 
    0x2b37: v2b37 = SHA3 v2b2a(0x0), v2b34(0x40)
    0x2b38: v2b38 = SLOAD v2b37
    0x2b3c: v2b3c(0xffffffff) = CONST 
    0x2b43: v2b43 = AND v2b3c(0xffffffff), v2b38
    0x2b46: v2b46 = AND v2b06arg0, v2b3c(0xffffffff)
    0x2b47: v2b47 = LT v2b46, v2b43
    0x2b48: v2b48 = ISZERO v2b47
    0x2b49: v2b49(0x2b54) = CONST 
    0x2b4c: JUMPI v2b49(0x2b54), v2b48

    Begin block 0x2b4d
    prev=[0x2b1d], succ=[0x2b5b]
    =================================
    0x2b50: v2b50(0x2b5b) = CONST 
    0x2b53: JUMP v2b50(0x2b5b)

    Begin block 0x2b5b
    prev=[0x2b4d, 0x2b54], succ=[0x2b0e]
    =================================
    0x2b5c: v2b5c(0x2b0e) = CONST 
    0x2b5f: JUMP v2b5c(0x2b0e)

    Begin block 0x2b54
    prev=[0x2b1d], succ=[0x2b5b]
    =================================
    0x2b56: v2b56(0x1) = CONST 
    0x2b58: v2b58 = ADD v2b56(0x1), v2b25
    0x1a31c: v1a31c(0x2b5b) = CONST 
    0x1a33c: JUMP v1a31c(0x2b5b)

    Begin block 0x2b60
    prev=[0x2b0e], succ=[]
    =================================
    0x2b60_0x2: v2b60_2 = PHI v2b09(0x1), v2b58
    0x2b68: RETURNPRIVATE v2b06arg1, v2b60_2

}

function 0x2b69(v2b69arg0, v2b69arg1) private {
    Begin block 0x2b69
    prev=[], succ=[0x2b7c, 0x2b80]
    =================================
    0x2b6a: v2b6a(0x1) = CONST 
    0x2b6c: v2b6c = SLOAD v2b6a(0x1)
    0x2b6d: v2b6d(0x1) = CONST 
    0x2b6f: v2b6f(0xa0) = CONST 
    0x2b71: v2b71(0x2) = CONST 
    0x2b73: v2b73(0x10000000000000000000000000000000000000000) = EXP v2b71(0x2), v2b6f(0xa0)
    0x2b74: v2b74(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2b73(0x10000000000000000000000000000000000000000), v2b6d(0x1)
    0x2b75: v2b75 = AND v2b74(0xffffffffffffffffffffffffffffffffffffffff), v2b6c
    0x2b76: v2b76 = CALLER 
    0x2b77: v2b77 = EQ v2b76, v2b75
    0x2b78: v2b78(0x2b80) = CONST 
    0x2b7b: JUMPI v2b78(0x2b80), v2b77

    Begin block 0x2b7c
    prev=[0x2b69], succ=[]
    =================================
    0x2b7c: v2b7c(0x0) = CONST 
    0x2b7f: REVERT v2b7c(0x0), v2b7c(0x0)

    Begin block 0x2b80
    prev=[0x2b69], succ=[0x2ba7, 0x7b21b]
    =================================
    0x2b81: v2b81(0x1) = CONST 
    0x2b83: v2b83(0xa0) = CONST 
    0x2b85: v2b85(0x2) = CONST 
    0x2b87: v2b87(0x10000000000000000000000000000000000000000) = EXP v2b85(0x2), v2b83(0xa0)
    0x2b88: v2b88(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2b87(0x10000000000000000000000000000000000000000), v2b81(0x1)
    0x2b8a: v2b8a = AND v2b69arg0, v2b88(0xffffffffffffffffffffffffffffffffffffffff)
    0x2b8b: v2b8b(0x0) = CONST 
    0x2b8f: MSTORE v2b8b(0x0), v2b8a
    0x2b90: v2b90(0x2) = CONST 
    0x2b92: v2b92(0x20) = CONST 
    0x2b94: MSTORE v2b92(0x20), v2b90(0x2)
    0x2b95: v2b95(0x40) = CONST 
    0x2b98: v2b98 = SHA3 v2b8b(0x0), v2b95(0x40)
    0x2b99: v2b99 = SLOAD v2b98
    0x2b9a: v2b9a(0xff) = CONST 
    0x2b9c: v2b9c = AND v2b9a(0xff), v2b99
    0x2b9d: v2b9d = ISZERO v2b9c
    0x2b9e: v2b9e = ISZERO v2b9d
    0x2b9f: v2b9f(0x1) = CONST 
    0x2ba1: v2ba1 = EQ v2b9f(0x1), v2b9e
    0x2ba2: v2ba2 = ISZERO v2ba1
    0x2ba3: v2ba3(0x7b21b) = CONST 
    0x2ba6: JUMPI v2ba3(0x7b21b), v2ba2

    Begin block 0x2ba7
    prev=[0x2b80], succ=[]
    =================================
    0x2ba7: v2ba7(0x1) = CONST 
    0x2ba9: v2ba9(0xa0) = CONST 
    0x2bab: v2bab(0x2) = CONST 
    0x2bad: v2bad(0x10000000000000000000000000000000000000000) = EXP v2bab(0x2), v2ba9(0xa0)
    0x2bae: v2bae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2bad(0x10000000000000000000000000000000000000000), v2ba7(0x1)
    0x2baf: v2baf = AND v2bae(0xffffffffffffffffffffffffffffffffffffffff), v2b69arg0
    0x2bb0: v2bb0(0x0) = CONST 
    0x2bb4: MSTORE v2bb0(0x0), v2baf
    0x2bb5: v2bb5(0x2) = CONST 
    0x2bb7: v2bb7(0x20) = CONST 
    0x2bb9: MSTORE v2bb7(0x20), v2bb5(0x2)
    0x2bba: v2bba(0x40) = CONST 
    0x2bbd: v2bbd = SHA3 v2bb0(0x0), v2bba(0x40)
    0x2bbf: v2bbf = SLOAD v2bbd
    0x2bc0: v2bc0(0xff) = CONST 
    0x2bc2: v2bc2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v2bc0(0xff)
    0x2bc3: v2bc3 = AND v2bc2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v2bbf
    0x2bc5: SSTORE v2bbd, v2bc3
    0x2bc6: v2bc6(0x1) = CONST 
    0x2bc9: v2bc9 = SLOAD v2bc6(0x1)
    0x2bca: v2bca(0xffff0000000000000000000000000000000000000000) = CONST 
    0x2be1: v2be1(0xffffffffffffffffffff0000ffffffffffffffffffffffffffffffffffffffff) = NOT v2bca(0xffff0000000000000000000000000000000000000000)
    0x2be3: v2be3 = AND v2bc9, v2be1(0xffffffffffffffffffff0000ffffffffffffffffffffffffffffffffffffffff)
    0x2be4: v2be4(0x10000000000000000000000000000000000000000) = CONST 
    0x2bfd: v2bfd = DIV v2bc9, v2be4(0x10000000000000000000000000000000000000000)
    0x2bfe: v2bfe(0xffff) = CONST 
    0x2c03: v2c03 = AND v2bfe(0xffff), v2bfd
    0x2c04: v2c04(0x0) = CONST 
    0x2c06: v2c06(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v2c04(0x0)
    0x2c07: v2c07 = ADD v2c06(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v2c03
    0x2c08: v2c08 = AND v2c07, v2bfe(0xffff)
    0x2c0b: v2c0b = MUL v2be4(0x10000000000000000000000000000000000000000), v2c08
    0x2c0c: v2c0c = OR v2c0b, v2be3
    0x2c0e: SSTORE v2bc6(0x1), v2c0c
    0x2c0f: RETURNPRIVATE v2b69arg1

    Begin block 0x7b21b
    prev=[0x2b80], succ=[]
    =================================
    0x7b21d: RETURNPRIVATE v2b69arg1

}

function 0x2c10(v2c10arg0, v2c10arg1, v2c10arg2, v2c10arg3, v2c10arg4, v2c10arg5) private {
    Begin block 0x2c10
    prev=[], succ=[0x7b23d]
    =================================
    0x2c11: v2c11(0x7b23d) = CONST 
    0x2c1b: v2c1b(0x1f) = CONST 
    0x2c1d: v2c1d = ADD v2c1b(0x1f), v2c10arg0
    0x2c1e: v2c1e(0x20) = CONST 
    0x2c22: v2c22 = DIV v2c1d, v2c1e(0x20)
    0x2c23: v2c23 = MUL v2c22, v2c1e(0x20)
    0x2c24: v2c24(0x20) = CONST 
    0x2c26: v2c26 = ADD v2c24(0x20), v2c23
    0x2c27: v2c27(0x40) = CONST 
    0x2c29: v2c29 = MLOAD v2c27(0x40)
    0x2c2c: v2c2c = ADD v2c29, v2c26
    0x2c2d: v2c2d(0x40) = CONST 
    0x2c2f: MSTORE v2c2d(0x40), v2c2c
    0x2c37: MSTORE v2c29, v2c10arg0
    0x2c38: v2c38(0x20) = CONST 
    0x2c3a: v2c3a = ADD v2c38(0x20), v2c29
    0x2c40: CALLDATACOPY v2c3a, v2c10arg1, v2c10arg0
    0x2c42: v2c42(0x3871) = CONST 
    0x2c4b: CALLPRIVATE v2c42(0x3871), v2c29, v2c10arg2, v2c10arg3, v2c10arg4, v2c11(0x7b23d)

    Begin block 0x7b23d
    prev=[0x2c10], succ=[]
    =================================
    0x7b243: RETURNPRIVATE v2c10arg5

}

function getMonsterCP(uint64)() public {
    Begin block 0x2c9
    prev=[], succ=[0x2d1, 0x2d5]
    =================================
    0x2ca: v2ca = CALLVALUE 
    0x2cc: v2cc = ISZERO v2ca
    0x2cd: v2cd(0x2d5) = CONST 
    0x2d0: JUMPI v2cd(0x2d5), v2cc

    Begin block 0x2d1
    prev=[0x2c9], succ=[]
    =================================
    0x2d1: v2d1(0x0) = CONST 
    0x2d4: REVERT v2d1(0x0), v2d1(0x0)

    Begin block 0x2d5
    prev=[0x2c9], succ=[0xb38]
    =================================
    0x2d7: v2d7(0x4d6cb) = CONST 
    0x2da: v2da(0xffffffffffffffff) = CONST 
    0x2e3: v2e3(0x4) = CONST 
    0x2e5: v2e5 = CALLDATALOAD v2e3(0x4)
    0x2e6: v2e6 = AND v2e5, v2da(0xffffffffffffffff)
    0x2e7: v2e7(0xb38) = CONST 
    0x2ea: JUMP v2e7(0xb38)

    Begin block 0xb38
    prev=[0x2d5], succ=[0xb43]
    =================================
    0xb39: vb39(0x0) = CONST 
    0xb3c: vb3c(0xb43) = CONST 
    0xb3f: vb3f(0x3ee1) = CONST 
    0xb42: vb42_0 = CALLPRIVATE vb3f(0x3ee1), vb3c(0xb43)

    Begin block 0xb43
    prev=[0xb38], succ=[0xb4b]
    =================================
    0xb44: vb44(0xb4b) = CONST 
    0xb47: vb47(0x3f24) = CONST 
    0xb4a: vb4a_0 = CALLPRIVATE vb47(0x3f24), vb44(0xb4b)

    Begin block 0xb4b
    prev=[0xb43], succ=[0xba8, 0xbac]
    =================================
    0xb4c: vb4c(0x3) = CONST 
    0xb4e: vb4e = SLOAD vb4c(0x3)
    0xb4f: vb4f(0x40) = CONST 
    0xb52: vb52 = MLOAD vb4f(0x40)
    0xb53: vb53(0xe5) = CONST 
    0xb55: vb55(0x2) = CONST 
    0xb57: vb57(0x2000000000000000000000000000000000000000000000000000000000) = EXP vb55(0x2), vb53(0xe5)
    0xb58: vb58(0x390123) = CONST 
    0xb5c: vb5c(0x720246000000000000000000000000000000000000000000000000000000000) = MUL vb58(0x390123), vb57(0x2000000000000000000000000000000000000000000000000000000000)
    0xb5e: MSTORE vb52, vb5c(0x720246000000000000000000000000000000000000000000000000000000000)
    0xb5f: vb5f(0xffffffffffffffff) = CONST 
    0xb69: vb69 = AND v2e6, vb5f(0xffffffffffffffff)
    0xb6a: vb6a(0x4) = CONST 
    0xb6d: vb6d = ADD vb52, vb6a(0x4)
    0xb6e: MSTORE vb6d, vb69
    0xb70: vb70 = MLOAD vb4f(0x40)
    0xb71: vb71(0x100) = CONST 
    0xb76: vb76 = DIV vb4e, vb71(0x100)
    0xb77: vb77(0x1) = CONST 
    0xb79: vb79(0xa0) = CONST 
    0xb7b: vb7b(0x2) = CONST 
    0xb7d: vb7d(0x10000000000000000000000000000000000000000) = EXP vb7b(0x2), vb79(0xa0)
    0xb7e: vb7e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb7d(0x10000000000000000000000000000000000000000), vb77(0x1)
    0xb7f: vb7f = AND vb7e(0xffffffffffffffffffffffffffffffffffffffff), vb76
    0xb82: vb82(0x0) = CONST 
    0xb87: vb87(0x7202460) = CONST 
    0xb8d: vb8d(0x24) = CONST 
    0xb91: vb91 = ADD vb52, vb8d(0x24)
    0xb93: vb93(0xe0) = CONST 
    0xb9a: vb9a = SUB vb52, vb70
    0xb9b: vb9b = ADD vb9a, vb8d(0x24)
    0xba0: vba0 = EXTCODESIZE vb7f
    0xba1: vba1 = ISZERO vba0
    0xba3: vba3 = ISZERO vba1
    0xba4: vba4(0xbac) = CONST 
    0xba7: JUMPI vba4(0xbac), vba3

    Begin block 0xba8
    prev=[0xb4b], succ=[]
    =================================
    0xba8: vba8(0x0) = CONST 
    0xbab: REVERT vba8(0x0), vba8(0x0)

    Begin block 0xbac
    prev=[0xb4b], succ=[0xbb7, 0xbc0]
    =================================
    0xbae: vbae = GAS 
    0xbaf: vbaf = CALL vbae, vb7f, vb82(0x0), vb70, vb9b, vb70, vb93(0xe0)
    0xbb0: vbb0 = ISZERO vbaf
    0xbb2: vbb2 = ISZERO vbb0
    0xbb3: vbb3(0xbc0) = CONST 
    0xbb6: JUMPI vbb3(0xbc0), vbb2

    Begin block 0xbb7
    prev=[0xbac], succ=[]
    =================================
    0xbb7: vbb7 = RETURNDATASIZE 
    0xbb8: vbb8(0x0) = CONST 
    0xbbb: RETURNDATACOPY vbb8(0x0), vbb8(0x0), vbb7
    0xbbc: vbbc = RETURNDATASIZE 
    0xbbd: vbbd(0x0) = CONST 
    0xbbf: REVERT vbbd(0x0), vbbc

    Begin block 0xbc0
    prev=[0xbac], succ=[0xbd2, 0xbd6]
    =================================
    0xbc5: vbc5(0x40) = CONST 
    0xbc7: vbc7 = MLOAD vbc5(0x40)
    0xbc8: vbc8 = RETURNDATASIZE 
    0xbc9: vbc9(0xe0) = CONST 
    0xbcc: vbcc = LT vbc8, vbc9(0xe0)
    0xbcd: vbcd = ISZERO vbcc
    0xbce: vbce(0xbd6) = CONST 
    0xbd1: JUMPI vbce(0xbd6), vbcd

    Begin block 0xbd2
    prev=[0xbc0], succ=[]
    =================================
    0xbd2: vbd2(0x0) = CONST 
    0xbd5: REVERT vbd2(0x0), vbd2(0x0)

    Begin block 0xbd6
    prev=[0xbc0], succ=[0xc51]
    =================================
    0xbd9: vbd9 = MLOAD vbc7
    0xbda: vbda(0x20) = CONST 
    0xbde: vbde = ADD vbc7, vbda(0x20)
    0xbdf: vbdf = MLOAD vbde
    0xbe0: vbe0(0x40) = CONST 
    0xbe4: vbe4 = ADD vbc7, vbe0(0x40)
    0xbe5: vbe5 = MLOAD vbe4
    0xbe6: vbe6(0x60) = CONST 
    0xbe9: vbe9 = ADD vbc7, vbe6(0x60)
    0xbea: vbea = MLOAD vbe9
    0xbeb: vbeb(0x80) = CONST 
    0xbef: vbef = ADD vbc7, vbeb(0x80)
    0xbf0: vbf0 = MLOAD vbef
    0xbf1: vbf1(0xa0) = CONST 
    0xbf5: vbf5 = ADD vbc7, vbf1(0xa0)
    0xbf6: vbf6 = MLOAD vbf5
    0xbf7: vbf7(0xc0) = CONST 
    0xbfb: vbfb = ADD vbf7(0xc0), vbc7
    0xbfc: vbfc = MLOAD vbfb
    0xbfd: vbfd(0xe0) = CONST 
    0xc00: vc00 = ADD vb42_0, vbfd(0xe0)
    0xc01: MSTORE vc00, vbfc
    0xc02: vc02(0xffffffff) = CONST 
    0xc09: vc09 = AND vc02(0xffffffff), vbf6
    0xc0c: vc0c = ADD vb42_0, vbf7(0xc0)
    0xc10: MSTORE vc0c, vc09
    0xc13: vc13 = AND vc02(0xffffffff), vbf0
    0xc16: vc16 = ADD vb42_0, vbf1(0xa0)
    0xc17: MSTORE vc16, vc13
    0xc1a: vc1a = AND vc02(0xffffffff), vbea
    0xc1d: vc1d = ADD vb42_0, vbeb(0x80)
    0xc20: MSTORE vc1d, vc1a
    0xc21: vc21(0x1) = CONST 
    0xc23: vc23(0xa0) = CONST 
    0xc25: vc25(0x2) = CONST 
    0xc27: vc27(0x10000000000000000000000000000000000000000) = EXP vc25(0x2), vc23(0xa0)
    0xc28: vc28(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc27(0x10000000000000000000000000000000000000000), vc21(0x1)
    0xc2b: vc2b = AND vbe5, vc28(0xffffffffffffffffffffffffffffffffffffffff)
    0xc2e: vc2e = ADD vb42_0, vbe0(0x40)
    0xc32: MSTORE vc2e, vc2b
    0xc34: vc34 = AND vc02(0xffffffff), vbdf
    0xc37: vc37 = ADD vb42_0, vbda(0x20)
    0xc38: MSTORE vc37, vc34
    0xc39: vc39(0xffffffffffffffff) = CONST 
    0xc42: vc42 = AND vc39(0xffffffffffffffff), vbd9
    0xc44: MSTORE vb42_0, vc42
    0xc45: vc45(0x0) = CONST 
    0xc49: vc49(0xc51) = CONST 
    0xc4d: vc4d(0x2b06) = CONST 
    0xc50: vc50_0 = CALLPRIVATE vc4d(0x2b06), vc1a, vc49(0xc51)

    Begin block 0xc51
    prev=[0xbd6], succ=[0xc5b]
    =================================
    0xc52: vc52(0xff) = CONST 
    0xc54: vc54 = AND vc52(0xff), vc50_0
    0xc57: vc57(0x0) = CONST 
    0x951c: v951c(0xc5b) = CONST 
    0x953c: JUMP v951c(0xc5b)

    Begin block 0xc5b
    prev=[0xc51, 0xd02], succ=[0xc65, 0xd0f]
    =================================
    0xc5b_0x0: vc5b_0 = PHI vc57(0x0), vd0a
    0xc5c: vc5c(0x6) = CONST 
    0xc5f: vc5f = LT vc5b_0, vc5c(0x6)
    0xc60: vc60 = ISZERO vc5f
    0xc61: vc61(0xd0f) = CONST 
    0xc64: JUMPI vc61(0xd0f), vc60

    Begin block 0xc65
    prev=[0xc5b], succ=[0xcc3, 0xcc7]
    =================================
    0xc65: vc65(0x40) = CONST 
    0xc65_0x0: vc65_0 = PHI vc57(0x0), vd0a
    0xc68: vc68 = MLOAD vc65(0x40)
    0xc69: vc69(0xe0) = CONST 
    0xc6b: vc6b(0x2) = CONST 
    0xc6d: vc6d(0x100000000000000000000000000000000000000000000000000000000) = EXP vc6b(0x2), vc69(0xe0)
    0xc6e: vc6e(0x62b21ad7) = CONST 
    0xc73: vc73(0x62b21ad700000000000000000000000000000000000000000000000000000000) = MUL vc6e(0x62b21ad7), vc6d(0x100000000000000000000000000000000000000000000000000000000)
    0xc75: MSTORE vc68, vc73(0x62b21ad700000000000000000000000000000000000000000000000000000000)
    0xc76: vc76(0x3) = CONST 
    0xc78: vc78(0x4) = CONST 
    0xc7b: vc7b = ADD vc68, vc78(0x4)
    0xc7c: MSTORE vc7b, vc76(0x3)
    0xc7d: vc7d(0xffffffffffffffff) = CONST 
    0xc87: vc87 = AND v2e6, vc7d(0xffffffffffffffff)
    0xc88: vc88(0x24) = CONST 
    0xc8b: vc8b = ADD vc68, vc88(0x24)
    0xc8c: MSTORE vc8b, vc87
    0xc8d: vc8d(0x44) = CONST 
    0xc90: vc90 = ADD vc68, vc8d(0x44)
    0xc93: MSTORE vc90, vc65_0
    0xc95: vc95 = MLOAD vc65(0x40)
    0xc96: vc96(0x1) = CONST 
    0xc98: vc98(0xa0) = CONST 
    0xc9a: vc9a(0x2) = CONST 
    0xc9c: vc9c(0x10000000000000000000000000000000000000000) = EXP vc9a(0x2), vc98(0xa0)
    0xc9d: vc9d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc9c(0x10000000000000000000000000000000000000000), vc96(0x1)
    0xc9f: vc9f = AND vb7f, vc9d(0xffffffffffffffffffffffffffffffffffffffff)
    0xca1: vca1(0x62b21ad7) = CONST 
    0xca7: vca7(0x64) = CONST 
    0xcab: vcab = ADD vc68, vca7(0x64)
    0xcad: vcad(0x20) = CONST 
    0xcb4: vcb4 = SUB vc68, vc95
    0xcb5: vcb5 = ADD vcb4, vca7(0x64)
    0xcb7: vcb7(0x0) = CONST 
    0xcbb: vcbb = EXTCODESIZE vc9f
    0xcbc: vcbc = ISZERO vcbb
    0xcbe: vcbe = ISZERO vcbc
    0xcbf: vcbf(0xcc7) = CONST 
    0xcc2: JUMPI vcbf(0xcc7), vcbe

    Begin block 0xcc3
    prev=[0xc65], succ=[]
    =================================
    0xcc3: vcc3(0x0) = CONST 
    0xcc6: REVERT vcc3(0x0), vcc3(0x0)

    Begin block 0xcc7
    prev=[0xc65], succ=[0xcd2, 0xcdb]
    =================================
    0xcc9: vcc9 = GAS 
    0xcca: vcca = CALL vcc9, vc9f, vcb7(0x0), vc95, vcb5, vc95, vcad(0x20)
    0xccb: vccb = ISZERO vcca
    0xccd: vccd = ISZERO vccb
    0xcce: vcce(0xcdb) = CONST 
    0xcd1: JUMPI vcce(0xcdb), vccd

    Begin block 0xcd2
    prev=[0xcc7], succ=[]
    =================================
    0xcd2: vcd2 = RETURNDATASIZE 
    0xcd3: vcd3(0x0) = CONST 
    0xcd6: RETURNDATACOPY vcd3(0x0), vcd3(0x0), vcd2
    0xcd7: vcd7 = RETURNDATASIZE 
    0xcd8: vcd8(0x0) = CONST 
    0xcda: REVERT vcd8(0x0), vcd7

    Begin block 0xcdb
    prev=[0xcc7], succ=[0xced, 0xcf1]
    =================================
    0xce0: vce0(0x40) = CONST 
    0xce2: vce2 = MLOAD vce0(0x40)
    0xce3: vce3 = RETURNDATASIZE 
    0xce4: vce4(0x20) = CONST 
    0xce7: vce7 = LT vce3, vce4(0x20)
    0xce8: vce8 = ISZERO vce7
    0xce9: vce9(0xcf1) = CONST 
    0xcec: JUMPI vce9(0xcf1), vce8

    Begin block 0xced
    prev=[0xcdb], succ=[]
    =================================
    0xced: vced(0x0) = CONST 
    0xcf0: REVERT vced(0x0), vced(0x0)

    Begin block 0xcf1
    prev=[0xcdb], succ=[0xd01, 0xd02]
    =================================
    0xcf1_0x2: vcf1_2 = PHI vc57(0x0), vd0a
    0xcf3: vcf3 = MLOAD vce2
    0xcf4: vcf4(0xff) = CONST 
    0xcf6: vcf6 = AND vcf4(0xff), vcf3
    0xcf9: vcf9(0x6) = CONST 
    0xcfc: vcfc = LT vcf1_2, vcf9(0x6)
    0xcfd: vcfd(0xd02) = CONST 
    0xd00: JUMPI vcfd(0xd02), vcfc

    Begin block 0xd01
    prev=[0xcf1], succ=[]
    =================================
    0xd01: THROW 

    Begin block 0xd02
    prev=[0xcf1], succ=[0xc5b]
    =================================
    0xd02_0x0: vd02_0 = PHI vc57(0x0), vd0a
    0xd02_0x3: vd02_3 = PHI vc57(0x0), vd0a
    0xd03: vd03(0x20) = CONST 
    0xd05: vd05 = MUL vd03(0x20), vd02_0
    0xd06: vd06 = ADD vd05, vb4a_0
    0xd07: MSTORE vd06, vcf6
    0xd08: vd08(0x1) = CONST 
    0xd0a: vd0a = ADD vd08(0x1), vd02_3
    0xd0b: vd0b(0xc5b) = CONST 
    0xd0e: JUMP vd0b(0xc5b)

    Begin block 0xd0f
    prev=[0xc5b], succ=[0xd13]
    =================================
    0xd11: vd11(0x0) = CONST 
    0x9f1c: v9f1c(0xd13) = CONST 
    0x9f3c: JUMP v9f1c(0xd13)

    Begin block 0xd13
    prev=[0xd0f, 0xdbe], succ=[0xd1d, 0xdd1]
    =================================
    0xd13_0x0: vd13_0 = PHI vd11(0x0), vdcc
    0xd14: vd14(0x6) = CONST 
    0xd17: vd17 = LT vd13_0, vd14(0x6)
    0xd18: vd18 = ISZERO vd17
    0xd19: vd19(0xdd1) = CONST 
    0xd1c: JUMPI vd19(0xdd1), vd18

    Begin block 0xd1d
    prev=[0xd13], succ=[0xd7b, 0xd7f]
    =================================
    0xd1d: vd1d(0x20) = CONST 
    0xd1d_0x0: vd1d_0 = PHI vd11(0x0), vdcc
    0xd21: vd21 = ADD vd1d(0x20), vb42_0
    0xd22: vd22 = MLOAD vd21
    0xd23: vd23(0x40) = CONST 
    0xd26: vd26 = MLOAD vd23(0x40)
    0xd27: vd27(0xe0) = CONST 
    0xd29: vd29(0x2) = CONST 
    0xd2b: vd2b(0x100000000000000000000000000000000000000000000000000000000) = EXP vd29(0x2), vd27(0xe0)
    0xd2c: vd2c(0x62b21ad7) = CONST 
    0xd31: vd31(0x62b21ad700000000000000000000000000000000000000000000000000000000) = MUL vd2c(0x62b21ad7), vd2b(0x100000000000000000000000000000000000000000000000000000000)
    0xd33: MSTORE vd26, vd31(0x62b21ad700000000000000000000000000000000000000000000000000000000)
    0xd34: vd34(0x1) = CONST 
    0xd36: vd36(0x4) = CONST 
    0xd39: vd39 = ADD vd26, vd36(0x4)
    0xd3a: MSTORE vd39, vd34(0x1)
    0xd3b: vd3b(0xffffffff) = CONST 
    0xd42: vd42 = AND vd22, vd3b(0xffffffff)
    0xd43: vd43(0x24) = CONST 
    0xd46: vd46 = ADD vd26, vd43(0x24)
    0xd47: MSTORE vd46, vd42
    0xd48: vd48(0x44) = CONST 
    0xd4b: vd4b = ADD vd26, vd48(0x44)
    0xd4e: MSTORE vd4b, vd1d_0
    0xd4f: vd4f = MLOAD vd23(0x40)
    0xd52: vd52(0x1) = CONST 
    0xd54: vd54(0xa0) = CONST 
    0xd56: vd56(0x2) = CONST 
    0xd58: vd58(0x10000000000000000000000000000000000000000) = EXP vd56(0x2), vd54(0xa0)
    0xd59: vd59(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd58(0x10000000000000000000000000000000000000000), vd52(0x1)
    0xd5b: vd5b = AND vb7f, vd59(0xffffffffffffffffffffffffffffffffffffffff)
    0xd5d: vd5d(0x62b21ad7) = CONST 
    0xd63: vd63(0x64) = CONST 
    0xd67: vd67 = ADD vd26, vd63(0x64)
    0xd6c: vd6c = SUB vd26, vd4f
    0xd6d: vd6d = ADD vd6c, vd63(0x64)
    0xd6f: vd6f(0x0) = CONST 
    0xd73: vd73 = EXTCODESIZE vd5b
    0xd74: vd74 = ISZERO vd73
    0xd76: vd76 = ISZERO vd74
    0xd77: vd77(0xd7f) = CONST 
    0xd7a: JUMPI vd77(0xd7f), vd76

    Begin block 0xd7b
    prev=[0xd1d], succ=[]
    =================================
    0xd7b: vd7b(0x0) = CONST 
    0xd7e: REVERT vd7b(0x0), vd7b(0x0)

    Begin block 0xd7f
    prev=[0xd1d], succ=[0xd8a, 0xd93]
    =================================
    0xd81: vd81 = GAS 
    0xd82: vd82 = CALL vd81, vd5b, vd6f(0x0), vd4f, vd6d, vd4f, vd1d(0x20)
    0xd83: vd83 = ISZERO vd82
    0xd85: vd85 = ISZERO vd83
    0xd86: vd86(0xd93) = CONST 
    0xd89: JUMPI vd86(0xd93), vd85

    Begin block 0xd8a
    prev=[0xd7f], succ=[]
    =================================
    0xd8a: vd8a = RETURNDATASIZE 
    0xd8b: vd8b(0x0) = CONST 
    0xd8e: RETURNDATACOPY vd8b(0x0), vd8b(0x0), vd8a
    0xd8f: vd8f = RETURNDATASIZE 
    0xd90: vd90(0x0) = CONST 
    0xd92: REVERT vd90(0x0), vd8f

    Begin block 0xd93
    prev=[0xd7f], succ=[0xda5, 0xda9]
    =================================
    0xd98: vd98(0x40) = CONST 
    0xd9a: vd9a = MLOAD vd98(0x40)
    0xd9b: vd9b = RETURNDATASIZE 
    0xd9c: vd9c(0x20) = CONST 
    0xd9f: vd9f = LT vd9b, vd9c(0x20)
    0xda0: vda0 = ISZERO vd9f
    0xda1: vda1(0xda9) = CONST 
    0xda4: JUMPI vda1(0xda9), vda0

    Begin block 0xda5
    prev=[0xd93], succ=[]
    =================================
    0xda5: vda5(0x0) = CONST 
    0xda8: REVERT vda5(0x0), vda5(0x0)

    Begin block 0xda9
    prev=[0xd93], succ=[0xdbd, 0xdbe]
    =================================
    0xda9_0x3: vda9_3 = PHI vd11(0x0), vdcc
    0xdab: vdab = MLOAD vd9a
    0xdac: vdac(0xff) = CONST 
    0xdae: vdae = AND vdac(0xff), vdab
    0xdaf: vdaf = MUL vdae, vc54
    0xdb0: vdb0(0x3) = CONST 
    0xdb2: vdb2 = MUL vdb0(0x3), vdaf
    0xdb5: vdb5(0x6) = CONST 
    0xdb8: vdb8 = LT vda9_3, vdb5(0x6)
    0xdb9: vdb9(0xdbe) = CONST 
    0xdbc: JUMPI vdb9(0xdbe), vdb8

    Begin block 0xdbd
    prev=[0xda9], succ=[]
    =================================
    0xdbd: THROW 

    Begin block 0xdbe
    prev=[0xda9], succ=[0xd13]
    =================================
    0xdbe_0x0: vdbe_0 = PHI vd11(0x0), vdcc
    0xdbe_0x3: vdbe_3 = PHI vd11(0x0), vdcc
    0xdbf: vdbf(0x20) = CONST 
    0xdc1: vdc1 = MUL vdbf(0x20), vdbe_0
    0xdc2: vdc2 = ADD vdc1, vb4a_0
    0xdc4: vdc4 = MLOAD vdc2
    0xdc7: vdc7 = ADD vdb2, vdc4
    0xdc9: MSTORE vdc2, vdc7
    0xdca: vdca(0x1) = CONST 
    0xdcc: vdcc = ADD vdca(0x1), vdbe_3
    0xdcd: vdcd(0xd13) = CONST 
    0xdd0: JUMP vdcd(0xd13)

    Begin block 0xdd1
    prev=[0xd13], succ=[0x4d6cb]
    =================================
    0xdd3: vdd3(0xa0) = CONST 
    0xdd6: vdd6 = ADD vb4a_0, vdd3(0xa0)
    0xdd7: vdd7 = MLOAD vdd6
    0xdd8: vdd8(0x80) = CONST 
    0xddb: vddb = ADD vb4a_0, vdd8(0x80)
    0xddc: vddc = MLOAD vddb
    0xddd: vddd(0x60) = CONST 
    0xde0: vde0 = ADD vb4a_0, vddd(0x60)
    0xde1: vde1 = MLOAD vde0
    0xde2: vde2(0x40) = CONST 
    0xde5: vde5 = ADD vb4a_0, vde2(0x40)
    0xde6: vde6 = MLOAD vde5
    0xde7: vde7(0x20) = CONST 
    0xdea: vdea = ADD vb4a_0, vde7(0x20)
    0xdeb: vdeb = MLOAD vdea
    0xded: vded = MLOAD vb4a_0
    0xdee: vdee(0x6) = CONST 
    0xdf1: vdf1 = ADD vdeb, vded
    0xdf2: vdf2 = ADD vdf1, vde6
    0xdf3: vdf3 = ADD vdf2, vde1
    0xdf4: vdf4 = ADD vdf3, vddc
    0xdf5: vdf5 = ADD vdf4, vdd7
    0xdf6: vdf6 = DIV vdf5, vdee(0x6)
    0xdfd: JUMP v2d7(0x4d6cb)

    Begin block 0x4d6cb
    prev=[0xdd1], succ=[]
    =================================
    0x4d6cc: v4d6cc(0x40) = CONST 
    0x4d6cf: v4d6cf = MLOAD v4d6cc(0x40)
    0x4d6d2: MSTORE v4d6cf, vdf6
    0x4d6d3: v4d6d3 = MLOAD v4d6cc(0x40)
    0x4d6d7: v4d6d7 = SUB v4d6cf, v4d6d3
    0x4d6d8: v4d6d8(0x20) = CONST 
    0x4d6da: v4d6da = ADD v4d6d8(0x20), v4d6d7
    0x4d6dc: RETURN v4d6d3, v4d6da

}

function name()() public {
    Begin block 0x2fd
    prev=[], succ=[0x305, 0x309]
    =================================
    0x2fe: v2fe = CALLVALUE 
    0x300: v300 = ISZERO v2fe
    0x301: v301(0x309) = CONST 
    0x304: JUMPI v301(0x309), v300

    Begin block 0x305
    prev=[0x2fd], succ=[]
    =================================
    0x305: v305(0x0) = CONST 
    0x308: REVERT v305(0x0), v305(0x0)

    Begin block 0x309
    prev=[0x2fd], succ=[0x4d6fc]
    =================================
    0x30b: v30b(0x4d6fc) = CONST 
    0x30e: v30e(0xdfe) = CONST 
    0x311: v311_0 = CALLPRIVATE v30e(0xdfe), v30b(0x4d6fc)

    Begin block 0x4d6fc
    prev=[0x309], succ=[0x3340x2fd]
    =================================
    0x4d6fd: v4d6fd(0x40) = CONST 
    0x4d700: v4d700 = MLOAD v4d6fd(0x40)
    0x4d701: v4d701(0x20) = CONST 
    0x4d705: MSTORE v4d700, v4d701(0x20)
    0x4d707: v4d707 = MLOAD v311_0
    0x4d70a: v4d70a = ADD v4d700, v4d701(0x20)
    0x4d70b: MSTORE v4d70a, v4d707
    0x4d70d: v4d70d = MLOAD v311_0
    0x4d714: v4d714 = ADD v4d700, v4d6fd(0x40)
    0x4d717: v4d717 = ADD v311_0, v4d701(0x20)
    0x4d71c: v4d71c(0x0) = CONST 
    0x55506: v55506(0x334) = CONST 
    0x55526: JUMP v55506(0x334)

    Begin block 0x3340x2fd
    prev=[0x4d6fc, 0x33d0x2fd], succ=[0x34c0x2fd, 0x33d0x2fd]
    =================================
    0x3340x2fd_0x0: v3342fd_0 = PHI v4d71c(0x0), v2fd347
    0x3370x2fd: v2fd337 = LT v3342fd_0, v4d70d
    0x3380x2fd: v2fd338 = ISZERO v2fd337
    0x3390x2fd: v2fd339(0x34c) = CONST 
    0x33c0x2fd: JUMPI v2fd339(0x34c), v2fd338

    Begin block 0x34c0x2fd
    prev=[0x3340x2fd], succ=[0x3600x2fd, 0x3790x2fd]
    =================================
    0x3550x2fd: v2fd355 = ADD v4d70d, v4d714
    0x3570x2fd: v2fd357(0x1f) = CONST 
    0x3590x2fd: v2fd359 = AND v2fd357(0x1f), v4d70d
    0x35b0x2fd: v2fd35b = ISZERO v2fd359
    0x35c0x2fd: v2fd35c(0x379) = CONST 
    0x35f0x2fd: JUMPI v2fd35c(0x379), v2fd35b

    Begin block 0x3600x2fd
    prev=[0x34c0x2fd], succ=[0x3790x2fd]
    =================================
    0x3620x2fd: v2fd362 = SUB v2fd355, v2fd359
    0x3640x2fd: v2fd364 = MLOAD v2fd362
    0x3650x2fd: v2fd365(0x1) = CONST 
    0x3680x2fd: v2fd368(0x20) = CONST 
    0x36a0x2fd: v2fd36a = SUB v2fd368(0x20), v2fd359
    0x36b0x2fd: v2fd36b(0x100) = CONST 
    0x36e0x2fd: v2fd36e = EXP v2fd36b(0x100), v2fd36a
    0x36f0x2fd: v2fd36f = SUB v2fd36e, v2fd365(0x1)
    0x3700x2fd: v2fd370 = NOT v2fd36f
    0x3710x2fd: v2fd371 = AND v2fd370, v2fd364
    0x3730x2fd: MSTORE v2fd362, v2fd371
    0x3740x2fd: v2fd374(0x20) = CONST 
    0x3760x2fd: v2fd376 = ADD v2fd374(0x20), v2fd362
    0x8b1c0x2fd: v2fd8b1c(0x379) = CONST 
    0x8b3c0x2fd: JUMP v2fd8b1c(0x379)

    Begin block 0x3790x2fd
    prev=[0x34c0x2fd, 0x3600x2fd], succ=[]
    =================================
    0x3790x2fd_0x1: v3792fd_1 = PHI v2fd376, v2fd355
    0x37f0x2fd: v2fd37f(0x40) = CONST 
    0x3810x2fd: v2fd381 = MLOAD v2fd37f(0x40)
    0x3840x2fd: v2fd384 = SUB v3792fd_1, v2fd381
    0x3860x2fd: RETURN v2fd381, v2fd384

    Begin block 0x33d0x2fd
    prev=[0x3340x2fd], succ=[0x3340x2fd]
    =================================
    0x33d0x2fd_0x0: v33d2fd_0 = PHI v4d71c(0x0), v2fd347
    0x33f0x2fd: v2fd33f = ADD v33d2fd_0, v4d717
    0x3400x2fd: v2fd340 = MLOAD v2fd33f
    0x3430x2fd: v2fd343 = ADD v33d2fd_0, v4d714
    0x3440x2fd: MSTORE v2fd343, v2fd340
    0x3450x2fd: v2fd345(0x20) = CONST 
    0x3470x2fd: v2fd347 = ADD v2fd345(0x20), v33d2fd_0
    0x3480x2fd: v2fd348(0x334) = CONST 
    0x34b0x2fd: JUMP v2fd348(0x334)

}

function 0x30f6(v30f6arg0, v30f6arg1) private {
    Begin block 0x30f6
    prev=[], succ=[0x3145, 0x7b263]
    =================================
    0x30f7: v30f7(0x0) = CONST 
    0x30fb: MSTORE v30f7(0x0), v30f6arg0
    0x30fc: v30fc(0xa) = CONST 
    0x30fe: v30fe(0x20) = CONST 
    0x3102: MSTORE v30fe(0x20), v30fc(0xa)
    0x3103: v3103(0x40) = CONST 
    0x3108: v3108 = SHA3 v30f7(0x0), v3103(0x40)
    0x310a: v310a = SLOAD v3108
    0x310c: v310c = MLOAD v3103(0x40)
    0x310d: v310d(0x1f) = CONST 
    0x310f: v310f(0x2) = CONST 
    0x3111: v3111(0x0) = CONST 
    0x3113: v3113(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v3111(0x0)
    0x3114: v3114(0x100) = CONST 
    0x3117: v3117(0x1) = CONST 
    0x311a: v311a = AND v310a, v3117(0x1)
    0x311b: v311b = ISZERO v311a
    0x311c: v311c = MUL v311b, v3114(0x100)
    0x311d: v311d = ADD v311c, v3113(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x3120: v3120 = AND v310a, v311d
    0x3124: v3124 = DIV v3120, v310f(0x2)
    0x3127: v3127 = ADD v3124, v310d(0x1f)
    0x312a: v312a = DIV v3127, v30fe(0x20)
    0x312c: v312c = MUL v30fe(0x20), v312a
    0x312e: v312e = ADD v310c, v312c
    0x3130: v3130 = ADD v30fe(0x20), v312e
    0x3133: MSTORE v3103(0x40), v3130
    0x3136: MSTORE v310c, v3124
    0x3137: v3137(0x60) = CONST 
    0x313c: v313c = ADD v310c, v30fe(0x20)
    0x3140: v3140 = ISZERO v3124
    0x3141: v3141(0x7b263) = CONST 
    0x3144: JUMPI v3141(0x7b263), v3140

    Begin block 0x3145
    prev=[0x30f6], succ=[0x314d, 0x3160]
    =================================
    0x3146: v3146(0x1f) = CONST 
    0x3148: v3148 = LT v3146(0x1f), v3124
    0x3149: v3149(0x3160) = CONST 
    0x314c: JUMPI v3149(0x3160), v3148

    Begin block 0x314d
    prev=[0x3145], succ=[0x7b28e]
    =================================
    0x314d: v314d(0x100) = CONST 
    0x3152: v3152 = SLOAD v3108
    0x3153: v3153 = DIV v3152, v314d(0x100)
    0x3154: v3154 = MUL v3153, v314d(0x100)
    0x3156: MSTORE v313c, v3154
    0x3158: v3158(0x20) = CONST 
    0x315a: v315a = ADD v3158(0x20), v313c
    0x315c: v315c(0x7b28e) = CONST 
    0x315f: JUMP v315c(0x7b28e)

    Begin block 0x7b28e
    prev=[0x314d], succ=[]
    =================================
    0x7b299: RETURNPRIVATE v30f6arg1, v310c

    Begin block 0x3160
    prev=[0x3145], succ=[0x316e]
    =================================
    0x3162: v3162 = ADD v313c, v3124
    0x3165: v3165(0x0) = CONST 
    0x3167: MSTORE v3165(0x0), v3108
    0x3168: v3168(0x20) = CONST 
    0x316a: v316a(0x0) = CONST 
    0x316c: v316c = SHA3 v316a(0x0), v3168(0x20)
    0x1d51c: v1d51c(0x316e) = CONST 
    0x1d53c: JUMP v1d51c(0x316e)

    Begin block 0x316e
    prev=[0x3160, 0x316e], succ=[0x316e, 0x3182]
    =================================
    0x316e_0x0: v316e_0 = PHI v313c, v317a
    0x316e_0x1: v316e_1 = PHI v316c, v3176
    0x3170: v3170 = SLOAD v316e_1
    0x3172: MSTORE v316e_0, v3170
    0x3174: v3174(0x1) = CONST 
    0x3176: v3176 = ADD v3174(0x1), v316e_1
    0x3178: v3178(0x20) = CONST 
    0x317a: v317a = ADD v3178(0x20), v316e_0
    0x317d: v317d = GT v3162, v317a
    0x317e: v317e(0x316e) = CONST 
    0x3181: JUMPI v317e(0x316e), v317d

    Begin block 0x3182
    prev=[0x316e], succ=[0xcb21c]
    =================================
    0x3184: v3184 = SUB v317a, v3162
    0x3185: v3185(0x1f) = CONST 
    0x3187: v3187 = AND v3185(0x1f), v3184
    0x3189: v3189 = ADD v3162, v3187
    0x1df1c: v1df1c(0xcb21c) = CONST 
    0x1df3c: JUMP v1df1c(0xcb21c)

    Begin block 0xcb21c
    prev=[0x3182], succ=[]
    =================================
    0xcb227: RETURNPRIVATE v30f6arg1, v310c

    Begin block 0x7b263
    prev=[0x30f6], succ=[]
    =================================
    0x7b26e: RETURNPRIVATE v30f6arg1, v310c

}

function 0x32ab(v32abarg0, v32abarg1) private {
    Begin block 0x32ab
    prev=[], succ=[0x32b8]
    =================================
    0x32ac: v32ac(0x0) = CONST 
    0x32af: v32af(0x0) = CONST 
    0x32b1: v32b1(0x32b8) = CONST 
    0x32b4: v32b4(0x3f43) = CONST 
    0x32b7: v32b7_0 = CALLPRIVATE v32b4(0x3f43), v32b1(0x32b8)

    Begin block 0x32b8
    prev=[0x32ab], succ=[0x3327, 0x332b]
    =================================
    0x32b9: v32b9(0x3) = CONST 
    0x32bb: v32bb = SLOAD v32b9(0x3)
    0x32bc: v32bc(0x40) = CONST 
    0x32bf: v32bf = MLOAD v32bc(0x40)
    0x32c0: v32c0(0x9d29cac400000000000000000000000000000000000000000000000000000000) = CONST 
    0x32e2: MSTORE v32bf, v32c0(0x9d29cac400000000000000000000000000000000000000000000000000000000)
    0x32e3: v32e3(0xffffffff) = CONST 
    0x32e9: v32e9 = AND v32abarg0, v32e3(0xffffffff)
    0x32ea: v32ea(0x4) = CONST 
    0x32ed: v32ed = ADD v32bf, v32ea(0x4)
    0x32ee: MSTORE v32ed, v32e9
    0x32f0: v32f0 = MLOAD v32bc(0x40)
    0x32f1: v32f1(0x100) = CONST 
    0x32f6: v32f6 = DIV v32bb, v32f1(0x100)
    0x32f7: v32f7(0x1) = CONST 
    0x32f9: v32f9(0xa0) = CONST 
    0x32fb: v32fb(0x2) = CONST 
    0x32fd: v32fd(0x10000000000000000000000000000000000000000) = EXP v32fb(0x2), v32f9(0xa0)
    0x32fe: v32fe(0xffffffffffffffffffffffffffffffffffffffff) = SUB v32fd(0x10000000000000000000000000000000000000000), v32f7(0x1)
    0x32ff: v32ff = AND v32fe(0xffffffffffffffffffffffffffffffffffffffff), v32f6
    0x3304: v3304(0x9d29cac4) = CONST 
    0x330a: v330a(0x24) = CONST 
    0x330e: v330e = ADD v32bf, v330a(0x24)
    0x3310: v3310(0xa0) = CONST 
    0x3318: v3318 = SUB v32bf, v32f0
    0x3319: v3319 = ADD v3318, v330a(0x24)
    0x331b: v331b(0x0) = CONST 
    0x331f: v331f = EXTCODESIZE v32ff
    0x3320: v3320 = ISZERO v331f
    0x3322: v3322 = ISZERO v3320
    0x3323: v3323(0x332b) = CONST 
    0x3326: JUMPI v3323(0x332b), v3322

    Begin block 0x3327
    prev=[0x32b8], succ=[]
    =================================
    0x3327: v3327(0x0) = CONST 
    0x332a: REVERT v3327(0x0), v3327(0x0)

    Begin block 0x332b
    prev=[0x32b8], succ=[0x3336, 0x333f]
    =================================
    0x332d: v332d = GAS 
    0x332e: v332e = CALL v332d, v32ff, v331b(0x0), v32f0, v3319, v32f0, v3310(0xa0)
    0x332f: v332f = ISZERO v332e
    0x3331: v3331 = ISZERO v332f
    0x3332: v3332(0x333f) = CONST 
    0x3335: JUMPI v3332(0x333f), v3331

    Begin block 0x3336
    prev=[0x332b], succ=[]
    =================================
    0x3336: v3336 = RETURNDATASIZE 
    0x3337: v3337(0x0) = CONST 
    0x333a: RETURNDATACOPY v3337(0x0), v3337(0x0), v3336
    0x333b: v333b = RETURNDATASIZE 
    0x333c: v333c(0x0) = CONST 
    0x333e: REVERT v333c(0x0), v333b

    Begin block 0x333f
    prev=[0x332b], succ=[0x3351, 0x3355]
    =================================
    0x3344: v3344(0x40) = CONST 
    0x3346: v3346 = MLOAD v3344(0x40)
    0x3347: v3347 = RETURNDATASIZE 
    0x3348: v3348(0xa0) = CONST 
    0x334b: v334b = LT v3347, v3348(0xa0)
    0x334c: v334c = ISZERO v334b
    0x334d: v334d(0x3355) = CONST 
    0x3350: JUMPI v334d(0x3355), v334c

    Begin block 0x3351
    prev=[0x333f], succ=[]
    =================================
    0x3351: v3351(0x0) = CONST 
    0x3354: REVERT v3351(0x0), v3351(0x0)

    Begin block 0x3355
    prev=[0x333f], succ=[0x33a3, 0x33d2]
    =================================
    0x3358: v3358 = MLOAD v3346
    0x3359: v3359(0x20) = CONST 
    0x335d: v335d = ADD v3346, v3359(0x20)
    0x335e: v335e = MLOAD v335d
    0x335f: v335f(0x40) = CONST 
    0x3363: v3363 = ADD v3346, v335f(0x40)
    0x3364: v3364 = MLOAD v3363
    0x3365: v3365(0x60) = CONST 
    0x3369: v3369 = ADD v3346, v3365(0x60)
    0x336a: v336a = MLOAD v3369
    0x336b: v336b(0x80) = CONST 
    0x336f: v336f = ADD v336b(0x80), v3346
    0x3370: v3370 = MLOAD v336f
    0x3371: v3371 = ISZERO v3370
    0x3372: v3372 = ISZERO v3371
    0x3375: v3375 = ADD v32b7_0, v336b(0x80)
    0x3379: MSTORE v3375, v3372
    0x337a: v337a(0xffffffff) = CONST 
    0x3381: v3381 = AND v337a(0xffffffff), v336a
    0x3384: v3384 = ADD v32b7_0, v3365(0x60)
    0x3387: MSTORE v3384, v3381
    0x338a: v338a = ADD v32b7_0, v335f(0x40)
    0x338b: MSTORE v338a, v3364
    0x338e: v338e = ADD v32b7_0, v3359(0x20)
    0x3391: MSTORE v338e, v335e
    0x3395: v3395 = AND v3358, v337a(0xffffffff)
    0x3397: MSTORE v32b7_0, v3395
    0x339b: v339b(0x0) = CONST 
    0x339d: v339d = LT v339b(0x0), v3381
    0x339e: v339e = ISZERO v339d
    0x339f: v339f(0x33d2) = CONST 
    0x33a2: JUMPI v339f(0x33d2), v339e

    Begin block 0x33a3
    prev=[0x3355], succ=[0x33cb, 0x33cc]
    =================================
    0x33a3: v33a3(0x10) = CONST 
    0x33a5: v33a5 = SLOAD v33a3(0x10)
    0x33a6: v33a6(0x60) = CONST 
    0x33a9: v33a9 = ADD v32b7_0, v33a6(0x60)
    0x33aa: v33aa = MLOAD v33a9
    0x33ab: v33ab(0x20) = CONST 
    0x33ae: v33ae = ADD v32b7_0, v33ab(0x20)
    0x33af: v33af = MLOAD v33ae
    0x33b0: v33b0(0xffff) = CONST 
    0x33b5: v33b5 = AND v33a5, v33b0(0xffff)
    0x33b7: v33b7(0x0) = CONST 
    0x33b9: v33b9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v33b7(0x0)
    0x33bc: v33bc = ADD v33aa, v33b9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x33bd: v33bd(0xffffffff) = CONST 
    0x33c2: v33c2 = AND v33bd(0xffffffff), v33bc
    0x33c3: v33c3 = MUL v33c2, v33af
    0x33c5: v33c5 = ISZERO v33b5
    0x33c6: v33c6 = ISZERO v33c5
    0x33c7: v33c7(0x33cc) = CONST 
    0x33ca: JUMPI v33c7(0x33cc), v33c6

    Begin block 0x33cb
    prev=[0x33a3], succ=[]
    =================================
    0x33cb: THROW 

    Begin block 0x33cc
    prev=[0x33a3], succ=[0x33d2]
    =================================
    0x33cd: v33cd = DIV v33c3, v33b5
    0x33cf: v33cf = ADD v335e, v33cd
    0x1f31c: v1f31c(0x33d2) = CONST 
    0x1f33c: JUMP v1f31c(0x33d2)

    Begin block 0x33d2
    prev=[0x3355, 0x33cc], succ=[0x33de, 0x7b2b9]
    =================================
    0x33d3: v33d3(0x80) = CONST 
    0x33d6: v33d6 = ADD v32b7_0, v33d3(0x80)
    0x33d7: v33d7 = MLOAD v33d6
    0x33d8: v33d8 = ISZERO v33d7
    0x33d9: v33d9 = ISZERO v33d8
    0x33da: v33da(0x7b2b9) = CONST 
    0x33dd: JUMPI v33da(0x7b2b9), v33d9

    Begin block 0x33de
    prev=[0x33d2], succ=[0x33fc, 0x341b]
    =================================
    0x33de: v33de = CALLER 
    0x33df: v33df(0x0) = CONST 
    0x33e3: MSTORE v33df(0x0), v33de
    0x33e4: v33e4(0xe) = CONST 
    0x33e6: v33e6(0x20) = CONST 
    0x33e8: MSTORE v33e6(0x20), v33e4(0xe)
    0x33e9: v33e9(0x40) = CONST 
    0x33ec: v33ec = SHA3 v33df(0x0), v33e9(0x40)
    0x33ed: v33ed = SLOAD v33ec
    0x33ee: v33ee(0xff) = CONST 
    0x33f0: v33f0 = AND v33ee(0xff), v33ed
    0x33f1: v33f1 = ISZERO v33f0
    0x33f2: v33f2 = ISZERO v33f1
    0x33f3: v33f3(0x1) = CONST 
    0x33f5: v33f5 = EQ v33f3(0x1), v33f2
    0x33f7: v33f7 = ISZERO v33f5
    0x33f8: v33f8(0x341b) = CONST 
    0x33fb: JUMPI v33f8(0x341b), v33f7

    Begin block 0x33fc
    prev=[0x33de], succ=[0x341b]
    =================================
    0x33fd: v33fd(0xffffffff) = CONST 
    0x3403: v3403 = AND v32abarg0, v33fd(0xffffffff)
    0x3404: v3404(0x0) = CONST 
    0x3408: MSTORE v3404(0x0), v3403
    0x3409: v3409(0xd) = CONST 
    0x340b: v340b(0x20) = CONST 
    0x340d: MSTORE v340b(0x20), v3409(0xd)
    0x340e: v340e(0x40) = CONST 
    0x3411: v3411 = SHA3 v3404(0x0), v340e(0x40)
    0x3412: v3412 = SLOAD v3411
    0x3413: v3413(0xff) = CONST 
    0x3415: v3415 = AND v3413(0xff), v3412
    0x3416: v3416 = ISZERO v3415
    0x3417: v3417 = ISZERO v3416
    0x3418: v3418(0x1) = CONST 
    0x341a: v341a = EQ v3418(0x1), v3417
    0x1fd1c: v1fd1c(0x341b) = CONST 
    0x1fd3c: JUMP v1fd1c(0x341b)

    Begin block 0x341b
    prev=[0x33de, 0x33fc], succ=[0x3421, 0x985ec]
    =================================
    0x341b_0x0: v341b_0 = PHI v33f5, v341a
    0x341c: v341c = ISZERO v341b_0
    0x341d: v341d(0x985ec) = CONST 
    0x3420: JUMPI v341d(0x985ec), v341c

    Begin block 0x3421
    prev=[0x341b], succ=[0xb591f]
    =================================
    0x3421: v3421(0x1) = CONST 
    0x3425: v3425(0xb591f) = CONST 
    0x3428: JUMP v3425(0xb591f)

    Begin block 0xb591f
    prev=[0x3421], succ=[]
    =================================
    0xb591f_0x2: vb591f_2 = PHI v335e, v33cf
    0xb5925: RETURNPRIVATE v32abarg1, vb591f_2, v3421(0x1)

    Begin block 0x985ec
    prev=[0x341b], succ=[0xcb26d]
    =================================
    0x985ed: v985ed(0x80) = CONST 
    0x985f0: v985f0 = ADD v32b7_0, v985ed(0x80)
    0x985f1: v985f1 = MLOAD v985f0
    0xb58df: vb58df(0xcb26d) = CONST 
    0xb58ff: JUMP vb58df(0xcb26d)

    Begin block 0xcb26d
    prev=[0x985ec], succ=[]
    =================================
    0xcb26d_0x2: vcb26d_2 = PHI v335e, v33cf
    0xcb273: RETURNPRIVATE v32abarg1, vcb26d_2, v985f1

    Begin block 0x7b2b9
    prev=[0x33d2], succ=[0xcb293]
    =================================
    0x7b2ba: v7b2ba(0x80) = CONST 
    0x7b2bd: v7b2bd = ADD v32b7_0, v7b2ba(0x80)
    0x7b2be: v7b2be = MLOAD v7b2bd
    0x985ac: v985ac(0xcb293) = CONST 
    0x985cc: JUMP v985ac(0xcb293)

    Begin block 0xcb293
    prev=[0x7b2b9], succ=[]
    =================================
    0xcb293_0x2: vcb293_2 = PHI v335e, v33cf
    0xcb299: RETURNPRIVATE v32abarg1, vcb293_2, v7b2be

}

function 0x34a6(v34a6arg0, v34a6arg1) private {
    Begin block 0x34a6
    prev=[], succ=[0x34b9, 0x34bd]
    =================================
    0x34a7: v34a7(0x1) = CONST 
    0x34a9: v34a9 = SLOAD v34a7(0x1)
    0x34aa: v34aa(0x1) = CONST 
    0x34ac: v34ac(0xa0) = CONST 
    0x34ae: v34ae(0x2) = CONST 
    0x34b0: v34b0(0x10000000000000000000000000000000000000000) = EXP v34ae(0x2), v34ac(0xa0)
    0x34b1: v34b1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34b0(0x10000000000000000000000000000000000000000), v34aa(0x1)
    0x34b2: v34b2 = AND v34b1(0xffffffffffffffffffffffffffffffffffffffff), v34a9
    0x34b3: v34b3 = CALLER 
    0x34b4: v34b4 = EQ v34b3, v34b2
    0x34b5: v34b5(0x34bd) = CONST 
    0x34b8: JUMPI v34b5(0x34bd), v34b4

    Begin block 0x34b9
    prev=[0x34a6], succ=[]
    =================================
    0x34b9: v34b9(0x0) = CONST 
    0x34bc: REVERT v34b9(0x0), v34b9(0x0)

    Begin block 0x34bd
    prev=[0x34a6], succ=[0x34cd, 0xb5945]
    =================================
    0x34be: v34be(0x1) = CONST 
    0x34c0: v34c0(0xa0) = CONST 
    0x34c2: v34c2(0x2) = CONST 
    0x34c4: v34c4(0x10000000000000000000000000000000000000000) = EXP v34c2(0x2), v34c0(0xa0)
    0x34c5: v34c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34c4(0x10000000000000000000000000000000000000000), v34be(0x1)
    0x34c7: v34c7 = AND v34a6arg0, v34c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x34c8: v34c8 = ISZERO v34c7
    0x34c9: v34c9(0xb5945) = CONST 
    0x34cc: JUMPI v34c9(0xb5945), v34c8

    Begin block 0x34cd
    prev=[0x34bd], succ=[]
    =================================
    0x34cd: v34cd(0x1) = CONST 
    0x34d0: v34d0 = SLOAD v34cd(0x1)
    0x34d1: v34d1(0x1) = CONST 
    0x34d3: v34d3(0xa0) = CONST 
    0x34d5: v34d5(0x2) = CONST 
    0x34d7: v34d7(0x10000000000000000000000000000000000000000) = EXP v34d5(0x2), v34d3(0xa0)
    0x34d8: v34d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34d7(0x10000000000000000000000000000000000000000), v34d1(0x1)
    0x34da: v34da = AND v34a6arg0, v34d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x34db: v34db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x34f0: v34f0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v34db(0xffffffffffffffffffffffffffffffffffffffff)
    0x34f3: v34f3 = AND v34d0, v34f0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x34f4: v34f4 = OR v34f3, v34da
    0x34f6: SSTORE v34cd(0x1), v34f4
    0x34f8: RETURNPRIVATE v34a6arg1

    Begin block 0xb5945
    prev=[0x34bd], succ=[]
    =================================
    0xb5947: RETURNPRIVATE v34a6arg1

}

function 0x3508(v3508arg0, v3508arg1) private {
    Begin block 0x3508
    prev=[], succ=[0x351a, 0x3542]
    =================================
    0x3509: v3509(0x1) = CONST 
    0x350b: v350b(0xa0) = CONST 
    0x350d: v350d(0x2) = CONST 
    0x350f: v350f(0x10000000000000000000000000000000000000000) = EXP v350d(0x2), v350b(0xa0)
    0x3510: v3510(0xffffffffffffffffffffffffffffffffffffffff) = SUB v350f(0x10000000000000000000000000000000000000000), v3509(0x1)
    0x3512: v3512 = AND v3508arg0, v3510(0xffffffffffffffffffffffffffffffffffffffff)
    0x3513: v3513 = CALLER 
    0x3514: v3514 = EQ v3513, v3512
    0x3516: v3516(0x3542) = CONST 
    0x3519: JUMPI v3516(0x3542), v3514

    Begin block 0x351a
    prev=[0x3508], succ=[0x3542]
    =================================
    0x351b: v351b(0x1) = CONST 
    0x351d: v351d(0xa0) = CONST 
    0x351f: v351f(0x2) = CONST 
    0x3521: v3521(0x10000000000000000000000000000000000000000) = EXP v351f(0x2), v351d(0xa0)
    0x3522: v3522(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3521(0x10000000000000000000000000000000000000000), v351b(0x1)
    0x3524: v3524 = AND v3508arg0, v3522(0xffffffffffffffffffffffffffffffffffffffff)
    0x3525: v3525(0x0) = CONST 
    0x3529: MSTORE v3525(0x0), v3524
    0x352a: v352a(0x7) = CONST 
    0x352c: v352c(0x20) = CONST 
    0x3530: MSTORE v352c(0x20), v352a(0x7)
    0x3531: v3531(0x40) = CONST 
    0x3535: v3535 = SHA3 v3525(0x0), v3531(0x40)
    0x3536: v3536 = CALLER 
    0x3538: MSTORE v3525(0x0), v3536
    0x353b: MSTORE v352c(0x20), v3535
    0x353d: v353d = SHA3 v3525(0x0), v3531(0x40)
    0x353e: v353e = SLOAD v353d
    0x353f: v353f(0xff) = CONST 
    0x3541: v3541 = AND v353f(0xff), v353e
    0x2111c: v2111c(0x3542) = CONST 
    0x2113c: JUMP v2111c(0x3542)

    Begin block 0x3542
    prev=[0x3508, 0x351a], succ=[0x3549, 0xb5967]
    =================================
    0x3542_0x0: v3542_0 = PHI v3514, v3541
    0x3543: v3543 = ISZERO v3542_0
    0x3544: v3544 = ISZERO v3543
    0x3545: v3545(0xb5967) = CONST 
    0x3548: JUMPI v3545(0xb5967), v3544

    Begin block 0x3549
    prev=[0x3542], succ=[]
    =================================
    0x3549: v3549(0x0) = CONST 
    0x354c: REVERT v3549(0x0), v3549(0x0)

    Begin block 0xb5967
    prev=[0x3542], succ=[]
    =================================
    0xb5969: RETURNPRIVATE v3508arg1

}

function 0x354d(v354darg0, v354darg1, v354darg2) private {
    Begin block 0x354d
    prev=[], succ=[0xb5989]
    =================================
    0x354e: v354e(0x0) = CONST 
    0x3552: MSTORE v354e(0x0), v354darg1
    0x3553: v3553(0xa) = CONST 
    0x3555: v3555(0x20) = CONST 
    0x3559: MSTORE v3555(0x20), v3553(0xa)
    0x355a: v355a(0x40) = CONST 
    0x355e: v355e = SHA3 v354e(0x0), v355a(0x40)
    0x3560: v3560 = MLOAD v354darg0
    0x3561: v3561(0xb5989) = CONST 
    0x3566: v3566 = ADD v354darg0, v3555(0x20)
    0x3568: v3568(0x3f71) = CONST 
    0x356b: v356b_0 = CALLPRIVATE v3568(0x3f71), v3560, v3566, v355e, v3561(0xb5989)

    Begin block 0xb5989
    prev=[0x354d], succ=[]
    =================================
    0xb598d: RETURNPRIVATE v354darg2

}

function 0x356c(v356carg0, v356carg1, v356carg2) private {
    Begin block 0x356c
    prev=[], succ=[0x35cd, 0x35d1]
    =================================
    0x356d: v356d(0x4) = CONST 
    0x3570: v3570 = SLOAD v356d(0x4)
    0x3571: v3571(0x5) = CONST 
    0x3573: v3573 = SLOAD v3571(0x5)
    0x3574: v3574(0x40) = CONST 
    0x3577: v3577 = MLOAD v3574(0x40)
    0x3578: v3578(0xe0) = CONST 
    0x357a: v357a(0x2) = CONST 
    0x357c: v357c(0x100000000000000000000000000000000000000000000000000000000) = EXP v357a(0x2), v3578(0xe0)
    0x357d: v357d(0x35f097f3) = CONST 
    0x3582: v3582(0x35f097f300000000000000000000000000000000000000000000000000000000) = MUL v357d(0x35f097f3), v357c(0x100000000000000000000000000000000000000000000000000000000)
    0x3584: MSTORE v3577, v3582(0x35f097f300000000000000000000000000000000000000000000000000000000)
    0x3585: v3585(0xffffffffffffffff) = CONST 
    0x358f: v358f = AND v356carg1, v3585(0xffffffffffffffff)
    0x3592: v3592 = ADD v3577, v356d(0x4)
    0x3596: MSTORE v3592, v358f
    0x3597: v3597 = MLOAD v3574(0x40)
    0x3598: v3598(0x1) = CONST 
    0x359a: v359a(0xa0) = CONST 
    0x359c: v359c(0x2) = CONST 
    0x359e: v359e(0x10000000000000000000000000000000000000000) = EXP v359c(0x2), v359a(0xa0)
    0x359f: v359f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v359e(0x10000000000000000000000000000000000000000), v3598(0x1)
    0x35a2: v35a2 = AND v359f(0xffffffffffffffffffffffffffffffffffffffff), v3570
    0x35a7: v35a7 = AND v359f(0xffffffffffffffffffffffffffffffffffffffff), v3573
    0x35ab: v35ab(0x35f097f3) = CONST 
    0x35b1: v35b1(0x24) = CONST 
    0x35b5: v35b5 = ADD v3577, v35b1(0x24)
    0x35b7: v35b7(0x20) = CONST 
    0x35be: v35be = SUB v3577, v3597
    0x35bf: v35bf = ADD v35be, v35b1(0x24)
    0x35c1: v35c1(0x0) = CONST 
    0x35c5: v35c5 = EXTCODESIZE v35a2
    0x35c6: v35c6 = ISZERO v35c5
    0x35c8: v35c8 = ISZERO v35c6
    0x35c9: v35c9(0x35d1) = CONST 
    0x35cc: JUMPI v35c9(0x35d1), v35c8

    Begin block 0x35cd
    prev=[0x356c], succ=[]
    =================================
    0x35cd: v35cd(0x0) = CONST 
    0x35d0: REVERT v35cd(0x0), v35cd(0x0)

    Begin block 0x35d1
    prev=[0x356c], succ=[0x35dc, 0x35e5]
    =================================
    0x35d3: v35d3 = GAS 
    0x35d4: v35d4 = CALL v35d3, v35a2, v35c1(0x0), v3597, v35bf, v3597, v35b7(0x20)
    0x35d5: v35d5 = ISZERO v35d4
    0x35d7: v35d7 = ISZERO v35d5
    0x35d8: v35d8(0x35e5) = CONST 
    0x35db: JUMPI v35d8(0x35e5), v35d7

    Begin block 0x35dc
    prev=[0x35d1], succ=[]
    =================================
    0x35dc: v35dc = RETURNDATASIZE 
    0x35dd: v35dd(0x0) = CONST 
    0x35e0: RETURNDATACOPY v35dd(0x0), v35dd(0x0), v35dc
    0x35e1: v35e1 = RETURNDATASIZE 
    0x35e2: v35e2(0x0) = CONST 
    0x35e4: REVERT v35e2(0x0), v35e1

    Begin block 0x35e5
    prev=[0x35d1], succ=[0x35f7, 0x35fb]
    =================================
    0x35ea: v35ea(0x40) = CONST 
    0x35ec: v35ec = MLOAD v35ea(0x40)
    0x35ed: v35ed = RETURNDATASIZE 
    0x35ee: v35ee(0x20) = CONST 
    0x35f1: v35f1 = LT v35ed, v35ee(0x20)
    0x35f2: v35f2 = ISZERO v35f1
    0x35f3: v35f3(0x35fb) = CONST 
    0x35f6: JUMPI v35f3(0x35fb), v35f2

    Begin block 0x35f7
    prev=[0x35e5], succ=[]
    =================================
    0x35f7: v35f7(0x0) = CONST 
    0x35fa: REVERT v35f7(0x0), v35f7(0x0)

    Begin block 0x35fb
    prev=[0x35e5], succ=[0x3605, 0x3688]
    =================================
    0x35fd: v35fd = MLOAD v35ec
    0x35fe: v35fe = ISZERO v35fd
    0x3600: v3600 = ISZERO v35fe
    0x3601: v3601(0x3688) = CONST 
    0x3604: JUMPI v3601(0x3688), v3600

    Begin block 0x3605
    prev=[0x35fb], succ=[0x3656, 0x365a]
    =================================
    0x3606: v3606(0x40) = CONST 
    0x3609: v3609 = MLOAD v3606(0x40)
    0x360a: v360a(0xe2) = CONST 
    0x360c: v360c(0x2) = CONST 
    0x360e: v360e(0x400000000000000000000000000000000000000000000000000000000) = EXP v360c(0x2), v360a(0xe2)
    0x360f: v360f(0x2a11e9c7) = CONST 
    0x3614: v3614(0xa847a71c00000000000000000000000000000000000000000000000000000000) = MUL v360f(0x2a11e9c7), v360e(0x400000000000000000000000000000000000000000000000000000000)
    0x3616: MSTORE v3609, v3614(0xa847a71c00000000000000000000000000000000000000000000000000000000)
    0x3617: v3617(0xffffffffffffffff) = CONST 
    0x3621: v3621 = AND v356carg1, v3617(0xffffffffffffffff)
    0x3622: v3622(0x4) = CONST 
    0x3625: v3625 = ADD v3609, v3622(0x4)
    0x3626: MSTORE v3625, v3621
    0x3628: v3628 = MLOAD v3606(0x40)
    0x3629: v3629(0x1) = CONST 
    0x362b: v362b(0xa0) = CONST 
    0x362d: v362d(0x2) = CONST 
    0x362f: v362f(0x10000000000000000000000000000000000000000) = EXP v362d(0x2), v362b(0xa0)
    0x3630: v3630(0xffffffffffffffffffffffffffffffffffffffff) = SUB v362f(0x10000000000000000000000000000000000000000), v3629(0x1)
    0x3632: v3632 = AND v35a7, v3630(0xffffffffffffffffffffffffffffffffffffffff)
    0x3634: v3634(0xa847a71c) = CONST 
    0x363a: v363a(0x24) = CONST 
    0x363e: v363e = ADD v3609, v363a(0x24)
    0x3640: v3640(0x20) = CONST 
    0x3647: v3647 = SUB v3609, v3628
    0x3648: v3648 = ADD v3647, v363a(0x24)
    0x364a: v364a(0x0) = CONST 
    0x364e: v364e = EXTCODESIZE v3632
    0x364f: v364f = ISZERO v364e
    0x3651: v3651 = ISZERO v364f
    0x3652: v3652(0x365a) = CONST 
    0x3655: JUMPI v3652(0x365a), v3651

    Begin block 0x3656
    prev=[0x3605], succ=[]
    =================================
    0x3656: v3656(0x0) = CONST 
    0x3659: REVERT v3656(0x0), v3656(0x0)

    Begin block 0x365a
    prev=[0x3605], succ=[0x3665, 0x366e]
    =================================
    0x365c: v365c = GAS 
    0x365d: v365d = CALL v365c, v3632, v364a(0x0), v3628, v3648, v3628, v3640(0x20)
    0x365e: v365e = ISZERO v365d
    0x3660: v3660 = ISZERO v365e
    0x3661: v3661(0x366e) = CONST 
    0x3664: JUMPI v3661(0x366e), v3660

    Begin block 0x3665
    prev=[0x365a], succ=[]
    =================================
    0x3665: v3665 = RETURNDATASIZE 
    0x3666: v3666(0x0) = CONST 
    0x3669: RETURNDATACOPY v3666(0x0), v3666(0x0), v3665
    0x366a: v366a = RETURNDATASIZE 
    0x366b: v366b(0x0) = CONST 
    0x366d: REVERT v366b(0x0), v366a

    Begin block 0x366e
    prev=[0x365a], succ=[0x3680, 0x3684]
    =================================
    0x3673: v3673(0x40) = CONST 
    0x3675: v3675 = MLOAD v3673(0x40)
    0x3676: v3676 = RETURNDATASIZE 
    0x3677: v3677(0x20) = CONST 
    0x367a: v367a = LT v3676, v3677(0x20)
    0x367b: v367b = ISZERO v367a
    0x367c: v367c(0x3684) = CONST 
    0x367f: JUMPI v367c(0x3684), v367b

    Begin block 0x3680
    prev=[0x366e], succ=[]
    =================================
    0x3680: v3680(0x0) = CONST 
    0x3683: REVERT v3680(0x0), v3680(0x0)

    Begin block 0x3684
    prev=[0x366e], succ=[0x3688]
    =================================
    0x3686: v3686 = MLOAD v3675
    0x3687: v3687 = ISZERO v3686
    0x21b1c: v21b1c(0x3688) = CONST 
    0x21b3c: JUMP v21b1c(0x3688)

    Begin block 0x3688
    prev=[0x35fb, 0x3684], succ=[0x368f, 0x3693]
    =================================
    0x3688_0x0: v3688_0 = PHI v35fe, v3687
    0x3689: v3689 = ISZERO v3688_0
    0x368a: v368a = ISZERO v3689
    0x368b: v368b(0x3693) = CONST 
    0x368e: JUMPI v368b(0x3693), v368a

    Begin block 0x368f
    prev=[0x3688], succ=[]
    =================================
    0x368f: v368f(0x0) = CONST 
    0x3692: REVERT v368f(0x0), v368f(0x0)

    Begin block 0x3693
    prev=[0x3688], succ=[0x36a4, 0x36a8]
    =================================
    0x3694: v3694(0x1) = CONST 
    0x3696: v3696(0xa0) = CONST 
    0x3698: v3698(0x2) = CONST 
    0x369a: v369a(0x10000000000000000000000000000000000000000) = EXP v3698(0x2), v3696(0xa0)
    0x369b: v369b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v369a(0x10000000000000000000000000000000000000000), v3694(0x1)
    0x369d: v369d = AND v356carg0, v369b(0xffffffffffffffffffffffffffffffffffffffff)
    0x369e: v369e = ISZERO v369d
    0x369f: v369f = ISZERO v369e
    0x36a0: v36a0(0x36a8) = CONST 
    0x36a3: JUMPI v36a0(0x36a8), v369f

    Begin block 0x36a4
    prev=[0x3693], succ=[]
    =================================
    0x36a4: v36a4(0x0) = CONST 
    0x36a7: REVERT v36a4(0x0), v36a4(0x0)

    Begin block 0x36a8
    prev=[0x3693], succ=[0x36ba, 0x36d5]
    =================================
    0x36a9: v36a9(0x1) = CONST 
    0x36ab: v36ab(0xa0) = CONST 
    0x36ad: v36ad(0x2) = CONST 
    0x36af: v36af(0x10000000000000000000000000000000000000000) = EXP v36ad(0x2), v36ab(0xa0)
    0x36b0: v36b0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v36af(0x10000000000000000000000000000000000000000), v36a9(0x1)
    0x36b2: v36b2 = AND v356carg0, v36b0(0xffffffffffffffffffffffffffffffffffffffff)
    0x36b3: v36b3 = CALLER 
    0x36b4: v36b4 = EQ v36b3, v36b2
    0x36b6: v36b6(0x36d5) = CONST 
    0x36b9: JUMPI v36b6(0x36d5), v36b4

    Begin block 0x36ba
    prev=[0x36a8], succ=[0x36d5]
    =================================
    0x36bb: v36bb(0x0) = CONST 
    0x36bf: MSTORE v36bb(0x0), v356carg1
    0x36c0: v36c0(0x6) = CONST 
    0x36c2: v36c2(0x20) = CONST 
    0x36c4: MSTORE v36c2(0x20), v36c0(0x6)
    0x36c5: v36c5(0x40) = CONST 
    0x36c8: v36c8 = SHA3 v36bb(0x0), v36c5(0x40)
    0x36c9: v36c9 = SLOAD v36c8
    0x36ca: v36ca(0x1) = CONST 
    0x36cc: v36cc(0xa0) = CONST 
    0x36ce: v36ce(0x2) = CONST 
    0x36d0: v36d0(0x10000000000000000000000000000000000000000) = EXP v36ce(0x2), v36cc(0xa0)
    0x36d1: v36d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v36d0(0x10000000000000000000000000000000000000000), v36ca(0x1)
    0x36d2: v36d2 = AND v36d1(0xffffffffffffffffffffffffffffffffffffffff), v36c9
    0x36d3: v36d3 = CALLER 
    0x36d4: v36d4 = EQ v36d3, v36d2
    0x2251c: v2251c(0x36d5) = CONST 
    0x2253c: JUMP v2251c(0x36d5)

    Begin block 0x36d5
    prev=[0x36a8, 0x36ba], succ=[0x36db, 0x3703]
    =================================
    0x36d5_0x0: v36d5_0 = PHI v36b4, v36d4
    0x36d7: v36d7(0x3703) = CONST 
    0x36da: JUMPI v36d7(0x3703), v36d5_0

    Begin block 0x36db
    prev=[0x36d5], succ=[0x3703]
    =================================
    0x36dc: v36dc(0x1) = CONST 
    0x36de: v36de(0xa0) = CONST 
    0x36e0: v36e0(0x2) = CONST 
    0x36e2: v36e2(0x10000000000000000000000000000000000000000) = EXP v36e0(0x2), v36de(0xa0)
    0x36e3: v36e3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v36e2(0x10000000000000000000000000000000000000000), v36dc(0x1)
    0x36e5: v36e5 = AND v356carg0, v36e3(0xffffffffffffffffffffffffffffffffffffffff)
    0x36e6: v36e6(0x0) = CONST 
    0x36ea: MSTORE v36e6(0x0), v36e5
    0x36eb: v36eb(0x7) = CONST 
    0x36ed: v36ed(0x20) = CONST 
    0x36f1: MSTORE v36ed(0x20), v36eb(0x7)
    0x36f2: v36f2(0x40) = CONST 
    0x36f6: v36f6 = SHA3 v36e6(0x0), v36f2(0x40)
    0x36f7: v36f7 = CALLER 
    0x36f9: MSTORE v36e6(0x0), v36f7
    0x36fc: MSTORE v36ed(0x20), v36f6
    0x36fe: v36fe = SHA3 v36e6(0x0), v36f2(0x40)
    0x36ff: v36ff = SLOAD v36fe
    0x3700: v3700(0xff) = CONST 
    0x3702: v3702 = AND v3700(0xff), v36ff
    0x22f1c: v22f1c(0x3703) = CONST 
    0x22f3c: JUMP v22f1c(0x3703)

    Begin block 0x3703
    prev=[0x36d5, 0x36db], succ=[0x370a, 0xb59ad]
    =================================
    0x3703_0x0: v3703_0 = PHI v36b4, v36d4, v3702
    0x3704: v3704 = ISZERO v3703_0
    0x3705: v3705 = ISZERO v3704
    0x3706: v3706(0xb59ad) = CONST 
    0x3709: JUMPI v3706(0xb59ad), v3705

    Begin block 0x370a
    prev=[0x3703], succ=[]
    =================================
    0x370a: v370a(0x0) = CONST 
    0x370d: REVERT v370a(0x0), v370a(0x0)

    Begin block 0xb59ad
    prev=[0x3703], succ=[]
    =================================
    0xb59b2: RETURNPRIVATE v356carg2

}

function 0x370e(v370earg0, v370earg1, v370earg2, v370earg3) private {
    Begin block 0x370e
    prev=[], succ=[0x3719]
    =================================
    0x370f: v370f(0x0) = CONST 
    0x3711: v3711(0x3719) = CONST 
    0x3715: v3715(0x3b4b) = CONST 
    0x3718: CALLPRIVATE v3715(0x3b4b), v370earg0, v3711(0x3719)

    Begin block 0x3719
    prev=[0x370e], succ=[0x3794, 0x3798]
    =================================
    0x371b: v371b(0x3) = CONST 
    0x371d: v371d = SLOAD v371b(0x3)
    0x371e: v371e(0x40) = CONST 
    0x3721: v3721 = MLOAD v371e(0x40)
    0x3722: v3722(0x60c6ccb200000000000000000000000000000000000000000000000000000000) = CONST 
    0x3744: MSTORE v3721, v3722(0x60c6ccb200000000000000000000000000000000000000000000000000000000)
    0x3745: v3745(0x1) = CONST 
    0x3747: v3747(0xa0) = CONST 
    0x3749: v3749(0x2) = CONST 
    0x374b: v374b(0x10000000000000000000000000000000000000000) = EXP v3749(0x2), v3747(0xa0)
    0x374c: v374c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v374b(0x10000000000000000000000000000000000000000), v3745(0x1)
    0x374f: v374f = AND v374c(0xffffffffffffffffffffffffffffffffffffffff), v370earg2
    0x3750: v3750(0x4) = CONST 
    0x3753: v3753 = ADD v3721, v3750(0x4)
    0x3754: MSTORE v3753, v374f
    0x3755: v3755(0xffffffffffffffff) = CONST 
    0x375f: v375f = AND v370earg0, v3755(0xffffffffffffffff)
    0x3760: v3760(0x24) = CONST 
    0x3763: v3763 = ADD v3721, v3760(0x24)
    0x3764: MSTORE v3763, v375f
    0x3766: v3766 = MLOAD v371e(0x40)
    0x3767: v3767(0x100) = CONST 
    0x376c: v376c = DIV v371d, v3767(0x100)
    0x376f: v376f = AND v374c(0xffffffffffffffffffffffffffffffffffffffff), v376c
    0x3773: v3773(0x60c6ccb2) = CONST 
    0x3779: v3779(0x44) = CONST 
    0x377d: v377d = ADD v3721, v3779(0x44)
    0x377f: v377f(0x0) = CONST 
    0x3786: v3786 = SUB v3721, v3766
    0x3787: v3787 = ADD v3786, v3779(0x44)
    0x378c: v378c = EXTCODESIZE v376f
    0x378d: v378d = ISZERO v378c
    0x378f: v378f = ISZERO v378d
    0x3790: v3790(0x3798) = CONST 
    0x3793: JUMPI v3790(0x3798), v378f

    Begin block 0x3794
    prev=[0x3719], succ=[]
    =================================
    0x3794: v3794(0x0) = CONST 
    0x3797: REVERT v3794(0x0), v3794(0x0)

    Begin block 0x3798
    prev=[0x3719], succ=[0x37a3, 0x37ac]
    =================================
    0x379a: v379a = GAS 
    0x379b: v379b = CALL v379a, v376f, v377f(0x0), v3766, v3787, v3766, v377f(0x0)
    0x379c: v379c = ISZERO v379b
    0x379e: v379e = ISZERO v379c
    0x379f: v379f(0x37ac) = CONST 
    0x37a2: JUMPI v379f(0x37ac), v379e

    Begin block 0x37a3
    prev=[0x3798], succ=[]
    =================================
    0x37a3: v37a3 = RETURNDATASIZE 
    0x37a4: v37a4(0x0) = CONST 
    0x37a7: RETURNDATACOPY v37a4(0x0), v37a4(0x0), v37a3
    0x37a8: v37a8 = RETURNDATASIZE 
    0x37a9: v37a9(0x0) = CONST 
    0x37ab: REVERT v37a9(0x0), v37a8

    Begin block 0x37ac
    prev=[0x3798], succ=[0x3820, 0x3824]
    =================================
    0x37af: v37af(0x40) = CONST 
    0x37b2: v37b2 = MLOAD v37af(0x40)
    0x37b3: v37b3(0x9248019e00000000000000000000000000000000000000000000000000000000) = CONST 
    0x37d5: MSTORE v37b2, v37b3(0x9248019e00000000000000000000000000000000000000000000000000000000)
    0x37d6: v37d6(0x1) = CONST 
    0x37d8: v37d8(0xa0) = CONST 
    0x37da: v37da(0x2) = CONST 
    0x37dc: v37dc(0x10000000000000000000000000000000000000000) = EXP v37da(0x2), v37d8(0xa0)
    0x37dd: v37dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v37dc(0x10000000000000000000000000000000000000000), v37d6(0x1)
    0x37e0: v37e0 = AND v37dd(0xffffffffffffffffffffffffffffffffffffffff), v370earg1
    0x37e1: v37e1(0x4) = CONST 
    0x37e4: v37e4 = ADD v37b2, v37e1(0x4)
    0x37e5: MSTORE v37e4, v37e0
    0x37e6: v37e6(0xffffffffffffffff) = CONST 
    0x37f0: v37f0 = AND v370earg0, v37e6(0xffffffffffffffff)
    0x37f1: v37f1(0x24) = CONST 
    0x37f4: v37f4 = ADD v37b2, v37f1(0x24)
    0x37f5: MSTORE v37f4, v37f0
    0x37f7: v37f7 = MLOAD v37af(0x40)
    0x37fa: v37fa = AND v376f, v37dd(0xffffffffffffffffffffffffffffffffffffffff)
    0x37fd: v37fd(0x9248019e) = CONST 
    0x3804: v3804(0x44) = CONST 
    0x3808: v3808 = ADD v37b2, v3804(0x44)
    0x380a: v380a(0x0) = CONST 
    0x3812: v3812 = SUB v37b2, v37f7
    0x3813: v3813 = ADD v3812, v3804(0x44)
    0x3818: v3818 = EXTCODESIZE v37fa
    0x3819: v3819 = ISZERO v3818
    0x381b: v381b = ISZERO v3819
    0x381c: v381c(0x3824) = CONST 
    0x381f: JUMPI v381c(0x3824), v381b

    Begin block 0x3820
    prev=[0x37ac], succ=[]
    =================================
    0x3820: v3820(0x0) = CONST 
    0x3823: REVERT v3820(0x0), v3820(0x0)

    Begin block 0x3824
    prev=[0x37ac], succ=[0x382f, 0x3838]
    =================================
    0x3826: v3826 = GAS 
    0x3827: v3827 = CALL v3826, v37fa, v380a(0x0), v37f7, v3813, v37f7, v380a(0x0)
    0x3828: v3828 = ISZERO v3827
    0x382a: v382a = ISZERO v3828
    0x382b: v382b(0x3838) = CONST 
    0x382e: JUMPI v382b(0x3838), v382a

    Begin block 0x382f
    prev=[0x3824], succ=[]
    =================================
    0x382f: v382f = RETURNDATASIZE 
    0x3830: v3830(0x0) = CONST 
    0x3833: RETURNDATACOPY v3830(0x0), v3830(0x0), v382f
    0x3834: v3834 = RETURNDATASIZE 
    0x3835: v3835(0x0) = CONST 
    0x3837: REVERT v3835(0x0), v3834

    Begin block 0x3838
    prev=[0x3824], succ=[]
    =================================
    0x383f: v383f(0x1) = CONST 
    0x3841: v3841(0xa0) = CONST 
    0x3843: v3843(0x2) = CONST 
    0x3845: v3845(0x10000000000000000000000000000000000000000) = EXP v3843(0x2), v3841(0xa0)
    0x3846: v3846(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3845(0x10000000000000000000000000000000000000000), v383f(0x1)
    0x3847: v3847 = AND v3846(0xffffffffffffffffffffffffffffffffffffffff), v370earg1
    0x3849: v3849(0x1) = CONST 
    0x384b: v384b(0xa0) = CONST 
    0x384d: v384d(0x2) = CONST 
    0x384f: v384f(0x10000000000000000000000000000000000000000) = EXP v384d(0x2), v384b(0xa0)
    0x3850: v3850(0xffffffffffffffffffffffffffffffffffffffff) = SUB v384f(0x10000000000000000000000000000000000000000), v3849(0x1)
    0x3851: v3851 = AND v3850(0xffffffffffffffffffffffffffffffffffffffff), v370earg2
    0x3852: v3852(0x0) = CONST 
    0x3855: v3855 = MLOAD v3852(0x0)
    0x3856: v3856(0x20) = CONST 
    0x3858: v3858(0x4046) = CONST 
    0x3860: MSTORE v3852(0x0), v3855
    0x3861: v3861(0x40) = CONST 
    0x3863: v3863 = MLOAD v3861(0x40)
    0x3864: v3864(0x40) = CONST 
    0x3866: v3866 = MLOAD v3864(0x40)
    0x3869: v3869 = SUB v3863, v3866
    0x386b: LOG4 v3866, v3869, v1e0c16(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v3851, v3847, v370earg0
    0x3870: RETURNPRIVATE v370earg3
    0x1e0c16: v1e0c16(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

}

function getApproved(uint256)() public {
    Begin block 0x387
    prev=[], succ=[0x38f, 0x393]
    =================================
    0x388: v388 = CALLVALUE 
    0x38a: v38a = ISZERO v388
    0x38b: v38b(0x393) = CONST 
    0x38e: JUMPI v38b(0x393), v38a

    Begin block 0x38f
    prev=[0x387], succ=[]
    =================================
    0x38f: v38f(0x0) = CONST 
    0x392: REVERT v38f(0x0), v38f(0x0)

    Begin block 0x393
    prev=[0x387], succ=[0x55546]
    =================================
    0x395: v395(0x55546) = CONST 
    0x398: v398(0x4) = CONST 
    0x39a: v39a = CALLDATALOAD v398(0x4)
    0x39b: v39b(0xe94) = CONST 
    0x39e: v39e_0 = CALLPRIVATE v39b(0xe94), v39a, v395(0x55546)

    Begin block 0x55546
    prev=[0x393], succ=[]
    =================================
    0x55547: v55547(0x40) = CONST 
    0x5554a: v5554a = MLOAD v55547(0x40)
    0x5554b: v5554b(0x1) = CONST 
    0x5554d: v5554d(0xa0) = CONST 
    0x5554f: v5554f(0x2) = CONST 
    0x55551: v55551(0x10000000000000000000000000000000000000000) = EXP v5554f(0x2), v5554d(0xa0)
    0x55552: v55552(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55551(0x10000000000000000000000000000000000000000), v5554b(0x1)
    0x55555: v55555 = AND v39e_0, v55552(0xffffffffffffffffffffffffffffffffffffffff)
    0x55557: MSTORE v5554a, v55555
    0x55558: v55558 = MLOAD v55547(0x40)
    0x5555c: v5555c = SUB v5554a, v55558
    0x5555d: v5555d(0x20) = CONST 
    0x5555f: v5555f = ADD v5555d(0x20), v5555c
    0x55561: RETURN v55558, v5555f

}

function 0x3871(v3871arg0, v3871arg1, v3871arg2, v3871arg3, v3871arg4) private {
    Begin block 0x3871
    prev=[], succ=[0x387b]
    =================================
    0x3872: v3872(0x0) = CONST 
    0x3874: v3874(0x387b) = CONST 
    0x3877: v3877(0x3ee1) = CONST 
    0x387a: v387a_0 = CALLPRIVATE v3877(0x3ee1), v3874(0x387b)

    Begin block 0x387b
    prev=[0x3871], succ=[0x38d8, 0x38dc]
    =================================
    0x387c: v387c(0x3) = CONST 
    0x387e: v387e = SLOAD v387c(0x3)
    0x387f: v387f(0x40) = CONST 
    0x3882: v3882 = MLOAD v387f(0x40)
    0x3883: v3883(0xe5) = CONST 
    0x3885: v3885(0x2) = CONST 
    0x3887: v3887(0x2000000000000000000000000000000000000000000000000000000000) = EXP v3885(0x2), v3883(0xe5)
    0x3888: v3888(0x390123) = CONST 
    0x388c: v388c(0x720246000000000000000000000000000000000000000000000000000000000) = MUL v3888(0x390123), v3887(0x2000000000000000000000000000000000000000000000000000000000)
    0x388e: MSTORE v3882, v388c(0x720246000000000000000000000000000000000000000000000000000000000)
    0x388f: v388f(0xffffffffffffffff) = CONST 
    0x3899: v3899 = AND v3871arg1, v388f(0xffffffffffffffff)
    0x389a: v389a(0x4) = CONST 
    0x389d: v389d = ADD v3882, v389a(0x4)
    0x389e: MSTORE v389d, v3899
    0x38a0: v38a0 = MLOAD v387f(0x40)
    0x38a1: v38a1(0x100) = CONST 
    0x38a6: v38a6 = DIV v387e, v38a1(0x100)
    0x38a7: v38a7(0x1) = CONST 
    0x38a9: v38a9(0xa0) = CONST 
    0x38ab: v38ab(0x2) = CONST 
    0x38ad: v38ad(0x10000000000000000000000000000000000000000) = EXP v38ab(0x2), v38a9(0xa0)
    0x38ae: v38ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v38ad(0x10000000000000000000000000000000000000000), v38a7(0x1)
    0x38af: v38af = AND v38ae(0xffffffffffffffffffffffffffffffffffffffff), v38a6
    0x38b2: v38b2(0x0) = CONST 
    0x38b7: v38b7(0x7202460) = CONST 
    0x38bd: v38bd(0x24) = CONST 
    0x38c1: v38c1 = ADD v3882, v38bd(0x24)
    0x38c3: v38c3(0xe0) = CONST 
    0x38ca: v38ca = SUB v3882, v38a0
    0x38cb: v38cb = ADD v38ca, v38bd(0x24)
    0x38d0: v38d0 = EXTCODESIZE v38af
    0x38d1: v38d1 = ISZERO v38d0
    0x38d3: v38d3 = ISZERO v38d1
    0x38d4: v38d4(0x38dc) = CONST 
    0x38d7: JUMPI v38d4(0x38dc), v38d3

    Begin block 0x38d8
    prev=[0x387b], succ=[]
    =================================
    0x38d8: v38d8(0x0) = CONST 
    0x38db: REVERT v38d8(0x0), v38d8(0x0)

    Begin block 0x38dc
    prev=[0x387b], succ=[0x38e7, 0x38f0]
    =================================
    0x38de: v38de = GAS 
    0x38df: v38df = CALL v38de, v38af, v38b2(0x0), v38a0, v38cb, v38a0, v38c3(0xe0)
    0x38e0: v38e0 = ISZERO v38df
    0x38e2: v38e2 = ISZERO v38e0
    0x38e3: v38e3(0x38f0) = CONST 
    0x38e6: JUMPI v38e3(0x38f0), v38e2

    Begin block 0x38e7
    prev=[0x38dc], succ=[]
    =================================
    0x38e7: v38e7 = RETURNDATASIZE 
    0x38e8: v38e8(0x0) = CONST 
    0x38eb: RETURNDATACOPY v38e8(0x0), v38e8(0x0), v38e7
    0x38ec: v38ec = RETURNDATASIZE 
    0x38ed: v38ed(0x0) = CONST 
    0x38ef: REVERT v38ed(0x0), v38ec

    Begin block 0x38f0
    prev=[0x38dc], succ=[0x3902, 0x3906]
    =================================
    0x38f5: v38f5(0x40) = CONST 
    0x38f7: v38f7 = MLOAD v38f5(0x40)
    0x38f8: v38f8 = RETURNDATASIZE 
    0x38f9: v38f9(0xe0) = CONST 
    0x38fc: v38fc = LT v38f8, v38f9(0xe0)
    0x38fd: v38fd = ISZERO v38fc
    0x38fe: v38fe(0x3906) = CONST 
    0x3901: JUMPI v38fe(0x3906), v38fd

    Begin block 0x3902
    prev=[0x38f0], succ=[]
    =================================
    0x3902: v3902(0x0) = CONST 
    0x3905: REVERT v3902(0x0), v3902(0x0)

    Begin block 0x3906
    prev=[0x38f0], succ=[0x3976, 0x397a]
    =================================
    0x3909: v3909 = MLOAD v38f7
    0x390a: v390a(0x20) = CONST 
    0x390e: v390e = ADD v38f7, v390a(0x20)
    0x390f: v390f = MLOAD v390e
    0x3910: v3910(0x40) = CONST 
    0x3914: v3914 = ADD v38f7, v3910(0x40)
    0x3915: v3915 = MLOAD v3914
    0x3916: v3916(0x60) = CONST 
    0x3919: v3919 = ADD v38f7, v3916(0x60)
    0x391a: v391a = MLOAD v3919
    0x391b: v391b(0x80) = CONST 
    0x391f: v391f = ADD v38f7, v391b(0x80)
    0x3920: v3920 = MLOAD v391f
    0x3921: v3921(0xa0) = CONST 
    0x3925: v3925 = ADD v38f7, v3921(0xa0)
    0x3926: v3926 = MLOAD v3925
    0x3927: v3927(0xc0) = CONST 
    0x392b: v392b = ADD v3927(0xc0), v38f7
    0x392c: v392c = MLOAD v392b
    0x392d: v392d(0xe0) = CONST 
    0x3930: v3930 = ADD v387a_0, v392d(0xe0)
    0x3931: MSTORE v3930, v392c
    0x3932: v3932(0xffffffff) = CONST 
    0x3939: v3939 = AND v3932(0xffffffff), v3926
    0x393c: v393c = ADD v387a_0, v3927(0xc0)
    0x3940: MSTORE v393c, v3939
    0x3943: v3943 = AND v3932(0xffffffff), v3920
    0x3946: v3946 = ADD v387a_0, v3921(0xa0)
    0x3947: MSTORE v3946, v3943
    0x394a: v394a = AND v3932(0xffffffff), v391a
    0x394d: v394d = ADD v387a_0, v391b(0x80)
    0x394e: MSTORE v394d, v394a
    0x394f: v394f(0x1) = CONST 
    0x3951: v3951(0xa0) = CONST 
    0x3953: v3953(0x2) = CONST 
    0x3955: v3955(0x10000000000000000000000000000000000000000) = EXP v3953(0x2), v3951(0xa0)
    0x3956: v3956(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3955(0x10000000000000000000000000000000000000000), v394f(0x1)
    0x3957: v3957 = AND v3956(0xffffffffffffffffffffffffffffffffffffffff), v3915
    0x395a: v395a = ADD v387a_0, v3910(0x40)
    0x395d: MSTORE v395a, v3957
    0x395f: v395f = AND v3932(0xffffffff), v390f
    0x3962: v3962 = ADD v387a_0, v390a(0x20)
    0x3963: MSTORE v3962, v395f
    0x3964: v3964(0xffffffffffffffff) = CONST 
    0x396d: v396d = AND v3964(0xffffffffffffffff), v3909
    0x396f: MSTORE v387a_0, v396d
    0x3970: v3970 = ISZERO v3957
    0x3971: v3971 = ISZERO v3970
    0x3972: v3972(0x397a) = CONST 
    0x3975: JUMPI v3972(0x397a), v3971

    Begin block 0x3976
    prev=[0x3906], succ=[]
    =================================
    0x3976: v3976(0x0) = CONST 
    0x3979: REVERT v3976(0x0), v3976(0x0)

    Begin block 0x397a
    prev=[0x3906], succ=[0x3988]
    =================================
    0x397b: v397b(0x3988) = CONST 
    0x3980: v3980(0x40) = CONST 
    0x3982: v3982 = ADD v3980(0x40), v387a_0
    0x3983: v3983 = MLOAD v3982
    0x3984: v3984(0x356c) = CONST 
    0x3987: CALLPRIVATE v3984(0x356c), v3983, v3871arg1, v397b(0x3988)

    Begin block 0x3988
    prev=[0x397a], succ=[0x39a8, 0x39ac]
    =================================
    0x398a: v398a(0x1) = CONST 
    0x398c: v398c(0xa0) = CONST 
    0x398e: v398e(0x2) = CONST 
    0x3990: v3990(0x10000000000000000000000000000000000000000) = EXP v398e(0x2), v398c(0xa0)
    0x3991: v3991(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3990(0x10000000000000000000000000000000000000000), v398a(0x1)
    0x3992: v3992 = AND v3991(0xffffffffffffffffffffffffffffffffffffffff), v3871arg3
    0x3994: v3994(0x40) = CONST 
    0x3996: v3996 = ADD v3994(0x40), v387a_0
    0x3997: v3997 = MLOAD v3996
    0x3998: v3998(0x1) = CONST 
    0x399a: v399a(0xa0) = CONST 
    0x399c: v399c(0x2) = CONST 
    0x399e: v399e(0x10000000000000000000000000000000000000000) = EXP v399c(0x2), v399a(0xa0)
    0x399f: v399f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v399e(0x10000000000000000000000000000000000000000), v3998(0x1)
    0x39a0: v39a0 = AND v399f(0xffffffffffffffffffffffffffffffffffffffff), v3997
    0x39a1: v39a1 = EQ v39a0, v3992
    0x39a2: v39a2 = ISZERO v39a1
    0x39a3: v39a3 = ISZERO v39a2
    0x39a4: v39a4(0x39ac) = CONST 
    0x39a7: JUMPI v39a4(0x39ac), v39a3

    Begin block 0x39a8
    prev=[0x3988], succ=[]
    =================================
    0x39a8: v39a8(0x0) = CONST 
    0x39ab: REVERT v39a8(0x0), v39a8(0x0)

    Begin block 0x39ac
    prev=[0x3988], succ=[0x39bd, 0x39c1]
    =================================
    0x39ad: v39ad(0x1) = CONST 
    0x39af: v39af(0xa0) = CONST 
    0x39b1: v39b1(0x2) = CONST 
    0x39b3: v39b3(0x10000000000000000000000000000000000000000) = EXP v39b1(0x2), v39af(0xa0)
    0x39b4: v39b4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v39b3(0x10000000000000000000000000000000000000000), v39ad(0x1)
    0x39b6: v39b6 = AND v3871arg2, v39b4(0xffffffffffffffffffffffffffffffffffffffff)
    0x39b7: v39b7 = ISZERO v39b6
    0x39b8: v39b8 = ISZERO v39b7
    0x39b9: v39b9(0x39c1) = CONST 
    0x39bc: JUMPI v39b9(0x39c1), v39b8

    Begin block 0x39bd
    prev=[0x39ac], succ=[]
    =================================
    0x39bd: v39bd(0x0) = CONST 
    0x39c0: REVERT v39bd(0x0), v39bd(0x0)

    Begin block 0x39c1
    prev=[0x39ac], succ=[0x39d0]
    =================================
    0x39c2: v39c2(0x39d0) = CONST 
    0x39c6: v39c6(0x40) = CONST 
    0x39c8: v39c8 = ADD v39c6(0x40), v387a_0
    0x39c9: v39c9 = MLOAD v39c8
    0x39cc: v39cc(0x370e) = CONST 
    0x39cf: CALLPRIVATE v39cc(0x370e), v3871arg1, v3871arg2, v39c9, v39c2(0x39d0)

    Begin block 0x39d0
    prev=[0x39c1], succ=[0x3bda]
    =================================
    0x39d1: v39d1(0x39e2) = CONST 
    0x39d5: v39d5(0x1) = CONST 
    0x39d7: v39d7(0xa0) = CONST 
    0x39d9: v39d9(0x2) = CONST 
    0x39db: v39db(0x10000000000000000000000000000000000000000) = EXP v39d9(0x2), v39d7(0xa0)
    0x39dc: v39dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v39db(0x10000000000000000000000000000000000000000), v39d5(0x1)
    0x39dd: v39dd = AND v39dc(0xffffffffffffffffffffffffffffffffffffffff), v3871arg2
    0x39de: v39de(0x3bda) = CONST 
    0x39e1: JUMP v39de(0x3bda)

    Begin block 0x3bda
    prev=[0x39d0], succ=[0x39e2]
    =================================
    0x3bdb: v3bdb(0x0) = CONST 
    0x3bde: v3bde = EXTCODESIZE v39dd
    0x3bdf: v3bdf = GT v3bde, v3bdb(0x0)
    0x3be1: JUMP v39d1(0x39e2)

    Begin block 0x39e2
    prev=[0x3bda], succ=[0x39e8, 0xb59d2]
    =================================
    0x39e3: v39e3 = ISZERO v3bdf
    0x39e4: v39e4(0xb59d2) = CONST 
    0x39e7: JUMPI v39e4(0xb59d2), v39e3

    Begin block 0x39e8
    prev=[0x39e2], succ=[0x3a62]
    =================================
    0x39e8: v39e8(0x40) = CONST 
    0x39ea: v39ea = MLOAD v39e8(0x40)
    0x39eb: v39eb(0x150b7a0200000000000000000000000000000000000000000000000000000000) = CONST 
    0x3a0d: MSTORE v39ea, v39eb(0x150b7a0200000000000000000000000000000000000000000000000000000000)
    0x3a0e: v3a0e = CALLER 
    0x3a0f: v3a0f(0x4) = CONST 
    0x3a12: v3a12 = ADD v39ea, v3a0f(0x4)
    0x3a15: MSTORE v3a12, v3a0e
    0x3a16: v3a16(0x1) = CONST 
    0x3a18: v3a18(0xa0) = CONST 
    0x3a1a: v3a1a(0x2) = CONST 
    0x3a1c: v3a1c(0x10000000000000000000000000000000000000000) = EXP v3a1a(0x2), v3a18(0xa0)
    0x3a1d: v3a1d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a1c(0x10000000000000000000000000000000000000000), v3a16(0x1)
    0x3a20: v3a20 = AND v3a1d(0xffffffffffffffffffffffffffffffffffffffff), v3871arg3
    0x3a21: v3a21(0x24) = CONST 
    0x3a24: v3a24 = ADD v39ea, v3a21(0x24)
    0x3a25: MSTORE v3a24, v3a20
    0x3a26: v3a26(0x44) = CONST 
    0x3a29: v3a29 = ADD v39ea, v3a26(0x44)
    0x3a2c: MSTORE v3a29, v3871arg1
    0x3a2d: v3a2d(0x80) = CONST 
    0x3a2f: v3a2f(0x64) = CONST 
    0x3a32: v3a32 = ADD v39ea, v3a2f(0x64)
    0x3a35: MSTORE v3a32, v3a2d(0x80)
    0x3a37: v3a37 = MLOAD v3871arg0
    0x3a38: v3a38(0x84) = CONST 
    0x3a3b: v3a3b = ADD v39ea, v3a38(0x84)
    0x3a3c: MSTORE v3a3b, v3a37
    0x3a3e: v3a3e = MLOAD v3871arg0
    0x3a41: v3a41 = AND v3871arg2, v3a1d(0xffffffffffffffffffffffffffffffffffffffff)
    0x3a43: v3a43(0x150b7a02) = CONST 
    0x3a52: v3a52(0xa4) = CONST 
    0x3a56: v3a56 = ADD v39ea, v3a52(0xa4)
    0x3a58: v3a58(0x20) = CONST 
    0x3a5b: v3a5b = ADD v3871arg0, v3a58(0x20)
    0x3a60: v3a60(0x0) = CONST 
    0x2391c: v2391c(0x3a62) = CONST 
    0x2393c: JUMP v2391c(0x3a62)

    Begin block 0x3a62
    prev=[0x39e8, 0x3a6b], succ=[0x3a6b, 0x3a7a]
    =================================
    0x3a62_0x0: v3a62_0 = PHI v3a60(0x0), v3a75
    0x3a65: v3a65 = LT v3a62_0, v3a3e
    0x3a66: v3a66 = ISZERO v3a65
    0x3a67: v3a67(0x3a7a) = CONST 
    0x3a6a: JUMPI v3a67(0x3a7a), v3a66

    Begin block 0x3a6b
    prev=[0x3a62], succ=[0x3a62]
    =================================
    0x3a6b_0x0: v3a6b_0 = PHI v3a60(0x0), v3a75
    0x3a6d: v3a6d = ADD v3a6b_0, v3a5b
    0x3a6e: v3a6e = MLOAD v3a6d
    0x3a71: v3a71 = ADD v3a6b_0, v3a56
    0x3a72: MSTORE v3a71, v3a6e
    0x3a73: v3a73(0x20) = CONST 
    0x3a75: v3a75 = ADD v3a73(0x20), v3a6b_0
    0x3a76: v3a76(0x3a62) = CONST 
    0x3a79: JUMP v3a76(0x3a62)

    Begin block 0x3a7a
    prev=[0x3a62], succ=[0x3a8e, 0x3aa7]
    =================================
    0x3a83: v3a83 = ADD v3a3e, v3a56
    0x3a85: v3a85(0x1f) = CONST 
    0x3a87: v3a87 = AND v3a85(0x1f), v3a3e
    0x3a89: v3a89 = ISZERO v3a87
    0x3a8a: v3a8a(0x3aa7) = CONST 
    0x3a8d: JUMPI v3a8a(0x3aa7), v3a89

    Begin block 0x3a8e
    prev=[0x3a7a], succ=[0x3aa7]
    =================================
    0x3a90: v3a90 = SUB v3a83, v3a87
    0x3a92: v3a92 = MLOAD v3a90
    0x3a93: v3a93(0x1) = CONST 
    0x3a96: v3a96(0x20) = CONST 
    0x3a98: v3a98 = SUB v3a96(0x20), v3a87
    0x3a99: v3a99(0x100) = CONST 
    0x3a9c: v3a9c = EXP v3a99(0x100), v3a98
    0x3a9d: v3a9d = SUB v3a9c, v3a93(0x1)
    0x3a9e: v3a9e = NOT v3a9d
    0x3a9f: v3a9f = AND v3a9e, v3a92
    0x3aa1: MSTORE v3a90, v3a9f
    0x3aa2: v3aa2(0x20) = CONST 
    0x3aa4: v3aa4 = ADD v3aa2(0x20), v3a90
    0x2431c: v2431c(0x3aa7) = CONST 
    0x2433c: JUMP v2431c(0x3aa7)

    Begin block 0x3aa7
    prev=[0x3a7a, 0x3a8e], succ=[0x3ac5, 0x3ac9]
    =================================
    0x3aa7_0x1: v3aa7_1 = PHI v3a83, v3aa4
    0x3ab0: v3ab0(0x20) = CONST 
    0x3ab2: v3ab2(0x40) = CONST 
    0x3ab4: v3ab4 = MLOAD v3ab2(0x40)
    0x3ab7: v3ab7 = SUB v3aa7_1, v3ab4
    0x3ab9: v3ab9(0x0) = CONST 
    0x3abd: v3abd = EXTCODESIZE v3a41
    0x3abe: v3abe = ISZERO v3abd
    0x3ac0: v3ac0 = ISZERO v3abe
    0x3ac1: v3ac1(0x3ac9) = CONST 
    0x3ac4: JUMPI v3ac1(0x3ac9), v3ac0

    Begin block 0x3ac5
    prev=[0x3aa7], succ=[]
    =================================
    0x3ac5: v3ac5(0x0) = CONST 
    0x3ac8: REVERT v3ac5(0x0), v3ac5(0x0)

    Begin block 0x3ac9
    prev=[0x3aa7], succ=[0x3ad4, 0x3add]
    =================================
    0x3acb: v3acb = GAS 
    0x3acc: v3acc = CALL v3acb, v3a41, v3ab9(0x0), v3ab4, v3ab7, v3ab4, v3ab0(0x20)
    0x3acd: v3acd = ISZERO v3acc
    0x3acf: v3acf = ISZERO v3acd
    0x3ad0: v3ad0(0x3add) = CONST 
    0x3ad3: JUMPI v3ad0(0x3add), v3acf

    Begin block 0x3ad4
    prev=[0x3ac9], succ=[]
    =================================
    0x3ad4: v3ad4 = RETURNDATASIZE 
    0x3ad5: v3ad5(0x0) = CONST 
    0x3ad8: RETURNDATACOPY v3ad5(0x0), v3ad5(0x0), v3ad4
    0x3ad9: v3ad9 = RETURNDATASIZE 
    0x3ada: v3ada(0x0) = CONST 
    0x3adc: REVERT v3ada(0x0), v3ad9

    Begin block 0x3add
    prev=[0x3ac9], succ=[0x3aef, 0x3af3]
    =================================
    0x3ae2: v3ae2(0x40) = CONST 
    0x3ae4: v3ae4 = MLOAD v3ae2(0x40)
    0x3ae5: v3ae5 = RETURNDATASIZE 
    0x3ae6: v3ae6(0x20) = CONST 
    0x3ae9: v3ae9 = LT v3ae5, v3ae6(0x20)
    0x3aea: v3aea = ISZERO v3ae9
    0x3aeb: v3aeb(0x3af3) = CONST 
    0x3aee: JUMPI v3aeb(0x3af3), v3aea

    Begin block 0x3aef
    prev=[0x3add], succ=[]
    =================================
    0x3aef: v3aef(0x0) = CONST 
    0x3af2: REVERT v3aef(0x0), v3aef(0x0)

    Begin block 0x3af3
    prev=[0x3add], succ=[0x3b3e, 0xb59fa]
    =================================
    0x3af5: v3af5 = MLOAD v3ae4
    0x3af8: v3af8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b15: v3b15(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v3af8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x3b17: v3b17 = AND v3af5, v3b15(0xffffffff00000000000000000000000000000000000000000000000000000000)
    0x3b18: v3b18(0x150b7a0200000000000000000000000000000000000000000000000000000000) = CONST 
    0x3b39: v3b39 = EQ v3b18(0x150b7a0200000000000000000000000000000000000000000000000000000000), v3b17
    0x3b3a: v3b3a(0xb59fa) = CONST 
    0x3b3d: JUMPI v3b3a(0xb59fa), v3b39

    Begin block 0x3b3e
    prev=[0x3af3], succ=[]
    =================================
    0x3b3e: v3b3e(0x0) = CONST 
    0x3b41: REVERT v3b3e(0x0), v3b3e(0x0)

    Begin block 0xb59fa
    prev=[0x3af3], succ=[]
    =================================
    0xb5a02: RETURNPRIVATE v3871arg4

    Begin block 0xb59d2
    prev=[0x39e2], succ=[]
    =================================
    0xb59da: RETURNPRIVATE v3871arg4

}

function 0x3b4b(v3b4barg0, v3b4barg1) private {
    Begin block 0x3b4b
    prev=[], succ=[0x3b69, 0xb5a22]
    =================================
    0x3b4c: v3b4c(0x0) = CONST 
    0x3b50: MSTORE v3b4c(0x0), v3b4barg0
    0x3b51: v3b51(0x6) = CONST 
    0x3b53: v3b53(0x20) = CONST 
    0x3b55: MSTORE v3b53(0x20), v3b51(0x6)
    0x3b56: v3b56(0x40) = CONST 
    0x3b59: v3b59 = SHA3 v3b4c(0x0), v3b56(0x40)
    0x3b5a: v3b5a = SLOAD v3b59
    0x3b5b: v3b5b(0x1) = CONST 
    0x3b5d: v3b5d(0xa0) = CONST 
    0x3b5f: v3b5f(0x2) = CONST 
    0x3b61: v3b61(0x10000000000000000000000000000000000000000) = EXP v3b5f(0x2), v3b5d(0xa0)
    0x3b62: v3b62(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3b61(0x10000000000000000000000000000000000000000), v3b5b(0x1)
    0x3b63: v3b63 = AND v3b62(0xffffffffffffffffffffffffffffffffffffffff), v3b5a
    0x3b64: v3b64 = ISZERO v3b63
    0x3b65: v3b65(0xb5a22) = CONST 
    0x3b68: JUMPI v3b65(0xb5a22), v3b64

    Begin block 0x3b69
    prev=[0x3b4b], succ=[]
    =================================
    0x3b69: v3b69(0x0) = CONST 
    0x3b6d: MSTORE v3b69(0x0), v3b4barg0
    0x3b6e: v3b6e(0x6) = CONST 
    0x3b70: v3b70(0x20) = CONST 
    0x3b72: MSTORE v3b70(0x20), v3b6e(0x6)
    0x3b73: v3b73(0x40) = CONST 
    0x3b76: v3b76 = SHA3 v3b69(0x0), v3b73(0x40)
    0x3b78: v3b78 = SLOAD v3b76
    0x3b79: v3b79(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b8e: v3b8e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v3b79(0xffffffffffffffffffffffffffffffffffffffff)
    0x3b8f: v3b8f = AND v3b8e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v3b78
    0x3b91: SSTORE v3b76, v3b8f
    0x3b92: RETURNPRIVATE v3b4barg1

    Begin block 0xb5a22
    prev=[0x3b4b], succ=[]
    =================================
    0xb5a24: RETURNPRIVATE v3b4barg1

}

function 0x3b93(v3b93arg0, v3b93arg1) private {
    Begin block 0x3b93
    prev=[], succ=[0x3be2]
    =================================
    0x3b94: v3b94(0x3b9c) = CONST 
    0x3b98: v3b98(0x3be2) = CONST 
    0x3b9b: JUMP v3b98(0x3be2)

    Begin block 0x3be2
    prev=[0x3b93], succ=[0x3bec]
    =================================
    0x3be3: v3be3(0x0) = CONST 
    0x3be5: v3be5(0x3bec) = CONST 
    0x3be8: v3be8(0x3ee1) = CONST 
    0x3beb: v3beb_0 = CALLPRIVATE v3be8(0x3ee1), v3be5(0x3bec)

    Begin block 0x3bec
    prev=[0x3be2], succ=[0x3bf8]
    =================================
    0x3bed: v3bed(0x0) = CONST 
    0x3bf0: v3bf0(0x3bf8) = CONST 
    0x3bf4: v3bf4(0x3b4b) = CONST 
    0x3bf7: CALLPRIVATE v3bf4(0x3b4b), v3b93arg0, v3bf0(0x3bf8)

    Begin block 0x3bf8
    prev=[0x3bec], succ=[0x3c54, 0x3c58]
    =================================
    0x3bf9: v3bf9(0x3) = CONST 
    0x3bfb: v3bfb = SLOAD v3bf9(0x3)
    0x3bfc: v3bfc(0x40) = CONST 
    0x3bff: v3bff = MLOAD v3bfc(0x40)
    0x3c00: v3c00(0xe5) = CONST 
    0x3c02: v3c02(0x2) = CONST 
    0x3c04: v3c04(0x2000000000000000000000000000000000000000000000000000000000) = EXP v3c02(0x2), v3c00(0xe5)
    0x3c05: v3c05(0x390123) = CONST 
    0x3c09: v3c09(0x720246000000000000000000000000000000000000000000000000000000000) = MUL v3c05(0x390123), v3c04(0x2000000000000000000000000000000000000000000000000000000000)
    0x3c0b: MSTORE v3bff, v3c09(0x720246000000000000000000000000000000000000000000000000000000000)
    0x3c0c: v3c0c(0xffffffffffffffff) = CONST 
    0x3c16: v3c16 = AND v3b93arg0, v3c0c(0xffffffffffffffff)
    0x3c17: v3c17(0x4) = CONST 
    0x3c1a: v3c1a = ADD v3bff, v3c17(0x4)
    0x3c1b: MSTORE v3c1a, v3c16
    0x3c1d: v3c1d = MLOAD v3bfc(0x40)
    0x3c1e: v3c1e(0x100) = CONST 
    0x3c23: v3c23 = DIV v3bfb, v3c1e(0x100)
    0x3c24: v3c24(0x1) = CONST 
    0x3c26: v3c26(0xa0) = CONST 
    0x3c28: v3c28(0x2) = CONST 
    0x3c2a: v3c2a(0x10000000000000000000000000000000000000000) = EXP v3c28(0x2), v3c26(0xa0)
    0x3c2b: v3c2b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3c2a(0x10000000000000000000000000000000000000000), v3c24(0x1)
    0x3c2c: v3c2c = AND v3c2b(0xffffffffffffffffffffffffffffffffffffffff), v3c23
    0x3c31: v3c31(0x7202460) = CONST 
    0x3c37: v3c37(0x24) = CONST 
    0x3c3b: v3c3b = ADD v3bff, v3c37(0x24)
    0x3c3d: v3c3d(0xe0) = CONST 
    0x3c45: v3c45 = SUB v3bff, v3c1d
    0x3c46: v3c46 = ADD v3c45, v3c37(0x24)
    0x3c48: v3c48(0x0) = CONST 
    0x3c4c: v3c4c = EXTCODESIZE v3c2c
    0x3c4d: v3c4d = ISZERO v3c4c
    0x3c4f: v3c4f = ISZERO v3c4d
    0x3c50: v3c50(0x3c58) = CONST 
    0x3c53: JUMPI v3c50(0x3c58), v3c4f

    Begin block 0x3c54
    prev=[0x3bf8], succ=[]
    =================================
    0x3c54: v3c54(0x0) = CONST 
    0x3c57: REVERT v3c54(0x0), v3c54(0x0)

    Begin block 0x3c58
    prev=[0x3bf8], succ=[0x3c63, 0x3c6c]
    =================================
    0x3c5a: v3c5a = GAS 
    0x3c5b: v3c5b = CALL v3c5a, v3c2c, v3c48(0x0), v3c1d, v3c46, v3c1d, v3c3d(0xe0)
    0x3c5c: v3c5c = ISZERO v3c5b
    0x3c5e: v3c5e = ISZERO v3c5c
    0x3c5f: v3c5f(0x3c6c) = CONST 
    0x3c62: JUMPI v3c5f(0x3c6c), v3c5e

    Begin block 0x3c63
    prev=[0x3c58], succ=[]
    =================================
    0x3c63: v3c63 = RETURNDATASIZE 
    0x3c64: v3c64(0x0) = CONST 
    0x3c67: RETURNDATACOPY v3c64(0x0), v3c64(0x0), v3c63
    0x3c68: v3c68 = RETURNDATASIZE 
    0x3c69: v3c69(0x0) = CONST 
    0x3c6b: REVERT v3c69(0x0), v3c68

    Begin block 0x3c6c
    prev=[0x3c58], succ=[0x3c7e, 0x3c82]
    =================================
    0x3c71: v3c71(0x40) = CONST 
    0x3c73: v3c73 = MLOAD v3c71(0x40)
    0x3c74: v3c74 = RETURNDATASIZE 
    0x3c75: v3c75(0xe0) = CONST 
    0x3c78: v3c78 = LT v3c74, v3c75(0xe0)
    0x3c79: v3c79 = ISZERO v3c78
    0x3c7a: v3c7a(0x3c82) = CONST 
    0x3c7d: JUMPI v3c7a(0x3c82), v3c79

    Begin block 0x3c7e
    prev=[0x3c6c], succ=[]
    =================================
    0x3c7e: v3c7e(0x0) = CONST 
    0x3c81: REVERT v3c7e(0x0), v3c7e(0x0)

    Begin block 0x3c82
    prev=[0x3c6c], succ=[0x3cf2, 0x3cf6]
    =================================
    0x3c85: v3c85 = MLOAD v3c73
    0x3c86: v3c86(0x20) = CONST 
    0x3c8a: v3c8a = ADD v3c73, v3c86(0x20)
    0x3c8b: v3c8b = MLOAD v3c8a
    0x3c8c: v3c8c(0x40) = CONST 
    0x3c90: v3c90 = ADD v3c73, v3c8c(0x40)
    0x3c91: v3c91 = MLOAD v3c90
    0x3c92: v3c92(0x60) = CONST 
    0x3c95: v3c95 = ADD v3c73, v3c92(0x60)
    0x3c96: v3c96 = MLOAD v3c95
    0x3c97: v3c97(0x80) = CONST 
    0x3c9b: v3c9b = ADD v3c73, v3c97(0x80)
    0x3c9c: v3c9c = MLOAD v3c9b
    0x3c9d: v3c9d(0xa0) = CONST 
    0x3ca1: v3ca1 = ADD v3c73, v3c9d(0xa0)
    0x3ca2: v3ca2 = MLOAD v3ca1
    0x3ca3: v3ca3(0xc0) = CONST 
    0x3ca7: v3ca7 = ADD v3ca3(0xc0), v3c73
    0x3ca8: v3ca8 = MLOAD v3ca7
    0x3ca9: v3ca9(0xe0) = CONST 
    0x3cac: v3cac = ADD v3beb_0, v3ca9(0xe0)
    0x3cad: MSTORE v3cac, v3ca8
    0x3cae: v3cae(0xffffffff) = CONST 
    0x3cb5: v3cb5 = AND v3cae(0xffffffff), v3ca2
    0x3cb8: v3cb8 = ADD v3beb_0, v3ca3(0xc0)
    0x3cbc: MSTORE v3cb8, v3cb5
    0x3cbf: v3cbf = AND v3cae(0xffffffff), v3c9c
    0x3cc2: v3cc2 = ADD v3beb_0, v3c9d(0xa0)
    0x3cc3: MSTORE v3cc2, v3cbf
    0x3cc6: v3cc6 = AND v3cae(0xffffffff), v3c96
    0x3cc9: v3cc9 = ADD v3beb_0, v3c97(0x80)
    0x3cca: MSTORE v3cc9, v3cc6
    0x3ccb: v3ccb(0x1) = CONST 
    0x3ccd: v3ccd(0xa0) = CONST 
    0x3ccf: v3ccf(0x2) = CONST 
    0x3cd1: v3cd1(0x10000000000000000000000000000000000000000) = EXP v3ccf(0x2), v3ccd(0xa0)
    0x3cd2: v3cd2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3cd1(0x10000000000000000000000000000000000000000), v3ccb(0x1)
    0x3cd3: v3cd3 = AND v3cd2(0xffffffffffffffffffffffffffffffffffffffff), v3c91
    0x3cd6: v3cd6 = ADD v3beb_0, v3c8c(0x40)
    0x3cd9: MSTORE v3cd6, v3cd3
    0x3cdb: v3cdb = AND v3cae(0xffffffff), v3c8b
    0x3cde: v3cde = ADD v3beb_0, v3c86(0x20)
    0x3cdf: MSTORE v3cde, v3cdb
    0x3ce0: v3ce0(0xffffffffffffffff) = CONST 
    0x3ce9: v3ce9 = AND v3ce0(0xffffffffffffffff), v3c85
    0x3ceb: MSTORE v3beb_0, v3ce9
    0x3cec: v3cec = ISZERO v3cd3
    0x3ced: v3ced = ISZERO v3cec
    0x3cee: v3cee(0x3cf6) = CONST 
    0x3cf1: JUMPI v3cee(0x3cf6), v3ced

    Begin block 0x3cf2
    prev=[0x3c82], succ=[]
    =================================
    0x3cf2: v3cf2(0x0) = CONST 
    0x3cf5: REVERT v3cf2(0x0), v3cf2(0x0)

    Begin block 0x3cf6
    prev=[0x3c82], succ=[0x3d5d, 0x3d61]
    =================================
    0x3cf9: v3cf9(0x4) = CONST 
    0x3cfc: v3cfc = SLOAD v3cf9(0x4)
    0x3cfd: v3cfd(0x5) = CONST 
    0x3cff: v3cff = SLOAD v3cfd(0x5)
    0x3d01: v3d01 = MLOAD v3beb_0
    0x3d02: v3d02(0x40) = CONST 
    0x3d05: v3d05 = MLOAD v3d02(0x40)
    0x3d06: v3d06(0xe0) = CONST 
    0x3d08: v3d08(0x2) = CONST 
    0x3d0a: v3d0a(0x100000000000000000000000000000000000000000000000000000000) = EXP v3d08(0x2), v3d06(0xe0)
    0x3d0b: v3d0b(0x35f097f3) = CONST 
    0x3d10: v3d10(0x35f097f300000000000000000000000000000000000000000000000000000000) = MUL v3d0b(0x35f097f3), v3d0a(0x100000000000000000000000000000000000000000000000000000000)
    0x3d12: MSTORE v3d05, v3d10(0x35f097f300000000000000000000000000000000000000000000000000000000)
    0x3d13: v3d13(0xffffffffffffffff) = CONST 
    0x3d1e: v3d1e = AND v3d01, v3d13(0xffffffffffffffff)
    0x3d21: v3d21 = ADD v3d05, v3cf9(0x4)
    0x3d25: MSTORE v3d21, v3d1e
    0x3d27: v3d27 = MLOAD v3d02(0x40)
    0x3d28: v3d28(0x1) = CONST 
    0x3d2a: v3d2a(0xa0) = CONST 
    0x3d2c: v3d2c(0x2) = CONST 
    0x3d2e: v3d2e(0x10000000000000000000000000000000000000000) = EXP v3d2c(0x2), v3d2a(0xa0)
    0x3d2f: v3d2f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d2e(0x10000000000000000000000000000000000000000), v3d28(0x1)
    0x3d32: v3d32 = AND v3d2f(0xffffffffffffffffffffffffffffffffffffffff), v3cfc
    0x3d37: v3d37 = AND v3d2f(0xffffffffffffffffffffffffffffffffffffffff), v3cff
    0x3d3b: v3d3b(0x35f097f3) = CONST 
    0x3d41: v3d41(0x24) = CONST 
    0x3d45: v3d45 = ADD v3d05, v3d41(0x24)
    0x3d47: v3d47(0x20) = CONST 
    0x3d4e: v3d4e = SUB v3d05, v3d27
    0x3d4f: v3d4f = ADD v3d4e, v3d41(0x24)
    0x3d51: v3d51(0x0) = CONST 
    0x3d55: v3d55 = EXTCODESIZE v3d32
    0x3d56: v3d56 = ISZERO v3d55
    0x3d58: v3d58 = ISZERO v3d56
    0x3d59: v3d59(0x3d61) = CONST 
    0x3d5c: JUMPI v3d59(0x3d61), v3d58

    Begin block 0x3d5d
    prev=[0x3cf6], succ=[]
    =================================
    0x3d5d: v3d5d(0x0) = CONST 
    0x3d60: REVERT v3d5d(0x0), v3d5d(0x0)

    Begin block 0x3d61
    prev=[0x3cf6], succ=[0x3d6c, 0x3d75]
    =================================
    0x3d63: v3d63 = GAS 
    0x3d64: v3d64 = CALL v3d63, v3d32, v3d51(0x0), v3d27, v3d4f, v3d27, v3d47(0x20)
    0x3d65: v3d65 = ISZERO v3d64
    0x3d67: v3d67 = ISZERO v3d65
    0x3d68: v3d68(0x3d75) = CONST 
    0x3d6b: JUMPI v3d68(0x3d75), v3d67

    Begin block 0x3d6c
    prev=[0x3d61], succ=[]
    =================================
    0x3d6c: v3d6c = RETURNDATASIZE 
    0x3d6d: v3d6d(0x0) = CONST 
    0x3d70: RETURNDATACOPY v3d6d(0x0), v3d6d(0x0), v3d6c
    0x3d71: v3d71 = RETURNDATASIZE 
    0x3d72: v3d72(0x0) = CONST 
    0x3d74: REVERT v3d72(0x0), v3d71

    Begin block 0x3d75
    prev=[0x3d61], succ=[0x3d87, 0x3d8b]
    =================================
    0x3d7a: v3d7a(0x40) = CONST 
    0x3d7c: v3d7c = MLOAD v3d7a(0x40)
    0x3d7d: v3d7d = RETURNDATASIZE 
    0x3d7e: v3d7e(0x20) = CONST 
    0x3d81: v3d81 = LT v3d7d, v3d7e(0x20)
    0x3d82: v3d82 = ISZERO v3d81
    0x3d83: v3d83(0x3d8b) = CONST 
    0x3d86: JUMPI v3d83(0x3d8b), v3d82

    Begin block 0x3d87
    prev=[0x3d75], succ=[]
    =================================
    0x3d87: v3d87(0x0) = CONST 
    0x3d8a: REVERT v3d87(0x0), v3d87(0x0)

    Begin block 0x3d8b
    prev=[0x3d75], succ=[0x3d93, 0x3e17]
    =================================
    0x3d8d: v3d8d = MLOAD v3d7c
    0x3d8f: v3d8f(0x3e17) = CONST 
    0x3d92: JUMPI v3d8f(0x3e17), v3d8d

    Begin block 0x3d93
    prev=[0x3d8b], succ=[0x3de6, 0x3dea]
    =================================
    0x3d95: v3d95 = MLOAD v3beb_0
    0x3d96: v3d96(0x40) = CONST 
    0x3d99: v3d99 = MLOAD v3d96(0x40)
    0x3d9a: v3d9a(0xe2) = CONST 
    0x3d9c: v3d9c(0x2) = CONST 
    0x3d9e: v3d9e(0x400000000000000000000000000000000000000000000000000000000) = EXP v3d9c(0x2), v3d9a(0xe2)
    0x3d9f: v3d9f(0x2a11e9c7) = CONST 
    0x3da4: v3da4(0xa847a71c00000000000000000000000000000000000000000000000000000000) = MUL v3d9f(0x2a11e9c7), v3d9e(0x400000000000000000000000000000000000000000000000000000000)
    0x3da6: MSTORE v3d99, v3da4(0xa847a71c00000000000000000000000000000000000000000000000000000000)
    0x3da7: v3da7(0xffffffffffffffff) = CONST 
    0x3db2: v3db2 = AND v3d95, v3da7(0xffffffffffffffff)
    0x3db3: v3db3(0x4) = CONST 
    0x3db6: v3db6 = ADD v3d99, v3db3(0x4)
    0x3db7: MSTORE v3db6, v3db2
    0x3db8: v3db8 = MLOAD v3d96(0x40)
    0x3db9: v3db9(0x1) = CONST 
    0x3dbb: v3dbb(0xa0) = CONST 
    0x3dbd: v3dbd(0x2) = CONST 
    0x3dbf: v3dbf(0x10000000000000000000000000000000000000000) = EXP v3dbd(0x2), v3dbb(0xa0)
    0x3dc0: v3dc0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3dbf(0x10000000000000000000000000000000000000000), v3db9(0x1)
    0x3dc2: v3dc2 = AND v3d37, v3dc0(0xffffffffffffffffffffffffffffffffffffffff)
    0x3dc4: v3dc4(0xa847a71c) = CONST 
    0x3dca: v3dca(0x24) = CONST 
    0x3dce: v3dce = ADD v3d99, v3dca(0x24)
    0x3dd0: v3dd0(0x20) = CONST 
    0x3dd7: v3dd7 = SUB v3d99, v3db8
    0x3dd8: v3dd8 = ADD v3dd7, v3dca(0x24)
    0x3dda: v3dda(0x0) = CONST 
    0x3dde: v3dde = EXTCODESIZE v3dc2
    0x3ddf: v3ddf = ISZERO v3dde
    0x3de1: v3de1 = ISZERO v3ddf
    0x3de2: v3de2(0x3dea) = CONST 
    0x3de5: JUMPI v3de2(0x3dea), v3de1

    Begin block 0x3de6
    prev=[0x3d93], succ=[]
    =================================
    0x3de6: v3de6(0x0) = CONST 
    0x3de9: REVERT v3de6(0x0), v3de6(0x0)

    Begin block 0x3dea
    prev=[0x3d93], succ=[0x3df5, 0x3dfe]
    =================================
    0x3dec: v3dec = GAS 
    0x3ded: v3ded = CALL v3dec, v3dc2, v3dda(0x0), v3db8, v3dd8, v3db8, v3dd0(0x20)
    0x3dee: v3dee = ISZERO v3ded
    0x3df0: v3df0 = ISZERO v3dee
    0x3df1: v3df1(0x3dfe) = CONST 
    0x3df4: JUMPI v3df1(0x3dfe), v3df0

    Begin block 0x3df5
    prev=[0x3dea], succ=[]
    =================================
    0x3df5: v3df5 = RETURNDATASIZE 
    0x3df6: v3df6(0x0) = CONST 
    0x3df9: RETURNDATACOPY v3df6(0x0), v3df6(0x0), v3df5
    0x3dfa: v3dfa = RETURNDATASIZE 
    0x3dfb: v3dfb(0x0) = CONST 
    0x3dfd: REVERT v3dfb(0x0), v3dfa

    Begin block 0x3dfe
    prev=[0x3dea], succ=[0x3e10, 0x3e14]
    =================================
    0x3e03: v3e03(0x40) = CONST 
    0x3e05: v3e05 = MLOAD v3e03(0x40)
    0x3e06: v3e06 = RETURNDATASIZE 
    0x3e07: v3e07(0x20) = CONST 
    0x3e0a: v3e0a = LT v3e06, v3e07(0x20)
    0x3e0b: v3e0b = ISZERO v3e0a
    0x3e0c: v3e0c(0x3e14) = CONST 
    0x3e0f: JUMPI v3e0c(0x3e14), v3e0b

    Begin block 0x3e10
    prev=[0x3dfe], succ=[]
    =================================
    0x3e10: v3e10(0x0) = CONST 
    0x3e13: REVERT v3e10(0x0), v3e10(0x0)

    Begin block 0x3e14
    prev=[0x3dfe], succ=[0x3e17]
    =================================
    0x3e16: v3e16 = MLOAD v3e05
    0x24d1c: v24d1c(0x3e17) = CONST 
    0x24d3c: JUMP v24d1c(0x3e17)

    Begin block 0x3e17
    prev=[0x3d8b, 0x3e14], succ=[0x3e1d, 0x3e21]
    =================================
    0x3e17_0x0: v3e17_0 = PHI v3d8d, v3e16
    0x3e18: v3e18 = ISZERO v3e17_0
    0x3e19: v3e19(0x3e21) = CONST 
    0x3e1c: JUMPI v3e19(0x3e21), v3e18

    Begin block 0x3e1d
    prev=[0x3e17], succ=[]
    =================================
    0x3e1d: v3e1d(0x0) = CONST 
    0x3e20: REVERT v3e1d(0x0), v3e1d(0x0)

    Begin block 0x3e21
    prev=[0x3e17], succ=[0x3e94, 0x3e98]
    =================================
    0x3e22: v3e22(0x40) = CONST 
    0x3e26: v3e26 = ADD v3beb_0, v3e22(0x40)
    0x3e27: v3e27 = MLOAD v3e26
    0x3e29: v3e29 = MLOAD v3e22(0x40)
    0x3e2a: v3e2a(0x60c6ccb200000000000000000000000000000000000000000000000000000000) = CONST 
    0x3e4c: MSTORE v3e29, v3e2a(0x60c6ccb200000000000000000000000000000000000000000000000000000000)
    0x3e4d: v3e4d(0x1) = CONST 
    0x3e4f: v3e4f(0xa0) = CONST 
    0x3e51: v3e51(0x2) = CONST 
    0x3e53: v3e53(0x10000000000000000000000000000000000000000) = EXP v3e51(0x2), v3e4f(0xa0)
    0x3e54: v3e54(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e53(0x10000000000000000000000000000000000000000), v3e4d(0x1)
    0x3e57: v3e57 = AND v3e54(0xffffffffffffffffffffffffffffffffffffffff), v3e27
    0x3e58: v3e58(0x4) = CONST 
    0x3e5b: v3e5b = ADD v3e29, v3e58(0x4)
    0x3e5c: MSTORE v3e5b, v3e57
    0x3e5d: v3e5d(0xffffffffffffffff) = CONST 
    0x3e67: v3e67 = AND v3b93arg0, v3e5d(0xffffffffffffffff)
    0x3e68: v3e68(0x24) = CONST 
    0x3e6b: v3e6b = ADD v3e29, v3e68(0x24)
    0x3e6c: MSTORE v3e6b, v3e67
    0x3e6e: v3e6e = MLOAD v3e22(0x40)
    0x3e71: v3e71 = AND v3c2c, v3e54(0xffffffffffffffffffffffffffffffffffffffff)
    0x3e73: v3e73(0x60c6ccb2) = CONST 
    0x3e79: v3e79(0x44) = CONST 
    0x3e7d: v3e7d = ADD v3e29, v3e79(0x44)
    0x3e7f: v3e7f(0x0) = CONST 
    0x3e86: v3e86 = SUB v3e29, v3e6e
    0x3e87: v3e87 = ADD v3e86, v3e79(0x44)
    0x3e8c: v3e8c = EXTCODESIZE v3e71
    0x3e8d: v3e8d = ISZERO v3e8c
    0x3e8f: v3e8f = ISZERO v3e8d
    0x3e90: v3e90(0x3e98) = CONST 
    0x3e93: JUMPI v3e90(0x3e98), v3e8f

    Begin block 0x3e94
    prev=[0x3e21], succ=[]
    =================================
    0x3e94: v3e94(0x0) = CONST 
    0x3e97: REVERT v3e94(0x0), v3e94(0x0)

    Begin block 0x3e98
    prev=[0x3e21], succ=[0x3ea3, 0x3eac]
    =================================
    0x3e9a: v3e9a = GAS 
    0x3e9b: v3e9b = CALL v3e9a, v3e71, v3e7f(0x0), v3e6e, v3e87, v3e6e, v3e7f(0x0)
    0x3e9c: v3e9c = ISZERO v3e9b
    0x3e9e: v3e9e = ISZERO v3e9c
    0x3e9f: v3e9f(0x3eac) = CONST 
    0x3ea2: JUMPI v3e9f(0x3eac), v3e9e

    Begin block 0x3ea3
    prev=[0x3e98], succ=[]
    =================================
    0x3ea3: v3ea3 = RETURNDATASIZE 
    0x3ea4: v3ea4(0x0) = CONST 
    0x3ea7: RETURNDATACOPY v3ea4(0x0), v3ea4(0x0), v3ea3
    0x3ea8: v3ea8 = RETURNDATASIZE 
    0x3ea9: v3ea9(0x0) = CONST 
    0x3eab: REVERT v3ea9(0x0), v3ea8

    Begin block 0x3eac
    prev=[0x3e98], succ=[0x3b9c]
    =================================
    0x3eb0: v3eb0(0x40) = CONST 
    0x3eb4: v3eb4 = ADD v3beb_0, v3eb0(0x40)
    0x3eb5: v3eb5 = MLOAD v3eb4
    0x3eb7: v3eb7 = MLOAD v3eb0(0x40)
    0x3ebb: v3ebb(0x0) = CONST 
    0x3ebe: v3ebe(0x1) = CONST 
    0x3ec0: v3ec0(0xa0) = CONST 
    0x3ec2: v3ec2(0x2) = CONST 
    0x3ec4: v3ec4(0x10000000000000000000000000000000000000000) = EXP v3ec2(0x2), v3ec0(0xa0)
    0x3ec5: v3ec5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3ec4(0x10000000000000000000000000000000000000000), v3ebe(0x1)
    0x3ec6: v3ec6 = AND v3ec5(0xffffffffffffffffffffffffffffffffffffffff), v3eb5
    0x3ec8: v3ec8(0x0) = CONST 
    0x3ecb: v3ecb = MLOAD v3ec8(0x0)
    0x3ecc: v3ecc(0x20) = CONST 
    0x3ece: v3ece(0x4046) = CONST 
    0x3ed6: MSTORE v3ec8(0x0), v3ecb
    0x3eda: LOG4 v3eb7, v3ebb(0x0), v1e2016(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v3ec6, v3ebb(0x0), v3b93arg0
    0x3ee0: JUMP v3b94(0x3b9c)
    0x1e2016: v1e2016(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x3b9c
    prev=[0x3eac], succ=[0x3bc4, 0xb5a44]
    =================================
    0x3b9d: v3b9d(0x0) = CONST 
    0x3ba1: MSTORE v3b9d(0x0), v3b93arg0
    0x3ba2: v3ba2(0xa) = CONST 
    0x3ba4: v3ba4(0x20) = CONST 
    0x3ba6: MSTORE v3ba4(0x20), v3ba2(0xa)
    0x3ba7: v3ba7(0x40) = CONST 
    0x3baa: v3baa = SHA3 v3b9d(0x0), v3ba7(0x40)
    0x3bab: v3bab = SLOAD v3baa
    0x3bac: v3bac(0x2) = CONST 
    0x3bae: v3bae(0x0) = CONST 
    0x3bb0: v3bb0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v3bae(0x0)
    0x3bb1: v3bb1(0x100) = CONST 
    0x3bb4: v3bb4(0x1) = CONST 
    0x3bb7: v3bb7 = AND v3bab, v3bb4(0x1)
    0x3bb8: v3bb8 = ISZERO v3bb7
    0x3bb9: v3bb9 = MUL v3bb8, v3bb1(0x100)
    0x3bba: v3bba = ADD v3bb9, v3bb0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x3bbd: v3bbd = AND v3bab, v3bba
    0x3bbe: v3bbe = DIV v3bbd, v3bac(0x2)
    0x3bbf: v3bbf = ISZERO v3bbe
    0x3bc0: v3bc0(0xb5a44) = CONST 
    0x3bc3: JUMPI v3bc0(0xb5a44), v3bbf

    Begin block 0x3bc4
    prev=[0x3b9c], succ=[0xb5a66]
    =================================
    0x3bc4: v3bc4(0x0) = CONST 
    0x3bc8: MSTORE v3bc4(0x0), v3b93arg0
    0x3bc9: v3bc9(0xa) = CONST 
    0x3bcb: v3bcb(0x20) = CONST 
    0x3bcd: MSTORE v3bcb(0x20), v3bc9(0xa)
    0x3bce: v3bce(0x40) = CONST 
    0x3bd1: v3bd1 = SHA3 v3bc4(0x0), v3bce(0x40)
    0x3bd2: v3bd2(0xb5a66) = CONST 
    0x3bd6: v3bd6(0x3feb) = CONST 
    0x3bd9: CALLPRIVATE v3bd6(0x3feb), v3bc4(0x0), v3bd1, v3bd2(0xb5a66)

    Begin block 0xb5a66
    prev=[0x3bc4], succ=[]
    =================================
    0xb5a68: RETURNPRIVATE v3b93arg1

    Begin block 0xb5a44
    prev=[0x3b9c], succ=[]
    =================================
    0xb5a46: RETURNPRIVATE v3b93arg1

}

function approve(address,uint256)() public {
    Begin block 0x3bb
    prev=[], succ=[0x3c3, 0x3c7]
    =================================
    0x3bc: v3bc = CALLVALUE 
    0x3be: v3be = ISZERO v3bc
    0x3bf: v3bf(0x3c7) = CONST 
    0x3c2: JUMPI v3bf(0x3c7), v3be

    Begin block 0x3c3
    prev=[0x3bb], succ=[]
    =================================
    0x3c3: v3c3(0x0) = CONST 
    0x3c6: REVERT v3c3(0x0), v3c3(0x0)

    Begin block 0x3c7
    prev=[0x3bb], succ=[0xfbf]
    =================================
    0x3c9: v3c9(0x55581) = CONST 
    0x3cc: v3cc(0x1) = CONST 
    0x3ce: v3ce(0xa0) = CONST 
    0x3d0: v3d0(0x2) = CONST 
    0x3d2: v3d2(0x10000000000000000000000000000000000000000) = EXP v3d0(0x2), v3ce(0xa0)
    0x3d3: v3d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3d2(0x10000000000000000000000000000000000000000), v3cc(0x1)
    0x3d4: v3d4(0x4) = CONST 
    0x3d6: v3d6 = CALLDATALOAD v3d4(0x4)
    0x3d7: v3d7 = AND v3d6, v3d3(0xffffffffffffffffffffffffffffffffffffffff)
    0x3d8: v3d8(0x24) = CONST 
    0x3da: v3da = CALLDATALOAD v3d8(0x24)
    0x3db: v3db(0xfbf) = CONST 
    0x3de: JUMP v3db(0xfbf)

    Begin block 0xfbf
    prev=[0x3c7], succ=[0xfc9]
    =================================
    0xfc0: vfc0(0x0) = CONST 
    0xfc2: vfc2(0xfc9) = CONST 
    0xfc5: vfc5(0x3ee1) = CONST 
    0xfc8: vfc8_0 = CALLPRIVATE vfc5(0x3ee1), vfc2(0xfc9)

    Begin block 0xfc9
    prev=[0xfbf], succ=[0x103d, 0x1041]
    =================================
    0xfca: vfca(0x0) = CONST 
    0xfcd: vfcd(0x3) = CONST 
    0xfcf: vfcf(0x1) = CONST 
    0xfd2: vfd2 = SLOAD vfcd(0x3)
    0xfd4: vfd4(0x100) = CONST 
    0xfd7: vfd7(0x100) = EXP vfd4(0x100), vfcf(0x1)
    0xfd9: vfd9 = DIV vfd2, vfd7(0x100)
    0xfda: vfda(0x1) = CONST 
    0xfdc: vfdc(0xa0) = CONST 
    0xfde: vfde(0x2) = CONST 
    0xfe0: vfe0(0x10000000000000000000000000000000000000000) = EXP vfde(0x2), vfdc(0xa0)
    0xfe1: vfe1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfe0(0x10000000000000000000000000000000000000000), vfda(0x1)
    0xfe2: vfe2 = AND vfe1(0xffffffffffffffffffffffffffffffffffffffff), vfd9
    0xfe6: vfe6(0x1) = CONST 
    0xfe8: vfe8(0xa0) = CONST 
    0xfea: vfea(0x2) = CONST 
    0xfec: vfec(0x10000000000000000000000000000000000000000) = EXP vfea(0x2), vfe8(0xa0)
    0xfed: vfed(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfec(0x10000000000000000000000000000000000000000), vfe6(0x1)
    0xfee: vfee = AND vfed(0xffffffffffffffffffffffffffffffffffffffff), vfe2
    0xfef: vfef(0x7202460) = CONST 
    0xff5: vff5(0x40) = CONST 
    0xff7: vff7 = MLOAD vff5(0x40)
    0xff9: vff9(0xffffffff) = CONST 
    0xffe: vffe(0x7202460) = AND vff9(0xffffffff), vfef(0x7202460)
    0xfff: vfff(0xe0) = CONST 
    0x1001: v1001(0x2) = CONST 
    0x1003: v1003(0x100000000000000000000000000000000000000000000000000000000) = EXP v1001(0x2), vfff(0xe0)
    0x1004: v1004(0x720246000000000000000000000000000000000000000000000000000000000) = MUL v1003(0x100000000000000000000000000000000000000000000000000000000), vffe(0x7202460)
    0x1006: MSTORE vff7, v1004(0x720246000000000000000000000000000000000000000000000000000000000)
    0x1007: v1007(0x4) = CONST 
    0x1009: v1009 = ADD v1007(0x4), vff7
    0x100c: v100c(0xffffffffffffffff) = CONST 
    0x1015: v1015 = AND v100c(0xffffffffffffffff), v3da
    0x1016: v1016(0xffffffffffffffff) = CONST 
    0x101f: v101f = AND v1016(0xffffffffffffffff), v1015
    0x1021: MSTORE v1009, v101f
    0x1022: v1022(0x20) = CONST 
    0x1024: v1024 = ADD v1022(0x20), v1009
    0x1028: v1028(0xe0) = CONST 
    0x102a: v102a(0x40) = CONST 
    0x102c: v102c = MLOAD v102a(0x40)
    0x102f: v102f = SUB v1024, v102c
    0x1031: v1031(0x0) = CONST 
    0x1035: v1035 = EXTCODESIZE vfee
    0x1036: v1036 = ISZERO v1035
    0x1038: v1038 = ISZERO v1036
    0x1039: v1039(0x1041) = CONST 
    0x103c: JUMPI v1039(0x1041), v1038

    Begin block 0x103d
    prev=[0xfc9], succ=[]
    =================================
    0x103d: v103d(0x0) = CONST 
    0x1040: REVERT v103d(0x0), v103d(0x0)

    Begin block 0x1041
    prev=[0xfc9], succ=[0x104c, 0x1055]
    =================================
    0x1043: v1043 = GAS 
    0x1044: v1044 = CALL v1043, vfee, v1031(0x0), v102c, v102f, v102c, v1028(0xe0)
    0x1045: v1045 = ISZERO v1044
    0x1047: v1047 = ISZERO v1045
    0x1048: v1048(0x1055) = CONST 
    0x104b: JUMPI v1048(0x1055), v1047

    Begin block 0x104c
    prev=[0x1041], succ=[]
    =================================
    0x104c: v104c = RETURNDATASIZE 
    0x104d: v104d(0x0) = CONST 
    0x1050: RETURNDATACOPY v104d(0x0), v104d(0x0), v104c
    0x1051: v1051 = RETURNDATASIZE 
    0x1052: v1052(0x0) = CONST 
    0x1054: REVERT v1052(0x0), v1051

    Begin block 0x1055
    prev=[0x1041], succ=[0x1067, 0x106b]
    =================================
    0x105a: v105a(0x40) = CONST 
    0x105c: v105c = MLOAD v105a(0x40)
    0x105d: v105d = RETURNDATASIZE 
    0x105e: v105e(0xe0) = CONST 
    0x1061: v1061 = LT v105d, v105e(0xe0)
    0x1062: v1062 = ISZERO v1061
    0x1063: v1063(0x106b) = CONST 
    0x1066: JUMPI v1063(0x106b), v1062

    Begin block 0x1067
    prev=[0x1055], succ=[]
    =================================
    0x1067: v1067(0x0) = CONST 
    0x106a: REVERT v1067(0x0), v1067(0x0)

    Begin block 0x106b
    prev=[0x1055], succ=[0x10db, 0x10df]
    =================================
    0x106e: v106e = MLOAD v105c
    0x106f: v106f(0x20) = CONST 
    0x1073: v1073 = ADD v105c, v106f(0x20)
    0x1074: v1074 = MLOAD v1073
    0x1075: v1075(0x40) = CONST 
    0x1079: v1079 = ADD v105c, v1075(0x40)
    0x107a: v107a = MLOAD v1079
    0x107b: v107b(0x60) = CONST 
    0x107e: v107e = ADD v105c, v107b(0x60)
    0x107f: v107f = MLOAD v107e
    0x1080: v1080(0x80) = CONST 
    0x1084: v1084 = ADD v105c, v1080(0x80)
    0x1085: v1085 = MLOAD v1084
    0x1086: v1086(0xa0) = CONST 
    0x108a: v108a = ADD v105c, v1086(0xa0)
    0x108b: v108b = MLOAD v108a
    0x108c: v108c(0xc0) = CONST 
    0x1090: v1090 = ADD v108c(0xc0), v105c
    0x1091: v1091 = MLOAD v1090
    0x1092: v1092(0xe0) = CONST 
    0x1095: v1095 = ADD vfc8_0, v1092(0xe0)
    0x1096: MSTORE v1095, v1091
    0x1097: v1097(0xffffffff) = CONST 
    0x109e: v109e = AND v1097(0xffffffff), v108b
    0x10a1: v10a1 = ADD vfc8_0, v108c(0xc0)
    0x10a5: MSTORE v10a1, v109e
    0x10a8: v10a8 = AND v1097(0xffffffff), v1085
    0x10ab: v10ab = ADD vfc8_0, v1086(0xa0)
    0x10ac: MSTORE v10ab, v10a8
    0x10af: v10af = AND v1097(0xffffffff), v107f
    0x10b2: v10b2 = ADD vfc8_0, v1080(0x80)
    0x10b3: MSTORE v10b2, v10af
    0x10b4: v10b4(0x1) = CONST 
    0x10b6: v10b6(0xa0) = CONST 
    0x10b8: v10b8(0x2) = CONST 
    0x10ba: v10ba(0x10000000000000000000000000000000000000000) = EXP v10b8(0x2), v10b6(0xa0)
    0x10bb: v10bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10ba(0x10000000000000000000000000000000000000000), v10b4(0x1)
    0x10bc: v10bc = AND v10bb(0xffffffffffffffffffffffffffffffffffffffff), v107a
    0x10bf: v10bf = ADD vfc8_0, v1075(0x40)
    0x10c2: MSTORE v10bf, v10bc
    0x10c4: v10c4 = AND v1097(0xffffffff), v1074
    0x10c7: v10c7 = ADD vfc8_0, v106f(0x20)
    0x10c8: MSTORE v10c7, v10c4
    0x10c9: v10c9(0xffffffffffffffff) = CONST 
    0x10d2: v10d2 = AND v10c9(0xffffffffffffffff), v106e
    0x10d4: MSTORE vfc8_0, v10d2
    0x10d5: v10d5 = ISZERO v10bc
    0x10d6: v10d6 = ISZERO v10d5
    0x10d7: v10d7(0x10df) = CONST 
    0x10da: JUMPI v10d7(0x10df), v10d6

    Begin block 0x10db
    prev=[0x106b], succ=[]
    =================================
    0x10db: v10db(0x0) = CONST 
    0x10de: REVERT v10db(0x0), v10db(0x0)

    Begin block 0x10df
    prev=[0x106b], succ=[0x10ec]
    =================================
    0x10e0: v10e0(0x10ec) = CONST 
    0x10e4: v10e4(0x40) = CONST 
    0x10e6: v10e6 = ADD v10e4(0x40), vfc8_0
    0x10e7: v10e7 = MLOAD v10e6
    0x10e8: v10e8(0x3508) = CONST 
    0x10eb: CALLPRIVATE v10e8(0x3508), v10e7, v10e0(0x10ec)

    Begin block 0x10ec
    prev=[0x10df], succ=[0x1153, 0x1157]
    =================================
    0x10ef: v10ef(0x4) = CONST 
    0x10f2: v10f2 = SLOAD v10ef(0x4)
    0x10f3: v10f3(0x5) = CONST 
    0x10f5: v10f5 = SLOAD v10f3(0x5)
    0x10f7: v10f7 = MLOAD vfc8_0
    0x10f8: v10f8(0x40) = CONST 
    0x10fb: v10fb = MLOAD v10f8(0x40)
    0x10fc: v10fc(0xe0) = CONST 
    0x10fe: v10fe(0x2) = CONST 
    0x1100: v1100(0x100000000000000000000000000000000000000000000000000000000) = EXP v10fe(0x2), v10fc(0xe0)
    0x1101: v1101(0x35f097f3) = CONST 
    0x1106: v1106(0x35f097f300000000000000000000000000000000000000000000000000000000) = MUL v1101(0x35f097f3), v1100(0x100000000000000000000000000000000000000000000000000000000)
    0x1108: MSTORE v10fb, v1106(0x35f097f300000000000000000000000000000000000000000000000000000000)
    0x1109: v1109(0xffffffffffffffff) = CONST 
    0x1114: v1114 = AND v10f7, v1109(0xffffffffffffffff)
    0x1117: v1117 = ADD v10fb, v10ef(0x4)
    0x111b: MSTORE v1117, v1114
    0x111d: v111d = MLOAD v10f8(0x40)
    0x111e: v111e(0x1) = CONST 
    0x1120: v1120(0xa0) = CONST 
    0x1122: v1122(0x2) = CONST 
    0x1124: v1124(0x10000000000000000000000000000000000000000) = EXP v1122(0x2), v1120(0xa0)
    0x1125: v1125(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1124(0x10000000000000000000000000000000000000000), v111e(0x1)
    0x1128: v1128 = AND v1125(0xffffffffffffffffffffffffffffffffffffffff), v10f2
    0x112d: v112d = AND v1125(0xffffffffffffffffffffffffffffffffffffffff), v10f5
    0x1131: v1131(0x35f097f3) = CONST 
    0x1137: v1137(0x24) = CONST 
    0x113b: v113b = ADD v10fb, v1137(0x24)
    0x113d: v113d(0x20) = CONST 
    0x1144: v1144 = SUB v10fb, v111d
    0x1145: v1145 = ADD v1144, v1137(0x24)
    0x1147: v1147(0x0) = CONST 
    0x114b: v114b = EXTCODESIZE v1128
    0x114c: v114c = ISZERO v114b
    0x114e: v114e = ISZERO v114c
    0x114f: v114f(0x1157) = CONST 
    0x1152: JUMPI v114f(0x1157), v114e

    Begin block 0x1153
    prev=[0x10ec], succ=[]
    =================================
    0x1153: v1153(0x0) = CONST 
    0x1156: REVERT v1153(0x0), v1153(0x0)

    Begin block 0x1157
    prev=[0x10ec], succ=[0x1162, 0x116b]
    =================================
    0x1159: v1159 = GAS 
    0x115a: v115a = CALL v1159, v1128, v1147(0x0), v111d, v1145, v111d, v113d(0x20)
    0x115b: v115b = ISZERO v115a
    0x115d: v115d = ISZERO v115b
    0x115e: v115e(0x116b) = CONST 
    0x1161: JUMPI v115e(0x116b), v115d

    Begin block 0x1162
    prev=[0x1157], succ=[]
    =================================
    0x1162: v1162 = RETURNDATASIZE 
    0x1163: v1163(0x0) = CONST 
    0x1166: RETURNDATACOPY v1163(0x0), v1163(0x0), v1162
    0x1167: v1167 = RETURNDATASIZE 
    0x1168: v1168(0x0) = CONST 
    0x116a: REVERT v1168(0x0), v1167

    Begin block 0x116b
    prev=[0x1157], succ=[0x117d, 0x1181]
    =================================
    0x1170: v1170(0x40) = CONST 
    0x1172: v1172 = MLOAD v1170(0x40)
    0x1173: v1173 = RETURNDATASIZE 
    0x1174: v1174(0x20) = CONST 
    0x1177: v1177 = LT v1173, v1174(0x20)
    0x1178: v1178 = ISZERO v1177
    0x1179: v1179(0x1181) = CONST 
    0x117c: JUMPI v1179(0x1181), v1178

    Begin block 0x117d
    prev=[0x116b], succ=[]
    =================================
    0x117d: v117d(0x0) = CONST 
    0x1180: REVERT v117d(0x0), v117d(0x0)

    Begin block 0x1181
    prev=[0x116b], succ=[0x1189, 0x120d]
    =================================
    0x1183: v1183 = MLOAD v1172
    0x1185: v1185(0x120d) = CONST 
    0x1188: JUMPI v1185(0x120d), v1183

    Begin block 0x1189
    prev=[0x1181], succ=[0x11dc, 0x11e0]
    =================================
    0x118b: v118b = MLOAD vfc8_0
    0x118c: v118c(0x40) = CONST 
    0x118f: v118f = MLOAD v118c(0x40)
    0x1190: v1190(0xe2) = CONST 
    0x1192: v1192(0x2) = CONST 
    0x1194: v1194(0x400000000000000000000000000000000000000000000000000000000) = EXP v1192(0x2), v1190(0xe2)
    0x1195: v1195(0x2a11e9c7) = CONST 
    0x119a: v119a(0xa847a71c00000000000000000000000000000000000000000000000000000000) = MUL v1195(0x2a11e9c7), v1194(0x400000000000000000000000000000000000000000000000000000000)
    0x119c: MSTORE v118f, v119a(0xa847a71c00000000000000000000000000000000000000000000000000000000)
    0x119d: v119d(0xffffffffffffffff) = CONST 
    0x11a8: v11a8 = AND v118b, v119d(0xffffffffffffffff)
    0x11a9: v11a9(0x4) = CONST 
    0x11ac: v11ac = ADD v118f, v11a9(0x4)
    0x11ad: MSTORE v11ac, v11a8
    0x11ae: v11ae = MLOAD v118c(0x40)
    0x11af: v11af(0x1) = CONST 
    0x11b1: v11b1(0xa0) = CONST 
    0x11b3: v11b3(0x2) = CONST 
    0x11b5: v11b5(0x10000000000000000000000000000000000000000) = EXP v11b3(0x2), v11b1(0xa0)
    0x11b6: v11b6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11b5(0x10000000000000000000000000000000000000000), v11af(0x1)
    0x11b8: v11b8 = AND v112d, v11b6(0xffffffffffffffffffffffffffffffffffffffff)
    0x11ba: v11ba(0xa847a71c) = CONST 
    0x11c0: v11c0(0x24) = CONST 
    0x11c4: v11c4 = ADD v118f, v11c0(0x24)
    0x11c6: v11c6(0x20) = CONST 
    0x11cd: v11cd = SUB v118f, v11ae
    0x11ce: v11ce = ADD v11cd, v11c0(0x24)
    0x11d0: v11d0(0x0) = CONST 
    0x11d4: v11d4 = EXTCODESIZE v11b8
    0x11d5: v11d5 = ISZERO v11d4
    0x11d7: v11d7 = ISZERO v11d5
    0x11d8: v11d8(0x11e0) = CONST 
    0x11db: JUMPI v11d8(0x11e0), v11d7

    Begin block 0x11dc
    prev=[0x1189], succ=[]
    =================================
    0x11dc: v11dc(0x0) = CONST 
    0x11df: REVERT v11dc(0x0), v11dc(0x0)

    Begin block 0x11e0
    prev=[0x1189], succ=[0x11eb, 0x11f4]
    =================================
    0x11e2: v11e2 = GAS 
    0x11e3: v11e3 = CALL v11e2, v11b8, v11d0(0x0), v11ae, v11ce, v11ae, v11c6(0x20)
    0x11e4: v11e4 = ISZERO v11e3
    0x11e6: v11e6 = ISZERO v11e4
    0x11e7: v11e7(0x11f4) = CONST 
    0x11ea: JUMPI v11e7(0x11f4), v11e6

    Begin block 0x11eb
    prev=[0x11e0], succ=[]
    =================================
    0x11eb: v11eb = RETURNDATASIZE 
    0x11ec: v11ec(0x0) = CONST 
    0x11ef: RETURNDATACOPY v11ec(0x0), v11ec(0x0), v11eb
    0x11f0: v11f0 = RETURNDATASIZE 
    0x11f1: v11f1(0x0) = CONST 
    0x11f3: REVERT v11f1(0x0), v11f0

    Begin block 0x11f4
    prev=[0x11e0], succ=[0x1206, 0x120a]
    =================================
    0x11f9: v11f9(0x40) = CONST 
    0x11fb: v11fb = MLOAD v11f9(0x40)
    0x11fc: v11fc = RETURNDATASIZE 
    0x11fd: v11fd(0x20) = CONST 
    0x1200: v1200 = LT v11fc, v11fd(0x20)
    0x1201: v1201 = ISZERO v1200
    0x1202: v1202(0x120a) = CONST 
    0x1205: JUMPI v1202(0x120a), v1201

    Begin block 0x1206
    prev=[0x11f4], succ=[]
    =================================
    0x1206: v1206(0x0) = CONST 
    0x1209: REVERT v1206(0x0), v1206(0x0)

    Begin block 0x120a
    prev=[0x11f4], succ=[0x120d]
    =================================
    0x120c: v120c = MLOAD v11fb
    0xc71c: vc71c(0x120d) = CONST 
    0xc73c: JUMP vc71c(0x120d)

    Begin block 0x120d
    prev=[0x1181, 0x120a], succ=[0x1213, 0x1217]
    =================================
    0x120d_0x0: v120d_0 = PHI v1183, v120c
    0x120e: v120e = ISZERO v120d_0
    0x120f: v120f(0x1217) = CONST 
    0x1212: JUMPI v120f(0x1217), v120e

    Begin block 0x1213
    prev=[0x120d], succ=[]
    =================================
    0x1213: v1213(0x0) = CONST 
    0x1216: REVERT v1213(0x0), v1213(0x0)

    Begin block 0x1217
    prev=[0x120d], succ=[0x1230, 0x1234]
    =================================
    0x1218: v1218(0x40) = CONST 
    0x121b: v121b = ADD vfc8_0, v1218(0x40)
    0x121c: v121c = MLOAD v121b
    0x121d: v121d(0x1) = CONST 
    0x121f: v121f(0xa0) = CONST 
    0x1221: v1221(0x2) = CONST 
    0x1223: v1223(0x10000000000000000000000000000000000000000) = EXP v1221(0x2), v121f(0xa0)
    0x1224: v1224(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1223(0x10000000000000000000000000000000000000000), v121d(0x1)
    0x1227: v1227 = AND v1224(0xffffffffffffffffffffffffffffffffffffffff), v3d7
    0x1229: v1229 = AND v121c, v1224(0xffffffffffffffffffffffffffffffffffffffff)
    0x122a: v122a = EQ v1229, v1227
    0x122b: v122b = ISZERO v122a
    0x122c: v122c(0x1234) = CONST 
    0x122f: JUMPI v122c(0x1234), v122b

    Begin block 0x1230
    prev=[0x1217], succ=[]
    =================================
    0x1230: v1230(0x0) = CONST 
    0x1233: REVERT v1230(0x0), v1230(0x0)

    Begin block 0x1234
    prev=[0x1217], succ=[0x55581]
    =================================
    0x1235: v1235(0x0) = CONST 
    0x1239: MSTORE v1235(0x0), v3da
    0x123a: v123a(0x6) = CONST 
    0x123c: v123c(0x20) = CONST 
    0x123e: MSTORE v123c(0x20), v123a(0x6)
    0x123f: v123f(0x40) = CONST 
    0x1243: v1243 = SHA3 v1235(0x0), v123f(0x40)
    0x1245: v1245 = SLOAD v1243
    0x1246: v1246(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x125b: v125b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1246(0xffffffffffffffffffffffffffffffffffffffff)
    0x125c: v125c = AND v125b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1245
    0x125d: v125d(0x1) = CONST 
    0x125f: v125f(0xa0) = CONST 
    0x1261: v1261(0x2) = CONST 
    0x1263: v1263(0x10000000000000000000000000000000000000000) = EXP v1261(0x2), v125f(0xa0)
    0x1264: v1264(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1263(0x10000000000000000000000000000000000000000), v125d(0x1)
    0x1267: v1267 = AND v1264(0xffffffffffffffffffffffffffffffffffffffff), v3d7
    0x126a: v126a = OR v1267, v125c
    0x126d: SSTORE v1243, v126a
    0x1270: v1270 = ADD v123f(0x40), vfc8_0
    0x1271: v1271 = MLOAD v1270
    0x1273: v1273 = MLOAD v123f(0x40)
    0x127a: v127a = AND v1264(0xffffffffffffffffffffffffffffffffffffffff), v1271
    0x127c: v127c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x129f: LOG4 v1273, v1235(0x0), v127c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v127a, v1267, v3da
    0x12a6: JUMP v3c9(0x55581)

    Begin block 0x55581
    prev=[0x1234], succ=[]
    =================================
    0x55582: STOP 

}

function mintMonster(uint32,address,string)() public {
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
    prev=[0x3e1], succ=[0x12a7]
    =================================
    0x3ef: v3ef(0x555a2) = CONST 
    0x3f2: v3f2(0x4) = CONST 
    0x3f5: v3f5 = CALLDATALOAD v3f2(0x4)
    0x3f6: v3f6(0xffffffff) = CONST 
    0x3fb: v3fb = AND v3f6(0xffffffff), v3f5
    0x3fd: v3fd(0x24) = CONST 
    0x400: v400 = CALLDATALOAD v3fd(0x24)
    0x401: v401(0x1) = CONST 
    0x403: v403(0xa0) = CONST 
    0x405: v405(0x2) = CONST 
    0x407: v407(0x10000000000000000000000000000000000000000) = EXP v405(0x2), v403(0xa0)
    0x408: v408(0xffffffffffffffffffffffffffffffffffffffff) = SUB v407(0x10000000000000000000000000000000000000000), v401(0x1)
    0x409: v409 = AND v408(0xffffffffffffffffffffffffffffffffffffffff), v400
    0x40b: v40b(0x44) = CONST 
    0x40d: v40d = CALLDATALOAD v40b(0x44)
    0x410: v410 = ADD v40d, v3fd(0x24)
    0x412: v412 = ADD v40d, v3f2(0x4)
    0x413: v413 = CALLDATALOAD v412
    0x414: v414(0x12a7) = CONST 
    0x417: JUMP v414(0x12a7)

    Begin block 0x12a7
    prev=[0x3ed], succ=[0x12c6, 0x12df]
    =================================
    0x12a8: v12a8(0x1) = CONST 
    0x12aa: v12aa = SLOAD v12a8(0x1)
    0x12ab: v12ab(0x0) = CONST 
    0x12b6: v12b6(0x1) = CONST 
    0x12b8: v12b8(0xa0) = CONST 
    0x12ba: v12ba(0x2) = CONST 
    0x12bc: v12bc(0x10000000000000000000000000000000000000000) = EXP v12ba(0x2), v12b8(0xa0)
    0x12bd: v12bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12bc(0x10000000000000000000000000000000000000000), v12b6(0x1)
    0x12be: v12be = AND v12bd(0xffffffffffffffffffffffffffffffffffffffff), v12aa
    0x12bf: v12bf = CALLER 
    0x12c0: v12c0 = EQ v12bf, v12be
    0x12c2: v12c2(0x12df) = CONST 
    0x12c5: JUMPI v12c2(0x12df), v12c0

    Begin block 0x12c6
    prev=[0x12a7], succ=[0x12df]
    =================================
    0x12c7: v12c7 = CALLER 
    0x12c8: v12c8(0x0) = CONST 
    0x12cc: MSTORE v12c8(0x0), v12c7
    0x12cd: v12cd(0x2) = CONST 
    0x12cf: v12cf(0x20) = CONST 
    0x12d1: MSTORE v12cf(0x20), v12cd(0x2)
    0x12d2: v12d2(0x40) = CONST 
    0x12d5: v12d5 = SHA3 v12c8(0x0), v12d2(0x40)
    0x12d6: v12d6 = SLOAD v12d5
    0x12d7: v12d7(0xff) = CONST 
    0x12d9: v12d9 = AND v12d7(0xff), v12d6
    0x12da: v12da = ISZERO v12d9
    0x12db: v12db = ISZERO v12da
    0x12dc: v12dc(0x1) = CONST 
    0x12de: v12de = EQ v12dc(0x1), v12db
    0xd11c: vd11c(0x12df) = CONST 
    0xd13c: JUMP vd11c(0x12df)

    Begin block 0x12df
    prev=[0x12a7, 0x12c6], succ=[0x12e6, 0x12ea]
    =================================
    0x12df_0x0: v12df_0 = PHI v12c0, v12de
    0x12e0: v12e0 = ISZERO v12df_0
    0x12e1: v12e1 = ISZERO v12e0
    0x12e2: v12e2(0x12ea) = CONST 
    0x12e5: JUMPI v12e2(0x12ea), v12e1

    Begin block 0x12e6
    prev=[0x12df], succ=[]
    =================================
    0x12e6: v12e6(0x0) = CONST 
    0x12e9: REVERT v12e6(0x0), v12e6(0x0)

    Begin block 0x12ea
    prev=[0x12df], succ=[0x1387, 0x138b]
    =================================
    0x12eb: v12eb(0x3) = CONST 
    0x12ed: v12ed = SLOAD v12eb(0x3)
    0x12ee: v12ee(0x40) = CONST 
    0x12f0: v12f0 = MLOAD v12ee(0x40)
    0x12f1: v12f1(0xfc4d20f500000000000000000000000000000000000000000000000000000000) = CONST 
    0x1313: MSTORE v12f0, v12f1(0xfc4d20f500000000000000000000000000000000000000000000000000000000)
    0x1314: v1314(0xffffffff) = CONST 
    0x131a: v131a = AND v3fb, v1314(0xffffffff)
    0x131b: v131b(0x4) = CONST 
    0x131e: v131e = ADD v12f0, v131b(0x4)
    0x1321: MSTORE v131e, v131a
    0x1322: v1322(0x1) = CONST 
    0x1324: v1324(0xa0) = CONST 
    0x1326: v1326(0x2) = CONST 
    0x1328: v1328(0x10000000000000000000000000000000000000000) = EXP v1326(0x2), v1324(0xa0)
    0x1329: v1329(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1328(0x10000000000000000000000000000000000000000), v1322(0x1)
    0x132c: v132c = AND v1329(0xffffffffffffffffffffffffffffffffffffffff), v409
    0x132d: v132d(0x24) = CONST 
    0x1330: v1330 = ADD v12f0, v132d(0x24)
    0x1331: MSTORE v1330, v132c
    0x1332: v1332(0x60) = CONST 
    0x1334: v1334(0x44) = CONST 
    0x1337: v1337 = ADD v12f0, v1334(0x44)
    0x133a: MSTORE v1337, v1332(0x60)
    0x133b: v133b(0x64) = CONST 
    0x133e: v133e = ADD v12f0, v133b(0x64)
    0x1341: MSTORE v133e, v413
    0x1342: v1342(0x100) = CONST 
    0x1347: v1347 = DIV v12ed, v1342(0x100)
    0x1348: v1348 = AND v1347, v1329(0xffffffffffffffffffffffffffffffffffffffff)
    0x134d: v134d(0xfc4d20f5) = CONST 
    0x135d: v135d(0x84) = CONST 
    0x135f: v135f = ADD v135d(0x84), v12f0
    0x1365: CALLDATACOPY v135f, v410, v413
    0x1367: v1367 = ADD v135f, v413
    0x1372: v1372(0x20) = CONST 
    0x1374: v1374(0x40) = CONST 
    0x1376: v1376 = MLOAD v1374(0x40)
    0x1379: v1379 = SUB v1367, v1376
    0x137b: v137b(0x0) = CONST 
    0x137f: v137f = EXTCODESIZE v1348
    0x1380: v1380 = ISZERO v137f
    0x1382: v1382 = ISZERO v1380
    0x1383: v1383(0x138b) = CONST 
    0x1386: JUMPI v1383(0x138b), v1382

    Begin block 0x1387
    prev=[0x12ea], succ=[]
    =================================
    0x1387: v1387(0x0) = CONST 
    0x138a: REVERT v1387(0x0), v1387(0x0)

    Begin block 0x138b
    prev=[0x12ea], succ=[0x1396, 0x139f]
    =================================
    0x138d: v138d = GAS 
    0x138e: v138e = CALL v138d, v1348, v137b(0x0), v1376, v1379, v1376, v1372(0x20)
    0x138f: v138f = ISZERO v138e
    0x1391: v1391 = ISZERO v138f
    0x1392: v1392(0x139f) = CONST 
    0x1395: JUMPI v1392(0x139f), v1391

    Begin block 0x1396
    prev=[0x138b], succ=[]
    =================================
    0x1396: v1396 = RETURNDATASIZE 
    0x1397: v1397(0x0) = CONST 
    0x139a: RETURNDATACOPY v1397(0x0), v1397(0x0), v1396
    0x139b: v139b = RETURNDATASIZE 
    0x139c: v139c(0x0) = CONST 
    0x139e: REVERT v139c(0x0), v139b

    Begin block 0x139f
    prev=[0x138b], succ=[0x13b1, 0x13b5]
    =================================
    0x13a4: v13a4(0x40) = CONST 
    0x13a6: v13a6 = MLOAD v13a4(0x40)
    0x13a7: v13a7 = RETURNDATASIZE 
    0x13a8: v13a8(0x20) = CONST 
    0x13ab: v13ab = LT v13a7, v13a8(0x20)
    0x13ac: v13ac = ISZERO v13ab
    0x13ad: v13ad(0x13b5) = CONST 
    0x13b0: JUMPI v13ad(0x13b5), v13ac

    Begin block 0x13b1
    prev=[0x139f], succ=[]
    =================================
    0x13b1: v13b1(0x0) = CONST 
    0x13b4: REVERT v13b1(0x0), v13b1(0x0)

    Begin block 0x13b5
    prev=[0x139f], succ=[0x13d9]
    =================================
    0x13b7: v13b7 = MLOAD v13a6
    0x13b8: v13b8(0xb) = CONST 
    0x13ba: v13ba = SLOAD v13b8(0xb)
    0x13be: v13be(0x13d9) = CONST 
    0x13c4: v13c4(0x0) = CONST 
    0x13c6: v13c6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v13c4(0x0)
    0x13c7: v13c7 = NUMBER 
    0x13c8: v13c8 = ADD v13c7, v13c6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x13ca: v13ca(0xffffffffffffffff) = CONST 
    0x13d4: v13d4 = AND v13b7, v13ca(0xffffffffffffffff)
    0x13d5: v13d5(0x157a) = CONST 
    0x13d8: v13d8_0 = CALLPRIVATE v13d5(0x157a), v13d4, v13ba, v13c8, v409, v13be(0x13d9)

    Begin block 0x13d9
    prev=[0x13b5], succ=[0x13e0]
    =================================
    0x13da: v13da(0xb) = CONST 
    0x13dc: SSTORE v13da(0xb), v13d8_0
    0x13de: v13de(0x0) = CONST 
    0xdb1c: vdb1c(0x13e0) = CONST 
    0xdb3c: JUMP vdb1c(0x13e0)

    Begin block 0x13e0
    prev=[0x13d9, 0x152a], succ=[0x13ea, 0x1534]
    =================================
    0x13e0_0x0: v13e0_0 = PHI v13de(0x0), v152f
    0x13e1: v13e1(0x6) = CONST 
    0x13e4: v13e4 = LT v13e0_0, v13e1(0x6)
    0x13e5: v13e5 = ISZERO v13e4
    0x13e6: v13e6(0x1534) = CONST 
    0x13e9: JUMPI v13e6(0x1534), v13e5

    Begin block 0x13ea
    prev=[0x13e0], succ=[0x1444, 0x1448]
    =================================
    0x13ea: v13ea(0x40) = CONST 
    0x13ea_0x0: v13ea_0 = PHI v13de(0x0), v152f
    0x13ed: v13ed = MLOAD v13ea(0x40)
    0x13ee: v13ee(0xe0) = CONST 
    0x13f0: v13f0(0x2) = CONST 
    0x13f2: v13f2(0x100000000000000000000000000000000000000000000000000000000) = EXP v13f0(0x2), v13ee(0xe0)
    0x13f3: v13f3(0x62b21ad7) = CONST 
    0x13f8: v13f8(0x62b21ad700000000000000000000000000000000000000000000000000000000) = MUL v13f3(0x62b21ad7), v13f2(0x100000000000000000000000000000000000000000000000000000000)
    0x13fa: MSTORE v13ed, v13f8(0x62b21ad700000000000000000000000000000000000000000000000000000000)
    0x13fb: v13fb(0x2) = CONST 
    0x13fd: v13fd(0x4) = CONST 
    0x1400: v1400 = ADD v13ed, v13fd(0x4)
    0x1401: MSTORE v1400, v13fb(0x2)
    0x1402: v1402(0xffffffff) = CONST 
    0x1408: v1408 = AND v3fb, v1402(0xffffffff)
    0x1409: v1409(0x24) = CONST 
    0x140c: v140c = ADD v13ed, v1409(0x24)
    0x140d: MSTORE v140c, v1408
    0x140e: v140e(0x44) = CONST 
    0x1411: v1411 = ADD v13ed, v140e(0x44)
    0x1414: MSTORE v1411, v13ea_0
    0x1416: v1416 = MLOAD v13ea(0x40)
    0x1417: v1417(0x1) = CONST 
    0x1419: v1419(0xa0) = CONST 
    0x141b: v141b(0x2) = CONST 
    0x141d: v141d(0x10000000000000000000000000000000000000000) = EXP v141b(0x2), v1419(0xa0)
    0x141e: v141e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v141d(0x10000000000000000000000000000000000000000), v1417(0x1)
    0x1420: v1420 = AND v1348, v141e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1422: v1422(0x62b21ad7) = CONST 
    0x1428: v1428(0x64) = CONST 
    0x142c: v142c = ADD v13ed, v1428(0x64)
    0x142e: v142e(0x20) = CONST 
    0x1435: v1435 = SUB v13ed, v1416
    0x1436: v1436 = ADD v1435, v1428(0x64)
    0x1438: v1438(0x0) = CONST 
    0x143c: v143c = EXTCODESIZE v1420
    0x143d: v143d = ISZERO v143c
    0x143f: v143f = ISZERO v143d
    0x1440: v1440(0x1448) = CONST 
    0x1443: JUMPI v1440(0x1448), v143f

    Begin block 0x1444
    prev=[0x13ea], succ=[]
    =================================
    0x1444: v1444(0x0) = CONST 
    0x1447: REVERT v1444(0x0), v1444(0x0)

    Begin block 0x1448
    prev=[0x13ea], succ=[0x1453, 0x145c]
    =================================
    0x144a: v144a = GAS 
    0x144b: v144b = CALL v144a, v1420, v1438(0x0), v1416, v1436, v1416, v142e(0x20)
    0x144c: v144c = ISZERO v144b
    0x144e: v144e = ISZERO v144c
    0x144f: v144f(0x145c) = CONST 
    0x1452: JUMPI v144f(0x145c), v144e

    Begin block 0x1453
    prev=[0x1448], succ=[]
    =================================
    0x1453: v1453 = RETURNDATASIZE 
    0x1454: v1454(0x0) = CONST 
    0x1457: RETURNDATACOPY v1454(0x0), v1454(0x0), v1453
    0x1458: v1458 = RETURNDATASIZE 
    0x1459: v1459(0x0) = CONST 
    0x145b: REVERT v1459(0x0), v1458

    Begin block 0x145c
    prev=[0x1448], succ=[0x146e, 0x1472]
    =================================
    0x1461: v1461(0x40) = CONST 
    0x1463: v1463 = MLOAD v1461(0x40)
    0x1464: v1464 = RETURNDATASIZE 
    0x1465: v1465(0x20) = CONST 
    0x1468: v1468 = LT v1464, v1465(0x20)
    0x1469: v1469 = ISZERO v1468
    0x146a: v146a(0x1472) = CONST 
    0x146d: JUMPI v146a(0x1472), v1469

    Begin block 0x146e
    prev=[0x145c], succ=[]
    =================================
    0x146e: v146e(0x0) = CONST 
    0x1471: REVERT v146e(0x0), v146e(0x0)

    Begin block 0x1472
    prev=[0x145c], succ=[0x14b2, 0x14b3]
    =================================
    0x1474: v1474 = MLOAD v1463
    0x1475: v1475(0xb) = CONST 
    0x1477: v1477 = SLOAD v1475(0xb)
    0x1478: v1478(0x20) = CONST 
    0x147b: v147b = MOD v1477, v1478(0x20)
    0x147c: v147c = ADD v147b, v1474
    0x1480: v1480(0x1) = CONST 
    0x1482: v1482(0xa0) = CONST 
    0x1484: v1484(0x2) = CONST 
    0x1486: v1486(0x10000000000000000000000000000000000000000) = EXP v1484(0x2), v1482(0xa0)
    0x1487: v1487(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1486(0x10000000000000000000000000000000000000000), v1480(0x1)
    0x1488: v1488 = AND v1487(0xffffffffffffffffffffffffffffffffffffffff), v1348
    0x1489: v1489(0x26bda739) = CONST 
    0x148e: v148e(0x3) = CONST 
    0x1492: v1492(0x40) = CONST 
    0x1494: v1494 = MLOAD v1492(0x40)
    0x1496: v1496(0xffffffff) = CONST 
    0x149b: v149b(0x26bda739) = AND v1496(0xffffffff), v1489(0x26bda739)
    0x149c: v149c(0xe0) = CONST 
    0x149e: v149e(0x2) = CONST 
    0x14a0: v14a0(0x100000000000000000000000000000000000000000000000000000000) = EXP v149e(0x2), v149c(0xe0)
    0x14a1: v14a1(0x26bda73900000000000000000000000000000000000000000000000000000000) = MUL v14a0(0x100000000000000000000000000000000000000000000000000000000), v149b(0x26bda739)
    0x14a3: MSTORE v1494, v14a1(0x26bda73900000000000000000000000000000000000000000000000000000000)
    0x14a4: v14a4(0x4) = CONST 
    0x14a6: v14a6 = ADD v14a4(0x4), v1494
    0x14a9: v14a9(0x4) = CONST 
    0x14ac: v14ac(0x0) = GT v148e(0x3), v14a9(0x4)
    0x14ad: v14ad(0x1) = ISZERO v14ac(0x0)
    0x14ae: v14ae(0x14b3) = CONST 
    0x14b1: JUMPI v14ae(0x14b3), v14ad(0x1)

    Begin block 0x14b2
    prev=[0x1472], succ=[]
    =================================
    0x14b2: THROW 

    Begin block 0x14b3
    prev=[0x1472], succ=[0x14fc, 0x1500]
    =================================
    0x14b4: v14b4(0xff) = CONST 
    0x14b6: v14b6 = AND v14b4(0xff), v148e(0x3)
    0x14b8: MSTORE v14a6, v14b6
    0x14b9: v14b9(0x20) = CONST 
    0x14bb: v14bb = ADD v14b9(0x20), v14a6
    0x14bd: v14bd(0xffffffffffffffff) = CONST 
    0x14c6: v14c6 = AND v14bd(0xffffffffffffffff), v13b7
    0x14c7: v14c7(0xffffffffffffffff) = CONST 
    0x14d0: v14d0 = AND v14c7(0xffffffffffffffff), v14c6
    0x14d2: MSTORE v14bb, v14d0
    0x14d3: v14d3(0x20) = CONST 
    0x14d5: v14d5 = ADD v14d3(0x20), v14bb
    0x14d7: v14d7(0xff) = CONST 
    0x14d9: v14d9 = AND v14d7(0xff), v147c
    0x14da: v14da(0xff) = CONST 
    0x14dc: v14dc = AND v14da(0xff), v14d9
    0x14de: MSTORE v14d5, v14dc
    0x14df: v14df(0x20) = CONST 
    0x14e1: v14e1 = ADD v14df(0x20), v14d5
    0x14e7: v14e7(0x20) = CONST 
    0x14e9: v14e9(0x40) = CONST 
    0x14eb: v14eb = MLOAD v14e9(0x40)
    0x14ee: v14ee = SUB v14e1, v14eb
    0x14f0: v14f0(0x0) = CONST 
    0x14f4: v14f4 = EXTCODESIZE v1488
    0x14f5: v14f5 = ISZERO v14f4
    0x14f7: v14f7 = ISZERO v14f5
    0x14f8: v14f8(0x1500) = CONST 
    0x14fb: JUMPI v14f8(0x1500), v14f7

    Begin block 0x14fc
    prev=[0x14b3], succ=[]
    =================================
    0x14fc: v14fc(0x0) = CONST 
    0x14ff: REVERT v14fc(0x0), v14fc(0x0)

    Begin block 0x1500
    prev=[0x14b3], succ=[0x150b, 0x1514]
    =================================
    0x1502: v1502 = GAS 
    0x1503: v1503 = CALL v1502, v1488, v14f0(0x0), v14eb, v14ee, v14eb, v14e7(0x20)
    0x1504: v1504 = ISZERO v1503
    0x1506: v1506 = ISZERO v1504
    0x1507: v1507(0x1514) = CONST 
    0x150a: JUMPI v1507(0x1514), v1506

    Begin block 0x150b
    prev=[0x1500], succ=[]
    =================================
    0x150b: v150b = RETURNDATASIZE 
    0x150c: v150c(0x0) = CONST 
    0x150f: RETURNDATACOPY v150c(0x0), v150c(0x0), v150b
    0x1510: v1510 = RETURNDATASIZE 
    0x1511: v1511(0x0) = CONST 
    0x1513: REVERT v1511(0x0), v1510

    Begin block 0x1514
    prev=[0x1500], succ=[0x1526, 0x152a]
    =================================
    0x1519: v1519(0x40) = CONST 
    0x151b: v151b = MLOAD v1519(0x40)
    0x151c: v151c = RETURNDATASIZE 
    0x151d: v151d(0x20) = CONST 
    0x1520: v1520 = LT v151c, v151d(0x20)
    0x1521: v1521 = ISZERO v1520
    0x1522: v1522(0x152a) = CONST 
    0x1525: JUMPI v1522(0x152a), v1521

    Begin block 0x1526
    prev=[0x1514], succ=[]
    =================================
    0x1526: v1526(0x0) = CONST 
    0x1529: REVERT v1526(0x0), v1526(0x0)

    Begin block 0x152a
    prev=[0x1514], succ=[0x13e0]
    =================================
    0x152a_0x2: v152a_2 = PHI v13de(0x0), v152f
    0x152d: v152d(0x1) = CONST 
    0x152f: v152f = ADD v152d(0x1), v152a_2
    0x1530: v1530(0x13e0) = CONST 
    0x1533: JUMP v1530(0x13e0)

    Begin block 0x1534
    prev=[0x13e0], succ=[0x555a2]
    =================================
    0x1535: v1535(0x40) = CONST 
    0x1537: v1537 = MLOAD v1535(0x40)
    0x1538: v1538(0xffffffffffffffff) = CONST 
    0x1542: v1542 = AND v13b7, v1538(0xffffffffffffffff)
    0x1544: v1544(0x1) = CONST 
    0x1546: v1546(0xa0) = CONST 
    0x1548: v1548(0x2) = CONST 
    0x154a: v154a(0x10000000000000000000000000000000000000000) = EXP v1548(0x2), v1546(0xa0)
    0x154b: v154b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v154a(0x10000000000000000000000000000000000000000), v1544(0x1)
    0x154d: v154d = AND v409, v154b(0xffffffffffffffffffffffffffffffffffffffff)
    0x154f: v154f(0x0) = CONST 
    0x1552: v1552(0x0) = CONST 
    0x1555: v1555 = MLOAD v1552(0x0)
    0x1556: v1556(0x20) = CONST 
    0x1558: v1558(0x4046) = CONST 
    0x1560: MSTORE v1552(0x0), v1555
    0x1564: LOG4 v1537, v154f(0x0), v1dd016(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v154f(0x0), v154d, v1542
    0x1567: v1567(0xffffffffffffffff) = CONST 
    0x1570: v1570 = AND v1567(0xffffffffffffffff), v13b7
    0x1579: JUMP v3ef(0x555a2)
    0x1dd016: v1dd016(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x555a2
    prev=[0x1534], succ=[]
    =================================
    0x555a3: v555a3(0x40) = CONST 
    0x555a6: v555a6 = MLOAD v555a3(0x40)
    0x555a9: MSTORE v555a6, v1570
    0x555aa: v555aa = MLOAD v555a3(0x40)
    0x555ae: v555ae = SUB v555a6, v555aa
    0x555af: v555af(0x20) = CONST 
    0x555b1: v555b1 = ADD v555af(0x20), v555ae
    0x555b3: RETURN v555aa, v555b1

}

function 0x3ee1(v3ee1arg0) private {
    Begin block 0x3ee1
    prev=[], succ=[]
    =================================
    0x3ee2: v3ee2(0x40) = CONST 
    0x3ee5: v3ee5 = MLOAD v3ee2(0x40)
    0x3ee6: v3ee6(0x100) = CONST 
    0x3eea: v3eea = ADD v3ee5, v3ee6(0x100)
    0x3eec: MSTORE v3ee2(0x40), v3eea
    0x3eed: v3eed(0x0) = CONST 
    0x3ef1: MSTORE v3ee5, v3eed(0x0)
    0x3ef2: v3ef2(0x20) = CONST 
    0x3ef5: v3ef5 = ADD v3ee5, v3ef2(0x20)
    0x3ef8: MSTORE v3ef5, v3eed(0x0)
    0x3efb: v3efb = ADD v3ee5, v3ee2(0x40)
    0x3efe: MSTORE v3efb, v3eed(0x0)
    0x3eff: v3eff(0x60) = CONST 
    0x3f03: v3f03 = ADD v3ee5, v3eff(0x60)
    0x3f04: MSTORE v3f03, v3eff(0x60)
    0x3f05: v3f05(0x80) = CONST 
    0x3f08: v3f08 = ADD v3ee5, v3f05(0x80)
    0x3f0b: MSTORE v3f08, v3eed(0x0)
    0x3f0c: v3f0c(0xa0) = CONST 
    0x3f0f: v3f0f = ADD v3ee5, v3f0c(0xa0)
    0x3f12: MSTORE v3f0f, v3eed(0x0)
    0x3f13: v3f13(0xc0) = CONST 
    0x3f16: v3f16 = ADD v3ee5, v3f13(0xc0)
    0x3f19: MSTORE v3f16, v3eed(0x0)
    0x3f1a: v3f1a(0xe0) = CONST 
    0x3f1d: v3f1d = ADD v3ee5, v3f1a(0xe0)
    0x3f21: MSTORE v3f1d, v3eed(0x0)
    0x3f23: RETURNPRIVATE v3ee1arg0, v3ee5

}

function 0x3f24(v3f24arg0) private {
    Begin block 0x3f24
    prev=[], succ=[]
    =================================
    0x3f25: v3f25(0xc0) = CONST 
    0x3f27: v3f27(0x40) = CONST 
    0x3f29: v3f29 = MLOAD v3f27(0x40)
    0x3f2c: v3f2c = ADD v3f29, v3f25(0xc0)
    0x3f2d: v3f2d(0x40) = CONST 
    0x3f2f: MSTORE v3f2d(0x40), v3f2c
    0x3f31: v3f31(0x6) = CONST 
    0x3f34: v3f34(0x20) = CONST 
    0x3f37: v3f37(0xc0) = MUL v3f31(0x6), v3f34(0x20)
    0x3f39: v3f39 = CODESIZE 
    0x3f3b: CODECOPY v3f29, v3f39, v3f37(0xc0)
    0x3f42: RETURNPRIVATE v3f24arg0, v3f29

}

function 0x3f43(v3f43arg0) private {
    Begin block 0x3f43
    prev=[], succ=[]
    =================================
    0x3f44: v3f44(0x40) = CONST 
    0x3f47: v3f47 = MLOAD v3f44(0x40)
    0x3f48: v3f48(0xa0) = CONST 
    0x3f4b: v3f4b = ADD v3f47, v3f48(0xa0)
    0x3f4d: MSTORE v3f44(0x40), v3f4b
    0x3f4e: v3f4e(0x0) = CONST 
    0x3f52: MSTORE v3f47, v3f4e(0x0)
    0x3f53: v3f53(0x20) = CONST 
    0x3f56: v3f56 = ADD v3f47, v3f53(0x20)
    0x3f59: MSTORE v3f56, v3f4e(0x0)
    0x3f5c: v3f5c = ADD v3f47, v3f44(0x40)
    0x3f5f: MSTORE v3f5c, v3f4e(0x0)
    0x3f60: v3f60(0x60) = CONST 
    0x3f63: v3f63 = ADD v3f47, v3f60(0x60)
    0x3f66: MSTORE v3f63, v3f4e(0x0)
    0x3f67: v3f67(0x80) = CONST 
    0x3f6a: v3f6a = ADD v3f47, v3f67(0x80)
    0x3f6e: MSTORE v3f6a, v3f4e(0x0)
    0x3f70: RETURNPRIVATE v3f43arg0, v3f47

}

function 0x3f71(v3f71arg0, v3f71arg1, v3f71arg2, v3f71arg3) private {
    Begin block 0x3f71
    prev=[], succ=[0x3fa2, 0x3fb2]
    =================================
    0x3f74: v3f74 = SLOAD v3f71arg2
    0x3f75: v3f75(0x1) = CONST 
    0x3f78: v3f78(0x1) = CONST 
    0x3f7a: v3f7a = AND v3f78(0x1), v3f74
    0x3f7b: v3f7b = ISZERO v3f7a
    0x3f7c: v3f7c(0x100) = CONST 
    0x3f7f: v3f7f = MUL v3f7c(0x100), v3f7b
    0x3f80: v3f80 = SUB v3f7f, v3f75(0x1)
    0x3f81: v3f81 = AND v3f80, v3f74
    0x3f82: v3f82(0x2) = CONST 
    0x3f85: v3f85 = DIV v3f81, v3f82(0x2)
    0x3f87: v3f87(0x0) = CONST 
    0x3f89: MSTORE v3f87(0x0), v3f71arg2
    0x3f8a: v3f8a(0x20) = CONST 
    0x3f8c: v3f8c(0x0) = CONST 
    0x3f8e: v3f8e = SHA3 v3f8c(0x0), v3f8a(0x20)
    0x3f90: v3f90(0x1f) = CONST 
    0x3f92: v3f92 = ADD v3f90(0x1f), v3f85
    0x3f93: v3f93(0x20) = CONST 
    0x3f96: v3f96 = DIV v3f92, v3f93(0x20)
    0x3f98: v3f98 = ADD v3f8e, v3f96
    0x3f9b: v3f9b(0x1f) = CONST 
    0x3f9d: v3f9d = LT v3f9b(0x1f), v3f71arg0
    0x3f9e: v3f9e(0x3fb2) = CONST 
    0x3fa1: JUMPI v3f9e(0x3fb2), v3f9d

    Begin block 0x3fa2
    prev=[0x3f71], succ=[0x3fdf]
    =================================
    0x3fa3: v3fa3 = MLOAD v3f71arg1
    0x3fa4: v3fa4(0xff) = CONST 
    0x3fa6: v3fa6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v3fa4(0xff)
    0x3fa7: v3fa7 = AND v3fa6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v3fa3
    0x3faa: v3faa = ADD v3f71arg0, v3f71arg0
    0x3fab: v3fab = OR v3faa, v3fa7
    0x3fad: SSTORE v3f71arg2, v3fab
    0x3fae: v3fae(0x3fdf) = CONST 
    0x3fb1: JUMP v3fae(0x3fdf)

    Begin block 0x3fdf
    prev=[0x3fb2, 0x3fc4, 0x3fa2], succ=[0xb5a88]
    =================================
    0x3fdf_0x1: v3fdf_1 = PHI v3f8e, v3fd9
    0x3fe1: v3fe1(0xb5a88) = CONST 
    0x3fe7: v3fe7(0x402b) = CONST 
    0x3fea: v3fea_0 = CALLPRIVATE v3fe7(0x402b), v3fdf_1, v3f98, v3fe1(0xb5a88)

    Begin block 0xb5a88
    prev=[0x3fdf], succ=[]
    =================================
    0xb5a8b: RETURNPRIVATE v3f71arg3, v3f71arg2

    Begin block 0x3fb2
    prev=[0x3f71], succ=[0x3fc1, 0x3fdf]
    =================================
    0x3fb5: v3fb5 = ADD v3f71arg0, v3f71arg0
    0x3fb6: v3fb6(0x1) = CONST 
    0x3fb8: v3fb8 = ADD v3fb6(0x1), v3fb5
    0x3fba: SSTORE v3f71arg2, v3fb8
    0x3fbc: v3fbc = ISZERO v3f71arg0
    0x3fbd: v3fbd(0x3fdf) = CONST 
    0x3fc0: JUMPI v3fbd(0x3fdf), v3fbc

    Begin block 0x3fc1
    prev=[0x3fb2], succ=[0x3fc4]
    =================================
    0x3fc3: v3fc3 = ADD v3f71arg1, v3f71arg0
    0x2571c: v2571c(0x3fc4) = CONST 
    0x2573c: JUMP v2571c(0x3fc4)

    Begin block 0x3fc4
    prev=[0x3fc1, 0x3fcd], succ=[0x3fcd, 0x3fdf]
    =================================
    0x3fc4_0x2: v3fc4_2 = PHI v3fd4, v3f71arg1
    0x3fc7: v3fc7 = GT v3fc3, v3fc4_2
    0x3fc8: v3fc8 = ISZERO v3fc7
    0x3fc9: v3fc9(0x3fdf) = CONST 
    0x3fcc: JUMPI v3fc9(0x3fdf), v3fc8

    Begin block 0x3fcd
    prev=[0x3fc4], succ=[0x3fc4]
    =================================
    0x3fcd_0x1: v3fcd_1 = PHI v3f8e, v3fd9
    0x3fcd_0x2: v3fcd_2 = PHI v3fd4, v3f71arg1
    0x3fce: v3fce = MLOAD v3fcd_2
    0x3fd0: SSTORE v3fcd_1, v3fce
    0x3fd2: v3fd2(0x20) = CONST 
    0x3fd4: v3fd4 = ADD v3fd2(0x20), v3fcd_2
    0x3fd7: v3fd7(0x1) = CONST 
    0x3fd9: v3fd9 = ADD v3fd7(0x1), v3fcd_1
    0x3fdb: v3fdb(0x3fc4) = CONST 
    0x3fde: JUMP v3fdb(0x3fc4)

}

function 0x3feb(v3febarg0, v3febarg1, v3febarg2) private {
    Begin block 0x3feb
    prev=[], succ=[0x400c, 0x4011]
    =================================
    0x3fee: v3fee = SLOAD v3febarg1
    0x3fef: v3fef(0x1) = CONST 
    0x3ff2: v3ff2(0x1) = CONST 
    0x3ff4: v3ff4 = AND v3ff2(0x1), v3fee
    0x3ff5: v3ff5 = ISZERO v3ff4
    0x3ff6: v3ff6(0x100) = CONST 
    0x3ff9: v3ff9 = MUL v3ff6(0x100), v3ff5
    0x3ffa: v3ffa = SUB v3ff9, v3fef(0x1)
    0x3ffb: v3ffb = AND v3ffa, v3fee
    0x3ffc: v3ffc(0x2) = CONST 
    0x3fff: v3fff = DIV v3ffb, v3ffc(0x2)
    0x4000: v4000(0x0) = CONST 
    0x4003: SSTORE v3febarg1, v4000(0x0)
    0x4005: v4005(0x1f) = CONST 
    0x4007: v4007 = LT v4005(0x1f), v3fff
    0x4008: v4008(0x4011) = CONST 
    0x400b: JUMPI v4008(0x4011), v4007

    Begin block 0x400c
    prev=[0x3feb], succ=[0xb5aab]
    =================================
    0x400d: v400d(0xb5aab) = CONST 
    0x4010: JUMP v400d(0xb5aab)

    Begin block 0xb5aab
    prev=[0x400c], succ=[]
    =================================
    0xb5aad: RETURNPRIVATE v3febarg2

    Begin block 0x4011
    prev=[0x3feb], succ=[0xb5acd]
    =================================
    0x4012: v4012(0x1f) = CONST 
    0x4014: v4014 = ADD v4012(0x1f), v3fff
    0x4015: v4015(0x20) = CONST 
    0x4018: v4018 = DIV v4014, v4015(0x20)
    0x401a: v401a(0x0) = CONST 
    0x401c: MSTORE v401a(0x0), v3febarg1
    0x401d: v401d(0x20) = CONST 
    0x401f: v401f(0x0) = CONST 
    0x4021: v4021 = SHA3 v401f(0x0), v401d(0x20)
    0x4024: v4024 = ADD v4021, v4018
    0x4026: v4026(0xb5acd) = CONST 
    0x2611c: v2611c(0x402b) = CONST 
    0x2613c: v2613c_0 = CALLPRIVATE v2611c(0x402b), v4021, v4024, v4026(0xb5acd)

    Begin block 0xb5acd
    prev=[0x4011], succ=[]
    =================================
    0xb5acf: RETURNPRIVATE v3febarg2

}

function 0x402b(v402barg0, v402barg1, v402barg2) private {
    Begin block 0x402b
    prev=[], succ=[0xb5aef]
    =================================
    0x402c: v402c(0xb5aef) = CONST 
    0x26b1c: v26b1c(0x4031) = CONST 
    0x26b3c: v26b3c_0 = CALLPRIVATE v26b1c(0x4031), v402barg0, v402barg1, v402c(0xb5aef)

    Begin block 0xb5aef
    prev=[0x402b], succ=[]
    =================================
    0xb5af1: RETURNPRIVATE v402barg2, v26b3c_0

}

function 0x4031(v4031arg0, v4031arg1, v4031arg2) private {
    Begin block 0x4031
    prev=[0x403a], succ=[0x403a, 0xb5b11]
    =================================
    0x4031_0x0: v4031_0 = PHI v4040, v4031arg0
    0x4034: v4034 = GT v4031arg1, v4031_0
    0x4035: v4035 = ISZERO v4034
    0x4036: v4036(0xb5b11) = CONST 
    0x4039: JUMPI v4036(0xb5b11), v4035

    Begin block 0x403a
    prev=[0x4031], succ=[0x4031]
    =================================
    0x403a: v403a(0x0) = CONST 
    0x403a_0x0: v403a_0 = PHI v4040, v4031arg0
    0x403d: SSTORE v403a_0, v403a(0x0)
    0x403e: v403e(0x1) = CONST 
    0x4040: v4040 = ADD v403e(0x1), v403a_0
    0x4041: v4041(0x4031) = CONST 
    0x4044: JUMP v4041(0x4031)

    Begin block 0x4031
    prev=[0x403a], succ=[0x403a, 0xb5b11]
    =================================
    0x4031_0x0: v4031_0 = PHI v4040, v4031arg0
    0x4034: v4034 = GT v4031arg1, v4031_0
    0x4035: v4035 = ISZERO v4034
    0x4036: v4036(0xb5b11) = CONST 
    0x4039: JUMPI v4036(0xb5b11), v4035

    Begin block 0xb5b11
    prev=[0x4031], succ=[]
    =================================
    0xb5b14: RETURNPRIVATE v4031arg2, v4031arg1

}

function getRandom(address,uint256,uint256,uint256)() public {
    Begin block 0x418
    prev=[], succ=[0x420, 0x424]
    =================================
    0x419: v419 = CALLVALUE 
    0x41b: v41b = ISZERO v419
    0x41c: v41c(0x424) = CONST 
    0x41f: JUMPI v41c(0x424), v41b

    Begin block 0x420
    prev=[0x418], succ=[]
    =================================
    0x420: v420(0x0) = CONST 
    0x423: REVERT v420(0x0), v420(0x0)

    Begin block 0x424
    prev=[0x418], succ=[0x555d3]
    =================================
    0x426: v426(0x555d3) = CONST 
    0x429: v429(0x1) = CONST 
    0x42b: v42b(0xa0) = CONST 
    0x42d: v42d(0x2) = CONST 
    0x42f: v42f(0x10000000000000000000000000000000000000000) = EXP v42d(0x2), v42b(0xa0)
    0x430: v430(0xffffffffffffffffffffffffffffffffffffffff) = SUB v42f(0x10000000000000000000000000000000000000000), v429(0x1)
    0x431: v431(0x4) = CONST 
    0x433: v433 = CALLDATALOAD v431(0x4)
    0x434: v434 = AND v433, v430(0xffffffffffffffffffffffffffffffffffffffff)
    0x435: v435(0x24) = CONST 
    0x437: v437 = CALLDATALOAD v435(0x24)
    0x438: v438(0x44) = CONST 
    0x43a: v43a = CALLDATALOAD v438(0x44)
    0x43b: v43b(0x64) = CONST 
    0x43d: v43d = CALLDATALOAD v43b(0x64)
    0x43e: v43e(0x157a) = CONST 
    0x441: v441_0 = CALLPRIVATE v43e(0x157a), v43d, v43a, v437, v434, v426(0x555d3)

    Begin block 0x555d3
    prev=[0x424], succ=[]
    =================================
    0x555d4: v555d4(0x40) = CONST 
    0x555d7: v555d7 = MLOAD v555d4(0x40)
    0x555da: MSTORE v555d7, v441_0
    0x555db: v555db = MLOAD v555d4(0x40)
    0x555df: v555df = SUB v555d7, v555db
    0x555e0: v555e0(0x20) = CONST 
    0x555e2: v555e2 = ADD v555e0(0x20), v555df
    0x555e4: RETURN v555db, v555e2

}

function setOperationContracts(address,address,address)() public {
    Begin block 0x442
    prev=[], succ=[0x44a, 0x44e]
    =================================
    0x443: v443 = CALLVALUE 
    0x445: v445 = ISZERO v443
    0x446: v446(0x44e) = CONST 
    0x449: JUMPI v446(0x44e), v445

    Begin block 0x44a
    prev=[0x442], succ=[]
    =================================
    0x44a: v44a(0x0) = CONST 
    0x44d: REVERT v44a(0x0), v44a(0x0)

    Begin block 0x44e
    prev=[0x442], succ=[0x162c]
    =================================
    0x450: v450(0x55604) = CONST 
    0x453: v453(0x1) = CONST 
    0x455: v455(0xa0) = CONST 
    0x457: v457(0x2) = CONST 
    0x459: v459(0x10000000000000000000000000000000000000000) = EXP v457(0x2), v455(0xa0)
    0x45a: v45a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v459(0x10000000000000000000000000000000000000000), v453(0x1)
    0x45b: v45b(0x4) = CONST 
    0x45d: v45d = CALLDATALOAD v45b(0x4)
    0x45f: v45f = AND v45a(0xffffffffffffffffffffffffffffffffffffffff), v45d
    0x461: v461(0x24) = CONST 
    0x463: v463 = CALLDATALOAD v461(0x24)
    0x465: v465 = AND v45a(0xffffffffffffffffffffffffffffffffffffffff), v463
    0x467: v467(0x44) = CONST 
    0x469: v469 = CALLDATALOAD v467(0x44)
    0x46a: v46a = AND v469, v45a(0xffffffffffffffffffffffffffffffffffffffff)
    0x46b: v46b(0x162c) = CONST 
    0x46e: JUMP v46b(0x162c)

    Begin block 0x162c
    prev=[0x44e], succ=[0x1640, 0x1659]
    =================================
    0x162d: v162d(0x1) = CONST 
    0x162f: v162f = SLOAD v162d(0x1)
    0x1630: v1630(0x1) = CONST 
    0x1632: v1632(0xa0) = CONST 
    0x1634: v1634(0x2) = CONST 
    0x1636: v1636(0x10000000000000000000000000000000000000000) = EXP v1634(0x2), v1632(0xa0)
    0x1637: v1637(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1636(0x10000000000000000000000000000000000000000), v1630(0x1)
    0x1638: v1638 = AND v1637(0xffffffffffffffffffffffffffffffffffffffff), v162f
    0x1639: v1639 = CALLER 
    0x163a: v163a = EQ v1639, v1638
    0x163c: v163c(0x1659) = CONST 
    0x163f: JUMPI v163c(0x1659), v163a

    Begin block 0x1640
    prev=[0x162c], succ=[0x1659]
    =================================
    0x1641: v1641 = CALLER 
    0x1642: v1642(0x0) = CONST 
    0x1646: MSTORE v1642(0x0), v1641
    0x1647: v1647(0x2) = CONST 
    0x1649: v1649(0x20) = CONST 
    0x164b: MSTORE v1649(0x20), v1647(0x2)
    0x164c: v164c(0x40) = CONST 
    0x164f: v164f = SHA3 v1642(0x0), v164c(0x40)
    0x1650: v1650 = SLOAD v164f
    0x1651: v1651(0xff) = CONST 
    0x1653: v1653 = AND v1651(0xff), v1650
    0x1654: v1654 = ISZERO v1653
    0x1655: v1655 = ISZERO v1654
    0x1656: v1656(0x1) = CONST 
    0x1658: v1658 = EQ v1656(0x1), v1655
    0xef1c: vef1c(0x1659) = CONST 
    0xef3c: JUMP vef1c(0x1659)

    Begin block 0x1659
    prev=[0x162c, 0x1640], succ=[0x1660, 0x1664]
    =================================
    0x1659_0x0: v1659_0 = PHI v163a, v1658
    0x165a: v165a = ISZERO v1659_0
    0x165b: v165b = ISZERO v165a
    0x165c: v165c(0x1664) = CONST 
    0x165f: JUMPI v165c(0x1664), v165b

    Begin block 0x1660
    prev=[0x1659], succ=[]
    =================================
    0x1660: v1660(0x0) = CONST 
    0x1663: REVERT v1660(0x0), v1660(0x0)

    Begin block 0x1664
    prev=[0x1659], succ=[0x55604]
    =================================
    0x1665: v1665(0x3) = CONST 
    0x1668: v1668 = SLOAD v1665(0x3)
    0x1669: v1669(0x1) = CONST 
    0x166b: v166b(0xa0) = CONST 
    0x166d: v166d(0x2) = CONST 
    0x166f: v166f(0x10000000000000000000000000000000000000000) = EXP v166d(0x2), v166b(0xa0)
    0x1670: v1670(0xffffffffffffffffffffffffffffffffffffffff) = SUB v166f(0x10000000000000000000000000000000000000000), v1669(0x1)
    0x1673: v1673 = AND v1670(0xffffffffffffffffffffffffffffffffffffffff), v45f
    0x1674: v1674(0x100) = CONST 
    0x1677: v1677 = MUL v1674(0x100), v1673
    0x1678: v1678(0xffffffffffffffffffffffffffffffffffffffff00) = CONST 
    0x168e: v168e(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff) = NOT v1678(0xffffffffffffffffffffffffffffffffffffffff00)
    0x1691: v1691 = AND v1668, v168e(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff)
    0x1692: v1692 = OR v1691, v1677
    0x1694: SSTORE v1665(0x3), v1692
    0x1695: v1695(0x4) = CONST 
    0x1698: v1698 = SLOAD v1695(0x4)
    0x169b: v169b = AND v1670(0xffffffffffffffffffffffffffffffffffffffff), v465
    0x169c: v169c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16b1: v16b1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v169c(0xffffffffffffffffffffffffffffffffffffffff)
    0x16b4: v16b4 = AND v16b1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v1698
    0x16b5: v16b5 = OR v16b4, v169b
    0x16b7: SSTORE v1695(0x4), v16b5
    0x16b8: v16b8(0x5) = CONST 
    0x16bb: v16bb = SLOAD v16b8(0x5)
    0x16bf: v16bf = AND v1670(0xffffffffffffffffffffffffffffffffffffffff), v46a
    0x16c1: v16c1 = AND v16b1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v16bb
    0x16c2: v16c2 = OR v16c1, v16bf
    0x16c4: SSTORE v16b8(0x5), v16c2
    0x16c5: JUMP v450(0x55604)

    Begin block 0x55604
    prev=[0x1664], succ=[]
    =================================
    0x55605: STOP 

}

function dataContract()() public {
    Begin block 0x46f
    prev=[], succ=[0x477, 0x47b]
    =================================
    0x470: v470 = CALLVALUE 
    0x472: v472 = ISZERO v470
    0x473: v473(0x47b) = CONST 
    0x476: JUMPI v473(0x47b), v472

    Begin block 0x477
    prev=[0x46f], succ=[]
    =================================
    0x477: v477(0x0) = CONST 
    0x47a: REVERT v477(0x0), v477(0x0)

    Begin block 0x47b
    prev=[0x46f], succ=[0x16c6]
    =================================
    0x47d: v47d(0x55625) = CONST 
    0x480: v480(0x16c6) = CONST 
    0x483: JUMP v480(0x16c6)

    Begin block 0x16c6
    prev=[0x47b], succ=[0x55625]
    =================================
    0x16c7: v16c7(0x3) = CONST 
    0x16c9: v16c9 = SLOAD v16c7(0x3)
    0x16ca: v16ca(0x100) = CONST 
    0x16ce: v16ce = DIV v16c9, v16ca(0x100)
    0x16cf: v16cf(0x1) = CONST 
    0x16d1: v16d1(0xa0) = CONST 
    0x16d3: v16d3(0x2) = CONST 
    0x16d5: v16d5(0x10000000000000000000000000000000000000000) = EXP v16d3(0x2), v16d1(0xa0)
    0x16d6: v16d6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16d5(0x10000000000000000000000000000000000000000), v16cf(0x1)
    0x16d7: v16d7 = AND v16d6(0xffffffffffffffffffffffffffffffffffffffff), v16ce
    0x16d9: JUMP v47d(0x55625)

    Begin block 0x55625
    prev=[0x16c6], succ=[]
    =================================
    0x55626: v55626(0x40) = CONST 
    0x55629: v55629 = MLOAD v55626(0x40)
    0x5562a: v5562a(0x1) = CONST 
    0x5562c: v5562c(0xa0) = CONST 
    0x5562e: v5562e(0x2) = CONST 
    0x55630: v55630(0x10000000000000000000000000000000000000000) = EXP v5562e(0x2), v5562c(0xa0)
    0x55631: v55631(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55630(0x10000000000000000000000000000000000000000), v5562a(0x1)
    0x55634: v55634 = AND v16d7, v55631(0xffffffffffffffffffffffffffffffffffffffff)
    0x55636: MSTORE v55629, v55634
    0x55637: v55637 = MLOAD v55626(0x40)
    0x5563b: v5563b = SUB v55629, v55637
    0x5563c: v5563c(0x20) = CONST 
    0x5563e: v5563e = ADD v5563c(0x20), v5563b
    0x55640: RETURN v55637, v5563e

}

function moderators(address)() public {
    Begin block 0x484
    prev=[], succ=[0x48c, 0x490]
    =================================
    0x485: v485 = CALLVALUE 
    0x487: v487 = ISZERO v485
    0x488: v488(0x490) = CONST 
    0x48b: JUMPI v488(0x490), v487

    Begin block 0x48c
    prev=[0x484], succ=[]
    =================================
    0x48c: v48c(0x0) = CONST 
    0x48f: REVERT v48c(0x0), v48c(0x0)

    Begin block 0x490
    prev=[0x484], succ=[0x16da]
    =================================
    0x492: v492(0x55660) = CONST 
    0x495: v495(0x1) = CONST 
    0x497: v497(0xa0) = CONST 
    0x499: v499(0x2) = CONST 
    0x49b: v49b(0x10000000000000000000000000000000000000000) = EXP v499(0x2), v497(0xa0)
    0x49c: v49c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v49b(0x10000000000000000000000000000000000000000), v495(0x1)
    0x49d: v49d(0x4) = CONST 
    0x49f: v49f = CALLDATALOAD v49d(0x4)
    0x4a0: v4a0 = AND v49f, v49c(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a1: v4a1(0x16da) = CONST 
    0x4a4: JUMP v4a1(0x16da)

    Begin block 0x16da
    prev=[0x490], succ=[0x55660]
    =================================
    0x16db: v16db(0x2) = CONST 
    0x16dd: v16dd(0x20) = CONST 
    0x16df: MSTORE v16dd(0x20), v16db(0x2)
    0x16e0: v16e0(0x0) = CONST 
    0x16e4: MSTORE v16e0(0x0), v4a0
    0x16e5: v16e5(0x40) = CONST 
    0x16e8: v16e8 = SHA3 v16e0(0x0), v16e5(0x40)
    0x16e9: v16e9 = SLOAD v16e8
    0x16ea: v16ea(0xff) = CONST 
    0x16ec: v16ec = AND v16ea(0xff), v16e9
    0x16ee: JUMP v492(0x55660)

    Begin block 0x55660
    prev=[0x16da], succ=[]
    =================================
    0x55661: v55661(0x40) = CONST 
    0x55664: v55664 = MLOAD v55661(0x40)
    0x55666: v55666 = ISZERO v16ec
    0x55667: v55667 = ISZERO v55666
    0x55669: MSTORE v55664, v55667
    0x5566a: v5566a = MLOAD v55661(0x40)
    0x5566e: v5566e = SUB v55664, v5566a
    0x5566f: v5566f(0x20) = CONST 
    0x55671: v55671 = ADD v5566f(0x20), v5566e
    0x55673: RETURN v5566a, v55671

}

function setTokenURI(uint256,string)() public {
    Begin block 0x4a5
    prev=[], succ=[0x4ad, 0x4b1]
    =================================
    0x4a6: v4a6 = CALLVALUE 
    0x4a8: v4a8 = ISZERO v4a6
    0x4a9: v4a9(0x4b1) = CONST 
    0x4ac: JUMPI v4a9(0x4b1), v4a8

    Begin block 0x4ad
    prev=[0x4a5], succ=[]
    =================================
    0x4ad: v4ad(0x0) = CONST 
    0x4b0: REVERT v4ad(0x0), v4ad(0x0)

    Begin block 0x4b1
    prev=[0x4a5], succ=[0x55693]
    =================================
    0x4b3: v4b3(0x55693) = CONST 
    0x4b6: v4b6(0x4) = CONST 
    0x4b9: v4b9 = CALLDATALOAD v4b6(0x4)
    0x4bb: v4bb(0x24) = CONST 
    0x4be: v4be = CALLDATALOAD v4bb(0x24)
    0x4c1: v4c1 = ADD v4be, v4bb(0x24)
    0x4c3: v4c3 = ADD v4b6(0x4), v4be
    0x4c4: v4c4 = CALLDATALOAD v4c3
    0x4c5: v4c5(0x16ef) = CONST 
    0x4c8: CALLPRIVATE v4c5(0x16ef), v4c4, v4c1, v4b9, v4b3(0x55693)

    Begin block 0x55693
    prev=[0x4b1], succ=[]
    =================================
    0x55694: STOP 

}

function totalSupply()() public {
    Begin block 0x4c9
    prev=[], succ=[0x4d1, 0x4d5]
    =================================
    0x4ca: v4ca = CALLVALUE 
    0x4cc: v4cc = ISZERO v4ca
    0x4cd: v4cd(0x4d5) = CONST 
    0x4d0: JUMPI v4cd(0x4d5), v4cc

    Begin block 0x4d1
    prev=[0x4c9], succ=[]
    =================================
    0x4d1: v4d1(0x0) = CONST 
    0x4d4: REVERT v4d1(0x0), v4d1(0x0)

    Begin block 0x4d5
    prev=[0x4c9], succ=[0x556b4]
    =================================
    0x4d7: v4d7(0x556b4) = CONST 
    0x4da: v4da(0x1766) = CONST 
    0x4dd: v4dd_0 = CALLPRIVATE v4da(0x1766), v4d7(0x556b4)

    Begin block 0x556b4
    prev=[0x4d5], succ=[]
    =================================
    0x556b5: v556b5(0x40) = CONST 
    0x556b8: v556b8 = MLOAD v556b5(0x40)
    0x556bb: MSTORE v556b8, v4dd_0
    0x556bc: v556bc = MLOAD v556b5(0x40)
    0x556c0: v556c0 = SUB v556b8, v556bc
    0x556c1: v556c1(0x20) = CONST 
    0x556c3: v556c3 = ADD v556c1(0x20), v556c0
    0x556c5: RETURN v556bc, v556c3

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x4de
    prev=[], succ=[0x4e6, 0x4ea]
    =================================
    0x4df: v4df = CALLVALUE 
    0x4e1: v4e1 = ISZERO v4df
    0x4e2: v4e2(0x4ea) = CONST 
    0x4e5: JUMPI v4e2(0x4ea), v4e1

    Begin block 0x4e6
    prev=[0x4de], succ=[]
    =================================
    0x4e6: v4e6(0x0) = CONST 
    0x4e9: REVERT v4e6(0x0), v4e6(0x0)

    Begin block 0x4ea
    prev=[0x4de], succ=[0x556e5]
    =================================
    0x4ec: v4ec(0x556e5) = CONST 
    0x4ef: v4ef(0x1) = CONST 
    0x4f1: v4f1(0xa0) = CONST 
    0x4f3: v4f3(0x2) = CONST 
    0x4f5: v4f5(0x10000000000000000000000000000000000000000) = EXP v4f3(0x2), v4f1(0xa0)
    0x4f6: v4f6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f5(0x10000000000000000000000000000000000000000), v4ef(0x1)
    0x4f7: v4f7(0x4) = CONST 
    0x4f9: v4f9 = CALLDATALOAD v4f7(0x4)
    0x4fb: v4fb = AND v4f6(0xffffffffffffffffffffffffffffffffffffffff), v4f9
    0x4fd: v4fd(0x24) = CONST 
    0x4ff: v4ff = CALLDATALOAD v4fd(0x24)
    0x500: v500 = AND v4ff, v4f6(0xffffffffffffffffffffffffffffffffffffffff)
    0x501: v501(0x44) = CONST 
    0x503: v503 = CALLDATALOAD v501(0x44)
    0x504: v504(0x17fc) = CONST 
    0x507: CALLPRIVATE v504(0x17fc), v503, v500, v4fb, v4ec(0x556e5)

    Begin block 0x556e5
    prev=[0x4ea], succ=[]
    =================================
    0x556e6: STOP 

}

function tokenOfOwnerByIndex(address,uint256)() public {
    Begin block 0x508
    prev=[], succ=[0x510, 0x514]
    =================================
    0x509: v509 = CALLVALUE 
    0x50b: v50b = ISZERO v509
    0x50c: v50c(0x514) = CONST 
    0x50f: JUMPI v50c(0x514), v50b

    Begin block 0x510
    prev=[0x508], succ=[]
    =================================
    0x510: v510(0x0) = CONST 
    0x513: REVERT v510(0x0), v510(0x0)

    Begin block 0x514
    prev=[0x508], succ=[0x1961]
    =================================
    0x516: v516(0x55706) = CONST 
    0x519: v519(0x1) = CONST 
    0x51b: v51b(0xa0) = CONST 
    0x51d: v51d(0x2) = CONST 
    0x51f: v51f(0x10000000000000000000000000000000000000000) = EXP v51d(0x2), v51b(0xa0)
    0x520: v520(0xffffffffffffffffffffffffffffffffffffffff) = SUB v51f(0x10000000000000000000000000000000000000000), v519(0x1)
    0x521: v521(0x4) = CONST 
    0x523: v523 = CALLDATALOAD v521(0x4)
    0x524: v524 = AND v523, v520(0xffffffffffffffffffffffffffffffffffffffff)
    0x525: v525(0x24) = CONST 
    0x527: v527 = CALLDATALOAD v525(0x24)
    0x528: v528(0x1961) = CONST 
    0x52b: JUMP v528(0x1961)

    Begin block 0x1961
    prev=[0x514], succ=[0x1975, 0x1979]
    =================================
    0x1962: v1962(0x0) = CONST 
    0x1965: v1965(0x1) = CONST 
    0x1967: v1967(0xa0) = CONST 
    0x1969: v1969(0x2) = CONST 
    0x196b: v196b(0x10000000000000000000000000000000000000000) = EXP v1969(0x2), v1967(0xa0)
    0x196c: v196c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v196b(0x10000000000000000000000000000000000000000), v1965(0x1)
    0x196e: v196e = AND v524, v196c(0xffffffffffffffffffffffffffffffffffffffff)
    0x196f: v196f = ISZERO v196e
    0x1970: v1970 = ISZERO v196f
    0x1971: v1971(0x1979) = CONST 
    0x1974: JUMPI v1971(0x1979), v1970

    Begin block 0x1975
    prev=[0x1961], succ=[]
    =================================
    0x1975: v1975(0x0) = CONST 
    0x1978: REVERT v1975(0x0), v1975(0x0)

    Begin block 0x1979
    prev=[0x1961], succ=[0x19ec, 0x19f0]
    =================================
    0x197b: v197b(0x3) = CONST 
    0x197d: v197d = SLOAD v197b(0x3)
    0x197e: v197e(0x40) = CONST 
    0x1981: v1981 = MLOAD v197e(0x40)
    0x1982: v1982(0x75fe2e3300000000000000000000000000000000000000000000000000000000) = CONST 
    0x19a4: MSTORE v1981, v1982(0x75fe2e3300000000000000000000000000000000000000000000000000000000)
    0x19a5: v19a5(0x1) = CONST 
    0x19a7: v19a7(0xa0) = CONST 
    0x19a9: v19a9(0x2) = CONST 
    0x19ab: v19ab(0x10000000000000000000000000000000000000000) = EXP v19a9(0x2), v19a7(0xa0)
    0x19ac: v19ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19ab(0x10000000000000000000000000000000000000000), v19a5(0x1)
    0x19af: v19af = AND v19ac(0xffffffffffffffffffffffffffffffffffffffff), v524
    0x19b0: v19b0(0x4) = CONST 
    0x19b3: v19b3 = ADD v1981, v19b0(0x4)
    0x19b4: MSTORE v19b3, v19af
    0x19b5: v19b5(0x24) = CONST 
    0x19b8: v19b8 = ADD v1981, v19b5(0x24)
    0x19bb: MSTORE v19b8, v527
    0x19bd: v19bd = MLOAD v197e(0x40)
    0x19be: v19be(0x100) = CONST 
    0x19c3: v19c3 = DIV v197d, v19be(0x100)
    0x19c6: v19c6 = AND v19ac(0xffffffffffffffffffffffffffffffffffffffff), v19c3
    0x19ca: v19ca(0x75fe2e33) = CONST 
    0x19d0: v19d0(0x44) = CONST 
    0x19d4: v19d4 = ADD v1981, v19d0(0x44)
    0x19d6: v19d6(0x20) = CONST 
    0x19dd: v19dd = SUB v1981, v19bd
    0x19de: v19de = ADD v19dd, v19d0(0x44)
    0x19e0: v19e0(0x0) = CONST 
    0x19e4: v19e4 = EXTCODESIZE v19c6
    0x19e5: v19e5 = ISZERO v19e4
    0x19e7: v19e7 = ISZERO v19e5
    0x19e8: v19e8(0x19f0) = CONST 
    0x19eb: JUMPI v19e8(0x19f0), v19e7

    Begin block 0x19ec
    prev=[0x1979], succ=[]
    =================================
    0x19ec: v19ec(0x0) = CONST 
    0x19ef: REVERT v19ec(0x0), v19ec(0x0)

    Begin block 0x19f0
    prev=[0x1979], succ=[0x19fb, 0x1a04]
    =================================
    0x19f2: v19f2 = GAS 
    0x19f3: v19f3 = CALL v19f2, v19c6, v19e0(0x0), v19bd, v19de, v19bd, v19d6(0x20)
    0x19f4: v19f4 = ISZERO v19f3
    0x19f6: v19f6 = ISZERO v19f4
    0x19f7: v19f7(0x1a04) = CONST 
    0x19fa: JUMPI v19f7(0x1a04), v19f6

    Begin block 0x19fb
    prev=[0x19f0], succ=[]
    =================================
    0x19fb: v19fb = RETURNDATASIZE 
    0x19fc: v19fc(0x0) = CONST 
    0x19ff: RETURNDATACOPY v19fc(0x0), v19fc(0x0), v19fb
    0x1a00: v1a00 = RETURNDATASIZE 
    0x1a01: v1a01(0x0) = CONST 
    0x1a03: REVERT v1a01(0x0), v1a00

    Begin block 0x1a04
    prev=[0x19f0], succ=[0x1a16, 0x1a1a]
    =================================
    0x1a09: v1a09(0x40) = CONST 
    0x1a0b: v1a0b = MLOAD v1a09(0x40)
    0x1a0c: v1a0c = RETURNDATASIZE 
    0x1a0d: v1a0d(0x20) = CONST 
    0x1a10: v1a10 = LT v1a0c, v1a0d(0x20)
    0x1a11: v1a11 = ISZERO v1a10
    0x1a12: v1a12(0x1a1a) = CONST 
    0x1a15: JUMPI v1a12(0x1a1a), v1a11

    Begin block 0x1a16
    prev=[0x1a04], succ=[]
    =================================
    0x1a16: v1a16(0x0) = CONST 
    0x1a19: REVERT v1a16(0x0), v1a16(0x0)

    Begin block 0x1a1a
    prev=[0x1a04], succ=[0x55706]
    =================================
    0x1a1c: v1a1c = MLOAD v1a0b
    0x1a1d: v1a1d(0xffffffffffffffff) = CONST 
    0x1a26: v1a26 = AND v1a1d(0xffffffffffffffff), v1a1c
    0x1a2d: JUMP v516(0x55706)

    Begin block 0x55706
    prev=[0x1a1a], succ=[]
    =================================
    0x55707: v55707(0x40) = CONST 
    0x5570a: v5570a = MLOAD v55707(0x40)
    0x5570d: MSTORE v5570a, v1a26
    0x5570e: v5570e = MLOAD v55707(0x40)
    0x55712: v55712 = SUB v5570a, v5570e
    0x55713: v55713(0x20) = CONST 
    0x55715: v55715 = ADD v55713(0x20), v55712
    0x55717: RETURN v5570e, v55715

}

function genLevelExp()() public {
    Begin block 0x52c
    prev=[], succ=[0x534, 0x538]
    =================================
    0x52d: v52d = CALLVALUE 
    0x52f: v52f = ISZERO v52d
    0x530: v530(0x538) = CONST 
    0x533: JUMPI v530(0x538), v52f

    Begin block 0x534
    prev=[0x52c], succ=[]
    =================================
    0x534: v534(0x0) = CONST 
    0x537: REVERT v534(0x0), v534(0x0)

    Begin block 0x538
    prev=[0x52c], succ=[0x55737]
    =================================
    0x53a: v53a(0x55737) = CONST 
    0x53d: v53d(0x1a2e) = CONST 
    0x540: CALLPRIVATE v53d(0x1a2e), v53a(0x55737)

    Begin block 0x55737
    prev=[0x538], succ=[]
    =================================
    0x55738: STOP 

}

function getMonsterCurrentStats(uint64)() public {
    Begin block 0x541
    prev=[], succ=[0x549, 0x54d]
    =================================
    0x542: v542 = CALLVALUE 
    0x544: v544 = ISZERO v542
    0x545: v545(0x54d) = CONST 
    0x548: JUMPI v545(0x54d), v544

    Begin block 0x549
    prev=[0x541], succ=[]
    =================================
    0x549: v549(0x0) = CONST 
    0x54c: REVERT v549(0x0), v549(0x0)

    Begin block 0x54d
    prev=[0x541], succ=[0x1acb]
    =================================
    0x54f: v54f(0x563) = CONST 
    0x552: v552(0xffffffffffffffff) = CONST 
    0x55b: v55b(0x4) = CONST 
    0x55d: v55d = CALLDATALOAD v55b(0x4)
    0x55e: v55e = AND v55d, v552(0xffffffffffffffff)
    0x55f: v55f(0x1acb) = CONST 
    0x562: JUMP v55f(0x1acb)

    Begin block 0x1acb
    prev=[0x54d], succ=[0x1ae1]
    =================================
    0x1acc: v1acc(0x0) = CONST 
    0x1acf: v1acf(0x0) = CONST 
    0x1ad2: v1ad2(0x0) = CONST 
    0x1ad5: v1ad5(0x0) = CONST 
    0x1ad8: v1ad8(0x0) = CONST 
    0x1ada: v1ada(0x1ae1) = CONST 
    0x1add: v1add(0x3ee1) = CONST 
    0x1ae0: v1ae0_0 = CALLPRIVATE v1add(0x3ee1), v1ada(0x1ae1)

    Begin block 0x1ae1
    prev=[0x1acb], succ=[0x1ae9]
    =================================
    0x1ae2: v1ae2(0x1ae9) = CONST 
    0x1ae5: v1ae5(0x3f24) = CONST 
    0x1ae8: v1ae8_0 = CALLPRIVATE v1ae5(0x3f24), v1ae2(0x1ae9)

    Begin block 0x1ae9
    prev=[0x1ae1], succ=[0x1b46, 0x1b4a]
    =================================
    0x1aea: v1aea(0x3) = CONST 
    0x1aec: v1aec = SLOAD v1aea(0x3)
    0x1aed: v1aed(0x40) = CONST 
    0x1af0: v1af0 = MLOAD v1aed(0x40)
    0x1af1: v1af1(0xe5) = CONST 
    0x1af3: v1af3(0x2) = CONST 
    0x1af5: v1af5(0x2000000000000000000000000000000000000000000000000000000000) = EXP v1af3(0x2), v1af1(0xe5)
    0x1af6: v1af6(0x390123) = CONST 
    0x1afa: v1afa(0x720246000000000000000000000000000000000000000000000000000000000) = MUL v1af6(0x390123), v1af5(0x2000000000000000000000000000000000000000000000000000000000)
    0x1afc: MSTORE v1af0, v1afa(0x720246000000000000000000000000000000000000000000000000000000000)
    0x1afd: v1afd(0xffffffffffffffff) = CONST 
    0x1b07: v1b07 = AND v55e, v1afd(0xffffffffffffffff)
    0x1b08: v1b08(0x4) = CONST 
    0x1b0b: v1b0b = ADD v1af0, v1b08(0x4)
    0x1b0c: MSTORE v1b0b, v1b07
    0x1b0e: v1b0e = MLOAD v1aed(0x40)
    0x1b0f: v1b0f(0x100) = CONST 
    0x1b14: v1b14 = DIV v1aec, v1b0f(0x100)
    0x1b15: v1b15(0x1) = CONST 
    0x1b17: v1b17(0xa0) = CONST 
    0x1b19: v1b19(0x2) = CONST 
    0x1b1b: v1b1b(0x10000000000000000000000000000000000000000) = EXP v1b19(0x2), v1b17(0xa0)
    0x1b1c: v1b1c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b1b(0x10000000000000000000000000000000000000000), v1b15(0x1)
    0x1b1d: v1b1d = AND v1b1c(0xffffffffffffffffffffffffffffffffffffffff), v1b14
    0x1b20: v1b20(0x0) = CONST 
    0x1b25: v1b25(0x7202460) = CONST 
    0x1b2b: v1b2b(0x24) = CONST 
    0x1b2f: v1b2f = ADD v1af0, v1b2b(0x24)
    0x1b31: v1b31(0xe0) = CONST 
    0x1b38: v1b38 = SUB v1af0, v1b0e
    0x1b39: v1b39 = ADD v1b38, v1b2b(0x24)
    0x1b3e: v1b3e = EXTCODESIZE v1b1d
    0x1b3f: v1b3f = ISZERO v1b3e
    0x1b41: v1b41 = ISZERO v1b3f
    0x1b42: v1b42(0x1b4a) = CONST 
    0x1b45: JUMPI v1b42(0x1b4a), v1b41

    Begin block 0x1b46
    prev=[0x1ae9], succ=[]
    =================================
    0x1b46: v1b46(0x0) = CONST 
    0x1b49: REVERT v1b46(0x0), v1b46(0x0)

    Begin block 0x1b4a
    prev=[0x1ae9], succ=[0x1b55, 0x1b5e]
    =================================
    0x1b4c: v1b4c = GAS 
    0x1b4d: v1b4d = CALL v1b4c, v1b1d, v1b20(0x0), v1b0e, v1b39, v1b0e, v1b31(0xe0)
    0x1b4e: v1b4e = ISZERO v1b4d
    0x1b50: v1b50 = ISZERO v1b4e
    0x1b51: v1b51(0x1b5e) = CONST 
    0x1b54: JUMPI v1b51(0x1b5e), v1b50

    Begin block 0x1b55
    prev=[0x1b4a], succ=[]
    =================================
    0x1b55: v1b55 = RETURNDATASIZE 
    0x1b56: v1b56(0x0) = CONST 
    0x1b59: RETURNDATACOPY v1b56(0x0), v1b56(0x0), v1b55
    0x1b5a: v1b5a = RETURNDATASIZE 
    0x1b5b: v1b5b(0x0) = CONST 
    0x1b5d: REVERT v1b5b(0x0), v1b5a

    Begin block 0x1b5e
    prev=[0x1b4a], succ=[0x1b70, 0x1b74]
    =================================
    0x1b63: v1b63(0x40) = CONST 
    0x1b65: v1b65 = MLOAD v1b63(0x40)
    0x1b66: v1b66 = RETURNDATASIZE 
    0x1b67: v1b67(0xe0) = CONST 
    0x1b6a: v1b6a = LT v1b66, v1b67(0xe0)
    0x1b6b: v1b6b = ISZERO v1b6a
    0x1b6c: v1b6c(0x1b74) = CONST 
    0x1b6f: JUMPI v1b6c(0x1b74), v1b6b

    Begin block 0x1b70
    prev=[0x1b5e], succ=[]
    =================================
    0x1b70: v1b70(0x0) = CONST 
    0x1b73: REVERT v1b70(0x0), v1b70(0x0)

    Begin block 0x1b74
    prev=[0x1b5e], succ=[0x1bef]
    =================================
    0x1b77: v1b77 = MLOAD v1b65
    0x1b78: v1b78(0x20) = CONST 
    0x1b7c: v1b7c = ADD v1b65, v1b78(0x20)
    0x1b7d: v1b7d = MLOAD v1b7c
    0x1b7e: v1b7e(0x40) = CONST 
    0x1b82: v1b82 = ADD v1b65, v1b7e(0x40)
    0x1b83: v1b83 = MLOAD v1b82
    0x1b84: v1b84(0x60) = CONST 
    0x1b87: v1b87 = ADD v1b65, v1b84(0x60)
    0x1b88: v1b88 = MLOAD v1b87
    0x1b89: v1b89(0x80) = CONST 
    0x1b8d: v1b8d = ADD v1b65, v1b89(0x80)
    0x1b8e: v1b8e = MLOAD v1b8d
    0x1b8f: v1b8f(0xa0) = CONST 
    0x1b93: v1b93 = ADD v1b65, v1b8f(0xa0)
    0x1b94: v1b94 = MLOAD v1b93
    0x1b95: v1b95(0xc0) = CONST 
    0x1b99: v1b99 = ADD v1b95(0xc0), v1b65
    0x1b9a: v1b9a = MLOAD v1b99
    0x1b9b: v1b9b(0xe0) = CONST 
    0x1b9e: v1b9e = ADD v1ae0_0, v1b9b(0xe0)
    0x1b9f: MSTORE v1b9e, v1b9a
    0x1ba0: v1ba0(0xffffffff) = CONST 
    0x1ba7: v1ba7 = AND v1ba0(0xffffffff), v1b94
    0x1baa: v1baa = ADD v1ae0_0, v1b95(0xc0)
    0x1bae: MSTORE v1baa, v1ba7
    0x1bb1: v1bb1 = AND v1ba0(0xffffffff), v1b8e
    0x1bb4: v1bb4 = ADD v1ae0_0, v1b8f(0xa0)
    0x1bb5: MSTORE v1bb4, v1bb1
    0x1bb8: v1bb8 = AND v1ba0(0xffffffff), v1b88
    0x1bbb: v1bbb = ADD v1ae0_0, v1b89(0x80)
    0x1bbe: MSTORE v1bbb, v1bb8
    0x1bbf: v1bbf(0x1) = CONST 
    0x1bc1: v1bc1(0xa0) = CONST 
    0x1bc3: v1bc3(0x2) = CONST 
    0x1bc5: v1bc5(0x10000000000000000000000000000000000000000) = EXP v1bc3(0x2), v1bc1(0xa0)
    0x1bc6: v1bc6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bc5(0x10000000000000000000000000000000000000000), v1bbf(0x1)
    0x1bc9: v1bc9 = AND v1b83, v1bc6(0xffffffffffffffffffffffffffffffffffffffff)
    0x1bcc: v1bcc = ADD v1ae0_0, v1b7e(0x40)
    0x1bd0: MSTORE v1bcc, v1bc9
    0x1bd2: v1bd2 = AND v1ba0(0xffffffff), v1b7d
    0x1bd5: v1bd5 = ADD v1ae0_0, v1b78(0x20)
    0x1bd6: MSTORE v1bd5, v1bd2
    0x1bd7: v1bd7(0xffffffffffffffff) = CONST 
    0x1be0: v1be0 = AND v1bd7(0xffffffffffffffff), v1b77
    0x1be2: MSTORE v1ae0_0, v1be0
    0x1be3: v1be3(0x0) = CONST 
    0x1be7: v1be7(0x1bef) = CONST 
    0x1beb: v1beb(0x2b06) = CONST 
    0x1bee: v1bee_0 = CALLPRIVATE v1beb(0x2b06), v1bb8, v1be7(0x1bef)

    Begin block 0x1bef
    prev=[0x1b74], succ=[0x1bf9]
    =================================
    0x1bf0: v1bf0(0xff) = CONST 
    0x1bf2: v1bf2 = AND v1bf0(0xff), v1bee_0
    0x1bf5: v1bf5(0x0) = CONST 
    0x1211c: v1211c(0x1bf9) = CONST 
    0x1213c: JUMP v1211c(0x1bf9)

    Begin block 0x1bf9
    prev=[0x1bef, 0x1cb9], succ=[0x1c03, 0x1cc6]
    =================================
    0x1bf9_0x0: v1bf9_0 = PHI v1bf5(0x0), v1cc1
    0x1bfa: v1bfa(0x6) = CONST 
    0x1bfd: v1bfd = LT v1bf9_0, v1bfa(0x6)
    0x1bfe: v1bfe = ISZERO v1bfd
    0x1bff: v1bff(0x1cc6) = CONST 
    0x1c02: JUMPI v1bff(0x1cc6), v1bfe

    Begin block 0x1c03
    prev=[0x1bf9], succ=[0x1c36, 0x1c37]
    =================================
    0x1c04: v1c04(0x1) = CONST 
    0x1c06: v1c06(0xa0) = CONST 
    0x1c08: v1c08(0x2) = CONST 
    0x1c0a: v1c0a(0x10000000000000000000000000000000000000000) = EXP v1c08(0x2), v1c06(0xa0)
    0x1c0b: v1c0b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c0a(0x10000000000000000000000000000000000000000), v1c04(0x1)
    0x1c0c: v1c0c = AND v1c0b(0xffffffffffffffffffffffffffffffffffffffff), v1b1d
    0x1c0d: v1c0d(0x62b21ad7) = CONST 
    0x1c12: v1c12(0x3) = CONST 
    0x1c16: v1c16(0x40) = CONST 
    0x1c18: v1c18 = MLOAD v1c16(0x40)
    0x1c1a: v1c1a(0xffffffff) = CONST 
    0x1c1f: v1c1f(0x62b21ad7) = AND v1c1a(0xffffffff), v1c0d(0x62b21ad7)
    0x1c20: v1c20(0xe0) = CONST 
    0x1c22: v1c22(0x2) = CONST 
    0x1c24: v1c24(0x100000000000000000000000000000000000000000000000000000000) = EXP v1c22(0x2), v1c20(0xe0)
    0x1c25: v1c25(0x62b21ad700000000000000000000000000000000000000000000000000000000) = MUL v1c24(0x100000000000000000000000000000000000000000000000000000000), v1c1f(0x62b21ad7)
    0x1c27: MSTORE v1c18, v1c25(0x62b21ad700000000000000000000000000000000000000000000000000000000)
    0x1c28: v1c28(0x4) = CONST 
    0x1c2a: v1c2a = ADD v1c28(0x4), v1c18
    0x1c2d: v1c2d(0x4) = CONST 
    0x1c30: v1c30(0x0) = GT v1c12(0x3), v1c2d(0x4)
    0x1c31: v1c31(0x1) = ISZERO v1c30(0x0)
    0x1c32: v1c32(0x1c37) = CONST 
    0x1c35: JUMPI v1c32(0x1c37), v1c31(0x1)

    Begin block 0x1c36
    prev=[0x1c03], succ=[]
    =================================
    0x1c36: THROW 

    Begin block 0x1c37
    prev=[0x1c03], succ=[0x1c7a, 0x1c7e]
    =================================
    0x1c37_0x3: v1c37_3 = PHI v1bf5(0x0), v1cc1
    0x1c38: v1c38(0xff) = CONST 
    0x1c3a: v1c3a = AND v1c38(0xff), v1c12(0x3)
    0x1c3c: MSTORE v1c2a, v1c3a
    0x1c3d: v1c3d(0x20) = CONST 
    0x1c3f: v1c3f = ADD v1c3d(0x20), v1c2a
    0x1c41: v1c41(0xffffffffffffffff) = CONST 
    0x1c4a: v1c4a = AND v1c41(0xffffffffffffffff), v55e
    0x1c4b: v1c4b(0xffffffffffffffff) = CONST 
    0x1c54: v1c54 = AND v1c4b(0xffffffffffffffff), v1c4a
    0x1c56: MSTORE v1c3f, v1c54
    0x1c57: v1c57(0x20) = CONST 
    0x1c59: v1c59 = ADD v1c57(0x20), v1c3f
    0x1c5c: MSTORE v1c59, v1c37_3
    0x1c5d: v1c5d(0x20) = CONST 
    0x1c5f: v1c5f = ADD v1c5d(0x20), v1c59
    0x1c65: v1c65(0x20) = CONST 
    0x1c67: v1c67(0x40) = CONST 
    0x1c69: v1c69 = MLOAD v1c67(0x40)
    0x1c6c: v1c6c = SUB v1c5f, v1c69
    0x1c6e: v1c6e(0x0) = CONST 
    0x1c72: v1c72 = EXTCODESIZE v1c0c
    0x1c73: v1c73 = ISZERO v1c72
    0x1c75: v1c75 = ISZERO v1c73
    0x1c76: v1c76(0x1c7e) = CONST 
    0x1c79: JUMPI v1c76(0x1c7e), v1c75

    Begin block 0x1c7a
    prev=[0x1c37], succ=[]
    =================================
    0x1c7a: v1c7a(0x0) = CONST 
    0x1c7d: REVERT v1c7a(0x0), v1c7a(0x0)

    Begin block 0x1c7e
    prev=[0x1c37], succ=[0x1c89, 0x1c92]
    =================================
    0x1c80: v1c80 = GAS 
    0x1c81: v1c81 = CALL v1c80, v1c0c, v1c6e(0x0), v1c69, v1c6c, v1c69, v1c65(0x20)
    0x1c82: v1c82 = ISZERO v1c81
    0x1c84: v1c84 = ISZERO v1c82
    0x1c85: v1c85(0x1c92) = CONST 
    0x1c88: JUMPI v1c85(0x1c92), v1c84

    Begin block 0x1c89
    prev=[0x1c7e], succ=[]
    =================================
    0x1c89: v1c89 = RETURNDATASIZE 
    0x1c8a: v1c8a(0x0) = CONST 
    0x1c8d: RETURNDATACOPY v1c8a(0x0), v1c8a(0x0), v1c89
    0x1c8e: v1c8e = RETURNDATASIZE 
    0x1c8f: v1c8f(0x0) = CONST 
    0x1c91: REVERT v1c8f(0x0), v1c8e

    Begin block 0x1c92
    prev=[0x1c7e], succ=[0x1ca4, 0x1ca8]
    =================================
    0x1c97: v1c97(0x40) = CONST 
    0x1c99: v1c99 = MLOAD v1c97(0x40)
    0x1c9a: v1c9a = RETURNDATASIZE 
    0x1c9b: v1c9b(0x20) = CONST 
    0x1c9e: v1c9e = LT v1c9a, v1c9b(0x20)
    0x1c9f: v1c9f = ISZERO v1c9e
    0x1ca0: v1ca0(0x1ca8) = CONST 
    0x1ca3: JUMPI v1ca0(0x1ca8), v1c9f

    Begin block 0x1ca4
    prev=[0x1c92], succ=[]
    =================================
    0x1ca4: v1ca4(0x0) = CONST 
    0x1ca7: REVERT v1ca4(0x0), v1ca4(0x0)

    Begin block 0x1ca8
    prev=[0x1c92], succ=[0x1cb8, 0x1cb9]
    =================================
    0x1ca8_0x2: v1ca8_2 = PHI v1bf5(0x0), v1cc1
    0x1caa: v1caa = MLOAD v1c99
    0x1cab: v1cab(0xff) = CONST 
    0x1cad: v1cad = AND v1cab(0xff), v1caa
    0x1cb0: v1cb0(0x6) = CONST 
    0x1cb3: v1cb3 = LT v1ca8_2, v1cb0(0x6)
    0x1cb4: v1cb4(0x1cb9) = CONST 
    0x1cb7: JUMPI v1cb4(0x1cb9), v1cb3

    Begin block 0x1cb8
    prev=[0x1ca8], succ=[]
    =================================
    0x1cb8: THROW 

    Begin block 0x1cb9
    prev=[0x1ca8], succ=[0x1bf9]
    =================================
    0x1cb9_0x0: v1cb9_0 = PHI v1bf5(0x0), v1cc1
    0x1cb9_0x3: v1cb9_3 = PHI v1bf5(0x0), v1cc1
    0x1cba: v1cba(0x20) = CONST 
    0x1cbc: v1cbc = MUL v1cba(0x20), v1cb9_0
    0x1cbd: v1cbd = ADD v1cbc, v1ae8_0
    0x1cbe: MSTORE v1cbd, v1cad
    0x1cbf: v1cbf(0x1) = CONST 
    0x1cc1: v1cc1 = ADD v1cbf(0x1), v1cb9_3
    0x1cc2: v1cc2(0x1bf9) = CONST 
    0x1cc5: JUMP v1cc2(0x1bf9)

    Begin block 0x1cc6
    prev=[0x1bf9], succ=[0x1cca]
    =================================
    0x1cc8: v1cc8(0x0) = CONST 
    0x12b1c: v12b1c(0x1cca) = CONST 
    0x12b3c: JUMP v12b1c(0x1cca)

    Begin block 0x1cca
    prev=[0x1cc6, 0x1d75], succ=[0x1cd4, 0x1d88]
    =================================
    0x1cca_0x0: v1cca_0 = PHI v1cc8(0x0), v1d83
    0x1ccb: v1ccb(0x6) = CONST 
    0x1cce: v1cce = LT v1cca_0, v1ccb(0x6)
    0x1ccf: v1ccf = ISZERO v1cce
    0x1cd0: v1cd0(0x1d88) = CONST 
    0x1cd3: JUMPI v1cd0(0x1d88), v1ccf

    Begin block 0x1cd4
    prev=[0x1cca], succ=[0x1d32, 0x1d36]
    =================================
    0x1cd4: v1cd4(0x20) = CONST 
    0x1cd4_0x0: v1cd4_0 = PHI v1cc8(0x0), v1d83
    0x1cd8: v1cd8 = ADD v1cd4(0x20), v1ae0_0
    0x1cd9: v1cd9 = MLOAD v1cd8
    0x1cda: v1cda(0x40) = CONST 
    0x1cdd: v1cdd = MLOAD v1cda(0x40)
    0x1cde: v1cde(0xe0) = CONST 
    0x1ce0: v1ce0(0x2) = CONST 
    0x1ce2: v1ce2(0x100000000000000000000000000000000000000000000000000000000) = EXP v1ce0(0x2), v1cde(0xe0)
    0x1ce3: v1ce3(0x62b21ad7) = CONST 
    0x1ce8: v1ce8(0x62b21ad700000000000000000000000000000000000000000000000000000000) = MUL v1ce3(0x62b21ad7), v1ce2(0x100000000000000000000000000000000000000000000000000000000)
    0x1cea: MSTORE v1cdd, v1ce8(0x62b21ad700000000000000000000000000000000000000000000000000000000)
    0x1ceb: v1ceb(0x1) = CONST 
    0x1ced: v1ced(0x4) = CONST 
    0x1cf0: v1cf0 = ADD v1cdd, v1ced(0x4)
    0x1cf1: MSTORE v1cf0, v1ceb(0x1)
    0x1cf2: v1cf2(0xffffffff) = CONST 
    0x1cf9: v1cf9 = AND v1cd9, v1cf2(0xffffffff)
    0x1cfa: v1cfa(0x24) = CONST 
    0x1cfd: v1cfd = ADD v1cdd, v1cfa(0x24)
    0x1cfe: MSTORE v1cfd, v1cf9
    0x1cff: v1cff(0x44) = CONST 
    0x1d02: v1d02 = ADD v1cdd, v1cff(0x44)
    0x1d05: MSTORE v1d02, v1cd4_0
    0x1d06: v1d06 = MLOAD v1cda(0x40)
    0x1d09: v1d09(0x1) = CONST 
    0x1d0b: v1d0b(0xa0) = CONST 
    0x1d0d: v1d0d(0x2) = CONST 
    0x1d0f: v1d0f(0x10000000000000000000000000000000000000000) = EXP v1d0d(0x2), v1d0b(0xa0)
    0x1d10: v1d10(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d0f(0x10000000000000000000000000000000000000000), v1d09(0x1)
    0x1d12: v1d12 = AND v1b1d, v1d10(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d14: v1d14(0x62b21ad7) = CONST 
    0x1d1a: v1d1a(0x64) = CONST 
    0x1d1e: v1d1e = ADD v1cdd, v1d1a(0x64)
    0x1d23: v1d23 = SUB v1cdd, v1d06
    0x1d24: v1d24 = ADD v1d23, v1d1a(0x64)
    0x1d26: v1d26(0x0) = CONST 
    0x1d2a: v1d2a = EXTCODESIZE v1d12
    0x1d2b: v1d2b = ISZERO v1d2a
    0x1d2d: v1d2d = ISZERO v1d2b
    0x1d2e: v1d2e(0x1d36) = CONST 
    0x1d31: JUMPI v1d2e(0x1d36), v1d2d

    Begin block 0x1d32
    prev=[0x1cd4], succ=[]
    =================================
    0x1d32: v1d32(0x0) = CONST 
    0x1d35: REVERT v1d32(0x0), v1d32(0x0)

    Begin block 0x1d36
    prev=[0x1cd4], succ=[0x1d41, 0x1d4a]
    =================================
    0x1d38: v1d38 = GAS 
    0x1d39: v1d39 = CALL v1d38, v1d12, v1d26(0x0), v1d06, v1d24, v1d06, v1cd4(0x20)
    0x1d3a: v1d3a = ISZERO v1d39
    0x1d3c: v1d3c = ISZERO v1d3a
    0x1d3d: v1d3d(0x1d4a) = CONST 
    0x1d40: JUMPI v1d3d(0x1d4a), v1d3c

    Begin block 0x1d41
    prev=[0x1d36], succ=[]
    =================================
    0x1d41: v1d41 = RETURNDATASIZE 
    0x1d42: v1d42(0x0) = CONST 
    0x1d45: RETURNDATACOPY v1d42(0x0), v1d42(0x0), v1d41
    0x1d46: v1d46 = RETURNDATASIZE 
    0x1d47: v1d47(0x0) = CONST 
    0x1d49: REVERT v1d47(0x0), v1d46

    Begin block 0x1d4a
    prev=[0x1d36], succ=[0x1d5c, 0x1d60]
    =================================
    0x1d4f: v1d4f(0x40) = CONST 
    0x1d51: v1d51 = MLOAD v1d4f(0x40)
    0x1d52: v1d52 = RETURNDATASIZE 
    0x1d53: v1d53(0x20) = CONST 
    0x1d56: v1d56 = LT v1d52, v1d53(0x20)
    0x1d57: v1d57 = ISZERO v1d56
    0x1d58: v1d58(0x1d60) = CONST 
    0x1d5b: JUMPI v1d58(0x1d60), v1d57

    Begin block 0x1d5c
    prev=[0x1d4a], succ=[]
    =================================
    0x1d5c: v1d5c(0x0) = CONST 
    0x1d5f: REVERT v1d5c(0x0), v1d5c(0x0)

    Begin block 0x1d60
    prev=[0x1d4a], succ=[0x1d74, 0x1d75]
    =================================
    0x1d60_0x3: v1d60_3 = PHI v1cc8(0x0), v1d83
    0x1d62: v1d62 = MLOAD v1d51
    0x1d63: v1d63(0xff) = CONST 
    0x1d65: v1d65 = AND v1d63(0xff), v1d62
    0x1d66: v1d66 = MUL v1d65, v1bf2
    0x1d67: v1d67(0x3) = CONST 
    0x1d69: v1d69 = MUL v1d67(0x3), v1d66
    0x1d6c: v1d6c(0x6) = CONST 
    0x1d6f: v1d6f = LT v1d60_3, v1d6c(0x6)
    0x1d70: v1d70(0x1d75) = CONST 
    0x1d73: JUMPI v1d70(0x1d75), v1d6f

    Begin block 0x1d74
    prev=[0x1d60], succ=[]
    =================================
    0x1d74: THROW 

    Begin block 0x1d75
    prev=[0x1d60], succ=[0x1cca]
    =================================
    0x1d75_0x0: v1d75_0 = PHI v1cc8(0x0), v1d83
    0x1d75_0x3: v1d75_3 = PHI v1cc8(0x0), v1d83
    0x1d76: v1d76(0x20) = CONST 
    0x1d78: v1d78 = MUL v1d76(0x20), v1d75_0
    0x1d79: v1d79 = ADD v1d78, v1ae8_0
    0x1d7b: v1d7b = MLOAD v1d79
    0x1d7e: v1d7e = ADD v1d69, v1d7b
    0x1d80: MSTORE v1d79, v1d7e
    0x1d81: v1d81(0x1) = CONST 
    0x1d83: v1d83 = ADD v1d81(0x1), v1d75_3
    0x1d84: v1d84(0x1cca) = CONST 
    0x1d87: JUMP v1d84(0x1cca)

    Begin block 0x1d88
    prev=[0x1cca], succ=[0x563]
    =================================
    0x1d89: v1d89(0x80) = CONST 
    0x1d8c: v1d8c = ADD v1ae0_0, v1d89(0x80)
    0x1d8d: v1d8d = MLOAD v1d8c
    0x1d90: v1d90(0x0) = CONST 
    0x1d92: v1d92(0x20) = CONST 
    0x1d94: v1d94(0x0) = MUL v1d92(0x20), v1d90(0x0)
    0x1d95: v1d95 = ADD v1d94(0x0), v1ae8_0
    0x1d96: v1d96 = MLOAD v1d95
    0x1d98: v1d98(0x1) = CONST 
    0x1d9a: v1d9a(0x20) = CONST 
    0x1d9c: v1d9c(0x20) = MUL v1d9a(0x20), v1d98(0x1)
    0x1d9d: v1d9d = ADD v1d9c(0x20), v1ae8_0
    0x1d9e: v1d9e = MLOAD v1d9d
    0x1da0: v1da0(0x2) = CONST 
    0x1da2: v1da2(0x20) = CONST 
    0x1da4: v1da4(0x40) = MUL v1da2(0x20), v1da0(0x2)
    0x1da5: v1da5 = ADD v1da4(0x40), v1ae8_0
    0x1da6: v1da6 = MLOAD v1da5
    0x1da8: v1da8(0x3) = CONST 
    0x1daa: v1daa(0x20) = CONST 
    0x1dac: v1dac(0x60) = MUL v1daa(0x20), v1da8(0x3)
    0x1dad: v1dad = ADD v1dac(0x60), v1ae8_0
    0x1dae: v1dae = MLOAD v1dad
    0x1db0: v1db0(0x4) = CONST 
    0x1db2: v1db2(0x20) = CONST 
    0x1db4: v1db4(0x80) = MUL v1db2(0x20), v1db0(0x4)
    0x1db5: v1db5 = ADD v1db4(0x80), v1ae8_0
    0x1db6: v1db6 = MLOAD v1db5
    0x1db8: v1db8(0x5) = CONST 
    0x1dba: v1dba(0x20) = CONST 
    0x1dbc: v1dbc(0xa0) = MUL v1dba(0x20), v1db8(0x5)
    0x1dbd: v1dbd = ADD v1dbc(0xa0), v1ae8_0
    0x1dbe: v1dbe = MLOAD v1dbd
    0x1dc0: v1dc0(0xffffffff) = CONST 
    0x1dc5: v1dc5 = AND v1dc0(0xffffffff), v1d8d
    0x1de5: JUMP v54f(0x563)

    Begin block 0x563
    prev=[0x1d88], succ=[]
    =================================
    0x564: v564(0x40) = CONST 
    0x567: v567 = MLOAD v564(0x40)
    0x56a: MSTORE v567, v1dc5
    0x56b: v56b(0x20) = CONST 
    0x56e: v56e = ADD v567, v56b(0x20)
    0x572: MSTORE v56e, v1bf2
    0x575: v575 = ADD v564(0x40), v567
    0x579: MSTORE v575, v1d96
    0x57a: v57a(0x60) = CONST 
    0x57d: v57d = ADD v567, v57a(0x60)
    0x581: MSTORE v57d, v1d9e
    0x582: v582(0x80) = CONST 
    0x585: v585 = ADD v567, v582(0x80)
    0x589: MSTORE v585, v1da6
    0x58a: v58a(0xa0) = CONST 
    0x58d: v58d = ADD v567, v58a(0xa0)
    0x58e: MSTORE v58d, v1dae
    0x58f: v58f(0xc0) = CONST 
    0x592: v592 = ADD v567, v58f(0xc0)
    0x593: MSTORE v592, v1db6
    0x594: v594(0xe0) = CONST 
    0x597: v597 = ADD v567, v594(0xe0)
    0x598: MSTORE v597, v1dbe
    0x599: v599 = MLOAD v564(0x40)
    0x59d: v59d = SUB v567, v599
    0x59e: v59e(0x100) = CONST 
    0x5a1: v5a1 = ADD v59e(0x100), v59d
    0x5a3: RETURN v599, v5a1

}

function 0x55892(v55892arg0, v55892arg1) private {
    Begin block 0x55892
    prev=[], succ=[]
    =================================
    0x55894: RETURNPRIVATE v55892arg1, v55892arg0

}

function battleContract()() public {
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
    prev=[0x5a4], succ=[0x1de6]
    =================================
    0x5b2: v5b2(0x55758) = CONST 
    0x5b5: v5b5(0x1de6) = CONST 
    0x5b8: JUMP v5b5(0x1de6)

    Begin block 0x1de6
    prev=[0x5b0], succ=[0x55758]
    =================================
    0x1de7: v1de7(0x4) = CONST 
    0x1de9: v1de9 = SLOAD v1de7(0x4)
    0x1dea: v1dea(0x1) = CONST 
    0x1dec: v1dec(0xa0) = CONST 
    0x1dee: v1dee(0x2) = CONST 
    0x1df0: v1df0(0x10000000000000000000000000000000000000000) = EXP v1dee(0x2), v1dec(0xa0)
    0x1df1: v1df1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1df0(0x10000000000000000000000000000000000000000), v1dea(0x1)
    0x1df2: v1df2 = AND v1df1(0xffffffffffffffffffffffffffffffffffffffff), v1de9
    0x1df4: JUMP v5b2(0x55758)

    Begin block 0x55758
    prev=[0x1de6], succ=[]
    =================================
    0x55759: v55759(0x40) = CONST 
    0x5575c: v5575c = MLOAD v55759(0x40)
    0x5575d: v5575d(0x1) = CONST 
    0x5575f: v5575f(0xa0) = CONST 
    0x55761: v55761(0x2) = CONST 
    0x55763: v55763(0x10000000000000000000000000000000000000000) = EXP v55761(0x2), v5575f(0xa0)
    0x55764: v55764(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55763(0x10000000000000000000000000000000000000000), v5575d(0x1)
    0x55767: v55767 = AND v1df2, v55764(0xffffffffffffffffffffffffffffffffffffffff)
    0x55769: MSTORE v5575c, v55767
    0x5576a: v5576a = MLOAD v55759(0x40)
    0x5576e: v5576e = SUB v5575c, v5576a
    0x5576f: v5576f(0x20) = CONST 
    0x55771: v55771 = ADD v5576f(0x20), v5576e
    0x55773: RETURN v5576a, v55771

}

function safeTransferFrom(address,address,uint256)() public {
    Begin block 0x5b9
    prev=[], succ=[0x5c1, 0x5c5]
    =================================
    0x5ba: v5ba = CALLVALUE 
    0x5bc: v5bc = ISZERO v5ba
    0x5bd: v5bd(0x5c5) = CONST 
    0x5c0: JUMPI v5bd(0x5c5), v5bc

    Begin block 0x5c1
    prev=[0x5b9], succ=[]
    =================================
    0x5c1: v5c1(0x0) = CONST 
    0x5c4: REVERT v5c1(0x0), v5c1(0x0)

    Begin block 0x5c5
    prev=[0x5b9], succ=[0x55793]
    =================================
    0x5c7: v5c7(0x55793) = CONST 
    0x5ca: v5ca(0x1) = CONST 
    0x5cc: v5cc(0xa0) = CONST 
    0x5ce: v5ce(0x2) = CONST 
    0x5d0: v5d0(0x10000000000000000000000000000000000000000) = EXP v5ce(0x2), v5cc(0xa0)
    0x5d1: v5d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d0(0x10000000000000000000000000000000000000000), v5ca(0x1)
    0x5d2: v5d2(0x4) = CONST 
    0x5d4: v5d4 = CALLDATALOAD v5d2(0x4)
    0x5d6: v5d6 = AND v5d1(0xffffffffffffffffffffffffffffffffffffffff), v5d4
    0x5d8: v5d8(0x24) = CONST 
    0x5da: v5da = CALLDATALOAD v5d8(0x24)
    0x5db: v5db = AND v5da, v5d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5dc: v5dc(0x44) = CONST 
    0x5de: v5de = CALLDATALOAD v5dc(0x44)
    0x5df: v5df(0x1df5) = CONST 
    0x5e2: CALLPRIVATE v5df(0x1df5), v5de, v5db, v5d6, v5c7(0x55793)

    Begin block 0x55793
    prev=[0x5c5], succ=[]
    =================================
    0x55794: STOP 

}

function setClassWhitelist(uint32,bool)() public {
    Begin block 0x5e3
    prev=[], succ=[0x5eb, 0x5ef]
    =================================
    0x5e4: v5e4 = CALLVALUE 
    0x5e6: v5e6 = ISZERO v5e4
    0x5e7: v5e7(0x5ef) = CONST 
    0x5ea: JUMPI v5e7(0x5ef), v5e6

    Begin block 0x5eb
    prev=[0x5e3], succ=[]
    =================================
    0x5eb: v5eb(0x0) = CONST 
    0x5ee: REVERT v5eb(0x0), v5eb(0x0)

    Begin block 0x5ef
    prev=[0x5e3], succ=[0x1e11]
    =================================
    0x5f1: v5f1(0x557b4) = CONST 
    0x5f4: v5f4(0xffffffff) = CONST 
    0x5f9: v5f9(0x4) = CONST 
    0x5fb: v5fb = CALLDATALOAD v5f9(0x4)
    0x5fc: v5fc = AND v5fb, v5f4(0xffffffff)
    0x5fd: v5fd(0x24) = CONST 
    0x5ff: v5ff = CALLDATALOAD v5fd(0x24)
    0x600: v600 = ISZERO v5ff
    0x601: v601 = ISZERO v600
    0x602: v602(0x1e11) = CONST 
    0x605: JUMP v602(0x1e11)

    Begin block 0x1e11
    prev=[0x5ef], succ=[0x1e25, 0x1e3e]
    =================================
    0x1e12: v1e12(0x1) = CONST 
    0x1e14: v1e14 = SLOAD v1e12(0x1)
    0x1e15: v1e15(0x1) = CONST 
    0x1e17: v1e17(0xa0) = CONST 
    0x1e19: v1e19(0x2) = CONST 
    0x1e1b: v1e1b(0x10000000000000000000000000000000000000000) = EXP v1e19(0x2), v1e17(0xa0)
    0x1e1c: v1e1c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e1b(0x10000000000000000000000000000000000000000), v1e15(0x1)
    0x1e1d: v1e1d = AND v1e1c(0xffffffffffffffffffffffffffffffffffffffff), v1e14
    0x1e1e: v1e1e = CALLER 
    0x1e1f: v1e1f = EQ v1e1e, v1e1d
    0x1e21: v1e21(0x1e3e) = CONST 
    0x1e24: JUMPI v1e21(0x1e3e), v1e1f

    Begin block 0x1e25
    prev=[0x1e11], succ=[0x1e3e]
    =================================
    0x1e26: v1e26 = CALLER 
    0x1e27: v1e27(0x0) = CONST 
    0x1e2b: MSTORE v1e27(0x0), v1e26
    0x1e2c: v1e2c(0x2) = CONST 
    0x1e2e: v1e2e(0x20) = CONST 
    0x1e30: MSTORE v1e2e(0x20), v1e2c(0x2)
    0x1e31: v1e31(0x40) = CONST 
    0x1e34: v1e34 = SHA3 v1e27(0x0), v1e31(0x40)
    0x1e35: v1e35 = SLOAD v1e34
    0x1e36: v1e36(0xff) = CONST 
    0x1e38: v1e38 = AND v1e36(0xff), v1e35
    0x1e39: v1e39 = ISZERO v1e38
    0x1e3a: v1e3a = ISZERO v1e39
    0x1e3b: v1e3b(0x1) = CONST 
    0x1e3d: v1e3d = EQ v1e3b(0x1), v1e3a
    0x1351c: v1351c(0x1e3e) = CONST 
    0x1353c: JUMP v1351c(0x1e3e)

    Begin block 0x1e3e
    prev=[0x1e11, 0x1e25], succ=[0x1e45, 0x1e49]
    =================================
    0x1e3e_0x0: v1e3e_0 = PHI v1e1f, v1e3d
    0x1e3f: v1e3f = ISZERO v1e3e_0
    0x1e40: v1e40 = ISZERO v1e3f
    0x1e41: v1e41(0x1e49) = CONST 
    0x1e44: JUMPI v1e41(0x1e49), v1e40

    Begin block 0x1e45
    prev=[0x1e3e], succ=[]
    =================================
    0x1e45: v1e45(0x0) = CONST 
    0x1e48: REVERT v1e45(0x0), v1e45(0x0)

    Begin block 0x1e49
    prev=[0x1e3e], succ=[0x557b4]
    =================================
    0x1e4a: v1e4a(0xffffffff) = CONST 
    0x1e52: v1e52 = AND v1e4a(0xffffffff), v5fc
    0x1e53: v1e53(0x0) = CONST 
    0x1e57: MSTORE v1e53(0x0), v1e52
    0x1e58: v1e58(0xd) = CONST 
    0x1e5a: v1e5a(0x20) = CONST 
    0x1e5c: MSTORE v1e5a(0x20), v1e58(0xd)
    0x1e5d: v1e5d(0x40) = CONST 
    0x1e60: v1e60 = SHA3 v1e53(0x0), v1e5d(0x40)
    0x1e62: v1e62 = SLOAD v1e60
    0x1e63: v1e63(0xff) = CONST 
    0x1e65: v1e65(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1e63(0xff)
    0x1e66: v1e66 = AND v1e65(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1e62
    0x1e68: v1e68 = ISZERO v601
    0x1e69: v1e69 = ISZERO v1e68
    0x1e6d: v1e6d = OR v1e69, v1e66
    0x1e6f: SSTORE v1e60, v1e6d
    0x1e70: JUMP v5f1(0x557b4)

    Begin block 0x557b4
    prev=[0x1e49], succ=[]
    =================================
    0x557b5: STOP 

}

function UpdateMaintaining(bool)() public {
    Begin block 0x606
    prev=[], succ=[0x60e, 0x612]
    =================================
    0x607: v607 = CALLVALUE 
    0x609: v609 = ISZERO v607
    0x60a: v60a(0x612) = CONST 
    0x60d: JUMPI v60a(0x612), v609

    Begin block 0x60e
    prev=[0x606], succ=[]
    =================================
    0x60e: v60e(0x0) = CONST 
    0x611: REVERT v60e(0x0), v60e(0x0)

    Begin block 0x612
    prev=[0x606], succ=[0x1e71]
    =================================
    0x614: v614(0x557d5) = CONST 
    0x617: v617(0x4) = CONST 
    0x619: v619 = CALLDATALOAD v617(0x4)
    0x61a: v61a = ISZERO v619
    0x61b: v61b = ISZERO v61a
    0x61c: v61c(0x1e71) = CONST 
    0x61f: JUMP v61c(0x1e71)

    Begin block 0x1e71
    prev=[0x612], succ=[0x1e84, 0x1e88]
    =================================
    0x1e72: v1e72(0x1) = CONST 
    0x1e74: v1e74 = SLOAD v1e72(0x1)
    0x1e75: v1e75(0x1) = CONST 
    0x1e77: v1e77(0xa0) = CONST 
    0x1e79: v1e79(0x2) = CONST 
    0x1e7b: v1e7b(0x10000000000000000000000000000000000000000) = EXP v1e79(0x2), v1e77(0xa0)
    0x1e7c: v1e7c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e7b(0x10000000000000000000000000000000000000000), v1e75(0x1)
    0x1e7d: v1e7d = AND v1e7c(0xffffffffffffffffffffffffffffffffffffffff), v1e74
    0x1e7e: v1e7e = CALLER 
    0x1e7f: v1e7f = EQ v1e7e, v1e7d
    0x1e80: v1e80(0x1e88) = CONST 
    0x1e83: JUMPI v1e80(0x1e88), v1e7f

    Begin block 0x1e84
    prev=[0x1e71], succ=[]
    =================================
    0x1e84: v1e84(0x0) = CONST 
    0x1e87: REVERT v1e84(0x0), v1e84(0x0)

    Begin block 0x1e88
    prev=[0x1e71], succ=[0x557d5]
    =================================
    0x1e89: v1e89(0x3) = CONST 
    0x1e8c: v1e8c = SLOAD v1e89(0x3)
    0x1e8d: v1e8d(0xff) = CONST 
    0x1e8f: v1e8f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v1e8d(0xff)
    0x1e90: v1e90 = AND v1e8f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v1e8c
    0x1e92: v1e92 = ISZERO v61b
    0x1e93: v1e93 = ISZERO v1e92
    0x1e97: v1e97 = OR v1e93, v1e90
    0x1e99: SSTORE v1e89(0x3), v1e97
    0x1e9a: JUMP v614(0x557d5)

    Begin block 0x557d5
    prev=[0x1e88], succ=[]
    =================================
    0x557d6: STOP 

}

function STAT_MAX()() public {
    Begin block 0x620
    prev=[], succ=[0x628, 0x62c]
    =================================
    0x621: v621 = CALLVALUE 
    0x623: v623 = ISZERO v621
    0x624: v624(0x62c) = CONST 
    0x627: JUMPI v624(0x62c), v623

    Begin block 0x628
    prev=[0x620], succ=[]
    =================================
    0x628: v628(0x0) = CONST 
    0x62b: REVERT v628(0x0), v628(0x0)

    Begin block 0x62c
    prev=[0x620], succ=[0x1e9b]
    =================================
    0x62e: v62e(0x557f6) = CONST 
    0x631: v631(0x1e9b) = CONST 
    0x634: JUMP v631(0x1e9b)

    Begin block 0x1e9b
    prev=[0x62c], succ=[0x557f6]
    =================================
    0x1e9c: v1e9c(0x20) = CONST 
    0x1e9f: JUMP v62e(0x557f6)

    Begin block 0x557f6
    prev=[0x1e9b], succ=[]
    =================================
    0x557f7: v557f7(0x40) = CONST 
    0x557fa: v557fa = MLOAD v557f7(0x40)
    0x557fb: v557fb(0xff) = CONST 
    0x557ff: v557ff = AND v1e9c(0x20), v557fb(0xff)
    0x55801: MSTORE v557fa, v557ff
    0x55802: v55802 = MLOAD v557f7(0x40)
    0x55806: v55806 = SUB v557fa, v55802
    0x55807: v55807(0x20) = CONST 
    0x55809: v55809 = ADD v55807(0x20), v55806
    0x5580b: RETURN v55802, v55809

}

function totalModerators()() public {
    Begin block 0x64b
    prev=[], succ=[0x653, 0x657]
    =================================
    0x64c: v64c = CALLVALUE 
    0x64e: v64e = ISZERO v64c
    0x64f: v64f(0x657) = CONST 
    0x652: JUMPI v64f(0x657), v64e

    Begin block 0x653
    prev=[0x64b], succ=[]
    =================================
    0x653: v653(0x0) = CONST 
    0x656: REVERT v653(0x0), v653(0x0)

    Begin block 0x657
    prev=[0x64b], succ=[0x1ea0]
    =================================
    0x659: v659(0x5582b) = CONST 
    0x65c: v65c(0x1ea0) = CONST 
    0x65f: JUMP v65c(0x1ea0)

    Begin block 0x1ea0
    prev=[0x657], succ=[0x5582b]
    =================================
    0x1ea1: v1ea1(0x1) = CONST 
    0x1ea3: v1ea3 = SLOAD v1ea1(0x1)
    0x1ea4: v1ea4(0x10000000000000000000000000000000000000000) = CONST 
    0x1ebb: v1ebb = DIV v1ea3, v1ea4(0x10000000000000000000000000000000000000000)
    0x1ebc: v1ebc(0xffff) = CONST 
    0x1ebf: v1ebf = AND v1ebc(0xffff), v1ebb
    0x1ec1: JUMP v659(0x5582b)

    Begin block 0x5582b
    prev=[0x1ea0], succ=[]
    =================================
    0x5582c: v5582c(0x40) = CONST 
    0x5582f: v5582f = MLOAD v5582c(0x40)
    0x55830: v55830(0xffff) = CONST 
    0x55835: v55835 = AND v1ebf, v55830(0xffff)
    0x55837: MSTORE v5582f, v55835
    0x55838: v55838 = MLOAD v5582c(0x40)
    0x5583c: v5583c = SUB v5582f, v55838
    0x5583d: v5583d(0x20) = CONST 
    0x5583f: v5583f = ADD v5583d(0x20), v5583c
    0x55841: RETURN v55838, v5583f

}

function tokenByIndex(uint256)() public {
    Begin block 0x677
    prev=[], succ=[0x67f, 0x683]
    =================================
    0x678: v678 = CALLVALUE 
    0x67a: v67a = ISZERO v678
    0x67b: v67b(0x683) = CONST 
    0x67e: JUMPI v67b(0x683), v67a

    Begin block 0x67f
    prev=[0x677], succ=[]
    =================================
    0x67f: v67f(0x0) = CONST 
    0x682: REVERT v67f(0x0), v67f(0x0)

    Begin block 0x683
    prev=[0x677], succ=[0x55861]
    =================================
    0x685: v685(0x55861) = CONST 
    0x688: v688(0x4) = CONST 
    0x68a: v68a = CALLDATALOAD v688(0x4)
    0x68b: v68b(0x55892) = CONST 
    0x68e: v68e_0 = CALLPRIVATE v68b(0x55892), v68a, v685(0x55861)

    Begin block 0x55861
    prev=[0x683], succ=[]
    =================================
    0x55862: v55862(0x40) = CONST 
    0x55865: v55865 = MLOAD v55862(0x40)
    0x55868: MSTORE v55865, v68e_0
    0x55869: v55869 = MLOAD v55862(0x40)
    0x5586d: v5586d = SUB v55865, v55869
    0x5586e: v5586e(0x20) = CONST 
    0x55870: v55870 = ADD v5586e(0x20), v5586d
    0x55872: RETURN v55869, v55870

}

function withdrawEther(address,uint256)() public {
    Begin block 0x68f
    prev=[], succ=[0x697, 0x69b]
    =================================
    0x690: v690 = CALLVALUE 
    0x692: v692 = ISZERO v690
    0x693: v693(0x69b) = CONST 
    0x696: JUMPI v693(0x69b), v692

    Begin block 0x697
    prev=[0x68f], succ=[]
    =================================
    0x697: v697(0x0) = CONST 
    0x69a: REVERT v697(0x0), v697(0x0)

    Begin block 0x69b
    prev=[0x68f], succ=[0x558b4]
    =================================
    0x69d: v69d(0x558b4) = CONST 
    0x6a0: v6a0(0x1) = CONST 
    0x6a2: v6a2(0xa0) = CONST 
    0x6a4: v6a4(0x2) = CONST 
    0x6a6: v6a6(0x10000000000000000000000000000000000000000) = EXP v6a4(0x2), v6a2(0xa0)
    0x6a7: v6a7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a6(0x10000000000000000000000000000000000000000), v6a0(0x1)
    0x6a8: v6a8(0x4) = CONST 
    0x6aa: v6aa = CALLDATALOAD v6a8(0x4)
    0x6ab: v6ab = AND v6aa, v6a7(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ac: v6ac(0x24) = CONST 
    0x6ae: v6ae = CALLDATALOAD v6ac(0x24)
    0x6af: v6af(0x1ec5) = CONST 
    0x6b2: CALLPRIVATE v6af(0x1ec5), v6ae, v6ab, v69d(0x558b4)

    Begin block 0x558b4
    prev=[0x69b], succ=[]
    =================================
    0x558b5: STOP 

}

function setPriceIncreasingRatio(uint16)() public {
    Begin block 0x6b3
    prev=[], succ=[0x6bb, 0x6bf]
    =================================
    0x6b4: v6b4 = CALLVALUE 
    0x6b6: v6b6 = ISZERO v6b4
    0x6b7: v6b7(0x6bf) = CONST 
    0x6ba: JUMPI v6b7(0x6bf), v6b6

    Begin block 0x6bb
    prev=[0x6b3], succ=[]
    =================================
    0x6bb: v6bb(0x0) = CONST 
    0x6be: REVERT v6bb(0x0), v6bb(0x0)

    Begin block 0x6bf
    prev=[0x6b3], succ=[0x1f20]
    =================================
    0x6c1: v6c1(0x558d5) = CONST 
    0x6c4: v6c4(0xffff) = CONST 
    0x6c7: v6c7(0x4) = CONST 
    0x6c9: v6c9 = CALLDATALOAD v6c7(0x4)
    0x6ca: v6ca = AND v6c9, v6c4(0xffff)
    0x6cb: v6cb(0x1f20) = CONST 
    0x6ce: JUMP v6cb(0x1f20)

    Begin block 0x1f20
    prev=[0x6bf], succ=[0x1f34, 0x1f4d]
    =================================
    0x1f21: v1f21(0x1) = CONST 
    0x1f23: v1f23 = SLOAD v1f21(0x1)
    0x1f24: v1f24(0x1) = CONST 
    0x1f26: v1f26(0xa0) = CONST 
    0x1f28: v1f28(0x2) = CONST 
    0x1f2a: v1f2a(0x10000000000000000000000000000000000000000) = EXP v1f28(0x2), v1f26(0xa0)
    0x1f2b: v1f2b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f2a(0x10000000000000000000000000000000000000000), v1f24(0x1)
    0x1f2c: v1f2c = AND v1f2b(0xffffffffffffffffffffffffffffffffffffffff), v1f23
    0x1f2d: v1f2d = CALLER 
    0x1f2e: v1f2e = EQ v1f2d, v1f2c
    0x1f30: v1f30(0x1f4d) = CONST 
    0x1f33: JUMPI v1f30(0x1f4d), v1f2e

    Begin block 0x1f34
    prev=[0x1f20], succ=[0x1f4d]
    =================================
    0x1f35: v1f35 = CALLER 
    0x1f36: v1f36(0x0) = CONST 
    0x1f3a: MSTORE v1f36(0x0), v1f35
    0x1f3b: v1f3b(0x2) = CONST 
    0x1f3d: v1f3d(0x20) = CONST 
    0x1f3f: MSTORE v1f3d(0x20), v1f3b(0x2)
    0x1f40: v1f40(0x40) = CONST 
    0x1f43: v1f43 = SHA3 v1f36(0x0), v1f40(0x40)
    0x1f44: v1f44 = SLOAD v1f43
    0x1f45: v1f45(0xff) = CONST 
    0x1f47: v1f47 = AND v1f45(0xff), v1f44
    0x1f48: v1f48 = ISZERO v1f47
    0x1f49: v1f49 = ISZERO v1f48
    0x1f4a: v1f4a(0x1) = CONST 
    0x1f4c: v1f4c = EQ v1f4a(0x1), v1f49
    0x13f1c: v13f1c(0x1f4d) = CONST 
    0x13f3c: JUMP v13f1c(0x1f4d)

    Begin block 0x1f4d
    prev=[0x1f20, 0x1f34], succ=[0x1f54, 0x1f58]
    =================================
    0x1f4d_0x0: v1f4d_0 = PHI v1f2e, v1f4c
    0x1f4e: v1f4e = ISZERO v1f4d_0
    0x1f4f: v1f4f = ISZERO v1f4e
    0x1f50: v1f50(0x1f58) = CONST 
    0x1f53: JUMPI v1f50(0x1f58), v1f4f

    Begin block 0x1f54
    prev=[0x1f4d], succ=[]
    =================================
    0x1f54: v1f54(0x0) = CONST 
    0x1f57: REVERT v1f54(0x0), v1f54(0x0)

    Begin block 0x1f58
    prev=[0x1f4d], succ=[0x558d5]
    =================================
    0x1f59: v1f59(0x10) = CONST 
    0x1f5c: v1f5c = SLOAD v1f59(0x10)
    0x1f5d: v1f5d(0xffff) = CONST 
    0x1f60: v1f60(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff0000) = NOT v1f5d(0xffff)
    0x1f61: v1f61 = AND v1f60(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff0000), v1f5c
    0x1f62: v1f62(0xffff) = CONST 
    0x1f68: v1f68 = AND v1f62(0xffff), v6ca
    0x1f6c: v1f6c = OR v1f68, v1f61
    0x1f6e: SSTORE v1f59(0x10), v1f6c
    0x1f6f: JUMP v6c1(0x558d5)

    Begin block 0x558d5
    prev=[0x1f58], succ=[]
    =================================
    0x558d6: STOP 

}

function ownerOf(uint256)() public {
    Begin block 0x6cf
    prev=[], succ=[0x6d7, 0x6db]
    =================================
    0x6d0: v6d0 = CALLVALUE 
    0x6d2: v6d2 = ISZERO v6d0
    0x6d3: v6d3(0x6db) = CONST 
    0x6d6: JUMPI v6d3(0x6db), v6d2

    Begin block 0x6d7
    prev=[0x6cf], succ=[]
    =================================
    0x6d7: v6d7(0x0) = CONST 
    0x6da: REVERT v6d7(0x0), v6d7(0x0)

    Begin block 0x6db
    prev=[0x6cf], succ=[0x558f6]
    =================================
    0x6dd: v6dd(0x558f6) = CONST 
    0x6e0: v6e0(0x4) = CONST 
    0x6e2: v6e2 = CALLDATALOAD v6e0(0x4)
    0x6e3: v6e3(0x1f70) = CONST 
    0x6e6: v6e6_0 = CALLPRIVATE v6e3(0x1f70), v6e2, v6dd(0x558f6)

    Begin block 0x558f6
    prev=[0x6db], succ=[]
    =================================
    0x558f7: v558f7(0x40) = CONST 
    0x558fa: v558fa = MLOAD v558f7(0x40)
    0x558fb: v558fb(0x1) = CONST 
    0x558fd: v558fd(0xa0) = CONST 
    0x558ff: v558ff(0x2) = CONST 
    0x55901: v55901(0x10000000000000000000000000000000000000000) = EXP v558ff(0x2), v558fd(0xa0)
    0x55902: v55902(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55901(0x10000000000000000000000000000000000000000), v558fb(0x1)
    0x55905: v55905 = AND v6e6_0, v55902(0xffffffffffffffffffffffffffffffffffffffff)
    0x55907: MSTORE v558fa, v55905
    0x55908: v55908 = MLOAD v558f7(0x40)
    0x5590c: v5590c = SUB v558fa, v55908
    0x5590d: v5590d(0x20) = CONST 
    0x5590f: v5590f = ADD v5590d(0x20), v5590c
    0x55911: RETURN v55908, v5590f

}

function AddModerator(address)() public {
    Begin block 0x6e7
    prev=[], succ=[0x6ef, 0x6f3]
    =================================
    0x6e8: v6e8 = CALLVALUE 
    0x6ea: v6ea = ISZERO v6e8
    0x6eb: v6eb(0x6f3) = CONST 
    0x6ee: JUMPI v6eb(0x6f3), v6ea

    Begin block 0x6ef
    prev=[0x6e7], succ=[]
    =================================
    0x6ef: v6ef(0x0) = CONST 
    0x6f2: REVERT v6ef(0x0), v6ef(0x0)

    Begin block 0x6f3
    prev=[0x6e7], succ=[0x55931]
    =================================
    0x6f5: v6f5(0x55931) = CONST 
    0x6f8: v6f8(0x1) = CONST 
    0x6fa: v6fa(0xa0) = CONST 
    0x6fc: v6fc(0x2) = CONST 
    0x6fe: v6fe(0x10000000000000000000000000000000000000000) = EXP v6fc(0x2), v6fa(0xa0)
    0x6ff: v6ff(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6fe(0x10000000000000000000000000000000000000000), v6f8(0x1)
    0x700: v700(0x4) = CONST 
    0x702: v702 = CALLDATALOAD v700(0x4)
    0x703: v703 = AND v702, v6ff(0xffffffffffffffffffffffffffffffffffffffff)
    0x704: v704(0x2075) = CONST 
    0x707: CALLPRIVATE v704(0x2075), v703, v6f5(0x55931)

    Begin block 0x55931
    prev=[0x6f3], succ=[]
    =================================
    0x55932: STOP 

}

function balanceOf(address)() public {
    Begin block 0x708
    prev=[], succ=[0x710, 0x714]
    =================================
    0x709: v709 = CALLVALUE 
    0x70b: v70b = ISZERO v709
    0x70c: v70c(0x714) = CONST 
    0x70f: JUMPI v70c(0x714), v70b

    Begin block 0x710
    prev=[0x708], succ=[]
    =================================
    0x710: v710(0x0) = CONST 
    0x713: REVERT v710(0x0), v710(0x0)

    Begin block 0x714
    prev=[0x708], succ=[0x211c]
    =================================
    0x716: v716(0x55952) = CONST 
    0x719: v719(0x1) = CONST 
    0x71b: v71b(0xa0) = CONST 
    0x71d: v71d(0x2) = CONST 
    0x71f: v71f(0x10000000000000000000000000000000000000000) = EXP v71d(0x2), v71b(0xa0)
    0x720: v720(0xffffffffffffffffffffffffffffffffffffffff) = SUB v71f(0x10000000000000000000000000000000000000000), v719(0x1)
    0x721: v721(0x4) = CONST 
    0x723: v723 = CALLDATALOAD v721(0x4)
    0x724: v724 = AND v723, v720(0xffffffffffffffffffffffffffffffffffffffff)
    0x725: v725(0x211c) = CONST 
    0x728: JUMP v725(0x211c)

    Begin block 0x211c
    prev=[0x714], succ=[0x2130, 0x2134]
    =================================
    0x211d: v211d(0x0) = CONST 
    0x2120: v2120(0x1) = CONST 
    0x2122: v2122(0xa0) = CONST 
    0x2124: v2124(0x2) = CONST 
    0x2126: v2126(0x10000000000000000000000000000000000000000) = EXP v2124(0x2), v2122(0xa0)
    0x2127: v2127(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2126(0x10000000000000000000000000000000000000000), v2120(0x1)
    0x2129: v2129 = AND v724, v2127(0xffffffffffffffffffffffffffffffffffffffff)
    0x212a: v212a = ISZERO v2129
    0x212b: v212b = ISZERO v212a
    0x212c: v212c(0x2134) = CONST 
    0x212f: JUMPI v212c(0x2134), v212b

    Begin block 0x2130
    prev=[0x211c], succ=[]
    =================================
    0x2130: v2130(0x0) = CONST 
    0x2133: REVERT v2130(0x0), v2130(0x0)

    Begin block 0x2134
    prev=[0x211c], succ=[0x21a0, 0x21a4]
    =================================
    0x2136: v2136(0x3) = CONST 
    0x2138: v2138 = SLOAD v2136(0x3)
    0x2139: v2139(0x40) = CONST 
    0x213c: v213c = MLOAD v2139(0x40)
    0x213d: v213d(0x47c17bac00000000000000000000000000000000000000000000000000000000) = CONST 
    0x215f: MSTORE v213c, v213d(0x47c17bac00000000000000000000000000000000000000000000000000000000)
    0x2160: v2160(0x1) = CONST 
    0x2162: v2162(0xa0) = CONST 
    0x2164: v2164(0x2) = CONST 
    0x2166: v2166(0x10000000000000000000000000000000000000000) = EXP v2164(0x2), v2162(0xa0)
    0x2167: v2167(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2166(0x10000000000000000000000000000000000000000), v2160(0x1)
    0x216a: v216a = AND v2167(0xffffffffffffffffffffffffffffffffffffffff), v724
    0x216b: v216b(0x4) = CONST 
    0x216e: v216e = ADD v213c, v216b(0x4)
    0x216f: MSTORE v216e, v216a
    0x2171: v2171 = MLOAD v2139(0x40)
    0x2172: v2172(0x100) = CONST 
    0x2177: v2177 = DIV v2138, v2172(0x100)
    0x217a: v217a = AND v2167(0xffffffffffffffffffffffffffffffffffffffff), v2177
    0x217e: v217e(0x47c17bac) = CONST 
    0x2184: v2184(0x24) = CONST 
    0x2188: v2188 = ADD v213c, v2184(0x24)
    0x218a: v218a(0x20) = CONST 
    0x2191: v2191 = SUB v213c, v2171
    0x2192: v2192 = ADD v2191, v2184(0x24)
    0x2194: v2194(0x0) = CONST 
    0x2198: v2198 = EXTCODESIZE v217a
    0x2199: v2199 = ISZERO v2198
    0x219b: v219b = ISZERO v2199
    0x219c: v219c(0x21a4) = CONST 
    0x219f: JUMPI v219c(0x21a4), v219b

    Begin block 0x21a0
    prev=[0x2134], succ=[]
    =================================
    0x21a0: v21a0(0x0) = CONST 
    0x21a3: REVERT v21a0(0x0), v21a0(0x0)

    Begin block 0x21a4
    prev=[0x2134], succ=[0x21af, 0x21b8]
    =================================
    0x21a6: v21a6 = GAS 
    0x21a7: v21a7 = CALL v21a6, v217a, v2194(0x0), v2171, v2192, v2171, v218a(0x20)
    0x21a8: v21a8 = ISZERO v21a7
    0x21aa: v21aa = ISZERO v21a8
    0x21ab: v21ab(0x21b8) = CONST 
    0x21ae: JUMPI v21ab(0x21b8), v21aa

    Begin block 0x21af
    prev=[0x21a4], succ=[]
    =================================
    0x21af: v21af = RETURNDATASIZE 
    0x21b0: v21b0(0x0) = CONST 
    0x21b3: RETURNDATACOPY v21b0(0x0), v21b0(0x0), v21af
    0x21b4: v21b4 = RETURNDATASIZE 
    0x21b5: v21b5(0x0) = CONST 
    0x21b7: REVERT v21b5(0x0), v21b4

    Begin block 0x21b8
    prev=[0x21a4], succ=[0x21ca, 0x21ce]
    =================================
    0x21bd: v21bd(0x40) = CONST 
    0x21bf: v21bf = MLOAD v21bd(0x40)
    0x21c0: v21c0 = RETURNDATASIZE 
    0x21c1: v21c1(0x20) = CONST 
    0x21c4: v21c4 = LT v21c0, v21c1(0x20)
    0x21c5: v21c5 = ISZERO v21c4
    0x21c6: v21c6(0x21ce) = CONST 
    0x21c9: JUMPI v21c6(0x21ce), v21c5

    Begin block 0x21ca
    prev=[0x21b8], succ=[]
    =================================
    0x21ca: v21ca(0x0) = CONST 
    0x21cd: REVERT v21ca(0x0), v21ca(0x0)

    Begin block 0x21ce
    prev=[0x21b8], succ=[0x55952]
    =================================
    0x21d0: v21d0 = MLOAD v21bf
    0x21d6: JUMP v716(0x55952)

    Begin block 0x55952
    prev=[0x21ce], succ=[]
    =================================
    0x55953: v55953(0x40) = CONST 
    0x55956: v55956 = MLOAD v55953(0x40)
    0x55959: MSTORE v55956, v21d0
    0x5595a: v5595a = MLOAD v55953(0x40)
    0x5595e: v5595e = SUB v55956, v5595a
    0x5595f: v5595f(0x20) = CONST 
    0x55961: v55961 = ADD v5595f(0x20), v5595e
    0x55963: RETURN v5595a, v55961

}

function levelExps(uint8)() public {
    Begin block 0x729
    prev=[], succ=[0x731, 0x735]
    =================================
    0x72a: v72a = CALLVALUE 
    0x72c: v72c = ISZERO v72a
    0x72d: v72d(0x735) = CONST 
    0x730: JUMPI v72d(0x735), v72c

    Begin block 0x731
    prev=[0x729], succ=[]
    =================================
    0x731: v731(0x0) = CONST 
    0x734: REVERT v731(0x0), v731(0x0)

    Begin block 0x735
    prev=[0x729], succ=[0x21d7]
    =================================
    0x737: v737(0x744) = CONST 
    0x73a: v73a(0xff) = CONST 
    0x73c: v73c(0x4) = CONST 
    0x73e: v73e = CALLDATALOAD v73c(0x4)
    0x73f: v73f = AND v73e, v73a(0xff)
    0x740: v740(0x21d7) = CONST 
    0x743: JUMP v740(0x21d7)

    Begin block 0x21d7
    prev=[0x735], succ=[0x744]
    =================================
    0x21d8: v21d8(0xc) = CONST 
    0x21da: v21da(0x20) = CONST 
    0x21dc: MSTORE v21da(0x20), v21d8(0xc)
    0x21dd: v21dd(0x0) = CONST 
    0x21e1: MSTORE v21dd(0x0), v73f
    0x21e2: v21e2(0x40) = CONST 
    0x21e5: v21e5 = SHA3 v21dd(0x0), v21e2(0x40)
    0x21e6: v21e6 = SLOAD v21e5
    0x21e7: v21e7(0xffffffff) = CONST 
    0x21ec: v21ec = AND v21e7(0xffffffff), v21e6
    0x21ee: JUMP v737(0x744)

    Begin block 0x744
    prev=[0x21d7], succ=[]
    =================================
    0x745: v745(0x40) = CONST 
    0x748: v748 = MLOAD v745(0x40)
    0x749: v749(0xffffffff) = CONST 
    0x750: v750 = AND v21ec, v749(0xffffffff)
    0x752: MSTORE v748, v750
    0x753: v753 = MLOAD v745(0x40)
    0x757: v757 = SUB v748, v753
    0x758: v758(0x20) = CONST 
    0x75a: v75a = ADD v758(0x20), v757
    0x75c: RETURN v753, v75a

}

function clearApproval(uint256)() public {
    Begin block 0x75d
    prev=[], succ=[0x765, 0x769]
    =================================
    0x75e: v75e = CALLVALUE 
    0x760: v760 = ISZERO v75e
    0x761: v761(0x769) = CONST 
    0x764: JUMPI v761(0x769), v760

    Begin block 0x765
    prev=[0x75d], succ=[]
    =================================
    0x765: v765(0x0) = CONST 
    0x768: REVERT v765(0x0), v765(0x0)

    Begin block 0x769
    prev=[0x75d], succ=[0x55983]
    =================================
    0x76b: v76b(0x55983) = CONST 
    0x76e: v76e(0x4) = CONST 
    0x770: v770 = CALLDATALOAD v76e(0x4)
    0x771: v771(0x21ef) = CONST 
    0x774: CALLPRIVATE v771(0x21ef), v770, v76b(0x55983)

    Begin block 0x55983
    prev=[0x769], succ=[]
    =================================
    0x55984: STOP 

}

function setFactor(uint256)() public {
    Begin block 0x775
    prev=[], succ=[0x77d, 0x781]
    =================================
    0x776: v776 = CALLVALUE 
    0x778: v778 = ISZERO v776
    0x779: v779(0x781) = CONST 
    0x77c: JUMPI v779(0x781), v778

    Begin block 0x77d
    prev=[0x775], succ=[]
    =================================
    0x77d: v77d(0x0) = CONST 
    0x780: REVERT v77d(0x0), v77d(0x0)

    Begin block 0x781
    prev=[0x775], succ=[0x2230]
    =================================
    0x783: v783(0x559a4) = CONST 
    0x786: v786(0x4) = CONST 
    0x788: v788 = CALLDATALOAD v786(0x4)
    0x789: v789(0x2230) = CONST 
    0x78c: JUMP v789(0x2230)

    Begin block 0x2230
    prev=[0x781], succ=[0x2244, 0x225d]
    =================================
    0x2231: v2231(0x1) = CONST 
    0x2233: v2233 = SLOAD v2231(0x1)
    0x2234: v2234(0x1) = CONST 
    0x2236: v2236(0xa0) = CONST 
    0x2238: v2238(0x2) = CONST 
    0x223a: v223a(0x10000000000000000000000000000000000000000) = EXP v2238(0x2), v2236(0xa0)
    0x223b: v223b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v223a(0x10000000000000000000000000000000000000000), v2234(0x1)
    0x223c: v223c = AND v223b(0xffffffffffffffffffffffffffffffffffffffff), v2233
    0x223d: v223d = CALLER 
    0x223e: v223e = EQ v223d, v223c
    0x2240: v2240(0x225d) = CONST 
    0x2243: JUMPI v2240(0x225d), v223e

    Begin block 0x2244
    prev=[0x2230], succ=[0x225d]
    =================================
    0x2245: v2245 = CALLER 
    0x2246: v2246(0x0) = CONST 
    0x224a: MSTORE v2246(0x0), v2245
    0x224b: v224b(0x2) = CONST 
    0x224d: v224d(0x20) = CONST 
    0x224f: MSTORE v224d(0x20), v224b(0x2)
    0x2250: v2250(0x40) = CONST 
    0x2253: v2253 = SHA3 v2246(0x0), v2250(0x40)
    0x2254: v2254 = SLOAD v2253
    0x2255: v2255(0xff) = CONST 
    0x2257: v2257 = AND v2255(0xff), v2254
    0x2258: v2258 = ISZERO v2257
    0x2259: v2259 = ISZERO v2258
    0x225a: v225a(0x1) = CONST 
    0x225c: v225c = EQ v225a(0x1), v2259
    0x15d1c: v15d1c(0x225d) = CONST 
    0x15d3c: JUMP v15d1c(0x225d)

    Begin block 0x225d
    prev=[0x2230, 0x2244], succ=[0x2264, 0x2268]
    =================================
    0x225d_0x0: v225d_0 = PHI v223e, v225c
    0x225e: v225e = ISZERO v225d_0
    0x225f: v225f = ISZERO v225e
    0x2260: v2260(0x2268) = CONST 
    0x2263: JUMPI v2260(0x2268), v225f

    Begin block 0x2264
    prev=[0x225d], succ=[]
    =================================
    0x2264: v2264(0x0) = CONST 
    0x2267: REVERT v2264(0x0), v2264(0x0)

    Begin block 0x2268
    prev=[0x225d], succ=[0x559a4]
    =================================
    0x2269: v2269(0xf) = CONST 
    0x226b: SSTORE v2269(0xf), v788
    0x226c: JUMP v783(0x559a4)

    Begin block 0x559a4
    prev=[0x2268], succ=[]
    =================================
    0x559a5: STOP 

}

function burnMonster(uint64)() public {
    Begin block 0x78d
    prev=[], succ=[0x795, 0x799]
    =================================
    0x78e: v78e = CALLVALUE 
    0x790: v790 = ISZERO v78e
    0x791: v791(0x799) = CONST 
    0x794: JUMPI v791(0x799), v790

    Begin block 0x795
    prev=[0x78d], succ=[]
    =================================
    0x795: v795(0x0) = CONST 
    0x798: REVERT v795(0x0), v795(0x0)

    Begin block 0x799
    prev=[0x78d], succ=[0x559c5]
    =================================
    0x79b: v79b(0x559c5) = CONST 
    0x79e: v79e(0xffffffffffffffff) = CONST 
    0x7a7: v7a7(0x4) = CONST 
    0x7a9: v7a9 = CALLDATALOAD v7a7(0x4)
    0x7aa: v7aa = AND v7a9, v79e(0xffffffffffffffff)
    0x7ab: v7ab(0x226d) = CONST 
    0x7ae: CALLPRIVATE v7ab(0x226d), v7aa, v79b(0x559c5)

    Begin block 0x559c5
    prev=[0x799], succ=[]
    =================================
    0x559c6: STOP 

}

function isApprovable(address,uint256)() public {
    Begin block 0x7af
    prev=[], succ=[0x7b7, 0x7bb]
    =================================
    0x7b0: v7b0 = CALLVALUE 
    0x7b2: v7b2 = ISZERO v7b0
    0x7b3: v7b3(0x7bb) = CONST 
    0x7b6: JUMPI v7b3(0x7bb), v7b2

    Begin block 0x7b7
    prev=[0x7af], succ=[]
    =================================
    0x7b7: v7b7(0x0) = CONST 
    0x7ba: REVERT v7b7(0x0), v7b7(0x0)

    Begin block 0x7bb
    prev=[0x7af], succ=[0x559e6]
    =================================
    0x7bd: v7bd(0x559e6) = CONST 
    0x7c0: v7c0(0x1) = CONST 
    0x7c2: v7c2(0xa0) = CONST 
    0x7c4: v7c4(0x2) = CONST 
    0x7c6: v7c6(0x10000000000000000000000000000000000000000) = EXP v7c4(0x2), v7c2(0xa0)
    0x7c7: v7c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7c6(0x10000000000000000000000000000000000000000), v7c0(0x1)
    0x7c8: v7c8(0x4) = CONST 
    0x7ca: v7ca = CALLDATALOAD v7c8(0x4)
    0x7cb: v7cb = AND v7ca, v7c7(0xffffffffffffffffffffffffffffffffffffffff)
    0x7cc: v7cc(0x24) = CONST 
    0x7ce: v7ce = CALLDATALOAD v7cc(0x24)
    0x7cf: v7cf(0x22b8) = CONST 
    0x7d2: v7d2_0 = CALLPRIVATE v7cf(0x22b8), v7ce, v7cb, v7bd(0x559e6)

    Begin block 0x559e6
    prev=[0x7bb], succ=[]
    =================================
    0x559e7: v559e7(0x40) = CONST 
    0x559ea: v559ea = MLOAD v559e7(0x40)
    0x559ec: v559ec = ISZERO v7d2_0
    0x559ed: v559ed = ISZERO v559ec
    0x559ef: MSTORE v559ea, v559ed
    0x559f0: v559f0 = MLOAD v559e7(0x40)
    0x559f4: v559f4 = SUB v559ea, v559f0
    0x559f5: v559f5(0x20) = CONST 
    0x559f7: v559f7 = ADD v559f5(0x20), v559f4
    0x559f9: RETURN v559f0, v559f7

}

function renameMonster(uint64,string)() public {
    Begin block 0x7d3
    prev=[], succ=[0x7db, 0x7df]
    =================================
    0x7d4: v7d4 = CALLVALUE 
    0x7d6: v7d6 = ISZERO v7d4
    0x7d7: v7d7(0x7df) = CONST 
    0x7da: JUMPI v7d7(0x7df), v7d6

    Begin block 0x7db
    prev=[0x7d3], succ=[]
    =================================
    0x7db: v7db(0x0) = CONST 
    0x7de: REVERT v7db(0x0), v7db(0x0)

    Begin block 0x7df
    prev=[0x7d3], succ=[0x55a19]
    =================================
    0x7e1: v7e1(0x55a19) = CONST 
    0x7e4: v7e4(0x4) = CONST 
    0x7e7: v7e7 = CALLDATALOAD v7e4(0x4)
    0x7e8: v7e8(0xffffffffffffffff) = CONST 
    0x7f1: v7f1 = AND v7e8(0xffffffffffffffff), v7e7
    0x7f3: v7f3(0x24) = CONST 
    0x7f6: v7f6 = CALLDATALOAD v7f3(0x24)
    0x7f9: v7f9 = ADD v7f6, v7f3(0x24)
    0x7fb: v7fb = ADD v7e4(0x4), v7f6
    0x7fc: v7fc = CALLDATALOAD v7fb
    0x7fd: v7fd(0x253e) = CONST 
    0x800: CALLPRIVATE v7fd(0x253e), v7fc, v7f9, v7f1, v7e1(0x55a19)

    Begin block 0x55a19
    prev=[0x7df], succ=[]
    =================================
    0x55a1a: STOP 

}

function owner()() public {
    Begin block 0x801
    prev=[], succ=[0x809, 0x80d]
    =================================
    0x802: v802 = CALLVALUE 
    0x804: v804 = ISZERO v802
    0x805: v805(0x80d) = CONST 
    0x808: JUMPI v805(0x80d), v804

    Begin block 0x809
    prev=[0x801], succ=[]
    =================================
    0x809: v809(0x0) = CONST 
    0x80c: REVERT v809(0x0), v809(0x0)

    Begin block 0x80d
    prev=[0x801], succ=[0x2758]
    =================================
    0x80f: v80f(0x55a3a) = CONST 
    0x812: v812(0x2758) = CONST 
    0x815: JUMP v812(0x2758)

    Begin block 0x2758
    prev=[0x80d], succ=[0x55a3a]
    =================================
    0x2759: v2759(0x1) = CONST 
    0x275b: v275b = SLOAD v2759(0x1)
    0x275c: v275c(0x1) = CONST 
    0x275e: v275e(0xa0) = CONST 
    0x2760: v2760(0x2) = CONST 
    0x2762: v2762(0x10000000000000000000000000000000000000000) = EXP v2760(0x2), v275e(0xa0)
    0x2763: v2763(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2762(0x10000000000000000000000000000000000000000), v275c(0x1)
    0x2764: v2764 = AND v2763(0xffffffffffffffffffffffffffffffffffffffff), v275b
    0x2766: JUMP v80f(0x55a3a)

    Begin block 0x55a3a
    prev=[0x2758], succ=[]
    =================================
    0x55a3b: v55a3b(0x40) = CONST 
    0x55a3e: v55a3e = MLOAD v55a3b(0x40)
    0x55a3f: v55a3f(0x1) = CONST 
    0x55a41: v55a41(0xa0) = CONST 
    0x55a43: v55a43(0x2) = CONST 
    0x55a45: v55a45(0x10000000000000000000000000000000000000000) = EXP v55a43(0x2), v55a41(0xa0)
    0x55a46: v55a46(0xffffffffffffffffffffffffffffffffffffffff) = SUB v55a45(0x10000000000000000000000000000000000000000), v55a3f(0x1)
    0x55a49: v55a49 = AND v2764, v55a46(0xffffffffffffffffffffffffffffffffffffffff)
    0x55a4b: MSTORE v55a3e, v55a49
    0x55a4c: v55a4c = MLOAD v55a3b(0x40)
    0x55a50: v55a50 = SUB v55a3e, v55a4c
    0x55a51: v55a51(0x20) = CONST 
    0x55a53: v55a53 = ADD v55a51(0x20), v55a50
    0x55a55: RETURN v55a4c, v55a53

}

function getMonsterClassBasic(uint32)() public {
    Begin block 0x816
    prev=[], succ=[0x81e, 0x822]
    =================================
    0x817: v817 = CALLVALUE 
    0x819: v819 = ISZERO v817
    0x81a: v81a(0x822) = CONST 
    0x81d: JUMPI v81a(0x822), v819

    Begin block 0x81e
    prev=[0x816], succ=[]
    =================================
    0x81e: v81e(0x0) = CONST 
    0x821: REVERT v81e(0x0), v81e(0x0)

    Begin block 0x822
    prev=[0x816], succ=[0x2767]
    =================================
    0x824: v824(0x834) = CONST 
    0x827: v827(0xffffffff) = CONST 
    0x82c: v82c(0x4) = CONST 
    0x82e: v82e = CALLDATALOAD v82c(0x4)
    0x82f: v82f = AND v82e, v827(0xffffffff)
    0x830: v830(0x2767) = CONST 
    0x833: JUMP v830(0x2767)

    Begin block 0x2767
    prev=[0x822], succ=[0x2777]
    =================================
    0x2768: v2768(0x0) = CONST 
    0x276b: v276b(0x0) = CONST 
    0x276e: v276e(0x0) = CONST 
    0x2770: v2770(0x2777) = CONST 
    0x2773: v2773(0x3f43) = CONST 
    0x2776: v2776_0 = CALLPRIVATE v2773(0x3f43), v2770(0x2777)

    Begin block 0x2777
    prev=[0x2767], succ=[0x27e6, 0x27ea]
    =================================
    0x2778: v2778(0x3) = CONST 
    0x277a: v277a = SLOAD v2778(0x3)
    0x277b: v277b(0x40) = CONST 
    0x277e: v277e = MLOAD v277b(0x40)
    0x277f: v277f(0x9d29cac400000000000000000000000000000000000000000000000000000000) = CONST 
    0x27a1: MSTORE v277e, v277f(0x9d29cac400000000000000000000000000000000000000000000000000000000)
    0x27a2: v27a2(0xffffffff) = CONST 
    0x27a8: v27a8 = AND v82f, v27a2(0xffffffff)
    0x27a9: v27a9(0x4) = CONST 
    0x27ac: v27ac = ADD v277e, v27a9(0x4)
    0x27ad: MSTORE v27ac, v27a8
    0x27af: v27af = MLOAD v277b(0x40)
    0x27b0: v27b0(0x100) = CONST 
    0x27b5: v27b5 = DIV v277a, v27b0(0x100)
    0x27b6: v27b6(0x1) = CONST 
    0x27b8: v27b8(0xa0) = CONST 
    0x27ba: v27ba(0x2) = CONST 
    0x27bc: v27bc(0x10000000000000000000000000000000000000000) = EXP v27ba(0x2), v27b8(0xa0)
    0x27bd: v27bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v27bc(0x10000000000000000000000000000000000000000), v27b6(0x1)
    0x27be: v27be = AND v27bd(0xffffffffffffffffffffffffffffffffffffffff), v27b5
    0x27c3: v27c3(0x9d29cac4) = CONST 
    0x27c9: v27c9(0x24) = CONST 
    0x27cd: v27cd = ADD v277e, v27c9(0x24)
    0x27cf: v27cf(0xa0) = CONST 
    0x27d7: v27d7 = SUB v277e, v27af
    0x27d8: v27d8 = ADD v27d7, v27c9(0x24)
    0x27da: v27da(0x0) = CONST 
    0x27de: v27de = EXTCODESIZE v27be
    0x27df: v27df = ISZERO v27de
    0x27e1: v27e1 = ISZERO v27df
    0x27e2: v27e2(0x27ea) = CONST 
    0x27e5: JUMPI v27e2(0x27ea), v27e1

    Begin block 0x27e6
    prev=[0x2777], succ=[]
    =================================
    0x27e6: v27e6(0x0) = CONST 
    0x27e9: REVERT v27e6(0x0), v27e6(0x0)

    Begin block 0x27ea
    prev=[0x2777], succ=[0x27f5, 0x27fe]
    =================================
    0x27ec: v27ec = GAS 
    0x27ed: v27ed = CALL v27ec, v27be, v27da(0x0), v27af, v27d8, v27af, v27cf(0xa0)
    0x27ee: v27ee = ISZERO v27ed
    0x27f0: v27f0 = ISZERO v27ee
    0x27f1: v27f1(0x27fe) = CONST 
    0x27f4: JUMPI v27f1(0x27fe), v27f0

    Begin block 0x27f5
    prev=[0x27ea], succ=[]
    =================================
    0x27f5: v27f5 = RETURNDATASIZE 
    0x27f6: v27f6(0x0) = CONST 
    0x27f9: RETURNDATACOPY v27f6(0x0), v27f6(0x0), v27f5
    0x27fa: v27fa = RETURNDATASIZE 
    0x27fb: v27fb(0x0) = CONST 
    0x27fd: REVERT v27fb(0x0), v27fa

    Begin block 0x27fe
    prev=[0x27ea], succ=[0x2810, 0x2814]
    =================================
    0x2803: v2803(0x40) = CONST 
    0x2805: v2805 = MLOAD v2803(0x40)
    0x2806: v2806 = RETURNDATASIZE 
    0x2807: v2807(0xa0) = CONST 
    0x280a: v280a = LT v2806, v2807(0xa0)
    0x280b: v280b = ISZERO v280a
    0x280c: v280c(0x2814) = CONST 
    0x280f: JUMPI v280c(0x2814), v280b

    Begin block 0x2810
    prev=[0x27fe], succ=[]
    =================================
    0x2810: v2810(0x0) = CONST 
    0x2813: REVERT v2810(0x0), v2810(0x0)

    Begin block 0x2814
    prev=[0x27fe], succ=[0x834]
    =================================
    0x2817: v2817 = MLOAD v2805
    0x2818: v2818(0x20) = CONST 
    0x281c: v281c = ADD v2805, v2818(0x20)
    0x281d: v281d = MLOAD v281c
    0x281e: v281e(0x40) = CONST 
    0x2822: v2822 = ADD v2805, v281e(0x40)
    0x2823: v2823 = MLOAD v2822
    0x2824: v2824(0x60) = CONST 
    0x2828: v2828 = ADD v2805, v2824(0x60)
    0x2829: v2829 = MLOAD v2828
    0x282a: v282a(0x80) = CONST 
    0x282e: v282e = ADD v282a(0x80), v2805
    0x282f: v282f = MLOAD v282e
    0x2830: v2830 = ISZERO v282f
    0x2831: v2831 = ISZERO v2830
    0x2834: v2834 = ADD v2776_0, v282a(0x80)
    0x2837: MSTORE v2834, v2831
    0x2838: v2838(0xffffffff) = CONST 
    0x283f: v283f = AND v2838(0xffffffff), v2829
    0x2842: v2842 = ADD v2776_0, v2824(0x60)
    0x2845: MSTORE v2842, v283f
    0x2848: v2848 = ADD v2776_0, v281e(0x40)
    0x284b: MSTORE v2848, v2823
    0x284e: v284e = ADD v2776_0, v2818(0x20)
    0x2851: MSTORE v284e, v281d
    0x2853: v2853 = AND v2817, v2838(0xffffffff)
    0x2856: MSTORE v2776_0, v2853
    0x2865: JUMP v824(0x834)

    Begin block 0x834
    prev=[0x2814], succ=[]
    =================================
    0x835: v835(0x40) = CONST 
    0x838: v838 = MLOAD v835(0x40)
    0x83b: MSTORE v838, v281d
    0x83c: v83c(0x20) = CONST 
    0x83f: v83f = ADD v838, v83c(0x20)
    0x843: MSTORE v83f, v2823
    0x846: v846 = ADD v835(0x40), v838
    0x84a: MSTORE v846, v283f
    0x84b: v84b = ISZERO v2831
    0x84c: v84c = ISZERO v84b
    0x84d: v84d(0x60) = CONST 
    0x850: v850 = ADD v838, v84d(0x60)
    0x851: MSTORE v850, v84c
    0x852: v852 = MLOAD v835(0x40)
    0x856: v856 = SUB v838, v852
    0x857: v857(0x80) = CONST 
    0x859: v859 = ADD v857(0x80), v856
    0x85b: RETURN v852, v859

}

function symbol()() public {
    Begin block 0x85c
    prev=[], succ=[0x864, 0x868]
    =================================
    0x85d: v85d = CALLVALUE 
    0x85f: v85f = ISZERO v85d
    0x860: v860(0x868) = CONST 
    0x863: JUMPI v860(0x868), v85f

    Begin block 0x864
    prev=[0x85c], succ=[]
    =================================
    0x864: v864(0x0) = CONST 
    0x867: REVERT v864(0x0), v864(0x0)

    Begin block 0x868
    prev=[0x85c], succ=[0x55a75]
    =================================
    0x86a: v86a(0x55a75) = CONST 
    0x86d: v86d(0x2866) = CONST 
    0x870: v870_0 = CALLPRIVATE v86d(0x2866), v86a(0x55a75)

    Begin block 0x55a75
    prev=[0x868], succ=[0x3340x85c]
    =================================
    0x55a76: v55a76(0x40) = CONST 
    0x55a79: v55a79 = MLOAD v55a76(0x40)
    0x55a7a: v55a7a(0x20) = CONST 
    0x55a7e: MSTORE v55a79, v55a7a(0x20)
    0x55a80: v55a80 = MLOAD v870_0
    0x55a83: v55a83 = ADD v55a79, v55a7a(0x20)
    0x55a84: MSTORE v55a83, v55a80
    0x55a86: v55a86 = MLOAD v870_0
    0x55a8d: v55a8d = ADD v55a79, v55a76(0x40)
    0x55a90: v55a90 = ADD v870_0, v55a7a(0x20)
    0x55a95: v55a95(0x0) = CONST 
    0x5d87f: v5d87f(0x334) = CONST 
    0x5d89f: JUMP v5d87f(0x334)

    Begin block 0x3340x85c
    prev=[0x55a75, 0x33d0x85c], succ=[0x34c0x85c, 0x33d0x85c]
    =================================
    0x3340x85c_0x0: v33485c_0 = PHI v55a95(0x0), v85c347
    0x3370x85c: v85c337 = LT v33485c_0, v55a86
    0x3380x85c: v85c338 = ISZERO v85c337
    0x3390x85c: v85c339(0x34c) = CONST 
    0x33c0x85c: JUMPI v85c339(0x34c), v85c338

    Begin block 0x34c0x85c
    prev=[0x3340x85c], succ=[0x3600x85c, 0x3790x85c]
    =================================
    0x3550x85c: v85c355 = ADD v55a86, v55a8d
    0x3570x85c: v85c357(0x1f) = CONST 
    0x3590x85c: v85c359 = AND v85c357(0x1f), v55a86
    0x35b0x85c: v85c35b = ISZERO v85c359
    0x35c0x85c: v85c35c(0x379) = CONST 
    0x35f0x85c: JUMPI v85c35c(0x379), v85c35b

    Begin block 0x3600x85c
    prev=[0x34c0x85c], succ=[0x3790x85c]
    =================================
    0x3620x85c: v85c362 = SUB v85c355, v85c359
    0x3640x85c: v85c364 = MLOAD v85c362
    0x3650x85c: v85c365(0x1) = CONST 
    0x3680x85c: v85c368(0x20) = CONST 
    0x36a0x85c: v85c36a = SUB v85c368(0x20), v85c359
    0x36b0x85c: v85c36b(0x100) = CONST 
    0x36e0x85c: v85c36e = EXP v85c36b(0x100), v85c36a
    0x36f0x85c: v85c36f = SUB v85c36e, v85c365(0x1)
    0x3700x85c: v85c370 = NOT v85c36f
    0x3710x85c: v85c371 = AND v85c370, v85c364
    0x3730x85c: MSTORE v85c362, v85c371
    0x3740x85c: v85c374(0x20) = CONST 
    0x3760x85c: v85c376 = ADD v85c374(0x20), v85c362
    0x8b1c0x85c: v85c8b1c(0x379) = CONST 
    0x8b3c0x85c: JUMP v85c8b1c(0x379)

    Begin block 0x3790x85c
    prev=[0x34c0x85c, 0x3600x85c], succ=[]
    =================================
    0x3790x85c_0x1: v37985c_1 = PHI v85c376, v85c355
    0x37f0x85c: v85c37f(0x40) = CONST 
    0x3810x85c: v85c381 = MLOAD v85c37f(0x40)
    0x3840x85c: v85c384 = SUB v37985c_1, v85c381
    0x3860x85c: RETURN v85c381, v85c384

    Begin block 0x33d0x85c
    prev=[0x3340x85c], succ=[0x3340x85c]
    =================================
    0x33d0x85c_0x0: v33d85c_0 = PHI v55a95(0x0), v85c347
    0x33f0x85c: v85c33f = ADD v33d85c_0, v55a90
    0x3400x85c: v85c340 = MLOAD v85c33f
    0x3430x85c: v85c343 = ADD v33d85c_0, v55a8d
    0x3440x85c: MSTORE v85c343, v85c340
    0x3450x85c: v85c345(0x20) = CONST 
    0x3470x85c: v85c347 = ADD v85c345(0x20), v33d85c_0
    0x3480x85c: v85c348(0x334) = CONST 
    0x34b0x85c: JUMP v85c348(0x334)

}

function setApprovalForAll(address,bool)() public {
    Begin block 0x871
    prev=[], succ=[0x879, 0x87d]
    =================================
    0x872: v872 = CALLVALUE 
    0x874: v874 = ISZERO v872
    0x875: v875(0x87d) = CONST 
    0x878: JUMPI v875(0x87d), v874

    Begin block 0x879
    prev=[0x871], succ=[]
    =================================
    0x879: v879(0x0) = CONST 
    0x87c: REVERT v879(0x0), v879(0x0)

    Begin block 0x87d
    prev=[0x871], succ=[0x28c7]
    =================================
    0x87f: v87f(0x5d8bf) = CONST 
    0x882: v882(0x1) = CONST 
    0x884: v884(0xa0) = CONST 
    0x886: v886(0x2) = CONST 
    0x888: v888(0x10000000000000000000000000000000000000000) = EXP v886(0x2), v884(0xa0)
    0x889: v889(0xffffffffffffffffffffffffffffffffffffffff) = SUB v888(0x10000000000000000000000000000000000000000), v882(0x1)
    0x88a: v88a(0x4) = CONST 
    0x88c: v88c = CALLDATALOAD v88a(0x4)
    0x88d: v88d = AND v88c, v889(0xffffffffffffffffffffffffffffffffffffffff)
    0x88e: v88e(0x24) = CONST 
    0x890: v890 = CALLDATALOAD v88e(0x24)
    0x891: v891 = ISZERO v890
    0x892: v892 = ISZERO v891
    0x893: v893(0x28c7) = CONST 
    0x896: JUMP v893(0x28c7)

    Begin block 0x28c7
    prev=[0x87d], succ=[0x28d8, 0x28dc]
    =================================
    0x28c8: v28c8(0x1) = CONST 
    0x28ca: v28ca(0xa0) = CONST 
    0x28cc: v28cc(0x2) = CONST 
    0x28ce: v28ce(0x10000000000000000000000000000000000000000) = EXP v28cc(0x2), v28ca(0xa0)
    0x28cf: v28cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v28ce(0x10000000000000000000000000000000000000000), v28c8(0x1)
    0x28d1: v28d1 = AND v88d, v28cf(0xffffffffffffffffffffffffffffffffffffffff)
    0x28d2: v28d2 = ISZERO v28d1
    0x28d3: v28d3 = ISZERO v28d2
    0x28d4: v28d4(0x28dc) = CONST 
    0x28d7: JUMPI v28d4(0x28dc), v28d3

    Begin block 0x28d8
    prev=[0x28c7], succ=[]
    =================================
    0x28d8: v28d8(0x0) = CONST 
    0x28db: REVERT v28d8(0x0), v28d8(0x0)

    Begin block 0x28dc
    prev=[0x28c7], succ=[0x5d8bf]
    =================================
    0x28dd: v28dd = CALLER 
    0x28de: v28de(0x0) = CONST 
    0x28e2: MSTORE v28de(0x0), v28dd
    0x28e3: v28e3(0x7) = CONST 
    0x28e5: v28e5(0x20) = CONST 
    0x28e9: MSTORE v28e5(0x20), v28e3(0x7)
    0x28ea: v28ea(0x40) = CONST 
    0x28ee: v28ee = SHA3 v28de(0x0), v28ea(0x40)
    0x28ef: v28ef(0x1) = CONST 
    0x28f1: v28f1(0xa0) = CONST 
    0x28f3: v28f3(0x2) = CONST 
    0x28f5: v28f5(0x10000000000000000000000000000000000000000) = EXP v28f3(0x2), v28f1(0xa0)
    0x28f6: v28f6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v28f5(0x10000000000000000000000000000000000000000), v28ef(0x1)
    0x28f8: v28f8 = AND v88d, v28f6(0xffffffffffffffffffffffffffffffffffffffff)
    0x28fb: MSTORE v28de(0x0), v28f8
    0x28fe: MSTORE v28e5(0x20), v28ee
    0x2902: v2902 = SHA3 v28de(0x0), v28ea(0x40)
    0x2904: v2904 = SLOAD v2902
    0x2905: v2905(0xff) = CONST 
    0x2907: v2907(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v2905(0xff)
    0x2908: v2908 = AND v2907(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v2904
    0x290a: v290a = ISZERO v892
    0x290b: v290b = ISZERO v290a
    0x290e: v290e = OR v290b, v2908
    0x2911: SSTORE v2902, v290e
    0x2913: v2913 = MLOAD v28ea(0x40)
    0x2916: MSTORE v2913, v290b
    0x2918: v2918 = MLOAD v28ea(0x40)
    0x291c: v291c(0x17307eab39ab6107e8899845ad3d59bd9653f200f220920489ca2b5937696c31) = CONST 
    0x2941: v2941 = SUB v2913, v2918
    0x2944: v2944 = ADD v28e5(0x20), v2941
    0x2946: LOG3 v2918, v2944, v291c(0x17307eab39ab6107e8899845ad3d59bd9653f200f220920489ca2b5937696c31), v28dd, v28f8
    0x2949: JUMP v87f(0x5d8bf)

    Begin block 0x5d8bf
    prev=[0x28dc], succ=[]
    =================================
    0x5d8c0: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x897
    prev=[], succ=[0x89f, 0x8a3]
    =================================
    0x898: v898 = CALLVALUE 
    0x89a: v89a = ISZERO v898
    0x89b: v89b(0x8a3) = CONST 
    0x89e: JUMPI v89b(0x8a3), v89a

    Begin block 0x89f
    prev=[0x897], succ=[]
    =================================
    0x89f: v89f(0x0) = CONST 
    0x8a2: REVERT v89f(0x0), v89f(0x0)

    Begin block 0x8a3
    prev=[0x897], succ=[0x5d8e0]
    =================================
    0x8a5: v8a5(0x5d8e0) = CONST 
    0x8a8: v8a8(0x1) = CONST 
    0x8aa: v8aa(0xa0) = CONST 
    0x8ac: v8ac(0x2) = CONST 
    0x8ae: v8ae(0x10000000000000000000000000000000000000000) = EXP v8ac(0x2), v8aa(0xa0)
    0x8af: v8af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8ae(0x10000000000000000000000000000000000000000), v8a8(0x1)
    0x8b0: v8b0(0x4) = CONST 
    0x8b2: v8b2 = CALLDATALOAD v8b0(0x4)
    0x8b3: v8b3 = AND v8b2, v8af(0xffffffffffffffffffffffffffffffffffffffff)
    0x8b4: v8b4(0x24) = CONST 
    0x8b6: v8b6 = CALLDATALOAD v8b4(0x24)
    0x8b7: v8b7(0x294a) = CONST 
    0x8ba: CALLPRIVATE v8b7(0x294a), v8b6, v8b3, v8a5(0x5d8e0)

    Begin block 0x5d8e0
    prev=[0x8a3], succ=[]
    =================================
    0x5d8e1: STOP 

}

function setAddressWhitelist(address,bool)() public {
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
    prev=[0x8bb], succ=[0x2aa3]
    =================================
    0x8c9: v8c9(0x5d901) = CONST 
    0x8cc: v8cc(0x1) = CONST 
    0x8ce: v8ce(0xa0) = CONST 
    0x8d0: v8d0(0x2) = CONST 
    0x8d2: v8d2(0x10000000000000000000000000000000000000000) = EXP v8d0(0x2), v8ce(0xa0)
    0x8d3: v8d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8d2(0x10000000000000000000000000000000000000000), v8cc(0x1)
    0x8d4: v8d4(0x4) = CONST 
    0x8d6: v8d6 = CALLDATALOAD v8d4(0x4)
    0x8d7: v8d7 = AND v8d6, v8d3(0xffffffffffffffffffffffffffffffffffffffff)
    0x8d8: v8d8(0x24) = CONST 
    0x8da: v8da = CALLDATALOAD v8d8(0x24)
    0x8db: v8db = ISZERO v8da
    0x8dc: v8dc = ISZERO v8db
    0x8dd: v8dd(0x2aa3) = CONST 
    0x8e0: JUMP v8dd(0x2aa3)

    Begin block 0x2aa3
    prev=[0x8c7], succ=[0x2ab7, 0x2ad0]
    =================================
    0x2aa4: v2aa4(0x1) = CONST 
    0x2aa6: v2aa6 = SLOAD v2aa4(0x1)
    0x2aa7: v2aa7(0x1) = CONST 
    0x2aa9: v2aa9(0xa0) = CONST 
    0x2aab: v2aab(0x2) = CONST 
    0x2aad: v2aad(0x10000000000000000000000000000000000000000) = EXP v2aab(0x2), v2aa9(0xa0)
    0x2aae: v2aae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2aad(0x10000000000000000000000000000000000000000), v2aa7(0x1)
    0x2aaf: v2aaf = AND v2aae(0xffffffffffffffffffffffffffffffffffffffff), v2aa6
    0x2ab0: v2ab0 = CALLER 
    0x2ab1: v2ab1 = EQ v2ab0, v2aaf
    0x2ab3: v2ab3(0x2ad0) = CONST 
    0x2ab6: JUMPI v2ab3(0x2ad0), v2ab1

    Begin block 0x2ab7
    prev=[0x2aa3], succ=[0x2ad0]
    =================================
    0x2ab8: v2ab8 = CALLER 
    0x2ab9: v2ab9(0x0) = CONST 
    0x2abd: MSTORE v2ab9(0x0), v2ab8
    0x2abe: v2abe(0x2) = CONST 
    0x2ac0: v2ac0(0x20) = CONST 
    0x2ac2: MSTORE v2ac0(0x20), v2abe(0x2)
    0x2ac3: v2ac3(0x40) = CONST 
    0x2ac6: v2ac6 = SHA3 v2ab9(0x0), v2ac3(0x40)
    0x2ac7: v2ac7 = SLOAD v2ac6
    0x2ac8: v2ac8(0xff) = CONST 
    0x2aca: v2aca = AND v2ac8(0xff), v2ac7
    0x2acb: v2acb = ISZERO v2aca
    0x2acc: v2acc = ISZERO v2acb
    0x2acd: v2acd(0x1) = CONST 
    0x2acf: v2acf = EQ v2acd(0x1), v2acc
    0x18f1c: v18f1c(0x2ad0) = CONST 
    0x18f3c: JUMP v18f1c(0x2ad0)

    Begin block 0x2ad0
    prev=[0x2aa3, 0x2ab7], succ=[0x2ad7, 0x2adb]
    =================================
    0x2ad0_0x0: v2ad0_0 = PHI v2ab1, v2acf
    0x2ad1: v2ad1 = ISZERO v2ad0_0
    0x2ad2: v2ad2 = ISZERO v2ad1
    0x2ad3: v2ad3(0x2adb) = CONST 
    0x2ad6: JUMPI v2ad3(0x2adb), v2ad2

    Begin block 0x2ad7
    prev=[0x2ad0], succ=[]
    =================================
    0x2ad7: v2ad7(0x0) = CONST 
    0x2ada: REVERT v2ad7(0x0), v2ad7(0x0)

    Begin block 0x2adb
    prev=[0x2ad0], succ=[0x5d901]
    =================================
    0x2adc: v2adc(0x1) = CONST 
    0x2ade: v2ade(0xa0) = CONST 
    0x2ae0: v2ae0(0x2) = CONST 
    0x2ae2: v2ae2(0x10000000000000000000000000000000000000000) = EXP v2ae0(0x2), v2ade(0xa0)
    0x2ae3: v2ae3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ae2(0x10000000000000000000000000000000000000000), v2adc(0x1)
    0x2ae7: v2ae7 = AND v2ae3(0xffffffffffffffffffffffffffffffffffffffff), v8d7
    0x2ae8: v2ae8(0x0) = CONST 
    0x2aec: MSTORE v2ae8(0x0), v2ae7
    0x2aed: v2aed(0xe) = CONST 
    0x2aef: v2aef(0x20) = CONST 
    0x2af1: MSTORE v2aef(0x20), v2aed(0xe)
    0x2af2: v2af2(0x40) = CONST 
    0x2af5: v2af5 = SHA3 v2ae8(0x0), v2af2(0x40)
    0x2af7: v2af7 = SLOAD v2af5
    0x2af8: v2af8(0xff) = CONST 
    0x2afa: v2afa(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v2af8(0xff)
    0x2afb: v2afb = AND v2afa(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v2af7
    0x2afd: v2afd = ISZERO v8dc
    0x2afe: v2afe = ISZERO v2afd
    0x2b02: v2b02 = OR v2afe, v2afb
    0x2b04: SSTORE v2af5, v2b02
    0x2b05: JUMP v8c9(0x5d901)

    Begin block 0x5d901
    prev=[0x2adb], succ=[]
    =================================
    0x5d902: STOP 

}

function getLevel(uint32)() public {
    Begin block 0x8e1
    prev=[], succ=[0x8e9, 0x8ed]
    =================================
    0x8e2: v8e2 = CALLVALUE 
    0x8e4: v8e4 = ISZERO v8e2
    0x8e5: v8e5(0x8ed) = CONST 
    0x8e8: JUMPI v8e5(0x8ed), v8e4

    Begin block 0x8e9
    prev=[0x8e1], succ=[]
    =================================
    0x8e9: v8e9(0x0) = CONST 
    0x8ec: REVERT v8e9(0x0), v8e9(0x0)

    Begin block 0x8ed
    prev=[0x8e1], succ=[0x5d922]
    =================================
    0x8ef: v8ef(0x5d922) = CONST 
    0x8f2: v8f2(0xffffffff) = CONST 
    0x8f7: v8f7(0x4) = CONST 
    0x8f9: v8f9 = CALLDATALOAD v8f7(0x4)
    0x8fa: v8fa = AND v8f9, v8f2(0xffffffff)
    0x8fb: v8fb(0x2b06) = CONST 
    0x8fe: v8fe_0 = CALLPRIVATE v8fb(0x2b06), v8fa, v8ef(0x5d922)

    Begin block 0x5d922
    prev=[0x8ed], succ=[]
    =================================
    0x5d923: v5d923(0x40) = CONST 
    0x5d926: v5d926 = MLOAD v5d923(0x40)
    0x5d927: v5d927(0xff) = CONST 
    0x5d92b: v5d92b = AND v8fe_0, v5d927(0xff)
    0x5d92d: MSTORE v5d926, v5d92b
    0x5d92e: v5d92e = MLOAD v5d923(0x40)
    0x5d932: v5d932 = SUB v5d926, v5d92e
    0x5d933: v5d933(0x20) = CONST 
    0x5d935: v5d935 = ADD v5d933(0x20), v5d932
    0x5d937: RETURN v5d92e, v5d935

}

function RemoveModerator(address)() public {
    Begin block 0x8ff
    prev=[], succ=[0x907, 0x90b]
    =================================
    0x900: v900 = CALLVALUE 
    0x902: v902 = ISZERO v900
    0x903: v903(0x90b) = CONST 
    0x906: JUMPI v903(0x90b), v902

    Begin block 0x907
    prev=[0x8ff], succ=[]
    =================================
    0x907: v907(0x0) = CONST 
    0x90a: REVERT v907(0x0), v907(0x0)

    Begin block 0x90b
    prev=[0x8ff], succ=[0x5d957]
    =================================
    0x90d: v90d(0x5d957) = CONST 
    0x910: v910(0x1) = CONST 
    0x912: v912(0xa0) = CONST 
    0x914: v914(0x2) = CONST 
    0x916: v916(0x10000000000000000000000000000000000000000) = EXP v914(0x2), v912(0xa0)
    0x917: v917(0xffffffffffffffffffffffffffffffffffffffff) = SUB v916(0x10000000000000000000000000000000000000000), v910(0x1)
    0x918: v918(0x4) = CONST 
    0x91a: v91a = CALLDATALOAD v918(0x4)
    0x91b: v91b = AND v91a, v917(0xffffffffffffffffffffffffffffffffffffffff)
    0x91c: v91c(0x2b69) = CONST 
    0x91f: CALLPRIVATE v91c(0x2b69), v91b, v90d(0x5d957)

    Begin block 0x5d957
    prev=[0x90b], succ=[]
    =================================
    0x5d958: STOP 

}

function safeTransferFrom(address,address,uint256,bytes)() public {
    Begin block 0x920
    prev=[], succ=[0x928, 0x92c]
    =================================
    0x921: v921 = CALLVALUE 
    0x923: v923 = ISZERO v921
    0x924: v924(0x92c) = CONST 
    0x927: JUMPI v924(0x92c), v923

    Begin block 0x928
    prev=[0x920], succ=[]
    =================================
    0x928: v928(0x0) = CONST 
    0x92b: REVERT v928(0x0), v928(0x0)

    Begin block 0x92c
    prev=[0x920], succ=[0x5d978]
    =================================
    0x92e: v92e(0x5d978) = CONST 
    0x931: v931(0x1) = CONST 
    0x933: v933(0xa0) = CONST 
    0x935: v935(0x2) = CONST 
    0x937: v937(0x10000000000000000000000000000000000000000) = EXP v935(0x2), v933(0xa0)
    0x938: v938(0xffffffffffffffffffffffffffffffffffffffff) = SUB v937(0x10000000000000000000000000000000000000000), v931(0x1)
    0x939: v939(0x4) = CONST 
    0x93c: v93c = CALLDATALOAD v939(0x4)
    0x93e: v93e = AND v938(0xffffffffffffffffffffffffffffffffffffffff), v93c
    0x940: v940(0x24) = CONST 
    0x943: v943 = CALLDATALOAD v940(0x24)
    0x946: v946 = AND v938(0xffffffffffffffffffffffffffffffffffffffff), v943
    0x948: v948(0x44) = CONST 
    0x94a: v94a = CALLDATALOAD v948(0x44)
    0x94c: v94c(0x64) = CONST 
    0x94e: v94e = CALLDATALOAD v94c(0x64)
    0x951: v951 = ADD v94e, v940(0x24)
    0x953: v953 = ADD v939(0x4), v94e
    0x954: v954 = CALLDATALOAD v953
    0x955: v955(0x2c10) = CONST 
    0x958: CALLPRIVATE v955(0x2c10), v954, v951, v94a, v946, v93e, v92e(0x5d978)

    Begin block 0x5d978
    prev=[0x92c], succ=[]
    =================================
    0x5d979: STOP 

}

function catchMonster(address,uint32,string)() public {
    Begin block 0x959
    prev=[], succ=[0x2c4c]
    =================================
    0x95a: v95a(0x5d999) = CONST 
    0x95d: v95d(0x4) = CONST 
    0x960: v960 = CALLDATALOAD v95d(0x4)
    0x961: v961(0x1) = CONST 
    0x963: v963(0xa0) = CONST 
    0x965: v965(0x2) = CONST 
    0x967: v967(0x10000000000000000000000000000000000000000) = EXP v965(0x2), v963(0xa0)
    0x968: v968(0xffffffffffffffffffffffffffffffffffffffff) = SUB v967(0x10000000000000000000000000000000000000000), v961(0x1)
    0x969: v969 = AND v968(0xffffffffffffffffffffffffffffffffffffffff), v960
    0x96b: v96b(0x24) = CONST 
    0x96e: v96e = CALLDATALOAD v96b(0x24)
    0x96f: v96f(0xffffffff) = CONST 
    0x974: v974 = AND v96f(0xffffffff), v96e
    0x976: v976(0x44) = CONST 
    0x978: v978 = CALLDATALOAD v976(0x44)
    0x97b: v97b = ADD v978, v96b(0x24)
    0x97d: v97d = ADD v978, v95d(0x4)
    0x97e: v97e = CALLDATALOAD v97d
    0x97f: v97f(0x2c4c) = CONST 
    0x982: JUMP v97f(0x2c4c)

    Begin block 0x2c4c
    prev=[0x959], succ=[0x2c57]
    =================================
    0x2c4d: v2c4d(0x0) = CONST 
    0x2c50: v2c50(0x2c57) = CONST 
    0x2c53: v2c53(0x3f43) = CONST 
    0x2c56: v2c56_0 = CALLPRIVATE v2c53(0x3f43), v2c50(0x2c57)

    Begin block 0x2c57
    prev=[0x2c4c], succ=[0x2c6c, 0x2c70]
    =================================
    0x2c58: v2c58(0x3) = CONST 
    0x2c5a: v2c5a = SLOAD v2c58(0x3)
    0x2c5b: v2c5b(0x0) = CONST 
    0x2c64: v2c64(0xff) = CONST 
    0x2c66: v2c66 = AND v2c64(0xff), v2c5a
    0x2c67: v2c67 = ISZERO v2c66
    0x2c68: v2c68(0x2c70) = CONST 
    0x2c6b: JUMPI v2c68(0x2c70), v2c67

    Begin block 0x2c6c
    prev=[0x2c57], succ=[]
    =================================
    0x2c6c: v2c6c(0x0) = CONST 
    0x2c6f: REVERT v2c6c(0x0), v2c6c(0x0)

    Begin block 0x2c70
    prev=[0x2c57], succ=[0x2cdf, 0x2ce3]
    =================================
    0x2c71: v2c71(0x3) = CONST 
    0x2c73: v2c73 = SLOAD v2c71(0x3)
    0x2c74: v2c74(0x40) = CONST 
    0x2c77: v2c77 = MLOAD v2c74(0x40)
    0x2c78: v2c78(0x9d29cac400000000000000000000000000000000000000000000000000000000) = CONST 
    0x2c9a: MSTORE v2c77, v2c78(0x9d29cac400000000000000000000000000000000000000000000000000000000)
    0x2c9b: v2c9b(0xffffffff) = CONST 
    0x2ca1: v2ca1 = AND v974, v2c9b(0xffffffff)
    0x2ca2: v2ca2(0x4) = CONST 
    0x2ca5: v2ca5 = ADD v2c77, v2ca2(0x4)
    0x2ca6: MSTORE v2ca5, v2ca1
    0x2ca8: v2ca8 = MLOAD v2c74(0x40)
    0x2ca9: v2ca9(0x100) = CONST 
    0x2cae: v2cae = DIV v2c73, v2ca9(0x100)
    0x2caf: v2caf(0x1) = CONST 
    0x2cb1: v2cb1(0xa0) = CONST 
    0x2cb3: v2cb3(0x2) = CONST 
    0x2cb5: v2cb5(0x10000000000000000000000000000000000000000) = EXP v2cb3(0x2), v2cb1(0xa0)
    0x2cb6: v2cb6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2cb5(0x10000000000000000000000000000000000000000), v2caf(0x1)
    0x2cb7: v2cb7 = AND v2cb6(0xffffffffffffffffffffffffffffffffffffffff), v2cae
    0x2cbc: v2cbc(0x9d29cac4) = CONST 
    0x2cc2: v2cc2(0x24) = CONST 
    0x2cc6: v2cc6 = ADD v2c77, v2cc2(0x24)
    0x2cc8: v2cc8(0xa0) = CONST 
    0x2cd0: v2cd0 = SUB v2c77, v2ca8
    0x2cd1: v2cd1 = ADD v2cd0, v2cc2(0x24)
    0x2cd3: v2cd3(0x0) = CONST 
    0x2cd7: v2cd7 = EXTCODESIZE v2cb7
    0x2cd8: v2cd8 = ISZERO v2cd7
    0x2cda: v2cda = ISZERO v2cd8
    0x2cdb: v2cdb(0x2ce3) = CONST 
    0x2cde: JUMPI v2cdb(0x2ce3), v2cda

    Begin block 0x2cdf
    prev=[0x2c70], succ=[]
    =================================
    0x2cdf: v2cdf(0x0) = CONST 
    0x2ce2: REVERT v2cdf(0x0), v2cdf(0x0)

    Begin block 0x2ce3
    prev=[0x2c70], succ=[0x2cee, 0x2cf7]
    =================================
    0x2ce5: v2ce5 = GAS 
    0x2ce6: v2ce6 = CALL v2ce5, v2cb7, v2cd3(0x0), v2ca8, v2cd1, v2ca8, v2cc8(0xa0)
    0x2ce7: v2ce7 = ISZERO v2ce6
    0x2ce9: v2ce9 = ISZERO v2ce7
    0x2cea: v2cea(0x2cf7) = CONST 
    0x2ced: JUMPI v2cea(0x2cf7), v2ce9

    Begin block 0x2cee
    prev=[0x2ce3], succ=[]
    =================================
    0x2cee: v2cee = RETURNDATASIZE 
    0x2cef: v2cef(0x0) = CONST 
    0x2cf2: RETURNDATACOPY v2cef(0x0), v2cef(0x0), v2cee
    0x2cf3: v2cf3 = RETURNDATASIZE 
    0x2cf4: v2cf4(0x0) = CONST 
    0x2cf6: REVERT v2cf4(0x0), v2cf3

    Begin block 0x2cf7
    prev=[0x2ce3], succ=[0x2d09, 0x2d0d]
    =================================
    0x2cfc: v2cfc(0x40) = CONST 
    0x2cfe: v2cfe = MLOAD v2cfc(0x40)
    0x2cff: v2cff = RETURNDATASIZE 
    0x2d00: v2d00(0xa0) = CONST 
    0x2d03: v2d03 = LT v2cff, v2d00(0xa0)
    0x2d04: v2d04 = ISZERO v2d03
    0x2d05: v2d05(0x2d0d) = CONST 
    0x2d08: JUMPI v2d05(0x2d0d), v2d04

    Begin block 0x2d09
    prev=[0x2cf7], succ=[]
    =================================
    0x2d09: v2d09(0x0) = CONST 
    0x2d0c: REVERT v2d09(0x0), v2d09(0x0)

    Begin block 0x2d0d
    prev=[0x2cf7], succ=[0x2d50, 0x2d54]
    =================================
    0x2d10: v2d10 = MLOAD v2cfe
    0x2d11: v2d11(0x20) = CONST 
    0x2d15: v2d15 = ADD v2cfe, v2d11(0x20)
    0x2d16: v2d16 = MLOAD v2d15
    0x2d17: v2d17(0x40) = CONST 
    0x2d1b: v2d1b = ADD v2cfe, v2d17(0x40)
    0x2d1c: v2d1c = MLOAD v2d1b
    0x2d1d: v2d1d(0x60) = CONST 
    0x2d21: v2d21 = ADD v2cfe, v2d1d(0x60)
    0x2d22: v2d22 = MLOAD v2d21
    0x2d23: v2d23(0x80) = CONST 
    0x2d27: v2d27 = ADD v2d23(0x80), v2cfe
    0x2d28: v2d28 = MLOAD v2d27
    0x2d29: v2d29 = ISZERO v2d28
    0x2d2a: v2d2a = ISZERO v2d29
    0x2d2d: v2d2d = ADD v2c56_0, v2d23(0x80)
    0x2d31: MSTORE v2d2d, v2d2a
    0x2d32: v2d32(0xffffffff) = CONST 
    0x2d39: v2d39 = AND v2d32(0xffffffff), v2d22
    0x2d3c: v2d3c = ADD v2c56_0, v2d1d(0x60)
    0x2d3d: MSTORE v2d3c, v2d39
    0x2d40: v2d40 = ADD v2c56_0, v2d17(0x40)
    0x2d41: MSTORE v2d40, v2d1c
    0x2d44: v2d44 = ADD v2c56_0, v2d11(0x20)
    0x2d45: MSTORE v2d44, v2d16
    0x2d46: v2d46 = AND v2d10, v2d32(0xffffffff)
    0x2d49: MSTORE v2c56_0, v2d46
    0x2d4a: v2d4a = ISZERO v2d46
    0x2d4b: v2d4b = ISZERO v2d4a
    0x2d4c: v2d4c(0x2d54) = CONST 
    0x2d4f: JUMPI v2d4c(0x2d54), v2d4b

    Begin block 0x2d50
    prev=[0x2d0d], succ=[]
    =================================
    0x2d50: v2d50(0x0) = CONST 
    0x2d53: REVERT v2d50(0x0), v2d50(0x0)

    Begin block 0x2d54
    prev=[0x2d0d], succ=[0x2d60, 0x2d9e]
    =================================
    0x2d55: v2d55(0x80) = CONST 
    0x2d58: v2d58 = ADD v2c56_0, v2d55(0x80)
    0x2d59: v2d59 = MLOAD v2d58
    0x2d5a: v2d5a = ISZERO v2d59
    0x2d5b: v2d5b = ISZERO v2d5a
    0x2d5c: v2d5c(0x2d9e) = CONST 
    0x2d5f: JUMPI v2d5c(0x2d9e), v2d5b

    Begin block 0x2d60
    prev=[0x2d54], succ=[0x2d79, 0x2d94]
    =================================
    0x2d60: v2d60 = CALLER 
    0x2d61: v2d61(0x0) = CONST 
    0x2d65: MSTORE v2d61(0x0), v2d60
    0x2d66: v2d66(0xe) = CONST 
    0x2d68: v2d68(0x20) = CONST 
    0x2d6a: MSTORE v2d68(0x20), v2d66(0xe)
    0x2d6b: v2d6b(0x40) = CONST 
    0x2d6e: v2d6e = SHA3 v2d61(0x0), v2d6b(0x40)
    0x2d6f: v2d6f = SLOAD v2d6e
    0x2d70: v2d70(0xff) = CONST 
    0x2d72: v2d72 = AND v2d70(0xff), v2d6f
    0x2d73: v2d73 = ISZERO v2d72
    0x2d75: v2d75(0x2d94) = CONST 
    0x2d78: JUMPI v2d75(0x2d94), v2d73

    Begin block 0x2d79
    prev=[0x2d60], succ=[0x2d94]
    =================================
    0x2d7a: v2d7a(0xffffffff) = CONST 
    0x2d80: v2d80 = AND v974, v2d7a(0xffffffff)
    0x2d81: v2d81(0x0) = CONST 
    0x2d85: MSTORE v2d81(0x0), v2d80
    0x2d86: v2d86(0xd) = CONST 
    0x2d88: v2d88(0x20) = CONST 
    0x2d8a: MSTORE v2d88(0x20), v2d86(0xd)
    0x2d8b: v2d8b(0x40) = CONST 
    0x2d8e: v2d8e = SHA3 v2d81(0x0), v2d8b(0x40)
    0x2d8f: v2d8f = SLOAD v2d8e
    0x2d90: v2d90(0xff) = CONST 
    0x2d92: v2d92 = AND v2d90(0xff), v2d8f
    0x2d93: v2d93 = ISZERO v2d92
    0x1ad1c: v1ad1c(0x2d94) = CONST 
    0x1ad3c: JUMP v1ad1c(0x2d94)

    Begin block 0x2d94
    prev=[0x2d60, 0x2d79], succ=[0x2d9a, 0x2d9e]
    =================================
    0x2d94_0x0: v2d94_0 = PHI v2d73, v2d93
    0x2d95: v2d95 = ISZERO v2d94_0
    0x2d96: v2d96(0x2d9e) = CONST 
    0x2d99: JUMPI v2d96(0x2d9e), v2d95

    Begin block 0x2d9a
    prev=[0x2d94], succ=[]
    =================================
    0x2d9a: v2d9a(0x0) = CONST 
    0x2d9d: REVERT v2d9a(0x0), v2d9a(0x0)

    Begin block 0x2d9e
    prev=[0x2d54, 0x2d94], succ=[0x2db9, 0x2de8]
    =================================
    0x2da0: v2da0(0x20) = CONST 
    0x2da2: v2da2 = ADD v2da0(0x20), v2c56_0
    0x2da3: v2da3 = MLOAD v2da2
    0x2da6: v2da6(0x0) = CONST 
    0x2da9: v2da9(0x60) = CONST 
    0x2dab: v2dab = ADD v2da9(0x60), v2c56_0
    0x2dac: v2dac = MLOAD v2dab
    0x2dad: v2dad(0xffffffff) = CONST 
    0x2db2: v2db2 = AND v2dad(0xffffffff), v2dac
    0x2db3: v2db3 = GT v2db2, v2da6(0x0)
    0x2db4: v2db4 = ISZERO v2db3
    0x2db5: v2db5(0x2de8) = CONST 
    0x2db8: JUMPI v2db5(0x2de8), v2db4

    Begin block 0x2db9
    prev=[0x2d9e], succ=[0x2de1, 0x2de2]
    =================================
    0x2db9: v2db9(0x10) = CONST 
    0x2dbb: v2dbb = SLOAD v2db9(0x10)
    0x2dbc: v2dbc(0x60) = CONST 
    0x2dbf: v2dbf = ADD v2c56_0, v2dbc(0x60)
    0x2dc0: v2dc0 = MLOAD v2dbf
    0x2dc1: v2dc1(0x20) = CONST 
    0x2dc4: v2dc4 = ADD v2c56_0, v2dc1(0x20)
    0x2dc5: v2dc5 = MLOAD v2dc4
    0x2dc6: v2dc6(0xffff) = CONST 
    0x2dcb: v2dcb = AND v2dbb, v2dc6(0xffff)
    0x2dcd: v2dcd(0x0) = CONST 
    0x2dcf: v2dcf(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v2dcd(0x0)
    0x2dd2: v2dd2 = ADD v2dc0, v2dcf(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x2dd3: v2dd3(0xffffffff) = CONST 
    0x2dd8: v2dd8 = AND v2dd3(0xffffffff), v2dd2
    0x2dd9: v2dd9 = MUL v2dd8, v2dc5
    0x2ddb: v2ddb = ISZERO v2dcb
    0x2ddc: v2ddc = ISZERO v2ddb
    0x2ddd: v2ddd(0x2de2) = CONST 
    0x2de0: JUMPI v2ddd(0x2de2), v2ddc

    Begin block 0x2de1
    prev=[0x2db9], succ=[]
    =================================
    0x2de1: THROW 

    Begin block 0x2de2
    prev=[0x2db9], succ=[0x2de8]
    =================================
    0x2de3: v2de3 = DIV v2dd9, v2dcb
    0x2de5: v2de5 = ADD v2da3, v2de3
    0x1b71c: v1b71c(0x2de8) = CONST 
    0x1b73c: JUMP v1b71c(0x2de8)

    Begin block 0x2de8
    prev=[0x2d9e, 0x2de2], succ=[0x2df5, 0x2df9]
    =================================
    0x2de8_0x3: v2de8_3 = PHI v2da3, v2de5
    0x2dea: v2dea(0xf) = CONST 
    0x2dec: v2dec = SLOAD v2dea(0xf)
    0x2ded: v2ded = CALLVALUE 
    0x2dee: v2dee = ADD v2ded, v2dec
    0x2def: v2def = LT v2dee, v2de8_3
    0x2df0: v2df0 = ISZERO v2def
    0x2df1: v2df1(0x2df9) = CONST 
    0x2df4: JUMPI v2df1(0x2df9), v2df0

    Begin block 0x2df5
    prev=[0x2de8], succ=[]
    =================================
    0x2df5: v2df5(0x0) = CONST 
    0x2df8: REVERT v2df5(0x0), v2df5(0x0)

    Begin block 0x2df9
    prev=[0x2de8], succ=[0x2e86, 0x2e8a]
    =================================
    0x2dfb: v2dfb(0x1) = CONST 
    0x2dfd: v2dfd(0xa0) = CONST 
    0x2dff: v2dff(0x2) = CONST 
    0x2e01: v2e01(0x10000000000000000000000000000000000000000) = EXP v2dff(0x2), v2dfd(0xa0)
    0x2e02: v2e02(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e01(0x10000000000000000000000000000000000000000), v2dfb(0x1)
    0x2e03: v2e03 = AND v2e02(0xffffffffffffffffffffffffffffffffffffffff), v2cb7
    0x2e04: v2e04(0xfc4d20f5) = CONST 
    0x2e0d: v2e0d(0x40) = CONST 
    0x2e0f: v2e0f = MLOAD v2e0d(0x40)
    0x2e11: v2e11(0xffffffff) = CONST 
    0x2e16: v2e16(0xfc4d20f5) = AND v2e11(0xffffffff), v2e04(0xfc4d20f5)
    0x2e17: v2e17(0xe0) = CONST 
    0x2e19: v2e19(0x2) = CONST 
    0x2e1b: v2e1b(0x100000000000000000000000000000000000000000000000000000000) = EXP v2e19(0x2), v2e17(0xe0)
    0x2e1c: v2e1c(0xfc4d20f500000000000000000000000000000000000000000000000000000000) = MUL v2e1b(0x100000000000000000000000000000000000000000000000000000000), v2e16(0xfc4d20f5)
    0x2e1e: MSTORE v2e0f, v2e1c(0xfc4d20f500000000000000000000000000000000000000000000000000000000)
    0x2e1f: v2e1f(0x4) = CONST 
    0x2e21: v2e21 = ADD v2e1f(0x4), v2e0f
    0x2e24: v2e24(0xffffffff) = CONST 
    0x2e29: v2e29 = AND v2e24(0xffffffff), v974
    0x2e2a: v2e2a(0xffffffff) = CONST 
    0x2e2f: v2e2f = AND v2e2a(0xffffffff), v2e29
    0x2e31: MSTORE v2e21, v2e2f
    0x2e32: v2e32(0x20) = CONST 
    0x2e34: v2e34 = ADD v2e32(0x20), v2e21
    0x2e36: v2e36(0x1) = CONST 
    0x2e38: v2e38(0xa0) = CONST 
    0x2e3a: v2e3a(0x2) = CONST 
    0x2e3c: v2e3c(0x10000000000000000000000000000000000000000) = EXP v2e3a(0x2), v2e38(0xa0)
    0x2e3d: v2e3d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e3c(0x10000000000000000000000000000000000000000), v2e36(0x1)
    0x2e3e: v2e3e = AND v2e3d(0xffffffffffffffffffffffffffffffffffffffff), v969
    0x2e3f: v2e3f(0x1) = CONST 
    0x2e41: v2e41(0xa0) = CONST 
    0x2e43: v2e43(0x2) = CONST 
    0x2e45: v2e45(0x10000000000000000000000000000000000000000) = EXP v2e43(0x2), v2e41(0xa0)
    0x2e46: v2e46(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e45(0x10000000000000000000000000000000000000000), v2e3f(0x1)
    0x2e47: v2e47 = AND v2e46(0xffffffffffffffffffffffffffffffffffffffff), v2e3e
    0x2e49: MSTORE v2e34, v2e47
    0x2e4a: v2e4a(0x20) = CONST 
    0x2e4c: v2e4c = ADD v2e4a(0x20), v2e34
    0x2e4e: v2e4e(0x20) = CONST 
    0x2e50: v2e50 = ADD v2e4e(0x20), v2e4c
    0x2e53: v2e53 = SUB v2e50, v2e21
    0x2e55: MSTORE v2e4c, v2e53
    0x2e5b: MSTORE v2e50, v97e
    0x2e5c: v2e5c(0x20) = CONST 
    0x2e5e: v2e5e = ADD v2e5c(0x20), v2e50
    0x2e64: CALLDATACOPY v2e5e, v97b, v97e
    0x2e66: v2e66 = ADD v2e5e, v97e
    0x2e71: v2e71(0x20) = CONST 
    0x2e73: v2e73(0x40) = CONST 
    0x2e75: v2e75 = MLOAD v2e73(0x40)
    0x2e78: v2e78 = SUB v2e66, v2e75
    0x2e7a: v2e7a(0x0) = CONST 
    0x2e7e: v2e7e = EXTCODESIZE v2e03
    0x2e7f: v2e7f = ISZERO v2e7e
    0x2e81: v2e81 = ISZERO v2e7f
    0x2e82: v2e82(0x2e8a) = CONST 
    0x2e85: JUMPI v2e82(0x2e8a), v2e81

    Begin block 0x2e86
    prev=[0x2df9], succ=[]
    =================================
    0x2e86: v2e86(0x0) = CONST 
    0x2e89: REVERT v2e86(0x0), v2e86(0x0)

    Begin block 0x2e8a
    prev=[0x2df9], succ=[0x2e95, 0x2e9e]
    =================================
    0x2e8c: v2e8c = GAS 
    0x2e8d: v2e8d = CALL v2e8c, v2e03, v2e7a(0x0), v2e75, v2e78, v2e75, v2e71(0x20)
    0x2e8e: v2e8e = ISZERO v2e8d
    0x2e90: v2e90 = ISZERO v2e8e
    0x2e91: v2e91(0x2e9e) = CONST 
    0x2e94: JUMPI v2e91(0x2e9e), v2e90

    Begin block 0x2e95
    prev=[0x2e8a], succ=[]
    =================================
    0x2e95: v2e95 = RETURNDATASIZE 
    0x2e96: v2e96(0x0) = CONST 
    0x2e99: RETURNDATACOPY v2e96(0x0), v2e96(0x0), v2e95
    0x2e9a: v2e9a = RETURNDATASIZE 
    0x2e9b: v2e9b(0x0) = CONST 
    0x2e9d: REVERT v2e9b(0x0), v2e9a

    Begin block 0x2e9e
    prev=[0x2e8a], succ=[0x2eb0, 0x2eb4]
    =================================
    0x2ea3: v2ea3(0x40) = CONST 
    0x2ea5: v2ea5 = MLOAD v2ea3(0x40)
    0x2ea6: v2ea6 = RETURNDATASIZE 
    0x2ea7: v2ea7(0x20) = CONST 
    0x2eaa: v2eaa = LT v2ea6, v2ea7(0x20)
    0x2eab: v2eab = ISZERO v2eaa
    0x2eac: v2eac(0x2eb4) = CONST 
    0x2eaf: JUMPI v2eac(0x2eb4), v2eab

    Begin block 0x2eb0
    prev=[0x2e9e], succ=[]
    =================================
    0x2eb0: v2eb0(0x0) = CONST 
    0x2eb3: REVERT v2eb0(0x0), v2eb0(0x0)

    Begin block 0x2eb4
    prev=[0x2e9e], succ=[0x2ed8]
    =================================
    0x2eb6: v2eb6 = MLOAD v2ea5
    0x2eb7: v2eb7(0xb) = CONST 
    0x2eb9: v2eb9 = SLOAD v2eb7(0xb)
    0x2ebd: v2ebd(0x2ed8) = CONST 
    0x2ec3: v2ec3(0x0) = CONST 
    0x2ec5: v2ec5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v2ec3(0x0)
    0x2ec6: v2ec6 = NUMBER 
    0x2ec7: v2ec7 = ADD v2ec6, v2ec5(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x2ec9: v2ec9(0xffffffffffffffff) = CONST 
    0x2ed3: v2ed3 = AND v2eb6, v2ec9(0xffffffffffffffff)
    0x2ed4: v2ed4(0x157a) = CONST 
    0x2ed7: v2ed7_0 = CALLPRIVATE v2ed4(0x157a), v2ed3, v2eb9, v2ec7, v969, v2ebd(0x2ed8)

    Begin block 0x2ed8
    prev=[0x2eb4], succ=[0x2edf]
    =================================
    0x2ed9: v2ed9(0xb) = CONST 
    0x2edb: SSTORE v2ed9(0xb), v2ed7_0
    0x2edd: v2edd(0x0) = CONST 
    0x1c11c: v1c11c(0x2edf) = CONST 
    0x1c13c: JUMP v1c11c(0x2edf)

    Begin block 0x2edf
    prev=[0x2ed8, 0x3029], succ=[0x2ee9, 0x3033]
    =================================
    0x2edf_0x0: v2edf_0 = PHI v2edd(0x0), v302e
    0x2ee0: v2ee0(0x6) = CONST 
    0x2ee3: v2ee3 = LT v2edf_0, v2ee0(0x6)
    0x2ee4: v2ee4 = ISZERO v2ee3
    0x2ee5: v2ee5(0x3033) = CONST 
    0x2ee8: JUMPI v2ee5(0x3033), v2ee4

    Begin block 0x2ee9
    prev=[0x2edf], succ=[0x2f43, 0x2f47]
    =================================
    0x2ee9: v2ee9(0x40) = CONST 
    0x2ee9_0x0: v2ee9_0 = PHI v2edd(0x0), v302e
    0x2eec: v2eec = MLOAD v2ee9(0x40)
    0x2eed: v2eed(0xe0) = CONST 
    0x2eef: v2eef(0x2) = CONST 
    0x2ef1: v2ef1(0x100000000000000000000000000000000000000000000000000000000) = EXP v2eef(0x2), v2eed(0xe0)
    0x2ef2: v2ef2(0x62b21ad7) = CONST 
    0x2ef7: v2ef7(0x62b21ad700000000000000000000000000000000000000000000000000000000) = MUL v2ef2(0x62b21ad7), v2ef1(0x100000000000000000000000000000000000000000000000000000000)
    0x2ef9: MSTORE v2eec, v2ef7(0x62b21ad700000000000000000000000000000000000000000000000000000000)
    0x2efa: v2efa(0x2) = CONST 
    0x2efc: v2efc(0x4) = CONST 
    0x2eff: v2eff = ADD v2eec, v2efc(0x4)
    0x2f00: MSTORE v2eff, v2efa(0x2)
    0x2f01: v2f01(0xffffffff) = CONST 
    0x2f07: v2f07 = AND v974, v2f01(0xffffffff)
    0x2f08: v2f08(0x24) = CONST 
    0x2f0b: v2f0b = ADD v2eec, v2f08(0x24)
    0x2f0c: MSTORE v2f0b, v2f07
    0x2f0d: v2f0d(0x44) = CONST 
    0x2f10: v2f10 = ADD v2eec, v2f0d(0x44)
    0x2f13: MSTORE v2f10, v2ee9_0
    0x2f15: v2f15 = MLOAD v2ee9(0x40)
    0x2f16: v2f16(0x1) = CONST 
    0x2f18: v2f18(0xa0) = CONST 
    0x2f1a: v2f1a(0x2) = CONST 
    0x2f1c: v2f1c(0x10000000000000000000000000000000000000000) = EXP v2f1a(0x2), v2f18(0xa0)
    0x2f1d: v2f1d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f1c(0x10000000000000000000000000000000000000000), v2f16(0x1)
    0x2f1f: v2f1f = AND v2cb7, v2f1d(0xffffffffffffffffffffffffffffffffffffffff)
    0x2f21: v2f21(0x62b21ad7) = CONST 
    0x2f27: v2f27(0x64) = CONST 
    0x2f2b: v2f2b = ADD v2eec, v2f27(0x64)
    0x2f2d: v2f2d(0x20) = CONST 
    0x2f34: v2f34 = SUB v2eec, v2f15
    0x2f35: v2f35 = ADD v2f34, v2f27(0x64)
    0x2f37: v2f37(0x0) = CONST 
    0x2f3b: v2f3b = EXTCODESIZE v2f1f
    0x2f3c: v2f3c = ISZERO v2f3b
    0x2f3e: v2f3e = ISZERO v2f3c
    0x2f3f: v2f3f(0x2f47) = CONST 
    0x2f42: JUMPI v2f3f(0x2f47), v2f3e

    Begin block 0x2f43
    prev=[0x2ee9], succ=[]
    =================================
    0x2f43: v2f43(0x0) = CONST 
    0x2f46: REVERT v2f43(0x0), v2f43(0x0)

    Begin block 0x2f47
    prev=[0x2ee9], succ=[0x2f52, 0x2f5b]
    =================================
    0x2f49: v2f49 = GAS 
    0x2f4a: v2f4a = CALL v2f49, v2f1f, v2f37(0x0), v2f15, v2f35, v2f15, v2f2d(0x20)
    0x2f4b: v2f4b = ISZERO v2f4a
    0x2f4d: v2f4d = ISZERO v2f4b
    0x2f4e: v2f4e(0x2f5b) = CONST 
    0x2f51: JUMPI v2f4e(0x2f5b), v2f4d

    Begin block 0x2f52
    prev=[0x2f47], succ=[]
    =================================
    0x2f52: v2f52 = RETURNDATASIZE 
    0x2f53: v2f53(0x0) = CONST 
    0x2f56: RETURNDATACOPY v2f53(0x0), v2f53(0x0), v2f52
    0x2f57: v2f57 = RETURNDATASIZE 
    0x2f58: v2f58(0x0) = CONST 
    0x2f5a: REVERT v2f58(0x0), v2f57

    Begin block 0x2f5b
    prev=[0x2f47], succ=[0x2f6d, 0x2f71]
    =================================
    0x2f60: v2f60(0x40) = CONST 
    0x2f62: v2f62 = MLOAD v2f60(0x40)
    0x2f63: v2f63 = RETURNDATASIZE 
    0x2f64: v2f64(0x20) = CONST 
    0x2f67: v2f67 = LT v2f63, v2f64(0x20)
    0x2f68: v2f68 = ISZERO v2f67
    0x2f69: v2f69(0x2f71) = CONST 
    0x2f6c: JUMPI v2f69(0x2f71), v2f68

    Begin block 0x2f6d
    prev=[0x2f5b], succ=[]
    =================================
    0x2f6d: v2f6d(0x0) = CONST 
    0x2f70: REVERT v2f6d(0x0), v2f6d(0x0)

    Begin block 0x2f71
    prev=[0x2f5b], succ=[0x2fb1, 0x2fb2]
    =================================
    0x2f73: v2f73 = MLOAD v2f62
    0x2f74: v2f74(0xb) = CONST 
    0x2f76: v2f76 = SLOAD v2f74(0xb)
    0x2f77: v2f77(0x20) = CONST 
    0x2f7a: v2f7a = MOD v2f76, v2f77(0x20)
    0x2f7b: v2f7b = ADD v2f7a, v2f73
    0x2f7f: v2f7f(0x1) = CONST 
    0x2f81: v2f81(0xa0) = CONST 
    0x2f83: v2f83(0x2) = CONST 
    0x2f85: v2f85(0x10000000000000000000000000000000000000000) = EXP v2f83(0x2), v2f81(0xa0)
    0x2f86: v2f86(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f85(0x10000000000000000000000000000000000000000), v2f7f(0x1)
    0x2f87: v2f87 = AND v2f86(0xffffffffffffffffffffffffffffffffffffffff), v2cb7
    0x2f88: v2f88(0x26bda739) = CONST 
    0x2f8d: v2f8d(0x3) = CONST 
    0x2f91: v2f91(0x40) = CONST 
    0x2f93: v2f93 = MLOAD v2f91(0x40)
    0x2f95: v2f95(0xffffffff) = CONST 
    0x2f9a: v2f9a(0x26bda739) = AND v2f95(0xffffffff), v2f88(0x26bda739)
    0x2f9b: v2f9b(0xe0) = CONST 
    0x2f9d: v2f9d(0x2) = CONST 
    0x2f9f: v2f9f(0x100000000000000000000000000000000000000000000000000000000) = EXP v2f9d(0x2), v2f9b(0xe0)
    0x2fa0: v2fa0(0x26bda73900000000000000000000000000000000000000000000000000000000) = MUL v2f9f(0x100000000000000000000000000000000000000000000000000000000), v2f9a(0x26bda739)
    0x2fa2: MSTORE v2f93, v2fa0(0x26bda73900000000000000000000000000000000000000000000000000000000)
    0x2fa3: v2fa3(0x4) = CONST 
    0x2fa5: v2fa5 = ADD v2fa3(0x4), v2f93
    0x2fa8: v2fa8(0x4) = CONST 
    0x2fab: v2fab(0x0) = GT v2f8d(0x3), v2fa8(0x4)
    0x2fac: v2fac(0x1) = ISZERO v2fab(0x0)
    0x2fad: v2fad(0x2fb2) = CONST 
    0x2fb0: JUMPI v2fad(0x2fb2), v2fac(0x1)

    Begin block 0x2fb1
    prev=[0x2f71], succ=[]
    =================================
    0x2fb1: THROW 

    Begin block 0x2fb2
    prev=[0x2f71], succ=[0x2ffb, 0x2fff]
    =================================
    0x2fb3: v2fb3(0xff) = CONST 
    0x2fb5: v2fb5 = AND v2fb3(0xff), v2f8d(0x3)
    0x2fb7: MSTORE v2fa5, v2fb5
    0x2fb8: v2fb8(0x20) = CONST 
    0x2fba: v2fba = ADD v2fb8(0x20), v2fa5
    0x2fbc: v2fbc(0xffffffffffffffff) = CONST 
    0x2fc5: v2fc5 = AND v2fbc(0xffffffffffffffff), v2eb6
    0x2fc6: v2fc6(0xffffffffffffffff) = CONST 
    0x2fcf: v2fcf = AND v2fc6(0xffffffffffffffff), v2fc5
    0x2fd1: MSTORE v2fba, v2fcf
    0x2fd2: v2fd2(0x20) = CONST 
    0x2fd4: v2fd4 = ADD v2fd2(0x20), v2fba
    0x2fd6: v2fd6(0xff) = CONST 
    0x2fd8: v2fd8 = AND v2fd6(0xff), v2f7b
    0x2fd9: v2fd9(0xff) = CONST 
    0x2fdb: v2fdb = AND v2fd9(0xff), v2fd8
    0x2fdd: MSTORE v2fd4, v2fdb
    0x2fde: v2fde(0x20) = CONST 
    0x2fe0: v2fe0 = ADD v2fde(0x20), v2fd4
    0x2fe6: v2fe6(0x20) = CONST 
    0x2fe8: v2fe8(0x40) = CONST 
    0x2fea: v2fea = MLOAD v2fe8(0x40)
    0x2fed: v2fed = SUB v2fe0, v2fea
    0x2fef: v2fef(0x0) = CONST 
    0x2ff3: v2ff3 = EXTCODESIZE v2f87
    0x2ff4: v2ff4 = ISZERO v2ff3
    0x2ff6: v2ff6 = ISZERO v2ff4
    0x2ff7: v2ff7(0x2fff) = CONST 
    0x2ffa: JUMPI v2ff7(0x2fff), v2ff6

    Begin block 0x2ffb
    prev=[0x2fb2], succ=[]
    =================================
    0x2ffb: v2ffb(0x0) = CONST 
    0x2ffe: REVERT v2ffb(0x0), v2ffb(0x0)

    Begin block 0x2fff
    prev=[0x2fb2], succ=[0x300a, 0x3013]
    =================================
    0x3001: v3001 = GAS 
    0x3002: v3002 = CALL v3001, v2f87, v2fef(0x0), v2fea, v2fed, v2fea, v2fe6(0x20)
    0x3003: v3003 = ISZERO v3002
    0x3005: v3005 = ISZERO v3003
    0x3006: v3006(0x3013) = CONST 
    0x3009: JUMPI v3006(0x3013), v3005

    Begin block 0x300a
    prev=[0x2fff], succ=[]
    =================================
    0x300a: v300a = RETURNDATASIZE 
    0x300b: v300b(0x0) = CONST 
    0x300e: RETURNDATACOPY v300b(0x0), v300b(0x0), v300a
    0x300f: v300f = RETURNDATASIZE 
    0x3010: v3010(0x0) = CONST 
    0x3012: REVERT v3010(0x0), v300f

    Begin block 0x3013
    prev=[0x2fff], succ=[0x3025, 0x3029]
    =================================
    0x3018: v3018(0x40) = CONST 
    0x301a: v301a = MLOAD v3018(0x40)
    0x301b: v301b = RETURNDATASIZE 
    0x301c: v301c(0x20) = CONST 
    0x301f: v301f = LT v301b, v301c(0x20)
    0x3020: v3020 = ISZERO v301f
    0x3021: v3021(0x3029) = CONST 
    0x3024: JUMPI v3021(0x3029), v3020

    Begin block 0x3025
    prev=[0x3013], succ=[]
    =================================
    0x3025: v3025(0x0) = CONST 
    0x3028: REVERT v3025(0x0), v3025(0x0)

    Begin block 0x3029
    prev=[0x3013], succ=[0x2edf]
    =================================
    0x3029_0x2: v3029_2 = PHI v2edd(0x0), v302e
    0x302c: v302c(0x1) = CONST 
    0x302e: v302e = ADD v302c(0x1), v3029_2
    0x302f: v302f(0x2edf) = CONST 
    0x3032: JUMP v302f(0x2edf)

    Begin block 0x3033
    prev=[0x2edf], succ=[0x5d999]
    =================================
    0x3034: v3034(0x40) = CONST 
    0x3036: v3036 = MLOAD v3034(0x40)
    0x3037: v3037(0xffffffffffffffff) = CONST 
    0x3041: v3041 = AND v2eb6, v3037(0xffffffffffffffff)
    0x3043: v3043(0x1) = CONST 
    0x3045: v3045(0xa0) = CONST 
    0x3047: v3047(0x2) = CONST 
    0x3049: v3049(0x10000000000000000000000000000000000000000) = EXP v3047(0x2), v3045(0xa0)
    0x304a: v304a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3049(0x10000000000000000000000000000000000000000), v3043(0x1)
    0x304c: v304c = AND v969, v304a(0xffffffffffffffffffffffffffffffffffffffff)
    0x304e: v304e(0x0) = CONST 
    0x3051: v3051(0x0) = CONST 
    0x3054: v3054 = MLOAD v3051(0x0)
    0x3055: v3055(0x20) = CONST 
    0x3057: v3057(0x4046) = CONST 
    0x305f: MSTORE v3051(0x0), v3054
    0x3063: LOG4 v3036, v304e(0x0), v1de416(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v304e(0x0), v304c, v3041
    0x3066: v3066(0xffffffffffffffff) = CONST 
    0x306f: v306f = AND v3066(0xffffffffffffffff), v2eb6
    0x307a: JUMP v95a(0x5d999)
    0x1de416: v1de416(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x5d999
    prev=[0x3033], succ=[]
    =================================
    0x5d99a: v5d99a(0x40) = CONST 
    0x5d99d: v5d99d = MLOAD v5d99a(0x40)
    0x5d9a0: MSTORE v5d99d, v306f
    0x5d9a1: v5d9a1 = MLOAD v5d99a(0x40)
    0x5d9a5: v5d9a5 = SUB v5d99d, v5d9a1
    0x5d9a6: v5d9a6(0x20) = CONST 
    0x5d9a8: v5d9a8 = ADD v5d9a6(0x20), v5d9a5
    0x5d9aa: RETURN v5d9a1, v5d9a8

}

function gapFactor()() public {
    Begin block 0x983
    prev=[], succ=[0x98b, 0x98f]
    =================================
    0x984: v984 = CALLVALUE 
    0x986: v986 = ISZERO v984
    0x987: v987(0x98f) = CONST 
    0x98a: JUMPI v987(0x98f), v986

    Begin block 0x98b
    prev=[0x983], succ=[]
    =================================
    0x98b: v98b(0x0) = CONST 
    0x98e: REVERT v98b(0x0), v98b(0x0)

    Begin block 0x98f
    prev=[0x983], succ=[0x307b]
    =================================
    0x991: v991(0x5d9ca) = CONST 
    0x994: v994(0x307b) = CONST 
    0x997: JUMP v994(0x307b)

    Begin block 0x307b
    prev=[0x98f], succ=[0x5d9ca]
    =================================
    0x307c: v307c(0xf) = CONST 
    0x307e: v307e = SLOAD v307c(0xf)
    0x3080: JUMP v991(0x5d9ca)

    Begin block 0x5d9ca
    prev=[0x307b], succ=[]
    =================================
    0x5d9cb: v5d9cb(0x40) = CONST 
    0x5d9ce: v5d9ce = MLOAD v5d9cb(0x40)
    0x5d9d1: MSTORE v5d9ce, v307e
    0x5d9d2: v5d9d2 = MLOAD v5d9cb(0x40)
    0x5d9d6: v5d9d6 = SUB v5d9ce, v5d9d2
    0x5d9d7: v5d9d7(0x20) = CONST 
    0x5d9d9: v5d9d9 = ADD v5d9d7(0x20), v5d9d6
    0x5d9db: RETURN v5d9d2, v5d9d9

}

function triggerTransferEvent(address,address,uint256)() public {
    Begin block 0x998
    prev=[], succ=[0x9a0, 0x9a4]
    =================================
    0x999: v999 = CALLVALUE 
    0x99b: v99b = ISZERO v999
    0x99c: v99c(0x9a4) = CONST 
    0x99f: JUMPI v99c(0x9a4), v99b

    Begin block 0x9a0
    prev=[0x998], succ=[]
    =================================
    0x9a0: v9a0(0x0) = CONST 
    0x9a3: REVERT v9a0(0x0), v9a0(0x0)

    Begin block 0x9a4
    prev=[0x998], succ=[0x3081]
    =================================
    0x9a6: v9a6(0x5d9fb) = CONST 
    0x9a9: v9a9(0x1) = CONST 
    0x9ab: v9ab(0xa0) = CONST 
    0x9ad: v9ad(0x2) = CONST 
    0x9af: v9af(0x10000000000000000000000000000000000000000) = EXP v9ad(0x2), v9ab(0xa0)
    0x9b0: v9b0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9af(0x10000000000000000000000000000000000000000), v9a9(0x1)
    0x9b1: v9b1(0x4) = CONST 
    0x9b3: v9b3 = CALLDATALOAD v9b1(0x4)
    0x9b5: v9b5 = AND v9b0(0xffffffffffffffffffffffffffffffffffffffff), v9b3
    0x9b7: v9b7(0x24) = CONST 
    0x9b9: v9b9 = CALLDATALOAD v9b7(0x24)
    0x9ba: v9ba = AND v9b9, v9b0(0xffffffffffffffffffffffffffffffffffffffff)
    0x9bb: v9bb(0x44) = CONST 
    0x9bd: v9bd = CALLDATALOAD v9bb(0x44)
    0x9be: v9be(0x3081) = CONST 
    0x9c1: JUMP v9be(0x3081)

    Begin block 0x3081
    prev=[0x9a4], succ=[0x3095, 0x30ae]
    =================================
    0x3082: v3082(0x1) = CONST 
    0x3084: v3084 = SLOAD v3082(0x1)
    0x3085: v3085(0x1) = CONST 
    0x3087: v3087(0xa0) = CONST 
    0x3089: v3089(0x2) = CONST 
    0x308b: v308b(0x10000000000000000000000000000000000000000) = EXP v3089(0x2), v3087(0xa0)
    0x308c: v308c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v308b(0x10000000000000000000000000000000000000000), v3085(0x1)
    0x308d: v308d = AND v308c(0xffffffffffffffffffffffffffffffffffffffff), v3084
    0x308e: v308e = CALLER 
    0x308f: v308f = EQ v308e, v308d
    0x3091: v3091(0x30ae) = CONST 
    0x3094: JUMPI v3091(0x30ae), v308f

    Begin block 0x3095
    prev=[0x3081], succ=[0x30ae]
    =================================
    0x3096: v3096 = CALLER 
    0x3097: v3097(0x0) = CONST 
    0x309b: MSTORE v3097(0x0), v3096
    0x309c: v309c(0x2) = CONST 
    0x309e: v309e(0x20) = CONST 
    0x30a0: MSTORE v309e(0x20), v309c(0x2)
    0x30a1: v30a1(0x40) = CONST 
    0x30a4: v30a4 = SHA3 v3097(0x0), v30a1(0x40)
    0x30a5: v30a5 = SLOAD v30a4
    0x30a6: v30a6(0xff) = CONST 
    0x30a8: v30a8 = AND v30a6(0xff), v30a5
    0x30a9: v30a9 = ISZERO v30a8
    0x30aa: v30aa = ISZERO v30a9
    0x30ab: v30ab(0x1) = CONST 
    0x30ad: v30ad = EQ v30ab(0x1), v30aa
    0x1cb1c: v1cb1c(0x30ae) = CONST 
    0x1cb3c: JUMP v1cb1c(0x30ae)

    Begin block 0x30ae
    prev=[0x3081, 0x3095], succ=[0x30b5, 0x30b9]
    =================================
    0x30ae_0x0: v30ae_0 = PHI v308f, v30ad
    0x30af: v30af = ISZERO v30ae_0
    0x30b0: v30b0 = ISZERO v30af
    0x30b1: v30b1(0x30b9) = CONST 
    0x30b4: JUMPI v30b1(0x30b9), v30b0

    Begin block 0x30b5
    prev=[0x30ae], succ=[]
    =================================
    0x30b5: v30b5(0x0) = CONST 
    0x30b8: REVERT v30b5(0x0), v30b5(0x0)

    Begin block 0x30b9
    prev=[0x30ae], succ=[0x30c2]
    =================================
    0x30ba: v30ba(0x30c2) = CONST 
    0x30be: v30be(0x3b4b) = CONST 
    0x30c1: CALLPRIVATE v30be(0x3b4b), v9bd, v30ba(0x30c2)

    Begin block 0x30c2
    prev=[0x30b9], succ=[0x5d9fb]
    =================================
    0x30c5: v30c5(0x1) = CONST 
    0x30c7: v30c7(0xa0) = CONST 
    0x30c9: v30c9(0x2) = CONST 
    0x30cb: v30cb(0x10000000000000000000000000000000000000000) = EXP v30c9(0x2), v30c7(0xa0)
    0x30cc: v30cc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v30cb(0x10000000000000000000000000000000000000000), v30c5(0x1)
    0x30cd: v30cd = AND v30cc(0xffffffffffffffffffffffffffffffffffffffff), v9ba
    0x30cf: v30cf(0x1) = CONST 
    0x30d1: v30d1(0xa0) = CONST 
    0x30d3: v30d3(0x2) = CONST 
    0x30d5: v30d5(0x10000000000000000000000000000000000000000) = EXP v30d3(0x2), v30d1(0xa0)
    0x30d6: v30d6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v30d5(0x10000000000000000000000000000000000000000), v30cf(0x1)
    0x30d7: v30d7 = AND v30d6(0xffffffffffffffffffffffffffffffffffffffff), v9b5
    0x30d8: v30d8(0x0) = CONST 
    0x30db: v30db = MLOAD v30d8(0x0)
    0x30dc: v30dc(0x20) = CONST 
    0x30de: v30de(0x4046) = CONST 
    0x30e6: MSTORE v30d8(0x0), v30db
    0x30e7: v30e7(0x40) = CONST 
    0x30e9: v30e9 = MLOAD v30e7(0x40)
    0x30ea: v30ea(0x40) = CONST 
    0x30ec: v30ec = MLOAD v30ea(0x40)
    0x30ef: v30ef = SUB v30e9, v30ec
    0x30f1: LOG4 v30ec, v30ef, v1df816(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v30d7, v30cd, v9bd
    0x30f5: JUMP v9a6(0x5d9fb)
    0x1df816: v1df816(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x5d9fb
    prev=[0x30c2], succ=[]
    =================================
    0x5d9fc: STOP 

}

function tokenURI(uint256)() public {
    Begin block 0x9c2
    prev=[], succ=[0x9ca, 0x9ce]
    =================================
    0x9c3: v9c3 = CALLVALUE 
    0x9c5: v9c5 = ISZERO v9c3
    0x9c6: v9c6(0x9ce) = CONST 
    0x9c9: JUMPI v9c6(0x9ce), v9c5

    Begin block 0x9ca
    prev=[0x9c2], succ=[]
    =================================
    0x9ca: v9ca(0x0) = CONST 
    0x9cd: REVERT v9ca(0x0), v9ca(0x0)

    Begin block 0x9ce
    prev=[0x9c2], succ=[0x5da1c]
    =================================
    0x9d0: v9d0(0x5da1c) = CONST 
    0x9d3: v9d3(0x4) = CONST 
    0x9d5: v9d5 = CALLDATALOAD v9d3(0x4)
    0x9d6: v9d6(0x30f6) = CONST 
    0x9d9: v9d9_0 = CALLPRIVATE v9d6(0x30f6), v9d5, v9d0(0x5da1c)

    Begin block 0x5da1c
    prev=[0x9ce], succ=[0x3340x9c2]
    =================================
    0x5da1d: v5da1d(0x40) = CONST 
    0x5da20: v5da20 = MLOAD v5da1d(0x40)
    0x5da21: v5da21(0x20) = CONST 
    0x5da25: MSTORE v5da20, v5da21(0x20)
    0x5da27: v5da27 = MLOAD v9d9_0
    0x5da2a: v5da2a = ADD v5da20, v5da21(0x20)
    0x5da2b: MSTORE v5da2a, v5da27
    0x5da2d: v5da2d = MLOAD v9d9_0
    0x5da34: v5da34 = ADD v5da20, v5da1d(0x40)
    0x5da37: v5da37 = ADD v9d9_0, v5da21(0x20)
    0x5da3c: v5da3c(0x0) = CONST 
    0x65826: v65826(0x334) = CONST 
    0x65846: JUMP v65826(0x334)

    Begin block 0x3340x9c2
    prev=[0x5da1c, 0x33d0x9c2], succ=[0x34c0x9c2, 0x33d0x9c2]
    =================================
    0x3340x9c2_0x0: v3349c2_0 = PHI v5da3c(0x0), v9c2347
    0x3370x9c2: v9c2337 = LT v3349c2_0, v5da2d
    0x3380x9c2: v9c2338 = ISZERO v9c2337
    0x3390x9c2: v9c2339(0x34c) = CONST 
    0x33c0x9c2: JUMPI v9c2339(0x34c), v9c2338

    Begin block 0x34c0x9c2
    prev=[0x3340x9c2], succ=[0x3600x9c2, 0x3790x9c2]
    =================================
    0x3550x9c2: v9c2355 = ADD v5da2d, v5da34
    0x3570x9c2: v9c2357(0x1f) = CONST 
    0x3590x9c2: v9c2359 = AND v9c2357(0x1f), v5da2d
    0x35b0x9c2: v9c235b = ISZERO v9c2359
    0x35c0x9c2: v9c235c(0x379) = CONST 
    0x35f0x9c2: JUMPI v9c235c(0x379), v9c235b

    Begin block 0x3600x9c2
    prev=[0x34c0x9c2], succ=[0x3790x9c2]
    =================================
    0x3620x9c2: v9c2362 = SUB v9c2355, v9c2359
    0x3640x9c2: v9c2364 = MLOAD v9c2362
    0x3650x9c2: v9c2365(0x1) = CONST 
    0x3680x9c2: v9c2368(0x20) = CONST 
    0x36a0x9c2: v9c236a = SUB v9c2368(0x20), v9c2359
    0x36b0x9c2: v9c236b(0x100) = CONST 
    0x36e0x9c2: v9c236e = EXP v9c236b(0x100), v9c236a
    0x36f0x9c2: v9c236f = SUB v9c236e, v9c2365(0x1)
    0x3700x9c2: v9c2370 = NOT v9c236f
    0x3710x9c2: v9c2371 = AND v9c2370, v9c2364
    0x3730x9c2: MSTORE v9c2362, v9c2371
    0x3740x9c2: v9c2374(0x20) = CONST 
    0x3760x9c2: v9c2376 = ADD v9c2374(0x20), v9c2362
    0x8b1c0x9c2: v9c28b1c(0x379) = CONST 
    0x8b3c0x9c2: JUMP v9c28b1c(0x379)

    Begin block 0x3790x9c2
    prev=[0x34c0x9c2, 0x3600x9c2], succ=[]
    =================================
    0x3790x9c2_0x1: v3799c2_1 = PHI v9c2376, v9c2355
    0x37f0x9c2: v9c237f(0x40) = CONST 
    0x3810x9c2: v9c2381 = MLOAD v9c237f(0x40)
    0x3840x9c2: v9c2384 = SUB v3799c2_1, v9c2381
    0x3860x9c2: RETURN v9c2381, v9c2384

    Begin block 0x33d0x9c2
    prev=[0x3340x9c2], succ=[0x3340x9c2]
    =================================
    0x33d0x9c2_0x0: v33d9c2_0 = PHI v5da3c(0x0), v9c2347
    0x33f0x9c2: v9c233f = ADD v33d9c2_0, v5da37
    0x3400x9c2: v9c2340 = MLOAD v9c233f
    0x3430x9c2: v9c2343 = ADD v33d9c2_0, v5da34
    0x3440x9c2: MSTORE v9c2343, v9c2340
    0x3450x9c2: v9c2345(0x20) = CONST 
    0x3470x9c2: v9c2347 = ADD v9c2345(0x20), v33d9c2_0
    0x3480x9c2: v9c2348(0x334) = CONST 
    0x34b0x9c2: JUMP v9c2348(0x334)

}

function getMonsterBaseStats(uint64)() public {
    Begin block 0x9da
    prev=[], succ=[0x9e2, 0x9e6]
    =================================
    0x9db: v9db = CALLVALUE 
    0x9dd: v9dd = ISZERO v9db
    0x9de: v9de(0x9e6) = CONST 
    0x9e1: JUMPI v9de(0x9e6), v9dd

    Begin block 0x9e2
    prev=[0x9da], succ=[]
    =================================
    0x9e2: v9e2(0x0) = CONST 
    0x9e5: REVERT v9e2(0x0), v9e2(0x0)

    Begin block 0x9e6
    prev=[0x9da], succ=[0x3197]
    =================================
    0x9e8: v9e8(0x9fc) = CONST 
    0x9eb: v9eb(0xffffffffffffffff) = CONST 
    0x9f4: v9f4(0x4) = CONST 
    0x9f6: v9f6 = CALLDATALOAD v9f4(0x4)
    0x9f7: v9f7 = AND v9f6, v9eb(0xffffffffffffffff)
    0x9f8: v9f8(0x3197) = CONST 
    0x9fb: JUMP v9f8(0x3197)

    Begin block 0x3197
    prev=[0x9e6], succ=[0x31aa]
    =================================
    0x3198: v3198(0x0) = CONST 
    0x319b: v319b(0x0) = CONST 
    0x319e: v319e(0x0) = CONST 
    0x31a1: v31a1(0x0) = CONST 
    0x31a3: v31a3(0x31aa) = CONST 
    0x31a6: v31a6(0x3f24) = CONST 
    0x31a9: v31a9_0 = CALLPRIVATE v31a6(0x3f24), v31a3(0x31aa)

    Begin block 0x31aa
    prev=[0x3197], succ=[0x31c0]
    =================================
    0x31ab: v31ab(0x3) = CONST 
    0x31ad: v31ad = SLOAD v31ab(0x3)
    0x31ae: v31ae(0x100) = CONST 
    0x31b2: v31b2 = DIV v31ad, v31ae(0x100)
    0x31b3: v31b3(0x1) = CONST 
    0x31b5: v31b5(0xa0) = CONST 
    0x31b7: v31b7(0x2) = CONST 
    0x31b9: v31b9(0x10000000000000000000000000000000000000000) = EXP v31b7(0x2), v31b5(0xa0)
    0x31ba: v31ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v31b9(0x10000000000000000000000000000000000000000), v31b3(0x1)
    0x31bb: v31bb = AND v31ba(0xffffffffffffffffffffffffffffffffffffffff), v31b2
    0x31be: v31be(0x0) = CONST 
    0x1e91c: v1e91c(0x31c0) = CONST 
    0x1e93c: JUMP v1e91c(0x31c0)

    Begin block 0x31c0
    prev=[0x31aa, 0x3267], succ=[0x31ca, 0x3274]
    =================================
    0x31c0_0x0: v31c0_0 = PHI v31be(0x0), v326f
    0x31c1: v31c1(0x6) = CONST 
    0x31c4: v31c4 = LT v31c0_0, v31c1(0x6)
    0x31c5: v31c5 = ISZERO v31c4
    0x31c6: v31c6(0x3274) = CONST 
    0x31c9: JUMPI v31c6(0x3274), v31c5

    Begin block 0x31ca
    prev=[0x31c0], succ=[0x3228, 0x322c]
    =================================
    0x31ca: v31ca(0x40) = CONST 
    0x31ca_0x0: v31ca_0 = PHI v31be(0x0), v326f
    0x31cd: v31cd = MLOAD v31ca(0x40)
    0x31ce: v31ce(0xe0) = CONST 
    0x31d0: v31d0(0x2) = CONST 
    0x31d2: v31d2(0x100000000000000000000000000000000000000000000000000000000) = EXP v31d0(0x2), v31ce(0xe0)
    0x31d3: v31d3(0x62b21ad7) = CONST 
    0x31d8: v31d8(0x62b21ad700000000000000000000000000000000000000000000000000000000) = MUL v31d3(0x62b21ad7), v31d2(0x100000000000000000000000000000000000000000000000000000000)
    0x31da: MSTORE v31cd, v31d8(0x62b21ad700000000000000000000000000000000000000000000000000000000)
    0x31db: v31db(0x3) = CONST 
    0x31dd: v31dd(0x4) = CONST 
    0x31e0: v31e0 = ADD v31cd, v31dd(0x4)
    0x31e1: MSTORE v31e0, v31db(0x3)
    0x31e2: v31e2(0xffffffffffffffff) = CONST 
    0x31ec: v31ec = AND v9f7, v31e2(0xffffffffffffffff)
    0x31ed: v31ed(0x24) = CONST 
    0x31f0: v31f0 = ADD v31cd, v31ed(0x24)
    0x31f1: MSTORE v31f0, v31ec
    0x31f2: v31f2(0x44) = CONST 
    0x31f5: v31f5 = ADD v31cd, v31f2(0x44)
    0x31f8: MSTORE v31f5, v31ca_0
    0x31fa: v31fa = MLOAD v31ca(0x40)
    0x31fb: v31fb(0x1) = CONST 
    0x31fd: v31fd(0xa0) = CONST 
    0x31ff: v31ff(0x2) = CONST 
    0x3201: v3201(0x10000000000000000000000000000000000000000) = EXP v31ff(0x2), v31fd(0xa0)
    0x3202: v3202(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3201(0x10000000000000000000000000000000000000000), v31fb(0x1)
    0x3204: v3204 = AND v31bb, v3202(0xffffffffffffffffffffffffffffffffffffffff)
    0x3206: v3206(0x62b21ad7) = CONST 
    0x320c: v320c(0x64) = CONST 
    0x3210: v3210 = ADD v31cd, v320c(0x64)
    0x3212: v3212(0x20) = CONST 
    0x3219: v3219 = SUB v31cd, v31fa
    0x321a: v321a = ADD v3219, v320c(0x64)
    0x321c: v321c(0x0) = CONST 
    0x3220: v3220 = EXTCODESIZE v3204
    0x3221: v3221 = ISZERO v3220
    0x3223: v3223 = ISZERO v3221
    0x3224: v3224(0x322c) = CONST 
    0x3227: JUMPI v3224(0x322c), v3223

    Begin block 0x3228
    prev=[0x31ca], succ=[]
    =================================
    0x3228: v3228(0x0) = CONST 
    0x322b: REVERT v3228(0x0), v3228(0x0)

    Begin block 0x322c
    prev=[0x31ca], succ=[0x3237, 0x3240]
    =================================
    0x322e: v322e = GAS 
    0x322f: v322f = CALL v322e, v3204, v321c(0x0), v31fa, v321a, v31fa, v3212(0x20)
    0x3230: v3230 = ISZERO v322f
    0x3232: v3232 = ISZERO v3230
    0x3233: v3233(0x3240) = CONST 
    0x3236: JUMPI v3233(0x3240), v3232

    Begin block 0x3237
    prev=[0x322c], succ=[]
    =================================
    0x3237: v3237 = RETURNDATASIZE 
    0x3238: v3238(0x0) = CONST 
    0x323b: RETURNDATACOPY v3238(0x0), v3238(0x0), v3237
    0x323c: v323c = RETURNDATASIZE 
    0x323d: v323d(0x0) = CONST 
    0x323f: REVERT v323d(0x0), v323c

    Begin block 0x3240
    prev=[0x322c], succ=[0x3252, 0x3256]
    =================================
    0x3245: v3245(0x40) = CONST 
    0x3247: v3247 = MLOAD v3245(0x40)
    0x3248: v3248 = RETURNDATASIZE 
    0x3249: v3249(0x20) = CONST 
    0x324c: v324c = LT v3248, v3249(0x20)
    0x324d: v324d = ISZERO v324c
    0x324e: v324e(0x3256) = CONST 
    0x3251: JUMPI v324e(0x3256), v324d

    Begin block 0x3252
    prev=[0x3240], succ=[]
    =================================
    0x3252: v3252(0x0) = CONST 
    0x3255: REVERT v3252(0x0), v3252(0x0)

    Begin block 0x3256
    prev=[0x3240], succ=[0x3266, 0x3267]
    =================================
    0x3256_0x2: v3256_2 = PHI v31be(0x0), v326f
    0x3258: v3258 = MLOAD v3247
    0x3259: v3259(0xff) = CONST 
    0x325b: v325b = AND v3259(0xff), v3258
    0x325e: v325e(0x6) = CONST 
    0x3261: v3261 = LT v3256_2, v325e(0x6)
    0x3262: v3262(0x3267) = CONST 
    0x3265: JUMPI v3262(0x3267), v3261

    Begin block 0x3266
    prev=[0x3256], succ=[]
    =================================
    0x3266: THROW 

    Begin block 0x3267
    prev=[0x3256], succ=[0x31c0]
    =================================
    0x3267_0x0: v3267_0 = PHI v31be(0x0), v326f
    0x3267_0x3: v3267_3 = PHI v31be(0x0), v326f
    0x3268: v3268(0x20) = CONST 
    0x326a: v326a = MUL v3268(0x20), v3267_0
    0x326b: v326b = ADD v326a, v31a9_0
    0x326c: MSTORE v326b, v325b
    0x326d: v326d(0x1) = CONST 
    0x326f: v326f = ADD v326d(0x1), v3267_3
    0x3270: v3270(0x31c0) = CONST 
    0x3273: JUMP v3270(0x31c0)

    Begin block 0x3274
    prev=[0x31c0], succ=[0x9fc]
    =================================
    0x3277: v3277 = MLOAD v31a9_0
    0x3278: v3278(0x20) = CONST 
    0x327b: v327b = ADD v31a9_0, v3278(0x20)
    0x327c: v327c = MLOAD v327b
    0x327d: v327d(0x40) = CONST 
    0x3280: v3280 = ADD v31a9_0, v327d(0x40)
    0x3281: v3281 = MLOAD v3280
    0x3282: v3282(0x60) = CONST 
    0x3285: v3285 = ADD v31a9_0, v3282(0x60)
    0x3286: v3286 = MLOAD v3285
    0x3287: v3287(0x80) = CONST 
    0x328a: v328a = ADD v31a9_0, v3287(0x80)
    0x328b: v328b = MLOAD v328a
    0x328c: v328c(0xa0) = CONST 
    0x3290: v3290 = ADD v31a9_0, v328c(0xa0)
    0x3291: v3291 = MLOAD v3290
    0x32a5: JUMP v9e8(0x9fc)

    Begin block 0x9fc
    prev=[0x3274], succ=[]
    =================================
    0x9fd: v9fd(0x40) = CONST 
    0xa00: va00 = MLOAD v9fd(0x40)
    0xa03: MSTORE va00, v3277
    0xa04: va04(0x20) = CONST 
    0xa07: va07 = ADD va00, va04(0x20)
    0xa0b: MSTORE va07, v327c
    0xa0e: va0e = ADD v9fd(0x40), va00
    0xa12: MSTORE va0e, v3281
    0xa13: va13(0x60) = CONST 
    0xa16: va16 = ADD va00, va13(0x60)
    0xa1a: MSTORE va16, v3286
    0xa1b: va1b(0x80) = CONST 
    0xa1e: va1e = ADD va00, va1b(0x80)
    0xa1f: MSTORE va1e, v328b
    0xa20: va20(0xa0) = CONST 
    0xa23: va23 = ADD va00, va20(0xa0)
    0xa24: MSTORE va23, v3291
    0xa25: va25 = MLOAD v9fd(0x40)
    0xa29: va29 = SUB va00, va25
    0xa2a: va2a(0xc0) = CONST 
    0xa2c: va2c = ADD va2a(0xc0), va29
    0xa2e: RETURN va25, va2c

}

function STAT_COUNT()() public {
    Begin block 0xa2f
    prev=[], succ=[0xa37, 0xa3b]
    =================================
    0xa30: va30 = CALLVALUE 
    0xa32: va32 = ISZERO va30
    0xa33: va33(0xa3b) = CONST 
    0xa36: JUMPI va33(0xa3b), va32

    Begin block 0xa37
    prev=[0xa2f], succ=[]
    =================================
    0xa37: va37(0x0) = CONST 
    0xa3a: REVERT va37(0x0), va37(0x0)

    Begin block 0xa3b
    prev=[0xa2f], succ=[0x32a6]
    =================================
    0xa3d: va3d(0x65866) = CONST 
    0xa40: va40(0x32a6) = CONST 
    0xa43: JUMP va40(0x32a6)

    Begin block 0x32a6
    prev=[0xa3b], succ=[0x65866]
    =================================
    0x32a7: v32a7(0x6) = CONST 
    0x32aa: JUMP va3d(0x65866)

    Begin block 0x65866
    prev=[0x32a6], succ=[]
    =================================
    0x65867: v65867(0x40) = CONST 
    0x6586a: v6586a = MLOAD v65867(0x40)
    0x6586b: v6586b(0xff) = CONST 
    0x6586f: v6586f = AND v32a7(0x6), v6586b(0xff)
    0x65871: MSTORE v6586a, v6586f
    0x65872: v65872 = MLOAD v65867(0x40)
    0x65876: v65876 = SUB v6586a, v65872
    0x65877: v65877(0x20) = CONST 
    0x65879: v65879 = ADD v65877(0x20), v65876
    0x6587b: RETURN v65872, v65879

}

function getPrice(uint32)() public {
    Begin block 0xa44
    prev=[], succ=[0xa4c, 0xa50]
    =================================
    0xa45: va45 = CALLVALUE 
    0xa47: va47 = ISZERO va45
    0xa48: va48(0xa50) = CONST 
    0xa4b: JUMPI va48(0xa50), va47

    Begin block 0xa4c
    prev=[0xa44], succ=[]
    =================================
    0xa4c: va4c(0x0) = CONST 
    0xa4f: REVERT va4c(0x0), va4c(0x0)

    Begin block 0xa50
    prev=[0xa44], succ=[0xa62]
    =================================
    0xa52: va52(0xa62) = CONST 
    0xa55: va55(0xffffffff) = CONST 
    0xa5a: va5a(0x4) = CONST 
    0xa5c: va5c = CALLDATALOAD va5a(0x4)
    0xa5d: va5d = AND va5c, va55(0xffffffff)
    0xa5e: va5e(0x32ab) = CONST 
    0xa61: va61_0, va61_1 = CALLPRIVATE va5e(0x32ab), va5d, va52(0xa62)

    Begin block 0xa62
    prev=[0xa50], succ=[]
    =================================
    0xa63: va63(0x40) = CONST 
    0xa66: va66 = MLOAD va63(0x40)
    0xa68: va68 = ISZERO va61_1
    0xa69: va69 = ISZERO va68
    0xa6b: MSTORE va66, va69
    0xa6c: va6c(0x20) = CONST 
    0xa6f: va6f = ADD va66, va6c(0x20)
    0xa73: MSTORE va6f, va61_0
    0xa75: va75 = MLOAD va63(0x40)
    0xa79: va79 = SUB va66, va75
    0xa7a: va7a = ADD va79, va63(0x40)
    0xa7c: RETURN va75, va7a

}

function priceIncreasingRatio()() public {
    Begin block 0xa7d
    prev=[], succ=[0xa85, 0xa89]
    =================================
    0xa7e: va7e = CALLVALUE 
    0xa80: va80 = ISZERO va7e
    0xa81: va81(0xa89) = CONST 
    0xa84: JUMPI va81(0xa89), va80

    Begin block 0xa85
    prev=[0xa7d], succ=[]
    =================================
    0xa85: va85(0x0) = CONST 
    0xa88: REVERT va85(0x0), va85(0x0)

    Begin block 0xa89
    prev=[0xa7d], succ=[0x3438]
    =================================
    0xa8b: va8b(0x6589b) = CONST 
    0xa8e: va8e(0x3438) = CONST 
    0xa91: JUMP va8e(0x3438)

    Begin block 0x3438
    prev=[0xa89], succ=[0x6589b]
    =================================
    0x3439: v3439(0x10) = CONST 
    0x343b: v343b = SLOAD v3439(0x10)
    0x343c: v343c(0xffff) = CONST 
    0x343f: v343f = AND v343c(0xffff), v343b
    0x3441: JUMP va8b(0x6589b)

    Begin block 0x6589b
    prev=[0x3438], succ=[]
    =================================
    0x6589c: v6589c(0x40) = CONST 
    0x6589f: v6589f = MLOAD v6589c(0x40)
    0x658a0: v658a0(0xffff) = CONST 
    0x658a5: v658a5 = AND v343f, v658a0(0xffff)
    0x658a7: MSTORE v6589f, v658a5
    0x658a8: v658a8 = MLOAD v6589c(0x40)
    0x658ac: v658ac = SUB v6589f, v658a8
    0x658ad: v658ad(0x20) = CONST 
    0x658af: v658af = ADD v658ad(0x20), v658ac
    0x658b1: RETURN v658a8, v658af

}

function isApprovedForAll(address,address)() public {
    Begin block 0xa92
    prev=[], succ=[0xa9a, 0xa9e]
    =================================
    0xa93: va93 = CALLVALUE 
    0xa95: va95 = ISZERO va93
    0xa96: va96(0xa9e) = CONST 
    0xa99: JUMPI va96(0xa9e), va95

    Begin block 0xa9a
    prev=[0xa92], succ=[]
    =================================
    0xa9a: va9a(0x0) = CONST 
    0xa9d: REVERT va9a(0x0), va9a(0x0)

    Begin block 0xa9e
    prev=[0xa92], succ=[0x3442]
    =================================
    0xaa0: vaa0(0x658d1) = CONST 
    0xaa3: vaa3(0x1) = CONST 
    0xaa5: vaa5(0xa0) = CONST 
    0xaa7: vaa7(0x2) = CONST 
    0xaa9: vaa9(0x10000000000000000000000000000000000000000) = EXP vaa7(0x2), vaa5(0xa0)
    0xaaa: vaaa(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaa9(0x10000000000000000000000000000000000000000), vaa3(0x1)
    0xaab: vaab(0x4) = CONST 
    0xaad: vaad = CALLDATALOAD vaab(0x4)
    0xaaf: vaaf = AND vaaa(0xffffffffffffffffffffffffffffffffffffffff), vaad
    0xab1: vab1(0x24) = CONST 
    0xab3: vab3 = CALLDATALOAD vab1(0x24)
    0xab4: vab4 = AND vab3, vaaa(0xffffffffffffffffffffffffffffffffffffffff)
    0xab5: vab5(0x3442) = CONST 
    0xab8: JUMP vab5(0x3442)

    Begin block 0x3442
    prev=[0xa9e], succ=[0x3455, 0x3459]
    =================================
    0x3443: v3443(0x0) = CONST 
    0x3445: v3445(0x1) = CONST 
    0x3447: v3447(0xa0) = CONST 
    0x3449: v3449(0x2) = CONST 
    0x344b: v344b(0x10000000000000000000000000000000000000000) = EXP v3449(0x2), v3447(0xa0)
    0x344c: v344c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v344b(0x10000000000000000000000000000000000000000), v3445(0x1)
    0x344e: v344e = AND vaaf, v344c(0xffffffffffffffffffffffffffffffffffffffff)
    0x344f: v344f = ISZERO v344e
    0x3450: v3450 = ISZERO v344f
    0x3451: v3451(0x3459) = CONST 
    0x3454: JUMPI v3451(0x3459), v3450

    Begin block 0x3455
    prev=[0x3442], succ=[]
    =================================
    0x3455: v3455(0x0) = CONST 
    0x3458: REVERT v3455(0x0), v3455(0x0)

    Begin block 0x3459
    prev=[0x3442], succ=[0x346a, 0x346e]
    =================================
    0x345a: v345a(0x1) = CONST 
    0x345c: v345c(0xa0) = CONST 
    0x345e: v345e(0x2) = CONST 
    0x3460: v3460(0x10000000000000000000000000000000000000000) = EXP v345e(0x2), v345c(0xa0)
    0x3461: v3461(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3460(0x10000000000000000000000000000000000000000), v345a(0x1)
    0x3463: v3463 = AND vab4, v3461(0xffffffffffffffffffffffffffffffffffffffff)
    0x3464: v3464 = ISZERO v3463
    0x3465: v3465 = ISZERO v3464
    0x3466: v3466(0x346e) = CONST 
    0x3469: JUMPI v3466(0x346e), v3465

    Begin block 0x346a
    prev=[0x3459], succ=[]
    =================================
    0x346a: v346a(0x0) = CONST 
    0x346d: REVERT v346a(0x0), v346a(0x0)

    Begin block 0x346e
    prev=[0x3459], succ=[0x658d1]
    =================================
    0x3470: v3470(0x1) = CONST 
    0x3472: v3472(0xa0) = CONST 
    0x3474: v3474(0x2) = CONST 
    0x3476: v3476(0x10000000000000000000000000000000000000000) = EXP v3474(0x2), v3472(0xa0)
    0x3477: v3477(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3476(0x10000000000000000000000000000000000000000), v3470(0x1)
    0x347a: v347a = AND v3477(0xffffffffffffffffffffffffffffffffffffffff), vaaf
    0x347b: v347b(0x0) = CONST 
    0x347f: MSTORE v347b(0x0), v347a
    0x3480: v3480(0x7) = CONST 
    0x3482: v3482(0x20) = CONST 
    0x3486: MSTORE v3482(0x20), v3480(0x7)
    0x3487: v3487(0x40) = CONST 
    0x348b: v348b = SHA3 v347b(0x0), v3487(0x40)
    0x348f: v348f = AND v3477(0xffffffffffffffffffffffffffffffffffffffff), vab4
    0x3491: MSTORE v347b(0x0), v348f
    0x3495: MSTORE v3482(0x20), v348b
    0x3496: v3496 = SHA3 v347b(0x0), v3487(0x40)
    0x3497: v3497 = SLOAD v3496
    0x3498: v3498(0xff) = CONST 
    0x349a: v349a = AND v3498(0xff), v3497
    0x349c: JUMP vaa0(0x658d1)

    Begin block 0x658d1
    prev=[0x346e], succ=[]
    =================================
    0x658d2: v658d2(0x40) = CONST 
    0x658d5: v658d5 = MLOAD v658d2(0x40)
    0x658d7: v658d7 = ISZERO v349a
    0x658d8: v658d8 = ISZERO v658d7
    0x658da: MSTORE v658d5, v658d8
    0x658db: v658db = MLOAD v658d2(0x40)
    0x658df: v658df = SUB v658d5, v658db
    0x658e0: v658e0(0x20) = CONST 
    0x658e2: v658e2 = ADD v658e0(0x20), v658df
    0x658e4: RETURN v658db, v658e2

}

function isMaintaining()() public {
    Begin block 0xab9
    prev=[], succ=[0xac1, 0xac5]
    =================================
    0xaba: vaba = CALLVALUE 
    0xabc: vabc = ISZERO vaba
    0xabd: vabd(0xac5) = CONST 
    0xac0: JUMPI vabd(0xac5), vabc

    Begin block 0xac1
    prev=[0xab9], succ=[]
    =================================
    0xac1: vac1(0x0) = CONST 
    0xac4: REVERT vac1(0x0), vac1(0x0)

    Begin block 0xac5
    prev=[0xab9], succ=[0x349d]
    =================================
    0xac7: vac7(0x65904) = CONST 
    0xaca: vaca(0x349d) = CONST 
    0xacd: JUMP vaca(0x349d)

    Begin block 0x349d
    prev=[0xac5], succ=[0x65904]
    =================================
    0x349e: v349e(0x3) = CONST 
    0x34a0: v34a0 = SLOAD v349e(0x3)
    0x34a1: v34a1(0xff) = CONST 
    0x34a3: v34a3 = AND v34a1(0xff), v34a0
    0x34a5: JUMP vac7(0x65904)

    Begin block 0x65904
    prev=[0x349d], succ=[]
    =================================
    0x65905: v65905(0x40) = CONST 
    0x65908: v65908 = MLOAD v65905(0x40)
    0x6590a: v6590a = ISZERO v34a3
    0x6590b: v6590b = ISZERO v6590a
    0x6590d: MSTORE v65908, v6590b
    0x6590e: v6590e = MLOAD v65905(0x40)
    0x65912: v65912 = SUB v65908, v6590e
    0x65913: v65913(0x20) = CONST 
    0x65915: v65915 = ADD v65913(0x20), v65912
    0x65917: RETURN v6590e, v65915

}

function ChangeOwner(address)() public {
    Begin block 0xace
    prev=[], succ=[0xad6, 0xada]
    =================================
    0xacf: vacf = CALLVALUE 
    0xad1: vad1 = ISZERO vacf
    0xad2: vad2(0xada) = CONST 
    0xad5: JUMPI vad2(0xada), vad1

    Begin block 0xad6
    prev=[0xace], succ=[]
    =================================
    0xad6: vad6(0x0) = CONST 
    0xad9: REVERT vad6(0x0), vad6(0x0)

    Begin block 0xada
    prev=[0xace], succ=[0x65937]
    =================================
    0xadc: vadc(0x65937) = CONST 
    0xadf: vadf(0x1) = CONST 
    0xae1: vae1(0xa0) = CONST 
    0xae3: vae3(0x2) = CONST 
    0xae5: vae5(0x10000000000000000000000000000000000000000) = EXP vae3(0x2), vae1(0xa0)
    0xae6: vae6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vae5(0x10000000000000000000000000000000000000000), vadf(0x1)
    0xae7: vae7(0x4) = CONST 
    0xae9: vae9 = CALLDATALOAD vae7(0x4)
    0xaea: vaea = AND vae9, vae6(0xffffffffffffffffffffffffffffffffffffffff)
    0xaeb: vaeb(0x34a6) = CONST 
    0xaee: CALLPRIVATE vaeb(0x34a6), vaea, vadc(0x65937)

    Begin block 0x65937
    prev=[0xada], succ=[]
    =================================
    0x65938: STOP 

}

function tradeContract()() public {
    Begin block 0xaef
    prev=[], succ=[0xaf7, 0xafb]
    =================================
    0xaf0: vaf0 = CALLVALUE 
    0xaf2: vaf2 = ISZERO vaf0
    0xaf3: vaf3(0xafb) = CONST 
    0xaf6: JUMPI vaf3(0xafb), vaf2

    Begin block 0xaf7
    prev=[0xaef], succ=[]
    =================================
    0xaf7: vaf7(0x0) = CONST 
    0xafa: REVERT vaf7(0x0), vaf7(0x0)

    Begin block 0xafb
    prev=[0xaef], succ=[0x34f9]
    =================================
    0xafd: vafd(0x65958) = CONST 
    0xb00: vb00(0x34f9) = CONST 
    0xb03: JUMP vb00(0x34f9)

    Begin block 0x34f9
    prev=[0xafb], succ=[0x65958]
    =================================
    0x34fa: v34fa(0x5) = CONST 
    0x34fc: v34fc = SLOAD v34fa(0x5)
    0x34fd: v34fd(0x1) = CONST 
    0x34ff: v34ff(0xa0) = CONST 
    0x3501: v3501(0x2) = CONST 
    0x3503: v3503(0x10000000000000000000000000000000000000000) = EXP v3501(0x2), v34ff(0xa0)
    0x3504: v3504(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3503(0x10000000000000000000000000000000000000000), v34fd(0x1)
    0x3505: v3505 = AND v3504(0xffffffffffffffffffffffffffffffffffffffff), v34fc
    0x3507: JUMP vafd(0x65958)

    Begin block 0x65958
    prev=[0x34f9], succ=[]
    =================================
    0x65959: v65959(0x40) = CONST 
    0x6595c: v6595c = MLOAD v65959(0x40)
    0x6595d: v6595d(0x1) = CONST 
    0x6595f: v6595f(0xa0) = CONST 
    0x65961: v65961(0x2) = CONST 
    0x65963: v65963(0x10000000000000000000000000000000000000000) = EXP v65961(0x2), v6595f(0xa0)
    0x65964: v65964(0xffffffffffffffffffffffffffffffffffffffff) = SUB v65963(0x10000000000000000000000000000000000000000), v6595d(0x1)
    0x65967: v65967 = AND v3505, v65964(0xffffffffffffffffffffffffffffffffffffffff)
    0x65969: MSTORE v6595c, v65967
    0x6596a: v6596a = MLOAD v65959(0x40)
    0x6596e: v6596e = SUB v6595c, v6596a
    0x6596f: v6596f(0x20) = CONST 
    0x65971: v65971 = ADD v6596f(0x20), v6596e
    0x65973: RETURN v6596a, v65971

}

function 0xdfe(vdfearg0) private {
    Begin block 0xdfe
    prev=[], succ=[0xe44, 0x65993]
    =================================
    0xdff: vdff(0x8) = CONST 
    0xe02: ve02 = SLOAD vdff(0x8)
    0xe03: ve03(0x40) = CONST 
    0xe06: ve06 = MLOAD ve03(0x40)
    0xe07: ve07(0x20) = CONST 
    0xe09: ve09(0x1f) = CONST 
    0xe0b: ve0b(0x2) = CONST 
    0xe0d: ve0d(0x0) = CONST 
    0xe0f: ve0f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT ve0d(0x0)
    0xe10: ve10(0x100) = CONST 
    0xe13: ve13(0x1) = CONST 
    0xe16: ve16 = AND ve02, ve13(0x1)
    0xe17: ve17 = ISZERO ve16
    0xe18: ve18 = MUL ve17, ve10(0x100)
    0xe19: ve19 = ADD ve18, ve0f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0xe1c: ve1c = AND ve02, ve19
    0xe20: ve20 = DIV ve1c, ve0b(0x2)
    0xe23: ve23 = ADD ve20, ve09(0x1f)
    0xe26: ve26 = DIV ve23, ve07(0x20)
    0xe28: ve28 = MUL ve07(0x20), ve26
    0xe2a: ve2a = ADD ve06, ve28
    0xe2c: ve2c = ADD ve07(0x20), ve2a
    0xe2f: MSTORE ve03(0x40), ve2c
    0xe32: MSTORE ve06, ve20
    0xe33: ve33(0x60) = CONST 
    0xe3b: ve3b = ADD ve06, ve07(0x20)
    0xe3f: ve3f = ISZERO ve20
    0xe40: ve40(0x65993) = CONST 
    0xe43: JUMPI ve40(0x65993), ve3f

    Begin block 0xe44
    prev=[0xdfe], succ=[0xe4c, 0xe5f0xdfe]
    =================================
    0xe45: ve45(0x1f) = CONST 
    0xe47: ve47 = LT ve45(0x1f), ve20
    0xe48: ve48(0xe5f) = CONST 
    0xe4b: JUMPI ve48(0xe5f), ve47

    Begin block 0xe4c
    prev=[0xe44], succ=[0x659bc]
    =================================
    0xe4c: ve4c(0x100) = CONST 
    0xe51: ve51 = SLOAD vdff(0x8)
    0xe52: ve52 = DIV ve51, ve4c(0x100)
    0xe53: ve53 = MUL ve52, ve4c(0x100)
    0xe55: MSTORE ve3b, ve53
    0xe57: ve57(0x20) = CONST 
    0xe59: ve59 = ADD ve57(0x20), ve3b
    0xe5b: ve5b(0x659bc) = CONST 
    0xe5e: JUMP ve5b(0x659bc)

    Begin block 0x659bc
    prev=[0xe4c], succ=[]
    =================================
    0x659c5: RETURNPRIVATE vdfearg0, ve06

    Begin block 0xe5f0xdfe
    prev=[0xe44], succ=[0xe6d0xdfe]
    =================================
    0xe610xdfe: vdfee61 = ADD ve3b, ve20
    0xe640xdfe: vdfee64(0x0) = CONST 
    0xe660xdfe: MSTORE vdfee64(0x0), vdff(0x8)
    0xe670xdfe: vdfee67(0x20) = CONST 
    0xe690xdfe: vdfee69(0x0) = CONST 
    0xe6b0xdfe: vdfee6b = SHA3 vdfee69(0x0), vdfee67(0x20)
    0xa91c0xdfe: vdfea91c(0xe6d) = CONST 
    0xa93c0xdfe: JUMP vdfea91c(0xe6d)

    Begin block 0xe6d0xdfe
    prev=[0xe6d0xdfe, 0xe5f0xdfe], succ=[0xe810xdfe, 0xe6d0xdfe]
    =================================
    0xe6d0xdfe_0x0: ve6ddfe_0 = PHI ve3b, vdfee79
    0xe6d0xdfe_0x1: ve6ddfe_1 = PHI vdfee6b, vdfee75
    0xe6f0xdfe: vdfee6f = SLOAD ve6ddfe_1
    0xe710xdfe: MSTORE ve6ddfe_0, vdfee6f
    0xe730xdfe: vdfee73(0x1) = CONST 
    0xe750xdfe: vdfee75 = ADD vdfee73(0x1), ve6ddfe_1
    0xe770xdfe: vdfee77(0x20) = CONST 
    0xe790xdfe: vdfee79 = ADD vdfee77(0x20), ve6ddfe_0
    0xe7c0xdfe: vdfee7c = GT vdfee61, vdfee79
    0xe7d0xdfe: vdfee7d(0xe6d) = CONST 
    0xe800xdfe: JUMPI vdfee7d(0xe6d), vdfee7c

    Begin block 0xe810xdfe
    prev=[0xe6d0xdfe], succ=[0xb5b340xdfe]
    =================================
    0xe830xdfe: vdfee83 = SUB vdfee79, vdfee61
    0xe840xdfe: vdfee84(0x1f) = CONST 
    0xe860xdfe: vdfee86 = AND vdfee84(0x1f), vdfee83
    0xe880xdfe: vdfee88 = ADD vdfee61, vdfee86
    0xb31c0xdfe: vdfeb31c(0xb5b34) = CONST 
    0xb33c0xdfe: JUMP vdfeb31c(0xb5b34)

    Begin block 0xb5b340xdfe
    prev=[0xe810xdfe], succ=[]
    =================================
    0xb5b3d0xdfe: RETURNPRIVATE vdfearg0, ve06

    Begin block 0x65993
    prev=[0xdfe], succ=[]
    =================================
    0x6599c: RETURNPRIVATE vdfearg0, ve06

}

function 0xe94(ve94arg0, ve94arg1) private {
    Begin block 0xe94
    prev=[], succ=[0xe9f]
    =================================
    0xe95: ve95(0x0) = CONST 
    0xe98: ve98(0xe9f) = CONST 
    0xe9b: ve9b(0x3ee1) = CONST 
    0xe9e: ve9e_0 = CALLPRIVATE ve9b(0x3ee1), ve98(0xe9f)

    Begin block 0xe9f
    prev=[0xe94], succ=[0xefb, 0xeff]
    =================================
    0xea0: vea0(0x3) = CONST 
    0xea2: vea2 = SLOAD vea0(0x3)
    0xea3: vea3(0x40) = CONST 
    0xea6: vea6 = MLOAD vea3(0x40)
    0xea7: vea7(0xe5) = CONST 
    0xea9: vea9(0x2) = CONST 
    0xeab: veab(0x2000000000000000000000000000000000000000000000000000000000) = EXP vea9(0x2), vea7(0xe5)
    0xeac: veac(0x390123) = CONST 
    0xeb0: veb0(0x720246000000000000000000000000000000000000000000000000000000000) = MUL veac(0x390123), veab(0x2000000000000000000000000000000000000000000000000000000000)
    0xeb2: MSTORE vea6, veb0(0x720246000000000000000000000000000000000000000000000000000000000)
    0xeb3: veb3(0xffffffffffffffff) = CONST 
    0xebd: vebd = AND ve94arg0, veb3(0xffffffffffffffff)
    0xebe: vebe(0x4) = CONST 
    0xec1: vec1 = ADD vea6, vebe(0x4)
    0xec2: MSTORE vec1, vebd
    0xec4: vec4 = MLOAD vea3(0x40)
    0xec5: vec5(0x100) = CONST 
    0xeca: veca = DIV vea2, vec5(0x100)
    0xecb: vecb(0x1) = CONST 
    0xecd: vecd(0xa0) = CONST 
    0xecf: vecf(0x2) = CONST 
    0xed1: ved1(0x10000000000000000000000000000000000000000) = EXP vecf(0x2), vecd(0xa0)
    0xed2: ved2(0xffffffffffffffffffffffffffffffffffffffff) = SUB ved1(0x10000000000000000000000000000000000000000), vecb(0x1)
    0xed3: ved3 = AND ved2(0xffffffffffffffffffffffffffffffffffffffff), veca
    0xed8: ved8(0x7202460) = CONST 
    0xede: vede(0x24) = CONST 
    0xee2: vee2 = ADD vea6, vede(0x24)
    0xee4: vee4(0xe0) = CONST 
    0xeec: veec = SUB vea6, vec4
    0xeed: veed = ADD veec, vede(0x24)
    0xeef: veef(0x0) = CONST 
    0xef3: vef3 = EXTCODESIZE ved3
    0xef4: vef4 = ISZERO vef3
    0xef6: vef6 = ISZERO vef4
    0xef7: vef7(0xeff) = CONST 
    0xefa: JUMPI vef7(0xeff), vef6

    Begin block 0xefb
    prev=[0xe9f], succ=[]
    =================================
    0xefb: vefb(0x0) = CONST 
    0xefe: REVERT vefb(0x0), vefb(0x0)

    Begin block 0xeff
    prev=[0xe9f], succ=[0xf0a, 0xf13]
    =================================
    0xf01: vf01 = GAS 
    0xf02: vf02 = CALL vf01, ved3, veef(0x0), vec4, veed, vec4, vee4(0xe0)
    0xf03: vf03 = ISZERO vf02
    0xf05: vf05 = ISZERO vf03
    0xf06: vf06(0xf13) = CONST 
    0xf09: JUMPI vf06(0xf13), vf05

    Begin block 0xf0a
    prev=[0xeff], succ=[]
    =================================
    0xf0a: vf0a = RETURNDATASIZE 
    0xf0b: vf0b(0x0) = CONST 
    0xf0e: RETURNDATACOPY vf0b(0x0), vf0b(0x0), vf0a
    0xf0f: vf0f = RETURNDATASIZE 
    0xf10: vf10(0x0) = CONST 
    0xf12: REVERT vf10(0x0), vf0f

    Begin block 0xf13
    prev=[0xeff], succ=[0xf25, 0xf29]
    =================================
    0xf18: vf18(0x40) = CONST 
    0xf1a: vf1a = MLOAD vf18(0x40)
    0xf1b: vf1b = RETURNDATASIZE 
    0xf1c: vf1c(0xe0) = CONST 
    0xf1f: vf1f = LT vf1b, vf1c(0xe0)
    0xf20: vf20 = ISZERO vf1f
    0xf21: vf21(0xf29) = CONST 
    0xf24: JUMPI vf21(0xf29), vf20

    Begin block 0xf25
    prev=[0xf13], succ=[]
    =================================
    0xf25: vf25(0x0) = CONST 
    0xf28: REVERT vf25(0x0), vf25(0x0)

    Begin block 0xf29
    prev=[0xf13], succ=[0xf99, 0xf9d]
    =================================
    0xf2c: vf2c = MLOAD vf1a
    0xf2d: vf2d(0x20) = CONST 
    0xf31: vf31 = ADD vf1a, vf2d(0x20)
    0xf32: vf32 = MLOAD vf31
    0xf33: vf33(0x40) = CONST 
    0xf37: vf37 = ADD vf1a, vf33(0x40)
    0xf38: vf38 = MLOAD vf37
    0xf39: vf39(0x60) = CONST 
    0xf3c: vf3c = ADD vf1a, vf39(0x60)
    0xf3d: vf3d = MLOAD vf3c
    0xf3e: vf3e(0x80) = CONST 
    0xf42: vf42 = ADD vf1a, vf3e(0x80)
    0xf43: vf43 = MLOAD vf42
    0xf44: vf44(0xa0) = CONST 
    0xf48: vf48 = ADD vf1a, vf44(0xa0)
    0xf49: vf49 = MLOAD vf48
    0xf4a: vf4a(0xc0) = CONST 
    0xf4e: vf4e = ADD vf4a(0xc0), vf1a
    0xf4f: vf4f = MLOAD vf4e
    0xf50: vf50(0xe0) = CONST 
    0xf53: vf53 = ADD ve9e_0, vf50(0xe0)
    0xf54: MSTORE vf53, vf4f
    0xf55: vf55(0xffffffff) = CONST 
    0xf5c: vf5c = AND vf55(0xffffffff), vf49
    0xf5f: vf5f = ADD ve9e_0, vf4a(0xc0)
    0xf63: MSTORE vf5f, vf5c
    0xf66: vf66 = AND vf55(0xffffffff), vf43
    0xf69: vf69 = ADD ve9e_0, vf44(0xa0)
    0xf6a: MSTORE vf69, vf66
    0xf6d: vf6d = AND vf55(0xffffffff), vf3d
    0xf70: vf70 = ADD ve9e_0, vf3e(0x80)
    0xf71: MSTORE vf70, vf6d
    0xf72: vf72(0x1) = CONST 
    0xf74: vf74(0xa0) = CONST 
    0xf76: vf76(0x2) = CONST 
    0xf78: vf78(0x10000000000000000000000000000000000000000) = EXP vf76(0x2), vf74(0xa0)
    0xf79: vf79(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf78(0x10000000000000000000000000000000000000000), vf72(0x1)
    0xf7a: vf7a = AND vf79(0xffffffffffffffffffffffffffffffffffffffff), vf38
    0xf7d: vf7d = ADD ve9e_0, vf33(0x40)
    0xf80: MSTORE vf7d, vf7a
    0xf82: vf82 = AND vf55(0xffffffff), vf32
    0xf85: vf85 = ADD ve9e_0, vf2d(0x20)
    0xf86: MSTORE vf85, vf82
    0xf87: vf87(0xffffffffffffffff) = CONST 
    0xf90: vf90 = AND vf87(0xffffffffffffffff), vf2c
    0xf92: MSTORE ve9e_0, vf90
    0xf93: vf93 = ISZERO vf7a
    0xf94: vf94 = ISZERO vf93
    0xf95: vf95(0xf9d) = CONST 
    0xf98: JUMPI vf95(0xf9d), vf94

    Begin block 0xf99
    prev=[0xf29], succ=[]
    =================================
    0xf99: vf99(0x0) = CONST 
    0xf9c: REVERT vf99(0x0), vf99(0x0)

    Begin block 0xf9d
    prev=[0xf29], succ=[0xb5b5d]
    =================================
    0xf9e: vf9e(0x0) = CONST 
    0xfa2: MSTORE vf9e(0x0), ve94arg0
    0xfa3: vfa3(0x6) = CONST 
    0xfa5: vfa5(0x20) = CONST 
    0xfa7: MSTORE vfa5(0x20), vfa3(0x6)
    0xfa8: vfa8(0x40) = CONST 
    0xfab: vfab = SHA3 vf9e(0x0), vfa8(0x40)
    0xfac: vfac = SLOAD vfab
    0xfad: vfad(0x1) = CONST 
    0xfaf: vfaf(0xa0) = CONST 
    0xfb1: vfb1(0x2) = CONST 
    0xfb3: vfb3(0x10000000000000000000000000000000000000000) = EXP vfb1(0x2), vfaf(0xa0)
    0xfb4: vfb4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfb3(0x10000000000000000000000000000000000000000), vfad(0x1)
    0xfb5: vfb5 = AND vfb4(0xffffffffffffffffffffffffffffffffffffffff), vfac
    0xbd1c: vbd1c(0xb5b5d) = CONST 
    0xbd3c: JUMP vbd1c(0xb5b5d)

    Begin block 0xb5b5d
    prev=[0xf9d], succ=[]
    =================================
    0xb5b63: RETURNPRIVATE ve94arg1, vfb5

}

