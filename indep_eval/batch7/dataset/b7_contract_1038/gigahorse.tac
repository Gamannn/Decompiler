// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1038
// Public functions (34):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   authority()  [0xbf7e214f]
//   balanceOf(address)  [0x70a08231]
//   burn(address,uint256)  [0x9dc29fac]
//   burn(uint256)  [0x42966c68]
//   changeController(address)  [0x3cebb823]
//   claimTokens(address)  [0xdf8de3e7]
//   controller()  [0xf77c4791]
//   decimals()  [0x313ce567]
//   mint(address,uint256)  [0x40c10f19]
//   mint(uint256)  [0xa0712d68]
//   move(address,address,uint256)  [0xbb35783b]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   pull(address,uint256)  [0xf2d5d56b]
//   push(address,uint256)  [0xb753a98c]
//   setAuthority(address)  [0x7a9e5e4b]
//   setName(bytes32)  [0x5ac801fe]
//   setOwner(address)  [0x13af4035]
//   start()  [0xbe9a6555]
//   stop()  [0x7da68f5]
//   stopped()  [0x75f12b21]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transfer(address,uint256,bytes)  [0xbe45fd62]
//   transfer(address,uint256,bytes,string)  [0xf6368f8a]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferFrom(address,address,uint256,bytes)  [0xab67aa58]
//   transferFrom(address,address,uint256,bytes,string)  [0x4e2ab933]
//   trust(address,bool)  [0x6262f1b]
//   trusted(address,address)  [0x7aa3295b]
// Storage (11 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x4, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x4_20_20]
//   slot 0x5, type: mapping (uint256 => mapping (uint256 => bool))   [from StorageOffset_Type]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
// Access-guarded functions (1):
//   changeController(address) guarded by stor0x9_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0x190]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0x190) = CONST 
    0xa: JUMPI v7(0x190), v6

    Begin block 0xb
    prev=[0x0], succ=[0x25, 0x6adc6]
    =================================
    0xb: vb(0xffffffff) = CONST 
    0x10: v10(0xe0) = CONST 
    0x12: v12(0x2) = CONST 
    0x14: v14(0x100000000000000000000000000000000000000000000000000000000) = EXP v12(0x2), v10(0xe0)
    0x15: v15(0x0) = CONST 
    0x17: v17 = CALLDATALOAD v15(0x0)
    0x18: v18 = DIV v17, v14(0x100000000000000000000000000000000000000000000000000000000)
    0x19: v19 = AND v18, vb(0xffffffff)
    0x1a: v1a(0x6262f1b) = CONST 
    0x20: v20 = EQ v19, v1a(0x6262f1b)
    0x559c6: v559c6(0x6adc6) = CONST 
    0x559e6: JUMPI v559c6(0x6adc6), v20

    Begin block 0x25
    prev=[0xb], succ=[0x30, 0x6b7c6]
    =================================
    0x26: v26(0x6fdde03) = CONST 
    0x2b: v2b = EQ v26(0x6fdde03), v19
    0x563c6: v563c6(0x6b7c6) = CONST 
    0x563e6: JUMPI v563c6(0x6b7c6), v2b

    Begin block 0x30
    prev=[0x25], succ=[0x3b, 0x6c1c6]
    =================================
    0x31: v31(0x7da68f5) = CONST 
    0x36: v36 = EQ v31(0x7da68f5), v19
    0x56dc6: v56dc6(0x6c1c6) = CONST 
    0x56de6: JUMPI v56dc6(0x6c1c6), v36

    Begin block 0x3b
    prev=[0x30], succ=[0x46, 0x6cbc6]
    =================================
    0x3c: v3c(0x95ea7b3) = CONST 
    0x41: v41 = EQ v3c(0x95ea7b3), v19
    0x577c6: v577c6(0x6cbc6) = CONST 
    0x577e6: JUMPI v577c6(0x6cbc6), v41

    Begin block 0x46
    prev=[0x3b], succ=[0x51, 0x6d5c6]
    =================================
    0x47: v47(0x13af4035) = CONST 
    0x4c: v4c = EQ v47(0x13af4035), v19
    0x581c6: v581c6(0x6d5c6) = CONST 
    0x581e6: JUMPI v581c6(0x6d5c6), v4c

    Begin block 0x51
    prev=[0x46], succ=[0x5c, 0x6dfc6]
    =================================
    0x52: v52(0x18160ddd) = CONST 
    0x57: v57 = EQ v52(0x18160ddd), v19
    0x58bc6: v58bc6(0x6dfc6) = CONST 
    0x58be6: JUMPI v58bc6(0x6dfc6), v57

    Begin block 0x5c
    prev=[0x51], succ=[0x67, 0x6e9c6]
    =================================
    0x5d: v5d(0x23b872dd) = CONST 
    0x62: v62 = EQ v5d(0x23b872dd), v19
    0x595c6: v595c6(0x6e9c6) = CONST 
    0x595e6: JUMPI v595c6(0x6e9c6), v62

    Begin block 0x67
    prev=[0x5c], succ=[0x72, 0x6f3c6]
    =================================
    0x68: v68(0x313ce567) = CONST 
    0x6d: v6d = EQ v68(0x313ce567), v19
    0x59fc6: v59fc6(0x6f3c6) = CONST 
    0x59fe6: JUMPI v59fc6(0x6f3c6), v6d

    Begin block 0x72
    prev=[0x67], succ=[0x7d, 0x6fdc6]
    =================================
    0x73: v73(0x3cebb823) = CONST 
    0x78: v78 = EQ v73(0x3cebb823), v19
    0x5a9c6: v5a9c6(0x6fdc6) = CONST 
    0x5a9e6: JUMPI v5a9c6(0x6fdc6), v78

    Begin block 0x7d
    prev=[0x72], succ=[0x88, 0x707c6]
    =================================
    0x7e: v7e(0x40c10f19) = CONST 
    0x83: v83 = EQ v7e(0x40c10f19), v19
    0x5b3c6: v5b3c6(0x707c6) = CONST 
    0x5b3e6: JUMPI v5b3c6(0x707c6), v83

    Begin block 0x88
    prev=[0x7d], succ=[0x93, 0x711c6]
    =================================
    0x89: v89(0x42966c68) = CONST 
    0x8e: v8e = EQ v89(0x42966c68), v19
    0x5bdc6: v5bdc6(0x711c6) = CONST 
    0x5bde6: JUMPI v5bdc6(0x711c6), v8e

    Begin block 0x93
    prev=[0x88], succ=[0x9e, 0x71bc6]
    =================================
    0x94: v94(0x4e2ab933) = CONST 
    0x99: v99 = EQ v94(0x4e2ab933), v19
    0x5c7c6: v5c7c6(0x71bc6) = CONST 
    0x5c7e6: JUMPI v5c7c6(0x71bc6), v99

    Begin block 0x9e
    prev=[0x93], succ=[0xa9, 0x725c6]
    =================================
    0x9f: v9f(0x5ac801fe) = CONST 
    0xa4: va4 = EQ v9f(0x5ac801fe), v19
    0x5d1c6: v5d1c6(0x725c6) = CONST 
    0x5d1e6: JUMPI v5d1c6(0x725c6), va4

    Begin block 0xa9
    prev=[0x9e], succ=[0xb4, 0x72fc6]
    =================================
    0xaa: vaa(0x70a08231) = CONST 
    0xaf: vaf = EQ vaa(0x70a08231), v19
    0x5dbc6: v5dbc6(0x72fc6) = CONST 
    0x5dbe6: JUMPI v5dbc6(0x72fc6), vaf

    Begin block 0xb4
    prev=[0xa9], succ=[0xbf, 0x739c6]
    =================================
    0xb5: vb5(0x75f12b21) = CONST 
    0xba: vba = EQ vb5(0x75f12b21), v19
    0x5e5c6: v5e5c6(0x739c6) = CONST 
    0x5e5e6: JUMPI v5e5c6(0x739c6), vba

    Begin block 0xbf
    prev=[0xb4], succ=[0xca, 0x743c6]
    =================================
    0xc0: vc0(0x7a9e5e4b) = CONST 
    0xc5: vc5 = EQ vc0(0x7a9e5e4b), v19
    0x5efc6: v5efc6(0x743c6) = CONST 
    0x5efe6: JUMPI v5efc6(0x743c6), vc5

    Begin block 0xca
    prev=[0xbf], succ=[0xd5, 0x74dc6]
    =================================
    0xcb: vcb(0x7aa3295b) = CONST 
    0xd0: vd0 = EQ vcb(0x7aa3295b), v19
    0x5f9c6: v5f9c6(0x74dc6) = CONST 
    0x5f9e6: JUMPI v5f9c6(0x74dc6), vd0

    Begin block 0xd5
    prev=[0xca], succ=[0xe0, 0x757c6]
    =================================
    0xd6: vd6(0x8da5cb5b) = CONST 
    0xdb: vdb = EQ vd6(0x8da5cb5b), v19
    0x603c6: v603c6(0x757c6) = CONST 
    0x603e6: JUMPI v603c6(0x757c6), vdb

    Begin block 0xe0
    prev=[0xd5], succ=[0xeb, 0x761c6]
    =================================
    0xe1: ve1(0x95d89b41) = CONST 
    0xe6: ve6 = EQ ve1(0x95d89b41), v19
    0x60dc6: v60dc6(0x761c6) = CONST 
    0x60de6: JUMPI v60dc6(0x761c6), ve6

    Begin block 0xeb
    prev=[0xe0], succ=[0xf6, 0x76bc6]
    =================================
    0xec: vec(0x9dc29fac) = CONST 
    0xf1: vf1 = EQ vec(0x9dc29fac), v19
    0x617c6: v617c6(0x76bc6) = CONST 
    0x617e6: JUMPI v617c6(0x76bc6), vf1

    Begin block 0xf6
    prev=[0xeb], succ=[0x101, 0x775c6]
    =================================
    0xf7: vf7(0xa0712d68) = CONST 
    0xfc: vfc = EQ vf7(0xa0712d68), v19
    0x621c6: v621c6(0x775c6) = CONST 
    0x621e6: JUMPI v621c6(0x775c6), vfc

    Begin block 0x101
    prev=[0xf6], succ=[0x10c, 0x77fc6]
    =================================
    0x102: v102(0xa9059cbb) = CONST 
    0x107: v107 = EQ v102(0xa9059cbb), v19
    0x62bc6: v62bc6(0x77fc6) = CONST 
    0x62be6: JUMPI v62bc6(0x77fc6), v107

    Begin block 0x10c
    prev=[0x101], succ=[0x117, 0x789c6]
    =================================
    0x10d: v10d(0xab67aa58) = CONST 
    0x112: v112 = EQ v10d(0xab67aa58), v19
    0x635c6: v635c6(0x789c6) = CONST 
    0x635e6: JUMPI v635c6(0x789c6), v112

    Begin block 0x117
    prev=[0x10c], succ=[0x122, 0x793c6]
    =================================
    0x118: v118(0xb753a98c) = CONST 
    0x11d: v11d = EQ v118(0xb753a98c), v19
    0x63fc6: v63fc6(0x793c6) = CONST 
    0x63fe6: JUMPI v63fc6(0x793c6), v11d

    Begin block 0x122
    prev=[0x117], succ=[0x12d, 0x79dc6]
    =================================
    0x123: v123(0xbb35783b) = CONST 
    0x128: v128 = EQ v123(0xbb35783b), v19
    0x649c6: v649c6(0x79dc6) = CONST 
    0x649e6: JUMPI v649c6(0x79dc6), v128

    Begin block 0x12d
    prev=[0x122], succ=[0x138, 0x7a7c6]
    =================================
    0x12e: v12e(0xbe45fd62) = CONST 
    0x133: v133 = EQ v12e(0xbe45fd62), v19
    0x653c6: v653c6(0x7a7c6) = CONST 
    0x653e6: JUMPI v653c6(0x7a7c6), v133

    Begin block 0x138
    prev=[0x12d], succ=[0x143, 0x7b1c6]
    =================================
    0x139: v139(0xbe9a6555) = CONST 
    0x13e: v13e = EQ v139(0xbe9a6555), v19
    0x65dc6: v65dc6(0x7b1c6) = CONST 
    0x65de6: JUMPI v65dc6(0x7b1c6), v13e

    Begin block 0x143
    prev=[0x138], succ=[0x14e, 0x7bbc6]
    =================================
    0x144: v144(0xbf7e214f) = CONST 
    0x149: v149 = EQ v144(0xbf7e214f), v19
    0x667c6: v667c6(0x7bbc6) = CONST 
    0x667e6: JUMPI v667c6(0x7bbc6), v149

    Begin block 0x14e
    prev=[0x143], succ=[0x159, 0x7c5c6]
    =================================
    0x14f: v14f(0xcae9ca51) = CONST 
    0x154: v154 = EQ v14f(0xcae9ca51), v19
    0x671c6: v671c6(0x7c5c6) = CONST 
    0x671e6: JUMPI v671c6(0x7c5c6), v154

    Begin block 0x159
    prev=[0x14e], succ=[0x164, 0x7cfc6]
    =================================
    0x15a: v15a(0xdd62ed3e) = CONST 
    0x15f: v15f = EQ v15a(0xdd62ed3e), v19
    0x67bc6: v67bc6(0x7cfc6) = CONST 
    0x67be6: JUMPI v67bc6(0x7cfc6), v15f

    Begin block 0x164
    prev=[0x159], succ=[0x16f, 0x7d9c6]
    =================================
    0x165: v165(0xdf8de3e7) = CONST 
    0x16a: v16a = EQ v165(0xdf8de3e7), v19
    0x685c6: v685c6(0x7d9c6) = CONST 
    0x685e6: JUMPI v685c6(0x7d9c6), v16a

    Begin block 0x16f
    prev=[0x164], succ=[0x17a, 0x7e3c6]
    =================================
    0x170: v170(0xf2d5d56b) = CONST 
    0x175: v175 = EQ v170(0xf2d5d56b), v19
    0x68fc6: v68fc6(0x7e3c6) = CONST 
    0x68fe6: JUMPI v68fc6(0x7e3c6), v175

    Begin block 0x17a
    prev=[0x16f], succ=[0x185, 0x7edc6]
    =================================
    0x17b: v17b(0xf6368f8a) = CONST 
    0x180: v180 = EQ v17b(0xf6368f8a), v19
    0x699c6: v699c6(0x7edc6) = CONST 
    0x699e6: JUMPI v699c6(0x7edc6), v180

    Begin block 0x185
    prev=[0x17a], succ=[0x190, 0x7f7c6]
    =================================
    0x186: v186(0xf77c4791) = CONST 
    0x18b: v18b = EQ v186(0xf77c4791), v19
    0x6a3c6: v6a3c6(0x7f7c6) = CONST 
    0x6a3e6: JUMPI v6a3c6(0x7f7c6), v18b

    Begin block 0x190
    prev=[0x0, 0x185], succ=[0x1a5]
    =================================
    0x191: v191(0x9) = CONST 
    0x193: v193 = SLOAD v191(0x9)
    0x194: v194(0x1a5) = CONST 
    0x198: v198(0x1) = CONST 
    0x19a: v19a(0xa0) = CONST 
    0x19c: v19c(0x2) = CONST 
    0x19e: v19e(0x10000000000000000000000000000000000000000) = EXP v19c(0x2), v19a(0xa0)
    0x19f: v19f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19e(0x10000000000000000000000000000000000000000), v198(0x1)
    0x1a0: v1a0 = AND v19f(0xffffffffffffffffffffffffffffffffffffffff), v193
    0x1a1: v1a1(0x828) = CONST 
    0x1a4: v1a4_0 = CALLPRIVATE v1a1(0x828), v1a0, v194(0x1a5)

    Begin block 0x1a5
    prev=[0x190], succ=[0x1ab, 0x22f]
    =================================
    0x1a6: v1a6 = ISZERO v1a4_0
    0x1a7: v1a7(0x22f) = CONST 
    0x1aa: JUMPI v1a7(0x22f), v1a6

    Begin block 0x1ab
    prev=[0x1a5], succ=[0x1ff, 0x203]
    =================================
    0x1ab: v1ab(0x9) = CONST 
    0x1ad: v1ad = SLOAD v1ab(0x9)
    0x1ae: v1ae(0x1) = CONST 
    0x1b0: v1b0(0xa0) = CONST 
    0x1b2: v1b2(0x2) = CONST 
    0x1b4: v1b4(0x10000000000000000000000000000000000000000) = EXP v1b2(0x2), v1b0(0xa0)
    0x1b5: v1b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b4(0x10000000000000000000000000000000000000000), v1ae(0x1)
    0x1b6: v1b6 = AND v1b5(0xffffffffffffffffffffffffffffffffffffffff), v1ad
    0x1b7: v1b7(0xf48c3054) = CONST 
    0x1bc: v1bc = CALLVALUE 
    0x1bd: v1bd = CALLER 
    0x1be: v1be(0x0) = CONST 
    0x1c0: v1c0(0x40) = CONST 
    0x1c2: v1c2 = MLOAD v1c0(0x40)
    0x1c3: v1c3(0x20) = CONST 
    0x1c5: v1c5 = ADD v1c3(0x20), v1c2
    0x1c6: MSTORE v1c5, v1be(0x0)
    0x1c7: v1c7(0x40) = CONST 
    0x1c9: v1c9 = MLOAD v1c7(0x40)
    0x1ca: v1ca(0xe0) = CONST 
    0x1cc: v1cc(0x2) = CONST 
    0x1ce: v1ce(0x100000000000000000000000000000000000000000000000000000000) = EXP v1cc(0x2), v1ca(0xe0)
    0x1cf: v1cf(0xffffffff) = CONST 
    0x1d5: v1d5(0xf48c3054) = AND v1b7(0xf48c3054), v1cf(0xffffffff)
    0x1d6: v1d6(0xf48c305400000000000000000000000000000000000000000000000000000000) = MUL v1d5(0xf48c3054), v1ce(0x100000000000000000000000000000000000000000000000000000000)
    0x1d8: MSTORE v1c9, v1d6(0xf48c305400000000000000000000000000000000000000000000000000000000)
    0x1d9: v1d9(0x1) = CONST 
    0x1db: v1db(0xa0) = CONST 
    0x1dd: v1dd(0x2) = CONST 
    0x1df: v1df(0x10000000000000000000000000000000000000000) = EXP v1dd(0x2), v1db(0xa0)
    0x1e0: v1e0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1df(0x10000000000000000000000000000000000000000), v1d9(0x1)
    0x1e3: v1e3 = AND v1bd, v1e0(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e4: v1e4(0x4) = CONST 
    0x1e7: v1e7 = ADD v1c9, v1e4(0x4)
    0x1e8: MSTORE v1e7, v1e3
    0x1e9: v1e9(0x24) = CONST 
    0x1eb: v1eb = ADD v1e9(0x24), v1c9
    0x1ec: v1ec(0x20) = CONST 
    0x1ee: v1ee(0x40) = CONST 
    0x1f0: v1f0 = MLOAD v1ee(0x40)
    0x1f3: v1f3 = SUB v1eb, v1f0
    0x1f8: v1f8 = EXTCODESIZE v1b6
    0x1f9: v1f9 = ISZERO v1f8
    0x1fa: v1fa = ISZERO v1f9
    0x1fb: v1fb(0x203) = CONST 
    0x1fe: JUMPI v1fb(0x203), v1fa

    Begin block 0x1ff
    prev=[0x1ab], succ=[]
    =================================
    0x1ff: v1ff(0x0) = CONST 
    0x202: REVERT v1ff(0x0), v1ff(0x0)

    Begin block 0x203
    prev=[0x1ab], succ=[0x210, 0x214]
    =================================
    0x204: v204(0x25ee) = CONST 
    0x207: v207 = GAS 
    0x208: v208 = SUB v207, v204(0x25ee)
    0x209: v209 = CALL v208, v1b6, v1bc, v1f0, v1f3, v1f0, v1ec(0x20)
    0x20a: v20a = ISZERO v209
    0x20b: v20b = ISZERO v20a
    0x20c: v20c(0x214) = CONST 
    0x20f: JUMPI v20c(0x214), v20b

    Begin block 0x210
    prev=[0x203], succ=[]
    =================================
    0x210: v210(0x0) = CONST 
    0x213: REVERT v210(0x0), v210(0x0)

    Begin block 0x214
    prev=[0x203], succ=[0x226, 0x22a]
    =================================
    0x219: v219(0x40) = CONST 
    0x21b: v21b = MLOAD v219(0x40)
    0x21d: v21d = MLOAD v21b
    0x220: v220 = ISZERO v21d
    0x221: v221 = ISZERO v220
    0x222: v222(0x22a) = CONST 
    0x225: JUMPI v222(0x22a), v221

    Begin block 0x226
    prev=[0x214], succ=[]
    =================================
    0x226: v226(0x0) = CONST 
    0x229: REVERT v226(0x0), v226(0x0)

    Begin block 0x22a
    prev=[0x214], succ=[0x1f2ac]
    =================================
    0x22b: v22b(0x1f2ac) = CONST 
    0x22e: JUMP v22b(0x1f2ac)

    Begin block 0x1f2ac
    prev=[0x22a], succ=[]
    =================================
    0x1f2ad: STOP 

    Begin block 0x22f
    prev=[0x1a5], succ=[]
    =================================
    0x230: v230(0x0) = CONST 
    0x233: REVERT v230(0x0), v230(0x0)

    Begin block 0x7f7c6
    prev=[0x185], succ=[]
    =================================
    0x7f7e6: v7f7e6(0x815) = CONST 
    0x7f806: CALLPRIVATE v7f7e6(0x815)

    Begin block 0x7edc6
    prev=[0x17a], succ=[]
    =================================
    0x7ede6: v7ede6(0x76e) = CONST 
    0x7ee06: CALLPRIVATE v7ede6(0x76e)

    Begin block 0x7e3c6
    prev=[0x16f], succ=[]
    =================================
    0x7e3e6: v7e3e6(0x74c) = CONST 
    0x7e406: CALLPRIVATE v7e3e6(0x74c)

    Begin block 0x7d9c6
    prev=[0x164], succ=[]
    =================================
    0x7d9e6: v7d9e6(0x72d) = CONST 
    0x7da06: CALLPRIVATE v7d9e6(0x72d)

    Begin block 0x7cfc6
    prev=[0x159], succ=[]
    =================================
    0x7cfe6: v7cfe6(0x708) = CONST 
    0x7d006: CALLPRIVATE v7cfe6(0x708)

    Begin block 0x7c5c6
    prev=[0x14e], succ=[]
    =================================
    0x7c5e6: v7c5e6(0x6a3) = CONST 
    0x7c606: CALLPRIVATE v7c5e6(0x6a3)

    Begin block 0x7bbc6
    prev=[0x143], succ=[]
    =================================
    0x7bbe6: v7bbe6(0x690) = CONST 
    0x7bc06: CALLPRIVATE v7bbe6(0x690)

    Begin block 0x7b1c6
    prev=[0x138], succ=[]
    =================================
    0x7b1e6: v7b1e6(0x67d) = CONST 
    0x7b206: CALLPRIVATE v7b1e6(0x67d)

    Begin block 0x7a7c6
    prev=[0x12d], succ=[]
    =================================
    0x7a7e6: v7a7e6(0x618) = CONST 
    0x7a806: CALLPRIVATE v7a7e6(0x618)

    Begin block 0x79dc6
    prev=[0x122], succ=[]
    =================================
    0x79de6: v79de6(0x5f0) = CONST 
    0x79e06: CALLPRIVATE v79de6(0x5f0)

    Begin block 0x793c6
    prev=[0x117], succ=[]
    =================================
    0x793e6: v793e6(0x5ce) = CONST 
    0x79406: CALLPRIVATE v793e6(0x5ce)

    Begin block 0x789c6
    prev=[0x10c], succ=[]
    =================================
    0x789e6: v789e6(0x562) = CONST 
    0x78a06: CALLPRIVATE v789e6(0x562)

    Begin block 0x77fc6
    prev=[0x101], succ=[]
    =================================
    0x77fe6: v77fe6(0x540) = CONST 
    0x78006: CALLPRIVATE v77fe6(0x540)

    Begin block 0x775c6
    prev=[0xf6], succ=[]
    =================================
    0x775e6: v775e6(0x52a) = CONST 
    0x77606: CALLPRIVATE v775e6(0x52a)

    Begin block 0x76bc6
    prev=[0xeb], succ=[]
    =================================
    0x76be6: v76be6(0x508) = CONST 
    0x76c06: CALLPRIVATE v76be6(0x508)

    Begin block 0x761c6
    prev=[0xe0], succ=[]
    =================================
    0x761e6: v761e6(0x4f5) = CONST 
    0x76206: CALLPRIVATE v761e6(0x4f5)

    Begin block 0x757c6
    prev=[0xd5], succ=[]
    =================================
    0x757e6: v757e6(0x4c6) = CONST 
    0x75806: CALLPRIVATE v757e6(0x4c6)

    Begin block 0x74dc6
    prev=[0xca], succ=[]
    =================================
    0x74de6: v74de6(0x4a1) = CONST 
    0x74e06: CALLPRIVATE v74de6(0x4a1)

    Begin block 0x743c6
    prev=[0xbf], succ=[]
    =================================
    0x743e6: v743e6(0x482) = CONST 
    0x74406: CALLPRIVATE v743e6(0x482)

    Begin block 0x739c6
    prev=[0xb4], succ=[]
    =================================
    0x739e6: v739e6(0x46f) = CONST 
    0x73a06: CALLPRIVATE v739e6(0x46f)

    Begin block 0x72fc6
    prev=[0xa9], succ=[]
    =================================
    0x72fe6: v72fe6(0x450) = CONST 
    0x73006: CALLPRIVATE v72fe6(0x450)

    Begin block 0x725c6
    prev=[0x9e], succ=[]
    =================================
    0x725e6: v725e6(0x43a) = CONST 
    0x72606: CALLPRIVATE v725e6(0x43a)

    Begin block 0x71bc6
    prev=[0x93], succ=[]
    =================================
    0x71be6: v71be6(0x38c) = CONST 
    0x71c06: CALLPRIVATE v71be6(0x38c)

    Begin block 0x711c6
    prev=[0x88], succ=[]
    =================================
    0x711e6: v711e6(0x376) = CONST 
    0x71206: CALLPRIVATE v711e6(0x376)

    Begin block 0x707c6
    prev=[0x7d], succ=[]
    =================================
    0x707e6: v707e6(0x354) = CONST 
    0x70806: CALLPRIVATE v707e6(0x354)

    Begin block 0x6fdc6
    prev=[0x72], succ=[]
    =================================
    0x6fde6: v6fde6(0x335) = CONST 
    0x6fe06: CALLPRIVATE v6fde6(0x335)

    Begin block 0x6f3c6
    prev=[0x67], succ=[]
    =================================
    0x6f3e6: v6f3e6(0x322) = CONST 
    0x6f406: CALLPRIVATE v6f3e6(0x322)

    Begin block 0x6e9c6
    prev=[0x5c], succ=[]
    =================================
    0x6e9e6: v6e9e6(0x2fa) = CONST 
    0x6ea06: CALLPRIVATE v6e9e6(0x2fa)

    Begin block 0x6dfc6
    prev=[0x51], succ=[]
    =================================
    0x6dfe6: v6dfe6(0x2e7) = CONST 
    0x6e006: CALLPRIVATE v6dfe6(0x2e7)

    Begin block 0x6d5c6
    prev=[0x46], succ=[]
    =================================
    0x6d5e6: v6d5e6(0x2c8) = CONST 
    0x6d606: CALLPRIVATE v6d5e6(0x2c8)

    Begin block 0x6cbc6
    prev=[0x3b], succ=[]
    =================================
    0x6cbe6: v6cbe6(0x292) = CONST 
    0x6cc06: CALLPRIVATE v6cbe6(0x292)

    Begin block 0x6c1c6
    prev=[0x30], succ=[]
    =================================
    0x6c1e6: v6c1e6(0x27f) = CONST 
    0x6c206: CALLPRIVATE v6c1e6(0x27f)

    Begin block 0x6b7c6
    prev=[0x25], succ=[]
    =================================
    0x6b7e6: v6b7e6(0x25a) = CONST 
    0x6b806: CALLPRIVATE v6b7e6(0x25a)

    Begin block 0x6adc6
    prev=[0xb], succ=[]
    =================================
    0x6ade6: v6ade6(0x236) = CONST 
    0x6ae06: CALLPRIVATE v6ade6(0x236)

}

function 0x1117(v1117arg0, v1117arg1, v1117arg2) private {
    Begin block 0x1117
    prev=[], succ=[0x112d]
    =================================
    0x1118: v1118(0x112d) = CONST 
    0x111b: v111b = CALLER 
    0x111c: v111c(0x0) = CONST 
    0x111e: v111e = CALLDATALOAD v111c(0x0)
    0x111f: v111f(0x1) = CONST 
    0x1121: v1121(0xe0) = CONST 
    0x1123: v1123(0x2) = CONST 
    0x1125: v1125(0x100000000000000000000000000000000000000000000000000000000) = EXP v1123(0x2), v1121(0xe0)
    0x1126: v1126(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v1125(0x100000000000000000000000000000000000000000000000000000000), v111f(0x1)
    0x1127: v1127(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v1126(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1128: v1128 = AND v1127(0xffffffff00000000000000000000000000000000000000000000000000000000), v111e
    0x1129: v1129(0x182e) = CONST 
    0x112c: v112c_0 = CALLPRIVATE v1129(0x182e), v1128, v111b, v1118(0x112d)

    Begin block 0x112d
    prev=[0x1117], succ=[0x1134, 0x1138]
    =================================
    0x112e: v112e = ISZERO v112c_0
    0x112f: v112f = ISZERO v112e
    0x1130: v1130(0x1138) = CONST 
    0x1133: JUMPI v1130(0x1138), v112f

    Begin block 0x1134
    prev=[0x112d], succ=[]
    =================================
    0x1134: v1134(0x0) = CONST 
    0x1137: REVERT v1134(0x0), v1134(0x0)

    Begin block 0x1138
    prev=[0x112d], succ=[0x114b, 0x114f]
    =================================
    0x1139: v1139(0x4) = CONST 
    0x113b: v113b = SLOAD v1139(0x4)
    0x113c: v113c(0xa0) = CONST 
    0x113e: v113e(0x2) = CONST 
    0x1140: v1140(0x10000000000000000000000000000000000000000) = EXP v113e(0x2), v113c(0xa0)
    0x1142: v1142 = DIV v113b, v1140(0x10000000000000000000000000000000000000000)
    0x1143: v1143(0xff) = CONST 
    0x1145: v1145 = AND v1143(0xff), v1142
    0x1146: v1146 = ISZERO v1145
    0x1147: v1147(0x114f) = CONST 
    0x114a: JUMPI v1147(0x114f), v1146

    Begin block 0x114b
    prev=[0x1138], succ=[]
    =================================
    0x114b: v114b(0x0) = CONST 
    0x114e: REVERT v114b(0x0), v114b(0x0)

    Begin block 0x114f
    prev=[0x1138], succ=[0x1b7f]
    =================================
    0x1150: v1150(0x1159) = CONST 
    0x1155: v1155(0x1b7f) = CONST 
    0x1158: JUMP v1155(0x1b7f)

    Begin block 0x1b7f
    prev=[0x114f], succ=[0x1b95]
    =================================
    0x1b80: v1b80(0x1b95) = CONST 
    0x1b83: v1b83 = CALLER 
    0x1b84: v1b84(0x0) = CONST 
    0x1b86: v1b86 = CALLDATALOAD v1b84(0x0)
    0x1b87: v1b87(0x1) = CONST 
    0x1b89: v1b89(0xe0) = CONST 
    0x1b8b: v1b8b(0x2) = CONST 
    0x1b8d: v1b8d(0x100000000000000000000000000000000000000000000000000000000) = EXP v1b8b(0x2), v1b89(0xe0)
    0x1b8e: v1b8e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v1b8d(0x100000000000000000000000000000000000000000000000000000000), v1b87(0x1)
    0x1b8f: v1b8f(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v1b8e(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1b90: v1b90 = AND v1b8f(0xffffffff00000000000000000000000000000000000000000000000000000000), v1b86
    0x1b91: v1b91(0x182e) = CONST 
    0x1b94: v1b94_0 = CALLPRIVATE v1b91(0x182e), v1b90, v1b83, v1b80(0x1b95)

    Begin block 0x1b95
    prev=[0x1b7f], succ=[0x1b9c, 0x1ba0]
    =================================
    0x1b96: v1b96 = ISZERO v1b94_0
    0x1b97: v1b97 = ISZERO v1b96
    0x1b98: v1b98(0x1ba0) = CONST 
    0x1b9b: JUMPI v1b98(0x1ba0), v1b97

    Begin block 0x1b9c
    prev=[0x1b95], succ=[]
    =================================
    0x1b9c: v1b9c(0x0) = CONST 
    0x1b9f: REVERT v1b9c(0x0), v1b9c(0x0)

    Begin block 0x1ba0
    prev=[0x1b95], succ=[0x1bb3, 0x1bb7]
    =================================
    0x1ba1: v1ba1(0x4) = CONST 
    0x1ba3: v1ba3 = SLOAD v1ba1(0x4)
    0x1ba4: v1ba4(0xa0) = CONST 
    0x1ba6: v1ba6(0x2) = CONST 
    0x1ba8: v1ba8(0x10000000000000000000000000000000000000000) = EXP v1ba6(0x2), v1ba4(0xa0)
    0x1baa: v1baa = DIV v1ba3, v1ba8(0x10000000000000000000000000000000000000000)
    0x1bab: v1bab(0xff) = CONST 
    0x1bad: v1bad = AND v1bab(0xff), v1baa
    0x1bae: v1bae = ISZERO v1bad
    0x1baf: v1baf(0x1bb7) = CONST 
    0x1bb2: JUMPI v1baf(0x1bb7), v1bae

    Begin block 0x1bb3
    prev=[0x1ba0], succ=[]
    =================================
    0x1bb3: v1bb3(0x0) = CONST 
    0x1bb6: REVERT v1bb3(0x0), v1bb3(0x0)

    Begin block 0x1bb7
    prev=[0x1ba0], succ=[0x1bd4, 0x1c00]
    =================================
    0x1bb8: v1bb8 = CALLER 
    0x1bb9: v1bb9(0x1) = CONST 
    0x1bbb: v1bbb(0xa0) = CONST 
    0x1bbd: v1bbd(0x2) = CONST 
    0x1bbf: v1bbf(0x10000000000000000000000000000000000000000) = EXP v1bbd(0x2), v1bbb(0xa0)
    0x1bc0: v1bc0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bbf(0x10000000000000000000000000000000000000000), v1bb9(0x1)
    0x1bc1: v1bc1 = AND v1bc0(0xffffffffffffffffffffffffffffffffffffffff), v1bb8
    0x1bc3: v1bc3(0x1) = CONST 
    0x1bc5: v1bc5(0xa0) = CONST 
    0x1bc7: v1bc7(0x2) = CONST 
    0x1bc9: v1bc9(0x10000000000000000000000000000000000000000) = EXP v1bc7(0x2), v1bc5(0xa0)
    0x1bca: v1bca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bc9(0x10000000000000000000000000000000000000000), v1bc3(0x1)
    0x1bcb: v1bcb = AND v1bca(0xffffffffffffffffffffffffffffffffffffffff), v1117arg1
    0x1bcc: v1bcc = EQ v1bcb, v1bc1
    0x1bcd: v1bcd = ISZERO v1bcc
    0x1bcf: v1bcf = ISZERO v1bcd
    0x1bd0: v1bd0(0x1c00) = CONST 
    0x1bd3: JUMPI v1bd0(0x1c00), v1bcf

    Begin block 0x1bd4
    prev=[0x1bb7], succ=[0x1c00]
    =================================
    0x1bd5: v1bd5(0x1) = CONST 
    0x1bd7: v1bd7(0xa0) = CONST 
    0x1bd9: v1bd9(0x2) = CONST 
    0x1bdb: v1bdb(0x10000000000000000000000000000000000000000) = EXP v1bd9(0x2), v1bd7(0xa0)
    0x1bdc: v1bdc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1bdb(0x10000000000000000000000000000000000000000), v1bd5(0x1)
    0x1bdf: v1bdf = AND v1117arg1, v1bdc(0xffffffffffffffffffffffffffffffffffffffff)
    0x1be0: v1be0(0x0) = CONST 
    0x1be4: MSTORE v1be0(0x0), v1bdf
    0x1be5: v1be5(0x5) = CONST 
    0x1be7: v1be7(0x20) = CONST 
    0x1beb: MSTORE v1be7(0x20), v1be5(0x5)
    0x1bec: v1bec(0x40) = CONST 
    0x1bf0: v1bf0 = SHA3 v1be0(0x0), v1bec(0x40)
    0x1bf1: v1bf1 = CALLER 
    0x1bf4: v1bf4 = AND v1bdc(0xffffffffffffffffffffffffffffffffffffffff), v1bf1
    0x1bf6: MSTORE v1be0(0x0), v1bf4
    0x1bf9: MSTORE v1be7(0x20), v1bf0
    0x1bfa: v1bfa = SHA3 v1be0(0x0), v1bec(0x40)
    0x1bfb: v1bfb = SLOAD v1bfa
    0x1bfc: v1bfc(0xff) = CONST 
    0x1bfe: v1bfe = AND v1bfc(0xff), v1bfb
    0x1bff: v1bff = ISZERO v1bfe
    0xef26: vef26(0x1c00) = CONST 
    0xef46: JUMP vef26(0x1c00)

    Begin block 0x1c00
    prev=[0x1bb7, 0x1bd4], succ=[0x1c06, 0x1c5e]
    =================================
    0x1c00_0x0: v1c00_0 = PHI v1bcd, v1bff
    0x1c01: v1c01 = ISZERO v1c00_0
    0x1c02: v1c02(0x1c5e) = CONST 
    0x1c05: JUMPI v1c02(0x1c5e), v1c01

    Begin block 0x1c06
    prev=[0x1c00], succ=[0x1c36]
    =================================
    0x1c06: v1c06(0x1) = CONST 
    0x1c08: v1c08(0xa0) = CONST 
    0x1c0a: v1c0a(0x2) = CONST 
    0x1c0c: v1c0c(0x10000000000000000000000000000000000000000) = EXP v1c0a(0x2), v1c08(0xa0)
    0x1c0d: v1c0d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c0c(0x10000000000000000000000000000000000000000), v1c06(0x1)
    0x1c10: v1c10 = AND v1117arg1, v1c0d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c11: v1c11(0x0) = CONST 
    0x1c15: MSTORE v1c11(0x0), v1c10
    0x1c16: v1c16(0x2) = CONST 
    0x1c18: v1c18(0x20) = CONST 
    0x1c1c: MSTORE v1c18(0x20), v1c16(0x2)
    0x1c1d: v1c1d(0x40) = CONST 
    0x1c21: v1c21 = SHA3 v1c11(0x0), v1c1d(0x40)
    0x1c22: v1c22 = CALLER 
    0x1c25: v1c25 = AND v1c0d(0xffffffffffffffffffffffffffffffffffffffff), v1c22
    0x1c27: MSTORE v1c11(0x0), v1c25
    0x1c2a: MSTORE v1c18(0x20), v1c21
    0x1c2b: v1c2b = SHA3 v1c11(0x0), v1c1d(0x40)
    0x1c2c: v1c2c = SLOAD v1c2b
    0x1c2d: v1c2d(0x1c36) = CONST 
    0x1c32: v1c32(0x1d58) = CONST 
    0x1c35: v1c35_0 = CALLPRIVATE v1c32(0x1d58), v1117arg0, v1c2c, v1c2d(0x1c36)

    Begin block 0x1c36
    prev=[0x1c06], succ=[0x1c5e]
    =================================
    0x1c37: v1c37(0x1) = CONST 
    0x1c39: v1c39(0xa0) = CONST 
    0x1c3b: v1c3b(0x2) = CONST 
    0x1c3d: v1c3d(0x10000000000000000000000000000000000000000) = EXP v1c3b(0x2), v1c39(0xa0)
    0x1c3e: v1c3e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c3d(0x10000000000000000000000000000000000000000), v1c37(0x1)
    0x1c41: v1c41 = AND v1117arg1, v1c3e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c42: v1c42(0x0) = CONST 
    0x1c46: MSTORE v1c42(0x0), v1c41
    0x1c47: v1c47(0x2) = CONST 
    0x1c49: v1c49(0x20) = CONST 
    0x1c4d: MSTORE v1c49(0x20), v1c47(0x2)
    0x1c4e: v1c4e(0x40) = CONST 
    0x1c52: v1c52 = SHA3 v1c42(0x0), v1c4e(0x40)
    0x1c53: v1c53 = CALLER 
    0x1c56: v1c56 = AND v1c3e(0xffffffffffffffffffffffffffffffffffffffff), v1c53
    0x1c58: MSTORE v1c42(0x0), v1c56
    0x1c5b: MSTORE v1c49(0x20), v1c52
    0x1c5c: v1c5c = SHA3 v1c42(0x0), v1c4e(0x40)
    0x1c5d: SSTORE v1c5c, v1c35_0
    0xf926: vf926(0x1c5e) = CONST 
    0xf946: JUMP vf926(0x1c5e)

    Begin block 0x1c5e
    prev=[0x1c00, 0x1c36], succ=[0x1c81]
    =================================
    0x1c5f: v1c5f(0x1) = CONST 
    0x1c61: v1c61(0xa0) = CONST 
    0x1c63: v1c63(0x2) = CONST 
    0x1c65: v1c65(0x10000000000000000000000000000000000000000) = EXP v1c63(0x2), v1c61(0xa0)
    0x1c66: v1c66(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c65(0x10000000000000000000000000000000000000000), v1c5f(0x1)
    0x1c68: v1c68 = AND v1117arg1, v1c66(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c69: v1c69(0x0) = CONST 
    0x1c6d: MSTORE v1c69(0x0), v1c68
    0x1c6e: v1c6e(0x1) = CONST 
    0x1c70: v1c70(0x20) = CONST 
    0x1c72: MSTORE v1c70(0x20), v1c6e(0x1)
    0x1c73: v1c73(0x40) = CONST 
    0x1c76: v1c76 = SHA3 v1c69(0x0), v1c73(0x40)
    0x1c77: v1c77 = SLOAD v1c76
    0x1c78: v1c78(0x1c81) = CONST 
    0x1c7d: v1c7d(0x1d58) = CONST 
    0x1c80: v1c80_0 = CALLPRIVATE v1c7d(0x1d58), v1117arg0, v1c77, v1c78(0x1c81)

    Begin block 0x1c81
    prev=[0x1c5e], succ=[0x1ca8]
    =================================
    0x1c82: v1c82(0x1) = CONST 
    0x1c84: v1c84(0xa0) = CONST 
    0x1c86: v1c86(0x2) = CONST 
    0x1c88: v1c88(0x10000000000000000000000000000000000000000) = EXP v1c86(0x2), v1c84(0xa0)
    0x1c89: v1c89(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c88(0x10000000000000000000000000000000000000000), v1c82(0x1)
    0x1c8b: v1c8b = AND v1117arg1, v1c89(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c8c: v1c8c(0x0) = CONST 
    0x1c90: MSTORE v1c8c(0x0), v1c8b
    0x1c91: v1c91(0x1) = CONST 
    0x1c93: v1c93(0x20) = CONST 
    0x1c95: MSTORE v1c93(0x20), v1c91(0x1)
    0x1c96: v1c96(0x40) = CONST 
    0x1c99: v1c99 = SHA3 v1c8c(0x0), v1c96(0x40)
    0x1c9d: SSTORE v1c99, v1c80_0
    0x1c9e: v1c9e = SLOAD v1c8c(0x0)
    0x1c9f: v1c9f(0x1ca8) = CONST 
    0x1ca4: v1ca4(0x1d58) = CONST 
    0x1ca7: v1ca7_0 = CALLPRIVATE v1ca4(0x1d58), v1117arg0, v1c9e, v1c9f(0x1ca8)

    Begin block 0x1ca8
    prev=[0x1c81], succ=[0x1159]
    =================================
    0x1ca9: v1ca9(0x0) = CONST 
    0x1cab: SSTORE v1ca9(0x0), v1ca7_0
    0x1cac: v1cac(0x1) = CONST 
    0x1cae: v1cae(0xa0) = CONST 
    0x1cb0: v1cb0(0x2) = CONST 
    0x1cb2: v1cb2(0x10000000000000000000000000000000000000000) = EXP v1cb0(0x2), v1cae(0xa0)
    0x1cb3: v1cb3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1cb2(0x10000000000000000000000000000000000000000), v1cac(0x1)
    0x1cb5: v1cb5 = AND v1117arg1, v1cb3(0xffffffffffffffffffffffffffffffffffffffff)
    0x1cb6: v1cb6(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x1cd8: v1cd8(0x40) = CONST 
    0x1cda: v1cda = MLOAD v1cd8(0x40)
    0x1cdd: MSTORE v1cda, v1117arg0
    0x1cde: v1cde(0x20) = CONST 
    0x1ce0: v1ce0 = ADD v1cde(0x20), v1cda
    0x1ce1: v1ce1(0x40) = CONST 
    0x1ce3: v1ce3 = MLOAD v1ce1(0x40)
    0x1ce6: v1ce6 = SUB v1ce0, v1ce3
    0x1ce8: LOG2 v1ce3, v1ce6, v1cb6(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v1cb5
    0x1ceb: JUMP v1150(0x1159)

    Begin block 0x1159
    prev=[0x1ca8], succ=[]
    =================================
    0x115a: v115a(0x0) = CONST 
    0x115d: v115d(0x1) = CONST 
    0x115f: v115f(0xa0) = CONST 
    0x1161: v1161(0x2) = CONST 
    0x1163: v1163(0x10000000000000000000000000000000000000000) = EXP v1161(0x2), v115f(0xa0)
    0x1164: v1164(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1163(0x10000000000000000000000000000000000000000), v115d(0x1)
    0x1165: v1165 = AND v1164(0xffffffffffffffffffffffffffffffffffffffff), v1117arg1
    0x1166: v1166(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1188: v1188(0x40) = CONST 
    0x118a: v118a = MLOAD v1188(0x40)
    0x118d: MSTORE v118a, v1117arg0
    0x118e: v118e(0x20) = CONST 
    0x1190: v1190 = ADD v118e(0x20), v118a
    0x1191: v1191(0x40) = CONST 
    0x1193: v1193 = MLOAD v1191(0x40)
    0x1196: v1196 = SUB v1190, v1193
    0x1198: LOG3 v1193, v1196, v1166(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1165, v115a(0x0)
    0x119b: RETURNPRIVATE v1117arg2

}

function 0x119c(v119carg0, v119carg1) private {
    Begin block 0x119c
    prev=[], succ=[0x23450]
    =================================
    0x119d: v119d(0x23450) = CONST 
    0x11a0: v11a0 = CALLER 
    0x11a2: v11a2(0xcc3) = CONST 
    0x11a5: CALLPRIVATE v11a2(0xcc3), v119carg0, v11a0, v119d(0x23450)

    Begin block 0x23450
    prev=[0x119c], succ=[]
    =================================
    0x23452: RETURNPRIVATE v119carg1

}

function 0x11a6(v11a6arg0, v11a6arg1, v11a6arg2) private {
    Begin block 0x11a6
    prev=[], succ=[0x23472]
    =================================
    0x11a7: v11a7(0x0) = CONST 
    0x11a9: v11a9(0x23472) = CONST 
    0x11ac: v11ac = CALLER 
    0x11af: v11af(0xac8) = CONST 
    0x11b2: v11b2_0 = CALLPRIVATE v11af(0xac8), v11a6arg0, v11a6arg1, v11ac, v11a9(0x23472)

    Begin block 0x23472
    prev=[0x11a6], succ=[0x2ac84]
    =================================
    0x26f5e: v26f5e(0x2ac84) = CONST 
    0x26f7e: JUMP v26f5e(0x2ac84)

    Begin block 0x2ac84
    prev=[0x23472], succ=[]
    =================================
    0x2ac89: RETURNPRIVATE v11a6arg2, v11b2_0

}

function 0x11b3(v11b3arg0, v11b3arg1, v11b3arg2, v11b3arg3, v11b3arg4) private {
    Begin block 0x11b3
    prev=[], succ=[0x11cd]
    =================================
    0x11b4: v11b4(0x9) = CONST 
    0x11b6: v11b6 = SLOAD v11b4(0x9)
    0x11b7: v11b7(0x0) = CONST 
    0x11bc: v11bc(0x11cd) = CONST 
    0x11c0: v11c0(0x1) = CONST 
    0x11c2: v11c2(0xa0) = CONST 
    0x11c4: v11c4(0x2) = CONST 
    0x11c6: v11c6(0x10000000000000000000000000000000000000000) = EXP v11c4(0x2), v11c2(0xa0)
    0x11c7: v11c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11c6(0x10000000000000000000000000000000000000000), v11c0(0x1)
    0x11c8: v11c8 = AND v11c7(0xffffffffffffffffffffffffffffffffffffffff), v11b6
    0x11c9: v11c9(0x828) = CONST 
    0x11cc: v11cc_0 = CALLPRIVATE v11c9(0x828), v11c8, v11bc(0x11cd)

    Begin block 0x11cd
    prev=[0x11b3], succ=[0x11d3, 0x1264]
    =================================
    0x11ce: v11ce = ISZERO v11cc_0
    0x11cf: v11cf(0x1264) = CONST 
    0x11d2: JUMPI v11cf(0x1264), v11ce

    Begin block 0x11d3
    prev=[0x11cd], succ=[0x123a, 0x123e]
    =================================
    0x11d3: v11d3(0x9) = CONST 
    0x11d5: v11d5 = SLOAD v11d3(0x9)
    0x11d6: v11d6(0x1) = CONST 
    0x11d8: v11d8(0xa0) = CONST 
    0x11da: v11da(0x2) = CONST 
    0x11dc: v11dc(0x10000000000000000000000000000000000000000) = EXP v11da(0x2), v11d8(0xa0)
    0x11dd: v11dd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11dc(0x10000000000000000000000000000000000000000), v11d6(0x1)
    0x11de: v11de = AND v11dd(0xffffffffffffffffffffffffffffffffffffffff), v11d5
    0x11df: v11df(0x4a393149) = CONST 
    0x11e7: v11e7(0x0) = CONST 
    0x11e9: v11e9(0x40) = CONST 
    0x11eb: v11eb = MLOAD v11e9(0x40)
    0x11ec: v11ec(0x20) = CONST 
    0x11ee: v11ee = ADD v11ec(0x20), v11eb
    0x11ef: MSTORE v11ee, v11e7(0x0)
    0x11f0: v11f0(0x40) = CONST 
    0x11f2: v11f2 = MLOAD v11f0(0x40)
    0x11f3: v11f3(0xe0) = CONST 
    0x11f5: v11f5(0x2) = CONST 
    0x11f7: v11f7(0x100000000000000000000000000000000000000000000000000000000) = EXP v11f5(0x2), v11f3(0xe0)
    0x11f8: v11f8(0xffffffff) = CONST 
    0x11fe: v11fe(0x4a393149) = AND v11df(0x4a393149), v11f8(0xffffffff)
    0x11ff: v11ff(0x4a39314900000000000000000000000000000000000000000000000000000000) = MUL v11fe(0x4a393149), v11f7(0x100000000000000000000000000000000000000000000000000000000)
    0x1201: MSTORE v11f2, v11ff(0x4a39314900000000000000000000000000000000000000000000000000000000)
    0x1202: v1202(0x1) = CONST 
    0x1204: v1204(0xa0) = CONST 
    0x1206: v1206(0x2) = CONST 
    0x1208: v1208(0x10000000000000000000000000000000000000000) = EXP v1206(0x2), v1204(0xa0)
    0x1209: v1209(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1208(0x10000000000000000000000000000000000000000), v1202(0x1)
    0x120c: v120c = AND v1209(0xffffffffffffffffffffffffffffffffffffffff), v11b3arg3
    0x120d: v120d(0x4) = CONST 
    0x1210: v1210 = ADD v11f2, v120d(0x4)
    0x1211: MSTORE v1210, v120c
    0x1215: v1215 = AND v1209(0xffffffffffffffffffffffffffffffffffffffff), v11b3arg2
    0x1216: v1216(0x24) = CONST 
    0x1219: v1219 = ADD v11f2, v1216(0x24)
    0x121a: MSTORE v1219, v1215
    0x121b: v121b(0x44) = CONST 
    0x121e: v121e = ADD v11f2, v121b(0x44)
    0x1222: MSTORE v121e, v11b3arg1
    0x1223: v1223(0x64) = CONST 
    0x1225: v1225 = ADD v1223(0x64), v11f2
    0x1226: v1226(0x20) = CONST 
    0x1228: v1228(0x40) = CONST 
    0x122a: v122a = MLOAD v1228(0x40)
    0x122d: v122d = SUB v1225, v122a
    0x122f: v122f(0x0) = CONST 
    0x1233: v1233 = EXTCODESIZE v11de
    0x1234: v1234 = ISZERO v1233
    0x1235: v1235 = ISZERO v1234
    0x1236: v1236(0x123e) = CONST 
    0x1239: JUMPI v1236(0x123e), v1235

    Begin block 0x123a
    prev=[0x11d3], succ=[]
    =================================
    0x123a: v123a(0x0) = CONST 
    0x123d: REVERT v123a(0x0), v123a(0x0)

    Begin block 0x123e
    prev=[0x11d3], succ=[0x124b, 0x124f]
    =================================
    0x123f: v123f(0x2c6) = CONST 
    0x1242: v1242 = GAS 
    0x1243: v1243 = SUB v1242, v123f(0x2c6)
    0x1244: v1244 = CALL v1243, v11de, v122f(0x0), v122a, v122d, v122a, v1226(0x20)
    0x1245: v1245 = ISZERO v1244
    0x1246: v1246 = ISZERO v1245
    0x1247: v1247(0x124f) = CONST 
    0x124a: JUMPI v1247(0x124f), v1246

    Begin block 0x124b
    prev=[0x123e], succ=[]
    =================================
    0x124b: v124b(0x0) = CONST 
    0x124e: REVERT v124b(0x0), v124b(0x0)

    Begin block 0x124f
    prev=[0x123e], succ=[0x1260, 0x1264]
    =================================
    0x1253: v1253(0x40) = CONST 
    0x1255: v1255 = MLOAD v1253(0x40)
    0x1257: v1257 = MLOAD v1255
    0x125a: v125a = ISZERO v1257
    0x125b: v125b = ISZERO v125a
    0x125c: v125c(0x1264) = CONST 
    0x125f: JUMPI v125c(0x1264), v125b

    Begin block 0x1260
    prev=[0x124f], succ=[]
    =================================
    0x1260: v1260(0x0) = CONST 
    0x1263: REVERT v1260(0x0), v1260(0x0)

    Begin block 0x1264
    prev=[0x11cd, 0x124f], succ=[0x126f]
    =================================
    0x1265: v1265(0x126f) = CONST 
    0x126b: v126b(0x1945) = CONST 
    0x126e: v126e_0 = CALLPRIVATE v126b(0x1945), v11b3arg1, v11b3arg2, v11b3arg3, v1265(0x126f)

    Begin block 0x126f
    prev=[0x1264], succ=[0x1276, 0x127a]
    =================================
    0x1270: v1270 = ISZERO v126e_0
    0x1271: v1271 = ISZERO v1270
    0x1272: v1272(0x127a) = CONST 
    0x1275: JUMPI v1272(0x127a), v1271

    Begin block 0x1276
    prev=[0x126f], succ=[]
    =================================
    0x1276: v1276(0x0) = CONST 
    0x1279: REVERT v1276(0x0), v1276(0x0)

    Begin block 0x127a
    prev=[0x126f], succ=[0x1283]
    =================================
    0x127b: v127b(0x1283) = CONST 
    0x127f: v127f(0x828) = CONST 
    0x1282: v1282_0 = CALLPRIVATE v127f(0x828), v11b3arg2, v127b(0x1283)

    Begin block 0x1283
    prev=[0x127a], succ=[0x1289, 0x136b]
    =================================
    0x1284: v1284 = ISZERO v1282_0
    0x1285: v1285(0x136b) = CONST 
    0x1288: JUMPI v1285(0x136b), v1284

    Begin block 0x1289
    prev=[0x1283], succ=[0x12f1]
    =================================
    0x128b: v128b(0x1) = CONST 
    0x128d: v128d(0xa0) = CONST 
    0x128f: v128f(0x2) = CONST 
    0x1291: v1291(0x10000000000000000000000000000000000000000) = EXP v128f(0x2), v128d(0xa0)
    0x1292: v1292(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1291(0x10000000000000000000000000000000000000000), v128b(0x1)
    0x1294: v1294 = AND v11b3arg2, v1292(0xffffffffffffffffffffffffffffffffffffffff)
    0x1295: v1295(0xc0ee0b8a) = CONST 
    0x129d: v129d(0x40) = CONST 
    0x129f: v129f = MLOAD v129d(0x40)
    0x12a1: v12a1(0xffffffff) = CONST 
    0x12a6: v12a6(0xc0ee0b8a) = AND v12a1(0xffffffff), v1295(0xc0ee0b8a)
    0x12a7: v12a7(0xe0) = CONST 
    0x12a9: v12a9(0x2) = CONST 
    0x12ab: v12ab(0x100000000000000000000000000000000000000000000000000000000) = EXP v12a9(0x2), v12a7(0xe0)
    0x12ac: v12ac(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000) = MUL v12ab(0x100000000000000000000000000000000000000000000000000000000), v12a6(0xc0ee0b8a)
    0x12ae: MSTORE v129f, v12ac(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000)
    0x12af: v12af(0x4) = CONST 
    0x12b1: v12b1 = ADD v12af(0x4), v129f
    0x12b4: v12b4(0x1) = CONST 
    0x12b6: v12b6(0xa0) = CONST 
    0x12b8: v12b8(0x2) = CONST 
    0x12ba: v12ba(0x10000000000000000000000000000000000000000) = EXP v12b8(0x2), v12b6(0xa0)
    0x12bb: v12bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12ba(0x10000000000000000000000000000000000000000), v12b4(0x1)
    0x12bc: v12bc = AND v12bb(0xffffffffffffffffffffffffffffffffffffffff), v11b3arg3
    0x12bd: v12bd(0x1) = CONST 
    0x12bf: v12bf(0xa0) = CONST 
    0x12c1: v12c1(0x2) = CONST 
    0x12c3: v12c3(0x10000000000000000000000000000000000000000) = EXP v12c1(0x2), v12bf(0xa0)
    0x12c4: v12c4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12c3(0x10000000000000000000000000000000000000000), v12bd(0x1)
    0x12c5: v12c5 = AND v12c4(0xffffffffffffffffffffffffffffffffffffffff), v12bc
    0x12c7: MSTORE v12b1, v12c5
    0x12c8: v12c8(0x20) = CONST 
    0x12ca: v12ca = ADD v12c8(0x20), v12b1
    0x12cd: MSTORE v12ca, v11b3arg1
    0x12ce: v12ce(0x20) = CONST 
    0x12d0: v12d0 = ADD v12ce(0x20), v12ca
    0x12d2: v12d2(0x20) = CONST 
    0x12d4: v12d4 = ADD v12d2(0x20), v12d0
    0x12d7: v12d7 = SUB v12d4, v12b1
    0x12d9: MSTORE v12d0, v12d7
    0x12dd: v12dd = MLOAD v11b3arg0
    0x12df: MSTORE v12d4, v12dd
    0x12e0: v12e0(0x20) = CONST 
    0x12e2: v12e2 = ADD v12e0(0x20), v12d4
    0x12e6: v12e6 = MLOAD v11b3arg0
    0x12e8: v12e8(0x20) = CONST 
    0x12ea: v12ea = ADD v12e8(0x20), v11b3arg0
    0x12ef: v12ef(0x0) = CONST 
    0x9526: v9526(0x12f1) = CONST 
    0x9546: JUMP v9526(0x12f1)

    Begin block 0x12f1
    prev=[0x1289, 0x12fa], succ=[0x12fa, 0x1309]
    =================================
    0x12f1_0x0: v12f1_0 = PHI v12ef(0x0), v1304
    0x12f4: v12f4 = LT v12f1_0, v12e6
    0x12f5: v12f5 = ISZERO v12f4
    0x12f6: v12f6(0x1309) = CONST 
    0x12f9: JUMPI v12f6(0x1309), v12f5

    Begin block 0x12fa
    prev=[0x12f1], succ=[0x12f1]
    =================================
    0x12fa_0x0: v12fa_0 = PHI v12ef(0x0), v1304
    0x12fc: v12fc = ADD v12ea, v12fa_0
    0x12fd: v12fd = MLOAD v12fc
    0x1300: v1300 = ADD v12fa_0, v12e2
    0x1301: MSTORE v1300, v12fd
    0x1302: v1302(0x20) = CONST 
    0x1304: v1304 = ADD v1302(0x20), v12fa_0
    0x1305: v1305(0x12f1) = CONST 
    0x1308: JUMP v1305(0x12f1)

    Begin block 0x1309
    prev=[0x12f1], succ=[0x131d, 0x1336]
    =================================
    0x1312: v1312 = ADD v12e6, v12e2
    0x1314: v1314(0x1f) = CONST 
    0x1316: v1316 = AND v1314(0x1f), v12e6
    0x1318: v1318 = ISZERO v1316
    0x1319: v1319(0x1336) = CONST 
    0x131c: JUMPI v1319(0x1336), v1318

    Begin block 0x131d
    prev=[0x1309], succ=[0x1336]
    =================================
    0x131f: v131f = SUB v1312, v1316
    0x1321: v1321 = MLOAD v131f
    0x1322: v1322(0x1) = CONST 
    0x1325: v1325(0x20) = CONST 
    0x1327: v1327 = SUB v1325(0x20), v1316
    0x1328: v1328(0x100) = CONST 
    0x132b: v132b = EXP v1328(0x100), v1327
    0x132c: v132c = SUB v132b, v1322(0x1)
    0x132d: v132d = NOT v132c
    0x132e: v132e = AND v132d, v1321
    0x1330: MSTORE v131f, v132e
    0x1331: v1331(0x20) = CONST 
    0x1333: v1333 = ADD v1331(0x20), v131f
    0x9f26: v9f26(0x1336) = CONST 
    0x9f46: JUMP v9f26(0x1336)

    Begin block 0x1336
    prev=[0x1309, 0x131d], succ=[0x1352, 0x1356]
    =================================
    0x1336_0x1: v1336_1 = PHI v1312, v1333
    0x133e: v133e(0x0) = CONST 
    0x1340: v1340(0x40) = CONST 
    0x1342: v1342 = MLOAD v1340(0x40)
    0x1345: v1345 = SUB v1336_1, v1342
    0x1347: v1347(0x0) = CONST 
    0x134b: v134b = EXTCODESIZE v1294
    0x134c: v134c = ISZERO v134b
    0x134d: v134d = ISZERO v134c
    0x134e: v134e(0x1356) = CONST 
    0x1351: JUMPI v134e(0x1356), v134d

    Begin block 0x1352
    prev=[0x1336], succ=[]
    =================================
    0x1352: v1352(0x0) = CONST 
    0x1355: REVERT v1352(0x0), v1352(0x0)

    Begin block 0x1356
    prev=[0x1336], succ=[0x1363, 0x1367]
    =================================
    0x1357: v1357(0x2c6) = CONST 
    0x135a: v135a = GAS 
    0x135b: v135b = SUB v135a, v1357(0x2c6)
    0x135c: v135c = CALL v135b, v1294, v1347(0x0), v1342, v1345, v1342, v133e(0x0)
    0x135d: v135d = ISZERO v135c
    0x135e: v135e = ISZERO v135d
    0x135f: v135f(0x1367) = CONST 
    0x1362: JUMPI v135f(0x1367), v135e

    Begin block 0x1363
    prev=[0x1356], succ=[]
    =================================
    0x1363: v1363(0x0) = CONST 
    0x1366: REVERT v1363(0x0), v1363(0x0)

    Begin block 0x1367
    prev=[0x1356], succ=[0x136b]
    =================================
    0xa926: va926(0x136b) = CONST 
    0xa946: JUMP va926(0x136b)

    Begin block 0x136b
    prev=[0x1283, 0x1367], succ=[0x13cc]
    =================================
    0x136d: v136d(0x1) = CONST 
    0x136f: v136f(0xa0) = CONST 
    0x1371: v1371(0x2) = CONST 
    0x1373: v1373(0x10000000000000000000000000000000000000000) = EXP v1371(0x2), v136f(0xa0)
    0x1374: v1374(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1373(0x10000000000000000000000000000000000000000), v136d(0x1)
    0x1375: v1375 = AND v1374(0xffffffffffffffffffffffffffffffffffffffff), v11b3arg2
    0x1377: v1377(0x1) = CONST 
    0x1379: v1379(0xa0) = CONST 
    0x137b: v137b(0x2) = CONST 
    0x137d: v137d(0x10000000000000000000000000000000000000000) = EXP v137b(0x2), v1379(0xa0)
    0x137e: v137e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v137d(0x10000000000000000000000000000000000000000), v1377(0x1)
    0x137f: v137f = AND v137e(0xffffffffffffffffffffffffffffffffffffffff), v11b3arg3
    0x1380: v1380(0x9bfafdc2ae8835972d7b64ef3f8f307165ac22ceffde4a742c52da5487f45fd1) = CONST 
    0x13a3: v13a3(0x40) = CONST 
    0x13a5: v13a5 = MLOAD v13a3(0x40)
    0x13a8: MSTORE v13a5, v11b3arg1
    0x13a9: v13a9(0x40) = CONST 
    0x13ab: v13ab(0x20) = CONST 
    0x13ae: v13ae = ADD v13a5, v13ab(0x20)
    0x13b1: MSTORE v13ae, v13a9(0x40)
    0x13b4: v13b4 = ADD v13a5, v13a9(0x40)
    0x13b8: v13b8 = MLOAD v11b3arg0
    0x13ba: MSTORE v13b4, v13b8
    0x13bb: v13bb(0x20) = CONST 
    0x13bd: v13bd = ADD v13bb(0x20), v13b4
    0x13c1: v13c1 = MLOAD v11b3arg0
    0x13c3: v13c3(0x20) = CONST 
    0x13c5: v13c5 = ADD v13c3(0x20), v11b3arg0
    0x13ca: v13ca(0x0) = CONST 
    0xb326: vb326(0x13cc) = CONST 
    0xb346: JUMP vb326(0x13cc)

    Begin block 0x13cc
    prev=[0x136b, 0x13d5], succ=[0x13d5, 0x13e4]
    =================================
    0x13cc_0x0: v13cc_0 = PHI v13ca(0x0), v13df
    0x13cf: v13cf = LT v13cc_0, v13c1
    0x13d0: v13d0 = ISZERO v13cf
    0x13d1: v13d1(0x13e4) = CONST 
    0x13d4: JUMPI v13d1(0x13e4), v13d0

    Begin block 0x13d5
    prev=[0x13cc], succ=[0x13cc]
    =================================
    0x13d5_0x0: v13d5_0 = PHI v13ca(0x0), v13df
    0x13d7: v13d7 = ADD v13c5, v13d5_0
    0x13d8: v13d8 = MLOAD v13d7
    0x13db: v13db = ADD v13d5_0, v13bd
    0x13dc: MSTORE v13db, v13d8
    0x13dd: v13dd(0x20) = CONST 
    0x13df: v13df = ADD v13dd(0x20), v13d5_0
    0x13e0: v13e0(0x13cc) = CONST 
    0x13e3: JUMP v13e0(0x13cc)

    Begin block 0x13e4
    prev=[0x13cc], succ=[0x13f8, 0x1411]
    =================================
    0x13ed: v13ed = ADD v13c1, v13bd
    0x13ef: v13ef(0x1f) = CONST 
    0x13f1: v13f1 = AND v13ef(0x1f), v13c1
    0x13f3: v13f3 = ISZERO v13f1
    0x13f4: v13f4(0x1411) = CONST 
    0x13f7: JUMPI v13f4(0x1411), v13f3

    Begin block 0x13f8
    prev=[0x13e4], succ=[0x1411]
    =================================
    0x13fa: v13fa = SUB v13ed, v13f1
    0x13fc: v13fc = MLOAD v13fa
    0x13fd: v13fd(0x1) = CONST 
    0x1400: v1400(0x20) = CONST 
    0x1402: v1402 = SUB v1400(0x20), v13f1
    0x1403: v1403(0x100) = CONST 
    0x1406: v1406 = EXP v1403(0x100), v1402
    0x1407: v1407 = SUB v1406, v13fd(0x1)
    0x1408: v1408 = NOT v1407
    0x1409: v1409 = AND v1408, v13fc
    0x140b: MSTORE v13fa, v1409
    0x140c: v140c(0x20) = CONST 
    0x140e: v140e = ADD v140c(0x20), v13fa
    0xbd26: vbd26(0x1411) = CONST 
    0xbd46: JUMP vbd26(0x1411)

    Begin block 0x1411
    prev=[0x13e4, 0x13f8], succ=[]
    =================================
    0x1411_0x1: v1411_1 = PHI v13ed, v140e
    0x1418: v1418(0x40) = CONST 
    0x141a: v141a = MLOAD v1418(0x40)
    0x141d: v141d = SUB v1411_1, v141a
    0x141f: LOG3 v141a, v141d, v1380(0x9bfafdc2ae8835972d7b64ef3f8f307165ac22ceffde4a742c52da5487f45fd1), v137f, v1375
    0x1421: v1421(0x1) = CONST 
    0x142a: RETURNPRIVATE v11b3arg4, v1421(0x1)

}

function 0x142b(v142barg0, v142barg1, v142barg2) private {
    Begin block 0x142b
    prev=[], succ=[0x26f9e]
    =================================
    0x142c: v142c(0x26f9e) = CONST 
    0x142f: v142f = CALLER 
    0x1432: v1432(0xac8) = CONST 
    0x1435: v1435_0 = CALLPRIVATE v1432(0xac8), v142barg0, v142barg1, v142f, v142c(0x26f9e)

    Begin block 0x26f9e
    prev=[0x142b], succ=[]
    =================================
    0x26fa2: RETURNPRIVATE v142barg2

}

function 0x143b(v143barg0, v143barg1, v143barg2, v143barg3) private {
    Begin block 0x143b
    prev=[], succ=[0x1446]
    =================================
    0x143c: v143c(0x1446) = CONST 
    0x1442: v1442(0xac8) = CONST 
    0x1445: v1445_0 = CALLPRIVATE v1442(0xac8), v143barg0, v143barg1, v143barg2, v143c(0x1446)

    Begin block 0x1446
    prev=[0x143b], succ=[]
    =================================
    0x144b: RETURNPRIVATE v143barg3

}

function 0x144c(v144carg0, v144carg1, v144carg2, v144carg3) private {
    Begin block 0x144c
    prev=[], succ=[0x145a]
    =================================
    0x144d: v144d(0x0) = CONST 
    0x144f: v144f(0x145a) = CONST 
    0x1452: v1452 = CALLER 
    0x1456: v1456(0x11b3) = CONST 
    0x1459: v1459_0 = CALLPRIVATE v1456(0x11b3), v144carg0, v144carg1, v144carg2, v1452, v144f(0x145a)

    Begin block 0x145a
    prev=[0x144c], succ=[]
    =================================
    0x1461: RETURNPRIVATE v144carg3, v1459_0

}

function 0x1650(v1650arg0, v1650arg1) private {
    Begin block 0x1650
    prev=[], succ=[0x166c, 0x1670]
    =================================
    0x1651: v1651(0x9) = CONST 
    0x1653: v1653 = SLOAD v1651(0x9)
    0x1654: v1654(0x0) = CONST 
    0x1659: v1659 = CALLER 
    0x165a: v165a(0x1) = CONST 
    0x165c: v165c(0xa0) = CONST 
    0x165e: v165e(0x2) = CONST 
    0x1660: v1660(0x10000000000000000000000000000000000000000) = EXP v165e(0x2), v165c(0xa0)
    0x1661: v1661(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1660(0x10000000000000000000000000000000000000000), v165a(0x1)
    0x1664: v1664 = AND v1661(0xffffffffffffffffffffffffffffffffffffffff), v1659
    0x1666: v1666 = AND v1653, v1661(0xffffffffffffffffffffffffffffffffffffffff)
    0x1667: v1667 = EQ v1666, v1664
    0x1668: v1668(0x1670) = CONST 
    0x166b: JUMPI v1668(0x1670), v1667

    Begin block 0x166c
    prev=[0x1650], succ=[]
    =================================
    0x166c: v166c(0x0) = CONST 
    0x166f: REVERT v166c(0x0), v166c(0x0)

    Begin block 0x1670
    prev=[0x1650], succ=[0x1681, 0x16be]
    =================================
    0x1671: v1671(0x1) = CONST 
    0x1673: v1673(0xa0) = CONST 
    0x1675: v1675(0x2) = CONST 
    0x1677: v1677(0x10000000000000000000000000000000000000000) = EXP v1675(0x2), v1673(0xa0)
    0x1678: v1678(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1677(0x10000000000000000000000000000000000000000), v1671(0x1)
    0x167a: v167a = AND v1650arg0, v1678(0xffffffffffffffffffffffffffffffffffffffff)
    0x167b: v167b = ISZERO v167a
    0x167c: v167c = ISZERO v167b
    0x167d: v167d(0x16be) = CONST 
    0x1680: JUMPI v167d(0x16be), v167c

    Begin block 0x1681
    prev=[0x1670], succ=[0x16b5, 0x16b9]
    =================================
    0x1681: v1681(0x9) = CONST 
    0x1683: v1683 = SLOAD v1681(0x9)
    0x1684: v1684(0x1) = CONST 
    0x1686: v1686(0xa0) = CONST 
    0x1688: v1688(0x2) = CONST 
    0x168a: v168a(0x10000000000000000000000000000000000000000) = EXP v1688(0x2), v1686(0xa0)
    0x168b: v168b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v168a(0x10000000000000000000000000000000000000000), v1684(0x1)
    0x168e: v168e = AND v168b(0xffffffffffffffffffffffffffffffffffffffff), v1683
    0x1690: v1690 = ADDRESS 
    0x1691: v1691 = AND v1690, v168b(0xffffffffffffffffffffffffffffffffffffffff)
    0x1692: v1692 = BALANCE v1691
    0x1694: v1694 = ISZERO v1692
    0x1695: v1695(0x8fc) = CONST 
    0x1698: v1698 = MUL v1695(0x8fc), v1694
    0x169a: v169a(0x40) = CONST 
    0x169c: v169c = MLOAD v169a(0x40)
    0x169d: v169d(0x0) = CONST 
    0x169f: v169f(0x40) = CONST 
    0x16a1: v16a1 = MLOAD v169f(0x40)
    0x16a4: v16a4 = SUB v169c, v16a1
    0x16a9: v16a9 = CALL v1698, v168e, v1692, v16a1, v16a4, v16a1, v169d(0x0)
    0x16af: v16af = ISZERO v16a9
    0x16b0: v16b0 = ISZERO v16af
    0x16b1: v16b1(0x16b9) = CONST 
    0x16b4: JUMPI v16b1(0x16b9), v16b0

    Begin block 0x16b5
    prev=[0x1681], succ=[]
    =================================
    0x16b5: v16b5(0x0) = CONST 
    0x16b8: REVERT v16b5(0x0), v16b5(0x0)

    Begin block 0x16b9
    prev=[0x1681], succ=[0x26fc2]
    =================================
    0x16ba: v16ba(0x26fc2) = CONST 
    0x16bd: JUMP v16ba(0x26fc2)

    Begin block 0x26fc2
    prev=[0x16b9], succ=[]
    =================================
    0x26fc6: RETURNPRIVATE v1650arg1

    Begin block 0x16be
    prev=[0x1670], succ=[0x1714, 0x1718]
    =================================
    0x16c3: v16c3(0x1) = CONST 
    0x16c5: v16c5(0xa0) = CONST 
    0x16c7: v16c7(0x2) = CONST 
    0x16c9: v16c9(0x10000000000000000000000000000000000000000) = EXP v16c7(0x2), v16c5(0xa0)
    0x16ca: v16ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16c9(0x10000000000000000000000000000000000000000), v16c3(0x1)
    0x16cb: v16cb = AND v16ca(0xffffffffffffffffffffffffffffffffffffffff), v1650arg0
    0x16cc: v16cc(0x70a08231) = CONST 
    0x16d1: v16d1 = ADDRESS 
    0x16d2: v16d2(0x0) = CONST 
    0x16d4: v16d4(0x40) = CONST 
    0x16d6: v16d6 = MLOAD v16d4(0x40)
    0x16d7: v16d7(0x20) = CONST 
    0x16d9: v16d9 = ADD v16d7(0x20), v16d6
    0x16da: MSTORE v16d9, v16d2(0x0)
    0x16db: v16db(0x40) = CONST 
    0x16dd: v16dd = MLOAD v16db(0x40)
    0x16de: v16de(0xe0) = CONST 
    0x16e0: v16e0(0x2) = CONST 
    0x16e2: v16e2(0x100000000000000000000000000000000000000000000000000000000) = EXP v16e0(0x2), v16de(0xe0)
    0x16e3: v16e3(0xffffffff) = CONST 
    0x16e9: v16e9(0x70a08231) = AND v16cc(0x70a08231), v16e3(0xffffffff)
    0x16ea: v16ea(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v16e9(0x70a08231), v16e2(0x100000000000000000000000000000000000000000000000000000000)
    0x16ec: MSTORE v16dd, v16ea(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x16ed: v16ed(0x1) = CONST 
    0x16ef: v16ef(0xa0) = CONST 
    0x16f1: v16f1(0x2) = CONST 
    0x16f3: v16f3(0x10000000000000000000000000000000000000000) = EXP v16f1(0x2), v16ef(0xa0)
    0x16f4: v16f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16f3(0x10000000000000000000000000000000000000000), v16ed(0x1)
    0x16f7: v16f7 = AND v16d1, v16f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x16f8: v16f8(0x4) = CONST 
    0x16fb: v16fb = ADD v16dd, v16f8(0x4)
    0x16fc: MSTORE v16fb, v16f7
    0x16fd: v16fd(0x24) = CONST 
    0x16ff: v16ff = ADD v16fd(0x24), v16dd
    0x1700: v1700(0x20) = CONST 
    0x1702: v1702(0x40) = CONST 
    0x1704: v1704 = MLOAD v1702(0x40)
    0x1707: v1707 = SUB v16ff, v1704
    0x1709: v1709(0x0) = CONST 
    0x170d: v170d = EXTCODESIZE v16cb
    0x170e: v170e = ISZERO v170d
    0x170f: v170f = ISZERO v170e
    0x1710: v1710(0x1718) = CONST 
    0x1713: JUMPI v1710(0x1718), v170f

    Begin block 0x1714
    prev=[0x16be], succ=[]
    =================================
    0x1714: v1714(0x0) = CONST 
    0x1717: REVERT v1714(0x0), v1714(0x0)

    Begin block 0x1718
    prev=[0x16be], succ=[0x1725, 0x1729]
    =================================
    0x1719: v1719(0x2c6) = CONST 
    0x171c: v171c = GAS 
    0x171d: v171d = SUB v171c, v1719(0x2c6)
    0x171e: v171e = CALL v171d, v16cb, v1709(0x0), v1704, v1707, v1704, v1700(0x20)
    0x171f: v171f = ISZERO v171e
    0x1720: v1720 = ISZERO v171f
    0x1721: v1721(0x1729) = CONST 
    0x1724: JUMPI v1721(0x1729), v1720

    Begin block 0x1725
    prev=[0x1718], succ=[]
    =================================
    0x1725: v1725(0x0) = CONST 
    0x1728: REVERT v1725(0x0), v1725(0x0)

    Begin block 0x1729
    prev=[0x1718], succ=[0x1794, 0x1798]
    =================================
    0x172d: v172d(0x40) = CONST 
    0x172f: v172f = MLOAD v172d(0x40)
    0x1731: v1731 = MLOAD v172f
    0x1732: v1732(0x9) = CONST 
    0x1734: v1734 = SLOAD v1732(0x9)
    0x1738: v1738(0x1) = CONST 
    0x173a: v173a(0xa0) = CONST 
    0x173c: v173c(0x2) = CONST 
    0x173e: v173e(0x10000000000000000000000000000000000000000) = EXP v173c(0x2), v173a(0xa0)
    0x173f: v173f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v173e(0x10000000000000000000000000000000000000000), v1738(0x1)
    0x1742: v1742 = AND v1650arg0, v173f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1745: v1745(0xa9059cbb) = CONST 
    0x174b: v174b = AND v1734, v173f(0xffffffffffffffffffffffffffffffffffffffff)
    0x174d: v174d(0x0) = CONST 
    0x174f: v174f(0x40) = CONST 
    0x1751: v1751 = MLOAD v174f(0x40)
    0x1752: v1752(0x20) = CONST 
    0x1754: v1754 = ADD v1752(0x20), v1751
    0x1755: MSTORE v1754, v174d(0x0)
    0x1756: v1756(0x40) = CONST 
    0x1758: v1758 = MLOAD v1756(0x40)
    0x1759: v1759(0xe0) = CONST 
    0x175b: v175b(0x2) = CONST 
    0x175d: v175d(0x100000000000000000000000000000000000000000000000000000000) = EXP v175b(0x2), v1759(0xe0)
    0x175e: v175e(0xffffffff) = CONST 
    0x1764: v1764(0xa9059cbb) = AND v1745(0xa9059cbb), v175e(0xffffffff)
    0x1765: v1765(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v1764(0xa9059cbb), v175d(0x100000000000000000000000000000000000000000000000000000000)
    0x1767: MSTORE v1758, v1765(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x1768: v1768(0x1) = CONST 
    0x176a: v176a(0xa0) = CONST 
    0x176c: v176c(0x2) = CONST 
    0x176e: v176e(0x10000000000000000000000000000000000000000) = EXP v176c(0x2), v176a(0xa0)
    0x176f: v176f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v176e(0x10000000000000000000000000000000000000000), v1768(0x1)
    0x1772: v1772 = AND v174b, v176f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1773: v1773(0x4) = CONST 
    0x1776: v1776 = ADD v1758, v1773(0x4)
    0x1777: MSTORE v1776, v1772
    0x1778: v1778(0x24) = CONST 
    0x177b: v177b = ADD v1758, v1778(0x24)
    0x177c: MSTORE v177b, v1731
    0x177d: v177d(0x44) = CONST 
    0x177f: v177f = ADD v177d(0x44), v1758
    0x1780: v1780(0x20) = CONST 
    0x1782: v1782(0x40) = CONST 
    0x1784: v1784 = MLOAD v1782(0x40)
    0x1787: v1787 = SUB v177f, v1784
    0x1789: v1789(0x0) = CONST 
    0x178d: v178d = EXTCODESIZE v1742
    0x178e: v178e = ISZERO v178d
    0x178f: v178f = ISZERO v178e
    0x1790: v1790(0x1798) = CONST 
    0x1793: JUMPI v1790(0x1798), v178f

    Begin block 0x1794
    prev=[0x1729], succ=[]
    =================================
    0x1794: v1794(0x0) = CONST 
    0x1797: REVERT v1794(0x0), v1794(0x0)

    Begin block 0x1798
    prev=[0x1729], succ=[0x17a5, 0x17a9]
    =================================
    0x1799: v1799(0x2c6) = CONST 
    0x179c: v179c = GAS 
    0x179d: v179d = SUB v179c, v1799(0x2c6)
    0x179e: v179e = CALL v179d, v1742, v1789(0x0), v1784, v1787, v1784, v1780(0x20)
    0x179f: v179f = ISZERO v179e
    0x17a0: v17a0 = ISZERO v179f
    0x17a1: v17a1(0x17a9) = CONST 
    0x17a4: JUMPI v17a1(0x17a9), v17a0

    Begin block 0x17a5
    prev=[0x1798], succ=[]
    =================================
    0x17a5: v17a5(0x0) = CONST 
    0x17a8: REVERT v17a5(0x0), v17a5(0x0)

    Begin block 0x17a9
    prev=[0x1798], succ=[]
    =================================
    0x17ad: v17ad(0x40) = CONST 
    0x17af: v17af = MLOAD v17ad(0x40)
    0x17b1: v17b1 = MLOAD v17af
    0x17b4: v17b4(0x9) = CONST 
    0x17b6: v17b6 = SLOAD v17b4(0x9)
    0x17b7: v17b7(0x1) = CONST 
    0x17b9: v17b9(0xa0) = CONST 
    0x17bb: v17bb(0x2) = CONST 
    0x17bd: v17bd(0x10000000000000000000000000000000000000000) = EXP v17bb(0x2), v17b9(0xa0)
    0x17be: v17be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17bd(0x10000000000000000000000000000000000000000), v17b7(0x1)
    0x17c1: v17c1 = AND v17be(0xffffffffffffffffffffffffffffffffffffffff), v17b6
    0x17c4: v17c4 = AND v1650arg0, v17be(0xffffffffffffffffffffffffffffffffffffffff)
    0x17c5: v17c5(0xf931edb47c50b4b4104c187b5814a9aef5f709e17e2ecf9617e860cacade929c) = CONST 
    0x17e7: v17e7(0x40) = CONST 
    0x17e9: v17e9 = MLOAD v17e7(0x40)
    0x17ec: MSTORE v17e9, v1731
    0x17ed: v17ed(0x20) = CONST 
    0x17ef: v17ef = ADD v17ed(0x20), v17e9
    0x17f0: v17f0(0x40) = CONST 
    0x17f2: v17f2 = MLOAD v17f0(0x40)
    0x17f5: v17f5 = SUB v17ef, v17f2
    0x17f7: LOG3 v17f2, v17f5, v17c5(0xf931edb47c50b4b4104c187b5814a9aef5f709e17e2ecf9617e860cacade929c), v17c4, v17c1
    0x17fb: RETURNPRIVATE v1650arg1

}

function 0x17fc(v17fcarg0, v17fcarg1, v17fcarg2) private {
    Begin block 0x17fc
    prev=[], succ=[0x26fe6]
    =================================
    0x17fd: v17fd(0x26fe6) = CONST 
    0x1801: v1801 = CALLER 
    0x1803: v1803(0xac8) = CONST 
    0x1806: v1806_0 = CALLPRIVATE v1803(0xac8), v17fcarg0, v1801, v17fcarg1, v17fd(0x26fe6)

    Begin block 0x26fe6
    prev=[0x17fc], succ=[]
    =================================
    0x26fea: RETURNPRIVATE v17fcarg2

}

function 0x1807(v1807arg0, v1807arg1, v1807arg2, v1807arg3, v1807arg4) private {
    Begin block 0x1807
    prev=[], succ=[0x1816]
    =================================
    0x1808: v1808(0x0) = CONST 
    0x180a: v180a(0x1816) = CONST 
    0x180d: v180d = CALLER 
    0x1812: v1812(0xd55) = CONST 
    0x1815: v1815_0 = CALLPRIVATE v1812(0xd55), v1807arg0, v1807arg1, v1807arg2, v1807arg3, v180d, v180a(0x1816)

    Begin block 0x1816
    prev=[0x1807], succ=[]
    =================================
    0x181e: RETURNPRIVATE v1807arg4, v1815_0

}

function 0x182e(v182earg0, v182earg1, v182earg2) private {
    Begin block 0x182e
    prev=[], succ=[0x184b, 0x1852]
    =================================
    0x182f: v182f(0x0) = CONST 
    0x1831: v1831 = ADDRESS 
    0x1832: v1832(0x1) = CONST 
    0x1834: v1834(0xa0) = CONST 
    0x1836: v1836(0x2) = CONST 
    0x1838: v1838(0x10000000000000000000000000000000000000000) = EXP v1836(0x2), v1834(0xa0)
    0x1839: v1839(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1838(0x10000000000000000000000000000000000000000), v1832(0x1)
    0x183a: v183a = AND v1839(0xffffffffffffffffffffffffffffffffffffffff), v1831
    0x183c: v183c(0x1) = CONST 
    0x183e: v183e(0xa0) = CONST 
    0x1840: v1840(0x2) = CONST 
    0x1842: v1842(0x10000000000000000000000000000000000000000) = EXP v1840(0x2), v183e(0xa0)
    0x1843: v1843(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1842(0x10000000000000000000000000000000000000000), v183c(0x1)
    0x1844: v1844 = AND v1843(0xffffffffffffffffffffffffffffffffffffffff), v182earg1
    0x1845: v1845 = EQ v1844, v183a
    0x1846: v1846 = ISZERO v1845
    0x1847: v1847(0x1852) = CONST 
    0x184a: JUMPI v1847(0x1852), v1846

    Begin block 0x184b
    prev=[0x182e], succ=[0x2700a]
    =================================
    0x184c: v184c(0x1) = CONST 
    0x184e: v184e(0x2700a) = CONST 
    0x1851: JUMP v184e(0x2700a)

    Begin block 0x2700a
    prev=[0x184b], succ=[]
    =================================
    0x2700f: RETURNPRIVATE v182earg2, v184c(0x1)

    Begin block 0x1852
    prev=[0x182e], succ=[0x1869, 0x1870]
    =================================
    0x1853: v1853(0x4) = CONST 
    0x1855: v1855 = SLOAD v1853(0x4)
    0x1856: v1856(0x1) = CONST 
    0x1858: v1858(0xa0) = CONST 
    0x185a: v185a(0x2) = CONST 
    0x185c: v185c(0x10000000000000000000000000000000000000000) = EXP v185a(0x2), v1858(0xa0)
    0x185d: v185d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v185c(0x10000000000000000000000000000000000000000), v1856(0x1)
    0x1860: v1860 = AND v185d(0xffffffffffffffffffffffffffffffffffffffff), v182earg1
    0x1862: v1862 = AND v1855, v185d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1863: v1863 = EQ v1862, v1860
    0x1864: v1864 = ISZERO v1863
    0x1865: v1865(0x1870) = CONST 
    0x1868: JUMPI v1865(0x1870), v1864

    Begin block 0x1869
    prev=[0x1852], succ=[0x2702f]
    =================================
    0x186a: v186a(0x1) = CONST 
    0x186c: v186c(0x2702f) = CONST 
    0x186f: JUMP v186c(0x2702f)

    Begin block 0x2702f
    prev=[0x1869], succ=[]
    =================================
    0x27034: RETURNPRIVATE v182earg2, v186a(0x1)

    Begin block 0x1870
    prev=[0x1852], succ=[0x1883, 0x188a]
    =================================
    0x1871: v1871(0x3) = CONST 
    0x1873: v1873 = SLOAD v1871(0x3)
    0x1874: v1874(0x1) = CONST 
    0x1876: v1876(0xa0) = CONST 
    0x1878: v1878(0x2) = CONST 
    0x187a: v187a(0x10000000000000000000000000000000000000000) = EXP v1878(0x2), v1876(0xa0)
    0x187b: v187b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v187a(0x10000000000000000000000000000000000000000), v1874(0x1)
    0x187c: v187c = AND v187b(0xffffffffffffffffffffffffffffffffffffffff), v1873
    0x187d: v187d = ISZERO v187c
    0x187e: v187e = ISZERO v187d
    0x187f: v187f(0x188a) = CONST 
    0x1882: JUMPI v187f(0x188a), v187e

    Begin block 0x1883
    prev=[0x1870], succ=[0x27054]
    =================================
    0x1884: v1884(0x0) = CONST 
    0x1886: v1886(0x27054) = CONST 
    0x1889: JUMP v1886(0x27054)

    Begin block 0x27054
    prev=[0x1883], succ=[]
    =================================
    0x27059: RETURNPRIVATE v182earg2, v1884(0x0)

    Begin block 0x188a
    prev=[0x1870], succ=[0x18fb, 0x18ff]
    =================================
    0x188b: v188b(0x3) = CONST 
    0x188d: v188d = SLOAD v188b(0x3)
    0x188e: v188e(0x1) = CONST 
    0x1890: v1890(0xa0) = CONST 
    0x1892: v1892(0x2) = CONST 
    0x1894: v1894(0x10000000000000000000000000000000000000000) = EXP v1892(0x2), v1890(0xa0)
    0x1895: v1895(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1894(0x10000000000000000000000000000000000000000), v188e(0x1)
    0x1896: v1896 = AND v1895(0xffffffffffffffffffffffffffffffffffffffff), v188d
    0x1897: v1897(0xb7009613) = CONST 
    0x189d: v189d = ADDRESS 
    0x189f: v189f(0x0) = CONST 
    0x18a1: v18a1(0x40) = CONST 
    0x18a3: v18a3 = MLOAD v18a1(0x40)
    0x18a4: v18a4(0x20) = CONST 
    0x18a6: v18a6 = ADD v18a4(0x20), v18a3
    0x18a7: MSTORE v18a6, v189f(0x0)
    0x18a8: v18a8(0x40) = CONST 
    0x18aa: v18aa = MLOAD v18a8(0x40)
    0x18ab: v18ab(0xe0) = CONST 
    0x18ad: v18ad(0x2) = CONST 
    0x18af: v18af(0x100000000000000000000000000000000000000000000000000000000) = EXP v18ad(0x2), v18ab(0xe0)
    0x18b0: v18b0(0xffffffff) = CONST 
    0x18b6: v18b6(0xb7009613) = AND v1897(0xb7009613), v18b0(0xffffffff)
    0x18b7: v18b7(0xb700961300000000000000000000000000000000000000000000000000000000) = MUL v18b6(0xb7009613), v18af(0x100000000000000000000000000000000000000000000000000000000)
    0x18b9: MSTORE v18aa, v18b7(0xb700961300000000000000000000000000000000000000000000000000000000)
    0x18ba: v18ba(0x1) = CONST 
    0x18bc: v18bc(0xa0) = CONST 
    0x18be: v18be(0x2) = CONST 
    0x18c0: v18c0(0x10000000000000000000000000000000000000000) = EXP v18be(0x2), v18bc(0xa0)
    0x18c1: v18c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18c0(0x10000000000000000000000000000000000000000), v18ba(0x1)
    0x18c4: v18c4 = AND v18c1(0xffffffffffffffffffffffffffffffffffffffff), v182earg1
    0x18c5: v18c5(0x4) = CONST 
    0x18c8: v18c8 = ADD v18aa, v18c5(0x4)
    0x18c9: MSTORE v18c8, v18c4
    0x18cd: v18cd = AND v18c1(0xffffffffffffffffffffffffffffffffffffffff), v189d
    0x18ce: v18ce(0x24) = CONST 
    0x18d1: v18d1 = ADD v18aa, v18ce(0x24)
    0x18d2: MSTORE v18d1, v18cd
    0x18d3: v18d3(0x1) = CONST 
    0x18d5: v18d5(0xe0) = CONST 
    0x18d7: v18d7(0x2) = CONST 
    0x18d9: v18d9(0x100000000000000000000000000000000000000000000000000000000) = EXP v18d7(0x2), v18d5(0xe0)
    0x18da: v18da(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v18d9(0x100000000000000000000000000000000000000000000000000000000), v18d3(0x1)
    0x18db: v18db(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v18da(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x18de: v18de = AND v182earg0, v18db(0xffffffff00000000000000000000000000000000000000000000000000000000)
    0x18df: v18df(0x44) = CONST 
    0x18e2: v18e2 = ADD v18aa, v18df(0x44)
    0x18e3: MSTORE v18e2, v18de
    0x18e4: v18e4(0x64) = CONST 
    0x18e6: v18e6 = ADD v18e4(0x64), v18aa
    0x18e7: v18e7(0x20) = CONST 
    0x18e9: v18e9(0x40) = CONST 
    0x18eb: v18eb = MLOAD v18e9(0x40)
    0x18ee: v18ee = SUB v18e6, v18eb
    0x18f0: v18f0(0x0) = CONST 
    0x18f4: v18f4 = EXTCODESIZE v1896
    0x18f5: v18f5 = ISZERO v18f4
    0x18f6: v18f6 = ISZERO v18f5
    0x18f7: v18f7(0x18ff) = CONST 
    0x18fa: JUMPI v18f7(0x18ff), v18f6

    Begin block 0x18fb
    prev=[0x188a], succ=[]
    =================================
    0x18fb: v18fb(0x0) = CONST 
    0x18fe: REVERT v18fb(0x0), v18fb(0x0)

    Begin block 0x18ff
    prev=[0x188a], succ=[0x190c, 0x1910]
    =================================
    0x1900: v1900(0x2c6) = CONST 
    0x1903: v1903 = GAS 
    0x1904: v1904 = SUB v1903, v1900(0x2c6)
    0x1905: v1905 = CALL v1904, v1896, v18f0(0x0), v18eb, v18ee, v18eb, v18e7(0x20)
    0x1906: v1906 = ISZERO v1905
    0x1907: v1907 = ISZERO v1906
    0x1908: v1908(0x1910) = CONST 
    0x190b: JUMPI v1908(0x1910), v1907

    Begin block 0x190c
    prev=[0x18ff], succ=[]
    =================================
    0x190c: v190c(0x0) = CONST 
    0x190f: REVERT v190c(0x0), v190c(0x0)

    Begin block 0x1910
    prev=[0x18ff], succ=[0x27079]
    =================================
    0x1914: v1914(0x40) = CONST 
    0x1916: v1916 = MLOAD v1914(0x40)
    0x1918: v1918 = MLOAD v1916
    0x191d: v191d(0x27079) = CONST 
    0x1920: JUMP v191d(0x27079)

    Begin block 0x27079
    prev=[0x1910], succ=[]
    =================================
    0x2707e: RETURNPRIVATE v182earg2, v1918

}

function 0x1921(v1921arg0, v1921arg1, v1921arg2) private {
    Begin block 0x1921
    prev=[], succ=[0x1937, 0x193b]
    =================================
    0x1922: v1922(0x4) = CONST 
    0x1924: v1924 = SLOAD v1922(0x4)
    0x1925: v1925(0x0) = CONST 
    0x1928: v1928(0xa0) = CONST 
    0x192a: v192a(0x2) = CONST 
    0x192c: v192c(0x10000000000000000000000000000000000000000) = EXP v192a(0x2), v1928(0xa0)
    0x192e: v192e = DIV v1924, v192c(0x10000000000000000000000000000000000000000)
    0x192f: v192f(0xff) = CONST 
    0x1931: v1931 = AND v192f(0xff), v192e
    0x1932: v1932 = ISZERO v1931
    0x1933: v1933(0x193b) = CONST 
    0x1936: JUMPI v1933(0x193b), v1932

    Begin block 0x1937
    prev=[0x1921], succ=[]
    =================================
    0x1937: v1937(0x0) = CONST 
    0x193a: REVERT v1937(0x0), v1937(0x0)

    Begin block 0x193b
    prev=[0x1921], succ=[0x1cec]
    =================================
    0x193c: v193c(0x2709e) = CONST 
    0x1941: v1941(0x1cec) = CONST 
    0x1944: JUMP v1941(0x1cec)

    Begin block 0x1cec
    prev=[0x193b], succ=[0x2709e]
    =================================
    0x1ced: v1ced(0x1) = CONST 
    0x1cef: v1cef(0xa0) = CONST 
    0x1cf1: v1cf1(0x2) = CONST 
    0x1cf3: v1cf3(0x10000000000000000000000000000000000000000) = EXP v1cf1(0x2), v1cef(0xa0)
    0x1cf4: v1cf4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1cf3(0x10000000000000000000000000000000000000000), v1ced(0x1)
    0x1cf5: v1cf5 = CALLER 
    0x1cf7: v1cf7 = AND v1cf4(0xffffffffffffffffffffffffffffffffffffffff), v1cf5
    0x1cf8: v1cf8(0x0) = CONST 
    0x1cfc: MSTORE v1cf8(0x0), v1cf7
    0x1cfd: v1cfd(0x2) = CONST 
    0x1cff: v1cff(0x20) = CONST 
    0x1d03: MSTORE v1cff(0x20), v1cfd(0x2)
    0x1d04: v1d04(0x40) = CONST 
    0x1d08: v1d08 = SHA3 v1cf8(0x0), v1d04(0x40)
    0x1d0b: v1d0b = AND v1921arg1, v1cf4(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d0e: MSTORE v1cf8(0x0), v1d0b
    0x1d12: MSTORE v1cff(0x20), v1d08
    0x1d15: v1d15 = SHA3 v1cf8(0x0), v1d04(0x40)
    0x1d18: SSTORE v1d15, v1921arg0
    0x1d1d: v1d1d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x1d41: v1d41 = MLOAD v1d04(0x40)
    0x1d44: MSTORE v1d41, v1921arg0
    0x1d45: v1d45(0x20) = CONST 
    0x1d47: v1d47 = ADD v1d45(0x20), v1d41
    0x1d48: v1d48(0x40) = CONST 
    0x1d4a: v1d4a = MLOAD v1d48(0x40)
    0x1d4d: v1d4d = SUB v1d47, v1d4a
    0x1d4f: LOG3 v1d4a, v1d4d, v1d1d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v1cf7, v1d0b
    0x1d51: v1d51(0x1) = CONST 
    0x1d57: JUMP v193c(0x2709e)

    Begin block 0x2709e
    prev=[0x1cec], succ=[0x2aca9]
    =================================
    0x2ab8a: v2ab8a(0x2aca9) = CONST 
    0x2abaa: JUMP v2ab8a(0x2aca9)

    Begin block 0x2aca9
    prev=[0x2709e], succ=[]
    =================================
    0x2acae: RETURNPRIVATE v1921arg2, v1d51(0x1)

}

function 0x1945(v1945arg0, v1945arg1, v1945arg2, v1945arg3) private {
    Begin block 0x1945
    prev=[], succ=[0x195b, 0x195f]
    =================================
    0x1946: v1946(0x4) = CONST 
    0x1948: v1948 = SLOAD v1946(0x4)
    0x1949: v1949(0x0) = CONST 
    0x194c: v194c(0xa0) = CONST 
    0x194e: v194e(0x2) = CONST 
    0x1950: v1950(0x10000000000000000000000000000000000000000) = EXP v194e(0x2), v194c(0xa0)
    0x1952: v1952 = DIV v1948, v1950(0x10000000000000000000000000000000000000000)
    0x1953: v1953(0xff) = CONST 
    0x1955: v1955 = AND v1953(0xff), v1952
    0x1956: v1956 = ISZERO v1955
    0x1957: v1957(0x195f) = CONST 
    0x195a: JUMPI v1957(0x195f), v1956

    Begin block 0x195b
    prev=[0x1945], succ=[]
    =================================
    0x195b: v195b(0x0) = CONST 
    0x195e: REVERT v195b(0x0), v195b(0x0)

    Begin block 0x195f
    prev=[0x1945], succ=[0x197c, 0x19a8]
    =================================
    0x1960: v1960 = CALLER 
    0x1961: v1961(0x1) = CONST 
    0x1963: v1963(0xa0) = CONST 
    0x1965: v1965(0x2) = CONST 
    0x1967: v1967(0x10000000000000000000000000000000000000000) = EXP v1965(0x2), v1963(0xa0)
    0x1968: v1968(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1967(0x10000000000000000000000000000000000000000), v1961(0x1)
    0x1969: v1969 = AND v1968(0xffffffffffffffffffffffffffffffffffffffff), v1960
    0x196b: v196b(0x1) = CONST 
    0x196d: v196d(0xa0) = CONST 
    0x196f: v196f(0x2) = CONST 
    0x1971: v1971(0x10000000000000000000000000000000000000000) = EXP v196f(0x2), v196d(0xa0)
    0x1972: v1972(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1971(0x10000000000000000000000000000000000000000), v196b(0x1)
    0x1973: v1973 = AND v1972(0xffffffffffffffffffffffffffffffffffffffff), v1945arg2
    0x1974: v1974 = EQ v1973, v1969
    0x1975: v1975 = ISZERO v1974
    0x1977: v1977 = ISZERO v1975
    0x1978: v1978(0x19a8) = CONST 
    0x197b: JUMPI v1978(0x19a8), v1977

    Begin block 0x197c
    prev=[0x195f], succ=[0x19a8]
    =================================
    0x197d: v197d(0x1) = CONST 
    0x197f: v197f(0xa0) = CONST 
    0x1981: v1981(0x2) = CONST 
    0x1983: v1983(0x10000000000000000000000000000000000000000) = EXP v1981(0x2), v197f(0xa0)
    0x1984: v1984(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1983(0x10000000000000000000000000000000000000000), v197d(0x1)
    0x1987: v1987 = AND v1945arg2, v1984(0xffffffffffffffffffffffffffffffffffffffff)
    0x1988: v1988(0x0) = CONST 
    0x198c: MSTORE v1988(0x0), v1987
    0x198d: v198d(0x5) = CONST 
    0x198f: v198f(0x20) = CONST 
    0x1993: MSTORE v198f(0x20), v198d(0x5)
    0x1994: v1994(0x40) = CONST 
    0x1998: v1998 = SHA3 v1988(0x0), v1994(0x40)
    0x1999: v1999 = CALLER 
    0x199c: v199c = AND v1984(0xffffffffffffffffffffffffffffffffffffffff), v1999
    0x199e: MSTORE v1988(0x0), v199c
    0x19a1: MSTORE v198f(0x20), v1998
    0x19a2: v19a2 = SHA3 v1988(0x0), v1994(0x40)
    0x19a3: v19a3 = SLOAD v19a2
    0x19a4: v19a4(0xff) = CONST 
    0x19a6: v19a6 = AND v19a4(0xff), v19a3
    0x19a7: v19a7 = ISZERO v19a6
    0xdb26: vdb26(0x19a8) = CONST 
    0xdb46: JUMP vdb26(0x19a8)

    Begin block 0x19a8
    prev=[0x195f, 0x197c], succ=[0x19ae, 0x1a06]
    =================================
    0x19a8_0x0: v19a8_0 = PHI v1975, v19a7
    0x19a9: v19a9 = ISZERO v19a8_0
    0x19aa: v19aa(0x1a06) = CONST 
    0x19ad: JUMPI v19aa(0x1a06), v19a9

    Begin block 0x19ae
    prev=[0x19a8], succ=[0x19de]
    =================================
    0x19ae: v19ae(0x1) = CONST 
    0x19b0: v19b0(0xa0) = CONST 
    0x19b2: v19b2(0x2) = CONST 
    0x19b4: v19b4(0x10000000000000000000000000000000000000000) = EXP v19b2(0x2), v19b0(0xa0)
    0x19b5: v19b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19b4(0x10000000000000000000000000000000000000000), v19ae(0x1)
    0x19b8: v19b8 = AND v1945arg2, v19b5(0xffffffffffffffffffffffffffffffffffffffff)
    0x19b9: v19b9(0x0) = CONST 
    0x19bd: MSTORE v19b9(0x0), v19b8
    0x19be: v19be(0x2) = CONST 
    0x19c0: v19c0(0x20) = CONST 
    0x19c4: MSTORE v19c0(0x20), v19be(0x2)
    0x19c5: v19c5(0x40) = CONST 
    0x19c9: v19c9 = SHA3 v19b9(0x0), v19c5(0x40)
    0x19ca: v19ca = CALLER 
    0x19cd: v19cd = AND v19b5(0xffffffffffffffffffffffffffffffffffffffff), v19ca
    0x19cf: MSTORE v19b9(0x0), v19cd
    0x19d2: MSTORE v19c0(0x20), v19c9
    0x19d3: v19d3 = SHA3 v19b9(0x0), v19c5(0x40)
    0x19d4: v19d4 = SLOAD v19d3
    0x19d5: v19d5(0x19de) = CONST 
    0x19da: v19da(0x1d58) = CONST 
    0x19dd: v19dd_0 = CALLPRIVATE v19da(0x1d58), v1945arg0, v19d4, v19d5(0x19de)

    Begin block 0x19de
    prev=[0x19ae], succ=[0x1a06]
    =================================
    0x19df: v19df(0x1) = CONST 
    0x19e1: v19e1(0xa0) = CONST 
    0x19e3: v19e3(0x2) = CONST 
    0x19e5: v19e5(0x10000000000000000000000000000000000000000) = EXP v19e3(0x2), v19e1(0xa0)
    0x19e6: v19e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19e5(0x10000000000000000000000000000000000000000), v19df(0x1)
    0x19e9: v19e9 = AND v1945arg2, v19e6(0xffffffffffffffffffffffffffffffffffffffff)
    0x19ea: v19ea(0x0) = CONST 
    0x19ee: MSTORE v19ea(0x0), v19e9
    0x19ef: v19ef(0x2) = CONST 
    0x19f1: v19f1(0x20) = CONST 
    0x19f5: MSTORE v19f1(0x20), v19ef(0x2)
    0x19f6: v19f6(0x40) = CONST 
    0x19fa: v19fa = SHA3 v19ea(0x0), v19f6(0x40)
    0x19fb: v19fb = CALLER 
    0x19fe: v19fe = AND v19e6(0xffffffffffffffffffffffffffffffffffffffff), v19fb
    0x1a00: MSTORE v19ea(0x0), v19fe
    0x1a03: MSTORE v19f1(0x20), v19fa
    0x1a04: v1a04 = SHA3 v19ea(0x0), v19f6(0x40)
    0x1a05: SSTORE v1a04, v19dd_0
    0xe526: ve526(0x1a06) = CONST 
    0xe546: JUMP ve526(0x1a06)

    Begin block 0x1a06
    prev=[0x19a8, 0x19de], succ=[0x1a29]
    =================================
    0x1a07: v1a07(0x1) = CONST 
    0x1a09: v1a09(0xa0) = CONST 
    0x1a0b: v1a0b(0x2) = CONST 
    0x1a0d: v1a0d(0x10000000000000000000000000000000000000000) = EXP v1a0b(0x2), v1a09(0xa0)
    0x1a0e: v1a0e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a0d(0x10000000000000000000000000000000000000000), v1a07(0x1)
    0x1a10: v1a10 = AND v1945arg2, v1a0e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a11: v1a11(0x0) = CONST 
    0x1a15: MSTORE v1a11(0x0), v1a10
    0x1a16: v1a16(0x1) = CONST 
    0x1a18: v1a18(0x20) = CONST 
    0x1a1a: MSTORE v1a18(0x20), v1a16(0x1)
    0x1a1b: v1a1b(0x40) = CONST 
    0x1a1e: v1a1e = SHA3 v1a11(0x0), v1a1b(0x40)
    0x1a1f: v1a1f = SLOAD v1a1e
    0x1a20: v1a20(0x1a29) = CONST 
    0x1a25: v1a25(0x1d58) = CONST 
    0x1a28: v1a28_0 = CALLPRIVATE v1a25(0x1d58), v1945arg0, v1a1f, v1a20(0x1a29)

    Begin block 0x1a29
    prev=[0x1a06], succ=[0x1a58]
    =================================
    0x1a2a: v1a2a(0x1) = CONST 
    0x1a2c: v1a2c(0xa0) = CONST 
    0x1a2e: v1a2e(0x2) = CONST 
    0x1a30: v1a30(0x10000000000000000000000000000000000000000) = EXP v1a2e(0x2), v1a2c(0xa0)
    0x1a31: v1a31(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a30(0x10000000000000000000000000000000000000000), v1a2a(0x1)
    0x1a34: v1a34 = AND v1945arg2, v1a31(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a35: v1a35(0x0) = CONST 
    0x1a39: MSTORE v1a35(0x0), v1a34
    0x1a3a: v1a3a(0x1) = CONST 
    0x1a3c: v1a3c(0x20) = CONST 
    0x1a3e: MSTORE v1a3c(0x20), v1a3a(0x1)
    0x1a3f: v1a3f(0x40) = CONST 
    0x1a43: v1a43 = SHA3 v1a35(0x0), v1a3f(0x40)
    0x1a47: SSTORE v1a43, v1a28_0
    0x1a4a: v1a4a = AND v1945arg1, v1a31(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a4c: MSTORE v1a35(0x0), v1a4a
    0x1a4d: v1a4d = SHA3 v1a35(0x0), v1a3f(0x40)
    0x1a4e: v1a4e = SLOAD v1a4d
    0x1a4f: v1a4f(0x1a58) = CONST 
    0x1a54: v1a54(0x1d68) = CONST 
    0x1a57: v1a57_0 = CALLPRIVATE v1a54(0x1d68), v1945arg0, v1a4e, v1a4f(0x1a58)

    Begin block 0x1a58
    prev=[0x1a29], succ=[]
    =================================
    0x1a59: v1a59(0x1) = CONST 
    0x1a5b: v1a5b(0xa0) = CONST 
    0x1a5d: v1a5d(0x2) = CONST 
    0x1a5f: v1a5f(0x10000000000000000000000000000000000000000) = EXP v1a5d(0x2), v1a5b(0xa0)
    0x1a60: v1a60(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a5f(0x10000000000000000000000000000000000000000), v1a59(0x1)
    0x1a63: v1a63 = AND v1945arg1, v1a60(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a64: v1a64(0x0) = CONST 
    0x1a68: MSTORE v1a64(0x0), v1a63
    0x1a69: v1a69(0x1) = CONST 
    0x1a6b: v1a6b(0x20) = CONST 
    0x1a6d: MSTORE v1a6b(0x20), v1a69(0x1)
    0x1a6e: v1a6e(0x40) = CONST 
    0x1a73: v1a73 = SHA3 v1a64(0x0), v1a6e(0x40)
    0x1a77: SSTORE v1a73, v1a57_0
    0x1a7b: v1a7b = AND v1945arg2, v1a60(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a7d: v1a7d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1aa1: v1aa1 = MLOAD v1a6e(0x40)
    0x1aa4: MSTORE v1aa1, v1945arg0
    0x1aa5: v1aa5(0x20) = CONST 
    0x1aa7: v1aa7 = ADD v1aa5(0x20), v1aa1
    0x1aa8: v1aa8(0x40) = CONST 
    0x1aaa: v1aaa = MLOAD v1aa8(0x40)
    0x1aad: v1aad = SUB v1aa7, v1aaa
    0x1aaf: LOG3 v1aaa, v1aad, v1a7d(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1a7b, v1a63
    0x1ab1: v1ab1(0x1) = CONST 
    0x1ab8: RETURNPRIVATE v1945arg3, v1ab1(0x1)

}

function 0x1d58(v1d58arg0, v1d58arg1, v1d58arg2) private {
    Begin block 0x1d58
    prev=[], succ=[0x1d64, 0x2abca]
    =================================
    0x1d5b: v1d5b = SUB v1d58arg1, v1d58arg0
    0x1d5e: v1d5e = GT v1d5b, v1d58arg1
    0x1d5f: v1d5f = ISZERO v1d5e
    0x1d60: v1d60(0x2abca) = CONST 
    0x1d63: JUMPI v1d60(0x2abca), v1d5f

    Begin block 0x1d64
    prev=[0x1d58], succ=[]
    =================================
    0x1d64: v1d64(0x0) = CONST 
    0x1d67: REVERT v1d64(0x0), v1d64(0x0)

    Begin block 0x2abca
    prev=[0x1d58], succ=[]
    =================================
    0x2abcf: RETURNPRIVATE v1d58arg2, v1d5b

}

function 0x1d68(v1d68arg0, v1d68arg1, v1d68arg2) private {
    Begin block 0x1d68
    prev=[], succ=[0x1d74, 0x2abef]
    =================================
    0x1d6b: v1d6b = ADD v1d68arg1, v1d68arg0
    0x1d6e: v1d6e = LT v1d6b, v1d68arg1
    0x1d6f: v1d6f = ISZERO v1d6e
    0x1d70: v1d70(0x2abef) = CONST 
    0x1d73: JUMPI v1d70(0x2abef), v1d6f

    Begin block 0x1d74
    prev=[0x1d68], succ=[]
    =================================
    0x1d74: v1d74(0x0) = CONST 
    0x1d77: REVERT v1d74(0x0), v1d74(0x0)

    Begin block 0x2abef
    prev=[0x1d68], succ=[]
    =================================
    0x2abf4: RETURNPRIVATE v1d68arg2, v1d6b

}

function trust(address,bool)() public {
    Begin block 0x236
    prev=[], succ=[0x23d, 0x241]
    =================================
    0x237: v237 = CALLVALUE 
    0x238: v238 = ISZERO v237
    0x239: v239(0x241) = CONST 
    0x23c: JUMPI v239(0x241), v238

    Begin block 0x23d
    prev=[0x236], succ=[]
    =================================
    0x23d: v23d(0x0) = CONST 
    0x240: REVERT v23d(0x0), v23d(0x0)

    Begin block 0x241
    prev=[0x236], succ=[0x855]
    =================================
    0x242: v242(0x1f2cd) = CONST 
    0x245: v245(0x1) = CONST 
    0x247: v247(0xa0) = CONST 
    0x249: v249(0x2) = CONST 
    0x24b: v24b(0x10000000000000000000000000000000000000000) = EXP v249(0x2), v247(0xa0)
    0x24c: v24c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v24b(0x10000000000000000000000000000000000000000), v245(0x1)
    0x24d: v24d(0x4) = CONST 
    0x24f: v24f = CALLDATALOAD v24d(0x4)
    0x250: v250 = AND v24f, v24c(0xffffffffffffffffffffffffffffffffffffffff)
    0x251: v251(0x24) = CONST 
    0x253: v253 = CALLDATALOAD v251(0x24)
    0x254: v254 = ISZERO v253
    0x255: v255 = ISZERO v254
    0x256: v256(0x855) = CONST 
    0x259: JUMP v256(0x855)

    Begin block 0x855
    prev=[0x241], succ=[0x868, 0x86c]
    =================================
    0x856: v856(0x4) = CONST 
    0x858: v858 = SLOAD v856(0x4)
    0x859: v859(0xa0) = CONST 
    0x85b: v85b(0x2) = CONST 
    0x85d: v85d(0x10000000000000000000000000000000000000000) = EXP v85b(0x2), v859(0xa0)
    0x85f: v85f = DIV v858, v85d(0x10000000000000000000000000000000000000000)
    0x860: v860(0xff) = CONST 
    0x862: v862 = AND v860(0xff), v85f
    0x863: v863 = ISZERO v862
    0x864: v864(0x86c) = CONST 
    0x867: JUMPI v864(0x86c), v863

    Begin block 0x868
    prev=[0x855], succ=[]
    =================================
    0x868: v868(0x0) = CONST 
    0x86b: REVERT v868(0x0), v868(0x0)

    Begin block 0x86c
    prev=[0x855], succ=[0x1f2cd]
    =================================
    0x86d: v86d = CALLER 
    0x86e: v86e(0x1) = CONST 
    0x870: v870(0xa0) = CONST 
    0x872: v872(0x2) = CONST 
    0x874: v874(0x10000000000000000000000000000000000000000) = EXP v872(0x2), v870(0xa0)
    0x875: v875(0xffffffffffffffffffffffffffffffffffffffff) = SUB v874(0x10000000000000000000000000000000000000000), v86e(0x1)
    0x878: v878 = AND v875(0xffffffffffffffffffffffffffffffffffffffff), v86d
    0x879: v879(0x0) = CONST 
    0x87d: MSTORE v879(0x0), v878
    0x87e: v87e(0x5) = CONST 
    0x880: v880(0x20) = CONST 
    0x884: MSTORE v880(0x20), v87e(0x5)
    0x885: v885(0x40) = CONST 
    0x889: v889 = SHA3 v879(0x0), v885(0x40)
    0x88c: v88c = AND v250, v875(0xffffffffffffffffffffffffffffffffffffffff)
    0x88f: MSTORE v879(0x0), v88c
    0x893: MSTORE v880(0x20), v889
    0x897: v897 = SHA3 v879(0x0), v885(0x40)
    0x899: v899 = SLOAD v897
    0x89a: v89a(0xff) = CONST 
    0x89c: v89c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v89a(0xff)
    0x89d: v89d = AND v89c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v899
    0x89f: v89f = ISZERO v255
    0x8a0: v8a0 = ISZERO v89f
    0x8a1: v8a1 = OR v8a0, v89d
    0x8a3: SSTORE v897, v8a1
    0x8a4: v8a4(0xf184148577730b253ecb4339c543a564af420f3d32ed12a1c62ae83d67d65fe3) = CONST 
    0x8c8: v8c8 = MLOAD v885(0x40)
    0x8ca: v8ca = ISZERO v255
    0x8cb: v8cb = ISZERO v8ca
    0x8cd: MSTORE v8c8, v8cb
    0x8ce: v8ce(0x20) = CONST 
    0x8d0: v8d0 = ADD v8ce(0x20), v8c8
    0x8d1: v8d1(0x40) = CONST 
    0x8d3: v8d3 = MLOAD v8d1(0x40)
    0x8d6: v8d6 = SUB v8d0, v8d3
    0x8d8: LOG3 v8d3, v8d6, v8a4(0xf184148577730b253ecb4339c543a564af420f3d32ed12a1c62ae83d67d65fe3), v878, v88c
    0x8db: JUMP v242(0x1f2cd)

    Begin block 0x1f2cd
    prev=[0x86c], succ=[]
    =================================
    0x1f2ce: STOP 

}

function name()() public {
    Begin block 0x25a
    prev=[], succ=[0x261, 0x265]
    =================================
    0x25b: v25b = CALLVALUE 
    0x25c: v25c = ISZERO v25b
    0x25d: v25d(0x265) = CONST 
    0x260: JUMPI v25d(0x265), v25c

    Begin block 0x261
    prev=[0x25a], succ=[]
    =================================
    0x261: v261(0x0) = CONST 
    0x264: REVERT v261(0x0), v261(0x0)

    Begin block 0x265
    prev=[0x25a], succ=[0x8dc]
    =================================
    0x266: v266(0x1f2ee) = CONST 
    0x269: v269(0x8dc) = CONST 
    0x26c: JUMP v269(0x8dc)

    Begin block 0x8dc
    prev=[0x265], succ=[0x1f2ee]
    =================================
    0x8dd: v8dd(0x8) = CONST 
    0x8df: v8df = SLOAD v8dd(0x8)
    0x8e1: JUMP v266(0x1f2ee)

    Begin block 0x1f2ee
    prev=[0x8dc], succ=[]
    =================================
    0x1f2ef: v1f2ef(0x40) = CONST 
    0x1f2f1: v1f2f1 = MLOAD v1f2ef(0x40)
    0x1f2f4: MSTORE v1f2f1, v8df
    0x1f2f5: v1f2f5(0x20) = CONST 
    0x1f2f7: v1f2f7 = ADD v1f2f5(0x20), v1f2f1
    0x1f2f8: v1f2f8(0x40) = CONST 
    0x1f2fa: v1f2fa = MLOAD v1f2f8(0x40)
    0x1f2fd: v1f2fd = SUB v1f2f7, v1f2fa
    0x1f2ff: RETURN v1f2fa, v1f2fd

}

function stop()() public {
    Begin block 0x27f
    prev=[], succ=[0x286, 0x28a]
    =================================
    0x280: v280 = CALLVALUE 
    0x281: v281 = ISZERO v280
    0x282: v282(0x28a) = CONST 
    0x285: JUMPI v282(0x28a), v281

    Begin block 0x286
    prev=[0x27f], succ=[]
    =================================
    0x286: v286(0x0) = CONST 
    0x289: REVERT v286(0x0), v286(0x0)

    Begin block 0x28a
    prev=[0x27f], succ=[0x8e2]
    =================================
    0x28b: v28b(0x1f31f) = CONST 
    0x28e: v28e(0x8e2) = CONST 
    0x291: JUMP v28e(0x8e2)

    Begin block 0x8e2
    prev=[0x28a], succ=[0x8f8]
    =================================
    0x8e3: v8e3(0x8f8) = CONST 
    0x8e6: v8e6 = CALLER 
    0x8e7: v8e7(0x0) = CONST 
    0x8e9: v8e9 = CALLDATALOAD v8e7(0x0)
    0x8ea: v8ea(0x1) = CONST 
    0x8ec: v8ec(0xe0) = CONST 
    0x8ee: v8ee(0x2) = CONST 
    0x8f0: v8f0(0x100000000000000000000000000000000000000000000000000000000) = EXP v8ee(0x2), v8ec(0xe0)
    0x8f1: v8f1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v8f0(0x100000000000000000000000000000000000000000000000000000000), v8ea(0x1)
    0x8f2: v8f2(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v8f1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x8f3: v8f3 = AND v8f2(0xffffffff00000000000000000000000000000000000000000000000000000000), v8e9
    0x8f4: v8f4(0x182e) = CONST 
    0x8f7: v8f7_0 = CALLPRIVATE v8f4(0x182e), v8f3, v8e6, v8e3(0x8f8)

    Begin block 0x8f8
    prev=[0x8e2], succ=[0x8ff, 0x903]
    =================================
    0x8f9: v8f9 = ISZERO v8f7_0
    0x8fa: v8fa = ISZERO v8f9
    0x8fb: v8fb(0x903) = CONST 
    0x8fe: JUMPI v8fb(0x903), v8fa

    Begin block 0x8ff
    prev=[0x8f8], succ=[]
    =================================
    0x8ff: v8ff(0x0) = CONST 
    0x902: REVERT v8ff(0x0), v8ff(0x0)

    Begin block 0x903
    prev=[0x8f8], succ=[0x1f31f]
    =================================
    0x904: v904(0x4) = CONST 
    0x906: v906 = CALLDATALOAD v904(0x4)
    0x907: v907(0x24) = CONST 
    0x909: v909 = CALLDATALOAD v907(0x24)
    0x90c: v90c = CALLER 
    0x90d: v90d(0x1) = CONST 
    0x90f: v90f(0xa0) = CONST 
    0x911: v911(0x2) = CONST 
    0x913: v913(0x10000000000000000000000000000000000000000) = EXP v911(0x2), v90f(0xa0)
    0x914: v914(0xffffffffffffffffffffffffffffffffffffffff) = SUB v913(0x10000000000000000000000000000000000000000), v90d(0x1)
    0x915: v915 = AND v914(0xffffffffffffffffffffffffffffffffffffffff), v90c
    0x916: v916(0x0) = CONST 
    0x919: v919 = CALLDATALOAD v916(0x0)
    0x91a: v91a(0x1) = CONST 
    0x91c: v91c(0xe0) = CONST 
    0x91e: v91e(0x2) = CONST 
    0x920: v920(0x100000000000000000000000000000000000000000000000000000000) = EXP v91e(0x2), v91c(0xe0)
    0x921: v921(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v920(0x100000000000000000000000000000000000000000000000000000000), v91a(0x1)
    0x922: v922(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v921(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x923: v923 = AND v922(0xffffffff00000000000000000000000000000000000000000000000000000000), v919
    0x925: v925 = CALLVALUE 
    0x927: v927 = CALLDATASIZE 
    0x928: v928(0x40) = CONST 
    0x92a: v92a = MLOAD v928(0x40)
    0x92d: MSTORE v92a, v925
    0x92e: v92e(0x40) = CONST 
    0x930: v930(0x20) = CONST 
    0x933: v933 = ADD v92a, v930(0x20)
    0x936: MSTORE v933, v92e(0x40)
    0x939: v939 = ADD v92a, v92e(0x40)
    0x93c: MSTORE v939, v927
    0x93d: v93d(0x60) = CONST 
    0x940: v940 = ADD v92a, v93d(0x60)
    0x946: CALLDATACOPY v940, v916(0x0), v927
    0x948: v948 = ADD v940, v927
    0x952: v952(0x40) = CONST 
    0x954: v954 = MLOAD v952(0x40)
    0x957: v957 = SUB v948, v954
    0x959: LOG4 v954, v957, v923, v915, v906, v909
    0x95c: v95c(0x4) = CONST 
    0x95f: v95f = SLOAD v95c(0x4)
    0x960: v960(0xff0000000000000000000000000000000000000000) = CONST 
    0x976: v976(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v960(0xff0000000000000000000000000000000000000000)
    0x977: v977 = AND v976(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v95f
    0x978: v978(0xa0) = CONST 
    0x97a: v97a(0x2) = CONST 
    0x97c: v97c(0x10000000000000000000000000000000000000000) = EXP v97a(0x2), v978(0xa0)
    0x97d: v97d = OR v97c(0x10000000000000000000000000000000000000000), v977
    0x97f: SSTORE v95c(0x4), v97d
    0x980: JUMP v28b(0x1f31f)

    Begin block 0x1f31f
    prev=[0x903], succ=[]
    =================================
    0x1f320: STOP 

}

function approve(address,uint256)() public {
    Begin block 0x292
    prev=[], succ=[0x299, 0x29d]
    =================================
    0x293: v293 = CALLVALUE 
    0x294: v294 = ISZERO v293
    0x295: v295(0x29d) = CONST 
    0x298: JUMPI v295(0x29d), v294

    Begin block 0x299
    prev=[0x292], succ=[]
    =================================
    0x299: v299(0x0) = CONST 
    0x29c: REVERT v299(0x0), v299(0x0)

    Begin block 0x29d
    prev=[0x292], succ=[0x1f340]
    =================================
    0x29e: v29e(0x1f340) = CONST 
    0x2a1: v2a1(0x1) = CONST 
    0x2a3: v2a3(0xa0) = CONST 
    0x2a5: v2a5(0x2) = CONST 
    0x2a7: v2a7(0x10000000000000000000000000000000000000000) = EXP v2a5(0x2), v2a3(0xa0)
    0x2a8: v2a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a7(0x10000000000000000000000000000000000000000), v2a1(0x1)
    0x2a9: v2a9(0x4) = CONST 
    0x2ab: v2ab = CALLDATALOAD v2a9(0x4)
    0x2ac: v2ac = AND v2ab, v2a8(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ad: v2ad(0x24) = CONST 
    0x2af: v2af = CALLDATALOAD v2ad(0x24)
    0x2b0: v2b0(0x981) = CONST 
    0x2b3: v2b3_0 = CALLPRIVATE v2b0(0x981), v2af, v2ac, v29e(0x1f340)

    Begin block 0x1f340
    prev=[0x29d], succ=[]
    =================================
    0x1f341: v1f341(0x40) = CONST 
    0x1f343: v1f343 = MLOAD v1f341(0x40)
    0x1f345: v1f345 = ISZERO v2b3_0
    0x1f346: v1f346 = ISZERO v1f345
    0x1f348: MSTORE v1f343, v1f346
    0x1f349: v1f349(0x20) = CONST 
    0x1f34b: v1f34b = ADD v1f349(0x20), v1f343
    0x1f34c: v1f34c(0x40) = CONST 
    0x1f34e: v1f34e = MLOAD v1f34c(0x40)
    0x1f351: v1f351 = SUB v1f34b, v1f34e
    0x1f353: RETURN v1f34e, v1f351

}

function setOwner(address)() public {
    Begin block 0x2c8
    prev=[], succ=[0x2cf, 0x2d3]
    =================================
    0x2c9: v2c9 = CALLVALUE 
    0x2ca: v2ca = ISZERO v2c9
    0x2cb: v2cb(0x2d3) = CONST 
    0x2ce: JUMPI v2cb(0x2d3), v2ca

    Begin block 0x2cf
    prev=[0x2c8], succ=[]
    =================================
    0x2cf: v2cf(0x0) = CONST 
    0x2d2: REVERT v2cf(0x0), v2cf(0x0)

    Begin block 0x2d3
    prev=[0x2c8], succ=[0xa43]
    =================================
    0x2d4: v2d4(0x1f373) = CONST 
    0x2d7: v2d7(0x1) = CONST 
    0x2d9: v2d9(0xa0) = CONST 
    0x2db: v2db(0x2) = CONST 
    0x2dd: v2dd(0x10000000000000000000000000000000000000000) = EXP v2db(0x2), v2d9(0xa0)
    0x2de: v2de(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2dd(0x10000000000000000000000000000000000000000), v2d7(0x1)
    0x2df: v2df(0x4) = CONST 
    0x2e1: v2e1 = CALLDATALOAD v2df(0x4)
    0x2e2: v2e2 = AND v2e1, v2de(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e3: v2e3(0xa43) = CONST 
    0x2e6: JUMP v2e3(0xa43)

    Begin block 0xa43
    prev=[0x2d3], succ=[0xa59]
    =================================
    0xa44: va44(0xa59) = CONST 
    0xa47: va47 = CALLER 
    0xa48: va48(0x0) = CONST 
    0xa4a: va4a = CALLDATALOAD va48(0x0)
    0xa4b: va4b(0x1) = CONST 
    0xa4d: va4d(0xe0) = CONST 
    0xa4f: va4f(0x2) = CONST 
    0xa51: va51(0x100000000000000000000000000000000000000000000000000000000) = EXP va4f(0x2), va4d(0xe0)
    0xa52: va52(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB va51(0x100000000000000000000000000000000000000000000000000000000), va4b(0x1)
    0xa53: va53(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT va52(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0xa54: va54 = AND va53(0xffffffff00000000000000000000000000000000000000000000000000000000), va4a
    0xa55: va55(0x182e) = CONST 
    0xa58: va58_0 = CALLPRIVATE va55(0x182e), va54, va47, va44(0xa59)

    Begin block 0xa59
    prev=[0xa43], succ=[0xa60, 0xa64]
    =================================
    0xa5a: va5a = ISZERO va58_0
    0xa5b: va5b = ISZERO va5a
    0xa5c: va5c(0xa64) = CONST 
    0xa5f: JUMPI va5c(0xa64), va5b

    Begin block 0xa60
    prev=[0xa59], succ=[]
    =================================
    0xa60: va60(0x0) = CONST 
    0xa63: REVERT va60(0x0), va60(0x0)

    Begin block 0xa64
    prev=[0xa59], succ=[0x1f373]
    =================================
    0xa65: va65(0x4) = CONST 
    0xa68: va68 = SLOAD va65(0x4)
    0xa69: va69(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa7e: va7e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT va69(0xffffffffffffffffffffffffffffffffffffffff)
    0xa7f: va7f = AND va7e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), va68
    0xa80: va80(0x1) = CONST 
    0xa82: va82(0xa0) = CONST 
    0xa84: va84(0x2) = CONST 
    0xa86: va86(0x10000000000000000000000000000000000000000) = EXP va84(0x2), va82(0xa0)
    0xa87: va87(0xffffffffffffffffffffffffffffffffffffffff) = SUB va86(0x10000000000000000000000000000000000000000), va80(0x1)
    0xa8a: va8a = AND va87(0xffffffffffffffffffffffffffffffffffffffff), v2e2
    0xa8e: va8e = OR va8a, va7f
    0xa92: SSTORE va65(0x4), va8e
    0xa93: va93 = AND va87(0xffffffffffffffffffffffffffffffffffffffff), va8e
    0xa94: va94(0xce241d7ca1f669fee44b6fc00b8eba2df3bb514eed0f6f668f8f89096e81ed94) = CONST 
    0xab5: vab5(0x40) = CONST 
    0xab7: vab7 = MLOAD vab5(0x40)
    0xab8: vab8(0x40) = CONST 
    0xaba: vaba = MLOAD vab8(0x40)
    0xabd: vabd = SUB vab7, vaba
    0xabf: LOG2 vaba, vabd, va94(0xce241d7ca1f669fee44b6fc00b8eba2df3bb514eed0f6f668f8f89096e81ed94), va93
    0xac1: JUMP v2d4(0x1f373)

    Begin block 0x1f373
    prev=[0xa64], succ=[]
    =================================
    0x1f374: STOP 

}

function totalSupply()() public {
    Begin block 0x2e7
    prev=[], succ=[0x2ee, 0x2f2]
    =================================
    0x2e8: v2e8 = CALLVALUE 
    0x2e9: v2e9 = ISZERO v2e8
    0x2ea: v2ea(0x2f2) = CONST 
    0x2ed: JUMPI v2ea(0x2f2), v2e9

    Begin block 0x2ee
    prev=[0x2e7], succ=[]
    =================================
    0x2ee: v2ee(0x0) = CONST 
    0x2f1: REVERT v2ee(0x0), v2ee(0x0)

    Begin block 0x2f2
    prev=[0x2e7], succ=[0xac2]
    =================================
    0x2f3: v2f3(0x1f394) = CONST 
    0x2f6: v2f6(0xac2) = CONST 
    0x2f9: JUMP v2f6(0xac2)

    Begin block 0xac2
    prev=[0x2f2], succ=[0x1f394]
    =================================
    0xac3: vac3(0x0) = CONST 
    0xac5: vac5 = SLOAD vac3(0x0)
    0xac7: JUMP v2f3(0x1f394)

    Begin block 0x1f394
    prev=[0xac2], succ=[]
    =================================
    0x1f395: v1f395(0x40) = CONST 
    0x1f397: v1f397 = MLOAD v1f395(0x40)
    0x1f39a: MSTORE v1f397, vac5
    0x1f39b: v1f39b(0x20) = CONST 
    0x1f39d: v1f39d = ADD v1f39b(0x20), v1f397
    0x1f39e: v1f39e(0x40) = CONST 
    0x1f3a0: v1f3a0 = MLOAD v1f39e(0x40)
    0x1f3a3: v1f3a3 = SUB v1f39d, v1f3a0
    0x1f3a5: RETURN v1f3a0, v1f3a3

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x2fa
    prev=[], succ=[0x301, 0x305]
    =================================
    0x2fb: v2fb = CALLVALUE 
    0x2fc: v2fc = ISZERO v2fb
    0x2fd: v2fd(0x305) = CONST 
    0x300: JUMPI v2fd(0x305), v2fc

    Begin block 0x301
    prev=[0x2fa], succ=[]
    =================================
    0x301: v301(0x0) = CONST 
    0x304: REVERT v301(0x0), v301(0x0)

    Begin block 0x305
    prev=[0x2fa], succ=[0x1f3c5]
    =================================
    0x306: v306(0x1f3c5) = CONST 
    0x309: v309(0x1) = CONST 
    0x30b: v30b(0xa0) = CONST 
    0x30d: v30d(0x2) = CONST 
    0x30f: v30f(0x10000000000000000000000000000000000000000) = EXP v30d(0x2), v30b(0xa0)
    0x310: v310(0xffffffffffffffffffffffffffffffffffffffff) = SUB v30f(0x10000000000000000000000000000000000000000), v309(0x1)
    0x311: v311(0x4) = CONST 
    0x313: v313 = CALLDATALOAD v311(0x4)
    0x315: v315 = AND v310(0xffffffffffffffffffffffffffffffffffffffff), v313
    0x317: v317(0x24) = CONST 
    0x319: v319 = CALLDATALOAD v317(0x24)
    0x31a: v31a = AND v319, v310(0xffffffffffffffffffffffffffffffffffffffff)
    0x31b: v31b(0x44) = CONST 
    0x31d: v31d = CALLDATALOAD v31b(0x44)
    0x31e: v31e(0xac8) = CONST 
    0x321: v321_0 = CALLPRIVATE v31e(0xac8), v31d, v31a, v315, v306(0x1f3c5)

    Begin block 0x1f3c5
    prev=[0x305], succ=[]
    =================================
    0x1f3c6: v1f3c6(0x40) = CONST 
    0x1f3c8: v1f3c8 = MLOAD v1f3c6(0x40)
    0x1f3ca: v1f3ca = ISZERO v321_0
    0x1f3cb: v1f3cb = ISZERO v1f3ca
    0x1f3cd: MSTORE v1f3c8, v1f3cb
    0x1f3ce: v1f3ce(0x20) = CONST 
    0x1f3d0: v1f3d0 = ADD v1f3ce(0x20), v1f3c8
    0x1f3d1: v1f3d1(0x40) = CONST 
    0x1f3d3: v1f3d3 = MLOAD v1f3d1(0x40)
    0x1f3d6: v1f3d6 = SUB v1f3d0, v1f3d3
    0x1f3d8: RETURN v1f3d3, v1f3d6

}

function decimals()() public {
    Begin block 0x322
    prev=[], succ=[0x329, 0x32d]
    =================================
    0x323: v323 = CALLVALUE 
    0x324: v324 = ISZERO v323
    0x325: v325(0x32d) = CONST 
    0x328: JUMPI v325(0x32d), v324

    Begin block 0x329
    prev=[0x322], succ=[]
    =================================
    0x329: v329(0x0) = CONST 
    0x32c: REVERT v329(0x0), v329(0x0)

    Begin block 0x32d
    prev=[0x322], succ=[0xc73]
    =================================
    0x32e: v32e(0x1f3f8) = CONST 
    0x331: v331(0xc73) = CONST 
    0x334: JUMP v331(0xc73)

    Begin block 0xc73
    prev=[0x32d], succ=[0x1f3f8]
    =================================
    0xc74: vc74(0x7) = CONST 
    0xc76: vc76 = SLOAD vc74(0x7)
    0xc78: JUMP v32e(0x1f3f8)

    Begin block 0x1f3f8
    prev=[0xc73], succ=[]
    =================================
    0x1f3f9: v1f3f9(0x40) = CONST 
    0x1f3fb: v1f3fb = MLOAD v1f3f9(0x40)
    0x1f3fe: MSTORE v1f3fb, vc76
    0x1f3ff: v1f3ff(0x20) = CONST 
    0x1f401: v1f401 = ADD v1f3ff(0x20), v1f3fb
    0x1f402: v1f402(0x40) = CONST 
    0x1f404: v1f404 = MLOAD v1f402(0x40)
    0x1f407: v1f407 = SUB v1f401, v1f404
    0x1f409: RETURN v1f404, v1f407

}

function changeController(address)() public {
    Begin block 0x335
    prev=[], succ=[0x33c, 0x340]
    =================================
    0x336: v336 = CALLVALUE 
    0x337: v337 = ISZERO v336
    0x338: v338(0x340) = CONST 
    0x33b: JUMPI v338(0x340), v337

    Begin block 0x33c
    prev=[0x335], succ=[]
    =================================
    0x33c: v33c(0x0) = CONST 
    0x33f: REVERT v33c(0x0), v33c(0x0)

    Begin block 0x340
    prev=[0x335], succ=[0xc79]
    =================================
    0x341: v341(0x1f429) = CONST 
    0x344: v344(0x1) = CONST 
    0x346: v346(0xa0) = CONST 
    0x348: v348(0x2) = CONST 
    0x34a: v34a(0x10000000000000000000000000000000000000000) = EXP v348(0x2), v346(0xa0)
    0x34b: v34b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34a(0x10000000000000000000000000000000000000000), v344(0x1)
    0x34c: v34c(0x4) = CONST 
    0x34e: v34e = CALLDATALOAD v34c(0x4)
    0x34f: v34f = AND v34e, v34b(0xffffffffffffffffffffffffffffffffffffffff)
    0x350: v350(0xc79) = CONST 
    0x353: JUMP v350(0xc79)

    Begin block 0xc79
    prev=[0x340], succ=[0xc90, 0xc94]
    =================================
    0xc7a: vc7a(0x9) = CONST 
    0xc7c: vc7c = SLOAD vc7a(0x9)
    0xc7d: vc7d = CALLER 
    0xc7e: vc7e(0x1) = CONST 
    0xc80: vc80(0xa0) = CONST 
    0xc82: vc82(0x2) = CONST 
    0xc84: vc84(0x10000000000000000000000000000000000000000) = EXP vc82(0x2), vc80(0xa0)
    0xc85: vc85(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc84(0x10000000000000000000000000000000000000000), vc7e(0x1)
    0xc88: vc88 = AND vc85(0xffffffffffffffffffffffffffffffffffffffff), vc7d
    0xc8a: vc8a = AND vc7c, vc85(0xffffffffffffffffffffffffffffffffffffffff)
    0xc8b: vc8b = EQ vc8a, vc88
    0xc8c: vc8c(0xc94) = CONST 
    0xc8f: JUMPI vc8c(0xc94), vc8b

    Begin block 0xc90
    prev=[0xc79], succ=[]
    =================================
    0xc90: vc90(0x0) = CONST 
    0xc93: REVERT vc90(0x0), vc90(0x0)

    Begin block 0xc94
    prev=[0xc79], succ=[0x1f429]
    =================================
    0xc95: vc95(0x9) = CONST 
    0xc98: vc98 = SLOAD vc95(0x9)
    0xc99: vc99(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcae: vcae(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vc99(0xffffffffffffffffffffffffffffffffffffffff)
    0xcaf: vcaf = AND vcae(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vc98
    0xcb0: vcb0(0x1) = CONST 
    0xcb2: vcb2(0xa0) = CONST 
    0xcb4: vcb4(0x2) = CONST 
    0xcb6: vcb6(0x10000000000000000000000000000000000000000) = EXP vcb4(0x2), vcb2(0xa0)
    0xcb7: vcb7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcb6(0x10000000000000000000000000000000000000000), vcb0(0x1)
    0xcbb: vcbb = AND vcb7(0xffffffffffffffffffffffffffffffffffffffff), v34f
    0xcbf: vcbf = OR vcbb, vcaf
    0xcc1: SSTORE vc95(0x9), vcbf
    0xcc2: JUMP v341(0x1f429)

    Begin block 0x1f429
    prev=[0xc94], succ=[]
    =================================
    0x1f42a: STOP 

}

function mint(address,uint256)() public {
    Begin block 0x354
    prev=[], succ=[0x35b, 0x35f]
    =================================
    0x355: v355 = CALLVALUE 
    0x356: v356 = ISZERO v355
    0x357: v357(0x35f) = CONST 
    0x35a: JUMPI v357(0x35f), v356

    Begin block 0x35b
    prev=[0x354], succ=[]
    =================================
    0x35b: v35b(0x0) = CONST 
    0x35e: REVERT v35b(0x0), v35b(0x0)

    Begin block 0x35f
    prev=[0x354], succ=[0x1f44a]
    =================================
    0x360: v360(0x1f44a) = CONST 
    0x363: v363(0x1) = CONST 
    0x365: v365(0xa0) = CONST 
    0x367: v367(0x2) = CONST 
    0x369: v369(0x10000000000000000000000000000000000000000) = EXP v367(0x2), v365(0xa0)
    0x36a: v36a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v369(0x10000000000000000000000000000000000000000), v363(0x1)
    0x36b: v36b(0x4) = CONST 
    0x36d: v36d = CALLDATALOAD v36b(0x4)
    0x36e: v36e = AND v36d, v36a(0xffffffffffffffffffffffffffffffffffffffff)
    0x36f: v36f(0x24) = CONST 
    0x371: v371 = CALLDATALOAD v36f(0x24)
    0x372: v372(0xcc3) = CONST 
    0x375: CALLPRIVATE v372(0xcc3), v371, v36e, v360(0x1f44a)

    Begin block 0x1f44a
    prev=[0x35f], succ=[]
    =================================
    0x1f44b: STOP 

}

function burn(uint256)() public {
    Begin block 0x376
    prev=[], succ=[0x37d, 0x381]
    =================================
    0x377: v377 = CALLVALUE 
    0x378: v378 = ISZERO v377
    0x379: v379(0x381) = CONST 
    0x37c: JUMPI v379(0x381), v378

    Begin block 0x37d
    prev=[0x376], succ=[]
    =================================
    0x37d: v37d(0x0) = CONST 
    0x380: REVERT v37d(0x0), v37d(0x0)

    Begin block 0x381
    prev=[0x376], succ=[0x1f46b]
    =================================
    0x382: v382(0x1f46b) = CONST 
    0x385: v385(0x4) = CONST 
    0x387: v387 = CALLDATALOAD v385(0x4)
    0x388: v388(0xd48) = CONST 
    0x38b: CALLPRIVATE v388(0xd48), v387, v382(0x1f46b)

    Begin block 0x1f46b
    prev=[0x381], succ=[]
    =================================
    0x1f46c: STOP 

}

function transferFrom(address,address,uint256,bytes,string)() public {
    Begin block 0x38c
    prev=[], succ=[0x393, 0x397]
    =================================
    0x38d: v38d = CALLVALUE 
    0x38e: v38e = ISZERO v38d
    0x38f: v38f(0x397) = CONST 
    0x392: JUMPI v38f(0x397), v38e

    Begin block 0x393
    prev=[0x38c], succ=[]
    =================================
    0x393: v393(0x0) = CONST 
    0x396: REVERT v393(0x0), v393(0x0)

    Begin block 0x397
    prev=[0x38c], succ=[0x1f48c]
    =================================
    0x398: v398(0x1f48c) = CONST 
    0x39b: v39b(0x1) = CONST 
    0x39d: v39d(0xa0) = CONST 
    0x39f: v39f(0x2) = CONST 
    0x3a1: v3a1(0x10000000000000000000000000000000000000000) = EXP v39f(0x2), v39d(0xa0)
    0x3a2: v3a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3a1(0x10000000000000000000000000000000000000000), v39b(0x1)
    0x3a3: v3a3(0x4) = CONST 
    0x3a6: v3a6 = CALLDATALOAD v3a3(0x4)
    0x3a8: v3a8 = AND v3a2(0xffffffffffffffffffffffffffffffffffffffff), v3a6
    0x3aa: v3aa(0x24) = CONST 
    0x3ad: v3ad = CALLDATALOAD v3aa(0x24)
    0x3b0: v3b0 = AND v3a2(0xffffffffffffffffffffffffffffffffffffffff), v3ad
    0x3b2: v3b2(0x44) = CONST 
    0x3b4: v3b4 = CALLDATALOAD v3b2(0x44)
    0x3b6: v3b6(0x84) = CONST 
    0x3b9: v3b9(0x64) = CONST 
    0x3bb: v3bb = CALLDATALOAD v3b9(0x64)
    0x3be: v3be = ADD v3bb, v3aa(0x24)
    0x3c1: v3c1 = ADD v3a3(0x4), v3bb
    0x3c2: v3c2 = CALLDATALOAD v3c1
    0x3c4: v3c4(0x20) = CONST 
    0x3c6: v3c6(0x1f) = CONST 
    0x3c9: v3c9 = ADD v3c2, v3c6(0x1f)
    0x3cc: v3cc = DIV v3c9, v3c4(0x20)
    0x3ce: v3ce = MUL v3c4(0x20), v3cc
    0x3cf: v3cf = ADD v3ce, v3c4(0x20)
    0x3d0: v3d0(0x40) = CONST 
    0x3d2: v3d2 = MLOAD v3d0(0x40)
    0x3d5: v3d5 = ADD v3d2, v3cf
    0x3d6: v3d6(0x40) = CONST 
    0x3d8: MSTORE v3d6(0x40), v3d5
    0x3db: MSTORE v3d2, v3c2
    0x3df: v3df(0x20) = CONST 
    0x3e2: v3e2 = ADD v3d2, v3df(0x20)
    0x3e8: CALLDATACOPY v3e2, v3be, v3c2
    0x3ea: v3ea = ADD v3e2, v3c2
    0x3f5: v3f5 = CALLDATALOAD v3b6(0x84)
    0x3f7: v3f7(0x20) = CONST 
    0x3f9: v3f9(0xa4) = ADD v3f7(0x20), v3b6(0x84)
    0x3fc: v3fc = ADD v3a3(0x4), v3f5
    0x3fe: v3fe = CALLDATALOAD v3fc
    0x400: v400(0x20) = CONST 
    0x402: v402 = ADD v400(0x20), v3fc
    0x406: v406(0x1f) = CONST 
    0x408: v408 = ADD v406(0x1f), v3fe
    0x409: v409(0x20) = CONST 
    0x40d: v40d = DIV v408, v409(0x20)
    0x40e: v40e = MUL v40d, v409(0x20)
    0x40f: v40f(0x20) = CONST 
    0x411: v411 = ADD v40f(0x20), v40e
    0x412: v412(0x40) = CONST 
    0x414: v414 = MLOAD v412(0x40)
    0x417: v417 = ADD v414, v411
    0x418: v418(0x40) = CONST 
    0x41a: MSTORE v418(0x40), v417
    0x41d: MSTORE v414, v3fe
    0x421: v421(0x20) = CONST 
    0x424: v424 = ADD v414, v421(0x20)
    0x42a: CALLDATACOPY v424, v402, v3fe
    0x42f: v42f(0xd55) = CONST 
    0x439: v439_0 = CALLPRIVATE v42f(0xd55), v414, v3d2, v3b4, v3b0, v3a8, v398(0x1f48c)

    Begin block 0x1f48c
    prev=[0x397], succ=[]
    =================================
    0x1f48d: v1f48d(0x40) = CONST 
    0x1f48f: v1f48f = MLOAD v1f48d(0x40)
    0x1f491: v1f491 = ISZERO v439_0
    0x1f492: v1f492 = ISZERO v1f491
    0x1f494: MSTORE v1f48f, v1f492
    0x1f495: v1f495(0x20) = CONST 
    0x1f497: v1f497 = ADD v1f495(0x20), v1f48f
    0x1f498: v1f498(0x40) = CONST 
    0x1f49a: v1f49a = MLOAD v1f498(0x40)
    0x1f49d: v1f49d = SUB v1f497, v1f49a
    0x1f49f: RETURN v1f49a, v1f49d

}

function setName(bytes32)() public {
    Begin block 0x43a
    prev=[], succ=[0x441, 0x445]
    =================================
    0x43b: v43b = CALLVALUE 
    0x43c: v43c = ISZERO v43b
    0x43d: v43d(0x445) = CONST 
    0x440: JUMPI v43d(0x445), v43c

    Begin block 0x441
    prev=[0x43a], succ=[]
    =================================
    0x441: v441(0x0) = CONST 
    0x444: REVERT v441(0x0), v441(0x0)

    Begin block 0x445
    prev=[0x43a], succ=[0x1004]
    =================================
    0x446: v446(0x1f4bf) = CONST 
    0x449: v449(0x4) = CONST 
    0x44b: v44b = CALLDATALOAD v449(0x4)
    0x44c: v44c(0x1004) = CONST 
    0x44f: JUMP v44c(0x1004)

    Begin block 0x1004
    prev=[0x445], succ=[0x101a]
    =================================
    0x1005: v1005(0x101a) = CONST 
    0x1008: v1008 = CALLER 
    0x1009: v1009(0x0) = CONST 
    0x100b: v100b = CALLDATALOAD v1009(0x0)
    0x100c: v100c(0x1) = CONST 
    0x100e: v100e(0xe0) = CONST 
    0x1010: v1010(0x2) = CONST 
    0x1012: v1012(0x100000000000000000000000000000000000000000000000000000000) = EXP v1010(0x2), v100e(0xe0)
    0x1013: v1013(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v1012(0x100000000000000000000000000000000000000000000000000000000), v100c(0x1)
    0x1014: v1014(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v1013(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1015: v1015 = AND v1014(0xffffffff00000000000000000000000000000000000000000000000000000000), v100b
    0x1016: v1016(0x182e) = CONST 
    0x1019: v1019_0 = CALLPRIVATE v1016(0x182e), v1015, v1008, v1005(0x101a)

    Begin block 0x101a
    prev=[0x1004], succ=[0x1021, 0x1025]
    =================================
    0x101b: v101b = ISZERO v1019_0
    0x101c: v101c = ISZERO v101b
    0x101d: v101d(0x1025) = CONST 
    0x1020: JUMPI v101d(0x1025), v101c

    Begin block 0x1021
    prev=[0x101a], succ=[]
    =================================
    0x1021: v1021(0x0) = CONST 
    0x1024: REVERT v1021(0x0), v1021(0x0)

    Begin block 0x1025
    prev=[0x101a], succ=[0x1f4bf]
    =================================
    0x1026: v1026(0x8) = CONST 
    0x1028: SSTORE v1026(0x8), v44b
    0x1029: JUMP v446(0x1f4bf)

    Begin block 0x1f4bf
    prev=[0x1025], succ=[]
    =================================
    0x1f4c0: STOP 

}

function balanceOf(address)() public {
    Begin block 0x450
    prev=[], succ=[0x457, 0x45b]
    =================================
    0x451: v451 = CALLVALUE 
    0x452: v452 = ISZERO v451
    0x453: v453(0x45b) = CONST 
    0x456: JUMPI v453(0x45b), v452

    Begin block 0x457
    prev=[0x450], succ=[]
    =================================
    0x457: v457(0x0) = CONST 
    0x45a: REVERT v457(0x0), v457(0x0)

    Begin block 0x45b
    prev=[0x450], succ=[0x102a]
    =================================
    0x45c: v45c(0x1f4e0) = CONST 
    0x45f: v45f(0x1) = CONST 
    0x461: v461(0xa0) = CONST 
    0x463: v463(0x2) = CONST 
    0x465: v465(0x10000000000000000000000000000000000000000) = EXP v463(0x2), v461(0xa0)
    0x466: v466(0xffffffffffffffffffffffffffffffffffffffff) = SUB v465(0x10000000000000000000000000000000000000000), v45f(0x1)
    0x467: v467(0x4) = CONST 
    0x469: v469 = CALLDATALOAD v467(0x4)
    0x46a: v46a = AND v469, v466(0xffffffffffffffffffffffffffffffffffffffff)
    0x46b: v46b(0x102a) = CONST 
    0x46e: JUMP v46b(0x102a)

    Begin block 0x102a
    prev=[0x45b], succ=[0x1f4e0]
    =================================
    0x102b: v102b(0x1) = CONST 
    0x102d: v102d(0xa0) = CONST 
    0x102f: v102f(0x2) = CONST 
    0x1031: v1031(0x10000000000000000000000000000000000000000) = EXP v102f(0x2), v102d(0xa0)
    0x1032: v1032(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1031(0x10000000000000000000000000000000000000000), v102b(0x1)
    0x1033: v1033 = AND v1032(0xffffffffffffffffffffffffffffffffffffffff), v46a
    0x1034: v1034(0x0) = CONST 
    0x1038: MSTORE v1034(0x0), v1033
    0x1039: v1039(0x1) = CONST 
    0x103b: v103b(0x20) = CONST 
    0x103d: MSTORE v103b(0x20), v1039(0x1)
    0x103e: v103e(0x40) = CONST 
    0x1041: v1041 = SHA3 v1034(0x0), v103e(0x40)
    0x1042: v1042 = SLOAD v1041
    0x1044: JUMP v45c(0x1f4e0)

    Begin block 0x1f4e0
    prev=[0x102a], succ=[]
    =================================
    0x1f4e1: v1f4e1(0x40) = CONST 
    0x1f4e3: v1f4e3 = MLOAD v1f4e1(0x40)
    0x1f4e6: MSTORE v1f4e3, v1042
    0x1f4e7: v1f4e7(0x20) = CONST 
    0x1f4e9: v1f4e9 = ADD v1f4e7(0x20), v1f4e3
    0x1f4ea: v1f4ea(0x40) = CONST 
    0x1f4ec: v1f4ec = MLOAD v1f4ea(0x40)
    0x1f4ef: v1f4ef = SUB v1f4e9, v1f4ec
    0x1f4f1: RETURN v1f4ec, v1f4ef

}

function stopped()() public {
    Begin block 0x46f
    prev=[], succ=[0x476, 0x47a]
    =================================
    0x470: v470 = CALLVALUE 
    0x471: v471 = ISZERO v470
    0x472: v472(0x47a) = CONST 
    0x475: JUMPI v472(0x47a), v471

    Begin block 0x476
    prev=[0x46f], succ=[]
    =================================
    0x476: v476(0x0) = CONST 
    0x479: REVERT v476(0x0), v476(0x0)

    Begin block 0x47a
    prev=[0x46f], succ=[0x1045]
    =================================
    0x47b: v47b(0x1f511) = CONST 
    0x47e: v47e(0x1045) = CONST 
    0x481: JUMP v47e(0x1045)

    Begin block 0x1045
    prev=[0x47a], succ=[0x1f511]
    =================================
    0x1046: v1046(0x4) = CONST 
    0x1048: v1048 = SLOAD v1046(0x4)
    0x1049: v1049(0xa0) = CONST 
    0x104b: v104b(0x2) = CONST 
    0x104d: v104d(0x10000000000000000000000000000000000000000) = EXP v104b(0x2), v1049(0xa0)
    0x104f: v104f = DIV v1048, v104d(0x10000000000000000000000000000000000000000)
    0x1050: v1050(0xff) = CONST 
    0x1052: v1052 = AND v1050(0xff), v104f
    0x1054: JUMP v47b(0x1f511)

    Begin block 0x1f511
    prev=[0x1045], succ=[]
    =================================
    0x1f512: v1f512(0x40) = CONST 
    0x1f514: v1f514 = MLOAD v1f512(0x40)
    0x1f516: v1f516 = ISZERO v1052
    0x1f517: v1f517 = ISZERO v1f516
    0x1f519: MSTORE v1f514, v1f517
    0x1f51a: v1f51a(0x20) = CONST 
    0x1f51c: v1f51c = ADD v1f51a(0x20), v1f514
    0x1f51d: v1f51d(0x40) = CONST 
    0x1f51f: v1f51f = MLOAD v1f51d(0x40)
    0x1f522: v1f522 = SUB v1f51c, v1f51f
    0x1f524: RETURN v1f51f, v1f522

}

function setAuthority(address)() public {
    Begin block 0x482
    prev=[], succ=[0x489, 0x48d]
    =================================
    0x483: v483 = CALLVALUE 
    0x484: v484 = ISZERO v483
    0x485: v485(0x48d) = CONST 
    0x488: JUMPI v485(0x48d), v484

    Begin block 0x489
    prev=[0x482], succ=[]
    =================================
    0x489: v489(0x0) = CONST 
    0x48c: REVERT v489(0x0), v489(0x0)

    Begin block 0x48d
    prev=[0x482], succ=[0x1055]
    =================================
    0x48e: v48e(0x1f544) = CONST 
    0x491: v491(0x1) = CONST 
    0x493: v493(0xa0) = CONST 
    0x495: v495(0x2) = CONST 
    0x497: v497(0x10000000000000000000000000000000000000000) = EXP v495(0x2), v493(0xa0)
    0x498: v498(0xffffffffffffffffffffffffffffffffffffffff) = SUB v497(0x10000000000000000000000000000000000000000), v491(0x1)
    0x499: v499(0x4) = CONST 
    0x49b: v49b = CALLDATALOAD v499(0x4)
    0x49c: v49c = AND v49b, v498(0xffffffffffffffffffffffffffffffffffffffff)
    0x49d: v49d(0x1055) = CONST 
    0x4a0: JUMP v49d(0x1055)

    Begin block 0x1055
    prev=[0x48d], succ=[0x106b]
    =================================
    0x1056: v1056(0x106b) = CONST 
    0x1059: v1059 = CALLER 
    0x105a: v105a(0x0) = CONST 
    0x105c: v105c = CALLDATALOAD v105a(0x0)
    0x105d: v105d(0x1) = CONST 
    0x105f: v105f(0xe0) = CONST 
    0x1061: v1061(0x2) = CONST 
    0x1063: v1063(0x100000000000000000000000000000000000000000000000000000000) = EXP v1061(0x2), v105f(0xe0)
    0x1064: v1064(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v1063(0x100000000000000000000000000000000000000000000000000000000), v105d(0x1)
    0x1065: v1065(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v1064(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1066: v1066 = AND v1065(0xffffffff00000000000000000000000000000000000000000000000000000000), v105c
    0x1067: v1067(0x182e) = CONST 
    0x106a: v106a_0 = CALLPRIVATE v1067(0x182e), v1066, v1059, v1056(0x106b)

    Begin block 0x106b
    prev=[0x1055], succ=[0x1072, 0x1076]
    =================================
    0x106c: v106c = ISZERO v106a_0
    0x106d: v106d = ISZERO v106c
    0x106e: v106e(0x1076) = CONST 
    0x1071: JUMPI v106e(0x1076), v106d

    Begin block 0x1072
    prev=[0x106b], succ=[]
    =================================
    0x1072: v1072(0x0) = CONST 
    0x1075: REVERT v1072(0x0), v1072(0x0)

    Begin block 0x1076
    prev=[0x106b], succ=[0x1f544]
    =================================
    0x1077: v1077(0x3) = CONST 
    0x107a: v107a = SLOAD v1077(0x3)
    0x107b: v107b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1090: v1090(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v107b(0xffffffffffffffffffffffffffffffffffffffff)
    0x1091: v1091 = AND v1090(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v107a
    0x1092: v1092(0x1) = CONST 
    0x1094: v1094(0xa0) = CONST 
    0x1096: v1096(0x2) = CONST 
    0x1098: v1098(0x10000000000000000000000000000000000000000) = EXP v1096(0x2), v1094(0xa0)
    0x1099: v1099(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1098(0x10000000000000000000000000000000000000000), v1092(0x1)
    0x109c: v109c = AND v1099(0xffffffffffffffffffffffffffffffffffffffff), v49c
    0x10a0: v10a0 = OR v109c, v1091
    0x10a4: SSTORE v1077(0x3), v10a0
    0x10a5: v10a5 = AND v1099(0xffffffffffffffffffffffffffffffffffffffff), v10a0
    0x10a6: v10a6(0x1abebea81bfa2637f28358c371278fb15ede7ea8dd28d2e03b112ff6d936ada4) = CONST 
    0x10c7: v10c7(0x40) = CONST 
    0x10c9: v10c9 = MLOAD v10c7(0x40)
    0x10ca: v10ca(0x40) = CONST 
    0x10cc: v10cc = MLOAD v10ca(0x40)
    0x10cf: v10cf = SUB v10c9, v10cc
    0x10d1: LOG2 v10cc, v10cf, v10a6(0x1abebea81bfa2637f28358c371278fb15ede7ea8dd28d2e03b112ff6d936ada4), v10a5
    0x10d3: JUMP v48e(0x1f544)

    Begin block 0x1f544
    prev=[0x1076], succ=[]
    =================================
    0x1f545: STOP 

}

function trusted(address,address)() public {
    Begin block 0x4a1
    prev=[], succ=[0x4a8, 0x4ac]
    =================================
    0x4a2: v4a2 = CALLVALUE 
    0x4a3: v4a3 = ISZERO v4a2
    0x4a4: v4a4(0x4ac) = CONST 
    0x4a7: JUMPI v4a4(0x4ac), v4a3

    Begin block 0x4a8
    prev=[0x4a1], succ=[]
    =================================
    0x4a8: v4a8(0x0) = CONST 
    0x4ab: REVERT v4a8(0x0), v4a8(0x0)

    Begin block 0x4ac
    prev=[0x4a1], succ=[0x10d4]
    =================================
    0x4ad: v4ad(0x1f565) = CONST 
    0x4b0: v4b0(0x1) = CONST 
    0x4b2: v4b2(0xa0) = CONST 
    0x4b4: v4b4(0x2) = CONST 
    0x4b6: v4b6(0x10000000000000000000000000000000000000000) = EXP v4b4(0x2), v4b2(0xa0)
    0x4b7: v4b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b6(0x10000000000000000000000000000000000000000), v4b0(0x1)
    0x4b8: v4b8(0x4) = CONST 
    0x4ba: v4ba = CALLDATALOAD v4b8(0x4)
    0x4bc: v4bc = AND v4b7(0xffffffffffffffffffffffffffffffffffffffff), v4ba
    0x4be: v4be(0x24) = CONST 
    0x4c0: v4c0 = CALLDATALOAD v4be(0x24)
    0x4c1: v4c1 = AND v4c0, v4b7(0xffffffffffffffffffffffffffffffffffffffff)
    0x4c2: v4c2(0x10d4) = CONST 
    0x4c5: JUMP v4c2(0x10d4)

    Begin block 0x10d4
    prev=[0x4ac], succ=[0x1f565]
    =================================
    0x10d5: v10d5(0x1) = CONST 
    0x10d7: v10d7(0xa0) = CONST 
    0x10d9: v10d9(0x2) = CONST 
    0x10db: v10db(0x10000000000000000000000000000000000000000) = EXP v10d9(0x2), v10d7(0xa0)
    0x10dc: v10dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10db(0x10000000000000000000000000000000000000000), v10d5(0x1)
    0x10df: v10df = AND v10dc(0xffffffffffffffffffffffffffffffffffffffff), v4bc
    0x10e0: v10e0(0x0) = CONST 
    0x10e4: MSTORE v10e0(0x0), v10df
    0x10e5: v10e5(0x5) = CONST 
    0x10e7: v10e7(0x20) = CONST 
    0x10eb: MSTORE v10e7(0x20), v10e5(0x5)
    0x10ec: v10ec(0x40) = CONST 
    0x10f0: v10f0 = SHA3 v10e0(0x0), v10ec(0x40)
    0x10f4: v10f4 = AND v10dc(0xffffffffffffffffffffffffffffffffffffffff), v4c1
    0x10f6: MSTORE v10e0(0x0), v10f4
    0x10fa: MSTORE v10e7(0x20), v10f0
    0x10fb: v10fb = SHA3 v10e0(0x0), v10ec(0x40)
    0x10fc: v10fc = SLOAD v10fb
    0x10fd: v10fd(0xff) = CONST 
    0x10ff: v10ff = AND v10fd(0xff), v10fc
    0x1101: JUMP v4ad(0x1f565)

    Begin block 0x1f565
    prev=[0x10d4], succ=[]
    =================================
    0x1f566: v1f566(0x40) = CONST 
    0x1f568: v1f568 = MLOAD v1f566(0x40)
    0x1f56a: v1f56a = ISZERO v10ff
    0x1f56b: v1f56b = ISZERO v1f56a
    0x1f56d: MSTORE v1f568, v1f56b
    0x1f56e: v1f56e(0x20) = CONST 
    0x1f570: v1f570 = ADD v1f56e(0x20), v1f568
    0x1f571: v1f571(0x40) = CONST 
    0x1f573: v1f573 = MLOAD v1f571(0x40)
    0x1f576: v1f576 = SUB v1f570, v1f573
    0x1f578: RETURN v1f573, v1f576

}

function owner()() public {
    Begin block 0x4c6
    prev=[], succ=[0x4cd, 0x4d1]
    =================================
    0x4c7: v4c7 = CALLVALUE 
    0x4c8: v4c8 = ISZERO v4c7
    0x4c9: v4c9(0x4d1) = CONST 
    0x4cc: JUMPI v4c9(0x4d1), v4c8

    Begin block 0x4cd
    prev=[0x4c6], succ=[]
    =================================
    0x4cd: v4cd(0x0) = CONST 
    0x4d0: REVERT v4cd(0x0), v4cd(0x0)

    Begin block 0x4d1
    prev=[0x4c6], succ=[0x1102]
    =================================
    0x4d2: v4d2(0x1f598) = CONST 
    0x4d5: v4d5(0x1102) = CONST 
    0x4d8: JUMP v4d5(0x1102)

    Begin block 0x1102
    prev=[0x4d1], succ=[0x1f598]
    =================================
    0x1103: v1103(0x4) = CONST 
    0x1105: v1105 = SLOAD v1103(0x4)
    0x1106: v1106(0x1) = CONST 
    0x1108: v1108(0xa0) = CONST 
    0x110a: v110a(0x2) = CONST 
    0x110c: v110c(0x10000000000000000000000000000000000000000) = EXP v110a(0x2), v1108(0xa0)
    0x110d: v110d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v110c(0x10000000000000000000000000000000000000000), v1106(0x1)
    0x110e: v110e = AND v110d(0xffffffffffffffffffffffffffffffffffffffff), v1105
    0x1110: JUMP v4d2(0x1f598)

    Begin block 0x1f598
    prev=[0x1102], succ=[]
    =================================
    0x1f599: v1f599(0x40) = CONST 
    0x1f59b: v1f59b = MLOAD v1f599(0x40)
    0x1f59c: v1f59c(0x1) = CONST 
    0x1f59e: v1f59e(0xa0) = CONST 
    0x1f5a0: v1f5a0(0x2) = CONST 
    0x1f5a2: v1f5a2(0x10000000000000000000000000000000000000000) = EXP v1f5a0(0x2), v1f59e(0xa0)
    0x1f5a3: v1f5a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f5a2(0x10000000000000000000000000000000000000000), v1f59c(0x1)
    0x1f5a6: v1f5a6 = AND v110e, v1f5a3(0xffffffffffffffffffffffffffffffffffffffff)
    0x1f5a8: MSTORE v1f59b, v1f5a6
    0x1f5a9: v1f5a9(0x20) = CONST 
    0x1f5ab: v1f5ab = ADD v1f5a9(0x20), v1f59b
    0x1f5ac: v1f5ac(0x40) = CONST 
    0x1f5ae: v1f5ae = MLOAD v1f5ac(0x40)
    0x1f5b1: v1f5b1 = SUB v1f5ab, v1f5ae
    0x1f5b3: RETURN v1f5ae, v1f5b1

}

function symbol()() public {
    Begin block 0x4f5
    prev=[], succ=[0x4fc, 0x500]
    =================================
    0x4f6: v4f6 = CALLVALUE 
    0x4f7: v4f7 = ISZERO v4f6
    0x4f8: v4f8(0x500) = CONST 
    0x4fb: JUMPI v4f8(0x500), v4f7

    Begin block 0x4fc
    prev=[0x4f5], succ=[]
    =================================
    0x4fc: v4fc(0x0) = CONST 
    0x4ff: REVERT v4fc(0x0), v4fc(0x0)

    Begin block 0x500
    prev=[0x4f5], succ=[0x1111]
    =================================
    0x501: v501(0x1f5d3) = CONST 
    0x504: v504(0x1111) = CONST 
    0x507: JUMP v504(0x1111)

    Begin block 0x1111
    prev=[0x500], succ=[0x1f5d3]
    =================================
    0x1112: v1112(0x6) = CONST 
    0x1114: v1114 = SLOAD v1112(0x6)
    0x1116: JUMP v501(0x1f5d3)

    Begin block 0x1f5d3
    prev=[0x1111], succ=[]
    =================================
    0x1f5d4: v1f5d4(0x40) = CONST 
    0x1f5d6: v1f5d6 = MLOAD v1f5d4(0x40)
    0x1f5d9: MSTORE v1f5d6, v1114
    0x1f5da: v1f5da(0x20) = CONST 
    0x1f5dc: v1f5dc = ADD v1f5da(0x20), v1f5d6
    0x1f5dd: v1f5dd(0x40) = CONST 
    0x1f5df: v1f5df = MLOAD v1f5dd(0x40)
    0x1f5e2: v1f5e2 = SUB v1f5dc, v1f5df
    0x1f5e4: RETURN v1f5df, v1f5e2

}

function burn(address,uint256)() public {
    Begin block 0x508
    prev=[], succ=[0x50f, 0x513]
    =================================
    0x509: v509 = CALLVALUE 
    0x50a: v50a = ISZERO v509
    0x50b: v50b(0x513) = CONST 
    0x50e: JUMPI v50b(0x513), v50a

    Begin block 0x50f
    prev=[0x508], succ=[]
    =================================
    0x50f: v50f(0x0) = CONST 
    0x512: REVERT v50f(0x0), v50f(0x0)

    Begin block 0x513
    prev=[0x508], succ=[0x1f604]
    =================================
    0x514: v514(0x1f604) = CONST 
    0x517: v517(0x1) = CONST 
    0x519: v519(0xa0) = CONST 
    0x51b: v51b(0x2) = CONST 
    0x51d: v51d(0x10000000000000000000000000000000000000000) = EXP v51b(0x2), v519(0xa0)
    0x51e: v51e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v51d(0x10000000000000000000000000000000000000000), v517(0x1)
    0x51f: v51f(0x4) = CONST 
    0x521: v521 = CALLDATALOAD v51f(0x4)
    0x522: v522 = AND v521, v51e(0xffffffffffffffffffffffffffffffffffffffff)
    0x523: v523(0x24) = CONST 
    0x525: v525 = CALLDATALOAD v523(0x24)
    0x526: v526(0x1117) = CONST 
    0x529: CALLPRIVATE v526(0x1117), v525, v522, v514(0x1f604)

    Begin block 0x1f604
    prev=[0x513], succ=[]
    =================================
    0x1f605: STOP 

}

function mint(uint256)() public {
    Begin block 0x52a
    prev=[], succ=[0x531, 0x535]
    =================================
    0x52b: v52b = CALLVALUE 
    0x52c: v52c = ISZERO v52b
    0x52d: v52d(0x535) = CONST 
    0x530: JUMPI v52d(0x535), v52c

    Begin block 0x531
    prev=[0x52a], succ=[]
    =================================
    0x531: v531(0x0) = CONST 
    0x534: REVERT v531(0x0), v531(0x0)

    Begin block 0x535
    prev=[0x52a], succ=[0x1f625]
    =================================
    0x536: v536(0x1f625) = CONST 
    0x539: v539(0x4) = CONST 
    0x53b: v53b = CALLDATALOAD v539(0x4)
    0x53c: v53c(0x119c) = CONST 
    0x53f: CALLPRIVATE v53c(0x119c), v53b, v536(0x1f625)

    Begin block 0x1f625
    prev=[0x535], succ=[]
    =================================
    0x1f626: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x540
    prev=[], succ=[0x547, 0x54b]
    =================================
    0x541: v541 = CALLVALUE 
    0x542: v542 = ISZERO v541
    0x543: v543(0x54b) = CONST 
    0x546: JUMPI v543(0x54b), v542

    Begin block 0x547
    prev=[0x540], succ=[]
    =================================
    0x547: v547(0x0) = CONST 
    0x54a: REVERT v547(0x0), v547(0x0)

    Begin block 0x54b
    prev=[0x540], succ=[0x1f646]
    =================================
    0x54c: v54c(0x1f646) = CONST 
    0x54f: v54f(0x1) = CONST 
    0x551: v551(0xa0) = CONST 
    0x553: v553(0x2) = CONST 
    0x555: v555(0x10000000000000000000000000000000000000000) = EXP v553(0x2), v551(0xa0)
    0x556: v556(0xffffffffffffffffffffffffffffffffffffffff) = SUB v555(0x10000000000000000000000000000000000000000), v54f(0x1)
    0x557: v557(0x4) = CONST 
    0x559: v559 = CALLDATALOAD v557(0x4)
    0x55a: v55a = AND v559, v556(0xffffffffffffffffffffffffffffffffffffffff)
    0x55b: v55b(0x24) = CONST 
    0x55d: v55d = CALLDATALOAD v55b(0x24)
    0x55e: v55e(0x11a6) = CONST 
    0x561: v561_0 = CALLPRIVATE v55e(0x11a6), v55d, v55a, v54c(0x1f646)

    Begin block 0x1f646
    prev=[0x54b], succ=[]
    =================================
    0x1f647: v1f647(0x40) = CONST 
    0x1f649: v1f649 = MLOAD v1f647(0x40)
    0x1f64b: v1f64b = ISZERO v561_0
    0x1f64c: v1f64c = ISZERO v1f64b
    0x1f64e: MSTORE v1f649, v1f64c
    0x1f64f: v1f64f(0x20) = CONST 
    0x1f651: v1f651 = ADD v1f64f(0x20), v1f649
    0x1f652: v1f652(0x40) = CONST 
    0x1f654: v1f654 = MLOAD v1f652(0x40)
    0x1f657: v1f657 = SUB v1f651, v1f654
    0x1f659: RETURN v1f654, v1f657

}

function transferFrom(address,address,uint256,bytes)() public {
    Begin block 0x562
    prev=[], succ=[0x569, 0x56d]
    =================================
    0x563: v563 = CALLVALUE 
    0x564: v564 = ISZERO v563
    0x565: v565(0x56d) = CONST 
    0x568: JUMPI v565(0x56d), v564

    Begin block 0x569
    prev=[0x562], succ=[]
    =================================
    0x569: v569(0x0) = CONST 
    0x56c: REVERT v569(0x0), v569(0x0)

    Begin block 0x56d
    prev=[0x562], succ=[0x1f679]
    =================================
    0x56e: v56e(0x1f679) = CONST 
    0x571: v571(0x1) = CONST 
    0x573: v573(0xa0) = CONST 
    0x575: v575(0x2) = CONST 
    0x577: v577(0x10000000000000000000000000000000000000000) = EXP v575(0x2), v573(0xa0)
    0x578: v578(0xffffffffffffffffffffffffffffffffffffffff) = SUB v577(0x10000000000000000000000000000000000000000), v571(0x1)
    0x579: v579(0x4) = CONST 
    0x57c: v57c = CALLDATALOAD v579(0x4)
    0x57e: v57e = AND v578(0xffffffffffffffffffffffffffffffffffffffff), v57c
    0x580: v580(0x24) = CONST 
    0x583: v583 = CALLDATALOAD v580(0x24)
    0x586: v586 = AND v578(0xffffffffffffffffffffffffffffffffffffffff), v583
    0x588: v588(0x44) = CONST 
    0x58a: v58a = CALLDATALOAD v588(0x44)
    0x58c: v58c(0x84) = CONST 
    0x58f: v58f(0x64) = CONST 
    0x591: v591 = CALLDATALOAD v58f(0x64)
    0x594: v594 = ADD v591, v580(0x24)
    0x597: v597 = ADD v579(0x4), v591
    0x598: v598 = CALLDATALOAD v597
    0x59a: v59a(0x20) = CONST 
    0x59c: v59c(0x1f) = CONST 
    0x59f: v59f = ADD v598, v59c(0x1f)
    0x5a2: v5a2 = DIV v59f, v59a(0x20)
    0x5a4: v5a4 = MUL v59a(0x20), v5a2
    0x5a5: v5a5 = ADD v5a4, v59a(0x20)
    0x5a6: v5a6(0x40) = CONST 
    0x5a8: v5a8 = MLOAD v5a6(0x40)
    0x5ab: v5ab = ADD v5a8, v5a5
    0x5ac: v5ac(0x40) = CONST 
    0x5ae: MSTORE v5ac(0x40), v5ab
    0x5b1: MSTORE v5a8, v598
    0x5b5: v5b5(0x20) = CONST 
    0x5b8: v5b8 = ADD v5a8, v5b5(0x20)
    0x5be: CALLDATACOPY v5b8, v594, v598
    0x5c3: v5c3(0x11b3) = CONST 
    0x5cd: v5cd_0 = CALLPRIVATE v5c3(0x11b3), v5a8, v58a, v586, v57e, v56e(0x1f679)

    Begin block 0x1f679
    prev=[0x56d], succ=[]
    =================================
    0x1f67a: v1f67a(0x40) = CONST 
    0x1f67c: v1f67c = MLOAD v1f67a(0x40)
    0x1f67e: v1f67e = ISZERO v5cd_0
    0x1f67f: v1f67f = ISZERO v1f67e
    0x1f681: MSTORE v1f67c, v1f67f
    0x1f682: v1f682(0x20) = CONST 
    0x1f684: v1f684 = ADD v1f682(0x20), v1f67c
    0x1f685: v1f685(0x40) = CONST 
    0x1f687: v1f687 = MLOAD v1f685(0x40)
    0x1f68a: v1f68a = SUB v1f684, v1f687
    0x1f68c: RETURN v1f687, v1f68a

}

function push(address,uint256)() public {
    Begin block 0x5ce
    prev=[], succ=[0x5d5, 0x5d9]
    =================================
    0x5cf: v5cf = CALLVALUE 
    0x5d0: v5d0 = ISZERO v5cf
    0x5d1: v5d1(0x5d9) = CONST 
    0x5d4: JUMPI v5d1(0x5d9), v5d0

    Begin block 0x5d5
    prev=[0x5ce], succ=[]
    =================================
    0x5d5: v5d5(0x0) = CONST 
    0x5d8: REVERT v5d5(0x0), v5d5(0x0)

    Begin block 0x5d9
    prev=[0x5ce], succ=[0x1f6ac]
    =================================
    0x5da: v5da(0x1f6ac) = CONST 
    0x5dd: v5dd(0x1) = CONST 
    0x5df: v5df(0xa0) = CONST 
    0x5e1: v5e1(0x2) = CONST 
    0x5e3: v5e3(0x10000000000000000000000000000000000000000) = EXP v5e1(0x2), v5df(0xa0)
    0x5e4: v5e4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e3(0x10000000000000000000000000000000000000000), v5dd(0x1)
    0x5e5: v5e5(0x4) = CONST 
    0x5e7: v5e7 = CALLDATALOAD v5e5(0x4)
    0x5e8: v5e8 = AND v5e7, v5e4(0xffffffffffffffffffffffffffffffffffffffff)
    0x5e9: v5e9(0x24) = CONST 
    0x5eb: v5eb = CALLDATALOAD v5e9(0x24)
    0x5ec: v5ec(0x142b) = CONST 
    0x5ef: CALLPRIVATE v5ec(0x142b), v5eb, v5e8, v5da(0x1f6ac)

    Begin block 0x1f6ac
    prev=[0x5d9], succ=[]
    =================================
    0x1f6ad: STOP 

}

function move(address,address,uint256)() public {
    Begin block 0x5f0
    prev=[], succ=[0x5f7, 0x5fb]
    =================================
    0x5f1: v5f1 = CALLVALUE 
    0x5f2: v5f2 = ISZERO v5f1
    0x5f3: v5f3(0x5fb) = CONST 
    0x5f6: JUMPI v5f3(0x5fb), v5f2

    Begin block 0x5f7
    prev=[0x5f0], succ=[]
    =================================
    0x5f7: v5f7(0x0) = CONST 
    0x5fa: REVERT v5f7(0x0), v5f7(0x0)

    Begin block 0x5fb
    prev=[0x5f0], succ=[0x1f6cd]
    =================================
    0x5fc: v5fc(0x1f6cd) = CONST 
    0x5ff: v5ff(0x1) = CONST 
    0x601: v601(0xa0) = CONST 
    0x603: v603(0x2) = CONST 
    0x605: v605(0x10000000000000000000000000000000000000000) = EXP v603(0x2), v601(0xa0)
    0x606: v606(0xffffffffffffffffffffffffffffffffffffffff) = SUB v605(0x10000000000000000000000000000000000000000), v5ff(0x1)
    0x607: v607(0x4) = CONST 
    0x609: v609 = CALLDATALOAD v607(0x4)
    0x60b: v60b = AND v606(0xffffffffffffffffffffffffffffffffffffffff), v609
    0x60d: v60d(0x24) = CONST 
    0x60f: v60f = CALLDATALOAD v60d(0x24)
    0x610: v610 = AND v60f, v606(0xffffffffffffffffffffffffffffffffffffffff)
    0x611: v611(0x44) = CONST 
    0x613: v613 = CALLDATALOAD v611(0x44)
    0x614: v614(0x143b) = CONST 
    0x617: CALLPRIVATE v614(0x143b), v613, v610, v60b, v5fc(0x1f6cd)

    Begin block 0x1f6cd
    prev=[0x5fb], succ=[]
    =================================
    0x1f6ce: STOP 

}

function transfer(address,uint256,bytes)() public {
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
    prev=[0x618], succ=[0x1f6ee]
    =================================
    0x624: v624(0x1f6ee) = CONST 
    0x627: v627(0x4) = CONST 
    0x62a: v62a = CALLDATALOAD v627(0x4)
    0x62b: v62b(0x1) = CONST 
    0x62d: v62d(0xa0) = CONST 
    0x62f: v62f(0x2) = CONST 
    0x631: v631(0x10000000000000000000000000000000000000000) = EXP v62f(0x2), v62d(0xa0)
    0x632: v632(0xffffffffffffffffffffffffffffffffffffffff) = SUB v631(0x10000000000000000000000000000000000000000), v62b(0x1)
    0x633: v633 = AND v632(0xffffffffffffffffffffffffffffffffffffffff), v62a
    0x635: v635(0x24) = CONST 
    0x638: v638 = CALLDATALOAD v635(0x24)
    0x63b: v63b(0x64) = CONST 
    0x63e: v63e(0x44) = CONST 
    0x640: v640 = CALLDATALOAD v63e(0x44)
    0x643: v643 = ADD v640, v635(0x24)
    0x646: v646 = ADD v627(0x4), v640
    0x647: v647 = CALLDATALOAD v646
    0x649: v649(0x20) = CONST 
    0x64b: v64b(0x1f) = CONST 
    0x64e: v64e = ADD v647, v64b(0x1f)
    0x651: v651 = DIV v64e, v649(0x20)
    0x653: v653 = MUL v649(0x20), v651
    0x654: v654 = ADD v653, v649(0x20)
    0x655: v655(0x40) = CONST 
    0x657: v657 = MLOAD v655(0x40)
    0x65a: v65a = ADD v657, v654
    0x65b: v65b(0x40) = CONST 
    0x65d: MSTORE v65b(0x40), v65a
    0x660: MSTORE v657, v647
    0x664: v664(0x20) = CONST 
    0x667: v667 = ADD v657, v664(0x20)
    0x66d: CALLDATACOPY v667, v643, v647
    0x672: v672(0x144c) = CONST 
    0x67c: v67c_0 = CALLPRIVATE v672(0x144c), v657, v638, v633, v624(0x1f6ee)

    Begin block 0x1f6ee
    prev=[0x623], succ=[]
    =================================
    0x1f6ef: v1f6ef(0x40) = CONST 
    0x1f6f1: v1f6f1 = MLOAD v1f6ef(0x40)
    0x1f6f3: v1f6f3 = ISZERO v67c_0
    0x1f6f4: v1f6f4 = ISZERO v1f6f3
    0x1f6f6: MSTORE v1f6f1, v1f6f4
    0x1f6f7: v1f6f7(0x20) = CONST 
    0x1f6f9: v1f6f9 = ADD v1f6f7(0x20), v1f6f1
    0x1f6fa: v1f6fa(0x40) = CONST 
    0x1f6fc: v1f6fc = MLOAD v1f6fa(0x40)
    0x1f6ff: v1f6ff = SUB v1f6f9, v1f6fc
    0x1f701: RETURN v1f6fc, v1f6ff

}

function start()() public {
    Begin block 0x67d
    prev=[], succ=[0x684, 0x688]
    =================================
    0x67e: v67e = CALLVALUE 
    0x67f: v67f = ISZERO v67e
    0x680: v680(0x688) = CONST 
    0x683: JUMPI v680(0x688), v67f

    Begin block 0x684
    prev=[0x67d], succ=[]
    =================================
    0x684: v684(0x0) = CONST 
    0x687: REVERT v684(0x0), v684(0x0)

    Begin block 0x688
    prev=[0x67d], succ=[0x1462]
    =================================
    0x689: v689(0x1f721) = CONST 
    0x68c: v68c(0x1462) = CONST 
    0x68f: JUMP v68c(0x1462)

    Begin block 0x1462
    prev=[0x688], succ=[0x1478]
    =================================
    0x1463: v1463(0x1478) = CONST 
    0x1466: v1466 = CALLER 
    0x1467: v1467(0x0) = CONST 
    0x1469: v1469 = CALLDATALOAD v1467(0x0)
    0x146a: v146a(0x1) = CONST 
    0x146c: v146c(0xe0) = CONST 
    0x146e: v146e(0x2) = CONST 
    0x1470: v1470(0x100000000000000000000000000000000000000000000000000000000) = EXP v146e(0x2), v146c(0xe0)
    0x1471: v1471(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v1470(0x100000000000000000000000000000000000000000000000000000000), v146a(0x1)
    0x1472: v1472(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v1471(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1473: v1473 = AND v1472(0xffffffff00000000000000000000000000000000000000000000000000000000), v1469
    0x1474: v1474(0x182e) = CONST 
    0x1477: v1477_0 = CALLPRIVATE v1474(0x182e), v1473, v1466, v1463(0x1478)

    Begin block 0x1478
    prev=[0x1462], succ=[0x147f, 0x1483]
    =================================
    0x1479: v1479 = ISZERO v1477_0
    0x147a: v147a = ISZERO v1479
    0x147b: v147b(0x1483) = CONST 
    0x147e: JUMPI v147b(0x1483), v147a

    Begin block 0x147f
    prev=[0x1478], succ=[]
    =================================
    0x147f: v147f(0x0) = CONST 
    0x1482: REVERT v147f(0x0), v147f(0x0)

    Begin block 0x1483
    prev=[0x1478], succ=[0x1f721]
    =================================
    0x1484: v1484(0x4) = CONST 
    0x1486: v1486 = CALLDATALOAD v1484(0x4)
    0x1487: v1487(0x24) = CONST 
    0x1489: v1489 = CALLDATALOAD v1487(0x24)
    0x148c: v148c = CALLER 
    0x148d: v148d(0x1) = CONST 
    0x148f: v148f(0xa0) = CONST 
    0x1491: v1491(0x2) = CONST 
    0x1493: v1493(0x10000000000000000000000000000000000000000) = EXP v1491(0x2), v148f(0xa0)
    0x1494: v1494(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1493(0x10000000000000000000000000000000000000000), v148d(0x1)
    0x1495: v1495 = AND v1494(0xffffffffffffffffffffffffffffffffffffffff), v148c
    0x1496: v1496(0x0) = CONST 
    0x1499: v1499 = CALLDATALOAD v1496(0x0)
    0x149a: v149a(0x1) = CONST 
    0x149c: v149c(0xe0) = CONST 
    0x149e: v149e(0x2) = CONST 
    0x14a0: v14a0(0x100000000000000000000000000000000000000000000000000000000) = EXP v149e(0x2), v149c(0xe0)
    0x14a1: v14a1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v14a0(0x100000000000000000000000000000000000000000000000000000000), v149a(0x1)
    0x14a2: v14a2(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v14a1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x14a3: v14a3 = AND v14a2(0xffffffff00000000000000000000000000000000000000000000000000000000), v1499
    0x14a5: v14a5 = CALLVALUE 
    0x14a7: v14a7 = CALLDATASIZE 
    0x14a8: v14a8(0x40) = CONST 
    0x14aa: v14aa = MLOAD v14a8(0x40)
    0x14ad: MSTORE v14aa, v14a5
    0x14ae: v14ae(0x40) = CONST 
    0x14b0: v14b0(0x20) = CONST 
    0x14b3: v14b3 = ADD v14aa, v14b0(0x20)
    0x14b6: MSTORE v14b3, v14ae(0x40)
    0x14b9: v14b9 = ADD v14aa, v14ae(0x40)
    0x14bc: MSTORE v14b9, v14a7
    0x14bd: v14bd(0x60) = CONST 
    0x14c0: v14c0 = ADD v14aa, v14bd(0x60)
    0x14c6: CALLDATACOPY v14c0, v1496(0x0), v14a7
    0x14c8: v14c8 = ADD v14c0, v14a7
    0x14d2: v14d2(0x40) = CONST 
    0x14d4: v14d4 = MLOAD v14d2(0x40)
    0x14d7: v14d7 = SUB v14c8, v14d4
    0x14d9: LOG4 v14d4, v14d7, v14a3, v1495, v1486, v1489
    0x14dc: v14dc(0x4) = CONST 
    0x14df: v14df = SLOAD v14dc(0x4)
    0x14e0: v14e0(0xff0000000000000000000000000000000000000000) = CONST 
    0x14f6: v14f6(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v14e0(0xff0000000000000000000000000000000000000000)
    0x14f7: v14f7 = AND v14f6(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v14df
    0x14f9: SSTORE v14dc(0x4), v14f7
    0x14fa: JUMP v689(0x1f721)

    Begin block 0x1f721
    prev=[0x1483], succ=[]
    =================================
    0x1f722: STOP 

}

function authority()() public {
    Begin block 0x690
    prev=[], succ=[0x697, 0x69b]
    =================================
    0x691: v691 = CALLVALUE 
    0x692: v692 = ISZERO v691
    0x693: v693(0x69b) = CONST 
    0x696: JUMPI v693(0x69b), v692

    Begin block 0x697
    prev=[0x690], succ=[]
    =================================
    0x697: v697(0x0) = CONST 
    0x69a: REVERT v697(0x0), v697(0x0)

    Begin block 0x69b
    prev=[0x690], succ=[0x14fb]
    =================================
    0x69c: v69c(0x1f742) = CONST 
    0x69f: v69f(0x14fb) = CONST 
    0x6a2: JUMP v69f(0x14fb)

    Begin block 0x14fb
    prev=[0x69b], succ=[0x1f742]
    =================================
    0x14fc: v14fc(0x3) = CONST 
    0x14fe: v14fe = SLOAD v14fc(0x3)
    0x14ff: v14ff(0x1) = CONST 
    0x1501: v1501(0xa0) = CONST 
    0x1503: v1503(0x2) = CONST 
    0x1505: v1505(0x10000000000000000000000000000000000000000) = EXP v1503(0x2), v1501(0xa0)
    0x1506: v1506(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1505(0x10000000000000000000000000000000000000000), v14ff(0x1)
    0x1507: v1507 = AND v1506(0xffffffffffffffffffffffffffffffffffffffff), v14fe
    0x1509: JUMP v69c(0x1f742)

    Begin block 0x1f742
    prev=[0x14fb], succ=[]
    =================================
    0x1f743: v1f743(0x40) = CONST 
    0x1f745: v1f745 = MLOAD v1f743(0x40)
    0x1f746: v1f746(0x1) = CONST 
    0x1f748: v1f748(0xa0) = CONST 
    0x1f74a: v1f74a(0x2) = CONST 
    0x1f74c: v1f74c(0x10000000000000000000000000000000000000000) = EXP v1f74a(0x2), v1f748(0xa0)
    0x1f74d: v1f74d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f74c(0x10000000000000000000000000000000000000000), v1f746(0x1)
    0x1f750: v1f750 = AND v1507, v1f74d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1f752: MSTORE v1f745, v1f750
    0x1f753: v1f753(0x20) = CONST 
    0x1f755: v1f755 = ADD v1f753(0x20), v1f745
    0x1f756: v1f756(0x40) = CONST 
    0x1f758: v1f758 = MLOAD v1f756(0x40)
    0x1f75b: v1f75b = SUB v1f755, v1f758
    0x1f75d: RETURN v1f758, v1f75b

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x6a3
    prev=[], succ=[0x6aa, 0x6ae]
    =================================
    0x6a4: v6a4 = CALLVALUE 
    0x6a5: v6a5 = ISZERO v6a4
    0x6a6: v6a6(0x6ae) = CONST 
    0x6a9: JUMPI v6a6(0x6ae), v6a5

    Begin block 0x6aa
    prev=[0x6a3], succ=[]
    =================================
    0x6aa: v6aa(0x0) = CONST 
    0x6ad: REVERT v6aa(0x0), v6aa(0x0)

    Begin block 0x6ae
    prev=[0x6a3], succ=[0x150a]
    =================================
    0x6af: v6af(0x1f77d) = CONST 
    0x6b2: v6b2(0x4) = CONST 
    0x6b5: v6b5 = CALLDATALOAD v6b2(0x4)
    0x6b6: v6b6(0x1) = CONST 
    0x6b8: v6b8(0xa0) = CONST 
    0x6ba: v6ba(0x2) = CONST 
    0x6bc: v6bc(0x10000000000000000000000000000000000000000) = EXP v6ba(0x2), v6b8(0xa0)
    0x6bd: v6bd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6bc(0x10000000000000000000000000000000000000000), v6b6(0x1)
    0x6be: v6be = AND v6bd(0xffffffffffffffffffffffffffffffffffffffff), v6b5
    0x6c0: v6c0(0x24) = CONST 
    0x6c3: v6c3 = CALLDATALOAD v6c0(0x24)
    0x6c6: v6c6(0x64) = CONST 
    0x6c9: v6c9(0x44) = CONST 
    0x6cb: v6cb = CALLDATALOAD v6c9(0x44)
    0x6ce: v6ce = ADD v6cb, v6c0(0x24)
    0x6d1: v6d1 = ADD v6b2(0x4), v6cb
    0x6d2: v6d2 = CALLDATALOAD v6d1
    0x6d4: v6d4(0x20) = CONST 
    0x6d6: v6d6(0x1f) = CONST 
    0x6d9: v6d9 = ADD v6d2, v6d6(0x1f)
    0x6dc: v6dc = DIV v6d9, v6d4(0x20)
    0x6de: v6de = MUL v6d4(0x20), v6dc
    0x6df: v6df = ADD v6de, v6d4(0x20)
    0x6e0: v6e0(0x40) = CONST 
    0x6e2: v6e2 = MLOAD v6e0(0x40)
    0x6e5: v6e5 = ADD v6e2, v6df
    0x6e6: v6e6(0x40) = CONST 
    0x6e8: MSTORE v6e6(0x40), v6e5
    0x6eb: MSTORE v6e2, v6d2
    0x6ef: v6ef(0x20) = CONST 
    0x6f2: v6f2 = ADD v6e2, v6ef(0x20)
    0x6f8: CALLDATACOPY v6f2, v6ce, v6d2
    0x6fd: v6fd(0x150a) = CONST 
    0x707: JUMP v6fd(0x150a)

    Begin block 0x150a
    prev=[0x6ae], succ=[0x1516]
    =================================
    0x150b: v150b(0x0) = CONST 
    0x150d: v150d(0x1516) = CONST 
    0x1512: v1512(0x981) = CONST 
    0x1515: v1515_0 = CALLPRIVATE v1512(0x981), v6c3, v6be, v150d(0x1516)

    Begin block 0x1516
    prev=[0x150a], succ=[0x151d, 0x1521]
    =================================
    0x1517: v1517 = ISZERO v1515_0
    0x1518: v1518 = ISZERO v1517
    0x1519: v1519(0x1521) = CONST 
    0x151c: JUMPI v1519(0x1521), v1518

    Begin block 0x151d
    prev=[0x1516], succ=[]
    =================================
    0x151d: v151d(0x0) = CONST 
    0x1520: REVERT v151d(0x0), v151d(0x0)

    Begin block 0x1521
    prev=[0x1516], succ=[0x15a1]
    =================================
    0x1523: v1523(0x1) = CONST 
    0x1525: v1525(0xa0) = CONST 
    0x1527: v1527(0x2) = CONST 
    0x1529: v1529(0x10000000000000000000000000000000000000000) = EXP v1527(0x2), v1525(0xa0)
    0x152a: v152a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1529(0x10000000000000000000000000000000000000000), v1523(0x1)
    0x152b: v152b = AND v152a(0xffffffffffffffffffffffffffffffffffffffff), v6be
    0x152c: v152c(0x8f4ffcb1) = CONST 
    0x1531: v1531 = CALLER 
    0x1533: v1533 = ADDRESS 
    0x1535: v1535(0x40) = CONST 
    0x1537: v1537 = MLOAD v1535(0x40)
    0x1539: v1539(0xffffffff) = CONST 
    0x153e: v153e(0x8f4ffcb1) = AND v1539(0xffffffff), v152c(0x8f4ffcb1)
    0x153f: v153f(0xe0) = CONST 
    0x1541: v1541(0x2) = CONST 
    0x1543: v1543(0x100000000000000000000000000000000000000000000000000000000) = EXP v1541(0x2), v153f(0xe0)
    0x1544: v1544(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = MUL v1543(0x100000000000000000000000000000000000000000000000000000000), v153e(0x8f4ffcb1)
    0x1546: MSTORE v1537, v1544(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0x1547: v1547(0x4) = CONST 
    0x1549: v1549 = ADD v1547(0x4), v1537
    0x154c: v154c(0x1) = CONST 
    0x154e: v154e(0xa0) = CONST 
    0x1550: v1550(0x2) = CONST 
    0x1552: v1552(0x10000000000000000000000000000000000000000) = EXP v1550(0x2), v154e(0xa0)
    0x1553: v1553(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1552(0x10000000000000000000000000000000000000000), v154c(0x1)
    0x1554: v1554 = AND v1553(0xffffffffffffffffffffffffffffffffffffffff), v1531
    0x1555: v1555(0x1) = CONST 
    0x1557: v1557(0xa0) = CONST 
    0x1559: v1559(0x2) = CONST 
    0x155b: v155b(0x10000000000000000000000000000000000000000) = EXP v1559(0x2), v1557(0xa0)
    0x155c: v155c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v155b(0x10000000000000000000000000000000000000000), v1555(0x1)
    0x155d: v155d = AND v155c(0xffffffffffffffffffffffffffffffffffffffff), v1554
    0x155f: MSTORE v1549, v155d
    0x1560: v1560(0x20) = CONST 
    0x1562: v1562 = ADD v1560(0x20), v1549
    0x1565: MSTORE v1562, v6c3
    0x1566: v1566(0x20) = CONST 
    0x1568: v1568 = ADD v1566(0x20), v1562
    0x156a: v156a(0x1) = CONST 
    0x156c: v156c(0xa0) = CONST 
    0x156e: v156e(0x2) = CONST 
    0x1570: v1570(0x10000000000000000000000000000000000000000) = EXP v156e(0x2), v156c(0xa0)
    0x1571: v1571(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1570(0x10000000000000000000000000000000000000000), v156a(0x1)
    0x1572: v1572 = AND v1571(0xffffffffffffffffffffffffffffffffffffffff), v1533
    0x1573: v1573(0x1) = CONST 
    0x1575: v1575(0xa0) = CONST 
    0x1577: v1577(0x2) = CONST 
    0x1579: v1579(0x10000000000000000000000000000000000000000) = EXP v1577(0x2), v1575(0xa0)
    0x157a: v157a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1579(0x10000000000000000000000000000000000000000), v1573(0x1)
    0x157b: v157b = AND v157a(0xffffffffffffffffffffffffffffffffffffffff), v1572
    0x157d: MSTORE v1568, v157b
    0x157e: v157e(0x20) = CONST 
    0x1580: v1580 = ADD v157e(0x20), v1568
    0x1582: v1582(0x20) = CONST 
    0x1584: v1584 = ADD v1582(0x20), v1580
    0x1587: v1587 = SUB v1584, v1549
    0x1589: MSTORE v1580, v1587
    0x158d: v158d = MLOAD v6e2
    0x158f: MSTORE v1584, v158d
    0x1590: v1590(0x20) = CONST 
    0x1592: v1592 = ADD v1590(0x20), v1584
    0x1596: v1596 = MLOAD v6e2
    0x1598: v1598(0x20) = CONST 
    0x159a: v159a = ADD v1598(0x20), v6e2
    0x159f: v159f(0x0) = CONST 
    0xc726: vc726(0x15a1) = CONST 
    0xc746: JUMP vc726(0x15a1)

    Begin block 0x15a1
    prev=[0x1521, 0x15aa], succ=[0x15aa, 0x15b9]
    =================================
    0x15a1_0x0: v15a1_0 = PHI v159f(0x0), v15b4
    0x15a4: v15a4 = LT v15a1_0, v1596
    0x15a5: v15a5 = ISZERO v15a4
    0x15a6: v15a6(0x15b9) = CONST 
    0x15a9: JUMPI v15a6(0x15b9), v15a5

    Begin block 0x15aa
    prev=[0x15a1], succ=[0x15a1]
    =================================
    0x15aa_0x0: v15aa_0 = PHI v159f(0x0), v15b4
    0x15ac: v15ac = ADD v159a, v15aa_0
    0x15ad: v15ad = MLOAD v15ac
    0x15b0: v15b0 = ADD v15aa_0, v1592
    0x15b1: MSTORE v15b0, v15ad
    0x15b2: v15b2(0x20) = CONST 
    0x15b4: v15b4 = ADD v15b2(0x20), v15aa_0
    0x15b5: v15b5(0x15a1) = CONST 
    0x15b8: JUMP v15b5(0x15a1)

    Begin block 0x15b9
    prev=[0x15a1], succ=[0x15cd, 0x15e6]
    =================================
    0x15c2: v15c2 = ADD v1596, v1592
    0x15c4: v15c4(0x1f) = CONST 
    0x15c6: v15c6 = AND v15c4(0x1f), v1596
    0x15c8: v15c8 = ISZERO v15c6
    0x15c9: v15c9(0x15e6) = CONST 
    0x15cc: JUMPI v15c9(0x15e6), v15c8

    Begin block 0x15cd
    prev=[0x15b9], succ=[0x15e6]
    =================================
    0x15cf: v15cf = SUB v15c2, v15c6
    0x15d1: v15d1 = MLOAD v15cf
    0x15d2: v15d2(0x1) = CONST 
    0x15d5: v15d5(0x20) = CONST 
    0x15d7: v15d7 = SUB v15d5(0x20), v15c6
    0x15d8: v15d8(0x100) = CONST 
    0x15db: v15db = EXP v15d8(0x100), v15d7
    0x15dc: v15dc = SUB v15db, v15d2(0x1)
    0x15dd: v15dd = NOT v15dc
    0x15de: v15de = AND v15dd, v15d1
    0x15e0: MSTORE v15cf, v15de
    0x15e1: v15e1(0x20) = CONST 
    0x15e3: v15e3 = ADD v15e1(0x20), v15cf
    0xd126: vd126(0x15e6) = CONST 
    0xd146: JUMP vd126(0x15e6)

    Begin block 0x15e6
    prev=[0x15b9, 0x15cd], succ=[0x1603, 0x1607]
    =================================
    0x15e6_0x1: v15e6_1 = PHI v15c2, v15e3
    0x15ef: v15ef(0x0) = CONST 
    0x15f1: v15f1(0x40) = CONST 
    0x15f3: v15f3 = MLOAD v15f1(0x40)
    0x15f6: v15f6 = SUB v15e6_1, v15f3
    0x15f8: v15f8(0x0) = CONST 
    0x15fc: v15fc = EXTCODESIZE v152b
    0x15fd: v15fd = ISZERO v15fc
    0x15fe: v15fe = ISZERO v15fd
    0x15ff: v15ff(0x1607) = CONST 
    0x1602: JUMPI v15ff(0x1607), v15fe

    Begin block 0x1603
    prev=[0x15e6], succ=[]
    =================================
    0x1603: v1603(0x0) = CONST 
    0x1606: REVERT v1603(0x0), v1603(0x0)

    Begin block 0x1607
    prev=[0x15e6], succ=[0x1614, 0x1618]
    =================================
    0x1608: v1608(0x2c6) = CONST 
    0x160b: v160b = GAS 
    0x160c: v160c = SUB v160b, v1608(0x2c6)
    0x160d: v160d = CALL v160c, v152b, v15f8(0x0), v15f3, v15f6, v15f3, v15ef(0x0)
    0x160e: v160e = ISZERO v160d
    0x160f: v160f = ISZERO v160e
    0x1610: v1610(0x1618) = CONST 
    0x1613: JUMPI v1610(0x1618), v160f

    Begin block 0x1614
    prev=[0x1607], succ=[]
    =================================
    0x1614: v1614(0x0) = CONST 
    0x1617: REVERT v1614(0x0), v1614(0x0)

    Begin block 0x1618
    prev=[0x1607], succ=[0x1f77d]
    =================================
    0x161a: v161a(0x1) = CONST 
    0x1624: JUMP v6af(0x1f77d)

    Begin block 0x1f77d
    prev=[0x1618], succ=[]
    =================================
    0x1f77e: v1f77e(0x40) = CONST 
    0x1f780: v1f780 = MLOAD v1f77e(0x40)
    0x1f782: v1f782 = ISZERO v161a(0x1)
    0x1f783: v1f783 = ISZERO v1f782
    0x1f785: MSTORE v1f780, v1f783
    0x1f786: v1f786(0x20) = CONST 
    0x1f788: v1f788 = ADD v1f786(0x20), v1f780
    0x1f789: v1f789(0x40) = CONST 
    0x1f78b: v1f78b = MLOAD v1f789(0x40)
    0x1f78e: v1f78e = SUB v1f788, v1f78b
    0x1f790: RETURN v1f78b, v1f78e

}

function allowance(address,address)() public {
    Begin block 0x708
    prev=[], succ=[0x70f, 0x713]
    =================================
    0x709: v709 = CALLVALUE 
    0x70a: v70a = ISZERO v709
    0x70b: v70b(0x713) = CONST 
    0x70e: JUMPI v70b(0x713), v70a

    Begin block 0x70f
    prev=[0x708], succ=[]
    =================================
    0x70f: v70f(0x0) = CONST 
    0x712: REVERT v70f(0x0), v70f(0x0)

    Begin block 0x713
    prev=[0x708], succ=[0x1625]
    =================================
    0x714: v714(0x1f7b0) = CONST 
    0x717: v717(0x1) = CONST 
    0x719: v719(0xa0) = CONST 
    0x71b: v71b(0x2) = CONST 
    0x71d: v71d(0x10000000000000000000000000000000000000000) = EXP v71b(0x2), v719(0xa0)
    0x71e: v71e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v71d(0x10000000000000000000000000000000000000000), v717(0x1)
    0x71f: v71f(0x4) = CONST 
    0x721: v721 = CALLDATALOAD v71f(0x4)
    0x723: v723 = AND v71e(0xffffffffffffffffffffffffffffffffffffffff), v721
    0x725: v725(0x24) = CONST 
    0x727: v727 = CALLDATALOAD v725(0x24)
    0x728: v728 = AND v727, v71e(0xffffffffffffffffffffffffffffffffffffffff)
    0x729: v729(0x1625) = CONST 
    0x72c: JUMP v729(0x1625)

    Begin block 0x1625
    prev=[0x713], succ=[0x1f7b0]
    =================================
    0x1626: v1626(0x1) = CONST 
    0x1628: v1628(0xa0) = CONST 
    0x162a: v162a(0x2) = CONST 
    0x162c: v162c(0x10000000000000000000000000000000000000000) = EXP v162a(0x2), v1628(0xa0)
    0x162d: v162d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v162c(0x10000000000000000000000000000000000000000), v1626(0x1)
    0x1630: v1630 = AND v162d(0xffffffffffffffffffffffffffffffffffffffff), v723
    0x1631: v1631(0x0) = CONST 
    0x1635: MSTORE v1631(0x0), v1630
    0x1636: v1636(0x2) = CONST 
    0x1638: v1638(0x20) = CONST 
    0x163c: MSTORE v1638(0x20), v1636(0x2)
    0x163d: v163d(0x40) = CONST 
    0x1641: v1641 = SHA3 v1631(0x0), v163d(0x40)
    0x1645: v1645 = AND v162d(0xffffffffffffffffffffffffffffffffffffffff), v728
    0x1647: MSTORE v1631(0x0), v1645
    0x164b: MSTORE v1638(0x20), v1641
    0x164c: v164c = SHA3 v1631(0x0), v163d(0x40)
    0x164d: v164d = SLOAD v164c
    0x164f: JUMP v714(0x1f7b0)

    Begin block 0x1f7b0
    prev=[0x1625], succ=[]
    =================================
    0x1f7b1: v1f7b1(0x40) = CONST 
    0x1f7b3: v1f7b3 = MLOAD v1f7b1(0x40)
    0x1f7b6: MSTORE v1f7b3, v164d
    0x1f7b7: v1f7b7(0x20) = CONST 
    0x1f7b9: v1f7b9 = ADD v1f7b7(0x20), v1f7b3
    0x1f7ba: v1f7ba(0x40) = CONST 
    0x1f7bc: v1f7bc = MLOAD v1f7ba(0x40)
    0x1f7bf: v1f7bf = SUB v1f7b9, v1f7bc
    0x1f7c1: RETURN v1f7bc, v1f7bf

}

function claimTokens(address)() public {
    Begin block 0x72d
    prev=[], succ=[0x734, 0x738]
    =================================
    0x72e: v72e = CALLVALUE 
    0x72f: v72f = ISZERO v72e
    0x730: v730(0x738) = CONST 
    0x733: JUMPI v730(0x738), v72f

    Begin block 0x734
    prev=[0x72d], succ=[]
    =================================
    0x734: v734(0x0) = CONST 
    0x737: REVERT v734(0x0), v734(0x0)

    Begin block 0x738
    prev=[0x72d], succ=[0x1f7e1]
    =================================
    0x739: v739(0x1f7e1) = CONST 
    0x73c: v73c(0x1) = CONST 
    0x73e: v73e(0xa0) = CONST 
    0x740: v740(0x2) = CONST 
    0x742: v742(0x10000000000000000000000000000000000000000) = EXP v740(0x2), v73e(0xa0)
    0x743: v743(0xffffffffffffffffffffffffffffffffffffffff) = SUB v742(0x10000000000000000000000000000000000000000), v73c(0x1)
    0x744: v744(0x4) = CONST 
    0x746: v746 = CALLDATALOAD v744(0x4)
    0x747: v747 = AND v746, v743(0xffffffffffffffffffffffffffffffffffffffff)
    0x748: v748(0x1650) = CONST 
    0x74b: CALLPRIVATE v748(0x1650), v747, v739(0x1f7e1)

    Begin block 0x1f7e1
    prev=[0x738], succ=[]
    =================================
    0x1f7e2: STOP 

}

function pull(address,uint256)() public {
    Begin block 0x74c
    prev=[], succ=[0x753, 0x757]
    =================================
    0x74d: v74d = CALLVALUE 
    0x74e: v74e = ISZERO v74d
    0x74f: v74f(0x757) = CONST 
    0x752: JUMPI v74f(0x757), v74e

    Begin block 0x753
    prev=[0x74c], succ=[]
    =================================
    0x753: v753(0x0) = CONST 
    0x756: REVERT v753(0x0), v753(0x0)

    Begin block 0x757
    prev=[0x74c], succ=[0x1f802]
    =================================
    0x758: v758(0x1f802) = CONST 
    0x75b: v75b(0x1) = CONST 
    0x75d: v75d(0xa0) = CONST 
    0x75f: v75f(0x2) = CONST 
    0x761: v761(0x10000000000000000000000000000000000000000) = EXP v75f(0x2), v75d(0xa0)
    0x762: v762(0xffffffffffffffffffffffffffffffffffffffff) = SUB v761(0x10000000000000000000000000000000000000000), v75b(0x1)
    0x763: v763(0x4) = CONST 
    0x765: v765 = CALLDATALOAD v763(0x4)
    0x766: v766 = AND v765, v762(0xffffffffffffffffffffffffffffffffffffffff)
    0x767: v767(0x24) = CONST 
    0x769: v769 = CALLDATALOAD v767(0x24)
    0x76a: v76a(0x17fc) = CONST 
    0x76d: CALLPRIVATE v76a(0x17fc), v769, v766, v758(0x1f802)

    Begin block 0x1f802
    prev=[0x757], succ=[]
    =================================
    0x1f803: STOP 

}

function transfer(address,uint256,bytes,string)() public {
    Begin block 0x76e
    prev=[], succ=[0x775, 0x779]
    =================================
    0x76f: v76f = CALLVALUE 
    0x770: v770 = ISZERO v76f
    0x771: v771(0x779) = CONST 
    0x774: JUMPI v771(0x779), v770

    Begin block 0x775
    prev=[0x76e], succ=[]
    =================================
    0x775: v775(0x0) = CONST 
    0x778: REVERT v775(0x0), v775(0x0)

    Begin block 0x779
    prev=[0x76e], succ=[0x1f823]
    =================================
    0x77a: v77a(0x1f823) = CONST 
    0x77d: v77d(0x4) = CONST 
    0x780: v780 = CALLDATALOAD v77d(0x4)
    0x781: v781(0x1) = CONST 
    0x783: v783(0xa0) = CONST 
    0x785: v785(0x2) = CONST 
    0x787: v787(0x10000000000000000000000000000000000000000) = EXP v785(0x2), v783(0xa0)
    0x788: v788(0xffffffffffffffffffffffffffffffffffffffff) = SUB v787(0x10000000000000000000000000000000000000000), v781(0x1)
    0x789: v789 = AND v788(0xffffffffffffffffffffffffffffffffffffffff), v780
    0x78b: v78b(0x24) = CONST 
    0x78e: v78e = CALLDATALOAD v78b(0x24)
    0x791: v791(0x64) = CONST 
    0x794: v794(0x44) = CONST 
    0x796: v796 = CALLDATALOAD v794(0x44)
    0x799: v799 = ADD v796, v78b(0x24)
    0x79c: v79c = ADD v77d(0x4), v796
    0x79d: v79d = CALLDATALOAD v79c
    0x79f: v79f(0x20) = CONST 
    0x7a1: v7a1(0x1f) = CONST 
    0x7a4: v7a4 = ADD v79d, v7a1(0x1f)
    0x7a7: v7a7 = DIV v7a4, v79f(0x20)
    0x7a9: v7a9 = MUL v79f(0x20), v7a7
    0x7aa: v7aa = ADD v7a9, v79f(0x20)
    0x7ab: v7ab(0x40) = CONST 
    0x7ad: v7ad = MLOAD v7ab(0x40)
    0x7b0: v7b0 = ADD v7ad, v7aa
    0x7b1: v7b1(0x40) = CONST 
    0x7b3: MSTORE v7b1(0x40), v7b0
    0x7b6: MSTORE v7ad, v79d
    0x7ba: v7ba(0x20) = CONST 
    0x7bd: v7bd = ADD v7ad, v7ba(0x20)
    0x7c3: CALLDATACOPY v7bd, v799, v79d
    0x7c5: v7c5 = ADD v7bd, v79d
    0x7d0: v7d0 = CALLDATALOAD v791(0x64)
    0x7d2: v7d2(0x20) = CONST 
    0x7d4: v7d4(0x84) = ADD v7d2(0x20), v791(0x64)
    0x7d7: v7d7 = ADD v77d(0x4), v7d0
    0x7d9: v7d9 = CALLDATALOAD v7d7
    0x7db: v7db(0x20) = CONST 
    0x7dd: v7dd = ADD v7db(0x20), v7d7
    0x7e1: v7e1(0x1f) = CONST 
    0x7e3: v7e3 = ADD v7e1(0x1f), v7d9
    0x7e4: v7e4(0x20) = CONST 
    0x7e8: v7e8 = DIV v7e3, v7e4(0x20)
    0x7e9: v7e9 = MUL v7e8, v7e4(0x20)
    0x7ea: v7ea(0x20) = CONST 
    0x7ec: v7ec = ADD v7ea(0x20), v7e9
    0x7ed: v7ed(0x40) = CONST 
    0x7ef: v7ef = MLOAD v7ed(0x40)
    0x7f2: v7f2 = ADD v7ef, v7ec
    0x7f3: v7f3(0x40) = CONST 
    0x7f5: MSTORE v7f3(0x40), v7f2
    0x7f8: MSTORE v7ef, v7d9
    0x7fc: v7fc(0x20) = CONST 
    0x7ff: v7ff = ADD v7ef, v7fc(0x20)
    0x805: CALLDATACOPY v7ff, v7dd, v7d9
    0x80a: v80a(0x1807) = CONST 
    0x814: v814_0 = CALLPRIVATE v80a(0x1807), v7ef, v7ad, v78e, v789, v77a(0x1f823)

    Begin block 0x1f823
    prev=[0x779], succ=[]
    =================================
    0x1f824: v1f824(0x40) = CONST 
    0x1f826: v1f826 = MLOAD v1f824(0x40)
    0x1f828: v1f828 = ISZERO v814_0
    0x1f829: v1f829 = ISZERO v1f828
    0x1f82b: MSTORE v1f826, v1f829
    0x1f82c: v1f82c(0x20) = CONST 
    0x1f82e: v1f82e = ADD v1f82c(0x20), v1f826
    0x1f82f: v1f82f(0x40) = CONST 
    0x1f831: v1f831 = MLOAD v1f82f(0x40)
    0x1f834: v1f834 = SUB v1f82e, v1f831
    0x1f836: RETURN v1f831, v1f834

}

function controller()() public {
    Begin block 0x815
    prev=[], succ=[0x81c, 0x820]
    =================================
    0x816: v816 = CALLVALUE 
    0x817: v817 = ISZERO v816
    0x818: v818(0x820) = CONST 
    0x81b: JUMPI v818(0x820), v817

    Begin block 0x81c
    prev=[0x815], succ=[]
    =================================
    0x81c: v81c(0x0) = CONST 
    0x81f: REVERT v81c(0x0), v81c(0x0)

    Begin block 0x820
    prev=[0x815], succ=[0x181f]
    =================================
    0x821: v821(0x1f856) = CONST 
    0x824: v824(0x181f) = CONST 
    0x827: JUMP v824(0x181f)

    Begin block 0x181f
    prev=[0x820], succ=[0x1f856]
    =================================
    0x1820: v1820(0x9) = CONST 
    0x1822: v1822 = SLOAD v1820(0x9)
    0x1823: v1823(0x1) = CONST 
    0x1825: v1825(0xa0) = CONST 
    0x1827: v1827(0x2) = CONST 
    0x1829: v1829(0x10000000000000000000000000000000000000000) = EXP v1827(0x2), v1825(0xa0)
    0x182a: v182a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1829(0x10000000000000000000000000000000000000000), v1823(0x1)
    0x182b: v182b = AND v182a(0xffffffffffffffffffffffffffffffffffffffff), v1822
    0x182d: JUMP v821(0x1f856)

    Begin block 0x1f856
    prev=[0x181f], succ=[]
    =================================
    0x1f857: v1f857(0x40) = CONST 
    0x1f859: v1f859 = MLOAD v1f857(0x40)
    0x1f85a: v1f85a(0x1) = CONST 
    0x1f85c: v1f85c(0xa0) = CONST 
    0x1f85e: v1f85e(0x2) = CONST 
    0x1f860: v1f860(0x10000000000000000000000000000000000000000) = EXP v1f85e(0x2), v1f85c(0xa0)
    0x1f861: v1f861(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f860(0x10000000000000000000000000000000000000000), v1f85a(0x1)
    0x1f864: v1f864 = AND v182b, v1f861(0xffffffffffffffffffffffffffffffffffffffff)
    0x1f866: MSTORE v1f859, v1f864
    0x1f867: v1f867(0x20) = CONST 
    0x1f869: v1f869 = ADD v1f867(0x20), v1f859
    0x1f86a: v1f86a(0x40) = CONST 
    0x1f86c: v1f86c = MLOAD v1f86a(0x40)
    0x1f86f: v1f86f = SUB v1f869, v1f86c
    0x1f871: RETURN v1f86c, v1f86f

}

function 0x828(v828arg0, v828arg1) private {
    Begin block 0x828
    prev=[], succ=[0x83c, 0x844]
    =================================
    0x829: v829(0x0) = CONST 
    0x82c: v82c(0x1) = CONST 
    0x82e: v82e(0xa0) = CONST 
    0x830: v830(0x2) = CONST 
    0x832: v832(0x10000000000000000000000000000000000000000) = EXP v830(0x2), v82e(0xa0)
    0x833: v833(0xffffffffffffffffffffffffffffffffffffffff) = SUB v832(0x10000000000000000000000000000000000000000), v82c(0x1)
    0x835: v835 = AND v828arg0, v833(0xffffffffffffffffffffffffffffffffffffffff)
    0x836: v836 = ISZERO v835
    0x837: v837 = ISZERO v836
    0x838: v838(0x844) = CONST 
    0x83b: JUMPI v838(0x844), v837

    Begin block 0x83c
    prev=[0x828], succ=[0x1f891]
    =================================
    0x83c: v83c(0x0) = CONST 
    0x840: v840(0x1f891) = CONST 
    0x843: JUMP v840(0x1f891)

    Begin block 0x1f891
    prev=[0x83c], succ=[]
    =================================
    0x1f896: RETURNPRIVATE v828arg1, v83c(0x0)

    Begin block 0x844
    prev=[0x828], succ=[0x2ac5f]
    =================================
    0x846: v846 = EXTCODESIZE v828arg0
    0x849: v849(0x0) = CONST 
    0x84c: v84c = GT v846, v849(0x0)
    0x3b26: v3b26(0x2ac5f) = CONST 
    0x3b46: JUMP v3b26(0x2ac5f)

    Begin block 0x2ac5f
    prev=[0x844], succ=[]
    =================================
    0x2ac64: RETURNPRIVATE v828arg1, v84c

}

function 0x981(v981arg0, v981arg1, v981arg2) private {
    Begin block 0x981
    prev=[], succ=[0x999]
    =================================
    0x982: v982(0x9) = CONST 
    0x984: v984 = SLOAD v982(0x9)
    0x985: v985(0x0) = CONST 
    0x988: v988(0x999) = CONST 
    0x98c: v98c(0x1) = CONST 
    0x98e: v98e(0xa0) = CONST 
    0x990: v990(0x2) = CONST 
    0x992: v992(0x10000000000000000000000000000000000000000) = EXP v990(0x2), v98e(0xa0)
    0x993: v993(0xffffffffffffffffffffffffffffffffffffffff) = SUB v992(0x10000000000000000000000000000000000000000), v98c(0x1)
    0x994: v994 = AND v993(0xffffffffffffffffffffffffffffffffffffffff), v984
    0x995: v995(0x828) = CONST 
    0x998: v998_0 = CALLPRIVATE v995(0x828), v994, v988(0x999)

    Begin block 0x999
    prev=[0x981], succ=[0x99f, 0xa30]
    =================================
    0x99a: v99a = ISZERO v998_0
    0x99b: v99b(0xa30) = CONST 
    0x99e: JUMPI v99b(0xa30), v99a

    Begin block 0x99f
    prev=[0x999], succ=[0xa06, 0xa0a]
    =================================
    0x99f: v99f(0x9) = CONST 
    0x9a1: v9a1 = SLOAD v99f(0x9)
    0x9a2: v9a2(0x1) = CONST 
    0x9a4: v9a4(0xa0) = CONST 
    0x9a6: v9a6(0x2) = CONST 
    0x9a8: v9a8(0x10000000000000000000000000000000000000000) = EXP v9a6(0x2), v9a4(0xa0)
    0x9a9: v9a9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9a8(0x10000000000000000000000000000000000000000), v9a2(0x1)
    0x9aa: v9aa = AND v9a9(0xffffffffffffffffffffffffffffffffffffffff), v9a1
    0x9ab: v9ab(0xda682aeb) = CONST 
    0x9b0: v9b0 = CALLER 
    0x9b3: v9b3(0x0) = CONST 
    0x9b5: v9b5(0x40) = CONST 
    0x9b7: v9b7 = MLOAD v9b5(0x40)
    0x9b8: v9b8(0x20) = CONST 
    0x9ba: v9ba = ADD v9b8(0x20), v9b7
    0x9bb: MSTORE v9ba, v9b3(0x0)
    0x9bc: v9bc(0x40) = CONST 
    0x9be: v9be = MLOAD v9bc(0x40)
    0x9bf: v9bf(0xe0) = CONST 
    0x9c1: v9c1(0x2) = CONST 
    0x9c3: v9c3(0x100000000000000000000000000000000000000000000000000000000) = EXP v9c1(0x2), v9bf(0xe0)
    0x9c4: v9c4(0xffffffff) = CONST 
    0x9ca: v9ca(0xda682aeb) = AND v9ab(0xda682aeb), v9c4(0xffffffff)
    0x9cb: v9cb(0xda682aeb00000000000000000000000000000000000000000000000000000000) = MUL v9ca(0xda682aeb), v9c3(0x100000000000000000000000000000000000000000000000000000000)
    0x9cd: MSTORE v9be, v9cb(0xda682aeb00000000000000000000000000000000000000000000000000000000)
    0x9ce: v9ce(0x1) = CONST 
    0x9d0: v9d0(0xa0) = CONST 
    0x9d2: v9d2(0x2) = CONST 
    0x9d4: v9d4(0x10000000000000000000000000000000000000000) = EXP v9d2(0x2), v9d0(0xa0)
    0x9d5: v9d5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9d4(0x10000000000000000000000000000000000000000), v9ce(0x1)
    0x9d8: v9d8 = AND v9d5(0xffffffffffffffffffffffffffffffffffffffff), v9b0
    0x9d9: v9d9(0x4) = CONST 
    0x9dc: v9dc = ADD v9be, v9d9(0x4)
    0x9dd: MSTORE v9dc, v9d8
    0x9e1: v9e1 = AND v9d5(0xffffffffffffffffffffffffffffffffffffffff), v981arg1
    0x9e2: v9e2(0x24) = CONST 
    0x9e5: v9e5 = ADD v9be, v9e2(0x24)
    0x9e6: MSTORE v9e5, v9e1
    0x9e7: v9e7(0x44) = CONST 
    0x9ea: v9ea = ADD v9be, v9e7(0x44)
    0x9ee: MSTORE v9ea, v981arg0
    0x9ef: v9ef(0x64) = CONST 
    0x9f1: v9f1 = ADD v9ef(0x64), v9be
    0x9f2: v9f2(0x20) = CONST 
    0x9f4: v9f4(0x40) = CONST 
    0x9f6: v9f6 = MLOAD v9f4(0x40)
    0x9f9: v9f9 = SUB v9f1, v9f6
    0x9fb: v9fb(0x0) = CONST 
    0x9ff: v9ff = EXTCODESIZE v9aa
    0xa00: va00 = ISZERO v9ff
    0xa01: va01 = ISZERO va00
    0xa02: va02(0xa0a) = CONST 
    0xa05: JUMPI va02(0xa0a), va01

    Begin block 0xa06
    prev=[0x99f], succ=[]
    =================================
    0xa06: va06(0x0) = CONST 
    0xa09: REVERT va06(0x0), va06(0x0)

    Begin block 0xa0a
    prev=[0x99f], succ=[0xa17, 0xa1b]
    =================================
    0xa0b: va0b(0x2c6) = CONST 
    0xa0e: va0e = GAS 
    0xa0f: va0f = SUB va0e, va0b(0x2c6)
    0xa10: va10 = CALL va0f, v9aa, v9fb(0x0), v9f6, v9f9, v9f6, v9f2(0x20)
    0xa11: va11 = ISZERO va10
    0xa12: va12 = ISZERO va11
    0xa13: va13(0xa1b) = CONST 
    0xa16: JUMPI va13(0xa1b), va12

    Begin block 0xa17
    prev=[0xa0a], succ=[]
    =================================
    0xa17: va17(0x0) = CONST 
    0xa1a: REVERT va17(0x0), va17(0x0)

    Begin block 0xa1b
    prev=[0xa0a], succ=[0xa2c, 0xa30]
    =================================
    0xa1f: va1f(0x40) = CONST 
    0xa21: va21 = MLOAD va1f(0x40)
    0xa23: va23 = MLOAD va21
    0xa26: va26 = ISZERO va23
    0xa27: va27 = ISZERO va26
    0xa28: va28(0xa30) = CONST 
    0xa2b: JUMPI va28(0xa30), va27

    Begin block 0xa2c
    prev=[0xa1b], succ=[]
    =================================
    0xa2c: va2c(0x0) = CONST 
    0xa2f: REVERT va2c(0x0), va2c(0x0)

    Begin block 0xa30
    prev=[0x999, 0xa1b], succ=[0x1f8b6]
    =================================
    0xa31: va31(0x1f8b6) = CONST 
    0xa36: va36(0x1921) = CONST 
    0xa39: va39_0 = CALLPRIVATE va36(0x1921), v981arg0, v981arg1, va31(0x1f8b6)

    Begin block 0x1f8b6
    prev=[0xa30], succ=[0x2acce]
    =================================
    0x233a2: v233a2(0x2acce) = CONST 
    0x233c2: JUMP v233a2(0x2acce)

    Begin block 0x2acce
    prev=[0x1f8b6], succ=[]
    =================================
    0x2acd3: RETURNPRIVATE v981arg2, va39_0

}

function 0xac8(vac8arg0, vac8arg1, vac8arg2, vac8arg3) private {
    Begin block 0xac8
    prev=[], succ=[0xae0]
    =================================
    0xac9: vac9(0x9) = CONST 
    0xacb: vacb = SLOAD vac9(0x9)
    0xacc: vacc(0x0) = CONST 
    0xacf: vacf(0xae0) = CONST 
    0xad3: vad3(0x1) = CONST 
    0xad5: vad5(0xa0) = CONST 
    0xad7: vad7(0x2) = CONST 
    0xad9: vad9(0x10000000000000000000000000000000000000000) = EXP vad7(0x2), vad5(0xa0)
    0xada: vada(0xffffffffffffffffffffffffffffffffffffffff) = SUB vad9(0x10000000000000000000000000000000000000000), vad3(0x1)
    0xadb: vadb = AND vada(0xffffffffffffffffffffffffffffffffffffffff), vacb
    0xadc: vadc(0x828) = CONST 
    0xadf: vadf_0 = CALLPRIVATE vadc(0x828), vadb, vacf(0xae0)

    Begin block 0xae0
    prev=[0xac8], succ=[0xae6, 0xb77]
    =================================
    0xae1: vae1 = ISZERO vadf_0
    0xae2: vae2(0xb77) = CONST 
    0xae5: JUMPI vae2(0xb77), vae1

    Begin block 0xae6
    prev=[0xae0], succ=[0xb4d, 0xb51]
    =================================
    0xae6: vae6(0x9) = CONST 
    0xae8: vae8 = SLOAD vae6(0x9)
    0xae9: vae9(0x1) = CONST 
    0xaeb: vaeb(0xa0) = CONST 
    0xaed: vaed(0x2) = CONST 
    0xaef: vaef(0x10000000000000000000000000000000000000000) = EXP vaed(0x2), vaeb(0xa0)
    0xaf0: vaf0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaef(0x10000000000000000000000000000000000000000), vae9(0x1)
    0xaf1: vaf1 = AND vaf0(0xffffffffffffffffffffffffffffffffffffffff), vae8
    0xaf2: vaf2(0x4a393149) = CONST 
    0xafa: vafa(0x0) = CONST 
    0xafc: vafc(0x40) = CONST 
    0xafe: vafe = MLOAD vafc(0x40)
    0xaff: vaff(0x20) = CONST 
    0xb01: vb01 = ADD vaff(0x20), vafe
    0xb02: MSTORE vb01, vafa(0x0)
    0xb03: vb03(0x40) = CONST 
    0xb05: vb05 = MLOAD vb03(0x40)
    0xb06: vb06(0xe0) = CONST 
    0xb08: vb08(0x2) = CONST 
    0xb0a: vb0a(0x100000000000000000000000000000000000000000000000000000000) = EXP vb08(0x2), vb06(0xe0)
    0xb0b: vb0b(0xffffffff) = CONST 
    0xb11: vb11(0x4a393149) = AND vaf2(0x4a393149), vb0b(0xffffffff)
    0xb12: vb12(0x4a39314900000000000000000000000000000000000000000000000000000000) = MUL vb11(0x4a393149), vb0a(0x100000000000000000000000000000000000000000000000000000000)
    0xb14: MSTORE vb05, vb12(0x4a39314900000000000000000000000000000000000000000000000000000000)
    0xb15: vb15(0x1) = CONST 
    0xb17: vb17(0xa0) = CONST 
    0xb19: vb19(0x2) = CONST 
    0xb1b: vb1b(0x10000000000000000000000000000000000000000) = EXP vb19(0x2), vb17(0xa0)
    0xb1c: vb1c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb1b(0x10000000000000000000000000000000000000000), vb15(0x1)
    0xb1f: vb1f = AND vb1c(0xffffffffffffffffffffffffffffffffffffffff), vac8arg2
    0xb20: vb20(0x4) = CONST 
    0xb23: vb23 = ADD vb05, vb20(0x4)
    0xb24: MSTORE vb23, vb1f
    0xb28: vb28 = AND vb1c(0xffffffffffffffffffffffffffffffffffffffff), vac8arg1
    0xb29: vb29(0x24) = CONST 
    0xb2c: vb2c = ADD vb05, vb29(0x24)
    0xb2d: MSTORE vb2c, vb28
    0xb2e: vb2e(0x44) = CONST 
    0xb31: vb31 = ADD vb05, vb2e(0x44)
    0xb35: MSTORE vb31, vac8arg0
    0xb36: vb36(0x64) = CONST 
    0xb38: vb38 = ADD vb36(0x64), vb05
    0xb39: vb39(0x20) = CONST 
    0xb3b: vb3b(0x40) = CONST 
    0xb3d: vb3d = MLOAD vb3b(0x40)
    0xb40: vb40 = SUB vb38, vb3d
    0xb42: vb42(0x0) = CONST 
    0xb46: vb46 = EXTCODESIZE vaf1
    0xb47: vb47 = ISZERO vb46
    0xb48: vb48 = ISZERO vb47
    0xb49: vb49(0xb51) = CONST 
    0xb4c: JUMPI vb49(0xb51), vb48

    Begin block 0xb4d
    prev=[0xae6], succ=[]
    =================================
    0xb4d: vb4d(0x0) = CONST 
    0xb50: REVERT vb4d(0x0), vb4d(0x0)

    Begin block 0xb51
    prev=[0xae6], succ=[0xb5e, 0xb62]
    =================================
    0xb52: vb52(0x2c6) = CONST 
    0xb55: vb55 = GAS 
    0xb56: vb56 = SUB vb55, vb52(0x2c6)
    0xb57: vb57 = CALL vb56, vaf1, vb42(0x0), vb3d, vb40, vb3d, vb39(0x20)
    0xb58: vb58 = ISZERO vb57
    0xb59: vb59 = ISZERO vb58
    0xb5a: vb5a(0xb62) = CONST 
    0xb5d: JUMPI vb5a(0xb62), vb59

    Begin block 0xb5e
    prev=[0xb51], succ=[]
    =================================
    0xb5e: vb5e(0x0) = CONST 
    0xb61: REVERT vb5e(0x0), vb5e(0x0)

    Begin block 0xb62
    prev=[0xb51], succ=[0xb73, 0xb77]
    =================================
    0xb66: vb66(0x40) = CONST 
    0xb68: vb68 = MLOAD vb66(0x40)
    0xb6a: vb6a = MLOAD vb68
    0xb6d: vb6d = ISZERO vb6a
    0xb6e: vb6e = ISZERO vb6d
    0xb6f: vb6f(0xb77) = CONST 
    0xb72: JUMPI vb6f(0xb77), vb6e

    Begin block 0xb73
    prev=[0xb62], succ=[]
    =================================
    0xb73: vb73(0x0) = CONST 
    0xb76: REVERT vb73(0x0), vb73(0x0)

    Begin block 0xb77
    prev=[0xae0, 0xb62], succ=[0xb82]
    =================================
    0xb78: vb78(0xb82) = CONST 
    0xb7e: vb7e(0x1945) = CONST 
    0xb81: vb81_0 = CALLPRIVATE vb7e(0x1945), vac8arg0, vac8arg1, vac8arg2, vb78(0xb82)

    Begin block 0xb82
    prev=[0xb77], succ=[0xb8c, 0xb95]
    =================================
    0xb87: vb87 = ISZERO vb81_0
    0xb88: vb88(0xb95) = CONST 
    0xb8b: JUMPI vb88(0xb95), vb87

    Begin block 0xb8c
    prev=[0xb82], succ=[0xb95]
    =================================
    0xb8d: vb8d(0xb95) = CONST 
    0xb91: vb91(0x828) = CONST 
    0xb94: vb94_0 = CALLPRIVATE vb91(0x828), vac8arg1, vb8d(0xb95)

    Begin block 0xb95
    prev=[0xb82, 0xb8c], succ=[0xb9b, 0x233e2]
    =================================
    0xb95_0x0: vb95_0 = PHI vb94_0, vb81_0
    0xb96: vb96 = ISZERO vb95_0
    0xb97: vb97(0x233e2) = CONST 
    0xb9a: JUMPI vb97(0x233e2), vb96

    Begin block 0xb9b
    prev=[0xb95], succ=[0xc25, 0x23408]
    =================================
    0xb9c: vb9c(0x1) = CONST 
    0xb9e: vb9e(0xa0) = CONST 
    0xba0: vba0(0x2) = CONST 
    0xba2: vba2(0x10000000000000000000000000000000000000000) = EXP vba0(0x2), vb9e(0xa0)
    0xba3: vba3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vba2(0x10000000000000000000000000000000000000000), vb9c(0x1)
    0xba4: vba4 = AND vba3(0xffffffffffffffffffffffffffffffffffffffff), vac8arg1
    0xba5: vba5(0x40) = CONST 
    0xba7: vba7 = MLOAD vba5(0x40)
    0xba8: vba8(0x746f6b656e46616c6c6261636b28616464726573732c75696e74323536290000) = CONST 
    0xbca: MSTORE vba7, vba8(0x746f6b656e46616c6c6261636b28616464726573732c75696e74323536290000)
    0xbcb: vbcb(0x1e) = CONST 
    0xbcd: vbcd = ADD vbcb(0x1e), vba7
    0xbce: vbce(0x40) = CONST 
    0xbd0: vbd0 = MLOAD vbce(0x40)
    0xbd3: vbd3 = SUB vbcd, vbd0
    0xbd5: vbd5 = SHA3 vbd0, vbd3
    0xbd6: vbd6(0xe0) = CONST 
    0xbd8: vbd8(0x2) = CONST 
    0xbda: vbda(0x100000000000000000000000000000000000000000000000000000000) = EXP vbd8(0x2), vbd6(0xe0)
    0xbdc: vbdc = DIV vbd5, vbda(0x100000000000000000000000000000000000000000000000000000000)
    0xbdf: vbdf(0x40) = CONST 
    0xbe1: vbe1 = MLOAD vbdf(0x40)
    0xbe2: vbe2(0xe0) = CONST 
    0xbe4: vbe4(0x2) = CONST 
    0xbe6: vbe6(0x100000000000000000000000000000000000000000000000000000000) = EXP vbe4(0x2), vbe2(0xe0)
    0xbe7: vbe7(0xffffffff) = CONST 
    0xbed: vbed = AND vbdc, vbe7(0xffffffff)
    0xbee: vbee = MUL vbed, vbe6(0x100000000000000000000000000000000000000000000000000000000)
    0xbf0: MSTORE vbe1, vbee
    0xbf1: vbf1(0x1) = CONST 
    0xbf3: vbf3(0xa0) = CONST 
    0xbf5: vbf5(0x2) = CONST 
    0xbf7: vbf7(0x10000000000000000000000000000000000000000) = EXP vbf5(0x2), vbf3(0xa0)
    0xbf8: vbf8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbf7(0x10000000000000000000000000000000000000000), vbf1(0x1)
    0xbfb: vbfb = AND vac8arg2, vbf8(0xffffffffffffffffffffffffffffffffffffffff)
    0xbfc: vbfc(0x4) = CONST 
    0xbff: vbff = ADD vbe1, vbfc(0x4)
    0xc00: MSTORE vbff, vbfb
    0xc01: vc01(0x24) = CONST 
    0xc04: vc04 = ADD vbe1, vc01(0x24)
    0xc05: MSTORE vc04, vac8arg0
    0xc06: vc06(0x44) = CONST 
    0xc08: vc08 = ADD vc06(0x44), vbe1
    0xc09: vc09(0x0) = CONST 
    0xc0b: vc0b(0x40) = CONST 
    0xc0d: vc0d = MLOAD vc0b(0x40)
    0xc10: vc10 = SUB vc08, vc0d
    0xc12: vc12(0x0) = CONST 
    0xc15: vc15(0x646e) = CONST 
    0xc18: vc18 = GAS 
    0xc19: vc19 = SUB vc18, vc15(0x646e)
    0xc1a: vc1a = CALL vc19, vba4, vc12(0x0), vc0d, vc10, vc0d, vc09(0x0)
    0xc1f: vc1f = ISZERO vc1a
    0xc20: vc20 = ISZERO vc1f
    0xc21: vc21(0x23408) = CONST 
    0xc24: JUMPI vc21(0x23408), vc20

    Begin block 0xc25
    prev=[0xb9b], succ=[0x2ac14]
    =================================
    0xc26: vc26(0x1) = CONST 
    0xc28: vc28(0xa0) = CONST 
    0xc2a: vc2a(0x2) = CONST 
    0xc2c: vc2c(0x10000000000000000000000000000000000000000) = EXP vc2a(0x2), vc28(0xa0)
    0xc2d: vc2d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc2c(0x10000000000000000000000000000000000000000), vc26(0x1)
    0xc2e: vc2e = AND vc2d(0xffffffffffffffffffffffffffffffffffffffff), vac8arg1
    0xc30: vc30(0x1) = CONST 
    0xc32: vc32(0xa0) = CONST 
    0xc34: vc34(0x2) = CONST 
    0xc36: vc36(0x10000000000000000000000000000000000000000) = EXP vc34(0x2), vc32(0xa0)
    0xc37: vc37(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc36(0x10000000000000000000000000000000000000000), vc30(0x1)
    0xc38: vc38 = AND vc37(0xffffffffffffffffffffffffffffffffffffffff), vac8arg2
    0xc39: vc39(0xf36a4bd3b5c7bc32d5dd2cd0cb131eebef8437ad12227c07c4018a130f6ca2fb) = CONST 
    0xc5b: vc5b(0x40) = CONST 
    0xc5d: vc5d = MLOAD vc5b(0x40)
    0xc60: MSTORE vc5d, vac8arg0
    0xc61: vc61(0x20) = CONST 
    0xc63: vc63 = ADD vc61(0x20), vc5d
    0xc64: vc64(0x40) = CONST 
    0xc66: vc66 = MLOAD vc64(0x40)
    0xc69: vc69 = SUB vc63, vc66
    0xc6b: LOG3 vc66, vc69, vc39(0xf36a4bd3b5c7bc32d5dd2cd0cb131eebef8437ad12227c07c4018a130f6ca2fb), vc38, vc2e
    0x4f26: v4f26(0x2ac14) = CONST 
    0x4f46: JUMP v4f26(0x2ac14)

    Begin block 0x2ac14
    prev=[0xc25], succ=[]
    =================================
    0x2ac1a: RETURNPRIVATE vac8arg3, vb81_0

    Begin block 0x23408
    prev=[0xb9b], succ=[]
    =================================
    0x2340e: RETURNPRIVATE vac8arg3, vb81_0

    Begin block 0x233e2
    prev=[0xb95], succ=[]
    =================================
    0x233e8: RETURNPRIVATE vac8arg3, vb81_0

}

function 0xcc3(vcc3arg0, vcc3arg1, vcc3arg2) private {
    Begin block 0xcc3
    prev=[], succ=[0xcd9]
    =================================
    0xcc4: vcc4(0xcd9) = CONST 
    0xcc7: vcc7 = CALLER 
    0xcc8: vcc8(0x0) = CONST 
    0xcca: vcca = CALLDATALOAD vcc8(0x0)
    0xccb: vccb(0x1) = CONST 
    0xccd: vccd(0xe0) = CONST 
    0xccf: vccf(0x2) = CONST 
    0xcd1: vcd1(0x100000000000000000000000000000000000000000000000000000000) = EXP vccf(0x2), vccd(0xe0)
    0xcd2: vcd2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB vcd1(0x100000000000000000000000000000000000000000000000000000000), vccb(0x1)
    0xcd3: vcd3(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT vcd2(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0xcd4: vcd4 = AND vcd3(0xffffffff00000000000000000000000000000000000000000000000000000000), vcca
    0xcd5: vcd5(0x182e) = CONST 
    0xcd8: vcd8_0 = CALLPRIVATE vcd5(0x182e), vcd4, vcc7, vcc4(0xcd9)

    Begin block 0xcd9
    prev=[0xcc3], succ=[0xce0, 0xce4]
    =================================
    0xcda: vcda = ISZERO vcd8_0
    0xcdb: vcdb = ISZERO vcda
    0xcdc: vcdc(0xce4) = CONST 
    0xcdf: JUMPI vcdc(0xce4), vcdb

    Begin block 0xce0
    prev=[0xcd9], succ=[]
    =================================
    0xce0: vce0(0x0) = CONST 
    0xce3: REVERT vce0(0x0), vce0(0x0)

    Begin block 0xce4
    prev=[0xcd9], succ=[0xcf7, 0xcfb]
    =================================
    0xce5: vce5(0x4) = CONST 
    0xce7: vce7 = SLOAD vce5(0x4)
    0xce8: vce8(0xa0) = CONST 
    0xcea: vcea(0x2) = CONST 
    0xcec: vcec(0x10000000000000000000000000000000000000000) = EXP vcea(0x2), vce8(0xa0)
    0xcee: vcee = DIV vce7, vcec(0x10000000000000000000000000000000000000000)
    0xcef: vcef(0xff) = CONST 
    0xcf1: vcf1 = AND vcef(0xff), vcee
    0xcf2: vcf2 = ISZERO vcf1
    0xcf3: vcf3(0xcfb) = CONST 
    0xcf6: JUMPI vcf3(0xcfb), vcf2

    Begin block 0xcf7
    prev=[0xce4], succ=[]
    =================================
    0xcf7: vcf7(0x0) = CONST 
    0xcfa: REVERT vcf7(0x0), vcf7(0x0)

    Begin block 0xcfb
    prev=[0xce4], succ=[0x1ab9]
    =================================
    0xcfc: vcfc(0xd05) = CONST 
    0xd01: vd01(0x1ab9) = CONST 
    0xd04: JUMP vd01(0x1ab9)

    Begin block 0x1ab9
    prev=[0xcfb], succ=[0x1acf]
    =================================
    0x1aba: v1aba(0x1acf) = CONST 
    0x1abd: v1abd = CALLER 
    0x1abe: v1abe(0x0) = CONST 
    0x1ac0: v1ac0 = CALLDATALOAD v1abe(0x0)
    0x1ac1: v1ac1(0x1) = CONST 
    0x1ac3: v1ac3(0xe0) = CONST 
    0x1ac5: v1ac5(0x2) = CONST 
    0x1ac7: v1ac7(0x100000000000000000000000000000000000000000000000000000000) = EXP v1ac5(0x2), v1ac3(0xe0)
    0x1ac8: v1ac8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = SUB v1ac7(0x100000000000000000000000000000000000000000000000000000000), v1ac1(0x1)
    0x1ac9: v1ac9(0xffffffff00000000000000000000000000000000000000000000000000000000) = NOT v1ac8(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1aca: v1aca = AND v1ac9(0xffffffff00000000000000000000000000000000000000000000000000000000), v1ac0
    0x1acb: v1acb(0x182e) = CONST 
    0x1ace: v1ace_0 = CALLPRIVATE v1acb(0x182e), v1aca, v1abd, v1aba(0x1acf)

    Begin block 0x1acf
    prev=[0x1ab9], succ=[0x1ad6, 0x1ada]
    =================================
    0x1ad0: v1ad0 = ISZERO v1ace_0
    0x1ad1: v1ad1 = ISZERO v1ad0
    0x1ad2: v1ad2(0x1ada) = CONST 
    0x1ad5: JUMPI v1ad2(0x1ada), v1ad1

    Begin block 0x1ad6
    prev=[0x1acf], succ=[]
    =================================
    0x1ad6: v1ad6(0x0) = CONST 
    0x1ad9: REVERT v1ad6(0x0), v1ad6(0x0)

    Begin block 0x1ada
    prev=[0x1acf], succ=[0x1aed, 0x1af1]
    =================================
    0x1adb: v1adb(0x4) = CONST 
    0x1add: v1add = SLOAD v1adb(0x4)
    0x1ade: v1ade(0xa0) = CONST 
    0x1ae0: v1ae0(0x2) = CONST 
    0x1ae2: v1ae2(0x10000000000000000000000000000000000000000) = EXP v1ae0(0x2), v1ade(0xa0)
    0x1ae4: v1ae4 = DIV v1add, v1ae2(0x10000000000000000000000000000000000000000)
    0x1ae5: v1ae5(0xff) = CONST 
    0x1ae7: v1ae7 = AND v1ae5(0xff), v1ae4
    0x1ae8: v1ae8 = ISZERO v1ae7
    0x1ae9: v1ae9(0x1af1) = CONST 
    0x1aec: JUMPI v1ae9(0x1af1), v1ae8

    Begin block 0x1aed
    prev=[0x1ada], succ=[]
    =================================
    0x1aed: v1aed(0x0) = CONST 
    0x1af0: REVERT v1aed(0x0), v1aed(0x0)

    Begin block 0x1af1
    prev=[0x1ada], succ=[0x1b14]
    =================================
    0x1af2: v1af2(0x1) = CONST 
    0x1af4: v1af4(0xa0) = CONST 
    0x1af6: v1af6(0x2) = CONST 
    0x1af8: v1af8(0x10000000000000000000000000000000000000000) = EXP v1af6(0x2), v1af4(0xa0)
    0x1af9: v1af9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1af8(0x10000000000000000000000000000000000000000), v1af2(0x1)
    0x1afb: v1afb = AND vcc3arg1, v1af9(0xffffffffffffffffffffffffffffffffffffffff)
    0x1afc: v1afc(0x0) = CONST 
    0x1b00: MSTORE v1afc(0x0), v1afb
    0x1b01: v1b01(0x1) = CONST 
    0x1b03: v1b03(0x20) = CONST 
    0x1b05: MSTORE v1b03(0x20), v1b01(0x1)
    0x1b06: v1b06(0x40) = CONST 
    0x1b09: v1b09 = SHA3 v1afc(0x0), v1b06(0x40)
    0x1b0a: v1b0a = SLOAD v1b09
    0x1b0b: v1b0b(0x1b14) = CONST 
    0x1b10: v1b10(0x1d68) = CONST 
    0x1b13: v1b13_0 = CALLPRIVATE v1b10(0x1d68), vcc3arg0, v1b0a, v1b0b(0x1b14)

    Begin block 0x1b14
    prev=[0x1af1], succ=[0x1b3b]
    =================================
    0x1b15: v1b15(0x1) = CONST 
    0x1b17: v1b17(0xa0) = CONST 
    0x1b19: v1b19(0x2) = CONST 
    0x1b1b: v1b1b(0x10000000000000000000000000000000000000000) = EXP v1b19(0x2), v1b17(0xa0)
    0x1b1c: v1b1c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b1b(0x10000000000000000000000000000000000000000), v1b15(0x1)
    0x1b1e: v1b1e = AND vcc3arg1, v1b1c(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b1f: v1b1f(0x0) = CONST 
    0x1b23: MSTORE v1b1f(0x0), v1b1e
    0x1b24: v1b24(0x1) = CONST 
    0x1b26: v1b26(0x20) = CONST 
    0x1b28: MSTORE v1b26(0x20), v1b24(0x1)
    0x1b29: v1b29(0x40) = CONST 
    0x1b2c: v1b2c = SHA3 v1b1f(0x0), v1b29(0x40)
    0x1b30: SSTORE v1b2c, v1b13_0
    0x1b31: v1b31 = SLOAD v1b1f(0x0)
    0x1b32: v1b32(0x1b3b) = CONST 
    0x1b37: v1b37(0x1d68) = CONST 
    0x1b3a: v1b3a_0 = CALLPRIVATE v1b37(0x1d68), vcc3arg0, v1b31, v1b32(0x1b3b)

    Begin block 0x1b3b
    prev=[0x1b14], succ=[0xd05]
    =================================
    0x1b3c: v1b3c(0x0) = CONST 
    0x1b3e: SSTORE v1b3c(0x0), v1b3a_0
    0x1b3f: v1b3f(0x1) = CONST 
    0x1b41: v1b41(0xa0) = CONST 
    0x1b43: v1b43(0x2) = CONST 
    0x1b45: v1b45(0x10000000000000000000000000000000000000000) = EXP v1b43(0x2), v1b41(0xa0)
    0x1b46: v1b46(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b45(0x10000000000000000000000000000000000000000), v1b3f(0x1)
    0x1b48: v1b48 = AND vcc3arg1, v1b46(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b49: v1b49(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885) = CONST 
    0x1b6b: v1b6b(0x40) = CONST 
    0x1b6d: v1b6d = MLOAD v1b6b(0x40)
    0x1b70: MSTORE v1b6d, vcc3arg0
    0x1b71: v1b71(0x20) = CONST 
    0x1b73: v1b73 = ADD v1b71(0x20), v1b6d
    0x1b74: v1b74(0x40) = CONST 
    0x1b76: v1b76 = MLOAD v1b74(0x40)
    0x1b79: v1b79 = SUB v1b73, v1b76
    0x1b7b: LOG2 v1b76, v1b79, v1b49(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885), v1b48
    0x1b7e: JUMP vcfc(0xd05)

    Begin block 0xd05
    prev=[0x1b3b], succ=[]
    =================================
    0xd07: vd07(0x1) = CONST 
    0xd09: vd09(0xa0) = CONST 
    0xd0b: vd0b(0x2) = CONST 
    0xd0d: vd0d(0x10000000000000000000000000000000000000000) = EXP vd0b(0x2), vd09(0xa0)
    0xd0e: vd0e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd0d(0x10000000000000000000000000000000000000000), vd07(0x1)
    0xd0f: vd0f = AND vd0e(0xffffffffffffffffffffffffffffffffffffffff), vcc3arg1
    0xd10: vd10(0x0) = CONST 
    0xd12: vd12(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xd34: vd34(0x40) = CONST 
    0xd36: vd36 = MLOAD vd34(0x40)
    0xd39: MSTORE vd36, vcc3arg0
    0xd3a: vd3a(0x20) = CONST 
    0xd3c: vd3c = ADD vd3a(0x20), vd36
    0xd3d: vd3d(0x40) = CONST 
    0xd3f: vd3f = MLOAD vd3d(0x40)
    0xd42: vd42 = SUB vd3c, vd3f
    0xd44: LOG3 vd3f, vd42, vd12(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vd10(0x0), vd0f
    0xd47: RETURNPRIVATE vcc3arg2

}

function 0xd48(vd48arg0, vd48arg1) private {
    Begin block 0xd48
    prev=[], succ=[0x2342e]
    =================================
    0xd49: vd49(0x2342e) = CONST 
    0xd4c: vd4c = CALLER 
    0xd4e: vd4e(0x1117) = CONST 
    0xd51: CALLPRIVATE vd4e(0x1117), vd48arg0, vd4c, vd49(0x2342e)

    Begin block 0x2342e
    prev=[0xd48], succ=[]
    =================================
    0x23430: RETURNPRIVATE vd48arg1

}

function 0xd55(vd55arg0, vd55arg1, vd55arg2, vd55arg3, vd55arg4, vd55arg5) private {
    Begin block 0xd55
    prev=[], succ=[0xd6f]
    =================================
    0xd56: vd56(0x9) = CONST 
    0xd58: vd58 = SLOAD vd56(0x9)
    0xd59: vd59(0x0) = CONST 
    0xd5e: vd5e(0xd6f) = CONST 
    0xd62: vd62(0x1) = CONST 
    0xd64: vd64(0xa0) = CONST 
    0xd66: vd66(0x2) = CONST 
    0xd68: vd68(0x10000000000000000000000000000000000000000) = EXP vd66(0x2), vd64(0xa0)
    0xd69: vd69(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd68(0x10000000000000000000000000000000000000000), vd62(0x1)
    0xd6a: vd6a = AND vd69(0xffffffffffffffffffffffffffffffffffffffff), vd58
    0xd6b: vd6b(0x828) = CONST 
    0xd6e: vd6e_0 = CALLPRIVATE vd6b(0x828), vd6a, vd5e(0xd6f)

    Begin block 0xd6f
    prev=[0xd55], succ=[0xd75, 0xe06]
    =================================
    0xd70: vd70 = ISZERO vd6e_0
    0xd71: vd71(0xe06) = CONST 
    0xd74: JUMPI vd71(0xe06), vd70

    Begin block 0xd75
    prev=[0xd6f], succ=[0xddc, 0xde0]
    =================================
    0xd75: vd75(0x9) = CONST 
    0xd77: vd77 = SLOAD vd75(0x9)
    0xd78: vd78(0x1) = CONST 
    0xd7a: vd7a(0xa0) = CONST 
    0xd7c: vd7c(0x2) = CONST 
    0xd7e: vd7e(0x10000000000000000000000000000000000000000) = EXP vd7c(0x2), vd7a(0xa0)
    0xd7f: vd7f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd7e(0x10000000000000000000000000000000000000000), vd78(0x1)
    0xd80: vd80 = AND vd7f(0xffffffffffffffffffffffffffffffffffffffff), vd77
    0xd81: vd81(0x4a393149) = CONST 
    0xd89: vd89(0x0) = CONST 
    0xd8b: vd8b(0x40) = CONST 
    0xd8d: vd8d = MLOAD vd8b(0x40)
    0xd8e: vd8e(0x20) = CONST 
    0xd90: vd90 = ADD vd8e(0x20), vd8d
    0xd91: MSTORE vd90, vd89(0x0)
    0xd92: vd92(0x40) = CONST 
    0xd94: vd94 = MLOAD vd92(0x40)
    0xd95: vd95(0xe0) = CONST 
    0xd97: vd97(0x2) = CONST 
    0xd99: vd99(0x100000000000000000000000000000000000000000000000000000000) = EXP vd97(0x2), vd95(0xe0)
    0xd9a: vd9a(0xffffffff) = CONST 
    0xda0: vda0(0x4a393149) = AND vd81(0x4a393149), vd9a(0xffffffff)
    0xda1: vda1(0x4a39314900000000000000000000000000000000000000000000000000000000) = MUL vda0(0x4a393149), vd99(0x100000000000000000000000000000000000000000000000000000000)
    0xda3: MSTORE vd94, vda1(0x4a39314900000000000000000000000000000000000000000000000000000000)
    0xda4: vda4(0x1) = CONST 
    0xda6: vda6(0xa0) = CONST 
    0xda8: vda8(0x2) = CONST 
    0xdaa: vdaa(0x10000000000000000000000000000000000000000) = EXP vda8(0x2), vda6(0xa0)
    0xdab: vdab(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdaa(0x10000000000000000000000000000000000000000), vda4(0x1)
    0xdae: vdae = AND vdab(0xffffffffffffffffffffffffffffffffffffffff), vd55arg4
    0xdaf: vdaf(0x4) = CONST 
    0xdb2: vdb2 = ADD vd94, vdaf(0x4)
    0xdb3: MSTORE vdb2, vdae
    0xdb7: vdb7 = AND vdab(0xffffffffffffffffffffffffffffffffffffffff), vd55arg3
    0xdb8: vdb8(0x24) = CONST 
    0xdbb: vdbb = ADD vd94, vdb8(0x24)
    0xdbc: MSTORE vdbb, vdb7
    0xdbd: vdbd(0x44) = CONST 
    0xdc0: vdc0 = ADD vd94, vdbd(0x44)
    0xdc4: MSTORE vdc0, vd55arg2
    0xdc5: vdc5(0x64) = CONST 
    0xdc7: vdc7 = ADD vdc5(0x64), vd94
    0xdc8: vdc8(0x20) = CONST 
    0xdca: vdca(0x40) = CONST 
    0xdcc: vdcc = MLOAD vdca(0x40)
    0xdcf: vdcf = SUB vdc7, vdcc
    0xdd1: vdd1(0x0) = CONST 
    0xdd5: vdd5 = EXTCODESIZE vd80
    0xdd6: vdd6 = ISZERO vdd5
    0xdd7: vdd7 = ISZERO vdd6
    0xdd8: vdd8(0xde0) = CONST 
    0xddb: JUMPI vdd8(0xde0), vdd7

    Begin block 0xddc
    prev=[0xd75], succ=[]
    =================================
    0xddc: vddc(0x0) = CONST 
    0xddf: REVERT vddc(0x0), vddc(0x0)

    Begin block 0xde0
    prev=[0xd75], succ=[0xded, 0xdf1]
    =================================
    0xde1: vde1(0x2c6) = CONST 
    0xde4: vde4 = GAS 
    0xde5: vde5 = SUB vde4, vde1(0x2c6)
    0xde6: vde6 = CALL vde5, vd80, vdd1(0x0), vdcc, vdcf, vdcc, vdc8(0x20)
    0xde7: vde7 = ISZERO vde6
    0xde8: vde8 = ISZERO vde7
    0xde9: vde9(0xdf1) = CONST 
    0xdec: JUMPI vde9(0xdf1), vde8

    Begin block 0xded
    prev=[0xde0], succ=[]
    =================================
    0xded: vded(0x0) = CONST 
    0xdf0: REVERT vded(0x0), vded(0x0)

    Begin block 0xdf1
    prev=[0xde0], succ=[0xe02, 0xe06]
    =================================
    0xdf5: vdf5(0x40) = CONST 
    0xdf7: vdf7 = MLOAD vdf5(0x40)
    0xdf9: vdf9 = MLOAD vdf7
    0xdfc: vdfc = ISZERO vdf9
    0xdfd: vdfd = ISZERO vdfc
    0xdfe: vdfe(0xe06) = CONST 
    0xe01: JUMPI vdfe(0xe06), vdfd

    Begin block 0xe02
    prev=[0xdf1], succ=[]
    =================================
    0xe02: ve02(0x0) = CONST 
    0xe05: REVERT ve02(0x0), ve02(0x0)

    Begin block 0xe06
    prev=[0xd6f, 0xdf1], succ=[0xe11]
    =================================
    0xe07: ve07(0xe11) = CONST 
    0xe0d: ve0d(0x1945) = CONST 
    0xe10: ve10_0 = CALLPRIVATE ve0d(0x1945), vd55arg2, vd55arg3, vd55arg4, ve07(0xe11)

    Begin block 0xe11
    prev=[0xe06], succ=[0xe18, 0xe1c]
    =================================
    0xe12: ve12 = ISZERO ve10_0
    0xe13: ve13 = ISZERO ve12
    0xe14: ve14(0xe1c) = CONST 
    0xe17: JUMPI ve14(0xe1c), ve13

    Begin block 0xe18
    prev=[0xe11], succ=[]
    =================================
    0xe18: ve18(0x0) = CONST 
    0xe1b: REVERT ve18(0x0), ve18(0x0)

    Begin block 0xe1c
    prev=[0xe11], succ=[0xe25]
    =================================
    0xe1d: ve1d(0xe25) = CONST 
    0xe21: ve21(0x828) = CONST 
    0xe24: ve24_0 = CALLPRIVATE ve21(0x828), vd55arg3, ve1d(0xe25)

    Begin block 0xe25
    prev=[0xe1c], succ=[0xe2b, 0xf43]
    =================================
    0xe26: ve26 = ISZERO ve24_0
    0xe27: ve27(0xf43) = CONST 
    0xe2a: JUMPI ve27(0xf43), ve26

    Begin block 0xe2b
    prev=[0xe25], succ=[0xe49]
    =================================
    0xe2d: ve2d(0x1) = CONST 
    0xe2f: ve2f(0xa0) = CONST 
    0xe31: ve31(0x2) = CONST 
    0xe33: ve33(0x10000000000000000000000000000000000000000) = EXP ve31(0x2), ve2f(0xa0)
    0xe34: ve34(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve33(0x10000000000000000000000000000000000000000), ve2d(0x1)
    0xe36: ve36 = AND vd55arg3, ve34(0xffffffffffffffffffffffffffffffffffffffff)
    0xe37: ve37(0x0) = CONST 
    0xe3a: ve3a(0x40) = CONST 
    0xe3c: ve3c = MLOAD ve3a(0x40)
    0xe40: ve40 = MLOAD vd55arg0
    0xe42: ve42(0x20) = CONST 
    0xe44: ve44 = ADD ve42(0x20), vd55arg0
    0x5926: v5926(0xe49) = CONST 
    0x5946: JUMP v5926(0xe49)

    Begin block 0xe49
    prev=[0xe2b, 0xe52], succ=[0xe52, 0xe68]
    =================================
    0xe49_0x2: ve49_2 = PHI ve40, ve5b
    0xe4a: ve4a(0x20) = CONST 
    0xe4d: ve4d = LT ve49_2, ve4a(0x20)
    0xe4e: ve4e(0xe68) = CONST 
    0xe51: JUMPI ve4e(0xe68), ve4d

    Begin block 0xe52
    prev=[0xe49], succ=[0xe49]
    =================================
    0xe52_0x0: ve52_0 = PHI ve44, ve63
    0xe52_0x1: ve52_1 = PHI ve3c, ve61
    0xe52_0x2: ve52_2 = PHI ve40, ve5b
    0xe53: ve53 = MLOAD ve52_0
    0xe55: MSTORE ve52_1, ve53
    0xe56: ve56(0x1f) = CONST 
    0xe58: ve58(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT ve56(0x1f)
    0xe5b: ve5b = ADD ve52_2, ve58(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0xe5d: ve5d(0x20) = CONST 
    0xe61: ve61 = ADD ve5d(0x20), ve52_1
    0xe63: ve63 = ADD ve5d(0x20), ve52_0
    0xe64: ve64(0xe49) = CONST 
    0xe67: JUMP ve64(0xe49)

    Begin block 0xe68
    prev=[0xe49], succ=[0xee1]
    =================================
    0xe68_0x0: ve68_0 = PHI ve44, ve63
    0xe68_0x1: ve68_1 = PHI ve3c, ve61
    0xe68_0x2: ve68_2 = PHI ve40, ve5b
    0xe69: ve69(0x1) = CONST 
    0xe6c: ve6c(0x20) = CONST 
    0xe6e: ve6e = SUB ve6c(0x20), ve68_2
    0xe6f: ve6f(0x100) = CONST 
    0xe72: ve72 = EXP ve6f(0x100), ve6e
    0xe73: ve73 = SUB ve72, ve69(0x1)
    0xe75: ve75 = NOT ve73
    0xe77: ve77 = MLOAD ve68_0
    0xe78: ve78 = AND ve77, ve75
    0xe7b: ve7b = MLOAD ve68_1
    0xe7c: ve7c = AND ve7b, ve73
    0xe7d: ve7d = OR ve7c, ve78
    0xe80: MSTORE ve68_1, ve7d
    0xe87: ve87 = ADD ve40, ve3c
    0xe8a: ve8a(0x40) = CONST 
    0xe8f: ve8f = MLOAD ve8a(0x40)
    0xe92: ve92 = SUB ve87, ve8f
    0xe94: ve94 = SHA3 ve8f, ve92
    0xe95: ve95(0xe0) = CONST 
    0xe97: ve97(0x2) = CONST 
    0xe99: ve99(0x100000000000000000000000000000000000000000000000000000000) = EXP ve97(0x2), ve95(0xe0)
    0xe9b: ve9b = DIV ve94, ve99(0x100000000000000000000000000000000000000000000000000000000)
    0xea0: vea0(0x40) = CONST 
    0xea2: vea2 = MLOAD vea0(0x40)
    0xea4: vea4(0xffffffff) = CONST 
    0xea9: vea9 = AND vea4(0xffffffff), ve9b
    0xeaa: veaa(0xe0) = CONST 
    0xeac: veac(0x2) = CONST 
    0xeae: veae(0x100000000000000000000000000000000000000000000000000000000) = EXP veac(0x2), veaa(0xe0)
    0xeaf: veaf = MUL veae(0x100000000000000000000000000000000000000000000000000000000), vea9
    0xeb1: MSTORE vea2, veaf
    0xeb2: veb2(0x4) = CONST 
    0xeb4: veb4 = ADD veb2(0x4), vea2
    0xeb7: veb7(0x1) = CONST 
    0xeb9: veb9(0xa0) = CONST 
    0xebb: vebb(0x2) = CONST 
    0xebd: vebd(0x10000000000000000000000000000000000000000) = EXP vebb(0x2), veb9(0xa0)
    0xebe: vebe(0xffffffffffffffffffffffffffffffffffffffff) = SUB vebd(0x10000000000000000000000000000000000000000), veb7(0x1)
    0xebf: vebf = AND vebe(0xffffffffffffffffffffffffffffffffffffffff), vd55arg4
    0xec0: vec0(0x1) = CONST 
    0xec2: vec2(0xa0) = CONST 
    0xec4: vec4(0x2) = CONST 
    0xec6: vec6(0x10000000000000000000000000000000000000000) = EXP vec4(0x2), vec2(0xa0)
    0xec7: vec7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vec6(0x10000000000000000000000000000000000000000), vec0(0x1)
    0xec8: vec8 = AND vec7(0xffffffffffffffffffffffffffffffffffffffff), vebf
    0xeca: MSTORE veb4, vec8
    0xecb: vecb(0x20) = CONST 
    0xecd: vecd = ADD vecb(0x20), veb4
    0xed0: MSTORE vecd, vd55arg2
    0xed1: ved1(0x20) = CONST 
    0xed3: ved3 = ADD ved1(0x20), vecd
    0xed6: ved6 = MLOAD vd55arg1
    0xed8: ved8(0x20) = CONST 
    0xeda: veda = ADD ved8(0x20), vd55arg1
    0xedf: vedf(0x0) = CONST 
    0x6326: v6326(0xee1) = CONST 
    0x6346: JUMP v6326(0xee1)

    Begin block 0xee1
    prev=[0xe68, 0xeea], succ=[0xeea, 0xef9]
    =================================
    0xee1_0x0: vee1_0 = PHI vedf(0x0), vef4
    0xee4: vee4 = LT vee1_0, ved6
    0xee5: vee5 = ISZERO vee4
    0xee6: vee6(0xef9) = CONST 
    0xee9: JUMPI vee6(0xef9), vee5

    Begin block 0xeea
    prev=[0xee1], succ=[0xee1]
    =================================
    0xeea_0x0: veea_0 = PHI vedf(0x0), vef4
    0xeec: veec = ADD veda, veea_0
    0xeed: veed = MLOAD veec
    0xef0: vef0 = ADD veea_0, ved3
    0xef1: MSTORE vef0, veed
    0xef2: vef2(0x20) = CONST 
    0xef4: vef4 = ADD vef2(0x20), veea_0
    0xef5: vef5(0xee1) = CONST 
    0xef8: JUMP vef5(0xee1)

    Begin block 0xef9
    prev=[0xee1], succ=[0xf0d, 0xf26]
    =================================
    0xf02: vf02 = ADD ved6, ved3
    0xf04: vf04(0x1f) = CONST 
    0xf06: vf06 = AND vf04(0x1f), ved6
    0xf08: vf08 = ISZERO vf06
    0xf09: vf09(0xf26) = CONST 
    0xf0c: JUMPI vf09(0xf26), vf08

    Begin block 0xf0d
    prev=[0xef9], succ=[0xf26]
    =================================
    0xf0f: vf0f = SUB vf02, vf06
    0xf11: vf11 = MLOAD vf0f
    0xf12: vf12(0x1) = CONST 
    0xf15: vf15(0x20) = CONST 
    0xf17: vf17 = SUB vf15(0x20), vf06
    0xf18: vf18(0x100) = CONST 
    0xf1b: vf1b = EXP vf18(0x100), vf17
    0xf1c: vf1c = SUB vf1b, vf12(0x1)
    0xf1d: vf1d = NOT vf1c
    0xf1e: vf1e = AND vf1d, vf11
    0xf20: MSTORE vf0f, vf1e
    0xf21: vf21(0x20) = CONST 
    0xf23: vf23 = ADD vf21(0x20), vf0f
    0x6d26: v6d26(0xf26) = CONST 
    0x6d46: JUMP v6d26(0xf26)

    Begin block 0xf26
    prev=[0xef9, 0xf0d], succ=[0xf43]
    =================================
    0xf26_0x1: vf26_1 = PHI vf02, vf23
    0xf2d: vf2d(0x0) = CONST 
    0xf2f: vf2f(0x40) = CONST 
    0xf31: vf31 = MLOAD vf2f(0x40)
    0xf34: vf34 = SUB vf26_1, vf31
    0xf38: vf38(0x8796) = CONST 
    0xf3b: vf3b = GAS 
    0xf3c: vf3c = SUB vf3b, vf38(0x8796)
    0xf3d: vf3d = CALL vf3c, ve36, ve37(0x0), vf31, vf34, vf31, vf2d(0x0)
    0x7726: v7726(0xf43) = CONST 
    0x7746: JUMP v7726(0xf43)

    Begin block 0xf43
    prev=[0xe25, 0xf26], succ=[0xfa4]
    =================================
    0xf45: vf45(0x1) = CONST 
    0xf47: vf47(0xa0) = CONST 
    0xf49: vf49(0x2) = CONST 
    0xf4b: vf4b(0x10000000000000000000000000000000000000000) = EXP vf49(0x2), vf47(0xa0)
    0xf4c: vf4c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf4b(0x10000000000000000000000000000000000000000), vf45(0x1)
    0xf4d: vf4d = AND vf4c(0xffffffffffffffffffffffffffffffffffffffff), vd55arg3
    0xf4f: vf4f(0x1) = CONST 
    0xf51: vf51(0xa0) = CONST 
    0xf53: vf53(0x2) = CONST 
    0xf55: vf55(0x10000000000000000000000000000000000000000) = EXP vf53(0x2), vf51(0xa0)
    0xf56: vf56(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf55(0x10000000000000000000000000000000000000000), vf4f(0x1)
    0xf57: vf57 = AND vf56(0xffffffffffffffffffffffffffffffffffffffff), vd55arg4
    0xf58: vf58(0x9bfafdc2ae8835972d7b64ef3f8f307165ac22ceffde4a742c52da5487f45fd1) = CONST 
    0xf7b: vf7b(0x40) = CONST 
    0xf7d: vf7d = MLOAD vf7b(0x40)
    0xf80: MSTORE vf7d, vd55arg2
    0xf81: vf81(0x40) = CONST 
    0xf83: vf83(0x20) = CONST 
    0xf86: vf86 = ADD vf7d, vf83(0x20)
    0xf89: MSTORE vf86, vf81(0x40)
    0xf8c: vf8c = ADD vf7d, vf81(0x40)
    0xf90: vf90 = MLOAD vd55arg1
    0xf92: MSTORE vf8c, vf90
    0xf93: vf93(0x20) = CONST 
    0xf95: vf95 = ADD vf93(0x20), vf8c
    0xf99: vf99 = MLOAD vd55arg1
    0xf9b: vf9b(0x20) = CONST 
    0xf9d: vf9d = ADD vf9b(0x20), vd55arg1
    0xfa2: vfa2(0x0) = CONST 
    0x8126: v8126(0xfa4) = CONST 
    0x8146: JUMP v8126(0xfa4)

    Begin block 0xfa4
    prev=[0xf43, 0xfad], succ=[0xfad, 0xfbc]
    =================================
    0xfa4_0x0: vfa4_0 = PHI vfa2(0x0), vfb7
    0xfa7: vfa7 = LT vfa4_0, vf99
    0xfa8: vfa8 = ISZERO vfa7
    0xfa9: vfa9(0xfbc) = CONST 
    0xfac: JUMPI vfa9(0xfbc), vfa8

    Begin block 0xfad
    prev=[0xfa4], succ=[0xfa4]
    =================================
    0xfad_0x0: vfad_0 = PHI vfa2(0x0), vfb7
    0xfaf: vfaf = ADD vf9d, vfad_0
    0xfb0: vfb0 = MLOAD vfaf
    0xfb3: vfb3 = ADD vfad_0, vf95
    0xfb4: MSTORE vfb3, vfb0
    0xfb5: vfb5(0x20) = CONST 
    0xfb7: vfb7 = ADD vfb5(0x20), vfad_0
    0xfb8: vfb8(0xfa4) = CONST 
    0xfbb: JUMP vfb8(0xfa4)

    Begin block 0xfbc
    prev=[0xfa4], succ=[0xfd0, 0xfe9]
    =================================
    0xfc5: vfc5 = ADD vf99, vf95
    0xfc7: vfc7(0x1f) = CONST 
    0xfc9: vfc9 = AND vfc7(0x1f), vf99
    0xfcb: vfcb = ISZERO vfc9
    0xfcc: vfcc(0xfe9) = CONST 
    0xfcf: JUMPI vfcc(0xfe9), vfcb

    Begin block 0xfd0
    prev=[0xfbc], succ=[0xfe9]
    =================================
    0xfd2: vfd2 = SUB vfc5, vfc9
    0xfd4: vfd4 = MLOAD vfd2
    0xfd5: vfd5(0x1) = CONST 
    0xfd8: vfd8(0x20) = CONST 
    0xfda: vfda = SUB vfd8(0x20), vfc9
    0xfdb: vfdb(0x100) = CONST 
    0xfde: vfde = EXP vfdb(0x100), vfda
    0xfdf: vfdf = SUB vfde, vfd5(0x1)
    0xfe0: vfe0 = NOT vfdf
    0xfe1: vfe1 = AND vfe0, vfd4
    0xfe3: MSTORE vfd2, vfe1
    0xfe4: vfe4(0x20) = CONST 
    0xfe6: vfe6 = ADD vfe4(0x20), vfd2
    0x8b26: v8b26(0xfe9) = CONST 
    0x8b46: JUMP v8b26(0xfe9)

    Begin block 0xfe9
    prev=[0xfbc, 0xfd0], succ=[]
    =================================
    0xfe9_0x1: vfe9_1 = PHI vfc5, vfe6
    0xff0: vff0(0x40) = CONST 
    0xff2: vff2 = MLOAD vff0(0x40)
    0xff5: vff5 = SUB vfe9_1, vff2
    0xff7: LOG3 vff2, vff5, vf58(0x9bfafdc2ae8835972d7b64ef3f8f307165ac22ceffde4a742c52da5487f45fd1), vf57, vf4d
    0xff9: vff9(0x1) = CONST 
    0x1003: RETURNPRIVATE vd55arg5, vff9(0x1)

}

