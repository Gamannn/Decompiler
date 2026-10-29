// ---- Gigahorse recovered facts ----
// Contract: b04_contract_197
// Public functions (17):
//   activate_kill_switch(string)  [0xd4701c35]
//   balances(address)  [0x27e235e3]
//   balances_for_refund(address)  [0x3166f49f]
//   bought_tokens()  [0x6360fc3f]
//   contract_eth_value()  [0xc42bb1e4]
//   developer()  [0xca4b208b]
//   eth_minimum()  [0xa5c860ba]
//   kill_switch()  [0xa089feea]
//   personal_withdraw(string,uint256)  [0x2a707d2c]
//   refund_contract_eth_value()  [0x4915ef4a]
//   refund_eth_value()  [0x88908546]
//   sale()  [0x6ad1fe02]
//   set_token(address)  [0xcc63a3c9]
//   token()  [0xfc0c546a]
//   token_set()  [0x8a7e30a1]
//   withdraw_refund()  [0x50d7d290]
//   withdraw_token(address)  [0x9cd3cb5d]
// Storage (13 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x2_0_0]
//   slot 0x2, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x2_1_1]
//   slot 0x3, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x3]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x6_0_0]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-19, width 20 bytes (address-sized)   [stor0x8_0_19]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, bytes 0-19, width 20 bytes (address-sized)   [stor0xa_0_19]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xb, 0xd5]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5 = CALLDATASIZE 
    0x6: v6 = ISZERO v5
    0x7: v7(0xd5) = CONST 
    0xa: JUMPI v7(0xd5), v6

    Begin block 0xb
    prev=[0x0], succ=[0x25, 0x49bf6]
    =================================
    0xb: vb(0xffffffff) = CONST 
    0x10: v10(0xe0) = CONST 
    0x12: v12(0x2) = CONST 
    0x14: v14(0x100000000000000000000000000000000000000000000000000000000) = EXP v12(0x2), v10(0xe0)
    0x15: v15(0x0) = CONST 
    0x17: v17 = CALLDATALOAD v15(0x0)
    0x18: v18 = DIV v17, v14(0x100000000000000000000000000000000000000000000000000000000)
    0x19: v19 = AND v18, vb(0xffffffff)
    0x1a: v1a(0x27e235e3) = CONST 
    0x20: v20 = EQ v19, v1a(0x27e235e3)
    0x3f1f6: v3f1f6(0x49bf6) = CONST 
    0x3f216: JUMPI v3f1f6(0x49bf6), v20

    Begin block 0x25
    prev=[0xb], succ=[0x30, 0x4a5f6]
    =================================
    0x26: v26(0x2a707d2c) = CONST 
    0x2b: v2b = EQ v26(0x2a707d2c), v19
    0x3fbf6: v3fbf6(0x4a5f6) = CONST 
    0x3fc16: JUMPI v3fbf6(0x4a5f6), v2b

    Begin block 0x30
    prev=[0x25], succ=[0x3b, 0x4aff6]
    =================================
    0x31: v31(0x3166f49f) = CONST 
    0x36: v36 = EQ v31(0x3166f49f), v19
    0x405f6: v405f6(0x4aff6) = CONST 
    0x40616: JUMPI v405f6(0x4aff6), v36

    Begin block 0x3b
    prev=[0x30], succ=[0x46, 0x4b9f6]
    =================================
    0x3c: v3c(0x4915ef4a) = CONST 
    0x41: v41 = EQ v3c(0x4915ef4a), v19
    0x40ff6: v40ff6(0x4b9f6) = CONST 
    0x41016: JUMPI v40ff6(0x4b9f6), v41

    Begin block 0x46
    prev=[0x3b], succ=[0x51, 0x4c3f6]
    =================================
    0x47: v47(0x50d7d290) = CONST 
    0x4c: v4c = EQ v47(0x50d7d290), v19
    0x419f6: v419f6(0x4c3f6) = CONST 
    0x41a16: JUMPI v419f6(0x4c3f6), v4c

    Begin block 0x51
    prev=[0x46], succ=[0x5c, 0x4cdf6]
    =================================
    0x52: v52(0x6360fc3f) = CONST 
    0x57: v57 = EQ v52(0x6360fc3f), v19
    0x423f6: v423f6(0x4cdf6) = CONST 
    0x42416: JUMPI v423f6(0x4cdf6), v57

    Begin block 0x5c
    prev=[0x51], succ=[0x67, 0x4d7f6]
    =================================
    0x5d: v5d(0x6ad1fe02) = CONST 
    0x62: v62 = EQ v5d(0x6ad1fe02), v19
    0x42df6: v42df6(0x4d7f6) = CONST 
    0x42e16: JUMPI v42df6(0x4d7f6), v62

    Begin block 0x67
    prev=[0x5c], succ=[0x72, 0x4e1f6]
    =================================
    0x68: v68(0x88908546) = CONST 
    0x6d: v6d = EQ v68(0x88908546), v19
    0x437f6: v437f6(0x4e1f6) = CONST 
    0x43816: JUMPI v437f6(0x4e1f6), v6d

    Begin block 0x72
    prev=[0x67], succ=[0x7d, 0x4ebf6]
    =================================
    0x73: v73(0x8a7e30a1) = CONST 
    0x78: v78 = EQ v73(0x8a7e30a1), v19
    0x441f6: v441f6(0x4ebf6) = CONST 
    0x44216: JUMPI v441f6(0x4ebf6), v78

    Begin block 0x7d
    prev=[0x72], succ=[0x88, 0x4f5f6]
    =================================
    0x7e: v7e(0x9cd3cb5d) = CONST 
    0x83: v83 = EQ v7e(0x9cd3cb5d), v19
    0x44bf6: v44bf6(0x4f5f6) = CONST 
    0x44c16: JUMPI v44bf6(0x4f5f6), v83

    Begin block 0x88
    prev=[0x7d], succ=[0x93, 0x4fff6]
    =================================
    0x89: v89(0xa089feea) = CONST 
    0x8e: v8e = EQ v89(0xa089feea), v19
    0x455f6: v455f6(0x4fff6) = CONST 
    0x45616: JUMPI v455f6(0x4fff6), v8e

    Begin block 0x93
    prev=[0x88], succ=[0x9e, 0x509f6]
    =================================
    0x94: v94(0xa5c860ba) = CONST 
    0x99: v99 = EQ v94(0xa5c860ba), v19
    0x45ff6: v45ff6(0x509f6) = CONST 
    0x46016: JUMPI v45ff6(0x509f6), v99

    Begin block 0x9e
    prev=[0x93], succ=[0xa9, 0x513f6]
    =================================
    0x9f: v9f(0xc42bb1e4) = CONST 
    0xa4: va4 = EQ v9f(0xc42bb1e4), v19
    0x469f6: v469f6(0x513f6) = CONST 
    0x46a16: JUMPI v469f6(0x513f6), va4

    Begin block 0xa9
    prev=[0x9e], succ=[0xb4, 0x51df6]
    =================================
    0xaa: vaa(0xca4b208b) = CONST 
    0xaf: vaf = EQ vaa(0xca4b208b), v19
    0x473f6: v473f6(0x51df6) = CONST 
    0x47416: JUMPI v473f6(0x51df6), vaf

    Begin block 0xb4
    prev=[0xa9], succ=[0xbf, 0x527f6]
    =================================
    0xb5: vb5(0xcc63a3c9) = CONST 
    0xba: vba = EQ vb5(0xcc63a3c9), v19
    0x47df6: v47df6(0x527f6) = CONST 
    0x47e16: JUMPI v47df6(0x527f6), vba

    Begin block 0xbf
    prev=[0xb4], succ=[0xca, 0x531f6]
    =================================
    0xc0: vc0(0xd4701c35) = CONST 
    0xc5: vc5 = EQ vc0(0xd4701c35), v19
    0x487f6: v487f6(0x531f6) = CONST 
    0x48816: JUMPI v487f6(0x531f6), vc5

    Begin block 0xca
    prev=[0xbf], succ=[0xd5, 0x53bf6]
    =================================
    0xcb: vcb(0xfc0c546a) = CONST 
    0xd0: vd0 = EQ vcb(0xfc0c546a), v19
    0x491f6: v491f6(0x53bf6) = CONST 
    0x49216: JUMPI v491f6(0x53bf6), vd0

    Begin block 0xd5
    prev=[0x0, 0xca], succ=[0x156cc]
    =================================
    0xd6: vd6(0x156cc) = CONST 
    0x1536: v1536(0xd9) = CONST 
    0x1556: CALLPRIVATE v1536(0xd9), vd6(0x156cc)

    Begin block 0x156cc
    prev=[0xd5], succ=[]
    =================================
    0x156cd: STOP 

    Begin block 0x53bf6
    prev=[0xca], succ=[]
    =================================
    0x53c16: v53c16(0x4aa) = CONST 
    0x53c36: CALLPRIVATE v53c16(0x4aa)

    Begin block 0x531f6
    prev=[0xbf], succ=[]
    =================================
    0x53216: v53216(0x457) = CONST 
    0x53236: CALLPRIVATE v53216(0x457)

    Begin block 0x527f6
    prev=[0xb4], succ=[]
    =================================
    0x52816: v52816(0x436) = CONST 
    0x52836: CALLPRIVATE v52816(0x436)

    Begin block 0x51df6
    prev=[0xa9], succ=[]
    =================================
    0x51e16: v51e16(0x407) = CONST 
    0x51e36: CALLPRIVATE v51e16(0x407)

    Begin block 0x513f6
    prev=[0x9e], succ=[]
    =================================
    0x51416: v51416(0x3e2) = CONST 
    0x51436: CALLPRIVATE v51416(0x3e2)

    Begin block 0x509f6
    prev=[0x93], succ=[]
    =================================
    0x50a16: v50a16(0x3bd) = CONST 
    0x50a36: CALLPRIVATE v50a16(0x3bd)

    Begin block 0x4fff6
    prev=[0x88], succ=[]
    =================================
    0x50016: v50016(0x396) = CONST 
    0x50036: CALLPRIVATE v50016(0x396)

    Begin block 0x4f5f6
    prev=[0x7d], succ=[]
    =================================
    0x4f616: v4f616(0x375) = CONST 
    0x4f636: CALLPRIVATE v4f616(0x375)

    Begin block 0x4ebf6
    prev=[0x72], succ=[]
    =================================
    0x4ec16: v4ec16(0x34e) = CONST 
    0x4ec36: CALLPRIVATE v4ec16(0x34e)

    Begin block 0x4e1f6
    prev=[0x67], succ=[]
    =================================
    0x4e216: v4e216(0x329) = CONST 
    0x4e236: CALLPRIVATE v4e216(0x329)

    Begin block 0x4d7f6
    prev=[0x5c], succ=[]
    =================================
    0x4d816: v4d816(0x2fa) = CONST 
    0x4d836: CALLPRIVATE v4d816(0x2fa)

    Begin block 0x4cdf6
    prev=[0x51], succ=[]
    =================================
    0x4ce16: v4ce16(0x2d3) = CONST 
    0x4ce36: CALLPRIVATE v4ce16(0x2d3)

    Begin block 0x4c3f6
    prev=[0x46], succ=[]
    =================================
    0x4c416: v4c416(0x2be) = CONST 
    0x4c436: CALLPRIVATE v4c416(0x2be)

    Begin block 0x4b9f6
    prev=[0x3b], succ=[]
    =================================
    0x4ba16: v4ba16(0x299) = CONST 
    0x4ba36: CALLPRIVATE v4ba16(0x299)

    Begin block 0x4aff6
    prev=[0x30], succ=[]
    =================================
    0x4b016: v4b016(0x268) = CONST 
    0x4b036: CALLPRIVATE v4b016(0x268)

    Begin block 0x4a5f6
    prev=[0x25], succ=[]
    =================================
    0x4a616: v4a616(0x213) = CONST 
    0x4a636: CALLPRIVATE v4a616(0x213)

    Begin block 0x49bf6
    prev=[0xb], succ=[]
    =================================
    0x49c16: v49c16(0x1e2) = CONST 
    0x49c36: CALLPRIVATE v49c16(0x1e2)

}

function balances(address)() public {
    Begin block 0x1e2
    prev=[], succ=[0x1e9, 0x1ed]
    =================================
    0x1e3: v1e3 = CALLVALUE 
    0x1e4: v1e4 = ISZERO v1e3
    0x1e5: v1e5(0x1ed) = CONST 
    0x1e8: JUMPI v1e5(0x1ed), v1e4

    Begin block 0x1e9
    prev=[0x1e2], succ=[]
    =================================
    0x1e9: v1e9(0x0) = CONST 
    0x1ec: REVERT v1e9(0x0), v1e9(0x0)

    Begin block 0x1ed
    prev=[0x1e2], succ=[0x4d9]
    =================================
    0x1ee: v1ee(0x1cdb8) = CONST 
    0x1f1: v1f1(0x1) = CONST 
    0x1f3: v1f3(0xa0) = CONST 
    0x1f5: v1f5(0x2) = CONST 
    0x1f7: v1f7(0x10000000000000000000000000000000000000000) = EXP v1f5(0x2), v1f3(0xa0)
    0x1f8: v1f8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1f7(0x10000000000000000000000000000000000000000), v1f1(0x1)
    0x1f9: v1f9(0x4) = CONST 
    0x1fb: v1fb = CALLDATALOAD v1f9(0x4)
    0x1fc: v1fc = AND v1fb, v1f8(0xffffffffffffffffffffffffffffffffffffffff)
    0x1fd: v1fd(0x4d9) = CONST 
    0x200: JUMP v1fd(0x4d9)

    Begin block 0x4d9
    prev=[0x1ed], succ=[0x1cdb8]
    =================================
    0x4da: v4da(0x0) = CONST 
    0x4dc: v4dc(0x20) = CONST 
    0x4e0: MSTORE v4dc(0x20), v4da(0x0)
    0x4e3: MSTORE v4da(0x0), v1fc
    0x4e4: v4e4(0x40) = CONST 
    0x4e7: v4e7 = SHA3 v4da(0x0), v4e4(0x40)
    0x4e8: v4e8 = SLOAD v4e7
    0x4ea: JUMP v1ee(0x1cdb8)

    Begin block 0x1cdb8
    prev=[0x4d9], succ=[]
    =================================
    0x1cdb9: v1cdb9(0x40) = CONST 
    0x1cdbb: v1cdbb = MLOAD v1cdb9(0x40)
    0x1cdbe: MSTORE v1cdbb, v4e8
    0x1cdbf: v1cdbf(0x20) = CONST 
    0x1cdc1: v1cdc1 = ADD v1cdbf(0x20), v1cdbb
    0x1cdc2: v1cdc2(0x40) = CONST 
    0x1cdc4: v1cdc4 = MLOAD v1cdc2(0x40)
    0x1cdc7: v1cdc7 = SUB v1cdc1, v1cdc4
    0x1cdc9: RETURN v1cdc4, v1cdc7

}

function personal_withdraw(string,uint256)() public {
    Begin block 0x213
    prev=[], succ=[0x21a, 0x21e]
    =================================
    0x214: v214 = CALLVALUE 
    0x215: v215 = ISZERO v214
    0x216: v216(0x21e) = CONST 
    0x219: JUMPI v216(0x21e), v215

    Begin block 0x21a
    prev=[0x213], succ=[]
    =================================
    0x21a: v21a(0x0) = CONST 
    0x21d: REVERT v21a(0x0), v21a(0x0)

    Begin block 0x21e
    prev=[0x213], succ=[0x1cde9]
    =================================
    0x21f: v21f(0x1cde9) = CONST 
    0x222: v222(0x4) = CONST 
    0x224: v224(0x24) = CONST 
    0x227: v227 = CALLDATALOAD v222(0x4)
    0x22a: v22a = ADD v227, v224(0x24)
    0x22d: v22d = ADD v222(0x4), v227
    0x22e: v22e = CALLDATALOAD v22d
    0x230: v230(0x20) = CONST 
    0x232: v232(0x1f) = CONST 
    0x235: v235 = ADD v22e, v232(0x1f)
    0x238: v238 = DIV v235, v230(0x20)
    0x23a: v23a = MUL v230(0x20), v238
    0x23b: v23b = ADD v23a, v230(0x20)
    0x23c: v23c(0x40) = CONST 
    0x23e: v23e = MLOAD v23c(0x40)
    0x241: v241 = ADD v23e, v23b
    0x242: v242(0x40) = CONST 
    0x244: MSTORE v242(0x40), v241
    0x247: MSTORE v23e, v22e
    0x24b: v24b(0x20) = CONST 
    0x24e: v24e = ADD v23e, v24b(0x20)
    0x254: CALLDATACOPY v24e, v22a, v22e
    0x25b: v25b = CALLDATALOAD v224(0x24)
    0x25e: v25e(0x4eb) = CONST 
    0x265: CALLPRIVATE v25e(0x4eb), v25b, v23e, v21f(0x1cde9)

    Begin block 0x1cde9
    prev=[0x21e], succ=[]
    =================================
    0x1cdea: STOP 

}

function balances_for_refund(address)() public {
    Begin block 0x268
    prev=[], succ=[0x26f, 0x273]
    =================================
    0x269: v269 = CALLVALUE 
    0x26a: v26a = ISZERO v269
    0x26b: v26b(0x273) = CONST 
    0x26e: JUMPI v26b(0x273), v26a

    Begin block 0x26f
    prev=[0x268], succ=[]
    =================================
    0x26f: v26f(0x0) = CONST 
    0x272: REVERT v26f(0x0), v26f(0x0)

    Begin block 0x273
    prev=[0x268], succ=[0x5a7]
    =================================
    0x274: v274(0x1ce0a) = CONST 
    0x277: v277(0x1) = CONST 
    0x279: v279(0xa0) = CONST 
    0x27b: v27b(0x2) = CONST 
    0x27d: v27d(0x10000000000000000000000000000000000000000) = EXP v27b(0x2), v279(0xa0)
    0x27e: v27e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v27d(0x10000000000000000000000000000000000000000), v277(0x1)
    0x27f: v27f(0x4) = CONST 
    0x281: v281 = CALLDATALOAD v27f(0x4)
    0x282: v282 = AND v281, v27e(0xffffffffffffffffffffffffffffffffffffffff)
    0x283: v283(0x5a7) = CONST 
    0x286: JUMP v283(0x5a7)

    Begin block 0x5a7
    prev=[0x273], succ=[0x1ce0a]
    =================================
    0x5a8: v5a8(0x1) = CONST 
    0x5aa: v5aa(0x20) = CONST 
    0x5ac: MSTORE v5aa(0x20), v5a8(0x1)
    0x5ad: v5ad(0x0) = CONST 
    0x5b1: MSTORE v5ad(0x0), v282
    0x5b2: v5b2(0x40) = CONST 
    0x5b5: v5b5 = SHA3 v5ad(0x0), v5b2(0x40)
    0x5b6: v5b6 = SLOAD v5b5
    0x5b8: JUMP v274(0x1ce0a)

    Begin block 0x1ce0a
    prev=[0x5a7], succ=[]
    =================================
    0x1ce0b: v1ce0b(0x40) = CONST 
    0x1ce0d: v1ce0d = MLOAD v1ce0b(0x40)
    0x1ce10: MSTORE v1ce0d, v5b6
    0x1ce11: v1ce11(0x20) = CONST 
    0x1ce13: v1ce13 = ADD v1ce11(0x20), v1ce0d
    0x1ce14: v1ce14(0x40) = CONST 
    0x1ce16: v1ce16 = MLOAD v1ce14(0x40)
    0x1ce19: v1ce19 = SUB v1ce13, v1ce16
    0x1ce1b: RETURN v1ce16, v1ce19

}

function refund_contract_eth_value()() public {
    Begin block 0x299
    prev=[], succ=[0x2a0, 0x2a4]
    =================================
    0x29a: v29a = CALLVALUE 
    0x29b: v29b = ISZERO v29a
    0x29c: v29c(0x2a4) = CONST 
    0x29f: JUMPI v29c(0x2a4), v29b

    Begin block 0x2a0
    prev=[0x299], succ=[]
    =================================
    0x2a0: v2a0(0x0) = CONST 
    0x2a3: REVERT v2a0(0x0), v2a0(0x0)

    Begin block 0x2a4
    prev=[0x299], succ=[0x5b9]
    =================================
    0x2a5: v2a5(0x1ce3b) = CONST 
    0x2a8: v2a8(0x5b9) = CONST 
    0x2ab: JUMP v2a8(0x5b9)

    Begin block 0x5b9
    prev=[0x2a4], succ=[0x1ce3b]
    =================================
    0x5ba: v5ba(0x4) = CONST 
    0x5bc: v5bc = SLOAD v5ba(0x4)
    0x5be: JUMP v2a5(0x1ce3b)

    Begin block 0x1ce3b
    prev=[0x5b9], succ=[]
    =================================
    0x1ce3c: v1ce3c(0x40) = CONST 
    0x1ce3e: v1ce3e = MLOAD v1ce3c(0x40)
    0x1ce41: MSTORE v1ce3e, v5bc
    0x1ce42: v1ce42(0x20) = CONST 
    0x1ce44: v1ce44 = ADD v1ce42(0x20), v1ce3e
    0x1ce45: v1ce45(0x40) = CONST 
    0x1ce47: v1ce47 = MLOAD v1ce45(0x40)
    0x1ce4a: v1ce4a = SUB v1ce44, v1ce47
    0x1ce4c: RETURN v1ce47, v1ce4a

}

function withdraw_refund()() public {
    Begin block 0x2be
    prev=[], succ=[0x2c5, 0x2c9]
    =================================
    0x2bf: v2bf = CALLVALUE 
    0x2c0: v2c0 = ISZERO v2bf
    0x2c1: v2c1(0x2c9) = CONST 
    0x2c4: JUMPI v2c1(0x2c9), v2c0

    Begin block 0x2c5
    prev=[0x2be], succ=[]
    =================================
    0x2c5: v2c5(0x0) = CONST 
    0x2c8: REVERT v2c5(0x0), v2c5(0x0)

    Begin block 0x2c9
    prev=[0x2be], succ=[0x1ce6c]
    =================================
    0x2ca: v2ca(0x1ce6c) = CONST 
    0x2cd: v2cd(0x5bf) = CONST 
    0x2d0: CALLPRIVATE v2cd(0x5bf), v2ca(0x1ce6c)

    Begin block 0x1ce6c
    prev=[0x2c9], succ=[]
    =================================
    0x1ce6d: STOP 

}

function bought_tokens()() public {
    Begin block 0x2d3
    prev=[], succ=[0x2da, 0x2de]
    =================================
    0x2d4: v2d4 = CALLVALUE 
    0x2d5: v2d5 = ISZERO v2d4
    0x2d6: v2d6(0x2de) = CONST 
    0x2d9: JUMPI v2d6(0x2de), v2d5

    Begin block 0x2da
    prev=[0x2d3], succ=[]
    =================================
    0x2da: v2da(0x0) = CONST 
    0x2dd: REVERT v2da(0x0), v2da(0x0)

    Begin block 0x2de
    prev=[0x2d3], succ=[0x681]
    =================================
    0x2df: v2df(0x1ce8d) = CONST 
    0x2e2: v2e2(0x681) = CONST 
    0x2e5: JUMP v2e2(0x681)

    Begin block 0x681
    prev=[0x2de], succ=[0x1ce8d]
    =================================
    0x682: v682(0x2) = CONST 
    0x684: v684 = SLOAD v682(0x2)
    0x685: v685(0xff) = CONST 
    0x687: v687 = AND v685(0xff), v684
    0x689: JUMP v2df(0x1ce8d)

    Begin block 0x1ce8d
    prev=[0x681], succ=[]
    =================================
    0x1ce8e: v1ce8e(0x40) = CONST 
    0x1ce90: v1ce90 = MLOAD v1ce8e(0x40)
    0x1ce92: v1ce92 = ISZERO v687
    0x1ce93: v1ce93 = ISZERO v1ce92
    0x1ce95: MSTORE v1ce90, v1ce93
    0x1ce96: v1ce96(0x20) = CONST 
    0x1ce98: v1ce98 = ADD v1ce96(0x20), v1ce90
    0x1ce99: v1ce99(0x40) = CONST 
    0x1ce9b: v1ce9b = MLOAD v1ce99(0x40)
    0x1ce9e: v1ce9e = SUB v1ce98, v1ce9b
    0x1cea0: RETURN v1ce9b, v1ce9e

}

function sale()() public {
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
    prev=[0x2fa], succ=[0x68a]
    =================================
    0x306: v306(0x1cec0) = CONST 
    0x309: v309(0x68a) = CONST 
    0x30c: JUMP v309(0x68a)

    Begin block 0x68a
    prev=[0x305], succ=[0x1cec0]
    =================================
    0x68b: v68b(0x9) = CONST 
    0x68d: v68d = SLOAD v68b(0x9)
    0x68e: v68e(0x1) = CONST 
    0x690: v690(0xa0) = CONST 
    0x692: v692(0x2) = CONST 
    0x694: v694(0x10000000000000000000000000000000000000000) = EXP v692(0x2), v690(0xa0)
    0x695: v695(0xffffffffffffffffffffffffffffffffffffffff) = SUB v694(0x10000000000000000000000000000000000000000), v68e(0x1)
    0x696: v696 = AND v695(0xffffffffffffffffffffffffffffffffffffffff), v68d
    0x698: JUMP v306(0x1cec0)

    Begin block 0x1cec0
    prev=[0x68a], succ=[]
    =================================
    0x1cec1: v1cec1(0x40) = CONST 
    0x1cec3: v1cec3 = MLOAD v1cec1(0x40)
    0x1cec4: v1cec4(0x1) = CONST 
    0x1cec6: v1cec6(0xa0) = CONST 
    0x1cec8: v1cec8(0x2) = CONST 
    0x1ceca: v1ceca(0x10000000000000000000000000000000000000000) = EXP v1cec8(0x2), v1cec6(0xa0)
    0x1cecb: v1cecb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ceca(0x10000000000000000000000000000000000000000), v1cec4(0x1)
    0x1cece: v1cece = AND v696, v1cecb(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ced0: MSTORE v1cec3, v1cece
    0x1ced1: v1ced1(0x20) = CONST 
    0x1ced3: v1ced3 = ADD v1ced1(0x20), v1cec3
    0x1ced4: v1ced4(0x40) = CONST 
    0x1ced6: v1ced6 = MLOAD v1ced4(0x40)
    0x1ced9: v1ced9 = SUB v1ced3, v1ced6
    0x1cedb: RETURN v1ced6, v1ced9

}

function refund_eth_value()() public {
    Begin block 0x329
    prev=[], succ=[0x330, 0x334]
    =================================
    0x32a: v32a = CALLVALUE 
    0x32b: v32b = ISZERO v32a
    0x32c: v32c(0x334) = CONST 
    0x32f: JUMPI v32c(0x334), v32b

    Begin block 0x330
    prev=[0x329], succ=[]
    =================================
    0x330: v330(0x0) = CONST 
    0x333: REVERT v330(0x0), v330(0x0)

    Begin block 0x334
    prev=[0x329], succ=[0x699]
    =================================
    0x335: v335(0x1cefb) = CONST 
    0x338: v338(0x699) = CONST 
    0x33b: JUMP v338(0x699)

    Begin block 0x699
    prev=[0x334], succ=[0x1cefb]
    =================================
    0x69a: v69a(0x5) = CONST 
    0x69c: v69c = SLOAD v69a(0x5)
    0x69e: JUMP v335(0x1cefb)

    Begin block 0x1cefb
    prev=[0x699], succ=[]
    =================================
    0x1cefc: v1cefc(0x40) = CONST 
    0x1cefe: v1cefe = MLOAD v1cefc(0x40)
    0x1cf01: MSTORE v1cefe, v69c
    0x1cf02: v1cf02(0x20) = CONST 
    0x1cf04: v1cf04 = ADD v1cf02(0x20), v1cefe
    0x1cf05: v1cf05(0x40) = CONST 
    0x1cf07: v1cf07 = MLOAD v1cf05(0x40)
    0x1cf0a: v1cf0a = SUB v1cf04, v1cf07
    0x1cf0c: RETURN v1cf07, v1cf0a

}

function token_set()() public {
    Begin block 0x34e
    prev=[], succ=[0x355, 0x359]
    =================================
    0x34f: v34f = CALLVALUE 
    0x350: v350 = ISZERO v34f
    0x351: v351(0x359) = CONST 
    0x354: JUMPI v351(0x359), v350

    Begin block 0x355
    prev=[0x34e], succ=[]
    =================================
    0x355: v355(0x0) = CONST 
    0x358: REVERT v355(0x0), v355(0x0)

    Begin block 0x359
    prev=[0x34e], succ=[0x69f]
    =================================
    0x35a: v35a(0x1cf2c) = CONST 
    0x35d: v35d(0x69f) = CONST 
    0x360: JUMP v35d(0x69f)

    Begin block 0x69f
    prev=[0x359], succ=[0x1cf2c]
    =================================
    0x6a0: v6a0(0x2) = CONST 
    0x6a2: v6a2 = SLOAD v6a0(0x2)
    0x6a3: v6a3(0x100) = CONST 
    0x6a7: v6a7 = DIV v6a2, v6a3(0x100)
    0x6a8: v6a8(0xff) = CONST 
    0x6aa: v6aa = AND v6a8(0xff), v6a7
    0x6ac: JUMP v35a(0x1cf2c)

    Begin block 0x1cf2c
    prev=[0x69f], succ=[]
    =================================
    0x1cf2d: v1cf2d(0x40) = CONST 
    0x1cf2f: v1cf2f = MLOAD v1cf2d(0x40)
    0x1cf31: v1cf31 = ISZERO v6aa
    0x1cf32: v1cf32 = ISZERO v1cf31
    0x1cf34: MSTORE v1cf2f, v1cf32
    0x1cf35: v1cf35(0x20) = CONST 
    0x1cf37: v1cf37 = ADD v1cf35(0x20), v1cf2f
    0x1cf38: v1cf38(0x40) = CONST 
    0x1cf3a: v1cf3a = MLOAD v1cf38(0x40)
    0x1cf3d: v1cf3d = SUB v1cf37, v1cf3a
    0x1cf3f: RETURN v1cf3a, v1cf3d

}

function withdraw_token(address)() public {
    Begin block 0x375
    prev=[], succ=[0x37c, 0x380]
    =================================
    0x376: v376 = CALLVALUE 
    0x377: v377 = ISZERO v376
    0x378: v378(0x380) = CONST 
    0x37b: JUMPI v378(0x380), v377

    Begin block 0x37c
    prev=[0x375], succ=[]
    =================================
    0x37c: v37c(0x0) = CONST 
    0x37f: REVERT v37c(0x0), v37c(0x0)

    Begin block 0x380
    prev=[0x375], succ=[0x1cf5f]
    =================================
    0x381: v381(0x1cf5f) = CONST 
    0x384: v384(0x1) = CONST 
    0x386: v386(0xa0) = CONST 
    0x388: v388(0x2) = CONST 
    0x38a: v38a(0x10000000000000000000000000000000000000000) = EXP v388(0x2), v386(0xa0)
    0x38b: v38b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v38a(0x10000000000000000000000000000000000000000), v384(0x1)
    0x38c: v38c(0x4) = CONST 
    0x38e: v38e = CALLDATALOAD v38c(0x4)
    0x38f: v38f = AND v38e, v38b(0xffffffffffffffffffffffffffffffffffffffff)
    0x390: v390(0x6ad) = CONST 
    0x393: CALLPRIVATE v390(0x6ad), v38f, v381(0x1cf5f)

    Begin block 0x1cf5f
    prev=[0x380], succ=[]
    =================================
    0x1cf60: STOP 

}

function kill_switch()() public {
    Begin block 0x396
    prev=[], succ=[0x39d, 0x3a1]
    =================================
    0x397: v397 = CALLVALUE 
    0x398: v398 = ISZERO v397
    0x399: v399(0x3a1) = CONST 
    0x39c: JUMPI v399(0x3a1), v398

    Begin block 0x39d
    prev=[0x396], succ=[]
    =================================
    0x39d: v39d(0x0) = CONST 
    0x3a0: REVERT v39d(0x0), v39d(0x0)

    Begin block 0x3a1
    prev=[0x396], succ=[0x93e]
    =================================
    0x3a2: v3a2(0x1cf80) = CONST 
    0x3a5: v3a5(0x93e) = CONST 
    0x3a8: JUMP v3a5(0x93e)

    Begin block 0x93e
    prev=[0x3a1], succ=[0x1cf80]
    =================================
    0x93f: v93f(0x6) = CONST 
    0x941: v941 = SLOAD v93f(0x6)
    0x942: v942(0xff) = CONST 
    0x944: v944 = AND v942(0xff), v941
    0x946: JUMP v3a2(0x1cf80)

    Begin block 0x1cf80
    prev=[0x93e], succ=[]
    =================================
    0x1cf81: v1cf81(0x40) = CONST 
    0x1cf83: v1cf83 = MLOAD v1cf81(0x40)
    0x1cf85: v1cf85 = ISZERO v944
    0x1cf86: v1cf86 = ISZERO v1cf85
    0x1cf88: MSTORE v1cf83, v1cf86
    0x1cf89: v1cf89(0x20) = CONST 
    0x1cf8b: v1cf8b = ADD v1cf89(0x20), v1cf83
    0x1cf8c: v1cf8c(0x40) = CONST 
    0x1cf8e: v1cf8e = MLOAD v1cf8c(0x40)
    0x1cf91: v1cf91 = SUB v1cf8b, v1cf8e
    0x1cf93: RETURN v1cf8e, v1cf91

}

function eth_minimum()() public {
    Begin block 0x3bd
    prev=[], succ=[0x3c4, 0x3c8]
    =================================
    0x3be: v3be = CALLVALUE 
    0x3bf: v3bf = ISZERO v3be
    0x3c0: v3c0(0x3c8) = CONST 
    0x3c3: JUMPI v3c0(0x3c8), v3bf

    Begin block 0x3c4
    prev=[0x3bd], succ=[]
    =================================
    0x3c4: v3c4(0x0) = CONST 
    0x3c7: REVERT v3c4(0x0), v3c4(0x0)

    Begin block 0x3c8
    prev=[0x3bd], succ=[0x947]
    =================================
    0x3c9: v3c9(0x1cfb3) = CONST 
    0x3cc: v3cc(0x947) = CONST 
    0x3cf: JUMP v3cc(0x947)

    Begin block 0x947
    prev=[0x3c8], succ=[0x1cfb3]
    =================================
    0x948: v948(0xb) = CONST 
    0x94a: v94a = SLOAD v948(0xb)
    0x94c: JUMP v3c9(0x1cfb3)

    Begin block 0x1cfb3
    prev=[0x947], succ=[]
    =================================
    0x1cfb4: v1cfb4(0x40) = CONST 
    0x1cfb6: v1cfb6 = MLOAD v1cfb4(0x40)
    0x1cfb9: MSTORE v1cfb6, v94a
    0x1cfba: v1cfba(0x20) = CONST 
    0x1cfbc: v1cfbc = ADD v1cfba(0x20), v1cfb6
    0x1cfbd: v1cfbd(0x40) = CONST 
    0x1cfbf: v1cfbf = MLOAD v1cfbd(0x40)
    0x1cfc2: v1cfc2 = SUB v1cfbc, v1cfbf
    0x1cfc4: RETURN v1cfbf, v1cfc2

}

function contract_eth_value()() public {
    Begin block 0x3e2
    prev=[], succ=[0x3e9, 0x3ed]
    =================================
    0x3e3: v3e3 = CALLVALUE 
    0x3e4: v3e4 = ISZERO v3e3
    0x3e5: v3e5(0x3ed) = CONST 
    0x3e8: JUMPI v3e5(0x3ed), v3e4

    Begin block 0x3e9
    prev=[0x3e2], succ=[]
    =================================
    0x3e9: v3e9(0x0) = CONST 
    0x3ec: REVERT v3e9(0x0), v3e9(0x0)

    Begin block 0x3ed
    prev=[0x3e2], succ=[0x94d]
    =================================
    0x3ee: v3ee(0x1cfe4) = CONST 
    0x3f1: v3f1(0x94d) = CONST 
    0x3f4: JUMP v3f1(0x94d)

    Begin block 0x94d
    prev=[0x3ed], succ=[0x1cfe4]
    =================================
    0x94e: v94e(0x3) = CONST 
    0x950: v950 = SLOAD v94e(0x3)
    0x952: JUMP v3ee(0x1cfe4)

    Begin block 0x1cfe4
    prev=[0x94d], succ=[]
    =================================
    0x1cfe5: v1cfe5(0x40) = CONST 
    0x1cfe7: v1cfe7 = MLOAD v1cfe5(0x40)
    0x1cfea: MSTORE v1cfe7, v950
    0x1cfeb: v1cfeb(0x20) = CONST 
    0x1cfed: v1cfed = ADD v1cfeb(0x20), v1cfe7
    0x1cfee: v1cfee(0x40) = CONST 
    0x1cff0: v1cff0 = MLOAD v1cfee(0x40)
    0x1cff3: v1cff3 = SUB v1cfed, v1cff0
    0x1cff5: RETURN v1cff0, v1cff3

}

function developer()() public {
    Begin block 0x407
    prev=[], succ=[0x40e, 0x412]
    =================================
    0x408: v408 = CALLVALUE 
    0x409: v409 = ISZERO v408
    0x40a: v40a(0x412) = CONST 
    0x40d: JUMPI v40a(0x412), v409

    Begin block 0x40e
    prev=[0x407], succ=[]
    =================================
    0x40e: v40e(0x0) = CONST 
    0x411: REVERT v40e(0x0), v40e(0x0)

    Begin block 0x412
    prev=[0x407], succ=[0x953]
    =================================
    0x413: v413(0x1d015) = CONST 
    0x416: v416(0x953) = CONST 
    0x419: JUMP v416(0x953)

    Begin block 0x953
    prev=[0x412], succ=[0x1d015]
    =================================
    0x954: v954(0x8) = CONST 
    0x956: v956 = SLOAD v954(0x8)
    0x957: v957(0x1) = CONST 
    0x959: v959(0xa0) = CONST 
    0x95b: v95b(0x2) = CONST 
    0x95d: v95d(0x10000000000000000000000000000000000000000) = EXP v95b(0x2), v959(0xa0)
    0x95e: v95e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v95d(0x10000000000000000000000000000000000000000), v957(0x1)
    0x95f: v95f = AND v95e(0xffffffffffffffffffffffffffffffffffffffff), v956
    0x961: JUMP v413(0x1d015)

    Begin block 0x1d015
    prev=[0x953], succ=[]
    =================================
    0x1d016: v1d016(0x40) = CONST 
    0x1d018: v1d018 = MLOAD v1d016(0x40)
    0x1d019: v1d019(0x1) = CONST 
    0x1d01b: v1d01b(0xa0) = CONST 
    0x1d01d: v1d01d(0x2) = CONST 
    0x1d01f: v1d01f(0x10000000000000000000000000000000000000000) = EXP v1d01d(0x2), v1d01b(0xa0)
    0x1d020: v1d020(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d01f(0x10000000000000000000000000000000000000000), v1d019(0x1)
    0x1d023: v1d023 = AND v95f, v1d020(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d025: MSTORE v1d018, v1d023
    0x1d026: v1d026(0x20) = CONST 
    0x1d028: v1d028 = ADD v1d026(0x20), v1d018
    0x1d029: v1d029(0x40) = CONST 
    0x1d02b: v1d02b = MLOAD v1d029(0x40)
    0x1d02e: v1d02e = SUB v1d028, v1d02b
    0x1d030: RETURN v1d02b, v1d02e

}

function set_token(address)() public {
    Begin block 0x436
    prev=[], succ=[0x43d, 0x441]
    =================================
    0x437: v437 = CALLVALUE 
    0x438: v438 = ISZERO v437
    0x439: v439(0x441) = CONST 
    0x43c: JUMPI v439(0x441), v438

    Begin block 0x43d
    prev=[0x436], succ=[]
    =================================
    0x43d: v43d(0x0) = CONST 
    0x440: REVERT v43d(0x0), v43d(0x0)

    Begin block 0x441
    prev=[0x436], succ=[0x1d050]
    =================================
    0x442: v442(0x1d050) = CONST 
    0x445: v445(0x1) = CONST 
    0x447: v447(0xa0) = CONST 
    0x449: v449(0x2) = CONST 
    0x44b: v44b(0x10000000000000000000000000000000000000000) = EXP v449(0x2), v447(0xa0)
    0x44c: v44c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v44b(0x10000000000000000000000000000000000000000), v445(0x1)
    0x44d: v44d(0x4) = CONST 
    0x44f: v44f = CALLDATALOAD v44d(0x4)
    0x450: v450 = AND v44f, v44c(0xffffffffffffffffffffffffffffffffffffffff)
    0x451: v451(0x962) = CONST 
    0x454: CALLPRIVATE v451(0x962), v450, v442(0x1d050)

    Begin block 0x1d050
    prev=[0x441], succ=[]
    =================================
    0x1d051: STOP 

}

function activate_kill_switch(string)() public {
    Begin block 0x457
    prev=[], succ=[0x45e, 0x462]
    =================================
    0x458: v458 = CALLVALUE 
    0x459: v459 = ISZERO v458
    0x45a: v45a(0x462) = CONST 
    0x45d: JUMPI v45a(0x462), v459

    Begin block 0x45e
    prev=[0x457], succ=[]
    =================================
    0x45e: v45e(0x0) = CONST 
    0x461: REVERT v45e(0x0), v45e(0x0)

    Begin block 0x462
    prev=[0x457], succ=[0x1d071]
    =================================
    0x463: v463(0x1d071) = CONST 
    0x466: v466(0x4) = CONST 
    0x468: v468(0x24) = CONST 
    0x46b: v46b = CALLDATALOAD v466(0x4)
    0x46e: v46e = ADD v46b, v468(0x24)
    0x471: v471 = ADD v466(0x4), v46b
    0x472: v472 = CALLDATALOAD v471
    0x474: v474(0x20) = CONST 
    0x476: v476(0x1f) = CONST 
    0x479: v479 = ADD v472, v476(0x1f)
    0x47c: v47c = DIV v479, v474(0x20)
    0x47e: v47e = MUL v474(0x20), v47c
    0x47f: v47f = ADD v47e, v474(0x20)
    0x480: v480(0x40) = CONST 
    0x482: v482 = MLOAD v480(0x40)
    0x485: v485 = ADD v482, v47f
    0x486: v486(0x40) = CONST 
    0x488: MSTORE v486(0x40), v485
    0x48b: MSTORE v482, v472
    0x48f: v48f(0x20) = CONST 
    0x492: v492 = ADD v482, v48f(0x20)
    0x498: CALLDATACOPY v492, v46e, v472
    0x49d: v49d(0x9ba) = CONST 
    0x4a7: CALLPRIVATE v49d(0x9ba), v482, v463(0x1d071)

    Begin block 0x1d071
    prev=[0x462], succ=[]
    =================================
    0x1d072: STOP 

}

function token()() public {
    Begin block 0x4aa
    prev=[], succ=[0x4b1, 0x4b5]
    =================================
    0x4ab: v4ab = CALLVALUE 
    0x4ac: v4ac = ISZERO v4ab
    0x4ad: v4ad(0x4b5) = CONST 
    0x4b0: JUMPI v4ad(0x4b5), v4ac

    Begin block 0x4b1
    prev=[0x4aa], succ=[]
    =================================
    0x4b1: v4b1(0x0) = CONST 
    0x4b4: REVERT v4b1(0x0), v4b1(0x0)

    Begin block 0x4b5
    prev=[0x4aa], succ=[0xa51]
    =================================
    0x4b6: v4b6(0x1d092) = CONST 
    0x4b9: v4b9(0xa51) = CONST 
    0x4bc: JUMP v4b9(0xa51)

    Begin block 0xa51
    prev=[0x4b5], succ=[0x1d092]
    =================================
    0xa52: va52(0xa) = CONST 
    0xa54: va54 = SLOAD va52(0xa)
    0xa55: va55(0x1) = CONST 
    0xa57: va57(0xa0) = CONST 
    0xa59: va59(0x2) = CONST 
    0xa5b: va5b(0x10000000000000000000000000000000000000000) = EXP va59(0x2), va57(0xa0)
    0xa5c: va5c(0xffffffffffffffffffffffffffffffffffffffff) = SUB va5b(0x10000000000000000000000000000000000000000), va55(0x1)
    0xa5d: va5d = AND va5c(0xffffffffffffffffffffffffffffffffffffffff), va54
    0xa5f: JUMP v4b6(0x1d092)

    Begin block 0x1d092
    prev=[0xa51], succ=[]
    =================================
    0x1d093: v1d093(0x40) = CONST 
    0x1d095: v1d095 = MLOAD v1d093(0x40)
    0x1d096: v1d096(0x1) = CONST 
    0x1d098: v1d098(0xa0) = CONST 
    0x1d09a: v1d09a(0x2) = CONST 
    0x1d09c: v1d09c(0x10000000000000000000000000000000000000000) = EXP v1d09a(0x2), v1d098(0xa0)
    0x1d09d: v1d09d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1d09c(0x10000000000000000000000000000000000000000), v1d096(0x1)
    0x1d0a0: v1d0a0 = AND va5d, v1d09d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1d0a2: MSTORE v1d095, v1d0a0
    0x1d0a3: v1d0a3(0x20) = CONST 
    0x1d0a5: v1d0a5 = ADD v1d0a3(0x20), v1d095
    0x1d0a6: v1d0a6(0x40) = CONST 
    0x1d0a8: v1d0a8 = MLOAD v1d0a6(0x40)
    0x1d0ab: v1d0ab = SUB v1d0a5, v1d0a8
    0x1d0ad: RETURN v1d0a8, v1d0ab

}

function 0x4eb(v4ebarg0, v4ebarg1, v4ebarg2) private {
    Begin block 0x4eb
    prev=[], succ=[0x503, 0x566]
    =================================
    0x4ec: v4ec(0x8) = CONST 
    0x4ee: v4ee = SLOAD v4ec(0x8)
    0x4ef: v4ef = CALLER 
    0x4f0: v4f0(0x1) = CONST 
    0x4f2: v4f2(0xa0) = CONST 
    0x4f4: v4f4(0x2) = CONST 
    0x4f6: v4f6(0x10000000000000000000000000000000000000000) = EXP v4f4(0x2), v4f2(0xa0)
    0x4f7: v4f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f6(0x10000000000000000000000000000000000000000), v4f0(0x1)
    0x4fa: v4fa = AND v4f7(0xffffffffffffffffffffffffffffffffffffffff), v4ef
    0x4fc: v4fc = AND v4ee, v4f7(0xffffffffffffffffffffffffffffffffffffffff)
    0x4fd: v4fd = EQ v4fc, v4fa
    0x4ff: v4ff(0x566) = CONST 
    0x502: JUMPI v4ff(0x566), v4fd

    Begin block 0x503
    prev=[0x4eb], succ=[0x517]
    =================================
    0x504: v504(0x7) = CONST 
    0x506: v506 = SLOAD v504(0x7)
    0x508: v508(0x40) = CONST 
    0x50a: v50a = MLOAD v508(0x40)
    0x50e: v50e = MLOAD v4ebarg1
    0x510: v510(0x20) = CONST 
    0x512: v512 = ADD v510(0x20), v4ebarg1
    0x3336: v3336(0x517) = CONST 
    0x3356: JUMP v3336(0x517)

    Begin block 0x517
    prev=[0x503, 0x524], succ=[0x520, 0x537]
    =================================
    0x517_0x2: v517_2 = PHI v50e, v52a
    0x518: v518(0x20) = CONST 
    0x51b: v51b = LT v517_2, v518(0x20)
    0x51c: v51c(0x537) = CONST 
    0x51f: JUMPI v51c(0x537), v51b

    Begin block 0x520
    prev=[0x517], succ=[0x524]
    =================================
    0x520_0x0: v520_0 = PHI v512, v532
    0x520_0x1: v520_1 = PHI v50a, v530
    0x521: v521 = MLOAD v520_0
    0x523: MSTORE v520_1, v521
    0x3d36: v3d36(0x524) = CONST 
    0x3d56: JUMP v3d36(0x524)

    Begin block 0x524
    prev=[0x520], succ=[0x517]
    =================================
    0x524_0x0: v524_0 = PHI v512, v532
    0x524_0x1: v524_1 = PHI v50a, v530
    0x524_0x2: v524_2 = PHI v50e, v52a
    0x525: v525(0x1f) = CONST 
    0x527: v527(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v525(0x1f)
    0x52a: v52a = ADD v524_2, v527(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x52c: v52c(0x20) = CONST 
    0x530: v530 = ADD v52c(0x20), v524_1
    0x532: v532 = ADD v52c(0x20), v524_0
    0x533: v533(0x517) = CONST 
    0x536: JUMP v533(0x517)

    Begin block 0x537
    prev=[0x517], succ=[0x566]
    =================================
    0x537_0x0: v537_0 = PHI v512, v532
    0x537_0x1: v537_1 = PHI v50a, v530
    0x537_0x2: v537_2 = PHI v50e, v52a
    0x538: v538(0x1) = CONST 
    0x53b: v53b(0x20) = CONST 
    0x53d: v53d = SUB v53b(0x20), v537_2
    0x53e: v53e(0x100) = CONST 
    0x541: v541 = EXP v53e(0x100), v53d
    0x542: v542 = SUB v541, v538(0x1)
    0x544: v544 = NOT v542
    0x546: v546 = MLOAD v537_0
    0x547: v547 = AND v546, v544
    0x54a: v54a = MLOAD v537_1
    0x54b: v54b = AND v54a, v542
    0x54c: v54c = OR v54b, v547
    0x54f: MSTORE v537_1, v54c
    0x556: v556 = ADD v50e, v50a
    0x559: v559(0x40) = CONST 
    0x55e: v55e = MLOAD v559(0x40)
    0x562: v562 = SUB v556, v55e
    0x564: v564 = SHA3 v55e, v562
    0x565: v565 = EQ v564, v506
    0x4736: v4736(0x566) = CONST 
    0x4756: JUMP v4736(0x566)

    Begin block 0x566
    prev=[0x4eb, 0x537], succ=[0x56d, 0x571]
    =================================
    0x566_0x0: v566_0 = PHI v4fd, v565
    0x567: v567 = ISZERO v566_0
    0x568: v568 = ISZERO v567
    0x569: v569(0x571) = CONST 
    0x56c: JUMPI v569(0x571), v568

    Begin block 0x56d
    prev=[0x566], succ=[]
    =================================
    0x56d: v56d(0x0) = CONST 
    0x570: REVERT v56d(0x0), v56d(0x0)

    Begin block 0x571
    prev=[0x566], succ=[0x59e, 0x5a2]
    =================================
    0x572: v572(0x1) = CONST 
    0x574: v574(0xa0) = CONST 
    0x576: v576(0x2) = CONST 
    0x578: v578(0x10000000000000000000000000000000000000000) = EXP v576(0x2), v574(0xa0)
    0x579: v579(0xffffffffffffffffffffffffffffffffffffffff) = SUB v578(0x10000000000000000000000000000000000000000), v572(0x1)
    0x57a: v57a = CALLER 
    0x57b: v57b = AND v57a, v579(0xffffffffffffffffffffffffffffffffffffffff)
    0x57d: v57d = ISZERO v4ebarg0
    0x57e: v57e(0x8fc) = CONST 
    0x581: v581 = MUL v57e(0x8fc), v57d
    0x583: v583(0x40) = CONST 
    0x585: v585 = MLOAD v583(0x40)
    0x586: v586(0x0) = CONST 
    0x588: v588(0x40) = CONST 
    0x58a: v58a = MLOAD v588(0x40)
    0x58d: v58d = SUB v585, v58a
    0x592: v592 = CALL v581, v57b, v4ebarg0, v58a, v58d, v58a, v586(0x0)
    0x598: v598 = ISZERO v592
    0x599: v599 = ISZERO v598
    0x59a: v59a(0x5a2) = CONST 
    0x59d: JUMPI v59a(0x5a2), v599

    Begin block 0x59e
    prev=[0x571], succ=[]
    =================================
    0x59e: v59e(0x0) = CONST 
    0x5a1: REVERT v59e(0x0), v59e(0x0)

    Begin block 0x5a2
    prev=[0x571], succ=[0x5a3]
    =================================
    0x5136: v5136(0x5a3) = CONST 
    0x5156: JUMP v5136(0x5a3)

    Begin block 0x5a3
    prev=[0x5a2], succ=[]
    =================================
    0x5a6: RETURNPRIVATE v4ebarg2

}

function 0x5bf(v5bfarg0) private {
    Begin block 0x5bf
    prev=[], succ=[0x5cc, 0x5d0]
    =================================
    0x5c0: v5c0(0x5) = CONST 
    0x5c2: v5c2 = SLOAD v5c0(0x5)
    0x5c3: v5c3(0x0) = CONST 
    0x5c6: v5c6 = ISZERO v5c2
    0x5c7: v5c7 = ISZERO v5c6
    0x5c8: v5c8(0x5d0) = CONST 
    0x5cb: JUMPI v5c8(0x5d0), v5c7

    Begin block 0x5cc
    prev=[0x5bf], succ=[]
    =================================
    0x5cc: v5cc(0x0) = CONST 
    0x5cf: REVERT v5cc(0x0), v5cc(0x0)

    Begin block 0x5d0
    prev=[0x5bf], succ=[0x5f0, 0x5f4]
    =================================
    0x5d1: v5d1(0x1) = CONST 
    0x5d3: v5d3(0xa0) = CONST 
    0x5d5: v5d5(0x2) = CONST 
    0x5d7: v5d7(0x10000000000000000000000000000000000000000) = EXP v5d5(0x2), v5d3(0xa0)
    0x5d8: v5d8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d7(0x10000000000000000000000000000000000000000), v5d1(0x1)
    0x5d9: v5d9 = CALLER 
    0x5da: v5da = AND v5d9, v5d8(0xffffffffffffffffffffffffffffffffffffffff)
    0x5db: v5db(0x0) = CONST 
    0x5df: MSTORE v5db(0x0), v5da
    0x5e0: v5e0(0x1) = CONST 
    0x5e2: v5e2(0x20) = CONST 
    0x5e4: MSTORE v5e2(0x20), v5e0(0x1)
    0x5e5: v5e5(0x40) = CONST 
    0x5e8: v5e8 = SHA3 v5db(0x0), v5e5(0x40)
    0x5e9: v5e9 = SLOAD v5e8
    0x5ea: v5ea = ISZERO v5e9
    0x5eb: v5eb = ISZERO v5ea
    0x5ec: v5ec(0x5f4) = CONST 
    0x5ef: JUMPI v5ec(0x5f4), v5eb

    Begin block 0x5f0
    prev=[0x5d0], succ=[]
    =================================
    0x5f0: v5f0(0x0) = CONST 
    0x5f3: REVERT v5f0(0x0), v5f0(0x0)

    Begin block 0x5f4
    prev=[0x5d0], succ=[0x61c, 0x61d]
    =================================
    0x5f5: v5f5(0x4) = CONST 
    0x5f7: v5f7 = SLOAD v5f5(0x4)
    0x5f8: v5f8(0x5) = CONST 
    0x5fa: v5fa = SLOAD v5f8(0x5)
    0x5fb: v5fb(0x1) = CONST 
    0x5fd: v5fd(0xa0) = CONST 
    0x5ff: v5ff(0x2) = CONST 
    0x601: v601(0x10000000000000000000000000000000000000000) = EXP v5ff(0x2), v5fd(0xa0)
    0x602: v602(0xffffffffffffffffffffffffffffffffffffffff) = SUB v601(0x10000000000000000000000000000000000000000), v5fb(0x1)
    0x603: v603 = CALLER 
    0x604: v604 = AND v603, v602(0xffffffffffffffffffffffffffffffffffffffff)
    0x605: v605(0x0) = CONST 
    0x609: MSTORE v605(0x0), v604
    0x60a: v60a(0x1) = CONST 
    0x60c: v60c(0x20) = CONST 
    0x60e: MSTORE v60c(0x20), v60a(0x1)
    0x60f: v60f(0x40) = CONST 
    0x612: v612 = SHA3 v605(0x0), v60f(0x40)
    0x613: v613 = SLOAD v612
    0x614: v614 = MUL v613, v5fa
    0x616: v616 = ISZERO v5f7
    0x617: v617 = ISZERO v616
    0x618: v618(0x61d) = CONST 
    0x61b: JUMPI v618(0x61d), v617

    Begin block 0x61c
    prev=[0x5f4], succ=[]
    =================================
    0x61c: THROW 

    Begin block 0x61d
    prev=[0x5f4], succ=[0x679, 0x67d]
    =================================
    0x61e: v61e(0x1) = CONST 
    0x620: v620(0xa0) = CONST 
    0x622: v622(0x2) = CONST 
    0x624: v624(0x10000000000000000000000000000000000000000) = EXP v622(0x2), v620(0xa0)
    0x625: v625(0xffffffffffffffffffffffffffffffffffffffff) = SUB v624(0x10000000000000000000000000000000000000000), v61e(0x1)
    0x626: v626 = CALLER 
    0x627: v627 = AND v626, v625(0xffffffffffffffffffffffffffffffffffffffff)
    0x628: v628(0x0) = CONST 
    0x62c: MSTORE v628(0x0), v627
    0x62d: v62d(0x1) = CONST 
    0x62f: v62f(0x20) = CONST 
    0x631: MSTORE v62f(0x20), v62d(0x1)
    0x632: v632(0x40) = CONST 
    0x636: v636 = SHA3 v628(0x0), v632(0x40)
    0x638: v638 = SLOAD v636
    0x639: v639(0x4) = CONST 
    0x63c: v63c = SLOAD v639(0x4)
    0x640: v640 = SUB v63c, v638
    0x642: SSTORE v639(0x4), v640
    0x643: v643(0x5) = CONST 
    0x646: v646 = SLOAD v643(0x5)
    0x64a: v64a = DIV v614, v5f7
    0x64e: v64e = SUB v646, v64a
    0x651: SSTORE v643(0x5), v64e
    0x653: SSTORE v636, v628(0x0)
    0x658: v658 = ISZERO v64a
    0x659: v659(0x8fc) = CONST 
    0x65c: v65c = MUL v659(0x8fc), v658
    0x660: v660 = MLOAD v632(0x40)
    0x661: v661(0x0) = CONST 
    0x663: v663(0x40) = CONST 
    0x665: v665 = MLOAD v663(0x40)
    0x668: v668 = SUB v660, v665
    0x66d: v66d = CALL v65c, v627, v64a, v665, v668, v665, v661(0x0)
    0x673: v673 = ISZERO v66d
    0x674: v674 = ISZERO v673
    0x675: v675(0x67d) = CONST 
    0x678: JUMPI v675(0x67d), v674

    Begin block 0x679
    prev=[0x61d], succ=[]
    =================================
    0x679: v679(0x0) = CONST 
    0x67c: REVERT v679(0x0), v679(0x0)

    Begin block 0x67d
    prev=[0x61d], succ=[0x67e]
    =================================
    0x5b36: v5b36(0x67e) = CONST 
    0x5b56: JUMP v5b36(0x67e)

    Begin block 0x67e
    prev=[0x67d], succ=[]
    =================================
    0x680: RETURNPRIVATE v5bfarg0

}

function 0x6ad(v6adarg0, v6adarg1) private {
    Begin block 0x6ad
    prev=[], succ=[0x6d6, 0x6da]
    =================================
    0x6ae: v6ae(0x1) = CONST 
    0x6b0: v6b0(0xa0) = CONST 
    0x6b2: v6b2(0x2) = CONST 
    0x6b4: v6b4(0x10000000000000000000000000000000000000000) = EXP v6b2(0x2), v6b0(0xa0)
    0x6b5: v6b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6b4(0x10000000000000000000000000000000000000000), v6ae(0x1)
    0x6b6: v6b6 = CALLER 
    0x6b7: v6b7 = AND v6b6, v6b5(0xffffffffffffffffffffffffffffffffffffffff)
    0x6b8: v6b8(0x0) = CONST 
    0x6bc: MSTORE v6b8(0x0), v6b7
    0x6bd: v6bd(0x20) = CONST 
    0x6c1: MSTORE v6bd(0x20), v6b8(0x0)
    0x6c2: v6c2(0x40) = CONST 
    0x6c5: v6c5 = SHA3 v6b8(0x0), v6c2(0x40)
    0x6c6: v6c6 = SLOAD v6c5
    0x6d0: v6d0 = ISZERO v6c6
    0x6d1: v6d1 = ISZERO v6d0
    0x6d2: v6d2(0x6da) = CONST 
    0x6d5: JUMPI v6d2(0x6da), v6d1

    Begin block 0x6d6
    prev=[0x6ad], succ=[0x934]
    =================================
    0x6d6: v6d6(0x934) = CONST 
    0x6d9: JUMP v6d6(0x934)

    Begin block 0x934
    prev=[0x91f, 0x6d6, 0x74a], succ=[0x935]
    =================================
    0x6f36: v6f36(0x935) = CONST 
    0x6f56: JUMP v6f36(0x935)

    Begin block 0x935
    prev=[0x934], succ=[0x936]
    =================================
    0x7936: v7936(0x936) = CONST 
    0x7956: JUMP v7936(0x936)

    Begin block 0x936
    prev=[0x935], succ=[]
    =================================
    0x93d: RETURNPRIVATE v6adarg1

    Begin block 0x6da
    prev=[0x6ad], succ=[0x6f2, 0x6f6]
    =================================
    0x6db: v6db(0x9) = CONST 
    0x6dd: v6dd = SLOAD v6db(0x9)
    0x6de: v6de = CALLER 
    0x6df: v6df(0x1) = CONST 
    0x6e1: v6e1(0xa0) = CONST 
    0x6e3: v6e3(0x2) = CONST 
    0x6e5: v6e5(0x10000000000000000000000000000000000000000) = EXP v6e3(0x2), v6e1(0xa0)
    0x6e6: v6e6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6e5(0x10000000000000000000000000000000000000000), v6df(0x1)
    0x6e9: v6e9 = AND v6e6(0xffffffffffffffffffffffffffffffffffffffff), v6de
    0x6eb: v6eb = AND v6dd, v6e6(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ec: v6ec = EQ v6eb, v6e9
    0x6ed: v6ed = ISZERO v6ec
    0x6ee: v6ee(0x6f6) = CONST 
    0x6f1: JUMPI v6ee(0x6f6), v6ed

    Begin block 0x6f2
    prev=[0x6da], succ=[]
    =================================
    0x6f2: v6f2(0x0) = CONST 
    0x6f5: REVERT v6f2(0x0), v6f2(0x0)

    Begin block 0x6f6
    prev=[0x6da], succ=[0x703, 0x74f]
    =================================
    0x6f7: v6f7(0x2) = CONST 
    0x6f9: v6f9 = SLOAD v6f7(0x2)
    0x6fa: v6fa(0xff) = CONST 
    0x6fc: v6fc = AND v6fa(0xff), v6f9
    0x6fd: v6fd = ISZERO v6fc
    0x6fe: v6fe = ISZERO v6fd
    0x6ff: v6ff(0x74f) = CONST 
    0x702: JUMPI v6ff(0x74f), v6fe

    Begin block 0x703
    prev=[0x6f6], succ=[0x746, 0x74a]
    =================================
    0x703: v703(0x1) = CONST 
    0x705: v705(0xa0) = CONST 
    0x707: v707(0x2) = CONST 
    0x709: v709(0x10000000000000000000000000000000000000000) = EXP v707(0x2), v705(0xa0)
    0x70a: v70a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v709(0x10000000000000000000000000000000000000000), v703(0x1)
    0x70b: v70b = CALLER 
    0x70c: v70c = AND v70b, v70a(0xffffffffffffffffffffffffffffffffffffffff)
    0x70d: v70d(0x0) = CONST 
    0x711: MSTORE v70d(0x0), v70c
    0x712: v712(0x20) = CONST 
    0x716: MSTORE v712(0x20), v70d(0x0)
    0x717: v717(0x40) = CONST 
    0x71b: v71b = SHA3 v70d(0x0), v717(0x40)
    0x71d: v71d = SLOAD v71b
    0x720: SSTORE v71b, v70d(0x0)
    0x725: v725 = ISZERO v71d
    0x726: v726(0x8fc) = CONST 
    0x729: v729 = MUL v726(0x8fc), v725
    0x72d: v72d = MLOAD v717(0x40)
    0x72e: v72e(0x0) = CONST 
    0x730: v730(0x40) = CONST 
    0x732: v732 = MLOAD v730(0x40)
    0x735: v735 = SUB v72d, v732
    0x73a: v73a = CALL v729, v70c, v71d, v732, v735, v732, v72e(0x0)
    0x740: v740 = ISZERO v73a
    0x741: v741 = ISZERO v740
    0x742: v742(0x74a) = CONST 
    0x745: JUMPI v742(0x74a), v741

    Begin block 0x746
    prev=[0x703], succ=[]
    =================================
    0x746: v746(0x0) = CONST 
    0x749: REVERT v746(0x0), v746(0x0)

    Begin block 0x74a
    prev=[0x703], succ=[0x934]
    =================================
    0x74b: v74b(0x934) = CONST 
    0x74e: JUMP v74b(0x934)

    Begin block 0x74f
    prev=[0x6f6], succ=[0x7a2, 0x7a6]
    =================================
    0x751: v751(0x1) = CONST 
    0x753: v753(0xa0) = CONST 
    0x755: v755(0x2) = CONST 
    0x757: v757(0x10000000000000000000000000000000000000000) = EXP v755(0x2), v753(0xa0)
    0x758: v758(0xffffffffffffffffffffffffffffffffffffffff) = SUB v757(0x10000000000000000000000000000000000000000), v751(0x1)
    0x759: v759 = AND v758(0xffffffffffffffffffffffffffffffffffffffff), v6adarg0
    0x75a: v75a(0x70a08231) = CONST 
    0x75f: v75f = ADDRESS 
    0x760: v760(0x0) = CONST 
    0x762: v762(0x40) = CONST 
    0x764: v764 = MLOAD v762(0x40)
    0x765: v765(0x20) = CONST 
    0x767: v767 = ADD v765(0x20), v764
    0x768: MSTORE v767, v760(0x0)
    0x769: v769(0x40) = CONST 
    0x76b: v76b = MLOAD v769(0x40)
    0x76c: v76c(0xe0) = CONST 
    0x76e: v76e(0x2) = CONST 
    0x770: v770(0x100000000000000000000000000000000000000000000000000000000) = EXP v76e(0x2), v76c(0xe0)
    0x771: v771(0xffffffff) = CONST 
    0x777: v777(0x70a08231) = AND v75a(0x70a08231), v771(0xffffffff)
    0x778: v778(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v777(0x70a08231), v770(0x100000000000000000000000000000000000000000000000000000000)
    0x77a: MSTORE v76b, v778(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x77b: v77b(0x1) = CONST 
    0x77d: v77d(0xa0) = CONST 
    0x77f: v77f(0x2) = CONST 
    0x781: v781(0x10000000000000000000000000000000000000000) = EXP v77f(0x2), v77d(0xa0)
    0x782: v782(0xffffffffffffffffffffffffffffffffffffffff) = SUB v781(0x10000000000000000000000000000000000000000), v77b(0x1)
    0x785: v785 = AND v75f, v782(0xffffffffffffffffffffffffffffffffffffffff)
    0x786: v786(0x4) = CONST 
    0x789: v789 = ADD v76b, v786(0x4)
    0x78a: MSTORE v789, v785
    0x78b: v78b(0x24) = CONST 
    0x78d: v78d = ADD v78b(0x24), v76b
    0x78e: v78e(0x20) = CONST 
    0x790: v790(0x40) = CONST 
    0x792: v792 = MLOAD v790(0x40)
    0x795: v795 = SUB v78d, v792
    0x797: v797(0x0) = CONST 
    0x79b: v79b = EXTCODESIZE v759
    0x79c: v79c = ISZERO v79b
    0x79d: v79d = ISZERO v79c
    0x79e: v79e(0x7a6) = CONST 
    0x7a1: JUMPI v79e(0x7a6), v79d

    Begin block 0x7a2
    prev=[0x74f], succ=[]
    =================================
    0x7a2: v7a2(0x0) = CONST 
    0x7a5: REVERT v7a2(0x0), v7a2(0x0)

    Begin block 0x7a6
    prev=[0x74f], succ=[0x7b3, 0x7b7]
    =================================
    0x7a7: v7a7(0x2c6) = CONST 
    0x7aa: v7aa = GAS 
    0x7ab: v7ab = SUB v7aa, v7a7(0x2c6)
    0x7ac: v7ac = CALL v7ab, v759, v797(0x0), v792, v795, v792, v78e(0x20)
    0x7ad: v7ad = ISZERO v7ac
    0x7ae: v7ae = ISZERO v7ad
    0x7af: v7af(0x7b7) = CONST 
    0x7b2: JUMPI v7af(0x7b7), v7ae

    Begin block 0x7b3
    prev=[0x7a6], succ=[]
    =================================
    0x7b3: v7b3(0x0) = CONST 
    0x7b6: REVERT v7b3(0x0), v7b3(0x0)

    Begin block 0x7b7
    prev=[0x7a6], succ=[0x7ca, 0x7ce]
    =================================
    0x7bb: v7bb(0x40) = CONST 
    0x7bd: v7bd = MLOAD v7bb(0x40)
    0x7bf: v7bf = MLOAD v7bd
    0x7c4: v7c4 = ISZERO v7bf
    0x7c5: v7c5 = ISZERO v7c4
    0x7c6: v7c6(0x7ce) = CONST 
    0x7c9: JUMPI v7c6(0x7ce), v7c5

    Begin block 0x7ca
    prev=[0x7b7], succ=[]
    =================================
    0x7ca: v7ca(0x0) = CONST 
    0x7cd: REVERT v7ca(0x0), v7ca(0x0)

    Begin block 0x7ce
    prev=[0x7b7], succ=[0x7f4, 0x7f5]
    =================================
    0x7cf: v7cf(0x3) = CONST 
    0x7d1: v7d1 = SLOAD v7cf(0x3)
    0x7d2: v7d2(0x1) = CONST 
    0x7d4: v7d4(0xa0) = CONST 
    0x7d6: v7d6(0x2) = CONST 
    0x7d8: v7d8(0x10000000000000000000000000000000000000000) = EXP v7d6(0x2), v7d4(0xa0)
    0x7d9: v7d9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7d8(0x10000000000000000000000000000000000000000), v7d2(0x1)
    0x7da: v7da = CALLER 
    0x7db: v7db = AND v7da, v7d9(0xffffffffffffffffffffffffffffffffffffffff)
    0x7dc: v7dc(0x0) = CONST 
    0x7e0: MSTORE v7dc(0x0), v7db
    0x7e1: v7e1(0x20) = CONST 
    0x7e5: MSTORE v7e1(0x20), v7dc(0x0)
    0x7e6: v7e6(0x40) = CONST 
    0x7e9: v7e9 = SHA3 v7dc(0x0), v7e6(0x40)
    0x7ea: v7ea = SLOAD v7e9
    0x7ec: v7ec = MUL v7bf, v7ea
    0x7ee: v7ee = ISZERO v7d1
    0x7ef: v7ef = ISZERO v7ee
    0x7f0: v7f0(0x7f5) = CONST 
    0x7f3: JUMPI v7f0(0x7f5), v7ef

    Begin block 0x7f4
    prev=[0x7ce], succ=[]
    =================================
    0x7f4: THROW 

    Begin block 0x7f5
    prev=[0x7ce], succ=[0x821]
    =================================
    0x7f6: v7f6(0x1) = CONST 
    0x7f8: v7f8(0xa0) = CONST 
    0x7fa: v7fa(0x2) = CONST 
    0x7fc: v7fc(0x10000000000000000000000000000000000000000) = EXP v7fa(0x2), v7f8(0xa0)
    0x7fd: v7fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7fc(0x10000000000000000000000000000000000000000), v7f6(0x1)
    0x7fe: v7fe = CALLER 
    0x7ff: v7ff = AND v7fe, v7fd(0xffffffffffffffffffffffffffffffffffffffff)
    0x800: v800(0x0) = CONST 
    0x804: MSTORE v800(0x0), v7ff
    0x805: v805(0x20) = CONST 
    0x809: MSTORE v805(0x20), v800(0x0)
    0x80a: v80a(0x40) = CONST 
    0x80d: v80d = SHA3 v800(0x0), v80a(0x40)
    0x80f: v80f = SLOAD v80d
    0x810: v810(0x3) = CONST 
    0x813: v813 = SLOAD v810(0x3)
    0x817: v817 = SUB v813, v80f
    0x819: SSTORE v810(0x3), v817
    0x81a: SSTORE v80d, v800(0x0)
    0x81b: v81b = DIV v7ec, v7d1
    0x81e: v81e(0x64) = CONST 
    0x6536: v6536(0x821) = CONST 
    0x6556: JUMP v6536(0x821)

    Begin block 0x821
    prev=[0x7f5], succ=[0x885, 0x889]
    =================================
    0x822: v822(0x8) = CONST 
    0x824: v824 = SLOAD v822(0x8)
    0x827: v827 = DIV v81b, v81e(0x64)
    0x82a: v82a(0x1) = CONST 
    0x82c: v82c(0xa0) = CONST 
    0x82e: v82e(0x2) = CONST 
    0x830: v830(0x10000000000000000000000000000000000000000) = EXP v82e(0x2), v82c(0xa0)
    0x831: v831(0xffffffffffffffffffffffffffffffffffffffff) = SUB v830(0x10000000000000000000000000000000000000000), v82a(0x1)
    0x834: v834 = AND v6adarg0, v831(0xffffffffffffffffffffffffffffffffffffffff)
    0x836: v836(0xa9059cbb) = CONST 
    0x83c: v83c = AND v831(0xffffffffffffffffffffffffffffffffffffffff), v824
    0x83e: v83e(0x0) = CONST 
    0x840: v840(0x40) = CONST 
    0x842: v842 = MLOAD v840(0x40)
    0x843: v843(0x20) = CONST 
    0x845: v845 = ADD v843(0x20), v842
    0x846: MSTORE v845, v83e(0x0)
    0x847: v847(0x40) = CONST 
    0x849: v849 = MLOAD v847(0x40)
    0x84a: v84a(0xe0) = CONST 
    0x84c: v84c(0x2) = CONST 
    0x84e: v84e(0x100000000000000000000000000000000000000000000000000000000) = EXP v84c(0x2), v84a(0xe0)
    0x84f: v84f(0xffffffff) = CONST 
    0x855: v855(0xa9059cbb) = AND v836(0xa9059cbb), v84f(0xffffffff)
    0x856: v856(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v855(0xa9059cbb), v84e(0x100000000000000000000000000000000000000000000000000000000)
    0x858: MSTORE v849, v856(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x859: v859(0x1) = CONST 
    0x85b: v85b(0xa0) = CONST 
    0x85d: v85d(0x2) = CONST 
    0x85f: v85f(0x10000000000000000000000000000000000000000) = EXP v85d(0x2), v85b(0xa0)
    0x860: v860(0xffffffffffffffffffffffffffffffffffffffff) = SUB v85f(0x10000000000000000000000000000000000000000), v859(0x1)
    0x863: v863 = AND v83c, v860(0xffffffffffffffffffffffffffffffffffffffff)
    0x864: v864(0x4) = CONST 
    0x867: v867 = ADD v849, v864(0x4)
    0x868: MSTORE v867, v863
    0x869: v869(0x24) = CONST 
    0x86c: v86c = ADD v849, v869(0x24)
    0x86d: MSTORE v86c, v827
    0x86e: v86e(0x44) = CONST 
    0x870: v870 = ADD v86e(0x44), v849
    0x871: v871(0x20) = CONST 
    0x873: v873(0x40) = CONST 
    0x875: v875 = MLOAD v873(0x40)
    0x878: v878 = SUB v870, v875
    0x87a: v87a(0x0) = CONST 
    0x87e: v87e = EXTCODESIZE v834
    0x87f: v87f = ISZERO v87e
    0x880: v880 = ISZERO v87f
    0x881: v881(0x889) = CONST 
    0x884: JUMPI v881(0x889), v880

    Begin block 0x885
    prev=[0x821], succ=[]
    =================================
    0x885: v885(0x0) = CONST 
    0x888: REVERT v885(0x0), v885(0x0)

    Begin block 0x889
    prev=[0x821], succ=[0x896, 0x89a]
    =================================
    0x88a: v88a(0x2c6) = CONST 
    0x88d: v88d = GAS 
    0x88e: v88e = SUB v88d, v88a(0x2c6)
    0x88f: v88f = CALL v88e, v834, v87a(0x0), v875, v878, v875, v871(0x20)
    0x890: v890 = ISZERO v88f
    0x891: v891 = ISZERO v890
    0x892: v892(0x89a) = CONST 
    0x895: JUMPI v892(0x89a), v891

    Begin block 0x896
    prev=[0x889], succ=[]
    =================================
    0x896: v896(0x0) = CONST 
    0x899: REVERT v896(0x0), v896(0x0)

    Begin block 0x89a
    prev=[0x889], succ=[0x8ab, 0x8af]
    =================================
    0x89e: v89e(0x40) = CONST 
    0x8a0: v8a0 = MLOAD v89e(0x40)
    0x8a2: v8a2 = MLOAD v8a0
    0x8a5: v8a5 = ISZERO v8a2
    0x8a6: v8a6 = ISZERO v8a5
    0x8a7: v8a7(0x8af) = CONST 
    0x8aa: JUMPI v8a7(0x8af), v8a6

    Begin block 0x8ab
    prev=[0x89a], succ=[]
    =================================
    0x8ab: v8ab(0x0) = CONST 
    0x8ae: REVERT v8ab(0x0), v8ab(0x0)

    Begin block 0x8af
    prev=[0x89a], succ=[0x90a, 0x90e]
    =================================
    0x8b1: v8b1(0x1) = CONST 
    0x8b3: v8b3(0xa0) = CONST 
    0x8b5: v8b5(0x2) = CONST 
    0x8b7: v8b7(0x10000000000000000000000000000000000000000) = EXP v8b5(0x2), v8b3(0xa0)
    0x8b8: v8b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8b7(0x10000000000000000000000000000000000000000), v8b1(0x1)
    0x8b9: v8b9 = AND v8b8(0xffffffffffffffffffffffffffffffffffffffff), v6adarg0
    0x8ba: v8ba(0xa9059cbb) = CONST 
    0x8bf: v8bf = CALLER 
    0x8c2: v8c2 = SUB v81b, v827
    0x8c3: v8c3(0x0) = CONST 
    0x8c5: v8c5(0x40) = CONST 
    0x8c7: v8c7 = MLOAD v8c5(0x40)
    0x8c8: v8c8(0x20) = CONST 
    0x8ca: v8ca = ADD v8c8(0x20), v8c7
    0x8cb: MSTORE v8ca, v8c3(0x0)
    0x8cc: v8cc(0x40) = CONST 
    0x8ce: v8ce = MLOAD v8cc(0x40)
    0x8cf: v8cf(0xe0) = CONST 
    0x8d1: v8d1(0x2) = CONST 
    0x8d3: v8d3(0x100000000000000000000000000000000000000000000000000000000) = EXP v8d1(0x2), v8cf(0xe0)
    0x8d4: v8d4(0xffffffff) = CONST 
    0x8da: v8da(0xa9059cbb) = AND v8ba(0xa9059cbb), v8d4(0xffffffff)
    0x8db: v8db(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v8da(0xa9059cbb), v8d3(0x100000000000000000000000000000000000000000000000000000000)
    0x8dd: MSTORE v8ce, v8db(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x8de: v8de(0x1) = CONST 
    0x8e0: v8e0(0xa0) = CONST 
    0x8e2: v8e2(0x2) = CONST 
    0x8e4: v8e4(0x10000000000000000000000000000000000000000) = EXP v8e2(0x2), v8e0(0xa0)
    0x8e5: v8e5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8e4(0x10000000000000000000000000000000000000000), v8de(0x1)
    0x8e8: v8e8 = AND v8bf, v8e5(0xffffffffffffffffffffffffffffffffffffffff)
    0x8e9: v8e9(0x4) = CONST 
    0x8ec: v8ec = ADD v8ce, v8e9(0x4)
    0x8ed: MSTORE v8ec, v8e8
    0x8ee: v8ee(0x24) = CONST 
    0x8f1: v8f1 = ADD v8ce, v8ee(0x24)
    0x8f2: MSTORE v8f1, v8c2
    0x8f3: v8f3(0x44) = CONST 
    0x8f5: v8f5 = ADD v8f3(0x44), v8ce
    0x8f6: v8f6(0x20) = CONST 
    0x8f8: v8f8(0x40) = CONST 
    0x8fa: v8fa = MLOAD v8f8(0x40)
    0x8fd: v8fd = SUB v8f5, v8fa
    0x8ff: v8ff(0x0) = CONST 
    0x903: v903 = EXTCODESIZE v8b9
    0x904: v904 = ISZERO v903
    0x905: v905 = ISZERO v904
    0x906: v906(0x90e) = CONST 
    0x909: JUMPI v906(0x90e), v905

    Begin block 0x90a
    prev=[0x8af], succ=[]
    =================================
    0x90a: v90a(0x0) = CONST 
    0x90d: REVERT v90a(0x0), v90a(0x0)

    Begin block 0x90e
    prev=[0x8af], succ=[0x91b, 0x91f]
    =================================
    0x90f: v90f(0x2c6) = CONST 
    0x912: v912 = GAS 
    0x913: v913 = SUB v912, v90f(0x2c6)
    0x914: v914 = CALL v913, v8b9, v8ff(0x0), v8fa, v8fd, v8fa, v8f6(0x20)
    0x915: v915 = ISZERO v914
    0x916: v916 = ISZERO v915
    0x917: v917(0x91f) = CONST 
    0x91a: JUMPI v917(0x91f), v916

    Begin block 0x91b
    prev=[0x90e], succ=[]
    =================================
    0x91b: v91b(0x0) = CONST 
    0x91e: REVERT v91b(0x0), v91b(0x0)

    Begin block 0x91f
    prev=[0x90e], succ=[0x930, 0x934]
    =================================
    0x923: v923(0x40) = CONST 
    0x925: v925 = MLOAD v923(0x40)
    0x927: v927 = MLOAD v925
    0x92a: v92a = ISZERO v927
    0x92b: v92b = ISZERO v92a
    0x92c: v92c(0x934) = CONST 
    0x92f: JUMPI v92c(0x934), v92b

    Begin block 0x930
    prev=[0x91f], succ=[]
    =================================
    0x930: v930(0x0) = CONST 
    0x933: REVERT v930(0x0), v930(0x0)

}

function 0x962(v962arg0, v962arg1) private {
    Begin block 0x962
    prev=[], succ=[0x979, 0x97d]
    =================================
    0x963: v963(0x8) = CONST 
    0x965: v965 = SLOAD v963(0x8)
    0x966: v966 = CALLER 
    0x967: v967(0x1) = CONST 
    0x969: v969(0xa0) = CONST 
    0x96b: v96b(0x2) = CONST 
    0x96d: v96d(0x10000000000000000000000000000000000000000) = EXP v96b(0x2), v969(0xa0)
    0x96e: v96e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v96d(0x10000000000000000000000000000000000000000), v967(0x1)
    0x971: v971 = AND v96e(0xffffffffffffffffffffffffffffffffffffffff), v966
    0x973: v973 = AND v965, v96e(0xffffffffffffffffffffffffffffffffffffffff)
    0x974: v974 = EQ v973, v971
    0x975: v975(0x97d) = CONST 
    0x978: JUMPI v975(0x97d), v974

    Begin block 0x979
    prev=[0x962], succ=[]
    =================================
    0x979: v979(0x0) = CONST 
    0x97c: REVERT v979(0x0), v979(0x0)

    Begin block 0x97d
    prev=[0x962], succ=[0x9b7]
    =================================
    0x97e: v97e(0xa) = CONST 
    0x981: v981 = SLOAD v97e(0xa)
    0x982: v982(0x1) = CONST 
    0x984: v984(0xa0) = CONST 
    0x986: v986(0x2) = CONST 
    0x988: v988(0x10000000000000000000000000000000000000000) = EXP v986(0x2), v984(0xa0)
    0x989: v989(0xffffffffffffffffffffffffffffffffffffffff) = SUB v988(0x10000000000000000000000000000000000000000), v982(0x1)
    0x98b: v98b = AND v962arg0, v989(0xffffffffffffffffffffffffffffffffffffffff)
    0x98c: v98c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9a1: v9a1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v98c(0xffffffffffffffffffffffffffffffffffffffff)
    0x9a4: v9a4 = AND v981, v9a1(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0x9a5: v9a5 = OR v9a4, v98b
    0x9a7: SSTORE v97e(0xa), v9a5
    0x9a8: v9a8(0x2) = CONST 
    0x9ab: v9ab = SLOAD v9a8(0x2)
    0x9ac: v9ac(0xff00) = CONST 
    0x9af: v9af(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v9ac(0xff00)
    0x9b0: v9b0 = AND v9af(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v9ab
    0x9b1: v9b1(0x100) = CONST 
    0x9b4: v9b4 = OR v9b1(0x100), v9b0
    0x9b6: SSTORE v9a8(0x2), v9b4
    0x8336: v8336(0x9b7) = CONST 
    0x8356: JUMP v8336(0x9b7)

    Begin block 0x9b7
    prev=[0x97d], succ=[]
    =================================
    0x9b9: RETURNPRIVATE v962arg1

}

function 0x9ba(v9baarg0, v9baarg1) private {
    Begin block 0x9ba
    prev=[], succ=[0x9d2, 0xa35]
    =================================
    0x9bb: v9bb(0x8) = CONST 
    0x9bd: v9bd = SLOAD v9bb(0x8)
    0x9be: v9be = CALLER 
    0x9bf: v9bf(0x1) = CONST 
    0x9c1: v9c1(0xa0) = CONST 
    0x9c3: v9c3(0x2) = CONST 
    0x9c5: v9c5(0x10000000000000000000000000000000000000000) = EXP v9c3(0x2), v9c1(0xa0)
    0x9c6: v9c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9c5(0x10000000000000000000000000000000000000000), v9bf(0x1)
    0x9c9: v9c9 = AND v9c6(0xffffffffffffffffffffffffffffffffffffffff), v9be
    0x9cb: v9cb = AND v9bd, v9c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x9cc: v9cc = EQ v9cb, v9c9
    0x9ce: v9ce(0xa35) = CONST 
    0x9d1: JUMPI v9ce(0xa35), v9cc

    Begin block 0x9d2
    prev=[0x9ba], succ=[0x9e6]
    =================================
    0x9d3: v9d3(0x7) = CONST 
    0x9d5: v9d5 = SLOAD v9d3(0x7)
    0x9d7: v9d7(0x40) = CONST 
    0x9d9: v9d9 = MLOAD v9d7(0x40)
    0x9dd: v9dd = MLOAD v9baarg0
    0x9df: v9df(0x20) = CONST 
    0x9e1: v9e1 = ADD v9df(0x20), v9baarg0
    0x8d36: v8d36(0x9e6) = CONST 
    0x8d56: JUMP v8d36(0x9e6)

    Begin block 0x9e6
    prev=[0x9d2, 0x9f3], succ=[0x9ef, 0xa06]
    =================================
    0x9e6_0x2: v9e6_2 = PHI v9dd, v9f9
    0x9e7: v9e7(0x20) = CONST 
    0x9ea: v9ea = LT v9e6_2, v9e7(0x20)
    0x9eb: v9eb(0xa06) = CONST 
    0x9ee: JUMPI v9eb(0xa06), v9ea

    Begin block 0x9ef
    prev=[0x9e6], succ=[0x9f3]
    =================================
    0x9ef_0x0: v9ef_0 = PHI v9e1, va01
    0x9ef_0x1: v9ef_1 = PHI v9d9, v9ff
    0x9f0: v9f0 = MLOAD v9ef_0
    0x9f2: MSTORE v9ef_1, v9f0
    0x9736: v9736(0x9f3) = CONST 
    0x9756: JUMP v9736(0x9f3)

    Begin block 0x9f3
    prev=[0x9ef], succ=[0x9e6]
    =================================
    0x9f3_0x0: v9f3_0 = PHI v9e1, va01
    0x9f3_0x1: v9f3_1 = PHI v9d9, v9ff
    0x9f3_0x2: v9f3_2 = PHI v9dd, v9f9
    0x9f4: v9f4(0x1f) = CONST 
    0x9f6: v9f6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v9f4(0x1f)
    0x9f9: v9f9 = ADD v9f3_2, v9f6(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x9fb: v9fb(0x20) = CONST 
    0x9ff: v9ff = ADD v9fb(0x20), v9f3_1
    0xa01: va01 = ADD v9fb(0x20), v9f3_0
    0xa02: va02(0x9e6) = CONST 
    0xa05: JUMP va02(0x9e6)

    Begin block 0xa06
    prev=[0x9e6], succ=[0xa35]
    =================================
    0xa06_0x0: va06_0 = PHI v9e1, va01
    0xa06_0x1: va06_1 = PHI v9d9, v9ff
    0xa06_0x2: va06_2 = PHI v9dd, v9f9
    0xa07: va07(0x1) = CONST 
    0xa0a: va0a(0x20) = CONST 
    0xa0c: va0c = SUB va0a(0x20), va06_2
    0xa0d: va0d(0x100) = CONST 
    0xa10: va10 = EXP va0d(0x100), va0c
    0xa11: va11 = SUB va10, va07(0x1)
    0xa13: va13 = NOT va11
    0xa15: va15 = MLOAD va06_0
    0xa16: va16 = AND va15, va13
    0xa19: va19 = MLOAD va06_1
    0xa1a: va1a = AND va19, va11
    0xa1b: va1b = OR va1a, va16
    0xa1e: MSTORE va06_1, va1b
    0xa25: va25 = ADD v9dd, v9d9
    0xa28: va28(0x40) = CONST 
    0xa2d: va2d = MLOAD va28(0x40)
    0xa31: va31 = SUB va25, va2d
    0xa33: va33 = SHA3 va2d, va31
    0xa34: va34 = EQ va33, v9d5
    0xa136: va136(0xa35) = CONST 
    0xa156: JUMP va136(0xa35)

    Begin block 0xa35
    prev=[0x9ba, 0xa06], succ=[0xa3c, 0xa40]
    =================================
    0xa35_0x0: va35_0 = PHI v9cc, va34
    0xa36: va36 = ISZERO va35_0
    0xa37: va37 = ISZERO va36
    0xa38: va38(0xa40) = CONST 
    0xa3b: JUMPI va38(0xa40), va37

    Begin block 0xa3c
    prev=[0xa35], succ=[]
    =================================
    0xa3c: va3c(0x0) = CONST 
    0xa3f: REVERT va3c(0x0), va3c(0x0)

    Begin block 0xa40
    prev=[0xa35], succ=[0xa4e]
    =================================
    0xa41: va41(0x6) = CONST 
    0xa44: va44 = SLOAD va41(0x6)
    0xa45: va45(0xff) = CONST 
    0xa47: va47(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT va45(0xff)
    0xa48: va48 = AND va47(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), va44
    0xa49: va49(0x1) = CONST 
    0xa4b: va4b = OR va49(0x1), va48
    0xa4d: SSTORE va41(0x6), va4b
    0xab36: vab36(0xa4e) = CONST 
    0xab56: JUMP vab36(0xa4e)

    Begin block 0xa4e
    prev=[0xa40], succ=[]
    =================================
    0xa50: RETURNPRIVATE v9baarg1

}

function 0xd9(vd9arg0) private {
    Begin block 0xd9
    prev=[], succ=[0xe6, 0x1b9]
    =================================
    0xda: vda(0x2) = CONST 
    0xdc: vdc = SLOAD vda(0x2)
    0xdd: vdd(0xff) = CONST 
    0xdf: vdf = AND vdd(0xff), vdc
    0xe0: ve0 = ISZERO vdf
    0xe1: ve1 = ISZERO ve0
    0xe2: ve2(0x1b9) = CONST 
    0xe5: JUMPI ve2(0x1b9), ve1

    Begin block 0xe6
    prev=[0xd9], succ=[0x126, 0x12a]
    =================================
    0xe6: ve6(0x1) = CONST 
    0xe8: ve8(0xa0) = CONST 
    0xea: vea(0x2) = CONST 
    0xec: vec(0x10000000000000000000000000000000000000000) = EXP vea(0x2), ve8(0xa0)
    0xed: ved(0xffffffffffffffffffffffffffffffffffffffff) = SUB vec(0x10000000000000000000000000000000000000000), ve6(0x1)
    0xee: vee = CALLER 
    0xf0: vf0 = AND ved(0xffffffffffffffffffffffffffffffffffffffff), vee
    0xf1: vf1(0x0) = CONST 
    0xf5: MSTORE vf1(0x0), vf0
    0xf6: vf6(0x20) = CONST 
    0xfa: MSTORE vf6(0x20), vf1(0x0)
    0xfb: vfb(0x40) = CONST 
    0xff: vff = SHA3 vf1(0x0), vfb(0x40)
    0x101: v101 = SLOAD vff
    0x102: v102 = CALLVALUE 
    0x105: v105 = ADD v102, v101
    0x108: SSTORE vff, v105
    0x109: v109(0x1) = CONST 
    0x10d: MSTORE vf6(0x20), v109(0x1)
    0x110: v110 = SHA3 vf1(0x0), vfb(0x40)
    0x112: v112 = SLOAD v110
    0x115: v115 = ADD v102, v112
    0x117: SSTORE v110, v115
    0x118: v118(0xb) = CONST 
    0x11a: v11a = SLOAD v118(0xb)
    0x11b: v11b = ADDRESS 
    0x11e: v11e = AND ved(0xffffffffffffffffffffffffffffffffffffffff), v11b
    0x11f: v11f = BALANCE v11e
    0x120: v120 = LT v11f, v11a
    0x121: v121 = ISZERO v120
    0x122: v122(0x12a) = CONST 
    0x125: JUMPI v122(0x12a), v121

    Begin block 0x126
    prev=[0xe6], succ=[0x156ed]
    =================================
    0x126: v126(0x156ed) = CONST 
    0x129: JUMP v126(0x156ed)

    Begin block 0x156ed
    prev=[0x126], succ=[0x1f887]
    =================================
    0x17e46: v17e46(0x1f887) = CONST 
    0x17e66: JUMP v17e46(0x1f887)

    Begin block 0x1f887
    prev=[0x156ed], succ=[]
    =================================
    0x1f888: RETURNPRIVATE vd9arg0

    Begin block 0x12a
    prev=[0xe6], succ=[0x136, 0x13a]
    =================================
    0x12b: v12b(0x6) = CONST 
    0x12d: v12d = SLOAD v12b(0x6)
    0x12e: v12e(0xff) = CONST 
    0x130: v130 = AND v12e(0xff), v12d
    0x131: v131 = ISZERO v130
    0x132: v132(0x13a) = CONST 
    0x135: JUMPI v132(0x13a), v131

    Begin block 0x136
    prev=[0x12a], succ=[0x17e86]
    =================================
    0x136: v136(0x17e86) = CONST 
    0x139: JUMP v136(0x17e86)

    Begin block 0x17e86
    prev=[0x136], succ=[0x1f8c9]
    =================================
    0x1a5df: v1a5df(0x1f8c9) = CONST 
    0x1a5ff: JUMP v1a5df(0x1f8c9)

    Begin block 0x1f8c9
    prev=[0x17e86], succ=[]
    =================================
    0x1f8ca: RETURNPRIVATE vd9arg0

    Begin block 0x13a
    prev=[0x12a], succ=[0x14d, 0x151]
    =================================
    0x13b: v13b(0x9) = CONST 
    0x13d: v13d = SLOAD v13b(0x9)
    0x13e: v13e(0x1) = CONST 
    0x140: v140(0xa0) = CONST 
    0x142: v142(0x2) = CONST 
    0x144: v144(0x10000000000000000000000000000000000000000) = EXP v142(0x2), v140(0xa0)
    0x145: v145(0xffffffffffffffffffffffffffffffffffffffff) = SUB v144(0x10000000000000000000000000000000000000000), v13e(0x1)
    0x146: v146 = AND v145(0xffffffffffffffffffffffffffffffffffffffff), v13d
    0x147: v147 = ISZERO v146
    0x148: v148 = ISZERO v147
    0x149: v149(0x151) = CONST 
    0x14c: JUMPI v149(0x151), v148

    Begin block 0x14d
    prev=[0x13a], succ=[]
    =================================
    0x14d: v14d(0x0) = CONST 
    0x150: REVERT v14d(0x0), v14d(0x0)

    Begin block 0x151
    prev=[0x13a], succ=[0x19b, 0x19f]
    =================================
    0x152: v152(0x2) = CONST 
    0x155: v155 = SLOAD v152(0x2)
    0x156: v156(0xff) = CONST 
    0x158: v158(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v156(0xff)
    0x159: v159 = AND v158(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v155
    0x15a: v15a(0x1) = CONST 
    0x15c: v15c = OR v15a(0x1), v159
    0x15e: SSTORE v152(0x2), v15c
    0x15f: v15f(0x1) = CONST 
    0x161: v161(0xa0) = CONST 
    0x163: v163(0x2) = CONST 
    0x165: v165(0x10000000000000000000000000000000000000000) = EXP v163(0x2), v161(0xa0)
    0x166: v166(0xffffffffffffffffffffffffffffffffffffffff) = SUB v165(0x10000000000000000000000000000000000000000), v15f(0x1)
    0x167: v167 = ADDRESS 
    0x169: v169 = AND v166(0xffffffffffffffffffffffffffffffffffffffff), v167
    0x16b: v16b = BALANCE v169
    0x16c: v16c(0x3) = CONST 
    0x170: SSTORE v16c(0x3), v16b
    0x172: v172 = BALANCE v169
    0x173: v173(0x4) = CONST 
    0x175: SSTORE v173(0x4), v172
    0x176: v176(0x9) = CONST 
    0x178: v178 = SLOAD v176(0x9)
    0x17b: v17b = AND v166(0xffffffffffffffffffffffffffffffffffffffff), v178
    0x17d: v17d(0x40) = CONST 
    0x17f: v17f = MLOAD v17d(0x40)
    0x180: v180(0x0) = CONST 
    0x182: v182(0x40) = CONST 
    0x184: v184 = MLOAD v182(0x40)
    0x187: v187 = SUB v17f, v184
    0x18b: v18b(0x8796) = CONST 
    0x18e: v18e = GAS 
    0x18f: v18f = SUB v18e, v18b(0x8796)
    0x190: v190 = CALL v18f, v17b, v16b, v184, v187, v184, v180(0x0)
    0x195: v195 = ISZERO v190
    0x196: v196 = ISZERO v195
    0x197: v197(0x19f) = CONST 
    0x19a: JUMPI v197(0x19f), v196

    Begin block 0x19b
    prev=[0x151], succ=[]
    =================================
    0x19b: v19b(0x0) = CONST 
    0x19e: REVERT v19b(0x0), v19b(0x0)

    Begin block 0x19f
    prev=[0x151], succ=[0x1b0, 0x1b4]
    =================================
    0x1a0: v1a0(0x1) = CONST 
    0x1a2: v1a2(0xa0) = CONST 
    0x1a4: v1a4(0x2) = CONST 
    0x1a6: v1a6(0x10000000000000000000000000000000000000000) = EXP v1a4(0x2), v1a2(0xa0)
    0x1a7: v1a7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a6(0x10000000000000000000000000000000000000000), v1a0(0x1)
    0x1a8: v1a8 = ADDRESS 
    0x1a9: v1a9 = AND v1a8, v1a7(0xffffffffffffffffffffffffffffffffffffffff)
    0x1aa: v1aa = BALANCE v1a9
    0x1ab: v1ab = ISZERO v1aa
    0x1ac: v1ac(0x1b4) = CONST 
    0x1af: JUMPI v1ac(0x1b4), v1ab

    Begin block 0x1b0
    prev=[0x19f], succ=[]
    =================================
    0x1b0: v1b0(0x0) = CONST 
    0x1b3: REVERT v1b0(0x0), v1b0(0x0)

    Begin block 0x1b4
    prev=[0x19f], succ=[0x1a61f]
    =================================
    0x1b5: v1b5(0x1a61f) = CONST 
    0x1b8: JUMP v1b5(0x1a61f)

    Begin block 0x1a61f
    prev=[0x1b4], succ=[0x1f8a8]
    =================================
    0x1cd78: v1cd78(0x1f8a8) = CONST 
    0x1cd98: JUMP v1cd78(0x1f8a8)

    Begin block 0x1f8a8
    prev=[0x1a61f], succ=[]
    =================================
    0x1f8a9: RETURNPRIVATE vd9arg0

    Begin block 0x1b9
    prev=[0xd9], succ=[0x1d0, 0x1d4]
    =================================
    0x1ba: v1ba(0x9) = CONST 
    0x1bc: v1bc = SLOAD v1ba(0x9)
    0x1bd: v1bd = CALLER 
    0x1be: v1be(0x1) = CONST 
    0x1c0: v1c0(0xa0) = CONST 
    0x1c2: v1c2(0x2) = CONST 
    0x1c4: v1c4(0x10000000000000000000000000000000000000000) = EXP v1c2(0x2), v1c0(0xa0)
    0x1c5: v1c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c4(0x10000000000000000000000000000000000000000), v1be(0x1)
    0x1c8: v1c8 = AND v1c5(0xffffffffffffffffffffffffffffffffffffffff), v1bd
    0x1ca: v1ca = AND v1bc, v1c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x1cb: v1cb = EQ v1ca, v1c8
    0x1cc: v1cc(0x1d4) = CONST 
    0x1cf: JUMPI v1cc(0x1d4), v1cb

    Begin block 0x1d0
    prev=[0x1b9], succ=[]
    =================================
    0x1d0: v1d0(0x0) = CONST 
    0x1d3: REVERT v1d0(0x0), v1d0(0x0)

    Begin block 0x1d4
    prev=[0x1b9], succ=[0x1d0cd]
    =================================
    0x1d5: v1d5(0x5) = CONST 
    0x1d8: v1d8 = SLOAD v1d5(0x5)
    0x1d9: v1d9 = CALLVALUE 
    0x1da: v1da = ADD v1d9, v1d8
    0x1dc: SSTORE v1d5(0x5), v1da
    0x1f36: v1f36(0x1d0cd) = CONST 
    0x1f56: JUMP v1f36(0x1d0cd)

    Begin block 0x1d0cd
    prev=[0x1d4], succ=[0x1f8ea]
    =================================
    0x1f826: v1f826(0x1f8ea) = CONST 
    0x1f846: JUMP v1f826(0x1f8ea)

    Begin block 0x1f8ea
    prev=[0x1d0cd], succ=[]
    =================================
    0x1f8eb: RETURNPRIVATE vd9arg0

}

