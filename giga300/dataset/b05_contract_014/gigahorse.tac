// ---- Gigahorse recovered facts ----
// Contract: b05_contract_014
// Public functions (27):
//   accountLevelsAddr()  [0xf3412942]
//   admin()  [0xf851a440]
//   amountFilled(address,uint256,address,uint256,uint256,uint256,address,uint8,bytes32,bytes32)  [0x46be96c3]
//   availableVolume(address,uint256,address,uint256,uint256,uint256,address,uint8,bytes32,bytes32)  [0xfb6e155f]
//   balanceOf(address,address)  [0xf7888aec]
//   cancelOrder(address,uint256,address,uint256,uint256,uint256,uint8,bytes32,bytes32)  [0x278b8c0e]
//   changeAccountLevelsAddr(address)  [0xe8f6bc2e]
//   changeAdmin(address)  [0x8f283970]
//   changeFeeAccount(address)  [0x71ffcb16]
//   changeFeeMake(uint256)  [0x54d03b5c]
//   changeFeeRebate(uint256)  [0x5e1d7ae4]
//   changeFeeTake(uint256)  [0x8823a9c0]
//   deposit()  [0xd0e30db0]
//   depositToken(address,uint256)  [0x338b5dea]
//   fallback()  [0x00000000]
//   feeAccount()  [0x65e17c9d]
//   feeMake()  [0x57786394]
//   feeRebate()  [0x731c2f81]
//   feeTake()  [0xc281309e]
//   order(address,uint256,address,uint256,uint256,uint256)  [0xb927666]
//   orderFills(address,bytes32)  [0x19774d43]
//   orders(address,bytes32)  [0xbb5f4629]
//   testTrade(address,uint256,address,uint256,uint256,uint256,address,uint8,bytes32,bytes32,uint256,address)  [0x6c86888b]
//   tokens(address,address)  [0x508493bc]
//   trade(address,uint256,address,uint256,uint256,uint256,address,uint8,bytes32,bytes32,uint256)  [0xa19b14a]
//   withdraw(uint256)  [0x2e1a7d4d]
//   withdrawToken(address,uint256)  [0x9e281a98]
// Storage (10 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => bool))   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (10):
//   cancelOrder(address,uint256,address,uint256,uint256,uint256,uint8,bytes32,bytes32) guarded by 0x7
//   changeAccountLevelsAddr(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   changeAdmin(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   changeFeeAccount(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   changeFeeMake(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   changeFeeRebate(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   changeFeeTake(uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   trade(address,uint256,address,uint256,uint256,uint256,address,uint8,bytes32,bytes32,uint256) guarded by 0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8
//   trade(address,uint256,address,uint256,uint256,uint256,address,uint8,bytes32,bytes32,uint256) guarded by 0x6
//   withdraw(uint256) guarded by 0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8
//   withdrawToken(address,uint256) guarded by 0x6
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x4121c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x3041c: v3041c(0x4121c) = CONST 
    0x3043c: JUMPI v3041c(0x4121c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x41c1c]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0xa19b14a) = CONST 
    0x3b: v3b = EQ v34, v35(0xa19b14a)
    0x30e1c: v30e1c(0x41c1c) = CONST 
    0x30e3c: JUMPI v30e1c(0x41c1c), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x4261c]
    =================================
    0x41: v41(0xb927666) = CONST 
    0x46: v46 = EQ v41(0xb927666), v34
    0x3181c: v3181c(0x4261c) = CONST 
    0x3183c: JUMPI v3181c(0x4261c), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x4301c]
    =================================
    0x4c: v4c(0x19774d43) = CONST 
    0x51: v51 = EQ v4c(0x19774d43), v34
    0x3221c: v3221c(0x4301c) = CONST 
    0x3223c: JUMPI v3221c(0x4301c), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x43a1c]
    =================================
    0x57: v57(0x278b8c0e) = CONST 
    0x5c: v5c = EQ v57(0x278b8c0e), v34
    0x32c1c: v32c1c(0x43a1c) = CONST 
    0x32c3c: JUMPI v32c1c(0x43a1c), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x4441c]
    =================================
    0x62: v62(0x2e1a7d4d) = CONST 
    0x67: v67 = EQ v62(0x2e1a7d4d), v34
    0x3361c: v3361c(0x4441c) = CONST 
    0x3363c: JUMPI v3361c(0x4441c), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x44e1c]
    =================================
    0x6d: v6d(0x338b5dea) = CONST 
    0x72: v72 = EQ v6d(0x338b5dea), v34
    0x3401c: v3401c(0x44e1c) = CONST 
    0x3403c: JUMPI v3401c(0x44e1c), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x4581c]
    =================================
    0x78: v78(0x46be96c3) = CONST 
    0x7d: v7d = EQ v78(0x46be96c3), v34
    0x34a1c: v34a1c(0x4581c) = CONST 
    0x34a3c: JUMPI v34a1c(0x4581c), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x4621c]
    =================================
    0x83: v83(0x508493bc) = CONST 
    0x88: v88 = EQ v83(0x508493bc), v34
    0x3541c: v3541c(0x4621c) = CONST 
    0x3543c: JUMPI v3541c(0x4621c), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x46c1c]
    =================================
    0x8e: v8e(0x54d03b5c) = CONST 
    0x93: v93 = EQ v8e(0x54d03b5c), v34
    0x35e1c: v35e1c(0x46c1c) = CONST 
    0x35e3c: JUMPI v35e1c(0x46c1c), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x4761c]
    =================================
    0x99: v99(0x57786394) = CONST 
    0x9e: v9e = EQ v99(0x57786394), v34
    0x3681c: v3681c(0x4761c) = CONST 
    0x3683c: JUMPI v3681c(0x4761c), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x4801c]
    =================================
    0xa4: va4(0x5e1d7ae4) = CONST 
    0xa9: va9 = EQ va4(0x5e1d7ae4), v34
    0x3721c: v3721c(0x4801c) = CONST 
    0x3723c: JUMPI v3721c(0x4801c), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x48a1c]
    =================================
    0xaf: vaf(0x65e17c9d) = CONST 
    0xb4: vb4 = EQ vaf(0x65e17c9d), v34
    0x37c1c: v37c1c(0x48a1c) = CONST 
    0x37c3c: JUMPI v37c1c(0x48a1c), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x4941c]
    =================================
    0xba: vba(0x6c86888b) = CONST 
    0xbf: vbf = EQ vba(0x6c86888b), v34
    0x3861c: v3861c(0x4941c) = CONST 
    0x3863c: JUMPI v3861c(0x4941c), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x49e1c]
    =================================
    0xc5: vc5(0x71ffcb16) = CONST 
    0xca: vca = EQ vc5(0x71ffcb16), v34
    0x3901c: v3901c(0x49e1c) = CONST 
    0x3903c: JUMPI v3901c(0x49e1c), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x4a81c]
    =================================
    0xd0: vd0(0x731c2f81) = CONST 
    0xd5: vd5 = EQ vd0(0x731c2f81), v34
    0x39a1c: v39a1c(0x4a81c) = CONST 
    0x39a3c: JUMPI v39a1c(0x4a81c), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x4b21c]
    =================================
    0xdb: vdb(0x8823a9c0) = CONST 
    0xe0: ve0 = EQ vdb(0x8823a9c0), v34
    0x3a41c: v3a41c(0x4b21c) = CONST 
    0x3a43c: JUMPI v3a41c(0x4b21c), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x4bc1c]
    =================================
    0xe6: ve6(0x8f283970) = CONST 
    0xeb: veb = EQ ve6(0x8f283970), v34
    0x3ae1c: v3ae1c(0x4bc1c) = CONST 
    0x3ae3c: JUMPI v3ae1c(0x4bc1c), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x4c61c]
    =================================
    0xf1: vf1(0x9e281a98) = CONST 
    0xf6: vf6 = EQ vf1(0x9e281a98), v34
    0x3b81c: v3b81c(0x4c61c) = CONST 
    0x3b83c: JUMPI v3b81c(0x4c61c), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x4d01c]
    =================================
    0xfc: vfc(0xbb5f4629) = CONST 
    0x101: v101 = EQ vfc(0xbb5f4629), v34
    0x3c21c: v3c21c(0x4d01c) = CONST 
    0x3c23c: JUMPI v3c21c(0x4d01c), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x4da1c]
    =================================
    0x107: v107(0xc281309e) = CONST 
    0x10c: v10c = EQ v107(0xc281309e), v34
    0x3cc1c: v3cc1c(0x4da1c) = CONST 
    0x3cc3c: JUMPI v3cc1c(0x4da1c), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x4e41c]
    =================================
    0x112: v112(0xd0e30db0) = CONST 
    0x117: v117 = EQ v112(0xd0e30db0), v34
    0x3d61c: v3d61c(0x4e41c) = CONST 
    0x3d63c: JUMPI v3d61c(0x4e41c), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x4ee1c]
    =================================
    0x11d: v11d(0xe8f6bc2e) = CONST 
    0x122: v122 = EQ v11d(0xe8f6bc2e), v34
    0x3e01c: v3e01c(0x4ee1c) = CONST 
    0x3e03c: JUMPI v3e01c(0x4ee1c), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x4f81c]
    =================================
    0x128: v128(0xf3412942) = CONST 
    0x12d: v12d = EQ v128(0xf3412942), v34
    0x3ea1c: v3ea1c(0x4f81c) = CONST 
    0x3ea3c: JUMPI v3ea1c(0x4f81c), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x5021c]
    =================================
    0x133: v133(0xf7888aec) = CONST 
    0x138: v138 = EQ v133(0xf7888aec), v34
    0x3f41c: v3f41c(0x5021c) = CONST 
    0x3f43c: JUMPI v3f41c(0x5021c), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x148, 0x50c1c]
    =================================
    0x13e: v13e(0xf851a440) = CONST 
    0x143: v143 = EQ v13e(0xf851a440), v34
    0x3fe1c: v3fe1c(0x50c1c) = CONST 
    0x3fe3c: JUMPI v3fe1c(0x50c1c), v143

    Begin block 0x148
    prev=[0x13d], succ=[0x4121c, 0x5161c]
    =================================
    0x149: v149(0xfb6e155f) = CONST 
    0x14e: v14e = EQ v149(0xfb6e155f), v34
    0x4081c: v4081c(0x5161c) = CONST 
    0x4083c: JUMPI v4081c(0x5161c), v14e

    Begin block 0x4121c
    prev=[0x0, 0x148], succ=[]
    =================================
    0x4123c: v4123c(0x153) = CONST 
    0x4125c: CALLPRIVATE v4123c(0x153)

    Begin block 0x5161c
    prev=[0x148], succ=[]
    =================================
    0x5163c: v5163c(0x539) = CONST 
    0x5165c: CALLPRIVATE v5163c(0x539)

    Begin block 0x50c1c
    prev=[0x13d], succ=[]
    =================================
    0x50c3c: v50c3c(0x524) = CONST 
    0x50c5c: CALLPRIVATE v50c3c(0x524)

    Begin block 0x5021c
    prev=[0x132], succ=[]
    =================================
    0x5023c: v5023c(0x4fd) = CONST 
    0x5025c: CALLPRIVATE v5023c(0x4fd)

    Begin block 0x4f81c
    prev=[0x127], succ=[]
    =================================
    0x4f83c: v4f83c(0x4e8) = CONST 
    0x4f85c: CALLPRIVATE v4f83c(0x4e8)

    Begin block 0x4ee1c
    prev=[0x11c], succ=[]
    =================================
    0x4ee3c: v4ee3c(0x4c7) = CONST 
    0x4ee5c: CALLPRIVATE v4ee3c(0x4c7)

    Begin block 0x4e41c
    prev=[0x111], succ=[]
    =================================
    0x4e43c: v4e43c(0x4bf) = CONST 
    0x4e45c: CALLPRIVATE v4e43c(0x4bf)

    Begin block 0x4da1c
    prev=[0x106], succ=[]
    =================================
    0x4da3c: v4da3c(0x4aa) = CONST 
    0x4da5c: CALLPRIVATE v4da3c(0x4aa)

    Begin block 0x4d01c
    prev=[0xfb], succ=[]
    =================================
    0x4d03c: v4d03c(0x486) = CONST 
    0x4d05c: CALLPRIVATE v4d03c(0x486)

    Begin block 0x4c61c
    prev=[0xf0], succ=[]
    =================================
    0x4c63c: v4c63c(0x462) = CONST 
    0x4c65c: CALLPRIVATE v4c63c(0x462)

    Begin block 0x4bc1c
    prev=[0xe5], succ=[]
    =================================
    0x4bc3c: v4bc3c(0x441) = CONST 
    0x4bc5c: CALLPRIVATE v4bc3c(0x441)

    Begin block 0x4b21c
    prev=[0xda], succ=[]
    =================================
    0x4b23c: v4b23c(0x429) = CONST 
    0x4b25c: CALLPRIVATE v4b23c(0x429)

    Begin block 0x4a81c
    prev=[0xcf], succ=[]
    =================================
    0x4a83c: v4a83c(0x414) = CONST 
    0x4a85c: CALLPRIVATE v4a83c(0x414)

    Begin block 0x49e1c
    prev=[0xc4], succ=[]
    =================================
    0x49e3c: v49e3c(0x3f3) = CONST 
    0x49e5c: CALLPRIVATE v49e3c(0x3f3)

    Begin block 0x4941c
    prev=[0xb9], succ=[]
    =================================
    0x4943c: v4943c(0x385) = CONST 
    0x4945c: CALLPRIVATE v4943c(0x385)

    Begin block 0x48a1c
    prev=[0xae], succ=[]
    =================================
    0x48a3c: v48a3c(0x354) = CONST 
    0x48a5c: CALLPRIVATE v48a3c(0x354)

    Begin block 0x4801c
    prev=[0xa3], succ=[]
    =================================
    0x4803c: v4803c(0x33c) = CONST 
    0x4805c: CALLPRIVATE v4803c(0x33c)

    Begin block 0x4761c
    prev=[0x98], succ=[]
    =================================
    0x4763c: v4763c(0x327) = CONST 
    0x4765c: CALLPRIVATE v4763c(0x327)

    Begin block 0x46c1c
    prev=[0x8d], succ=[]
    =================================
    0x46c3c: v46c3c(0x30f) = CONST 
    0x46c5c: CALLPRIVATE v46c3c(0x30f)

    Begin block 0x4621c
    prev=[0x82], succ=[]
    =================================
    0x4623c: v4623c(0x2e8) = CONST 
    0x4625c: CALLPRIVATE v4623c(0x2e8)

    Begin block 0x4581c
    prev=[0x77], succ=[]
    =================================
    0x4583c: v4583c(0x29d) = CONST 
    0x4585c: CALLPRIVATE v4583c(0x29d)

    Begin block 0x44e1c
    prev=[0x6c], succ=[]
    =================================
    0x44e3c: v44e3c(0x279) = CONST 
    0x44e5c: CALLPRIVATE v44e3c(0x279)

    Begin block 0x4441c
    prev=[0x61], succ=[]
    =================================
    0x4443c: v4443c(0x261) = CONST 
    0x4445c: CALLPRIVATE v4443c(0x261)

    Begin block 0x43a1c
    prev=[0x56], succ=[]
    =================================
    0x43a3c: v43a3c(0x220) = CONST 
    0x43a5c: CALLPRIVATE v43a3c(0x220)

    Begin block 0x4301c
    prev=[0x4b], succ=[]
    =================================
    0x4303c: v4303c(0x1ea) = CONST 
    0x4305c: CALLPRIVATE v4303c(0x1ea)

    Begin block 0x4261c
    prev=[0x40], succ=[]
    =================================
    0x4263c: v4263c(0x1b6) = CONST 
    0x4265c: CALLPRIVATE v4263c(0x1b6)

    Begin block 0x41c1c
    prev=[0xd], succ=[]
    =================================
    0x41c3c: v41c3c(0x165) = CONST 
    0x41c5c: CALLPRIVATE v41c3c(0x165)

}

function 0x1337(v1337arg0, v1337arg1, v1337arg2, v1337arg3, v1337arg4, v1337arg5, v1337arg6, v1337arg7, v1337arg8, v1337arg9, v1337arga) private {
    Begin block 0x1337
    prev=[], succ=[0x13af, 0x13b8]
    =================================
    0x1338: v1338(0x40) = CONST 
    0x133b: v133b = MLOAD v1338(0x40)
    0x133c: v133c(0x1000000000000000000000000) = CONST 
    0x134a: v134a = ADDRESS 
    0x134c: v134c = MUL v133c(0x1000000000000000000000000), v134a
    0x134e: MSTORE v133b, v134c
    0x134f: v134f(0x1) = CONST 
    0x1351: v1351(0xa0) = CONST 
    0x1353: v1353(0x2) = CONST 
    0x1355: v1355(0x10000000000000000000000000000000000000000) = EXP v1353(0x2), v1351(0xa0)
    0x1356: v1356(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1355(0x10000000000000000000000000000000000000000), v134f(0x1)
    0x1359: v1359 = AND v1337arg9, v1356(0xffffffffffffffffffffffffffffffffffffffff)
    0x135b: v135b = MUL v133c(0x1000000000000000000000000), v1359
    0x135c: v135c(0x14) = CONST 
    0x135f: v135f = ADD v133b, v135c(0x14)
    0x1360: MSTORE v135f, v135b
    0x1361: v1361(0x28) = CONST 
    0x1364: v1364 = ADD v133b, v1361(0x28)
    0x1367: MSTORE v1364, v1337arg8
    0x1369: v1369 = AND v1337arg7, v1356(0xffffffffffffffffffffffffffffffffffffffff)
    0x136a: v136a = MUL v1369, v133c(0x1000000000000000000000000)
    0x136b: v136b(0x48) = CONST 
    0x136e: v136e = ADD v133b, v136b(0x48)
    0x136f: MSTORE v136e, v136a
    0x1370: v1370(0x5c) = CONST 
    0x1373: v1373 = ADD v133b, v1370(0x5c)
    0x1376: MSTORE v1373, v1337arg6
    0x1377: v1377(0x7c) = CONST 
    0x137a: v137a = ADD v133b, v1377(0x7c)
    0x137d: MSTORE v137a, v1337arg5
    0x137e: v137e(0x9c) = CONST 
    0x1381: v1381 = ADD v133b, v137e(0x9c)
    0x1384: MSTORE v1381, v1337arg4
    0x1386: v1386 = MLOAD v1338(0x40)
    0x1387: v1387(0x0) = CONST 
    0x1390: v1390(0x2) = CONST 
    0x1393: v1393(0xbc) = CONST 
    0x1397: v1397 = ADD v133b, v1393(0xbc)
    0x1399: v1399(0x20) = CONST 
    0x13a1: v13a1 = SUB v133b, v1386
    0x13a2: v13a2 = ADD v13a1, v1393(0xbc)
    0x13a6: v13a6 = GAS 
    0x13a7: v13a7 = CALL v13a6, v1390(0x2), v1387(0x0), v1386, v13a2, v1386, v1399(0x20)
    0x13a8: v13a8 = ISZERO v13a7
    0x13aa: v13aa = ISZERO v13a8
    0x13ab: v13ab(0x13b8) = CONST 
    0x13ae: JUMPI v13ab(0x13b8), v13aa

    Begin block 0x13af
    prev=[0x1337], succ=[]
    =================================
    0x13af: v13af = RETURNDATASIZE 
    0x13b0: v13b0(0x0) = CONST 
    0x13b3: RETURNDATACOPY v13b0(0x0), v13b0(0x0), v13af
    0x13b4: v13b4 = RETURNDATASIZE 
    0x13b5: v13b5(0x0) = CONST 
    0x13b7: REVERT v13b5(0x0), v13b4

    Begin block 0x13b8
    prev=[0x1337], succ=[0x13c9, 0x13cd]
    =================================
    0x13bc: v13bc(0x40) = CONST 
    0x13be: v13be = MLOAD v13bc(0x40)
    0x13bf: v13bf = RETURNDATASIZE 
    0x13c0: v13c0(0x20) = CONST 
    0x13c3: v13c3 = LT v13bf, v13c0(0x20)
    0x13c4: v13c4 = ISZERO v13c3
    0x13c5: v13c5(0x13cd) = CONST 
    0x13c8: JUMPI v13c5(0x13cd), v13c4

    Begin block 0x13c9
    prev=[0x13b8], succ=[]
    =================================
    0x13c9: v13c9(0x0) = CONST 
    0x13cc: REVERT v13c9(0x0), v13c9(0x0)

    Begin block 0x13cd
    prev=[0x13b8], succ=[0x13ff, 0x14ad]
    =================================
    0x13cf: v13cf = MLOAD v13be
    0x13d0: v13d0(0x1) = CONST 
    0x13d2: v13d2(0xa0) = CONST 
    0x13d4: v13d4(0x2) = CONST 
    0x13d6: v13d6(0x10000000000000000000000000000000000000000) = EXP v13d4(0x2), v13d2(0xa0)
    0x13d7: v13d7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13d6(0x10000000000000000000000000000000000000000), v13d0(0x1)
    0x13d9: v13d9 = AND v1337arg3, v13d7(0xffffffffffffffffffffffffffffffffffffffff)
    0x13da: v13da(0x0) = CONST 
    0x13de: MSTORE v13da(0x0), v13d9
    0x13df: v13df(0x7) = CONST 
    0x13e1: v13e1(0x20) = CONST 
    0x13e5: MSTORE v13e1(0x20), v13df(0x7)
    0x13e6: v13e6(0x40) = CONST 
    0x13ea: v13ea = SHA3 v13da(0x0), v13e6(0x40)
    0x13ed: MSTORE v13da(0x0), v13cf
    0x13f0: MSTORE v13e1(0x20), v13ea
    0x13f2: v13f2 = SHA3 v13da(0x0), v13e6(0x40)
    0x13f3: v13f3 = SLOAD v13f2
    0x13f7: v13f7(0xff) = CONST 
    0x13f9: v13f9 = AND v13f7(0xff), v13f3
    0x13fb: v13fb(0x14ad) = CONST 
    0x13fe: JUMPI v13fb(0x14ad), v13f9

    Begin block 0x13ff
    prev=[0x13cd], succ=[0x148f, 0x1498]
    =================================
    0x1400: v1400(0x40) = CONST 
    0x1403: v1403 = MLOAD v1400(0x40)
    0x1404: v1404(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000) = CONST 
    0x1426: MSTORE v1403, v1404(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000)
    0x1427: v1427(0x1c) = CONST 
    0x142a: v142a = ADD v1403, v1427(0x1c)
    0x142d: MSTORE v142a, v13cf
    0x142f: v142f = MLOAD v1400(0x40)
    0x1433: v1433 = SUB v1403, v142f
    0x1434: v1434(0x3c) = CONST 
    0x1436: v1436 = ADD v1434(0x3c), v1433
    0x1438: v1438 = SHA3 v142f, v1436
    0x1439: v1439(0x0) = CONST 
    0x143d: MSTORE v142f, v1439(0x0)
    0x143e: v143e(0x20) = CONST 
    0x1442: v1442 = ADD v143e(0x20), v142f
    0x1445: MSTORE v1400(0x40), v1442
    0x1449: MSTORE v1442, v1438
    0x144a: v144a(0xff) = CONST 
    0x144d: v144d = AND v1337arg2, v144a(0xff)
    0x1450: v1450 = ADD v1400(0x40), v142f
    0x1451: MSTORE v1450, v144d
    0x1452: v1452(0x60) = CONST 
    0x1455: v1455 = ADD v142f, v1452(0x60)
    0x1458: MSTORE v1455, v1337arg1
    0x1459: v1459(0x80) = CONST 
    0x145c: v145c = ADD v142f, v1459(0x80)
    0x145f: MSTORE v145c, v1337arg0
    0x1461: v1461 = MLOAD v1400(0x40)
    0x1462: v1462(0x1) = CONST 
    0x1464: v1464(0xa0) = CONST 
    0x1466: v1466(0x2) = CONST 
    0x1468: v1468(0x10000000000000000000000000000000000000000) = EXP v1466(0x2), v1464(0xa0)
    0x1469: v1469(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1468(0x10000000000000000000000000000000000000000), v1462(0x1)
    0x146b: v146b = AND v1337arg3, v1469(0xffffffffffffffffffffffffffffffffffffffff)
    0x146d: v146d(0x1) = CONST 
    0x1470: v1470(0xa0) = CONST 
    0x1474: v1474 = ADD v142f, v1470(0xa0)
    0x1477: v1477(0x1f) = CONST 
    0x1479: v1479(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v1477(0x1f)
    0x147b: v147b = ADD v1461, v1479(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x1480: v1480 = SUB v142f, v1461
    0x1483: v1483 = ADD v1470(0xa0), v1480
    0x1486: v1486 = GAS 
    0x1487: v1487 = CALL v1486, v146d(0x1), v1439(0x0), v1461, v1483, v147b, v143e(0x20)
    0x1488: v1488 = ISZERO v1487
    0x148a: v148a = ISZERO v1488
    0x148b: v148b(0x1498) = CONST 
    0x148e: JUMPI v148b(0x1498), v148a

    Begin block 0x148f
    prev=[0x13ff], succ=[]
    =================================
    0x148f: v148f = RETURNDATASIZE 
    0x1490: v1490(0x0) = CONST 
    0x1493: RETURNDATACOPY v1490(0x0), v1490(0x0), v148f
    0x1494: v1494 = RETURNDATASIZE 
    0x1495: v1495(0x0) = CONST 
    0x1497: REVERT v1495(0x0), v1494

    Begin block 0x1498
    prev=[0x13ff], succ=[0x14ad]
    =================================
    0x149c: v149c(0x20) = CONST 
    0x149e: v149e(0x40) = CONST 
    0x14a0: v14a0 = MLOAD v149e(0x40)
    0x14a1: v14a1 = SUB v14a0, v149c(0x20)
    0x14a2: v14a2 = MLOAD v14a1
    0x14a3: v14a3(0x1) = CONST 
    0x14a5: v14a5(0xa0) = CONST 
    0x14a7: v14a7(0x2) = CONST 
    0x14a9: v14a9(0x10000000000000000000000000000000000000000) = EXP v14a7(0x2), v14a5(0xa0)
    0x14aa: v14aa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14a9(0x10000000000000000000000000000000000000000), v14a3(0x1)
    0x14ab: v14ab = AND v14aa(0xffffffffffffffffffffffffffffffffffffffff), v14a2
    0x14ac: v14ac = EQ v14ab, v146b
    0x81f8: v81f8(0x14ad) = CONST 
    0x8218: JUMP v81f8(0x14ad)

    Begin block 0x14ad
    prev=[0x13cd, 0x1498], succ=[0x14b4, 0x14b9]
    =================================
    0x14ad_0x0: v14ad_0 = PHI v13f9, v14ac
    0x14af: v14af = ISZERO v14ad_0
    0x14b0: v14b0(0x14b9) = CONST 
    0x14b3: JUMPI v14b0(0x14b9), v14af

    Begin block 0x14b4
    prev=[0x14ad], succ=[0x14b9]
    =================================
    0x14b6: v14b6 = NUMBER 
    0x14b7: v14b7 = GT v14b6, v1337arg5
    0x14b8: v14b8 = ISZERO v14b7
    0x8bf8: v8bf8(0x14b9) = CONST 
    0x8c18: JUMP v8bf8(0x14b9)

    Begin block 0x14b9
    prev=[0x14ad, 0x14b4], succ=[0x14c0, 0x14c8]
    =================================
    0x14b9_0x0: v14b9_0 = PHI v13f9, v14ac, v14b8
    0x14ba: v14ba = ISZERO v14b9_0
    0x14bb: v14bb = ISZERO v14ba
    0x14bc: v14bc(0x14c8) = CONST 
    0x14bf: JUMPI v14bc(0x14c8), v14bb

    Begin block 0x14c0
    prev=[0x14b9], succ=[0x180cb]
    =================================
    0x14c0: v14c0(0x0) = CONST 
    0x14c4: v14c4(0x180cb) = CONST 
    0x14c7: JUMP v14c4(0x180cb)

    Begin block 0x180cb
    prev=[0x14c0], succ=[]
    =================================
    0x180db: RETURNPRIVATE v1337arga, v14c0(0x0)

    Begin block 0x14c8
    prev=[0x14b9], succ=[0x14f7]
    =================================
    0x14c9: v14c9(0x1) = CONST 
    0x14cb: v14cb(0xa0) = CONST 
    0x14cd: v14cd(0x2) = CONST 
    0x14cf: v14cf(0x10000000000000000000000000000000000000000) = EXP v14cd(0x2), v14cb(0xa0)
    0x14d0: v14d0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14cf(0x10000000000000000000000000000000000000000), v14c9(0x1)
    0x14d2: v14d2 = AND v1337arg3, v14d0(0xffffffffffffffffffffffffffffffffffffffff)
    0x14d3: v14d3(0x0) = CONST 
    0x14d7: MSTORE v14d3(0x0), v14d2
    0x14d8: v14d8(0x8) = CONST 
    0x14da: v14da(0x20) = CONST 
    0x14de: MSTORE v14da(0x20), v14d8(0x8)
    0x14df: v14df(0x40) = CONST 
    0x14e3: v14e3 = SHA3 v14d3(0x0), v14df(0x40)
    0x14e6: MSTORE v14d3(0x0), v13cf
    0x14e9: MSTORE v14da(0x20), v14e3
    0x14eb: v14eb = SHA3 v14d3(0x0), v14df(0x40)
    0x14ec: v14ec = SLOAD v14eb
    0x14ed: v14ed(0x14f7) = CONST 
    0x14f3: v14f3(0x185f) = CONST 
    0x14f6: v14f6_0 = CALLPRIVATE v14f3(0x185f), v14ec, v1337arg8, v14ed(0x14f7)

    Begin block 0x14f7
    prev=[0x14c8], succ=[0x152c]
    =================================
    0x14f8: v14f8(0x1) = CONST 
    0x14fa: v14fa(0xa0) = CONST 
    0x14fc: v14fc(0x2) = CONST 
    0x14fe: v14fe(0x10000000000000000000000000000000000000000) = EXP v14fc(0x2), v14fa(0xa0)
    0x14ff: v14ff(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14fe(0x10000000000000000000000000000000000000000), v14f8(0x1)
    0x1502: v1502 = AND v1337arg7, v14ff(0xffffffffffffffffffffffffffffffffffffffff)
    0x1503: v1503(0x0) = CONST 
    0x1507: MSTORE v1503(0x0), v1502
    0x1508: v1508(0x6) = CONST 
    0x150a: v150a(0x20) = CONST 
    0x150e: MSTORE v150a(0x20), v1508(0x6)
    0x150f: v150f(0x40) = CONST 
    0x1513: v1513 = SHA3 v1503(0x0), v150f(0x40)
    0x1516: v1516 = AND v1337arg3, v14ff(0xffffffffffffffffffffffffffffffffffffffff)
    0x1518: MSTORE v1503(0x0), v1516
    0x151b: MSTORE v150a(0x20), v1513
    0x151c: v151c = SHA3 v1503(0x0), v150f(0x40)
    0x151d: v151d = SLOAD v151c
    0x1523: v1523(0x152c) = CONST 
    0x1528: v1528(0x1873) = CONST 
    0x152b: v152b_0 = CALLPRIVATE v1528(0x1873), v1337arg8, v151d, v1523(0x152c)

    Begin block 0x152c
    prev=[0x14f7], succ=[0x1534, 0x1535]
    =================================
    0x152e: v152e = ISZERO v1337arg6
    0x152f: v152f = ISZERO v152e
    0x1530: v1530(0x1535) = CONST 
    0x1533: JUMPI v1530(0x1535), v152f

    Begin block 0x1534
    prev=[0x152c], succ=[]
    =================================
    0x1534: THROW 

    Begin block 0x1535
    prev=[0x152c], succ=[0x1541, 0x1548]
    =================================
    0x1536: v1536 = DIV v152b_0, v1337arg6
    0x153b: v153b = LT v14f6_0, v1536
    0x153c: v153c = ISZERO v153b
    0x153d: v153d(0x1548) = CONST 
    0x1540: JUMPI v153d(0x1548), v153c

    Begin block 0x1541
    prev=[0x1535], succ=[0x180fb]
    =================================
    0x1544: v1544(0x180fb) = CONST 
    0x1547: JUMP v1544(0x180fb)

    Begin block 0x180fb
    prev=[0x1541], succ=[]
    =================================
    0x1810b: RETURNPRIVATE v1337arga, v14f6_0

    Begin block 0x1548
    prev=[0x1535], succ=[0x181ee]
    =================================
    0x95f8: v95f8(0x181ee) = CONST 
    0x9618: JUMP v95f8(0x181ee)

    Begin block 0x181ee
    prev=[0x1548], succ=[]
    =================================
    0x181fe: RETURNPRIVATE v1337arga, v1536

}

function fallback()() public {
    Begin block 0x153
    prev=[], succ=[0x15b, 0x15f]
    =================================
    0x154: v154 = CALLVALUE 
    0x156: v156 = ISZERO v154
    0x157: v157(0x15f) = CONST 
    0x15a: JUMPI v157(0x15f), v156

    Begin block 0x15b
    prev=[0x153], succ=[]
    =================================
    0x15b: v15b(0x0) = CONST 
    0x15e: REVERT v15b(0x0), v15b(0x0)

    Begin block 0x15f
    prev=[0x153], succ=[]
    =================================
    0x161: v161(0x0) = CONST 
    0x164: REVERT v161(0x0), v161(0x0)

}

function 0x155d(v155darg0, v155darg1, v155darg2) private {
    Begin block 0x155d
    prev=[], succ=[0x15750x155d, 0x15700x155d]
    =================================
    0x155e: v155e(0x0) = CONST 
    0x1562: v1562 = ADD v155darg0, v155darg1
    0x1563: v1563(0x1812b) = CONST 
    0x1568: v1568 = LT v1562, v155darg1
    0x156a: v156a = ISZERO v1568
    0x156c: v156c(0x1575) = CONST 
    0x156f: JUMPI v156c(0x1575), v1568

    Begin block 0x15750x155d
    prev=[0x155d, 0x15700x155d], succ=[0x18920x155d]
    =================================
    0x15760x155d: v155d1576(0x1892) = CONST 
    0x15790x155d: JUMP v155d1576(0x1892)

    Begin block 0x18920x155d
    prev=[0x15750x155d], succ=[0x189a0x155d, 0x189e0x155d]
    =================================
    0x18920x155d_0x0: v1892155d_0 = PHI v156a, v155d1574
    0x18940x155d: v155d1894 = ISZERO v1892155d_0
    0x18950x155d: v155d1895 = ISZERO v155d1894
    0x18960x155d: v155d1896(0x189e) = CONST 
    0x18990x155d: JUMPI v155d1896(0x189e), v155d1895

    Begin block 0x189a0x155d
    prev=[0x18920x155d], succ=[]
    =================================
    0x189a0x155d: v155d189a(0x0) = CONST 
    0x189d0x155d: REVERT v155d189a(0x0), v155d189a(0x0)

    Begin block 0x189e0x155d
    prev=[0x18920x155d], succ=[0x1812b0x155d]
    =================================
    0x18a00x155d: JUMP v1563(0x1812b)

    Begin block 0x1812b0x155d
    prev=[0x189e0x155d], succ=[]
    =================================
    0x181310x155d: RETURNPRIVATE v155darg2, v1562

    Begin block 0x15700x155d
    prev=[0x155d], succ=[0x15750x155d]
    =================================
    0x15730x155d: v155d1573 = LT v1562, v155darg0
    0x15740x155d: v155d1574 = ISZERO v155d1573
    0x9ff80x155d: v155d9ff8(0x1575) = CONST 
    0xa0180x155d: JUMP v155d9ff8(0x1575)

}

function trade(address,uint256,address,uint256,uint256,uint256,address,uint8,bytes32,bytes32,uint256)() public {
    Begin block 0x165
    prev=[], succ=[0x16d, 0x171]
    =================================
    0x166: v166 = CALLVALUE 
    0x168: v168 = ISZERO v166
    0x169: v169(0x171) = CONST 
    0x16c: JUMPI v169(0x171), v168

    Begin block 0x16d
    prev=[0x165], succ=[]
    =================================
    0x16d: v16d(0x0) = CONST 
    0x170: REVERT v16d(0x0), v16d(0x0)

    Begin block 0x171
    prev=[0x165], succ=[0x584]
    =================================
    0x173: v173(0x17c50) = CONST 
    0x176: v176(0x1) = CONST 
    0x178: v178(0xa0) = CONST 
    0x17a: v17a(0x2) = CONST 
    0x17c: v17c(0x10000000000000000000000000000000000000000) = EXP v17a(0x2), v178(0xa0)
    0x17d: v17d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17c(0x10000000000000000000000000000000000000000), v176(0x1)
    0x17e: v17e(0x4) = CONST 
    0x180: v180 = CALLDATALOAD v17e(0x4)
    0x182: v182 = AND v17d(0xffffffffffffffffffffffffffffffffffffffff), v180
    0x184: v184(0x24) = CONST 
    0x186: v186 = CALLDATALOAD v184(0x24)
    0x188: v188(0x44) = CONST 
    0x18a: v18a = CALLDATALOAD v188(0x44)
    0x18c: v18c = AND v17d(0xffffffffffffffffffffffffffffffffffffffff), v18a
    0x18e: v18e(0x64) = CONST 
    0x190: v190 = CALLDATALOAD v18e(0x64)
    0x192: v192(0x84) = CONST 
    0x194: v194 = CALLDATALOAD v192(0x84)
    0x196: v196(0xa4) = CONST 
    0x198: v198 = CALLDATALOAD v196(0xa4)
    0x19a: v19a(0xc4) = CONST 
    0x19c: v19c = CALLDATALOAD v19a(0xc4)
    0x19d: v19d = AND v19c, v17d(0xffffffffffffffffffffffffffffffffffffffff)
    0x19e: v19e(0xff) = CONST 
    0x1a0: v1a0(0xe4) = CONST 
    0x1a2: v1a2 = CALLDATALOAD v1a0(0xe4)
    0x1a3: v1a3 = AND v1a2, v19e(0xff)
    0x1a4: v1a4(0x104) = CONST 
    0x1a7: v1a7 = CALLDATALOAD v1a4(0x104)
    0x1a8: v1a8(0x124) = CONST 
    0x1ab: v1ab = CALLDATALOAD v1a8(0x124)
    0x1ac: v1ac(0x144) = CONST 
    0x1af: v1af = CALLDATALOAD v1ac(0x144)
    0x1b0: v1b0(0x584) = CONST 
    0x1b3: JUMP v1b0(0x584)

    Begin block 0x584
    prev=[0x171], succ=[0x5f5, 0x5fe]
    =================================
    0x585: v585(0x40) = CONST 
    0x588: v588 = MLOAD v585(0x40)
    0x589: v589(0x1000000000000000000000000) = CONST 
    0x597: v597 = ADDRESS 
    0x599: v599 = MUL v589(0x1000000000000000000000000), v597
    0x59b: MSTORE v588, v599
    0x59c: v59c(0x1) = CONST 
    0x59e: v59e(0xa0) = CONST 
    0x5a0: v5a0(0x2) = CONST 
    0x5a2: v5a2(0x10000000000000000000000000000000000000000) = EXP v5a0(0x2), v59e(0xa0)
    0x5a3: v5a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5a2(0x10000000000000000000000000000000000000000), v59c(0x1)
    0x5a6: v5a6 = AND v182, v5a3(0xffffffffffffffffffffffffffffffffffffffff)
    0x5a8: v5a8 = MUL v589(0x1000000000000000000000000), v5a6
    0x5a9: v5a9(0x14) = CONST 
    0x5ac: v5ac = ADD v588, v5a9(0x14)
    0x5ad: MSTORE v5ac, v5a8
    0x5ae: v5ae(0x28) = CONST 
    0x5b1: v5b1 = ADD v588, v5ae(0x28)
    0x5b4: MSTORE v5b1, v186
    0x5b6: v5b6 = AND v18c, v5a3(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b7: v5b7 = MUL v5b6, v589(0x1000000000000000000000000)
    0x5b8: v5b8(0x48) = CONST 
    0x5bb: v5bb = ADD v588, v5b8(0x48)
    0x5bc: MSTORE v5bb, v5b7
    0x5bd: v5bd(0x5c) = CONST 
    0x5c0: v5c0 = ADD v588, v5bd(0x5c)
    0x5c3: MSTORE v5c0, v190
    0x5c4: v5c4(0x7c) = CONST 
    0x5c7: v5c7 = ADD v588, v5c4(0x7c)
    0x5ca: MSTORE v5c7, v194
    0x5cb: v5cb(0x9c) = CONST 
    0x5ce: v5ce = ADD v588, v5cb(0x9c)
    0x5d1: MSTORE v5ce, v198
    0x5d3: v5d3 = MLOAD v585(0x40)
    0x5d4: v5d4(0x0) = CONST 
    0x5d7: v5d7(0x2) = CONST 
    0x5da: v5da(0xbc) = CONST 
    0x5de: v5de = ADD v588, v5da(0xbc)
    0x5e0: v5e0(0x20) = CONST 
    0x5e7: v5e7 = SUB v588, v5d3
    0x5e8: v5e8 = ADD v5e7, v5da(0xbc)
    0x5ec: v5ec = GAS 
    0x5ed: v5ed = CALL v5ec, v5d7(0x2), v5d4(0x0), v5d3, v5e8, v5d3, v5e0(0x20)
    0x5ee: v5ee = ISZERO v5ed
    0x5f0: v5f0 = ISZERO v5ee
    0x5f1: v5f1(0x5fe) = CONST 
    0x5f4: JUMPI v5f1(0x5fe), v5f0

    Begin block 0x5f5
    prev=[0x584], succ=[]
    =================================
    0x5f5: v5f5 = RETURNDATASIZE 
    0x5f6: v5f6(0x0) = CONST 
    0x5f9: RETURNDATACOPY v5f6(0x0), v5f6(0x0), v5f5
    0x5fa: v5fa = RETURNDATASIZE 
    0x5fb: v5fb(0x0) = CONST 
    0x5fd: REVERT v5fb(0x0), v5fa

    Begin block 0x5fe
    prev=[0x584], succ=[0x60f, 0x613]
    =================================
    0x602: v602(0x40) = CONST 
    0x604: v604 = MLOAD v602(0x40)
    0x605: v605 = RETURNDATASIZE 
    0x606: v606(0x20) = CONST 
    0x609: v609 = LT v605, v606(0x20)
    0x60a: v60a = ISZERO v609
    0x60b: v60b(0x613) = CONST 
    0x60e: JUMPI v60b(0x613), v60a

    Begin block 0x60f
    prev=[0x5fe], succ=[]
    =================================
    0x60f: v60f(0x0) = CONST 
    0x612: REVERT v60f(0x0), v60f(0x0)

    Begin block 0x613
    prev=[0x5fe], succ=[0x645, 0x6f3]
    =================================
    0x615: v615 = MLOAD v604
    0x616: v616(0x1) = CONST 
    0x618: v618(0xa0) = CONST 
    0x61a: v61a(0x2) = CONST 
    0x61c: v61c(0x10000000000000000000000000000000000000000) = EXP v61a(0x2), v618(0xa0)
    0x61d: v61d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v61c(0x10000000000000000000000000000000000000000), v616(0x1)
    0x61f: v61f = AND v19d, v61d(0xffffffffffffffffffffffffffffffffffffffff)
    0x620: v620(0x0) = CONST 
    0x624: MSTORE v620(0x0), v61f
    0x625: v625(0x7) = CONST 
    0x627: v627(0x20) = CONST 
    0x62b: MSTORE v627(0x20), v625(0x7)
    0x62c: v62c(0x40) = CONST 
    0x630: v630 = SHA3 v620(0x0), v62c(0x40)
    0x633: MSTORE v620(0x0), v615
    0x636: MSTORE v627(0x20), v630
    0x638: v638 = SHA3 v620(0x0), v62c(0x40)
    0x639: v639 = SLOAD v638
    0x63d: v63d(0xff) = CONST 
    0x63f: v63f = AND v63d(0xff), v639
    0x641: v641(0x6f3) = CONST 
    0x644: JUMPI v641(0x6f3), v63f

    Begin block 0x645
    prev=[0x613], succ=[0x6d5, 0x6de]
    =================================
    0x646: v646(0x40) = CONST 
    0x649: v649 = MLOAD v646(0x40)
    0x64a: v64a(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000) = CONST 
    0x66c: MSTORE v649, v64a(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000)
    0x66d: v66d(0x1c) = CONST 
    0x670: v670 = ADD v649, v66d(0x1c)
    0x673: MSTORE v670, v615
    0x675: v675 = MLOAD v646(0x40)
    0x679: v679 = SUB v649, v675
    0x67a: v67a(0x3c) = CONST 
    0x67c: v67c = ADD v67a(0x3c), v679
    0x67e: v67e = SHA3 v675, v67c
    0x67f: v67f(0x0) = CONST 
    0x683: MSTORE v675, v67f(0x0)
    0x684: v684(0x20) = CONST 
    0x688: v688 = ADD v684(0x20), v675
    0x68b: MSTORE v646(0x40), v688
    0x68f: MSTORE v688, v67e
    0x690: v690(0xff) = CONST 
    0x693: v693 = AND v1a3, v690(0xff)
    0x696: v696 = ADD v646(0x40), v675
    0x697: MSTORE v696, v693
    0x698: v698(0x60) = CONST 
    0x69b: v69b = ADD v675, v698(0x60)
    0x69e: MSTORE v69b, v1a7
    0x69f: v69f(0x80) = CONST 
    0x6a2: v6a2 = ADD v675, v69f(0x80)
    0x6a5: MSTORE v6a2, v1ab
    0x6a7: v6a7 = MLOAD v646(0x40)
    0x6a8: v6a8(0x1) = CONST 
    0x6aa: v6aa(0xa0) = CONST 
    0x6ac: v6ac(0x2) = CONST 
    0x6ae: v6ae(0x10000000000000000000000000000000000000000) = EXP v6ac(0x2), v6aa(0xa0)
    0x6af: v6af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ae(0x10000000000000000000000000000000000000000), v6a8(0x1)
    0x6b1: v6b1 = AND v19d, v6af(0xffffffffffffffffffffffffffffffffffffffff)
    0x6b3: v6b3(0x1) = CONST 
    0x6b6: v6b6(0xa0) = CONST 
    0x6ba: v6ba = ADD v675, v6b6(0xa0)
    0x6bd: v6bd(0x1f) = CONST 
    0x6bf: v6bf(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v6bd(0x1f)
    0x6c1: v6c1 = ADD v6a7, v6bf(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x6c6: v6c6 = SUB v675, v6a7
    0x6c9: v6c9 = ADD v6b6(0xa0), v6c6
    0x6cc: v6cc = GAS 
    0x6cd: v6cd = CALL v6cc, v6b3(0x1), v67f(0x0), v6a7, v6c9, v6c1, v684(0x20)
    0x6ce: v6ce = ISZERO v6cd
    0x6d0: v6d0 = ISZERO v6ce
    0x6d1: v6d1(0x6de) = CONST 
    0x6d4: JUMPI v6d1(0x6de), v6d0

    Begin block 0x6d5
    prev=[0x645], succ=[]
    =================================
    0x6d5: v6d5 = RETURNDATASIZE 
    0x6d6: v6d6(0x0) = CONST 
    0x6d9: RETURNDATACOPY v6d6(0x0), v6d6(0x0), v6d5
    0x6da: v6da = RETURNDATASIZE 
    0x6db: v6db(0x0) = CONST 
    0x6dd: REVERT v6db(0x0), v6da

    Begin block 0x6de
    prev=[0x645], succ=[0x6f3]
    =================================
    0x6e2: v6e2(0x20) = CONST 
    0x6e4: v6e4(0x40) = CONST 
    0x6e6: v6e6 = MLOAD v6e4(0x40)
    0x6e7: v6e7 = SUB v6e6, v6e2(0x20)
    0x6e8: v6e8 = MLOAD v6e7
    0x6e9: v6e9(0x1) = CONST 
    0x6eb: v6eb(0xa0) = CONST 
    0x6ed: v6ed(0x2) = CONST 
    0x6ef: v6ef(0x10000000000000000000000000000000000000000) = EXP v6ed(0x2), v6eb(0xa0)
    0x6f0: v6f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6ef(0x10000000000000000000000000000000000000000), v6e9(0x1)
    0x6f1: v6f1 = AND v6f0(0xffffffffffffffffffffffffffffffffffffffff), v6e8
    0x6f2: v6f2 = EQ v6f1, v6b1
    0x31f8: v31f8(0x6f3) = CONST 
    0x3218: JUMP v31f8(0x6f3)

    Begin block 0x6f3
    prev=[0x613, 0x6de], succ=[0x6fa, 0x6ff]
    =================================
    0x6f3_0x0: v6f3_0 = PHI v63f, v6f2
    0x6f5: v6f5 = ISZERO v6f3_0
    0x6f6: v6f6(0x6ff) = CONST 
    0x6f9: JUMPI v6f6(0x6ff), v6f5

    Begin block 0x6fa
    prev=[0x6f3], succ=[0x6ff]
    =================================
    0x6fc: v6fc = NUMBER 
    0x6fd: v6fd = GT v6fc, v194
    0x6fe: v6fe = ISZERO v6fd
    0x3bf8: v3bf8(0x6ff) = CONST 
    0x3c18: JUMP v3bf8(0x6ff)

    Begin block 0x6ff
    prev=[0x6f3, 0x6fa], succ=[0x706, 0x739]
    =================================
    0x6ff_0x0: v6ff_0 = PHI v63f, v6f2, v6fe
    0x701: v701 = ISZERO v6ff_0
    0x702: v702(0x739) = CONST 
    0x705: JUMPI v702(0x739), v701

    Begin block 0x706
    prev=[0x6ff], succ=[0x736]
    =================================
    0x707: v707(0x1) = CONST 
    0x709: v709(0xa0) = CONST 
    0x70b: v70b(0x2) = CONST 
    0x70d: v70d(0x10000000000000000000000000000000000000000) = EXP v70b(0x2), v709(0xa0)
    0x70e: v70e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v70d(0x10000000000000000000000000000000000000000), v707(0x1)
    0x710: v710 = AND v19d, v70e(0xffffffffffffffffffffffffffffffffffffffff)
    0x711: v711(0x0) = CONST 
    0x715: MSTORE v711(0x0), v710
    0x716: v716(0x8) = CONST 
    0x718: v718(0x20) = CONST 
    0x71c: MSTORE v718(0x20), v716(0x8)
    0x71d: v71d(0x40) = CONST 
    0x721: v721 = SHA3 v711(0x0), v71d(0x40)
    0x724: MSTORE v711(0x0), v615
    0x727: MSTORE v718(0x20), v721
    0x729: v729 = SHA3 v711(0x0), v71d(0x40)
    0x72a: v72a = SLOAD v729
    0x72d: v72d(0x736) = CONST 
    0x732: v732(0x155d) = CONST 
    0x735: v735_0 = CALLPRIVATE v732(0x155d), v1af, v72a, v72d(0x736)

    Begin block 0x736
    prev=[0x706], succ=[0x739]
    =================================
    0x737: v737 = GT v735_0, v186
    0x738: v738 = ISZERO v737
    0x45f8: v45f8(0x739) = CONST 
    0x4618: JUMP v45f8(0x739)

    Begin block 0x739
    prev=[0x6ff, 0x736], succ=[0x740, 0x744]
    =================================
    0x739_0x0: v739_0 = PHI v63f, v6f2, v6fe, v738
    0x73a: v73a = ISZERO v739_0
    0x73b: v73b = ISZERO v73a
    0x73c: v73c(0x744) = CONST 
    0x73f: JUMPI v73c(0x744), v73b

    Begin block 0x740
    prev=[0x739], succ=[]
    =================================
    0x740: v740(0x0) = CONST 
    0x743: REVERT v740(0x0), v740(0x0)

    Begin block 0x744
    prev=[0x739], succ=[0x1581]
    =================================
    0x745: v745(0x752) = CONST 
    0x74e: v74e(0x1581) = CONST 
    0x751: JUMP v74e(0x1581)

    Begin block 0x1581
    prev=[0x744], succ=[0x159c]
    =================================
    0x1582: v1582(0x0) = CONST 
    0x1585: v1585(0x0) = CONST 
    0x1588: v1588(0xde0b6b3a7640000) = CONST 
    0x1591: v1591(0x159c) = CONST 
    0x1595: v1595(0x3) = CONST 
    0x1597: v1597 = SLOAD v1595(0x3)
    0x1598: v1598(0x1873) = CONST 
    0x159b: v159b_0 = CALLPRIVATE v1598(0x1873), v1597, v1af, v1591(0x159c)

    Begin block 0x159c
    prev=[0x1581], succ=[0x15a4, 0x15a5]
    =================================
    0x159e: v159e = ISZERO v1588(0xde0b6b3a7640000)
    0x159f: v159f = ISZERO v159e
    0x15a0: v15a0(0x15a5) = CONST 
    0x15a3: JUMPI v15a0(0x15a5), v159f

    Begin block 0x15a4
    prev=[0x159c], succ=[]
    =================================
    0x15a4: THROW 

    Begin block 0x15a5
    prev=[0x159c], succ=[0x15bd]
    =================================
    0x15a6: v15a6 = DIV v159b_0, v1588(0xde0b6b3a7640000)
    0x15a9: v15a9(0xde0b6b3a7640000) = CONST 
    0x15b2: v15b2(0x15bd) = CONST 
    0x15b6: v15b6(0x4) = CONST 
    0x15b8: v15b8 = SLOAD v15b6(0x4)
    0x15b9: v15b9(0x1873) = CONST 
    0x15bc: v15bc_0 = CALLPRIVATE v15b9(0x1873), v15b8, v1af, v15b2(0x15bd)

    Begin block 0x15bd
    prev=[0x15a5], succ=[0x15c5, 0x15c6]
    =================================
    0x15bf: v15bf = ISZERO v15a9(0xde0b6b3a7640000)
    0x15c0: v15c0 = ISZERO v15bf
    0x15c1: v15c1(0x15c6) = CONST 
    0x15c4: JUMPI v15c1(0x15c6), v15c0

    Begin block 0x15c5
    prev=[0x15bd], succ=[]
    =================================
    0x15c5: THROW 

    Begin block 0x15c6
    prev=[0x15bd], succ=[0x15e1, 0x16ae]
    =================================
    0x15c7: v15c7(0x2) = CONST 
    0x15c9: v15c9 = SLOAD v15c7(0x2)
    0x15cc: v15cc = DIV v15bc_0, v15a9(0xde0b6b3a7640000)
    0x15cf: v15cf(0x0) = CONST 
    0x15d3: v15d3(0x1) = CONST 
    0x15d5: v15d5(0xa0) = CONST 
    0x15d7: v15d7(0x2) = CONST 
    0x15d9: v15d9(0x10000000000000000000000000000000000000000) = EXP v15d7(0x2), v15d5(0xa0)
    0x15da: v15da(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15d9(0x10000000000000000000000000000000000000000), v15d3(0x1)
    0x15db: v15db = AND v15da(0xffffffffffffffffffffffffffffffffffffffff), v15c9
    0x15dc: v15dc = ISZERO v15db
    0x15dd: v15dd(0x16ae) = CONST 
    0x15e0: JUMPI v15dd(0x16ae), v15dc

    Begin block 0x15e1
    prev=[0x15c6], succ=[0x1644, 0x1648]
    =================================
    0x15e1: v15e1(0x2) = CONST 
    0x15e3: v15e3 = SLOAD v15e1(0x2)
    0x15e4: v15e4(0x40) = CONST 
    0x15e7: v15e7 = MLOAD v15e4(0x40)
    0x15e8: v15e8(0x1cbd051900000000000000000000000000000000000000000000000000000000) = CONST 
    0x160a: MSTORE v15e7, v15e8(0x1cbd051900000000000000000000000000000000000000000000000000000000)
    0x160b: v160b(0x1) = CONST 
    0x160d: v160d(0xa0) = CONST 
    0x160f: v160f(0x2) = CONST 
    0x1611: v1611(0x10000000000000000000000000000000000000000) = EXP v160f(0x2), v160d(0xa0)
    0x1612: v1612(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1611(0x10000000000000000000000000000000000000000), v160b(0x1)
    0x1615: v1615 = AND v1612(0xffffffffffffffffffffffffffffffffffffffff), v19d
    0x1616: v1616(0x4) = CONST 
    0x1619: v1619 = ADD v15e7, v1616(0x4)
    0x161a: MSTORE v1619, v1615
    0x161c: v161c = MLOAD v15e4(0x40)
    0x1620: v1620 = AND v15e3, v1612(0xffffffffffffffffffffffffffffffffffffffff)
    0x1622: v1622(0x1cbd0519) = CONST 
    0x1628: v1628(0x24) = CONST 
    0x162c: v162c = ADD v15e7, v1628(0x24)
    0x162e: v162e(0x20) = CONST 
    0x1635: v1635 = SUB v15e7, v161c
    0x1636: v1636 = ADD v1635, v1628(0x24)
    0x1638: v1638(0x0) = CONST 
    0x163c: v163c = EXTCODESIZE v1620
    0x163d: v163d = ISZERO v163c
    0x163f: v163f = ISZERO v163d
    0x1640: v1640(0x1648) = CONST 
    0x1643: JUMPI v1640(0x1648), v163f

    Begin block 0x1644
    prev=[0x15e1], succ=[]
    =================================
    0x1644: v1644(0x0) = CONST 
    0x1647: REVERT v1644(0x0), v1644(0x0)

    Begin block 0x1648
    prev=[0x15e1], succ=[0x1653, 0x165c]
    =================================
    0x164a: v164a = GAS 
    0x164b: v164b = CALL v164a, v1620, v1638(0x0), v161c, v1636, v161c, v162e(0x20)
    0x164c: v164c = ISZERO v164b
    0x164e: v164e = ISZERO v164c
    0x164f: v164f(0x165c) = CONST 
    0x1652: JUMPI v164f(0x165c), v164e

    Begin block 0x1653
    prev=[0x1648], succ=[]
    =================================
    0x1653: v1653 = RETURNDATASIZE 
    0x1654: v1654(0x0) = CONST 
    0x1657: RETURNDATACOPY v1654(0x0), v1654(0x0), v1653
    0x1658: v1658 = RETURNDATASIZE 
    0x1659: v1659(0x0) = CONST 
    0x165b: REVERT v1659(0x0), v1658

    Begin block 0x165c
    prev=[0x1648], succ=[0x166e, 0x1672]
    =================================
    0x1661: v1661(0x40) = CONST 
    0x1663: v1663 = MLOAD v1661(0x40)
    0x1664: v1664 = RETURNDATASIZE 
    0x1665: v1665(0x20) = CONST 
    0x1668: v1668 = LT v1664, v1665(0x20)
    0x1669: v1669 = ISZERO v1668
    0x166a: v166a(0x1672) = CONST 
    0x166d: JUMPI v166a(0x1672), v1669

    Begin block 0x166e
    prev=[0x165c], succ=[]
    =================================
    0x166e: v166e(0x0) = CONST 
    0x1671: REVERT v166e(0x0), v166e(0x0)

    Begin block 0x1672
    prev=[0x165c], succ=[0x1680, 0x16a1]
    =================================
    0x1674: v1674 = MLOAD v1663
    0x1677: v1677(0x1) = CONST 
    0x167a: v167a = EQ v1674, v1677(0x1)
    0x167b: v167b = ISZERO v167a
    0x167c: v167c(0x16a1) = CONST 
    0x167f: JUMPI v167c(0x16a1), v167b

    Begin block 0x1680
    prev=[0x1672], succ=[0x1694]
    =================================
    0x1680: v1680(0xde0b6b3a7640000) = CONST 
    0x1689: v1689(0x1694) = CONST 
    0x168d: v168d(0x5) = CONST 
    0x168f: v168f = SLOAD v168d(0x5)
    0x1690: v1690(0x1873) = CONST 
    0x1693: v1693_0 = CALLPRIVATE v1690(0x1873), v168f, v1af, v1689(0x1694)

    Begin block 0x1694
    prev=[0x1680], succ=[0x169c, 0x169d]
    =================================
    0x1696: v1696 = ISZERO v1680(0xde0b6b3a7640000)
    0x1697: v1697 = ISZERO v1696
    0x1698: v1698(0x169d) = CONST 
    0x169b: JUMPI v1698(0x169d), v1697

    Begin block 0x169c
    prev=[0x1694], succ=[]
    =================================
    0x169c: THROW 

    Begin block 0x169d
    prev=[0x1694], succ=[0x16a1]
    =================================
    0x169e: v169e = DIV v1693_0, v1680(0xde0b6b3a7640000)
    0xa9f8: va9f8(0x16a1) = CONST 
    0xaa18: JUMP va9f8(0x16a1)

    Begin block 0x16a1
    prev=[0x1672, 0x169d], succ=[0x16ab, 0x16ae]
    =================================
    0x16a3: v16a3(0x2) = CONST 
    0x16a5: v16a5 = EQ v16a3(0x2), v1674
    0x16a6: v16a6 = ISZERO v16a5
    0x16a7: v16a7(0x16ae) = CONST 
    0x16aa: JUMPI v16a7(0x16ae), v16a6

    Begin block 0x16ab
    prev=[0x16a1], succ=[0x16ae]
    =================================
    0xb3f8: vb3f8(0x16ae) = CONST 
    0xb418: JUMP vb3f8(0x16ae)

    Begin block 0x16ae
    prev=[0x15c6, 0x16a1, 0x16ab], succ=[0x16e0]
    =================================
    0x16af: v16af(0x1) = CONST 
    0x16b1: v16b1(0xa0) = CONST 
    0x16b3: v16b3(0x2) = CONST 
    0x16b5: v16b5(0x10000000000000000000000000000000000000000) = EXP v16b3(0x2), v16b1(0xa0)
    0x16b6: v16b6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16b5(0x10000000000000000000000000000000000000000), v16af(0x1)
    0x16b8: v16b8 = AND v182, v16b6(0xffffffffffffffffffffffffffffffffffffffff)
    0x16b9: v16b9(0x0) = CONST 
    0x16bd: MSTORE v16b9(0x0), v16b8
    0x16be: v16be(0x6) = CONST 
    0x16c0: v16c0(0x20) = CONST 
    0x16c4: MSTORE v16c0(0x20), v16be(0x6)
    0x16c5: v16c5(0x40) = CONST 
    0x16c9: v16c9 = SHA3 v16b9(0x0), v16c5(0x40)
    0x16ca: v16ca = CALLER 
    0x16cc: MSTORE v16b9(0x0), v16ca
    0x16cf: MSTORE v16c0(0x20), v16c9
    0x16d1: v16d1 = SHA3 v16b9(0x0), v16c5(0x40)
    0x16d2: v16d2 = SLOAD v16d1
    0x16d3: v16d3(0x16e5) = CONST 
    0x16d7: v16d7(0x16e0) = CONST 
    0x16dc: v16dc(0x155d) = CONST 
    0x16df: v16df_0 = CALLPRIVATE v16dc(0x155d), v15cc, v1af, v16d7(0x16e0)

    Begin block 0x16e0
    prev=[0x16ae], succ=[0x16e5]
    =================================
    0x16e1: v16e1(0x185f) = CONST 
    0x16e4: v16e4_0 = CALLPRIVATE v16e1(0x185f), v16df_0, v16d2, v16d3(0x16e5)

    Begin block 0x16e5
    prev=[0x16e0], succ=[0x1726]
    =================================
    0x16e5_0x2: v16e5_2 = PHI v15cc, v15cf(0x0), v169e
    0x16e6: v16e6(0x1) = CONST 
    0x16e8: v16e8(0xa0) = CONST 
    0x16ea: v16ea(0x2) = CONST 
    0x16ec: v16ec(0x10000000000000000000000000000000000000000) = EXP v16ea(0x2), v16e8(0xa0)
    0x16ed: v16ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16ec(0x10000000000000000000000000000000000000000), v16e6(0x1)
    0x16f0: v16f0 = AND v16ed(0xffffffffffffffffffffffffffffffffffffffff), v182
    0x16f1: v16f1(0x0) = CONST 
    0x16f5: MSTORE v16f1(0x0), v16f0
    0x16f6: v16f6(0x6) = CONST 
    0x16f8: v16f8(0x20) = CONST 
    0x16fc: MSTORE v16f8(0x20), v16f6(0x6)
    0x16fd: v16fd(0x40) = CONST 
    0x1701: v1701 = SHA3 v16f1(0x0), v16fd(0x40)
    0x1702: v1702 = CALLER 
    0x1704: MSTORE v16f1(0x0), v1702
    0x1707: MSTORE v16f8(0x20), v1701
    0x170a: v170a = SHA3 v16f1(0x0), v16fd(0x40)
    0x170e: SSTORE v170a, v16e4_0
    0x1711: v1711 = AND v19d, v16ed(0xffffffffffffffffffffffffffffffffffffffff)
    0x1713: MSTORE v16f1(0x0), v1711
    0x1714: v1714 = SHA3 v16f1(0x0), v16fd(0x40)
    0x1715: v1715 = SLOAD v1714
    0x1716: v1716(0x1731) = CONST 
    0x171a: v171a(0x18151) = CONST 
    0x171d: v171d(0x1726) = CONST 
    0x1722: v1722(0x155d) = CONST 
    0x1725: v1725_0 = CALLPRIVATE v1722(0x155d), v16e5_2, v1af, v171d(0x1726)

    Begin block 0x1726
    prev=[0x16e5], succ=[0x18151]
    =================================
    0x1728: v1728(0x185f) = CONST 
    0x172b: v172b_0 = CALLPRIVATE v1728(0x185f), v15a6, v1725_0, v171a(0x18151)

    Begin block 0x18151
    prev=[0x1726], succ=[0x1731]
    =================================
    0x18152: v18152(0x155d) = CONST 
    0x18155: v18155_0 = CALLPRIVATE v18152(0x155d), v172b_0, v1715, v1716(0x1731)

    Begin block 0x1731
    prev=[0x18151], succ=[0x1777]
    =================================
    0x1732: v1732(0x1) = CONST 
    0x1734: v1734(0xa0) = CONST 
    0x1736: v1736(0x2) = CONST 
    0x1738: v1738(0x10000000000000000000000000000000000000000) = EXP v1736(0x2), v1734(0xa0)
    0x1739: v1739(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1738(0x10000000000000000000000000000000000000000), v1732(0x1)
    0x173c: v173c = AND v1739(0xffffffffffffffffffffffffffffffffffffffff), v182
    0x173d: v173d(0x0) = CONST 
    0x1741: MSTORE v173d(0x0), v173c
    0x1742: v1742(0x6) = CONST 
    0x1744: v1744(0x20) = CONST 
    0x1748: MSTORE v1744(0x20), v1742(0x6)
    0x1749: v1749(0x40) = CONST 
    0x174d: v174d = SHA3 v173d(0x0), v1749(0x40)
    0x1750: v1750 = AND v1739(0xffffffffffffffffffffffffffffffffffffffff), v19d
    0x1752: MSTORE v173d(0x0), v1750
    0x1755: MSTORE v1744(0x20), v174d
    0x1758: v1758 = SHA3 v173d(0x0), v1749(0x40)
    0x175c: SSTORE v1758, v18155_0
    0x175d: v175d(0x1) = CONST 
    0x175f: v175f = SLOAD v175d(0x1)
    0x1762: v1762 = AND v1739(0xffffffffffffffffffffffffffffffffffffffff), v175f
    0x1764: MSTORE v173d(0x0), v1762
    0x1765: v1765 = SHA3 v173d(0x0), v1749(0x40)
    0x1766: v1766 = SLOAD v1765
    0x1767: v1767(0x177d) = CONST 
    0x176b: v176b(0x18175) = CONST 
    0x176e: v176e(0x1777) = CONST 
    0x1773: v1773(0x155d) = CONST 
    0x1776: v1776_0 = CALLPRIVATE v1773(0x155d), v15cc, v15a6, v176e(0x1777)

    Begin block 0x1777
    prev=[0x1731], succ=[0x18175]
    =================================
    0x1777_0x5: v1777_5 = PHI v15cc, v15cf(0x0), v169e
    0x1779: v1779(0x185f) = CONST 
    0x177c: v177c_0 = CALLPRIVATE v1779(0x185f), v1777_5, v1776_0, v176b(0x18175)

    Begin block 0x18175
    prev=[0x1777], succ=[0x177d]
    =================================
    0x18176: v18176(0x155d) = CONST 
    0x18179: v18179_0 = CALLPRIVATE v18176(0x155d), v177c_0, v1766, v1767(0x177d)

    Begin block 0x177d
    prev=[0x18175], succ=[0x17ce]
    =================================
    0x177e: v177e(0x1) = CONST 
    0x1780: v1780(0xa0) = CONST 
    0x1782: v1782(0x2) = CONST 
    0x1784: v1784(0x10000000000000000000000000000000000000000) = EXP v1782(0x2), v1780(0xa0)
    0x1785: v1785(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1784(0x10000000000000000000000000000000000000000), v177e(0x1)
    0x1788: v1788 = AND v182, v1785(0xffffffffffffffffffffffffffffffffffffffff)
    0x1789: v1789(0x0) = CONST 
    0x178d: MSTORE v1789(0x0), v1788
    0x178e: v178e(0x6) = CONST 
    0x1790: v1790(0x20) = CONST 
    0x1794: MSTORE v1790(0x20), v178e(0x6)
    0x1795: v1795(0x40) = CONST 
    0x1799: v1799 = SHA3 v1789(0x0), v1795(0x40)
    0x179a: v179a(0x1) = CONST 
    0x179c: v179c = SLOAD v179a(0x1)
    0x179e: v179e = AND v1785(0xffffffffffffffffffffffffffffffffffffffff), v179c
    0x17a0: MSTORE v1789(0x0), v179e
    0x17a2: MSTORE v1790(0x20), v1799
    0x17a5: v17a5 = SHA3 v1789(0x0), v1795(0x40)
    0x17a9: SSTORE v17a5, v18179_0
    0x17ac: v17ac = AND v1785(0xffffffffffffffffffffffffffffffffffffffff), v18c
    0x17ae: MSTORE v1789(0x0), v17ac
    0x17b1: MSTORE v1790(0x20), v178e(0x6)
    0x17b4: v17b4 = SHA3 v1789(0x0), v1795(0x40)
    0x17b7: v17b7 = AND v19d, v1785(0xffffffffffffffffffffffffffffffffffffffff)
    0x17b9: MSTORE v1789(0x0), v17b7
    0x17bd: MSTORE v1790(0x20), v17b4
    0x17be: v17be = SHA3 v1789(0x0), v1795(0x40)
    0x17bf: v17bf = SLOAD v17be
    0x17c0: v17c0(0x17dd) = CONST 
    0x17c5: v17c5(0x17ce) = CONST 
    0x17ca: v17ca(0x1873) = CONST 
    0x17cd: v17cd_0 = CALLPRIVATE v17ca(0x1873), v1af, v190, v17c5(0x17ce)

    Begin block 0x17ce
    prev=[0x177d], succ=[0x17d6, 0x17d7]
    =================================
    0x17d0: v17d0 = ISZERO v186
    0x17d1: v17d1 = ISZERO v17d0
    0x17d2: v17d2(0x17d7) = CONST 
    0x17d5: JUMPI v17d2(0x17d7), v17d1

    Begin block 0x17d6
    prev=[0x17ce], succ=[]
    =================================
    0x17d6: THROW 

    Begin block 0x17d7
    prev=[0x17ce], succ=[0x185f0x165]
    =================================
    0x17d8: v17d8 = DIV v17cd_0, v186
    0x17d9: v17d9(0x185f) = CONST 
    0x17dc: JUMP v17d9(0x185f)

    Begin block 0x185f0x165
    prev=[0x17d7], succ=[0x186d0x165]
    =================================
    0x18600x165: v1651860(0x0) = CONST 
    0x18620x165: v1651862(0x186d) = CONST 
    0x18670x165: v1651867 = GT v17d8, v17bf
    0x18680x165: v1651868 = ISZERO v1651867
    0x18690x165: v1651869(0x1892) = CONST 
    0x186c0x165: CALLPRIVATE v1651869(0x1892), v1651868, v1651862(0x186d)

    Begin block 0x186d0x165
    prev=[0x185f0x165], succ=[0x17dd]
    =================================
    0x18700x165: v1651870 = SUB v17bf, v17d8
    0x18720x165: JUMP v17c0(0x17dd)

    Begin block 0x17dd
    prev=[0x186d0x165], succ=[0x181d]
    =================================
    0x17de: v17de(0x1) = CONST 
    0x17e0: v17e0(0xa0) = CONST 
    0x17e2: v17e2(0x2) = CONST 
    0x17e4: v17e4(0x10000000000000000000000000000000000000000) = EXP v17e2(0x2), v17e0(0xa0)
    0x17e5: v17e5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17e4(0x10000000000000000000000000000000000000000), v17de(0x1)
    0x17e8: v17e8 = AND v17e5(0xffffffffffffffffffffffffffffffffffffffff), v18c
    0x17e9: v17e9(0x0) = CONST 
    0x17ed: MSTORE v17e9(0x0), v17e8
    0x17ee: v17ee(0x6) = CONST 
    0x17f0: v17f0(0x20) = CONST 
    0x17f4: MSTORE v17f0(0x20), v17ee(0x6)
    0x17f5: v17f5(0x40) = CONST 
    0x17f9: v17f9 = SHA3 v17e9(0x0), v17f5(0x40)
    0x17fc: v17fc = AND v19d, v17e5(0xffffffffffffffffffffffffffffffffffffffff)
    0x17fe: MSTORE v17e9(0x0), v17fc
    0x1801: MSTORE v17f0(0x20), v17f9
    0x1804: v1804 = SHA3 v17e9(0x0), v17f5(0x40)
    0x1808: SSTORE v1804, v1651870
    0x1809: v1809 = CALLER 
    0x180b: MSTORE v17e9(0x0), v1809
    0x180d: v180d = SHA3 v17e9(0x0), v17f5(0x40)
    0x180e: v180e = SLOAD v180d
    0x180f: v180f(0x182c) = CONST 
    0x1814: v1814(0x181d) = CONST 
    0x1819: v1819(0x1873) = CONST 
    0x181c: v181c_0 = CALLPRIVATE v1819(0x1873), v1af, v190, v1814(0x181d)

    Begin block 0x181d
    prev=[0x17dd], succ=[0x1825, 0x1826]
    =================================
    0x181f: v181f = ISZERO v186
    0x1820: v1820 = ISZERO v181f
    0x1821: v1821(0x1826) = CONST 
    0x1824: JUMPI v1821(0x1826), v1820

    Begin block 0x1825
    prev=[0x181d], succ=[]
    =================================
    0x1825: THROW 

    Begin block 0x1826
    prev=[0x181d], succ=[0x155d0x165]
    =================================
    0x1827: v1827 = DIV v181c_0, v186
    0x1828: v1828(0x155d) = CONST 
    0x182b: JUMP v1828(0x155d)

    Begin block 0x155d0x165
    prev=[0x1826], succ=[0x15750x165, 0x15700x165]
    =================================
    0x155e0x165: v165155e(0x0) = CONST 
    0x15620x165: v1651562 = ADD v1827, v180e
    0x15630x165: v1651563(0x1812b) = CONST 
    0x15680x165: v1651568 = LT v1651562, v180e
    0x156a0x165: v165156a = ISZERO v1651568
    0x156c0x165: v165156c(0x1575) = CONST 
    0x156f0x165: JUMPI v165156c(0x1575), v1651568

    Begin block 0x15750x165
    prev=[0x155d0x165, 0x15700x165], succ=[0x18920x165]
    =================================
    0x15760x165: v1651576(0x1892) = CONST 
    0x15790x165: JUMP v1651576(0x1892)

    Begin block 0x18920x165
    prev=[0x15750x165], succ=[0x189e0x165, 0x189a0x165]
    =================================
    0x18920x165_0x0: v1892165_0 = PHI v165156a, v1651574
    0x18940x165: v1651894 = ISZERO v1892165_0
    0x18950x165: v1651895 = ISZERO v1651894
    0x18960x165: v1651896(0x189e) = CONST 
    0x18990x165: JUMPI v1651896(0x189e), v1651895

    Begin block 0x189e0x165
    prev=[0x18920x165], succ=[0x1812b0x165]
    =================================
    0x18a00x165: JUMP v1651563(0x1812b)

    Begin block 0x1812b0x165
    prev=[0x189e0x165], succ=[0x182c]
    =================================
    0x181310x165: JUMP v180f(0x182c)

    Begin block 0x182c
    prev=[0x1812b0x165], succ=[0x752]
    =================================
    0x182d: v182d(0x1) = CONST 
    0x182f: v182f(0xa0) = CONST 
    0x1831: v1831(0x2) = CONST 
    0x1833: v1833(0x10000000000000000000000000000000000000000) = EXP v1831(0x2), v182f(0xa0)
    0x1834: v1834(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1833(0x10000000000000000000000000000000000000000), v182d(0x1)
    0x1837: v1837 = AND v18c, v1834(0xffffffffffffffffffffffffffffffffffffffff)
    0x1838: v1838(0x0) = CONST 
    0x183c: MSTORE v1838(0x0), v1837
    0x183d: v183d(0x6) = CONST 
    0x183f: v183f(0x20) = CONST 
    0x1843: MSTORE v183f(0x20), v183d(0x6)
    0x1844: v1844(0x40) = CONST 
    0x1848: v1848 = SHA3 v1838(0x0), v1844(0x40)
    0x1849: v1849 = CALLER 
    0x184b: MSTORE v1838(0x0), v1849
    0x184e: MSTORE v183f(0x20), v1848
    0x1850: v1850 = SHA3 v1838(0x0), v1844(0x40)
    0x1854: SSTORE v1850, v1651562
    0x185e: JUMP v745(0x752)

    Begin block 0x752
    prev=[0x182c], succ=[0x780]
    =================================
    0x753: v753(0x1) = CONST 
    0x755: v755(0xa0) = CONST 
    0x757: v757(0x2) = CONST 
    0x759: v759(0x10000000000000000000000000000000000000000) = EXP v757(0x2), v755(0xa0)
    0x75a: v75a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v759(0x10000000000000000000000000000000000000000), v753(0x1)
    0x75c: v75c = AND v19d, v75a(0xffffffffffffffffffffffffffffffffffffffff)
    0x75d: v75d(0x0) = CONST 
    0x761: MSTORE v75d(0x0), v75c
    0x762: v762(0x8) = CONST 
    0x764: v764(0x20) = CONST 
    0x768: MSTORE v764(0x20), v762(0x8)
    0x769: v769(0x40) = CONST 
    0x76d: v76d = SHA3 v75d(0x0), v769(0x40)
    0x770: MSTORE v75d(0x0), v615
    0x773: MSTORE v764(0x20), v76d
    0x775: v775 = SHA3 v75d(0x0), v769(0x40)
    0x776: v776 = SLOAD v775
    0x777: v777(0x780) = CONST 
    0x77c: v77c(0x155d) = CONST 
    0x77f: v77f_0 = CALLPRIVATE v77c(0x155d), v1af, v776, v777(0x780)

    Begin block 0x780
    prev=[0x752], succ=[0x7d4, 0x7d5]
    =================================
    0x781: v781(0x1) = CONST 
    0x783: v783(0xa0) = CONST 
    0x785: v785(0x2) = CONST 
    0x787: v787(0x10000000000000000000000000000000000000000) = EXP v785(0x2), v783(0xa0)
    0x788: v788(0xffffffffffffffffffffffffffffffffffffffff) = SUB v787(0x10000000000000000000000000000000000000000), v781(0x1)
    0x78a: v78a = AND v19d, v788(0xffffffffffffffffffffffffffffffffffffffff)
    0x78b: v78b(0x0) = CONST 
    0x78f: MSTORE v78b(0x0), v78a
    0x790: v790(0x8) = CONST 
    0x792: v792(0x20) = CONST 
    0x796: MSTORE v792(0x20), v790(0x8)
    0x797: v797(0x40) = CONST 
    0x79b: v79b = SHA3 v78b(0x0), v797(0x40)
    0x79e: MSTORE v78b(0x0), v615
    0x7a1: MSTORE v792(0x20), v79b
    0x7a3: v7a3 = SHA3 v78b(0x0), v797(0x40)
    0x7a4: SSTORE v7a3, v77f_0
    0x7a5: v7a5(0x6effdda786735d5033bfad5f53e5131abcced9e52be6c507b62d639685fbed6d) = CONST 
    0x7cc: v7cc = MUL v1af, v190
    0x7ce: v7ce = ISZERO v186
    0x7cf: v7cf = ISZERO v7ce
    0x7d0: v7d0(0x7d5) = CONST 
    0x7d3: JUMPI v7d0(0x7d5), v7cf

    Begin block 0x7d4
    prev=[0x780], succ=[]
    =================================
    0x7d4: THROW 

    Begin block 0x7d5
    prev=[0x780], succ=[0x17c50]
    =================================
    0x7d6: v7d6(0x40) = CONST 
    0x7d9: v7d9 = MLOAD v7d6(0x40)
    0x7da: v7da(0x1) = CONST 
    0x7dc: v7dc(0xa0) = CONST 
    0x7de: v7de(0x2) = CONST 
    0x7e0: v7e0(0x10000000000000000000000000000000000000000) = EXP v7de(0x2), v7dc(0xa0)
    0x7e1: v7e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7e0(0x10000000000000000000000000000000000000000), v7da(0x1)
    0x7e4: v7e4 = AND v7e1(0xffffffffffffffffffffffffffffffffffffffff), v182
    0x7e6: MSTORE v7d9, v7e4
    0x7e7: v7e7(0x20) = CONST 
    0x7ea: v7ea = ADD v7d9, v7e7(0x20)
    0x7ee: MSTORE v7ea, v1af
    0x7f1: v7f1 = AND v7e1(0xffffffffffffffffffffffffffffffffffffffff), v18c
    0x7f4: v7f4 = ADD v7d6(0x40), v7d9
    0x7f5: MSTORE v7f4, v7f1
    0x7f6: v7f6 = DIV v7cc, v186
    0x7f7: v7f7(0x60) = CONST 
    0x7fa: v7fa = ADD v7d9, v7f7(0x60)
    0x7fb: MSTORE v7fa, v7f6
    0x7fe: v7fe = AND v19d, v7e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x7ff: v7ff(0x80) = CONST 
    0x802: v802 = ADD v7d9, v7ff(0x80)
    0x803: MSTORE v802, v7fe
    0x804: v804 = CALLER 
    0x805: v805(0xa0) = CONST 
    0x808: v808 = ADD v7d9, v805(0xa0)
    0x809: MSTORE v808, v804
    0x80b: v80b = MLOAD v7d6(0x40)
    0x80f: v80f = SUB v7d9, v80b
    0x810: v810(0xc0) = CONST 
    0x812: v812 = ADD v810(0xc0), v80f
    0x814: LOG1 v80b, v812, v7a5(0x6effdda786735d5033bfad5f53e5131abcced9e52be6c507b62d639685fbed6d)
    0x821: JUMP v173(0x17c50)

    Begin block 0x17c50
    prev=[0x7d5], succ=[]
    =================================
    0x17c51: STOP 

    Begin block 0x189a0x165
    prev=[0x18920x165], succ=[]
    =================================
    0x189a0x165: v165189a(0x0) = CONST 
    0x189d0x165: REVERT v165189a(0x0), v165189a(0x0)

    Begin block 0x15700x165
    prev=[0x155d0x165], succ=[0x15750x165]
    =================================
    0x15730x165: v1651573 = LT v1651562, v1827
    0x15740x165: v1651574 = ISZERO v1651573
    0x9ff80x165: v1659ff8(0x1575) = CONST 
    0xa0180x165: JUMP v1659ff8(0x1575)

}

function 0x185f(v185farg0, v185farg1, v185farg2) private {
    Begin block 0x185f
    prev=[], succ=[0x186d0x185f]
    =================================
    0x1860: v1860(0x0) = CONST 
    0x1862: v1862(0x186d) = CONST 
    0x1867: v1867 = GT v185farg0, v185farg1
    0x1868: v1868 = ISZERO v1867
    0x1869: v1869(0x1892) = CONST 
    0x186c: CALLPRIVATE v1869(0x1892), v1868, v1862(0x186d)

    Begin block 0x186d0x185f
    prev=[0x185f], succ=[]
    =================================
    0x18700x185f: v185f1870 = SUB v185farg1, v185farg0
    0x18720x185f: RETURNPRIVATE v185farg2, v185f1870

}

function 0x1873(v1873arg0, v1873arg1, v1873arg2) private {
    Begin block 0x1873
    prev=[], succ=[0x1883, 0x15750x1873]
    =================================
    0x1874: v1874(0x0) = CONST 
    0x1878: v1878 = MUL v1873arg0, v1873arg1
    0x1879: v1879(0x18199) = CONST 
    0x187d: v187d = ISZERO v1873arg1
    0x187f: v187f(0x1575) = CONST 
    0x1882: JUMPI v187f(0x1575), v187d

    Begin block 0x1883
    prev=[0x1873], succ=[0x188e, 0x188f]
    =================================
    0x1888: v1888 = ISZERO v1873arg1
    0x1889: v1889 = ISZERO v1888
    0x188a: v188a(0x188f) = CONST 
    0x188d: JUMPI v188a(0x188f), v1889

    Begin block 0x188e
    prev=[0x1883], succ=[]
    =================================
    0x188e: THROW 

    Begin block 0x188f
    prev=[0x1883], succ=[0x18920x1873]
    =================================
    0x1890: v1890 = DIV v1878, v1873arg1
    0x1891: v1891 = EQ v1890, v1873arg0
    0xbdf8: vbdf8(0x1892) = CONST 
    0xbe18: JUMP vbdf8(0x1892)

    Begin block 0x18920x1873
    prev=[0x188f, 0x15750x1873], succ=[0x189a0x1873, 0x189e0x1873]
    =================================
    0x18920x1873_0x0: v18921873_0 = PHI v187d, v1891
    0x18940x1873: v18731894 = ISZERO v18921873_0
    0x18950x1873: v18731895 = ISZERO v18731894
    0x18960x1873: v18731896(0x189e) = CONST 
    0x18990x1873: JUMPI v18731896(0x189e), v18731895

    Begin block 0x189a0x1873
    prev=[0x18920x1873], succ=[]
    =================================
    0x189a0x1873: v1873189a(0x0) = CONST 
    0x189d0x1873: REVERT v1873189a(0x0), v1873189a(0x0)

    Begin block 0x189e0x1873
    prev=[0x18920x1873], succ=[0x18199]
    =================================
    0x18a00x1873: JUMP v1879(0x18199)

    Begin block 0x18199
    prev=[0x189e0x1873], succ=[]
    =================================
    0x1819f: RETURNPRIVATE v1873arg2, v1878

    Begin block 0x15750x1873
    prev=[0x1873], succ=[0x18920x1873]
    =================================
    0x15760x1873: v18731576(0x1892) = CONST 
    0x15790x1873: JUMP v18731576(0x1892)

}

function 0x1892(v1892arg0, v1892arg1) private {
    Begin block 0x1892
    prev=[], succ=[0x189a0x1892, 0x189e0x1892]
    =================================
    0x1894: v1894 = ISZERO v1892arg0
    0x1895: v1895 = ISZERO v1894
    0x1896: v1896(0x189e) = CONST 
    0x1899: JUMPI v1896(0x189e), v1895

    Begin block 0x189a0x1892
    prev=[0x1892], succ=[]
    =================================
    0x189a0x1892: v1892189a(0x0) = CONST 
    0x189d0x1892: REVERT v1892189a(0x0), v1892189a(0x0)

    Begin block 0x189e0x1892
    prev=[0x1892], succ=[]
    =================================
    0x18a00x1892: RETURNPRIVATE v1892arg1

}

function order(address,uint256,address,uint256,uint256,uint256)() public {
    Begin block 0x1b6
    prev=[], succ=[0x1be, 0x1c2]
    =================================
    0x1b7: v1b7 = CALLVALUE 
    0x1b9: v1b9 = ISZERO v1b7
    0x1ba: v1ba(0x1c2) = CONST 
    0x1bd: JUMPI v1ba(0x1c2), v1b9

    Begin block 0x1be
    prev=[0x1b6], succ=[]
    =================================
    0x1be: v1be(0x0) = CONST 
    0x1c1: REVERT v1be(0x0), v1be(0x0)

    Begin block 0x1c2
    prev=[0x1b6], succ=[0x822]
    =================================
    0x1c4: v1c4(0x17c71) = CONST 
    0x1c7: v1c7(0x1) = CONST 
    0x1c9: v1c9(0xa0) = CONST 
    0x1cb: v1cb(0x2) = CONST 
    0x1cd: v1cd(0x10000000000000000000000000000000000000000) = EXP v1cb(0x2), v1c9(0xa0)
    0x1ce: v1ce(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1cd(0x10000000000000000000000000000000000000000), v1c7(0x1)
    0x1cf: v1cf(0x4) = CONST 
    0x1d1: v1d1 = CALLDATALOAD v1cf(0x4)
    0x1d3: v1d3 = AND v1ce(0xffffffffffffffffffffffffffffffffffffffff), v1d1
    0x1d5: v1d5(0x24) = CONST 
    0x1d7: v1d7 = CALLDATALOAD v1d5(0x24)
    0x1d9: v1d9(0x44) = CONST 
    0x1db: v1db = CALLDATALOAD v1d9(0x44)
    0x1dc: v1dc = AND v1db, v1ce(0xffffffffffffffffffffffffffffffffffffffff)
    0x1dd: v1dd(0x64) = CONST 
    0x1df: v1df = CALLDATALOAD v1dd(0x64)
    0x1e0: v1e0(0x84) = CONST 
    0x1e2: v1e2 = CALLDATALOAD v1e0(0x84)
    0x1e3: v1e3(0xa4) = CONST 
    0x1e5: v1e5 = CALLDATALOAD v1e3(0xa4)
    0x1e6: v1e6(0x822) = CONST 
    0x1e9: JUMP v1e6(0x822)

    Begin block 0x822
    prev=[0x1c2], succ=[0x893, 0x89c]
    =================================
    0x823: v823(0x40) = CONST 
    0x826: v826 = MLOAD v823(0x40)
    0x827: v827(0x1000000000000000000000000) = CONST 
    0x835: v835 = ADDRESS 
    0x837: v837 = MUL v827(0x1000000000000000000000000), v835
    0x839: MSTORE v826, v837
    0x83a: v83a(0x1) = CONST 
    0x83c: v83c(0xa0) = CONST 
    0x83e: v83e(0x2) = CONST 
    0x840: v840(0x10000000000000000000000000000000000000000) = EXP v83e(0x2), v83c(0xa0)
    0x841: v841(0xffffffffffffffffffffffffffffffffffffffff) = SUB v840(0x10000000000000000000000000000000000000000), v83a(0x1)
    0x844: v844 = AND v1d3, v841(0xffffffffffffffffffffffffffffffffffffffff)
    0x846: v846 = MUL v827(0x1000000000000000000000000), v844
    0x847: v847(0x14) = CONST 
    0x84a: v84a = ADD v826, v847(0x14)
    0x84b: MSTORE v84a, v846
    0x84c: v84c(0x28) = CONST 
    0x84f: v84f = ADD v826, v84c(0x28)
    0x852: MSTORE v84f, v1d7
    0x854: v854 = AND v1dc, v841(0xffffffffffffffffffffffffffffffffffffffff)
    0x855: v855 = MUL v854, v827(0x1000000000000000000000000)
    0x856: v856(0x48) = CONST 
    0x859: v859 = ADD v826, v856(0x48)
    0x85a: MSTORE v859, v855
    0x85b: v85b(0x5c) = CONST 
    0x85e: v85e = ADD v826, v85b(0x5c)
    0x861: MSTORE v85e, v1df
    0x862: v862(0x7c) = CONST 
    0x865: v865 = ADD v826, v862(0x7c)
    0x868: MSTORE v865, v1e2
    0x869: v869(0x9c) = CONST 
    0x86c: v86c = ADD v826, v869(0x9c)
    0x86f: MSTORE v86c, v1e5
    0x871: v871 = MLOAD v823(0x40)
    0x872: v872(0x0) = CONST 
    0x875: v875(0x2) = CONST 
    0x878: v878(0xbc) = CONST 
    0x87c: v87c = ADD v826, v878(0xbc)
    0x87e: v87e(0x20) = CONST 
    0x885: v885 = SUB v826, v871
    0x886: v886 = ADD v885, v878(0xbc)
    0x88a: v88a = GAS 
    0x88b: v88b = CALL v88a, v875(0x2), v872(0x0), v871, v886, v871, v87e(0x20)
    0x88c: v88c = ISZERO v88b
    0x88e: v88e = ISZERO v88c
    0x88f: v88f(0x89c) = CONST 
    0x892: JUMPI v88f(0x89c), v88e

    Begin block 0x893
    prev=[0x822], succ=[]
    =================================
    0x893: v893 = RETURNDATASIZE 
    0x894: v894(0x0) = CONST 
    0x897: RETURNDATACOPY v894(0x0), v894(0x0), v893
    0x898: v898 = RETURNDATASIZE 
    0x899: v899(0x0) = CONST 
    0x89b: REVERT v899(0x0), v898

    Begin block 0x89c
    prev=[0x822], succ=[0x8ad, 0x8b1]
    =================================
    0x8a0: v8a0(0x40) = CONST 
    0x8a2: v8a2 = MLOAD v8a0(0x40)
    0x8a3: v8a3 = RETURNDATASIZE 
    0x8a4: v8a4(0x20) = CONST 
    0x8a7: v8a7 = LT v8a3, v8a4(0x20)
    0x8a8: v8a8 = ISZERO v8a7
    0x8a9: v8a9(0x8b1) = CONST 
    0x8ac: JUMPI v8a9(0x8b1), v8a8

    Begin block 0x8ad
    prev=[0x89c], succ=[]
    =================================
    0x8ad: v8ad(0x0) = CONST 
    0x8b0: REVERT v8ad(0x0), v8ad(0x0)

    Begin block 0x8b1
    prev=[0x89c], succ=[0x17c71]
    =================================
    0x8b3: v8b3 = MLOAD v8a2
    0x8b4: v8b4 = CALLER 
    0x8b5: v8b5(0x0) = CONST 
    0x8b9: MSTORE v8b5(0x0), v8b4
    0x8ba: v8ba(0x7) = CONST 
    0x8bc: v8bc(0x20) = CONST 
    0x8c0: MSTORE v8bc(0x20), v8ba(0x7)
    0x8c1: v8c1(0x40) = CONST 
    0x8c5: v8c5 = SHA3 v8b5(0x0), v8c1(0x40)
    0x8c8: MSTORE v8b5(0x0), v8b3
    0x8ca: MSTORE v8bc(0x20), v8c5
    0x8ce: v8ce = SHA3 v8b5(0x0), v8c1(0x40)
    0x8d0: v8d0 = SLOAD v8ce
    0x8d1: v8d1(0xff) = CONST 
    0x8d3: v8d3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v8d1(0xff)
    0x8d4: v8d4 = AND v8d3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v8d0
    0x8d5: v8d5(0x1) = CONST 
    0x8d7: v8d7 = OR v8d5(0x1), v8d4
    0x8d9: SSTORE v8ce, v8d7
    0x8db: v8db = MLOAD v8c1(0x40)
    0x8dc: v8dc(0x1) = CONST 
    0x8de: v8de(0xa0) = CONST 
    0x8e0: v8e0(0x2) = CONST 
    0x8e2: v8e2(0x10000000000000000000000000000000000000000) = EXP v8e0(0x2), v8de(0xa0)
    0x8e3: v8e3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8e2(0x10000000000000000000000000000000000000000), v8dc(0x1)
    0x8e6: v8e6 = AND v8e3(0xffffffffffffffffffffffffffffffffffffffff), v1d3
    0x8e8: MSTORE v8db, v8e6
    0x8eb: v8eb = ADD v8db, v8bc(0x20)
    0x8ee: MSTORE v8eb, v1d7
    0x8f1: v8f1 = AND v1dc, v8e3(0xffffffffffffffffffffffffffffffffffffffff)
    0x8f4: v8f4 = ADD v8c1(0x40), v8db
    0x8f5: MSTORE v8f4, v8f1
    0x8f6: v8f6(0x60) = CONST 
    0x8f9: v8f9 = ADD v8db, v8f6(0x60)
    0x8fc: MSTORE v8f9, v1df
    0x8fd: v8fd(0x80) = CONST 
    0x900: v900 = ADD v8db, v8fd(0x80)
    0x903: MSTORE v900, v1e2
    0x904: v904(0xa0) = CONST 
    0x907: v907 = ADD v8db, v904(0xa0)
    0x90a: MSTORE v907, v1e5
    0x90b: v90b(0xc0) = CONST 
    0x90e: v90e = ADD v8db, v90b(0xc0)
    0x912: MSTORE v90e, v8b4
    0x913: v913 = MLOAD v8c1(0x40)
    0x917: v917(0x3f7f2eda73683c21a15f9435af1028c93185b5f1fa38270762dc32be606b3e85) = CONST 
    0x93c: v93c = SUB v8db, v913
    0x93d: v93d(0xe0) = CONST 
    0x93f: v93f = ADD v93d(0xe0), v93c
    0x941: LOG1 v913, v93f, v917(0x3f7f2eda73683c21a15f9435af1028c93185b5f1fa38270762dc32be606b3e85)
    0x949: JUMP v1c4(0x17c71)

    Begin block 0x17c71
    prev=[0x8b1], succ=[]
    =================================
    0x17c72: STOP 

}

function orderFills(address,bytes32)() public {
    Begin block 0x1ea
    prev=[], succ=[0x1f2, 0x1f6]
    =================================
    0x1eb: v1eb = CALLVALUE 
    0x1ed: v1ed = ISZERO v1eb
    0x1ee: v1ee(0x1f6) = CONST 
    0x1f1: JUMPI v1ee(0x1f6), v1ed

    Begin block 0x1f2
    prev=[0x1ea], succ=[]
    =================================
    0x1f2: v1f2(0x0) = CONST 
    0x1f5: REVERT v1f2(0x0), v1f2(0x0)

    Begin block 0x1f6
    prev=[0x1ea], succ=[0x94a]
    =================================
    0x1f8: v1f8(0x17c92) = CONST 
    0x1fb: v1fb(0x1) = CONST 
    0x1fd: v1fd(0xa0) = CONST 
    0x1ff: v1ff(0x2) = CONST 
    0x201: v201(0x10000000000000000000000000000000000000000) = EXP v1ff(0x2), v1fd(0xa0)
    0x202: v202(0xffffffffffffffffffffffffffffffffffffffff) = SUB v201(0x10000000000000000000000000000000000000000), v1fb(0x1)
    0x203: v203(0x4) = CONST 
    0x205: v205 = CALLDATALOAD v203(0x4)
    0x206: v206 = AND v205, v202(0xffffffffffffffffffffffffffffffffffffffff)
    0x207: v207(0x24) = CONST 
    0x209: v209 = CALLDATALOAD v207(0x24)
    0x20a: v20a(0x94a) = CONST 
    0x20d: JUMP v20a(0x94a)

    Begin block 0x94a
    prev=[0x1f6], succ=[0x17c92]
    =================================
    0x94b: v94b(0x8) = CONST 
    0x94d: v94d(0x20) = CONST 
    0x951: MSTORE v94d(0x20), v94b(0x8)
    0x952: v952(0x0) = CONST 
    0x956: MSTORE v952(0x0), v206
    0x957: v957(0x40) = CONST 
    0x95b: v95b = SHA3 v952(0x0), v957(0x40)
    0x95e: MSTORE v94d(0x20), v95b
    0x961: MSTORE v952(0x0), v209
    0x963: v963 = SHA3 v952(0x0), v957(0x40)
    0x964: v964 = SLOAD v963
    0x966: JUMP v1f8(0x17c92)

    Begin block 0x17c92
    prev=[0x94a], succ=[]
    =================================
    0x17c93: v17c93(0x40) = CONST 
    0x17c96: v17c96 = MLOAD v17c93(0x40)
    0x17c99: MSTORE v17c96, v964
    0x17c9a: v17c9a = MLOAD v17c93(0x40)
    0x17c9e: v17c9e = SUB v17c96, v17c9a
    0x17c9f: v17c9f(0x20) = CONST 
    0x17ca1: v17ca1 = ADD v17c9f(0x20), v17c9e
    0x17ca3: RETURN v17c9a, v17ca1

}

function cancelOrder(address,uint256,address,uint256,uint256,uint256,uint8,bytes32,bytes32)() public {
    Begin block 0x220
    prev=[], succ=[0x228, 0x22c]
    =================================
    0x221: v221 = CALLVALUE 
    0x223: v223 = ISZERO v221
    0x224: v224(0x22c) = CONST 
    0x227: JUMPI v224(0x22c), v223

    Begin block 0x228
    prev=[0x220], succ=[]
    =================================
    0x228: v228(0x0) = CONST 
    0x22b: REVERT v228(0x0), v228(0x0)

    Begin block 0x22c
    prev=[0x220], succ=[0x967]
    =================================
    0x22e: v22e(0x17cc3) = CONST 
    0x231: v231(0x1) = CONST 
    0x233: v233(0xa0) = CONST 
    0x235: v235(0x2) = CONST 
    0x237: v237(0x10000000000000000000000000000000000000000) = EXP v235(0x2), v233(0xa0)
    0x238: v238(0xffffffffffffffffffffffffffffffffffffffff) = SUB v237(0x10000000000000000000000000000000000000000), v231(0x1)
    0x239: v239(0x4) = CONST 
    0x23b: v23b = CALLDATALOAD v239(0x4)
    0x23d: v23d = AND v238(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0x23f: v23f(0x24) = CONST 
    0x241: v241 = CALLDATALOAD v23f(0x24)
    0x243: v243(0x44) = CONST 
    0x245: v245 = CALLDATALOAD v243(0x44)
    0x246: v246 = AND v245, v238(0xffffffffffffffffffffffffffffffffffffffff)
    0x247: v247(0x64) = CONST 
    0x249: v249 = CALLDATALOAD v247(0x64)
    0x24a: v24a(0x84) = CONST 
    0x24c: v24c = CALLDATALOAD v24a(0x84)
    0x24d: v24d(0xa4) = CONST 
    0x24f: v24f = CALLDATALOAD v24d(0xa4)
    0x250: v250(0xff) = CONST 
    0x252: v252(0xc4) = CONST 
    0x254: v254 = CALLDATALOAD v252(0xc4)
    0x255: v255 = AND v254, v250(0xff)
    0x256: v256(0xe4) = CONST 
    0x258: v258 = CALLDATALOAD v256(0xe4)
    0x259: v259(0x104) = CONST 
    0x25c: v25c = CALLDATALOAD v259(0x104)
    0x25d: v25d(0x967) = CONST 
    0x260: JUMP v25d(0x967)

    Begin block 0x967
    prev=[0x22c], succ=[0x9d8, 0x9e1]
    =================================
    0x968: v968(0x40) = CONST 
    0x96b: v96b = MLOAD v968(0x40)
    0x96c: v96c(0x1000000000000000000000000) = CONST 
    0x97a: v97a = ADDRESS 
    0x97c: v97c = MUL v96c(0x1000000000000000000000000), v97a
    0x97e: MSTORE v96b, v97c
    0x97f: v97f(0x1) = CONST 
    0x981: v981(0xa0) = CONST 
    0x983: v983(0x2) = CONST 
    0x985: v985(0x10000000000000000000000000000000000000000) = EXP v983(0x2), v981(0xa0)
    0x986: v986(0xffffffffffffffffffffffffffffffffffffffff) = SUB v985(0x10000000000000000000000000000000000000000), v97f(0x1)
    0x989: v989 = AND v23d, v986(0xffffffffffffffffffffffffffffffffffffffff)
    0x98b: v98b = MUL v96c(0x1000000000000000000000000), v989
    0x98c: v98c(0x14) = CONST 
    0x98f: v98f = ADD v96b, v98c(0x14)
    0x990: MSTORE v98f, v98b
    0x991: v991(0x28) = CONST 
    0x994: v994 = ADD v96b, v991(0x28)
    0x997: MSTORE v994, v241
    0x999: v999 = AND v246, v986(0xffffffffffffffffffffffffffffffffffffffff)
    0x99a: v99a = MUL v999, v96c(0x1000000000000000000000000)
    0x99b: v99b(0x48) = CONST 
    0x99e: v99e = ADD v96b, v99b(0x48)
    0x99f: MSTORE v99e, v99a
    0x9a0: v9a0(0x5c) = CONST 
    0x9a3: v9a3 = ADD v96b, v9a0(0x5c)
    0x9a6: MSTORE v9a3, v249
    0x9a7: v9a7(0x7c) = CONST 
    0x9aa: v9aa = ADD v96b, v9a7(0x7c)
    0x9ad: MSTORE v9aa, v24c
    0x9ae: v9ae(0x9c) = CONST 
    0x9b1: v9b1 = ADD v96b, v9ae(0x9c)
    0x9b4: MSTORE v9b1, v24f
    0x9b6: v9b6 = MLOAD v968(0x40)
    0x9b7: v9b7(0x0) = CONST 
    0x9ba: v9ba(0x2) = CONST 
    0x9bd: v9bd(0xbc) = CONST 
    0x9c1: v9c1 = ADD v96b, v9bd(0xbc)
    0x9c3: v9c3(0x20) = CONST 
    0x9ca: v9ca = SUB v96b, v9b6
    0x9cb: v9cb = ADD v9ca, v9bd(0xbc)
    0x9cf: v9cf = GAS 
    0x9d0: v9d0 = CALL v9cf, v9ba(0x2), v9b7(0x0), v9b6, v9cb, v9b6, v9c3(0x20)
    0x9d1: v9d1 = ISZERO v9d0
    0x9d3: v9d3 = ISZERO v9d1
    0x9d4: v9d4(0x9e1) = CONST 
    0x9d7: JUMPI v9d4(0x9e1), v9d3

    Begin block 0x9d8
    prev=[0x967], succ=[]
    =================================
    0x9d8: v9d8 = RETURNDATASIZE 
    0x9d9: v9d9(0x0) = CONST 
    0x9dc: RETURNDATACOPY v9d9(0x0), v9d9(0x0), v9d8
    0x9dd: v9dd = RETURNDATASIZE 
    0x9de: v9de(0x0) = CONST 
    0x9e0: REVERT v9de(0x0), v9dd

    Begin block 0x9e1
    prev=[0x967], succ=[0x9f2, 0x9f6]
    =================================
    0x9e5: v9e5(0x40) = CONST 
    0x9e7: v9e7 = MLOAD v9e5(0x40)
    0x9e8: v9e8 = RETURNDATASIZE 
    0x9e9: v9e9(0x20) = CONST 
    0x9ec: v9ec = LT v9e8, v9e9(0x20)
    0x9ed: v9ed = ISZERO v9ec
    0x9ee: v9ee(0x9f6) = CONST 
    0x9f1: JUMPI v9ee(0x9f6), v9ed

    Begin block 0x9f2
    prev=[0x9e1], succ=[]
    =================================
    0x9f2: v9f2(0x0) = CONST 
    0x9f5: REVERT v9f2(0x0), v9f2(0x0)

    Begin block 0x9f6
    prev=[0x9e1], succ=[0xa1f, 0xac4]
    =================================
    0x9f8: v9f8 = MLOAD v9e7
    0x9f9: v9f9 = CALLER 
    0x9fa: v9fa(0x0) = CONST 
    0x9fe: MSTORE v9fa(0x0), v9f9
    0x9ff: v9ff(0x7) = CONST 
    0xa01: va01(0x20) = CONST 
    0xa05: MSTORE va01(0x20), v9ff(0x7)
    0xa06: va06(0x40) = CONST 
    0xa0a: va0a = SHA3 v9fa(0x0), va06(0x40)
    0xa0d: MSTORE v9fa(0x0), v9f8
    0xa10: MSTORE va01(0x20), va0a
    0xa12: va12 = SHA3 v9fa(0x0), va06(0x40)
    0xa13: va13 = SLOAD va12
    0xa17: va17(0xff) = CONST 
    0xa19: va19 = AND va17(0xff), va13
    0xa1b: va1b(0xac4) = CONST 
    0xa1e: JUMPI va1b(0xac4), va19

    Begin block 0xa1f
    prev=[0x9f6], succ=[0xaa6, 0xaaf]
    =================================
    0xa20: va20(0x40) = CONST 
    0xa23: va23 = MLOAD va20(0x40)
    0xa24: va24(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000) = CONST 
    0xa46: MSTORE va23, va24(0x19457468657265756d205369676e6564204d6573736167653a0a333200000000)
    0xa47: va47(0x1c) = CONST 
    0xa4a: va4a = ADD va23, va47(0x1c)
    0xa4d: MSTORE va4a, v9f8
    0xa4f: va4f = MLOAD va20(0x40)
    0xa53: va53 = SUB va23, va4f
    0xa54: va54(0x3c) = CONST 
    0xa56: va56 = ADD va54(0x3c), va53
    0xa58: va58 = SHA3 va4f, va56
    0xa59: va59(0x0) = CONST 
    0xa5d: MSTORE va4f, va59(0x0)
    0xa5e: va5e(0x20) = CONST 
    0xa62: va62 = ADD va5e(0x20), va4f
    0xa65: MSTORE va20(0x40), va62
    0xa69: MSTORE va62, va58
    0xa6a: va6a(0xff) = CONST 
    0xa6d: va6d = AND v255, va6a(0xff)
    0xa70: va70 = ADD va20(0x40), va4f
    0xa71: MSTORE va70, va6d
    0xa72: va72(0x60) = CONST 
    0xa75: va75 = ADD va4f, va72(0x60)
    0xa78: MSTORE va75, v258
    0xa79: va79(0x80) = CONST 
    0xa7c: va7c = ADD va4f, va79(0x80)
    0xa7f: MSTORE va7c, v25c
    0xa81: va81 = MLOAD va20(0x40)
    0xa82: va82 = CALLER 
    0xa84: va84(0x1) = CONST 
    0xa87: va87(0xa0) = CONST 
    0xa8b: va8b = ADD va4f, va87(0xa0)
    0xa8e: va8e(0x1f) = CONST 
    0xa90: va90(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT va8e(0x1f)
    0xa92: va92 = ADD va81, va90(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0xa97: va97 = SUB va4f, va81
    0xa9a: va9a = ADD va87(0xa0), va97
    0xa9d: va9d = GAS 
    0xa9e: va9e = CALL va9d, va84(0x1), va59(0x0), va81, va9a, va92, va5e(0x20)
    0xa9f: va9f = ISZERO va9e
    0xaa1: vaa1 = ISZERO va9f
    0xaa2: vaa2(0xaaf) = CONST 
    0xaa5: JUMPI vaa2(0xaaf), vaa1

    Begin block 0xaa6
    prev=[0xa1f], succ=[]
    =================================
    0xaa6: vaa6 = RETURNDATASIZE 
    0xaa7: vaa7(0x0) = CONST 
    0xaaa: RETURNDATACOPY vaa7(0x0), vaa7(0x0), vaa6
    0xaab: vaab = RETURNDATASIZE 
    0xaac: vaac(0x0) = CONST 
    0xaae: REVERT vaac(0x0), vaab

    Begin block 0xaaf
    prev=[0xa1f], succ=[0xac4]
    =================================
    0xab3: vab3(0x20) = CONST 
    0xab5: vab5(0x40) = CONST 
    0xab7: vab7 = MLOAD vab5(0x40)
    0xab8: vab8 = SUB vab7, vab3(0x20)
    0xab9: vab9 = MLOAD vab8
    0xaba: vaba(0x1) = CONST 
    0xabc: vabc(0xa0) = CONST 
    0xabe: vabe(0x2) = CONST 
    0xac0: vac0(0x10000000000000000000000000000000000000000) = EXP vabe(0x2), vabc(0xa0)
    0xac1: vac1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vac0(0x10000000000000000000000000000000000000000), vaba(0x1)
    0xac2: vac2 = AND vac1(0xffffffffffffffffffffffffffffffffffffffff), vab9
    0xac3: vac3 = EQ vac2, va82
    0x4ff8: v4ff8(0xac4) = CONST 
    0x5018: JUMP v4ff8(0xac4)

    Begin block 0xac4
    prev=[0x9f6, 0xaaf], succ=[0xacb, 0xacf]
    =================================
    0xac4_0x0: vac4_0 = PHI va19, vac3
    0xac5: vac5 = ISZERO vac4_0
    0xac6: vac6 = ISZERO vac5
    0xac7: vac7(0xacf) = CONST 
    0xaca: JUMPI vac7(0xacf), vac6

    Begin block 0xacb
    prev=[0xac4], succ=[]
    =================================
    0xacb: vacb(0x0) = CONST 
    0xace: REVERT vacb(0x0), vacb(0x0)

    Begin block 0xacf
    prev=[0xac4], succ=[0x17cc3]
    =================================
    0xad0: vad0 = CALLER 
    0xad1: vad1(0x0) = CONST 
    0xad5: MSTORE vad1(0x0), vad0
    0xad6: vad6(0x8) = CONST 
    0xad8: vad8(0x20) = CONST 
    0xadc: MSTORE vad8(0x20), vad6(0x8)
    0xadd: vadd(0x40) = CONST 
    0xae1: vae1 = SHA3 vad1(0x0), vadd(0x40)
    0xae4: MSTORE vad1(0x0), v9f8
    0xae6: MSTORE vad8(0x20), vae1
    0xaea: vaea = SHA3 vad1(0x0), vadd(0x40)
    0xaed: SSTORE vaea, v241
    0xaef: vaef = MLOAD vadd(0x40)
    0xaf0: vaf0(0x1) = CONST 
    0xaf2: vaf2(0xa0) = CONST 
    0xaf4: vaf4(0x2) = CONST 
    0xaf6: vaf6(0x10000000000000000000000000000000000000000) = EXP vaf4(0x2), vaf2(0xa0)
    0xaf7: vaf7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaf6(0x10000000000000000000000000000000000000000), vaf0(0x1)
    0xafa: vafa = AND vaf7(0xffffffffffffffffffffffffffffffffffffffff), v23d
    0xafc: MSTORE vaef, vafa
    0xaff: vaff = ADD vaef, vad8(0x20)
    0xb02: MSTORE vaff, v241
    0xb05: vb05 = AND v246, vaf7(0xffffffffffffffffffffffffffffffffffffffff)
    0xb08: vb08 = ADD vadd(0x40), vaef
    0xb09: MSTORE vb08, vb05
    0xb0a: vb0a(0x60) = CONST 
    0xb0d: vb0d = ADD vaef, vb0a(0x60)
    0xb10: MSTORE vb0d, v249
    0xb11: vb11(0x80) = CONST 
    0xb14: vb14 = ADD vaef, vb11(0x80)
    0xb17: MSTORE vb14, v24c
    0xb18: vb18(0xa0) = CONST 
    0xb1b: vb1b = ADD vaef, vb18(0xa0)
    0xb1e: MSTORE vb1b, v24f
    0xb1f: vb1f(0xc0) = CONST 
    0xb22: vb22 = ADD vaef, vb1f(0xc0)
    0xb26: MSTORE vb22, vad0
    0xb27: vb27(0xff) = CONST 
    0xb2a: vb2a = AND v255, vb27(0xff)
    0xb2b: vb2b(0xe0) = CONST 
    0xb2e: vb2e = ADD vaef, vb2b(0xe0)
    0xb2f: MSTORE vb2e, vb2a
    0xb30: vb30(0x100) = CONST 
    0xb34: vb34 = ADD vaef, vb30(0x100)
    0xb37: MSTORE vb34, v258
    0xb38: vb38(0x120) = CONST 
    0xb3c: vb3c = ADD vaef, vb38(0x120)
    0xb3f: MSTORE vb3c, v25c
    0xb40: vb40 = MLOAD vadd(0x40)
    0xb41: vb41(0x1e0b760c386003e9cb9bcf4fcf3997886042859d9b6ed6320e804597fcdb28b0) = CONST 
    0xb65: vb65 = SUB vaef, vb40
    0xb66: vb66(0x140) = CONST 
    0xb69: vb69 = ADD vb66(0x140), vb65
    0xb6b: LOG1 vb40, vb69, vb41(0x1e0b760c386003e9cb9bcf4fcf3997886042859d9b6ed6320e804597fcdb28b0)
    0xb76: JUMP v22e(0x17cc3)

    Begin block 0x17cc3
    prev=[0xacf], succ=[]
    =================================
    0x17cc4: STOP 

}

function withdraw(uint256)() public {
    Begin block 0x261
    prev=[], succ=[0x269, 0x26d]
    =================================
    0x262: v262 = CALLVALUE 
    0x264: v264 = ISZERO v262
    0x265: v265(0x26d) = CONST 
    0x268: JUMPI v265(0x26d), v264

    Begin block 0x269
    prev=[0x261], succ=[]
    =================================
    0x269: v269(0x0) = CONST 
    0x26c: REVERT v269(0x0), v269(0x0)

    Begin block 0x26d
    prev=[0x261], succ=[0xb77]
    =================================
    0x26f: v26f(0x17ce4) = CONST 
    0x272: v272(0x4) = CONST 
    0x274: v274 = CALLDATALOAD v272(0x4)
    0x275: v275(0xb77) = CONST 
    0x278: JUMP v275(0xb77)

    Begin block 0xb77
    prev=[0x26d], succ=[0xb9c, 0xba0]
    =================================
    0xb78: vb78 = CALLER 
    0xb79: vb79(0x0) = CONST 
    0xb7d: MSTORE vb79(0x0), vb78
    0xb7e: vb7e(0x0) = CONST 
    0xb81: vb81 = MLOAD vb7e(0x0)
    0xb82: vb82(0x20) = CONST 
    0xb84: vb84(0x18a2) = CONST 
    0xb8c: MSTORE vb7e(0x0), vb81
    0xb8d: vb8d(0x20) = CONST 
    0xb8f: MSTORE vb8d(0x20), v52a3c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8)
    0xb90: vb90(0x40) = CONST 
    0xb93: vb93 = SHA3 vb79(0x0), vb90(0x40)
    0xb94: vb94 = SLOAD vb93
    0xb96: vb96 = GT v274, vb94
    0xb97: vb97 = ISZERO vb96
    0xb98: vb98(0xba0) = CONST 
    0xb9b: JUMPI vb98(0xba0), vb97
    0x52a3c: v52a3c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8) = CONST 

    Begin block 0xb9c
    prev=[0xb77], succ=[]
    =================================
    0xb9c: vb9c(0x0) = CONST 
    0xb9f: REVERT vb9c(0x0), vb9c(0x0)

    Begin block 0xba0
    prev=[0xb77], succ=[0xbc7]
    =================================
    0xba1: vba1 = CALLER 
    0xba2: vba2(0x0) = CONST 
    0xba6: MSTORE vba2(0x0), vba1
    0xba7: vba7(0x0) = CONST 
    0xbaa: vbaa = MLOAD vba7(0x0)
    0xbab: vbab(0x20) = CONST 
    0xbad: vbad(0x18a2) = CONST 
    0xbb5: MSTORE vba7(0x0), vbaa
    0xbb6: vbb6(0x20) = CONST 
    0xbb8: MSTORE vbb6(0x20), v53e3c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8)
    0xbb9: vbb9(0x40) = CONST 
    0xbbc: vbbc = SHA3 vba2(0x0), vbb9(0x40)
    0xbbd: vbbd = SLOAD vbbc
    0xbbe: vbbe(0xbc7) = CONST 
    0xbc3: vbc3(0x185f) = CONST 
    0xbc6: vbc6_0 = CALLPRIVATE vbc3(0x185f), v274, vbbd, vbbe(0xbc7)
    0x53e3c: v53e3c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8) = CONST 

    Begin block 0xbc7
    prev=[0xba0], succ=[0xc01, 0xc05]
    =================================
    0xbc8: vbc8 = CALLER 
    0xbc9: vbc9(0x0) = CONST 
    0xbcd: MSTORE vbc9(0x0), vbc8
    0xbce: vbce(0x0) = CONST 
    0xbd1: vbd1 = MLOAD vbce(0x0)
    0xbd2: vbd2(0x20) = CONST 
    0xbd4: vbd4(0x18a2) = CONST 
    0xbdc: MSTORE vbce(0x0), vbd1
    0xbdd: vbdd(0x20) = CONST 
    0xbdf: MSTORE vbdd(0x20), v5523c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8)
    0xbe0: vbe0(0x40) = CONST 
    0xbe4: vbe4 = SHA3 vbc9(0x0), vbe0(0x40)
    0xbe8: SSTORE vbe4, vbc6_0
    0xbea: vbea = MLOAD vbe0(0x40)
    0xbf5: vbf5 = GAS 
    0xbf6: vbf6 = CALL vbf5, vbc8, v274, vbea, vbc9(0x0), vbea, vbc9(0x0)
    0xbfb: vbfb = ISZERO vbf6
    0xbfc: vbfc = ISZERO vbfb
    0xbfd: vbfd(0xc05) = CONST 
    0xc00: JUMPI vbfd(0xc05), vbfc
    0x5523c: v5523c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8) = CONST 

    Begin block 0xc01
    prev=[0xbc7], succ=[]
    =================================
    0xc01: vc01(0x0) = CONST 
    0xc04: REVERT vc01(0x0), vc01(0x0)

    Begin block 0xc05
    prev=[0xbc7], succ=[0x17ce4]
    =================================
    0xc06: vc06 = CALLER 
    0xc07: vc07(0x0) = CONST 
    0xc0b: MSTORE vc07(0x0), vc06
    0xc0c: vc0c(0x0) = CONST 
    0xc0f: vc0f = MLOAD vc0c(0x0)
    0xc10: vc10(0x20) = CONST 
    0xc12: vc12(0x18a2) = CONST 
    0xc1a: MSTORE vc0c(0x0), vc0f
    0xc1b: vc1b(0x20) = CONST 
    0xc1f: MSTORE vc1b(0x20), v5663c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8)
    0xc20: vc20(0x40) = CONST 
    0xc24: vc24 = SHA3 vc07(0x0), vc20(0x40)
    0xc25: vc25 = SLOAD vc24
    0xc27: vc27 = MLOAD vc20(0x40)
    0xc2a: MSTORE vc27, vc07(0x0)
    0xc2d: vc2d = ADD vc27, vc1b(0x20)
    0xc31: MSTORE vc2d, vc06
    0xc34: vc34 = ADD vc20(0x40), vc27
    0xc37: MSTORE vc34, v274
    0xc38: vc38(0x60) = CONST 
    0xc3b: vc3b = ADD vc27, vc38(0x60)
    0xc3c: MSTORE vc3b, vc25
    0xc3e: vc3e = MLOAD vc20(0x40)
    0xc3f: vc3f(0xf341246adaac6f497bc2a656f546ab9e182111d630394f0c57c710a59a2cb567) = CONST 
    0xc63: vc63 = SUB vc27, vc3e
    0xc64: vc64(0x80) = CONST 
    0xc66: vc66 = ADD vc64(0x80), vc63
    0xc68: LOG1 vc3e, vc66, vc3f(0xf341246adaac6f497bc2a656f546ab9e182111d630394f0c57c710a59a2cb567)
    0xc6a: JUMP v26f(0x17ce4)
    0x5663c: v5663c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8) = CONST 

    Begin block 0x17ce4
    prev=[0xc05], succ=[]
    =================================
    0x17ce5: STOP 

}

function depositToken(address,uint256)() public {
    Begin block 0x279
    prev=[], succ=[0x281, 0x285]
    =================================
    0x27a: v27a = CALLVALUE 
    0x27c: v27c = ISZERO v27a
    0x27d: v27d(0x285) = CONST 
    0x280: JUMPI v27d(0x285), v27c

    Begin block 0x281
    prev=[0x279], succ=[]
    =================================
    0x281: v281(0x0) = CONST 
    0x284: REVERT v281(0x0), v281(0x0)

    Begin block 0x285
    prev=[0x279], succ=[0xc6b]
    =================================
    0x287: v287(0x17d05) = CONST 
    0x28a: v28a(0x1) = CONST 
    0x28c: v28c(0xa0) = CONST 
    0x28e: v28e(0x2) = CONST 
    0x290: v290(0x10000000000000000000000000000000000000000) = EXP v28e(0x2), v28c(0xa0)
    0x291: v291(0xffffffffffffffffffffffffffffffffffffffff) = SUB v290(0x10000000000000000000000000000000000000000), v28a(0x1)
    0x292: v292(0x4) = CONST 
    0x294: v294 = CALLDATALOAD v292(0x4)
    0x295: v295 = AND v294, v291(0xffffffffffffffffffffffffffffffffffffffff)
    0x296: v296(0x24) = CONST 
    0x298: v298 = CALLDATALOAD v296(0x24)
    0x299: v299(0xc6b) = CONST 
    0x29c: JUMP v299(0xc6b)

    Begin block 0xc6b
    prev=[0x285], succ=[0xc7c, 0xc80]
    =================================
    0xc6c: vc6c(0x1) = CONST 
    0xc6e: vc6e(0xa0) = CONST 
    0xc70: vc70(0x2) = CONST 
    0xc72: vc72(0x10000000000000000000000000000000000000000) = EXP vc70(0x2), vc6e(0xa0)
    0xc73: vc73(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc72(0x10000000000000000000000000000000000000000), vc6c(0x1)
    0xc75: vc75 = AND v295, vc73(0xffffffffffffffffffffffffffffffffffffffff)
    0xc76: vc76 = ISZERO vc75
    0xc77: vc77 = ISZERO vc76
    0xc78: vc78(0xc80) = CONST 
    0xc7b: JUMPI vc78(0xc80), vc77

    Begin block 0xc7c
    prev=[0xc6b], succ=[]
    =================================
    0xc7c: vc7c(0x0) = CONST 
    0xc7f: REVERT vc7c(0x0), vc7c(0x0)

    Begin block 0xc80
    prev=[0xc6b], succ=[0xcea, 0xcee]
    =================================
    0xc81: vc81(0x40) = CONST 
    0xc84: vc84 = MLOAD vc81(0x40)
    0xc85: vc85(0x23b872dd00000000000000000000000000000000000000000000000000000000) = CONST 
    0xca7: MSTORE vc84, vc85(0x23b872dd00000000000000000000000000000000000000000000000000000000)
    0xca8: vca8 = CALLER 
    0xca9: vca9(0x4) = CONST 
    0xcac: vcac = ADD vc84, vca9(0x4)
    0xcad: MSTORE vcac, vca8
    0xcae: vcae = ADDRESS 
    0xcaf: vcaf(0x24) = CONST 
    0xcb2: vcb2 = ADD vc84, vcaf(0x24)
    0xcb3: MSTORE vcb2, vcae
    0xcb4: vcb4(0x44) = CONST 
    0xcb7: vcb7 = ADD vc84, vcb4(0x44)
    0xcba: MSTORE vcb7, v298
    0xcbc: vcbc = MLOAD vc81(0x40)
    0xcbd: vcbd(0x1) = CONST 
    0xcbf: vcbf(0xa0) = CONST 
    0xcc1: vcc1(0x2) = CONST 
    0xcc3: vcc3(0x10000000000000000000000000000000000000000) = EXP vcc1(0x2), vcbf(0xa0)
    0xcc4: vcc4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcc3(0x10000000000000000000000000000000000000000), vcbd(0x1)
    0xcc6: vcc6 = AND v295, vcc4(0xffffffffffffffffffffffffffffffffffffffff)
    0xcc8: vcc8(0x23b872dd) = CONST 
    0xcce: vcce(0x64) = CONST 
    0xcd2: vcd2 = ADD vc84, vcce(0x64)
    0xcd4: vcd4(0x20) = CONST 
    0xcdb: vcdb = SUB vc84, vcbc
    0xcdc: vcdc = ADD vcdb, vcce(0x64)
    0xcde: vcde(0x0) = CONST 
    0xce2: vce2 = EXTCODESIZE vcc6
    0xce3: vce3 = ISZERO vce2
    0xce5: vce5 = ISZERO vce3
    0xce6: vce6(0xcee) = CONST 
    0xce9: JUMPI vce6(0xcee), vce5

    Begin block 0xcea
    prev=[0xc80], succ=[]
    =================================
    0xcea: vcea(0x0) = CONST 
    0xced: REVERT vcea(0x0), vcea(0x0)

    Begin block 0xcee
    prev=[0xc80], succ=[0xcf9, 0xd02]
    =================================
    0xcf0: vcf0 = GAS 
    0xcf1: vcf1 = CALL vcf0, vcc6, vcde(0x0), vcbc, vcdc, vcbc, vcd4(0x20)
    0xcf2: vcf2 = ISZERO vcf1
    0xcf4: vcf4 = ISZERO vcf2
    0xcf5: vcf5(0xd02) = CONST 
    0xcf8: JUMPI vcf5(0xd02), vcf4

    Begin block 0xcf9
    prev=[0xcee], succ=[]
    =================================
    0xcf9: vcf9 = RETURNDATASIZE 
    0xcfa: vcfa(0x0) = CONST 
    0xcfd: RETURNDATACOPY vcfa(0x0), vcfa(0x0), vcf9
    0xcfe: vcfe = RETURNDATASIZE 
    0xcff: vcff(0x0) = CONST 
    0xd01: REVERT vcff(0x0), vcfe

    Begin block 0xd02
    prev=[0xcee], succ=[0xd14, 0xd18]
    =================================
    0xd07: vd07(0x40) = CONST 
    0xd09: vd09 = MLOAD vd07(0x40)
    0xd0a: vd0a = RETURNDATASIZE 
    0xd0b: vd0b(0x20) = CONST 
    0xd0e: vd0e = LT vd0a, vd0b(0x20)
    0xd0f: vd0f = ISZERO vd0e
    0xd10: vd10(0xd18) = CONST 
    0xd13: JUMPI vd10(0xd18), vd0f

    Begin block 0xd14
    prev=[0xd02], succ=[]
    =================================
    0xd14: vd14(0x0) = CONST 
    0xd17: REVERT vd14(0x0), vd14(0x0)

    Begin block 0xd18
    prev=[0xd02], succ=[0xd21, 0xd25]
    =================================
    0xd1a: vd1a = MLOAD vd09
    0xd1b: vd1b = ISZERO vd1a
    0xd1c: vd1c = ISZERO vd1b
    0xd1d: vd1d(0xd25) = CONST 
    0xd20: JUMPI vd1d(0xd25), vd1c

    Begin block 0xd21
    prev=[0xd18], succ=[]
    =================================
    0xd21: vd21(0x0) = CONST 
    0xd24: REVERT vd21(0x0), vd21(0x0)

    Begin block 0xd25
    prev=[0xd18], succ=[0xd53]
    =================================
    0xd26: vd26(0x1) = CONST 
    0xd28: vd28(0xa0) = CONST 
    0xd2a: vd2a(0x2) = CONST 
    0xd2c: vd2c(0x10000000000000000000000000000000000000000) = EXP vd2a(0x2), vd28(0xa0)
    0xd2d: vd2d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd2c(0x10000000000000000000000000000000000000000), vd26(0x1)
    0xd2f: vd2f = AND v295, vd2d(0xffffffffffffffffffffffffffffffffffffffff)
    0xd30: vd30(0x0) = CONST 
    0xd34: MSTORE vd30(0x0), vd2f
    0xd35: vd35(0x6) = CONST 
    0xd37: vd37(0x20) = CONST 
    0xd3b: MSTORE vd37(0x20), vd35(0x6)
    0xd3c: vd3c(0x40) = CONST 
    0xd40: vd40 = SHA3 vd30(0x0), vd3c(0x40)
    0xd41: vd41 = CALLER 
    0xd43: MSTORE vd30(0x0), vd41
    0xd46: MSTORE vd37(0x20), vd40
    0xd48: vd48 = SHA3 vd30(0x0), vd3c(0x40)
    0xd49: vd49 = SLOAD vd48
    0xd4a: vd4a(0xd53) = CONST 
    0xd4f: vd4f(0x155d) = CONST 
    0xd52: vd52_0 = CALLPRIVATE vd4f(0x155d), v298, vd49, vd4a(0xd53)

    Begin block 0xd53
    prev=[0xd25], succ=[0x17d05]
    =================================
    0xd54: vd54(0x1) = CONST 
    0xd56: vd56(0xa0) = CONST 
    0xd58: vd58(0x2) = CONST 
    0xd5a: vd5a(0x10000000000000000000000000000000000000000) = EXP vd58(0x2), vd56(0xa0)
    0xd5b: vd5b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd5a(0x10000000000000000000000000000000000000000), vd54(0x1)
    0xd5d: vd5d = AND v295, vd5b(0xffffffffffffffffffffffffffffffffffffffff)
    0xd5e: vd5e(0x0) = CONST 
    0xd62: MSTORE vd5e(0x0), vd5d
    0xd63: vd63(0x6) = CONST 
    0xd65: vd65(0x20) = CONST 
    0xd69: MSTORE vd65(0x20), vd63(0x6)
    0xd6a: vd6a(0x40) = CONST 
    0xd6e: vd6e = SHA3 vd5e(0x0), vd6a(0x40)
    0xd6f: vd6f = CALLER 
    0xd72: MSTORE vd5e(0x0), vd6f
    0xd75: MSTORE vd65(0x20), vd6e
    0xd79: vd79 = SHA3 vd5e(0x0), vd6a(0x40)
    0xd7c: SSTORE vd79, vd52_0
    0xd7e: vd7e = MLOAD vd6a(0x40)
    0xd81: MSTORE vd7e, vd5d
    0xd84: vd84 = ADD vd7e, vd65(0x20)
    0xd88: MSTORE vd84, vd6f
    0xd8b: vd8b = ADD vd6a(0x40), vd7e
    0xd8e: MSTORE vd8b, v298
    0xd8f: vd8f(0x60) = CONST 
    0xd92: vd92 = ADD vd7e, vd8f(0x60)
    0xd96: MSTORE vd92, vd52_0
    0xd98: vd98 = MLOAD vd6a(0x40)
    0xd99: vd99(0xdcbc1c05240f31ff3ad067ef1ee35ce4997762752e3a095284754544f4c709d7) = CONST 
    0xdbd: vdbd = SUB vd7e, vd98
    0xdbe: vdbe(0x80) = CONST 
    0xdc0: vdc0 = ADD vdbe(0x80), vdbd
    0xdc2: LOG1 vd98, vdc0, vd99(0xdcbc1c05240f31ff3ad067ef1ee35ce4997762752e3a095284754544f4c709d7)
    0xdc5: JUMP v287(0x17d05)

    Begin block 0x17d05
    prev=[0xd53], succ=[]
    =================================
    0x17d06: STOP 

}

function amountFilled(address,uint256,address,uint256,uint256,uint256,address,uint8,bytes32,bytes32)() public {
    Begin block 0x29d
    prev=[], succ=[0x2a5, 0x2a9]
    =================================
    0x29e: v29e = CALLVALUE 
    0x2a0: v2a0 = ISZERO v29e
    0x2a1: v2a1(0x2a9) = CONST 
    0x2a4: JUMPI v2a1(0x2a9), v2a0

    Begin block 0x2a5
    prev=[0x29d], succ=[]
    =================================
    0x2a5: v2a5(0x0) = CONST 
    0x2a8: REVERT v2a5(0x0), v2a5(0x0)

    Begin block 0x2a9
    prev=[0x29d], succ=[0xdc6]
    =================================
    0x2ab: v2ab(0x17d26) = CONST 
    0x2ae: v2ae(0x1) = CONST 
    0x2b0: v2b0(0xa0) = CONST 
    0x2b2: v2b2(0x2) = CONST 
    0x2b4: v2b4(0x10000000000000000000000000000000000000000) = EXP v2b2(0x2), v2b0(0xa0)
    0x2b5: v2b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2b4(0x10000000000000000000000000000000000000000), v2ae(0x1)
    0x2b6: v2b6(0x4) = CONST 
    0x2b8: v2b8 = CALLDATALOAD v2b6(0x4)
    0x2ba: v2ba = AND v2b5(0xffffffffffffffffffffffffffffffffffffffff), v2b8
    0x2bc: v2bc(0x24) = CONST 
    0x2be: v2be = CALLDATALOAD v2bc(0x24)
    0x2c0: v2c0(0x44) = CONST 
    0x2c2: v2c2 = CALLDATALOAD v2c0(0x44)
    0x2c4: v2c4 = AND v2b5(0xffffffffffffffffffffffffffffffffffffffff), v2c2
    0x2c6: v2c6(0x64) = CONST 
    0x2c8: v2c8 = CALLDATALOAD v2c6(0x64)
    0x2ca: v2ca(0x84) = CONST 
    0x2cc: v2cc = CALLDATALOAD v2ca(0x84)
    0x2ce: v2ce(0xa4) = CONST 
    0x2d0: v2d0 = CALLDATALOAD v2ce(0xa4)
    0x2d2: v2d2(0xc4) = CONST 
    0x2d4: v2d4 = CALLDATALOAD v2d2(0xc4)
    0x2d5: v2d5 = AND v2d4, v2b5(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d6: v2d6(0xff) = CONST 
    0x2d8: v2d8(0xe4) = CONST 
    0x2da: v2da = CALLDATALOAD v2d8(0xe4)
    0x2db: v2db = AND v2da, v2d6(0xff)
    0x2dc: v2dc(0x104) = CONST 
    0x2df: v2df = CALLDATALOAD v2dc(0x104)
    0x2e0: v2e0(0x124) = CONST 
    0x2e3: v2e3 = CALLDATALOAD v2e0(0x124)
    0x2e4: v2e4(0xdc6) = CONST 
    0x2e7: JUMP v2e4(0xdc6)

    Begin block 0xdc6
    prev=[0x2a9], succ=[0xe3a, 0xe43]
    =================================
    0xdc7: vdc7(0x40) = CONST 
    0xdca: vdca = MLOAD vdc7(0x40)
    0xdcb: vdcb(0x1000000000000000000000000) = CONST 
    0xdd9: vdd9 = ADDRESS 
    0xddb: vddb = MUL vdcb(0x1000000000000000000000000), vdd9
    0xddd: MSTORE vdca, vddb
    0xdde: vdde(0x1) = CONST 
    0xde0: vde0(0xa0) = CONST 
    0xde2: vde2(0x2) = CONST 
    0xde4: vde4(0x10000000000000000000000000000000000000000) = EXP vde2(0x2), vde0(0xa0)
    0xde5: vde5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vde4(0x10000000000000000000000000000000000000000), vdde(0x1)
    0xde8: vde8 = AND v2ba, vde5(0xffffffffffffffffffffffffffffffffffffffff)
    0xdea: vdea = MUL vdcb(0x1000000000000000000000000), vde8
    0xdeb: vdeb(0x14) = CONST 
    0xdee: vdee = ADD vdca, vdeb(0x14)
    0xdef: MSTORE vdee, vdea
    0xdf0: vdf0(0x28) = CONST 
    0xdf3: vdf3 = ADD vdca, vdf0(0x28)
    0xdf6: MSTORE vdf3, v2be
    0xdf8: vdf8 = AND v2c4, vde5(0xffffffffffffffffffffffffffffffffffffffff)
    0xdf9: vdf9 = MUL vdf8, vdcb(0x1000000000000000000000000)
    0xdfa: vdfa(0x48) = CONST 
    0xdfd: vdfd = ADD vdca, vdfa(0x48)
    0xdfe: MSTORE vdfd, vdf9
    0xdff: vdff(0x5c) = CONST 
    0xe02: ve02 = ADD vdca, vdff(0x5c)
    0xe05: MSTORE ve02, v2c8
    0xe06: ve06(0x7c) = CONST 
    0xe09: ve09 = ADD vdca, ve06(0x7c)
    0xe0c: MSTORE ve09, v2cc
    0xe0d: ve0d(0x9c) = CONST 
    0xe10: ve10 = ADD vdca, ve0d(0x9c)
    0xe13: MSTORE ve10, v2d0
    0xe15: ve15 = MLOAD vdc7(0x40)
    0xe16: ve16(0x0) = CONST 
    0xe1b: ve1b(0x2) = CONST 
    0xe1e: ve1e(0xbc) = CONST 
    0xe22: ve22 = ADD vdca, ve1e(0xbc)
    0xe24: ve24(0x20) = CONST 
    0xe2c: ve2c = SUB vdca, ve15
    0xe2d: ve2d = ADD ve2c, ve1e(0xbc)
    0xe31: ve31 = GAS 
    0xe32: ve32 = CALL ve31, ve1b(0x2), ve16(0x0), ve15, ve2d, ve15, ve24(0x20)
    0xe33: ve33 = ISZERO ve32
    0xe35: ve35 = ISZERO ve33
    0xe36: ve36(0xe43) = CONST 
    0xe39: JUMPI ve36(0xe43), ve35

    Begin block 0xe3a
    prev=[0xdc6], succ=[]
    =================================
    0xe3a: ve3a = RETURNDATASIZE 
    0xe3b: ve3b(0x0) = CONST 
    0xe3e: RETURNDATACOPY ve3b(0x0), ve3b(0x0), ve3a
    0xe3f: ve3f = RETURNDATASIZE 
    0xe40: ve40(0x0) = CONST 
    0xe42: REVERT ve40(0x0), ve3f

    Begin block 0xe43
    prev=[0xdc6], succ=[0xe54, 0xe58]
    =================================
    0xe47: ve47(0x40) = CONST 
    0xe49: ve49 = MLOAD ve47(0x40)
    0xe4a: ve4a = RETURNDATASIZE 
    0xe4b: ve4b(0x20) = CONST 
    0xe4e: ve4e = LT ve4a, ve4b(0x20)
    0xe4f: ve4f = ISZERO ve4e
    0xe50: ve50(0xe58) = CONST 
    0xe53: JUMPI ve50(0xe58), ve4f

    Begin block 0xe54
    prev=[0xe43], succ=[]
    =================================
    0xe54: ve54(0x0) = CONST 
    0xe57: REVERT ve54(0x0), ve54(0x0)

    Begin block 0xe58
    prev=[0xe43], succ=[0x17d26]
    =================================
    0xe5a: ve5a = MLOAD ve49
    0xe5b: ve5b(0x1) = CONST 
    0xe5d: ve5d(0xa0) = CONST 
    0xe5f: ve5f(0x2) = CONST 
    0xe61: ve61(0x10000000000000000000000000000000000000000) = EXP ve5f(0x2), ve5d(0xa0)
    0xe62: ve62(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve61(0x10000000000000000000000000000000000000000), ve5b(0x1)
    0xe64: ve64 = AND v2d5, ve62(0xffffffffffffffffffffffffffffffffffffffff)
    0xe65: ve65(0x0) = CONST 
    0xe69: MSTORE ve65(0x0), ve64
    0xe6a: ve6a(0x8) = CONST 
    0xe6c: ve6c(0x20) = CONST 
    0xe70: MSTORE ve6c(0x20), ve6a(0x8)
    0xe71: ve71(0x40) = CONST 
    0xe75: ve75 = SHA3 ve65(0x0), ve71(0x40)
    0xe78: MSTORE ve65(0x0), ve5a
    0xe7b: MSTORE ve6c(0x20), ve75
    0xe7d: ve7d = SHA3 ve65(0x0), ve71(0x40)
    0xe7e: ve7e = SLOAD ve7d
    0xe90: JUMP v2ab(0x17d26)

    Begin block 0x17d26
    prev=[0xe58], succ=[]
    =================================
    0x17d27: v17d27(0x40) = CONST 
    0x17d2a: v17d2a = MLOAD v17d27(0x40)
    0x17d2d: MSTORE v17d2a, ve7e
    0x17d2e: v17d2e = MLOAD v17d27(0x40)
    0x17d32: v17d32 = SUB v17d2a, v17d2e
    0x17d33: v17d33(0x20) = CONST 
    0x17d35: v17d35 = ADD v17d33(0x20), v17d32
    0x17d37: RETURN v17d2e, v17d35

}

function tokens(address,address)() public {
    Begin block 0x2e8
    prev=[], succ=[0x2f0, 0x2f4]
    =================================
    0x2e9: v2e9 = CALLVALUE 
    0x2eb: v2eb = ISZERO v2e9
    0x2ec: v2ec(0x2f4) = CONST 
    0x2ef: JUMPI v2ec(0x2f4), v2eb

    Begin block 0x2f0
    prev=[0x2e8], succ=[]
    =================================
    0x2f0: v2f0(0x0) = CONST 
    0x2f3: REVERT v2f0(0x0), v2f0(0x0)

    Begin block 0x2f4
    prev=[0x2e8], succ=[0xe91]
    =================================
    0x2f6: v2f6(0x17d57) = CONST 
    0x2f9: v2f9(0x1) = CONST 
    0x2fb: v2fb(0xa0) = CONST 
    0x2fd: v2fd(0x2) = CONST 
    0x2ff: v2ff(0x10000000000000000000000000000000000000000) = EXP v2fd(0x2), v2fb(0xa0)
    0x300: v300(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ff(0x10000000000000000000000000000000000000000), v2f9(0x1)
    0x301: v301(0x4) = CONST 
    0x303: v303 = CALLDATALOAD v301(0x4)
    0x305: v305 = AND v300(0xffffffffffffffffffffffffffffffffffffffff), v303
    0x307: v307(0x24) = CONST 
    0x309: v309 = CALLDATALOAD v307(0x24)
    0x30a: v30a = AND v309, v300(0xffffffffffffffffffffffffffffffffffffffff)
    0x30b: v30b(0xe91) = CONST 
    0x30e: JUMP v30b(0xe91)

    Begin block 0xe91
    prev=[0x2f4], succ=[0x17d57]
    =================================
    0xe92: ve92(0x6) = CONST 
    0xe94: ve94(0x20) = CONST 
    0xe98: MSTORE ve94(0x20), ve92(0x6)
    0xe99: ve99(0x0) = CONST 
    0xe9d: MSTORE ve99(0x0), v305
    0xe9e: ve9e(0x40) = CONST 
    0xea2: vea2 = SHA3 ve99(0x0), ve9e(0x40)
    0xea5: MSTORE ve94(0x20), vea2
    0xea8: MSTORE ve99(0x0), v30a
    0xeaa: veaa = SHA3 ve99(0x0), ve9e(0x40)
    0xeab: veab = SLOAD veaa
    0xead: JUMP v2f6(0x17d57)

    Begin block 0x17d57
    prev=[0xe91], succ=[]
    =================================
    0x17d58: v17d58(0x40) = CONST 
    0x17d5b: v17d5b = MLOAD v17d58(0x40)
    0x17d5e: MSTORE v17d5b, veab
    0x17d5f: v17d5f = MLOAD v17d58(0x40)
    0x17d63: v17d63 = SUB v17d5b, v17d5f
    0x17d64: v17d64(0x20) = CONST 
    0x17d66: v17d66 = ADD v17d64(0x20), v17d63
    0x17d68: RETURN v17d5f, v17d66

}

function changeFeeMake(uint256)() public {
    Begin block 0x30f
    prev=[], succ=[0x317, 0x31b]
    =================================
    0x310: v310 = CALLVALUE 
    0x312: v312 = ISZERO v310
    0x313: v313(0x31b) = CONST 
    0x316: JUMPI v313(0x31b), v312

    Begin block 0x317
    prev=[0x30f], succ=[]
    =================================
    0x317: v317(0x0) = CONST 
    0x31a: REVERT v317(0x0), v317(0x0)

    Begin block 0x31b
    prev=[0x30f], succ=[0xeae]
    =================================
    0x31d: v31d(0x17d88) = CONST 
    0x320: v320(0x4) = CONST 
    0x322: v322 = CALLDATALOAD v320(0x4)
    0x323: v323(0xeae) = CONST 
    0x326: JUMP v323(0xeae)

    Begin block 0xeae
    prev=[0x31b], succ=[0xec1, 0xec5]
    =================================
    0xeaf: veaf(0x0) = CONST 
    0xeb1: veb1 = SLOAD veaf(0x0)
    0xeb2: veb2(0x1) = CONST 
    0xeb4: veb4(0xa0) = CONST 
    0xeb6: veb6(0x2) = CONST 
    0xeb8: veb8(0x10000000000000000000000000000000000000000) = EXP veb6(0x2), veb4(0xa0)
    0xeb9: veb9(0xffffffffffffffffffffffffffffffffffffffff) = SUB veb8(0x10000000000000000000000000000000000000000), veb2(0x1)
    0xeba: veba = AND veb9(0xffffffffffffffffffffffffffffffffffffffff), veb1
    0xebb: vebb = CALLER 
    0xebc: vebc = EQ vebb, veba
    0xebd: vebd(0xec5) = CONST 
    0xec0: JUMPI vebd(0xec5), vebc

    Begin block 0xec1
    prev=[0xeae], succ=[]
    =================================
    0xec1: vec1(0x0) = CONST 
    0xec4: REVERT vec1(0x0), vec1(0x0)

    Begin block 0xec5
    prev=[0xeae], succ=[0xed0, 0xed4]
    =================================
    0xec6: vec6(0x3) = CONST 
    0xec8: vec8 = SLOAD vec6(0x3)
    0xeca: veca = GT v322, vec8
    0xecb: vecb = ISZERO veca
    0xecc: vecc(0xed4) = CONST 
    0xecf: JUMPI vecc(0xed4), vecb

    Begin block 0xed0
    prev=[0xec5], succ=[]
    =================================
    0xed0: ved0(0x0) = CONST 
    0xed3: REVERT ved0(0x0), ved0(0x0)

    Begin block 0xed4
    prev=[0xec5], succ=[0x17d88]
    =================================
    0xed5: ved5(0x3) = CONST 
    0xed7: SSTORE ved5(0x3), v322
    0xed8: JUMP v31d(0x17d88)

    Begin block 0x17d88
    prev=[0xed4], succ=[]
    =================================
    0x17d89: STOP 

}

function feeMake()() public {
    Begin block 0x327
    prev=[], succ=[0x32f, 0x333]
    =================================
    0x328: v328 = CALLVALUE 
    0x32a: v32a = ISZERO v328
    0x32b: v32b(0x333) = CONST 
    0x32e: JUMPI v32b(0x333), v32a

    Begin block 0x32f
    prev=[0x327], succ=[]
    =================================
    0x32f: v32f(0x0) = CONST 
    0x332: REVERT v32f(0x0), v32f(0x0)

    Begin block 0x333
    prev=[0x327], succ=[0xed9]
    =================================
    0x335: v335(0x17da9) = CONST 
    0x338: v338(0xed9) = CONST 
    0x33b: JUMP v338(0xed9)

    Begin block 0xed9
    prev=[0x333], succ=[0x17da9]
    =================================
    0xeda: veda(0x3) = CONST 
    0xedc: vedc = SLOAD veda(0x3)
    0xede: JUMP v335(0x17da9)

    Begin block 0x17da9
    prev=[0xed9], succ=[]
    =================================
    0x17daa: v17daa(0x40) = CONST 
    0x17dad: v17dad = MLOAD v17daa(0x40)
    0x17db0: MSTORE v17dad, vedc
    0x17db1: v17db1 = MLOAD v17daa(0x40)
    0x17db5: v17db5 = SUB v17dad, v17db1
    0x17db6: v17db6(0x20) = CONST 
    0x17db8: v17db8 = ADD v17db6(0x20), v17db5
    0x17dba: RETURN v17db1, v17db8

}

function changeFeeRebate(uint256)() public {
    Begin block 0x33c
    prev=[], succ=[0x344, 0x348]
    =================================
    0x33d: v33d = CALLVALUE 
    0x33f: v33f = ISZERO v33d
    0x340: v340(0x348) = CONST 
    0x343: JUMPI v340(0x348), v33f

    Begin block 0x344
    prev=[0x33c], succ=[]
    =================================
    0x344: v344(0x0) = CONST 
    0x347: REVERT v344(0x0), v344(0x0)

    Begin block 0x348
    prev=[0x33c], succ=[0xedf]
    =================================
    0x34a: v34a(0x17dda) = CONST 
    0x34d: v34d(0x4) = CONST 
    0x34f: v34f = CALLDATALOAD v34d(0x4)
    0x350: v350(0xedf) = CONST 
    0x353: JUMP v350(0xedf)

    Begin block 0xedf
    prev=[0x348], succ=[0xef2, 0xef6]
    =================================
    0xee0: vee0(0x0) = CONST 
    0xee2: vee2 = SLOAD vee0(0x0)
    0xee3: vee3(0x1) = CONST 
    0xee5: vee5(0xa0) = CONST 
    0xee7: vee7(0x2) = CONST 
    0xee9: vee9(0x10000000000000000000000000000000000000000) = EXP vee7(0x2), vee5(0xa0)
    0xeea: veea(0xffffffffffffffffffffffffffffffffffffffff) = SUB vee9(0x10000000000000000000000000000000000000000), vee3(0x1)
    0xeeb: veeb = AND veea(0xffffffffffffffffffffffffffffffffffffffff), vee2
    0xeec: veec = CALLER 
    0xeed: veed = EQ veec, veeb
    0xeee: veee(0xef6) = CONST 
    0xef1: JUMPI veee(0xef6), veed

    Begin block 0xef2
    prev=[0xedf], succ=[]
    =================================
    0xef2: vef2(0x0) = CONST 
    0xef5: REVERT vef2(0x0), vef2(0x0)

    Begin block 0xef6
    prev=[0xedf], succ=[0xf01, 0xf07]
    =================================
    0xef7: vef7(0x5) = CONST 
    0xef9: vef9 = SLOAD vef7(0x5)
    0xefb: vefb = LT v34f, vef9
    0xefd: vefd(0xf07) = CONST 
    0xf00: JUMPI vefd(0xf07), vefb

    Begin block 0xf01
    prev=[0xef6], succ=[0xf07]
    =================================
    0xf02: vf02(0x4) = CONST 
    0xf04: vf04 = SLOAD vf02(0x4)
    0xf06: vf06 = GT v34f, vf04
    0x59f8: v59f8(0xf07) = CONST 
    0x5a18: JUMP v59f8(0xf07)

    Begin block 0xf07
    prev=[0xef6, 0xf01], succ=[0xf0d, 0xf11]
    =================================
    0xf07_0x0: vf07_0 = PHI vefb, vf06
    0xf08: vf08 = ISZERO vf07_0
    0xf09: vf09(0xf11) = CONST 
    0xf0c: JUMPI vf09(0xf11), vf08

    Begin block 0xf0d
    prev=[0xf07], succ=[]
    =================================
    0xf0d: vf0d(0x0) = CONST 
    0xf10: REVERT vf0d(0x0), vf0d(0x0)

    Begin block 0xf11
    prev=[0xf07], succ=[0x17dda]
    =================================
    0xf12: vf12(0x5) = CONST 
    0xf14: SSTORE vf12(0x5), v34f
    0xf15: JUMP v34a(0x17dda)

    Begin block 0x17dda
    prev=[0xf11], succ=[]
    =================================
    0x17ddb: STOP 

}

function feeAccount()() public {
    Begin block 0x354
    prev=[], succ=[0x35c, 0x360]
    =================================
    0x355: v355 = CALLVALUE 
    0x357: v357 = ISZERO v355
    0x358: v358(0x360) = CONST 
    0x35b: JUMPI v358(0x360), v357

    Begin block 0x35c
    prev=[0x354], succ=[]
    =================================
    0x35c: v35c(0x0) = CONST 
    0x35f: REVERT v35c(0x0), v35c(0x0)

    Begin block 0x360
    prev=[0x354], succ=[0xf16]
    =================================
    0x362: v362(0x17dfb) = CONST 
    0x365: v365(0xf16) = CONST 
    0x368: JUMP v365(0xf16)

    Begin block 0xf16
    prev=[0x360], succ=[0x17dfb]
    =================================
    0xf17: vf17(0x1) = CONST 
    0xf19: vf19 = SLOAD vf17(0x1)
    0xf1a: vf1a(0x1) = CONST 
    0xf1c: vf1c(0xa0) = CONST 
    0xf1e: vf1e(0x2) = CONST 
    0xf20: vf20(0x10000000000000000000000000000000000000000) = EXP vf1e(0x2), vf1c(0xa0)
    0xf21: vf21(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf20(0x10000000000000000000000000000000000000000), vf1a(0x1)
    0xf22: vf22 = AND vf21(0xffffffffffffffffffffffffffffffffffffffff), vf19
    0xf24: JUMP v362(0x17dfb)

    Begin block 0x17dfb
    prev=[0xf16], succ=[]
    =================================
    0x17dfc: v17dfc(0x40) = CONST 
    0x17dff: v17dff = MLOAD v17dfc(0x40)
    0x17e00: v17e00(0x1) = CONST 
    0x17e02: v17e02(0xa0) = CONST 
    0x17e04: v17e04(0x2) = CONST 
    0x17e06: v17e06(0x10000000000000000000000000000000000000000) = EXP v17e04(0x2), v17e02(0xa0)
    0x17e07: v17e07(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17e06(0x10000000000000000000000000000000000000000), v17e00(0x1)
    0x17e0a: v17e0a = AND vf22, v17e07(0xffffffffffffffffffffffffffffffffffffffff)
    0x17e0c: MSTORE v17dff, v17e0a
    0x17e0d: v17e0d = MLOAD v17dfc(0x40)
    0x17e11: v17e11 = SUB v17dff, v17e0d
    0x17e12: v17e12(0x20) = CONST 
    0x17e14: v17e14 = ADD v17e12(0x20), v17e11
    0x17e16: RETURN v17e0d, v17e14

}

function testTrade(address,uint256,address,uint256,uint256,uint256,address,uint8,bytes32,bytes32,uint256,address)() public {
    Begin block 0x385
    prev=[], succ=[0x38d, 0x391]
    =================================
    0x386: v386 = CALLVALUE 
    0x388: v388 = ISZERO v386
    0x389: v389(0x391) = CONST 
    0x38c: JUMPI v389(0x391), v388

    Begin block 0x38d
    prev=[0x385], succ=[]
    =================================
    0x38d: v38d(0x0) = CONST 
    0x390: REVERT v38d(0x0), v38d(0x0)

    Begin block 0x391
    prev=[0x385], succ=[0x17e36]
    =================================
    0x393: v393(0x17e36) = CONST 
    0x396: v396(0x1) = CONST 
    0x398: v398(0xa0) = CONST 
    0x39a: v39a(0x2) = CONST 
    0x39c: v39c(0x10000000000000000000000000000000000000000) = EXP v39a(0x2), v398(0xa0)
    0x39d: v39d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v39c(0x10000000000000000000000000000000000000000), v396(0x1)
    0x39e: v39e(0x4) = CONST 
    0x3a0: v3a0 = CALLDATALOAD v39e(0x4)
    0x3a2: v3a2 = AND v39d(0xffffffffffffffffffffffffffffffffffffffff), v3a0
    0x3a4: v3a4(0x24) = CONST 
    0x3a6: v3a6 = CALLDATALOAD v3a4(0x24)
    0x3a8: v3a8(0x44) = CONST 
    0x3aa: v3aa = CALLDATALOAD v3a8(0x44)
    0x3ac: v3ac = AND v39d(0xffffffffffffffffffffffffffffffffffffffff), v3aa
    0x3ae: v3ae(0x64) = CONST 
    0x3b0: v3b0 = CALLDATALOAD v3ae(0x64)
    0x3b2: v3b2(0x84) = CONST 
    0x3b4: v3b4 = CALLDATALOAD v3b2(0x84)
    0x3b6: v3b6(0xa4) = CONST 
    0x3b8: v3b8 = CALLDATALOAD v3b6(0xa4)
    0x3ba: v3ba(0xc4) = CONST 
    0x3bc: v3bc = CALLDATALOAD v3ba(0xc4)
    0x3be: v3be = AND v39d(0xffffffffffffffffffffffffffffffffffffffff), v3bc
    0x3c0: v3c0(0xff) = CONST 
    0x3c2: v3c2(0xe4) = CONST 
    0x3c4: v3c4 = CALLDATALOAD v3c2(0xe4)
    0x3c5: v3c5 = AND v3c4, v3c0(0xff)
    0x3c7: v3c7(0x104) = CONST 
    0x3ca: v3ca = CALLDATALOAD v3c7(0x104)
    0x3cc: v3cc(0x124) = CONST 
    0x3cf: v3cf = CALLDATALOAD v3cc(0x124)
    0x3d1: v3d1(0x144) = CONST 
    0x3d4: v3d4 = CALLDATALOAD v3d1(0x144)
    0x3d6: v3d6(0x164) = CONST 
    0x3d9: v3d9 = CALLDATALOAD v3d6(0x164)
    0x3da: v3da = AND v3d9, v39d(0xffffffffffffffffffffffffffffffffffffffff)
    0x3db: v3db(0xf25) = CONST 
    0x3de: v3de_0 = CALLPRIVATE v3db(0xf25), v3da, v3d4, v3cf, v3ca, v3c5, v3be, v3b8, v3b4, v3b0, v3ac, v3a6, v3a2, v393(0x17e36)

    Begin block 0x17e36
    prev=[0x391], succ=[]
    =================================
    0x17e37: v17e37(0x40) = CONST 
    0x17e3a: v17e3a = MLOAD v17e37(0x40)
    0x17e3c: v17e3c = ISZERO v3de_0
    0x17e3d: v17e3d = ISZERO v17e3c
    0x17e3f: MSTORE v17e3a, v17e3d
    0x17e40: v17e40 = MLOAD v17e37(0x40)
    0x17e44: v17e44 = SUB v17e3a, v17e40
    0x17e45: v17e45(0x20) = CONST 
    0x17e47: v17e47 = ADD v17e45(0x20), v17e44
    0x17e49: RETURN v17e40, v17e47

}

function changeFeeAccount(address)() public {
    Begin block 0x3f3
    prev=[], succ=[0x3fb, 0x3ff]
    =================================
    0x3f4: v3f4 = CALLVALUE 
    0x3f6: v3f6 = ISZERO v3f4
    0x3f7: v3f7(0x3ff) = CONST 
    0x3fa: JUMPI v3f7(0x3ff), v3f6

    Begin block 0x3fb
    prev=[0x3f3], succ=[]
    =================================
    0x3fb: v3fb(0x0) = CONST 
    0x3fe: REVERT v3fb(0x0), v3fb(0x0)

    Begin block 0x3ff
    prev=[0x3f3], succ=[0xf8f]
    =================================
    0x401: v401(0x17e69) = CONST 
    0x404: v404(0x1) = CONST 
    0x406: v406(0xa0) = CONST 
    0x408: v408(0x2) = CONST 
    0x40a: v40a(0x10000000000000000000000000000000000000000) = EXP v408(0x2), v406(0xa0)
    0x40b: v40b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v40a(0x10000000000000000000000000000000000000000), v404(0x1)
    0x40c: v40c(0x4) = CONST 
    0x40e: v40e = CALLDATALOAD v40c(0x4)
    0x40f: v40f = AND v40e, v40b(0xffffffffffffffffffffffffffffffffffffffff)
    0x410: v410(0xf8f) = CONST 
    0x413: JUMP v410(0xf8f)

    Begin block 0xf8f
    prev=[0x3ff], succ=[0xfa2, 0xfa6]
    =================================
    0xf90: vf90(0x0) = CONST 
    0xf92: vf92 = SLOAD vf90(0x0)
    0xf93: vf93(0x1) = CONST 
    0xf95: vf95(0xa0) = CONST 
    0xf97: vf97(0x2) = CONST 
    0xf99: vf99(0x10000000000000000000000000000000000000000) = EXP vf97(0x2), vf95(0xa0)
    0xf9a: vf9a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf99(0x10000000000000000000000000000000000000000), vf93(0x1)
    0xf9b: vf9b = AND vf9a(0xffffffffffffffffffffffffffffffffffffffff), vf92
    0xf9c: vf9c = CALLER 
    0xf9d: vf9d = EQ vf9c, vf9b
    0xf9e: vf9e(0xfa6) = CONST 
    0xfa1: JUMPI vf9e(0xfa6), vf9d

    Begin block 0xfa2
    prev=[0xf8f], succ=[]
    =================================
    0xfa2: vfa2(0x0) = CONST 
    0xfa5: REVERT vfa2(0x0), vfa2(0x0)

    Begin block 0xfa6
    prev=[0xf8f], succ=[0x17e69]
    =================================
    0xfa7: vfa7(0x1) = CONST 
    0xfaa: vfaa = SLOAD vfa7(0x1)
    0xfab: vfab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfc0: vfc0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vfab(0xffffffffffffffffffffffffffffffffffffffff)
    0xfc1: vfc1 = AND vfc0(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vfaa
    0xfc2: vfc2(0x1) = CONST 
    0xfc4: vfc4(0xa0) = CONST 
    0xfc6: vfc6(0x2) = CONST 
    0xfc8: vfc8(0x10000000000000000000000000000000000000000) = EXP vfc6(0x2), vfc4(0xa0)
    0xfc9: vfc9(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfc8(0x10000000000000000000000000000000000000000), vfc2(0x1)
    0xfcd: vfcd = AND vfc9(0xffffffffffffffffffffffffffffffffffffffff), v40f
    0xfd1: vfd1 = OR vfcd, vfc1
    0xfd3: SSTORE vfa7(0x1), vfd1
    0xfd4: JUMP v401(0x17e69)

    Begin block 0x17e69
    prev=[0xfa6], succ=[]
    =================================
    0x17e6a: STOP 

}

function feeRebate()() public {
    Begin block 0x414
    prev=[], succ=[0x41c, 0x420]
    =================================
    0x415: v415 = CALLVALUE 
    0x417: v417 = ISZERO v415
    0x418: v418(0x420) = CONST 
    0x41b: JUMPI v418(0x420), v417

    Begin block 0x41c
    prev=[0x414], succ=[]
    =================================
    0x41c: v41c(0x0) = CONST 
    0x41f: REVERT v41c(0x0), v41c(0x0)

    Begin block 0x420
    prev=[0x414], succ=[0xfd5]
    =================================
    0x422: v422(0x17e8a) = CONST 
    0x425: v425(0xfd5) = CONST 
    0x428: JUMP v425(0xfd5)

    Begin block 0xfd5
    prev=[0x420], succ=[0x17e8a]
    =================================
    0xfd6: vfd6(0x5) = CONST 
    0xfd8: vfd8 = SLOAD vfd6(0x5)
    0xfda: JUMP v422(0x17e8a)

    Begin block 0x17e8a
    prev=[0xfd5], succ=[]
    =================================
    0x17e8b: v17e8b(0x40) = CONST 
    0x17e8e: v17e8e = MLOAD v17e8b(0x40)
    0x17e91: MSTORE v17e8e, vfd8
    0x17e92: v17e92 = MLOAD v17e8b(0x40)
    0x17e96: v17e96 = SUB v17e8e, v17e92
    0x17e97: v17e97(0x20) = CONST 
    0x17e99: v17e99 = ADD v17e97(0x20), v17e96
    0x17e9b: RETURN v17e92, v17e99

}

function changeFeeTake(uint256)() public {
    Begin block 0x429
    prev=[], succ=[0x431, 0x435]
    =================================
    0x42a: v42a = CALLVALUE 
    0x42c: v42c = ISZERO v42a
    0x42d: v42d(0x435) = CONST 
    0x430: JUMPI v42d(0x435), v42c

    Begin block 0x431
    prev=[0x429], succ=[]
    =================================
    0x431: v431(0x0) = CONST 
    0x434: REVERT v431(0x0), v431(0x0)

    Begin block 0x435
    prev=[0x429], succ=[0xfdb]
    =================================
    0x437: v437(0x17ebb) = CONST 
    0x43a: v43a(0x4) = CONST 
    0x43c: v43c = CALLDATALOAD v43a(0x4)
    0x43d: v43d(0xfdb) = CONST 
    0x440: JUMP v43d(0xfdb)

    Begin block 0xfdb
    prev=[0x435], succ=[0xfee, 0xff2]
    =================================
    0xfdc: vfdc(0x0) = CONST 
    0xfde: vfde = SLOAD vfdc(0x0)
    0xfdf: vfdf(0x1) = CONST 
    0xfe1: vfe1(0xa0) = CONST 
    0xfe3: vfe3(0x2) = CONST 
    0xfe5: vfe5(0x10000000000000000000000000000000000000000) = EXP vfe3(0x2), vfe1(0xa0)
    0xfe6: vfe6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfe5(0x10000000000000000000000000000000000000000), vfdf(0x1)
    0xfe7: vfe7 = AND vfe6(0xffffffffffffffffffffffffffffffffffffffff), vfde
    0xfe8: vfe8 = CALLER 
    0xfe9: vfe9 = EQ vfe8, vfe7
    0xfea: vfea(0xff2) = CONST 
    0xfed: JUMPI vfea(0xff2), vfe9

    Begin block 0xfee
    prev=[0xfdb], succ=[]
    =================================
    0xfee: vfee(0x0) = CONST 
    0xff1: REVERT vfee(0x0), vfee(0x0)

    Begin block 0xff2
    prev=[0xfdb], succ=[0xffd, 0x1003]
    =================================
    0xff3: vff3(0x4) = CONST 
    0xff5: vff5 = SLOAD vff3(0x4)
    0xff7: vff7 = GT v43c, vff5
    0xff9: vff9(0x1003) = CONST 
    0xffc: JUMPI vff9(0x1003), vff7

    Begin block 0xffd
    prev=[0xff2], succ=[0x1003]
    =================================
    0xffe: vffe(0x5) = CONST 
    0x1000: v1000 = SLOAD vffe(0x5)
    0x1002: v1002 = LT v43c, v1000
    0x77f8: v77f8(0x1003) = CONST 
    0x7818: JUMP v77f8(0x1003)

    Begin block 0x1003
    prev=[0xff2, 0xffd], succ=[0x1009, 0x100d]
    =================================
    0x1003_0x0: v1003_0 = PHI vff7, v1002
    0x1004: v1004 = ISZERO v1003_0
    0x1005: v1005(0x100d) = CONST 
    0x1008: JUMPI v1005(0x100d), v1004

    Begin block 0x1009
    prev=[0x1003], succ=[]
    =================================
    0x1009: v1009(0x0) = CONST 
    0x100c: REVERT v1009(0x0), v1009(0x0)

    Begin block 0x100d
    prev=[0x1003], succ=[0x17ebb]
    =================================
    0x100e: v100e(0x4) = CONST 
    0x1010: SSTORE v100e(0x4), v43c
    0x1011: JUMP v437(0x17ebb)

    Begin block 0x17ebb
    prev=[0x100d], succ=[]
    =================================
    0x17ebc: STOP 

}

function changeAdmin(address)() public {
    Begin block 0x441
    prev=[], succ=[0x449, 0x44d]
    =================================
    0x442: v442 = CALLVALUE 
    0x444: v444 = ISZERO v442
    0x445: v445(0x44d) = CONST 
    0x448: JUMPI v445(0x44d), v444

    Begin block 0x449
    prev=[0x441], succ=[]
    =================================
    0x449: v449(0x0) = CONST 
    0x44c: REVERT v449(0x0), v449(0x0)

    Begin block 0x44d
    prev=[0x441], succ=[0x1012]
    =================================
    0x44f: v44f(0x17edc) = CONST 
    0x452: v452(0x1) = CONST 
    0x454: v454(0xa0) = CONST 
    0x456: v456(0x2) = CONST 
    0x458: v458(0x10000000000000000000000000000000000000000) = EXP v456(0x2), v454(0xa0)
    0x459: v459(0xffffffffffffffffffffffffffffffffffffffff) = SUB v458(0x10000000000000000000000000000000000000000), v452(0x1)
    0x45a: v45a(0x4) = CONST 
    0x45c: v45c = CALLDATALOAD v45a(0x4)
    0x45d: v45d = AND v45c, v459(0xffffffffffffffffffffffffffffffffffffffff)
    0x45e: v45e(0x1012) = CONST 
    0x461: JUMP v45e(0x1012)

    Begin block 0x1012
    prev=[0x44d], succ=[0x1025, 0x1029]
    =================================
    0x1013: v1013(0x0) = CONST 
    0x1015: v1015 = SLOAD v1013(0x0)
    0x1016: v1016(0x1) = CONST 
    0x1018: v1018(0xa0) = CONST 
    0x101a: v101a(0x2) = CONST 
    0x101c: v101c(0x10000000000000000000000000000000000000000) = EXP v101a(0x2), v1018(0xa0)
    0x101d: v101d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v101c(0x10000000000000000000000000000000000000000), v1016(0x1)
    0x101e: v101e = AND v101d(0xffffffffffffffffffffffffffffffffffffffff), v1015
    0x101f: v101f = CALLER 
    0x1020: v1020 = EQ v101f, v101e
    0x1021: v1021(0x1029) = CONST 
    0x1024: JUMPI v1021(0x1029), v1020

    Begin block 0x1025
    prev=[0x1012], succ=[]
    =================================
    0x1025: v1025(0x0) = CONST 
    0x1028: REVERT v1025(0x0), v1025(0x0)

    Begin block 0x1029
    prev=[0x1012], succ=[0x17edc]
    =================================
    0x102a: v102a(0x0) = CONST 
    0x102d: v102d = SLOAD v102a(0x0)
    0x102e: v102e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1043: v1043(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v102e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1044: v1044 = AND v1043(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v102d
    0x1045: v1045(0x1) = CONST 
    0x1047: v1047(0xa0) = CONST 
    0x1049: v1049(0x2) = CONST 
    0x104b: v104b(0x10000000000000000000000000000000000000000) = EXP v1049(0x2), v1047(0xa0)
    0x104c: v104c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v104b(0x10000000000000000000000000000000000000000), v1045(0x1)
    0x1050: v1050 = AND v104c(0xffffffffffffffffffffffffffffffffffffffff), v45d
    0x1054: v1054 = OR v1050, v1044
    0x1056: SSTORE v102a(0x0), v1054
    0x1057: JUMP v44f(0x17edc)

    Begin block 0x17edc
    prev=[0x1029], succ=[]
    =================================
    0x17edd: STOP 

}

function withdrawToken(address,uint256)() public {
    Begin block 0x462
    prev=[], succ=[0x46a, 0x46e]
    =================================
    0x463: v463 = CALLVALUE 
    0x465: v465 = ISZERO v463
    0x466: v466(0x46e) = CONST 
    0x469: JUMPI v466(0x46e), v465

    Begin block 0x46a
    prev=[0x462], succ=[]
    =================================
    0x46a: v46a(0x0) = CONST 
    0x46d: REVERT v46a(0x0), v46a(0x0)

    Begin block 0x46e
    prev=[0x462], succ=[0x1058]
    =================================
    0x470: v470(0x17efd) = CONST 
    0x473: v473(0x1) = CONST 
    0x475: v475(0xa0) = CONST 
    0x477: v477(0x2) = CONST 
    0x479: v479(0x10000000000000000000000000000000000000000) = EXP v477(0x2), v475(0xa0)
    0x47a: v47a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v479(0x10000000000000000000000000000000000000000), v473(0x1)
    0x47b: v47b(0x4) = CONST 
    0x47d: v47d = CALLDATALOAD v47b(0x4)
    0x47e: v47e = AND v47d, v47a(0xffffffffffffffffffffffffffffffffffffffff)
    0x47f: v47f(0x24) = CONST 
    0x481: v481 = CALLDATALOAD v47f(0x24)
    0x482: v482(0x1058) = CONST 
    0x485: JUMP v482(0x1058)

    Begin block 0x1058
    prev=[0x46e], succ=[0x1069, 0x106d]
    =================================
    0x1059: v1059(0x1) = CONST 
    0x105b: v105b(0xa0) = CONST 
    0x105d: v105d(0x2) = CONST 
    0x105f: v105f(0x10000000000000000000000000000000000000000) = EXP v105d(0x2), v105b(0xa0)
    0x1060: v1060(0xffffffffffffffffffffffffffffffffffffffff) = SUB v105f(0x10000000000000000000000000000000000000000), v1059(0x1)
    0x1062: v1062 = AND v47e, v1060(0xffffffffffffffffffffffffffffffffffffffff)
    0x1063: v1063 = ISZERO v1062
    0x1064: v1064 = ISZERO v1063
    0x1065: v1065(0x106d) = CONST 
    0x1068: JUMPI v1065(0x106d), v1064

    Begin block 0x1069
    prev=[0x1058], succ=[]
    =================================
    0x1069: v1069(0x0) = CONST 
    0x106c: REVERT v1069(0x0), v1069(0x0)

    Begin block 0x106d
    prev=[0x1058], succ=[0x1099, 0x109d]
    =================================
    0x106e: v106e(0x1) = CONST 
    0x1070: v1070(0xa0) = CONST 
    0x1072: v1072(0x2) = CONST 
    0x1074: v1074(0x10000000000000000000000000000000000000000) = EXP v1072(0x2), v1070(0xa0)
    0x1075: v1075(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1074(0x10000000000000000000000000000000000000000), v106e(0x1)
    0x1077: v1077 = AND v47e, v1075(0xffffffffffffffffffffffffffffffffffffffff)
    0x1078: v1078(0x0) = CONST 
    0x107c: MSTORE v1078(0x0), v1077
    0x107d: v107d(0x6) = CONST 
    0x107f: v107f(0x20) = CONST 
    0x1083: MSTORE v107f(0x20), v107d(0x6)
    0x1084: v1084(0x40) = CONST 
    0x1088: v1088 = SHA3 v1078(0x0), v1084(0x40)
    0x1089: v1089 = CALLER 
    0x108b: MSTORE v1078(0x0), v1089
    0x108e: MSTORE v107f(0x20), v1088
    0x1090: v1090 = SHA3 v1078(0x0), v1084(0x40)
    0x1091: v1091 = SLOAD v1090
    0x1093: v1093 = GT v481, v1091
    0x1094: v1094 = ISZERO v1093
    0x1095: v1095(0x109d) = CONST 
    0x1098: JUMPI v1095(0x109d), v1094

    Begin block 0x1099
    prev=[0x106d], succ=[]
    =================================
    0x1099: v1099(0x0) = CONST 
    0x109c: REVERT v1099(0x0), v1099(0x0)

    Begin block 0x109d
    prev=[0x106d], succ=[0x10cb]
    =================================
    0x109e: v109e(0x1) = CONST 
    0x10a0: v10a0(0xa0) = CONST 
    0x10a2: v10a2(0x2) = CONST 
    0x10a4: v10a4(0x10000000000000000000000000000000000000000) = EXP v10a2(0x2), v10a0(0xa0)
    0x10a5: v10a5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10a4(0x10000000000000000000000000000000000000000), v109e(0x1)
    0x10a7: v10a7 = AND v47e, v10a5(0xffffffffffffffffffffffffffffffffffffffff)
    0x10a8: v10a8(0x0) = CONST 
    0x10ac: MSTORE v10a8(0x0), v10a7
    0x10ad: v10ad(0x6) = CONST 
    0x10af: v10af(0x20) = CONST 
    0x10b3: MSTORE v10af(0x20), v10ad(0x6)
    0x10b4: v10b4(0x40) = CONST 
    0x10b8: v10b8 = SHA3 v10a8(0x0), v10b4(0x40)
    0x10b9: v10b9 = CALLER 
    0x10bb: MSTORE v10a8(0x0), v10b9
    0x10be: MSTORE v10af(0x20), v10b8
    0x10c0: v10c0 = SHA3 v10a8(0x0), v10b4(0x40)
    0x10c1: v10c1 = SLOAD v10c0
    0x10c2: v10c2(0x10cb) = CONST 
    0x10c7: v10c7(0x185f) = CONST 
    0x10ca: v10ca_0 = CALLPRIVATE v10c7(0x185f), v481, v10c1, v10c2(0x10cb)

    Begin block 0x10cb
    prev=[0x109d], succ=[0x114b, 0x114f]
    =================================
    0x10cc: v10cc(0x1) = CONST 
    0x10ce: v10ce(0xa0) = CONST 
    0x10d0: v10d0(0x2) = CONST 
    0x10d2: v10d2(0x10000000000000000000000000000000000000000) = EXP v10d0(0x2), v10ce(0xa0)
    0x10d3: v10d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10d2(0x10000000000000000000000000000000000000000), v10cc(0x1)
    0x10d5: v10d5 = AND v47e, v10d3(0xffffffffffffffffffffffffffffffffffffffff)
    0x10d6: v10d6(0x0) = CONST 
    0x10da: MSTORE v10d6(0x0), v10d5
    0x10db: v10db(0x6) = CONST 
    0x10dd: v10dd(0x20) = CONST 
    0x10e1: MSTORE v10dd(0x20), v10db(0x6)
    0x10e2: v10e2(0x40) = CONST 
    0x10e6: v10e6 = SHA3 v10d6(0x0), v10e2(0x40)
    0x10e7: v10e7 = CALLER 
    0x10ea: MSTORE v10d6(0x0), v10e7
    0x10ed: MSTORE v10dd(0x20), v10e6
    0x10f0: v10f0 = SHA3 v10d6(0x0), v10e2(0x40)
    0x10f4: SSTORE v10f0, v10ca_0
    0x10f6: v10f6 = MLOAD v10e2(0x40)
    0x10f7: v10f7(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = CONST 
    0x1119: MSTORE v10f6, v10f7(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x111a: v111a(0x4) = CONST 
    0x111d: v111d = ADD v10f6, v111a(0x4)
    0x1121: MSTORE v111d, v10e7
    0x1122: v1122(0x24) = CONST 
    0x1125: v1125 = ADD v10f6, v1122(0x24)
    0x1128: MSTORE v1125, v481
    0x1129: v1129 = MLOAD v10e2(0x40)
    0x112c: v112c(0xa9059cbb) = CONST 
    0x1132: v1132(0x44) = CONST 
    0x1136: v1136 = ADD v10f6, v1132(0x44)
    0x113c: v113c = SUB v10f6, v1129
    0x113d: v113d = ADD v113c, v1132(0x44)
    0x1143: v1143 = EXTCODESIZE v10d5
    0x1144: v1144 = ISZERO v1143
    0x1146: v1146 = ISZERO v1144
    0x1147: v1147(0x114f) = CONST 
    0x114a: JUMPI v1147(0x114f), v1146

    Begin block 0x114b
    prev=[0x10cb], succ=[]
    =================================
    0x114b: v114b(0x0) = CONST 
    0x114e: REVERT v114b(0x0), v114b(0x0)

    Begin block 0x114f
    prev=[0x10cb], succ=[0x115a, 0x1163]
    =================================
    0x1151: v1151 = GAS 
    0x1152: v1152 = CALL v1151, v10d5, v10d6(0x0), v1129, v113d, v1129, v10dd(0x20)
    0x1153: v1153 = ISZERO v1152
    0x1155: v1155 = ISZERO v1153
    0x1156: v1156(0x1163) = CONST 
    0x1159: JUMPI v1156(0x1163), v1155

    Begin block 0x115a
    prev=[0x114f], succ=[]
    =================================
    0x115a: v115a = RETURNDATASIZE 
    0x115b: v115b(0x0) = CONST 
    0x115e: RETURNDATACOPY v115b(0x0), v115b(0x0), v115a
    0x115f: v115f = RETURNDATASIZE 
    0x1160: v1160(0x0) = CONST 
    0x1162: REVERT v1160(0x0), v115f

    Begin block 0x1163
    prev=[0x114f], succ=[0x1175, 0x1179]
    =================================
    0x1168: v1168(0x40) = CONST 
    0x116a: v116a = MLOAD v1168(0x40)
    0x116b: v116b = RETURNDATASIZE 
    0x116c: v116c(0x20) = CONST 
    0x116f: v116f = LT v116b, v116c(0x20)
    0x1170: v1170 = ISZERO v116f
    0x1171: v1171(0x1179) = CONST 
    0x1174: JUMPI v1171(0x1179), v1170

    Begin block 0x1175
    prev=[0x1163], succ=[]
    =================================
    0x1175: v1175(0x0) = CONST 
    0x1178: REVERT v1175(0x0), v1175(0x0)

    Begin block 0x1179
    prev=[0x1163], succ=[0x1182, 0x1186]
    =================================
    0x117b: v117b = MLOAD v116a
    0x117c: v117c = ISZERO v117b
    0x117d: v117d = ISZERO v117c
    0x117e: v117e(0x1186) = CONST 
    0x1181: JUMPI v117e(0x1186), v117d

    Begin block 0x1182
    prev=[0x1179], succ=[]
    =================================
    0x1182: v1182(0x0) = CONST 
    0x1185: REVERT v1182(0x0), v1182(0x0)

    Begin block 0x1186
    prev=[0x1179], succ=[0x17efd]
    =================================
    0x1187: v1187(0x1) = CONST 
    0x1189: v1189(0xa0) = CONST 
    0x118b: v118b(0x2) = CONST 
    0x118d: v118d(0x10000000000000000000000000000000000000000) = EXP v118b(0x2), v1189(0xa0)
    0x118e: v118e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v118d(0x10000000000000000000000000000000000000000), v1187(0x1)
    0x1190: v1190 = AND v47e, v118e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1191: v1191(0x0) = CONST 
    0x1195: MSTORE v1191(0x0), v1190
    0x1196: v1196(0x6) = CONST 
    0x1198: v1198(0x20) = CONST 
    0x119c: MSTORE v1198(0x20), v1196(0x6)
    0x119d: v119d(0x40) = CONST 
    0x11a1: v11a1 = SHA3 v1191(0x0), v119d(0x40)
    0x11a2: v11a2 = CALLER 
    0x11a5: MSTORE v1191(0x0), v11a2
    0x11a8: MSTORE v1198(0x20), v11a1
    0x11ac: v11ac = SHA3 v1191(0x0), v119d(0x40)
    0x11ad: v11ad = SLOAD v11ac
    0x11af: v11af = MLOAD v119d(0x40)
    0x11b2: MSTORE v11af, v1190
    0x11b5: v11b5 = ADD v11af, v1198(0x20)
    0x11b9: MSTORE v11b5, v11a2
    0x11bc: v11bc = ADD v119d(0x40), v11af
    0x11bf: MSTORE v11bc, v481
    0x11c0: v11c0(0x60) = CONST 
    0x11c3: v11c3 = ADD v11af, v11c0(0x60)
    0x11c4: MSTORE v11c3, v11ad
    0x11c5: v11c5 = MLOAD v119d(0x40)
    0x11c6: v11c6(0xf341246adaac6f497bc2a656f546ab9e182111d630394f0c57c710a59a2cb567) = CONST 
    0x11ea: v11ea = SUB v11af, v11c5
    0x11eb: v11eb(0x80) = CONST 
    0x11ed: v11ed = ADD v11eb(0x80), v11ea
    0x11ef: LOG1 v11c5, v11ed, v11c6(0xf341246adaac6f497bc2a656f546ab9e182111d630394f0c57c710a59a2cb567)
    0x11f2: JUMP v470(0x17efd)

    Begin block 0x17efd
    prev=[0x1186], succ=[]
    =================================
    0x17efe: STOP 

}

function orders(address,bytes32)() public {
    Begin block 0x486
    prev=[], succ=[0x48e, 0x492]
    =================================
    0x487: v487 = CALLVALUE 
    0x489: v489 = ISZERO v487
    0x48a: v48a(0x492) = CONST 
    0x48d: JUMPI v48a(0x492), v489

    Begin block 0x48e
    prev=[0x486], succ=[]
    =================================
    0x48e: v48e(0x0) = CONST 
    0x491: REVERT v48e(0x0), v48e(0x0)

    Begin block 0x492
    prev=[0x486], succ=[0x11f3]
    =================================
    0x494: v494(0x17f1e) = CONST 
    0x497: v497(0x1) = CONST 
    0x499: v499(0xa0) = CONST 
    0x49b: v49b(0x2) = CONST 
    0x49d: v49d(0x10000000000000000000000000000000000000000) = EXP v49b(0x2), v499(0xa0)
    0x49e: v49e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v49d(0x10000000000000000000000000000000000000000), v497(0x1)
    0x49f: v49f(0x4) = CONST 
    0x4a1: v4a1 = CALLDATALOAD v49f(0x4)
    0x4a2: v4a2 = AND v4a1, v49e(0xffffffffffffffffffffffffffffffffffffffff)
    0x4a3: v4a3(0x24) = CONST 
    0x4a5: v4a5 = CALLDATALOAD v4a3(0x24)
    0x4a6: v4a6(0x11f3) = CONST 
    0x4a9: JUMP v4a6(0x11f3)

    Begin block 0x11f3
    prev=[0x492], succ=[0x17f1e]
    =================================
    0x11f4: v11f4(0x7) = CONST 
    0x11f6: v11f6(0x20) = CONST 
    0x11fa: MSTORE v11f6(0x20), v11f4(0x7)
    0x11fb: v11fb(0x0) = CONST 
    0x11ff: MSTORE v11fb(0x0), v4a2
    0x1200: v1200(0x40) = CONST 
    0x1204: v1204 = SHA3 v11fb(0x0), v1200(0x40)
    0x1207: MSTORE v11f6(0x20), v1204
    0x120a: MSTORE v11fb(0x0), v4a5
    0x120c: v120c = SHA3 v11fb(0x0), v1200(0x40)
    0x120d: v120d = SLOAD v120c
    0x120e: v120e(0xff) = CONST 
    0x1210: v1210 = AND v120e(0xff), v120d
    0x1212: JUMP v494(0x17f1e)

    Begin block 0x17f1e
    prev=[0x11f3], succ=[]
    =================================
    0x17f1f: v17f1f(0x40) = CONST 
    0x17f22: v17f22 = MLOAD v17f1f(0x40)
    0x17f24: v17f24 = ISZERO v1210
    0x17f25: v17f25 = ISZERO v17f24
    0x17f27: MSTORE v17f22, v17f25
    0x17f28: v17f28 = MLOAD v17f1f(0x40)
    0x17f2c: v17f2c = SUB v17f22, v17f28
    0x17f2d: v17f2d(0x20) = CONST 
    0x17f2f: v17f2f = ADD v17f2d(0x20), v17f2c
    0x17f31: RETURN v17f28, v17f2f

}

function feeTake()() public {
    Begin block 0x4aa
    prev=[], succ=[0x4b2, 0x4b6]
    =================================
    0x4ab: v4ab = CALLVALUE 
    0x4ad: v4ad = ISZERO v4ab
    0x4ae: v4ae(0x4b6) = CONST 
    0x4b1: JUMPI v4ae(0x4b6), v4ad

    Begin block 0x4b2
    prev=[0x4aa], succ=[]
    =================================
    0x4b2: v4b2(0x0) = CONST 
    0x4b5: REVERT v4b2(0x0), v4b2(0x0)

    Begin block 0x4b6
    prev=[0x4aa], succ=[0x1213]
    =================================
    0x4b8: v4b8(0x17f51) = CONST 
    0x4bb: v4bb(0x1213) = CONST 
    0x4be: JUMP v4bb(0x1213)

    Begin block 0x1213
    prev=[0x4b6], succ=[0x17f51]
    =================================
    0x1214: v1214(0x4) = CONST 
    0x1216: v1216 = SLOAD v1214(0x4)
    0x1218: JUMP v4b8(0x17f51)

    Begin block 0x17f51
    prev=[0x1213], succ=[]
    =================================
    0x17f52: v17f52(0x40) = CONST 
    0x17f55: v17f55 = MLOAD v17f52(0x40)
    0x17f58: MSTORE v17f55, v1216
    0x17f59: v17f59 = MLOAD v17f52(0x40)
    0x17f5d: v17f5d = SUB v17f55, v17f59
    0x17f5e: v17f5e(0x20) = CONST 
    0x17f60: v17f60 = ADD v17f5e(0x20), v17f5d
    0x17f62: RETURN v17f59, v17f60

}

function deposit()() public {
    Begin block 0x4bf
    prev=[], succ=[0x1219]
    =================================
    0x4c0: v4c0(0x17f82) = CONST 
    0x4c3: v4c3(0x1219) = CONST 
    0x4c6: JUMP v4c3(0x1219)

    Begin block 0x1219
    prev=[0x4bf], succ=[0x1240]
    =================================
    0x121a: v121a = CALLER 
    0x121b: v121b(0x0) = CONST 
    0x121f: MSTORE v121b(0x0), v121a
    0x1220: v1220(0x0) = CONST 
    0x1223: v1223 = MLOAD v1220(0x0)
    0x1224: v1224(0x20) = CONST 
    0x1226: v1226(0x18a2) = CONST 
    0x122e: MSTORE v1220(0x0), v1223
    0x122f: v122f(0x20) = CONST 
    0x1231: MSTORE v122f(0x20), v57a3c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8)
    0x1232: v1232(0x40) = CONST 
    0x1235: v1235 = SHA3 v121b(0x0), v1232(0x40)
    0x1236: v1236 = SLOAD v1235
    0x1237: v1237(0x1240) = CONST 
    0x123b: v123b = CALLVALUE 
    0x123c: v123c(0x155d) = CONST 
    0x123f: v123f_0 = CALLPRIVATE v123c(0x155d), v123b, v1236, v1237(0x1240)
    0x57a3c: v57a3c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8) = CONST 

    Begin block 0x1240
    prev=[0x1219], succ=[0x17f82]
    =================================
    0x1241: v1241 = CALLER 
    0x1242: v1242(0x0) = CONST 
    0x1246: MSTORE v1242(0x0), v1241
    0x1247: v1247(0x0) = CONST 
    0x124a: v124a = MLOAD v1247(0x0)
    0x124b: v124b(0x20) = CONST 
    0x124d: v124d(0x18a2) = CONST 
    0x1255: MSTORE v1247(0x0), v124a
    0x1256: v1256(0x20) = CONST 
    0x125a: MSTORE v1256(0x20), v58e3c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8)
    0x125b: v125b(0x40) = CONST 
    0x125f: v125f = SHA3 v1242(0x0), v125b(0x40)
    0x1262: SSTORE v125f, v123f_0
    0x1264: v1264 = MLOAD v125b(0x40)
    0x1267: MSTORE v1264, v1242(0x0)
    0x126a: v126a = ADD v1264, v1256(0x20)
    0x126e: MSTORE v126a, v1241
    0x126f: v126f = CALLVALUE 
    0x1272: v1272 = ADD v125b(0x40), v1264
    0x1273: MSTORE v1272, v126f
    0x1274: v1274(0x60) = CONST 
    0x1277: v1277 = ADD v1264, v1274(0x60)
    0x127b: MSTORE v1277, v123f_0
    0x127c: v127c = MLOAD v125b(0x40)
    0x127d: v127d(0xdcbc1c05240f31ff3ad067ef1ee35ce4997762752e3a095284754544f4c709d7) = CONST 
    0x12a1: v12a1 = SUB v1264, v127c
    0x12a2: v12a2(0x80) = CONST 
    0x12a4: v12a4 = ADD v12a2(0x80), v12a1
    0x12a6: LOG1 v127c, v12a4, v127d(0xdcbc1c05240f31ff3ad067ef1ee35ce4997762752e3a095284754544f4c709d7)
    0x12a7: JUMP v4c0(0x17f82)
    0x58e3c: v58e3c(0x54cdd369e4e8a8515e52ca72ec816c2101831ad1f18bf44102ed171459c9b4f8) = CONST 

    Begin block 0x17f82
    prev=[0x1240], succ=[]
    =================================
    0x17f83: STOP 

}

function changeAccountLevelsAddr(address)() public {
    Begin block 0x4c7
    prev=[], succ=[0x4cf, 0x4d3]
    =================================
    0x4c8: v4c8 = CALLVALUE 
    0x4ca: v4ca = ISZERO v4c8
    0x4cb: v4cb(0x4d3) = CONST 
    0x4ce: JUMPI v4cb(0x4d3), v4ca

    Begin block 0x4cf
    prev=[0x4c7], succ=[]
    =================================
    0x4cf: v4cf(0x0) = CONST 
    0x4d2: REVERT v4cf(0x0), v4cf(0x0)

    Begin block 0x4d3
    prev=[0x4c7], succ=[0x12a8]
    =================================
    0x4d5: v4d5(0x17fa3) = CONST 
    0x4d8: v4d8(0x1) = CONST 
    0x4da: v4da(0xa0) = CONST 
    0x4dc: v4dc(0x2) = CONST 
    0x4de: v4de(0x10000000000000000000000000000000000000000) = EXP v4dc(0x2), v4da(0xa0)
    0x4df: v4df(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4de(0x10000000000000000000000000000000000000000), v4d8(0x1)
    0x4e0: v4e0(0x4) = CONST 
    0x4e2: v4e2 = CALLDATALOAD v4e0(0x4)
    0x4e3: v4e3 = AND v4e2, v4df(0xffffffffffffffffffffffffffffffffffffffff)
    0x4e4: v4e4(0x12a8) = CONST 
    0x4e7: JUMP v4e4(0x12a8)

    Begin block 0x12a8
    prev=[0x4d3], succ=[0x12bb, 0x12bf]
    =================================
    0x12a9: v12a9(0x0) = CONST 
    0x12ab: v12ab = SLOAD v12a9(0x0)
    0x12ac: v12ac(0x1) = CONST 
    0x12ae: v12ae(0xa0) = CONST 
    0x12b0: v12b0(0x2) = CONST 
    0x12b2: v12b2(0x10000000000000000000000000000000000000000) = EXP v12b0(0x2), v12ae(0xa0)
    0x12b3: v12b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12b2(0x10000000000000000000000000000000000000000), v12ac(0x1)
    0x12b4: v12b4 = AND v12b3(0xffffffffffffffffffffffffffffffffffffffff), v12ab
    0x12b5: v12b5 = CALLER 
    0x12b6: v12b6 = EQ v12b5, v12b4
    0x12b7: v12b7(0x12bf) = CONST 
    0x12ba: JUMPI v12b7(0x12bf), v12b6

    Begin block 0x12bb
    prev=[0x12a8], succ=[]
    =================================
    0x12bb: v12bb(0x0) = CONST 
    0x12be: REVERT v12bb(0x0), v12bb(0x0)

    Begin block 0x12bf
    prev=[0x12a8], succ=[0x17fa3]
    =================================
    0x12c0: v12c0(0x2) = CONST 
    0x12c3: v12c3 = SLOAD v12c0(0x2)
    0x12c4: v12c4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12d9: v12d9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v12c4(0xffffffffffffffffffffffffffffffffffffffff)
    0x12da: v12da = AND v12d9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v12c3
    0x12db: v12db(0x1) = CONST 
    0x12dd: v12dd(0xa0) = CONST 
    0x12df: v12df(0x2) = CONST 
    0x12e1: v12e1(0x10000000000000000000000000000000000000000) = EXP v12df(0x2), v12dd(0xa0)
    0x12e2: v12e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12e1(0x10000000000000000000000000000000000000000), v12db(0x1)
    0x12e6: v12e6 = AND v12e2(0xffffffffffffffffffffffffffffffffffffffff), v4e3
    0x12ea: v12ea = OR v12e6, v12da
    0x12ec: SSTORE v12c0(0x2), v12ea
    0x12ed: JUMP v4d5(0x17fa3)

    Begin block 0x17fa3
    prev=[0x12bf], succ=[]
    =================================
    0x17fa4: STOP 

}

function accountLevelsAddr()() public {
    Begin block 0x4e8
    prev=[], succ=[0x4f0, 0x4f4]
    =================================
    0x4e9: v4e9 = CALLVALUE 
    0x4eb: v4eb = ISZERO v4e9
    0x4ec: v4ec(0x4f4) = CONST 
    0x4ef: JUMPI v4ec(0x4f4), v4eb

    Begin block 0x4f0
    prev=[0x4e8], succ=[]
    =================================
    0x4f0: v4f0(0x0) = CONST 
    0x4f3: REVERT v4f0(0x0), v4f0(0x0)

    Begin block 0x4f4
    prev=[0x4e8], succ=[0x12ee]
    =================================
    0x4f6: v4f6(0x17fc4) = CONST 
    0x4f9: v4f9(0x12ee) = CONST 
    0x4fc: JUMP v4f9(0x12ee)

    Begin block 0x12ee
    prev=[0x4f4], succ=[0x17fc4]
    =================================
    0x12ef: v12ef(0x2) = CONST 
    0x12f1: v12f1 = SLOAD v12ef(0x2)
    0x12f2: v12f2(0x1) = CONST 
    0x12f4: v12f4(0xa0) = CONST 
    0x12f6: v12f6(0x2) = CONST 
    0x12f8: v12f8(0x10000000000000000000000000000000000000000) = EXP v12f6(0x2), v12f4(0xa0)
    0x12f9: v12f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12f8(0x10000000000000000000000000000000000000000), v12f2(0x1)
    0x12fa: v12fa = AND v12f9(0xffffffffffffffffffffffffffffffffffffffff), v12f1
    0x12fc: JUMP v4f6(0x17fc4)

    Begin block 0x17fc4
    prev=[0x12ee], succ=[]
    =================================
    0x17fc5: v17fc5(0x40) = CONST 
    0x17fc8: v17fc8 = MLOAD v17fc5(0x40)
    0x17fc9: v17fc9(0x1) = CONST 
    0x17fcb: v17fcb(0xa0) = CONST 
    0x17fcd: v17fcd(0x2) = CONST 
    0x17fcf: v17fcf(0x10000000000000000000000000000000000000000) = EXP v17fcd(0x2), v17fcb(0xa0)
    0x17fd0: v17fd0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17fcf(0x10000000000000000000000000000000000000000), v17fc9(0x1)
    0x17fd3: v17fd3 = AND v12fa, v17fd0(0xffffffffffffffffffffffffffffffffffffffff)
    0x17fd5: MSTORE v17fc8, v17fd3
    0x17fd6: v17fd6 = MLOAD v17fc5(0x40)
    0x17fda: v17fda = SUB v17fc8, v17fd6
    0x17fdb: v17fdb(0x20) = CONST 
    0x17fdd: v17fdd = ADD v17fdb(0x20), v17fda
    0x17fdf: RETURN v17fd6, v17fdd

}

function balanceOf(address,address)() public {
    Begin block 0x4fd
    prev=[], succ=[0x505, 0x509]
    =================================
    0x4fe: v4fe = CALLVALUE 
    0x500: v500 = ISZERO v4fe
    0x501: v501(0x509) = CONST 
    0x504: JUMPI v501(0x509), v500

    Begin block 0x505
    prev=[0x4fd], succ=[]
    =================================
    0x505: v505(0x0) = CONST 
    0x508: REVERT v505(0x0), v505(0x0)

    Begin block 0x509
    prev=[0x4fd], succ=[0x12fd]
    =================================
    0x50b: v50b(0x17fff) = CONST 
    0x50e: v50e(0x1) = CONST 
    0x510: v510(0xa0) = CONST 
    0x512: v512(0x2) = CONST 
    0x514: v514(0x10000000000000000000000000000000000000000) = EXP v512(0x2), v510(0xa0)
    0x515: v515(0xffffffffffffffffffffffffffffffffffffffff) = SUB v514(0x10000000000000000000000000000000000000000), v50e(0x1)
    0x516: v516(0x4) = CONST 
    0x518: v518 = CALLDATALOAD v516(0x4)
    0x51a: v51a = AND v515(0xffffffffffffffffffffffffffffffffffffffff), v518
    0x51c: v51c(0x24) = CONST 
    0x51e: v51e = CALLDATALOAD v51c(0x24)
    0x51f: v51f = AND v51e, v515(0xffffffffffffffffffffffffffffffffffffffff)
    0x520: v520(0x12fd) = CONST 
    0x523: JUMP v520(0x12fd)

    Begin block 0x12fd
    prev=[0x509], succ=[0x17fff]
    =================================
    0x12fe: v12fe(0x1) = CONST 
    0x1300: v1300(0xa0) = CONST 
    0x1302: v1302(0x2) = CONST 
    0x1304: v1304(0x10000000000000000000000000000000000000000) = EXP v1302(0x2), v1300(0xa0)
    0x1305: v1305(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1304(0x10000000000000000000000000000000000000000), v12fe(0x1)
    0x1308: v1308 = AND v1305(0xffffffffffffffffffffffffffffffffffffffff), v51a
    0x1309: v1309(0x0) = CONST 
    0x130d: MSTORE v1309(0x0), v1308
    0x130e: v130e(0x6) = CONST 
    0x1310: v1310(0x20) = CONST 
    0x1314: MSTORE v1310(0x20), v130e(0x6)
    0x1315: v1315(0x40) = CONST 
    0x1319: v1319 = SHA3 v1309(0x0), v1315(0x40)
    0x131d: v131d = AND v1305(0xffffffffffffffffffffffffffffffffffffffff), v51f
    0x131f: MSTORE v1309(0x0), v131d
    0x1323: MSTORE v1310(0x20), v1319
    0x1324: v1324 = SHA3 v1309(0x0), v1315(0x40)
    0x1325: v1325 = SLOAD v1324
    0x1327: JUMP v50b(0x17fff)

    Begin block 0x17fff
    prev=[0x12fd], succ=[]
    =================================
    0x18000: v18000(0x40) = CONST 
    0x18003: v18003 = MLOAD v18000(0x40)
    0x18006: MSTORE v18003, v1325
    0x18007: v18007 = MLOAD v18000(0x40)
    0x1800b: v1800b = SUB v18003, v18007
    0x1800c: v1800c(0x20) = CONST 
    0x1800e: v1800e = ADD v1800c(0x20), v1800b
    0x18010: RETURN v18007, v1800e

}

function admin()() public {
    Begin block 0x524
    prev=[], succ=[0x52c, 0x530]
    =================================
    0x525: v525 = CALLVALUE 
    0x527: v527 = ISZERO v525
    0x528: v528(0x530) = CONST 
    0x52b: JUMPI v528(0x530), v527

    Begin block 0x52c
    prev=[0x524], succ=[]
    =================================
    0x52c: v52c(0x0) = CONST 
    0x52f: REVERT v52c(0x0), v52c(0x0)

    Begin block 0x530
    prev=[0x524], succ=[0x1328]
    =================================
    0x532: v532(0x18030) = CONST 
    0x535: v535(0x1328) = CONST 
    0x538: JUMP v535(0x1328)

    Begin block 0x1328
    prev=[0x530], succ=[0x18030]
    =================================
    0x1329: v1329(0x0) = CONST 
    0x132b: v132b = SLOAD v1329(0x0)
    0x132c: v132c(0x1) = CONST 
    0x132e: v132e(0xa0) = CONST 
    0x1330: v1330(0x2) = CONST 
    0x1332: v1332(0x10000000000000000000000000000000000000000) = EXP v1330(0x2), v132e(0xa0)
    0x1333: v1333(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1332(0x10000000000000000000000000000000000000000), v132c(0x1)
    0x1334: v1334 = AND v1333(0xffffffffffffffffffffffffffffffffffffffff), v132b
    0x1336: JUMP v532(0x18030)

    Begin block 0x18030
    prev=[0x1328], succ=[]
    =================================
    0x18031: v18031(0x40) = CONST 
    0x18034: v18034 = MLOAD v18031(0x40)
    0x18035: v18035(0x1) = CONST 
    0x18037: v18037(0xa0) = CONST 
    0x18039: v18039(0x2) = CONST 
    0x1803b: v1803b(0x10000000000000000000000000000000000000000) = EXP v18039(0x2), v18037(0xa0)
    0x1803c: v1803c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1803b(0x10000000000000000000000000000000000000000), v18035(0x1)
    0x1803f: v1803f = AND v1334, v1803c(0xffffffffffffffffffffffffffffffffffffffff)
    0x18041: MSTORE v18034, v1803f
    0x18042: v18042 = MLOAD v18031(0x40)
    0x18046: v18046 = SUB v18034, v18042
    0x18047: v18047(0x20) = CONST 
    0x18049: v18049 = ADD v18047(0x20), v18046
    0x1804b: RETURN v18042, v18049

}

function availableVolume(address,uint256,address,uint256,uint256,uint256,address,uint8,bytes32,bytes32)() public {
    Begin block 0x539
    prev=[], succ=[0x541, 0x545]
    =================================
    0x53a: v53a = CALLVALUE 
    0x53c: v53c = ISZERO v53a
    0x53d: v53d(0x545) = CONST 
    0x540: JUMPI v53d(0x545), v53c

    Begin block 0x541
    prev=[0x539], succ=[]
    =================================
    0x541: v541(0x0) = CONST 
    0x544: REVERT v541(0x0), v541(0x0)

    Begin block 0x545
    prev=[0x539], succ=[0x1806b]
    =================================
    0x547: v547(0x1806b) = CONST 
    0x54a: v54a(0x1) = CONST 
    0x54c: v54c(0xa0) = CONST 
    0x54e: v54e(0x2) = CONST 
    0x550: v550(0x10000000000000000000000000000000000000000) = EXP v54e(0x2), v54c(0xa0)
    0x551: v551(0xffffffffffffffffffffffffffffffffffffffff) = SUB v550(0x10000000000000000000000000000000000000000), v54a(0x1)
    0x552: v552(0x4) = CONST 
    0x554: v554 = CALLDATALOAD v552(0x4)
    0x556: v556 = AND v551(0xffffffffffffffffffffffffffffffffffffffff), v554
    0x558: v558(0x24) = CONST 
    0x55a: v55a = CALLDATALOAD v558(0x24)
    0x55c: v55c(0x44) = CONST 
    0x55e: v55e = CALLDATALOAD v55c(0x44)
    0x560: v560 = AND v551(0xffffffffffffffffffffffffffffffffffffffff), v55e
    0x562: v562(0x64) = CONST 
    0x564: v564 = CALLDATALOAD v562(0x64)
    0x566: v566(0x84) = CONST 
    0x568: v568 = CALLDATALOAD v566(0x84)
    0x56a: v56a(0xa4) = CONST 
    0x56c: v56c = CALLDATALOAD v56a(0xa4)
    0x56e: v56e(0xc4) = CONST 
    0x570: v570 = CALLDATALOAD v56e(0xc4)
    0x571: v571 = AND v570, v551(0xffffffffffffffffffffffffffffffffffffffff)
    0x572: v572(0xff) = CONST 
    0x574: v574(0xe4) = CONST 
    0x576: v576 = CALLDATALOAD v574(0xe4)
    0x577: v577 = AND v576, v572(0xff)
    0x578: v578(0x104) = CONST 
    0x57b: v57b = CALLDATALOAD v578(0x104)
    0x57c: v57c(0x124) = CONST 
    0x57f: v57f = CALLDATALOAD v57c(0x124)
    0x580: v580(0x1337) = CONST 
    0x583: v583_0 = CALLPRIVATE v580(0x1337), v57f, v57b, v577, v571, v56c, v568, v564, v560, v55a, v556, v547(0x1806b)

    Begin block 0x1806b
    prev=[0x545], succ=[]
    =================================
    0x1806c: v1806c(0x40) = CONST 
    0x1806f: v1806f = MLOAD v1806c(0x40)
    0x18072: MSTORE v1806f, v583_0
    0x18073: v18073 = MLOAD v1806c(0x40)
    0x18077: v18077 = SUB v1806f, v18073
    0x18078: v18078(0x20) = CONST 
    0x1807a: v1807a = ADD v18078(0x20), v18077
    0x1807c: RETURN v18073, v1807a

}

function 0xf25(vf25arg0, vf25arg1, vf25arg2, vf25arg3, vf25arg4, vf25arg5, vf25arg6, vf25arg7, vf25arg8, vf25arg9, vf25arga, vf25argb, vf25argc) private {
    Begin block 0xf25
    prev=[], succ=[0xf57, 0xf6d]
    =================================
    0xf26: vf26(0x1) = CONST 
    0xf28: vf28(0xa0) = CONST 
    0xf2a: vf2a(0x2) = CONST 
    0xf2c: vf2c(0x10000000000000000000000000000000000000000) = EXP vf2a(0x2), vf28(0xa0)
    0xf2d: vf2d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf2c(0x10000000000000000000000000000000000000000), vf26(0x1)
    0xf30: vf30 = AND vf25argb, vf2d(0xffffffffffffffffffffffffffffffffffffffff)
    0xf31: vf31(0x0) = CONST 
    0xf35: MSTORE vf31(0x0), vf30
    0xf36: vf36(0x6) = CONST 
    0xf38: vf38(0x20) = CONST 
    0xf3c: MSTORE vf38(0x20), vf36(0x6)
    0xf3d: vf3d(0x40) = CONST 
    0xf41: vf41 = SHA3 vf31(0x0), vf3d(0x40)
    0xf44: vf44 = AND vf25arg0, vf2d(0xffffffffffffffffffffffffffffffffffffffff)
    0xf46: MSTORE vf31(0x0), vf44
    0xf49: MSTORE vf38(0x20), vf41
    0xf4c: vf4c = SHA3 vf31(0x0), vf3d(0x40)
    0xf4d: vf4d = SLOAD vf4c
    0xf4f: vf4f = GT vf25arg1, vf4d
    0xf51: vf51 = ISZERO vf4f
    0xf53: vf53(0xf6d) = CONST 
    0xf56: JUMPI vf53(0xf6d), vf4f

    Begin block 0xf57
    prev=[0xf25], succ=[0xf6a]
    =================================
    0xf59: vf59(0xf6a) = CONST 
    0xf66: vf66(0x1337) = CONST 
    0xf69: vf69_0 = CALLPRIVATE vf66(0x1337), vf25arg2, vf25arg3, vf25arg4, vf25arg5, vf25arg6, vf25arg7, vf25arg8, vf25arg9, vf25arga, vf25argb, vf59(0xf6a)

    Begin block 0xf6a
    prev=[0xf57], succ=[0xf6d]
    =================================
    0xf6b: vf6b = LT vf69_0, vf25arg1
    0xf6c: vf6c = ISZERO vf6b
    0x63f8: v63f8(0xf6d) = CONST 
    0x6418: JUMP v63f8(0xf6d)

    Begin block 0xf6d
    prev=[0xf25, 0xf6a], succ=[0xf74, 0xf7b]
    =================================
    0xf6d_0x0: vf6d_0 = PHI vf51, vf6c
    0xf6e: vf6e = ISZERO vf6d_0
    0xf6f: vf6f = ISZERO vf6e
    0xf70: vf70(0xf7b) = CONST 
    0xf73: JUMPI vf70(0xf7b), vf6f

    Begin block 0xf74
    prev=[0xf6d], succ=[0x1809c]
    =================================
    0xf75: vf75(0x0) = CONST 
    0xf77: vf77(0x1809c) = CONST 
    0xf7a: JUMP vf77(0x1809c)

    Begin block 0x1809c
    prev=[0xf74], succ=[]
    =================================
    0x180ab: RETURNPRIVATE vf25argc, vf75(0x0)

    Begin block 0xf7b
    prev=[0xf6d], succ=[0x181bf]
    =================================
    0xf7d: vf7d(0x1) = CONST 
    0x6df8: v6df8(0x181bf) = CONST 
    0x6e18: JUMP v6df8(0x181bf)

    Begin block 0x181bf
    prev=[0xf7b], succ=[]
    =================================
    0x181ce: RETURNPRIVATE vf25argc, vf7d(0x1)

}

