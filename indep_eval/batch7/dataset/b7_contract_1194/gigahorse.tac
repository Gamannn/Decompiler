// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1194
// Public functions (24):
//   addOwner(address)  [0x7065cb48]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   getFreezeTimestamp(address)  [0x9c4b9c8a]
//   getOwners()  [0xa0e67e2b]
//   getRemainingSupply()  [0xe4b7fb73]
//   mint(address,uint256,uint256)  [0x156e29f6]
//   mintClose()  [0xa0214c1c]
//   mintOpen()  [0x24bbd049]
//   name()  [0x6fdde03]
//   removeOwner(address)  [0x173825d9]
//   setFreeze(address,uint256)  [0x376db394]
//   setRemainingSupply(uint256)  [0xc1b33d2]
//   setTokenName(string)  [0xa4f29aad]
//   setTokenSymbol(string)  [0xba51b1b4]
//   setTotalSupply(uint256)  [0xf7ea7a3d]
//   superMint(address,uint256)  [0xfa6171e4]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (11 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x6, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, type: address[]   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xa_0_0]
// Access-guarded functions (6):
//   addOwner(address) guarded by 0x7
//   addOwner(address) guarded by 0x9
//   getFreezeTimestamp(address) guarded by 0x7
//   getFreezeTimestamp(address) guarded by 0x9
//   mintClose() guarded by 0x7
//   mintClose() guarded by 0x9
//   mintOpen() guarded by 0x7
//   mintOpen() guarded by 0x9
//   transfer(address,uint256) guarded by 0x5
//   transfer(address,uint256) guarded by 0x9
//   transferFrom(address,address,uint256) guarded by 0x5
//   transferFrom(address,address,uint256) guarded by 0x6
//   transferFrom(address,address,uint256) guarded by 0x9
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0xa92a0]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x9a2a0: v9a2a0(0xa92a0) = CONST 
    0x9a2c0: JUMPI v9a2a0(0xa92a0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0xa9ca0]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x9aca0: v9aca0(0xa9ca0) = CONST 
    0x9acc0: JUMPI v9aca0(0xa9ca0), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0xaa6a0]
    =================================
    0x41: v41(0x95ea7b3) = CONST 
    0x46: v46 = EQ v41(0x95ea7b3), v34
    0x9b6a0: v9b6a0(0xaa6a0) = CONST 
    0x9b6c0: JUMPI v9b6a0(0xaa6a0), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0xab0a0]
    =================================
    0x4c: v4c(0xc1b33d2) = CONST 
    0x51: v51 = EQ v4c(0xc1b33d2), v34
    0x9c0a0: v9c0a0(0xab0a0) = CONST 
    0x9c0c0: JUMPI v9c0a0(0xab0a0), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0xabaa0]
    =================================
    0x57: v57(0x156e29f6) = CONST 
    0x5c: v5c = EQ v57(0x156e29f6), v34
    0x9caa0: v9caa0(0xabaa0) = CONST 
    0x9cac0: JUMPI v9caa0(0xabaa0), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0xac4a0]
    =================================
    0x62: v62(0x173825d9) = CONST 
    0x67: v67 = EQ v62(0x173825d9), v34
    0x9d4a0: v9d4a0(0xac4a0) = CONST 
    0x9d4c0: JUMPI v9d4a0(0xac4a0), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0xacea0]
    =================================
    0x6d: v6d(0x18160ddd) = CONST 
    0x72: v72 = EQ v6d(0x18160ddd), v34
    0x9dea0: v9dea0(0xacea0) = CONST 
    0x9dec0: JUMPI v9dea0(0xacea0), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0xad8a0]
    =================================
    0x78: v78(0x23b872dd) = CONST 
    0x7d: v7d = EQ v78(0x23b872dd), v34
    0x9e8a0: v9e8a0(0xad8a0) = CONST 
    0x9e8c0: JUMPI v9e8a0(0xad8a0), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0xae2a0]
    =================================
    0x83: v83(0x24bbd049) = CONST 
    0x88: v88 = EQ v83(0x24bbd049), v34
    0x9f2a0: v9f2a0(0xae2a0) = CONST 
    0x9f2c0: JUMPI v9f2a0(0xae2a0), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0xaeca0]
    =================================
    0x8e: v8e(0x313ce567) = CONST 
    0x93: v93 = EQ v8e(0x313ce567), v34
    0x9fca0: v9fca0(0xaeca0) = CONST 
    0x9fcc0: JUMPI v9fca0(0xaeca0), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0xaf6a0]
    =================================
    0x99: v99(0x376db394) = CONST 
    0x9e: v9e = EQ v99(0x376db394), v34
    0xa06a0: va06a0(0xaf6a0) = CONST 
    0xa06c0: JUMPI va06a0(0xaf6a0), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0xb00a0]
    =================================
    0xa4: va4(0x7065cb48) = CONST 
    0xa9: va9 = EQ va4(0x7065cb48), v34
    0xa10a0: va10a0(0xb00a0) = CONST 
    0xa10c0: JUMPI va10a0(0xb00a0), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0xb0aa0]
    =================================
    0xaf: vaf(0x70a08231) = CONST 
    0xb4: vb4 = EQ vaf(0x70a08231), v34
    0xa1aa0: va1aa0(0xb0aa0) = CONST 
    0xa1ac0: JUMPI va1aa0(0xb0aa0), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0xb14a0]
    =================================
    0xba: vba(0x95d89b41) = CONST 
    0xbf: vbf = EQ vba(0x95d89b41), v34
    0xa24a0: va24a0(0xb14a0) = CONST 
    0xa24c0: JUMPI va24a0(0xb14a0), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0xb1ea0]
    =================================
    0xc5: vc5(0x9c4b9c8a) = CONST 
    0xca: vca = EQ vc5(0x9c4b9c8a), v34
    0xa2ea0: va2ea0(0xb1ea0) = CONST 
    0xa2ec0: JUMPI va2ea0(0xb1ea0), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0xb28a0]
    =================================
    0xd0: vd0(0xa0214c1c) = CONST 
    0xd5: vd5 = EQ vd0(0xa0214c1c), v34
    0xa38a0: va38a0(0xb28a0) = CONST 
    0xa38c0: JUMPI va38a0(0xb28a0), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0xb32a0]
    =================================
    0xdb: vdb(0xa0e67e2b) = CONST 
    0xe0: ve0 = EQ vdb(0xa0e67e2b), v34
    0xa42a0: va42a0(0xb32a0) = CONST 
    0xa42c0: JUMPI va42a0(0xb32a0), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0xb3ca0]
    =================================
    0xe6: ve6(0xa4f29aad) = CONST 
    0xeb: veb = EQ ve6(0xa4f29aad), v34
    0xa4ca0: va4ca0(0xb3ca0) = CONST 
    0xa4cc0: JUMPI va4ca0(0xb3ca0), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0xb46a0]
    =================================
    0xf1: vf1(0xa9059cbb) = CONST 
    0xf6: vf6 = EQ vf1(0xa9059cbb), v34
    0xa56a0: va56a0(0xb46a0) = CONST 
    0xa56c0: JUMPI va56a0(0xb46a0), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0xb50a0]
    =================================
    0xfc: vfc(0xba51b1b4) = CONST 
    0x101: v101 = EQ vfc(0xba51b1b4), v34
    0xa60a0: va60a0(0xb50a0) = CONST 
    0xa60c0: JUMPI va60a0(0xb50a0), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0xb5aa0]
    =================================
    0x107: v107(0xdd62ed3e) = CONST 
    0x10c: v10c = EQ v107(0xdd62ed3e), v34
    0xa6aa0: va6aa0(0xb5aa0) = CONST 
    0xa6ac0: JUMPI va6aa0(0xb5aa0), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0xb64a0]
    =================================
    0x112: v112(0xe4b7fb73) = CONST 
    0x117: v117 = EQ v112(0xe4b7fb73), v34
    0xa74a0: va74a0(0xb64a0) = CONST 
    0xa74c0: JUMPI va74a0(0xb64a0), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0xb6ea0]
    =================================
    0x11d: v11d(0xf7ea7a3d) = CONST 
    0x122: v122 = EQ v11d(0xf7ea7a3d), v34
    0xa7ea0: va7ea0(0xb6ea0) = CONST 
    0xa7ec0: JUMPI va7ea0(0xb6ea0), v122

    Begin block 0x127
    prev=[0x11c], succ=[0xa92a0, 0xb78a0]
    =================================
    0x128: v128(0xfa6171e4) = CONST 
    0x12d: v12d = EQ v128(0xfa6171e4), v34
    0xa88a0: va88a0(0xb78a0) = CONST 
    0xa88c0: JUMPI va88a0(0xb78a0), v12d

    Begin block 0xa92a0
    prev=[0x0, 0x127], succ=[]
    =================================
    0xa92c0: va92c0(0x132) = CONST 
    0xa92e0: CALLPRIVATE va92c0(0x132)

    Begin block 0xb78a0
    prev=[0x127], succ=[]
    =================================
    0xb78c0: vb78c0(0x4e3) = CONST 
    0xb78e0: CALLPRIVATE vb78c0(0x4e3)

    Begin block 0xb6ea0
    prev=[0x11c], succ=[]
    =================================
    0xb6ec0: vb6ec0(0x4cd) = CONST 
    0xb6ee0: CALLPRIVATE vb6ec0(0x4cd)

    Begin block 0xb64a0
    prev=[0x111], succ=[]
    =================================
    0xb64c0: vb64c0(0x4ba) = CONST 
    0xb64e0: CALLPRIVATE vb64c0(0x4ba)

    Begin block 0xb5aa0
    prev=[0x106], succ=[]
    =================================
    0xb5ac0: vb5ac0(0x495) = CONST 
    0xb5ae0: CALLPRIVATE vb5ac0(0x495)

    Begin block 0xb50a0
    prev=[0xfb], succ=[]
    =================================
    0xb50c0: vb50c0(0x444) = CONST 
    0xb50e0: CALLPRIVATE vb50c0(0x444)

    Begin block 0xb46a0
    prev=[0xf0], succ=[]
    =================================
    0xb46c0: vb46c0(0x422) = CONST 
    0xb46e0: CALLPRIVATE vb46c0(0x422)

    Begin block 0xb3ca0
    prev=[0xe5], succ=[]
    =================================
    0xb3cc0: vb3cc0(0x3d1) = CONST 
    0xb3ce0: CALLPRIVATE vb3cc0(0x3d1)

    Begin block 0xb32a0
    prev=[0xda], succ=[]
    =================================
    0xb32c0: vb32c0(0x36b) = CONST 
    0xb32e0: CALLPRIVATE vb32c0(0x36b)

    Begin block 0xb28a0
    prev=[0xcf], succ=[]
    =================================
    0xb28c0: vb28c0(0x358) = CONST 
    0xb28e0: CALLPRIVATE vb28c0(0x358)

    Begin block 0xb1ea0
    prev=[0xc4], succ=[]
    =================================
    0xb1ec0: vb1ec0(0x339) = CONST 
    0xb1ee0: CALLPRIVATE vb1ec0(0x339)

    Begin block 0xb14a0
    prev=[0xb9], succ=[]
    =================================
    0xb14c0: vb14c0(0x326) = CONST 
    0xb14e0: CALLPRIVATE vb14c0(0x326)

    Begin block 0xb0aa0
    prev=[0xae], succ=[]
    =================================
    0xb0ac0: vb0ac0(0x307) = CONST 
    0xb0ae0: CALLPRIVATE vb0ac0(0x307)

    Begin block 0xb00a0
    prev=[0xa3], succ=[]
    =================================
    0xb00c0: vb00c0(0x2e8) = CONST 
    0xb00e0: CALLPRIVATE vb00c0(0x2e8)

    Begin block 0xaf6a0
    prev=[0x98], succ=[]
    =================================
    0xaf6c0: vaf6c0(0x2c6) = CONST 
    0xaf6e0: CALLPRIVATE vaf6c0(0x2c6)

    Begin block 0xaeca0
    prev=[0x8d], succ=[]
    =================================
    0xaecc0: vaecc0(0x2b3) = CONST 
    0xaece0: CALLPRIVATE vaecc0(0x2b3)

    Begin block 0xae2a0
    prev=[0x82], succ=[]
    =================================
    0xae2c0: vae2c0(0x2a0) = CONST 
    0xae2e0: CALLPRIVATE vae2c0(0x2a0)

    Begin block 0xad8a0
    prev=[0x77], succ=[]
    =================================
    0xad8c0: vad8c0(0x278) = CONST 
    0xad8e0: CALLPRIVATE vad8c0(0x278)

    Begin block 0xacea0
    prev=[0x6c], succ=[]
    =================================
    0xacec0: vacec0(0x253) = CONST 
    0xacee0: CALLPRIVATE vacec0(0x253)

    Begin block 0xac4a0
    prev=[0x61], succ=[]
    =================================
    0xac4c0: vac4c0(0x234) = CONST 
    0xac4e0: CALLPRIVATE vac4c0(0x234)

    Begin block 0xabaa0
    prev=[0x56], succ=[]
    =================================
    0xabac0: vabac0(0x20d) = CONST 
    0xabae0: CALLPRIVATE vabac0(0x20d)

    Begin block 0xab0a0
    prev=[0x4b], succ=[]
    =================================
    0xab0c0: vab0c0(0x1f7) = CONST 
    0xab0e0: CALLPRIVATE vab0c0(0x1f7)

    Begin block 0xaa6a0
    prev=[0x40], succ=[]
    =================================
    0xaa6c0: vaa6c0(0x1c1) = CONST 
    0xaa6e0: CALLPRIVATE vaa6c0(0x1c1)

    Begin block 0xa9ca0
    prev=[0xd], succ=[]
    =================================
    0xa9cc0: va9cc0(0x137) = CONST 
    0xa9ce0: CALLPRIVATE va9cc0(0x137)

}

function 0x1073(v1073arg0, v1073arg1, v1073arg2, v1073arg3) private {
    Begin block 0x1073
    prev=[], succ=[0x107e, 0x1082]
    =================================
    0x1074: v1074(0x0) = CONST 
    0x1078: v1078 = LT v1073arg0, v1074(0x0)
    0x1079: v1079 = ISZERO v1078
    0x107a: v107a(0x1082) = CONST 
    0x107d: JUMPI v107a(0x1082), v1079

    Begin block 0x107e
    prev=[0x1073], succ=[]
    =================================
    0x107e: v107e(0x0) = CONST 
    0x1081: REVERT v107e(0x0), v107e(0x0)

    Begin block 0x1082
    prev=[0x1073], succ=[0x1093, 0x1097]
    =================================
    0x1083: v1083 = CALLER 
    0x1084: v1084(0x1) = CONST 
    0x1086: v1086(0xa0) = CONST 
    0x1088: v1088(0x2) = CONST 
    0x108a: v108a(0x10000000000000000000000000000000000000000) = EXP v1088(0x2), v1086(0xa0)
    0x108b: v108b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v108a(0x10000000000000000000000000000000000000000), v1084(0x1)
    0x108c: v108c = AND v108b(0xffffffffffffffffffffffffffffffffffffffff), v1083
    0x108d: v108d = ISZERO v108c
    0x108e: v108e = ISZERO v108d
    0x108f: v108f(0x1097) = CONST 
    0x1092: JUMPI v108f(0x1097), v108e

    Begin block 0x1093
    prev=[0x1082], succ=[]
    =================================
    0x1093: v1093(0x0) = CONST 
    0x1096: REVERT v1093(0x0), v1093(0x0)

    Begin block 0x1097
    prev=[0x1082], succ=[0x10a8, 0x10ac]
    =================================
    0x1098: v1098(0x1) = CONST 
    0x109a: v109a(0xa0) = CONST 
    0x109c: v109c(0x2) = CONST 
    0x109e: v109e(0x10000000000000000000000000000000000000000) = EXP v109c(0x2), v109a(0xa0)
    0x109f: v109f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v109e(0x10000000000000000000000000000000000000000), v1098(0x1)
    0x10a1: v10a1 = AND v1073arg1, v109f(0xffffffffffffffffffffffffffffffffffffffff)
    0x10a2: v10a2 = ISZERO v10a1
    0x10a3: v10a3 = ISZERO v10a2
    0x10a4: v10a4(0x10ac) = CONST 
    0x10a7: JUMPI v10a4(0x10ac), v10a3

    Begin block 0x10a8
    prev=[0x1097], succ=[]
    =================================
    0x10a8: v10a8(0x0) = CONST 
    0x10ab: REVERT v10a8(0x0), v10a8(0x0)

    Begin block 0x10ac
    prev=[0x1097], succ=[]
    =================================
    0x10ae: v10ae(0x1) = CONST 
    0x10b0: v10b0(0xa0) = CONST 
    0x10b2: v10b2(0x2) = CONST 
    0x10b4: v10b4(0x10000000000000000000000000000000000000000) = EXP v10b2(0x2), v10b0(0xa0)
    0x10b5: v10b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10b4(0x10000000000000000000000000000000000000000), v10ae(0x1)
    0x10b8: v10b8 = AND v10b5(0xffffffffffffffffffffffffffffffffffffffff), v1073arg2
    0x10b9: v10b9(0x0) = CONST 
    0x10bd: MSTORE v10b9(0x0), v10b8
    0x10be: v10be(0x6) = CONST 
    0x10c0: v10c0(0x20) = CONST 
    0x10c4: MSTORE v10c0(0x20), v10be(0x6)
    0x10c5: v10c5(0x40) = CONST 
    0x10c9: v10c9 = SHA3 v10b9(0x0), v10c5(0x40)
    0x10cd: v10cd = AND v10b5(0xffffffffffffffffffffffffffffffffffffffff), v1073arg1
    0x10cf: MSTORE v10b9(0x0), v10cd
    0x10d3: MSTORE v10c0(0x20), v10c9
    0x10d6: v10d6 = SHA3 v10b9(0x0), v10c5(0x40)
    0x10d7: SSTORE v10d6, v1073arg0
    0x10d8: v10d8(0x1) = CONST 
    0x10db: RETURNPRIVATE v1073arg3, v10d8(0x1)

}

function 0x10e4(v10e4arg0) private {
    Begin block 0x10e4
    prev=[], succ=[]
    =================================
    0x10e5: v10e5(0x4) = CONST 
    0x10e7: v10e7 = SLOAD v10e5(0x4)
    0x10e9: RETURNPRIVATE v10e4arg0, v10e7

}

function 0x10ea(v10eaarg0, v10eaarg1) private {
    Begin block 0x10ea
    prev=[], succ=[0x110a, 0x1111]
    =================================
    0x10eb: v10eb(0x1) = CONST 
    0x10ed: v10ed(0xa0) = CONST 
    0x10ef: v10ef(0x2) = CONST 
    0x10f1: v10f1(0x10000000000000000000000000000000000000000) = EXP v10ef(0x2), v10ed(0xa0)
    0x10f2: v10f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10f1(0x10000000000000000000000000000000000000000), v10eb(0x1)
    0x10f4: v10f4 = AND v10eaarg0, v10f2(0xffffffffffffffffffffffffffffffffffffffff)
    0x10f5: v10f5(0x0) = CONST 
    0x10f9: MSTORE v10f5(0x0), v10f4
    0x10fa: v10fa(0x9) = CONST 
    0x10fc: v10fc(0x20) = CONST 
    0x10fe: MSTORE v10fc(0x20), v10fa(0x9)
    0x10ff: v10ff(0x40) = CONST 
    0x1102: v1102 = SHA3 v10f5(0x0), v10ff(0x40)
    0x1103: v1103 = SLOAD v1102
    0x1104: v1104 = TIMESTAMP 
    0x1105: v1105 = LT v1104, v1103
    0x1106: v1106(0x1111) = CONST 
    0x1109: JUMPI v1106(0x1111), v1105

    Begin block 0x110a
    prev=[0x10ea], succ=[0x47a2c]
    =================================
    0x110b: v110b(0x0) = CONST 
    0x110d: v110d(0x47a2c) = CONST 
    0x1110: JUMP v110d(0x47a2c)

    Begin block 0x47a2c
    prev=[0x110a], succ=[]
    =================================
    0x47a30: RETURNPRIVATE v10eaarg1, v110b(0x0)

    Begin block 0x1111
    prev=[0x10ea], succ=[0x47a50]
    =================================
    0x1113: v1113(0x1) = CONST 
    0x1115: v1115(0x47a50) = CONST 
    0x1118: JUMP v1115(0x47a50)

    Begin block 0x47a50
    prev=[0x1111], succ=[]
    =================================
    0x47a54: RETURNPRIVATE v10eaarg1, v1113(0x1)

}

function 0x1119(v1119arg0, v1119arg1, v1119arg2) private {
    Begin block 0x1119
    prev=[], succ=[0x1125, 0x1126]
    =================================
    0x111c: v111c = ADD v1119arg0, v1119arg1
    0x111f: v111f = LT v111c, v1119arg1
    0x1120: v1120 = ISZERO v111f
    0x1121: v1121(0x1126) = CONST 
    0x1124: JUMPI v1121(0x1126), v1120

    Begin block 0x1125
    prev=[0x1119], succ=[]
    =================================
    0x1125: THROW 

    Begin block 0x1126
    prev=[0x1119], succ=[]
    =================================
    0x112b: RETURNPRIVATE v1119arg2, v111c

}

function 0x112c(v112carg0, v112carg1, v112carg2, v112carg3) private {
    Begin block 0x112c
    prev=[], succ=[0x114f, 0x1153]
    =================================
    0x112d: v112d(0x1) = CONST 
    0x112f: v112f(0xa0) = CONST 
    0x1131: v1131(0x2) = CONST 
    0x1133: v1133(0x10000000000000000000000000000000000000000) = EXP v1131(0x2), v112f(0xa0)
    0x1134: v1134(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1133(0x10000000000000000000000000000000000000000), v112d(0x1)
    0x1135: v1135 = CALLER 
    0x1136: v1136 = AND v1135, v1134(0xffffffffffffffffffffffffffffffffffffffff)
    0x1137: v1137(0x0) = CONST 
    0x113b: MSTORE v1137(0x0), v1136
    0x113c: v113c(0x9) = CONST 
    0x113e: v113e(0x20) = CONST 
    0x1140: MSTORE v113e(0x20), v113c(0x9)
    0x1141: v1141(0x40) = CONST 
    0x1144: v1144 = SHA3 v1137(0x0), v1141(0x40)
    0x1145: v1145 = SLOAD v1144
    0x1148: v1148 = TIMESTAMP 
    0x1149: v1149 = LT v1148, v1145
    0x114a: v114a = ISZERO v1149
    0x114b: v114b(0x1153) = CONST 
    0x114e: JUMPI v114b(0x1153), v114a

    Begin block 0x114f
    prev=[0x112c], succ=[]
    =================================
    0x114f: v114f(0x0) = CONST 
    0x1152: REVERT v114f(0x0), v114f(0x0)

    Begin block 0x1153
    prev=[0x112c], succ=[0x115c]
    =================================
    0x1154: v1154(0x115c) = CONST 
    0x1158: v1158(0xb1b) = CONST 
    0x115b: v115b_0 = CALLPRIVATE v1158(0xb1b), v112carg2, v1154(0x115c)

    Begin block 0x115c
    prev=[0x1153], succ=[0x47a98]
    =================================
    0x115f: v115f(0x116f) = CONST 
    0x1163: v1163(0x47a74) = CONST 
    0x1167: v1167(0x47a98) = CONST 
    0x116b: v116b(0xb1b) = CONST 
    0x116e: v116e_0 = CALLPRIVATE v116b(0xb1b), v112carg2, v1167(0x47a98)

    Begin block 0x47a98
    prev=[0x115c], succ=[0x47a74]
    =================================
    0x47a9a: v47a9a(0xffffffff) = CONST 
    0x47a9f: v47a9f(0x11e9) = CONST 
    0x47aa2: v47aa2(0x11e9) = AND v47a9f(0x11e9), v47a9a(0xffffffff)
    0x47aa3: v47aa3_0 = CALLPRIVATE v47aa2(0x11e9), v112carg0, v116e_0, v1163(0x47a74)

    Begin block 0x47a74
    prev=[0x47a98], succ=[0x116f]
    =================================
    0x47a75: v47a75(0x1235) = CONST 
    0x47a78: v47a78_0 = CALLPRIVATE v47a75(0x1235), v47aa3_0, v112carg2, v115f(0x116f)

    Begin block 0x116f
    prev=[0x47a74], succ=[0x47ae7]
    =================================
    0x1171: v1171(0x1181) = CONST 
    0x1175: v1175(0x47ac3) = CONST 
    0x1179: v1179(0x47ae7) = CONST 
    0x117d: v117d(0xb1b) = CONST 
    0x1180: v1180_0 = CALLPRIVATE v117d(0xb1b), v112carg1, v1179(0x47ae7)

    Begin block 0x47ae7
    prev=[0x116f], succ=[0x47ac3]
    =================================
    0x47ae9: v47ae9(0xffffffff) = CONST 
    0x47aee: v47aee(0x1119) = CONST 
    0x47af1: v47af1(0x1119) = AND v47aee(0x1119), v47ae9(0xffffffff)
    0x47af2: v47af2_0 = CALLPRIVATE v47af1(0x1119), v112carg0, v1180_0, v1175(0x47ac3)

    Begin block 0x47ac3
    prev=[0x47ae7], succ=[0x1181]
    =================================
    0x47ac4: v47ac4(0x1235) = CONST 
    0x47ac7: v47ac7_0 = CALLPRIVATE v47ac4(0x1235), v47af2_0, v112carg1, v1171(0x1181)

    Begin block 0x1181
    prev=[0x47ac3], succ=[0x47b12]
    =================================
    0x1184: v1184(0x1) = CONST 
    0x1186: v1186(0xa0) = CONST 
    0x1188: v1188(0x2) = CONST 
    0x118a: v118a(0x10000000000000000000000000000000000000000) = EXP v1188(0x2), v1186(0xa0)
    0x118b: v118b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v118a(0x10000000000000000000000000000000000000000), v1184(0x1)
    0x118c: v118c = AND v118b(0xffffffffffffffffffffffffffffffffffffffff), v112carg1
    0x118e: v118e(0x1) = CONST 
    0x1190: v1190(0xa0) = CONST 
    0x1192: v1192(0x2) = CONST 
    0x1194: v1194(0x10000000000000000000000000000000000000000) = EXP v1192(0x2), v1190(0xa0)
    0x1195: v1195(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1194(0x10000000000000000000000000000000000000000), v118e(0x1)
    0x1196: v1196 = AND v1195(0xffffffffffffffffffffffffffffffffffffffff), v112carg2
    0x1197: v1197(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x11b9: v11b9(0x40) = CONST 
    0x11bb: v11bb = MLOAD v11b9(0x40)
    0x11be: MSTORE v11bb, v112carg0
    0x11bf: v11bf(0x20) = CONST 
    0x11c1: v11c1 = ADD v11bf(0x20), v11bb
    0x11c2: v11c2(0x40) = CONST 
    0x11c4: v11c4 = MLOAD v11c2(0x40)
    0x11c7: v11c7 = SUB v11c1, v11c4
    0x11c9: LOG3 v11c4, v11c7, v1197(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1196, v118c
    0x11cb: v11cb(0x11d7) = CONST 
    0x11cf: v11cf(0x47b12) = CONST 
    0x11d3: v11d3(0xb1b) = CONST 
    0x11d6: v11d6_0 = CALLPRIVATE v11d3(0xb1b), v112carg2, v11cf(0x47b12)

    Begin block 0x47b12
    prev=[0x1181], succ=[0x11d7]
    =================================
    0x47b14: v47b14(0xffffffff) = CONST 
    0x47b19: v47b19(0x1119) = CONST 
    0x47b1c: v47b1c(0x1119) = AND v47b19(0x1119), v47b14(0xffffffff)
    0x47b1d: v47b1d_0 = CALLPRIVATE v47b1c(0x1119), v112carg0, v11d6_0, v11cb(0x11d7)

    Begin block 0x11d7
    prev=[0x47b12], succ=[0x11dd, 0x11de]
    =================================
    0x11d8: v11d8 = EQ v47b1d_0, v115b_0
    0x11d9: v11d9(0x11de) = CONST 
    0x11dc: JUMPI v11d9(0x11de), v11d8

    Begin block 0x11dd
    prev=[0x11d7], succ=[]
    =================================
    0x11dd: THROW 

    Begin block 0x11de
    prev=[0x11d7], succ=[]
    =================================
    0x11e0: v11e0(0x1) = CONST 
    0x11e8: RETURNPRIVATE v112carg3, v11e0(0x1)

}

function 0x11e9(v11e9arg0, v11e9arg1, v11e9arg2) private {
    Begin block 0x11e9
    prev=[], succ=[0x11f4, 0x11f5]
    =================================
    0x11ea: v11ea(0x0) = CONST 
    0x11ee: v11ee = GT v11e9arg0, v11e9arg1
    0x11ef: v11ef = ISZERO v11ee
    0x11f0: v11f0(0x11f5) = CONST 
    0x11f3: JUMPI v11f0(0x11f5), v11ef

    Begin block 0x11f4
    prev=[0x11e9], succ=[]
    =================================
    0x11f4: THROW 

    Begin block 0x11f5
    prev=[0x11e9], succ=[]
    =================================
    0x11f8: v11f8 = SUB v11e9arg1, v11e9arg0
    0x11fa: RETURNPRIVATE v11e9arg2, v11f8

}

function 0x1235(v1235arg0, v1235arg1, v1235arg2) private {
    Begin block 0x1235
    prev=[], succ=[0x1248, 0x124c]
    =================================
    0x1236: v1236(0x0) = CONST 
    0x1238: v1238(0x1) = CONST 
    0x123a: v123a(0xa0) = CONST 
    0x123c: v123c(0x2) = CONST 
    0x123e: v123e(0x10000000000000000000000000000000000000000) = EXP v123c(0x2), v123a(0xa0)
    0x123f: v123f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v123e(0x10000000000000000000000000000000000000000), v1238(0x1)
    0x1241: v1241 = AND v1235arg1, v123f(0xffffffffffffffffffffffffffffffffffffffff)
    0x1242: v1242 = ISZERO v1241
    0x1243: v1243 = ISZERO v1242
    0x1244: v1244(0x124c) = CONST 
    0x1247: JUMPI v1244(0x124c), v1243

    Begin block 0x1248
    prev=[0x1235], succ=[]
    =================================
    0x1248: v1248(0x0) = CONST 
    0x124b: REVERT v1248(0x0), v1248(0x0)

    Begin block 0x124c
    prev=[0x1235], succ=[]
    =================================
    0x124d: v124d(0x1) = CONST 
    0x124f: v124f(0xa0) = CONST 
    0x1251: v1251(0x2) = CONST 
    0x1253: v1253(0x10000000000000000000000000000000000000000) = EXP v1251(0x2), v124f(0xa0)
    0x1254: v1254(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1253(0x10000000000000000000000000000000000000000), v124d(0x1)
    0x1257: v1257 = AND v1235arg1, v1254(0xffffffffffffffffffffffffffffffffffffffff)
    0x1258: v1258(0x0) = CONST 
    0x125c: MSTORE v1258(0x0), v1257
    0x125d: v125d(0x5) = CONST 
    0x125f: v125f(0x20) = CONST 
    0x1261: MSTORE v125f(0x20), v125d(0x5)
    0x1262: v1262(0x40) = CONST 
    0x1265: v1265 = SHA3 v1258(0x0), v1262(0x40)
    0x1266: SSTORE v1265, v1235arg0
    0x1268: RETURNPRIVATE v1235arg2, v1236(0x0)

}

function 0x1269(v1269arg0) private {
    Begin block 0x1269
    prev=[], succ=[]
    =================================
    0x126a: v126a(0x20) = CONST 
    0x126c: v126c(0x40) = CONST 
    0x126e: v126e = MLOAD v126c(0x40)
    0x1271: v1271 = ADD v126e, v126a(0x20)
    0x1272: v1272(0x40) = CONST 
    0x1274: MSTORE v1272(0x40), v1271
    0x1275: v1275(0x0) = CONST 
    0x1278: MSTORE v126e, v1275(0x0)
    0x127a: RETURNPRIVATE v1269arg0, v126e

}

function 0x127b(v127barg0, v127barg1, v127barg2) private {
    Begin block 0x127b
    prev=[], succ=[0x1289, 0x47b8d]
    =================================
    0x127d: v127d = SLOAD v127barg1
    0x1280: SSTORE v127barg1, v127barg0
    0x1283: v1283 = ISZERO v127d
    0x1284: v1284 = GT v1283, v127barg0
    0x1285: v1285(0x47b8d) = CONST 
    0x1288: JUMPI v1285(0x47b8d), v1284

    Begin block 0x1289
    prev=[0x127b], succ=[0x47bb1]
    =================================
    0x1289: v1289(0x0) = CONST 
    0x128d: MSTORE v1289(0x0), v127barg1
    0x128e: v128e(0x20) = CONST 
    0x1291: v1291 = SHA3 v1289(0x0), v128e(0x20)
    0x1292: v1292(0x47bb1) = CONST 
    0x1297: v1297 = ADD v1291, v127d
    0x129a: v129a = ADD v127barg0, v1291
    0x129b: v129b(0x1322) = CONST 
    0x129e: v129e_0 = CALLPRIVATE v129b(0x1322), v129a, v1297, v1292(0x47bb1)

    Begin block 0x47bb1
    prev=[0x1289], succ=[]
    =================================
    0x47bb5: RETURNPRIVATE v127barg2

    Begin block 0x47b8d
    prev=[0x127b], succ=[]
    =================================
    0x47b91: RETURNPRIVATE v127barg2

}

function 0x12a4(v12a4arg0, v12a4arg1, v12a4arg2, v12a4arg3) private {
    Begin block 0x12a4
    prev=[], succ=[0x12d5, 0x12e5]
    =================================
    0x12a7: v12a7 = SLOAD v12a4arg2
    0x12a8: v12a8(0x1) = CONST 
    0x12ab: v12ab(0x1) = CONST 
    0x12ad: v12ad = AND v12ab(0x1), v12a7
    0x12ae: v12ae = ISZERO v12ad
    0x12af: v12af(0x100) = CONST 
    0x12b2: v12b2 = MUL v12af(0x100), v12ae
    0x12b3: v12b3 = SUB v12b2, v12a8(0x1)
    0x12b4: v12b4 = AND v12b3, v12a7
    0x12b5: v12b5(0x2) = CONST 
    0x12b8: v12b8 = DIV v12b4, v12b5(0x2)
    0x12ba: v12ba(0x0) = CONST 
    0x12bc: MSTORE v12ba(0x0), v12a4arg2
    0x12bd: v12bd(0x20) = CONST 
    0x12bf: v12bf(0x0) = CONST 
    0x12c1: v12c1 = SHA3 v12bf(0x0), v12bd(0x20)
    0x12c3: v12c3(0x1f) = CONST 
    0x12c5: v12c5 = ADD v12c3(0x1f), v12b8
    0x12c6: v12c6(0x20) = CONST 
    0x12c9: v12c9 = DIV v12c5, v12c6(0x20)
    0x12cb: v12cb = ADD v12c1, v12c9
    0x12ce: v12ce(0x1f) = CONST 
    0x12d0: v12d0 = LT v12ce(0x1f), v12a4arg0
    0x12d1: v12d1(0x12e5) = CONST 
    0x12d4: JUMPI v12d1(0x12e5), v12d0

    Begin block 0x12d5
    prev=[0x12a4], succ=[0x1312]
    =================================
    0x12d6: v12d6 = MLOAD v12a4arg1
    0x12d7: v12d7(0xff) = CONST 
    0x12d9: v12d9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v12d7(0xff)
    0x12da: v12da = AND v12d9(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v12d6
    0x12dd: v12dd = ADD v12a4arg0, v12a4arg0
    0x12de: v12de = OR v12dd, v12da
    0x12e0: SSTORE v12a4arg2, v12de
    0x12e1: v12e1(0x1312) = CONST 
    0x12e4: JUMP v12e1(0x1312)

    Begin block 0x1312
    prev=[0x12e5, 0x12f7, 0x12d5], succ=[0x47bd5]
    =================================
    0x1312_0x1: v1312_1 = PHI v12c1, v130c
    0x1314: v1314(0x47bd5) = CONST 
    0x131a: v131a(0x1322) = CONST 
    0x131d: v131d_0 = CALLPRIVATE v131a(0x1322), v1312_1, v12cb, v1314(0x47bd5)

    Begin block 0x47bd5
    prev=[0x1312], succ=[]
    =================================
    0x47bd8: RETURNPRIVATE v12a4arg3, v12a4arg2

    Begin block 0x12e5
    prev=[0x12a4], succ=[0x12f4, 0x1312]
    =================================
    0x12e8: v12e8 = ADD v12a4arg0, v12a4arg0
    0x12e9: v12e9(0x1) = CONST 
    0x12eb: v12eb = ADD v12e9(0x1), v12e8
    0x12ed: SSTORE v12a4arg2, v12eb
    0x12ef: v12ef = ISZERO v12a4arg0
    0x12f0: v12f0(0x1312) = CONST 
    0x12f3: JUMPI v12f0(0x1312), v12ef

    Begin block 0x12f4
    prev=[0x12e5], succ=[0x12f7]
    =================================
    0x12f6: v12f6 = ADD v12a4arg1, v12a4arg0
    0x80e4: v80e4(0x12f7) = CONST 
    0x8104: JUMP v80e4(0x12f7)

    Begin block 0x12f7
    prev=[0x12f4, 0x1300], succ=[0x1300, 0x1312]
    =================================
    0x12f7_0x2: v12f7_2 = PHI v1307, v12a4arg1
    0x12fa: v12fa = GT v12f6, v12f7_2
    0x12fb: v12fb = ISZERO v12fa
    0x12fc: v12fc(0x1312) = CONST 
    0x12ff: JUMPI v12fc(0x1312), v12fb

    Begin block 0x1300
    prev=[0x12f7], succ=[0x12f7]
    =================================
    0x1300_0x1: v1300_1 = PHI v12c1, v130c
    0x1300_0x2: v1300_2 = PHI v1307, v12a4arg1
    0x1301: v1301 = MLOAD v1300_2
    0x1303: SSTORE v1300_1, v1301
    0x1305: v1305(0x20) = CONST 
    0x1307: v1307 = ADD v1305(0x20), v1300_2
    0x130a: v130a(0x1) = CONST 
    0x130c: v130c = ADD v130a(0x1), v1300_1
    0x130e: v130e(0x12f7) = CONST 
    0x1311: JUMP v130e(0x12f7)

}

function fallback()() public {
    Begin block 0x132
    prev=[], succ=[]
    =================================
    0x133: v133(0x0) = CONST 
    0x136: REVERT v133(0x0), v133(0x0)

}

function 0x1322(v1322arg0, v1322arg1, v1322arg2) private {
    Begin block 0x1322
    prev=[], succ=[0x47bf8]
    =================================
    0x1323: v1323(0x47bf8) = CONST 
    0x8ae4: v8ae4(0x1328) = CONST 
    0x8b04: v8b04_0 = CALLPRIVATE v8ae4(0x1328), v1322arg0, v1322arg1, v1323(0x47bf8)

    Begin block 0x47bf8
    prev=[0x1322], succ=[]
    =================================
    0x47bfa: RETURNPRIVATE v1322arg2, v8b04_0

}

function 0x1328(v1328arg0, v1328arg1, v1328arg2) private {
    Begin block 0x1328
    prev=[0x1331], succ=[0x1331, 0x47c1a]
    =================================
    0x1328_0x0: v1328_0 = PHI v1337, v1328arg0
    0x132b: v132b = GT v1328arg1, v1328_0
    0x132c: v132c = ISZERO v132b
    0x132d: v132d(0x47c1a) = CONST 
    0x1330: JUMPI v132d(0x47c1a), v132c

    Begin block 0x1331
    prev=[0x1328], succ=[0x1328]
    =================================
    0x1331: v1331(0x0) = CONST 
    0x1331_0x0: v1331_0 = PHI v1337, v1328arg0
    0x1334: SSTORE v1331_0, v1331(0x0)
    0x1335: v1335(0x1) = CONST 
    0x1337: v1337 = ADD v1335(0x1), v1331_0
    0x1338: v1338(0x1328) = CONST 
    0x133b: JUMP v1338(0x1328)

    Begin block 0x1328
    prev=[0x1331], succ=[0x1331, 0x47c1a]
    =================================
    0x1328_0x0: v1328_0 = PHI v1337, v1328arg0
    0x132b: v132b = GT v1328arg1, v1328_0
    0x132c: v132c = ISZERO v132b
    0x132d: v132d(0x47c1a) = CONST 
    0x1330: JUMPI v132d(0x47c1a), v132c

    Begin block 0x47c1a
    prev=[0x1328], succ=[]
    =================================
    0x47c1d: RETURNPRIVATE v1328arg2, v1328arg1

}

function name()() public {
    Begin block 0x137
    prev=[], succ=[0x13e, 0x142]
    =================================
    0x138: v138 = CALLVALUE 
    0x139: v139 = ISZERO v138
    0x13a: v13a(0x142) = CONST 
    0x13d: JUMPI v13a(0x142), v139

    Begin block 0x13e
    prev=[0x137], succ=[]
    =================================
    0x13e: v13e(0x0) = CONST 
    0x141: REVERT v13e(0x0), v13e(0x0)

    Begin block 0x142
    prev=[0x137], succ=[0x11628]
    =================================
    0x143: v143(0x11628) = CONST 
    0x146: v146(0x505) = CONST 
    0x149: v149_0 = CALLPRIVATE v146(0x505), v143(0x11628)

    Begin block 0x11628
    prev=[0x142], succ=[0x16e0x137]
    =================================
    0x11629: v11629(0x40) = CONST 
    0x1162b: v1162b = MLOAD v11629(0x40)
    0x1162c: v1162c(0x20) = CONST 
    0x11630: MSTORE v1162b, v1162c(0x20)
    0x11634: v11634 = ADD v1162b, v1162c(0x20)
    0x11638: v11638 = MLOAD v149_0
    0x1163a: MSTORE v11634, v11638
    0x1163b: v1163b(0x20) = CONST 
    0x1163d: v1163d = ADD v1163b(0x20), v11634
    0x11641: v11641 = MLOAD v149_0
    0x11643: v11643(0x20) = CONST 
    0x11645: v11645 = ADD v11643(0x20), v149_0
    0x1164a: v1164a(0x0) = CONST 
    0x13bc2: v13bc2(0x16e) = CONST 
    0x13be2: JUMP v13bc2(0x16e)

    Begin block 0x16e0x137
    prev=[0x11628, 0x1770x137], succ=[0x1770x137, 0x1860x137]
    =================================
    0x16e0x137_0x0: v16e137_0 = PHI v1164a(0x0), v137181
    0x1710x137: v137171 = LT v16e137_0, v11641
    0x1720x137: v137172 = ISZERO v137171
    0x1730x137: v137173(0x186) = CONST 
    0x1760x137: JUMPI v137173(0x186), v137172

    Begin block 0x1770x137
    prev=[0x16e0x137], succ=[0x16e0x137]
    =================================
    0x1770x137_0x0: v177137_0 = PHI v1164a(0x0), v137181
    0x1790x137: v137179 = ADD v11645, v177137_0
    0x17a0x137: v13717a = MLOAD v137179
    0x17d0x137: v13717d = ADD v177137_0, v1163d
    0x17e0x137: MSTORE v13717d, v13717a
    0x17f0x137: v13717f(0x20) = CONST 
    0x1810x137: v137181 = ADD v13717f(0x20), v177137_0
    0x1820x137: v137182(0x16e) = CONST 
    0x1850x137: JUMP v137182(0x16e)

    Begin block 0x1860x137
    prev=[0x16e0x137], succ=[0x19a0x137, 0x1b30x137]
    =================================
    0x18f0x137: v13718f = ADD v11641, v1163d
    0x1910x137: v137191(0x1f) = CONST 
    0x1930x137: v137193 = AND v137191(0x1f), v11641
    0x1950x137: v137195 = ISZERO v137193
    0x1960x137: v137196(0x1b3) = CONST 
    0x1990x137: JUMPI v137196(0x1b3), v137195

    Begin block 0x19a0x137
    prev=[0x1860x137], succ=[0x1b30x137]
    =================================
    0x19c0x137: v13719c = SUB v13718f, v137193
    0x19e0x137: v13719e = MLOAD v13719c
    0x19f0x137: v13719f(0x1) = CONST 
    0x1a20x137: v1371a2(0x20) = CONST 
    0x1a40x137: v1371a4 = SUB v1371a2(0x20), v137193
    0x1a50x137: v1371a5(0x100) = CONST 
    0x1a80x137: v1371a8 = EXP v1371a5(0x100), v1371a4
    0x1a90x137: v1371a9 = SUB v1371a8, v13719f(0x1)
    0x1aa0x137: v1371aa = NOT v1371a9
    0x1ab0x137: v1371ab = AND v1371aa, v13719e
    0x1ad0x137: MSTORE v13719c, v1371ab
    0x1ae0x137: v1371ae(0x20) = CONST 
    0x1b00x137: v1371b0 = ADD v1371ae(0x20), v13719c
    0x30e40x137: v13730e4(0x1b3) = CONST 
    0x31040x137: JUMP v13730e4(0x1b3)

    Begin block 0x1b30x137
    prev=[0x1860x137, 0x19a0x137], succ=[]
    =================================
    0x1b30x137_0x1: v1b3137_1 = PHI v1371b0, v13718f
    0x1b90x137: v1371b9(0x40) = CONST 
    0x1bb0x137: v1371bb = MLOAD v1371b9(0x40)
    0x1be0x137: v1371be = SUB v1b3137_1, v1371bb
    0x1c00x137: RETURN v1371bb, v1371be

}

function approve(address,uint256)() public {
    Begin block 0x1c1
    prev=[], succ=[0x1c8, 0x1cc]
    =================================
    0x1c2: v1c2 = CALLVALUE 
    0x1c3: v1c3 = ISZERO v1c2
    0x1c4: v1c4(0x1cc) = CONST 
    0x1c7: JUMPI v1c4(0x1cc), v1c3

    Begin block 0x1c8
    prev=[0x1c1], succ=[]
    =================================
    0x1c8: v1c8(0x0) = CONST 
    0x1cb: REVERT v1c8(0x0), v1c8(0x0)

    Begin block 0x1cc
    prev=[0x1c1], succ=[0x5ae]
    =================================
    0x1cd: v1cd(0x13c02) = CONST 
    0x1d0: v1d0(0x1) = CONST 
    0x1d2: v1d2(0xa0) = CONST 
    0x1d4: v1d4(0x2) = CONST 
    0x1d6: v1d6(0x10000000000000000000000000000000000000000) = EXP v1d4(0x2), v1d2(0xa0)
    0x1d7: v1d7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d6(0x10000000000000000000000000000000000000000), v1d0(0x1)
    0x1d8: v1d8(0x4) = CONST 
    0x1da: v1da = CALLDATALOAD v1d8(0x4)
    0x1db: v1db = AND v1da, v1d7(0xffffffffffffffffffffffffffffffffffffffff)
    0x1dc: v1dc(0x24) = CONST 
    0x1de: v1de = CALLDATALOAD v1dc(0x24)
    0x1df: v1df(0x5ae) = CONST 
    0x1e2: JUMP v1df(0x5ae)

    Begin block 0x5ae
    prev=[0x1cc], succ=[0x5b9, 0x5bd]
    =================================
    0x5af: v5af(0x0) = CONST 
    0x5b3: v5b3 = LT v1de, v5af(0x0)
    0x5b4: v5b4 = ISZERO v5b3
    0x5b5: v5b5(0x5bd) = CONST 
    0x5b8: JUMPI v5b5(0x5bd), v5b4

    Begin block 0x5b9
    prev=[0x5ae], succ=[]
    =================================
    0x5b9: v5b9(0x0) = CONST 
    0x5bc: REVERT v5b9(0x0), v5b9(0x0)

    Begin block 0x5bd
    prev=[0x5ae], succ=[0x5ce, 0x5d2]
    =================================
    0x5be: v5be = CALLER 
    0x5bf: v5bf(0x1) = CONST 
    0x5c1: v5c1(0xa0) = CONST 
    0x5c3: v5c3(0x2) = CONST 
    0x5c5: v5c5(0x10000000000000000000000000000000000000000) = EXP v5c3(0x2), v5c1(0xa0)
    0x5c6: v5c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5c5(0x10000000000000000000000000000000000000000), v5bf(0x1)
    0x5c7: v5c7 = AND v5c6(0xffffffffffffffffffffffffffffffffffffffff), v5be
    0x5c8: v5c8 = ISZERO v5c7
    0x5c9: v5c9 = ISZERO v5c8
    0x5ca: v5ca(0x5d2) = CONST 
    0x5cd: JUMPI v5ca(0x5d2), v5c9

    Begin block 0x5ce
    prev=[0x5bd], succ=[]
    =================================
    0x5ce: v5ce(0x0) = CONST 
    0x5d1: REVERT v5ce(0x0), v5ce(0x0)

    Begin block 0x5d2
    prev=[0x5bd], succ=[0x5e3, 0x5e7]
    =================================
    0x5d3: v5d3(0x1) = CONST 
    0x5d5: v5d5(0xa0) = CONST 
    0x5d7: v5d7(0x2) = CONST 
    0x5d9: v5d9(0x10000000000000000000000000000000000000000) = EXP v5d7(0x2), v5d5(0xa0)
    0x5da: v5da(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d9(0x10000000000000000000000000000000000000000), v5d3(0x1)
    0x5dc: v5dc = AND v1db, v5da(0xffffffffffffffffffffffffffffffffffffffff)
    0x5dd: v5dd = ISZERO v5dc
    0x5de: v5de = ISZERO v5dd
    0x5df: v5df(0x5e7) = CONST 
    0x5e2: JUMPI v5df(0x5e7), v5de

    Begin block 0x5e3
    prev=[0x5d2], succ=[]
    =================================
    0x5e3: v5e3(0x0) = CONST 
    0x5e6: REVERT v5e3(0x0), v5e3(0x0)

    Begin block 0x5e7
    prev=[0x5d2], succ=[0x5f2]
    =================================
    0x5e8: v5e8(0x5f2) = CONST 
    0x5eb: v5eb = CALLER 
    0x5ee: v5ee(0x1073) = CONST 
    0x5f1: v5f1_0 = CALLPRIVATE v5ee(0x1073), v1de, v1db, v5eb, v5e8(0x5f2)

    Begin block 0x5f2
    prev=[0x5e7], succ=[0x13c02]
    =================================
    0x5f5: v5f5(0x1) = CONST 
    0x5f7: v5f7(0xa0) = CONST 
    0x5f9: v5f9(0x2) = CONST 
    0x5fb: v5fb(0x10000000000000000000000000000000000000000) = EXP v5f9(0x2), v5f7(0xa0)
    0x5fc: v5fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5fb(0x10000000000000000000000000000000000000000), v5f5(0x1)
    0x5fd: v5fd = AND v5fc(0xffffffffffffffffffffffffffffffffffffffff), v1db
    0x5fe: v5fe = CALLER 
    0x5ff: v5ff(0x1) = CONST 
    0x601: v601(0xa0) = CONST 
    0x603: v603(0x2) = CONST 
    0x605: v605(0x10000000000000000000000000000000000000000) = EXP v603(0x2), v601(0xa0)
    0x606: v606(0xffffffffffffffffffffffffffffffffffffffff) = SUB v605(0x10000000000000000000000000000000000000000), v5ff(0x1)
    0x607: v607 = AND v606(0xffffffffffffffffffffffffffffffffffffffff), v5fe
    0x608: v608(0x6e11fb1b7f119e3f2fa29896ef5fdf8b8a2d0d4df6fe90ba8668e7d8b2ffa25e) = CONST 
    0x62a: v62a(0x40) = CONST 
    0x62c: v62c = MLOAD v62a(0x40)
    0x62f: MSTORE v62c, v1de
    0x630: v630(0x20) = CONST 
    0x632: v632 = ADD v630(0x20), v62c
    0x633: v633(0x40) = CONST 
    0x635: v635 = MLOAD v633(0x40)
    0x638: v638 = SUB v632, v635
    0x63a: LOG3 v635, v638, v608(0x6e11fb1b7f119e3f2fa29896ef5fdf8b8a2d0d4df6fe90ba8668e7d8b2ffa25e), v607, v5fd
    0x63c: v63c(0x1) = CONST 
    0x642: JUMP v1cd(0x13c02)

    Begin block 0x13c02
    prev=[0x5f2], succ=[]
    =================================
    0x13c03: v13c03(0x40) = CONST 
    0x13c05: v13c05 = MLOAD v13c03(0x40)
    0x13c07: v13c07 = ISZERO v63c(0x1)
    0x13c08: v13c08 = ISZERO v13c07
    0x13c0a: MSTORE v13c05, v13c08
    0x13c0b: v13c0b(0x20) = CONST 
    0x13c0d: v13c0d = ADD v13c0b(0x20), v13c05
    0x13c0e: v13c0e(0x40) = CONST 
    0x13c10: v13c10 = MLOAD v13c0e(0x40)
    0x13c13: v13c13 = SUB v13c0d, v13c10
    0x13c15: RETURN v13c10, v13c13

}

function setRemainingSupply(uint256)() public {
    Begin block 0x1f7
    prev=[], succ=[0x1fe, 0x202]
    =================================
    0x1f8: v1f8 = CALLVALUE 
    0x1f9: v1f9 = ISZERO v1f8
    0x1fa: v1fa(0x202) = CONST 
    0x1fd: JUMPI v1fa(0x202), v1f9

    Begin block 0x1fe
    prev=[0x1f7], succ=[]
    =================================
    0x1fe: v1fe(0x0) = CONST 
    0x201: REVERT v1fe(0x0), v1fe(0x0)

    Begin block 0x202
    prev=[0x1f7], succ=[0x13c35]
    =================================
    0x203: v203(0x13c35) = CONST 
    0x206: v206(0x4) = CONST 
    0x208: v208 = CALLDATALOAD v206(0x4)
    0x209: v209(0x643) = CONST 
    0x20c: v20c_0 = CALLPRIVATE v209(0x643), v208, v203(0x13c35)

    Begin block 0x13c35
    prev=[0x202], succ=[]
    =================================
    0x13c36: v13c36(0x40) = CONST 
    0x13c38: v13c38 = MLOAD v13c36(0x40)
    0x13c3a: v13c3a = ISZERO v20c_0
    0x13c3b: v13c3b = ISZERO v13c3a
    0x13c3d: MSTORE v13c38, v13c3b
    0x13c3e: v13c3e(0x20) = CONST 
    0x13c40: v13c40 = ADD v13c3e(0x20), v13c38
    0x13c41: v13c41(0x40) = CONST 
    0x13c43: v13c43 = MLOAD v13c41(0x40)
    0x13c46: v13c46 = SUB v13c40, v13c43
    0x13c48: RETURN v13c43, v13c46

}

function mint(address,uint256,uint256)() public {
    Begin block 0x20d
    prev=[], succ=[0x214, 0x218]
    =================================
    0x20e: v20e = CALLVALUE 
    0x20f: v20f = ISZERO v20e
    0x210: v210(0x218) = CONST 
    0x213: JUMPI v210(0x218), v20f

    Begin block 0x214
    prev=[0x20d], succ=[]
    =================================
    0x214: v214(0x0) = CONST 
    0x217: REVERT v214(0x0), v214(0x0)

    Begin block 0x218
    prev=[0x20d], succ=[0x13c68]
    =================================
    0x219: v219(0x13c68) = CONST 
    0x21c: v21c(0x1) = CONST 
    0x21e: v21e(0xa0) = CONST 
    0x220: v220(0x2) = CONST 
    0x222: v222(0x10000000000000000000000000000000000000000) = EXP v220(0x2), v21e(0xa0)
    0x223: v223(0xffffffffffffffffffffffffffffffffffffffff) = SUB v222(0x10000000000000000000000000000000000000000), v21c(0x1)
    0x224: v224(0x4) = CONST 
    0x226: v226 = CALLDATALOAD v224(0x4)
    0x227: v227 = AND v226, v223(0xffffffffffffffffffffffffffffffffffffffff)
    0x228: v228(0x24) = CONST 
    0x22a: v22a = CALLDATALOAD v228(0x24)
    0x22b: v22b(0x44) = CONST 
    0x22d: v22d = CALLDATALOAD v22b(0x44)
    0x22e: v22e(0x69e) = CONST 
    0x231: CALLPRIVATE v22e(0x69e), v22d, v22a, v227, v219(0x13c68)

    Begin block 0x13c68
    prev=[0x218], succ=[]
    =================================
    0x13c69: STOP 

}

function removeOwner(address)() public {
    Begin block 0x234
    prev=[], succ=[0x23b, 0x23f]
    =================================
    0x235: v235 = CALLVALUE 
    0x236: v236 = ISZERO v235
    0x237: v237(0x23f) = CONST 
    0x23a: JUMPI v237(0x23f), v236

    Begin block 0x23b
    prev=[0x234], succ=[]
    =================================
    0x23b: v23b(0x0) = CONST 
    0x23e: REVERT v23b(0x0), v23b(0x0)

    Begin block 0x23f
    prev=[0x234], succ=[0x13c89]
    =================================
    0x240: v240(0x13c89) = CONST 
    0x243: v243(0x1) = CONST 
    0x245: v245(0xa0) = CONST 
    0x247: v247(0x2) = CONST 
    0x249: v249(0x10000000000000000000000000000000000000000) = EXP v247(0x2), v245(0xa0)
    0x24a: v24a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v249(0x10000000000000000000000000000000000000000), v243(0x1)
    0x24b: v24b(0x4) = CONST 
    0x24d: v24d = CALLDATALOAD v24b(0x4)
    0x24e: v24e = AND v24d, v24a(0xffffffffffffffffffffffffffffffffffffffff)
    0x24f: v24f(0x73b) = CONST 
    0x252: CALLPRIVATE v24f(0x73b), v24e, v240(0x13c89)

    Begin block 0x13c89
    prev=[0x23f], succ=[]
    =================================
    0x13c8a: STOP 

}

function totalSupply()() public {
    Begin block 0x253
    prev=[], succ=[0x25a, 0x25e]
    =================================
    0x254: v254 = CALLVALUE 
    0x255: v255 = ISZERO v254
    0x256: v256(0x25e) = CONST 
    0x259: JUMPI v256(0x25e), v255

    Begin block 0x25a
    prev=[0x253], succ=[]
    =================================
    0x25a: v25a(0x0) = CONST 
    0x25d: REVERT v25a(0x0), v25a(0x0)

    Begin block 0x25e
    prev=[0x253], succ=[0x13caa]
    =================================
    0x25f: v25f(0x13caa) = CONST 
    0x262: v262(0x842) = CONST 
    0x265: v265_0 = CALLPRIVATE v262(0x842), v25f(0x13caa)

    Begin block 0x13caa
    prev=[0x25e], succ=[]
    =================================
    0x13cab: v13cab(0x40) = CONST 
    0x13cad: v13cad = MLOAD v13cab(0x40)
    0x13cb0: MSTORE v13cad, v265_0
    0x13cb1: v13cb1(0x20) = CONST 
    0x13cb3: v13cb3 = ADD v13cb1(0x20), v13cad
    0x13cb4: v13cb4(0x40) = CONST 
    0x13cb6: v13cb6 = MLOAD v13cb4(0x40)
    0x13cb9: v13cb9 = SUB v13cb3, v13cb6
    0x13cbb: RETURN v13cb6, v13cb9

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x278
    prev=[], succ=[0x27f, 0x283]
    =================================
    0x279: v279 = CALLVALUE 
    0x27a: v27a = ISZERO v279
    0x27b: v27b(0x283) = CONST 
    0x27e: JUMPI v27b(0x283), v27a

    Begin block 0x27f
    prev=[0x278], succ=[]
    =================================
    0x27f: v27f(0x0) = CONST 
    0x282: REVERT v27f(0x0), v27f(0x0)

    Begin block 0x283
    prev=[0x278], succ=[0x848]
    =================================
    0x284: v284(0x13cdb) = CONST 
    0x287: v287(0x1) = CONST 
    0x289: v289(0xa0) = CONST 
    0x28b: v28b(0x2) = CONST 
    0x28d: v28d(0x10000000000000000000000000000000000000000) = EXP v28b(0x2), v289(0xa0)
    0x28e: v28e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v28d(0x10000000000000000000000000000000000000000), v287(0x1)
    0x28f: v28f(0x4) = CONST 
    0x291: v291 = CALLDATALOAD v28f(0x4)
    0x293: v293 = AND v28e(0xffffffffffffffffffffffffffffffffffffffff), v291
    0x295: v295(0x24) = CONST 
    0x297: v297 = CALLDATALOAD v295(0x24)
    0x298: v298 = AND v297, v28e(0xffffffffffffffffffffffffffffffffffffffff)
    0x299: v299(0x44) = CONST 
    0x29b: v29b = CALLDATALOAD v299(0x44)
    0x29c: v29c(0x848) = CONST 
    0x29f: JUMP v29c(0x848)

    Begin block 0x848
    prev=[0x283], succ=[0x86b, 0x86f]
    =================================
    0x849: v849(0x1) = CONST 
    0x84b: v84b(0xa0) = CONST 
    0x84d: v84d(0x2) = CONST 
    0x84f: v84f(0x10000000000000000000000000000000000000000) = EXP v84d(0x2), v84b(0xa0)
    0x850: v850(0xffffffffffffffffffffffffffffffffffffffff) = SUB v84f(0x10000000000000000000000000000000000000000), v849(0x1)
    0x851: v851 = CALLER 
    0x852: v852 = AND v851, v850(0xffffffffffffffffffffffffffffffffffffffff)
    0x853: v853(0x0) = CONST 
    0x857: MSTORE v853(0x0), v852
    0x858: v858(0x9) = CONST 
    0x85a: v85a(0x20) = CONST 
    0x85c: MSTORE v85a(0x20), v858(0x9)
    0x85d: v85d(0x40) = CONST 
    0x860: v860 = SHA3 v853(0x0), v85d(0x40)
    0x861: v861 = SLOAD v860
    0x864: v864 = TIMESTAMP 
    0x865: v865 = LT v864, v861
    0x866: v866 = ISZERO v865
    0x867: v867(0x86f) = CONST 
    0x86a: JUMPI v867(0x86f), v866

    Begin block 0x86b
    prev=[0x848], succ=[]
    =================================
    0x86b: v86b(0x0) = CONST 
    0x86e: REVERT v86b(0x0), v86b(0x0)

    Begin block 0x86f
    prev=[0x848], succ=[0x878, 0x87c]
    =================================
    0x870: v870(0x0) = CONST 
    0x873: v873 = GT v29b, v870(0x0)
    0x874: v874(0x87c) = CONST 
    0x877: JUMPI v874(0x87c), v873

    Begin block 0x878
    prev=[0x86f], succ=[]
    =================================
    0x878: v878(0x0) = CONST 
    0x87b: REVERT v878(0x0), v878(0x0)

    Begin block 0x87c
    prev=[0x86f], succ=[0x88d, 0x891]
    =================================
    0x87d: v87d = CALLER 
    0x87e: v87e(0x1) = CONST 
    0x880: v880(0xa0) = CONST 
    0x882: v882(0x2) = CONST 
    0x884: v884(0x10000000000000000000000000000000000000000) = EXP v882(0x2), v880(0xa0)
    0x885: v885(0xffffffffffffffffffffffffffffffffffffffff) = SUB v884(0x10000000000000000000000000000000000000000), v87e(0x1)
    0x886: v886 = AND v885(0xffffffffffffffffffffffffffffffffffffffff), v87d
    0x887: v887 = ISZERO v886
    0x888: v888 = ISZERO v887
    0x889: v889(0x891) = CONST 
    0x88c: JUMPI v889(0x891), v888

    Begin block 0x88d
    prev=[0x87c], succ=[]
    =================================
    0x88d: v88d(0x0) = CONST 
    0x890: REVERT v88d(0x0), v88d(0x0)

    Begin block 0x891
    prev=[0x87c], succ=[0x8a2, 0x8a6]
    =================================
    0x892: v892(0x1) = CONST 
    0x894: v894(0xa0) = CONST 
    0x896: v896(0x2) = CONST 
    0x898: v898(0x10000000000000000000000000000000000000000) = EXP v896(0x2), v894(0xa0)
    0x899: v899(0xffffffffffffffffffffffffffffffffffffffff) = SUB v898(0x10000000000000000000000000000000000000000), v892(0x1)
    0x89b: v89b = AND v293, v899(0xffffffffffffffffffffffffffffffffffffffff)
    0x89c: v89c = ISZERO v89b
    0x89d: v89d = ISZERO v89c
    0x89e: v89e(0x8a6) = CONST 
    0x8a1: JUMPI v89e(0x8a6), v89d

    Begin block 0x8a2
    prev=[0x891], succ=[]
    =================================
    0x8a2: v8a2(0x0) = CONST 
    0x8a5: REVERT v8a2(0x0), v8a2(0x0)

    Begin block 0x8a6
    prev=[0x891], succ=[0x8b7, 0x8bb]
    =================================
    0x8a7: v8a7(0x1) = CONST 
    0x8a9: v8a9(0xa0) = CONST 
    0x8ab: v8ab(0x2) = CONST 
    0x8ad: v8ad(0x10000000000000000000000000000000000000000) = EXP v8ab(0x2), v8a9(0xa0)
    0x8ae: v8ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8ad(0x10000000000000000000000000000000000000000), v8a7(0x1)
    0x8b0: v8b0 = AND v298, v8ae(0xffffffffffffffffffffffffffffffffffffffff)
    0x8b1: v8b1 = ISZERO v8b0
    0x8b2: v8b2 = ISZERO v8b1
    0x8b3: v8b3(0x8bb) = CONST 
    0x8b6: JUMPI v8b3(0x8bb), v8b2

    Begin block 0x8b7
    prev=[0x8a6], succ=[]
    =================================
    0x8b7: v8b7(0x0) = CONST 
    0x8ba: REVERT v8b7(0x0), v8b7(0x0)

    Begin block 0x8bb
    prev=[0x8a6], succ=[0x8c4]
    =================================
    0x8bc: v8bc(0x8c4) = CONST 
    0x8c0: v8c0(0x10ea) = CONST 
    0x8c3: v8c3_0 = CALLPRIVATE v8c0(0x10ea), v293, v8bc(0x8c4)

    Begin block 0x8c4
    prev=[0x8bb], succ=[0x8ca, 0x8ce]
    =================================
    0x8c5: v8c5 = ISZERO v8c3_0
    0x8c6: v8c6(0x8ce) = CONST 
    0x8c9: JUMPI v8c6(0x8ce), v8c5

    Begin block 0x8ca
    prev=[0x8c4], succ=[]
    =================================
    0x8ca: v8ca(0x0) = CONST 
    0x8cd: REVERT v8ca(0x0), v8ca(0x0)

    Begin block 0x8ce
    prev=[0x8c4], succ=[0x8d9]
    =================================
    0x8d0: v8d0(0x8d9) = CONST 
    0x8d4: v8d4 = CALLER 
    0x8d5: v8d5(0xe7b) = CONST 
    0x8d8: v8d8_0 = CALLPRIVATE v8d5(0xe7b), v8d4, v293, v8d0(0x8d9)

    Begin block 0x8d9
    prev=[0x8ce], succ=[0x8e0, 0x8e4]
    =================================
    0x8da: v8da = LT v8d8_0, v29b
    0x8db: v8db = ISZERO v8da
    0x8dc: v8dc(0x8e4) = CONST 
    0x8df: JUMPI v8dc(0x8e4), v8db

    Begin block 0x8e0
    prev=[0x8d9], succ=[]
    =================================
    0x8e0: v8e0(0x0) = CONST 
    0x8e3: REVERT v8e0(0x0), v8e0(0x0)

    Begin block 0x8e4
    prev=[0x8d9], succ=[0x8ee]
    =================================
    0x8e6: v8e6(0x8ee) = CONST 
    0x8ea: v8ea(0xb1b) = CONST 
    0x8ed: v8ed_0 = CALLPRIVATE v8ea(0xb1b), v293, v8e6(0x8ee)

    Begin block 0x8ee
    prev=[0x8e4], succ=[0x8f5, 0x8f9]
    =================================
    0x8ef: v8ef = LT v8ed_0, v29b
    0x8f0: v8f0 = ISZERO v8ef
    0x8f1: v8f1(0x8f9) = CONST 
    0x8f4: JUMPI v8f1(0x8f9), v8f0

    Begin block 0x8f5
    prev=[0x8ee], succ=[]
    =================================
    0x8f5: v8f5(0x0) = CONST 
    0x8f8: REVERT v8f5(0x0), v8f5(0x0)

    Begin block 0x8f9
    prev=[0x8ee], succ=[0x902]
    =================================
    0x8fa: v8fa(0x902) = CONST 
    0x8fe: v8fe(0xb1b) = CONST 
    0x901: v901_0 = CALLPRIVATE v8fe(0xb1b), v298, v8fa(0x902)

    Begin block 0x902
    prev=[0x8f9], succ=[0x2695a]
    =================================
    0x903: v903(0x91b) = CONST 
    0x907: v907(0x2695a) = CONST 
    0x90b: v90b(0xb1b) = CONST 
    0x90e: v90e_0 = CALLPRIVATE v90b(0xb1b), v298, v907(0x2695a)

    Begin block 0x2695a
    prev=[0x902], succ=[0x91b]
    =================================
    0x2695c: v2695c(0xffffffff) = CONST 
    0x26961: v26961(0x1119) = CONST 
    0x26964: v26964(0x1119) = AND v26961(0x1119), v2695c(0xffffffff)
    0x26965: v26965_0 = CALLPRIVATE v26964(0x1119), v29b, v90e_0, v903(0x91b)

    Begin block 0x91b
    prev=[0x2695a], succ=[0x922, 0x926]
    =================================
    0x91c: v91c = LT v26965_0, v901_0
    0x91d: v91d = ISZERO v91c
    0x91e: v91e(0x926) = CONST 
    0x921: JUMPI v91e(0x926), v91d

    Begin block 0x922
    prev=[0x91b], succ=[]
    =================================
    0x922: v922(0x0) = CONST 
    0x925: REVERT v922(0x0), v922(0x0)

    Begin block 0x926
    prev=[0x91b], succ=[0x931]
    =================================
    0x927: v927(0x931) = CONST 
    0x92d: v92d(0x112c) = CONST 
    0x930: v930_0 = CALLPRIVATE v92d(0x112c), v29b, v298, v293, v927(0x931)

    Begin block 0x931
    prev=[0x926], succ=[0x26985]
    =================================
    0x933: v933(0x94c) = CONST 
    0x937: v937(0x26985) = CONST 
    0x93b: v93b = CALLER 
    0x93c: v93c(0xe7b) = CONST 
    0x93f: v93f_0 = CALLPRIVATE v93c(0xe7b), v93b, v293, v937(0x26985)

    Begin block 0x26985
    prev=[0x931], succ=[0x94c]
    =================================
    0x26987: v26987(0xffffffff) = CONST 
    0x2698c: v2698c(0x11e9) = CONST 
    0x2698f: v2698f(0x11e9) = AND v2698c(0x11e9), v26987(0xffffffff)
    0x26990: v26990_0 = CALLPRIVATE v2698f(0x11e9), v29b, v93f_0, v933(0x94c)

    Begin block 0x94c
    prev=[0x26985], succ=[0x959]
    =================================
    0x94f: v94f(0x959) = CONST 
    0x953: v953 = CALLER 
    0x955: v955(0x1073) = CONST 
    0x958: v958_0 = CALLPRIVATE v955(0x1073), v26990_0, v953, v293, v94f(0x959)

    Begin block 0x959
    prev=[0x94c], succ=[0x13cdb]
    =================================
    0x95b: v95b(0x1) = CONST 
    0x964: JUMP v284(0x13cdb)

    Begin block 0x13cdb
    prev=[0x959], succ=[]
    =================================
    0x13cdc: v13cdc(0x40) = CONST 
    0x13cde: v13cde = MLOAD v13cdc(0x40)
    0x13ce0: v13ce0 = ISZERO v95b(0x1)
    0x13ce1: v13ce1 = ISZERO v13ce0
    0x13ce3: MSTORE v13cde, v13ce1
    0x13ce4: v13ce4(0x20) = CONST 
    0x13ce6: v13ce6 = ADD v13ce4(0x20), v13cde
    0x13ce7: v13ce7(0x40) = CONST 
    0x13ce9: v13ce9 = MLOAD v13ce7(0x40)
    0x13cec: v13cec = SUB v13ce6, v13ce9
    0x13cee: RETURN v13ce9, v13cec

}

function mintOpen()() public {
    Begin block 0x2a0
    prev=[], succ=[0x2a7, 0x2ab]
    =================================
    0x2a1: v2a1 = CALLVALUE 
    0x2a2: v2a2 = ISZERO v2a1
    0x2a3: v2a3(0x2ab) = CONST 
    0x2a6: JUMPI v2a3(0x2ab), v2a2

    Begin block 0x2a7
    prev=[0x2a0], succ=[]
    =================================
    0x2a7: v2a7(0x0) = CONST 
    0x2aa: REVERT v2a7(0x0), v2a7(0x0)

    Begin block 0x2ab
    prev=[0x2a0], succ=[0x965]
    =================================
    0x2ac: v2ac(0x13d0e) = CONST 
    0x2af: v2af(0x965) = CONST 
    0x2b2: JUMP v2af(0x965)

    Begin block 0x965
    prev=[0x2ab], succ=[0x986, 0x98a]
    =================================
    0x966: v966(0x1) = CONST 
    0x968: v968(0xa0) = CONST 
    0x96a: v96a(0x2) = CONST 
    0x96c: v96c(0x10000000000000000000000000000000000000000) = EXP v96a(0x2), v968(0xa0)
    0x96d: v96d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v96c(0x10000000000000000000000000000000000000000), v966(0x1)
    0x96e: v96e = CALLER 
    0x96f: v96f = AND v96e, v96d(0xffffffffffffffffffffffffffffffffffffffff)
    0x970: v970(0x0) = CONST 
    0x974: MSTORE v970(0x0), v96f
    0x975: v975(0x7) = CONST 
    0x977: v977(0x20) = CONST 
    0x979: MSTORE v977(0x20), v975(0x7)
    0x97a: v97a(0x40) = CONST 
    0x97d: v97d = SHA3 v970(0x0), v97a(0x40)
    0x97e: v97e = SLOAD v97d
    0x97f: v97f(0x63) = CONST 
    0x981: v981 = EQ v97f(0x63), v97e
    0x982: v982(0x98a) = CONST 
    0x985: JUMPI v982(0x98a), v981

    Begin block 0x986
    prev=[0x965], succ=[]
    =================================
    0x986: v986(0x0) = CONST 
    0x989: REVERT v986(0x0), v986(0x0)

    Begin block 0x98a
    prev=[0x965], succ=[0x9ab, 0x9af]
    =================================
    0x98b: v98b(0x1) = CONST 
    0x98d: v98d(0xa0) = CONST 
    0x98f: v98f(0x2) = CONST 
    0x991: v991(0x10000000000000000000000000000000000000000) = EXP v98f(0x2), v98d(0xa0)
    0x992: v992(0xffffffffffffffffffffffffffffffffffffffff) = SUB v991(0x10000000000000000000000000000000000000000), v98b(0x1)
    0x993: v993 = CALLER 
    0x994: v994 = AND v993, v992(0xffffffffffffffffffffffffffffffffffffffff)
    0x995: v995(0x0) = CONST 
    0x999: MSTORE v995(0x0), v994
    0x99a: v99a(0x9) = CONST 
    0x99c: v99c(0x20) = CONST 
    0x99e: MSTORE v99c(0x20), v99a(0x9)
    0x99f: v99f(0x40) = CONST 
    0x9a2: v9a2 = SHA3 v995(0x0), v99f(0x40)
    0x9a3: v9a3 = SLOAD v9a2
    0x9a4: v9a4 = TIMESTAMP 
    0x9a5: v9a5 = LT v9a4, v9a3
    0x9a6: v9a6 = ISZERO v9a5
    0x9a7: v9a7(0x9af) = CONST 
    0x9aa: JUMPI v9a7(0x9af), v9a6

    Begin block 0x9ab
    prev=[0x98a], succ=[]
    =================================
    0x9ab: v9ab(0x0) = CONST 
    0x9ae: REVERT v9ab(0x0), v9ab(0x0)

    Begin block 0x9af
    prev=[0x98a], succ=[0x9bb, 0x9bf]
    =================================
    0x9b0: v9b0(0xa) = CONST 
    0x9b2: v9b2 = SLOAD v9b0(0xa)
    0x9b3: v9b3(0xff) = CONST 
    0x9b5: v9b5 = AND v9b3(0xff), v9b2
    0x9b6: v9b6 = ISZERO v9b5
    0x9b7: v9b7(0x9bf) = CONST 
    0x9ba: JUMPI v9b7(0x9bf), v9b6

    Begin block 0x9bb
    prev=[0x9af], succ=[]
    =================================
    0x9bb: v9bb(0x0) = CONST 
    0x9be: REVERT v9bb(0x0), v9bb(0x0)

    Begin block 0x9bf
    prev=[0x9af], succ=[0x13d0e]
    =================================
    0x9c1: v9c1(0xa) = CONST 
    0x9c4: v9c4 = SLOAD v9c1(0xa)
    0x9c5: v9c5(0xff) = CONST 
    0x9c7: v9c7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v9c5(0xff)
    0x9c8: v9c8 = AND v9c7(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v9c4
    0x9c9: v9c9(0x1) = CONST 
    0x9cd: v9cd = OR v9c9(0x1), v9c8
    0x9d0: SSTORE v9c1(0xa), v9cd
    0x9d2: JUMP v2ac(0x13d0e)

    Begin block 0x13d0e
    prev=[0x9bf], succ=[]
    =================================
    0x13d0f: v13d0f(0x40) = CONST 
    0x13d11: v13d11 = MLOAD v13d0f(0x40)
    0x13d13: v13d13 = ISZERO v9c9(0x1)
    0x13d14: v13d14 = ISZERO v13d13
    0x13d16: MSTORE v13d11, v13d14
    0x13d17: v13d17(0x20) = CONST 
    0x13d19: v13d19 = ADD v13d17(0x20), v13d11
    0x13d1a: v13d1a(0x40) = CONST 
    0x13d1c: v13d1c = MLOAD v13d1a(0x40)
    0x13d1f: v13d1f = SUB v13d19, v13d1c
    0x13d21: RETURN v13d1c, v13d1f

}

function decimals()() public {
    Begin block 0x2b3
    prev=[], succ=[0x2ba, 0x2be]
    =================================
    0x2b4: v2b4 = CALLVALUE 
    0x2b5: v2b5 = ISZERO v2b4
    0x2b6: v2b6(0x2be) = CONST 
    0x2b9: JUMPI v2b6(0x2be), v2b5

    Begin block 0x2ba
    prev=[0x2b3], succ=[]
    =================================
    0x2ba: v2ba(0x0) = CONST 
    0x2bd: REVERT v2ba(0x0), v2ba(0x0)

    Begin block 0x2be
    prev=[0x2b3], succ=[0x9d3]
    =================================
    0x2bf: v2bf(0x13d41) = CONST 
    0x2c2: v2c2(0x9d3) = CONST 
    0x2c5: JUMP v2c2(0x9d3)

    Begin block 0x9d3
    prev=[0x2be], succ=[0x13d41]
    =================================
    0x9d4: v9d4(0x2) = CONST 
    0x9d6: v9d6 = SLOAD v9d4(0x2)
    0x9d8: JUMP v2bf(0x13d41)

    Begin block 0x13d41
    prev=[0x9d3], succ=[]
    =================================
    0x13d42: v13d42(0x40) = CONST 
    0x13d44: v13d44 = MLOAD v13d42(0x40)
    0x13d47: MSTORE v13d44, v9d6
    0x13d48: v13d48(0x20) = CONST 
    0x13d4a: v13d4a = ADD v13d48(0x20), v13d44
    0x13d4b: v13d4b(0x40) = CONST 
    0x13d4d: v13d4d = MLOAD v13d4b(0x40)
    0x13d50: v13d50 = SUB v13d4a, v13d4d
    0x13d52: RETURN v13d4d, v13d50

}

function setFreeze(address,uint256)() public {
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
    prev=[0x2c6], succ=[0x13d72]
    =================================
    0x2d2: v2d2(0x13d72) = CONST 
    0x2d5: v2d5(0x1) = CONST 
    0x2d7: v2d7(0xa0) = CONST 
    0x2d9: v2d9(0x2) = CONST 
    0x2db: v2db(0x10000000000000000000000000000000000000000) = EXP v2d9(0x2), v2d7(0xa0)
    0x2dc: v2dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2db(0x10000000000000000000000000000000000000000), v2d5(0x1)
    0x2dd: v2dd(0x4) = CONST 
    0x2df: v2df = CALLDATALOAD v2dd(0x4)
    0x2e0: v2e0 = AND v2df, v2dc(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e1: v2e1(0x24) = CONST 
    0x2e3: v2e3 = CALLDATALOAD v2e1(0x24)
    0x2e4: v2e4(0x9d9) = CONST 
    0x2e7: v2e7_0 = CALLPRIVATE v2e4(0x9d9), v2e3, v2e0, v2d2(0x13d72)

    Begin block 0x13d72
    prev=[0x2d1], succ=[]
    =================================
    0x13d73: v13d73(0x40) = CONST 
    0x13d75: v13d75 = MLOAD v13d73(0x40)
    0x13d77: v13d77 = ISZERO v2e7_0
    0x13d78: v13d78 = ISZERO v13d77
    0x13d7a: MSTORE v13d75, v13d78
    0x13d7b: v13d7b(0x20) = CONST 
    0x13d7d: v13d7d = ADD v13d7b(0x20), v13d75
    0x13d7e: v13d7e(0x40) = CONST 
    0x13d80: v13d80 = MLOAD v13d7e(0x40)
    0x13d83: v13d83 = SUB v13d7d, v13d80
    0x13d85: RETURN v13d80, v13d83

}

function addOwner(address)() public {
    Begin block 0x2e8
    prev=[], succ=[0x2ef, 0x2f3]
    =================================
    0x2e9: v2e9 = CALLVALUE 
    0x2ea: v2ea = ISZERO v2e9
    0x2eb: v2eb(0x2f3) = CONST 
    0x2ee: JUMPI v2eb(0x2f3), v2ea

    Begin block 0x2ef
    prev=[0x2e8], succ=[]
    =================================
    0x2ef: v2ef(0x0) = CONST 
    0x2f2: REVERT v2ef(0x0), v2ef(0x0)

    Begin block 0x2f3
    prev=[0x2e8], succ=[0xa55]
    =================================
    0x2f4: v2f4(0x13da5) = CONST 
    0x2f7: v2f7(0x1) = CONST 
    0x2f9: v2f9(0xa0) = CONST 
    0x2fb: v2fb(0x2) = CONST 
    0x2fd: v2fd(0x10000000000000000000000000000000000000000) = EXP v2fb(0x2), v2f9(0xa0)
    0x2fe: v2fe(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2fd(0x10000000000000000000000000000000000000000), v2f7(0x1)
    0x2ff: v2ff(0x4) = CONST 
    0x301: v301 = CALLDATALOAD v2ff(0x4)
    0x302: v302 = AND v301, v2fe(0xffffffffffffffffffffffffffffffffffffffff)
    0x303: v303(0xa55) = CONST 
    0x306: JUMP v303(0xa55)

    Begin block 0xa55
    prev=[0x2f3], succ=[0xa76, 0xa7a]
    =================================
    0xa56: va56(0x1) = CONST 
    0xa58: va58(0xa0) = CONST 
    0xa5a: va5a(0x2) = CONST 
    0xa5c: va5c(0x10000000000000000000000000000000000000000) = EXP va5a(0x2), va58(0xa0)
    0xa5d: va5d(0xffffffffffffffffffffffffffffffffffffffff) = SUB va5c(0x10000000000000000000000000000000000000000), va56(0x1)
    0xa5e: va5e = CALLER 
    0xa5f: va5f = AND va5e, va5d(0xffffffffffffffffffffffffffffffffffffffff)
    0xa60: va60(0x0) = CONST 
    0xa64: MSTORE va60(0x0), va5f
    0xa65: va65(0x7) = CONST 
    0xa67: va67(0x20) = CONST 
    0xa69: MSTORE va67(0x20), va65(0x7)
    0xa6a: va6a(0x40) = CONST 
    0xa6d: va6d = SHA3 va60(0x0), va6a(0x40)
    0xa6e: va6e = SLOAD va6d
    0xa6f: va6f(0x63) = CONST 
    0xa71: va71 = EQ va6f(0x63), va6e
    0xa72: va72(0xa7a) = CONST 
    0xa75: JUMPI va72(0xa7a), va71

    Begin block 0xa76
    prev=[0xa55], succ=[]
    =================================
    0xa76: va76(0x0) = CONST 
    0xa79: REVERT va76(0x0), va76(0x0)

    Begin block 0xa7a
    prev=[0xa55], succ=[0xa9b, 0xa9f]
    =================================
    0xa7b: va7b(0x1) = CONST 
    0xa7d: va7d(0xa0) = CONST 
    0xa7f: va7f(0x2) = CONST 
    0xa81: va81(0x10000000000000000000000000000000000000000) = EXP va7f(0x2), va7d(0xa0)
    0xa82: va82(0xffffffffffffffffffffffffffffffffffffffff) = SUB va81(0x10000000000000000000000000000000000000000), va7b(0x1)
    0xa83: va83 = CALLER 
    0xa84: va84 = AND va83, va82(0xffffffffffffffffffffffffffffffffffffffff)
    0xa85: va85(0x0) = CONST 
    0xa89: MSTORE va85(0x0), va84
    0xa8a: va8a(0x9) = CONST 
    0xa8c: va8c(0x20) = CONST 
    0xa8e: MSTORE va8c(0x20), va8a(0x9)
    0xa8f: va8f(0x40) = CONST 
    0xa92: va92 = SHA3 va85(0x0), va8f(0x40)
    0xa93: va93 = SLOAD va92
    0xa94: va94 = TIMESTAMP 
    0xa95: va95 = LT va94, va93
    0xa96: va96 = ISZERO va95
    0xa97: va97(0xa9f) = CONST 
    0xa9a: JUMPI va97(0xa9f), va96

    Begin block 0xa9b
    prev=[0xa7a], succ=[]
    =================================
    0xa9b: va9b(0x0) = CONST 
    0xa9e: REVERT va9b(0x0), va9b(0x0)

    Begin block 0xa9f
    prev=[0xa7a], succ=[0xab0, 0xab4]
    =================================
    0xaa0: vaa0(0x1) = CONST 
    0xaa2: vaa2(0xa0) = CONST 
    0xaa4: vaa4(0x2) = CONST 
    0xaa6: vaa6(0x10000000000000000000000000000000000000000) = EXP vaa4(0x2), vaa2(0xa0)
    0xaa7: vaa7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaa6(0x10000000000000000000000000000000000000000), vaa0(0x1)
    0xaa9: vaa9 = AND v302, vaa7(0xffffffffffffffffffffffffffffffffffffffff)
    0xaaa: vaaa = ISZERO vaa9
    0xaab: vaab = ISZERO vaaa
    0xaac: vaac(0xab4) = CONST 
    0xaaf: JUMPI vaac(0xab4), vaab

    Begin block 0xab0
    prev=[0xa9f], succ=[]
    =================================
    0xab0: vab0(0x0) = CONST 
    0xab3: REVERT vab0(0x0), vab0(0x0)

    Begin block 0xab4
    prev=[0xa9f], succ=[0xae2]
    =================================
    0xab5: vab5(0x1) = CONST 
    0xab7: vab7(0xa0) = CONST 
    0xab9: vab9(0x2) = CONST 
    0xabb: vabb(0x10000000000000000000000000000000000000000) = EXP vab9(0x2), vab7(0xa0)
    0xabc: vabc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vabb(0x10000000000000000000000000000000000000000), vab5(0x1)
    0xabe: vabe = AND v302, vabc(0xffffffffffffffffffffffffffffffffffffffff)
    0xabf: vabf(0x0) = CONST 
    0xac3: MSTORE vabf(0x0), vabe
    0xac4: vac4(0x7) = CONST 
    0xac6: vac6(0x20) = CONST 
    0xac8: MSTORE vac6(0x20), vac4(0x7)
    0xac9: vac9(0x40) = CONST 
    0xacc: vacc = SHA3 vabf(0x0), vac9(0x40)
    0xacd: vacd(0x63) = CONST 
    0xad0: SSTORE vacc, vacd(0x63)
    0xad1: vad1(0x8) = CONST 
    0xad4: vad4 = SLOAD vad1(0x8)
    0xad5: vad5(0x1) = CONST 
    0xad8: vad8 = ADD vad4, vad5(0x1)
    0xad9: vad9(0xae2) = CONST 
    0xade: vade(0x127b) = CONST 
    0xae1: CALLPRIVATE vade(0x127b), vad8, vad1(0x8), vad9(0xae2)

    Begin block 0xae2
    prev=[0xab4], succ=[0x13da5]
    =================================
    0xae4: vae4(0x0) = CONST 
    0xae8: MSTORE vae4(0x0), vad1(0x8)
    0xae9: vae9(0x20) = CONST 
    0xaed: vaed = SHA3 vae4(0x0), vae9(0x20)
    0xaee: vaee = ADD vaed, vad4
    0xaf0: vaf0 = SLOAD vaee
    0xaf1: vaf1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb06: vb06(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vaf1(0xffffffffffffffffffffffffffffffffffffffff)
    0xb07: vb07 = AND vb06(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vaf0
    0xb08: vb08(0x1) = CONST 
    0xb0a: vb0a(0xa0) = CONST 
    0xb0c: vb0c(0x2) = CONST 
    0xb0e: vb0e(0x10000000000000000000000000000000000000000) = EXP vb0c(0x2), vb0a(0xa0)
    0xb0f: vb0f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb0e(0x10000000000000000000000000000000000000000), vb08(0x1)
    0xb13: vb13 = AND vb0f(0xffffffffffffffffffffffffffffffffffffffff), v302
    0xb17: vb17 = OR vb13, vb07
    0xb19: SSTORE vaee, vb17
    0xb1a: JUMP v2f4(0x13da5)

    Begin block 0x13da5
    prev=[0xae2], succ=[]
    =================================
    0x13da6: STOP 

}

function balanceOf(address)() public {
    Begin block 0x307
    prev=[], succ=[0x30e, 0x312]
    =================================
    0x308: v308 = CALLVALUE 
    0x309: v309 = ISZERO v308
    0x30a: v30a(0x312) = CONST 
    0x30d: JUMPI v30a(0x312), v309

    Begin block 0x30e
    prev=[0x307], succ=[]
    =================================
    0x30e: v30e(0x0) = CONST 
    0x311: REVERT v30e(0x0), v30e(0x0)

    Begin block 0x312
    prev=[0x307], succ=[0x13dc6]
    =================================
    0x313: v313(0x13dc6) = CONST 
    0x316: v316(0x1) = CONST 
    0x318: v318(0xa0) = CONST 
    0x31a: v31a(0x2) = CONST 
    0x31c: v31c(0x10000000000000000000000000000000000000000) = EXP v31a(0x2), v318(0xa0)
    0x31d: v31d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v31c(0x10000000000000000000000000000000000000000), v316(0x1)
    0x31e: v31e(0x4) = CONST 
    0x320: v320 = CALLDATALOAD v31e(0x4)
    0x321: v321 = AND v320, v31d(0xffffffffffffffffffffffffffffffffffffffff)
    0x322: v322(0xb1b) = CONST 
    0x325: v325_0 = CALLPRIVATE v322(0xb1b), v321, v313(0x13dc6)

    Begin block 0x13dc6
    prev=[0x312], succ=[]
    =================================
    0x13dc7: v13dc7(0x40) = CONST 
    0x13dc9: v13dc9 = MLOAD v13dc7(0x40)
    0x13dcc: MSTORE v13dc9, v325_0
    0x13dcd: v13dcd(0x20) = CONST 
    0x13dcf: v13dcf = ADD v13dcd(0x20), v13dc9
    0x13dd0: v13dd0(0x40) = CONST 
    0x13dd2: v13dd2 = MLOAD v13dd0(0x40)
    0x13dd5: v13dd5 = SUB v13dcf, v13dd2
    0x13dd7: RETURN v13dd2, v13dd5

}

function symbol()() public {
    Begin block 0x326
    prev=[], succ=[0x32d, 0x331]
    =================================
    0x327: v327 = CALLVALUE 
    0x328: v328 = ISZERO v327
    0x329: v329(0x331) = CONST 
    0x32c: JUMPI v329(0x331), v328

    Begin block 0x32d
    prev=[0x326], succ=[]
    =================================
    0x32d: v32d(0x0) = CONST 
    0x330: REVERT v32d(0x0), v32d(0x0)

    Begin block 0x331
    prev=[0x326], succ=[0x13df7]
    =================================
    0x332: v332(0x13df7) = CONST 
    0x335: v335(0xb36) = CONST 
    0x338: v338_0 = CALLPRIVATE v335(0xb36), v332(0x13df7)

    Begin block 0x13df7
    prev=[0x331], succ=[0x16e0x326]
    =================================
    0x13df8: v13df8(0x40) = CONST 
    0x13dfa: v13dfa = MLOAD v13df8(0x40)
    0x13dfb: v13dfb(0x20) = CONST 
    0x13dff: MSTORE v13dfa, v13dfb(0x20)
    0x13e03: v13e03 = ADD v13dfa, v13dfb(0x20)
    0x13e07: v13e07 = MLOAD v338_0
    0x13e09: MSTORE v13e03, v13e07
    0x13e0a: v13e0a(0x20) = CONST 
    0x13e0c: v13e0c = ADD v13e0a(0x20), v13e03
    0x13e10: v13e10 = MLOAD v338_0
    0x13e12: v13e12(0x20) = CONST 
    0x13e14: v13e14 = ADD v13e12(0x20), v338_0
    0x13e19: v13e19(0x0) = CONST 
    0x16391: v16391(0x16e) = CONST 
    0x163b1: JUMP v16391(0x16e)

    Begin block 0x16e0x326
    prev=[0x13df7, 0x1770x326], succ=[0x1770x326, 0x1860x326]
    =================================
    0x16e0x326_0x0: v16e326_0 = PHI v13e19(0x0), v326181
    0x1710x326: v326171 = LT v16e326_0, v13e10
    0x1720x326: v326172 = ISZERO v326171
    0x1730x326: v326173(0x186) = CONST 
    0x1760x326: JUMPI v326173(0x186), v326172

    Begin block 0x1770x326
    prev=[0x16e0x326], succ=[0x16e0x326]
    =================================
    0x1770x326_0x0: v177326_0 = PHI v13e19(0x0), v326181
    0x1790x326: v326179 = ADD v13e14, v177326_0
    0x17a0x326: v32617a = MLOAD v326179
    0x17d0x326: v32617d = ADD v177326_0, v13e0c
    0x17e0x326: MSTORE v32617d, v32617a
    0x17f0x326: v32617f(0x20) = CONST 
    0x1810x326: v326181 = ADD v32617f(0x20), v177326_0
    0x1820x326: v326182(0x16e) = CONST 
    0x1850x326: JUMP v326182(0x16e)

    Begin block 0x1860x326
    prev=[0x16e0x326], succ=[0x19a0x326, 0x1b30x326]
    =================================
    0x18f0x326: v32618f = ADD v13e10, v13e0c
    0x1910x326: v326191(0x1f) = CONST 
    0x1930x326: v326193 = AND v326191(0x1f), v13e10
    0x1950x326: v326195 = ISZERO v326193
    0x1960x326: v326196(0x1b3) = CONST 
    0x1990x326: JUMPI v326196(0x1b3), v326195

    Begin block 0x19a0x326
    prev=[0x1860x326], succ=[0x1b30x326]
    =================================
    0x19c0x326: v32619c = SUB v32618f, v326193
    0x19e0x326: v32619e = MLOAD v32619c
    0x19f0x326: v32619f(0x1) = CONST 
    0x1a20x326: v3261a2(0x20) = CONST 
    0x1a40x326: v3261a4 = SUB v3261a2(0x20), v326193
    0x1a50x326: v3261a5(0x100) = CONST 
    0x1a80x326: v3261a8 = EXP v3261a5(0x100), v3261a4
    0x1a90x326: v3261a9 = SUB v3261a8, v32619f(0x1)
    0x1aa0x326: v3261aa = NOT v3261a9
    0x1ab0x326: v3261ab = AND v3261aa, v32619e
    0x1ad0x326: MSTORE v32619c, v3261ab
    0x1ae0x326: v3261ae(0x20) = CONST 
    0x1b00x326: v3261b0 = ADD v3261ae(0x20), v32619c
    0x30e40x326: v32630e4(0x1b3) = CONST 
    0x31040x326: JUMP v32630e4(0x1b3)

    Begin block 0x1b30x326
    prev=[0x1860x326, 0x19a0x326], succ=[]
    =================================
    0x1b30x326_0x1: v1b3326_1 = PHI v3261b0, v32618f
    0x1b90x326: v3261b9(0x40) = CONST 
    0x1bb0x326: v3261bb = MLOAD v3261b9(0x40)
    0x1be0x326: v3261be = SUB v1b3326_1, v3261bb
    0x1c00x326: RETURN v3261bb, v3261be

}

function getFreezeTimestamp(address)() public {
    Begin block 0x339
    prev=[], succ=[0x340, 0x344]
    =================================
    0x33a: v33a = CALLVALUE 
    0x33b: v33b = ISZERO v33a
    0x33c: v33c(0x344) = CONST 
    0x33f: JUMPI v33c(0x344), v33b

    Begin block 0x340
    prev=[0x339], succ=[]
    =================================
    0x340: v340(0x0) = CONST 
    0x343: REVERT v340(0x0), v340(0x0)

    Begin block 0x344
    prev=[0x339], succ=[0xba9]
    =================================
    0x345: v345(0x163d1) = CONST 
    0x348: v348(0x1) = CONST 
    0x34a: v34a(0xa0) = CONST 
    0x34c: v34c(0x2) = CONST 
    0x34e: v34e(0x10000000000000000000000000000000000000000) = EXP v34c(0x2), v34a(0xa0)
    0x34f: v34f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34e(0x10000000000000000000000000000000000000000), v348(0x1)
    0x350: v350(0x4) = CONST 
    0x352: v352 = CALLDATALOAD v350(0x4)
    0x353: v353 = AND v352, v34f(0xffffffffffffffffffffffffffffffffffffffff)
    0x354: v354(0xba9) = CONST 
    0x357: JUMP v354(0xba9)

    Begin block 0xba9
    prev=[0x344], succ=[0xbca, 0xbce]
    =================================
    0xbaa: vbaa(0x1) = CONST 
    0xbac: vbac(0xa0) = CONST 
    0xbae: vbae(0x2) = CONST 
    0xbb0: vbb0(0x10000000000000000000000000000000000000000) = EXP vbae(0x2), vbac(0xa0)
    0xbb1: vbb1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbb0(0x10000000000000000000000000000000000000000), vbaa(0x1)
    0xbb2: vbb2 = CALLER 
    0xbb3: vbb3 = AND vbb2, vbb1(0xffffffffffffffffffffffffffffffffffffffff)
    0xbb4: vbb4(0x0) = CONST 
    0xbb8: MSTORE vbb4(0x0), vbb3
    0xbb9: vbb9(0x7) = CONST 
    0xbbb: vbbb(0x20) = CONST 
    0xbbd: MSTORE vbbb(0x20), vbb9(0x7)
    0xbbe: vbbe(0x40) = CONST 
    0xbc1: vbc1 = SHA3 vbb4(0x0), vbbe(0x40)
    0xbc2: vbc2 = SLOAD vbc1
    0xbc3: vbc3(0x63) = CONST 
    0xbc5: vbc5 = EQ vbc3(0x63), vbc2
    0xbc6: vbc6(0xbce) = CONST 
    0xbc9: JUMPI vbc6(0xbce), vbc5

    Begin block 0xbca
    prev=[0xba9], succ=[]
    =================================
    0xbca: vbca(0x0) = CONST 
    0xbcd: REVERT vbca(0x0), vbca(0x0)

    Begin block 0xbce
    prev=[0xba9], succ=[0xbef, 0xbf3]
    =================================
    0xbcf: vbcf(0x1) = CONST 
    0xbd1: vbd1(0xa0) = CONST 
    0xbd3: vbd3(0x2) = CONST 
    0xbd5: vbd5(0x10000000000000000000000000000000000000000) = EXP vbd3(0x2), vbd1(0xa0)
    0xbd6: vbd6(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbd5(0x10000000000000000000000000000000000000000), vbcf(0x1)
    0xbd7: vbd7 = CALLER 
    0xbd8: vbd8 = AND vbd7, vbd6(0xffffffffffffffffffffffffffffffffffffffff)
    0xbd9: vbd9(0x0) = CONST 
    0xbdd: MSTORE vbd9(0x0), vbd8
    0xbde: vbde(0x9) = CONST 
    0xbe0: vbe0(0x20) = CONST 
    0xbe2: MSTORE vbe0(0x20), vbde(0x9)
    0xbe3: vbe3(0x40) = CONST 
    0xbe6: vbe6 = SHA3 vbd9(0x0), vbe3(0x40)
    0xbe7: vbe7 = SLOAD vbe6
    0xbe8: vbe8 = TIMESTAMP 
    0xbe9: vbe9 = LT vbe8, vbe7
    0xbea: vbea = ISZERO vbe9
    0xbeb: vbeb(0xbf3) = CONST 
    0xbee: JUMPI vbeb(0xbf3), vbea

    Begin block 0xbef
    prev=[0xbce], succ=[]
    =================================
    0xbef: vbef(0x0) = CONST 
    0xbf2: REVERT vbef(0x0), vbef(0x0)

    Begin block 0xbf3
    prev=[0xbce], succ=[0x163d1]
    =================================
    0xbf5: vbf5(0x1) = CONST 
    0xbf7: vbf7(0xa0) = CONST 
    0xbf9: vbf9(0x2) = CONST 
    0xbfb: vbfb(0x10000000000000000000000000000000000000000) = EXP vbf9(0x2), vbf7(0xa0)
    0xbfc: vbfc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbfb(0x10000000000000000000000000000000000000000), vbf5(0x1)
    0xbfd: vbfd = AND vbfc(0xffffffffffffffffffffffffffffffffffffffff), v353
    0xbfe: vbfe(0x0) = CONST 
    0xc02: MSTORE vbfe(0x0), vbfd
    0xc03: vc03(0x9) = CONST 
    0xc05: vc05(0x20) = CONST 
    0xc07: MSTORE vc05(0x20), vc03(0x9)
    0xc08: vc08(0x40) = CONST 
    0xc0b: vc0b = SHA3 vbfe(0x0), vc08(0x40)
    0xc0c: vc0c = SLOAD vc0b
    0xc0e: JUMP v345(0x163d1)

    Begin block 0x163d1
    prev=[0xbf3], succ=[]
    =================================
    0x163d2: v163d2(0x40) = CONST 
    0x163d4: v163d4 = MLOAD v163d2(0x40)
    0x163d7: MSTORE v163d4, vc0c
    0x163d8: v163d8(0x20) = CONST 
    0x163da: v163da = ADD v163d8(0x20), v163d4
    0x163db: v163db(0x40) = CONST 
    0x163dd: v163dd = MLOAD v163db(0x40)
    0x163e0: v163e0 = SUB v163da, v163dd
    0x163e2: RETURN v163dd, v163e0

}

function mintClose()() public {
    Begin block 0x358
    prev=[], succ=[0x35f, 0x363]
    =================================
    0x359: v359 = CALLVALUE 
    0x35a: v35a = ISZERO v359
    0x35b: v35b(0x363) = CONST 
    0x35e: JUMPI v35b(0x363), v35a

    Begin block 0x35f
    prev=[0x358], succ=[]
    =================================
    0x35f: v35f(0x0) = CONST 
    0x362: REVERT v35f(0x0), v35f(0x0)

    Begin block 0x363
    prev=[0x358], succ=[0xc0f]
    =================================
    0x364: v364(0x16402) = CONST 
    0x367: v367(0xc0f) = CONST 
    0x36a: JUMP v367(0xc0f)

    Begin block 0xc0f
    prev=[0x363], succ=[0xc30, 0xc34]
    =================================
    0xc10: vc10(0x1) = CONST 
    0xc12: vc12(0xa0) = CONST 
    0xc14: vc14(0x2) = CONST 
    0xc16: vc16(0x10000000000000000000000000000000000000000) = EXP vc14(0x2), vc12(0xa0)
    0xc17: vc17(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc16(0x10000000000000000000000000000000000000000), vc10(0x1)
    0xc18: vc18 = CALLER 
    0xc19: vc19 = AND vc18, vc17(0xffffffffffffffffffffffffffffffffffffffff)
    0xc1a: vc1a(0x0) = CONST 
    0xc1e: MSTORE vc1a(0x0), vc19
    0xc1f: vc1f(0x7) = CONST 
    0xc21: vc21(0x20) = CONST 
    0xc23: MSTORE vc21(0x20), vc1f(0x7)
    0xc24: vc24(0x40) = CONST 
    0xc27: vc27 = SHA3 vc1a(0x0), vc24(0x40)
    0xc28: vc28 = SLOAD vc27
    0xc29: vc29(0x63) = CONST 
    0xc2b: vc2b = EQ vc29(0x63), vc28
    0xc2c: vc2c(0xc34) = CONST 
    0xc2f: JUMPI vc2c(0xc34), vc2b

    Begin block 0xc30
    prev=[0xc0f], succ=[]
    =================================
    0xc30: vc30(0x0) = CONST 
    0xc33: REVERT vc30(0x0), vc30(0x0)

    Begin block 0xc34
    prev=[0xc0f], succ=[0xc55, 0xc59]
    =================================
    0xc35: vc35(0x1) = CONST 
    0xc37: vc37(0xa0) = CONST 
    0xc39: vc39(0x2) = CONST 
    0xc3b: vc3b(0x10000000000000000000000000000000000000000) = EXP vc39(0x2), vc37(0xa0)
    0xc3c: vc3c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc3b(0x10000000000000000000000000000000000000000), vc35(0x1)
    0xc3d: vc3d = CALLER 
    0xc3e: vc3e = AND vc3d, vc3c(0xffffffffffffffffffffffffffffffffffffffff)
    0xc3f: vc3f(0x0) = CONST 
    0xc43: MSTORE vc3f(0x0), vc3e
    0xc44: vc44(0x9) = CONST 
    0xc46: vc46(0x20) = CONST 
    0xc48: MSTORE vc46(0x20), vc44(0x9)
    0xc49: vc49(0x40) = CONST 
    0xc4c: vc4c = SHA3 vc3f(0x0), vc49(0x40)
    0xc4d: vc4d = SLOAD vc4c
    0xc4e: vc4e = TIMESTAMP 
    0xc4f: vc4f = LT vc4e, vc4d
    0xc50: vc50 = ISZERO vc4f
    0xc51: vc51(0xc59) = CONST 
    0xc54: JUMPI vc51(0xc59), vc50

    Begin block 0xc55
    prev=[0xc34], succ=[]
    =================================
    0xc55: vc55(0x0) = CONST 
    0xc58: REVERT vc55(0x0), vc55(0x0)

    Begin block 0xc59
    prev=[0xc34], succ=[0xc69, 0xc6d]
    =================================
    0xc5a: vc5a(0xa) = CONST 
    0xc5c: vc5c = SLOAD vc5a(0xa)
    0xc5d: vc5d(0xff) = CONST 
    0xc5f: vc5f = AND vc5d(0xff), vc5c
    0xc60: vc60 = ISZERO vc5f
    0xc61: vc61 = ISZERO vc60
    0xc62: vc62(0x1) = CONST 
    0xc64: vc64 = EQ vc62(0x1), vc61
    0xc65: vc65(0xc6d) = CONST 
    0xc68: JUMPI vc65(0xc6d), vc64

    Begin block 0xc69
    prev=[0xc59], succ=[]
    =================================
    0xc69: vc69(0x0) = CONST 
    0xc6c: REVERT vc69(0x0), vc69(0x0)

    Begin block 0xc6d
    prev=[0xc59], succ=[0x16402]
    =================================
    0xc6f: vc6f(0xa) = CONST 
    0xc72: vc72 = SLOAD vc6f(0xa)
    0xc73: vc73(0xff) = CONST 
    0xc75: vc75(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vc73(0xff)
    0xc76: vc76 = AND vc75(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vc72
    0xc78: SSTORE vc6f(0xa), vc76
    0xc79: vc79(0x1) = CONST 
    0xc7c: JUMP v364(0x16402)

    Begin block 0x16402
    prev=[0xc6d], succ=[]
    =================================
    0x16403: v16403(0x40) = CONST 
    0x16405: v16405 = MLOAD v16403(0x40)
    0x16407: v16407 = ISZERO vc79(0x1)
    0x16408: v16408 = ISZERO v16407
    0x1640a: MSTORE v16405, v16408
    0x1640b: v1640b(0x20) = CONST 
    0x1640d: v1640d = ADD v1640b(0x20), v16405
    0x1640e: v1640e(0x40) = CONST 
    0x16410: v16410 = MLOAD v1640e(0x40)
    0x16413: v16413 = SUB v1640d, v16410
    0x16415: RETURN v16410, v16413

}

function getOwners()() public {
    Begin block 0x36b
    prev=[], succ=[0x372, 0x376]
    =================================
    0x36c: v36c = CALLVALUE 
    0x36d: v36d = ISZERO v36c
    0x36e: v36e(0x376) = CONST 
    0x371: JUMPI v36e(0x376), v36d

    Begin block 0x372
    prev=[0x36b], succ=[]
    =================================
    0x372: v372(0x0) = CONST 
    0x375: REVERT v372(0x0), v372(0x0)

    Begin block 0x376
    prev=[0x36b], succ=[0x37e]
    =================================
    0x377: v377(0x37e) = CONST 
    0x37a: v37a(0xc7d) = CONST 
    0x37d: v37d_0 = CALLPRIVATE v37a(0xc7d), v377(0x37e)

    Begin block 0x37e
    prev=[0x376], succ=[0x3a5]
    =================================
    0x37f: v37f(0x40) = CONST 
    0x381: v381 = MLOAD v37f(0x40)
    0x382: v382(0x20) = CONST 
    0x386: MSTORE v381, v382(0x20)
    0x38a: v38a = ADD v381, v382(0x20)
    0x38e: v38e = MLOAD v37d_0
    0x390: MSTORE v38a, v38e
    0x391: v391(0x20) = CONST 
    0x393: v393 = ADD v391(0x20), v38a
    0x397: v397 = MLOAD v37d_0
    0x399: v399(0x20) = CONST 
    0x39b: v39b = ADD v399(0x20), v37d_0
    0x39d: v39d(0x20) = CONST 
    0x39f: v39f = MUL v39d(0x20), v397
    0x3a3: v3a3(0x0) = CONST 
    0x3ae4: v3ae4(0x3a5) = CONST 
    0x3b04: JUMP v3ae4(0x3a5)

    Begin block 0x3a5
    prev=[0x37e, 0x3ae], succ=[0x3ae, 0x3bd]
    =================================
    0x3a5_0x0: v3a5_0 = PHI v3a3(0x0), v3b8
    0x3a8: v3a8 = LT v3a5_0, v39f
    0x3a9: v3a9 = ISZERO v3a8
    0x3aa: v3aa(0x3bd) = CONST 
    0x3ad: JUMPI v3aa(0x3bd), v3a9

    Begin block 0x3ae
    prev=[0x3a5], succ=[0x3a5]
    =================================
    0x3ae_0x0: v3ae_0 = PHI v3a3(0x0), v3b8
    0x3b0: v3b0 = ADD v39b, v3ae_0
    0x3b1: v3b1 = MLOAD v3b0
    0x3b4: v3b4 = ADD v3ae_0, v393
    0x3b5: MSTORE v3b4, v3b1
    0x3b6: v3b6(0x20) = CONST 
    0x3b8: v3b8 = ADD v3b6(0x20), v3ae_0
    0x3b9: v3b9(0x3a5) = CONST 
    0x3bc: JUMP v3b9(0x3a5)

    Begin block 0x3bd
    prev=[0x3a5], succ=[]
    =================================
    0x3c4: v3c4 = ADD v39f, v393
    0x3c9: v3c9(0x40) = CONST 
    0x3cb: v3cb = MLOAD v3c9(0x40)
    0x3ce: v3ce = SUB v3c4, v3cb
    0x3d0: RETURN v3cb, v3ce

}

function setTokenName(string)() public {
    Begin block 0x3d1
    prev=[], succ=[0x3d8, 0x3dc]
    =================================
    0x3d2: v3d2 = CALLVALUE 
    0x3d3: v3d3 = ISZERO v3d2
    0x3d4: v3d4(0x3dc) = CONST 
    0x3d7: JUMPI v3d4(0x3dc), v3d3

    Begin block 0x3d8
    prev=[0x3d1], succ=[]
    =================================
    0x3d8: v3d8(0x0) = CONST 
    0x3db: REVERT v3d8(0x0), v3d8(0x0)

    Begin block 0x3dc
    prev=[0x3d1], succ=[0x16435]
    =================================
    0x3dd: v3dd(0x16435) = CONST 
    0x3e0: v3e0(0x4) = CONST 
    0x3e2: v3e2(0x24) = CONST 
    0x3e5: v3e5 = CALLDATALOAD v3e0(0x4)
    0x3e8: v3e8 = ADD v3e5, v3e2(0x24)
    0x3eb: v3eb = ADD v3e0(0x4), v3e5
    0x3ec: v3ec = CALLDATALOAD v3eb
    0x3ee: v3ee(0x20) = CONST 
    0x3f0: v3f0(0x1f) = CONST 
    0x3f3: v3f3 = ADD v3ec, v3f0(0x1f)
    0x3f6: v3f6 = DIV v3f3, v3ee(0x20)
    0x3f8: v3f8 = MUL v3ee(0x20), v3f6
    0x3f9: v3f9 = ADD v3f8, v3ee(0x20)
    0x3fa: v3fa(0x40) = CONST 
    0x3fc: v3fc = MLOAD v3fa(0x40)
    0x3ff: v3ff = ADD v3fc, v3f9
    0x400: v400(0x40) = CONST 
    0x402: MSTORE v400(0x40), v3ff
    0x405: MSTORE v3fc, v3ec
    0x409: v409(0x20) = CONST 
    0x40c: v40c = ADD v3fc, v409(0x20)
    0x412: CALLDATACOPY v40c, v3e8, v3ec
    0x417: v417(0xd2e) = CONST 
    0x421: v421_0 = CALLPRIVATE v417(0xd2e), v3fc, v3dd(0x16435)

    Begin block 0x16435
    prev=[0x3dc], succ=[]
    =================================
    0x16436: v16436(0x40) = CONST 
    0x16438: v16438 = MLOAD v16436(0x40)
    0x1643a: v1643a = ISZERO v421_0
    0x1643b: v1643b = ISZERO v1643a
    0x1643d: MSTORE v16438, v1643b
    0x1643e: v1643e(0x20) = CONST 
    0x16440: v16440 = ADD v1643e(0x20), v16438
    0x16441: v16441(0x40) = CONST 
    0x16443: v16443 = MLOAD v16441(0x40)
    0x16446: v16446 = SUB v16440, v16443
    0x16448: RETURN v16443, v16446

}

function transfer(address,uint256)() public {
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
    prev=[0x422], succ=[0xd81]
    =================================
    0x42e: v42e(0x16468) = CONST 
    0x431: v431(0x1) = CONST 
    0x433: v433(0xa0) = CONST 
    0x435: v435(0x2) = CONST 
    0x437: v437(0x10000000000000000000000000000000000000000) = EXP v435(0x2), v433(0xa0)
    0x438: v438(0xffffffffffffffffffffffffffffffffffffffff) = SUB v437(0x10000000000000000000000000000000000000000), v431(0x1)
    0x439: v439(0x4) = CONST 
    0x43b: v43b = CALLDATALOAD v439(0x4)
    0x43c: v43c = AND v43b, v438(0xffffffffffffffffffffffffffffffffffffffff)
    0x43d: v43d(0x24) = CONST 
    0x43f: v43f = CALLDATALOAD v43d(0x24)
    0x440: v440(0xd81) = CONST 
    0x443: JUMP v440(0xd81)

    Begin block 0xd81
    prev=[0x42d], succ=[0xda2, 0xda6]
    =================================
    0xd82: vd82(0x1) = CONST 
    0xd84: vd84(0xa0) = CONST 
    0xd86: vd86(0x2) = CONST 
    0xd88: vd88(0x10000000000000000000000000000000000000000) = EXP vd86(0x2), vd84(0xa0)
    0xd89: vd89(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd88(0x10000000000000000000000000000000000000000), vd82(0x1)
    0xd8a: vd8a = CALLER 
    0xd8b: vd8b = AND vd8a, vd89(0xffffffffffffffffffffffffffffffffffffffff)
    0xd8c: vd8c(0x0) = CONST 
    0xd90: MSTORE vd8c(0x0), vd8b
    0xd91: vd91(0x9) = CONST 
    0xd93: vd93(0x20) = CONST 
    0xd95: MSTORE vd93(0x20), vd91(0x9)
    0xd96: vd96(0x40) = CONST 
    0xd99: vd99 = SHA3 vd8c(0x0), vd96(0x40)
    0xd9a: vd9a = SLOAD vd99
    0xd9b: vd9b = TIMESTAMP 
    0xd9c: vd9c = LT vd9b, vd9a
    0xd9d: vd9d = ISZERO vd9c
    0xd9e: vd9e(0xda6) = CONST 
    0xda1: JUMPI vd9e(0xda6), vd9d

    Begin block 0xda2
    prev=[0xd81], succ=[]
    =================================
    0xda2: vda2(0x0) = CONST 
    0xda5: REVERT vda2(0x0), vda2(0x0)

    Begin block 0xda6
    prev=[0xd81], succ=[0xdaf, 0xdb3]
    =================================
    0xda7: vda7(0x0) = CONST 
    0xdaa: vdaa = GT v43f, vda7(0x0)
    0xdab: vdab(0xdb3) = CONST 
    0xdae: JUMPI vdab(0xdb3), vdaa

    Begin block 0xdaf
    prev=[0xda6], succ=[]
    =================================
    0xdaf: vdaf(0x0) = CONST 
    0xdb2: REVERT vdaf(0x0), vdaf(0x0)

    Begin block 0xdb3
    prev=[0xda6], succ=[0xdc4, 0xdc8]
    =================================
    0xdb4: vdb4 = CALLER 
    0xdb5: vdb5(0x1) = CONST 
    0xdb7: vdb7(0xa0) = CONST 
    0xdb9: vdb9(0x2) = CONST 
    0xdbb: vdbb(0x10000000000000000000000000000000000000000) = EXP vdb9(0x2), vdb7(0xa0)
    0xdbc: vdbc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdbb(0x10000000000000000000000000000000000000000), vdb5(0x1)
    0xdbd: vdbd = AND vdbc(0xffffffffffffffffffffffffffffffffffffffff), vdb4
    0xdbe: vdbe = ISZERO vdbd
    0xdbf: vdbf = ISZERO vdbe
    0xdc0: vdc0(0xdc8) = CONST 
    0xdc3: JUMPI vdc0(0xdc8), vdbf

    Begin block 0xdc4
    prev=[0xdb3], succ=[]
    =================================
    0xdc4: vdc4(0x0) = CONST 
    0xdc7: REVERT vdc4(0x0), vdc4(0x0)

    Begin block 0xdc8
    prev=[0xdb3], succ=[0xdd9, 0xddd]
    =================================
    0xdc9: vdc9(0x1) = CONST 
    0xdcb: vdcb(0xa0) = CONST 
    0xdcd: vdcd(0x2) = CONST 
    0xdcf: vdcf(0x10000000000000000000000000000000000000000) = EXP vdcd(0x2), vdcb(0xa0)
    0xdd0: vdd0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vdcf(0x10000000000000000000000000000000000000000), vdc9(0x1)
    0xdd2: vdd2 = AND v43c, vdd0(0xffffffffffffffffffffffffffffffffffffffff)
    0xdd3: vdd3 = ISZERO vdd2
    0xdd4: vdd4 = ISZERO vdd3
    0xdd5: vdd5(0xddd) = CONST 
    0xdd8: JUMPI vdd5(0xddd), vdd4

    Begin block 0xdd9
    prev=[0xdc8], succ=[]
    =================================
    0xdd9: vdd9(0x0) = CONST 
    0xddc: REVERT vdd9(0x0), vdd9(0x0)

    Begin block 0xddd
    prev=[0xdc8], succ=[0xde7]
    =================================
    0xddf: vddf(0xde7) = CONST 
    0xde2: vde2 = CALLER 
    0xde3: vde3(0xb1b) = CONST 
    0xde6: vde6_0 = CALLPRIVATE vde3(0xb1b), vde2, vddf(0xde7)

    Begin block 0xde7
    prev=[0xddd], succ=[0xdee, 0xdf2]
    =================================
    0xde8: vde8 = LT vde6_0, v43f
    0xde9: vde9 = ISZERO vde8
    0xdea: vdea(0xdf2) = CONST 
    0xded: JUMPI vdea(0xdf2), vde9

    Begin block 0xdee
    prev=[0xde7], succ=[]
    =================================
    0xdee: vdee(0x0) = CONST 
    0xdf1: REVERT vdee(0x0), vdee(0x0)

    Begin block 0xdf2
    prev=[0xde7], succ=[0xdfb]
    =================================
    0xdf3: vdf3(0xdfb) = CONST 
    0xdf7: vdf7(0xb1b) = CONST 
    0xdfa: vdfa_0 = CALLPRIVATE vdf7(0xb1b), v43c, vdf3(0xdfb)

    Begin block 0xdfb
    prev=[0xdf2], succ=[0x3c0c1]
    =================================
    0xdfc: vdfc(0xe08) = CONST 
    0xe00: ve00(0x3c0c1) = CONST 
    0xe04: ve04(0xb1b) = CONST 
    0xe07: ve07_0 = CALLPRIVATE ve04(0xb1b), v43c, ve00(0x3c0c1)

    Begin block 0x3c0c1
    prev=[0xdfb], succ=[0xe08]
    =================================
    0x3c0c3: v3c0c3(0xffffffff) = CONST 
    0x3c0c8: v3c0c8(0x1119) = CONST 
    0x3c0cb: v3c0cb(0x1119) = AND v3c0c8(0x1119), v3c0c3(0xffffffff)
    0x3c0cc: v3c0cc_0 = CALLPRIVATE v3c0cb(0x1119), v43f, ve07_0, vdfc(0xe08)

    Begin block 0xe08
    prev=[0x3c0c1], succ=[0xe0f, 0xe13]
    =================================
    0xe09: ve09 = LT v3c0cc_0, vdfa_0
    0xe0a: ve0a = ISZERO ve09
    0xe0b: ve0b(0xe13) = CONST 
    0xe0e: JUMPI ve0b(0xe13), ve0a

    Begin block 0xe0f
    prev=[0xe08], succ=[]
    =================================
    0xe0f: ve0f(0x0) = CONST 
    0xe12: REVERT ve0f(0x0), ve0f(0x0)

    Begin block 0xe13
    prev=[0xe08], succ=[0xe1e]
    =================================
    0xe14: ve14(0xe1e) = CONST 
    0xe17: ve17 = CALLER 
    0xe1a: ve1a(0x112c) = CONST 
    0xe1d: ve1d_0 = CALLPRIVATE ve1a(0x112c), v43f, v43c, ve17, ve14(0xe1e)

    Begin block 0xe1e
    prev=[0xe13], succ=[0x16468]
    =================================
    0xe20: ve20(0x1) = CONST 
    0xe27: JUMP v42e(0x16468)

    Begin block 0x16468
    prev=[0xe1e], succ=[]
    =================================
    0x16469: v16469(0x40) = CONST 
    0x1646b: v1646b = MLOAD v16469(0x40)
    0x1646d: v1646d = ISZERO ve20(0x1)
    0x1646e: v1646e = ISZERO v1646d
    0x16470: MSTORE v1646b, v1646e
    0x16471: v16471(0x20) = CONST 
    0x16473: v16473 = ADD v16471(0x20), v1646b
    0x16474: v16474(0x40) = CONST 
    0x16476: v16476 = MLOAD v16474(0x40)
    0x16479: v16479 = SUB v16473, v16476
    0x1647b: RETURN v16476, v16479

}

function setTokenSymbol(string)() public {
    Begin block 0x444
    prev=[], succ=[0x44b, 0x44f]
    =================================
    0x445: v445 = CALLVALUE 
    0x446: v446 = ISZERO v445
    0x447: v447(0x44f) = CONST 
    0x44a: JUMPI v447(0x44f), v446

    Begin block 0x44b
    prev=[0x444], succ=[]
    =================================
    0x44b: v44b(0x0) = CONST 
    0x44e: REVERT v44b(0x0), v44b(0x0)

    Begin block 0x44f
    prev=[0x444], succ=[0x1649b]
    =================================
    0x450: v450(0x1649b) = CONST 
    0x453: v453(0x4) = CONST 
    0x455: v455(0x24) = CONST 
    0x458: v458 = CALLDATALOAD v453(0x4)
    0x45b: v45b = ADD v458, v455(0x24)
    0x45e: v45e = ADD v453(0x4), v458
    0x45f: v45f = CALLDATALOAD v45e
    0x461: v461(0x20) = CONST 
    0x463: v463(0x1f) = CONST 
    0x466: v466 = ADD v45f, v463(0x1f)
    0x469: v469 = DIV v466, v461(0x20)
    0x46b: v46b = MUL v461(0x20), v469
    0x46c: v46c = ADD v46b, v461(0x20)
    0x46d: v46d(0x40) = CONST 
    0x46f: v46f = MLOAD v46d(0x40)
    0x472: v472 = ADD v46f, v46c
    0x473: v473(0x40) = CONST 
    0x475: MSTORE v473(0x40), v472
    0x478: MSTORE v46f, v45f
    0x47c: v47c(0x20) = CONST 
    0x47f: v47f = ADD v46f, v47c(0x20)
    0x485: CALLDATACOPY v47f, v45b, v45f
    0x48a: v48a(0xe28) = CONST 
    0x494: v494_0 = CALLPRIVATE v48a(0xe28), v46f, v450(0x1649b)

    Begin block 0x1649b
    prev=[0x44f], succ=[]
    =================================
    0x1649c: v1649c(0x40) = CONST 
    0x1649e: v1649e = MLOAD v1649c(0x40)
    0x164a0: v164a0 = ISZERO v494_0
    0x164a1: v164a1 = ISZERO v164a0
    0x164a3: MSTORE v1649e, v164a1
    0x164a4: v164a4(0x20) = CONST 
    0x164a6: v164a6 = ADD v164a4(0x20), v1649e
    0x164a7: v164a7(0x40) = CONST 
    0x164a9: v164a9 = MLOAD v164a7(0x40)
    0x164ac: v164ac = SUB v164a6, v164a9
    0x164ae: RETURN v164a9, v164ac

}

function allowance(address,address)() public {
    Begin block 0x495
    prev=[], succ=[0x49c, 0x4a0]
    =================================
    0x496: v496 = CALLVALUE 
    0x497: v497 = ISZERO v496
    0x498: v498(0x4a0) = CONST 
    0x49b: JUMPI v498(0x4a0), v497

    Begin block 0x49c
    prev=[0x495], succ=[]
    =================================
    0x49c: v49c(0x0) = CONST 
    0x49f: REVERT v49c(0x0), v49c(0x0)

    Begin block 0x4a0
    prev=[0x495], succ=[0x164ce]
    =================================
    0x4a1: v4a1(0x164ce) = CONST 
    0x4a4: v4a4(0x1) = CONST 
    0x4a6: v4a6(0xa0) = CONST 
    0x4a8: v4a8(0x2) = CONST 
    0x4aa: v4aa(0x10000000000000000000000000000000000000000) = EXP v4a8(0x2), v4a6(0xa0)
    0x4ab: v4ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4aa(0x10000000000000000000000000000000000000000), v4a4(0x1)
    0x4ac: v4ac(0x4) = CONST 
    0x4ae: v4ae = CALLDATALOAD v4ac(0x4)
    0x4b0: v4b0 = AND v4ab(0xffffffffffffffffffffffffffffffffffffffff), v4ae
    0x4b2: v4b2(0x24) = CONST 
    0x4b4: v4b4 = CALLDATALOAD v4b2(0x24)
    0x4b5: v4b5 = AND v4b4, v4ab(0xffffffffffffffffffffffffffffffffffffffff)
    0x4b6: v4b6(0xe7b) = CONST 
    0x4b9: v4b9_0 = CALLPRIVATE v4b6(0xe7b), v4b5, v4b0, v4a1(0x164ce)

    Begin block 0x164ce
    prev=[0x4a0], succ=[]
    =================================
    0x164cf: v164cf(0x40) = CONST 
    0x164d1: v164d1 = MLOAD v164cf(0x40)
    0x164d4: MSTORE v164d1, v4b9_0
    0x164d5: v164d5(0x20) = CONST 
    0x164d7: v164d7 = ADD v164d5(0x20), v164d1
    0x164d8: v164d8(0x40) = CONST 
    0x164da: v164da = MLOAD v164d8(0x40)
    0x164dd: v164dd = SUB v164d7, v164da
    0x164df: RETURN v164da, v164dd

}

function getRemainingSupply()() public {
    Begin block 0x4ba
    prev=[], succ=[0x4c1, 0x4c5]
    =================================
    0x4bb: v4bb = CALLVALUE 
    0x4bc: v4bc = ISZERO v4bb
    0x4bd: v4bd(0x4c5) = CONST 
    0x4c0: JUMPI v4bd(0x4c5), v4bc

    Begin block 0x4c1
    prev=[0x4ba], succ=[]
    =================================
    0x4c1: v4c1(0x0) = CONST 
    0x4c4: REVERT v4c1(0x0), v4c1(0x0)

    Begin block 0x4c5
    prev=[0x4ba], succ=[0x164ff]
    =================================
    0x4c6: v4c6(0x164ff) = CONST 
    0x4c9: v4c9(0xea6) = CONST 
    0x4cc: v4cc_0 = CALLPRIVATE v4c9(0xea6), v4c6(0x164ff)

    Begin block 0x164ff
    prev=[0x4c5], succ=[]
    =================================
    0x16500: v16500(0x40) = CONST 
    0x16502: v16502 = MLOAD v16500(0x40)
    0x16505: MSTORE v16502, v4cc_0
    0x16506: v16506(0x20) = CONST 
    0x16508: v16508 = ADD v16506(0x20), v16502
    0x16509: v16509(0x40) = CONST 
    0x1650b: v1650b = MLOAD v16509(0x40)
    0x1650e: v1650e = SUB v16508, v1650b
    0x16510: RETURN v1650b, v1650e

}

function setTotalSupply(uint256)() public {
    Begin block 0x4cd
    prev=[], succ=[0x4d4, 0x4d8]
    =================================
    0x4ce: v4ce = CALLVALUE 
    0x4cf: v4cf = ISZERO v4ce
    0x4d0: v4d0(0x4d8) = CONST 
    0x4d3: JUMPI v4d0(0x4d8), v4cf

    Begin block 0x4d4
    prev=[0x4cd], succ=[]
    =================================
    0x4d4: v4d4(0x0) = CONST 
    0x4d7: REVERT v4d4(0x0), v4d4(0x0)

    Begin block 0x4d8
    prev=[0x4cd], succ=[0x16530]
    =================================
    0x4d9: v4d9(0x16530) = CONST 
    0x4dc: v4dc(0x4) = CONST 
    0x4de: v4de = CALLDATALOAD v4dc(0x4)
    0x4df: v4df(0xefd) = CONST 
    0x4e2: v4e2_0 = CALLPRIVATE v4df(0xefd), v4de, v4d9(0x16530)

    Begin block 0x16530
    prev=[0x4d8], succ=[]
    =================================
    0x16531: v16531(0x40) = CONST 
    0x16533: v16533 = MLOAD v16531(0x40)
    0x16535: v16535 = ISZERO v4e2_0
    0x16536: v16536 = ISZERO v16535
    0x16538: MSTORE v16533, v16536
    0x16539: v16539(0x20) = CONST 
    0x1653b: v1653b = ADD v16539(0x20), v16533
    0x1653c: v1653c(0x40) = CONST 
    0x1653e: v1653e = MLOAD v1653c(0x40)
    0x16541: v16541 = SUB v1653b, v1653e
    0x16543: RETURN v1653e, v16541

}

function superMint(address,uint256)() public {
    Begin block 0x4e3
    prev=[], succ=[0x4ea, 0x4ee]
    =================================
    0x4e4: v4e4 = CALLVALUE 
    0x4e5: v4e5 = ISZERO v4e4
    0x4e6: v4e6(0x4ee) = CONST 
    0x4e9: JUMPI v4e6(0x4ee), v4e5

    Begin block 0x4ea
    prev=[0x4e3], succ=[]
    =================================
    0x4ea: v4ea(0x0) = CONST 
    0x4ed: REVERT v4ea(0x0), v4ea(0x0)

    Begin block 0x4ee
    prev=[0x4e3], succ=[0x16563]
    =================================
    0x4ef: v4ef(0x16563) = CONST 
    0x4f2: v4f2(0x1) = CONST 
    0x4f4: v4f4(0xa0) = CONST 
    0x4f6: v4f6(0x2) = CONST 
    0x4f8: v4f8(0x10000000000000000000000000000000000000000) = EXP v4f6(0x2), v4f4(0xa0)
    0x4f9: v4f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f8(0x10000000000000000000000000000000000000000), v4f2(0x1)
    0x4fa: v4fa(0x4) = CONST 
    0x4fc: v4fc = CALLDATALOAD v4fa(0x4)
    0x4fd: v4fd = AND v4fc, v4f9(0xffffffffffffffffffffffffffffffffffffffff)
    0x4fe: v4fe(0x24) = CONST 
    0x500: v500 = CALLDATALOAD v4fe(0x24)
    0x501: v501(0xf50) = CONST 
    0x504: CALLPRIVATE v501(0xf50), v500, v4fd, v4ef(0x16563)

    Begin block 0x16563
    prev=[0x4ee], succ=[]
    =================================
    0x16564: STOP 

}

function 0x505(v505arg0) private {
    Begin block 0x505
    prev=[], succ=[0x50d]
    =================================
    0x506: v506(0x50d) = CONST 
    0x509: v509(0x1269) = CONST 
    0x50c: v50c_0 = CALLPRIVATE v509(0x1269), v506(0x50d)

    Begin block 0x50d
    prev=[0x505], succ=[0x55d, 0x16584]
    =================================
    0x50e: v50e(0x0) = CONST 
    0x511: v511 = SLOAD v50e(0x0)
    0x512: v512(0x1) = CONST 
    0x515: v515(0x1) = CONST 
    0x517: v517 = AND v515(0x1), v511
    0x518: v518 = ISZERO v517
    0x519: v519(0x100) = CONST 
    0x51c: v51c = MUL v519(0x100), v518
    0x51d: v51d = SUB v51c, v512(0x1)
    0x51e: v51e = AND v51d, v511
    0x51f: v51f(0x2) = CONST 
    0x522: v522 = DIV v51e, v51f(0x2)
    0x524: v524(0x1f) = CONST 
    0x526: v526 = ADD v524(0x1f), v522
    0x527: v527(0x20) = CONST 
    0x52b: v52b = DIV v526, v527(0x20)
    0x52c: v52c = MUL v52b, v527(0x20)
    0x52d: v52d(0x20) = CONST 
    0x52f: v52f = ADD v52d(0x20), v52c
    0x530: v530(0x40) = CONST 
    0x532: v532 = MLOAD v530(0x40)
    0x535: v535 = ADD v532, v52f
    0x536: v536(0x40) = CONST 
    0x538: MSTORE v536(0x40), v535
    0x53f: MSTORE v532, v522
    0x540: v540(0x20) = CONST 
    0x542: v542 = ADD v540(0x20), v532
    0x545: v545 = SLOAD v50e(0x0)
    0x546: v546(0x1) = CONST 
    0x549: v549(0x1) = CONST 
    0x54b: v54b = AND v549(0x1), v545
    0x54c: v54c = ISZERO v54b
    0x54d: v54d(0x100) = CONST 
    0x550: v550 = MUL v54d(0x100), v54c
    0x551: v551 = SUB v550, v546(0x1)
    0x552: v552 = AND v551, v545
    0x553: v553(0x2) = CONST 
    0x556: v556 = DIV v552, v553(0x2)
    0x558: v558 = ISZERO v556
    0x559: v559(0x16584) = CONST 
    0x55c: JUMPI v559(0x16584), v558

    Begin block 0x55d
    prev=[0x50d], succ=[0x565, 0x5780x505]
    =================================
    0x55e: v55e(0x1f) = CONST 
    0x560: v560 = LT v55e(0x1f), v556
    0x561: v561(0x578) = CONST 
    0x564: JUMPI v561(0x578), v560

    Begin block 0x565
    prev=[0x55d], succ=[0x1b905]
    =================================
    0x565: v565(0x100) = CONST 
    0x56a: v56a = SLOAD v50e(0x0)
    0x56b: v56b = DIV v56a, v565(0x100)
    0x56c: v56c = MUL v56b, v565(0x100)
    0x56e: MSTORE v542, v56c
    0x570: v570(0x20) = CONST 
    0x572: v572 = ADD v570(0x20), v542
    0x574: v574(0x1b905) = CONST 
    0x577: JUMP v574(0x1b905)

    Begin block 0x1b905
    prev=[0x565], succ=[0x4d0f8]
    =================================
    0x20c46: v20c46(0x4d0f8) = CONST 
    0x20c66: JUMP v20c46(0x4d0f8)

    Begin block 0x4d0f8
    prev=[0x1b905], succ=[]
    =================================
    0x4d0fa: RETURNPRIVATE v505arg0, v532

    Begin block 0x5780x505
    prev=[0x55d], succ=[0x5860x505]
    =================================
    0x57a0x505: v50557a = ADD v542, v556
    0x57d0x505: v50557d(0x0) = CONST 
    0x57f0x505: MSTORE v50557d(0x0), v50e(0x0)
    0x5800x505: v505580(0x20) = CONST 
    0x5820x505: v505582(0x0) = CONST 
    0x5840x505: v505584 = SHA3 v505582(0x0), v505580(0x20)
    0x44e40x505: v50544e4(0x586) = CONST 
    0x45040x505: JUMP v50544e4(0x586)

    Begin block 0x5860x505
    prev=[0x5860x505, 0x5780x505], succ=[0x5860x505, 0x59a0x505]
    =================================
    0x5860x505_0x0: v586505_0 = PHI v542, v505592
    0x5860x505_0x1: v586505_1 = PHI v50558e, v505584
    0x5880x505: v505588 = SLOAD v586505_1
    0x58a0x505: MSTORE v586505_0, v505588
    0x58c0x505: v50558c(0x1) = CONST 
    0x58e0x505: v50558e = ADD v50558c(0x1), v586505_1
    0x5900x505: v505590(0x20) = CONST 
    0x5920x505: v505592 = ADD v505590(0x20), v586505_0
    0x5950x505: v505595 = GT v50557a, v505592
    0x5960x505: v505596(0x586) = CONST 
    0x5990x505: JUMPI v505596(0x586), v505595

    Begin block 0x59a0x505
    prev=[0x5860x505], succ=[0x47c3d0x505]
    =================================
    0x59c0x505: v50559c = SUB v505592, v50557a
    0x59d0x505: v50559d(0x1f) = CONST 
    0x59f0x505: v50559f = AND v50559d(0x1f), v50559c
    0x5a10x505: v5055a1 = ADD v50557a, v50559f
    0x4ee40x505: v5054ee4(0x47c3d) = CONST 
    0x4f040x505: JUMP v5054ee4(0x47c3d)

    Begin block 0x47c3d0x505
    prev=[0x59a0x505], succ=[0x4d13e0x505]
    =================================
    0x4cf7e0x505: v5054cf7e(0x4d13e) = CONST 
    0x4cf9e0x505: JUMP v5054cf7e(0x4d13e)

    Begin block 0x4d13e0x505
    prev=[0x47c3d0x505], succ=[]
    =================================
    0x4d1400x505: RETURNPRIVATE v505arg0, v532

    Begin block 0x16584
    prev=[0x50d], succ=[0x4d0d6]
    =================================
    0x1b8c5: v1b8c5(0x4d0d6) = CONST 
    0x1b8e5: JUMP v1b8c5(0x4d0d6)

    Begin block 0x4d0d6
    prev=[0x16584], succ=[]
    =================================
    0x4d0d8: RETURNPRIVATE v505arg0, v532

}

function 0x643(v643arg0, v643arg1) private {
    Begin block 0x643
    prev=[], succ=[0x664, 0x668]
    =================================
    0x644: v644(0x1) = CONST 
    0x646: v646(0xa0) = CONST 
    0x648: v648(0x2) = CONST 
    0x64a: v64a(0x10000000000000000000000000000000000000000) = EXP v648(0x2), v646(0xa0)
    0x64b: v64b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64a(0x10000000000000000000000000000000000000000), v644(0x1)
    0x64c: v64c = CALLER 
    0x64d: v64d = AND v64c, v64b(0xffffffffffffffffffffffffffffffffffffffff)
    0x64e: v64e(0x0) = CONST 
    0x652: MSTORE v64e(0x0), v64d
    0x653: v653(0x7) = CONST 
    0x655: v655(0x20) = CONST 
    0x657: MSTORE v655(0x20), v653(0x7)
    0x658: v658(0x40) = CONST 
    0x65b: v65b = SHA3 v64e(0x0), v658(0x40)
    0x65c: v65c = SLOAD v65b
    0x65d: v65d(0x63) = CONST 
    0x65f: v65f = EQ v65d(0x63), v65c
    0x660: v660(0x668) = CONST 
    0x663: JUMPI v660(0x668), v65f

    Begin block 0x664
    prev=[0x643], succ=[]
    =================================
    0x664: v664(0x0) = CONST 
    0x667: REVERT v664(0x0), v664(0x0)

    Begin block 0x668
    prev=[0x643], succ=[0x689, 0x68d]
    =================================
    0x669: v669(0x1) = CONST 
    0x66b: v66b(0xa0) = CONST 
    0x66d: v66d(0x2) = CONST 
    0x66f: v66f(0x10000000000000000000000000000000000000000) = EXP v66d(0x2), v66b(0xa0)
    0x670: v670(0xffffffffffffffffffffffffffffffffffffffff) = SUB v66f(0x10000000000000000000000000000000000000000), v669(0x1)
    0x671: v671 = CALLER 
    0x672: v672 = AND v671, v670(0xffffffffffffffffffffffffffffffffffffffff)
    0x673: v673(0x0) = CONST 
    0x677: MSTORE v673(0x0), v672
    0x678: v678(0x9) = CONST 
    0x67a: v67a(0x20) = CONST 
    0x67c: MSTORE v67a(0x20), v678(0x9)
    0x67d: v67d(0x40) = CONST 
    0x680: v680 = SHA3 v673(0x0), v67d(0x40)
    0x681: v681 = SLOAD v680
    0x682: v682 = TIMESTAMP 
    0x683: v683 = LT v682, v681
    0x684: v684 = ISZERO v683
    0x685: v685(0x68d) = CONST 
    0x688: JUMPI v685(0x68d), v684

    Begin block 0x689
    prev=[0x668], succ=[]
    =================================
    0x689: v689(0x0) = CONST 
    0x68c: REVERT v689(0x0), v689(0x0)

    Begin block 0x68d
    prev=[0x668], succ=[0x10dc]
    =================================
    0x68e: v68e(0x20c86) = CONST 
    0x692: v692(0x10dc) = CONST 
    0x695: JUMP v692(0x10dc)

    Begin block 0x10dc
    prev=[0x68d], succ=[0x20c86]
    =================================
    0x10dd: v10dd(0x4) = CONST 
    0x10df: SSTORE v10dd(0x4), v643arg0
    0x10e0: v10e0(0x1) = CONST 
    0x10e3: JUMP v68e(0x20c86)

    Begin block 0x20c86
    prev=[0x10dc], succ=[0x4d11a]
    =================================
    0x268d4: v268d4(0x4d11a) = CONST 
    0x268f4: JUMP v268d4(0x4d11a)

    Begin block 0x4d11a
    prev=[0x20c86], succ=[]
    =================================
    0x4d11e: RETURNPRIVATE v643arg1, v10e0(0x1)

}

function 0x69e(v69earg0, v69earg1, v69earg2, v69earg3) private {
    Begin block 0x69e
    prev=[], succ=[0x6c1, 0x6c5]
    =================================
    0x69f: v69f(0x1) = CONST 
    0x6a1: v6a1(0xa0) = CONST 
    0x6a3: v6a3(0x2) = CONST 
    0x6a5: v6a5(0x10000000000000000000000000000000000000000) = EXP v6a3(0x2), v6a1(0xa0)
    0x6a6: v6a6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a5(0x10000000000000000000000000000000000000000), v69f(0x1)
    0x6a7: v6a7 = CALLER 
    0x6a8: v6a8 = AND v6a7, v6a6(0xffffffffffffffffffffffffffffffffffffffff)
    0x6a9: v6a9(0x0) = CONST 
    0x6ad: MSTORE v6a9(0x0), v6a8
    0x6ae: v6ae(0x7) = CONST 
    0x6b0: v6b0(0x20) = CONST 
    0x6b2: MSTORE v6b0(0x20), v6ae(0x7)
    0x6b3: v6b3(0x40) = CONST 
    0x6b6: v6b6 = SHA3 v6a9(0x0), v6b3(0x40)
    0x6b7: v6b7 = SLOAD v6b6
    0x6ba: v6ba(0x63) = CONST 
    0x6bc: v6bc = EQ v6ba(0x63), v6b7
    0x6bd: v6bd(0x6c5) = CONST 
    0x6c0: JUMPI v6bd(0x6c5), v6bc

    Begin block 0x6c1
    prev=[0x69e], succ=[]
    =================================
    0x6c1: v6c1(0x0) = CONST 
    0x6c4: REVERT v6c1(0x0), v6c1(0x0)

    Begin block 0x6c5
    prev=[0x69e], succ=[0x6e6, 0x6ea]
    =================================
    0x6c6: v6c6(0x1) = CONST 
    0x6c8: v6c8(0xa0) = CONST 
    0x6ca: v6ca(0x2) = CONST 
    0x6cc: v6cc(0x10000000000000000000000000000000000000000) = EXP v6ca(0x2), v6c8(0xa0)
    0x6cd: v6cd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6cc(0x10000000000000000000000000000000000000000), v6c6(0x1)
    0x6ce: v6ce = CALLER 
    0x6cf: v6cf = AND v6ce, v6cd(0xffffffffffffffffffffffffffffffffffffffff)
    0x6d0: v6d0(0x0) = CONST 
    0x6d4: MSTORE v6d0(0x0), v6cf
    0x6d5: v6d5(0x9) = CONST 
    0x6d7: v6d7(0x20) = CONST 
    0x6d9: MSTORE v6d7(0x20), v6d5(0x9)
    0x6da: v6da(0x40) = CONST 
    0x6dd: v6dd = SHA3 v6d0(0x0), v6da(0x40)
    0x6de: v6de = SLOAD v6dd
    0x6df: v6df = TIMESTAMP 
    0x6e0: v6e0 = LT v6df, v6de
    0x6e1: v6e1 = ISZERO v6e0
    0x6e2: v6e2(0x6ea) = CONST 
    0x6e5: JUMPI v6e2(0x6ea), v6e1

    Begin block 0x6e6
    prev=[0x6c5], succ=[]
    =================================
    0x6e6: v6e6(0x0) = CONST 
    0x6e9: REVERT v6e6(0x0), v6e6(0x0)

    Begin block 0x6ea
    prev=[0x6c5], succ=[0x6fa, 0x6fe]
    =================================
    0x6eb: v6eb(0xa) = CONST 
    0x6ed: v6ed = SLOAD v6eb(0xa)
    0x6ee: v6ee(0xff) = CONST 
    0x6f0: v6f0 = AND v6ee(0xff), v6ed
    0x6f1: v6f1 = ISZERO v6f0
    0x6f2: v6f2 = ISZERO v6f1
    0x6f3: v6f3(0x1) = CONST 
    0x6f5: v6f5 = EQ v6f3(0x1), v6f2
    0x6f6: v6f6(0x6fe) = CONST 
    0x6f9: JUMPI v6f6(0x6fe), v6f5

    Begin block 0x6fa
    prev=[0x6ea], succ=[]
    =================================
    0x6fa: v6fa(0x0) = CONST 
    0x6fd: REVERT v6fa(0x0), v6fa(0x0)

    Begin block 0x6fe
    prev=[0x6ea], succ=[0x706]
    =================================
    0x6ff: v6ff(0x706) = CONST 
    0x702: v702(0x842) = CONST 
    0x705: v705_0 = CALLPRIVATE v702(0x842), v6ff(0x706)

    Begin block 0x706
    prev=[0x6fe], succ=[0x710]
    =================================
    0x709: v709(0x710) = CONST 
    0x70c: v70c(0x10e4) = CONST 
    0x70f: v70f_0 = CALLPRIVATE v70c(0x10e4), v709(0x710)

    Begin block 0x710
    prev=[0x706], succ=[0x71b, 0x71f]
    =================================
    0x715: v715 = LT v705_0, v70f_0
    0x716: v716 = ISZERO v715
    0x717: v717(0x71f) = CONST 
    0x71a: JUMPI v717(0x71f), v716

    Begin block 0x71b
    prev=[0x710], succ=[]
    =================================
    0x71b: v71b(0x0) = CONST 
    0x71e: REVERT v71b(0x0), v71b(0x0)

    Begin block 0x71f
    prev=[0x710], succ=[0x729]
    =================================
    0x720: v720(0x729) = CONST 
    0x725: v725(0xf50) = CONST 
    0x728: CALLPRIVATE v725(0xf50), v69earg1, v69earg2, v720(0x729)

    Begin block 0x729
    prev=[0x71f], succ=[0x733]
    =================================
    0x72a: v72a(0x733) = CONST 
    0x72f: v72f(0x9d9) = CONST 
    0x732: v732_0 = CALLPRIVATE v72f(0x9d9), v69earg0, v69earg2, v72a(0x733)

    Begin block 0x733
    prev=[0x729], succ=[]
    =================================
    0x73a: RETURNPRIVATE v69earg3

}

function 0x73b(v73barg0, v73barg1) private {
    Begin block 0x73b
    prev=[], succ=[0x75c, 0x760]
    =================================
    0x73c: v73c(0x1) = CONST 
    0x73e: v73e(0xa0) = CONST 
    0x740: v740(0x2) = CONST 
    0x742: v742(0x10000000000000000000000000000000000000000) = EXP v740(0x2), v73e(0xa0)
    0x743: v743(0xffffffffffffffffffffffffffffffffffffffff) = SUB v742(0x10000000000000000000000000000000000000000), v73c(0x1)
    0x744: v744 = CALLER 
    0x745: v745 = AND v744, v743(0xffffffffffffffffffffffffffffffffffffffff)
    0x746: v746(0x0) = CONST 
    0x74a: MSTORE v746(0x0), v745
    0x74b: v74b(0x7) = CONST 
    0x74d: v74d(0x20) = CONST 
    0x74f: MSTORE v74d(0x20), v74b(0x7)
    0x750: v750(0x40) = CONST 
    0x753: v753 = SHA3 v746(0x0), v750(0x40)
    0x754: v754 = SLOAD v753
    0x755: v755(0x63) = CONST 
    0x757: v757 = EQ v755(0x63), v754
    0x758: v758(0x760) = CONST 
    0x75b: JUMPI v758(0x760), v757

    Begin block 0x75c
    prev=[0x73b], succ=[]
    =================================
    0x75c: v75c(0x0) = CONST 
    0x75f: REVERT v75c(0x0), v75c(0x0)

    Begin block 0x760
    prev=[0x73b], succ=[0x781, 0x785]
    =================================
    0x761: v761(0x1) = CONST 
    0x763: v763(0xa0) = CONST 
    0x765: v765(0x2) = CONST 
    0x767: v767(0x10000000000000000000000000000000000000000) = EXP v765(0x2), v763(0xa0)
    0x768: v768(0xffffffffffffffffffffffffffffffffffffffff) = SUB v767(0x10000000000000000000000000000000000000000), v761(0x1)
    0x769: v769 = CALLER 
    0x76a: v76a = AND v769, v768(0xffffffffffffffffffffffffffffffffffffffff)
    0x76b: v76b(0x0) = CONST 
    0x76f: MSTORE v76b(0x0), v76a
    0x770: v770(0x9) = CONST 
    0x772: v772(0x20) = CONST 
    0x774: MSTORE v772(0x20), v770(0x9)
    0x775: v775(0x40) = CONST 
    0x778: v778 = SHA3 v76b(0x0), v775(0x40)
    0x779: v779 = SLOAD v778
    0x77a: v77a = TIMESTAMP 
    0x77b: v77b = LT v77a, v779
    0x77c: v77c = ISZERO v77b
    0x77d: v77d(0x785) = CONST 
    0x780: JUMPI v77d(0x785), v77c

    Begin block 0x781
    prev=[0x760], succ=[]
    =================================
    0x781: v781(0x0) = CONST 
    0x784: REVERT v781(0x0), v781(0x0)

    Begin block 0x785
    prev=[0x760], succ=[0x796, 0x79a]
    =================================
    0x786: v786(0x1) = CONST 
    0x788: v788(0xa0) = CONST 
    0x78a: v78a(0x2) = CONST 
    0x78c: v78c(0x10000000000000000000000000000000000000000) = EXP v78a(0x2), v788(0xa0)
    0x78d: v78d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v78c(0x10000000000000000000000000000000000000000), v786(0x1)
    0x78f: v78f = AND v73barg0, v78d(0xffffffffffffffffffffffffffffffffffffffff)
    0x790: v790 = ISZERO v78f
    0x791: v791 = ISZERO v790
    0x792: v792(0x79a) = CONST 
    0x795: JUMPI v792(0x79a), v791

    Begin block 0x796
    prev=[0x785], succ=[]
    =================================
    0x796: v796(0x0) = CONST 
    0x799: REVERT v796(0x0), v796(0x0)

    Begin block 0x79a
    prev=[0x785], succ=[0x7a6, 0x7aa]
    =================================
    0x79b: v79b(0x8) = CONST 
    0x79d: v79d = SLOAD v79b(0x8)
    0x79e: v79e(0x1) = CONST 
    0x7a1: v7a1 = GT v79d, v79e(0x1)
    0x7a2: v7a2(0x7aa) = CONST 
    0x7a5: JUMPI v7a2(0x7aa), v7a1

    Begin block 0x7a6
    prev=[0x79a], succ=[]
    =================================
    0x7a6: v7a6(0x0) = CONST 
    0x7a9: REVERT v7a6(0x0), v7a6(0x0)

    Begin block 0x7aa
    prev=[0x79a], succ=[0x7c7]
    =================================
    0x7ac: v7ac(0x1) = CONST 
    0x7ae: v7ae(0xa0) = CONST 
    0x7b0: v7b0(0x2) = CONST 
    0x7b2: v7b2(0x10000000000000000000000000000000000000000) = EXP v7b0(0x2), v7ae(0xa0)
    0x7b3: v7b3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7b2(0x10000000000000000000000000000000000000000), v7ac(0x1)
    0x7b5: v7b5 = AND v73barg0, v7b3(0xffffffffffffffffffffffffffffffffffffffff)
    0x7b6: v7b6(0x0) = CONST 
    0x7ba: MSTORE v7b6(0x0), v7b5
    0x7bb: v7bb(0x7) = CONST 
    0x7bd: v7bd(0x20) = CONST 
    0x7bf: MSTORE v7bd(0x20), v7bb(0x7)
    0x7c0: v7c0(0x40) = CONST 
    0x7c3: v7c3 = SHA3 v7b6(0x0), v7c0(0x40)
    0x7c6: SSTORE v7c3, v7b6(0x0)
    0x6ce4: v6ce4(0x7c7) = CONST 
    0x6d04: JUMP v6ce4(0x7c7)

    Begin block 0x7c7
    prev=[0x7aa, 0x836], succ=[0x7d1, 0x26914]
    =================================
    0x7c7_0x0: v7c7_0 = PHI v7b6(0x0), v839
    0x7c8: v7c8(0x8) = CONST 
    0x7ca: v7ca = SLOAD v7c8(0x8)
    0x7cc: v7cc = EQ v7c7_0, v7ca
    0x7cd: v7cd(0x26914) = CONST 
    0x7d0: JUMPI v7cd(0x26914), v7cc

    Begin block 0x7d1
    prev=[0x7c7], succ=[0x7dd, 0x7de]
    =================================
    0x7d1: v7d1(0x8) = CONST 
    0x7d1_0x0: v7d1_0 = PHI v7b6(0x0), v839
    0x7d4: v7d4 = SLOAD v7d1(0x8)
    0x7d8: v7d8 = LT v7d1_0, v7d4
    0x7d9: v7d9(0x7de) = CONST 
    0x7dc: JUMPI v7d9(0x7de), v7d8

    Begin block 0x7dd
    prev=[0x7d1], succ=[]
    =================================
    0x7dd: THROW 

    Begin block 0x7de
    prev=[0x7d1], succ=[0x7fe, 0x836]
    =================================
    0x7de_0x0: v7de_0 = PHI v7b6(0x0), v839
    0x7df: v7df(0x0) = CONST 
    0x7e3: MSTORE v7df(0x0), v7d1(0x8)
    0x7e4: v7e4(0x20) = CONST 
    0x7e8: v7e8 = SHA3 v7df(0x0), v7e4(0x20)
    0x7e9: v7e9 = ADD v7e8, v7de_0
    0x7ea: v7ea = SLOAD v7e9
    0x7eb: v7eb(0x1) = CONST 
    0x7ed: v7ed(0xa0) = CONST 
    0x7ef: v7ef(0x2) = CONST 
    0x7f1: v7f1(0x10000000000000000000000000000000000000000) = EXP v7ef(0x2), v7ed(0xa0)
    0x7f2: v7f2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7f1(0x10000000000000000000000000000000000000000), v7eb(0x1)
    0x7f5: v7f5 = AND v7f2(0xffffffffffffffffffffffffffffffffffffffff), v73barg0
    0x7f7: v7f7 = AND v7ea, v7f2(0xffffffffffffffffffffffffffffffffffffffff)
    0x7f8: v7f8 = EQ v7f7, v7f5
    0x7f9: v7f9 = ISZERO v7f8
    0x7fa: v7fa(0x836) = CONST 
    0x7fd: JUMPI v7fa(0x836), v7f9

    Begin block 0x7fe
    prev=[0x7de], succ=[0x80a, 0x80b]
    =================================
    0x7fe: v7fe(0x8) = CONST 
    0x7fe_0x0: v7fe_0 = PHI v7b6(0x0), v839
    0x801: v801 = SLOAD v7fe(0x8)
    0x805: v805 = LT v7fe_0, v801
    0x806: v806(0x80b) = CONST 
    0x809: JUMPI v806(0x80b), v805

    Begin block 0x80a
    prev=[0x7fe], succ=[]
    =================================
    0x80a: THROW 

    Begin block 0x80b
    prev=[0x7fe], succ=[0x26937]
    =================================
    0x80b_0x0: v80b_0 = PHI v7b6(0x0), v839
    0x80c: v80c(0x0) = CONST 
    0x810: MSTORE v80c(0x0), v7fe(0x8)
    0x811: v811(0x20) = CONST 
    0x815: v815 = SHA3 v80c(0x0), v811(0x20)
    0x816: v816 = ADD v815, v80b_0
    0x818: v818 = SLOAD v816
    0x819: v819(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82e: v82e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v819(0xffffffffffffffffffffffffffffffffffffffff)
    0x82f: v82f = AND v82e(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v818
    0x831: SSTORE v816, v82f
    0x832: v832(0x26937) = CONST 
    0x835: JUMP v832(0x26937)

    Begin block 0x26937
    prev=[0x80b], succ=[]
    =================================
    0x2693a: RETURNPRIVATE v73barg1

    Begin block 0x836
    prev=[0x7de], succ=[0x7c7]
    =================================
    0x836_0x0: v836_0 = PHI v7b6(0x0), v839
    0x837: v837(0x1) = CONST 
    0x839: v839 = ADD v837(0x1), v836_0
    0x83a: v83a(0x7c7) = CONST 
    0x83d: JUMP v83a(0x7c7)

    Begin block 0x26914
    prev=[0x7c7], succ=[]
    =================================
    0x26917: RETURNPRIVATE v73barg1

}

function 0x842(v842arg0) private {
    Begin block 0x842
    prev=[], succ=[]
    =================================
    0x843: v843(0x3) = CONST 
    0x845: v845 = SLOAD v843(0x3)
    0x847: RETURNPRIVATE v842arg0, v845

}

function 0x9d9(v9d9arg0, v9d9arg1, v9d9arg2) private {
    Begin block 0x9d9
    prev=[], succ=[0x9fa, 0x9fe]
    =================================
    0x9da: v9da(0x1) = CONST 
    0x9dc: v9dc(0xa0) = CONST 
    0x9de: v9de(0x2) = CONST 
    0x9e0: v9e0(0x10000000000000000000000000000000000000000) = EXP v9de(0x2), v9dc(0xa0)
    0x9e1: v9e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9e0(0x10000000000000000000000000000000000000000), v9da(0x1)
    0x9e2: v9e2 = CALLER 
    0x9e3: v9e3 = AND v9e2, v9e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x9e4: v9e4(0x0) = CONST 
    0x9e8: MSTORE v9e4(0x0), v9e3
    0x9e9: v9e9(0x7) = CONST 
    0x9eb: v9eb(0x20) = CONST 
    0x9ed: MSTORE v9eb(0x20), v9e9(0x7)
    0x9ee: v9ee(0x40) = CONST 
    0x9f1: v9f1 = SHA3 v9e4(0x0), v9ee(0x40)
    0x9f2: v9f2 = SLOAD v9f1
    0x9f3: v9f3(0x63) = CONST 
    0x9f5: v9f5 = EQ v9f3(0x63), v9f2
    0x9f6: v9f6(0x9fe) = CONST 
    0x9f9: JUMPI v9f6(0x9fe), v9f5

    Begin block 0x9fa
    prev=[0x9d9], succ=[]
    =================================
    0x9fa: v9fa(0x0) = CONST 
    0x9fd: REVERT v9fa(0x0), v9fa(0x0)

    Begin block 0x9fe
    prev=[0x9d9], succ=[0xa1f, 0xa23]
    =================================
    0x9ff: v9ff(0x1) = CONST 
    0xa01: va01(0xa0) = CONST 
    0xa03: va03(0x2) = CONST 
    0xa05: va05(0x10000000000000000000000000000000000000000) = EXP va03(0x2), va01(0xa0)
    0xa06: va06(0xffffffffffffffffffffffffffffffffffffffff) = SUB va05(0x10000000000000000000000000000000000000000), v9ff(0x1)
    0xa07: va07 = CALLER 
    0xa08: va08 = AND va07, va06(0xffffffffffffffffffffffffffffffffffffffff)
    0xa09: va09(0x0) = CONST 
    0xa0d: MSTORE va09(0x0), va08
    0xa0e: va0e(0x9) = CONST 
    0xa10: va10(0x20) = CONST 
    0xa12: MSTORE va10(0x20), va0e(0x9)
    0xa13: va13(0x40) = CONST 
    0xa16: va16 = SHA3 va09(0x0), va13(0x40)
    0xa17: va17 = SLOAD va16
    0xa18: va18 = TIMESTAMP 
    0xa19: va19 = LT va18, va17
    0xa1a: va1a = ISZERO va19
    0xa1b: va1b(0xa23) = CONST 
    0xa1e: JUMPI va1b(0xa23), va1a

    Begin block 0xa1f
    prev=[0x9fe], succ=[]
    =================================
    0xa1f: va1f(0x0) = CONST 
    0xa22: REVERT va1f(0x0), va1f(0x0)

    Begin block 0xa23
    prev=[0x9fe], succ=[0xa34, 0xa38]
    =================================
    0xa24: va24(0x1) = CONST 
    0xa26: va26(0xa0) = CONST 
    0xa28: va28(0x2) = CONST 
    0xa2a: va2a(0x10000000000000000000000000000000000000000) = EXP va28(0x2), va26(0xa0)
    0xa2b: va2b(0xffffffffffffffffffffffffffffffffffffffff) = SUB va2a(0x10000000000000000000000000000000000000000), va24(0x1)
    0xa2d: va2d = AND v9d9arg1, va2b(0xffffffffffffffffffffffffffffffffffffffff)
    0xa2e: va2e = ISZERO va2d
    0xa2f: va2f = ISZERO va2e
    0xa30: va30(0xa38) = CONST 
    0xa33: JUMPI va30(0xa38), va2f

    Begin block 0xa34
    prev=[0xa23], succ=[]
    =================================
    0xa34: va34(0x0) = CONST 
    0xa37: REVERT va34(0x0), va34(0x0)

    Begin block 0xa38
    prev=[0xa23], succ=[]
    =================================
    0xa39: va39(0x1) = CONST 
    0xa3b: va3b(0xa0) = CONST 
    0xa3d: va3d(0x2) = CONST 
    0xa3f: va3f(0x10000000000000000000000000000000000000000) = EXP va3d(0x2), va3b(0xa0)
    0xa40: va40(0xffffffffffffffffffffffffffffffffffffffff) = SUB va3f(0x10000000000000000000000000000000000000000), va39(0x1)
    0xa43: va43 = AND v9d9arg1, va40(0xffffffffffffffffffffffffffffffffffffffff)
    0xa44: va44(0x0) = CONST 
    0xa48: MSTORE va44(0x0), va43
    0xa49: va49(0x9) = CONST 
    0xa4b: va4b(0x20) = CONST 
    0xa4d: MSTORE va4b(0x20), va49(0x9)
    0xa4e: va4e(0x40) = CONST 
    0xa51: va51 = SHA3 va44(0x0), va4e(0x40)
    0xa52: SSTORE va51, v9d9arg0
    0xa54: RETURNPRIVATE v9d9arg2, v9e4(0x0)

}

function 0xb1b(vb1barg0, vb1barg1) private {
    Begin block 0xb1b
    prev=[], succ=[]
    =================================
    0xb1c: vb1c(0x1) = CONST 
    0xb1e: vb1e(0xa0) = CONST 
    0xb20: vb20(0x2) = CONST 
    0xb22: vb22(0x10000000000000000000000000000000000000000) = EXP vb20(0x2), vb1e(0xa0)
    0xb23: vb23(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb22(0x10000000000000000000000000000000000000000), vb1c(0x1)
    0xb24: vb24 = AND vb23(0xffffffffffffffffffffffffffffffffffffffff), vb1barg0
    0xb25: vb25(0x0) = CONST 
    0xb29: MSTORE vb25(0x0), vb24
    0xb2a: vb2a(0x5) = CONST 
    0xb2c: vb2c(0x20) = CONST 
    0xb2e: MSTORE vb2c(0x20), vb2a(0x5)
    0xb2f: vb2f(0x40) = CONST 
    0xb32: vb32 = SHA3 vb25(0x0), vb2f(0x40)
    0xb33: vb33 = SLOAD vb32
    0xb35: RETURNPRIVATE vb1barg1, vb33

}

function 0xb36(vb36arg0) private {
    Begin block 0xb36
    prev=[], succ=[0xb3e]
    =================================
    0xb37: vb37(0xb3e) = CONST 
    0xb3a: vb3a(0x1269) = CONST 
    0xb3d: vb3d_0 = CALLPRIVATE vb3a(0x1269), vb37(0xb3e)

    Begin block 0xb3e
    prev=[0xb36], succ=[0xb8e, 0x269b0]
    =================================
    0xb3f: vb3f(0x1) = CONST 
    0xb42: vb42 = SLOAD vb3f(0x1)
    0xb43: vb43(0x1) = CONST 
    0xb46: vb46(0x1) = CONST 
    0xb48: vb48 = AND vb46(0x1), vb42
    0xb49: vb49 = ISZERO vb48
    0xb4a: vb4a(0x100) = CONST 
    0xb4d: vb4d = MUL vb4a(0x100), vb49
    0xb4e: vb4e = SUB vb4d, vb43(0x1)
    0xb4f: vb4f = AND vb4e, vb42
    0xb50: vb50(0x2) = CONST 
    0xb53: vb53 = DIV vb4f, vb50(0x2)
    0xb55: vb55(0x1f) = CONST 
    0xb57: vb57 = ADD vb55(0x1f), vb53
    0xb58: vb58(0x20) = CONST 
    0xb5c: vb5c = DIV vb57, vb58(0x20)
    0xb5d: vb5d = MUL vb5c, vb58(0x20)
    0xb5e: vb5e(0x20) = CONST 
    0xb60: vb60 = ADD vb5e(0x20), vb5d
    0xb61: vb61(0x40) = CONST 
    0xb63: vb63 = MLOAD vb61(0x40)
    0xb66: vb66 = ADD vb63, vb60
    0xb67: vb67(0x40) = CONST 
    0xb69: MSTORE vb67(0x40), vb66
    0xb70: MSTORE vb63, vb53
    0xb71: vb71(0x20) = CONST 
    0xb73: vb73 = ADD vb71(0x20), vb63
    0xb76: vb76 = SLOAD vb3f(0x1)
    0xb77: vb77(0x1) = CONST 
    0xb7a: vb7a(0x1) = CONST 
    0xb7c: vb7c = AND vb7a(0x1), vb76
    0xb7d: vb7d = ISZERO vb7c
    0xb7e: vb7e(0x100) = CONST 
    0xb81: vb81 = MUL vb7e(0x100), vb7d
    0xb82: vb82 = SUB vb81, vb77(0x1)
    0xb83: vb83 = AND vb82, vb76
    0xb84: vb84(0x2) = CONST 
    0xb87: vb87 = DIV vb83, vb84(0x2)
    0xb89: vb89 = ISZERO vb87
    0xb8a: vb8a(0x269b0) = CONST 
    0xb8d: JUMPI vb8a(0x269b0), vb89

    Begin block 0xb8e
    prev=[0xb3e], succ=[0xb96, 0x5780xb36]
    =================================
    0xb8f: vb8f(0x1f) = CONST 
    0xb91: vb91 = LT vb8f(0x1f), vb87
    0xb92: vb92(0x578) = CONST 
    0xb95: JUMPI vb92(0x578), vb91

    Begin block 0xb96
    prev=[0xb8e], succ=[0x2bd31]
    =================================
    0xb96: vb96(0x100) = CONST 
    0xb9b: vb9b = SLOAD vb3f(0x1)
    0xb9c: vb9c = DIV vb9b, vb96(0x100)
    0xb9d: vb9d = MUL vb9c, vb96(0x100)
    0xb9f: MSTORE vb73, vb9d
    0xba1: vba1(0x20) = CONST 
    0xba3: vba3 = ADD vba1(0x20), vb73
    0xba5: vba5(0x2bd31) = CONST 
    0xba8: JUMP vba5(0x2bd31)

    Begin block 0x2bd31
    prev=[0xb96], succ=[0x4d026]
    =================================
    0x31072: v31072(0x4d026) = CONST 
    0x31092: JUMP v31072(0x4d026)

    Begin block 0x4d026
    prev=[0x2bd31], succ=[]
    =================================
    0x4d028: RETURNPRIVATE vb36arg0, vb63

    Begin block 0x5780xb36
    prev=[0xb8e], succ=[0x5860xb36]
    =================================
    0x57a0xb36: vb3657a = ADD vb73, vb87
    0x57d0xb36: vb3657d(0x0) = CONST 
    0x57f0xb36: MSTORE vb3657d(0x0), vb3f(0x1)
    0x5800xb36: vb36580(0x20) = CONST 
    0x5820xb36: vb36582(0x0) = CONST 
    0x5840xb36: vb36584 = SHA3 vb36582(0x0), vb36580(0x20)
    0x44e40xb36: vb3644e4(0x586) = CONST 
    0x45040xb36: JUMP vb3644e4(0x586)

    Begin block 0x5860xb36
    prev=[0x5780xb36, 0x5860xb36], succ=[0x5860xb36, 0x59a0xb36]
    =================================
    0x5860xb36_0x0: v586b36_0 = PHI vb73, vb36592
    0x5860xb36_0x1: v586b36_1 = PHI vb3658e, vb36584
    0x5880xb36: vb36588 = SLOAD v586b36_1
    0x58a0xb36: MSTORE v586b36_0, vb36588
    0x58c0xb36: vb3658c(0x1) = CONST 
    0x58e0xb36: vb3658e = ADD vb3658c(0x1), v586b36_1
    0x5900xb36: vb36590(0x20) = CONST 
    0x5920xb36: vb36592 = ADD vb36590(0x20), v586b36_0
    0x5950xb36: vb36595 = GT vb3657a, vb36592
    0x5960xb36: vb36596(0x586) = CONST 
    0x5990xb36: JUMPI vb36596(0x586), vb36595

    Begin block 0x59a0xb36
    prev=[0x5860xb36], succ=[0x47c3d0xb36]
    =================================
    0x59c0xb36: vb3659c = SUB vb36592, vb3657a
    0x59d0xb36: vb3659d(0x1f) = CONST 
    0x59f0xb36: vb3659f = AND vb3659d(0x1f), vb3659c
    0x5a10xb36: vb365a1 = ADD vb3657a, vb3659f
    0x4ee40xb36: vb364ee4(0x47c3d) = CONST 
    0x4f040xb36: JUMP vb364ee4(0x47c3d)

    Begin block 0x47c3d0xb36
    prev=[0x59a0xb36], succ=[0x4d13e0xb36]
    =================================
    0x4cf7e0xb36: vb364cf7e(0x4d13e) = CONST 
    0x4cf9e0xb36: JUMP vb364cf7e(0x4d13e)

    Begin block 0x4d13e0xb36
    prev=[0x47c3d0xb36], succ=[]
    =================================
    0x4d1400xb36: RETURNPRIVATE vb36arg0, vb63

    Begin block 0x269b0
    prev=[0xb3e], succ=[0x4d06c]
    =================================
    0x2bcf1: v2bcf1(0x4d06c) = CONST 
    0x2bd11: JUMP v2bcf1(0x4d06c)

    Begin block 0x4d06c
    prev=[0x269b0], succ=[]
    =================================
    0x4d06e: RETURNPRIVATE vb36arg0, vb63

}

function 0xc7d(vc7darg0) private {
    Begin block 0xc7d
    prev=[], succ=[0xc85]
    =================================
    0xc7e: vc7e(0xc85) = CONST 
    0xc81: vc81(0x1269) = CONST 
    0xc84: vc84_0 = CALLPRIVATE vc81(0x1269), vc7e(0xc85)

    Begin block 0xc85
    prev=[0xc7d], succ=[0xca6, 0xcaa]
    =================================
    0xc86: vc86(0x1) = CONST 
    0xc88: vc88(0xa0) = CONST 
    0xc8a: vc8a(0x2) = CONST 
    0xc8c: vc8c(0x10000000000000000000000000000000000000000) = EXP vc8a(0x2), vc88(0xa0)
    0xc8d: vc8d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc8c(0x10000000000000000000000000000000000000000), vc86(0x1)
    0xc8e: vc8e = CALLER 
    0xc8f: vc8f = AND vc8e, vc8d(0xffffffffffffffffffffffffffffffffffffffff)
    0xc90: vc90(0x0) = CONST 
    0xc94: MSTORE vc90(0x0), vc8f
    0xc95: vc95(0x7) = CONST 
    0xc97: vc97(0x20) = CONST 
    0xc99: MSTORE vc97(0x20), vc95(0x7)
    0xc9a: vc9a(0x40) = CONST 
    0xc9d: vc9d = SHA3 vc90(0x0), vc9a(0x40)
    0xc9e: vc9e = SLOAD vc9d
    0xc9f: vc9f(0x63) = CONST 
    0xca1: vca1 = EQ vc9f(0x63), vc9e
    0xca2: vca2(0xcaa) = CONST 
    0xca5: JUMPI vca2(0xcaa), vca1

    Begin block 0xca6
    prev=[0xc85], succ=[]
    =================================
    0xca6: vca6(0x0) = CONST 
    0xca9: REVERT vca6(0x0), vca6(0x0)

    Begin block 0xcaa
    prev=[0xc85], succ=[0xccb, 0xccf]
    =================================
    0xcab: vcab(0x1) = CONST 
    0xcad: vcad(0xa0) = CONST 
    0xcaf: vcaf(0x2) = CONST 
    0xcb1: vcb1(0x10000000000000000000000000000000000000000) = EXP vcaf(0x2), vcad(0xa0)
    0xcb2: vcb2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcb1(0x10000000000000000000000000000000000000000), vcab(0x1)
    0xcb3: vcb3 = CALLER 
    0xcb4: vcb4 = AND vcb3, vcb2(0xffffffffffffffffffffffffffffffffffffffff)
    0xcb5: vcb5(0x0) = CONST 
    0xcb9: MSTORE vcb5(0x0), vcb4
    0xcba: vcba(0x9) = CONST 
    0xcbc: vcbc(0x20) = CONST 
    0xcbe: MSTORE vcbc(0x20), vcba(0x9)
    0xcbf: vcbf(0x40) = CONST 
    0xcc2: vcc2 = SHA3 vcb5(0x0), vcbf(0x40)
    0xcc3: vcc3 = SLOAD vcc2
    0xcc4: vcc4 = TIMESTAMP 
    0xcc5: vcc5 = LT vcc4, vcc3
    0xcc6: vcc6 = ISZERO vcc5
    0xcc7: vcc7(0xccf) = CONST 
    0xcca: JUMPI vcc7(0xccf), vcc6

    Begin block 0xccb
    prev=[0xcaa], succ=[]
    =================================
    0xccb: vccb(0x0) = CONST 
    0xcce: REVERT vccb(0x0), vccb(0x0)

    Begin block 0xccf
    prev=[0xcaa], succ=[0xcf7, 0x310b2]
    =================================
    0xcd0: vcd0(0x8) = CONST 
    0xcd3: vcd3 = SLOAD vcd0(0x8)
    0xcd5: vcd5(0x20) = CONST 
    0xcd7: vcd7 = MUL vcd5(0x20), vcd3
    0xcd8: vcd8(0x20) = CONST 
    0xcda: vcda = ADD vcd8(0x20), vcd7
    0xcdb: vcdb(0x40) = CONST 
    0xcdd: vcdd = MLOAD vcdb(0x40)
    0xce0: vce0 = ADD vcdd, vcda
    0xce1: vce1(0x40) = CONST 
    0xce3: MSTORE vce1(0x40), vce0
    0xcea: MSTORE vcdd, vcd3
    0xceb: vceb(0x20) = CONST 
    0xced: vced = ADD vceb(0x20), vcdd
    0xcf0: vcf0 = SLOAD vcd0(0x8)
    0xcf2: vcf2 = ISZERO vcf0
    0xcf3: vcf3(0x310b2) = CONST 
    0xcf6: JUMPI vcf3(0x310b2), vcf2

    Begin block 0xcf7
    prev=[0xccf], succ=[0xd07]
    =================================
    0xcf7: vcf7(0x20) = CONST 
    0xcf9: vcf9 = MUL vcf7(0x20), vcf0
    0xcfb: vcfb = ADD vced, vcf9
    0xcfe: vcfe(0x0) = CONST 
    0xd00: MSTORE vcfe(0x0), vcd0(0x8)
    0xd01: vd01(0x20) = CONST 
    0xd03: vd03(0x0) = CONST 
    0xd05: vd05 = SHA3 vd03(0x0), vd01(0x20)
    0x76e4: v76e4(0xd07) = CONST 
    0x7704: JUMP v76e4(0xd07)

    Begin block 0xd07
    prev=[0xcf7, 0xd07], succ=[0xd07, 0xd25]
    =================================
    0xd07_0x0: vd07_0 = PHI vced, vd1d
    0xd07_0x1: vd07_1 = PHI vd05, vd19
    0xd09: vd09 = SLOAD vd07_1
    0xd0a: vd0a(0x1) = CONST 
    0xd0c: vd0c(0xa0) = CONST 
    0xd0e: vd0e(0x2) = CONST 
    0xd10: vd10(0x10000000000000000000000000000000000000000) = EXP vd0e(0x2), vd0c(0xa0)
    0xd11: vd11(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd10(0x10000000000000000000000000000000000000000), vd0a(0x1)
    0xd12: vd12 = AND vd11(0xffffffffffffffffffffffffffffffffffffffff), vd09
    0xd14: MSTORE vd07_0, vd12
    0xd15: vd15(0x1) = CONST 
    0xd19: vd19 = ADD vd07_1, vd15(0x1)
    0xd1b: vd1b(0x20) = CONST 
    0xd1d: vd1d = ADD vd1b(0x20), vd07_0
    0xd20: vd20 = GT vcfb, vd1d
    0xd21: vd21(0xd07) = CONST 
    0xd24: JUMPI vd21(0xd07), vd20

    Begin block 0xd25
    prev=[0xd07], succ=[]
    =================================
    0xd2d: RETURNPRIVATE vc7darg0, vcdd

    Begin block 0x310b2
    prev=[0xccf], succ=[0x4d004]
    =================================
    0x363f3: v363f3(0x4d004) = CONST 
    0x36413: JUMP v363f3(0x4d004)

    Begin block 0x4d004
    prev=[0x310b2], succ=[]
    =================================
    0x4d006: RETURNPRIVATE vc7darg0, vcdd

}

function 0xd2e(vd2earg0, vd2earg1) private {
    Begin block 0xd2e
    prev=[], succ=[0xd4f, 0xd53]
    =================================
    0xd2f: vd2f(0x1) = CONST 
    0xd31: vd31(0xa0) = CONST 
    0xd33: vd33(0x2) = CONST 
    0xd35: vd35(0x10000000000000000000000000000000000000000) = EXP vd33(0x2), vd31(0xa0)
    0xd36: vd36(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd35(0x10000000000000000000000000000000000000000), vd2f(0x1)
    0xd37: vd37 = CALLER 
    0xd38: vd38 = AND vd37, vd36(0xffffffffffffffffffffffffffffffffffffffff)
    0xd39: vd39(0x0) = CONST 
    0xd3d: MSTORE vd39(0x0), vd38
    0xd3e: vd3e(0x7) = CONST 
    0xd40: vd40(0x20) = CONST 
    0xd42: MSTORE vd40(0x20), vd3e(0x7)
    0xd43: vd43(0x40) = CONST 
    0xd46: vd46 = SHA3 vd39(0x0), vd43(0x40)
    0xd47: vd47 = SLOAD vd46
    0xd48: vd48(0x63) = CONST 
    0xd4a: vd4a = EQ vd48(0x63), vd47
    0xd4b: vd4b(0xd53) = CONST 
    0xd4e: JUMPI vd4b(0xd53), vd4a

    Begin block 0xd4f
    prev=[0xd2e], succ=[]
    =================================
    0xd4f: vd4f(0x0) = CONST 
    0xd52: REVERT vd4f(0x0), vd4f(0x0)

    Begin block 0xd53
    prev=[0xd2e], succ=[0xd74, 0xd78]
    =================================
    0xd54: vd54(0x1) = CONST 
    0xd56: vd56(0xa0) = CONST 
    0xd58: vd58(0x2) = CONST 
    0xd5a: vd5a(0x10000000000000000000000000000000000000000) = EXP vd58(0x2), vd56(0xa0)
    0xd5b: vd5b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd5a(0x10000000000000000000000000000000000000000), vd54(0x1)
    0xd5c: vd5c = CALLER 
    0xd5d: vd5d = AND vd5c, vd5b(0xffffffffffffffffffffffffffffffffffffffff)
    0xd5e: vd5e(0x0) = CONST 
    0xd62: MSTORE vd5e(0x0), vd5d
    0xd63: vd63(0x9) = CONST 
    0xd65: vd65(0x20) = CONST 
    0xd67: MSTORE vd65(0x20), vd63(0x9)
    0xd68: vd68(0x40) = CONST 
    0xd6b: vd6b = SHA3 vd5e(0x0), vd68(0x40)
    0xd6c: vd6c = SLOAD vd6b
    0xd6d: vd6d = TIMESTAMP 
    0xd6e: vd6e = LT vd6d, vd6c
    0xd6f: vd6f = ISZERO vd6e
    0xd70: vd70(0xd78) = CONST 
    0xd73: JUMPI vd70(0xd78), vd6f

    Begin block 0xd74
    prev=[0xd53], succ=[]
    =================================
    0xd74: vd74(0x0) = CONST 
    0xd77: REVERT vd74(0x0), vd74(0x0)

    Begin block 0xd78
    prev=[0xd53], succ=[0x11fb]
    =================================
    0xd79: vd79(0x36433) = CONST 
    0xd7d: vd7d(0x11fb) = CONST 
    0xd80: JUMP vd7d(0x11fb)

    Begin block 0x11fb
    prev=[0xd78], succ=[0x47b3d]
    =================================
    0x11fc: v11fc(0x0) = CONST 
    0x1201: v1201 = MLOAD vd2earg0
    0x1202: v1202(0x47b3d) = CONST 
    0x1207: v1207(0x20) = CONST 
    0x1209: v1209 = ADD v1207(0x20), vd2earg0
    0x120b: v120b(0x12a4) = CONST 
    0x120e: v120e_0 = CALLPRIVATE v120b(0x12a4), v1201, v1209, v11fc(0x0), v1202(0x47b3d)

    Begin block 0x47b3d
    prev=[0x11fb], succ=[0x36433]
    =================================
    0x47b3f: v47b3f(0x1) = CONST 
    0x47b45: JUMP vd79(0x36433)

    Begin block 0x36433
    prev=[0x47b3d], succ=[0x4d048]
    =================================
    0x3c081: v3c081(0x4d048) = CONST 
    0x3c0a1: JUMP v3c081(0x4d048)

    Begin block 0x4d048
    prev=[0x36433], succ=[]
    =================================
    0x4d04c: RETURNPRIVATE vd2earg1, v47b3f(0x1)

}

function 0xe28(ve28arg0, ve28arg1) private {
    Begin block 0xe28
    prev=[], succ=[0xe49, 0xe4d]
    =================================
    0xe29: ve29(0x1) = CONST 
    0xe2b: ve2b(0xa0) = CONST 
    0xe2d: ve2d(0x2) = CONST 
    0xe2f: ve2f(0x10000000000000000000000000000000000000000) = EXP ve2d(0x2), ve2b(0xa0)
    0xe30: ve30(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve2f(0x10000000000000000000000000000000000000000), ve29(0x1)
    0xe31: ve31 = CALLER 
    0xe32: ve32 = AND ve31, ve30(0xffffffffffffffffffffffffffffffffffffffff)
    0xe33: ve33(0x0) = CONST 
    0xe37: MSTORE ve33(0x0), ve32
    0xe38: ve38(0x7) = CONST 
    0xe3a: ve3a(0x20) = CONST 
    0xe3c: MSTORE ve3a(0x20), ve38(0x7)
    0xe3d: ve3d(0x40) = CONST 
    0xe40: ve40 = SHA3 ve33(0x0), ve3d(0x40)
    0xe41: ve41 = SLOAD ve40
    0xe42: ve42(0x63) = CONST 
    0xe44: ve44 = EQ ve42(0x63), ve41
    0xe45: ve45(0xe4d) = CONST 
    0xe48: JUMPI ve45(0xe4d), ve44

    Begin block 0xe49
    prev=[0xe28], succ=[]
    =================================
    0xe49: ve49(0x0) = CONST 
    0xe4c: REVERT ve49(0x0), ve49(0x0)

    Begin block 0xe4d
    prev=[0xe28], succ=[0xe6e, 0xe72]
    =================================
    0xe4e: ve4e(0x1) = CONST 
    0xe50: ve50(0xa0) = CONST 
    0xe52: ve52(0x2) = CONST 
    0xe54: ve54(0x10000000000000000000000000000000000000000) = EXP ve52(0x2), ve50(0xa0)
    0xe55: ve55(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve54(0x10000000000000000000000000000000000000000), ve4e(0x1)
    0xe56: ve56 = CALLER 
    0xe57: ve57 = AND ve56, ve55(0xffffffffffffffffffffffffffffffffffffffff)
    0xe58: ve58(0x0) = CONST 
    0xe5c: MSTORE ve58(0x0), ve57
    0xe5d: ve5d(0x9) = CONST 
    0xe5f: ve5f(0x20) = CONST 
    0xe61: MSTORE ve5f(0x20), ve5d(0x9)
    0xe62: ve62(0x40) = CONST 
    0xe65: ve65 = SHA3 ve58(0x0), ve62(0x40)
    0xe66: ve66 = SLOAD ve65
    0xe67: ve67 = TIMESTAMP 
    0xe68: ve68 = LT ve67, ve66
    0xe69: ve69 = ISZERO ve68
    0xe6a: ve6a(0xe72) = CONST 
    0xe6d: JUMPI ve6a(0xe72), ve69

    Begin block 0xe6e
    prev=[0xe4d], succ=[]
    =================================
    0xe6e: ve6e(0x0) = CONST 
    0xe71: REVERT ve6e(0x0), ve6e(0x0)

    Begin block 0xe72
    prev=[0xe4d], succ=[0x1218]
    =================================
    0xe73: ve73(0x3c0ec) = CONST 
    0xe77: ve77(0x1218) = CONST 
    0xe7a: JUMP ve77(0x1218)

    Begin block 0x1218
    prev=[0xe72], succ=[0x47b65]
    =================================
    0x1219: v1219(0x0) = CONST 
    0x121b: v121b(0x1) = CONST 
    0x121f: v121f = MLOAD ve28arg0
    0x1220: v1220(0x47b65) = CONST 
    0x1225: v1225(0x20) = CONST 
    0x1227: v1227 = ADD v1225(0x20), ve28arg0
    0x1229: v1229(0x12a4) = CONST 
    0x122c: v122c_0 = CALLPRIVATE v1229(0x12a4), v121f, v1227, v121b(0x1), v1220(0x47b65)

    Begin block 0x47b65
    prev=[0x1218], succ=[0x3c0ec]
    =================================
    0x47b67: v47b67(0x1) = CONST 
    0x47b6d: JUMP ve73(0x3c0ec)

    Begin block 0x3c0ec
    prev=[0x47b65], succ=[0x4d0b2]
    =================================
    0x41d3a: v41d3a(0x4d0b2) = CONST 
    0x41d5a: JUMP v41d3a(0x4d0b2)

    Begin block 0x4d0b2
    prev=[0x3c0ec], succ=[]
    =================================
    0x4d0b6: RETURNPRIVATE ve28arg1, v47b67(0x1)

}

function 0xe7b(ve7barg0, ve7barg1, ve7barg2) private {
    Begin block 0xe7b
    prev=[], succ=[]
    =================================
    0xe7c: ve7c(0x1) = CONST 
    0xe7e: ve7e(0xa0) = CONST 
    0xe80: ve80(0x2) = CONST 
    0xe82: ve82(0x10000000000000000000000000000000000000000) = EXP ve80(0x2), ve7e(0xa0)
    0xe83: ve83(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve82(0x10000000000000000000000000000000000000000), ve7c(0x1)
    0xe86: ve86 = AND ve83(0xffffffffffffffffffffffffffffffffffffffff), ve7barg1
    0xe87: ve87(0x0) = CONST 
    0xe8b: MSTORE ve87(0x0), ve86
    0xe8c: ve8c(0x6) = CONST 
    0xe8e: ve8e(0x20) = CONST 
    0xe92: MSTORE ve8e(0x20), ve8c(0x6)
    0xe93: ve93(0x40) = CONST 
    0xe97: ve97 = SHA3 ve87(0x0), ve93(0x40)
    0xe9b: ve9b = AND ve83(0xffffffffffffffffffffffffffffffffffffffff), ve7barg0
    0xe9d: MSTORE ve87(0x0), ve9b
    0xea1: MSTORE ve8e(0x20), ve97
    0xea2: vea2 = SHA3 ve87(0x0), ve93(0x40)
    0xea3: vea3 = SLOAD vea2
    0xea5: RETURNPRIVATE ve7barg2, vea3

}

function 0xea6(vea6arg0) private {
    Begin block 0xea6
    prev=[], succ=[0xec7, 0xecb]
    =================================
    0xea7: vea7(0x1) = CONST 
    0xea9: vea9(0xa0) = CONST 
    0xeab: veab(0x2) = CONST 
    0xead: vead(0x10000000000000000000000000000000000000000) = EXP veab(0x2), vea9(0xa0)
    0xeae: veae(0xffffffffffffffffffffffffffffffffffffffff) = SUB vead(0x10000000000000000000000000000000000000000), vea7(0x1)
    0xeaf: veaf = CALLER 
    0xeb0: veb0 = AND veaf, veae(0xffffffffffffffffffffffffffffffffffffffff)
    0xeb1: veb1(0x0) = CONST 
    0xeb5: MSTORE veb1(0x0), veb0
    0xeb6: veb6(0x7) = CONST 
    0xeb8: veb8(0x20) = CONST 
    0xeba: MSTORE veb8(0x20), veb6(0x7)
    0xebb: vebb(0x40) = CONST 
    0xebe: vebe = SHA3 veb1(0x0), vebb(0x40)
    0xebf: vebf = SLOAD vebe
    0xec0: vec0(0x63) = CONST 
    0xec2: vec2 = EQ vec0(0x63), vebf
    0xec3: vec3(0xecb) = CONST 
    0xec6: JUMPI vec3(0xecb), vec2

    Begin block 0xec7
    prev=[0xea6], succ=[]
    =================================
    0xec7: vec7(0x0) = CONST 
    0xeca: REVERT vec7(0x0), vec7(0x0)

    Begin block 0xecb
    prev=[0xea6], succ=[0xeec, 0xef0]
    =================================
    0xecc: vecc(0x1) = CONST 
    0xece: vece(0xa0) = CONST 
    0xed0: ved0(0x2) = CONST 
    0xed2: ved2(0x10000000000000000000000000000000000000000) = EXP ved0(0x2), vece(0xa0)
    0xed3: ved3(0xffffffffffffffffffffffffffffffffffffffff) = SUB ved2(0x10000000000000000000000000000000000000000), vecc(0x1)
    0xed4: ved4 = CALLER 
    0xed5: ved5 = AND ved4, ved3(0xffffffffffffffffffffffffffffffffffffffff)
    0xed6: ved6(0x0) = CONST 
    0xeda: MSTORE ved6(0x0), ved5
    0xedb: vedb(0x9) = CONST 
    0xedd: vedd(0x20) = CONST 
    0xedf: MSTORE vedd(0x20), vedb(0x9)
    0xee0: vee0(0x40) = CONST 
    0xee3: vee3 = SHA3 ved6(0x0), vee0(0x40)
    0xee4: vee4 = SLOAD vee3
    0xee5: vee5 = TIMESTAMP 
    0xee6: vee6 = LT vee5, vee4
    0xee7: vee7 = ISZERO vee6
    0xee8: vee8(0xef0) = CONST 
    0xeeb: JUMPI vee8(0xef0), vee7

    Begin block 0xeec
    prev=[0xecb], succ=[]
    =================================
    0xeec: veec(0x0) = CONST 
    0xeef: REVERT veec(0x0), veec(0x0)

    Begin block 0xef0
    prev=[0xecb], succ=[0xef8]
    =================================
    0xef1: vef1(0xef8) = CONST 
    0xef4: vef4(0x10e4) = CONST 
    0xef7: vef7_0 = CALLPRIVATE vef4(0x10e4), vef1(0xef8)

    Begin block 0xef8
    prev=[0xef0], succ=[]
    =================================
    0xefc: RETURNPRIVATE vea6arg0, vef7_0

}

function 0xefd(vefdarg0, vefdarg1) private {
    Begin block 0xefd
    prev=[], succ=[0xf1e, 0xf22]
    =================================
    0xefe: vefe(0x1) = CONST 
    0xf00: vf00(0xa0) = CONST 
    0xf02: vf02(0x2) = CONST 
    0xf04: vf04(0x10000000000000000000000000000000000000000) = EXP vf02(0x2), vf00(0xa0)
    0xf05: vf05(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf04(0x10000000000000000000000000000000000000000), vefe(0x1)
    0xf06: vf06 = CALLER 
    0xf07: vf07 = AND vf06, vf05(0xffffffffffffffffffffffffffffffffffffffff)
    0xf08: vf08(0x0) = CONST 
    0xf0c: MSTORE vf08(0x0), vf07
    0xf0d: vf0d(0x7) = CONST 
    0xf0f: vf0f(0x20) = CONST 
    0xf11: MSTORE vf0f(0x20), vf0d(0x7)
    0xf12: vf12(0x40) = CONST 
    0xf15: vf15 = SHA3 vf08(0x0), vf12(0x40)
    0xf16: vf16 = SLOAD vf15
    0xf17: vf17(0x63) = CONST 
    0xf19: vf19 = EQ vf17(0x63), vf16
    0xf1a: vf1a(0xf22) = CONST 
    0xf1d: JUMPI vf1a(0xf22), vf19

    Begin block 0xf1e
    prev=[0xefd], succ=[]
    =================================
    0xf1e: vf1e(0x0) = CONST 
    0xf21: REVERT vf1e(0x0), vf1e(0x0)

    Begin block 0xf22
    prev=[0xefd], succ=[0xf43, 0xf47]
    =================================
    0xf23: vf23(0x1) = CONST 
    0xf25: vf25(0xa0) = CONST 
    0xf27: vf27(0x2) = CONST 
    0xf29: vf29(0x10000000000000000000000000000000000000000) = EXP vf27(0x2), vf25(0xa0)
    0xf2a: vf2a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf29(0x10000000000000000000000000000000000000000), vf23(0x1)
    0xf2b: vf2b = CALLER 
    0xf2c: vf2c = AND vf2b, vf2a(0xffffffffffffffffffffffffffffffffffffffff)
    0xf2d: vf2d(0x0) = CONST 
    0xf31: MSTORE vf2d(0x0), vf2c
    0xf32: vf32(0x9) = CONST 
    0xf34: vf34(0x20) = CONST 
    0xf36: MSTORE vf34(0x20), vf32(0x9)
    0xf37: vf37(0x40) = CONST 
    0xf3a: vf3a = SHA3 vf2d(0x0), vf37(0x40)
    0xf3b: vf3b = SLOAD vf3a
    0xf3c: vf3c = TIMESTAMP 
    0xf3d: vf3d = LT vf3c, vf3b
    0xf3e: vf3e = ISZERO vf3d
    0xf3f: vf3f(0xf47) = CONST 
    0xf42: JUMPI vf3f(0xf47), vf3e

    Begin block 0xf43
    prev=[0xf22], succ=[]
    =================================
    0xf43: vf43(0x0) = CONST 
    0xf46: REVERT vf43(0x0), vf43(0x0)

    Begin block 0xf47
    prev=[0xf22], succ=[0x122d]
    =================================
    0xf48: vf48(0x41d7a) = CONST 
    0xf4c: vf4c(0x122d) = CONST 
    0xf4f: JUMP vf4c(0x122d)

    Begin block 0x122d
    prev=[0xf47], succ=[0x41d7a]
    =================================
    0x122e: v122e(0x3) = CONST 
    0x1230: SSTORE v122e(0x3), vefdarg0
    0x1231: v1231(0x1) = CONST 
    0x1234: JUMP vf48(0x41d7a)

    Begin block 0x41d7a
    prev=[0x122d], succ=[0x4d08e]
    =================================
    0x479c8: v479c8(0x4d08e) = CONST 
    0x479e8: JUMP v479c8(0x4d08e)

    Begin block 0x4d08e
    prev=[0x41d7a], succ=[]
    =================================
    0x4d092: RETURNPRIVATE vefdarg1, v1231(0x1)

}

function 0xf50(vf50arg0, vf50arg1, vf50arg2) private {
    Begin block 0xf50
    prev=[], succ=[0xf73, 0xf77]
    =================================
    0xf51: vf51(0x1) = CONST 
    0xf53: vf53(0xa0) = CONST 
    0xf55: vf55(0x2) = CONST 
    0xf57: vf57(0x10000000000000000000000000000000000000000) = EXP vf55(0x2), vf53(0xa0)
    0xf58: vf58(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf57(0x10000000000000000000000000000000000000000), vf51(0x1)
    0xf59: vf59 = CALLER 
    0xf5a: vf5a = AND vf59, vf58(0xffffffffffffffffffffffffffffffffffffffff)
    0xf5b: vf5b(0x0) = CONST 
    0xf5f: MSTORE vf5b(0x0), vf5a
    0xf60: vf60(0x7) = CONST 
    0xf62: vf62(0x20) = CONST 
    0xf64: MSTORE vf62(0x20), vf60(0x7)
    0xf65: vf65(0x40) = CONST 
    0xf68: vf68 = SHA3 vf5b(0x0), vf65(0x40)
    0xf69: vf69 = SLOAD vf68
    0xf6c: vf6c(0x63) = CONST 
    0xf6e: vf6e = EQ vf6c(0x63), vf69
    0xf6f: vf6f(0xf77) = CONST 
    0xf72: JUMPI vf6f(0xf77), vf6e

    Begin block 0xf73
    prev=[0xf50], succ=[]
    =================================
    0xf73: vf73(0x0) = CONST 
    0xf76: REVERT vf73(0x0), vf73(0x0)

    Begin block 0xf77
    prev=[0xf50], succ=[0xf98, 0xf9c]
    =================================
    0xf78: vf78(0x1) = CONST 
    0xf7a: vf7a(0xa0) = CONST 
    0xf7c: vf7c(0x2) = CONST 
    0xf7e: vf7e(0x10000000000000000000000000000000000000000) = EXP vf7c(0x2), vf7a(0xa0)
    0xf7f: vf7f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf7e(0x10000000000000000000000000000000000000000), vf78(0x1)
    0xf80: vf80 = CALLER 
    0xf81: vf81 = AND vf80, vf7f(0xffffffffffffffffffffffffffffffffffffffff)
    0xf82: vf82(0x0) = CONST 
    0xf86: MSTORE vf82(0x0), vf81
    0xf87: vf87(0x9) = CONST 
    0xf89: vf89(0x20) = CONST 
    0xf8b: MSTORE vf89(0x20), vf87(0x9)
    0xf8c: vf8c(0x40) = CONST 
    0xf8f: vf8f = SHA3 vf82(0x0), vf8c(0x40)
    0xf90: vf90 = SLOAD vf8f
    0xf91: vf91 = TIMESTAMP 
    0xf92: vf92 = LT vf91, vf90
    0xf93: vf93 = ISZERO vf92
    0xf94: vf94(0xf9c) = CONST 
    0xf97: JUMPI vf94(0xf9c), vf93

    Begin block 0xf98
    prev=[0xf77], succ=[]
    =================================
    0xf98: vf98(0x0) = CONST 
    0xf9b: REVERT vf98(0x0), vf98(0x0)

    Begin block 0xf9c
    prev=[0xf77], succ=[0xfa4]
    =================================
    0xf9d: vf9d(0xfa4) = CONST 
    0xfa0: vfa0(0x10e4) = CONST 
    0xfa3: vfa3_0 = CALLPRIVATE vfa0(0x10e4), vf9d(0xfa4)

    Begin block 0xfa4
    prev=[0xf9c], succ=[0xfaf, 0xfb3]
    =================================
    0xfa9: vfa9 = LT vfa3_0, vf50arg0
    0xfaa: vfaa = ISZERO vfa9
    0xfab: vfab(0xfb3) = CONST 
    0xfae: JUMPI vfab(0xfb3), vfaa

    Begin block 0xfaf
    prev=[0xfa4], succ=[]
    =================================
    0xfaf: vfaf(0x0) = CONST 
    0xfb2: REVERT vfaf(0x0), vfaf(0x0)

    Begin block 0xfb3
    prev=[0xfa4], succ=[0xfbc]
    =================================
    0xfb4: vfb4(0xfbc) = CONST 
    0xfb8: vfb8(0xb1b) = CONST 
    0xfbb: vfbb_0 = CALLPRIVATE vfb8(0xb1b), vf50arg1, vfb4(0xfbc)

    Begin block 0xfbc
    prev=[0xfb3], succ=[0x47a08]
    =================================
    0xfbf: vfbf(0xfd7) = CONST 
    0xfc3: vfc3(0x47a08) = CONST 
    0xfc8: vfc8(0xffffffff) = CONST 
    0xfcd: vfcd(0x1119) = CONST 
    0xfd0: vfd0(0x1119) = AND vfcd(0x1119), vfc8(0xffffffff)
    0xfd1: vfd1_0 = CALLPRIVATE vfd0(0x1119), vf50arg0, vfbb_0, vfc3(0x47a08)

    Begin block 0x47a08
    prev=[0xfbc], succ=[0xfd7]
    =================================
    0x47a09: v47a09(0x1235) = CONST 
    0x47a0c: v47a0c_0 = CALLPRIVATE v47a09(0x1235), vfd1_0, vf50arg1, vfbf(0xfd7)

    Begin block 0xfd7
    prev=[0x47a08], succ=[0xfeb]
    =================================
    0xfd9: vfd9(0xff0) = CONST 
    0xfdc: vfdc(0xfeb) = CONST 
    0xfe1: vfe1(0xffffffff) = CONST 
    0xfe6: vfe6(0x11e9) = CONST 
    0xfe9: vfe9(0x11e9) = AND vfe6(0x11e9), vfe1(0xffffffff)
    0xfea: vfea_0 = CALLPRIVATE vfe9(0x11e9), vf50arg0, vfa3_0, vfdc(0xfeb)

    Begin block 0xfeb
    prev=[0xfd7], succ=[0xff0]
    =================================
    0xfec: vfec(0x643) = CONST 
    0xfef: vfef_0 = CALLPRIVATE vfec(0x643), vfea_0, vfd9(0xff0)

    Begin block 0xff0
    prev=[0xfeb], succ=[]
    =================================
    0xff3: vff3(0x1) = CONST 
    0xff5: vff5(0xa0) = CONST 
    0xff7: vff7(0x2) = CONST 
    0xff9: vff9(0x10000000000000000000000000000000000000000) = EXP vff7(0x2), vff5(0xa0)
    0xffa: vffa(0xffffffffffffffffffffffffffffffffffffffff) = SUB vff9(0x10000000000000000000000000000000000000000), vff3(0x1)
    0xffb: vffb = AND vffa(0xffffffffffffffffffffffffffffffffffffffff), vf50arg1
    0xffc: vffc(0x0) = CONST 
    0xffe: vffe(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1020: v1020(0x40) = CONST 
    0x1022: v1022 = MLOAD v1020(0x40)
    0x1025: MSTORE v1022, vf50arg0
    0x1026: v1026(0x20) = CONST 
    0x1028: v1028 = ADD v1026(0x20), v1022
    0x1029: v1029(0x40) = CONST 
    0x102b: v102b = MLOAD v1029(0x40)
    0x102e: v102e = SUB v1028, v102b
    0x1030: LOG3 v102b, v102e, vffe(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vffc(0x0), vffb
    0x1032: v1032(0x1) = CONST 
    0x1034: v1034(0xa0) = CONST 
    0x1036: v1036(0x2) = CONST 
    0x1038: v1038(0x10000000000000000000000000000000000000000) = EXP v1036(0x2), v1034(0xa0)
    0x1039: v1039(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1038(0x10000000000000000000000000000000000000000), v1032(0x1)
    0x103a: v103a = AND v1039(0xffffffffffffffffffffffffffffffffffffffff), vf50arg1
    0x103b: v103b(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885) = CONST 
    0x105d: v105d(0x40) = CONST 
    0x105f: v105f = MLOAD v105d(0x40)
    0x1062: MSTORE v105f, vf50arg0
    0x1063: v1063(0x20) = CONST 
    0x1065: v1065 = ADD v1063(0x20), v105f
    0x1066: v1066(0x40) = CONST 
    0x1068: v1068 = MLOAD v1066(0x40)
    0x106b: v106b = SUB v1065, v1068
    0x106d: LOG2 v1068, v106b, v103b(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885), v103a
    0x1072: RETURNPRIVATE vf50arg2

}

