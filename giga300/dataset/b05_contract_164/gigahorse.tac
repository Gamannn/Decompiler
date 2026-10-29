// ---- Gigahorse recovered facts ----
// Contract: b05_contract_164
// Public functions (33):
//   aAmt()  [0xfc884712]
//   aCap()  [0xc465a3db]
//   aEBlock()  [0xa695cb7f]
//   aSBlock()  [0x15d8f7e4]
//   aTot()  [0x54aeebe4]
//   acceptOwnership()  [0x79ba5097]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   clearETH()  [0x616eb638]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   getAirdrop(address)  [0x69f5bdd]
//   name()  [0x6fdde03]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   sCap()  [0xaf5f65ee]
//   sChunk()  [0x9d5f9dfb]
//   sEBlock()  [0xced4138a]
//   sPrice()  [0x4a7781d9]
//   sSBlock()  [0x933fe660]
//   sTot()  [0x7d170283]
//   startAirdrop(uint256,uint256,uint256,uint256)  [0x76f25a84]
//   startSale(uint256,uint256,uint256,uint256,uint256)  [0x1dc4f9ea]
//   symbol()  [0x95d89b41]
//   tokenSale(address)  [0x6643ef9f]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   viewAirdrop()  [0xd69b197f]
//   viewSale()  [0x4d1d03d1]
// Storage (20 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
//   slot 0xf, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xf]
//   slot 0x10, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x10]
//   slot 0x11, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x11]
//   slot 0x12, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x12]
//   slot 0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8]
// Access-guarded functions (4):
//   acceptOwnership() guarded by stor0x1_0_19 [owner/access-guarded]
//   startAirdrop(uint256,uint256,uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   startSale(uint256,uint256,uint256,uint256,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x6d7bc]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x3d5bc: v3d5bc(0x6d7bc) = CONST 
    0x3d5dc: JUMPI v3d5bc(0x6d7bc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0x102]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x7d170283) = CONST 
    0x19: v19 = GT v14(0x7d170283), v12
    0x1a: v1a(0x102) = CONST 
    0x1d: JUMPI v1a(0x102), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x95]
    =================================
    0x1f: v1f(0xc465a3db) = CONST 
    0x24: v24 = GT v1f(0xc465a3db), v12
    0x25: v25(0x95) = CONST 
    0x28: JUMPI v25(0x95), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x64]
    =================================
    0x2a: v2a(0xd69b197f) = CONST 
    0x2f: v2f = GT v2a(0xd69b197f), v12
    0x30: v30(0x64) = CONST 
    0x33: JUMPI v30(0x64), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x637bc]
    =================================
    0x35: v35(0xd69b197f) = CONST 
    0x3a: v3a = EQ v35(0xd69b197f), v12
    0x3dfbc: v3dfbc(0x637bc) = CONST 
    0x3dfdc: JUMPI v3dfbc(0x637bc), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x641bc]
    =================================
    0x40: v40(0xdd62ed3e) = CONST 
    0x45: v45 = EQ v40(0xdd62ed3e), v12
    0x3e9bc: v3e9bc(0x641bc) = CONST 
    0x3e9dc: JUMPI v3e9bc(0x641bc), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x64bbc]
    =================================
    0x4b: v4b(0xf2fde38b) = CONST 
    0x50: v50 = EQ v4b(0xf2fde38b), v12
    0x3f3bc: v3f3bc(0x64bbc) = CONST 
    0x3f3dc: JUMPI v3f3bc(0x64bbc), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x655bc]
    =================================
    0x56: v56(0xfc884712) = CONST 
    0x5b: v5b = EQ v56(0xfc884712), v12
    0x3fdbc: v3fdbc(0x655bc) = CONST 
    0x3fddc: JUMPI v3fdbc(0x655bc), v5b

    Begin block 0x60
    prev=[0x55], succ=[0x19e41]
    =================================
    0x60: v60(0x19e41) = CONST 
    0x63: JUMP v60(0x19e41)

    Begin block 0x19e41
    prev=[0x60], succ=[]
    =================================
    0x19e42: STOP 

    Begin block 0x655bc
    prev=[0x55], succ=[]
    =================================
    0x655dc: v655dc(0x7a9) = CONST 
    0x655fc: CALLPRIVATE v655dc(0x7a9)

    Begin block 0x64bbc
    prev=[0x4a], succ=[]
    =================================
    0x64bdc: v64bdc(0x776) = CONST 
    0x64bfc: CALLPRIVATE v64bdc(0x776)

    Begin block 0x641bc
    prev=[0x3f], succ=[]
    =================================
    0x641dc: v641dc(0x73b) = CONST 
    0x641fc: CALLPRIVATE v641dc(0x73b)

    Begin block 0x637bc
    prev=[0x34], succ=[]
    =================================
    0x637dc: v637dc(0x6fb) = CONST 
    0x637fc: CALLPRIVATE v637dc(0x6fb)

    Begin block 0x64
    prev=[0x29], succ=[0x70, 0x60fbc]
    =================================
    0x66: v66(0xc465a3db) = CONST 
    0x6b: v6b = EQ v66(0xc465a3db), v12
    0x407bc: v407bc(0x60fbc) = CONST 
    0x407dc: JUMPI v407bc(0x60fbc), v6b

    Begin block 0x70
    prev=[0x64], succ=[0x7b, 0x619bc]
    =================================
    0x71: v71(0xcae9ca51) = CONST 
    0x76: v76 = EQ v71(0xcae9ca51), v12
    0x411bc: v411bc(0x619bc) = CONST 
    0x411dc: JUMPI v411bc(0x619bc), v76

    Begin block 0x7b
    prev=[0x70], succ=[0x86, 0x623bc]
    =================================
    0x7c: v7c(0xced4138a) = CONST 
    0x81: v81 = EQ v7c(0xced4138a), v12
    0x41bbc: v41bbc(0x623bc) = CONST 
    0x41bdc: JUMPI v41bbc(0x623bc), v81

    Begin block 0x86
    prev=[0x7b], succ=[0x91, 0x62dbc]
    =================================
    0x87: v87(0xd4ee1d90) = CONST 
    0x8c: v8c = EQ v87(0xd4ee1d90), v12
    0x425bc: v425bc(0x62dbc) = CONST 
    0x425dc: JUMPI v425bc(0x62dbc), v8c

    Begin block 0x91
    prev=[0x86], succ=[0x19e62]
    =================================
    0x91: v91(0x19e62) = CONST 
    0x94: JUMP v91(0x19e62)

    Begin block 0x19e62
    prev=[0x91], succ=[]
    =================================
    0x19e63: STOP 

    Begin block 0x62dbc
    prev=[0x86], succ=[]
    =================================
    0x62ddc: v62ddc(0x6e6) = CONST 
    0x62dfc: CALLPRIVATE v62ddc(0x6e6)

    Begin block 0x623bc
    prev=[0x7b], succ=[]
    =================================
    0x623dc: v623dc(0x6d1) = CONST 
    0x623fc: CALLPRIVATE v623dc(0x6d1)

    Begin block 0x619bc
    prev=[0x70], succ=[]
    =================================
    0x619dc: v619dc(0x609) = CONST 
    0x619fc: CALLPRIVATE v619dc(0x609)

    Begin block 0x60fbc
    prev=[0x64], succ=[]
    =================================
    0x60fdc: v60fdc(0x5f4) = CONST 
    0x60ffc: CALLPRIVATE v60fdc(0x5f4)

    Begin block 0x95
    prev=[0x1e], succ=[0xa1, 0xd1]
    =================================
    0x97: v97(0x9d5f9dfb) = CONST 
    0x9c: v9c = GT v97(0x9d5f9dfb), v12
    0x9d: v9d(0xd1) = CONST 
    0xa0: JUMPI v9d(0xd1), v9c

    Begin block 0xa1
    prev=[0x95], succ=[0xac, 0x5e7bc]
    =================================
    0xa2: va2(0x9d5f9dfb) = CONST 
    0xa7: va7 = EQ va2(0x9d5f9dfb), v12
    0x42fbc: v42fbc(0x5e7bc) = CONST 
    0x42fdc: JUMPI v42fbc(0x5e7bc), va7

    Begin block 0xac
    prev=[0xa1], succ=[0xb7, 0x5f1bc]
    =================================
    0xad: vad(0xa695cb7f) = CONST 
    0xb2: vb2 = EQ vad(0xa695cb7f), v12
    0x439bc: v439bc(0x5f1bc) = CONST 
    0x439dc: JUMPI v439bc(0x5f1bc), vb2

    Begin block 0xb7
    prev=[0xac], succ=[0xc2, 0x5fbbc]
    =================================
    0xb8: vb8(0xa9059cbb) = CONST 
    0xbd: vbd = EQ vb8(0xa9059cbb), v12
    0x443bc: v443bc(0x5fbbc) = CONST 
    0x443dc: JUMPI v443bc(0x5fbbc), vbd

    Begin block 0xc2
    prev=[0xb7], succ=[0xcd, 0x605bc]
    =================================
    0xc3: vc3(0xaf5f65ee) = CONST 
    0xc8: vc8 = EQ vc3(0xaf5f65ee), v12
    0x44dbc: v44dbc(0x605bc) = CONST 
    0x44ddc: JUMPI v44dbc(0x605bc), vc8

    Begin block 0xcd
    prev=[0xc2], succ=[0x19e83]
    =================================
    0xcd: vcd(0x19e83) = CONST 
    0xd0: JUMP vcd(0x19e83)

    Begin block 0x19e83
    prev=[0xcd], succ=[]
    =================================
    0x19e84: STOP 

    Begin block 0x605bc
    prev=[0xc2], succ=[]
    =================================
    0x605dc: v605dc(0x5df) = CONST 
    0x605fc: CALLPRIVATE v605dc(0x5df)

    Begin block 0x5fbbc
    prev=[0xb7], succ=[]
    =================================
    0x5fbdc: v5fbdc(0x5a6) = CONST 
    0x5fbfc: CALLPRIVATE v5fbdc(0x5a6)

    Begin block 0x5f1bc
    prev=[0xac], succ=[]
    =================================
    0x5f1dc: v5f1dc(0x591) = CONST 
    0x5f1fc: CALLPRIVATE v5f1dc(0x591)

    Begin block 0x5e7bc
    prev=[0xa1], succ=[]
    =================================
    0x5e7dc: v5e7dc(0x57c) = CONST 
    0x5e7fc: CALLPRIVATE v5e7dc(0x57c)

    Begin block 0xd1
    prev=[0x95], succ=[0xdd, 0x5bfbc]
    =================================
    0xd3: vd3(0x7d170283) = CONST 
    0xd8: vd8 = EQ vd3(0x7d170283), v12
    0x457bc: v457bc(0x5bfbc) = CONST 
    0x457dc: JUMPI v457bc(0x5bfbc), vd8

    Begin block 0xdd
    prev=[0xd1], succ=[0xe8, 0x5c9bc]
    =================================
    0xde: vde(0x8da5cb5b) = CONST 
    0xe3: ve3 = EQ vde(0x8da5cb5b), v12
    0x461bc: v461bc(0x5c9bc) = CONST 
    0x461dc: JUMPI v461bc(0x5c9bc), ve3

    Begin block 0xe8
    prev=[0xdd], succ=[0xf3, 0x5d3bc]
    =================================
    0xe9: ve9(0x933fe660) = CONST 
    0xee: vee = EQ ve9(0x933fe660), v12
    0x46bbc: v46bbc(0x5d3bc) = CONST 
    0x46bdc: JUMPI v46bbc(0x5d3bc), vee

    Begin block 0xf3
    prev=[0xe8], succ=[0xfe, 0x5ddbc]
    =================================
    0xf4: vf4(0x95d89b41) = CONST 
    0xf9: vf9 = EQ vf4(0x95d89b41), v12
    0x475bc: v475bc(0x5ddbc) = CONST 
    0x475dc: JUMPI v475bc(0x5ddbc), vf9

    Begin block 0xfe
    prev=[0xf3], succ=[0x19ea4]
    =================================
    0xfe: vfe(0x19ea4) = CONST 
    0x101: JUMP vfe(0x19ea4)

    Begin block 0x19ea4
    prev=[0xfe], succ=[]
    =================================
    0x19ea5: STOP 

    Begin block 0x5ddbc
    prev=[0xf3], succ=[]
    =================================
    0x5dddc: v5dddc(0x567) = CONST 
    0x5ddfc: CALLPRIVATE v5dddc(0x567)

    Begin block 0x5d3bc
    prev=[0xe8], succ=[]
    =================================
    0x5d3dc: v5d3dc(0x552) = CONST 
    0x5d3fc: CALLPRIVATE v5d3dc(0x552)

    Begin block 0x5c9bc
    prev=[0xdd], succ=[]
    =================================
    0x5c9dc: v5c9dc(0x521) = CONST 
    0x5c9fc: CALLPRIVATE v5c9dc(0x521)

    Begin block 0x5bfbc
    prev=[0xd1], succ=[]
    =================================
    0x5bfdc: v5bfdc(0x50c) = CONST 
    0x5bffc: CALLPRIVATE v5bfdc(0x50c)

    Begin block 0x102
    prev=[0xd], succ=[0x10e, 0x17a]
    =================================
    0x104: v104(0x4a7781d9) = CONST 
    0x109: v109 = GT v104(0x4a7781d9), v12
    0x10a: v10a(0x17a) = CONST 
    0x10d: JUMPI v10a(0x17a), v109

    Begin block 0x10e
    prev=[0x102], succ=[0x119, 0x149]
    =================================
    0x10f: v10f(0x6643ef9f) = CONST 
    0x114: v114 = GT v10f(0x6643ef9f), v12
    0x115: v115(0x149) = CONST 
    0x118: JUMPI v115(0x149), v114

    Begin block 0x119
    prev=[0x10e], succ=[0x124, 0x597bc]
    =================================
    0x11a: v11a(0x6643ef9f) = CONST 
    0x11f: v11f = EQ v11a(0x6643ef9f), v12
    0x47fbc: v47fbc(0x597bc) = CONST 
    0x47fdc: JUMPI v47fbc(0x597bc), v11f

    Begin block 0x124
    prev=[0x119], succ=[0x12f, 0x5a1bc]
    =================================
    0x125: v125(0x70a08231) = CONST 
    0x12a: v12a = EQ v125(0x70a08231), v12
    0x489bc: v489bc(0x5a1bc) = CONST 
    0x489dc: JUMPI v489bc(0x5a1bc), v12a

    Begin block 0x12f
    prev=[0x124], succ=[0x13a, 0x5abbc]
    =================================
    0x130: v130(0x76f25a84) = CONST 
    0x135: v135 = EQ v130(0x76f25a84), v12
    0x493bc: v493bc(0x5abbc) = CONST 
    0x493dc: JUMPI v493bc(0x5abbc), v135

    Begin block 0x13a
    prev=[0x12f], succ=[0x145, 0x5b5bc]
    =================================
    0x13b: v13b(0x79ba5097) = CONST 
    0x140: v140 = EQ v13b(0x79ba5097), v12
    0x49dbc: v49dbc(0x5b5bc) = CONST 
    0x49ddc: JUMPI v49dbc(0x5b5bc), v140

    Begin block 0x145
    prev=[0x13a], succ=[0x19ec5]
    =================================
    0x145: v145(0x19ec5) = CONST 
    0x148: JUMP v145(0x19ec5)

    Begin block 0x19ec5
    prev=[0x145], succ=[]
    =================================
    0x19ec6: STOP 

    Begin block 0x5b5bc
    prev=[0x13a], succ=[]
    =================================
    0x5b5dc: v5b5dc(0x4f7) = CONST 
    0x5b5fc: CALLPRIVATE v5b5dc(0x4f7)

    Begin block 0x5abbc
    prev=[0x12f], succ=[]
    =================================
    0x5abdc: v5abdc(0x4bb) = CONST 
    0x5abfc: CALLPRIVATE v5abdc(0x4bb)

    Begin block 0x5a1bc
    prev=[0x124], succ=[]
    =================================
    0x5a1dc: v5a1dc(0x488) = CONST 
    0x5a1fc: CALLPRIVATE v5a1dc(0x488)

    Begin block 0x597bc
    prev=[0x119], succ=[]
    =================================
    0x597dc: v597dc(0x462) = CONST 
    0x597fc: CALLPRIVATE v597dc(0x462)

    Begin block 0x149
    prev=[0x10e], succ=[0x155, 0x56fbc]
    =================================
    0x14b: v14b(0x4a7781d9) = CONST 
    0x150: v150 = EQ v14b(0x4a7781d9), v12
    0x4a7bc: v4a7bc(0x56fbc) = CONST 
    0x4a7dc: JUMPI v4a7bc(0x56fbc), v150

    Begin block 0x155
    prev=[0x149], succ=[0x160, 0x579bc]
    =================================
    0x156: v156(0x4d1d03d1) = CONST 
    0x15b: v15b = EQ v156(0x4d1d03d1), v12
    0x4b1bc: v4b1bc(0x579bc) = CONST 
    0x4b1dc: JUMPI v4b1bc(0x579bc), v15b

    Begin block 0x160
    prev=[0x155], succ=[0x16b, 0x583bc]
    =================================
    0x161: v161(0x54aeebe4) = CONST 
    0x166: v166 = EQ v161(0x54aeebe4), v12
    0x4bbbc: v4bbbc(0x583bc) = CONST 
    0x4bbdc: JUMPI v4bbbc(0x583bc), v166

    Begin block 0x16b
    prev=[0x160], succ=[0x176, 0x58dbc]
    =================================
    0x16c: v16c(0x616eb638) = CONST 
    0x171: v171 = EQ v16c(0x616eb638), v12
    0x4c5bc: v4c5bc(0x58dbc) = CONST 
    0x4c5dc: JUMPI v4c5bc(0x58dbc), v171

    Begin block 0x176
    prev=[0x16b], succ=[0x19ee6]
    =================================
    0x176: v176(0x19ee6) = CONST 
    0x179: JUMP v176(0x19ee6)

    Begin block 0x19ee6
    prev=[0x176], succ=[]
    =================================
    0x19ee7: STOP 

    Begin block 0x58dbc
    prev=[0x16b], succ=[]
    =================================
    0x58ddc: v58ddc(0x44d) = CONST 
    0x58dfc: CALLPRIVATE v58ddc(0x44d)

    Begin block 0x583bc
    prev=[0x160], succ=[]
    =================================
    0x583dc: v583dc(0x438) = CONST 
    0x583fc: CALLPRIVATE v583dc(0x438)

    Begin block 0x579bc
    prev=[0x155], succ=[]
    =================================
    0x579dc: v579dc(0x3f0) = CONST 
    0x579fc: CALLPRIVATE v579dc(0x3f0)

    Begin block 0x56fbc
    prev=[0x149], succ=[]
    =================================
    0x56fdc: v56fdc(0x3db) = CONST 
    0x56ffc: CALLPRIVATE v56fdc(0x3db)

    Begin block 0x17a
    prev=[0x102], succ=[0x186, 0x1b6]
    =================================
    0x17c: v17c(0x18160ddd) = CONST 
    0x181: v181 = GT v17c(0x18160ddd), v12
    0x182: v182(0x1b6) = CONST 
    0x185: JUMPI v182(0x1b6), v181

    Begin block 0x186
    prev=[0x17a], succ=[0x191, 0x547bc]
    =================================
    0x187: v187(0x18160ddd) = CONST 
    0x18c: v18c = EQ v187(0x18160ddd), v12
    0x4cfbc: v4cfbc(0x547bc) = CONST 
    0x4cfdc: JUMPI v4cfbc(0x547bc), v18c

    Begin block 0x191
    prev=[0x186], succ=[0x19c, 0x551bc]
    =================================
    0x192: v192(0x1dc4f9ea) = CONST 
    0x197: v197 = EQ v192(0x1dc4f9ea), v12
    0x4d9bc: v4d9bc(0x551bc) = CONST 
    0x4d9dc: JUMPI v4d9bc(0x551bc), v197

    Begin block 0x19c
    prev=[0x191], succ=[0x1a7, 0x55bbc]
    =================================
    0x19d: v19d(0x23b872dd) = CONST 
    0x1a2: v1a2 = EQ v19d(0x23b872dd), v12
    0x4e3bc: v4e3bc(0x55bbc) = CONST 
    0x4e3dc: JUMPI v4e3bc(0x55bbc), v1a2

    Begin block 0x1a7
    prev=[0x19c], succ=[0x1b2, 0x565bc]
    =================================
    0x1a8: v1a8(0x313ce567) = CONST 
    0x1ad: v1ad = EQ v1a8(0x313ce567), v12
    0x4edbc: v4edbc(0x565bc) = CONST 
    0x4eddc: JUMPI v4edbc(0x565bc), v1ad

    Begin block 0x1b2
    prev=[0x1a7], succ=[0x19f07]
    =================================
    0x1b2: v1b2(0x19f07) = CONST 
    0x1b5: JUMP v1b2(0x19f07)

    Begin block 0x19f07
    prev=[0x1b2], succ=[]
    =================================
    0x19f08: STOP 

    Begin block 0x565bc
    prev=[0x1a7], succ=[]
    =================================
    0x565dc: v565dc(0x3b0) = CONST 
    0x565fc: CALLPRIVATE v565dc(0x3b0)

    Begin block 0x55bbc
    prev=[0x19c], succ=[]
    =================================
    0x55bdc: v55bdc(0x36d) = CONST 
    0x55bfc: CALLPRIVATE v55bdc(0x36d)

    Begin block 0x551bc
    prev=[0x191], succ=[]
    =================================
    0x551dc: v551dc(0x32b) = CONST 
    0x551fc: CALLPRIVATE v551dc(0x32b)

    Begin block 0x547bc
    prev=[0x186], succ=[]
    =================================
    0x547dc: v547dc(0x316) = CONST 
    0x547fc: CALLPRIVATE v547dc(0x316)

    Begin block 0x1b6
    prev=[0x17a], succ=[0x1c2, 0x51fbc]
    =================================
    0x1b8: v1b8(0x69f5bdd) = CONST 
    0x1bd: v1bd = EQ v1b8(0x69f5bdd), v12
    0x4f7bc: v4f7bc(0x51fbc) = CONST 
    0x4f7dc: JUMPI v4f7bc(0x51fbc), v1bd

    Begin block 0x1c2
    prev=[0x1b6], succ=[0x1cd, 0x529bc]
    =================================
    0x1c3: v1c3(0x6fdde03) = CONST 
    0x1c8: v1c8 = EQ v1c3(0x6fdde03), v12
    0x501bc: v501bc(0x529bc) = CONST 
    0x501dc: JUMPI v501bc(0x529bc), v1c8

    Begin block 0x1cd
    prev=[0x1c2], succ=[0x1d8, 0x533bc]
    =================================
    0x1ce: v1ce(0x95ea7b3) = CONST 
    0x1d3: v1d3 = EQ v1ce(0x95ea7b3), v12
    0x50bbc: v50bbc(0x533bc) = CONST 
    0x50bdc: JUMPI v50bbc(0x533bc), v1d3

    Begin block 0x1d8
    prev=[0x1cd], succ=[0x1e3, 0x53dbc]
    =================================
    0x1d9: v1d9(0x15d8f7e4) = CONST 
    0x1de: v1de = EQ v1d9(0x15d8f7e4), v12
    0x515bc: v515bc(0x53dbc) = CONST 
    0x515dc: JUMPI v515bc(0x53dbc), v1de

    Begin block 0x1e3
    prev=[0x1d8], succ=[]
    =================================
    0x1e4: STOP 

    Begin block 0x53dbc
    prev=[0x1d8], succ=[]
    =================================
    0x53ddc: v53ddc(0x2ef) = CONST 
    0x53dfc: CALLPRIVATE v53ddc(0x2ef)

    Begin block 0x533bc
    prev=[0x1cd], succ=[]
    =================================
    0x533dc: v533dc(0x2b6) = CONST 
    0x533fc: CALLPRIVATE v533dc(0x2b6)

    Begin block 0x529bc
    prev=[0x1c2], succ=[]
    =================================
    0x529dc: v529dc(0x22c) = CONST 
    0x529fc: CALLPRIVATE v529dc(0x22c)

    Begin block 0x51fbc
    prev=[0x1b6], succ=[]
    =================================
    0x51fdc: v51fdc(0x1e5) = CONST 
    0x51ffc: CALLPRIVATE v51fdc(0x1e5)

    Begin block 0x6d7bc
    prev=[0x0], succ=[]
    =================================
    0x6d7dc: v6d7dc(0x19e20) = CONST 
    0x6d7fc: CALLPRIVATE v6d7dc(0x19e20)

}

function 0x11e7(v11e7arg0, v11e7arg1, v11e7arg2) private {
    Begin block 0x11e7
    prev=[], succ=[0x11f60x11e7, 0x11f20x11e7]
    =================================
    0x11e8: v11e8(0x0) = CONST 
    0x11ec: v11ec = GT v11e7arg0, v11e7arg1
    0x11ed: v11ed = ISZERO v11ec
    0x11ee: v11ee(0x11f6) = CONST 
    0x11f1: JUMPI v11ee(0x11f6), v11ed

    Begin block 0x11f60x11e7
    prev=[0x11e7], succ=[]
    =================================
    0x11f90x11e7: v11e711f9 = SUB v11e7arg1, v11e7arg0
    0x11fb0x11e7: RETURNPRIVATE v11e7arg2, v11e711f9

    Begin block 0x11f20x11e7
    prev=[0x11e7], succ=[]
    =================================
    0x11f20x11e7: v11e711f2(0x0) = CONST 
    0x11f50x11e7: REVERT v11e711f2(0x0), v11e711f2(0x0)

}

function 0x11fc(v11fcarg0, v11fcarg1, v11fcarg2) private {
    Begin block 0x11fc
    prev=[], succ=[0x1208, 0x1ea7d]
    =================================
    0x11ff: v11ff = ADD v11fcarg0, v11fcarg1
    0x1202: v1202 = LT v11ff, v11fcarg1
    0x1203: v1203 = ISZERO v1202
    0x1204: v1204(0x1ea7d) = CONST 
    0x1207: JUMPI v1204(0x1ea7d), v1203

    Begin block 0x1208
    prev=[0x11fc], succ=[]
    =================================
    0x1208: v1208(0x0) = CONST 
    0x120b: REVERT v1208(0x0), v1208(0x0)

    Begin block 0x1ea7d
    prev=[0x11fc], succ=[]
    =================================
    0x1ea82: RETURNPRIVATE v11fcarg2, v11ff

}

function fallback()() public {
    Begin block 0x19e20
    prev=[], succ=[]
    =================================
    0x19e21: STOP 

}

function getAirdrop(address)() public {
    Begin block 0x1e5
    prev=[], succ=[0x1ed, 0x1f1]
    =================================
    0x1e6: v1e6 = CALLVALUE 
    0x1e8: v1e8 = ISZERO v1e6
    0x1e9: v1e9(0x1f1) = CONST 
    0x1ec: JUMPI v1e9(0x1f1), v1e8

    Begin block 0x1ed
    prev=[0x1e5], succ=[]
    =================================
    0x1ed: v1ed(0x0) = CONST 
    0x1f0: REVERT v1ed(0x0), v1ed(0x0)

    Begin block 0x1f1
    prev=[0x1e5], succ=[0x204, 0x208]
    =================================
    0x1f3: v1f3(0x19f28) = CONST 
    0x1f6: v1f6(0x4) = CONST 
    0x1f9: v1f9 = CALLDATASIZE 
    0x1fa: v1fa = SUB v1f9, v1f6(0x4)
    0x1fb: v1fb(0x20) = CONST 
    0x1fe: v1fe = LT v1fa, v1fb(0x20)
    0x1ff: v1ff = ISZERO v1fe
    0x200: v200(0x208) = CONST 
    0x203: JUMPI v200(0x208), v1ff

    Begin block 0x204
    prev=[0x1f1], succ=[]
    =================================
    0x204: v204(0x0) = CONST 
    0x207: REVERT v204(0x0), v204(0x0)

    Begin block 0x208
    prev=[0x1f1], succ=[0x7be]
    =================================
    0x20a: v20a = CALLDATALOAD v1f6(0x4)
    0x20b: v20b(0x1) = CONST 
    0x20d: v20d(0x1) = CONST 
    0x20f: v20f(0xa0) = CONST 
    0x211: v211(0x10000000000000000000000000000000000000000) = SHL v20f(0xa0), v20d(0x1)
    0x212: v212(0xffffffffffffffffffffffffffffffffffffffff) = SUB v211(0x10000000000000000000000000000000000000000), v20b(0x1)
    0x213: v213 = AND v212(0xffffffffffffffffffffffffffffffffffffffff), v20a
    0x214: v214(0x7be) = CONST 
    0x217: JUMP v214(0x7be)

    Begin block 0x7be
    prev=[0x208], succ=[0x7cd, 0x7d4]
    =================================
    0x7bf: v7bf(0x0) = CONST 
    0x7c1: v7c1 = NUMBER 
    0x7c2: v7c2(0x8) = CONST 
    0x7c4: v7c4 = SLOAD v7c2(0x8)
    0x7c5: v7c5 = GT v7c4, v7c1
    0x7c6: v7c6 = ISZERO v7c5
    0x7c8: v7c8 = ISZERO v7c6
    0x7c9: v7c9(0x7d4) = CONST 
    0x7cc: JUMPI v7c9(0x7d4), v7c8

    Begin block 0x7cd
    prev=[0x7be], succ=[0x7d4]
    =================================
    0x7ce: v7ce(0x9) = CONST 
    0x7d0: v7d0 = SLOAD v7ce(0x9)
    0x7d1: v7d1 = NUMBER 
    0x7d2: v7d2 = GT v7d1, v7d0
    0x7d3: v7d3 = ISZERO v7d2
    0x38e0: v38e0(0x7d4) = CONST 
    0x3900: JUMP v38e0(0x7d4)

    Begin block 0x7d4
    prev=[0x7be, 0x7cd], succ=[0x7d9, 0x7dd]
    =================================
    0x7d4_0x0: v7d4_0 = PHI v7c6, v7d3
    0x7d5: v7d5(0x7dd) = CONST 
    0x7d8: JUMPI v7d5(0x7dd), v7d4_0

    Begin block 0x7d9
    prev=[0x7d4], succ=[]
    =================================
    0x7d9: v7d9(0x0) = CONST 
    0x7dc: REVERT v7d9(0x0), v7d9(0x0)

    Begin block 0x7dd
    prev=[0x7d4], succ=[0x7ea, 0x7ef]
    =================================
    0x7de: v7de(0xa) = CONST 
    0x7e0: v7e0 = SLOAD v7de(0xa)
    0x7e1: v7e1(0xb) = CONST 
    0x7e3: v7e3 = SLOAD v7e1(0xb)
    0x7e4: v7e4 = LT v7e3, v7e0
    0x7e6: v7e6(0x7ef) = CONST 
    0x7e9: JUMPI v7e6(0x7ef), v7e4

    Begin block 0x7ea
    prev=[0x7dd], succ=[0x7ef]
    =================================
    0x7eb: v7eb(0xa) = CONST 
    0x7ed: v7ed = SLOAD v7eb(0xa)
    0x7ee: v7ee = ISZERO v7ed
    0x42e0: v42e0(0x7ef) = CONST 
    0x4300: JUMP v42e0(0x7ef)

    Begin block 0x7ef
    prev=[0x7dd, 0x7ea], succ=[0x7f4, 0x7f8]
    =================================
    0x7ef_0x0: v7ef_0 = PHI v7e4, v7ee
    0x7f0: v7f0(0x7f8) = CONST 
    0x7f3: JUMPI v7f0(0x7f8), v7ef_0

    Begin block 0x7f4
    prev=[0x7ef], succ=[]
    =================================
    0x7f4: v7f4(0x0) = CONST 
    0x7f7: REVERT v7f4(0x0), v7f4(0x0)

    Begin block 0x7f8
    prev=[0x7ef], succ=[0x815, 0x821]
    =================================
    0x7f9: v7f9(0xb) = CONST 
    0x7fc: v7fc = SLOAD v7f9(0xb)
    0x7fd: v7fd(0x1) = CONST 
    0x7ff: v7ff = ADD v7fd(0x1), v7fc
    0x801: SSTORE v7f9(0xb), v7ff
    0x802: v802 = CALLER 
    0x803: v803(0x1) = CONST 
    0x805: v805(0x1) = CONST 
    0x807: v807(0xa0) = CONST 
    0x809: v809(0x10000000000000000000000000000000000000000) = SHL v807(0xa0), v805(0x1)
    0x80a: v80a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v809(0x10000000000000000000000000000000000000000), v803(0x1)
    0x80c: v80c = AND v213, v80a(0xffffffffffffffffffffffffffffffffffffffff)
    0x80d: v80d = EQ v80c, v802
    0x80f: v80f = ISZERO v80d
    0x811: v811(0x821) = CONST 
    0x814: JUMPI v811(0x821), v80d

    Begin block 0x815
    prev=[0x7f8], succ=[0x81e]
    =================================
    0x816: v816(0x81e) = CONST 
    0x81a: v81a(0xe1b) = CONST 
    0x81d: v81d_0 = CALLPRIVATE v81a(0xe1b), v213, v816(0x81e)

    Begin block 0x81e
    prev=[0x815], succ=[0x821]
    =================================
    0x81f: v81f = ISZERO v81d_0
    0x820: v820 = ISZERO v81f
    0x4ce0: v4ce0(0x821) = CONST 
    0x4d00: JUMP v4ce0(0x821)

    Begin block 0x821
    prev=[0x7f8, 0x81e], succ=[0x828, 0x835]
    =================================
    0x821_0x0: v821_0 = PHI v80f, v820
    0x823: v823 = ISZERO v821_0
    0x824: v824(0x835) = CONST 
    0x827: JUMPI v824(0x835), v823

    Begin block 0x828
    prev=[0x821], succ=[0x835]
    =================================
    0x829: v829(0x1) = CONST 
    0x82b: v82b(0x1) = CONST 
    0x82d: v82d(0xa0) = CONST 
    0x82f: v82f(0x10000000000000000000000000000000000000000) = SHL v82d(0xa0), v82b(0x1)
    0x830: v830(0xffffffffffffffffffffffffffffffffffffffff) = SUB v82f(0x10000000000000000000000000000000000000000), v829(0x1)
    0x832: v832 = AND v213, v830(0xffffffffffffffffffffffffffffffffffffffff)
    0x833: v833 = ISZERO v832
    0x834: v834 = ISZERO v833
    0x56e0: v56e0(0x835) = CONST 
    0x5700: JUMP v56e0(0x835)

    Begin block 0x835
    prev=[0x821, 0x828], succ=[0x83b, 0x8e4]
    =================================
    0x835_0x0: v835_0 = PHI v80f, v820, v834
    0x836: v836 = ISZERO v835_0
    0x837: v837(0x8e4) = CONST 
    0x83a: JUMPI v837(0x8e4), v836

    Begin block 0x83b
    prev=[0x835], succ=[0x848, 0x8490x1e5]
    =================================
    0x83b: v83b(0x867) = CONST 
    0x83e: v83e(0x4) = CONST 
    0x840: v840(0xc) = CONST 
    0x842: v842 = SLOAD v840(0xc)
    0x844: v844(0x849) = CONST 
    0x847: JUMPI v844(0x849), v83e(0x4)

    Begin block 0x848
    prev=[0x83b], succ=[]
    =================================
    0x848: THROW 

    Begin block 0x8490x1e5
    prev=[0x83b], succ=[0x11e70x1e5]
    =================================
    0x84a0x1e5: v1e584a = ADDRESS 
    0x84b0x1e5: v1e584b(0x0) = CONST 
    0x84f0x1e5: MSTORE v1e584b(0x0), v1e584a
    0x8500x1e5: v1e5850(0x6) = CONST 
    0x8520x1e5: v1e5852(0x20) = CONST 
    0x8540x1e5: MSTORE v1e5852(0x20), v1e5850(0x6)
    0x8550x1e5: v1e5855(0x40) = CONST 
    0x8580x1e5: v1e5858 = SHA3 v1e584b(0x0), v1e5855(0x40)
    0x8590x1e5: v1e5859 = SLOAD v1e5858
    0x85c0x1e5: v1e585c = DIV v842, v83e(0x4)
    0x85d0x1e5: v1e585d(0xffffffff) = CONST 
    0x8620x1e5: v1e5862(0x11e7) = CONST 
    0x8650x1e5: v1e5865(0x11e7) = AND v1e5862(0x11e7), v1e585d(0xffffffff)
    0x8660x1e5: JUMP v1e5865(0x11e7)

    Begin block 0x11e70x1e5
    prev=[0x8490x1e5], succ=[0x11f60x1e5, 0x11f20x1e5]
    =================================
    0x11e80x1e5: v1e511e8(0x0) = CONST 
    0x11ec0x1e5: v1e511ec = GT v1e585c, v1e5859
    0x11ed0x1e5: v1e511ed = ISZERO v1e511ec
    0x11ee0x1e5: v1e511ee(0x11f6) = CONST 
    0x11f10x1e5: JUMPI v1e511ee(0x11f6), v1e511ed

    Begin block 0x11f60x1e5
    prev=[0x11e70x1e5], succ=[0x867]
    =================================
    0x11f90x1e5: v1e511f9 = SUB v1e5859, v1e585c
    0x11fb0x1e5: JUMP v83b(0x867)

    Begin block 0x867
    prev=[0x11f60x1e5], succ=[0x89b]
    =================================
    0x868: v868 = ADDRESS 
    0x869: v869(0x0) = CONST 
    0x86d: MSTORE v869(0x0), v868
    0x86e: v86e(0x6) = CONST 
    0x870: v870(0x20) = CONST 
    0x872: MSTORE v870(0x20), v86e(0x6)
    0x873: v873(0x40) = CONST 
    0x877: v877 = SHA3 v869(0x0), v873(0x40)
    0x87b: SSTORE v877, v1e511f9
    0x87c: v87c(0xc) = CONST 
    0x87e: v87e = SLOAD v87c(0xc)
    0x87f: v87f(0x1) = CONST 
    0x881: v881(0x1) = CONST 
    0x883: v883(0xa0) = CONST 
    0x885: v885(0x10000000000000000000000000000000000000000) = SHL v883(0xa0), v881(0x1)
    0x886: v886(0xffffffffffffffffffffffffffffffffffffffff) = SUB v885(0x10000000000000000000000000000000000000000), v87f(0x1)
    0x888: v888 = AND v213, v886(0xffffffffffffffffffffffffffffffffffffffff)
    0x88a: MSTORE v869(0x0), v888
    0x88d: v88d = SHA3 v869(0x0), v873(0x40)
    0x88e: v88e = SLOAD v88d
    0x88f: v88f(0x89b) = CONST 
    0x893: v893(0x4) = CONST 
    0x896: v896 = DIV v87e, v893(0x4)
    0x897: v897(0x11fc) = CONST 
    0x89a: v89a_0 = CALLPRIVATE v897(0x11fc), v896, v88e, v88f(0x89b)

    Begin block 0x89b
    prev=[0x867], succ=[0x8e4]
    =================================
    0x89c: v89c(0x1) = CONST 
    0x89e: v89e(0x1) = CONST 
    0x8a0: v8a0(0xa0) = CONST 
    0x8a2: v8a2(0x10000000000000000000000000000000000000000) = SHL v8a0(0xa0), v89e(0x1)
    0x8a3: v8a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8a2(0x10000000000000000000000000000000000000000), v89c(0x1)
    0x8a5: v8a5 = AND v213, v8a3(0xffffffffffffffffffffffffffffffffffffffff)
    0x8a6: v8a6(0x0) = CONST 
    0x8aa: MSTORE v8a6(0x0), v8a5
    0x8ab: v8ab(0x6) = CONST 
    0x8ad: v8ad(0x20) = CONST 
    0x8af: MSTORE v8ad(0x20), v8ab(0x6)
    0x8b0: v8b0(0x40) = CONST 
    0x8b3: v8b3 = SHA3 v8a6(0x0), v8b0(0x40)
    0x8b7: SSTORE v8b3, v89a_0
    0x8b8: v8b8(0xc) = CONST 
    0x8ba: v8ba = SLOAD v8b8(0xc)
    0x8bb: v8bb = ADDRESS 
    0x8bd: v8bd(0x0) = CONST 
    0x8c0: v8c0 = MLOAD v8bd(0x0)
    0x8c1: v8c1(0x20) = CONST 
    0x8c3: v8c3(0x120d) = CONST 
    0x8cb: MSTORE v8bd(0x0), v8c0
    0x8cd: v8cd(0x4) = CONST 
    0x8d0: v8d0(0x40) = CONST 
    0x8d3: v8d3 = MLOAD v8d0(0x40)
    0x8d7: v8d7 = DIV v8ba, v8cd(0x4)
    0x8d9: MSTORE v8d3, v8d7
    0x8da: v8da = MLOAD v8d0(0x40)
    0x8de: v8de = SUB v8d3, v8da
    0x8df: v8df(0x20) = CONST 
    0x8e1: v8e1 = ADD v8df(0x20), v8de
    0x8e3: LOG3 v8da, v8e1, v669dc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v8bb, v8a5
    0x60e0: v60e0(0x8e4) = CONST 
    0x6100: JUMP v60e0(0x8e4)
    0x669dc: v669dc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x8e4
    prev=[0x835, 0x89b], succ=[0x906]
    =================================
    0x8e5: v8e5(0xc) = CONST 
    0x8e7: v8e7 = SLOAD v8e5(0xc)
    0x8e8: v8e8 = ADDRESS 
    0x8e9: v8e9(0x0) = CONST 
    0x8ed: MSTORE v8e9(0x0), v8e8
    0x8ee: v8ee(0x6) = CONST 
    0x8f0: v8f0(0x20) = CONST 
    0x8f2: MSTORE v8f0(0x20), v8ee(0x6)
    0x8f3: v8f3(0x40) = CONST 
    0x8f6: v8f6 = SHA3 v8e9(0x0), v8f3(0x40)
    0x8f7: v8f7 = SLOAD v8f6
    0x8f8: v8f8(0x906) = CONST 
    0x8fc: v8fc(0xffffffff) = CONST 
    0x901: v901(0x11e7) = CONST 
    0x904: v904(0x11e7) = AND v901(0x11e7), v8fc(0xffffffff)
    0x905: v905_0 = CALLPRIVATE v904(0x11e7), v8e7, v8f7, v8f8(0x906)

    Begin block 0x906
    prev=[0x8e4], succ=[0x933]
    =================================
    0x907: v907 = ADDRESS 
    0x908: v908(0x0) = CONST 
    0x90c: MSTORE v908(0x0), v907
    0x90d: v90d(0x6) = CONST 
    0x90f: v90f(0x20) = CONST 
    0x911: MSTORE v90f(0x20), v90d(0x6)
    0x912: v912(0x40) = CONST 
    0x916: v916 = SHA3 v908(0x0), v912(0x40)
    0x91a: SSTORE v916, v905_0
    0x91b: v91b(0xc) = CONST 
    0x91d: v91d = SLOAD v91b(0xc)
    0x91e: v91e = CALLER 
    0x920: MSTORE v908(0x0), v91e
    0x923: v923 = SHA3 v908(0x0), v912(0x40)
    0x924: v924 = SLOAD v923
    0x925: v925(0x933) = CONST 
    0x929: v929(0xffffffff) = CONST 
    0x92e: v92e(0x11fc) = CONST 
    0x931: v931(0x11fc) = AND v92e(0x11fc), v929(0xffffffff)
    0x932: v932_0 = CALLPRIVATE v931(0x11fc), v91d, v924, v925(0x933)

    Begin block 0x933
    prev=[0x906], succ=[0x19f28]
    =================================
    0x934: v934 = CALLER 
    0x935: v935(0x0) = CONST 
    0x939: MSTORE v935(0x0), v934
    0x93a: v93a(0x6) = CONST 
    0x93c: v93c(0x20) = CONST 
    0x940: MSTORE v93c(0x20), v93a(0x6)
    0x941: v941(0x40) = CONST 
    0x946: v946 = SHA3 v935(0x0), v941(0x40)
    0x94a: SSTORE v946, v932_0
    0x94b: v94b(0xc) = CONST 
    0x94d: v94d = SLOAD v94b(0xc)
    0x94f: v94f = MLOAD v941(0x40)
    0x952: MSTORE v94f, v94d
    0x954: v954 = MLOAD v941(0x40)
    0x957: v957 = ADDRESS 
    0x959: v959(0x0) = CONST 
    0x95c: v95c = MLOAD v959(0x0)
    0x95d: v95d(0x20) = CONST 
    0x95f: v95f(0x120d) = CONST 
    0x967: MSTORE v959(0x0), v95c
    0x96b: v96b = SUB v94f, v954
    0x96e: v96e = ADD v93c(0x20), v96b
    0x970: LOG3 v954, v96e, v67ddc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v957, v934
    0x972: v972(0x1) = CONST 
    0x977: JUMP v1f3(0x19f28)
    0x67ddc: v67ddc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x19f28
    prev=[0x933], succ=[]
    =================================
    0x19f29: v19f29(0x40) = CONST 
    0x19f2c: v19f2c = MLOAD v19f29(0x40)
    0x19f2e: v19f2e = ISZERO v972(0x1)
    0x19f2f: v19f2f = ISZERO v19f2e
    0x19f31: MSTORE v19f2c, v19f2f
    0x19f32: v19f32 = MLOAD v19f29(0x40)
    0x19f36: v19f36 = SUB v19f2c, v19f32
    0x19f37: v19f37(0x20) = CONST 
    0x19f39: v19f39 = ADD v19f37(0x20), v19f36
    0x19f3b: RETURN v19f32, v19f39

    Begin block 0x11f20x1e5
    prev=[0x11e70x1e5], succ=[]
    =================================
    0x11f20x1e5: v1e511f2(0x0) = CONST 
    0x11f50x1e5: REVERT v1e511f2(0x0), v1e511f2(0x0)

}

function name()() public {
    Begin block 0x22c
    prev=[], succ=[0x234, 0x238]
    =================================
    0x22d: v22d = CALLVALUE 
    0x22f: v22f = ISZERO v22d
    0x230: v230(0x238) = CONST 
    0x233: JUMPI v230(0x238), v22f

    Begin block 0x234
    prev=[0x22c], succ=[]
    =================================
    0x234: v234(0x0) = CONST 
    0x237: REVERT v234(0x0), v234(0x0)

    Begin block 0x238
    prev=[0x22c], succ=[0x19f5b]
    =================================
    0x23a: v23a(0x19f5b) = CONST 
    0x23d: v23d(0x978) = CONST 
    0x240: v240_0, v240_1 = CALLPRIVATE v23d(0x978), v23a(0x19f5b)

    Begin block 0x19f5b
    prev=[0x238], succ=[0x2630x22c]
    =================================
    0x19f5c: v19f5c(0x40) = CONST 
    0x19f5f: v19f5f = MLOAD v19f5c(0x40)
    0x19f60: v19f60(0x20) = CONST 
    0x19f64: MSTORE v19f5f, v19f60(0x20)
    0x19f66: v19f66 = MLOAD v240_0
    0x19f69: v19f69 = ADD v19f5f, v19f60(0x20)
    0x19f6a: MSTORE v19f69, v19f66
    0x19f6c: v19f6c = MLOAD v240_0
    0x19f73: v19f73 = ADD v19f5f, v19f5c(0x40)
    0x19f76: v19f76 = ADD v240_0, v19f60(0x20)
    0x19f7b: v19f7b(0x0) = CONST 
    0x1c1fa: v1c1fa(0x263) = CONST 
    0x1c21a: JUMP v1c1fa(0x263)

    Begin block 0x2630x22c
    prev=[0x26c0x22c, 0x19f5b], succ=[0x26c0x22c, 0x27b0x22c]
    =================================
    0x2630x22c_0x0: v26322c_0 = PHI v19f7b(0x0), v22c276
    0x2660x22c: v22c266 = LT v26322c_0, v19f6c
    0x2670x22c: v22c267 = ISZERO v22c266
    0x2680x22c: v22c268(0x27b) = CONST 
    0x26b0x22c: JUMPI v22c268(0x27b), v22c267

    Begin block 0x26c0x22c
    prev=[0x2630x22c], succ=[0x2630x22c]
    =================================
    0x26c0x22c_0x0: v26c22c_0 = PHI v19f7b(0x0), v22c276
    0x26e0x22c: v22c26e = ADD v26c22c_0, v19f76
    0x26f0x22c: v22c26f = MLOAD v22c26e
    0x2720x22c: v22c272 = ADD v26c22c_0, v19f73
    0x2730x22c: MSTORE v22c272, v22c26f
    0x2740x22c: v22c274(0x20) = CONST 
    0x2760x22c: v22c276 = ADD v22c274(0x20), v26c22c_0
    0x2770x22c: v22c277(0x263) = CONST 
    0x27a0x22c: JUMP v22c277(0x263)

    Begin block 0x27b0x22c
    prev=[0x2630x22c], succ=[0x28f0x22c, 0x2a80x22c]
    =================================
    0x2840x22c: v22c284 = ADD v19f6c, v19f73
    0x2860x22c: v22c286(0x1f) = CONST 
    0x2880x22c: v22c288 = AND v22c286(0x1f), v19f6c
    0x28a0x22c: v22c28a = ISZERO v22c288
    0x28b0x22c: v22c28b(0x2a8) = CONST 
    0x28e0x22c: JUMPI v22c28b(0x2a8), v22c28a

    Begin block 0x28f0x22c
    prev=[0x27b0x22c], succ=[0x2a80x22c]
    =================================
    0x2910x22c: v22c291 = SUB v22c284, v22c288
    0x2930x22c: v22c293 = MLOAD v22c291
    0x2940x22c: v22c294(0x1) = CONST 
    0x2970x22c: v22c297(0x20) = CONST 
    0x2990x22c: v22c299 = SUB v22c297(0x20), v22c288
    0x29a0x22c: v22c29a(0x100) = CONST 
    0x29d0x22c: v22c29d = EXP v22c29a(0x100), v22c299
    0x29e0x22c: v22c29e = SUB v22c29d, v22c294(0x1)
    0x29f0x22c: v22c29f = NOT v22c29e
    0x2a00x22c: v22c2a0 = AND v22c29f, v22c293
    0x2a20x22c: MSTORE v22c291, v22c2a0
    0x2a30x22c: v22c2a3(0x20) = CONST 
    0x2a50x22c: v22c2a5 = ADD v22c2a3(0x20), v22c291
    0x2ee00x22c: v22c2ee0(0x2a8) = CONST 
    0x2f000x22c: JUMP v22c2ee0(0x2a8)

    Begin block 0x2a80x22c
    prev=[0x27b0x22c, 0x28f0x22c], succ=[]
    =================================
    0x2a80x22c_0x1: v2a822c_1 = PHI v22c2a5, v22c284
    0x2ae0x22c: v22c2ae(0x40) = CONST 
    0x2b00x22c: v22c2b0 = MLOAD v22c2ae(0x40)
    0x2b30x22c: v22c2b3 = SUB v2a822c_1, v22c2b0
    0x2b50x22c: RETURN v22c2b0, v22c2b3

}

function approve(address,uint256)() public {
    Begin block 0x2b6
    prev=[], succ=[0x2be, 0x2c2]
    =================================
    0x2b7: v2b7 = CALLVALUE 
    0x2b9: v2b9 = ISZERO v2b7
    0x2ba: v2ba(0x2c2) = CONST 
    0x2bd: JUMPI v2ba(0x2c2), v2b9

    Begin block 0x2be
    prev=[0x2b6], succ=[]
    =================================
    0x2be: v2be(0x0) = CONST 
    0x2c1: REVERT v2be(0x0), v2be(0x0)

    Begin block 0x2c2
    prev=[0x2b6], succ=[0x2d5, 0x2d9]
    =================================
    0x2c4: v2c4(0x1c23a) = CONST 
    0x2c7: v2c7(0x4) = CONST 
    0x2ca: v2ca = CALLDATASIZE 
    0x2cb: v2cb = SUB v2ca, v2c7(0x4)
    0x2cc: v2cc(0x40) = CONST 
    0x2cf: v2cf = LT v2cb, v2cc(0x40)
    0x2d0: v2d0 = ISZERO v2cf
    0x2d1: v2d1(0x2d9) = CONST 
    0x2d4: JUMPI v2d1(0x2d9), v2d0

    Begin block 0x2d5
    prev=[0x2c2], succ=[]
    =================================
    0x2d5: v2d5(0x0) = CONST 
    0x2d8: REVERT v2d5(0x0), v2d5(0x0)

    Begin block 0x2d9
    prev=[0x2c2], succ=[0x1c23a]
    =================================
    0x2db: v2db(0x1) = CONST 
    0x2dd: v2dd(0x1) = CONST 
    0x2df: v2df(0xa0) = CONST 
    0x2e1: v2e1(0x10000000000000000000000000000000000000000) = SHL v2df(0xa0), v2dd(0x1)
    0x2e2: v2e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e1(0x10000000000000000000000000000000000000000), v2db(0x1)
    0x2e4: v2e4 = CALLDATALOAD v2c7(0x4)
    0x2e5: v2e5 = AND v2e4, v2e2(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e7: v2e7(0x20) = CONST 
    0x2e9: v2e9 = ADD v2e7(0x20), v2c7(0x4)
    0x2ea: v2ea = CALLDATALOAD v2e9
    0x2eb: v2eb(0xa06) = CONST 
    0x2ee: v2ee_0 = CALLPRIVATE v2eb(0xa06), v2ea, v2e5, v2c4(0x1c23a)

    Begin block 0x1c23a
    prev=[0x2d9], succ=[]
    =================================
    0x1c23b: v1c23b(0x40) = CONST 
    0x1c23e: v1c23e = MLOAD v1c23b(0x40)
    0x1c240: v1c240 = ISZERO v2ee_0
    0x1c241: v1c241 = ISZERO v1c240
    0x1c243: MSTORE v1c23e, v1c241
    0x1c244: v1c244 = MLOAD v1c23b(0x40)
    0x1c248: v1c248 = SUB v1c23e, v1c244
    0x1c249: v1c249(0x20) = CONST 
    0x1c24b: v1c24b = ADD v1c249(0x20), v1c248
    0x1c24d: RETURN v1c244, v1c24b

}

function aSBlock()() public {
    Begin block 0x2ef
    prev=[], succ=[0x2f7, 0x2fb]
    =================================
    0x2f0: v2f0 = CALLVALUE 
    0x2f2: v2f2 = ISZERO v2f0
    0x2f3: v2f3(0x2fb) = CONST 
    0x2f6: JUMPI v2f3(0x2fb), v2f2

    Begin block 0x2f7
    prev=[0x2ef], succ=[]
    =================================
    0x2f7: v2f7(0x0) = CONST 
    0x2fa: REVERT v2f7(0x0), v2f7(0x0)

    Begin block 0x2fb
    prev=[0x2ef], succ=[0xa6d]
    =================================
    0x2fd: v2fd(0x1c26d) = CONST 
    0x300: v300(0xa6d) = CONST 
    0x303: JUMP v300(0xa6d)

    Begin block 0xa6d
    prev=[0x2fb], succ=[0x1c26d]
    =================================
    0xa6e: va6e(0x8) = CONST 
    0xa70: va70 = SLOAD va6e(0x8)
    0xa72: JUMP v2fd(0x1c26d)

    Begin block 0x1c26d
    prev=[0xa6d], succ=[]
    =================================
    0x1c26e: v1c26e(0x40) = CONST 
    0x1c271: v1c271 = MLOAD v1c26e(0x40)
    0x1c274: MSTORE v1c271, va70
    0x1c275: v1c275 = MLOAD v1c26e(0x40)
    0x1c279: v1c279 = SUB v1c271, v1c275
    0x1c27a: v1c27a(0x20) = CONST 
    0x1c27c: v1c27c = ADD v1c27a(0x20), v1c279
    0x1c27e: RETURN v1c275, v1c27c

}

function totalSupply()() public {
    Begin block 0x316
    prev=[], succ=[0x31e, 0x322]
    =================================
    0x317: v317 = CALLVALUE 
    0x319: v319 = ISZERO v317
    0x31a: v31a(0x322) = CONST 
    0x31d: JUMPI v31a(0x322), v319

    Begin block 0x31e
    prev=[0x316], succ=[]
    =================================
    0x31e: v31e(0x0) = CONST 
    0x321: REVERT v31e(0x0), v31e(0x0)

    Begin block 0x322
    prev=[0x316], succ=[0x1c29e]
    =================================
    0x324: v324(0x1c29e) = CONST 
    0x327: v327(0xa73) = CONST 
    0x32a: v32a_0 = CALLPRIVATE v327(0xa73), v324(0x1c29e)

    Begin block 0x1c29e
    prev=[0x322], succ=[]
    =================================
    0x1c29f: v1c29f(0x40) = CONST 
    0x1c2a2: v1c2a2 = MLOAD v1c29f(0x40)
    0x1c2a5: MSTORE v1c2a2, v32a_0
    0x1c2a6: v1c2a6 = MLOAD v1c29f(0x40)
    0x1c2aa: v1c2aa = SUB v1c2a2, v1c2a6
    0x1c2ab: v1c2ab(0x20) = CONST 
    0x1c2ad: v1c2ad = ADD v1c2ab(0x20), v1c2aa
    0x1c2af: RETURN v1c2a6, v1c2ad

}

function startSale(uint256,uint256,uint256,uint256,uint256)() public {
    Begin block 0x32b
    prev=[], succ=[0x333, 0x337]
    =================================
    0x32c: v32c = CALLVALUE 
    0x32e: v32e = ISZERO v32c
    0x32f: v32f(0x337) = CONST 
    0x332: JUMPI v32f(0x337), v32e

    Begin block 0x333
    prev=[0x32b], succ=[]
    =================================
    0x333: v333(0x0) = CONST 
    0x336: REVERT v333(0x0), v333(0x0)

    Begin block 0x337
    prev=[0x32b], succ=[0x34a, 0x34e]
    =================================
    0x339: v339(0x1c2cf) = CONST 
    0x33c: v33c(0x4) = CONST 
    0x33f: v33f = CALLDATASIZE 
    0x340: v340 = SUB v33f, v33c(0x4)
    0x341: v341(0xa0) = CONST 
    0x344: v344 = LT v340, v341(0xa0)
    0x345: v345 = ISZERO v344
    0x346: v346(0x34e) = CONST 
    0x349: JUMPI v346(0x34e), v345

    Begin block 0x34a
    prev=[0x337], succ=[]
    =================================
    0x34a: v34a(0x0) = CONST 
    0x34d: REVERT v34a(0x0), v34a(0x0)

    Begin block 0x34e
    prev=[0x337], succ=[0xab6]
    =================================
    0x351: v351 = CALLDATALOAD v33c(0x4)
    0x353: v353(0x20) = CONST 
    0x356: v356 = ADD v33c(0x4), v353(0x20)
    0x357: v357 = CALLDATALOAD v356
    0x359: v359(0x40) = CONST 
    0x35c: v35c = ADD v33c(0x4), v359(0x40)
    0x35d: v35d = CALLDATALOAD v35c
    0x35f: v35f(0x60) = CONST 
    0x362: v362 = ADD v33c(0x4), v35f(0x60)
    0x363: v363 = CALLDATALOAD v362
    0x365: v365(0x80) = CONST 
    0x367: v367 = ADD v365(0x80), v33c(0x4)
    0x368: v368 = CALLDATALOAD v367
    0x369: v369(0xab6) = CONST 
    0x36c: JUMP v369(0xab6)

    Begin block 0xab6
    prev=[0x34e], succ=[0xac9, 0xacd]
    =================================
    0xab7: vab7(0x0) = CONST 
    0xab9: vab9 = SLOAD vab7(0x0)
    0xaba: vaba(0x1) = CONST 
    0xabc: vabc(0x1) = CONST 
    0xabe: vabe(0xa0) = CONST 
    0xac0: vac0(0x10000000000000000000000000000000000000000) = SHL vabe(0xa0), vabc(0x1)
    0xac1: vac1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vac0(0x10000000000000000000000000000000000000000), vaba(0x1)
    0xac2: vac2 = AND vac1(0xffffffffffffffffffffffffffffffffffffffff), vab9
    0xac3: vac3 = CALLER 
    0xac4: vac4 = EQ vac3, vac2
    0xac5: vac5(0xacd) = CONST 
    0xac8: JUMPI vac5(0xacd), vac4

    Begin block 0xac9
    prev=[0xab6], succ=[]
    =================================
    0xac9: vac9(0x0) = CONST 
    0xacc: REVERT vac9(0x0), vac9(0x0)

    Begin block 0xacd
    prev=[0xab6], succ=[0x1c2cf]
    =================================
    0xace: vace(0xd) = CONST 
    0xad3: SSTORE vace(0xd), v351
    0xad4: vad4(0xe) = CONST 
    0xad9: SSTORE vad4(0xe), v357
    0xada: vada(0x11) = CONST 
    0xadc: SSTORE vada(0x11), v35d
    0xadd: vadd(0x12) = CONST 
    0xadf: SSTORE vadd(0x12), v363
    0xae0: vae0(0xf) = CONST 
    0xae2: SSTORE vae0(0xf), v368
    0xae3: vae3(0x0) = CONST 
    0xae5: vae5(0x10) = CONST 
    0xae7: SSTORE vae5(0x10), vae3(0x0)
    0xae8: JUMP v339(0x1c2cf)

    Begin block 0x1c2cf
    prev=[0xacd], succ=[]
    =================================
    0x1c2d0: STOP 

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x36d
    prev=[], succ=[0x375, 0x379]
    =================================
    0x36e: v36e = CALLVALUE 
    0x370: v370 = ISZERO v36e
    0x371: v371(0x379) = CONST 
    0x374: JUMPI v371(0x379), v370

    Begin block 0x375
    prev=[0x36d], succ=[]
    =================================
    0x375: v375(0x0) = CONST 
    0x378: REVERT v375(0x0), v375(0x0)

    Begin block 0x379
    prev=[0x36d], succ=[0x38c, 0x390]
    =================================
    0x37b: v37b(0x1c2f0) = CONST 
    0x37e: v37e(0x4) = CONST 
    0x381: v381 = CALLDATASIZE 
    0x382: v382 = SUB v381, v37e(0x4)
    0x383: v383(0x60) = CONST 
    0x386: v386 = LT v382, v383(0x60)
    0x387: v387 = ISZERO v386
    0x388: v388(0x390) = CONST 
    0x38b: JUMPI v388(0x390), v387

    Begin block 0x38c
    prev=[0x379], succ=[]
    =================================
    0x38c: v38c(0x0) = CONST 
    0x38f: REVERT v38c(0x0), v38c(0x0)

    Begin block 0x390
    prev=[0x379], succ=[0xae9]
    =================================
    0x392: v392(0x1) = CONST 
    0x394: v394(0x1) = CONST 
    0x396: v396(0xa0) = CONST 
    0x398: v398(0x10000000000000000000000000000000000000000) = SHL v396(0xa0), v394(0x1)
    0x399: v399(0xffffffffffffffffffffffffffffffffffffffff) = SUB v398(0x10000000000000000000000000000000000000000), v392(0x1)
    0x39b: v39b = CALLDATALOAD v37e(0x4)
    0x39d: v39d = AND v399(0xffffffffffffffffffffffffffffffffffffffff), v39b
    0x39f: v39f(0x20) = CONST 
    0x3a2: v3a2 = ADD v37e(0x4), v39f(0x20)
    0x3a3: v3a3 = CALLDATALOAD v3a2
    0x3a6: v3a6 = AND v399(0xffffffffffffffffffffffffffffffffffffffff), v3a3
    0x3a8: v3a8(0x40) = CONST 
    0x3aa: v3aa = ADD v3a8(0x40), v37e(0x4)
    0x3ab: v3ab = CALLDATALOAD v3aa
    0x3ac: v3ac(0xae9) = CONST 
    0x3af: JUMP v3ac(0xae9)

    Begin block 0xae9
    prev=[0x390], succ=[0xb12]
    =================================
    0xaea: vaea(0x1) = CONST 
    0xaec: vaec(0x1) = CONST 
    0xaee: vaee(0xa0) = CONST 
    0xaf0: vaf0(0x10000000000000000000000000000000000000000) = SHL vaee(0xa0), vaec(0x1)
    0xaf1: vaf1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaf0(0x10000000000000000000000000000000000000000), vaea(0x1)
    0xaf3: vaf3 = AND v39d, vaf1(0xffffffffffffffffffffffffffffffffffffffff)
    0xaf4: vaf4(0x0) = CONST 
    0xaf8: MSTORE vaf4(0x0), vaf3
    0xaf9: vaf9(0x6) = CONST 
    0xafb: vafb(0x20) = CONST 
    0xafd: MSTORE vafb(0x20), vaf9(0x6)
    0xafe: vafe(0x40) = CONST 
    0xb01: vb01 = SHA3 vaf4(0x0), vafe(0x40)
    0xb02: vb02 = SLOAD vb01
    0xb03: vb03(0xb12) = CONST 
    0xb08: vb08(0xffffffff) = CONST 
    0xb0d: vb0d(0x11e7) = CONST 
    0xb10: vb10(0x11e7) = AND vb0d(0x11e7), vb08(0xffffffff)
    0xb11: vb11_0 = CALLPRIVATE vb10(0x11e7), v3ab, vb02, vb03(0xb12)

    Begin block 0xb12
    prev=[0xae9], succ=[0xb4f]
    =================================
    0xb13: vb13(0x1) = CONST 
    0xb15: vb15(0x1) = CONST 
    0xb17: vb17(0xa0) = CONST 
    0xb19: vb19(0x10000000000000000000000000000000000000000) = SHL vb17(0xa0), vb15(0x1)
    0xb1a: vb1a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb19(0x10000000000000000000000000000000000000000), vb13(0x1)
    0xb1c: vb1c = AND v39d, vb1a(0xffffffffffffffffffffffffffffffffffffffff)
    0xb1d: vb1d(0x0) = CONST 
    0xb21: MSTORE vb1d(0x0), vb1c
    0xb22: vb22(0x6) = CONST 
    0xb24: vb24(0x20) = CONST 
    0xb28: MSTORE vb24(0x20), vb22(0x6)
    0xb29: vb29(0x40) = CONST 
    0xb2d: vb2d = SHA3 vb1d(0x0), vb29(0x40)
    0xb31: SSTORE vb2d, vb11_0
    0xb32: vb32(0x7) = CONST 
    0xb35: MSTORE vb24(0x20), vb32(0x7)
    0xb38: vb38 = SHA3 vb1d(0x0), vb29(0x40)
    0xb39: vb39 = CALLER 
    0xb3b: MSTORE vb1d(0x0), vb39
    0xb3d: MSTORE vb24(0x20), vb38
    0xb3e: vb3e = SHA3 vb1d(0x0), vb29(0x40)
    0xb3f: vb3f = SLOAD vb3e
    0xb40: vb40(0xb4f) = CONST 
    0xb45: vb45(0xffffffff) = CONST 
    0xb4a: vb4a(0x11e7) = CONST 
    0xb4d: vb4d(0x11e7) = AND vb4a(0x11e7), vb45(0xffffffff)
    0xb4e: vb4e_0 = CALLPRIVATE vb4d(0x11e7), v3ab, vb3f, vb40(0xb4f)

    Begin block 0xb4f
    prev=[0xb12], succ=[0xb93]
    =================================
    0xb50: vb50(0x1) = CONST 
    0xb52: vb52(0x1) = CONST 
    0xb54: vb54(0xa0) = CONST 
    0xb56: vb56(0x10000000000000000000000000000000000000000) = SHL vb54(0xa0), vb52(0x1)
    0xb57: vb57(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb56(0x10000000000000000000000000000000000000000), vb50(0x1)
    0xb5a: vb5a = AND v39d, vb57(0xffffffffffffffffffffffffffffffffffffffff)
    0xb5b: vb5b(0x0) = CONST 
    0xb5f: MSTORE vb5b(0x0), vb5a
    0xb60: vb60(0x7) = CONST 
    0xb62: vb62(0x20) = CONST 
    0xb66: MSTORE vb62(0x20), vb60(0x7)
    0xb67: vb67(0x40) = CONST 
    0xb6b: vb6b = SHA3 vb5b(0x0), vb67(0x40)
    0xb6c: vb6c = CALLER 
    0xb6e: MSTORE vb5b(0x0), vb6c
    0xb70: MSTORE vb62(0x20), vb6b
    0xb73: vb73 = SHA3 vb5b(0x0), vb67(0x40)
    0xb77: SSTORE vb73, vb4e_0
    0xb7a: vb7a = AND v3a6, vb57(0xffffffffffffffffffffffffffffffffffffffff)
    0xb7c: MSTORE vb5b(0x0), vb7a
    0xb7d: vb7d(0x6) = CONST 
    0xb81: MSTORE vb62(0x20), vb7d(0x6)
    0xb82: vb82 = SHA3 vb5b(0x0), vb67(0x40)
    0xb83: vb83 = SLOAD vb82
    0xb84: vb84(0xb93) = CONST 
    0xb89: vb89(0xffffffff) = CONST 
    0xb8e: vb8e(0x11fc) = CONST 
    0xb91: vb91(0x11fc) = AND vb8e(0x11fc), vb89(0xffffffff)
    0xb92: vb92_0 = CALLPRIVATE vb91(0x11fc), v3ab, vb83, vb84(0xb93)

    Begin block 0xb93
    prev=[0xb4f], succ=[0x1c2f0]
    =================================
    0xb94: vb94(0x1) = CONST 
    0xb96: vb96(0x1) = CONST 
    0xb98: vb98(0xa0) = CONST 
    0xb9a: vb9a(0x10000000000000000000000000000000000000000) = SHL vb98(0xa0), vb96(0x1)
    0xb9b: vb9b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb9a(0x10000000000000000000000000000000000000000), vb94(0x1)
    0xb9e: vb9e = AND v3a6, vb9b(0xffffffffffffffffffffffffffffffffffffffff)
    0xb9f: vb9f(0x0) = CONST 
    0xba3: MSTORE vb9f(0x0), vb9e
    0xba4: vba4(0x6) = CONST 
    0xba6: vba6(0x20) = CONST 
    0xbaa: MSTORE vba6(0x20), vba4(0x6)
    0xbab: vbab(0x40) = CONST 
    0xbb0: vbb0 = SHA3 vb9f(0x0), vbab(0x40)
    0xbb4: SSTORE vbb0, vb92_0
    0xbb6: vbb6 = MLOAD vbab(0x40)
    0xbb9: MSTORE vbb6, v3ab
    0xbbb: vbbb = MLOAD vbab(0x40)
    0xbc0: vbc0 = AND v39d, vb9b(0xffffffffffffffffffffffffffffffffffffffff)
    0xbc2: vbc2(0x0) = CONST 
    0xbc5: vbc5 = MLOAD vbc2(0x0)
    0xbc6: vbc6(0x20) = CONST 
    0xbc8: vbc8(0x120d) = CONST 
    0xbd0: MSTORE vbc2(0x0), vbc5
    0xbd5: vbd5 = SUB vbb6, vbbb
    0xbd6: vbd6 = ADD vbd5, vba6(0x20)
    0xbd8: LOG3 vbbb, vbd6, v691dc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vbc0, vb9e
    0xbda: vbda(0x1) = CONST 
    0xbe1: JUMP v37b(0x1c2f0)
    0x691dc: v691dc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1c2f0
    prev=[0xb93], succ=[]
    =================================
    0x1c2f1: v1c2f1(0x40) = CONST 
    0x1c2f4: v1c2f4 = MLOAD v1c2f1(0x40)
    0x1c2f6: v1c2f6 = ISZERO vbda(0x1)
    0x1c2f7: v1c2f7 = ISZERO v1c2f6
    0x1c2f9: MSTORE v1c2f4, v1c2f7
    0x1c2fa: v1c2fa = MLOAD v1c2f1(0x40)
    0x1c2fe: v1c2fe = SUB v1c2f4, v1c2fa
    0x1c2ff: v1c2ff(0x20) = CONST 
    0x1c301: v1c301 = ADD v1c2ff(0x20), v1c2fe
    0x1c303: RETURN v1c2fa, v1c301

}

function decimals()() public {
    Begin block 0x3b0
    prev=[], succ=[0x3b8, 0x3bc]
    =================================
    0x3b1: v3b1 = CALLVALUE 
    0x3b3: v3b3 = ISZERO v3b1
    0x3b4: v3b4(0x3bc) = CONST 
    0x3b7: JUMPI v3b4(0x3bc), v3b3

    Begin block 0x3b8
    prev=[0x3b0], succ=[]
    =================================
    0x3b8: v3b8(0x0) = CONST 
    0x3bb: REVERT v3b8(0x0), v3b8(0x0)

    Begin block 0x3bc
    prev=[0x3b0], succ=[0xbe2]
    =================================
    0x3be: v3be(0x3c5) = CONST 
    0x3c1: v3c1(0xbe2) = CONST 
    0x3c4: JUMP v3c1(0xbe2)

    Begin block 0xbe2
    prev=[0x3bc], succ=[0x3c5]
    =================================
    0xbe3: vbe3(0x4) = CONST 
    0xbe5: vbe5 = SLOAD vbe3(0x4)
    0xbe6: vbe6(0xff) = CONST 
    0xbe8: vbe8 = AND vbe6(0xff), vbe5
    0xbea: JUMP v3be(0x3c5)

    Begin block 0x3c5
    prev=[0xbe2], succ=[]
    =================================
    0x3c6: v3c6(0x40) = CONST 
    0x3c9: v3c9 = MLOAD v3c6(0x40)
    0x3ca: v3ca(0xff) = CONST 
    0x3ce: v3ce = AND vbe8, v3ca(0xff)
    0x3d0: MSTORE v3c9, v3ce
    0x3d1: v3d1 = MLOAD v3c6(0x40)
    0x3d5: v3d5 = SUB v3c9, v3d1
    0x3d6: v3d6(0x20) = CONST 
    0x3d8: v3d8 = ADD v3d6(0x20), v3d5
    0x3da: RETURN v3d1, v3d8

}

function sPrice()() public {
    Begin block 0x3db
    prev=[], succ=[0x3e3, 0x3e7]
    =================================
    0x3dc: v3dc = CALLVALUE 
    0x3de: v3de = ISZERO v3dc
    0x3df: v3df(0x3e7) = CONST 
    0x3e2: JUMPI v3df(0x3e7), v3de

    Begin block 0x3e3
    prev=[0x3db], succ=[]
    =================================
    0x3e3: v3e3(0x0) = CONST 
    0x3e6: REVERT v3e3(0x0), v3e3(0x0)

    Begin block 0x3e7
    prev=[0x3db], succ=[0xbeb]
    =================================
    0x3e9: v3e9(0x1c323) = CONST 
    0x3ec: v3ec(0xbeb) = CONST 
    0x3ef: JUMP v3ec(0xbeb)

    Begin block 0xbeb
    prev=[0x3e7], succ=[0x1c323]
    =================================
    0xbec: vbec(0x12) = CONST 
    0xbee: vbee = SLOAD vbec(0x12)
    0xbf0: JUMP v3e9(0x1c323)

    Begin block 0x1c323
    prev=[0xbeb], succ=[]
    =================================
    0x1c324: v1c324(0x40) = CONST 
    0x1c327: v1c327 = MLOAD v1c324(0x40)
    0x1c32a: MSTORE v1c327, vbee
    0x1c32b: v1c32b = MLOAD v1c324(0x40)
    0x1c32f: v1c32f = SUB v1c327, v1c32b
    0x1c330: v1c330(0x20) = CONST 
    0x1c332: v1c332 = ADD v1c330(0x20), v1c32f
    0x1c334: RETURN v1c32b, v1c332

}

function viewSale()() public {
    Begin block 0x3f0
    prev=[], succ=[0x3f8, 0x3fc]
    =================================
    0x3f1: v3f1 = CALLVALUE 
    0x3f3: v3f3 = ISZERO v3f1
    0x3f4: v3f4(0x3fc) = CONST 
    0x3f7: JUMPI v3f4(0x3fc), v3f3

    Begin block 0x3f8
    prev=[0x3f0], succ=[]
    =================================
    0x3f8: v3f8(0x0) = CONST 
    0x3fb: REVERT v3f8(0x0), v3f8(0x0)

    Begin block 0x3fc
    prev=[0x3f0], succ=[0xbf1]
    =================================
    0x3fe: v3fe(0x405) = CONST 
    0x401: v401(0xbf1) = CONST 
    0x404: JUMP v401(0xbf1)

    Begin block 0xbf1
    prev=[0x3fc], succ=[0x405]
    =================================
    0xbf2: vbf2(0xd) = CONST 
    0xbf4: vbf4 = SLOAD vbf2(0xd)
    0xbf5: vbf5(0xe) = CONST 
    0xbf7: vbf7 = SLOAD vbf5(0xe)
    0xbf8: vbf8(0xf) = CONST 
    0xbfa: vbfa = SLOAD vbf8(0xf)
    0xbfb: vbfb(0x10) = CONST 
    0xbfd: vbfd = SLOAD vbfb(0x10)
    0xbfe: vbfe(0x11) = CONST 
    0xc00: vc00 = SLOAD vbfe(0x11)
    0xc01: vc01(0x12) = CONST 
    0xc03: vc03 = SLOAD vc01(0x12)
    0xc0a: JUMP v3fe(0x405)

    Begin block 0x405
    prev=[0xbf1], succ=[]
    =================================
    0x406: v406(0x40) = CONST 
    0x409: v409 = MLOAD v406(0x40)
    0x40c: MSTORE v409, vbf4
    0x40d: v40d(0x20) = CONST 
    0x410: v410 = ADD v409, v40d(0x20)
    0x414: MSTORE v410, vbf7
    0x417: v417 = ADD v406(0x40), v409
    0x41b: MSTORE v417, vbfa
    0x41c: v41c(0x60) = CONST 
    0x41f: v41f = ADD v409, v41c(0x60)
    0x423: MSTORE v41f, vbfd
    0x424: v424(0x80) = CONST 
    0x427: v427 = ADD v409, v424(0x80)
    0x428: MSTORE v427, vc00
    0x429: v429(0xa0) = CONST 
    0x42c: v42c = ADD v409, v429(0xa0)
    0x42d: MSTORE v42c, vc03
    0x42e: v42e = MLOAD v406(0x40)
    0x432: v432 = SUB v409, v42e
    0x433: v433(0xc0) = CONST 
    0x435: v435 = ADD v433(0xc0), v432
    0x437: RETURN v42e, v435

}

function aTot()() public {
    Begin block 0x438
    prev=[], succ=[0x440, 0x444]
    =================================
    0x439: v439 = CALLVALUE 
    0x43b: v43b = ISZERO v439
    0x43c: v43c(0x444) = CONST 
    0x43f: JUMPI v43c(0x444), v43b

    Begin block 0x440
    prev=[0x438], succ=[]
    =================================
    0x440: v440(0x0) = CONST 
    0x443: REVERT v440(0x0), v440(0x0)

    Begin block 0x444
    prev=[0x438], succ=[0xc0b]
    =================================
    0x446: v446(0x1c354) = CONST 
    0x449: v449(0xc0b) = CONST 
    0x44c: JUMP v449(0xc0b)

    Begin block 0xc0b
    prev=[0x444], succ=[0x1c354]
    =================================
    0xc0c: vc0c(0xb) = CONST 
    0xc0e: vc0e = SLOAD vc0c(0xb)
    0xc10: JUMP v446(0x1c354)

    Begin block 0x1c354
    prev=[0xc0b], succ=[]
    =================================
    0x1c355: v1c355(0x40) = CONST 
    0x1c358: v1c358 = MLOAD v1c355(0x40)
    0x1c35b: MSTORE v1c358, vc0e
    0x1c35c: v1c35c = MLOAD v1c355(0x40)
    0x1c360: v1c360 = SUB v1c358, v1c35c
    0x1c361: v1c361(0x20) = CONST 
    0x1c363: v1c363 = ADD v1c361(0x20), v1c360
    0x1c365: RETURN v1c35c, v1c363

}

function clearETH()() public {
    Begin block 0x44d
    prev=[], succ=[0x455, 0x459]
    =================================
    0x44e: v44e = CALLVALUE 
    0x450: v450 = ISZERO v44e
    0x451: v451(0x459) = CONST 
    0x454: JUMPI v451(0x459), v450

    Begin block 0x455
    prev=[0x44d], succ=[]
    =================================
    0x455: v455(0x0) = CONST 
    0x458: REVERT v455(0x0), v455(0x0)

    Begin block 0x459
    prev=[0x44d], succ=[0x1c385]
    =================================
    0x45b: v45b(0x1c385) = CONST 
    0x45e: v45e(0xc11) = CONST 
    0x461: CALLPRIVATE v45e(0xc11), v45b(0x1c385)

    Begin block 0x1c385
    prev=[0x459], succ=[]
    =================================
    0x1c386: STOP 

}

function tokenSale(address)() public {
    Begin block 0x462
    prev=[], succ=[0x474, 0x478]
    =================================
    0x463: v463(0x1c3a6) = CONST 
    0x466: v466(0x4) = CONST 
    0x469: v469 = CALLDATASIZE 
    0x46a: v46a = SUB v469, v466(0x4)
    0x46b: v46b(0x20) = CONST 
    0x46e: v46e = LT v46a, v46b(0x20)
    0x46f: v46f = ISZERO v46e
    0x470: v470(0x478) = CONST 
    0x473: JUMPI v470(0x478), v46f

    Begin block 0x474
    prev=[0x462], succ=[]
    =================================
    0x474: v474(0x0) = CONST 
    0x477: REVERT v474(0x0), v474(0x0)

    Begin block 0x478
    prev=[0x462], succ=[0xc5b]
    =================================
    0x47a: v47a = CALLDATALOAD v466(0x4)
    0x47b: v47b(0x1) = CONST 
    0x47d: v47d(0x1) = CONST 
    0x47f: v47f(0xa0) = CONST 
    0x481: v481(0x10000000000000000000000000000000000000000) = SHL v47f(0xa0), v47d(0x1)
    0x482: v482(0xffffffffffffffffffffffffffffffffffffffff) = SUB v481(0x10000000000000000000000000000000000000000), v47b(0x1)
    0x483: v483 = AND v482(0xffffffffffffffffffffffffffffffffffffffff), v47a
    0x484: v484(0xc5b) = CONST 
    0x487: JUMP v484(0xc5b)

    Begin block 0xc5b
    prev=[0x478], succ=[0xc6a, 0xc71]
    =================================
    0xc5c: vc5c(0x0) = CONST 
    0xc5e: vc5e = NUMBER 
    0xc5f: vc5f(0xd) = CONST 
    0xc61: vc61 = SLOAD vc5f(0xd)
    0xc62: vc62 = GT vc61, vc5e
    0xc63: vc63 = ISZERO vc62
    0xc65: vc65 = ISZERO vc63
    0xc66: vc66(0xc71) = CONST 
    0xc69: JUMPI vc66(0xc71), vc65

    Begin block 0xc6a
    prev=[0xc5b], succ=[0xc71]
    =================================
    0xc6b: vc6b(0xe) = CONST 
    0xc6d: vc6d = SLOAD vc6b(0xe)
    0xc6e: vc6e = NUMBER 
    0xc6f: vc6f = GT vc6e, vc6d
    0xc70: vc70 = ISZERO vc6f
    0x88e0: v88e0(0xc71) = CONST 
    0x8900: JUMP v88e0(0xc71)

    Begin block 0xc71
    prev=[0xc5b, 0xc6a], succ=[0xc76, 0xc7a]
    =================================
    0xc71_0x0: vc71_0 = PHI vc63, vc70
    0xc72: vc72(0xc7a) = CONST 
    0xc75: JUMPI vc72(0xc7a), vc71_0

    Begin block 0xc76
    prev=[0xc71], succ=[]
    =================================
    0xc76: vc76(0x0) = CONST 
    0xc79: REVERT vc76(0x0), vc76(0x0)

    Begin block 0xc7a
    prev=[0xc71], succ=[0xc87, 0xc8c]
    =================================
    0xc7b: vc7b(0xf) = CONST 
    0xc7d: vc7d = SLOAD vc7b(0xf)
    0xc7e: vc7e(0x10) = CONST 
    0xc80: vc80 = SLOAD vc7e(0x10)
    0xc81: vc81 = LT vc80, vc7d
    0xc83: vc83(0xc8c) = CONST 
    0xc86: JUMPI vc83(0xc8c), vc81

    Begin block 0xc87
    prev=[0xc7a], succ=[0xc8c]
    =================================
    0xc88: vc88(0xf) = CONST 
    0xc8a: vc8a = SLOAD vc88(0xf)
    0xc8b: vc8b = ISZERO vc8a
    0x92e0: v92e0(0xc8c) = CONST 
    0x9300: JUMP v92e0(0xc8c)

    Begin block 0xc8c
    prev=[0xc7a, 0xc87], succ=[0xc91, 0xc95]
    =================================
    0xc8c_0x0: vc8c_0 = PHI vc81, vc8b
    0xc8d: vc8d(0xc95) = CONST 
    0xc90: JUMPI vc8d(0xc95), vc8c_0

    Begin block 0xc91
    prev=[0xc8c], succ=[]
    =================================
    0xc91: vc91(0x0) = CONST 
    0xc94: REVERT vc91(0x0), vc91(0x0)

    Begin block 0xc95
    prev=[0xc8c], succ=[0xca3, 0xcbf]
    =================================
    0xc96: vc96(0x11) = CONST 
    0xc98: vc98 = SLOAD vc96(0x11)
    0xc99: vc99 = CALLVALUE 
    0xc9b: vc9b(0x0) = CONST 
    0xc9e: vc9e = ISZERO vc98
    0xc9f: vc9f(0xcbf) = CONST 
    0xca2: JUMPI vc9f(0xcbf), vc9e

    Begin block 0xca3
    prev=[0xc95], succ=[0xcae, 0xcaf]
    =================================
    0xca3: vca3(0x0) = CONST 
    0xca5: vca5(0x12) = CONST 
    0xca7: vca7 = SLOAD vca5(0x12)
    0xcaa: vcaa(0xcaf) = CONST 
    0xcad: JUMPI vcaa(0xcaf), vca7

    Begin block 0xcae
    prev=[0xca3], succ=[]
    =================================
    0xcae: THROW 

    Begin block 0xcaf
    prev=[0xca3], succ=[0xcce]
    =================================
    0xcb0: vcb0 = DIV vc99, vca7
    0xcb4: vcb4(0x11) = CONST 
    0xcb6: vcb6 = SLOAD vcb4(0x11)
    0xcb7: vcb7 = MUL vcb6, vcb0
    0xcbb: vcbb(0xcce) = CONST 
    0xcbe: JUMP vcbb(0xcce)

    Begin block 0xcce
    prev=[0xcaf, 0xcca], succ=[0xceb, 0xcf7]
    =================================
    0xccf: vccf(0x10) = CONST 
    0xcd2: vcd2 = SLOAD vccf(0x10)
    0xcd3: vcd3(0x1) = CONST 
    0xcd5: vcd5 = ADD vcd3(0x1), vcd2
    0xcd7: SSTORE vccf(0x10), vcd5
    0xcd8: vcd8 = CALLER 
    0xcd9: vcd9(0x1) = CONST 
    0xcdb: vcdb(0x1) = CONST 
    0xcdd: vcdd(0xa0) = CONST 
    0xcdf: vcdf(0x10000000000000000000000000000000000000000) = SHL vcdd(0xa0), vcdb(0x1)
    0xce0: vce0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcdf(0x10000000000000000000000000000000000000000), vcd9(0x1)
    0xce2: vce2 = AND v483, vce0(0xffffffffffffffffffffffffffffffffffffffff)
    0xce3: vce3 = EQ vce2, vcd8
    0xce5: vce5 = ISZERO vce3
    0xce7: vce7(0xcf7) = CONST 
    0xcea: JUMPI vce7(0xcf7), vce3

    Begin block 0xceb
    prev=[0xcce], succ=[0xcf4]
    =================================
    0xcec: vcec(0xcf4) = CONST 
    0xcf0: vcf0(0xe1b) = CONST 
    0xcf3: vcf3_0 = CALLPRIVATE vcf0(0xe1b), v483, vcec(0xcf4)

    Begin block 0xcf4
    prev=[0xceb], succ=[0xcf7]
    =================================
    0xcf5: vcf5 = ISZERO vcf3_0
    0xcf6: vcf6 = ISZERO vcf5
    0xa6e0: va6e0(0xcf7) = CONST 
    0xa700: JUMP va6e0(0xcf7)

    Begin block 0xcf7
    prev=[0xcce, 0xcf4], succ=[0xcfe, 0xd0b]
    =================================
    0xcf7_0x0: vcf7_0 = PHI vce5, vcf6
    0xcf9: vcf9 = ISZERO vcf7_0
    0xcfa: vcfa(0xd0b) = CONST 
    0xcfd: JUMPI vcfa(0xd0b), vcf9

    Begin block 0xcfe
    prev=[0xcf7], succ=[0xd0b]
    =================================
    0xcff: vcff(0x1) = CONST 
    0xd01: vd01(0x1) = CONST 
    0xd03: vd03(0xa0) = CONST 
    0xd05: vd05(0x10000000000000000000000000000000000000000) = SHL vd03(0xa0), vd01(0x1)
    0xd06: vd06(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd05(0x10000000000000000000000000000000000000000), vcff(0x1)
    0xd08: vd08 = AND v483, vd06(0xffffffffffffffffffffffffffffffffffffffff)
    0xd09: vd09 = ISZERO vd08
    0xd0a: vd0a = ISZERO vd09
    0xb0e0: vb0e0(0xd0b) = CONST 
    0xb100: JUMP vb0e0(0xd0b)

    Begin block 0xd0b
    prev=[0xcf7, 0xcfe], succ=[0xd11, 0xd8e]
    =================================
    0xd0b_0x0: vd0b_0 = PHI vce5, vcf6, vd0a
    0xd0c: vd0c = ISZERO vd0b_0
    0xd0d: vd0d(0xd8e) = CONST 
    0xd10: JUMPI vd0d(0xd8e), vd0c

    Begin block 0xd11
    prev=[0xd0b], succ=[0xd1b]
    =================================
    0xd11: vd11(0xd1b) = CONST 
    0xd11_0x0: vd11_0 = PHI vcb7, vccb
    0xd14: vd14(0x2) = CONST 
    0xd17: vd17(0x849) = CONST 
    0xd1a: vd1a_0 = CALLPRIVATE vd17(0x849), vd11_0, vd14(0x2), vd11(0xd1b)

    Begin block 0xd1b
    prev=[0xd11], succ=[0xd4a]
    =================================
    0xd1b_0x1: vd1b_1 = PHI vcb7, vccb
    0xd1c: vd1c = ADDRESS 
    0xd1d: vd1d(0x0) = CONST 
    0xd21: MSTORE vd1d(0x0), vd1c
    0xd22: vd22(0x6) = CONST 
    0xd24: vd24(0x20) = CONST 
    0xd26: MSTORE vd24(0x20), vd22(0x6)
    0xd27: vd27(0x40) = CONST 
    0xd2b: vd2b = SHA3 vd1d(0x0), vd27(0x40)
    0xd2f: SSTORE vd2b, vd1a_0
    0xd30: vd30(0x1) = CONST 
    0xd32: vd32(0x1) = CONST 
    0xd34: vd34(0xa0) = CONST 
    0xd36: vd36(0x10000000000000000000000000000000000000000) = SHL vd34(0xa0), vd32(0x1)
    0xd37: vd37(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd36(0x10000000000000000000000000000000000000000), vd30(0x1)
    0xd39: vd39 = AND v483, vd37(0xffffffffffffffffffffffffffffffffffffffff)
    0xd3b: MSTORE vd1d(0x0), vd39
    0xd3c: vd3c = SHA3 vd1d(0x0), vd27(0x40)
    0xd3d: vd3d = SLOAD vd3c
    0xd3e: vd3e(0xd4a) = CONST 
    0xd42: vd42(0x2) = CONST 
    0xd45: vd45 = DIV vd1b_1, vd42(0x2)
    0xd46: vd46(0x11fc) = CONST 
    0xd49: vd49_0 = CALLPRIVATE vd46(0x11fc), vd45, vd3d, vd3e(0xd4a)

    Begin block 0xd4a
    prev=[0xd1b], succ=[0xd8e]
    =================================
    0xd4a_0x1: vd4a_1 = PHI vcb7, vccb
    0xd4b: vd4b(0x1) = CONST 
    0xd4d: vd4d(0x1) = CONST 
    0xd4f: vd4f(0xa0) = CONST 
    0xd51: vd51(0x10000000000000000000000000000000000000000) = SHL vd4f(0xa0), vd4d(0x1)
    0xd52: vd52(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd51(0x10000000000000000000000000000000000000000), vd4b(0x1)
    0xd54: vd54 = AND v483, vd52(0xffffffffffffffffffffffffffffffffffffffff)
    0xd55: vd55(0x0) = CONST 
    0xd59: MSTORE vd55(0x0), vd54
    0xd5a: vd5a(0x6) = CONST 
    0xd5c: vd5c(0x20) = CONST 
    0xd5e: MSTORE vd5c(0x20), vd5a(0x6)
    0xd5f: vd5f(0x40) = CONST 
    0xd62: vd62 = SHA3 vd55(0x0), vd5f(0x40)
    0xd66: SSTORE vd62, vd49_0
    0xd67: vd67 = ADDRESS 
    0xd68: vd68(0x0) = CONST 
    0xd6b: vd6b = MLOAD vd68(0x0)
    0xd6c: vd6c(0x20) = CONST 
    0xd6e: vd6e(0x120d) = CONST 
    0xd76: MSTORE vd68(0x0), vd6b
    0xd77: vd77(0x2) = CONST 
    0xd7a: vd7a(0x40) = CONST 
    0xd7d: vd7d = MLOAD vd7a(0x40)
    0xd81: vd81 = DIV vd4a_1, vd77(0x2)
    0xd83: MSTORE vd7d, vd81
    0xd84: vd84 = MLOAD vd7a(0x40)
    0xd88: vd88 = SUB vd7d, vd84
    0xd89: vd89(0x20) = CONST 
    0xd8b: vd8b = ADD vd89(0x20), vd88
    0xd8d: LOG3 vd84, vd8b, v6a5dc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vd67, vd54
    0xbae0: vbae0(0xd8e) = CONST 
    0xbb00: JUMP vbae0(0xd8e)
    0x6a5dc: v6a5dc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xd8e
    prev=[0xd0b, 0xd4a], succ=[0xdae]
    =================================
    0xd8e_0x0: vd8e_0 = PHI vcb7, vccb
    0xd8f: vd8f = ADDRESS 
    0xd90: vd90(0x0) = CONST 
    0xd94: MSTORE vd90(0x0), vd8f
    0xd95: vd95(0x6) = CONST 
    0xd97: vd97(0x20) = CONST 
    0xd99: MSTORE vd97(0x20), vd95(0x6)
    0xd9a: vd9a(0x40) = CONST 
    0xd9d: vd9d = SHA3 vd90(0x0), vd9a(0x40)
    0xd9e: vd9e = SLOAD vd9d
    0xd9f: vd9f(0xdae) = CONST 
    0xda4: vda4(0xffffffff) = CONST 
    0xda9: vda9(0x11e7) = CONST 
    0xdac: vdac(0x11e7) = AND vda9(0x11e7), vda4(0xffffffff)
    0xdad: vdad_0 = CALLPRIVATE vdac(0x11e7), vd8e_0, vd9e, vd9f(0xdae)

    Begin block 0xdae
    prev=[0xd8e], succ=[0xdd7]
    =================================
    0xdae_0x1: vdae_1 = PHI vcb7, vccb
    0xdaf: vdaf = ADDRESS 
    0xdb0: vdb0(0x0) = CONST 
    0xdb4: MSTORE vdb0(0x0), vdaf
    0xdb5: vdb5(0x6) = CONST 
    0xdb7: vdb7(0x20) = CONST 
    0xdb9: MSTORE vdb7(0x20), vdb5(0x6)
    0xdba: vdba(0x40) = CONST 
    0xdbe: vdbe = SHA3 vdb0(0x0), vdba(0x40)
    0xdc2: SSTORE vdbe, vdad_0
    0xdc3: vdc3 = CALLER 
    0xdc5: MSTORE vdb0(0x0), vdc3
    0xdc6: vdc6 = SHA3 vdb0(0x0), vdba(0x40)
    0xdc7: vdc7 = SLOAD vdc6
    0xdc8: vdc8(0xdd7) = CONST 
    0xdcd: vdcd(0xffffffff) = CONST 
    0xdd2: vdd2(0x11fc) = CONST 
    0xdd5: vdd5(0x11fc) = AND vdd2(0x11fc), vdcd(0xffffffff)
    0xdd6: vdd6_0 = CALLPRIVATE vdd5(0x11fc), vdae_1, vdc7, vdc8(0xdd7)

    Begin block 0xdd7
    prev=[0xdae], succ=[0x1c3a6]
    =================================
    0xdd7_0x1: vdd7_1 = PHI vcb7, vccb
    0xdd8: vdd8 = CALLER 
    0xdd9: vdd9(0x0) = CONST 
    0xddd: MSTORE vdd9(0x0), vdd8
    0xdde: vdde(0x6) = CONST 
    0xde0: vde0(0x20) = CONST 
    0xde4: MSTORE vde0(0x20), vdde(0x6)
    0xde5: vde5(0x40) = CONST 
    0xdea: vdea = SHA3 vdd9(0x0), vde5(0x40)
    0xdee: SSTORE vdea, vdd6_0
    0xdf0: vdf0 = MLOAD vde5(0x40)
    0xdf3: MSTORE vdf0, vdd7_1
    0xdf5: vdf5 = MLOAD vde5(0x40)
    0xdf8: vdf8 = ADDRESS 
    0xdfa: vdfa(0x0) = CONST 
    0xdfd: vdfd = MLOAD vdfa(0x0)
    0xdfe: vdfe(0x20) = CONST 
    0xe00: ve00(0x120d) = CONST 
    0xe08: MSTORE vdfa(0x0), vdfd
    0xe0c: ve0c = SUB vdf0, vdf5
    0xe0f: ve0f = ADD vde0(0x20), ve0c
    0xe11: LOG3 vdf5, ve0f, v6b9dc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vdf8, vdd8
    0xe13: ve13(0x1) = CONST 
    0xe1a: JUMP v463(0x1c3a6)
    0x6b9dc: v6b9dc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1c3a6
    prev=[0xdd7], succ=[]
    =================================
    0x1c3a7: v1c3a7(0x40) = CONST 
    0x1c3aa: v1c3aa = MLOAD v1c3a7(0x40)
    0x1c3ac: v1c3ac = ISZERO ve13(0x1)
    0x1c3ad: v1c3ad = ISZERO v1c3ac
    0x1c3af: MSTORE v1c3aa, v1c3ad
    0x1c3b0: v1c3b0 = MLOAD v1c3a7(0x40)
    0x1c3b4: v1c3b4 = SUB v1c3aa, v1c3b0
    0x1c3b5: v1c3b5(0x20) = CONST 
    0x1c3b7: v1c3b7 = ADD v1c3b5(0x20), v1c3b4
    0x1c3b9: RETURN v1c3b0, v1c3b7

    Begin block 0xcbf
    prev=[0xc95], succ=[0xcc9, 0xcca]
    =================================
    0xcc0: vcc0(0x12) = CONST 
    0xcc2: vcc2 = SLOAD vcc0(0x12)
    0xcc5: vcc5(0xcca) = CONST 
    0xcc8: JUMPI vcc5(0xcca), vcc2

    Begin block 0xcc9
    prev=[0xcbf], succ=[]
    =================================
    0xcc9: THROW 

    Begin block 0xcca
    prev=[0xcbf], succ=[0xcce]
    =================================
    0xccb: vccb = DIV vc99, vcc2
    0x9ce0: v9ce0(0xcce) = CONST 
    0x9d00: JUMP v9ce0(0xcce)

}

function balanceOf(address)() public {
    Begin block 0x488
    prev=[], succ=[0x490, 0x494]
    =================================
    0x489: v489 = CALLVALUE 
    0x48b: v48b = ISZERO v489
    0x48c: v48c(0x494) = CONST 
    0x48f: JUMPI v48c(0x494), v48b

    Begin block 0x490
    prev=[0x488], succ=[]
    =================================
    0x490: v490(0x0) = CONST 
    0x493: REVERT v490(0x0), v490(0x0)

    Begin block 0x494
    prev=[0x488], succ=[0x4a7, 0x4ab]
    =================================
    0x496: v496(0x1c3d9) = CONST 
    0x499: v499(0x4) = CONST 
    0x49c: v49c = CALLDATASIZE 
    0x49d: v49d = SUB v49c, v499(0x4)
    0x49e: v49e(0x20) = CONST 
    0x4a1: v4a1 = LT v49d, v49e(0x20)
    0x4a2: v4a2 = ISZERO v4a1
    0x4a3: v4a3(0x4ab) = CONST 
    0x4a6: JUMPI v4a3(0x4ab), v4a2

    Begin block 0x4a7
    prev=[0x494], succ=[]
    =================================
    0x4a7: v4a7(0x0) = CONST 
    0x4aa: REVERT v4a7(0x0), v4a7(0x0)

    Begin block 0x4ab
    prev=[0x494], succ=[0x1c3d9]
    =================================
    0x4ad: v4ad = CALLDATALOAD v499(0x4)
    0x4ae: v4ae(0x1) = CONST 
    0x4b0: v4b0(0x1) = CONST 
    0x4b2: v4b2(0xa0) = CONST 
    0x4b4: v4b4(0x10000000000000000000000000000000000000000) = SHL v4b2(0xa0), v4b0(0x1)
    0x4b5: v4b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b4(0x10000000000000000000000000000000000000000), v4ae(0x1)
    0x4b6: v4b6 = AND v4b5(0xffffffffffffffffffffffffffffffffffffffff), v4ad
    0x4b7: v4b7(0xe1b) = CONST 
    0x4ba: v4ba_0 = CALLPRIVATE v4b7(0xe1b), v4b6, v496(0x1c3d9)

    Begin block 0x1c3d9
    prev=[0x4ab], succ=[]
    =================================
    0x1c3da: v1c3da(0x40) = CONST 
    0x1c3dd: v1c3dd = MLOAD v1c3da(0x40)
    0x1c3e0: MSTORE v1c3dd, v4ba_0
    0x1c3e1: v1c3e1 = MLOAD v1c3da(0x40)
    0x1c3e5: v1c3e5 = SUB v1c3dd, v1c3e1
    0x1c3e6: v1c3e6(0x20) = CONST 
    0x1c3e8: v1c3e8 = ADD v1c3e6(0x20), v1c3e5
    0x1c3ea: RETURN v1c3e1, v1c3e8

}

function startAirdrop(uint256,uint256,uint256,uint256)() public {
    Begin block 0x4bb
    prev=[], succ=[0x4c3, 0x4c7]
    =================================
    0x4bc: v4bc = CALLVALUE 
    0x4be: v4be = ISZERO v4bc
    0x4bf: v4bf(0x4c7) = CONST 
    0x4c2: JUMPI v4bf(0x4c7), v4be

    Begin block 0x4c3
    prev=[0x4bb], succ=[]
    =================================
    0x4c3: v4c3(0x0) = CONST 
    0x4c6: REVERT v4c3(0x0), v4c3(0x0)

    Begin block 0x4c7
    prev=[0x4bb], succ=[0x4da, 0x4de]
    =================================
    0x4c9: v4c9(0x1c40a) = CONST 
    0x4cc: v4cc(0x4) = CONST 
    0x4cf: v4cf = CALLDATASIZE 
    0x4d0: v4d0 = SUB v4cf, v4cc(0x4)
    0x4d1: v4d1(0x80) = CONST 
    0x4d4: v4d4 = LT v4d0, v4d1(0x80)
    0x4d5: v4d5 = ISZERO v4d4
    0x4d6: v4d6(0x4de) = CONST 
    0x4d9: JUMPI v4d6(0x4de), v4d5

    Begin block 0x4da
    prev=[0x4c7], succ=[]
    =================================
    0x4da: v4da(0x0) = CONST 
    0x4dd: REVERT v4da(0x0), v4da(0x0)

    Begin block 0x4de
    prev=[0x4c7], succ=[0xe36]
    =================================
    0x4e1: v4e1 = CALLDATALOAD v4cc(0x4)
    0x4e3: v4e3(0x20) = CONST 
    0x4e6: v4e6 = ADD v4cc(0x4), v4e3(0x20)
    0x4e7: v4e7 = CALLDATALOAD v4e6
    0x4e9: v4e9(0x40) = CONST 
    0x4ec: v4ec = ADD v4cc(0x4), v4e9(0x40)
    0x4ed: v4ed = CALLDATALOAD v4ec
    0x4ef: v4ef(0x60) = CONST 
    0x4f1: v4f1 = ADD v4ef(0x60), v4cc(0x4)
    0x4f2: v4f2 = CALLDATALOAD v4f1
    0x4f3: v4f3(0xe36) = CONST 
    0x4f6: JUMP v4f3(0xe36)

    Begin block 0xe36
    prev=[0x4de], succ=[0xe49, 0xe4d]
    =================================
    0xe37: ve37(0x0) = CONST 
    0xe39: ve39 = SLOAD ve37(0x0)
    0xe3a: ve3a(0x1) = CONST 
    0xe3c: ve3c(0x1) = CONST 
    0xe3e: ve3e(0xa0) = CONST 
    0xe40: ve40(0x10000000000000000000000000000000000000000) = SHL ve3e(0xa0), ve3c(0x1)
    0xe41: ve41(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve40(0x10000000000000000000000000000000000000000), ve3a(0x1)
    0xe42: ve42 = AND ve41(0xffffffffffffffffffffffffffffffffffffffff), ve39
    0xe43: ve43 = CALLER 
    0xe44: ve44 = EQ ve43, ve42
    0xe45: ve45(0xe4d) = CONST 
    0xe48: JUMPI ve45(0xe4d), ve44

    Begin block 0xe49
    prev=[0xe36], succ=[]
    =================================
    0xe49: ve49(0x0) = CONST 
    0xe4c: REVERT ve49(0x0), ve49(0x0)

    Begin block 0xe4d
    prev=[0xe36], succ=[0x1c40a]
    =================================
    0xe4e: ve4e(0x8) = CONST 
    0xe53: SSTORE ve4e(0x8), v4e1
    0xe54: ve54(0x9) = CONST 
    0xe59: SSTORE ve54(0x9), v4e7
    0xe5a: ve5a(0xc) = CONST 
    0xe5c: SSTORE ve5a(0xc), v4ed
    0xe5d: ve5d(0xa) = CONST 
    0xe5f: SSTORE ve5d(0xa), v4f2
    0xe60: ve60(0x0) = CONST 
    0xe62: ve62(0xb) = CONST 
    0xe64: SSTORE ve62(0xb), ve60(0x0)
    0xe65: JUMP v4c9(0x1c40a)

    Begin block 0x1c40a
    prev=[0xe4d], succ=[]
    =================================
    0x1c40b: STOP 

}

function acceptOwnership()() public {
    Begin block 0x4f7
    prev=[], succ=[0x4ff, 0x503]
    =================================
    0x4f8: v4f8 = CALLVALUE 
    0x4fa: v4fa = ISZERO v4f8
    0x4fb: v4fb(0x503) = CONST 
    0x4fe: JUMPI v4fb(0x503), v4fa

    Begin block 0x4ff
    prev=[0x4f7], succ=[]
    =================================
    0x4ff: v4ff(0x0) = CONST 
    0x502: REVERT v4ff(0x0), v4ff(0x0)

    Begin block 0x503
    prev=[0x4f7], succ=[0xe66]
    =================================
    0x505: v505(0x1c42b) = CONST 
    0x508: v508(0xe66) = CONST 
    0x50b: JUMP v508(0xe66)

    Begin block 0xe66
    prev=[0x503], succ=[0xe79, 0xe7d]
    =================================
    0xe67: ve67(0x1) = CONST 
    0xe69: ve69 = SLOAD ve67(0x1)
    0xe6a: ve6a(0x1) = CONST 
    0xe6c: ve6c(0x1) = CONST 
    0xe6e: ve6e(0xa0) = CONST 
    0xe70: ve70(0x10000000000000000000000000000000000000000) = SHL ve6e(0xa0), ve6c(0x1)
    0xe71: ve71(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve70(0x10000000000000000000000000000000000000000), ve6a(0x1)
    0xe72: ve72 = AND ve71(0xffffffffffffffffffffffffffffffffffffffff), ve69
    0xe73: ve73 = CALLER 
    0xe74: ve74 = EQ ve73, ve72
    0xe75: ve75(0xe7d) = CONST 
    0xe78: JUMPI ve75(0xe7d), ve74

    Begin block 0xe79
    prev=[0xe66], succ=[]
    =================================
    0xe79: ve79(0x0) = CONST 
    0xe7c: REVERT ve79(0x0), ve79(0x0)

    Begin block 0xe7d
    prev=[0xe66], succ=[0x1c42b]
    =================================
    0xe7e: ve7e(0x1) = CONST 
    0xe80: ve80 = SLOAD ve7e(0x1)
    0xe81: ve81(0x0) = CONST 
    0xe84: ve84 = SLOAD ve81(0x0)
    0xe85: ve85(0x40) = CONST 
    0xe87: ve87 = MLOAD ve85(0x40)
    0xe88: ve88(0x1) = CONST 
    0xe8a: ve8a(0x1) = CONST 
    0xe8c: ve8c(0xa0) = CONST 
    0xe8e: ve8e(0x10000000000000000000000000000000000000000) = SHL ve8c(0xa0), ve8a(0x1)
    0xe8f: ve8f(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve8e(0x10000000000000000000000000000000000000000), ve88(0x1)
    0xe92: ve92 = AND ve8f(0xffffffffffffffffffffffffffffffffffffffff), ve80
    0xe96: ve96 = AND ve84, ve8f(0xffffffffffffffffffffffffffffffffffffffff)
    0xe98: ve98(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xeba: LOG3 ve87, ve81(0x0), ve98(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), ve96, ve92
    0xebb: vebb(0x1) = CONST 
    0xebe: vebe = SLOAD vebb(0x1)
    0xebf: vebf(0x0) = CONST 
    0xec2: vec2 = SLOAD vebf(0x0)
    0xec3: vec3(0x1) = CONST 
    0xec5: vec5(0x1) = CONST 
    0xec7: vec7(0xa0) = CONST 
    0xec9: vec9(0x10000000000000000000000000000000000000000) = SHL vec7(0xa0), vec5(0x1)
    0xeca: veca(0xffffffffffffffffffffffffffffffffffffffff) = SUB vec9(0x10000000000000000000000000000000000000000), vec3(0x1)
    0xecb: vecb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT veca(0xffffffffffffffffffffffffffffffffffffffff)
    0xece: vece = AND vecb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vec2
    0xecf: vecf(0x1) = CONST 
    0xed1: ved1(0x1) = CONST 
    0xed3: ved3(0xa0) = CONST 
    0xed5: ved5(0x10000000000000000000000000000000000000000) = SHL ved3(0xa0), ved1(0x1)
    0xed6: ved6(0xffffffffffffffffffffffffffffffffffffffff) = SUB ved5(0x10000000000000000000000000000000000000000), vecf(0x1)
    0xed8: ved8 = AND vebe, ved6(0xffffffffffffffffffffffffffffffffffffffff)
    0xed9: ved9 = OR ved8, vece
    0xedc: SSTORE vebf(0x0), ved9
    0xedd: vedd = AND vecb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vebe
    0xedf: SSTORE vebb(0x1), vedd
    0xee0: JUMP v505(0x1c42b)

    Begin block 0x1c42b
    prev=[0xe7d], succ=[]
    =================================
    0x1c42c: STOP 

}

function sTot()() public {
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
    prev=[0x50c], succ=[0xee1]
    =================================
    0x51a: v51a(0x1c44c) = CONST 
    0x51d: v51d(0xee1) = CONST 
    0x520: JUMP v51d(0xee1)

    Begin block 0xee1
    prev=[0x518], succ=[0x1c44c]
    =================================
    0xee2: vee2(0x10) = CONST 
    0xee4: vee4 = SLOAD vee2(0x10)
    0xee6: JUMP v51a(0x1c44c)

    Begin block 0x1c44c
    prev=[0xee1], succ=[]
    =================================
    0x1c44d: v1c44d(0x40) = CONST 
    0x1c450: v1c450 = MLOAD v1c44d(0x40)
    0x1c453: MSTORE v1c450, vee4
    0x1c454: v1c454 = MLOAD v1c44d(0x40)
    0x1c458: v1c458 = SUB v1c450, v1c454
    0x1c459: v1c459(0x20) = CONST 
    0x1c45b: v1c45b = ADD v1c459(0x20), v1c458
    0x1c45d: RETURN v1c454, v1c45b

}

function owner()() public {
    Begin block 0x521
    prev=[], succ=[0x529, 0x52d]
    =================================
    0x522: v522 = CALLVALUE 
    0x524: v524 = ISZERO v522
    0x525: v525(0x52d) = CONST 
    0x528: JUMPI v525(0x52d), v524

    Begin block 0x529
    prev=[0x521], succ=[]
    =================================
    0x529: v529(0x0) = CONST 
    0x52c: REVERT v529(0x0), v529(0x0)

    Begin block 0x52d
    prev=[0x521], succ=[0xee7]
    =================================
    0x52f: v52f(0x1c47d) = CONST 
    0x532: v532(0xee7) = CONST 
    0x535: JUMP v532(0xee7)

    Begin block 0xee7
    prev=[0x52d], succ=[0x1c47d]
    =================================
    0xee8: vee8(0x0) = CONST 
    0xeea: veea = SLOAD vee8(0x0)
    0xeeb: veeb(0x1) = CONST 
    0xeed: veed(0x1) = CONST 
    0xeef: veef(0xa0) = CONST 
    0xef1: vef1(0x10000000000000000000000000000000000000000) = SHL veef(0xa0), veed(0x1)
    0xef2: vef2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vef1(0x10000000000000000000000000000000000000000), veeb(0x1)
    0xef3: vef3 = AND vef2(0xffffffffffffffffffffffffffffffffffffffff), veea
    0xef5: JUMP v52f(0x1c47d)

    Begin block 0x1c47d
    prev=[0xee7], succ=[]
    =================================
    0x1c47e: v1c47e(0x40) = CONST 
    0x1c481: v1c481 = MLOAD v1c47e(0x40)
    0x1c482: v1c482(0x1) = CONST 
    0x1c484: v1c484(0x1) = CONST 
    0x1c486: v1c486(0xa0) = CONST 
    0x1c488: v1c488(0x10000000000000000000000000000000000000000) = SHL v1c486(0xa0), v1c484(0x1)
    0x1c489: v1c489(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c488(0x10000000000000000000000000000000000000000), v1c482(0x1)
    0x1c48c: v1c48c = AND vef3, v1c489(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c48e: MSTORE v1c481, v1c48c
    0x1c48f: v1c48f = MLOAD v1c47e(0x40)
    0x1c493: v1c493 = SUB v1c481, v1c48f
    0x1c494: v1c494(0x20) = CONST 
    0x1c496: v1c496 = ADD v1c494(0x20), v1c493
    0x1c498: RETURN v1c48f, v1c496

}

function sSBlock()() public {
    Begin block 0x552
    prev=[], succ=[0x55a, 0x55e]
    =================================
    0x553: v553 = CALLVALUE 
    0x555: v555 = ISZERO v553
    0x556: v556(0x55e) = CONST 
    0x559: JUMPI v556(0x55e), v555

    Begin block 0x55a
    prev=[0x552], succ=[]
    =================================
    0x55a: v55a(0x0) = CONST 
    0x55d: REVERT v55a(0x0), v55a(0x0)

    Begin block 0x55e
    prev=[0x552], succ=[0xef6]
    =================================
    0x560: v560(0x1c4b8) = CONST 
    0x563: v563(0xef6) = CONST 
    0x566: JUMP v563(0xef6)

    Begin block 0xef6
    prev=[0x55e], succ=[0x1c4b8]
    =================================
    0xef7: vef7(0xd) = CONST 
    0xef9: vef9 = SLOAD vef7(0xd)
    0xefb: JUMP v560(0x1c4b8)

    Begin block 0x1c4b8
    prev=[0xef6], succ=[]
    =================================
    0x1c4b9: v1c4b9(0x40) = CONST 
    0x1c4bc: v1c4bc = MLOAD v1c4b9(0x40)
    0x1c4bf: MSTORE v1c4bc, vef9
    0x1c4c0: v1c4c0 = MLOAD v1c4b9(0x40)
    0x1c4c4: v1c4c4 = SUB v1c4bc, v1c4c0
    0x1c4c5: v1c4c5(0x20) = CONST 
    0x1c4c7: v1c4c7 = ADD v1c4c5(0x20), v1c4c4
    0x1c4c9: RETURN v1c4c0, v1c4c7

}

function symbol()() public {
    Begin block 0x567
    prev=[], succ=[0x56f, 0x573]
    =================================
    0x568: v568 = CALLVALUE 
    0x56a: v56a = ISZERO v568
    0x56b: v56b(0x573) = CONST 
    0x56e: JUMPI v56b(0x573), v56a

    Begin block 0x56f
    prev=[0x567], succ=[]
    =================================
    0x56f: v56f(0x0) = CONST 
    0x572: REVERT v56f(0x0), v56f(0x0)

    Begin block 0x573
    prev=[0x567], succ=[0x1c4e9]
    =================================
    0x575: v575(0x1c4e9) = CONST 
    0x578: v578(0xefc) = CONST 
    0x57b: v57b_0, v57b_1 = CALLPRIVATE v578(0xefc), v575(0x1c4e9)

    Begin block 0x1c4e9
    prev=[0x573], succ=[0x2630x567]
    =================================
    0x1c4ea: v1c4ea(0x40) = CONST 
    0x1c4ed: v1c4ed = MLOAD v1c4ea(0x40)
    0x1c4ee: v1c4ee(0x20) = CONST 
    0x1c4f2: MSTORE v1c4ed, v1c4ee(0x20)
    0x1c4f4: v1c4f4 = MLOAD v57b_0
    0x1c4f7: v1c4f7 = ADD v1c4ed, v1c4ee(0x20)
    0x1c4f8: MSTORE v1c4f7, v1c4f4
    0x1c4fa: v1c4fa = MLOAD v57b_0
    0x1c501: v1c501 = ADD v1c4ed, v1c4ea(0x40)
    0x1c504: v1c504 = ADD v57b_0, v1c4ee(0x20)
    0x1c509: v1c509(0x0) = CONST 
    0x1e788: v1e788(0x263) = CONST 
    0x1e7a8: JUMP v1e788(0x263)

    Begin block 0x2630x567
    prev=[0x1c4e9, 0x26c0x567], succ=[0x27b0x567, 0x26c0x567]
    =================================
    0x2630x567_0x0: v263567_0 = PHI v1c509(0x0), v567276
    0x2660x567: v567266 = LT v263567_0, v1c4fa
    0x2670x567: v567267 = ISZERO v567266
    0x2680x567: v567268(0x27b) = CONST 
    0x26b0x567: JUMPI v567268(0x27b), v567267

    Begin block 0x27b0x567
    prev=[0x2630x567], succ=[0x2a80x567, 0x28f0x567]
    =================================
    0x2840x567: v567284 = ADD v1c4fa, v1c501
    0x2860x567: v567286(0x1f) = CONST 
    0x2880x567: v567288 = AND v567286(0x1f), v1c4fa
    0x28a0x567: v56728a = ISZERO v567288
    0x28b0x567: v56728b(0x2a8) = CONST 
    0x28e0x567: JUMPI v56728b(0x2a8), v56728a

    Begin block 0x2a80x567
    prev=[0x27b0x567, 0x28f0x567], succ=[]
    =================================
    0x2a80x567_0x1: v2a8567_1 = PHI v5672a5, v567284
    0x2ae0x567: v5672ae(0x40) = CONST 
    0x2b00x567: v5672b0 = MLOAD v5672ae(0x40)
    0x2b30x567: v5672b3 = SUB v2a8567_1, v5672b0
    0x2b50x567: RETURN v5672b0, v5672b3

    Begin block 0x28f0x567
    prev=[0x27b0x567], succ=[0x2a80x567]
    =================================
    0x2910x567: v567291 = SUB v567284, v567288
    0x2930x567: v567293 = MLOAD v567291
    0x2940x567: v567294(0x1) = CONST 
    0x2970x567: v567297(0x20) = CONST 
    0x2990x567: v567299 = SUB v567297(0x20), v567288
    0x29a0x567: v56729a(0x100) = CONST 
    0x29d0x567: v56729d = EXP v56729a(0x100), v567299
    0x29e0x567: v56729e = SUB v56729d, v567294(0x1)
    0x29f0x567: v56729f = NOT v56729e
    0x2a00x567: v5672a0 = AND v56729f, v567293
    0x2a20x567: MSTORE v567291, v5672a0
    0x2a30x567: v5672a3(0x20) = CONST 
    0x2a50x567: v5672a5 = ADD v5672a3(0x20), v567291
    0x2ee00x567: v5672ee0(0x2a8) = CONST 
    0x2f000x567: JUMP v5672ee0(0x2a8)

    Begin block 0x26c0x567
    prev=[0x2630x567], succ=[0x2630x567]
    =================================
    0x26c0x567_0x0: v26c567_0 = PHI v1c509(0x0), v567276
    0x26e0x567: v56726e = ADD v26c567_0, v1c504
    0x26f0x567: v56726f = MLOAD v56726e
    0x2720x567: v567272 = ADD v26c567_0, v1c501
    0x2730x567: MSTORE v567272, v56726f
    0x2740x567: v567274(0x20) = CONST 
    0x2760x567: v567276 = ADD v567274(0x20), v26c567_0
    0x2770x567: v567277(0x263) = CONST 
    0x27a0x567: JUMP v567277(0x263)

}

function sChunk()() public {
    Begin block 0x57c
    prev=[], succ=[0x584, 0x588]
    =================================
    0x57d: v57d = CALLVALUE 
    0x57f: v57f = ISZERO v57d
    0x580: v580(0x588) = CONST 
    0x583: JUMPI v580(0x588), v57f

    Begin block 0x584
    prev=[0x57c], succ=[]
    =================================
    0x584: v584(0x0) = CONST 
    0x587: REVERT v584(0x0), v584(0x0)

    Begin block 0x588
    prev=[0x57c], succ=[0xf54]
    =================================
    0x58a: v58a(0x1e7c8) = CONST 
    0x58d: v58d(0xf54) = CONST 
    0x590: JUMP v58d(0xf54)

    Begin block 0xf54
    prev=[0x588], succ=[0x1e7c8]
    =================================
    0xf55: vf55(0x11) = CONST 
    0xf57: vf57 = SLOAD vf55(0x11)
    0xf59: JUMP v58a(0x1e7c8)

    Begin block 0x1e7c8
    prev=[0xf54], succ=[]
    =================================
    0x1e7c9: v1e7c9(0x40) = CONST 
    0x1e7cc: v1e7cc = MLOAD v1e7c9(0x40)
    0x1e7cf: MSTORE v1e7cc, vf57
    0x1e7d0: v1e7d0 = MLOAD v1e7c9(0x40)
    0x1e7d4: v1e7d4 = SUB v1e7cc, v1e7d0
    0x1e7d5: v1e7d5(0x20) = CONST 
    0x1e7d7: v1e7d7 = ADD v1e7d5(0x20), v1e7d4
    0x1e7d9: RETURN v1e7d0, v1e7d7

}

function aEBlock()() public {
    Begin block 0x591
    prev=[], succ=[0x599, 0x59d]
    =================================
    0x592: v592 = CALLVALUE 
    0x594: v594 = ISZERO v592
    0x595: v595(0x59d) = CONST 
    0x598: JUMPI v595(0x59d), v594

    Begin block 0x599
    prev=[0x591], succ=[]
    =================================
    0x599: v599(0x0) = CONST 
    0x59c: REVERT v599(0x0), v599(0x0)

    Begin block 0x59d
    prev=[0x591], succ=[0xf5a]
    =================================
    0x59f: v59f(0x1e7f9) = CONST 
    0x5a2: v5a2(0xf5a) = CONST 
    0x5a5: JUMP v5a2(0xf5a)

    Begin block 0xf5a
    prev=[0x59d], succ=[0x1e7f9]
    =================================
    0xf5b: vf5b(0x9) = CONST 
    0xf5d: vf5d = SLOAD vf5b(0x9)
    0xf5f: JUMP v59f(0x1e7f9)

    Begin block 0x1e7f9
    prev=[0xf5a], succ=[]
    =================================
    0x1e7fa: v1e7fa(0x40) = CONST 
    0x1e7fd: v1e7fd = MLOAD v1e7fa(0x40)
    0x1e800: MSTORE v1e7fd, vf5d
    0x1e801: v1e801 = MLOAD v1e7fa(0x40)
    0x1e805: v1e805 = SUB v1e7fd, v1e801
    0x1e806: v1e806(0x20) = CONST 
    0x1e808: v1e808 = ADD v1e806(0x20), v1e805
    0x1e80a: RETURN v1e801, v1e808

}

function transfer(address,uint256)() public {
    Begin block 0x5a6
    prev=[], succ=[0x5ae, 0x5b2]
    =================================
    0x5a7: v5a7 = CALLVALUE 
    0x5a9: v5a9 = ISZERO v5a7
    0x5aa: v5aa(0x5b2) = CONST 
    0x5ad: JUMPI v5aa(0x5b2), v5a9

    Begin block 0x5ae
    prev=[0x5a6], succ=[]
    =================================
    0x5ae: v5ae(0x0) = CONST 
    0x5b1: REVERT v5ae(0x0), v5ae(0x0)

    Begin block 0x5b2
    prev=[0x5a6], succ=[0x5c5, 0x5c9]
    =================================
    0x5b4: v5b4(0x1e82a) = CONST 
    0x5b7: v5b7(0x4) = CONST 
    0x5ba: v5ba = CALLDATASIZE 
    0x5bb: v5bb = SUB v5ba, v5b7(0x4)
    0x5bc: v5bc(0x40) = CONST 
    0x5bf: v5bf = LT v5bb, v5bc(0x40)
    0x5c0: v5c0 = ISZERO v5bf
    0x5c1: v5c1(0x5c9) = CONST 
    0x5c4: JUMPI v5c1(0x5c9), v5c0

    Begin block 0x5c5
    prev=[0x5b2], succ=[]
    =================================
    0x5c5: v5c5(0x0) = CONST 
    0x5c8: REVERT v5c5(0x0), v5c5(0x0)

    Begin block 0x5c9
    prev=[0x5b2], succ=[0xf60]
    =================================
    0x5cb: v5cb(0x1) = CONST 
    0x5cd: v5cd(0x1) = CONST 
    0x5cf: v5cf(0xa0) = CONST 
    0x5d1: v5d1(0x10000000000000000000000000000000000000000) = SHL v5cf(0xa0), v5cd(0x1)
    0x5d2: v5d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d1(0x10000000000000000000000000000000000000000), v5cb(0x1)
    0x5d4: v5d4 = CALLDATALOAD v5b7(0x4)
    0x5d5: v5d5 = AND v5d4, v5d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d7: v5d7(0x20) = CONST 
    0x5d9: v5d9 = ADD v5d7(0x20), v5b7(0x4)
    0x5da: v5da = CALLDATALOAD v5d9
    0x5db: v5db(0xf60) = CONST 
    0x5de: JUMP v5db(0xf60)

    Begin block 0xf60
    prev=[0x5c9], succ=[0xf80]
    =================================
    0xf61: vf61 = CALLER 
    0xf62: vf62(0x0) = CONST 
    0xf66: MSTORE vf62(0x0), vf61
    0xf67: vf67(0x6) = CONST 
    0xf69: vf69(0x20) = CONST 
    0xf6b: MSTORE vf69(0x20), vf67(0x6)
    0xf6c: vf6c(0x40) = CONST 
    0xf6f: vf6f = SHA3 vf62(0x0), vf6c(0x40)
    0xf70: vf70 = SLOAD vf6f
    0xf71: vf71(0xf80) = CONST 
    0xf76: vf76(0xffffffff) = CONST 
    0xf7b: vf7b(0x11e7) = CONST 
    0xf7e: vf7e(0x11e7) = AND vf7b(0x11e7), vf76(0xffffffff)
    0xf7f: vf7f_0 = CALLPRIVATE vf7e(0x11e7), v5da, vf70, vf71(0xf80)

    Begin block 0xf80
    prev=[0xf60], succ=[0xfb2]
    =================================
    0xf81: vf81 = CALLER 
    0xf82: vf82(0x0) = CONST 
    0xf86: MSTORE vf82(0x0), vf81
    0xf87: vf87(0x6) = CONST 
    0xf89: vf89(0x20) = CONST 
    0xf8b: MSTORE vf89(0x20), vf87(0x6)
    0xf8c: vf8c(0x40) = CONST 
    0xf90: vf90 = SHA3 vf82(0x0), vf8c(0x40)
    0xf94: SSTORE vf90, vf7f_0
    0xf95: vf95(0x1) = CONST 
    0xf97: vf97(0x1) = CONST 
    0xf99: vf99(0xa0) = CONST 
    0xf9b: vf9b(0x10000000000000000000000000000000000000000) = SHL vf99(0xa0), vf97(0x1)
    0xf9c: vf9c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf9b(0x10000000000000000000000000000000000000000), vf95(0x1)
    0xf9e: vf9e = AND v5d5, vf9c(0xffffffffffffffffffffffffffffffffffffffff)
    0xfa0: MSTORE vf82(0x0), vf9e
    0xfa1: vfa1 = SHA3 vf82(0x0), vf8c(0x40)
    0xfa2: vfa2 = SLOAD vfa1
    0xfa3: vfa3(0xfb2) = CONST 
    0xfa8: vfa8(0xffffffff) = CONST 
    0xfad: vfad(0x11fc) = CONST 
    0xfb0: vfb0(0x11fc) = AND vfad(0x11fc), vfa8(0xffffffff)
    0xfb1: vfb1_0 = CALLPRIVATE vfb0(0x11fc), v5da, vfa2, vfa3(0xfb2)

    Begin block 0xfb2
    prev=[0xf80], succ=[0x1e82a]
    =================================
    0xfb3: vfb3(0x1) = CONST 
    0xfb5: vfb5(0x1) = CONST 
    0xfb7: vfb7(0xa0) = CONST 
    0xfb9: vfb9(0x10000000000000000000000000000000000000000) = SHL vfb7(0xa0), vfb5(0x1)
    0xfba: vfba(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfb9(0x10000000000000000000000000000000000000000), vfb3(0x1)
    0xfbc: vfbc = AND v5d5, vfba(0xffffffffffffffffffffffffffffffffffffffff)
    0xfbd: vfbd(0x0) = CONST 
    0xfc1: MSTORE vfbd(0x0), vfbc
    0xfc2: vfc2(0x6) = CONST 
    0xfc4: vfc4(0x20) = CONST 
    0xfc8: MSTORE vfc4(0x20), vfc2(0x6)
    0xfc9: vfc9(0x40) = CONST 
    0xfce: vfce = SHA3 vfbd(0x0), vfc9(0x40)
    0xfd2: SSTORE vfce, vfb1_0
    0xfd4: vfd4 = MLOAD vfc9(0x40)
    0xfd7: MSTORE vfd4, v5da
    0xfd9: vfd9 = MLOAD vfc9(0x40)
    0xfdc: vfdc = CALLER 
    0xfde: vfde(0x0) = CONST 
    0xfe1: vfe1 = MLOAD vfde(0x0)
    0xfe2: vfe2(0x20) = CONST 
    0xfe4: vfe4(0x120d) = CONST 
    0xfec: MSTORE vfde(0x0), vfe1
    0xff0: vff0 = SUB vfd4, vfd9
    0xff3: vff3 = ADD vfc4(0x20), vff0
    0xff5: LOG3 vfd9, vff3, v6cddc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vfdc, vfbc
    0xff7: vff7(0x1) = CONST 
    0xffd: JUMP v5b4(0x1e82a)
    0x6cddc: v6cddc(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1e82a
    prev=[0xfb2], succ=[]
    =================================
    0x1e82b: v1e82b(0x40) = CONST 
    0x1e82e: v1e82e = MLOAD v1e82b(0x40)
    0x1e830: v1e830 = ISZERO vff7(0x1)
    0x1e831: v1e831 = ISZERO v1e830
    0x1e833: MSTORE v1e82e, v1e831
    0x1e834: v1e834 = MLOAD v1e82b(0x40)
    0x1e838: v1e838 = SUB v1e82e, v1e834
    0x1e839: v1e839(0x20) = CONST 
    0x1e83b: v1e83b = ADD v1e839(0x20), v1e838
    0x1e83d: RETURN v1e834, v1e83b

}

function sCap()() public {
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
    prev=[0x5df], succ=[0xffe]
    =================================
    0x5ed: v5ed(0x1e85d) = CONST 
    0x5f0: v5f0(0xffe) = CONST 
    0x5f3: JUMP v5f0(0xffe)

    Begin block 0xffe
    prev=[0x5eb], succ=[0x1e85d]
    =================================
    0xfff: vfff(0xf) = CONST 
    0x1001: v1001 = SLOAD vfff(0xf)
    0x1003: JUMP v5ed(0x1e85d)

    Begin block 0x1e85d
    prev=[0xffe], succ=[]
    =================================
    0x1e85e: v1e85e(0x40) = CONST 
    0x1e861: v1e861 = MLOAD v1e85e(0x40)
    0x1e864: MSTORE v1e861, v1001
    0x1e865: v1e865 = MLOAD v1e85e(0x40)
    0x1e869: v1e869 = SUB v1e861, v1e865
    0x1e86a: v1e86a(0x20) = CONST 
    0x1e86c: v1e86c = ADD v1e86a(0x20), v1e869
    0x1e86e: RETURN v1e865, v1e86c

}

function aCap()() public {
    Begin block 0x5f4
    prev=[], succ=[0x5fc, 0x600]
    =================================
    0x5f5: v5f5 = CALLVALUE 
    0x5f7: v5f7 = ISZERO v5f5
    0x5f8: v5f8(0x600) = CONST 
    0x5fb: JUMPI v5f8(0x600), v5f7

    Begin block 0x5fc
    prev=[0x5f4], succ=[]
    =================================
    0x5fc: v5fc(0x0) = CONST 
    0x5ff: REVERT v5fc(0x0), v5fc(0x0)

    Begin block 0x600
    prev=[0x5f4], succ=[0x1004]
    =================================
    0x602: v602(0x1e88e) = CONST 
    0x605: v605(0x1004) = CONST 
    0x608: JUMP v605(0x1004)

    Begin block 0x1004
    prev=[0x600], succ=[0x1e88e]
    =================================
    0x1005: v1005(0xa) = CONST 
    0x1007: v1007 = SLOAD v1005(0xa)
    0x1009: JUMP v602(0x1e88e)

    Begin block 0x1e88e
    prev=[0x1004], succ=[]
    =================================
    0x1e88f: v1e88f(0x40) = CONST 
    0x1e892: v1e892 = MLOAD v1e88f(0x40)
    0x1e895: MSTORE v1e892, v1007
    0x1e896: v1e896 = MLOAD v1e88f(0x40)
    0x1e89a: v1e89a = SUB v1e892, v1e896
    0x1e89b: v1e89b(0x20) = CONST 
    0x1e89d: v1e89d = ADD v1e89b(0x20), v1e89a
    0x1e89f: RETURN v1e896, v1e89d

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x609
    prev=[], succ=[0x611, 0x615]
    =================================
    0x60a: v60a = CALLVALUE 
    0x60c: v60c = ISZERO v60a
    0x60d: v60d(0x615) = CONST 
    0x610: JUMPI v60d(0x615), v60c

    Begin block 0x611
    prev=[0x609], succ=[]
    =================================
    0x611: v611(0x0) = CONST 
    0x614: REVERT v611(0x0), v611(0x0)

    Begin block 0x615
    prev=[0x609], succ=[0x628, 0x62c]
    =================================
    0x617: v617(0x1e8bf) = CONST 
    0x61a: v61a(0x4) = CONST 
    0x61d: v61d = CALLDATASIZE 
    0x61e: v61e = SUB v61d, v61a(0x4)
    0x61f: v61f(0x60) = CONST 
    0x622: v622 = LT v61e, v61f(0x60)
    0x623: v623 = ISZERO v622
    0x624: v624(0x62c) = CONST 
    0x627: JUMPI v624(0x62c), v623

    Begin block 0x628
    prev=[0x615], succ=[]
    =================================
    0x628: v628(0x0) = CONST 
    0x62b: REVERT v628(0x0), v628(0x0)

    Begin block 0x62c
    prev=[0x615], succ=[0x658, 0x65c]
    =================================
    0x62d: v62d(0x1) = CONST 
    0x62f: v62f(0x1) = CONST 
    0x631: v631(0xa0) = CONST 
    0x633: v633(0x10000000000000000000000000000000000000000) = SHL v631(0xa0), v62f(0x1)
    0x634: v634(0xffffffffffffffffffffffffffffffffffffffff) = SUB v633(0x10000000000000000000000000000000000000000), v62d(0x1)
    0x636: v636 = CALLDATALOAD v61a(0x4)
    0x637: v637 = AND v636, v634(0xffffffffffffffffffffffffffffffffffffffff)
    0x639: v639(0x20) = CONST 
    0x63c: v63c = ADD v61a(0x4), v639(0x20)
    0x63d: v63d = CALLDATALOAD v63c
    0x640: v640 = ADD v61a(0x4), v61e
    0x642: v642(0x60) = CONST 
    0x645: v645 = ADD v61a(0x4), v642(0x60)
    0x646: v646(0x40) = CONST 
    0x649: v649 = ADD v61a(0x4), v646(0x40)
    0x64a: v64a = CALLDATALOAD v649
    0x64b: v64b(0x100000000) = CONST 
    0x652: v652 = GT v64a, v64b(0x100000000)
    0x653: v653 = ISZERO v652
    0x654: v654(0x65c) = CONST 
    0x657: JUMPI v654(0x65c), v653

    Begin block 0x658
    prev=[0x62c], succ=[]
    =================================
    0x658: v658(0x0) = CONST 
    0x65b: REVERT v658(0x0), v658(0x0)

    Begin block 0x65c
    prev=[0x62c], succ=[0x66a, 0x66e]
    =================================
    0x65e: v65e = ADD v61a(0x4), v64a
    0x660: v660(0x20) = CONST 
    0x663: v663 = ADD v65e, v660(0x20)
    0x664: v664 = GT v663, v640
    0x665: v665 = ISZERO v664
    0x666: v666(0x66e) = CONST 
    0x669: JUMPI v666(0x66e), v665

    Begin block 0x66a
    prev=[0x65c], succ=[]
    =================================
    0x66a: v66a(0x0) = CONST 
    0x66d: REVERT v66a(0x0), v66a(0x0)

    Begin block 0x66e
    prev=[0x65c], succ=[0x68c, 0x690]
    =================================
    0x670: v670 = CALLDATALOAD v65e
    0x672: v672(0x20) = CONST 
    0x674: v674 = ADD v672(0x20), v65e
    0x677: v677(0x1) = CONST 
    0x67a: v67a = MUL v670, v677(0x1)
    0x67c: v67c = ADD v674, v67a
    0x67d: v67d = GT v67c, v640
    0x67e: v67e(0x100000000) = CONST 
    0x685: v685 = GT v670, v67e(0x100000000)
    0x686: v686 = OR v685, v67d
    0x687: v687 = ISZERO v686
    0x688: v688(0x690) = CONST 
    0x68b: JUMPI v688(0x690), v687

    Begin block 0x68c
    prev=[0x66e], succ=[]
    =================================
    0x68c: v68c(0x0) = CONST 
    0x68f: REVERT v68c(0x0), v68c(0x0)

    Begin block 0x690
    prev=[0x66e], succ=[0x100a]
    =================================
    0x695: v695(0x1f) = CONST 
    0x697: v697 = ADD v695(0x1f), v670
    0x698: v698(0x20) = CONST 
    0x69c: v69c = DIV v697, v698(0x20)
    0x69d: v69d = MUL v69c, v698(0x20)
    0x69e: v69e(0x20) = CONST 
    0x6a0: v6a0 = ADD v69e(0x20), v69d
    0x6a1: v6a1(0x40) = CONST 
    0x6a3: v6a3 = MLOAD v6a1(0x40)
    0x6a6: v6a6 = ADD v6a3, v6a0
    0x6a7: v6a7(0x40) = CONST 
    0x6a9: MSTORE v6a7(0x40), v6a6
    0x6b1: MSTORE v6a3, v670
    0x6b2: v6b2(0x20) = CONST 
    0x6b4: v6b4 = ADD v6b2(0x20), v6a3
    0x6ba: CALLDATACOPY v6b4, v674, v670
    0x6bb: v6bb(0x0) = CONST 
    0x6be: v6be = ADD v6b4, v670
    0x6c2: MSTORE v6be, v6bb(0x0)
    0x6c7: v6c7(0x100a) = CONST 
    0x6d0: JUMP v6c7(0x100a)

    Begin block 0x100a
    prev=[0x690], succ=[0x10c9]
    =================================
    0x100b: v100b = CALLER 
    0x100c: v100c(0x0) = CONST 
    0x1010: MSTORE v100c(0x0), v100b
    0x1011: v1011(0x7) = CONST 
    0x1013: v1013(0x20) = CONST 
    0x1017: MSTORE v1013(0x20), v1011(0x7)
    0x1018: v1018(0x40) = CONST 
    0x101c: v101c = SHA3 v100c(0x0), v1018(0x40)
    0x101d: v101d(0x1) = CONST 
    0x101f: v101f(0x1) = CONST 
    0x1021: v1021(0xa0) = CONST 
    0x1023: v1023(0x10000000000000000000000000000000000000000) = SHL v1021(0xa0), v101f(0x1)
    0x1024: v1024(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1023(0x10000000000000000000000000000000000000000), v101d(0x1)
    0x1026: v1026 = AND v637, v1024(0xffffffffffffffffffffffffffffffffffffffff)
    0x1029: MSTORE v100c(0x0), v1026
    0x102c: MSTORE v1013(0x20), v101c
    0x102f: v102f = SHA3 v100c(0x0), v1018(0x40)
    0x1032: SSTORE v102f, v63d
    0x1034: v1034 = MLOAD v1018(0x40)
    0x1037: MSTORE v1034, v63d
    0x1039: v1039 = MLOAD v1018(0x40)
    0x1040: v1040(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1064: v1064 = SUB v1034, v1039
    0x1065: v1065 = ADD v1064, v1013(0x20)
    0x1067: LOG3 v1039, v1065, v1040(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v100b, v1026
    0x1068: v1068(0x40) = CONST 
    0x106a: v106a = MLOAD v1068(0x40)
    0x106b: v106b(0x8f4ffcb1) = CONST 
    0x1070: v1070(0xe0) = CONST 
    0x1072: v1072(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = SHL v1070(0xe0), v106b(0x8f4ffcb1)
    0x1074: MSTORE v106a, v1072(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x1075: v1075 = CALLER 
    0x1076: v1076(0x4) = CONST 
    0x1079: v1079 = ADD v106a, v1076(0x4)
    0x107c: MSTORE v1079, v1075
    0x107d: v107d(0x24) = CONST 
    0x1080: v1080 = ADD v106a, v107d(0x24)
    0x1083: MSTORE v1080, v63d
    0x1084: v1084 = ADDRESS 
    0x1085: v1085(0x44) = CONST 
    0x1088: v1088 = ADD v106a, v1085(0x44)
    0x108b: MSTORE v1088, v1084
    0x108c: v108c(0x80) = CONST 
    0x108e: v108e(0x64) = CONST 
    0x1091: v1091 = ADD v106a, v108e(0x64)
    0x1094: MSTORE v1091, v108c(0x80)
    0x1096: v1096 = MLOAD v6a3
    0x1097: v1097(0x84) = CONST 
    0x109a: v109a = ADD v106a, v1097(0x84)
    0x109b: MSTORE v109a, v1096
    0x109d: v109d = MLOAD v6a3
    0x109e: v109e(0x1) = CONST 
    0x10a0: v10a0(0x1) = CONST 
    0x10a2: v10a2(0xa0) = CONST 
    0x10a4: v10a4(0x10000000000000000000000000000000000000000) = SHL v10a2(0xa0), v10a0(0x1)
    0x10a5: v10a5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10a4(0x10000000000000000000000000000000000000000), v109e(0x1)
    0x10a7: v10a7 = AND v637, v10a5(0xffffffffffffffffffffffffffffffffffffffff)
    0x10a9: v10a9(0x8f4ffcb1) = CONST 
    0x10b9: v10b9(0xa4) = CONST 
    0x10bd: v10bd = ADD v106a, v10b9(0xa4)
    0x10bf: v10bf(0x20) = CONST 
    0x10c2: v10c2 = ADD v6a3, v10bf(0x20)
    0x10c7: v10c7(0x0) = CONST 
    0xc4e0: vc4e0(0x10c9) = CONST 
    0xc500: JUMP vc4e0(0x10c9)

    Begin block 0x10c9
    prev=[0x100a, 0x10d2], succ=[0x10d2, 0x10e1]
    =================================
    0x10c9_0x0: v10c9_0 = PHI v10c7(0x0), v10dc
    0x10cc: v10cc = LT v10c9_0, v109d
    0x10cd: v10cd = ISZERO v10cc
    0x10ce: v10ce(0x10e1) = CONST 
    0x10d1: JUMPI v10ce(0x10e1), v10cd

    Begin block 0x10d2
    prev=[0x10c9], succ=[0x10c9]
    =================================
    0x10d2_0x0: v10d2_0 = PHI v10c7(0x0), v10dc
    0x10d4: v10d4 = ADD v10d2_0, v10c2
    0x10d5: v10d5 = MLOAD v10d4
    0x10d8: v10d8 = ADD v10d2_0, v10bd
    0x10d9: MSTORE v10d8, v10d5
    0x10da: v10da(0x20) = CONST 
    0x10dc: v10dc = ADD v10da(0x20), v10d2_0
    0x10dd: v10dd(0x10c9) = CONST 
    0x10e0: JUMP v10dd(0x10c9)

    Begin block 0x10e1
    prev=[0x10c9], succ=[0x10f5, 0x110e]
    =================================
    0x10ea: v10ea = ADD v109d, v10bd
    0x10ec: v10ec(0x1f) = CONST 
    0x10ee: v10ee = AND v10ec(0x1f), v109d
    0x10f0: v10f0 = ISZERO v10ee
    0x10f1: v10f1(0x110e) = CONST 
    0x10f4: JUMPI v10f1(0x110e), v10f0

    Begin block 0x10f5
    prev=[0x10e1], succ=[0x110e]
    =================================
    0x10f7: v10f7 = SUB v10ea, v10ee
    0x10f9: v10f9 = MLOAD v10f7
    0x10fa: v10fa(0x1) = CONST 
    0x10fd: v10fd(0x20) = CONST 
    0x10ff: v10ff = SUB v10fd(0x20), v10ee
    0x1100: v1100(0x100) = CONST 
    0x1103: v1103 = EXP v1100(0x100), v10ff
    0x1104: v1104 = SUB v1103, v10fa(0x1)
    0x1105: v1105 = NOT v1104
    0x1106: v1106 = AND v1105, v10f9
    0x1108: MSTORE v10f7, v1106
    0x1109: v1109(0x20) = CONST 
    0x110b: v110b = ADD v1109(0x20), v10f7
    0xcee0: vcee0(0x110e) = CONST 
    0xcf00: JUMP vcee0(0x110e)

    Begin block 0x110e
    prev=[0x10e1, 0x10f5], succ=[0x112c, 0x1130]
    =================================
    0x110e_0x1: v110e_1 = PHI v10ea, v110b
    0x1117: v1117(0x0) = CONST 
    0x1119: v1119(0x40) = CONST 
    0x111b: v111b = MLOAD v1119(0x40)
    0x111e: v111e = SUB v110e_1, v111b
    0x1120: v1120(0x0) = CONST 
    0x1124: v1124 = EXTCODESIZE v10a7
    0x1125: v1125 = ISZERO v1124
    0x1127: v1127 = ISZERO v1125
    0x1128: v1128(0x1130) = CONST 
    0x112b: JUMPI v1128(0x1130), v1127

    Begin block 0x112c
    prev=[0x110e], succ=[]
    =================================
    0x112c: v112c(0x0) = CONST 
    0x112f: REVERT v112c(0x0), v112c(0x0)

    Begin block 0x1130
    prev=[0x110e], succ=[0x113b, 0x1144]
    =================================
    0x1132: v1132 = GAS 
    0x1133: v1133 = CALL v1132, v10a7, v1120(0x0), v111b, v111e, v111b, v1117(0x0)
    0x1134: v1134 = ISZERO v1133
    0x1136: v1136 = ISZERO v1134
    0x1137: v1137(0x1144) = CONST 
    0x113a: JUMPI v1137(0x1144), v1136

    Begin block 0x113b
    prev=[0x1130], succ=[]
    =================================
    0x113b: v113b = RETURNDATASIZE 
    0x113c: v113c(0x0) = CONST 
    0x113f: RETURNDATACOPY v113c(0x0), v113c(0x0), v113b
    0x1140: v1140 = RETURNDATASIZE 
    0x1141: v1141(0x0) = CONST 
    0x1143: REVERT v1141(0x0), v1140

    Begin block 0x1144
    prev=[0x1130], succ=[0x1e8bf]
    =================================
    0x1146: v1146(0x1) = CONST 
    0x1151: JUMP v617(0x1e8bf)

    Begin block 0x1e8bf
    prev=[0x1144], succ=[]
    =================================
    0x1e8c0: v1e8c0(0x40) = CONST 
    0x1e8c3: v1e8c3 = MLOAD v1e8c0(0x40)
    0x1e8c5: v1e8c5 = ISZERO v1146(0x1)
    0x1e8c6: v1e8c6 = ISZERO v1e8c5
    0x1e8c8: MSTORE v1e8c3, v1e8c6
    0x1e8c9: v1e8c9 = MLOAD v1e8c0(0x40)
    0x1e8cd: v1e8cd = SUB v1e8c3, v1e8c9
    0x1e8ce: v1e8ce(0x20) = CONST 
    0x1e8d0: v1e8d0 = ADD v1e8ce(0x20), v1e8cd
    0x1e8d2: RETURN v1e8c9, v1e8d0

}

function sEBlock()() public {
    Begin block 0x6d1
    prev=[], succ=[0x6d9, 0x6dd]
    =================================
    0x6d2: v6d2 = CALLVALUE 
    0x6d4: v6d4 = ISZERO v6d2
    0x6d5: v6d5(0x6dd) = CONST 
    0x6d8: JUMPI v6d5(0x6dd), v6d4

    Begin block 0x6d9
    prev=[0x6d1], succ=[]
    =================================
    0x6d9: v6d9(0x0) = CONST 
    0x6dc: REVERT v6d9(0x0), v6d9(0x0)

    Begin block 0x6dd
    prev=[0x6d1], succ=[0x1152]
    =================================
    0x6df: v6df(0x1e8f2) = CONST 
    0x6e2: v6e2(0x1152) = CONST 
    0x6e5: JUMP v6e2(0x1152)

    Begin block 0x1152
    prev=[0x6dd], succ=[0x1e8f2]
    =================================
    0x1153: v1153(0xe) = CONST 
    0x1155: v1155 = SLOAD v1153(0xe)
    0x1157: JUMP v6df(0x1e8f2)

    Begin block 0x1e8f2
    prev=[0x1152], succ=[]
    =================================
    0x1e8f3: v1e8f3(0x40) = CONST 
    0x1e8f6: v1e8f6 = MLOAD v1e8f3(0x40)
    0x1e8f9: MSTORE v1e8f6, v1155
    0x1e8fa: v1e8fa = MLOAD v1e8f3(0x40)
    0x1e8fe: v1e8fe = SUB v1e8f6, v1e8fa
    0x1e8ff: v1e8ff(0x20) = CONST 
    0x1e901: v1e901 = ADD v1e8ff(0x20), v1e8fe
    0x1e903: RETURN v1e8fa, v1e901

}

function newOwner()() public {
    Begin block 0x6e6
    prev=[], succ=[0x6ee, 0x6f2]
    =================================
    0x6e7: v6e7 = CALLVALUE 
    0x6e9: v6e9 = ISZERO v6e7
    0x6ea: v6ea(0x6f2) = CONST 
    0x6ed: JUMPI v6ea(0x6f2), v6e9

    Begin block 0x6ee
    prev=[0x6e6], succ=[]
    =================================
    0x6ee: v6ee(0x0) = CONST 
    0x6f1: REVERT v6ee(0x0), v6ee(0x0)

    Begin block 0x6f2
    prev=[0x6e6], succ=[0x1158]
    =================================
    0x6f4: v6f4(0x1e923) = CONST 
    0x6f7: v6f7(0x1158) = CONST 
    0x6fa: JUMP v6f7(0x1158)

    Begin block 0x1158
    prev=[0x6f2], succ=[0x1e923]
    =================================
    0x1159: v1159(0x1) = CONST 
    0x115b: v115b = SLOAD v1159(0x1)
    0x115c: v115c(0x1) = CONST 
    0x115e: v115e(0x1) = CONST 
    0x1160: v1160(0xa0) = CONST 
    0x1162: v1162(0x10000000000000000000000000000000000000000) = SHL v1160(0xa0), v115e(0x1)
    0x1163: v1163(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1162(0x10000000000000000000000000000000000000000), v115c(0x1)
    0x1164: v1164 = AND v1163(0xffffffffffffffffffffffffffffffffffffffff), v115b
    0x1166: JUMP v6f4(0x1e923)

    Begin block 0x1e923
    prev=[0x1158], succ=[]
    =================================
    0x1e924: v1e924(0x40) = CONST 
    0x1e927: v1e927 = MLOAD v1e924(0x40)
    0x1e928: v1e928(0x1) = CONST 
    0x1e92a: v1e92a(0x1) = CONST 
    0x1e92c: v1e92c(0xa0) = CONST 
    0x1e92e: v1e92e(0x10000000000000000000000000000000000000000) = SHL v1e92c(0xa0), v1e92a(0x1)
    0x1e92f: v1e92f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e92e(0x10000000000000000000000000000000000000000), v1e928(0x1)
    0x1e932: v1e932 = AND v1164, v1e92f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e934: MSTORE v1e927, v1e932
    0x1e935: v1e935 = MLOAD v1e924(0x40)
    0x1e939: v1e939 = SUB v1e927, v1e935
    0x1e93a: v1e93a(0x20) = CONST 
    0x1e93c: v1e93c = ADD v1e93a(0x20), v1e939
    0x1e93e: RETURN v1e935, v1e93c

}

function viewAirdrop()() public {
    Begin block 0x6fb
    prev=[], succ=[0x703, 0x707]
    =================================
    0x6fc: v6fc = CALLVALUE 
    0x6fe: v6fe = ISZERO v6fc
    0x6ff: v6ff(0x707) = CONST 
    0x702: JUMPI v6ff(0x707), v6fe

    Begin block 0x703
    prev=[0x6fb], succ=[]
    =================================
    0x703: v703(0x0) = CONST 
    0x706: REVERT v703(0x0), v703(0x0)

    Begin block 0x707
    prev=[0x6fb], succ=[0x1167]
    =================================
    0x709: v709(0x710) = CONST 
    0x70c: v70c(0x1167) = CONST 
    0x70f: JUMP v70c(0x1167)

    Begin block 0x1167
    prev=[0x707], succ=[0x710]
    =================================
    0x1168: v1168(0x8) = CONST 
    0x116a: v116a = SLOAD v1168(0x8)
    0x116b: v116b(0x9) = CONST 
    0x116d: v116d = SLOAD v116b(0x9)
    0x116e: v116e(0xa) = CONST 
    0x1170: v1170 = SLOAD v116e(0xa)
    0x1171: v1171(0xb) = CONST 
    0x1173: v1173 = SLOAD v1171(0xb)
    0x1174: v1174(0xc) = CONST 
    0x1176: v1176 = SLOAD v1174(0xc)
    0x117c: JUMP v709(0x710)

    Begin block 0x710
    prev=[0x1167], succ=[]
    =================================
    0x711: v711(0x40) = CONST 
    0x714: v714 = MLOAD v711(0x40)
    0x717: MSTORE v714, v116a
    0x718: v718(0x20) = CONST 
    0x71b: v71b = ADD v714, v718(0x20)
    0x71f: MSTORE v71b, v116d
    0x722: v722 = ADD v711(0x40), v714
    0x726: MSTORE v722, v1170
    0x727: v727(0x60) = CONST 
    0x72a: v72a = ADD v714, v727(0x60)
    0x72b: MSTORE v72a, v1173
    0x72c: v72c(0x80) = CONST 
    0x72f: v72f = ADD v714, v72c(0x80)
    0x730: MSTORE v72f, v1176
    0x731: v731 = MLOAD v711(0x40)
    0x735: v735 = SUB v714, v731
    0x736: v736(0xa0) = CONST 
    0x738: v738 = ADD v736(0xa0), v735
    0x73a: RETURN v731, v738

}

function allowance(address,address)() public {
    Begin block 0x73b
    prev=[], succ=[0x743, 0x747]
    =================================
    0x73c: v73c = CALLVALUE 
    0x73e: v73e = ISZERO v73c
    0x73f: v73f(0x747) = CONST 
    0x742: JUMPI v73f(0x747), v73e

    Begin block 0x743
    prev=[0x73b], succ=[]
    =================================
    0x743: v743(0x0) = CONST 
    0x746: REVERT v743(0x0), v743(0x0)

    Begin block 0x747
    prev=[0x73b], succ=[0x75a, 0x75e]
    =================================
    0x749: v749(0x1e95e) = CONST 
    0x74c: v74c(0x4) = CONST 
    0x74f: v74f = CALLDATASIZE 
    0x750: v750 = SUB v74f, v74c(0x4)
    0x751: v751(0x40) = CONST 
    0x754: v754 = LT v750, v751(0x40)
    0x755: v755 = ISZERO v754
    0x756: v756(0x75e) = CONST 
    0x759: JUMPI v756(0x75e), v755

    Begin block 0x75a
    prev=[0x747], succ=[]
    =================================
    0x75a: v75a(0x0) = CONST 
    0x75d: REVERT v75a(0x0), v75a(0x0)

    Begin block 0x75e
    prev=[0x747], succ=[0x117d]
    =================================
    0x760: v760(0x1) = CONST 
    0x762: v762(0x1) = CONST 
    0x764: v764(0xa0) = CONST 
    0x766: v766(0x10000000000000000000000000000000000000000) = SHL v764(0xa0), v762(0x1)
    0x767: v767(0xffffffffffffffffffffffffffffffffffffffff) = SUB v766(0x10000000000000000000000000000000000000000), v760(0x1)
    0x769: v769 = CALLDATALOAD v74c(0x4)
    0x76b: v76b = AND v767(0xffffffffffffffffffffffffffffffffffffffff), v769
    0x76d: v76d(0x20) = CONST 
    0x76f: v76f = ADD v76d(0x20), v74c(0x4)
    0x770: v770 = CALLDATALOAD v76f
    0x771: v771 = AND v770, v767(0xffffffffffffffffffffffffffffffffffffffff)
    0x772: v772(0x117d) = CONST 
    0x775: JUMP v772(0x117d)

    Begin block 0x117d
    prev=[0x75e], succ=[0x1e95e]
    =================================
    0x117e: v117e(0x1) = CONST 
    0x1180: v1180(0x1) = CONST 
    0x1182: v1182(0xa0) = CONST 
    0x1184: v1184(0x10000000000000000000000000000000000000000) = SHL v1182(0xa0), v1180(0x1)
    0x1185: v1185(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1184(0x10000000000000000000000000000000000000000), v117e(0x1)
    0x1188: v1188 = AND v1185(0xffffffffffffffffffffffffffffffffffffffff), v76b
    0x1189: v1189(0x0) = CONST 
    0x118d: MSTORE v1189(0x0), v1188
    0x118e: v118e(0x7) = CONST 
    0x1190: v1190(0x20) = CONST 
    0x1194: MSTORE v1190(0x20), v118e(0x7)
    0x1195: v1195(0x40) = CONST 
    0x1199: v1199 = SHA3 v1189(0x0), v1195(0x40)
    0x119d: v119d = AND v1185(0xffffffffffffffffffffffffffffffffffffffff), v771
    0x119f: MSTORE v1189(0x0), v119d
    0x11a3: MSTORE v1190(0x20), v1199
    0x11a4: v11a4 = SHA3 v1189(0x0), v1195(0x40)
    0x11a5: v11a5 = SLOAD v11a4
    0x11a7: JUMP v749(0x1e95e)

    Begin block 0x1e95e
    prev=[0x117d], succ=[]
    =================================
    0x1e95f: v1e95f(0x40) = CONST 
    0x1e962: v1e962 = MLOAD v1e95f(0x40)
    0x1e965: MSTORE v1e962, v11a5
    0x1e966: v1e966 = MLOAD v1e95f(0x40)
    0x1e96a: v1e96a = SUB v1e962, v1e966
    0x1e96b: v1e96b(0x20) = CONST 
    0x1e96d: v1e96d = ADD v1e96b(0x20), v1e96a
    0x1e96f: RETURN v1e966, v1e96d

}

function transferOwnership(address)() public {
    Begin block 0x776
    prev=[], succ=[0x77e, 0x782]
    =================================
    0x777: v777 = CALLVALUE 
    0x779: v779 = ISZERO v777
    0x77a: v77a(0x782) = CONST 
    0x77d: JUMPI v77a(0x782), v779

    Begin block 0x77e
    prev=[0x776], succ=[]
    =================================
    0x77e: v77e(0x0) = CONST 
    0x781: REVERT v77e(0x0), v77e(0x0)

    Begin block 0x782
    prev=[0x776], succ=[0x795, 0x799]
    =================================
    0x784: v784(0x1e98f) = CONST 
    0x787: v787(0x4) = CONST 
    0x78a: v78a = CALLDATASIZE 
    0x78b: v78b = SUB v78a, v787(0x4)
    0x78c: v78c(0x20) = CONST 
    0x78f: v78f = LT v78b, v78c(0x20)
    0x790: v790 = ISZERO v78f
    0x791: v791(0x799) = CONST 
    0x794: JUMPI v791(0x799), v790

    Begin block 0x795
    prev=[0x782], succ=[]
    =================================
    0x795: v795(0x0) = CONST 
    0x798: REVERT v795(0x0), v795(0x0)

    Begin block 0x799
    prev=[0x782], succ=[0x11a8]
    =================================
    0x79b: v79b = CALLDATALOAD v787(0x4)
    0x79c: v79c(0x1) = CONST 
    0x79e: v79e(0x1) = CONST 
    0x7a0: v7a0(0xa0) = CONST 
    0x7a2: v7a2(0x10000000000000000000000000000000000000000) = SHL v7a0(0xa0), v79e(0x1)
    0x7a3: v7a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7a2(0x10000000000000000000000000000000000000000), v79c(0x1)
    0x7a4: v7a4 = AND v7a3(0xffffffffffffffffffffffffffffffffffffffff), v79b
    0x7a5: v7a5(0x11a8) = CONST 
    0x7a8: JUMP v7a5(0x11a8)

    Begin block 0x11a8
    prev=[0x799], succ=[0x11bb, 0x11bf]
    =================================
    0x11a9: v11a9(0x0) = CONST 
    0x11ab: v11ab = SLOAD v11a9(0x0)
    0x11ac: v11ac(0x1) = CONST 
    0x11ae: v11ae(0x1) = CONST 
    0x11b0: v11b0(0xa0) = CONST 
    0x11b2: v11b2(0x10000000000000000000000000000000000000000) = SHL v11b0(0xa0), v11ae(0x1)
    0x11b3: v11b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11b2(0x10000000000000000000000000000000000000000), v11ac(0x1)
    0x11b4: v11b4 = AND v11b3(0xffffffffffffffffffffffffffffffffffffffff), v11ab
    0x11b5: v11b5 = CALLER 
    0x11b6: v11b6 = EQ v11b5, v11b4
    0x11b7: v11b7(0x11bf) = CONST 
    0x11ba: JUMPI v11b7(0x11bf), v11b6

    Begin block 0x11bb
    prev=[0x11a8], succ=[]
    =================================
    0x11bb: v11bb(0x0) = CONST 
    0x11be: REVERT v11bb(0x0), v11bb(0x0)

    Begin block 0x11bf
    prev=[0x11a8], succ=[0x1e98f]
    =================================
    0x11c0: v11c0(0x1) = CONST 
    0x11c3: v11c3 = SLOAD v11c0(0x1)
    0x11c4: v11c4(0x1) = CONST 
    0x11c6: v11c6(0x1) = CONST 
    0x11c8: v11c8(0xa0) = CONST 
    0x11ca: v11ca(0x10000000000000000000000000000000000000000) = SHL v11c8(0xa0), v11c6(0x1)
    0x11cb: v11cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11ca(0x10000000000000000000000000000000000000000), v11c4(0x1)
    0x11cc: v11cc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v11cb(0xffffffffffffffffffffffffffffffffffffffff)
    0x11cd: v11cd = AND v11cc(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v11c3
    0x11ce: v11ce(0x1) = CONST 
    0x11d0: v11d0(0x1) = CONST 
    0x11d2: v11d2(0xa0) = CONST 
    0x11d4: v11d4(0x10000000000000000000000000000000000000000) = SHL v11d2(0xa0), v11d0(0x1)
    0x11d5: v11d5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11d4(0x10000000000000000000000000000000000000000), v11ce(0x1)
    0x11d9: v11d9 = AND v11d5(0xffffffffffffffffffffffffffffffffffffffff), v7a4
    0x11dd: v11dd = OR v11d9, v11cd
    0x11df: SSTORE v11c0(0x1), v11dd
    0x11e0: JUMP v784(0x1e98f)

    Begin block 0x1e98f
    prev=[0x11bf], succ=[]
    =================================
    0x1e990: STOP 

}

function aAmt()() public {
    Begin block 0x7a9
    prev=[], succ=[0x7b1, 0x7b5]
    =================================
    0x7aa: v7aa = CALLVALUE 
    0x7ac: v7ac = ISZERO v7aa
    0x7ad: v7ad(0x7b5) = CONST 
    0x7b0: JUMPI v7ad(0x7b5), v7ac

    Begin block 0x7b1
    prev=[0x7a9], succ=[]
    =================================
    0x7b1: v7b1(0x0) = CONST 
    0x7b4: REVERT v7b1(0x0), v7b1(0x0)

    Begin block 0x7b5
    prev=[0x7a9], succ=[0x11e1]
    =================================
    0x7b7: v7b7(0x1e9b0) = CONST 
    0x7ba: v7ba(0x11e1) = CONST 
    0x7bd: JUMP v7ba(0x11e1)

    Begin block 0x11e1
    prev=[0x7b5], succ=[0x1e9b0]
    =================================
    0x11e2: v11e2(0xc) = CONST 
    0x11e4: v11e4 = SLOAD v11e2(0xc)
    0x11e6: JUMP v7b7(0x1e9b0)

    Begin block 0x1e9b0
    prev=[0x11e1], succ=[]
    =================================
    0x1e9b1: v1e9b1(0x40) = CONST 
    0x1e9b4: v1e9b4 = MLOAD v1e9b1(0x40)
    0x1e9b7: MSTORE v1e9b4, v11e4
    0x1e9b8: v1e9b8 = MLOAD v1e9b1(0x40)
    0x1e9bc: v1e9bc = SUB v1e9b4, v1e9b8
    0x1e9bd: v1e9bd(0x20) = CONST 
    0x1e9bf: v1e9bf = ADD v1e9bd(0x20), v1e9bc
    0x1e9c1: RETURN v1e9b8, v1e9bf

}

function 0x849(v849arg0, v849arg1, v849arg2) private {
    Begin block 0x849
    prev=[], succ=[0x11e70x849]
    =================================
    0x84a: v84a = ADDRESS 
    0x84b: v84b(0x0) = CONST 
    0x84f: MSTORE v84b(0x0), v84a
    0x850: v850(0x6) = CONST 
    0x852: v852(0x20) = CONST 
    0x854: MSTORE v852(0x20), v850(0x6)
    0x855: v855(0x40) = CONST 
    0x858: v858 = SHA3 v84b(0x0), v855(0x40)
    0x859: v859 = SLOAD v858
    0x85c: v85c = DIV v849arg0, v849arg1
    0x85d: v85d(0xffffffff) = CONST 
    0x862: v862(0x11e7) = CONST 
    0x865: v865(0x11e7) = AND v862(0x11e7), v85d(0xffffffff)
    0x866: JUMP v865(0x11e7)

    Begin block 0x11e70x849
    prev=[0x849], succ=[0x11f60x849, 0x11f20x849]
    =================================
    0x11e80x849: v84911e8(0x0) = CONST 
    0x11ec0x849: v84911ec = GT v85c, v859
    0x11ed0x849: v84911ed = ISZERO v84911ec
    0x11ee0x849: v84911ee(0x11f6) = CONST 
    0x11f10x849: JUMPI v84911ee(0x11f6), v84911ed

    Begin block 0x11f60x849
    prev=[0x11e70x849], succ=[]
    =================================
    0x11f90x849: v84911f9 = SUB v859, v85c
    0x11fb0x849: RETURNPRIVATE v849arg2, v84911f9

    Begin block 0x11f20x849
    prev=[0x11e70x849], succ=[]
    =================================
    0x11f20x849: v84911f2(0x0) = CONST 
    0x11f50x849: REVERT v84911f2(0x0), v84911f2(0x0)

}

function 0x978(v978arg0) private {
    Begin block 0x978
    prev=[], succ=[0x9b8, 0x1e9e1]
    =================================
    0x979: v979(0x3) = CONST 
    0x97c: v97c = SLOAD v979(0x3)
    0x97d: v97d(0x40) = CONST 
    0x980: v980 = MLOAD v97d(0x40)
    0x981: v981(0x20) = CONST 
    0x983: v983(0x2) = CONST 
    0x985: v985(0x1) = CONST 
    0x988: v988 = AND v97c, v985(0x1)
    0x989: v989 = ISZERO v988
    0x98a: v98a(0x100) = CONST 
    0x98d: v98d = MUL v98a(0x100), v989
    0x98e: v98e(0x0) = CONST 
    0x990: v990(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v98e(0x0)
    0x991: v991 = ADD v990(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v98d
    0x994: v994 = AND v97c, v991
    0x998: v998 = DIV v994, v983(0x2)
    0x999: v999(0x1f) = CONST 
    0x99c: v99c = ADD v998, v999(0x1f)
    0x99f: v99f = DIV v99c, v981(0x20)
    0x9a1: v9a1 = MUL v981(0x20), v99f
    0x9a3: v9a3 = ADD v980, v9a1
    0x9a5: v9a5 = ADD v981(0x20), v9a3
    0x9a8: MSTORE v97d(0x40), v9a5
    0x9ab: MSTORE v980, v998
    0x9af: v9af = ADD v980, v981(0x20)
    0x9b3: v9b3 = ISZERO v998
    0x9b4: v9b4(0x1e9e1) = CONST 
    0x9b7: JUMPI v9b4(0x1e9e1), v9b3

    Begin block 0x9b8
    prev=[0x978], succ=[0x9c0, 0x9d30x978]
    =================================
    0x9b9: v9b9(0x1f) = CONST 
    0x9bb: v9bb = LT v9b9(0x1f), v998
    0x9bc: v9bc(0x9d3) = CONST 
    0x9bf: JUMPI v9bc(0x9d3), v9bb

    Begin block 0x9c0
    prev=[0x9b8], succ=[0x1ea08]
    =================================
    0x9c0: v9c0(0x100) = CONST 
    0x9c5: v9c5 = SLOAD v979(0x3)
    0x9c6: v9c6 = DIV v9c5, v9c0(0x100)
    0x9c7: v9c7 = MUL v9c6, v9c0(0x100)
    0x9c9: MSTORE v9af, v9c7
    0x9cb: v9cb(0x20) = CONST 
    0x9cd: v9cd = ADD v9cb(0x20), v9af
    0x9cf: v9cf(0x1ea08) = CONST 
    0x9d2: JUMP v9cf(0x1ea08)

    Begin block 0x1ea08
    prev=[0x9c0], succ=[]
    =================================
    0x1ea0f: RETURNPRIVATE v978arg0, v980, v978arg0

    Begin block 0x9d30x978
    prev=[0x9b8], succ=[0x9e10x978]
    =================================
    0x9d50x978: v9789d5 = ADD v9af, v998
    0x9d80x978: v9789d8(0x0) = CONST 
    0x9da0x978: MSTORE v9789d8(0x0), v979(0x3)
    0x9db0x978: v9789db(0x20) = CONST 
    0x9dd0x978: v9789dd(0x0) = CONST 
    0x9df0x978: v9789df = SHA3 v9789dd(0x0), v9789db(0x20)
    0x6ae00x978: v9786ae0(0x9e1) = CONST 
    0x6b000x978: JUMP v9786ae0(0x9e1)

    Begin block 0x9e10x978
    prev=[0x9e10x978, 0x9d30x978], succ=[0x9f50x978, 0x9e10x978]
    =================================
    0x9e10x978_0x0: v9e1978_0 = PHI v9af, v9789ed
    0x9e10x978_0x1: v9e1978_1 = PHI v9789e9, v9789df
    0x9e30x978: v9789e3 = SLOAD v9e1978_1
    0x9e50x978: MSTORE v9e1978_0, v9789e3
    0x9e70x978: v9789e7(0x1) = CONST 
    0x9e90x978: v9789e9 = ADD v9789e7(0x1), v9e1978_1
    0x9eb0x978: v9789eb(0x20) = CONST 
    0x9ed0x978: v9789ed = ADD v9789eb(0x20), v9e1978_0
    0x9f00x978: v9789f0 = GT v9789d5, v9789ed
    0x9f10x978: v9789f1(0x9e1) = CONST 
    0x9f40x978: JUMPI v9789f1(0x9e1), v9789f0

    Begin block 0x9f50x978
    prev=[0x9e10x978], succ=[0x1eaa20x978]
    =================================
    0x9f70x978: v9789f7 = SUB v9789ed, v9789d5
    0x9f80x978: v9789f8(0x1f) = CONST 
    0x9fa0x978: v9789fa = AND v9789f8(0x1f), v9789f7
    0x9fc0x978: v9789fc = ADD v9789d5, v9789fa
    0x74e00x978: v97874e0(0x1eaa2) = CONST 
    0x75000x978: JUMP v97874e0(0x1eaa2)

    Begin block 0x1eaa20x978
    prev=[0x9f50x978], succ=[]
    =================================
    0x1eaa90x978: RETURNPRIVATE v978arg0, v980, v978arg0

    Begin block 0x1e9e1
    prev=[0x978], succ=[]
    =================================
    0x1e9e8: RETURNPRIVATE v978arg0, v980, v978arg0

}

function 0xa06(va06arg0, va06arg1, va06arg2) private {
    Begin block 0xa06
    prev=[], succ=[0x1eac9]
    =================================
    0xa07: va07 = CALLER 
    0xa08: va08(0x0) = CONST 
    0xa0c: MSTORE va08(0x0), va07
    0xa0d: va0d(0x7) = CONST 
    0xa0f: va0f(0x20) = CONST 
    0xa13: MSTORE va0f(0x20), va0d(0x7)
    0xa14: va14(0x40) = CONST 
    0xa18: va18 = SHA3 va08(0x0), va14(0x40)
    0xa19: va19(0x1) = CONST 
    0xa1b: va1b(0x1) = CONST 
    0xa1d: va1d(0xa0) = CONST 
    0xa1f: va1f(0x10000000000000000000000000000000000000000) = SHL va1d(0xa0), va1b(0x1)
    0xa20: va20(0xffffffffffffffffffffffffffffffffffffffff) = SUB va1f(0x10000000000000000000000000000000000000000), va19(0x1)
    0xa22: va22 = AND va06arg1, va20(0xffffffffffffffffffffffffffffffffffffffff)
    0xa25: MSTORE va08(0x0), va22
    0xa28: MSTORE va0f(0x20), va18
    0xa2b: va2b = SHA3 va08(0x0), va14(0x40)
    0xa2e: SSTORE va2b, va06arg0
    0xa30: va30 = MLOAD va14(0x40)
    0xa33: MSTORE va30, va06arg0
    0xa35: va35 = MLOAD va14(0x40)
    0xa3c: va3c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xa60: va60 = SUB va30, va35
    0xa61: va61 = ADD va60, va0f(0x20)
    0xa63: LOG3 va35, va61, va3c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va07, va22
    0xa65: va65(0x1) = CONST 
    0x7ee0: v7ee0(0x1eac9) = CONST 
    0x7f00: JUMP v7ee0(0x1eac9)

    Begin block 0x1eac9
    prev=[0xa06], succ=[]
    =================================
    0x1eace: RETURNPRIVATE va06arg2, va65(0x1)

}

function 0xa73(va73arg0) private {
    Begin block 0xa73
    prev=[], succ=[0xab1]
    =================================
    0xa74: va74(0x0) = CONST 
    0xa78: MSTORE va74(0x0), va74(0x0)
    0xa79: va79(0x6) = CONST 
    0xa7b: va7b(0x20) = CONST 
    0xa7d: MSTORE va7b(0x20), va79(0x6)
    0xa7e: va7e(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8) = CONST 
    0xa9f: va9f = SLOAD va7e(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8)
    0xaa0: vaa0(0x5) = CONST 
    0xaa2: vaa2 = SLOAD vaa0(0x5)
    0xaa3: vaa3(0xab1) = CONST 
    0xaa7: vaa7(0xffffffff) = CONST 
    0xaac: vaac(0x11e7) = CONST 
    0xaaf: vaaf(0x11e7) = AND vaac(0x11e7), vaa7(0xffffffff)
    0xab0: vab0_0 = CALLPRIVATE vaaf(0x11e7), va9f, vaa2, vaa3(0xab1)

    Begin block 0xab1
    prev=[0xa73], succ=[]
    =================================
    0xab5: RETURNPRIVATE va73arg0, vab0_0

}

function 0xc11(vc11arg0) private {
    Begin block 0xc11
    prev=[], succ=[0xc24, 0xc28]
    =================================
    0xc12: vc12(0x0) = CONST 
    0xc14: vc14 = SLOAD vc12(0x0)
    0xc15: vc15(0x1) = CONST 
    0xc17: vc17(0x1) = CONST 
    0xc19: vc19(0xa0) = CONST 
    0xc1b: vc1b(0x10000000000000000000000000000000000000000) = SHL vc19(0xa0), vc17(0x1)
    0xc1c: vc1c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc1b(0x10000000000000000000000000000000000000000), vc15(0x1)
    0xc1d: vc1d = AND vc1c(0xffffffffffffffffffffffffffffffffffffffff), vc14
    0xc1e: vc1e = CALLER 
    0xc1f: vc1f = EQ vc1e, vc1d
    0xc20: vc20(0xc28) = CONST 
    0xc23: JUMPI vc20(0xc28), vc1f

    Begin block 0xc24
    prev=[0xc11], succ=[]
    =================================
    0xc24: vc24(0x0) = CONST 
    0xc27: REVERT vc24(0x0), vc24(0x0)

    Begin block 0xc28
    prev=[0xc11], succ=[0xc4e, 0xc57]
    =================================
    0xc29: vc29(0x40) = CONST 
    0xc2b: vc2b = MLOAD vc29(0x40)
    0xc2c: vc2c = CALLER 
    0xc30: vc30 = ADDRESS 
    0xc31: vc31 = BALANCE vc30
    0xc33: vc33 = ISZERO vc31
    0xc34: vc34(0x8fc) = CONST 
    0xc37: vc37 = MUL vc34(0x8fc), vc33
    0xc39: vc39(0x0) = CONST 
    0xc41: vc41 = CALL vc37, vc2c, vc31, vc2b, vc39(0x0), vc2b, vc39(0x0)
    0xc47: vc47 = ISZERO vc41
    0xc49: vc49 = ISZERO vc47
    0xc4a: vc4a(0xc57) = CONST 
    0xc4d: JUMPI vc4a(0xc57), vc49

    Begin block 0xc4e
    prev=[0xc28], succ=[]
    =================================
    0xc4e: vc4e = RETURNDATASIZE 
    0xc4f: vc4f(0x0) = CONST 
    0xc52: RETURNDATACOPY vc4f(0x0), vc4f(0x0), vc4e
    0xc53: vc53 = RETURNDATASIZE 
    0xc54: vc54(0x0) = CONST 
    0xc56: REVERT vc54(0x0), vc53

    Begin block 0xc57
    prev=[0xc28], succ=[]
    =================================
    0xc5a: RETURNPRIVATE vc11arg0

}

function 0xe1b(ve1barg0, ve1barg1) private {
    Begin block 0xe1b
    prev=[], succ=[]
    =================================
    0xe1c: ve1c(0x1) = CONST 
    0xe1e: ve1e(0x1) = CONST 
    0xe20: ve20(0xa0) = CONST 
    0xe22: ve22(0x10000000000000000000000000000000000000000) = SHL ve20(0xa0), ve1e(0x1)
    0xe23: ve23(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve22(0x10000000000000000000000000000000000000000), ve1c(0x1)
    0xe24: ve24 = AND ve23(0xffffffffffffffffffffffffffffffffffffffff), ve1barg0
    0xe25: ve25(0x0) = CONST 
    0xe29: MSTORE ve25(0x0), ve24
    0xe2a: ve2a(0x6) = CONST 
    0xe2c: ve2c(0x20) = CONST 
    0xe2e: MSTORE ve2c(0x20), ve2a(0x6)
    0xe2f: ve2f(0x40) = CONST 
    0xe32: ve32 = SHA3 ve25(0x0), ve2f(0x40)
    0xe33: ve33 = SLOAD ve32
    0xe35: RETURNPRIVATE ve1barg1, ve33

}

function 0xefc(vefcarg0) private {
    Begin block 0xefc
    prev=[], succ=[0xf39, 0x1ea2f]
    =================================
    0xefd: vefd(0x2) = CONST 
    0xf00: vf00 = SLOAD vefd(0x2)
    0xf01: vf01(0x40) = CONST 
    0xf04: vf04 = MLOAD vf01(0x40)
    0xf05: vf05(0x20) = CONST 
    0xf07: vf07(0x1) = CONST 
    0xf0a: vf0a = AND vf00, vf07(0x1)
    0xf0b: vf0b = ISZERO vf0a
    0xf0c: vf0c(0x100) = CONST 
    0xf0f: vf0f = MUL vf0c(0x100), vf0b
    0xf10: vf10(0x0) = CONST 
    0xf12: vf12(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vf10(0x0)
    0xf13: vf13 = ADD vf12(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vf0f
    0xf16: vf16 = AND vf00, vf13
    0xf19: vf19 = DIV vf16, vefd(0x2)
    0xf1a: vf1a(0x1f) = CONST 
    0xf1d: vf1d = ADD vf19, vf1a(0x1f)
    0xf20: vf20 = DIV vf1d, vf05(0x20)
    0xf22: vf22 = MUL vf05(0x20), vf20
    0xf24: vf24 = ADD vf04, vf22
    0xf26: vf26 = ADD vf05(0x20), vf24
    0xf29: MSTORE vf01(0x40), vf26
    0xf2c: MSTORE vf04, vf19
    0xf30: vf30 = ADD vf04, vf05(0x20)
    0xf34: vf34 = ISZERO vf19
    0xf35: vf35(0x1ea2f) = CONST 
    0xf38: JUMPI vf35(0x1ea2f), vf34

    Begin block 0xf39
    prev=[0xefc], succ=[0xf41, 0x9d30xefc]
    =================================
    0xf3a: vf3a(0x1f) = CONST 
    0xf3c: vf3c = LT vf3a(0x1f), vf19
    0xf3d: vf3d(0x9d3) = CONST 
    0xf40: JUMPI vf3d(0x9d3), vf3c

    Begin block 0xf41
    prev=[0xf39], succ=[0x1ea56]
    =================================
    0xf41: vf41(0x100) = CONST 
    0xf46: vf46 = SLOAD vefd(0x2)
    0xf47: vf47 = DIV vf46, vf41(0x100)
    0xf48: vf48 = MUL vf47, vf41(0x100)
    0xf4a: MSTORE vf30, vf48
    0xf4c: vf4c(0x20) = CONST 
    0xf4e: vf4e = ADD vf4c(0x20), vf30
    0xf50: vf50(0x1ea56) = CONST 
    0xf53: JUMP vf50(0x1ea56)

    Begin block 0x1ea56
    prev=[0xf41], succ=[]
    =================================
    0x1ea5d: RETURNPRIVATE vefcarg0, vf04, vefcarg0

    Begin block 0x9d30xefc
    prev=[0xf39], succ=[0x9e10xefc]
    =================================
    0x9d50xefc: vefc9d5 = ADD vf30, vf19
    0x9d80xefc: vefc9d8(0x0) = CONST 
    0x9da0xefc: MSTORE vefc9d8(0x0), vefd(0x2)
    0x9db0xefc: vefc9db(0x20) = CONST 
    0x9dd0xefc: vefc9dd(0x0) = CONST 
    0x9df0xefc: vefc9df = SHA3 vefc9dd(0x0), vefc9db(0x20)
    0x6ae00xefc: vefc6ae0(0x9e1) = CONST 
    0x6b000xefc: JUMP vefc6ae0(0x9e1)

    Begin block 0x9e10xefc
    prev=[0x9e10xefc, 0x9d30xefc], succ=[0x9e10xefc, 0x9f50xefc]
    =================================
    0x9e10xefc_0x0: v9e1efc_0 = PHI vf30, vefc9ed
    0x9e10xefc_0x1: v9e1efc_1 = PHI vefc9df, vefc9e9
    0x9e30xefc: vefc9e3 = SLOAD v9e1efc_1
    0x9e50xefc: MSTORE v9e1efc_0, vefc9e3
    0x9e70xefc: vefc9e7(0x1) = CONST 
    0x9e90xefc: vefc9e9 = ADD vefc9e7(0x1), v9e1efc_1
    0x9eb0xefc: vefc9eb(0x20) = CONST 
    0x9ed0xefc: vefc9ed = ADD vefc9eb(0x20), v9e1efc_0
    0x9f00xefc: vefc9f0 = GT vefc9d5, vefc9ed
    0x9f10xefc: vefc9f1(0x9e1) = CONST 
    0x9f40xefc: JUMPI vefc9f1(0x9e1), vefc9f0

    Begin block 0x9f50xefc
    prev=[0x9e10xefc], succ=[0x1eaa20xefc]
    =================================
    0x9f70xefc: vefc9f7 = SUB vefc9ed, vefc9d5
    0x9f80xefc: vefc9f8(0x1f) = CONST 
    0x9fa0xefc: vefc9fa = AND vefc9f8(0x1f), vefc9f7
    0x9fc0xefc: vefc9fc = ADD vefc9d5, vefc9fa
    0x74e00xefc: vefc74e0(0x1eaa2) = CONST 
    0x75000xefc: JUMP vefc74e0(0x1eaa2)

    Begin block 0x1eaa20xefc
    prev=[0x9f50xefc], succ=[]
    =================================
    0x1eaa90xefc: RETURNPRIVATE vefcarg0, vf04, vefcarg0

    Begin block 0x1ea2f
    prev=[0xefc], succ=[]
    =================================
    0x1ea36: RETURNPRIVATE vefcarg0, vf04, vefcarg0

}

