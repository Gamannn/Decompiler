// ---- Gigahorse recovered facts ----
// Contract: b05_contract_020
// Public functions (26):
//   ETH_withdraw(uint256)  [0xaf862b6a]
//   admin_from_To_transfer(address,address,uint256)  [0xddb792a0]
//   admin_token_add(uint256)  [0xe8c7df8a]
//   admin_token_burn(uint256)  [0x6c237c1c]
//   admin_transfer(address,uint256)  [0xf822b78]
//   balanceOf(address)  [0x70a08231]
//   change_name(string)  [0xe349cb12]
//   change_owner(address)  [0x253c8bd4]
//   change_status(string)  [0x70c7e230]
//   change_symbol(string)  [0xf3200a1c]
//   change_time_stamp(uint256,uint256)  [0xbfcc4ab2]
//   change_time_stamp_status(uint256,uint256,string)  [0x44708f7d]
//   change_tokenReward(uint256)  [0xe4c82881]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   setTransferLock(uint256)  [0x7f81f0b9]
//   start_token_time()  [0x44559f80]
//   status()  [0x200d2ed2]
//   stop_token_time()  [0x5f77ace0]
//   symbol()  [0x95d89b41]
//   tokenReward()  [0x6e66f6e9]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferLock()  [0x73124ced]
// Storage (12 entries):
//   slot 0x0, type: string   [from StorageOffset_Type]
//   slot 0x1, type: string   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
//   slot 0x7, type: string   [from StorageOffset_Type]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (12):
//   ETH_withdraw(uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   admin_from_To_transfer(address,address,uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   admin_token_add(uint256) guarded by 0xb
//   admin_token_add(uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   admin_token_burn(uint256) guarded by 0xb
//   admin_token_burn(uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   admin_transfer(address,uint256) guarded by 0xb
//   admin_transfer(address,uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   change_owner(address) guarded by stor0x6_0_19 [owner/access-guarded]
//   change_time_stamp(uint256,uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   change_time_stamp_status(uint256,uint256,string) guarded by stor0x6_0_19 [owner/access-guarded]
//   change_tokenReward(uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   fallback() guarded by 0xb
//   setTransferLock(uint256) guarded by stor0x6_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0xb
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x4a5f0]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x3a1f0: v3a1f0(0x4a5f0) = CONST 
    0x3a210: JUMPI v3a1f0(0x4a5f0), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x4c3f0]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x3abf0: v3abf0(0x4c3f0) = CONST 
    0x3ac10: JUMPI v3abf0(0x4c3f0), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x4cdf0]
    =================================
    0x41: v41(0xf822b78) = CONST 
    0x46: v46 = EQ v41(0xf822b78), v34
    0x3b5f0: v3b5f0(0x4cdf0) = CONST 
    0x3b610: JUMPI v3b5f0(0x4cdf0), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x4d7f0]
    =================================
    0x4c: v4c(0x18160ddd) = CONST 
    0x51: v51 = EQ v4c(0x18160ddd), v34
    0x3bff0: v3bff0(0x4d7f0) = CONST 
    0x3c010: JUMPI v3bff0(0x4d7f0), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x4e1f0]
    =================================
    0x57: v57(0x200d2ed2) = CONST 
    0x5c: v5c = EQ v57(0x200d2ed2), v34
    0x3c9f0: v3c9f0(0x4e1f0) = CONST 
    0x3ca10: JUMPI v3c9f0(0x4e1f0), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x4ebf0]
    =================================
    0x62: v62(0x253c8bd4) = CONST 
    0x67: v67 = EQ v62(0x253c8bd4), v34
    0x3d3f0: v3d3f0(0x4ebf0) = CONST 
    0x3d410: JUMPI v3d3f0(0x4ebf0), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x4f5f0]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x3ddf0: v3ddf0(0x4f5f0) = CONST 
    0x3de10: JUMPI v3ddf0(0x4f5f0), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x4fff0]
    =================================
    0x78: v78(0x44559f80) = CONST 
    0x7d: v7d = EQ v78(0x44559f80), v34
    0x3e7f0: v3e7f0(0x4fff0) = CONST 
    0x3e810: JUMPI v3e7f0(0x4fff0), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x509f0]
    =================================
    0x83: v83(0x44708f7d) = CONST 
    0x88: v88 = EQ v83(0x44708f7d), v34
    0x3f1f0: v3f1f0(0x509f0) = CONST 
    0x3f210: JUMPI v3f1f0(0x509f0), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x513f0]
    =================================
    0x8e: v8e(0x5f77ace0) = CONST 
    0x93: v93 = EQ v8e(0x5f77ace0), v34
    0x3fbf0: v3fbf0(0x513f0) = CONST 
    0x3fc10: JUMPI v3fbf0(0x513f0), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x51df0]
    =================================
    0x99: v99(0x6c237c1c) = CONST 
    0x9e: v9e = EQ v99(0x6c237c1c), v34
    0x405f0: v405f0(0x51df0) = CONST 
    0x40610: JUMPI v405f0(0x51df0), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x527f0]
    =================================
    0xa4: va4(0x6e66f6e9) = CONST 
    0xa9: va9 = EQ va4(0x6e66f6e9), v34
    0x40ff0: v40ff0(0x527f0) = CONST 
    0x41010: JUMPI v40ff0(0x527f0), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x531f0]
    =================================
    0xaf: vaf(0x70a08231) = CONST 
    0xb4: vb4 = EQ vaf(0x70a08231), v34
    0x419f0: v419f0(0x531f0) = CONST 
    0x41a10: JUMPI v419f0(0x531f0), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x53bf0]
    =================================
    0xba: vba(0x70c7e230) = CONST 
    0xbf: vbf = EQ vba(0x70c7e230), v34
    0x423f0: v423f0(0x53bf0) = CONST 
    0x42410: JUMPI v423f0(0x53bf0), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x545f0]
    =================================
    0xc5: vc5(0x73124ced) = CONST 
    0xca: vca = EQ vc5(0x73124ced), v34
    0x42df0: v42df0(0x545f0) = CONST 
    0x42e10: JUMPI v42df0(0x545f0), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x54ff0]
    =================================
    0xd0: vd0(0x7f81f0b9) = CONST 
    0xd5: vd5 = EQ vd0(0x7f81f0b9), v34
    0x437f0: v437f0(0x54ff0) = CONST 
    0x43810: JUMPI v437f0(0x54ff0), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x559f0]
    =================================
    0xdb: vdb(0x8da5cb5b) = CONST 
    0xe0: ve0 = EQ vdb(0x8da5cb5b), v34
    0x441f0: v441f0(0x559f0) = CONST 
    0x44210: JUMPI v441f0(0x559f0), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0xf0, 0x563f0]
    =================================
    0xe6: ve6(0x95d89b41) = CONST 
    0xeb: veb = EQ ve6(0x95d89b41), v34
    0x44bf0: v44bf0(0x563f0) = CONST 
    0x44c10: JUMPI v44bf0(0x563f0), veb

    Begin block 0xf0
    prev=[0xe5], succ=[0xfb, 0x56df0]
    =================================
    0xf1: vf1(0xa9059cbb) = CONST 
    0xf6: vf6 = EQ vf1(0xa9059cbb), v34
    0x455f0: v455f0(0x56df0) = CONST 
    0x45610: JUMPI v455f0(0x56df0), vf6

    Begin block 0xfb
    prev=[0xf0], succ=[0x106, 0x577f0]
    =================================
    0xfc: vfc(0xaf862b6a) = CONST 
    0x101: v101 = EQ vfc(0xaf862b6a), v34
    0x45ff0: v45ff0(0x577f0) = CONST 
    0x46010: JUMPI v45ff0(0x577f0), v101

    Begin block 0x106
    prev=[0xfb], succ=[0x111, 0x581f0]
    =================================
    0x107: v107(0xbfcc4ab2) = CONST 
    0x10c: v10c = EQ v107(0xbfcc4ab2), v34
    0x469f0: v469f0(0x581f0) = CONST 
    0x46a10: JUMPI v469f0(0x581f0), v10c

    Begin block 0x111
    prev=[0x106], succ=[0x11c, 0x58bf0]
    =================================
    0x112: v112(0xddb792a0) = CONST 
    0x117: v117 = EQ v112(0xddb792a0), v34
    0x473f0: v473f0(0x58bf0) = CONST 
    0x47410: JUMPI v473f0(0x58bf0), v117

    Begin block 0x11c
    prev=[0x111], succ=[0x127, 0x595f0]
    =================================
    0x11d: v11d(0xe349cb12) = CONST 
    0x122: v122 = EQ v11d(0xe349cb12), v34
    0x47df0: v47df0(0x595f0) = CONST 
    0x47e10: JUMPI v47df0(0x595f0), v122

    Begin block 0x127
    prev=[0x11c], succ=[0x132, 0x59ff0]
    =================================
    0x128: v128(0xe4c82881) = CONST 
    0x12d: v12d = EQ v128(0xe4c82881), v34
    0x487f0: v487f0(0x59ff0) = CONST 
    0x48810: JUMPI v487f0(0x59ff0), v12d

    Begin block 0x132
    prev=[0x127], succ=[0x13d, 0x5a9f0]
    =================================
    0x133: v133(0xe8c7df8a) = CONST 
    0x138: v138 = EQ v133(0xe8c7df8a), v34
    0x491f0: v491f0(0x5a9f0) = CONST 
    0x49210: JUMPI v491f0(0x5a9f0), v138

    Begin block 0x13d
    prev=[0x132], succ=[0x4a5f0, 0x5b3f0]
    =================================
    0x13e: v13e(0xf3200a1c) = CONST 
    0x143: v143 = EQ v13e(0xf3200a1c), v34
    0x49bf0: v49bf0(0x5b3f0) = CONST 
    0x49c10: JUMPI v49bf0(0x5b3f0), v143

    Begin block 0x4a5f0
    prev=[0x0, 0x13d], succ=[]
    =================================
    0x4a610: v4a610(0x148) = CONST 
    0x4a630: CALLPRIVATE v4a610(0x148)

    Begin block 0x5b3f0
    prev=[0x13d], succ=[]
    =================================
    0x5b410: v5b410(0x6e6) = CONST 
    0x5b430: CALLPRIVATE v5b410(0x6e6)

    Begin block 0x5a9f0
    prev=[0x132], succ=[]
    =================================
    0x5aa10: v5aa10(0x6ce) = CONST 
    0x5aa30: CALLPRIVATE v5aa10(0x6ce)

    Begin block 0x59ff0
    prev=[0x127], succ=[]
    =================================
    0x5a010: v5a010(0x6b6) = CONST 
    0x5a030: CALLPRIVATE v5a010(0x6b6)

    Begin block 0x595f0
    prev=[0x11c], succ=[]
    =================================
    0x59610: v59610(0x65d) = CONST 
    0x59630: CALLPRIVATE v59610(0x65d)

    Begin block 0x58bf0
    prev=[0x111], succ=[]
    =================================
    0x58c10: v58c10(0x633) = CONST 
    0x58c30: CALLPRIVATE v58c10(0x633)

    Begin block 0x581f0
    prev=[0x106], succ=[]
    =================================
    0x58210: v58210(0x618) = CONST 
    0x58230: CALLPRIVATE v58210(0x618)

    Begin block 0x577f0
    prev=[0xfb], succ=[]
    =================================
    0x57810: v57810(0x600) = CONST 
    0x57830: CALLPRIVATE v57810(0x600)

    Begin block 0x56df0
    prev=[0xf0], succ=[]
    =================================
    0x56e10: v56e10(0x5dc) = CONST 
    0x56e30: CALLPRIVATE v56e10(0x5dc)

    Begin block 0x563f0
    prev=[0xe5], succ=[]
    =================================
    0x56410: v56410(0x5c7) = CONST 
    0x56430: CALLPRIVATE v56410(0x5c7)

    Begin block 0x559f0
    prev=[0xda], succ=[]
    =================================
    0x55a10: v55a10(0x596) = CONST 
    0x55a30: CALLPRIVATE v55a10(0x596)

    Begin block 0x54ff0
    prev=[0xcf], succ=[]
    =================================
    0x55010: v55010(0x57e) = CONST 
    0x55030: CALLPRIVATE v55010(0x57e)

    Begin block 0x545f0
    prev=[0xc4], succ=[]
    =================================
    0x54610: v54610(0x569) = CONST 
    0x54630: CALLPRIVATE v54610(0x569)

    Begin block 0x53bf0
    prev=[0xb9], succ=[]
    =================================
    0x53c10: v53c10(0x510) = CONST 
    0x53c30: CALLPRIVATE v53c10(0x510)

    Begin block 0x531f0
    prev=[0xae], succ=[]
    =================================
    0x53210: v53210(0x4ef) = CONST 
    0x53230: CALLPRIVATE v53210(0x4ef)

    Begin block 0x527f0
    prev=[0xa3], succ=[]
    =================================
    0x52810: v52810(0x4da) = CONST 
    0x52830: CALLPRIVATE v52810(0x4da)

    Begin block 0x51df0
    prev=[0x98], succ=[]
    =================================
    0x51e10: v51e10(0x4c2) = CONST 
    0x51e30: CALLPRIVATE v51e10(0x4c2)

    Begin block 0x513f0
    prev=[0x8d], succ=[]
    =================================
    0x51410: v51410(0x4ad) = CONST 
    0x51430: CALLPRIVATE v51410(0x4ad)

    Begin block 0x509f0
    prev=[0x82], succ=[]
    =================================
    0x50a10: v50a10(0x44d) = CONST 
    0x50a30: CALLPRIVATE v50a10(0x44d)

    Begin block 0x4fff0
    prev=[0x77], succ=[]
    =================================
    0x50010: v50010(0x438) = CONST 
    0x50030: CALLPRIVATE v50010(0x438)

    Begin block 0x4f5f0
    prev=[0x6c], succ=[]
    =================================
    0x4f610: v4f610(0x40d) = CONST 
    0x4f630: CALLPRIVATE v4f610(0x40d)

    Begin block 0x4ebf0
    prev=[0x61], succ=[]
    =================================
    0x4ec10: v4ec10(0x3d8) = CONST 
    0x4ec30: CALLPRIVATE v4ec10(0x3d8)

    Begin block 0x4e1f0
    prev=[0x56], succ=[]
    =================================
    0x4e210: v4e210(0x3c3) = CONST 
    0x4e230: CALLPRIVATE v4e210(0x3c3)

    Begin block 0x4d7f0
    prev=[0x4b], succ=[]
    =================================
    0x4d810: v4d810(0x39c) = CONST 
    0x4d830: CALLPRIVATE v4d810(0x39c)

    Begin block 0x4cdf0
    prev=[0x40], succ=[]
    =================================
    0x4ce10: v4ce10(0x376) = CONST 
    0x4ce30: CALLPRIVATE v4ce10(0x376)

    Begin block 0x4c3f0
    prev=[0xd], succ=[]
    =================================
    0x4c410: v4c410(0x2ec) = CONST 
    0x4c430: CALLPRIVATE v4c410(0x2ec)

}

function 0x1149(v1149arg0, v1149arg1) private {
    Begin block 0x1149
    prev=[], succ=[0x1163, 0x1164]
    =================================
    0x114a: v114a(0x6) = CONST 
    0x114c: v114c = SLOAD v114a(0x6)
    0x114d: v114d(0x0) = CONST 
    0x1150: v1150 = CALLER 
    0x1151: v1151(0x1) = CONST 
    0x1153: v1153(0xa0) = CONST 
    0x1155: v1155(0x2) = CONST 
    0x1157: v1157(0x10000000000000000000000000000000000000000) = EXP v1155(0x2), v1153(0xa0)
    0x1158: v1158(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1157(0x10000000000000000000000000000000000000000), v1151(0x1)
    0x115b: v115b = AND v1158(0xffffffffffffffffffffffffffffffffffffffff), v1150
    0x115d: v115d = AND v114c, v1158(0xffffffffffffffffffffffffffffffffffffffff)
    0x115e: v115e = EQ v115d, v115b
    0x115f: v115f(0x1164) = CONST 
    0x1162: JUMPI v115f(0x1164), v115e

    Begin block 0x1163
    prev=[0x1149], succ=[]
    =================================
    0x1163: THROW 

    Begin block 0x1164
    prev=[0x1149], succ=[0x1177]
    =================================
    0x1166: v1166 = MLOAD v1149arg0
    0x1167: v1167(0x1177) = CONST 
    0x116b: v116b(0x1) = CONST 
    0x116e: v116e(0x20) = CONST 
    0x1171: v1171 = ADD v1149arg0, v116e(0x20)
    0x1173: v1173(0x11eb) = CONST 
    0x1176: v1176_0 = CALLPRIVATE v1173(0x11eb), v1166, v1171, v116b(0x1), v1167(0x1177)

    Begin block 0x1177
    prev=[0x1164], succ=[0x11d0, 0xc990x1149]
    =================================
    0x1179: v1179(0x40) = CONST 
    0x117c: v117c = MLOAD v1179(0x40)
    0x117d: v117d(0x20) = CONST 
    0x1181: MSTORE v117c, v117d(0x20)
    0x1182: v1182(0x1) = CONST 
    0x1185: v1185 = SLOAD v1182(0x1)
    0x1186: v1186(0x2) = CONST 
    0x1188: v1188(0x0) = CONST 
    0x118a: v118a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v1188(0x0)
    0x118b: v118b(0x100) = CONST 
    0x1190: v1190 = AND v1182(0x1), v1185
    0x1191: v1191 = ISZERO v1190
    0x1192: v1192 = MUL v1191, v118b(0x100)
    0x1193: v1193 = ADD v1192, v118a(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0x1196: v1196 = AND v1185, v1193
    0x1197: v1197 = DIV v1196, v1186(0x2)
    0x119a: v119a = ADD v117c, v117d(0x20)
    0x119d: MSTORE v119a, v1197
    0x119e: v119e(0xf5d4a981216be7c08061c97d2eb052de25832692f0f9641d2a7db554469a67d8) = CONST 
    0x11c6: v11c6 = ADD v117c, v1179(0x40)
    0x11cb: v11cb = ISZERO v1197
    0x11cc: v11cc(0xc99) = CONST 
    0x11cf: JUMPI v11cc(0xc99), v11cb

    Begin block 0x11d0
    prev=[0x1177], succ=[0x11d8, 0xc6e0x1149]
    =================================
    0x11d1: v11d1(0x1f) = CONST 
    0x11d3: v11d3 = LT v11d1(0x1f), v1197
    0x11d4: v11d4(0xc6e) = CONST 
    0x11d7: JUMPI v11d4(0xc6e), v11d3

    Begin block 0x11d8
    prev=[0x11d0], succ=[0xc990x1149]
    =================================
    0x11d8: v11d8(0x100) = CONST 
    0x11dd: v11dd = SLOAD v1182(0x1)
    0x11de: v11de = DIV v11dd, v11d8(0x100)
    0x11df: v11df = MUL v11de, v11d8(0x100)
    0x11e1: MSTORE v11c6, v11df
    0x11e3: v11e3(0x20) = CONST 
    0x11e5: v11e5 = ADD v11e3(0x20), v11c6
    0x11e7: v11e7(0xc99) = CONST 
    0x11ea: JUMP v11e7(0xc99)

    Begin block 0xc990x1149
    prev=[0x1177, 0x11d8, 0xc900x1149], succ=[]
    =================================
    0xc990x1149_0x2: vc991149_2 = PHI v11c6, v11e5, v1149c97
    0xca00x1149: v1149ca0(0x40) = CONST 
    0xca20x1149: v1149ca2 = MLOAD v1149ca0(0x40)
    0xca50x1149: v1149ca5 = SUB vc991149_2, v1149ca2
    0xca70x1149: LOG1 v1149ca2, v1149ca5, v119e(0xf5d4a981216be7c08061c97d2eb052de25832692f0f9641d2a7db554469a67d8)
    0xca90x1149: v1149ca9(0x1) = CONST 
    0xcae0x1149: RETURNPRIVATE v1149arg1, v1149ca9(0x1)

    Begin block 0xc6e0x1149
    prev=[0x11d0], succ=[0xc7c0x1149]
    =================================
    0xc700x1149: v1149c70 = ADD v11c6, v1197
    0xc730x1149: v1149c73(0x0) = CONST 
    0xc750x1149: MSTORE v1149c73(0x0), v1182(0x1)
    0xc760x1149: v1149c76(0x20) = CONST 
    0xc780x1149: v1149c78(0x0) = CONST 
    0xc7a0x1149: v1149c7a = SHA3 v1149c78(0x0), v1149c76(0x20)
    0x75920x1149: v11497592(0xc7c) = CONST 
    0x75b20x1149: JUMP v11497592(0xc7c)

    Begin block 0xc7c0x1149
    prev=[0xc7c0x1149, 0xc6e0x1149], succ=[0xc900x1149, 0xc7c0x1149]
    =================================
    0xc7c0x1149_0x0: vc7c1149_0 = PHI v11c6, v1149c88
    0xc7c0x1149_0x1: vc7c1149_1 = PHI v1149c7a, v1149c84
    0xc7e0x1149: v1149c7e = SLOAD vc7c1149_1
    0xc800x1149: MSTORE vc7c1149_0, v1149c7e
    0xc820x1149: v1149c82(0x1) = CONST 
    0xc840x1149: v1149c84 = ADD v1149c82(0x1), vc7c1149_1
    0xc860x1149: v1149c86(0x20) = CONST 
    0xc880x1149: v1149c88 = ADD v1149c86(0x20), vc7c1149_0
    0xc8b0x1149: v1149c8b = GT v1149c70, v1149c88
    0xc8c0x1149: v1149c8c(0xc7c) = CONST 
    0xc8f0x1149: JUMPI v1149c8c(0xc7c), v1149c8b

    Begin block 0xc900x1149
    prev=[0xc7c0x1149], succ=[0xc990x1149]
    =================================
    0xc920x1149: v1149c92 = SUB v1149c88, v1149c70
    0xc930x1149: v1149c93(0x1f) = CONST 
    0xc950x1149: v1149c95 = AND v1149c93(0x1f), v1149c92
    0xc970x1149: v1149c97 = ADD v1149c70, v1149c95
    0x7f920x1149: v11497f92(0xc99) = CONST 
    0x7fb20x1149: JUMP v11497f92(0xc99)

}

function 0x11eb(v11ebarg0, v11ebarg1, v11ebarg2, v11ebarg3) private {
    Begin block 0x11eb
    prev=[], succ=[0x121c, 0x122c]
    =================================
    0x11ee: v11ee = SLOAD v11ebarg2
    0x11ef: v11ef(0x1) = CONST 
    0x11f2: v11f2(0x1) = CONST 
    0x11f4: v11f4 = AND v11f2(0x1), v11ee
    0x11f5: v11f5 = ISZERO v11f4
    0x11f6: v11f6(0x100) = CONST 
    0x11f9: v11f9 = MUL v11f6(0x100), v11f5
    0x11fa: v11fa = SUB v11f9, v11ef(0x1)
    0x11fb: v11fb = AND v11fa, v11ee
    0x11fc: v11fc(0x2) = CONST 
    0x11ff: v11ff = DIV v11fb, v11fc(0x2)
    0x1201: v1201(0x0) = CONST 
    0x1203: MSTORE v1201(0x0), v11ebarg2
    0x1204: v1204(0x20) = CONST 
    0x1206: v1206(0x0) = CONST 
    0x1208: v1208 = SHA3 v1206(0x0), v1204(0x20)
    0x120a: v120a(0x1f) = CONST 
    0x120c: v120c = ADD v120a(0x1f), v11ff
    0x120d: v120d(0x20) = CONST 
    0x1210: v1210 = DIV v120c, v120d(0x20)
    0x1212: v1212 = ADD v1208, v1210
    0x1215: v1215(0x1f) = CONST 
    0x1217: v1217 = LT v1215(0x1f), v11ebarg0
    0x1218: v1218(0x122c) = CONST 
    0x121b: JUMPI v1218(0x122c), v1217

    Begin block 0x121c
    prev=[0x11eb], succ=[0x1259]
    =================================
    0x121d: v121d = MLOAD v11ebarg1
    0x121e: v121e(0xff) = CONST 
    0x1220: v1220(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v121e(0xff)
    0x1221: v1221 = AND v1220(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v121d
    0x1224: v1224 = ADD v11ebarg0, v11ebarg0
    0x1225: v1225 = OR v1224, v1221
    0x1227: SSTORE v11ebarg2, v1225
    0x1228: v1228(0x1259) = CONST 
    0x122b: JUMP v1228(0x1259)

    Begin block 0x1259
    prev=[0x122c, 0x123e, 0x121c], succ=[0x1d09b]
    =================================
    0x1259_0x1: v1259_1 = PHI v1208, v1253
    0x125b: v125b(0x1d09b) = CONST 
    0x1261: v1261(0x1269) = CONST 
    0x1264: v1264_0 = CALLPRIVATE v1261(0x1269), v1259_1, v1212, v125b(0x1d09b)

    Begin block 0x1d09b
    prev=[0x1259], succ=[]
    =================================
    0x1d09e: RETURNPRIVATE v11ebarg3, v11ebarg2

    Begin block 0x122c
    prev=[0x11eb], succ=[0x123b, 0x1259]
    =================================
    0x122f: v122f = ADD v11ebarg0, v11ebarg0
    0x1230: v1230(0x1) = CONST 
    0x1232: v1232 = ADD v1230(0x1), v122f
    0x1234: SSTORE v11ebarg2, v1232
    0x1236: v1236 = ISZERO v11ebarg0
    0x1237: v1237(0x1259) = CONST 
    0x123a: JUMPI v1237(0x1259), v1236

    Begin block 0x123b
    prev=[0x122c], succ=[0x123e]
    =================================
    0x123d: v123d = ADD v11ebarg1, v11ebarg0
    0x8992: v8992(0x123e) = CONST 
    0x89b2: JUMP v8992(0x123e)

    Begin block 0x123e
    prev=[0x123b, 0x1247], succ=[0x1247, 0x1259]
    =================================
    0x123e_0x2: v123e_2 = PHI v124e, v11ebarg1
    0x1241: v1241 = GT v123d, v123e_2
    0x1242: v1242 = ISZERO v1241
    0x1243: v1243(0x1259) = CONST 
    0x1246: JUMPI v1243(0x1259), v1242

    Begin block 0x1247
    prev=[0x123e], succ=[0x123e]
    =================================
    0x1247_0x1: v1247_1 = PHI v1208, v1253
    0x1247_0x2: v1247_2 = PHI v124e, v11ebarg1
    0x1248: v1248 = MLOAD v1247_2
    0x124a: SSTORE v1247_1, v1248
    0x124c: v124c(0x20) = CONST 
    0x124e: v124e = ADD v124c(0x20), v1247_2
    0x1251: v1251(0x1) = CONST 
    0x1253: v1253 = ADD v1251(0x1), v1247_1
    0x1255: v1255(0x123e) = CONST 
    0x1258: JUMP v1255(0x123e)

}

function 0x1269(v1269arg0, v1269arg1, v1269arg2) private {
    Begin block 0x1269
    prev=[], succ=[0x1283]
    =================================
    0x126a: v126a(0x1283) = CONST 
    0x9392: v9392(0x126f) = CONST 
    0x93b2: v93b2_0 = CALLPRIVATE v9392(0x126f), v1269arg0, v1269arg1, v126a(0x1283)

    Begin block 0x1283
    prev=[0x1269], succ=[]
    =================================
    0x1285: RETURNPRIVATE v1269arg2, v93b2_0

}

function 0x126f(v126farg0, v126farg1, v126farg2) private {
    Begin block 0x126f
    prev=[0x1278], succ=[0x1278, 0x1d0be]
    =================================
    0x126f_0x0: v126f_0 = PHI v127e, v126farg0
    0x1272: v1272 = GT v126farg1, v126f_0
    0x1273: v1273 = ISZERO v1272
    0x1274: v1274(0x1d0be) = CONST 
    0x1277: JUMPI v1274(0x1d0be), v1273

    Begin block 0x1278
    prev=[0x126f], succ=[0x126f]
    =================================
    0x1278: v1278(0x0) = CONST 
    0x1278_0x0: v1278_0 = PHI v127e, v126farg0
    0x127b: SSTORE v1278_0, v1278(0x0)
    0x127c: v127c(0x1) = CONST 
    0x127e: v127e = ADD v127c(0x1), v1278_0
    0x127f: v127f(0x126f) = CONST 
    0x1282: JUMP v127f(0x126f)

    Begin block 0x126f
    prev=[0x1278], succ=[0x1278, 0x1d0be]
    =================================
    0x126f_0x0: v126f_0 = PHI v127e, v126farg0
    0x1272: v1272 = GT v126farg1, v126f_0
    0x1273: v1273 = ISZERO v1272
    0x1274: v1274(0x1d0be) = CONST 
    0x1277: JUMPI v1274(0x1d0be), v1273

    Begin block 0x1d0be
    prev=[0x126f], succ=[]
    =================================
    0x1d0c1: RETURNPRIVATE v126farg2, v126farg1

}

function fallback()() public {
    Begin block 0x148
    prev=[], succ=[0x156, 0x15a]
    =================================
    0x149: v149(0x0) = CONST 
    0x14b: v14b = TIMESTAMP 
    0x14c: v14c(0x8) = CONST 
    0x14e: v14e = SLOAD v14c(0x8)
    0x14f: v14f = LT v14e, v14b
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
    prev=[0x148], succ=[0x164, 0x168]
    =================================
    0x15b: v15b(0x9) = CONST 
    0x15d: v15d = SLOAD v15b(0x9)
    0x15e: v15e = TIMESTAMP 
    0x15f: v15f = LT v15e, v15d
    0x160: v160(0x168) = CONST 
    0x163: JUMPI v160(0x168), v15f

    Begin block 0x164
    prev=[0x15a], succ=[]
    =================================
    0x164: v164(0x0) = CONST 
    0x167: REVERT v164(0x0), v164(0x0)

    Begin block 0x168
    prev=[0x15a], succ=[0x1de, 0x224]
    =================================
    0x169: v169(0x40) = CONST 
    0x16c: v16c = MLOAD v169(0x40)
    0x16d: v16d = CALLER 
    0x16e: v16e(0x1) = CONST 
    0x170: v170(0xa0) = CONST 
    0x172: v172(0x2) = CONST 
    0x174: v174(0x10000000000000000000000000000000000000000) = EXP v172(0x2), v170(0xa0)
    0x175: v175(0xffffffffffffffffffffffffffffffffffffffff) = SUB v174(0x10000000000000000000000000000000000000000), v16e(0x1)
    0x177: v177 = AND v16d, v175(0xffffffffffffffffffffffffffffffffffffffff)
    0x179: MSTORE v16c, v177
    0x17a: v17a = CALLVALUE 
    0x17b: v17b(0x20) = CONST 
    0x17e: v17e = ADD v16c, v17b(0x20)
    0x181: MSTORE v17e, v17a
    0x182: v182(0x60) = CONST 
    0x186: v186 = ADD v16c, v169(0x40)
    0x189: MSTORE v186, v182(0x60)
    0x18a: v18a(0x7) = CONST 
    0x18d: v18d = SLOAD v18a(0x7)
    0x18e: v18e(0x2) = CONST 
    0x190: v190(0x1) = CONST 
    0x193: v193 = AND v18d, v190(0x1)
    0x194: v194 = ISZERO v193
    0x195: v195(0x100) = CONST 
    0x198: v198 = MUL v195(0x100), v194
    0x199: v199(0x0) = CONST 
    0x19b: v19b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v199(0x0)
    0x19c: v19c = ADD v19b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v198
    0x19f: v19f = AND v18d, v19c
    0x1a0: v1a0 = DIV v19f, v18e(0x2)
    0x1a3: v1a3 = ADD v16c, v182(0x60)
    0x1a6: MSTORE v1a3, v1a0
    0x1a7: v1a7(0x643e927b32d5bfd08eccd2fcbd97057ad413850f857a2359639114e8e8dd3d7b) = CONST 
    0x1d1: v1d1(0x80) = CONST 
    0x1d4: v1d4 = ADD v16c, v1d1(0x80)
    0x1d9: v1d9 = ISZERO v1a0
    0x1da: v1da(0x224) = CONST 
    0x1dd: JUMPI v1da(0x224), v1d9

    Begin block 0x1de
    prev=[0x168], succ=[0x1e6, 0x1f9]
    =================================
    0x1df: v1df(0x1f) = CONST 
    0x1e1: v1e1 = LT v1df(0x1f), v1a0
    0x1e2: v1e2(0x1f9) = CONST 
    0x1e5: JUMPI v1e2(0x1f9), v1e1

    Begin block 0x1e6
    prev=[0x1de], succ=[0x224]
    =================================
    0x1e6: v1e6(0x100) = CONST 
    0x1eb: v1eb = SLOAD v18a(0x7)
    0x1ec: v1ec = DIV v1eb, v1e6(0x100)
    0x1ed: v1ed = MUL v1ec, v1e6(0x100)
    0x1ef: MSTORE v1d4, v1ed
    0x1f1: v1f1(0x20) = CONST 
    0x1f3: v1f3 = ADD v1f1(0x20), v1d4
    0x1f5: v1f5(0x224) = CONST 
    0x1f8: JUMP v1f5(0x224)

    Begin block 0x224
    prev=[0x168, 0x1e6, 0x21b], succ=[0x260, 0x264]
    =================================
    0x224_0x2: v224_2 = PHI v1d4, v1f3, v222
    0x22d: v22d(0x40) = CONST 
    0x22f: v22f = MLOAD v22d(0x40)
    0x232: v232 = SUB v224_2, v22f
    0x234: LOG1 v22f, v232, v1a7(0x643e927b32d5bfd08eccd2fcbd97057ad413850f857a2359639114e8e8dd3d7b)
    0x236: v236(0x4) = CONST 
    0x238: v238 = SLOAD v236(0x4)
    0x239: v239(0x6) = CONST 
    0x23b: v23b = SLOAD v239(0x6)
    0x23c: v23c(0x1) = CONST 
    0x23e: v23e(0xa0) = CONST 
    0x240: v240(0x2) = CONST 
    0x242: v242(0x10000000000000000000000000000000000000000) = EXP v240(0x2), v23e(0xa0)
    0x243: v243(0xffffffffffffffffffffffffffffffffffffffff) = SUB v242(0x10000000000000000000000000000000000000000), v23c(0x1)
    0x244: v244 = AND v243(0xffffffffffffffffffffffffffffffffffffffff), v23b
    0x245: v245(0x0) = CONST 
    0x249: MSTORE v245(0x0), v244
    0x24a: v24a(0xb) = CONST 
    0x24c: v24c(0x20) = CONST 
    0x24e: MSTORE v24c(0x20), v24a(0xb)
    0x24f: v24f(0x40) = CONST 
    0x252: v252 = SHA3 v245(0x0), v24f(0x40)
    0x253: v253 = SLOAD v252
    0x254: v254 = CALLVALUE 
    0x257: v257 = MUL v238, v254
    0x25a: v25a = GT v257, v253
    0x25b: v25b = ISZERO v25a
    0x25c: v25c(0x264) = CONST 
    0x25f: JUMPI v25c(0x264), v25b

    Begin block 0x260
    prev=[0x224], succ=[]
    =================================
    0x260: v260(0x0) = CONST 
    0x263: REVERT v260(0x0), v260(0x0)

    Begin block 0x264
    prev=[0x224], succ=[0x287, 0x28b]
    =================================
    0x265: v265(0x1) = CONST 
    0x267: v267(0xa0) = CONST 
    0x269: v269(0x2) = CONST 
    0x26b: v26b(0x10000000000000000000000000000000000000000) = EXP v269(0x2), v267(0xa0)
    0x26c: v26c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v26b(0x10000000000000000000000000000000000000000), v265(0x1)
    0x26d: v26d = CALLER 
    0x26e: v26e = AND v26d, v26c(0xffffffffffffffffffffffffffffffffffffffff)
    0x26f: v26f(0x0) = CONST 
    0x273: MSTORE v26f(0x0), v26e
    0x274: v274(0xb) = CONST 
    0x276: v276(0x20) = CONST 
    0x278: MSTORE v276(0x20), v274(0xb)
    0x279: v279(0x40) = CONST 
    0x27c: v27c = SHA3 v26f(0x0), v279(0x40)
    0x27d: v27d = SLOAD v27c
    0x280: v280 = ADD v27d, v257
    0x281: v281 = LT v280, v27d
    0x282: v282 = ISZERO v281
    0x283: v283(0x28b) = CONST 
    0x286: JUMPI v283(0x28b), v282

    Begin block 0x287
    prev=[0x264], succ=[]
    =================================
    0x287: v287(0x0) = CONST 
    0x28a: REVERT v287(0x0), v287(0x0)

    Begin block 0x28b
    prev=[0x264], succ=[]
    =================================
    0x28c: v28c(0x6) = CONST 
    0x28f: v28f = SLOAD v28c(0x6)
    0x290: v290(0x1) = CONST 
    0x292: v292(0xa0) = CONST 
    0x294: v294(0x2) = CONST 
    0x296: v296(0x10000000000000000000000000000000000000000) = EXP v294(0x2), v292(0xa0)
    0x297: v297(0xffffffffffffffffffffffffffffffffffffffff) = SUB v296(0x10000000000000000000000000000000000000000), v290(0x1)
    0x29a: v29a = AND v297(0xffffffffffffffffffffffffffffffffffffffff), v28f
    0x29b: v29b(0x0) = CONST 
    0x29f: MSTORE v29b(0x0), v29a
    0x2a0: v2a0(0xb) = CONST 
    0x2a2: v2a2(0x20) = CONST 
    0x2a6: MSTORE v2a2(0x20), v2a0(0xb)
    0x2a7: v2a7(0x40) = CONST 
    0x2ab: v2ab = SHA3 v29b(0x0), v2a7(0x40)
    0x2ad: v2ad = SLOAD v2ab
    0x2b0: v2b0 = SUB v2ad, v257
    0x2b2: SSTORE v2ab, v2b0
    0x2b3: v2b3 = CALLER 
    0x2b5: v2b5 = AND v297(0xffffffffffffffffffffffffffffffffffffffff), v2b3
    0x2b8: MSTORE v29b(0x0), v2b5
    0x2bc: v2bc = SHA3 v29b(0x0), v2a7(0x40)
    0x2be: v2be = SLOAD v2bc
    0x2c0: v2c0 = ADD v257, v2be
    0x2c2: SSTORE v2bc, v2c0
    0x2c4: v2c4 = SLOAD v28c(0x6)
    0x2c6: v2c6 = MLOAD v2a7(0x40)
    0x2c9: MSTORE v2c6, v257
    0x2cb: v2cb = MLOAD v2a7(0x40)
    0x2cf: v2cf = AND v297(0xffffffffffffffffffffffffffffffffffffffff), v2c4
    0x2d1: v2d1(0x0) = CONST 
    0x2d4: v2d4 = MLOAD v2d1(0x0)
    0x2d5: v2d5(0x20) = CONST 
    0x2d7: v2d7(0x1287) = CONST 
    0x2df: MSTORE v2d1(0x0), v2d4
    0x2e4: v2e4 = SUB v2c6, v2cb
    0x2e7: v2e7 = ADD v2a2(0x20), v2e4
    0x2e9: LOG3 v2cb, v2e7, v4ba10(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v2cf, v2b5
    0x2eb: STOP 
    0x4ba10: v4ba10(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1f9
    prev=[0x1de], succ=[0x207]
    =================================
    0x1fb: v1fb = ADD v1d4, v1a0
    0x1fe: v1fe(0x0) = CONST 
    0x200: MSTORE v1fe(0x0), v18a(0x7)
    0x201: v201(0x20) = CONST 
    0x203: v203(0x0) = CONST 
    0x205: v205 = SHA3 v203(0x0), v201(0x20)
    0x2592: v2592(0x207) = CONST 
    0x25b2: JUMP v2592(0x207)

    Begin block 0x207
    prev=[0x1f9, 0x207], succ=[0x207, 0x21b]
    =================================
    0x207_0x0: v207_0 = PHI v1d4, v213
    0x207_0x1: v207_1 = PHI v205, v20f
    0x209: v209 = SLOAD v207_1
    0x20b: MSTORE v207_0, v209
    0x20d: v20d(0x1) = CONST 
    0x20f: v20f = ADD v20d(0x1), v207_1
    0x211: v211(0x20) = CONST 
    0x213: v213 = ADD v211(0x20), v207_0
    0x216: v216 = GT v1fb, v213
    0x217: v217(0x207) = CONST 
    0x21a: JUMPI v217(0x207), v216

    Begin block 0x21b
    prev=[0x207], succ=[0x224]
    =================================
    0x21d: v21d = SUB v213, v1fb
    0x21e: v21e(0x1f) = CONST 
    0x220: v220 = AND v21e(0x1f), v21d
    0x222: v222 = ADD v1fb, v220
    0x2f92: v2f92(0x224) = CONST 
    0x2fb2: JUMP v2f92(0x224)

}

function name()() public {
    Begin block 0x2ec
    prev=[], succ=[0x2f4, 0x2f8]
    =================================
    0x2ed: v2ed = CALLVALUE 
    0x2ef: v2ef = ISZERO v2ed
    0x2f0: v2f0(0x2f8) = CONST 
    0x2f3: JUMPI v2f0(0x2f8), v2ef

    Begin block 0x2f4
    prev=[0x2ec], succ=[]
    =================================
    0x2f4: v2f4(0x0) = CONST 
    0x2f7: REVERT v2f4(0x0), v2f4(0x0)

    Begin block 0x2f8
    prev=[0x2ec], succ=[0x12784]
    =================================
    0x2fa: v2fa(0x12784) = CONST 
    0x2fd: v2fd(0x73f) = CONST 
    0x300: v300_0, v300_1 = CALLPRIVATE v2fd(0x73f), v2fa(0x12784)

    Begin block 0x12784
    prev=[0x2f8], succ=[0x3230x2ec]
    =================================
    0x12785: v12785(0x40) = CONST 
    0x12788: v12788 = MLOAD v12785(0x40)
    0x12789: v12789(0x20) = CONST 
    0x1278d: MSTORE v12788, v12789(0x20)
    0x1278f: v1278f = MLOAD v300_0
    0x12792: v12792 = ADD v12788, v12789(0x20)
    0x12793: MSTORE v12792, v1278f
    0x12795: v12795 = MLOAD v300_0
    0x1279c: v1279c = ADD v12788, v12785(0x40)
    0x1279f: v1279f = ADD v300_0, v12789(0x20)
    0x127a4: v127a4(0x0) = CONST 
    0x15e15: v15e15(0x323) = CONST 
    0x15e35: JUMP v15e15(0x323)

    Begin block 0x3230x2ec
    prev=[0x12784, 0x32c0x2ec], succ=[0x33b0x2ec, 0x32c0x2ec]
    =================================
    0x3230x2ec_0x0: v3232ec_0 = PHI v127a4(0x0), v2ec336
    0x3260x2ec: v2ec326 = LT v3232ec_0, v12795
    0x3270x2ec: v2ec327 = ISZERO v2ec326
    0x3280x2ec: v2ec328(0x33b) = CONST 
    0x32b0x2ec: JUMPI v2ec328(0x33b), v2ec327

    Begin block 0x33b0x2ec
    prev=[0x3230x2ec], succ=[0x3680x2ec, 0x34f0x2ec]
    =================================
    0x3440x2ec: v2ec344 = ADD v12795, v1279c
    0x3460x2ec: v2ec346(0x1f) = CONST 
    0x3480x2ec: v2ec348 = AND v2ec346(0x1f), v12795
    0x34a0x2ec: v2ec34a = ISZERO v2ec348
    0x34b0x2ec: v2ec34b(0x368) = CONST 
    0x34e0x2ec: JUMPI v2ec34b(0x368), v2ec34a

    Begin block 0x3680x2ec
    prev=[0x33b0x2ec, 0x34f0x2ec], succ=[]
    =================================
    0x3680x2ec_0x1: v3682ec_1 = PHI v2ec365, v2ec344
    0x36e0x2ec: v2ec36e(0x40) = CONST 
    0x3700x2ec: v2ec370 = MLOAD v2ec36e(0x40)
    0x3730x2ec: v2ec373 = SUB v3682ec_1, v2ec370
    0x3750x2ec: RETURN v2ec370, v2ec373

    Begin block 0x34f0x2ec
    prev=[0x33b0x2ec], succ=[0x3680x2ec]
    =================================
    0x3510x2ec: v2ec351 = SUB v2ec344, v2ec348
    0x3530x2ec: v2ec353 = MLOAD v2ec351
    0x3540x2ec: v2ec354(0x1) = CONST 
    0x3570x2ec: v2ec357(0x20) = CONST 
    0x3590x2ec: v2ec359 = SUB v2ec357(0x20), v2ec348
    0x35a0x2ec: v2ec35a(0x100) = CONST 
    0x35d0x2ec: v2ec35d = EXP v2ec35a(0x100), v2ec359
    0x35e0x2ec: v2ec35e = SUB v2ec35d, v2ec354(0x1)
    0x35f0x2ec: v2ec35f = NOT v2ec35e
    0x3600x2ec: v2ec360 = AND v2ec35f, v2ec353
    0x3620x2ec: MSTORE v2ec351, v2ec360
    0x3630x2ec: v2ec363(0x20) = CONST 
    0x3650x2ec: v2ec365 = ADD v2ec363(0x20), v2ec351
    0x43920x2ec: v2ec4392(0x368) = CONST 
    0x43b20x2ec: JUMP v2ec4392(0x368)

    Begin block 0x32c0x2ec
    prev=[0x3230x2ec], succ=[0x3230x2ec]
    =================================
    0x32c0x2ec_0x0: v32c2ec_0 = PHI v127a4(0x0), v2ec336
    0x32e0x2ec: v2ec32e = ADD v32c2ec_0, v1279f
    0x32f0x2ec: v2ec32f = MLOAD v2ec32e
    0x3320x2ec: v2ec332 = ADD v32c2ec_0, v1279c
    0x3330x2ec: MSTORE v2ec332, v2ec32f
    0x3340x2ec: v2ec334(0x20) = CONST 
    0x3360x2ec: v2ec336 = ADD v2ec334(0x20), v32c2ec_0
    0x3370x2ec: v2ec337(0x323) = CONST 
    0x33a0x2ec: JUMP v2ec337(0x323)

}

function admin_transfer(address,uint256)() public {
    Begin block 0x376
    prev=[], succ=[0x37e, 0x382]
    =================================
    0x377: v377 = CALLVALUE 
    0x379: v379 = ISZERO v377
    0x37a: v37a(0x382) = CONST 
    0x37d: JUMPI v37a(0x382), v379

    Begin block 0x37e
    prev=[0x376], succ=[]
    =================================
    0x37e: v37e(0x0) = CONST 
    0x381: REVERT v37e(0x0), v37e(0x0)

    Begin block 0x382
    prev=[0x376], succ=[0x7cd]
    =================================
    0x384: v384(0x15e55) = CONST 
    0x387: v387(0x1) = CONST 
    0x389: v389(0xa0) = CONST 
    0x38b: v38b(0x2) = CONST 
    0x38d: v38d(0x10000000000000000000000000000000000000000) = EXP v38b(0x2), v389(0xa0)
    0x38e: v38e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v38d(0x10000000000000000000000000000000000000000), v387(0x1)
    0x38f: v38f(0x4) = CONST 
    0x391: v391 = CALLDATALOAD v38f(0x4)
    0x392: v392 = AND v391, v38e(0xffffffffffffffffffffffffffffffffffffffff)
    0x393: v393(0x24) = CONST 
    0x395: v395 = CALLDATALOAD v393(0x24)
    0x396: v396(0x7cd) = CONST 
    0x399: JUMP v396(0x7cd)

    Begin block 0x7cd
    prev=[0x382], succ=[0x7e4, 0x7e5]
    =================================
    0x7ce: v7ce(0x6) = CONST 
    0x7d0: v7d0 = SLOAD v7ce(0x6)
    0x7d1: v7d1 = CALLER 
    0x7d2: v7d2(0x1) = CONST 
    0x7d4: v7d4(0xa0) = CONST 
    0x7d6: v7d6(0x2) = CONST 
    0x7d8: v7d8(0x10000000000000000000000000000000000000000) = EXP v7d6(0x2), v7d4(0xa0)
    0x7d9: v7d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7d8(0x10000000000000000000000000000000000000000), v7d2(0x1)
    0x7dc: v7dc = AND v7d9(0xffffffffffffffffffffffffffffffffffffffff), v7d1
    0x7de: v7de = AND v7d0, v7d9(0xffffffffffffffffffffffffffffffffffffffff)
    0x7df: v7df = EQ v7de, v7dc
    0x7e0: v7e0(0x7e5) = CONST 
    0x7e3: JUMPI v7e0(0x7e5), v7df

    Begin block 0x7e4
    prev=[0x7cd], succ=[]
    =================================
    0x7e4: THROW 

    Begin block 0x7e5
    prev=[0x7cd], succ=[0x80b, 0x80f]
    =================================
    0x7e6: v7e6(0x3) = CONST 
    0x7e8: v7e8 = SLOAD v7e6(0x3)
    0x7e9: v7e9(0x1) = CONST 
    0x7eb: v7eb(0xa0) = CONST 
    0x7ed: v7ed(0x2) = CONST 
    0x7ef: v7ef(0x10000000000000000000000000000000000000000) = EXP v7ed(0x2), v7eb(0xa0)
    0x7f0: v7f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ef(0x10000000000000000000000000000000000000000), v7e9(0x1)
    0x7f1: v7f1 = CALLER 
    0x7f2: v7f2 = AND v7f1, v7f0(0xffffffffffffffffffffffffffffffffffffffff)
    0x7f3: v7f3(0x0) = CONST 
    0x7f7: MSTORE v7f3(0x0), v7f2
    0x7f8: v7f8(0xb) = CONST 
    0x7fa: v7fa(0x20) = CONST 
    0x7fc: MSTORE v7fa(0x20), v7f8(0xb)
    0x7fd: v7fd(0x40) = CONST 
    0x800: v800 = SHA3 v7f3(0x0), v7fd(0x40)
    0x801: v801 = SLOAD v800
    0x804: v804 = MUL v395, v7e8
    0x805: v805 = GT v804, v801
    0x806: v806 = ISZERO v805
    0x807: v807(0x80f) = CONST 
    0x80a: JUMPI v807(0x80f), v806

    Begin block 0x80b
    prev=[0x7e5], succ=[]
    =================================
    0x80b: v80b(0x0) = CONST 
    0x80e: REVERT v80b(0x0), v80b(0x0)

    Begin block 0x80f
    prev=[0x7e5], succ=[0x836, 0x83a]
    =================================
    0x810: v810(0x1) = CONST 
    0x812: v812(0xa0) = CONST 
    0x814: v814(0x2) = CONST 
    0x816: v816(0x10000000000000000000000000000000000000000) = EXP v814(0x2), v812(0xa0)
    0x817: v817(0xffffffffffffffffffffffffffffffffffffffff) = SUB v816(0x10000000000000000000000000000000000000000), v810(0x1)
    0x819: v819 = AND v392, v817(0xffffffffffffffffffffffffffffffffffffffff)
    0x81a: v81a(0x0) = CONST 
    0x81e: MSTORE v81a(0x0), v819
    0x81f: v81f(0xb) = CONST 
    0x821: v821(0x20) = CONST 
    0x823: MSTORE v821(0x20), v81f(0xb)
    0x824: v824(0x40) = CONST 
    0x827: v827 = SHA3 v81a(0x0), v824(0x40)
    0x828: v828 = SLOAD v827
    0x829: v829(0x3) = CONST 
    0x82b: v82b = SLOAD v829(0x3)
    0x82d: v82d = MUL v395, v82b
    0x82f: v82f = ADD v828, v82d
    0x830: v830 = LT v82f, v828
    0x831: v831 = ISZERO v830
    0x832: v832(0x83a) = CONST 
    0x835: JUMPI v832(0x83a), v831

    Begin block 0x836
    prev=[0x80f], succ=[]
    =================================
    0x836: v836(0x0) = CONST 
    0x839: REVERT v836(0x0), v836(0x0)

    Begin block 0x83a
    prev=[0x80f], succ=[0x15e55]
    =================================
    0x83b: v83b(0x3) = CONST 
    0x83e: v83e = SLOAD v83b(0x3)
    0x83f: v83f(0x1) = CONST 
    0x841: v841(0xa0) = CONST 
    0x843: v843(0x2) = CONST 
    0x845: v845(0x10000000000000000000000000000000000000000) = EXP v843(0x2), v841(0xa0)
    0x846: v846(0xffffffffffffffffffffffffffffffffffffffff) = SUB v845(0x10000000000000000000000000000000000000000), v83f(0x1)
    0x847: v847 = CALLER 
    0x849: v849 = AND v846(0xffffffffffffffffffffffffffffffffffffffff), v847
    0x84a: v84a(0x0) = CONST 
    0x84e: MSTORE v84a(0x0), v849
    0x84f: v84f(0xb) = CONST 
    0x851: v851(0x20) = CONST 
    0x855: MSTORE v851(0x20), v84f(0xb)
    0x856: v856(0x40) = CONST 
    0x85a: v85a = SHA3 v84a(0x0), v856(0x40)
    0x85c: v85c = SLOAD v85a
    0x85f: v85f = MUL v395, v83e
    0x862: v862 = SUB v85c, v85f
    0x865: SSTORE v85a, v862
    0x867: v867 = SLOAD v83b(0x3)
    0x86a: v86a = AND v392, v846(0xffffffffffffffffffffffffffffffffffffffff)
    0x86d: MSTORE v84a(0x0), v86a
    0x871: v871 = SHA3 v84a(0x0), v856(0x40)
    0x873: v873 = SLOAD v871
    0x876: v876 = MUL v395, v867
    0x87a: v87a = ADD v876, v873
    0x87d: SSTORE v871, v87a
    0x87f: v87f = SLOAD v83b(0x3)
    0x881: v881 = MLOAD v856(0x40)
    0x884: v884 = MUL v395, v87f
    0x886: MSTORE v881, v884
    0x888: v888 = MLOAD v856(0x40)
    0x88b: v88b(0x0) = CONST 
    0x88e: v88e = MLOAD v88b(0x0)
    0x88f: v88f(0x20) = CONST 
    0x891: v891(0x1287) = CONST 
    0x899: MSTORE v88b(0x0), v88e
    0x89e: v89e = SUB v881, v888
    0x89f: v89f = ADD v89e, v851(0x20)
    0x8a1: LOG3 v888, v89f, v5c810(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v849, v86a
    0x8a4: JUMP v384(0x15e55)
    0x5c810: v5c810(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x15e55
    prev=[0x83a], succ=[]
    =================================
    0x15e56: STOP 

}

function totalSupply()() public {
    Begin block 0x39c
    prev=[], succ=[0x3a4, 0x3a8]
    =================================
    0x39d: v39d = CALLVALUE 
    0x39f: v39f = ISZERO v39d
    0x3a0: v3a0(0x3a8) = CONST 
    0x3a3: JUMPI v3a0(0x3a8), v39f

    Begin block 0x3a4
    prev=[0x39c], succ=[]
    =================================
    0x3a4: v3a4(0x0) = CONST 
    0x3a7: REVERT v3a4(0x0), v3a4(0x0)

    Begin block 0x3a8
    prev=[0x39c], succ=[0x8a5]
    =================================
    0x3aa: v3aa(0x15e76) = CONST 
    0x3ad: v3ad(0x8a5) = CONST 
    0x3b0: JUMP v3ad(0x8a5)

    Begin block 0x8a5
    prev=[0x3a8], succ=[0x15e76]
    =================================
    0x8a6: v8a6(0x5) = CONST 
    0x8a8: v8a8 = SLOAD v8a6(0x5)
    0x8aa: JUMP v3aa(0x15e76)

    Begin block 0x15e76
    prev=[0x8a5], succ=[]
    =================================
    0x15e77: v15e77(0x40) = CONST 
    0x15e7a: v15e7a = MLOAD v15e77(0x40)
    0x15e7d: MSTORE v15e7a, v8a8
    0x15e7e: v15e7e = MLOAD v15e77(0x40)
    0x15e82: v15e82 = SUB v15e7a, v15e7e
    0x15e83: v15e83(0x20) = CONST 
    0x15e85: v15e85 = ADD v15e83(0x20), v15e82
    0x15e87: RETURN v15e7e, v15e85

}

function status()() public {
    Begin block 0x3c3
    prev=[], succ=[0x3cb, 0x3cf]
    =================================
    0x3c4: v3c4 = CALLVALUE 
    0x3c6: v3c6 = ISZERO v3c4
    0x3c7: v3c7(0x3cf) = CONST 
    0x3ca: JUMPI v3c7(0x3cf), v3c6

    Begin block 0x3cb
    prev=[0x3c3], succ=[]
    =================================
    0x3cb: v3cb(0x0) = CONST 
    0x3ce: REVERT v3cb(0x0), v3cb(0x0)

    Begin block 0x3cf
    prev=[0x3c3], succ=[0x15ea7]
    =================================
    0x3d1: v3d1(0x15ea7) = CONST 
    0x3d4: v3d4(0x8ab) = CONST 
    0x3d7: v3d7_0, v3d7_1 = CALLPRIVATE v3d4(0x8ab), v3d1(0x15ea7)

    Begin block 0x15ea7
    prev=[0x3cf], succ=[0x3230x3c3]
    =================================
    0x15ea8: v15ea8(0x40) = CONST 
    0x15eab: v15eab = MLOAD v15ea8(0x40)
    0x15eac: v15eac(0x20) = CONST 
    0x15eb0: MSTORE v15eab, v15eac(0x20)
    0x15eb2: v15eb2 = MLOAD v3d7_0
    0x15eb5: v15eb5 = ADD v15eab, v15eac(0x20)
    0x15eb6: MSTORE v15eb5, v15eb2
    0x15eb8: v15eb8 = MLOAD v3d7_0
    0x15ebf: v15ebf = ADD v15eab, v15ea8(0x40)
    0x15ec2: v15ec2 = ADD v3d7_0, v15eac(0x20)
    0x15ec7: v15ec7(0x0) = CONST 
    0x19538: v19538(0x323) = CONST 
    0x19558: JUMP v19538(0x323)

    Begin block 0x3230x3c3
    prev=[0x15ea7, 0x32c0x3c3], succ=[0x32c0x3c3, 0x33b0x3c3]
    =================================
    0x3230x3c3_0x0: v3233c3_0 = PHI v15ec7(0x0), v3c3336
    0x3260x3c3: v3c3326 = LT v3233c3_0, v15eb8
    0x3270x3c3: v3c3327 = ISZERO v3c3326
    0x3280x3c3: v3c3328(0x33b) = CONST 
    0x32b0x3c3: JUMPI v3c3328(0x33b), v3c3327

    Begin block 0x32c0x3c3
    prev=[0x3230x3c3], succ=[0x3230x3c3]
    =================================
    0x32c0x3c3_0x0: v32c3c3_0 = PHI v15ec7(0x0), v3c3336
    0x32e0x3c3: v3c332e = ADD v32c3c3_0, v15ec2
    0x32f0x3c3: v3c332f = MLOAD v3c332e
    0x3320x3c3: v3c3332 = ADD v32c3c3_0, v15ebf
    0x3330x3c3: MSTORE v3c3332, v3c332f
    0x3340x3c3: v3c3334(0x20) = CONST 
    0x3360x3c3: v3c3336 = ADD v3c3334(0x20), v32c3c3_0
    0x3370x3c3: v3c3337(0x323) = CONST 
    0x33a0x3c3: JUMP v3c3337(0x323)

    Begin block 0x33b0x3c3
    prev=[0x3230x3c3], succ=[0x34f0x3c3, 0x3680x3c3]
    =================================
    0x3440x3c3: v3c3344 = ADD v15eb8, v15ebf
    0x3460x3c3: v3c3346(0x1f) = CONST 
    0x3480x3c3: v3c3348 = AND v3c3346(0x1f), v15eb8
    0x34a0x3c3: v3c334a = ISZERO v3c3348
    0x34b0x3c3: v3c334b(0x368) = CONST 
    0x34e0x3c3: JUMPI v3c334b(0x368), v3c334a

    Begin block 0x34f0x3c3
    prev=[0x33b0x3c3], succ=[0x3680x3c3]
    =================================
    0x3510x3c3: v3c3351 = SUB v3c3344, v3c3348
    0x3530x3c3: v3c3353 = MLOAD v3c3351
    0x3540x3c3: v3c3354(0x1) = CONST 
    0x3570x3c3: v3c3357(0x20) = CONST 
    0x3590x3c3: v3c3359 = SUB v3c3357(0x20), v3c3348
    0x35a0x3c3: v3c335a(0x100) = CONST 
    0x35d0x3c3: v3c335d = EXP v3c335a(0x100), v3c3359
    0x35e0x3c3: v3c335e = SUB v3c335d, v3c3354(0x1)
    0x35f0x3c3: v3c335f = NOT v3c335e
    0x3600x3c3: v3c3360 = AND v3c335f, v3c3353
    0x3620x3c3: MSTORE v3c3351, v3c3360
    0x3630x3c3: v3c3363(0x20) = CONST 
    0x3650x3c3: v3c3365 = ADD v3c3363(0x20), v3c3351
    0x43920x3c3: v3c34392(0x368) = CONST 
    0x43b20x3c3: JUMP v3c34392(0x368)

    Begin block 0x3680x3c3
    prev=[0x33b0x3c3, 0x34f0x3c3], succ=[]
    =================================
    0x3680x3c3_0x1: v3683c3_1 = PHI v3c3365, v3c3344
    0x36e0x3c3: v3c336e(0x40) = CONST 
    0x3700x3c3: v3c3370 = MLOAD v3c336e(0x40)
    0x3730x3c3: v3c3373 = SUB v3683c3_1, v3c3370
    0x3750x3c3: RETURN v3c3370, v3c3373

}

function change_owner(address)() public {
    Begin block 0x3d8
    prev=[], succ=[0x3e0, 0x3e4]
    =================================
    0x3d9: v3d9 = CALLVALUE 
    0x3db: v3db = ISZERO v3d9
    0x3dc: v3dc(0x3e4) = CONST 
    0x3df: JUMPI v3dc(0x3e4), v3db

    Begin block 0x3e0
    prev=[0x3d8], succ=[]
    =================================
    0x3e0: v3e0(0x0) = CONST 
    0x3e3: REVERT v3e0(0x0), v3e0(0x0)

    Begin block 0x3e4
    prev=[0x3d8], succ=[0x906]
    =================================
    0x3e6: v3e6(0x19578) = CONST 
    0x3e9: v3e9(0x1) = CONST 
    0x3eb: v3eb(0xa0) = CONST 
    0x3ed: v3ed(0x2) = CONST 
    0x3ef: v3ef(0x10000000000000000000000000000000000000000) = EXP v3ed(0x2), v3eb(0xa0)
    0x3f0: v3f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3ef(0x10000000000000000000000000000000000000000), v3e9(0x1)
    0x3f1: v3f1(0x4) = CONST 
    0x3f3: v3f3 = CALLDATALOAD v3f1(0x4)
    0x3f4: v3f4 = AND v3f3, v3f0(0xffffffffffffffffffffffffffffffffffffffff)
    0x3f5: v3f5(0x906) = CONST 
    0x3f8: JUMP v3f5(0x906)

    Begin block 0x906
    prev=[0x3e4], succ=[0x920, 0x921]
    =================================
    0x907: v907(0x6) = CONST 
    0x909: v909 = SLOAD v907(0x6)
    0x90a: v90a(0x0) = CONST 
    0x90d: v90d = CALLER 
    0x90e: v90e(0x1) = CONST 
    0x910: v910(0xa0) = CONST 
    0x912: v912(0x2) = CONST 
    0x914: v914(0x10000000000000000000000000000000000000000) = EXP v912(0x2), v910(0xa0)
    0x915: v915(0xffffffffffffffffffffffffffffffffffffffff) = SUB v914(0x10000000000000000000000000000000000000000), v90e(0x1)
    0x918: v918 = AND v915(0xffffffffffffffffffffffffffffffffffffffff), v90d
    0x91a: v91a = AND v909, v915(0xffffffffffffffffffffffffffffffffffffffff)
    0x91b: v91b = EQ v91a, v918
    0x91c: v91c(0x921) = CONST 
    0x91f: JUMPI v91c(0x921), v91b

    Begin block 0x920
    prev=[0x906], succ=[]
    =================================
    0x920: THROW 

    Begin block 0x921
    prev=[0x906], succ=[0x19578]
    =================================
    0x922: v922(0x6) = CONST 
    0x925: v925 = SLOAD v922(0x6)
    0x926: v926(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x93b: v93b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v926(0xffffffffffffffffffffffffffffffffffffffff)
    0x93c: v93c = AND v93b(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v925
    0x93d: v93d(0x1) = CONST 
    0x93f: v93f(0xa0) = CONST 
    0x941: v941(0x2) = CONST 
    0x943: v943(0x10000000000000000000000000000000000000000) = EXP v941(0x2), v93f(0xa0)
    0x944: v944(0xffffffffffffffffffffffffffffffffffffffff) = SUB v943(0x10000000000000000000000000000000000000000), v93d(0x1)
    0x946: v946 = AND v3f4, v944(0xffffffffffffffffffffffffffffffffffffffff)
    0x947: v947 = OR v946, v93c
    0x949: SSTORE v922(0x6), v947
    0x94a: v94a(0x40) = CONST 
    0x94d: v94d = MLOAD v94a(0x40)
    0x94e: v94e(0x20) = CONST 
    0x952: MSTORE v94d, v94e(0x20)
    0x953: v953(0xc) = CONST 
    0x957: v957 = ADD v94d, v94e(0x20)
    0x958: MSTORE v957, v953(0xc)
    0x959: v959(0x4f776e65725f6368616e67650000000000000000000000000000000000000000) = CONST 
    0x97c: v97c = ADD v94a(0x40), v94d
    0x97d: MSTORE v97c, v959(0x4f776e65725f6368616e67650000000000000000000000000000000000000000)
    0x97f: v97f = MLOAD v94a(0x40)
    0x980: v980(0x2f7f2e67f7683250900df262fcd6a999eb79ee7eed5f441844a2ae81c68433db) = CONST 
    0x9a2: v9a2(0x60) = CONST 
    0x9a7: v9a7 = SUB v94d, v97f
    0x9a8: v9a8 = ADD v9a7, v9a2(0x60)
    0x9aa: LOG1 v97f, v9a8, v980(0x2f7f2e67f7683250900df262fcd6a999eb79ee7eed5f441844a2ae81c68433db)
    0x9ac: v9ac(0x1) = CONST 
    0x9b1: JUMP v3e6(0x19578)

    Begin block 0x19578
    prev=[0x921], succ=[]
    =================================
    0x19579: v19579(0x40) = CONST 
    0x1957c: v1957c = MLOAD v19579(0x40)
    0x1957e: v1957e = ISZERO v9ac(0x1)
    0x1957f: v1957f = ISZERO v1957e
    0x19581: MSTORE v1957c, v1957f
    0x19582: v19582 = MLOAD v19579(0x40)
    0x19586: v19586 = SUB v1957c, v19582
    0x19587: v19587(0x20) = CONST 
    0x19589: v19589 = ADD v19587(0x20), v19586
    0x1958b: RETURN v19582, v19589

}

function decimals()() public {
    Begin block 0x40d
    prev=[], succ=[0x415, 0x419]
    =================================
    0x40e: v40e = CALLVALUE 
    0x410: v410 = ISZERO v40e
    0x411: v411(0x419) = CONST 
    0x414: JUMPI v411(0x419), v410

    Begin block 0x415
    prev=[0x40d], succ=[]
    =================================
    0x415: v415(0x0) = CONST 
    0x418: REVERT v415(0x0), v415(0x0)

    Begin block 0x419
    prev=[0x40d], succ=[0x9b2]
    =================================
    0x41b: v41b(0x422) = CONST 
    0x41e: v41e(0x9b2) = CONST 
    0x421: JUMP v41e(0x9b2)

    Begin block 0x9b2
    prev=[0x419], succ=[0x422]
    =================================
    0x9b3: v9b3(0x2) = CONST 
    0x9b5: v9b5 = SLOAD v9b3(0x2)
    0x9b6: v9b6(0xff) = CONST 
    0x9b8: v9b8 = AND v9b6(0xff), v9b5
    0x9ba: JUMP v41b(0x422)

    Begin block 0x422
    prev=[0x9b2], succ=[]
    =================================
    0x423: v423(0x40) = CONST 
    0x426: v426 = MLOAD v423(0x40)
    0x427: v427(0xff) = CONST 
    0x42b: v42b = AND v9b8, v427(0xff)
    0x42d: MSTORE v426, v42b
    0x42e: v42e = MLOAD v423(0x40)
    0x432: v432 = SUB v426, v42e
    0x433: v433(0x20) = CONST 
    0x435: v435 = ADD v433(0x20), v432
    0x437: RETURN v42e, v435

}

function start_token_time()() public {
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
    prev=[0x438], succ=[0x9bb]
    =================================
    0x446: v446(0x195ab) = CONST 
    0x449: v449(0x9bb) = CONST 
    0x44c: JUMP v449(0x9bb)

    Begin block 0x9bb
    prev=[0x444], succ=[0x195ab]
    =================================
    0x9bc: v9bc(0x8) = CONST 
    0x9be: v9be = SLOAD v9bc(0x8)
    0x9c0: JUMP v446(0x195ab)

    Begin block 0x195ab
    prev=[0x9bb], succ=[]
    =================================
    0x195ac: v195ac(0x40) = CONST 
    0x195af: v195af = MLOAD v195ac(0x40)
    0x195b2: MSTORE v195af, v9be
    0x195b3: v195b3 = MLOAD v195ac(0x40)
    0x195b7: v195b7 = SUB v195af, v195b3
    0x195b8: v195b8(0x20) = CONST 
    0x195ba: v195ba = ADD v195b8(0x20), v195b7
    0x195bc: RETURN v195b3, v195ba

}

function change_time_stamp_status(uint256,uint256,string)() public {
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
    prev=[0x44d], succ=[0x9c1]
    =================================
    0x45b: v45b(0x40) = CONST 
    0x45e: v45e = MLOAD v45b(0x40)
    0x45f: v45f(0x20) = CONST 
    0x461: v461(0x4) = CONST 
    0x463: v463(0x44) = CONST 
    0x465: v465 = CALLDATALOAD v463(0x44)
    0x468: v468 = ADD v465, v461(0x4)
    0x469: v469 = CALLDATALOAD v468
    0x46a: v46a(0x1f) = CONST 
    0x46d: v46d = ADD v469, v46a(0x1f)
    0x470: v470 = DIV v46d, v45f(0x20)
    0x472: v472 = MUL v45f(0x20), v470
    0x474: v474 = ADD v45e, v472
    0x476: v476 = ADD v45f(0x20), v474
    0x479: MSTORE v45b(0x40), v476
    0x47c: MSTORE v45e, v469
    0x47d: v47d(0x195dc) = CONST 
    0x482: v482 = CALLDATALOAD v461(0x4)
    0x484: v484(0x24) = CONST 
    0x487: v487 = CALLDATALOAD v484(0x24)
    0x489: v489 = CALLDATASIZE 
    0x48c: v48c(0x64) = CONST 
    0x490: v490 = ADD v484(0x24), v465
    0x496: v496 = ADD v45e, v45f(0x20)
    0x49c: CALLDATACOPY v496, v490, v469
    0x4a1: v4a1(0x9c1) = CONST 
    0x4ac: JUMP v4a1(0x9c1)

    Begin block 0x9c1
    prev=[0x459], succ=[0x9db, 0x9dc]
    =================================
    0x9c2: v9c2(0x6) = CONST 
    0x9c4: v9c4 = SLOAD v9c2(0x6)
    0x9c5: v9c5(0x0) = CONST 
    0x9c8: v9c8 = CALLER 
    0x9c9: v9c9(0x1) = CONST 
    0x9cb: v9cb(0xa0) = CONST 
    0x9cd: v9cd(0x2) = CONST 
    0x9cf: v9cf(0x10000000000000000000000000000000000000000) = EXP v9cd(0x2), v9cb(0xa0)
    0x9d0: v9d0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9cf(0x10000000000000000000000000000000000000000), v9c9(0x1)
    0x9d3: v9d3 = AND v9d0(0xffffffffffffffffffffffffffffffffffffffff), v9c8
    0x9d5: v9d5 = AND v9c4, v9d0(0xffffffffffffffffffffffffffffffffffffffff)
    0x9d6: v9d6 = EQ v9d5, v9d3
    0x9d7: v9d7(0x9dc) = CONST 
    0x9da: JUMPI v9d7(0x9dc), v9d6

    Begin block 0x9db
    prev=[0x9c1], succ=[]
    =================================
    0x9db: THROW 

    Begin block 0x9dc
    prev=[0x9c1], succ=[0x9f9]
    =================================
    0x9dd: v9dd(0x8) = CONST 
    0x9e1: SSTORE v9dd(0x8), v482
    0x9e2: v9e2(0x9) = CONST 
    0x9e6: SSTORE v9e2(0x9), v487
    0x9e8: v9e8 = MLOAD v45e
    0x9e9: v9e9(0x9f9) = CONST 
    0x9ed: v9ed(0x7) = CONST 
    0x9f0: v9f0(0x20) = CONST 
    0x9f3: v9f3 = ADD v45e, v9f0(0x20)
    0x9f5: v9f5(0x11eb) = CONST 
    0x9f8: v9f8_0 = CALLPRIVATE v9f5(0x11eb), v9e8, v9f3, v9ed(0x7), v9e9(0x9f9)

    Begin block 0x9f9
    prev=[0x9dc], succ=[0xa96, 0xadc]
    =================================
    0x9fb: v9fb(0x1ebc8e98f51be45720fc6c1eaf8a0ff3323e902c02f83eda9ae4bdf655753051) = CONST 
    0xa1c: va1c(0x8) = CONST 
    0xa1e: va1e = SLOAD va1c(0x8)
    0xa1f: va1f(0x9) = CONST 
    0xa21: va21 = SLOAD va1f(0x9)
    0xa22: va22(0x40) = CONST 
    0xa24: va24 = MLOAD va22(0x40)
    0xa28: MSTORE va24, va1e
    0xa29: va29(0x20) = CONST 
    0xa2b: va2b = ADD va29(0x20), va24
    0xa2e: MSTORE va2b, va21
    0xa2f: va2f(0x20) = CONST 
    0xa31: va31 = ADD va2f(0x20), va2b
    0xa36: va36(0x40) = CONST 
    0xa38: va38 = MLOAD va36(0x40)
    0xa3b: va3b = SUB va31, va38
    0xa3d: LOG1 va38, va3b, v9fb(0x1ebc8e98f51be45720fc6c1eaf8a0ff3323e902c02f83eda9ae4bdf655753051)
    0xa3e: va3e(0x40) = CONST 
    0xa41: va41 = MLOAD va3e(0x40)
    0xa42: va42(0x20) = CONST 
    0xa46: MSTORE va41, va42(0x20)
    0xa47: va47(0x7) = CONST 
    0xa4a: va4a = SLOAD va47(0x7)
    0xa4b: va4b(0x2) = CONST 
    0xa4d: va4d(0x0) = CONST 
    0xa4f: va4f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT va4d(0x0)
    0xa50: va50(0x100) = CONST 
    0xa53: va53(0x1) = CONST 
    0xa56: va56 = AND va4a, va53(0x1)
    0xa57: va57 = ISZERO va56
    0xa58: va58 = MUL va57, va50(0x100)
    0xa59: va59 = ADD va58, va4f(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0xa5c: va5c = AND va4a, va59
    0xa5d: va5d = DIV va5c, va4b(0x2)
    0xa60: va60 = ADD va41, va42(0x20)
    0xa63: MSTORE va60, va5d
    0xa64: va64(0x7810746ebd14e15dacbbb5d65819dcc420fd491e8c2e33a3303a1531f5d94af1) = CONST 
    0xa8c: va8c = ADD va41, va3e(0x40)
    0xa91: va91 = ISZERO va5d
    0xa92: va92(0xadc) = CONST 
    0xa95: JUMPI va92(0xadc), va91

    Begin block 0xa96
    prev=[0x9f9], succ=[0xa9e, 0xab1]
    =================================
    0xa97: va97(0x1f) = CONST 
    0xa99: va99 = LT va97(0x1f), va5d
    0xa9a: va9a(0xab1) = CONST 
    0xa9d: JUMPI va9a(0xab1), va99

    Begin block 0xa9e
    prev=[0xa96], succ=[0xadc]
    =================================
    0xa9e: va9e(0x100) = CONST 
    0xaa3: vaa3 = SLOAD va47(0x7)
    0xaa4: vaa4 = DIV vaa3, va9e(0x100)
    0xaa5: vaa5 = MUL vaa4, va9e(0x100)
    0xaa7: MSTORE va8c, vaa5
    0xaa9: vaa9(0x20) = CONST 
    0xaab: vaab = ADD vaa9(0x20), va8c
    0xaad: vaad(0xadc) = CONST 
    0xab0: JUMP vaad(0xadc)

    Begin block 0xadc
    prev=[0x9f9, 0xa9e, 0xad3], succ=[0x195dc]
    =================================
    0xadc_0x2: vadc_2 = PHI va8c, vaab, vada
    0xae3: vae3(0x40) = CONST 
    0xae5: vae5 = MLOAD vae3(0x40)
    0xae8: vae8 = SUB vadc_2, vae5
    0xaea: LOG1 vae5, vae8, va64(0x7810746ebd14e15dacbbb5d65819dcc420fd491e8c2e33a3303a1531f5d94af1)
    0xaec: vaec(0x1) = CONST 
    0xaf3: JUMP v47d(0x195dc)

    Begin block 0x195dc
    prev=[0xadc], succ=[]
    =================================
    0x195dd: v195dd(0x40) = CONST 
    0x195e0: v195e0 = MLOAD v195dd(0x40)
    0x195e2: v195e2 = ISZERO vaec(0x1)
    0x195e3: v195e3 = ISZERO v195e2
    0x195e5: MSTORE v195e0, v195e3
    0x195e6: v195e6 = MLOAD v195dd(0x40)
    0x195ea: v195ea = SUB v195e0, v195e6
    0x195eb: v195eb(0x20) = CONST 
    0x195ed: v195ed = ADD v195eb(0x20), v195ea
    0x195ef: RETURN v195e6, v195ed

    Begin block 0xab1
    prev=[0xa96], succ=[0xabf]
    =================================
    0xab3: vab3 = ADD va8c, va5d
    0xab6: vab6(0x0) = CONST 
    0xab8: MSTORE vab6(0x0), va47(0x7)
    0xab9: vab9(0x20) = CONST 
    0xabb: vabb(0x0) = CONST 
    0xabd: vabd = SHA3 vabb(0x0), vab9(0x20)
    0x6192: v6192(0xabf) = CONST 
    0x61b2: JUMP v6192(0xabf)

    Begin block 0xabf
    prev=[0xab1, 0xabf], succ=[0xabf, 0xad3]
    =================================
    0xabf_0x0: vabf_0 = PHI va8c, vacb
    0xabf_0x1: vabf_1 = PHI vabd, vac7
    0xac1: vac1 = SLOAD vabf_1
    0xac3: MSTORE vabf_0, vac1
    0xac5: vac5(0x1) = CONST 
    0xac7: vac7 = ADD vac5(0x1), vabf_1
    0xac9: vac9(0x20) = CONST 
    0xacb: vacb = ADD vac9(0x20), vabf_0
    0xace: vace = GT vab3, vacb
    0xacf: vacf(0xabf) = CONST 
    0xad2: JUMPI vacf(0xabf), vace

    Begin block 0xad3
    prev=[0xabf], succ=[0xadc]
    =================================
    0xad5: vad5 = SUB vacb, vab3
    0xad6: vad6(0x1f) = CONST 
    0xad8: vad8 = AND vad6(0x1f), vad5
    0xada: vada = ADD vab3, vad8
    0x6b92: v6b92(0xadc) = CONST 
    0x6bb2: JUMP v6b92(0xadc)

}

function stop_token_time()() public {
    Begin block 0x4ad
    prev=[], succ=[0x4b5, 0x4b9]
    =================================
    0x4ae: v4ae = CALLVALUE 
    0x4b0: v4b0 = ISZERO v4ae
    0x4b1: v4b1(0x4b9) = CONST 
    0x4b4: JUMPI v4b1(0x4b9), v4b0

    Begin block 0x4b5
    prev=[0x4ad], succ=[]
    =================================
    0x4b5: v4b5(0x0) = CONST 
    0x4b8: REVERT v4b5(0x0), v4b5(0x0)

    Begin block 0x4b9
    prev=[0x4ad], succ=[0xaf4]
    =================================
    0x4bb: v4bb(0x1960f) = CONST 
    0x4be: v4be(0xaf4) = CONST 
    0x4c1: JUMP v4be(0xaf4)

    Begin block 0xaf4
    prev=[0x4b9], succ=[0x1960f]
    =================================
    0xaf5: vaf5(0x9) = CONST 
    0xaf7: vaf7 = SLOAD vaf5(0x9)
    0xaf9: JUMP v4bb(0x1960f)

    Begin block 0x1960f
    prev=[0xaf4], succ=[]
    =================================
    0x19610: v19610(0x40) = CONST 
    0x19613: v19613 = MLOAD v19610(0x40)
    0x19616: MSTORE v19613, vaf7
    0x19617: v19617 = MLOAD v19610(0x40)
    0x1961b: v1961b = SUB v19613, v19617
    0x1961c: v1961c(0x20) = CONST 
    0x1961e: v1961e = ADD v1961c(0x20), v1961b
    0x19620: RETURN v19617, v1961e

}

function admin_token_burn(uint256)() public {
    Begin block 0x4c2
    prev=[], succ=[0x4ca, 0x4ce]
    =================================
    0x4c3: v4c3 = CALLVALUE 
    0x4c5: v4c5 = ISZERO v4c3
    0x4c6: v4c6(0x4ce) = CONST 
    0x4c9: JUMPI v4c6(0x4ce), v4c5

    Begin block 0x4ca
    prev=[0x4c2], succ=[]
    =================================
    0x4ca: v4ca(0x0) = CONST 
    0x4cd: REVERT v4ca(0x0), v4ca(0x0)

    Begin block 0x4ce
    prev=[0x4c2], succ=[0xafa]
    =================================
    0x4d0: v4d0(0x19640) = CONST 
    0x4d3: v4d3(0x4) = CONST 
    0x4d5: v4d5 = CALLDATALOAD v4d3(0x4)
    0x4d6: v4d6(0xafa) = CONST 
    0x4d9: JUMP v4d6(0xafa)

    Begin block 0xafa
    prev=[0x4ce], succ=[0xb14, 0xb15]
    =================================
    0xafb: vafb(0x6) = CONST 
    0xafd: vafd = SLOAD vafb(0x6)
    0xafe: vafe(0x0) = CONST 
    0xb01: vb01 = CALLER 
    0xb02: vb02(0x1) = CONST 
    0xb04: vb04(0xa0) = CONST 
    0xb06: vb06(0x2) = CONST 
    0xb08: vb08(0x10000000000000000000000000000000000000000) = EXP vb06(0x2), vb04(0xa0)
    0xb09: vb09(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb08(0x10000000000000000000000000000000000000000), vb02(0x1)
    0xb0c: vb0c = AND vb09(0xffffffffffffffffffffffffffffffffffffffff), vb01
    0xb0e: vb0e = AND vafd, vb09(0xffffffffffffffffffffffffffffffffffffffff)
    0xb0f: vb0f = EQ vb0e, vb0c
    0xb10: vb10(0xb15) = CONST 
    0xb13: JUMPI vb10(0xb15), vb0f

    Begin block 0xb14
    prev=[0xafa], succ=[]
    =================================
    0xb14: THROW 

    Begin block 0xb15
    prev=[0xafa], succ=[0xb3b, 0xb3f]
    =================================
    0xb16: vb16(0x3) = CONST 
    0xb18: vb18 = SLOAD vb16(0x3)
    0xb19: vb19(0x1) = CONST 
    0xb1b: vb1b(0xa0) = CONST 
    0xb1d: vb1d(0x2) = CONST 
    0xb1f: vb1f(0x10000000000000000000000000000000000000000) = EXP vb1d(0x2), vb1b(0xa0)
    0xb20: vb20(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb1f(0x10000000000000000000000000000000000000000), vb19(0x1)
    0xb21: vb21 = CALLER 
    0xb22: vb22 = AND vb21, vb20(0xffffffffffffffffffffffffffffffffffffffff)
    0xb23: vb23(0x0) = CONST 
    0xb27: MSTORE vb23(0x0), vb22
    0xb28: vb28(0xb) = CONST 
    0xb2a: vb2a(0x20) = CONST 
    0xb2c: MSTORE vb2a(0x20), vb28(0xb)
    0xb2d: vb2d(0x40) = CONST 
    0xb30: vb30 = SHA3 vb23(0x0), vb2d(0x40)
    0xb31: vb31 = SLOAD vb30
    0xb34: vb34 = MUL v4d5, vb18
    0xb35: vb35 = GT vb34, vb31
    0xb36: vb36 = ISZERO vb35
    0xb37: vb37(0xb3f) = CONST 
    0xb3a: JUMPI vb37(0xb3f), vb36

    Begin block 0xb3b
    prev=[0xb15], succ=[]
    =================================
    0xb3b: vb3b(0x0) = CONST 
    0xb3e: REVERT vb3b(0x0), vb3b(0x0)

    Begin block 0xb3f
    prev=[0xb15], succ=[0x19640]
    =================================
    0xb40: vb40(0x3) = CONST 
    0xb43: vb43 = SLOAD vb40(0x3)
    0xb44: vb44(0x1) = CONST 
    0xb46: vb46(0xa0) = CONST 
    0xb48: vb48(0x2) = CONST 
    0xb4a: vb4a(0x10000000000000000000000000000000000000000) = EXP vb48(0x2), vb46(0xa0)
    0xb4b: vb4b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb4a(0x10000000000000000000000000000000000000000), vb44(0x1)
    0xb4c: vb4c = CALLER 
    0xb4d: vb4d = AND vb4c, vb4b(0xffffffffffffffffffffffffffffffffffffffff)
    0xb4e: vb4e(0x0) = CONST 
    0xb52: MSTORE vb4e(0x0), vb4d
    0xb53: vb53(0xb) = CONST 
    0xb55: vb55(0x20) = CONST 
    0xb59: MSTORE vb55(0x20), vb53(0xb)
    0xb5a: vb5a(0x40) = CONST 
    0xb5f: vb5f = SHA3 vb4e(0x0), vb5a(0x40)
    0xb61: vb61 = SLOAD vb5f
    0xb64: vb64 = MUL v4d5, vb43
    0xb67: vb67 = SUB vb61, vb64
    0xb6a: SSTORE vb5f, vb67
    0xb6c: vb6c = SLOAD vb40(0x3)
    0xb6d: vb6d(0x5) = CONST 
    0xb70: vb70 = SLOAD vb6d(0x5)
    0xb73: vb73 = MUL v4d5, vb6c
    0xb77: vb77 = SUB vb70, vb73
    0xb79: SSTORE vb6d(0x5), vb77
    0xb7b: vb7b = MLOAD vb5a(0x40)
    0xb7e: MSTORE vb7b, vb73
    0xb80: vb80 = MLOAD vb5a(0x40)
    0xb83: vb83(0x3de02f8210f9a5763ec873ada8c2dd7efa58d250ecc1f098950f856a0bb1e22a) = CONST 
    0xba8: vba8 = SUB vb7b, vb80
    0xba9: vba9 = ADD vba8, vb55(0x20)
    0xbab: LOG2 vb80, vba9, vb83(0x3de02f8210f9a5763ec873ada8c2dd7efa58d250ecc1f098950f856a0bb1e22a), vb4d
    0xbad: vbad(0x1) = CONST 
    0xbb2: JUMP v4d0(0x19640)

    Begin block 0x19640
    prev=[0xb3f], succ=[]
    =================================
    0x19641: v19641(0x40) = CONST 
    0x19644: v19644 = MLOAD v19641(0x40)
    0x19646: v19646 = ISZERO vbad(0x1)
    0x19647: v19647 = ISZERO v19646
    0x19649: MSTORE v19644, v19647
    0x1964a: v1964a = MLOAD v19641(0x40)
    0x1964e: v1964e = SUB v19644, v1964a
    0x1964f: v1964f(0x20) = CONST 
    0x19651: v19651 = ADD v1964f(0x20), v1964e
    0x19653: RETURN v1964a, v19651

}

function tokenReward()() public {
    Begin block 0x4da
    prev=[], succ=[0x4e2, 0x4e6]
    =================================
    0x4db: v4db = CALLVALUE 
    0x4dd: v4dd = ISZERO v4db
    0x4de: v4de(0x4e6) = CONST 
    0x4e1: JUMPI v4de(0x4e6), v4dd

    Begin block 0x4e2
    prev=[0x4da], succ=[]
    =================================
    0x4e2: v4e2(0x0) = CONST 
    0x4e5: REVERT v4e2(0x0), v4e2(0x0)

    Begin block 0x4e6
    prev=[0x4da], succ=[0xbb3]
    =================================
    0x4e8: v4e8(0x19673) = CONST 
    0x4eb: v4eb(0xbb3) = CONST 
    0x4ee: JUMP v4eb(0xbb3)

    Begin block 0xbb3
    prev=[0x4e6], succ=[0x19673]
    =================================
    0xbb4: vbb4(0x4) = CONST 
    0xbb6: vbb6 = SLOAD vbb4(0x4)
    0xbb8: JUMP v4e8(0x19673)

    Begin block 0x19673
    prev=[0xbb3], succ=[]
    =================================
    0x19674: v19674(0x40) = CONST 
    0x19677: v19677 = MLOAD v19674(0x40)
    0x1967a: MSTORE v19677, vbb6
    0x1967b: v1967b = MLOAD v19674(0x40)
    0x1967f: v1967f = SUB v19677, v1967b
    0x19680: v19680(0x20) = CONST 
    0x19682: v19682 = ADD v19680(0x20), v1967f
    0x19684: RETURN v1967b, v19682

}

function balanceOf(address)() public {
    Begin block 0x4ef
    prev=[], succ=[0x4f7, 0x4fb]
    =================================
    0x4f0: v4f0 = CALLVALUE 
    0x4f2: v4f2 = ISZERO v4f0
    0x4f3: v4f3(0x4fb) = CONST 
    0x4f6: JUMPI v4f3(0x4fb), v4f2

    Begin block 0x4f7
    prev=[0x4ef], succ=[]
    =================================
    0x4f7: v4f7(0x0) = CONST 
    0x4fa: REVERT v4f7(0x0), v4f7(0x0)

    Begin block 0x4fb
    prev=[0x4ef], succ=[0xbb9]
    =================================
    0x4fd: v4fd(0x196a4) = CONST 
    0x500: v500(0x1) = CONST 
    0x502: v502(0xa0) = CONST 
    0x504: v504(0x2) = CONST 
    0x506: v506(0x10000000000000000000000000000000000000000) = EXP v504(0x2), v502(0xa0)
    0x507: v507(0xffffffffffffffffffffffffffffffffffffffff) = SUB v506(0x10000000000000000000000000000000000000000), v500(0x1)
    0x508: v508(0x4) = CONST 
    0x50a: v50a = CALLDATALOAD v508(0x4)
    0x50b: v50b = AND v50a, v507(0xffffffffffffffffffffffffffffffffffffffff)
    0x50c: v50c(0xbb9) = CONST 
    0x50f: JUMP v50c(0xbb9)

    Begin block 0xbb9
    prev=[0x4fb], succ=[0x196a4]
    =================================
    0xbba: vbba(0xb) = CONST 
    0xbbc: vbbc(0x20) = CONST 
    0xbbe: MSTORE vbbc(0x20), vbba(0xb)
    0xbbf: vbbf(0x0) = CONST 
    0xbc3: MSTORE vbbf(0x0), v50b
    0xbc4: vbc4(0x40) = CONST 
    0xbc7: vbc7 = SHA3 vbbf(0x0), vbc4(0x40)
    0xbc8: vbc8 = SLOAD vbc7
    0xbca: JUMP v4fd(0x196a4)

    Begin block 0x196a4
    prev=[0xbb9], succ=[]
    =================================
    0x196a5: v196a5(0x40) = CONST 
    0x196a8: v196a8 = MLOAD v196a5(0x40)
    0x196ab: MSTORE v196a8, vbc8
    0x196ac: v196ac = MLOAD v196a5(0x40)
    0x196b0: v196b0 = SUB v196a8, v196ac
    0x196b1: v196b1(0x20) = CONST 
    0x196b3: v196b3 = ADD v196b1(0x20), v196b0
    0x196b5: RETURN v196ac, v196b3

}

function change_status(string)() public {
    Begin block 0x510
    prev=[], succ=[0x518, 0x51c]
    =================================
    0x511: v511 = CALLVALUE 
    0x513: v513 = ISZERO v511
    0x514: v514(0x51c) = CONST 
    0x517: JUMPI v514(0x51c), v513

    Begin block 0x518
    prev=[0x510], succ=[]
    =================================
    0x518: v518(0x0) = CONST 
    0x51b: REVERT v518(0x0), v518(0x0)

    Begin block 0x51c
    prev=[0x510], succ=[0x196d5]
    =================================
    0x51e: v51e(0x40) = CONST 
    0x521: v521 = MLOAD v51e(0x40)
    0x522: v522(0x20) = CONST 
    0x524: v524(0x4) = CONST 
    0x527: v527 = CALLDATALOAD v524(0x4)
    0x52a: v52a = ADD v524(0x4), v527
    0x52b: v52b = CALLDATALOAD v52a
    0x52c: v52c(0x1f) = CONST 
    0x52f: v52f = ADD v52b, v52c(0x1f)
    0x532: v532 = DIV v52f, v522(0x20)
    0x534: v534 = MUL v522(0x20), v532
    0x536: v536 = ADD v521, v534
    0x538: v538 = ADD v522(0x20), v536
    0x53b: MSTORE v51e(0x40), v538
    0x53e: MSTORE v521, v52b
    0x53f: v53f(0x196d5) = CONST 
    0x543: v543 = CALLDATASIZE 
    0x547: v547(0x24) = CONST 
    0x54c: v54c = ADD v547(0x24), v527
    0x552: v552 = ADD v521, v522(0x20)
    0x558: CALLDATACOPY v552, v54c, v52b
    0x55d: v55d(0xbcb) = CONST 
    0x568: v568_0 = CALLPRIVATE v55d(0xbcb), v521, v53f(0x196d5)

    Begin block 0x196d5
    prev=[0x51c], succ=[]
    =================================
    0x196d6: v196d6(0x40) = CONST 
    0x196d9: v196d9 = MLOAD v196d6(0x40)
    0x196db: v196db = ISZERO v568_0
    0x196dc: v196dc = ISZERO v196db
    0x196de: MSTORE v196d9, v196dc
    0x196df: v196df = MLOAD v196d6(0x40)
    0x196e3: v196e3 = SUB v196d9, v196df
    0x196e4: v196e4(0x20) = CONST 
    0x196e6: v196e6 = ADD v196e4(0x20), v196e3
    0x196e8: RETURN v196df, v196e6

}

function transferLock()() public {
    Begin block 0x569
    prev=[], succ=[0x571, 0x575]
    =================================
    0x56a: v56a = CALLVALUE 
    0x56c: v56c = ISZERO v56a
    0x56d: v56d(0x575) = CONST 
    0x570: JUMPI v56d(0x575), v56c

    Begin block 0x571
    prev=[0x569], succ=[]
    =================================
    0x571: v571(0x0) = CONST 
    0x574: REVERT v571(0x0), v571(0x0)

    Begin block 0x575
    prev=[0x569], succ=[0xcaf]
    =================================
    0x577: v577(0x19708) = CONST 
    0x57a: v57a(0xcaf) = CONST 
    0x57d: JUMP v57a(0xcaf)

    Begin block 0xcaf
    prev=[0x575], succ=[0x19708]
    =================================
    0xcb0: vcb0(0xa) = CONST 
    0xcb2: vcb2 = SLOAD vcb0(0xa)
    0xcb4: JUMP v577(0x19708)

    Begin block 0x19708
    prev=[0xcaf], succ=[]
    =================================
    0x19709: v19709(0x40) = CONST 
    0x1970c: v1970c = MLOAD v19709(0x40)
    0x1970f: MSTORE v1970c, vcb2
    0x19710: v19710 = MLOAD v19709(0x40)
    0x19714: v19714 = SUB v1970c, v19710
    0x19715: v19715(0x20) = CONST 
    0x19717: v19717 = ADD v19715(0x20), v19714
    0x19719: RETURN v19710, v19717

}

function setTransferLock(uint256)() public {
    Begin block 0x57e
    prev=[], succ=[0x586, 0x58a]
    =================================
    0x57f: v57f = CALLVALUE 
    0x581: v581 = ISZERO v57f
    0x582: v582(0x58a) = CONST 
    0x585: JUMPI v582(0x58a), v581

    Begin block 0x586
    prev=[0x57e], succ=[]
    =================================
    0x586: v586(0x0) = CONST 
    0x589: REVERT v586(0x0), v586(0x0)

    Begin block 0x58a
    prev=[0x57e], succ=[0xcb5]
    =================================
    0x58c: v58c(0x19739) = CONST 
    0x58f: v58f(0x4) = CONST 
    0x591: v591 = CALLDATALOAD v58f(0x4)
    0x592: v592(0xcb5) = CONST 
    0x595: JUMP v592(0xcb5)

    Begin block 0xcb5
    prev=[0x58a], succ=[0xccf, 0xcd0]
    =================================
    0xcb6: vcb6(0x6) = CONST 
    0xcb8: vcb8 = SLOAD vcb6(0x6)
    0xcb9: vcb9(0x0) = CONST 
    0xcbc: vcbc = CALLER 
    0xcbd: vcbd(0x1) = CONST 
    0xcbf: vcbf(0xa0) = CONST 
    0xcc1: vcc1(0x2) = CONST 
    0xcc3: vcc3(0x10000000000000000000000000000000000000000) = EXP vcc1(0x2), vcbf(0xa0)
    0xcc4: vcc4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcc3(0x10000000000000000000000000000000000000000), vcbd(0x1)
    0xcc7: vcc7 = AND vcc4(0xffffffffffffffffffffffffffffffffffffffff), vcbc
    0xcc9: vcc9 = AND vcb8, vcc4(0xffffffffffffffffffffffffffffffffffffffff)
    0xcca: vcca = EQ vcc9, vcc7
    0xccb: vccb(0xcd0) = CONST 
    0xcce: JUMPI vccb(0xcd0), vcca

    Begin block 0xccf
    prev=[0xcb5], succ=[]
    =================================
    0xccf: THROW 

    Begin block 0xcd0
    prev=[0xcb5], succ=[0x19739]
    =================================
    0xcd2: vcd2(0xa) = CONST 
    0xcd4: SSTORE vcd2(0xa), v591
    0xcd5: vcd5(0x1) = CONST 
    0xcd8: JUMP v58c(0x19739)

    Begin block 0x19739
    prev=[0xcd0], succ=[]
    =================================
    0x1973a: v1973a(0x40) = CONST 
    0x1973d: v1973d = MLOAD v1973a(0x40)
    0x1973f: v1973f = ISZERO vcd5(0x1)
    0x19740: v19740 = ISZERO v1973f
    0x19742: MSTORE v1973d, v19740
    0x19743: v19743 = MLOAD v1973a(0x40)
    0x19747: v19747 = SUB v1973d, v19743
    0x19748: v19748(0x20) = CONST 
    0x1974a: v1974a = ADD v19748(0x20), v19747
    0x1974c: RETURN v19743, v1974a

}

function owner()() public {
    Begin block 0x596
    prev=[], succ=[0x59e, 0x5a2]
    =================================
    0x597: v597 = CALLVALUE 
    0x599: v599 = ISZERO v597
    0x59a: v59a(0x5a2) = CONST 
    0x59d: JUMPI v59a(0x5a2), v599

    Begin block 0x59e
    prev=[0x596], succ=[]
    =================================
    0x59e: v59e(0x0) = CONST 
    0x5a1: REVERT v59e(0x0), v59e(0x0)

    Begin block 0x5a2
    prev=[0x596], succ=[0xcd9]
    =================================
    0x5a4: v5a4(0x5ab) = CONST 
    0x5a7: v5a7(0xcd9) = CONST 
    0x5aa: JUMP v5a7(0xcd9)

    Begin block 0xcd9
    prev=[0x5a2], succ=[0x5ab]
    =================================
    0xcda: vcda(0x6) = CONST 
    0xcdc: vcdc = SLOAD vcda(0x6)
    0xcdd: vcdd(0x1) = CONST 
    0xcdf: vcdf(0xa0) = CONST 
    0xce1: vce1(0x2) = CONST 
    0xce3: vce3(0x10000000000000000000000000000000000000000) = EXP vce1(0x2), vcdf(0xa0)
    0xce4: vce4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vce3(0x10000000000000000000000000000000000000000), vcdd(0x1)
    0xce5: vce5 = AND vce4(0xffffffffffffffffffffffffffffffffffffffff), vcdc
    0xce7: JUMP v5a4(0x5ab)

    Begin block 0x5ab
    prev=[0xcd9], succ=[]
    =================================
    0x5ac: v5ac(0x40) = CONST 
    0x5af: v5af = MLOAD v5ac(0x40)
    0x5b0: v5b0(0x1) = CONST 
    0x5b2: v5b2(0xa0) = CONST 
    0x5b4: v5b4(0x2) = CONST 
    0x5b6: v5b6(0x10000000000000000000000000000000000000000) = EXP v5b4(0x2), v5b2(0xa0)
    0x5b7: v5b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b6(0x10000000000000000000000000000000000000000), v5b0(0x1)
    0x5ba: v5ba = AND vce5, v5b7(0xffffffffffffffffffffffffffffffffffffffff)
    0x5bc: MSTORE v5af, v5ba
    0x5bd: v5bd = MLOAD v5ac(0x40)
    0x5c1: v5c1 = SUB v5af, v5bd
    0x5c2: v5c2(0x20) = CONST 
    0x5c4: v5c4 = ADD v5c2(0x20), v5c1
    0x5c6: RETURN v5bd, v5c4

}

function symbol()() public {
    Begin block 0x5c7
    prev=[], succ=[0x5cf, 0x5d3]
    =================================
    0x5c8: v5c8 = CALLVALUE 
    0x5ca: v5ca = ISZERO v5c8
    0x5cb: v5cb(0x5d3) = CONST 
    0x5ce: JUMPI v5cb(0x5d3), v5ca

    Begin block 0x5cf
    prev=[0x5c7], succ=[]
    =================================
    0x5cf: v5cf(0x0) = CONST 
    0x5d2: REVERT v5cf(0x0), v5cf(0x0)

    Begin block 0x5d3
    prev=[0x5c7], succ=[0x1976c]
    =================================
    0x5d5: v5d5(0x1976c) = CONST 
    0x5d8: v5d8(0xce8) = CONST 
    0x5db: v5db_0, v5db_1 = CALLPRIVATE v5d8(0xce8), v5d5(0x1976c)

    Begin block 0x1976c
    prev=[0x5d3], succ=[0x3230x5c7]
    =================================
    0x1976d: v1976d(0x40) = CONST 
    0x19770: v19770 = MLOAD v1976d(0x40)
    0x19771: v19771(0x20) = CONST 
    0x19775: MSTORE v19770, v19771(0x20)
    0x19777: v19777 = MLOAD v5db_0
    0x1977a: v1977a = ADD v19770, v19771(0x20)
    0x1977b: MSTORE v1977a, v19777
    0x1977d: v1977d = MLOAD v5db_0
    0x19784: v19784 = ADD v19770, v1976d(0x40)
    0x19787: v19787 = ADD v5db_0, v19771(0x20)
    0x1978c: v1978c(0x0) = CONST 
    0x1cdfd: v1cdfd(0x323) = CONST 
    0x1ce1d: JUMP v1cdfd(0x323)

    Begin block 0x3230x5c7
    prev=[0x1976c, 0x32c0x5c7], succ=[0x33b0x5c7, 0x32c0x5c7]
    =================================
    0x3230x5c7_0x0: v3235c7_0 = PHI v1978c(0x0), v5c7336
    0x3260x5c7: v5c7326 = LT v3235c7_0, v1977d
    0x3270x5c7: v5c7327 = ISZERO v5c7326
    0x3280x5c7: v5c7328(0x33b) = CONST 
    0x32b0x5c7: JUMPI v5c7328(0x33b), v5c7327

    Begin block 0x33b0x5c7
    prev=[0x3230x5c7], succ=[0x34f0x5c7, 0x3680x5c7]
    =================================
    0x3440x5c7: v5c7344 = ADD v1977d, v19784
    0x3460x5c7: v5c7346(0x1f) = CONST 
    0x3480x5c7: v5c7348 = AND v5c7346(0x1f), v1977d
    0x34a0x5c7: v5c734a = ISZERO v5c7348
    0x34b0x5c7: v5c734b(0x368) = CONST 
    0x34e0x5c7: JUMPI v5c734b(0x368), v5c734a

    Begin block 0x34f0x5c7
    prev=[0x33b0x5c7], succ=[0x3680x5c7]
    =================================
    0x3510x5c7: v5c7351 = SUB v5c7344, v5c7348
    0x3530x5c7: v5c7353 = MLOAD v5c7351
    0x3540x5c7: v5c7354(0x1) = CONST 
    0x3570x5c7: v5c7357(0x20) = CONST 
    0x3590x5c7: v5c7359 = SUB v5c7357(0x20), v5c7348
    0x35a0x5c7: v5c735a(0x100) = CONST 
    0x35d0x5c7: v5c735d = EXP v5c735a(0x100), v5c7359
    0x35e0x5c7: v5c735e = SUB v5c735d, v5c7354(0x1)
    0x35f0x5c7: v5c735f = NOT v5c735e
    0x3600x5c7: v5c7360 = AND v5c735f, v5c7353
    0x3620x5c7: MSTORE v5c7351, v5c7360
    0x3630x5c7: v5c7363(0x20) = CONST 
    0x3650x5c7: v5c7365 = ADD v5c7363(0x20), v5c7351
    0x43920x5c7: v5c74392(0x368) = CONST 
    0x43b20x5c7: JUMP v5c74392(0x368)

    Begin block 0x3680x5c7
    prev=[0x33b0x5c7, 0x34f0x5c7], succ=[]
    =================================
    0x3680x5c7_0x1: v3685c7_1 = PHI v5c7365, v5c7344
    0x36e0x5c7: v5c736e(0x40) = CONST 
    0x3700x5c7: v5c7370 = MLOAD v5c736e(0x40)
    0x3730x5c7: v5c7373 = SUB v3685c7_1, v5c7370
    0x3750x5c7: RETURN v5c7370, v5c7373

    Begin block 0x32c0x5c7
    prev=[0x3230x5c7], succ=[0x3230x5c7]
    =================================
    0x32c0x5c7_0x0: v32c5c7_0 = PHI v1978c(0x0), v5c7336
    0x32e0x5c7: v5c732e = ADD v32c5c7_0, v19787
    0x32f0x5c7: v5c732f = MLOAD v5c732e
    0x3320x5c7: v5c7332 = ADD v32c5c7_0, v19784
    0x3330x5c7: MSTORE v5c7332, v5c732f
    0x3340x5c7: v5c7334(0x20) = CONST 
    0x3360x5c7: v5c7336 = ADD v5c7334(0x20), v32c5c7_0
    0x3370x5c7: v5c7337(0x323) = CONST 
    0x33a0x5c7: JUMP v5c7337(0x323)

}

function transfer(address,uint256)() public {
    Begin block 0x5dc
    prev=[], succ=[0x5e4, 0x5e8]
    =================================
    0x5dd: v5dd = CALLVALUE 
    0x5df: v5df = ISZERO v5dd
    0x5e0: v5e0(0x5e8) = CONST 
    0x5e3: JUMPI v5e0(0x5e8), v5df

    Begin block 0x5e4
    prev=[0x5dc], succ=[]
    =================================
    0x5e4: v5e4(0x0) = CONST 
    0x5e7: REVERT v5e4(0x0), v5e4(0x0)

    Begin block 0x5e8
    prev=[0x5dc], succ=[0xd42]
    =================================
    0x5ea: v5ea(0x1ce3d) = CONST 
    0x5ed: v5ed(0x1) = CONST 
    0x5ef: v5ef(0xa0) = CONST 
    0x5f1: v5f1(0x2) = CONST 
    0x5f3: v5f3(0x10000000000000000000000000000000000000000) = EXP v5f1(0x2), v5ef(0xa0)
    0x5f4: v5f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f3(0x10000000000000000000000000000000000000000), v5ed(0x1)
    0x5f5: v5f5(0x4) = CONST 
    0x5f7: v5f7 = CALLDATALOAD v5f5(0x4)
    0x5f8: v5f8 = AND v5f7, v5f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x5f9: v5f9(0x24) = CONST 
    0x5fb: v5fb = CALLDATALOAD v5f9(0x24)
    0x5fc: v5fc(0xd42) = CONST 
    0x5ff: JUMP v5fc(0xd42)

    Begin block 0xd42
    prev=[0x5e8], succ=[0xd4b, 0xd4f]
    =================================
    0xd43: vd43(0xa) = CONST 
    0xd45: vd45 = SLOAD vd43(0xa)
    0xd46: vd46 = ISZERO vd45
    0xd47: vd47(0xd4f) = CONST 
    0xd4a: JUMPI vd47(0xd4f), vd46

    Begin block 0xd4b
    prev=[0xd42], succ=[]
    =================================
    0xd4b: vd4b(0x0) = CONST 
    0xd4e: REVERT vd4b(0x0), vd4b(0x0)

    Begin block 0xd4f
    prev=[0xd42], succ=[0xd70, 0xd74]
    =================================
    0xd50: vd50(0x1) = CONST 
    0xd52: vd52(0xa0) = CONST 
    0xd54: vd54(0x2) = CONST 
    0xd56: vd56(0x10000000000000000000000000000000000000000) = EXP vd54(0x2), vd52(0xa0)
    0xd57: vd57(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd56(0x10000000000000000000000000000000000000000), vd50(0x1)
    0xd58: vd58 = CALLER 
    0xd59: vd59 = AND vd58, vd57(0xffffffffffffffffffffffffffffffffffffffff)
    0xd5a: vd5a(0x0) = CONST 
    0xd5e: MSTORE vd5a(0x0), vd59
    0xd5f: vd5f(0xb) = CONST 
    0xd61: vd61(0x20) = CONST 
    0xd63: MSTORE vd61(0x20), vd5f(0xb)
    0xd64: vd64(0x40) = CONST 
    0xd67: vd67 = SHA3 vd5a(0x0), vd64(0x40)
    0xd68: vd68 = SLOAD vd67
    0xd6a: vd6a = GT v5fb, vd68
    0xd6b: vd6b = ISZERO vd6a
    0xd6c: vd6c(0xd74) = CONST 
    0xd6f: JUMPI vd6c(0xd74), vd6b

    Begin block 0xd70
    prev=[0xd4f], succ=[]
    =================================
    0xd70: vd70(0x0) = CONST 
    0xd73: REVERT vd70(0x0), vd70(0x0)

    Begin block 0xd74
    prev=[0xd4f], succ=[0xd97, 0xd9b]
    =================================
    0xd75: vd75(0x1) = CONST 
    0xd77: vd77(0xa0) = CONST 
    0xd79: vd79(0x2) = CONST 
    0xd7b: vd7b(0x10000000000000000000000000000000000000000) = EXP vd79(0x2), vd77(0xa0)
    0xd7c: vd7c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd7b(0x10000000000000000000000000000000000000000), vd75(0x1)
    0xd7e: vd7e = AND v5f8, vd7c(0xffffffffffffffffffffffffffffffffffffffff)
    0xd7f: vd7f(0x0) = CONST 
    0xd83: MSTORE vd7f(0x0), vd7e
    0xd84: vd84(0xb) = CONST 
    0xd86: vd86(0x20) = CONST 
    0xd88: MSTORE vd86(0x20), vd84(0xb)
    0xd89: vd89(0x40) = CONST 
    0xd8c: vd8c = SHA3 vd7f(0x0), vd89(0x40)
    0xd8d: vd8d = SLOAD vd8c
    0xd90: vd90 = ADD vd8d, v5fb
    0xd91: vd91 = LT vd90, vd8d
    0xd92: vd92 = ISZERO vd91
    0xd93: vd93(0xd9b) = CONST 
    0xd96: JUMPI vd93(0xd9b), vd92

    Begin block 0xd97
    prev=[0xd74], succ=[]
    =================================
    0xd97: vd97(0x0) = CONST 
    0xd9a: REVERT vd97(0x0), vd97(0x0)

    Begin block 0xd9b
    prev=[0xd74], succ=[0x1ce3d]
    =================================
    0xd9c: vd9c(0x1) = CONST 
    0xd9e: vd9e(0xa0) = CONST 
    0xda0: vda0(0x2) = CONST 
    0xda2: vda2(0x10000000000000000000000000000000000000000) = EXP vda0(0x2), vd9e(0xa0)
    0xda3: vda3(0xffffffffffffffffffffffffffffffffffffffff) = SUB vda2(0x10000000000000000000000000000000000000000), vd9c(0x1)
    0xda4: vda4 = CALLER 
    0xda6: vda6 = AND vda3(0xffffffffffffffffffffffffffffffffffffffff), vda4
    0xda7: vda7(0x0) = CONST 
    0xdab: MSTORE vda7(0x0), vda6
    0xdac: vdac(0xb) = CONST 
    0xdae: vdae(0x20) = CONST 
    0xdb2: MSTORE vdae(0x20), vdac(0xb)
    0xdb3: vdb3(0x40) = CONST 
    0xdb7: vdb7 = SHA3 vda7(0x0), vdb3(0x40)
    0xdb9: vdb9 = SLOAD vdb7
    0xdbc: vdbc = SUB vdb9, v5fb
    0xdbe: SSTORE vdb7, vdbc
    0xdc1: vdc1 = AND v5f8, vda3(0xffffffffffffffffffffffffffffffffffffffff)
    0xdc4: MSTORE vda7(0x0), vdc1
    0xdc8: vdc8 = SHA3 vda7(0x0), vdb3(0x40)
    0xdca: vdca = SLOAD vdc8
    0xdcc: vdcc = ADD v5fb, vdca
    0xdce: SSTORE vdc8, vdcc
    0xdd0: vdd0 = MLOAD vdb3(0x40)
    0xdd3: MSTORE vdd0, v5fb
    0xdd5: vdd5 = MLOAD vdb3(0x40)
    0xdd8: vdd8(0x0) = CONST 
    0xddb: vddb = MLOAD vdd8(0x0)
    0xddc: vddc(0x20) = CONST 
    0xdde: vdde(0x1287) = CONST 
    0xde6: MSTORE vdd8(0x0), vddb
    0xdeb: vdeb = SUB vdd0, vdd5
    0xdee: vdee = ADD vdae(0x20), vdeb
    0xdf0: LOG3 vdd5, vdee, v5dc10(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vda6, vdc1
    0xdf3: JUMP v5ea(0x1ce3d)
    0x5dc10: v5dc10(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1ce3d
    prev=[0xd9b], succ=[]
    =================================
    0x1ce3e: STOP 

}

function ETH_withdraw(uint256)() public {
    Begin block 0x600
    prev=[], succ=[0x608, 0x60c]
    =================================
    0x601: v601 = CALLVALUE 
    0x603: v603 = ISZERO v601
    0x604: v604(0x60c) = CONST 
    0x607: JUMPI v604(0x60c), v603

    Begin block 0x608
    prev=[0x600], succ=[]
    =================================
    0x608: v608(0x0) = CONST 
    0x60b: REVERT v608(0x0), v608(0x0)

    Begin block 0x60c
    prev=[0x600], succ=[0xdf4]
    =================================
    0x60e: v60e(0x1ce5e) = CONST 
    0x611: v611(0x4) = CONST 
    0x613: v613 = CALLDATALOAD v611(0x4)
    0x614: v614(0xdf4) = CONST 
    0x617: JUMP v614(0xdf4)

    Begin block 0xdf4
    prev=[0x60c], succ=[0xe0e, 0xe0f]
    =================================
    0xdf5: vdf5(0x6) = CONST 
    0xdf7: vdf7 = SLOAD vdf5(0x6)
    0xdf8: vdf8(0x0) = CONST 
    0xdfb: vdfb = CALLER 
    0xdfc: vdfc(0x1) = CONST 
    0xdfe: vdfe(0xa0) = CONST 
    0xe00: ve00(0x2) = CONST 
    0xe02: ve02(0x10000000000000000000000000000000000000000) = EXP ve00(0x2), vdfe(0xa0)
    0xe03: ve03(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve02(0x10000000000000000000000000000000000000000), vdfc(0x1)
    0xe06: ve06 = AND ve03(0xffffffffffffffffffffffffffffffffffffffff), vdfb
    0xe08: ve08 = AND vdf7, ve03(0xffffffffffffffffffffffffffffffffffffffff)
    0xe09: ve09 = EQ ve08, ve06
    0xe0a: ve0a(0xe0f) = CONST 
    0xe0d: JUMPI ve0a(0xe0f), ve09

    Begin block 0xe0e
    prev=[0xdf4], succ=[]
    =================================
    0xe0e: THROW 

    Begin block 0xe0f
    prev=[0xdf4], succ=[0xe40, 0xe49]
    =================================
    0xe10: ve10(0x6) = CONST 
    0xe12: ve12 = SLOAD ve10(0x6)
    0xe13: ve13(0x40) = CONST 
    0xe15: ve15 = MLOAD ve13(0x40)
    0xe16: ve16(0x1) = CONST 
    0xe18: ve18(0xa0) = CONST 
    0xe1a: ve1a(0x2) = CONST 
    0xe1c: ve1c(0x10000000000000000000000000000000000000000) = EXP ve1a(0x2), ve18(0xa0)
    0xe1d: ve1d(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve1c(0x10000000000000000000000000000000000000000), ve16(0x1)
    0xe20: ve20 = AND ve12, ve1d(0xffffffffffffffffffffffffffffffffffffffff)
    0xe23: ve23 = ISZERO v613
    0xe24: ve24(0x8fc) = CONST 
    0xe27: ve27 = MUL ve24(0x8fc), ve23
    0xe2b: ve2b(0x0) = CONST 
    0xe33: ve33 = CALL ve27, ve20, v613, ve15, ve2b(0x0), ve15, ve2b(0x0)
    0xe39: ve39 = ISZERO ve33
    0xe3b: ve3b = ISZERO ve39
    0xe3c: ve3c(0xe49) = CONST 
    0xe3f: JUMPI ve3c(0xe49), ve3b

    Begin block 0xe40
    prev=[0xe0f], succ=[]
    =================================
    0xe40: ve40 = RETURNDATASIZE 
    0xe41: ve41(0x0) = CONST 
    0xe44: RETURNDATACOPY ve41(0x0), ve41(0x0), ve40
    0xe45: ve45 = RETURNDATASIZE 
    0xe46: ve46(0x0) = CONST 
    0xe48: REVERT ve46(0x0), ve45

    Begin block 0xe49
    prev=[0xe0f], succ=[0x1ce5e]
    =================================
    0xe4b: ve4b(0x1) = CONST 
    0xe51: JUMP v60e(0x1ce5e)

    Begin block 0x1ce5e
    prev=[0xe49], succ=[]
    =================================
    0x1ce5f: v1ce5f(0x40) = CONST 
    0x1ce62: v1ce62 = MLOAD v1ce5f(0x40)
    0x1ce64: v1ce64 = ISZERO ve4b(0x1)
    0x1ce65: v1ce65 = ISZERO v1ce64
    0x1ce67: MSTORE v1ce62, v1ce65
    0x1ce68: v1ce68 = MLOAD v1ce5f(0x40)
    0x1ce6c: v1ce6c = SUB v1ce62, v1ce68
    0x1ce6d: v1ce6d(0x20) = CONST 
    0x1ce6f: v1ce6f = ADD v1ce6d(0x20), v1ce6c
    0x1ce71: RETURN v1ce68, v1ce6f

}

function change_time_stamp(uint256,uint256)() public {
    Begin block 0x618
    prev=[], succ=[0x620, 0x624]
    =================================
    0x619: v619 = CALLVALUE 
    0x61b: v61b = ISZERO v619
    0x61c: v61c(0x624) = CONST 
    0x61f: JUMPI v61c(0x624), v61b

    Begin block 0x620
    prev=[0x618], succ=[]
    =================================
    0x620: v620(0x0) = CONST 
    0x623: REVERT v620(0x0), v620(0x0)

    Begin block 0x624
    prev=[0x618], succ=[0xe52]
    =================================
    0x626: v626(0x1ce91) = CONST 
    0x629: v629(0x4) = CONST 
    0x62b: v62b = CALLDATALOAD v629(0x4)
    0x62c: v62c(0x24) = CONST 
    0x62e: v62e = CALLDATALOAD v62c(0x24)
    0x62f: v62f(0xe52) = CONST 
    0x632: JUMP v62f(0xe52)

    Begin block 0xe52
    prev=[0x624], succ=[0xe6c, 0xe6d]
    =================================
    0xe53: ve53(0x6) = CONST 
    0xe55: ve55 = SLOAD ve53(0x6)
    0xe56: ve56(0x0) = CONST 
    0xe59: ve59 = CALLER 
    0xe5a: ve5a(0x1) = CONST 
    0xe5c: ve5c(0xa0) = CONST 
    0xe5e: ve5e(0x2) = CONST 
    0xe60: ve60(0x10000000000000000000000000000000000000000) = EXP ve5e(0x2), ve5c(0xa0)
    0xe61: ve61(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve60(0x10000000000000000000000000000000000000000), ve5a(0x1)
    0xe64: ve64 = AND ve61(0xffffffffffffffffffffffffffffffffffffffff), ve59
    0xe66: ve66 = AND ve55, ve61(0xffffffffffffffffffffffffffffffffffffffff)
    0xe67: ve67 = EQ ve66, ve64
    0xe68: ve68(0xe6d) = CONST 
    0xe6b: JUMPI ve68(0xe6d), ve67

    Begin block 0xe6c
    prev=[0xe52], succ=[]
    =================================
    0xe6c: THROW 

    Begin block 0xe6d
    prev=[0xe52], succ=[0x1ce91]
    =================================
    0xe6e: ve6e(0x8) = CONST 
    0xe72: SSTORE ve6e(0x8), v62b
    0xe73: ve73(0x9) = CONST 
    0xe77: SSTORE ve73(0x9), v62e
    0xe78: ve78(0x40) = CONST 
    0xe7b: ve7b = MLOAD ve78(0x40)
    0xe7e: MSTORE ve7b, v62b
    0xe7f: ve7f(0x20) = CONST 
    0xe82: ve82 = ADD ve7b, ve7f(0x20)
    0xe85: MSTORE ve82, v62e
    0xe87: ve87 = MLOAD ve78(0x40)
    0xe88: ve88(0x1ebc8e98f51be45720fc6c1eaf8a0ff3323e902c02f83eda9ae4bdf655753051) = CONST 
    0xead: vead = SUB ve7b, ve87
    0xeb0: veb0 = ADD ve78(0x40), vead
    0xeb2: LOG1 ve87, veb0, ve88(0x1ebc8e98f51be45720fc6c1eaf8a0ff3323e902c02f83eda9ae4bdf655753051)
    0xeb4: veb4(0x1) = CONST 
    0xeba: JUMP v626(0x1ce91)

    Begin block 0x1ce91
    prev=[0xe6d], succ=[]
    =================================
    0x1ce92: v1ce92(0x40) = CONST 
    0x1ce95: v1ce95 = MLOAD v1ce92(0x40)
    0x1ce97: v1ce97 = ISZERO veb4(0x1)
    0x1ce98: v1ce98 = ISZERO v1ce97
    0x1ce9a: MSTORE v1ce95, v1ce98
    0x1ce9b: v1ce9b = MLOAD v1ce92(0x40)
    0x1ce9f: v1ce9f = SUB v1ce95, v1ce9b
    0x1cea0: v1cea0(0x20) = CONST 
    0x1cea2: v1cea2 = ADD v1cea0(0x20), v1ce9f
    0x1cea4: RETURN v1ce9b, v1cea2

}

function admin_from_To_transfer(address,address,uint256)() public {
    Begin block 0x633
    prev=[], succ=[0x63b, 0x63f]
    =================================
    0x634: v634 = CALLVALUE 
    0x636: v636 = ISZERO v634
    0x637: v637(0x63f) = CONST 
    0x63a: JUMPI v637(0x63f), v636

    Begin block 0x63b
    prev=[0x633], succ=[]
    =================================
    0x63b: v63b(0x0) = CONST 
    0x63e: REVERT v63b(0x0), v63b(0x0)

    Begin block 0x63f
    prev=[0x633], succ=[0xebb]
    =================================
    0x641: v641(0x1cec4) = CONST 
    0x644: v644(0x1) = CONST 
    0x646: v646(0xa0) = CONST 
    0x648: v648(0x2) = CONST 
    0x64a: v64a(0x10000000000000000000000000000000000000000) = EXP v648(0x2), v646(0xa0)
    0x64b: v64b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64a(0x10000000000000000000000000000000000000000), v644(0x1)
    0x64c: v64c(0x4) = CONST 
    0x64e: v64e = CALLDATALOAD v64c(0x4)
    0x650: v650 = AND v64b(0xffffffffffffffffffffffffffffffffffffffff), v64e
    0x652: v652(0x24) = CONST 
    0x654: v654 = CALLDATALOAD v652(0x24)
    0x655: v655 = AND v654, v64b(0xffffffffffffffffffffffffffffffffffffffff)
    0x656: v656(0x44) = CONST 
    0x658: v658 = CALLDATALOAD v656(0x44)
    0x659: v659(0xebb) = CONST 
    0x65c: JUMP v659(0xebb)

    Begin block 0xebb
    prev=[0x63f], succ=[0xed2, 0xed3]
    =================================
    0xebc: vebc(0x6) = CONST 
    0xebe: vebe = SLOAD vebc(0x6)
    0xebf: vebf = CALLER 
    0xec0: vec0(0x1) = CONST 
    0xec2: vec2(0xa0) = CONST 
    0xec4: vec4(0x2) = CONST 
    0xec6: vec6(0x10000000000000000000000000000000000000000) = EXP vec4(0x2), vec2(0xa0)
    0xec7: vec7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vec6(0x10000000000000000000000000000000000000000), vec0(0x1)
    0xeca: veca = AND vec7(0xffffffffffffffffffffffffffffffffffffffff), vebf
    0xecc: vecc = AND vebe, vec7(0xffffffffffffffffffffffffffffffffffffffff)
    0xecd: vecd = EQ vecc, veca
    0xece: vece(0xed3) = CONST 
    0xed1: JUMPI vece(0xed3), vecd

    Begin block 0xed2
    prev=[0xebb], succ=[]
    =================================
    0xed2: THROW 

    Begin block 0xed3
    prev=[0xebb], succ=[0xef9, 0xefd]
    =================================
    0xed4: ved4(0x3) = CONST 
    0xed6: ved6 = SLOAD ved4(0x3)
    0xed7: ved7(0x1) = CONST 
    0xed9: ved9(0xa0) = CONST 
    0xedb: vedb(0x2) = CONST 
    0xedd: vedd(0x10000000000000000000000000000000000000000) = EXP vedb(0x2), ved9(0xa0)
    0xede: vede(0xffffffffffffffffffffffffffffffffffffffff) = SUB vedd(0x10000000000000000000000000000000000000000), ved7(0x1)
    0xee0: vee0 = AND v650, vede(0xffffffffffffffffffffffffffffffffffffffff)
    0xee1: vee1(0x0) = CONST 
    0xee5: MSTORE vee1(0x0), vee0
    0xee6: vee6(0xb) = CONST 
    0xee8: vee8(0x20) = CONST 
    0xeea: MSTORE vee8(0x20), vee6(0xb)
    0xeeb: veeb(0x40) = CONST 
    0xeee: veee = SHA3 vee1(0x0), veeb(0x40)
    0xeef: veef = SLOAD veee
    0xef2: vef2 = MUL v658, ved6
    0xef3: vef3 = GT vef2, veef
    0xef4: vef4 = ISZERO vef3
    0xef5: vef5(0xefd) = CONST 
    0xef8: JUMPI vef5(0xefd), vef4

    Begin block 0xef9
    prev=[0xed3], succ=[]
    =================================
    0xef9: vef9(0x0) = CONST 
    0xefc: REVERT vef9(0x0), vef9(0x0)

    Begin block 0xefd
    prev=[0xed3], succ=[0xf24, 0xf28]
    =================================
    0xefe: vefe(0x1) = CONST 
    0xf00: vf00(0xa0) = CONST 
    0xf02: vf02(0x2) = CONST 
    0xf04: vf04(0x10000000000000000000000000000000000000000) = EXP vf02(0x2), vf00(0xa0)
    0xf05: vf05(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf04(0x10000000000000000000000000000000000000000), vefe(0x1)
    0xf07: vf07 = AND v655, vf05(0xffffffffffffffffffffffffffffffffffffffff)
    0xf08: vf08(0x0) = CONST 
    0xf0c: MSTORE vf08(0x0), vf07
    0xf0d: vf0d(0xb) = CONST 
    0xf0f: vf0f(0x20) = CONST 
    0xf11: MSTORE vf0f(0x20), vf0d(0xb)
    0xf12: vf12(0x40) = CONST 
    0xf15: vf15 = SHA3 vf08(0x0), vf12(0x40)
    0xf16: vf16 = SLOAD vf15
    0xf17: vf17(0x3) = CONST 
    0xf19: vf19 = SLOAD vf17(0x3)
    0xf1b: vf1b = MUL v658, vf19
    0xf1d: vf1d = ADD vf16, vf1b
    0xf1e: vf1e = LT vf1d, vf16
    0xf1f: vf1f = ISZERO vf1e
    0xf20: vf20(0xf28) = CONST 
    0xf23: JUMPI vf20(0xf28), vf1f

    Begin block 0xf24
    prev=[0xefd], succ=[]
    =================================
    0xf24: vf24(0x0) = CONST 
    0xf27: REVERT vf24(0x0), vf24(0x0)

    Begin block 0xf28
    prev=[0xefd], succ=[0x1cec4]
    =================================
    0xf29: vf29(0x3) = CONST 
    0xf2c: vf2c = SLOAD vf29(0x3)
    0xf2d: vf2d(0x1) = CONST 
    0xf2f: vf2f(0xa0) = CONST 
    0xf31: vf31(0x2) = CONST 
    0xf33: vf33(0x10000000000000000000000000000000000000000) = EXP vf31(0x2), vf2f(0xa0)
    0xf34: vf34(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf33(0x10000000000000000000000000000000000000000), vf2d(0x1)
    0xf37: vf37 = AND vf34(0xffffffffffffffffffffffffffffffffffffffff), v650
    0xf38: vf38(0x0) = CONST 
    0xf3c: MSTORE vf38(0x0), vf37
    0xf3d: vf3d(0xb) = CONST 
    0xf3f: vf3f(0x20) = CONST 
    0xf43: MSTORE vf3f(0x20), vf3d(0xb)
    0xf44: vf44(0x40) = CONST 
    0xf48: vf48 = SHA3 vf38(0x0), vf44(0x40)
    0xf4a: vf4a = SLOAD vf48
    0xf4d: vf4d = MUL v658, vf2c
    0xf50: vf50 = SUB vf4a, vf4d
    0xf53: SSTORE vf48, vf50
    0xf55: vf55 = SLOAD vf29(0x3)
    0xf58: vf58 = AND v655, vf34(0xffffffffffffffffffffffffffffffffffffffff)
    0xf5b: MSTORE vf38(0x0), vf58
    0xf5f: vf5f = SHA3 vf38(0x0), vf44(0x40)
    0xf61: vf61 = SLOAD vf5f
    0xf64: vf64 = MUL v658, vf55
    0xf67: vf67 = ADD vf61, vf64
    0xf6a: SSTORE vf5f, vf67
    0xf6c: vf6c = SLOAD vf29(0x3)
    0xf6e: vf6e = MLOAD vf44(0x40)
    0xf71: vf71 = MUL v658, vf6c
    0xf73: MSTORE vf6e, vf71
    0xf75: vf75 = MLOAD vf44(0x40)
    0xf78: vf78(0x0) = CONST 
    0xf7b: vf7b = MLOAD vf78(0x0)
    0xf7c: vf7c(0x20) = CONST 
    0xf7e: vf7e(0x1287) = CONST 
    0xf86: MSTORE vf78(0x0), vf7b
    0xf8b: vf8b = SUB vf6e, vf75
    0xf8c: vf8c = ADD vf8b, vf3f(0x20)
    0xf8e: LOG3 vf75, vf8c, v5f010(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vf37, vf58
    0xf92: JUMP v641(0x1cec4)
    0x5f010: v5f010(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1cec4
    prev=[0xf28], succ=[]
    =================================
    0x1cec5: STOP 

}

function change_name(string)() public {
    Begin block 0x65d
    prev=[], succ=[0x665, 0x669]
    =================================
    0x65e: v65e = CALLVALUE 
    0x660: v660 = ISZERO v65e
    0x661: v661(0x669) = CONST 
    0x664: JUMPI v661(0x669), v660

    Begin block 0x665
    prev=[0x65d], succ=[]
    =================================
    0x665: v665(0x0) = CONST 
    0x668: REVERT v665(0x0), v665(0x0)

    Begin block 0x669
    prev=[0x65d], succ=[0x1cee5]
    =================================
    0x66b: v66b(0x40) = CONST 
    0x66e: v66e = MLOAD v66b(0x40)
    0x66f: v66f(0x20) = CONST 
    0x671: v671(0x4) = CONST 
    0x674: v674 = CALLDATALOAD v671(0x4)
    0x677: v677 = ADD v671(0x4), v674
    0x678: v678 = CALLDATALOAD v677
    0x679: v679(0x1f) = CONST 
    0x67c: v67c = ADD v678, v679(0x1f)
    0x67f: v67f = DIV v67c, v66f(0x20)
    0x681: v681 = MUL v66f(0x20), v67f
    0x683: v683 = ADD v66e, v681
    0x685: v685 = ADD v66f(0x20), v683
    0x688: MSTORE v66b(0x40), v685
    0x68b: MSTORE v66e, v678
    0x68c: v68c(0x1cee5) = CONST 
    0x690: v690 = CALLDATASIZE 
    0x694: v694(0x24) = CONST 
    0x699: v699 = ADD v694(0x24), v674
    0x69f: v69f = ADD v66e, v66f(0x20)
    0x6a5: CALLDATACOPY v69f, v699, v678
    0x6aa: v6aa(0xf93) = CONST 
    0x6b5: v6b5_0 = CALLPRIVATE v6aa(0xf93), v66e, v68c(0x1cee5)

    Begin block 0x1cee5
    prev=[0x669], succ=[]
    =================================
    0x1cee6: v1cee6(0x40) = CONST 
    0x1cee9: v1cee9 = MLOAD v1cee6(0x40)
    0x1ceeb: v1ceeb = ISZERO v6b5_0
    0x1ceec: v1ceec = ISZERO v1ceeb
    0x1ceee: MSTORE v1cee9, v1ceec
    0x1ceef: v1ceef = MLOAD v1cee6(0x40)
    0x1cef3: v1cef3 = SUB v1cee9, v1ceef
    0x1cef4: v1cef4(0x20) = CONST 
    0x1cef6: v1cef6 = ADD v1cef4(0x20), v1cef3
    0x1cef8: RETURN v1ceef, v1cef6

}

function change_tokenReward(uint256)() public {
    Begin block 0x6b6
    prev=[], succ=[0x6be, 0x6c2]
    =================================
    0x6b7: v6b7 = CALLVALUE 
    0x6b9: v6b9 = ISZERO v6b7
    0x6ba: v6ba(0x6c2) = CONST 
    0x6bd: JUMPI v6ba(0x6c2), v6b9

    Begin block 0x6be
    prev=[0x6b6], succ=[]
    =================================
    0x6be: v6be(0x0) = CONST 
    0x6c1: REVERT v6be(0x0), v6be(0x0)

    Begin block 0x6c2
    prev=[0x6b6], succ=[0x1036]
    =================================
    0x6c4: v6c4(0x1cf18) = CONST 
    0x6c7: v6c7(0x4) = CONST 
    0x6c9: v6c9 = CALLDATALOAD v6c7(0x4)
    0x6ca: v6ca(0x1036) = CONST 
    0x6cd: JUMP v6ca(0x1036)

    Begin block 0x1036
    prev=[0x6c2], succ=[0x1050, 0x1051]
    =================================
    0x1037: v1037(0x6) = CONST 
    0x1039: v1039 = SLOAD v1037(0x6)
    0x103a: v103a(0x0) = CONST 
    0x103d: v103d = CALLER 
    0x103e: v103e(0x1) = CONST 
    0x1040: v1040(0xa0) = CONST 
    0x1042: v1042(0x2) = CONST 
    0x1044: v1044(0x10000000000000000000000000000000000000000) = EXP v1042(0x2), v1040(0xa0)
    0x1045: v1045(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1044(0x10000000000000000000000000000000000000000), v103e(0x1)
    0x1048: v1048 = AND v1045(0xffffffffffffffffffffffffffffffffffffffff), v103d
    0x104a: v104a = AND v1039, v1045(0xffffffffffffffffffffffffffffffffffffffff)
    0x104b: v104b = EQ v104a, v1048
    0x104c: v104c(0x1051) = CONST 
    0x104f: JUMPI v104c(0x1051), v104b

    Begin block 0x1050
    prev=[0x1036], succ=[]
    =================================
    0x1050: THROW 

    Begin block 0x1051
    prev=[0x1036], succ=[0x1cf18]
    =================================
    0x1052: v1052(0x4) = CONST 
    0x1056: SSTORE v1052(0x4), v6c9
    0x1057: v1057(0x40) = CONST 
    0x105a: v105a = MLOAD v1057(0x40)
    0x105d: MSTORE v105a, v6c9
    0x105f: v105f = MLOAD v1057(0x40)
    0x1060: v1060(0x59ac404e6cef764888b008ebe66559133957e1b3e94afc4fda6dbdf4d0aec139) = CONST 
    0x1084: v1084 = SUB v105a, v105f
    0x1085: v1085(0x20) = CONST 
    0x1087: v1087 = ADD v1085(0x20), v1084
    0x1089: LOG1 v105f, v1087, v1060(0x59ac404e6cef764888b008ebe66559133957e1b3e94afc4fda6dbdf4d0aec139)
    0x108b: v108b(0x1) = CONST 
    0x1090: JUMP v6c4(0x1cf18)

    Begin block 0x1cf18
    prev=[0x1051], succ=[]
    =================================
    0x1cf19: v1cf19(0x40) = CONST 
    0x1cf1c: v1cf1c = MLOAD v1cf19(0x40)
    0x1cf1e: v1cf1e = ISZERO v108b(0x1)
    0x1cf1f: v1cf1f = ISZERO v1cf1e
    0x1cf21: MSTORE v1cf1c, v1cf1f
    0x1cf22: v1cf22 = MLOAD v1cf19(0x40)
    0x1cf26: v1cf26 = SUB v1cf1c, v1cf22
    0x1cf27: v1cf27(0x20) = CONST 
    0x1cf29: v1cf29 = ADD v1cf27(0x20), v1cf26
    0x1cf2b: RETURN v1cf22, v1cf29

}

function admin_token_add(uint256)() public {
    Begin block 0x6ce
    prev=[], succ=[0x6d6, 0x6da]
    =================================
    0x6cf: v6cf = CALLVALUE 
    0x6d1: v6d1 = ISZERO v6cf
    0x6d2: v6d2(0x6da) = CONST 
    0x6d5: JUMPI v6d2(0x6da), v6d1

    Begin block 0x6d6
    prev=[0x6ce], succ=[]
    =================================
    0x6d6: v6d6(0x0) = CONST 
    0x6d9: REVERT v6d6(0x0), v6d6(0x0)

    Begin block 0x6da
    prev=[0x6ce], succ=[0x1091]
    =================================
    0x6dc: v6dc(0x1cf4b) = CONST 
    0x6df: v6df(0x4) = CONST 
    0x6e1: v6e1 = CALLDATALOAD v6df(0x4)
    0x6e2: v6e2(0x1091) = CONST 
    0x6e5: JUMP v6e2(0x1091)

    Begin block 0x1091
    prev=[0x6da], succ=[0x10ab, 0x10ac]
    =================================
    0x1092: v1092(0x6) = CONST 
    0x1094: v1094 = SLOAD v1092(0x6)
    0x1095: v1095(0x0) = CONST 
    0x1098: v1098 = CALLER 
    0x1099: v1099(0x1) = CONST 
    0x109b: v109b(0xa0) = CONST 
    0x109d: v109d(0x2) = CONST 
    0x109f: v109f(0x10000000000000000000000000000000000000000) = EXP v109d(0x2), v109b(0xa0)
    0x10a0: v10a0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v109f(0x10000000000000000000000000000000000000000), v1099(0x1)
    0x10a3: v10a3 = AND v10a0(0xffffffffffffffffffffffffffffffffffffffff), v1098
    0x10a5: v10a5 = AND v1094, v10a0(0xffffffffffffffffffffffffffffffffffffffff)
    0x10a6: v10a6 = EQ v10a5, v10a3
    0x10a7: v10a7(0x10ac) = CONST 
    0x10aa: JUMPI v10a7(0x10ac), v10a6

    Begin block 0x10ab
    prev=[0x1091], succ=[]
    =================================
    0x10ab: THROW 

    Begin block 0x10ac
    prev=[0x1091], succ=[0x10d2, 0x10d6]
    =================================
    0x10ad: v10ad(0x3) = CONST 
    0x10af: v10af = SLOAD v10ad(0x3)
    0x10b0: v10b0(0x1) = CONST 
    0x10b2: v10b2(0xa0) = CONST 
    0x10b4: v10b4(0x2) = CONST 
    0x10b6: v10b6(0x10000000000000000000000000000000000000000) = EXP v10b4(0x2), v10b2(0xa0)
    0x10b7: v10b7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10b6(0x10000000000000000000000000000000000000000), v10b0(0x1)
    0x10b8: v10b8 = CALLER 
    0x10b9: v10b9 = AND v10b8, v10b7(0xffffffffffffffffffffffffffffffffffffffff)
    0x10ba: v10ba(0x0) = CONST 
    0x10be: MSTORE v10ba(0x0), v10b9
    0x10bf: v10bf(0xb) = CONST 
    0x10c1: v10c1(0x20) = CONST 
    0x10c3: MSTORE v10c1(0x20), v10bf(0xb)
    0x10c4: v10c4(0x40) = CONST 
    0x10c7: v10c7 = SHA3 v10ba(0x0), v10c4(0x40)
    0x10c8: v10c8 = SLOAD v10c7
    0x10cb: v10cb = MUL v6e1, v10af
    0x10cc: v10cc = GT v10cb, v10c8
    0x10cd: v10cd = ISZERO v10cc
    0x10ce: v10ce(0x10d6) = CONST 
    0x10d1: JUMPI v10ce(0x10d6), v10cd

    Begin block 0x10d2
    prev=[0x10ac], succ=[]
    =================================
    0x10d2: v10d2(0x0) = CONST 
    0x10d5: REVERT v10d2(0x0), v10d2(0x0)

    Begin block 0x10d6
    prev=[0x10ac], succ=[0x1cf4b]
    =================================
    0x10d7: v10d7(0x3) = CONST 
    0x10da: v10da = SLOAD v10d7(0x3)
    0x10db: v10db = CALLER 
    0x10dc: v10dc(0x1) = CONST 
    0x10de: v10de(0xa0) = CONST 
    0x10e0: v10e0(0x2) = CONST 
    0x10e2: v10e2(0x10000000000000000000000000000000000000000) = EXP v10e0(0x2), v10de(0xa0)
    0x10e3: v10e3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10e2(0x10000000000000000000000000000000000000000), v10dc(0x1)
    0x10e4: v10e4 = AND v10e3(0xffffffffffffffffffffffffffffffffffffffff), v10db
    0x10e5: v10e5(0x0) = CONST 
    0x10e9: MSTORE v10e5(0x0), v10e4
    0x10ea: v10ea(0xb) = CONST 
    0x10ec: v10ec(0x20) = CONST 
    0x10f0: MSTORE v10ec(0x20), v10ea(0xb)
    0x10f1: v10f1(0x40) = CONST 
    0x10f6: v10f6 = SHA3 v10e5(0x0), v10f1(0x40)
    0x10f8: v10f8 = SLOAD v10f6
    0x10fb: v10fb = MUL v6e1, v10da
    0x10fe: v10fe = ADD v10f8, v10fb
    0x1101: SSTORE v10f6, v10fe
    0x1103: v1103 = SLOAD v10d7(0x3)
    0x1104: v1104(0x5) = CONST 
    0x1107: v1107 = SLOAD v1104(0x5)
    0x110a: v110a = MUL v6e1, v1103
    0x110d: v110d = ADD v110a, v1107
    0x110f: SSTORE v1104(0x5), v110d
    0x1111: v1111 = MLOAD v10f1(0x40)
    0x1114: MSTORE v1111, v110a
    0x1116: v1116 = MLOAD v10f1(0x40)
    0x1119: v1119(0xeee0da3684198c606102eb07895956c0e69527b89a298e1c4e9162362db1608d) = CONST 
    0x113e: v113e = SUB v1111, v1116
    0x113f: v113f = ADD v113e, v10ec(0x20)
    0x1141: LOG2 v1116, v113f, v1119(0xeee0da3684198c606102eb07895956c0e69527b89a298e1c4e9162362db1608d), v10e4
    0x1143: v1143(0x1) = CONST 
    0x1148: JUMP v6dc(0x1cf4b)

    Begin block 0x1cf4b
    prev=[0x10d6], succ=[]
    =================================
    0x1cf4c: v1cf4c(0x40) = CONST 
    0x1cf4f: v1cf4f = MLOAD v1cf4c(0x40)
    0x1cf51: v1cf51 = ISZERO v1143(0x1)
    0x1cf52: v1cf52 = ISZERO v1cf51
    0x1cf54: MSTORE v1cf4f, v1cf52
    0x1cf55: v1cf55 = MLOAD v1cf4c(0x40)
    0x1cf59: v1cf59 = SUB v1cf4f, v1cf55
    0x1cf5a: v1cf5a(0x20) = CONST 
    0x1cf5c: v1cf5c = ADD v1cf5a(0x20), v1cf59
    0x1cf5e: RETURN v1cf55, v1cf5c

}

function change_symbol(string)() public {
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
    prev=[0x6e6], succ=[0x1cf7e]
    =================================
    0x6f4: v6f4(0x40) = CONST 
    0x6f7: v6f7 = MLOAD v6f4(0x40)
    0x6f8: v6f8(0x20) = CONST 
    0x6fa: v6fa(0x4) = CONST 
    0x6fd: v6fd = CALLDATALOAD v6fa(0x4)
    0x700: v700 = ADD v6fa(0x4), v6fd
    0x701: v701 = CALLDATALOAD v700
    0x702: v702(0x1f) = CONST 
    0x705: v705 = ADD v701, v702(0x1f)
    0x708: v708 = DIV v705, v6f8(0x20)
    0x70a: v70a = MUL v6f8(0x20), v708
    0x70c: v70c = ADD v6f7, v70a
    0x70e: v70e = ADD v6f8(0x20), v70c
    0x711: MSTORE v6f4(0x40), v70e
    0x714: MSTORE v6f7, v701
    0x715: v715(0x1cf7e) = CONST 
    0x719: v719 = CALLDATASIZE 
    0x71d: v71d(0x24) = CONST 
    0x722: v722 = ADD v71d(0x24), v6fd
    0x728: v728 = ADD v6f7, v6f8(0x20)
    0x72e: CALLDATACOPY v728, v722, v701
    0x733: v733(0x1149) = CONST 
    0x73e: v73e_0 = CALLPRIVATE v733(0x1149), v6f7, v715(0x1cf7e)

    Begin block 0x1cf7e
    prev=[0x6f2], succ=[]
    =================================
    0x1cf7f: v1cf7f(0x40) = CONST 
    0x1cf82: v1cf82 = MLOAD v1cf7f(0x40)
    0x1cf84: v1cf84 = ISZERO v73e_0
    0x1cf85: v1cf85 = ISZERO v1cf84
    0x1cf87: MSTORE v1cf82, v1cf85
    0x1cf88: v1cf88 = MLOAD v1cf7f(0x40)
    0x1cf8c: v1cf8c = SUB v1cf82, v1cf88
    0x1cf8d: v1cf8d(0x20) = CONST 
    0x1cf8f: v1cf8f = ADD v1cf8d(0x20), v1cf8c
    0x1cf91: RETURN v1cf88, v1cf8f

}

function 0x73f(v73farg0) private {
    Begin block 0x73f
    prev=[], succ=[0x77f, 0x1cfb1]
    =================================
    0x740: v740(0x0) = CONST 
    0x743: v743 = SLOAD v740(0x0)
    0x744: v744(0x40) = CONST 
    0x747: v747 = MLOAD v744(0x40)
    0x748: v748(0x20) = CONST 
    0x74a: v74a(0x2) = CONST 
    0x74c: v74c(0x1) = CONST 
    0x74f: v74f = AND v743, v74c(0x1)
    0x750: v750 = ISZERO v74f
    0x751: v751(0x100) = CONST 
    0x754: v754 = MUL v751(0x100), v750
    0x755: v755(0x0) = CONST 
    0x757: v757(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v755(0x0)
    0x758: v758 = ADD v757(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v754
    0x75b: v75b = AND v743, v758
    0x75f: v75f = DIV v75b, v74a(0x2)
    0x760: v760(0x1f) = CONST 
    0x763: v763 = ADD v75f, v760(0x1f)
    0x766: v766 = DIV v763, v748(0x20)
    0x768: v768 = MUL v748(0x20), v766
    0x76a: v76a = ADD v747, v768
    0x76c: v76c = ADD v748(0x20), v76a
    0x76f: MSTORE v744(0x40), v76c
    0x772: MSTORE v747, v75f
    0x776: v776 = ADD v747, v748(0x20)
    0x77a: v77a = ISZERO v75f
    0x77b: v77b(0x1cfb1) = CONST 
    0x77e: JUMPI v77b(0x1cfb1), v77a

    Begin block 0x77f
    prev=[0x73f], succ=[0x787, 0x79a0x73f]
    =================================
    0x780: v780(0x1f) = CONST 
    0x782: v782 = LT v780(0x1f), v75f
    0x783: v783(0x79a) = CONST 
    0x786: JUMPI v783(0x79a), v782

    Begin block 0x787
    prev=[0x77f], succ=[0x1cfd8]
    =================================
    0x787: v787(0x100) = CONST 
    0x78c: v78c = SLOAD v740(0x0)
    0x78d: v78d = DIV v78c, v787(0x100)
    0x78e: v78e = MUL v78d, v787(0x100)
    0x790: MSTORE v776, v78e
    0x792: v792(0x20) = CONST 
    0x794: v794 = ADD v792(0x20), v776
    0x796: v796(0x1cfd8) = CONST 
    0x799: JUMP v796(0x1cfd8)

    Begin block 0x1cfd8
    prev=[0x787], succ=[]
    =================================
    0x1cfdf: RETURNPRIVATE v73farg0, v747, v73farg0

    Begin block 0x79a0x73f
    prev=[0x77f], succ=[0x7a80x73f]
    =================================
    0x79c0x73f: v73f79c = ADD v776, v75f
    0x79f0x73f: v73f79f(0x0) = CONST 
    0x7a10x73f: MSTORE v73f79f(0x0), v740(0x0)
    0x7a20x73f: v73f7a2(0x20) = CONST 
    0x7a40x73f: v73f7a4(0x0) = CONST 
    0x7a60x73f: v73f7a6 = SHA3 v73f7a4(0x0), v73f7a2(0x20)
    0x4d920x73f: v73f4d92(0x7a8) = CONST 
    0x4db20x73f: JUMP v73f4d92(0x7a8)

    Begin block 0x7a80x73f
    prev=[0x7a80x73f, 0x79a0x73f], succ=[0x7bc0x73f, 0x7a80x73f]
    =================================
    0x7a80x73f_0x0: v7a873f_0 = PHI v776, v73f7b4
    0x7a80x73f_0x1: v7a873f_1 = PHI v73f7a6, v73f7b0
    0x7aa0x73f: v73f7aa = SLOAD v7a873f_1
    0x7ac0x73f: MSTORE v7a873f_0, v73f7aa
    0x7ae0x73f: v73f7ae(0x1) = CONST 
    0x7b00x73f: v73f7b0 = ADD v73f7ae(0x1), v7a873f_1
    0x7b20x73f: v73f7b2(0x20) = CONST 
    0x7b40x73f: v73f7b4 = ADD v73f7b2(0x20), v7a873f_0
    0x7b70x73f: v73f7b7 = GT v73f79c, v73f7b4
    0x7b80x73f: v73f7b8(0x7a8) = CONST 
    0x7bb0x73f: JUMPI v73f7b8(0x7a8), v73f7b7

    Begin block 0x7bc0x73f
    prev=[0x7a80x73f], succ=[0x1d0e10x73f]
    =================================
    0x7be0x73f: v73f7be = SUB v73f7b4, v73f79c
    0x7bf0x73f: v73f7bf(0x1f) = CONST 
    0x7c10x73f: v73f7c1 = AND v73f7bf(0x1f), v73f7be
    0x7c30x73f: v73f7c3 = ADD v73f79c, v73f7c1
    0x57920x73f: v73f5792(0x1d0e1) = CONST 
    0x57b20x73f: JUMP v73f5792(0x1d0e1)

    Begin block 0x1d0e10x73f
    prev=[0x7bc0x73f], succ=[]
    =================================
    0x1d0e80x73f: RETURNPRIVATE v73farg0, v747, v73farg0

    Begin block 0x1cfb1
    prev=[0x73f], succ=[]
    =================================
    0x1cfb8: RETURNPRIVATE v73farg0, v747, v73farg0

}

function 0x8ab(v8abarg0) private {
    Begin block 0x8ab
    prev=[], succ=[0x8eb, 0x1cfff]
    =================================
    0x8ac: v8ac(0x7) = CONST 
    0x8af: v8af = SLOAD v8ac(0x7)
    0x8b0: v8b0(0x40) = CONST 
    0x8b3: v8b3 = MLOAD v8b0(0x40)
    0x8b4: v8b4(0x20) = CONST 
    0x8b6: v8b6(0x2) = CONST 
    0x8b8: v8b8(0x1) = CONST 
    0x8bb: v8bb = AND v8af, v8b8(0x1)
    0x8bc: v8bc = ISZERO v8bb
    0x8bd: v8bd(0x100) = CONST 
    0x8c0: v8c0 = MUL v8bd(0x100), v8bc
    0x8c1: v8c1(0x0) = CONST 
    0x8c3: v8c3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v8c1(0x0)
    0x8c4: v8c4 = ADD v8c3(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v8c0
    0x8c7: v8c7 = AND v8af, v8c4
    0x8cb: v8cb = DIV v8c7, v8b6(0x2)
    0x8cc: v8cc(0x1f) = CONST 
    0x8cf: v8cf = ADD v8cb, v8cc(0x1f)
    0x8d2: v8d2 = DIV v8cf, v8b4(0x20)
    0x8d4: v8d4 = MUL v8b4(0x20), v8d2
    0x8d6: v8d6 = ADD v8b3, v8d4
    0x8d8: v8d8 = ADD v8b4(0x20), v8d6
    0x8db: MSTORE v8b0(0x40), v8d8
    0x8de: MSTORE v8b3, v8cb
    0x8e2: v8e2 = ADD v8b3, v8b4(0x20)
    0x8e6: v8e6 = ISZERO v8cb
    0x8e7: v8e7(0x1cfff) = CONST 
    0x8ea: JUMPI v8e7(0x1cfff), v8e6

    Begin block 0x8eb
    prev=[0x8ab], succ=[0x8f3, 0x79a0x8ab]
    =================================
    0x8ec: v8ec(0x1f) = CONST 
    0x8ee: v8ee = LT v8ec(0x1f), v8cb
    0x8ef: v8ef(0x79a) = CONST 
    0x8f2: JUMPI v8ef(0x79a), v8ee

    Begin block 0x8f3
    prev=[0x8eb], succ=[0x1d026]
    =================================
    0x8f3: v8f3(0x100) = CONST 
    0x8f8: v8f8 = SLOAD v8ac(0x7)
    0x8f9: v8f9 = DIV v8f8, v8f3(0x100)
    0x8fa: v8fa = MUL v8f9, v8f3(0x100)
    0x8fc: MSTORE v8e2, v8fa
    0x8fe: v8fe(0x20) = CONST 
    0x900: v900 = ADD v8fe(0x20), v8e2
    0x902: v902(0x1d026) = CONST 
    0x905: JUMP v902(0x1d026)

    Begin block 0x1d026
    prev=[0x8f3], succ=[]
    =================================
    0x1d02d: RETURNPRIVATE v8abarg0, v8b3, v8abarg0

    Begin block 0x79a0x8ab
    prev=[0x8eb], succ=[0x7a80x8ab]
    =================================
    0x79c0x8ab: v8ab79c = ADD v8e2, v8cb
    0x79f0x8ab: v8ab79f(0x0) = CONST 
    0x7a10x8ab: MSTORE v8ab79f(0x0), v8ac(0x7)
    0x7a20x8ab: v8ab7a2(0x20) = CONST 
    0x7a40x8ab: v8ab7a4(0x0) = CONST 
    0x7a60x8ab: v8ab7a6 = SHA3 v8ab7a4(0x0), v8ab7a2(0x20)
    0x4d920x8ab: v8ab4d92(0x7a8) = CONST 
    0x4db20x8ab: JUMP v8ab4d92(0x7a8)

    Begin block 0x7a80x8ab
    prev=[0x7a80x8ab, 0x79a0x8ab], succ=[0x7a80x8ab, 0x7bc0x8ab]
    =================================
    0x7a80x8ab_0x0: v7a88ab_0 = PHI v8e2, v8ab7b4
    0x7a80x8ab_0x1: v7a88ab_1 = PHI v8ab7b0, v8ab7a6
    0x7aa0x8ab: v8ab7aa = SLOAD v7a88ab_1
    0x7ac0x8ab: MSTORE v7a88ab_0, v8ab7aa
    0x7ae0x8ab: v8ab7ae(0x1) = CONST 
    0x7b00x8ab: v8ab7b0 = ADD v8ab7ae(0x1), v7a88ab_1
    0x7b20x8ab: v8ab7b2(0x20) = CONST 
    0x7b40x8ab: v8ab7b4 = ADD v8ab7b2(0x20), v7a88ab_0
    0x7b70x8ab: v8ab7b7 = GT v8ab79c, v8ab7b4
    0x7b80x8ab: v8ab7b8(0x7a8) = CONST 
    0x7bb0x8ab: JUMPI v8ab7b8(0x7a8), v8ab7b7

    Begin block 0x7bc0x8ab
    prev=[0x7a80x8ab], succ=[0x1d0e10x8ab]
    =================================
    0x7be0x8ab: v8ab7be = SUB v8ab7b4, v8ab79c
    0x7bf0x8ab: v8ab7bf(0x1f) = CONST 
    0x7c10x8ab: v8ab7c1 = AND v8ab7bf(0x1f), v8ab7be
    0x7c30x8ab: v8ab7c3 = ADD v8ab79c, v8ab7c1
    0x57920x8ab: v8ab5792(0x1d0e1) = CONST 
    0x57b20x8ab: JUMP v8ab5792(0x1d0e1)

    Begin block 0x1d0e10x8ab
    prev=[0x7bc0x8ab], succ=[]
    =================================
    0x1d0e80x8ab: RETURNPRIVATE v8abarg0, v8b3, v8abarg0

    Begin block 0x1cfff
    prev=[0x8ab], succ=[]
    =================================
    0x1d006: RETURNPRIVATE v8abarg0, v8b3, v8abarg0

}

function 0xbcb(vbcbarg0, vbcbarg1) private {
    Begin block 0xbcb
    prev=[], succ=[0xbe5, 0xbe6]
    =================================
    0xbcc: vbcc(0x6) = CONST 
    0xbce: vbce = SLOAD vbcc(0x6)
    0xbcf: vbcf(0x0) = CONST 
    0xbd2: vbd2 = CALLER 
    0xbd3: vbd3(0x1) = CONST 
    0xbd5: vbd5(0xa0) = CONST 
    0xbd7: vbd7(0x2) = CONST 
    0xbd9: vbd9(0x10000000000000000000000000000000000000000) = EXP vbd7(0x2), vbd5(0xa0)
    0xbda: vbda(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbd9(0x10000000000000000000000000000000000000000), vbd3(0x1)
    0xbdd: vbdd = AND vbda(0xffffffffffffffffffffffffffffffffffffffff), vbd2
    0xbdf: vbdf = AND vbce, vbda(0xffffffffffffffffffffffffffffffffffffffff)
    0xbe0: vbe0 = EQ vbdf, vbdd
    0xbe1: vbe1(0xbe6) = CONST 
    0xbe4: JUMPI vbe1(0xbe6), vbe0

    Begin block 0xbe5
    prev=[0xbcb], succ=[]
    =================================
    0xbe5: THROW 

    Begin block 0xbe6
    prev=[0xbcb], succ=[0xbf9]
    =================================
    0xbe8: vbe8 = MLOAD vbcbarg0
    0xbe9: vbe9(0xbf9) = CONST 
    0xbed: vbed(0x7) = CONST 
    0xbf0: vbf0(0x20) = CONST 
    0xbf3: vbf3 = ADD vbcbarg0, vbf0(0x20)
    0xbf5: vbf5(0x11eb) = CONST 
    0xbf8: vbf8_0 = CALLPRIVATE vbf5(0x11eb), vbe8, vbf3, vbed(0x7), vbe9(0xbf9)

    Begin block 0xbf9
    prev=[0xbe6], succ=[0xc53, 0xc990xbcb]
    =================================
    0xbfb: vbfb(0x40) = CONST 
    0xbfe: vbfe = MLOAD vbfb(0x40)
    0xbff: vbff(0x20) = CONST 
    0xc03: MSTORE vbfe, vbff(0x20)
    0xc04: vc04(0x7) = CONST 
    0xc07: vc07 = SLOAD vc04(0x7)
    0xc08: vc08(0x2) = CONST 
    0xc0a: vc0a(0x0) = CONST 
    0xc0c: vc0c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vc0a(0x0)
    0xc0d: vc0d(0x100) = CONST 
    0xc10: vc10(0x1) = CONST 
    0xc13: vc13 = AND vc07, vc10(0x1)
    0xc14: vc14 = ISZERO vc13
    0xc15: vc15 = MUL vc14, vc0d(0x100)
    0xc16: vc16 = ADD vc15, vc0c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0xc19: vc19 = AND vc07, vc16
    0xc1a: vc1a = DIV vc19, vc08(0x2)
    0xc1d: vc1d = ADD vbfe, vbff(0x20)
    0xc20: MSTORE vc1d, vc1a
    0xc21: vc21(0x7810746ebd14e15dacbbb5d65819dcc420fd491e8c2e33a3303a1531f5d94af1) = CONST 
    0xc49: vc49 = ADD vbfe, vbfb(0x40)
    0xc4e: vc4e = ISZERO vc1a
    0xc4f: vc4f(0xc99) = CONST 
    0xc52: JUMPI vc4f(0xc99), vc4e

    Begin block 0xc53
    prev=[0xbf9], succ=[0xc5b, 0xc6e0xbcb]
    =================================
    0xc54: vc54(0x1f) = CONST 
    0xc56: vc56 = LT vc54(0x1f), vc1a
    0xc57: vc57(0xc6e) = CONST 
    0xc5a: JUMPI vc57(0xc6e), vc56

    Begin block 0xc5b
    prev=[0xc53], succ=[0xc990xbcb]
    =================================
    0xc5b: vc5b(0x100) = CONST 
    0xc60: vc60 = SLOAD vc04(0x7)
    0xc61: vc61 = DIV vc60, vc5b(0x100)
    0xc62: vc62 = MUL vc61, vc5b(0x100)
    0xc64: MSTORE vc49, vc62
    0xc66: vc66(0x20) = CONST 
    0xc68: vc68 = ADD vc66(0x20), vc49
    0xc6a: vc6a(0xc99) = CONST 
    0xc6d: JUMP vc6a(0xc99)

    Begin block 0xc990xbcb
    prev=[0xbf9, 0xc5b, 0xc900xbcb], succ=[]
    =================================
    0xc990xbcb_0x2: vc99bcb_2 = PHI vc49, vc68, vbcbc97
    0xca00xbcb: vbcbca0(0x40) = CONST 
    0xca20xbcb: vbcbca2 = MLOAD vbcbca0(0x40)
    0xca50xbcb: vbcbca5 = SUB vc99bcb_2, vbcbca2
    0xca70xbcb: LOG1 vbcbca2, vbcbca5, vc21(0x7810746ebd14e15dacbbb5d65819dcc420fd491e8c2e33a3303a1531f5d94af1)
    0xca90xbcb: vbcbca9(0x1) = CONST 
    0xcae0xbcb: RETURNPRIVATE vbcbarg1, vbcbca9(0x1)

    Begin block 0xc6e0xbcb
    prev=[0xc53], succ=[0xc7c0xbcb]
    =================================
    0xc700xbcb: vbcbc70 = ADD vc49, vc1a
    0xc730xbcb: vbcbc73(0x0) = CONST 
    0xc750xbcb: MSTORE vbcbc73(0x0), vc04(0x7)
    0xc760xbcb: vbcbc76(0x20) = CONST 
    0xc780xbcb: vbcbc78(0x0) = CONST 
    0xc7a0xbcb: vbcbc7a = SHA3 vbcbc78(0x0), vbcbc76(0x20)
    0x75920xbcb: vbcb7592(0xc7c) = CONST 
    0x75b20xbcb: JUMP vbcb7592(0xc7c)

    Begin block 0xc7c0xbcb
    prev=[0xc7c0xbcb, 0xc6e0xbcb], succ=[0xc7c0xbcb, 0xc900xbcb]
    =================================
    0xc7c0xbcb_0x0: vc7cbcb_0 = PHI vc49, vbcbc88
    0xc7c0xbcb_0x1: vc7cbcb_1 = PHI vbcbc7a, vbcbc84
    0xc7e0xbcb: vbcbc7e = SLOAD vc7cbcb_1
    0xc800xbcb: MSTORE vc7cbcb_0, vbcbc7e
    0xc820xbcb: vbcbc82(0x1) = CONST 
    0xc840xbcb: vbcbc84 = ADD vbcbc82(0x1), vc7cbcb_1
    0xc860xbcb: vbcbc86(0x20) = CONST 
    0xc880xbcb: vbcbc88 = ADD vbcbc86(0x20), vc7cbcb_0
    0xc8b0xbcb: vbcbc8b = GT vbcbc70, vbcbc88
    0xc8c0xbcb: vbcbc8c(0xc7c) = CONST 
    0xc8f0xbcb: JUMPI vbcbc8c(0xc7c), vbcbc8b

    Begin block 0xc900xbcb
    prev=[0xc7c0xbcb], succ=[0xc990xbcb]
    =================================
    0xc920xbcb: vbcbc92 = SUB vbcbc88, vbcbc70
    0xc930xbcb: vbcbc93(0x1f) = CONST 
    0xc950xbcb: vbcbc95 = AND vbcbc93(0x1f), vbcbc92
    0xc970xbcb: vbcbc97 = ADD vbcbc70, vbcbc95
    0x7f920xbcb: vbcb7f92(0xc99) = CONST 
    0x7fb20xbcb: JUMP vbcb7f92(0xc99)

}

function 0xce8(vce8arg0) private {
    Begin block 0xce8
    prev=[], succ=[0xd27, 0x1d04d]
    =================================
    0xce9: vce9(0x1) = CONST 
    0xcec: vcec = SLOAD vce9(0x1)
    0xced: vced(0x40) = CONST 
    0xcf0: vcf0 = MLOAD vced(0x40)
    0xcf1: vcf1(0x20) = CONST 
    0xcf3: vcf3(0x2) = CONST 
    0xcf7: vcf7 = AND vce9(0x1), vcec
    0xcf8: vcf8 = ISZERO vcf7
    0xcf9: vcf9(0x100) = CONST 
    0xcfc: vcfc = MUL vcf9(0x100), vcf8
    0xcfd: vcfd(0x0) = CONST 
    0xcff: vcff(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vcfd(0x0)
    0xd00: vd00 = ADD vcff(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vcfc
    0xd03: vd03 = AND vcec, vd00
    0xd07: vd07 = DIV vd03, vcf3(0x2)
    0xd08: vd08(0x1f) = CONST 
    0xd0b: vd0b = ADD vd07, vd08(0x1f)
    0xd0e: vd0e = DIV vd0b, vcf1(0x20)
    0xd10: vd10 = MUL vcf1(0x20), vd0e
    0xd12: vd12 = ADD vcf0, vd10
    0xd14: vd14 = ADD vcf1(0x20), vd12
    0xd17: MSTORE vced(0x40), vd14
    0xd1a: MSTORE vcf0, vd07
    0xd1e: vd1e = ADD vcf0, vcf1(0x20)
    0xd22: vd22 = ISZERO vd07
    0xd23: vd23(0x1d04d) = CONST 
    0xd26: JUMPI vd23(0x1d04d), vd22

    Begin block 0xd27
    prev=[0xce8], succ=[0xd2f, 0x79a0xce8]
    =================================
    0xd28: vd28(0x1f) = CONST 
    0xd2a: vd2a = LT vd28(0x1f), vd07
    0xd2b: vd2b(0x79a) = CONST 
    0xd2e: JUMPI vd2b(0x79a), vd2a

    Begin block 0xd2f
    prev=[0xd27], succ=[0x1d074]
    =================================
    0xd2f: vd2f(0x100) = CONST 
    0xd34: vd34 = SLOAD vce9(0x1)
    0xd35: vd35 = DIV vd34, vd2f(0x100)
    0xd36: vd36 = MUL vd35, vd2f(0x100)
    0xd38: MSTORE vd1e, vd36
    0xd3a: vd3a(0x20) = CONST 
    0xd3c: vd3c = ADD vd3a(0x20), vd1e
    0xd3e: vd3e(0x1d074) = CONST 
    0xd41: JUMP vd3e(0x1d074)

    Begin block 0x1d074
    prev=[0xd2f], succ=[]
    =================================
    0x1d07b: RETURNPRIVATE vce8arg0, vcf0, vce8arg0

    Begin block 0x79a0xce8
    prev=[0xd27], succ=[0x7a80xce8]
    =================================
    0x79c0xce8: vce879c = ADD vd1e, vd07
    0x79f0xce8: vce879f(0x0) = CONST 
    0x7a10xce8: MSTORE vce879f(0x0), vce9(0x1)
    0x7a20xce8: vce87a2(0x20) = CONST 
    0x7a40xce8: vce87a4(0x0) = CONST 
    0x7a60xce8: vce87a6 = SHA3 vce87a4(0x0), vce87a2(0x20)
    0x4d920xce8: vce84d92(0x7a8) = CONST 
    0x4db20xce8: JUMP vce84d92(0x7a8)

    Begin block 0x7a80xce8
    prev=[0x7a80xce8, 0x79a0xce8], succ=[0x7a80xce8, 0x7bc0xce8]
    =================================
    0x7a80xce8_0x0: v7a8ce8_0 = PHI vd1e, vce87b4
    0x7a80xce8_0x1: v7a8ce8_1 = PHI vce87b0, vce87a6
    0x7aa0xce8: vce87aa = SLOAD v7a8ce8_1
    0x7ac0xce8: MSTORE v7a8ce8_0, vce87aa
    0x7ae0xce8: vce87ae(0x1) = CONST 
    0x7b00xce8: vce87b0 = ADD vce87ae(0x1), v7a8ce8_1
    0x7b20xce8: vce87b2(0x20) = CONST 
    0x7b40xce8: vce87b4 = ADD vce87b2(0x20), v7a8ce8_0
    0x7b70xce8: vce87b7 = GT vce879c, vce87b4
    0x7b80xce8: vce87b8(0x7a8) = CONST 
    0x7bb0xce8: JUMPI vce87b8(0x7a8), vce87b7

    Begin block 0x7bc0xce8
    prev=[0x7a80xce8], succ=[0x1d0e10xce8]
    =================================
    0x7be0xce8: vce87be = SUB vce87b4, vce879c
    0x7bf0xce8: vce87bf(0x1f) = CONST 
    0x7c10xce8: vce87c1 = AND vce87bf(0x1f), vce87be
    0x7c30xce8: vce87c3 = ADD vce879c, vce87c1
    0x57920xce8: vce85792(0x1d0e1) = CONST 
    0x57b20xce8: JUMP vce85792(0x1d0e1)

    Begin block 0x1d0e10xce8
    prev=[0x7bc0xce8], succ=[]
    =================================
    0x1d0e80xce8: RETURNPRIVATE vce8arg0, vcf0, vce8arg0

    Begin block 0x1d04d
    prev=[0xce8], succ=[]
    =================================
    0x1d054: RETURNPRIVATE vce8arg0, vcf0, vce8arg0

}

function 0xf93(vf93arg0, vf93arg1) private {
    Begin block 0xf93
    prev=[], succ=[0xfad, 0xfae]
    =================================
    0xf94: vf94(0x6) = CONST 
    0xf96: vf96 = SLOAD vf94(0x6)
    0xf97: vf97(0x0) = CONST 
    0xf9a: vf9a = CALLER 
    0xf9b: vf9b(0x1) = CONST 
    0xf9d: vf9d(0xa0) = CONST 
    0xf9f: vf9f(0x2) = CONST 
    0xfa1: vfa1(0x10000000000000000000000000000000000000000) = EXP vf9f(0x2), vf9d(0xa0)
    0xfa2: vfa2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfa1(0x10000000000000000000000000000000000000000), vf9b(0x1)
    0xfa5: vfa5 = AND vfa2(0xffffffffffffffffffffffffffffffffffffffff), vf9a
    0xfa7: vfa7 = AND vf96, vfa2(0xffffffffffffffffffffffffffffffffffffffff)
    0xfa8: vfa8 = EQ vfa7, vfa5
    0xfa9: vfa9(0xfae) = CONST 
    0xfac: JUMPI vfa9(0xfae), vfa8

    Begin block 0xfad
    prev=[0xf93], succ=[]
    =================================
    0xfad: THROW 

    Begin block 0xfae
    prev=[0xf93], succ=[0xfc1]
    =================================
    0xfb0: vfb0 = MLOAD vf93arg0
    0xfb1: vfb1(0xfc1) = CONST 
    0xfb5: vfb5(0x0) = CONST 
    0xfb8: vfb8(0x20) = CONST 
    0xfbb: vfbb = ADD vf93arg0, vfb8(0x20)
    0xfbd: vfbd(0x11eb) = CONST 
    0xfc0: vfc0_0 = CALLPRIVATE vfbd(0x11eb), vfb0, vfbb, vfb5(0x0), vfb1(0xfc1)

    Begin block 0xfc1
    prev=[0xfae], succ=[0x101b, 0xc990xf93]
    =================================
    0xfc3: vfc3(0x40) = CONST 
    0xfc6: vfc6 = MLOAD vfc3(0x40)
    0xfc7: vfc7(0x20) = CONST 
    0xfcb: MSTORE vfc6, vfc7(0x20)
    0xfcc: vfcc(0x0) = CONST 
    0xfcf: vfcf = SLOAD vfcc(0x0)
    0xfd0: vfd0(0x2) = CONST 
    0xfd2: vfd2(0x0) = CONST 
    0xfd4: vfd4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vfd2(0x0)
    0xfd5: vfd5(0x100) = CONST 
    0xfd8: vfd8(0x1) = CONST 
    0xfdb: vfdb = AND vfcf, vfd8(0x1)
    0xfdc: vfdc = ISZERO vfdb
    0xfdd: vfdd = MUL vfdc, vfd5(0x100)
    0xfde: vfde = ADD vfdd, vfd4(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)
    0xfe1: vfe1 = AND vfcf, vfde
    0xfe2: vfe2 = DIV vfe1, vfd0(0x2)
    0xfe5: vfe5 = ADD vfc6, vfc7(0x20)
    0xfe8: MSTORE vfe5, vfe2
    0xfe9: vfe9(0x76cb7048cdbb8df83746f64a6b2f842c267994e1413ed8663fd757367ace22c3) = CONST 
    0x1011: v1011 = ADD vfc6, vfc3(0x40)
    0x1016: v1016 = ISZERO vfe2
    0x1017: v1017(0xc99) = CONST 
    0x101a: JUMPI v1017(0xc99), v1016

    Begin block 0x101b
    prev=[0xfc1], succ=[0x1023, 0xc6e0xf93]
    =================================
    0x101c: v101c(0x1f) = CONST 
    0x101e: v101e = LT v101c(0x1f), vfe2
    0x101f: v101f(0xc6e) = CONST 
    0x1022: JUMPI v101f(0xc6e), v101e

    Begin block 0x1023
    prev=[0x101b], succ=[0xc990xf93]
    =================================
    0x1023: v1023(0x100) = CONST 
    0x1028: v1028 = SLOAD vfcc(0x0)
    0x1029: v1029 = DIV v1028, v1023(0x100)
    0x102a: v102a = MUL v1029, v1023(0x100)
    0x102c: MSTORE v1011, v102a
    0x102e: v102e(0x20) = CONST 
    0x1030: v1030 = ADD v102e(0x20), v1011
    0x1032: v1032(0xc99) = CONST 
    0x1035: JUMP v1032(0xc99)

    Begin block 0xc990xf93
    prev=[0xfc1, 0x1023, 0xc900xf93], succ=[]
    =================================
    0xc990xf93_0x2: vc99f93_2 = PHI v1011, v1030, vf93c97
    0xca00xf93: vf93ca0(0x40) = CONST 
    0xca20xf93: vf93ca2 = MLOAD vf93ca0(0x40)
    0xca50xf93: vf93ca5 = SUB vc99f93_2, vf93ca2
    0xca70xf93: LOG1 vf93ca2, vf93ca5, vfe9(0x76cb7048cdbb8df83746f64a6b2f842c267994e1413ed8663fd757367ace22c3)
    0xca90xf93: vf93ca9(0x1) = CONST 
    0xcae0xf93: RETURNPRIVATE vf93arg1, vf93ca9(0x1)

    Begin block 0xc6e0xf93
    prev=[0x101b], succ=[0xc7c0xf93]
    =================================
    0xc700xf93: vf93c70 = ADD v1011, vfe2
    0xc730xf93: vf93c73(0x0) = CONST 
    0xc750xf93: MSTORE vf93c73(0x0), vfcc(0x0)
    0xc760xf93: vf93c76(0x20) = CONST 
    0xc780xf93: vf93c78(0x0) = CONST 
    0xc7a0xf93: vf93c7a = SHA3 vf93c78(0x0), vf93c76(0x20)
    0x75920xf93: vf937592(0xc7c) = CONST 
    0x75b20xf93: JUMP vf937592(0xc7c)

    Begin block 0xc7c0xf93
    prev=[0xc7c0xf93, 0xc6e0xf93], succ=[0xc900xf93, 0xc7c0xf93]
    =================================
    0xc7c0xf93_0x0: vc7cf93_0 = PHI v1011, vf93c88
    0xc7c0xf93_0x1: vc7cf93_1 = PHI vf93c7a, vf93c84
    0xc7e0xf93: vf93c7e = SLOAD vc7cf93_1
    0xc800xf93: MSTORE vc7cf93_0, vf93c7e
    0xc820xf93: vf93c82(0x1) = CONST 
    0xc840xf93: vf93c84 = ADD vf93c82(0x1), vc7cf93_1
    0xc860xf93: vf93c86(0x20) = CONST 
    0xc880xf93: vf93c88 = ADD vf93c86(0x20), vc7cf93_0
    0xc8b0xf93: vf93c8b = GT vf93c70, vf93c88
    0xc8c0xf93: vf93c8c(0xc7c) = CONST 
    0xc8f0xf93: JUMPI vf93c8c(0xc7c), vf93c8b

    Begin block 0xc900xf93
    prev=[0xc7c0xf93], succ=[0xc990xf93]
    =================================
    0xc920xf93: vf93c92 = SUB vf93c88, vf93c70
    0xc930xf93: vf93c93(0x1f) = CONST 
    0xc950xf93: vf93c95 = AND vf93c93(0x1f), vf93c92
    0xc970xf93: vf93c97 = ADD vf93c70, vf93c95
    0x7f920xf93: vf937f92(0xc99) = CONST 
    0x7fb20xf93: JUMP vf937f92(0xc99)

}

