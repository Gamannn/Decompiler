// ---- Gigahorse recovered facts ----
// Contract: b04_contract_114
// Public functions (14):
//   acceptOwnership()  [0x79ba5097]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   changeOwner(address)  [0xa6f9dae1]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   name()  [0x6fdde03]
//   rate()  [0x2c4e722e]
//   sell(uint256)  [0xe4849b32]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (8 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, type: string   [from StorageOffset_Type]
//   slot 0x5, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x5_0_0]
//   slot 0x6, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x7, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
// Access-guarded functions (4):
//   changeOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   sell(uint256) guarded by 0x6
//   transfer(address,uint256) guarded by 0x6
//   transferFrom(address,address,uint256) guarded by 0x7
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x320c6]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x294c6: v294c6(0x320c6) = CONST 
    0x294e6: JUMPI v294c6(0x320c6), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0x7f]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x70a08231) = CONST 
    0x19: v19 = GT v14(0x70a08231), v12
    0x1a: v1a(0x7f) = CONST 
    0x1d: JUMPI v1a(0x7f), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x59]
    =================================
    0x1f: v1f(0xa6f9dae1) = CONST 
    0x24: v24 = GT v1f(0xa6f9dae1), v12
    0x25: v25(0x59) = CONST 
    0x28: JUMPI v25(0x59), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x384c6]
    =================================
    0x2a: v2a(0xa6f9dae1) = CONST 
    0x2f: v2f = EQ v2a(0xa6f9dae1), v12
    0x29ec6: v29ec6(0x384c6) = CONST 
    0x29ee6: JUMPI v29ec6(0x384c6), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x38ec6]
    =================================
    0x35: v35(0xa9059cbb) = CONST 
    0x3a: v3a = EQ v35(0xa9059cbb), v12
    0x2a8c6: v2a8c6(0x38ec6) = CONST 
    0x2a8e6: JUMPI v2a8c6(0x38ec6), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x398c6]
    =================================
    0x40: v40(0xdd62ed3e) = CONST 
    0x45: v45 = EQ v40(0xdd62ed3e), v12
    0x2b2c6: v2b2c6(0x398c6) = CONST 
    0x2b2e6: JUMPI v2b2c6(0x398c6), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x3a2c6]
    =================================
    0x4b: v4b(0xe4849b32) = CONST 
    0x50: v50 = EQ v4b(0xe4849b32), v12
    0x2bcc6: v2bcc6(0x3a2c6) = CONST 
    0x2bce6: JUMPI v2bcc6(0x3a2c6), v50

    Begin block 0x55
    prev=[0x4a], succ=[]
    =================================
    0x55: v55(0xc2) = CONST 
    0x58: JUMP v55(0xc2)

    Begin block 0x3a2c6
    prev=[0x4a], succ=[]
    =================================
    0x3a2e6: v3a2e6(0x37f) = CONST 
    0x3a306: CALLPRIVATE v3a2e6(0x37f)

    Begin block 0x398c6
    prev=[0x3f], succ=[]
    =================================
    0x398e6: v398e6(0x344) = CONST 
    0x39906: CALLPRIVATE v398e6(0x344)

    Begin block 0x38ec6
    prev=[0x34], succ=[]
    =================================
    0x38ee6: v38ee6(0x30b) = CONST 
    0x38f06: CALLPRIVATE v38ee6(0x30b)

    Begin block 0x384c6
    prev=[0x29], succ=[]
    =================================
    0x384e6: v384e6(0x2d8) = CONST 
    0x38506: CALLPRIVATE v384e6(0x2d8)

    Begin block 0x59
    prev=[0x1e], succ=[0x65, 0x366c6]
    =================================
    0x5b: v5b(0x70a08231) = CONST 
    0x60: v60 = EQ v5b(0x70a08231), v12
    0x2c6c6: v2c6c6(0x366c6) = CONST 
    0x2c6e6: JUMPI v2c6c6(0x366c6), v60

    Begin block 0x65
    prev=[0x59], succ=[0x70, 0x370c6]
    =================================
    0x66: v66(0x79ba5097) = CONST 
    0x6b: v6b = EQ v66(0x79ba5097), v12
    0x2d0c6: v2d0c6(0x370c6) = CONST 
    0x2d0e6: JUMPI v2d0c6(0x370c6), v6b

    Begin block 0x70
    prev=[0x65], succ=[0x7b, 0x37ac6]
    =================================
    0x71: v71(0x95d89b41) = CONST 
    0x76: v76 = EQ v71(0x95d89b41), v12
    0x2dac6: v2dac6(0x37ac6) = CONST 
    0x2dae6: JUMPI v2dac6(0x37ac6), v76

    Begin block 0x7b
    prev=[0x70], succ=[]
    =================================
    0x7b: v7b(0xc2) = CONST 
    0x7e: JUMP v7b(0xc2)

    Begin block 0x37ac6
    prev=[0x70], succ=[]
    =================================
    0x37ae6: v37ae6(0x2c3) = CONST 
    0x37b06: CALLPRIVATE v37ae6(0x2c3)

    Begin block 0x370c6
    prev=[0x65], succ=[]
    =================================
    0x370e6: v370e6(0x2ae) = CONST 
    0x37106: CALLPRIVATE v370e6(0x2ae)

    Begin block 0x366c6
    prev=[0x59], succ=[]
    =================================
    0x366e6: v366e6(0x27b) = CONST 
    0x36706: CALLPRIVATE v366e6(0x27b)

    Begin block 0x7f
    prev=[0xd], succ=[0x8b, 0x32ac6]
    =================================
    0x81: v81(0x6fdde03) = CONST 
    0x86: v86 = EQ v81(0x6fdde03), v12
    0x2e4c6: v2e4c6(0x32ac6) = CONST 
    0x2e4e6: JUMPI v2e4c6(0x32ac6), v86

    Begin block 0x8b
    prev=[0x7f], succ=[0x96, 0x334c6]
    =================================
    0x8c: v8c(0x95ea7b3) = CONST 
    0x91: v91 = EQ v8c(0x95ea7b3), v12
    0x2eec6: v2eec6(0x334c6) = CONST 
    0x2eee6: JUMPI v2eec6(0x334c6), v91

    Begin block 0x96
    prev=[0x8b], succ=[0xa1, 0x33ec6]
    =================================
    0x97: v97(0x18160ddd) = CONST 
    0x9c: v9c = EQ v97(0x18160ddd), v12
    0x2f8c6: v2f8c6(0x33ec6) = CONST 
    0x2f8e6: JUMPI v2f8c6(0x33ec6), v9c

    Begin block 0xa1
    prev=[0x96], succ=[0xac, 0x348c6]
    =================================
    0xa2: va2(0x23b872dd) = CONST 
    0xa7: va7 = EQ va2(0x23b872dd), v12
    0x302c6: v302c6(0x348c6) = CONST 
    0x302e6: JUMPI v302c6(0x348c6), va7

    Begin block 0xac
    prev=[0xa1], succ=[0xb7, 0x352c6]
    =================================
    0xad: vad(0x2c4e722e) = CONST 
    0xb2: vb2 = EQ vad(0x2c4e722e), v12
    0x30cc6: v30cc6(0x352c6) = CONST 
    0x30ce6: JUMPI v30cc6(0x352c6), vb2

    Begin block 0xb7
    prev=[0xac], succ=[0x320c6, 0x35cc6]
    =================================
    0xb8: vb8(0x313ce567) = CONST 
    0xbd: vbd = EQ vb8(0x313ce567), v12
    0x316c6: v316c6(0x35cc6) = CONST 
    0x316e6: JUMPI v316c6(0x35cc6), vbd

    Begin block 0x320c6
    prev=[0x0, 0xb7], succ=[]
    =================================
    0x320e6: v320e6(0xc2) = CONST 
    0x32106: CALLPRIVATE v320e6(0xc2)

    Begin block 0x35cc6
    prev=[0xb7], succ=[]
    =================================
    0x35ce6: v35ce6(0x250) = CONST 
    0x35d06: CALLPRIVATE v35ce6(0x250)

    Begin block 0x352c6
    prev=[0xac], succ=[]
    =================================
    0x352e6: v352e6(0x23b) = CONST 
    0x35306: CALLPRIVATE v352e6(0x23b)

    Begin block 0x348c6
    prev=[0xa1], succ=[]
    =================================
    0x348e6: v348e6(0x1f8) = CONST 
    0x34906: CALLPRIVATE v348e6(0x1f8)

    Begin block 0x33ec6
    prev=[0x96], succ=[]
    =================================
    0x33ee6: v33ee6(0x1d1) = CONST 
    0x33f06: CALLPRIVATE v33ee6(0x1d1)

    Begin block 0x334c6
    prev=[0x8b], succ=[]
    =================================
    0x334e6: v334e6(0x184) = CONST 
    0x33506: CALLPRIVATE v334e6(0x184)

    Begin block 0x32ac6
    prev=[0x7f], succ=[]
    =================================
    0x32ae6: v32ae6(0xfa) = CONST 
    0x32b06: CALLPRIVATE v32ae6(0xfa)

}

function approve(address,uint256)() public {
    Begin block 0x184
    prev=[], succ=[0x18c, 0x190]
    =================================
    0x185: v185 = CALLVALUE 
    0x187: v187 = ISZERO v185
    0x188: v188(0x190) = CONST 
    0x18b: JUMPI v188(0x190), v187

    Begin block 0x18c
    prev=[0x184], succ=[]
    =================================
    0x18c: v18c(0x0) = CONST 
    0x18f: REVERT v18c(0x0), v18c(0x0)

    Begin block 0x190
    prev=[0x184], succ=[0x1a3, 0x1a7]
    =================================
    0x192: v192(0x12d24) = CONST 
    0x195: v195(0x4) = CONST 
    0x198: v198 = CALLDATASIZE 
    0x199: v199 = SUB v198, v195(0x4)
    0x19a: v19a(0x40) = CONST 
    0x19d: v19d = LT v199, v19a(0x40)
    0x19e: v19e = ISZERO v19d
    0x19f: v19f(0x1a7) = CONST 
    0x1a2: JUMPI v19f(0x1a7), v19e

    Begin block 0x1a3
    prev=[0x190], succ=[]
    =================================
    0x1a3: v1a3(0x0) = CONST 
    0x1a6: REVERT v1a3(0x0), v1a3(0x0)

    Begin block 0x1a7
    prev=[0x190], succ=[0x437]
    =================================
    0x1a9: v1a9(0x1) = CONST 
    0x1ab: v1ab(0x1) = CONST 
    0x1ad: v1ad(0xa0) = CONST 
    0x1af: v1af(0x10000000000000000000000000000000000000000) = SHL v1ad(0xa0), v1ab(0x1)
    0x1b0: v1b0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1af(0x10000000000000000000000000000000000000000), v1a9(0x1)
    0x1b2: v1b2 = CALLDATALOAD v195(0x4)
    0x1b3: v1b3 = AND v1b2, v1b0(0xffffffffffffffffffffffffffffffffffffffff)
    0x1b5: v1b5(0x20) = CONST 
    0x1b7: v1b7 = ADD v1b5(0x20), v195(0x4)
    0x1b8: v1b8 = CALLDATALOAD v1b7
    0x1b9: v1b9(0x437) = CONST 
    0x1bc: JUMP v1b9(0x437)

    Begin block 0x437
    prev=[0x1a7], succ=[0x12d24]
    =================================
    0x438: v438 = CALLER 
    0x439: v439(0x0) = CONST 
    0x43d: MSTORE v439(0x0), v438
    0x43e: v43e(0x7) = CONST 
    0x440: v440(0x20) = CONST 
    0x444: MSTORE v440(0x20), v43e(0x7)
    0x445: v445(0x40) = CONST 
    0x449: v449 = SHA3 v439(0x0), v445(0x40)
    0x44a: v44a(0x1) = CONST 
    0x44c: v44c(0x1) = CONST 
    0x44e: v44e(0xa0) = CONST 
    0x450: v450(0x10000000000000000000000000000000000000000) = SHL v44e(0xa0), v44c(0x1)
    0x451: v451(0xffffffffffffffffffffffffffffffffffffffff) = SUB v450(0x10000000000000000000000000000000000000000), v44a(0x1)
    0x453: v453 = AND v1b3, v451(0xffffffffffffffffffffffffffffffffffffffff)
    0x456: MSTORE v439(0x0), v453
    0x459: MSTORE v440(0x20), v449
    0x45c: v45c = SHA3 v439(0x0), v445(0x40)
    0x45f: SSTORE v45c, v1b8
    0x461: v461 = MLOAD v445(0x40)
    0x464: MSTORE v461, v1b8
    0x466: v466 = MLOAD v445(0x40)
    0x46d: v46d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x491: v491 = SUB v461, v466
    0x492: v492 = ADD v491, v440(0x20)
    0x494: LOG3 v466, v492, v46d(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v438, v453
    0x496: v496(0x1) = CONST 
    0x49c: JUMP v192(0x12d24)

    Begin block 0x12d24
    prev=[0x437], succ=[]
    =================================
    0x12d25: v12d25(0x40) = CONST 
    0x12d28: v12d28 = MLOAD v12d25(0x40)
    0x12d2a: v12d2a = ISZERO v496(0x1)
    0x12d2b: v12d2b = ISZERO v12d2a
    0x12d2d: MSTORE v12d28, v12d2b
    0x12d2e: v12d2e = MLOAD v12d25(0x40)
    0x12d32: v12d32 = SUB v12d28, v12d2e
    0x12d33: v12d33(0x20) = CONST 
    0x12d35: v12d35 = ADD v12d33(0x20), v12d32
    0x12d37: RETURN v12d2e, v12d35

}

function totalSupply()() public {
    Begin block 0x1d1
    prev=[], succ=[0x1d9, 0x1dd]
    =================================
    0x1d2: v1d2 = CALLVALUE 
    0x1d4: v1d4 = ISZERO v1d2
    0x1d5: v1d5(0x1dd) = CONST 
    0x1d8: JUMPI v1d5(0x1dd), v1d4

    Begin block 0x1d9
    prev=[0x1d1], succ=[]
    =================================
    0x1d9: v1d9(0x0) = CONST 
    0x1dc: REVERT v1d9(0x0), v1d9(0x0)

    Begin block 0x1dd
    prev=[0x1d1], succ=[0x49d]
    =================================
    0x1df: v1df(0x12d57) = CONST 
    0x1e2: v1e2(0x49d) = CONST 
    0x1e5: JUMP v1e2(0x49d)

    Begin block 0x49d
    prev=[0x1dd], succ=[0x12d57]
    =================================
    0x49e: v49e(0x2) = CONST 
    0x4a0: v4a0 = SLOAD v49e(0x2)
    0x4a2: JUMP v1df(0x12d57)

    Begin block 0x12d57
    prev=[0x49d], succ=[]
    =================================
    0x12d58: v12d58(0x40) = CONST 
    0x12d5b: v12d5b = MLOAD v12d58(0x40)
    0x12d5e: MSTORE v12d5b, v4a0
    0x12d5f: v12d5f = MLOAD v12d58(0x40)
    0x12d63: v12d63 = SUB v12d5b, v12d5f
    0x12d64: v12d64(0x20) = CONST 
    0x12d66: v12d66 = ADD v12d64(0x20), v12d63
    0x12d68: RETURN v12d5f, v12d66

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x1f8
    prev=[], succ=[0x200, 0x204]
    =================================
    0x1f9: v1f9 = CALLVALUE 
    0x1fb: v1fb = ISZERO v1f9
    0x1fc: v1fc(0x204) = CONST 
    0x1ff: JUMPI v1fc(0x204), v1fb

    Begin block 0x200
    prev=[0x1f8], succ=[]
    =================================
    0x200: v200(0x0) = CONST 
    0x203: REVERT v200(0x0), v200(0x0)

    Begin block 0x204
    prev=[0x1f8], succ=[0x217, 0x21b]
    =================================
    0x206: v206(0x12d88) = CONST 
    0x209: v209(0x4) = CONST 
    0x20c: v20c = CALLDATASIZE 
    0x20d: v20d = SUB v20c, v209(0x4)
    0x20e: v20e(0x60) = CONST 
    0x211: v211 = LT v20d, v20e(0x60)
    0x212: v212 = ISZERO v211
    0x213: v213(0x21b) = CONST 
    0x216: JUMPI v213(0x21b), v212

    Begin block 0x217
    prev=[0x204], succ=[]
    =================================
    0x217: v217(0x0) = CONST 
    0x21a: REVERT v217(0x0), v217(0x0)

    Begin block 0x21b
    prev=[0x204], succ=[0x4a3]
    =================================
    0x21d: v21d(0x1) = CONST 
    0x21f: v21f(0x1) = CONST 
    0x221: v221(0xa0) = CONST 
    0x223: v223(0x10000000000000000000000000000000000000000) = SHL v221(0xa0), v21f(0x1)
    0x224: v224(0xffffffffffffffffffffffffffffffffffffffff) = SUB v223(0x10000000000000000000000000000000000000000), v21d(0x1)
    0x226: v226 = CALLDATALOAD v209(0x4)
    0x228: v228 = AND v224(0xffffffffffffffffffffffffffffffffffffffff), v226
    0x22a: v22a(0x20) = CONST 
    0x22d: v22d = ADD v209(0x4), v22a(0x20)
    0x22e: v22e = CALLDATALOAD v22d
    0x231: v231 = AND v224(0xffffffffffffffffffffffffffffffffffffffff), v22e
    0x233: v233(0x40) = CONST 
    0x235: v235 = ADD v233(0x40), v209(0x4)
    0x236: v236 = CALLDATALOAD v235
    0x237: v237(0x4a3) = CONST 
    0x23a: JUMP v237(0x4a3)

    Begin block 0x4a3
    prev=[0x21b], succ=[0x4c6, 0x4ee]
    =================================
    0x4a4: v4a4(0x1) = CONST 
    0x4a6: v4a6(0x1) = CONST 
    0x4a8: v4a8(0xa0) = CONST 
    0x4aa: v4aa(0x10000000000000000000000000000000000000000) = SHL v4a8(0xa0), v4a6(0x1)
    0x4ab: v4ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4aa(0x10000000000000000000000000000000000000000), v4a4(0x1)
    0x4ad: v4ad = AND v228, v4ab(0xffffffffffffffffffffffffffffffffffffffff)
    0x4ae: v4ae(0x0) = CONST 
    0x4b2: MSTORE v4ae(0x0), v4ad
    0x4b3: v4b3(0x6) = CONST 
    0x4b5: v4b5(0x20) = CONST 
    0x4b7: MSTORE v4b5(0x20), v4b3(0x6)
    0x4b8: v4b8(0x40) = CONST 
    0x4bb: v4bb = SHA3 v4ae(0x0), v4b8(0x40)
    0x4bc: v4bc = SLOAD v4bb
    0x4be: v4be = GT v236, v4bc
    0x4c0: v4c0 = ISZERO v4be
    0x4c2: v4c2(0x4ee) = CONST 
    0x4c5: JUMPI v4c2(0x4ee), v4be

    Begin block 0x4c6
    prev=[0x4a3], succ=[0x4ee]
    =================================
    0x4c7: v4c7(0x1) = CONST 
    0x4c9: v4c9(0x1) = CONST 
    0x4cb: v4cb(0xa0) = CONST 
    0x4cd: v4cd(0x10000000000000000000000000000000000000000) = SHL v4cb(0xa0), v4c9(0x1)
    0x4ce: v4ce(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4cd(0x10000000000000000000000000000000000000000), v4c7(0x1)
    0x4d0: v4d0 = AND v228, v4ce(0xffffffffffffffffffffffffffffffffffffffff)
    0x4d1: v4d1(0x0) = CONST 
    0x4d5: MSTORE v4d1(0x0), v4d0
    0x4d6: v4d6(0x7) = CONST 
    0x4d8: v4d8(0x20) = CONST 
    0x4dc: MSTORE v4d8(0x20), v4d6(0x7)
    0x4dd: v4dd(0x40) = CONST 
    0x4e1: v4e1 = SHA3 v4d1(0x0), v4dd(0x40)
    0x4e2: v4e2 = CALLER 
    0x4e4: MSTORE v4d1(0x0), v4e2
    0x4e7: MSTORE v4d8(0x20), v4e1
    0x4e9: v4e9 = SHA3 v4d1(0x0), v4dd(0x40)
    0x4ea: v4ea = SLOAD v4e9
    0x4ec: v4ec = GT v236, v4ea
    0x4ed: v4ed = ISZERO v4ec
    0x4326: v4326(0x4ee) = CONST 
    0x4346: JUMP v4326(0x4ee)

    Begin block 0x4ee
    prev=[0x4a3, 0x4c6], succ=[0x4f5, 0x4fa]
    =================================
    0x4ee_0x0: v4ee_0 = PHI v4c0, v4ed
    0x4f0: v4f0 = ISZERO v4ee_0
    0x4f1: v4f1(0x4fa) = CONST 
    0x4f4: JUMPI v4f1(0x4fa), v4f0

    Begin block 0x4f5
    prev=[0x4ee], succ=[0x4fa]
    =================================
    0x4f6: v4f6(0x0) = CONST 
    0x4f9: v4f9 = GT v236, v4f6(0x0)
    0x4d26: v4d26(0x4fa) = CONST 
    0x4d46: JUMP v4d26(0x4fa)

    Begin block 0x4fa
    prev=[0x4ee, 0x4f5], succ=[0x501, 0x51f]
    =================================
    0x4fa_0x0: v4fa_0 = PHI v4c0, v4ed, v4f9
    0x4fc: v4fc = ISZERO v4fa_0
    0x4fd: v4fd(0x51f) = CONST 
    0x500: JUMPI v4fd(0x51f), v4fc

    Begin block 0x501
    prev=[0x4fa], succ=[0x51f]
    =================================
    0x502: v502(0x1) = CONST 
    0x504: v504(0x1) = CONST 
    0x506: v506(0xa0) = CONST 
    0x508: v508(0x10000000000000000000000000000000000000000) = SHL v506(0xa0), v504(0x1)
    0x509: v509(0xffffffffffffffffffffffffffffffffffffffff) = SUB v508(0x10000000000000000000000000000000000000000), v502(0x1)
    0x50b: v50b = AND v231, v509(0xffffffffffffffffffffffffffffffffffffffff)
    0x50c: v50c(0x0) = CONST 
    0x510: MSTORE v50c(0x0), v50b
    0x511: v511(0x6) = CONST 
    0x513: v513(0x20) = CONST 
    0x515: MSTORE v513(0x20), v511(0x6)
    0x516: v516(0x40) = CONST 
    0x519: v519 = SHA3 v50c(0x0), v516(0x40)
    0x51a: v51a = SLOAD v519
    0x51d: v51d = ADD v51a, v236
    0x51e: v51e = GT v51d, v51a
    0x5726: v5726(0x51f) = CONST 
    0x5746: JUMP v5726(0x51f)

    Begin block 0x51f
    prev=[0x4fa, 0x501], succ=[0x524, 0x528]
    =================================
    0x51f_0x0: v51f_0 = PHI v4c0, v4ed, v4f9, v51e
    0x520: v520(0x528) = CONST 
    0x523: JUMPI v520(0x528), v51f_0

    Begin block 0x524
    prev=[0x51f], succ=[]
    =================================
    0x524: v524(0x0) = CONST 
    0x527: REVERT v524(0x0), v524(0x0)

    Begin block 0x528
    prev=[0x51f], succ=[0x12d88]
    =================================
    0x529: v529(0x1) = CONST 
    0x52b: v52b(0x1) = CONST 
    0x52d: v52d(0xa0) = CONST 
    0x52f: v52f(0x10000000000000000000000000000000000000000) = SHL v52d(0xa0), v52b(0x1)
    0x530: v530(0xffffffffffffffffffffffffffffffffffffffff) = SUB v52f(0x10000000000000000000000000000000000000000), v529(0x1)
    0x533: v533 = AND v228, v530(0xffffffffffffffffffffffffffffffffffffffff)
    0x534: v534(0x0) = CONST 
    0x538: MSTORE v534(0x0), v533
    0x539: v539(0x6) = CONST 
    0x53b: v53b(0x20) = CONST 
    0x53f: MSTORE v53b(0x20), v539(0x6)
    0x540: v540(0x40) = CONST 
    0x544: v544 = SHA3 v534(0x0), v540(0x40)
    0x546: v546 = SLOAD v544
    0x549: v549 = SUB v546, v236
    0x54b: SSTORE v544, v549
    0x54c: v54c(0x7) = CONST 
    0x54f: MSTORE v53b(0x20), v54c(0x7)
    0x552: v552 = SHA3 v534(0x0), v540(0x40)
    0x553: v553 = CALLER 
    0x555: MSTORE v534(0x0), v553
    0x557: MSTORE v53b(0x20), v552
    0x55a: v55a = SHA3 v534(0x0), v540(0x40)
    0x55c: v55c = SLOAD v55a
    0x55f: v55f = SUB v55c, v236
    0x561: SSTORE v55a, v55f
    0x564: v564 = AND v231, v530(0xffffffffffffffffffffffffffffffffffffffff)
    0x567: MSTORE v534(0x0), v564
    0x56a: MSTORE v53b(0x20), v539(0x6)
    0x56e: v56e = SHA3 v534(0x0), v540(0x40)
    0x570: v570 = SLOAD v56e
    0x572: v572 = ADD v236, v570
    0x574: SSTORE v56e, v572
    0x576: v576 = MLOAD v540(0x40)
    0x579: MSTORE v576, v236
    0x57b: v57b = MLOAD v540(0x40)
    0x57e: v57e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x5a3: v5a3 = SUB v576, v57b
    0x5a4: v5a4 = ADD v5a3, v53b(0x20)
    0x5a6: LOG3 v57b, v5a4, v57e(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v533, v564
    0x5a8: v5a8(0x1) = CONST 
    0x5af: JUMP v206(0x12d88)

    Begin block 0x12d88
    prev=[0x528], succ=[]
    =================================
    0x12d89: v12d89(0x40) = CONST 
    0x12d8c: v12d8c = MLOAD v12d89(0x40)
    0x12d8e: v12d8e = ISZERO v5a8(0x1)
    0x12d8f: v12d8f = ISZERO v12d8e
    0x12d91: MSTORE v12d8c, v12d8f
    0x12d92: v12d92 = MLOAD v12d89(0x40)
    0x12d96: v12d96 = SUB v12d8c, v12d92
    0x12d97: v12d97(0x20) = CONST 
    0x12d99: v12d99 = ADD v12d97(0x20), v12d96
    0x12d9b: RETURN v12d92, v12d99

}

function rate()() public {
    Begin block 0x23b
    prev=[], succ=[0x243, 0x247]
    =================================
    0x23c: v23c = CALLVALUE 
    0x23e: v23e = ISZERO v23c
    0x23f: v23f(0x247) = CONST 
    0x242: JUMPI v23f(0x247), v23e

    Begin block 0x243
    prev=[0x23b], succ=[]
    =================================
    0x243: v243(0x0) = CONST 
    0x246: REVERT v243(0x0), v243(0x0)

    Begin block 0x247
    prev=[0x23b], succ=[0x5b0]
    =================================
    0x249: v249(0x12dbb) = CONST 
    0x24c: v24c(0x5b0) = CONST 
    0x24f: JUMP v24c(0x5b0)

    Begin block 0x5b0
    prev=[0x247], succ=[0x12dbb]
    =================================
    0x5b1: v5b1 = NUMBER 
    0x5b3: JUMP v249(0x12dbb)

    Begin block 0x12dbb
    prev=[0x5b0], succ=[]
    =================================
    0x12dbc: v12dbc(0x40) = CONST 
    0x12dbf: v12dbf = MLOAD v12dbc(0x40)
    0x12dc2: MSTORE v12dbf, v5b1
    0x12dc3: v12dc3 = MLOAD v12dbc(0x40)
    0x12dc7: v12dc7 = SUB v12dbf, v12dc3
    0x12dc8: v12dc8(0x20) = CONST 
    0x12dca: v12dca = ADD v12dc8(0x20), v12dc7
    0x12dcc: RETURN v12dc3, v12dca

}

function decimals()() public {
    Begin block 0x250
    prev=[], succ=[0x258, 0x25c]
    =================================
    0x251: v251 = CALLVALUE 
    0x253: v253 = ISZERO v251
    0x254: v254(0x25c) = CONST 
    0x257: JUMPI v254(0x25c), v253

    Begin block 0x258
    prev=[0x250], succ=[]
    =================================
    0x258: v258(0x0) = CONST 
    0x25b: REVERT v258(0x0), v258(0x0)

    Begin block 0x25c
    prev=[0x250], succ=[0x5b4]
    =================================
    0x25e: v25e(0x265) = CONST 
    0x261: v261(0x5b4) = CONST 
    0x264: JUMP v261(0x5b4)

    Begin block 0x5b4
    prev=[0x25c], succ=[0x265]
    =================================
    0x5b5: v5b5(0x5) = CONST 
    0x5b7: v5b7 = SLOAD v5b5(0x5)
    0x5b8: v5b8(0xff) = CONST 
    0x5ba: v5ba = AND v5b8(0xff), v5b7
    0x5bc: JUMP v25e(0x265)

    Begin block 0x265
    prev=[0x5b4], succ=[]
    =================================
    0x266: v266(0x40) = CONST 
    0x269: v269 = MLOAD v266(0x40)
    0x26a: v26a(0xff) = CONST 
    0x26e: v26e = AND v5ba, v26a(0xff)
    0x270: MSTORE v269, v26e
    0x271: v271 = MLOAD v266(0x40)
    0x275: v275 = SUB v269, v271
    0x276: v276(0x20) = CONST 
    0x278: v278 = ADD v276(0x20), v275
    0x27a: RETURN v271, v278

}

function balanceOf(address)() public {
    Begin block 0x27b
    prev=[], succ=[0x283, 0x287]
    =================================
    0x27c: v27c = CALLVALUE 
    0x27e: v27e = ISZERO v27c
    0x27f: v27f(0x287) = CONST 
    0x282: JUMPI v27f(0x287), v27e

    Begin block 0x283
    prev=[0x27b], succ=[]
    =================================
    0x283: v283(0x0) = CONST 
    0x286: REVERT v283(0x0), v283(0x0)

    Begin block 0x287
    prev=[0x27b], succ=[0x29a, 0x29e]
    =================================
    0x289: v289(0x12dec) = CONST 
    0x28c: v28c(0x4) = CONST 
    0x28f: v28f = CALLDATASIZE 
    0x290: v290 = SUB v28f, v28c(0x4)
    0x291: v291(0x20) = CONST 
    0x294: v294 = LT v290, v291(0x20)
    0x295: v295 = ISZERO v294
    0x296: v296(0x29e) = CONST 
    0x299: JUMPI v296(0x29e), v295

    Begin block 0x29a
    prev=[0x287], succ=[]
    =================================
    0x29a: v29a(0x0) = CONST 
    0x29d: REVERT v29a(0x0), v29a(0x0)

    Begin block 0x29e
    prev=[0x287], succ=[0x5bd]
    =================================
    0x2a0: v2a0 = CALLDATALOAD v28c(0x4)
    0x2a1: v2a1(0x1) = CONST 
    0x2a3: v2a3(0x1) = CONST 
    0x2a5: v2a5(0xa0) = CONST 
    0x2a7: v2a7(0x10000000000000000000000000000000000000000) = SHL v2a5(0xa0), v2a3(0x1)
    0x2a8: v2a8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a7(0x10000000000000000000000000000000000000000), v2a1(0x1)
    0x2a9: v2a9 = AND v2a8(0xffffffffffffffffffffffffffffffffffffffff), v2a0
    0x2aa: v2aa(0x5bd) = CONST 
    0x2ad: JUMP v2aa(0x5bd)

    Begin block 0x5bd
    prev=[0x29e], succ=[0x12dec]
    =================================
    0x5be: v5be(0x1) = CONST 
    0x5c0: v5c0(0x1) = CONST 
    0x5c2: v5c2(0xa0) = CONST 
    0x5c4: v5c4(0x10000000000000000000000000000000000000000) = SHL v5c2(0xa0), v5c0(0x1)
    0x5c5: v5c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5c4(0x10000000000000000000000000000000000000000), v5be(0x1)
    0x5c6: v5c6 = AND v5c5(0xffffffffffffffffffffffffffffffffffffffff), v2a9
    0x5c7: v5c7(0x0) = CONST 
    0x5cb: MSTORE v5c7(0x0), v5c6
    0x5cc: v5cc(0x6) = CONST 
    0x5ce: v5ce(0x20) = CONST 
    0x5d0: MSTORE v5ce(0x20), v5cc(0x6)
    0x5d1: v5d1(0x40) = CONST 
    0x5d4: v5d4 = SHA3 v5c7(0x0), v5d1(0x40)
    0x5d5: v5d5 = SLOAD v5d4
    0x5d7: JUMP v289(0x12dec)

    Begin block 0x12dec
    prev=[0x5bd], succ=[]
    =================================
    0x12ded: v12ded(0x40) = CONST 
    0x12df0: v12df0 = MLOAD v12ded(0x40)
    0x12df3: MSTORE v12df0, v5d5
    0x12df4: v12df4 = MLOAD v12ded(0x40)
    0x12df8: v12df8 = SUB v12df0, v12df4
    0x12df9: v12df9(0x20) = CONST 
    0x12dfb: v12dfb = ADD v12df9(0x20), v12df8
    0x12dfd: RETURN v12df4, v12dfb

}

function acceptOwnership()() public {
    Begin block 0x2ae
    prev=[], succ=[0x2b6, 0x2ba]
    =================================
    0x2af: v2af = CALLVALUE 
    0x2b1: v2b1 = ISZERO v2af
    0x2b2: v2b2(0x2ba) = CONST 
    0x2b5: JUMPI v2b2(0x2ba), v2b1

    Begin block 0x2b6
    prev=[0x2ae], succ=[]
    =================================
    0x2b6: v2b6(0x0) = CONST 
    0x2b9: REVERT v2b6(0x0), v2b6(0x0)

    Begin block 0x2ba
    prev=[0x2ae], succ=[0x12e1d]
    =================================
    0x2bc: v2bc(0x12e1d) = CONST 
    0x2bf: v2bf(0x5d8) = CONST 
    0x2c2: CALLPRIVATE v2bf(0x5d8), v2bc(0x12e1d)

    Begin block 0x12e1d
    prev=[0x2ba], succ=[]
    =================================
    0x12e1e: STOP 

}

function symbol()() public {
    Begin block 0x2c3
    prev=[], succ=[0x2cb, 0x2cf]
    =================================
    0x2c4: v2c4 = CALLVALUE 
    0x2c6: v2c6 = ISZERO v2c4
    0x2c7: v2c7(0x2cf) = CONST 
    0x2ca: JUMPI v2c7(0x2cf), v2c6

    Begin block 0x2cb
    prev=[0x2c3], succ=[]
    =================================
    0x2cb: v2cb(0x0) = CONST 
    0x2ce: REVERT v2cb(0x0), v2cb(0x0)

    Begin block 0x2cf
    prev=[0x2c3], succ=[0x12e3e]
    =================================
    0x2d1: v2d1(0x12e3e) = CONST 
    0x2d4: v2d4(0x610) = CONST 
    0x2d7: v2d7_0, v2d7_1 = CALLPRIVATE v2d4(0x610), v2d1(0x12e3e)

    Begin block 0x12e3e
    prev=[0x2cf], succ=[0x1310x2c3]
    =================================
    0x12e3f: v12e3f(0x40) = CONST 
    0x12e42: v12e42 = MLOAD v12e3f(0x40)
    0x12e43: v12e43(0x20) = CONST 
    0x12e47: MSTORE v12e42, v12e43(0x20)
    0x12e49: v12e49 = MLOAD v2d7_0
    0x12e4c: v12e4c = ADD v12e42, v12e43(0x20)
    0x12e4d: MSTORE v12e4c, v12e49
    0x12e4f: v12e4f = MLOAD v2d7_0
    0x12e56: v12e56 = ADD v12e42, v12e3f(0x40)
    0x12e59: v12e59 = ADD v2d7_0, v12e43(0x20)
    0x12e5e: v12e5e(0x0) = CONST 
    0x14855: v14855(0x131) = CONST 
    0x14875: JUMP v14855(0x131)

    Begin block 0x1310x2c3
    prev=[0x12e3e, 0x13a0x2c3], succ=[0x13a0x2c3, 0x1490x2c3]
    =================================
    0x1310x2c3_0x0: v1312c3_0 = PHI v12e5e(0x0), v2c3144
    0x1340x2c3: v2c3134 = LT v1312c3_0, v12e4f
    0x1350x2c3: v2c3135 = ISZERO v2c3134
    0x1360x2c3: v2c3136(0x149) = CONST 
    0x1390x2c3: JUMPI v2c3136(0x149), v2c3135

    Begin block 0x13a0x2c3
    prev=[0x1310x2c3], succ=[0x1310x2c3]
    =================================
    0x13a0x2c3_0x0: v13a2c3_0 = PHI v12e5e(0x0), v2c3144
    0x13c0x2c3: v2c313c = ADD v13a2c3_0, v12e59
    0x13d0x2c3: v2c313d = MLOAD v2c313c
    0x1400x2c3: v2c3140 = ADD v13a2c3_0, v12e56
    0x1410x2c3: MSTORE v2c3140, v2c313d
    0x1420x2c3: v2c3142(0x20) = CONST 
    0x1440x2c3: v2c3144 = ADD v2c3142(0x20), v13a2c3_0
    0x1450x2c3: v2c3145(0x131) = CONST 
    0x1480x2c3: JUMP v2c3145(0x131)

    Begin block 0x1490x2c3
    prev=[0x1310x2c3], succ=[0x1760x2c3, 0x15d0x2c3]
    =================================
    0x1520x2c3: v2c3152 = ADD v12e4f, v12e56
    0x1540x2c3: v2c3154(0x1f) = CONST 
    0x1560x2c3: v2c3156 = AND v2c3154(0x1f), v12e4f
    0x1580x2c3: v2c3158 = ISZERO v2c3156
    0x1590x2c3: v2c3159(0x176) = CONST 
    0x15c0x2c3: JUMPI v2c3159(0x176), v2c3158

    Begin block 0x1760x2c3
    prev=[0x15d0x2c3, 0x1490x2c3], succ=[]
    =================================
    0x1760x2c3_0x1: v1762c3_1 = PHI v2c3173, v2c3152
    0x17c0x2c3: v2c317c(0x40) = CONST 
    0x17e0x2c3: v2c317e = MLOAD v2c317c(0x40)
    0x1810x2c3: v2c3181 = SUB v1762c3_1, v2c317e
    0x1830x2c3: RETURN v2c317e, v2c3181

    Begin block 0x15d0x2c3
    prev=[0x1490x2c3], succ=[0x1760x2c3]
    =================================
    0x15f0x2c3: v2c315f = SUB v2c3152, v2c3156
    0x1610x2c3: v2c3161 = MLOAD v2c315f
    0x1620x2c3: v2c3162(0x1) = CONST 
    0x1650x2c3: v2c3165(0x20) = CONST 
    0x1670x2c3: v2c3167 = SUB v2c3165(0x20), v2c3156
    0x1680x2c3: v2c3168(0x100) = CONST 
    0x16b0x2c3: v2c316b = EXP v2c3168(0x100), v2c3167
    0x16c0x2c3: v2c316c = SUB v2c316b, v2c3162(0x1)
    0x16d0x2c3: v2c316d = NOT v2c316c
    0x16e0x2c3: v2c316e = AND v2c316d, v2c3161
    0x1700x2c3: MSTORE v2c315f, v2c316e
    0x1710x2c3: v2c3171(0x20) = CONST 
    0x1730x2c3: v2c3173 = ADD v2c3171(0x20), v2c315f
    0x25260x2c3: v2c32526(0x176) = CONST 
    0x25460x2c3: JUMP v2c32526(0x176)

}

function changeOwner(address)() public {
    Begin block 0x2d8
    prev=[], succ=[0x2e0, 0x2e4]
    =================================
    0x2d9: v2d9 = CALLVALUE 
    0x2db: v2db = ISZERO v2d9
    0x2dc: v2dc(0x2e4) = CONST 
    0x2df: JUMPI v2dc(0x2e4), v2db

    Begin block 0x2e0
    prev=[0x2d8], succ=[]
    =================================
    0x2e0: v2e0(0x0) = CONST 
    0x2e3: REVERT v2e0(0x0), v2e0(0x0)

    Begin block 0x2e4
    prev=[0x2d8], succ=[0x2f7, 0x2fb]
    =================================
    0x2e6: v2e6(0x14895) = CONST 
    0x2e9: v2e9(0x4) = CONST 
    0x2ec: v2ec = CALLDATASIZE 
    0x2ed: v2ed = SUB v2ec, v2e9(0x4)
    0x2ee: v2ee(0x20) = CONST 
    0x2f1: v2f1 = LT v2ed, v2ee(0x20)
    0x2f2: v2f2 = ISZERO v2f1
    0x2f3: v2f3(0x2fb) = CONST 
    0x2f6: JUMPI v2f3(0x2fb), v2f2

    Begin block 0x2f7
    prev=[0x2e4], succ=[]
    =================================
    0x2f7: v2f7(0x0) = CONST 
    0x2fa: REVERT v2f7(0x0), v2f7(0x0)

    Begin block 0x2fb
    prev=[0x2e4], succ=[0x66b]
    =================================
    0x2fd: v2fd = CALLDATALOAD v2e9(0x4)
    0x2fe: v2fe(0x1) = CONST 
    0x300: v300(0x1) = CONST 
    0x302: v302(0xa0) = CONST 
    0x304: v304(0x10000000000000000000000000000000000000000) = SHL v302(0xa0), v300(0x1)
    0x305: v305(0xffffffffffffffffffffffffffffffffffffffff) = SUB v304(0x10000000000000000000000000000000000000000), v2fe(0x1)
    0x306: v306 = AND v305(0xffffffffffffffffffffffffffffffffffffffff), v2fd
    0x307: v307(0x66b) = CONST 
    0x30a: JUMP v307(0x66b)

    Begin block 0x66b
    prev=[0x2fb], succ=[0x67e, 0x682]
    =================================
    0x66c: v66c(0x0) = CONST 
    0x66e: v66e = SLOAD v66c(0x0)
    0x66f: v66f(0x1) = CONST 
    0x671: v671(0x1) = CONST 
    0x673: v673(0xa0) = CONST 
    0x675: v675(0x10000000000000000000000000000000000000000) = SHL v673(0xa0), v671(0x1)
    0x676: v676(0xffffffffffffffffffffffffffffffffffffffff) = SUB v675(0x10000000000000000000000000000000000000000), v66f(0x1)
    0x677: v677 = AND v676(0xffffffffffffffffffffffffffffffffffffffff), v66e
    0x678: v678 = CALLER 
    0x679: v679 = EQ v678, v677
    0x67a: v67a(0x682) = CONST 
    0x67d: JUMPI v67a(0x682), v679

    Begin block 0x67e
    prev=[0x66b], succ=[]
    =================================
    0x67e: v67e(0x0) = CONST 
    0x681: REVERT v67e(0x0), v67e(0x0)

    Begin block 0x682
    prev=[0x66b], succ=[0x14895]
    =================================
    0x683: v683(0x1) = CONST 
    0x686: v686 = SLOAD v683(0x1)
    0x687: v687(0x1) = CONST 
    0x689: v689(0x1) = CONST 
    0x68b: v68b(0xa0) = CONST 
    0x68d: v68d(0x10000000000000000000000000000000000000000) = SHL v68b(0xa0), v689(0x1)
    0x68e: v68e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v68d(0x10000000000000000000000000000000000000000), v687(0x1)
    0x68f: v68f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v68e(0xffffffffffffffffffffffffffffffffffffffff)
    0x690: v690 = AND v68f(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v686
    0x691: v691(0x1) = CONST 
    0x693: v693(0x1) = CONST 
    0x695: v695(0xa0) = CONST 
    0x697: v697(0x10000000000000000000000000000000000000000) = SHL v695(0xa0), v693(0x1)
    0x698: v698(0xffffffffffffffffffffffffffffffffffffffff) = SUB v697(0x10000000000000000000000000000000000000000), v691(0x1)
    0x69c: v69c = AND v698(0xffffffffffffffffffffffffffffffffffffffff), v306
    0x6a0: v6a0 = OR v69c, v690
    0x6a2: SSTORE v683(0x1), v6a0
    0x6a3: JUMP v2e6(0x14895)

    Begin block 0x14895
    prev=[0x682], succ=[]
    =================================
    0x14896: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x30b
    prev=[], succ=[0x313, 0x317]
    =================================
    0x30c: v30c = CALLVALUE 
    0x30e: v30e = ISZERO v30c
    0x30f: v30f(0x317) = CONST 
    0x312: JUMPI v30f(0x317), v30e

    Begin block 0x313
    prev=[0x30b], succ=[]
    =================================
    0x313: v313(0x0) = CONST 
    0x316: REVERT v313(0x0), v313(0x0)

    Begin block 0x317
    prev=[0x30b], succ=[0x32a, 0x32e]
    =================================
    0x319: v319(0x148b6) = CONST 
    0x31c: v31c(0x4) = CONST 
    0x31f: v31f = CALLDATASIZE 
    0x320: v320 = SUB v31f, v31c(0x4)
    0x321: v321(0x40) = CONST 
    0x324: v324 = LT v320, v321(0x40)
    0x325: v325 = ISZERO v324
    0x326: v326(0x32e) = CONST 
    0x329: JUMPI v326(0x32e), v325

    Begin block 0x32a
    prev=[0x317], succ=[]
    =================================
    0x32a: v32a(0x0) = CONST 
    0x32d: REVERT v32a(0x0), v32a(0x0)

    Begin block 0x32e
    prev=[0x317], succ=[0x6a4]
    =================================
    0x330: v330(0x1) = CONST 
    0x332: v332(0x1) = CONST 
    0x334: v334(0xa0) = CONST 
    0x336: v336(0x10000000000000000000000000000000000000000) = SHL v334(0xa0), v332(0x1)
    0x337: v337(0xffffffffffffffffffffffffffffffffffffffff) = SUB v336(0x10000000000000000000000000000000000000000), v330(0x1)
    0x339: v339 = CALLDATALOAD v31c(0x4)
    0x33a: v33a = AND v339, v337(0xffffffffffffffffffffffffffffffffffffffff)
    0x33c: v33c(0x20) = CONST 
    0x33e: v33e = ADD v33c(0x20), v31c(0x4)
    0x33f: v33f = CALLDATALOAD v33e
    0x340: v340(0x6a4) = CONST 
    0x343: JUMP v340(0x6a4)

    Begin block 0x6a4
    prev=[0x32e], succ=[0x6be, 0x6c3]
    =================================
    0x6a5: v6a5 = CALLER 
    0x6a6: v6a6(0x0) = CONST 
    0x6aa: MSTORE v6a6(0x0), v6a5
    0x6ab: v6ab(0x6) = CONST 
    0x6ad: v6ad(0x20) = CONST 
    0x6af: MSTORE v6ad(0x20), v6ab(0x6)
    0x6b0: v6b0(0x40) = CONST 
    0x6b3: v6b3 = SHA3 v6a6(0x0), v6b0(0x40)
    0x6b4: v6b4 = SLOAD v6b3
    0x6b6: v6b6 = GT v33f, v6b4
    0x6b8: v6b8 = ISZERO v6b6
    0x6ba: v6ba(0x6c3) = CONST 
    0x6bd: JUMPI v6ba(0x6c3), v6b6

    Begin block 0x6be
    prev=[0x6a4], succ=[0x6c3]
    =================================
    0x6bf: v6bf(0x0) = CONST 
    0x6c2: v6c2 = GT v33f, v6bf(0x0)
    0x6b26: v6b26(0x6c3) = CONST 
    0x6b46: JUMP v6b26(0x6c3)

    Begin block 0x6c3
    prev=[0x6a4, 0x6be], succ=[0x6ca, 0x6e8]
    =================================
    0x6c3_0x0: v6c3_0 = PHI v6b8, v6c2
    0x6c5: v6c5 = ISZERO v6c3_0
    0x6c6: v6c6(0x6e8) = CONST 
    0x6c9: JUMPI v6c6(0x6e8), v6c5

    Begin block 0x6ca
    prev=[0x6c3], succ=[0x6e8]
    =================================
    0x6cb: v6cb(0x1) = CONST 
    0x6cd: v6cd(0x1) = CONST 
    0x6cf: v6cf(0xa0) = CONST 
    0x6d1: v6d1(0x10000000000000000000000000000000000000000) = SHL v6cf(0xa0), v6cd(0x1)
    0x6d2: v6d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d1(0x10000000000000000000000000000000000000000), v6cb(0x1)
    0x6d4: v6d4 = AND v33a, v6d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x6d5: v6d5(0x0) = CONST 
    0x6d9: MSTORE v6d5(0x0), v6d4
    0x6da: v6da(0x6) = CONST 
    0x6dc: v6dc(0x20) = CONST 
    0x6de: MSTORE v6dc(0x20), v6da(0x6)
    0x6df: v6df(0x40) = CONST 
    0x6e2: v6e2 = SHA3 v6d5(0x0), v6df(0x40)
    0x6e3: v6e3 = SLOAD v6e2
    0x6e6: v6e6 = ADD v6e3, v33f
    0x6e7: v6e7 = GT v6e6, v6e3
    0x7526: v7526(0x6e8) = CONST 
    0x7546: JUMP v7526(0x6e8)

    Begin block 0x6e8
    prev=[0x6c3, 0x6ca], succ=[0x6ed, 0x6f1]
    =================================
    0x6e8_0x0: v6e8_0 = PHI v6b8, v6c2, v6e7
    0x6e9: v6e9(0x6f1) = CONST 
    0x6ec: JUMPI v6e9(0x6f1), v6e8_0

    Begin block 0x6ed
    prev=[0x6e8], succ=[]
    =================================
    0x6ed: v6ed(0x0) = CONST 
    0x6f0: REVERT v6ed(0x0), v6ed(0x0)

    Begin block 0x6f1
    prev=[0x6e8], succ=[0x148b6]
    =================================
    0x6f2: v6f2 = CALLER 
    0x6f3: v6f3(0x0) = CONST 
    0x6f7: MSTORE v6f3(0x0), v6f2
    0x6f8: v6f8(0x6) = CONST 
    0x6fa: v6fa(0x20) = CONST 
    0x6fe: MSTORE v6fa(0x20), v6f8(0x6)
    0x6ff: v6ff(0x40) = CONST 
    0x703: v703 = SHA3 v6f3(0x0), v6ff(0x40)
    0x705: v705 = SLOAD v703
    0x708: v708 = SUB v705, v33f
    0x70a: SSTORE v703, v708
    0x70b: v70b(0x1) = CONST 
    0x70d: v70d(0x1) = CONST 
    0x70f: v70f(0xa0) = CONST 
    0x711: v711(0x10000000000000000000000000000000000000000) = SHL v70f(0xa0), v70d(0x1)
    0x712: v712(0xffffffffffffffffffffffffffffffffffffffff) = SUB v711(0x10000000000000000000000000000000000000000), v70b(0x1)
    0x714: v714 = AND v33a, v712(0xffffffffffffffffffffffffffffffffffffffff)
    0x717: MSTORE v6f3(0x0), v714
    0x71b: v71b = SHA3 v6f3(0x0), v6ff(0x40)
    0x71d: v71d = SLOAD v71b
    0x71f: v71f = ADD v33f, v71d
    0x721: SSTORE v71b, v71f
    0x723: v723 = MLOAD v6ff(0x40)
    0x726: MSTORE v723, v33f
    0x728: v728 = MLOAD v6ff(0x40)
    0x72c: v72c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x751: v751 = SUB v723, v728
    0x754: v754 = ADD v6fa(0x20), v751
    0x756: LOG3 v728, v754, v72c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v6f2, v714
    0x758: v758(0x1) = CONST 
    0x75e: JUMP v319(0x148b6)

    Begin block 0x148b6
    prev=[0x6f1], succ=[]
    =================================
    0x148b7: v148b7(0x40) = CONST 
    0x148ba: v148ba = MLOAD v148b7(0x40)
    0x148bc: v148bc = ISZERO v758(0x1)
    0x148bd: v148bd = ISZERO v148bc
    0x148bf: MSTORE v148ba, v148bd
    0x148c0: v148c0 = MLOAD v148b7(0x40)
    0x148c4: v148c4 = SUB v148ba, v148c0
    0x148c5: v148c5(0x20) = CONST 
    0x148c7: v148c7 = ADD v148c5(0x20), v148c4
    0x148c9: RETURN v148c0, v148c7

}

function allowance(address,address)() public {
    Begin block 0x344
    prev=[], succ=[0x34c, 0x350]
    =================================
    0x345: v345 = CALLVALUE 
    0x347: v347 = ISZERO v345
    0x348: v348(0x350) = CONST 
    0x34b: JUMPI v348(0x350), v347

    Begin block 0x34c
    prev=[0x344], succ=[]
    =================================
    0x34c: v34c(0x0) = CONST 
    0x34f: REVERT v34c(0x0), v34c(0x0)

    Begin block 0x350
    prev=[0x344], succ=[0x363, 0x367]
    =================================
    0x352: v352(0x148e9) = CONST 
    0x355: v355(0x4) = CONST 
    0x358: v358 = CALLDATASIZE 
    0x359: v359 = SUB v358, v355(0x4)
    0x35a: v35a(0x40) = CONST 
    0x35d: v35d = LT v359, v35a(0x40)
    0x35e: v35e = ISZERO v35d
    0x35f: v35f(0x367) = CONST 
    0x362: JUMPI v35f(0x367), v35e

    Begin block 0x363
    prev=[0x350], succ=[]
    =================================
    0x363: v363(0x0) = CONST 
    0x366: REVERT v363(0x0), v363(0x0)

    Begin block 0x367
    prev=[0x350], succ=[0x75f]
    =================================
    0x369: v369(0x1) = CONST 
    0x36b: v36b(0x1) = CONST 
    0x36d: v36d(0xa0) = CONST 
    0x36f: v36f(0x10000000000000000000000000000000000000000) = SHL v36d(0xa0), v36b(0x1)
    0x370: v370(0xffffffffffffffffffffffffffffffffffffffff) = SUB v36f(0x10000000000000000000000000000000000000000), v369(0x1)
    0x372: v372 = CALLDATALOAD v355(0x4)
    0x374: v374 = AND v370(0xffffffffffffffffffffffffffffffffffffffff), v372
    0x376: v376(0x20) = CONST 
    0x378: v378 = ADD v376(0x20), v355(0x4)
    0x379: v379 = CALLDATALOAD v378
    0x37a: v37a = AND v379, v370(0xffffffffffffffffffffffffffffffffffffffff)
    0x37b: v37b(0x75f) = CONST 
    0x37e: JUMP v37b(0x75f)

    Begin block 0x75f
    prev=[0x367], succ=[0x148e9]
    =================================
    0x760: v760(0x1) = CONST 
    0x762: v762(0x1) = CONST 
    0x764: v764(0xa0) = CONST 
    0x766: v766(0x10000000000000000000000000000000000000000) = SHL v764(0xa0), v762(0x1)
    0x767: v767(0xffffffffffffffffffffffffffffffffffffffff) = SUB v766(0x10000000000000000000000000000000000000000), v760(0x1)
    0x76a: v76a = AND v767(0xffffffffffffffffffffffffffffffffffffffff), v374
    0x76b: v76b(0x0) = CONST 
    0x76f: MSTORE v76b(0x0), v76a
    0x770: v770(0x7) = CONST 
    0x772: v772(0x20) = CONST 
    0x776: MSTORE v772(0x20), v770(0x7)
    0x777: v777(0x40) = CONST 
    0x77b: v77b = SHA3 v76b(0x0), v777(0x40)
    0x77f: v77f = AND v767(0xffffffffffffffffffffffffffffffffffffffff), v37a
    0x781: MSTORE v76b(0x0), v77f
    0x785: MSTORE v772(0x20), v77b
    0x786: v786 = SHA3 v76b(0x0), v777(0x40)
    0x787: v787 = SLOAD v786
    0x789: JUMP v352(0x148e9)

    Begin block 0x148e9
    prev=[0x75f], succ=[]
    =================================
    0x148ea: v148ea(0x40) = CONST 
    0x148ed: v148ed = MLOAD v148ea(0x40)
    0x148f0: MSTORE v148ed, v787
    0x148f1: v148f1 = MLOAD v148ea(0x40)
    0x148f5: v148f5 = SUB v148ed, v148f1
    0x148f6: v148f6(0x20) = CONST 
    0x148f8: v148f8 = ADD v148f6(0x20), v148f5
    0x148fa: RETURN v148f1, v148f8

}

function sell(uint256)() public {
    Begin block 0x37f
    prev=[], succ=[0x387, 0x38b]
    =================================
    0x380: v380 = CALLVALUE 
    0x382: v382 = ISZERO v380
    0x383: v383(0x38b) = CONST 
    0x386: JUMPI v383(0x38b), v382

    Begin block 0x387
    prev=[0x37f], succ=[]
    =================================
    0x387: v387(0x0) = CONST 
    0x38a: REVERT v387(0x0), v387(0x0)

    Begin block 0x38b
    prev=[0x37f], succ=[0x39e, 0x3a2]
    =================================
    0x38d: v38d(0x1491a) = CONST 
    0x390: v390(0x4) = CONST 
    0x393: v393 = CALLDATASIZE 
    0x394: v394 = SUB v393, v390(0x4)
    0x395: v395(0x20) = CONST 
    0x398: v398 = LT v394, v395(0x20)
    0x399: v399 = ISZERO v398
    0x39a: v39a(0x3a2) = CONST 
    0x39d: JUMPI v39a(0x3a2), v399

    Begin block 0x39e
    prev=[0x38b], succ=[]
    =================================
    0x39e: v39e(0x0) = CONST 
    0x3a1: REVERT v39e(0x0), v39e(0x0)

    Begin block 0x3a2
    prev=[0x38b], succ=[0x78a]
    =================================
    0x3a4: v3a4 = CALLDATALOAD v390(0x4)
    0x3a5: v3a5(0x78a) = CONST 
    0x3a8: JUMP v3a5(0x78a)

    Begin block 0x78a
    prev=[0x3a2], succ=[0x796, 0x7aa]
    =================================
    0x78b: v78b(0x0) = CONST 
    0x78f: v78f = GT v3a4, v78b(0x0)
    0x791: v791 = ISZERO v78f
    0x792: v792(0x7aa) = CONST 
    0x795: JUMPI v792(0x7aa), v791

    Begin block 0x796
    prev=[0x78a], succ=[0x7aa]
    =================================
    0x797: v797 = CALLER 
    0x798: v798(0x0) = CONST 
    0x79c: MSTORE v798(0x0), v797
    0x79d: v79d(0x6) = CONST 
    0x79f: v79f(0x20) = CONST 
    0x7a1: MSTORE v79f(0x20), v79d(0x6)
    0x7a2: v7a2(0x40) = CONST 
    0x7a5: v7a5 = SHA3 v798(0x0), v7a2(0x40)
    0x7a6: v7a6 = SLOAD v7a5
    0x7a8: v7a8 = GT v3a4, v7a6
    0x7a9: v7a9 = ISZERO v7a8
    0x7f26: v7f26(0x7aa) = CONST 
    0x7f46: JUMP v7f26(0x7aa)

    Begin block 0x7aa
    prev=[0x78a, 0x796], succ=[0x7b1, 0x7b9]
    =================================
    0x7aa_0x0: v7aa_0 = PHI v78f, v7a9
    0x7ac: v7ac = ISZERO v7aa_0
    0x7ad: v7ad(0x7b9) = CONST 
    0x7b0: JUMPI v7ad(0x7b9), v7ac

    Begin block 0x7b1
    prev=[0x7aa], succ=[0x7b9]
    =================================
    0x7b2: v7b2 = ADDRESS 
    0x7b3: v7b3 = BALANCE v7b2
    0x7b4: v7b4 = NUMBER 
    0x7b6: v7b6 = MUL v3a4, v7b4
    0x7b7: v7b7 = GT v7b6, v7b3
    0x7b8: v7b8 = ISZERO v7b7
    0x8926: v8926(0x7b9) = CONST 
    0x8946: JUMP v8926(0x7b9)

    Begin block 0x7b9
    prev=[0x7aa, 0x7b1], succ=[0x7be, 0x7c2]
    =================================
    0x7b9_0x0: v7b9_0 = PHI v78f, v7a9, v7b8
    0x7ba: v7ba(0x7c2) = CONST 
    0x7bd: JUMPI v7ba(0x7c2), v7b9_0

    Begin block 0x7be
    prev=[0x7b9], succ=[]
    =================================
    0x7be: v7be(0x0) = CONST 
    0x7c1: REVERT v7be(0x0), v7be(0x0)

    Begin block 0x7c2
    prev=[0x7b9], succ=[0x812, 0x81b]
    =================================
    0x7c3: v7c3 = CALLER 
    0x7c4: v7c4(0x0) = CONST 
    0x7c8: MSTORE v7c4(0x0), v7c3
    0x7c9: v7c9(0x6) = CONST 
    0x7cb: v7cb(0x20) = CONST 
    0x7cd: MSTORE v7cb(0x20), v7c9(0x6)
    0x7ce: v7ce(0x40) = CONST 
    0x7d1: v7d1 = SHA3 v7c4(0x0), v7ce(0x40)
    0x7d3: v7d3 = SLOAD v7d1
    0x7d6: v7d6 = SUB v7d3, v3a4
    0x7d8: SSTORE v7d1, v7d6
    0x7d9: v7d9(0x2) = CONST 
    0x7dc: v7dc = SLOAD v7d9(0x2)
    0x7df: v7df = SUB v7dc, v3a4
    0x7e1: SSTORE v7d9(0x2), v7df
    0x7e2: v7e2 = NUMBER 
    0x7e4: v7e4 = MUL v3a4, v7e2
    0x7e6: v7e6(0x64) = CONST 
    0x7e9: v7e9(0x40) = CONST 
    0x7eb: v7eb = MLOAD v7e9(0x40)
    0x7ee: v7ee = DIV v7e4, v7e6(0x64)
    0x7f1: v7f1 = CALLER 
    0x7f5: v7f5 = SUB v7e4, v7ee
    0x7f7: v7f7 = ISZERO v7f5
    0x7f8: v7f8(0x8fc) = CONST 
    0x7fb: v7fb = MUL v7f8(0x8fc), v7f7
    0x7fd: v7fd(0x0) = CONST 
    0x805: v805 = CALL v7fb, v7f1, v7f5, v7eb, v7fd(0x0), v7eb, v7fd(0x0)
    0x80b: v80b = ISZERO v805
    0x80d: v80d = ISZERO v80b
    0x80e: v80e(0x81b) = CONST 
    0x811: JUMPI v80e(0x81b), v80d

    Begin block 0x812
    prev=[0x7c2], succ=[]
    =================================
    0x812: v812 = RETURNDATASIZE 
    0x813: v813(0x0) = CONST 
    0x816: RETURNDATACOPY v813(0x0), v813(0x0), v812
    0x817: v817 = RETURNDATASIZE 
    0x818: v818(0x0) = CONST 
    0x81a: REVERT v818(0x0), v817

    Begin block 0x81b
    prev=[0x7c2], succ=[0x84c, 0x855]
    =================================
    0x81d: v81d(0x0) = CONST 
    0x820: v820 = SLOAD v81d(0x0)
    0x821: v821(0x40) = CONST 
    0x823: v823 = MLOAD v821(0x40)
    0x824: v824(0x1) = CONST 
    0x826: v826(0x1) = CONST 
    0x828: v828(0xa0) = CONST 
    0x82a: v82a(0x10000000000000000000000000000000000000000) = SHL v828(0xa0), v826(0x1)
    0x82b: v82b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v82a(0x10000000000000000000000000000000000000000), v824(0x1)
    0x82e: v82e = AND v820, v82b(0xffffffffffffffffffffffffffffffffffffffff)
    0x831: v831 = ISZERO v7ee
    0x832: v832(0x8fc) = CONST 
    0x835: v835 = MUL v832(0x8fc), v831
    0x83f: v83f = CALL v835, v82e, v7ee, v823, v81d(0x0), v823, v81d(0x0)
    0x845: v845 = ISZERO v83f
    0x847: v847 = ISZERO v845
    0x848: v848(0x855) = CONST 
    0x84b: JUMPI v848(0x855), v847

    Begin block 0x84c
    prev=[0x81b], succ=[]
    =================================
    0x84c: v84c = RETURNDATASIZE 
    0x84d: v84d(0x0) = CONST 
    0x850: RETURNDATACOPY v84d(0x0), v84d(0x0), v84c
    0x851: v851 = RETURNDATASIZE 
    0x852: v852(0x0) = CONST 
    0x854: REVERT v852(0x0), v851

    Begin block 0x855
    prev=[0x81b], succ=[0x1491a]
    =================================
    0x857: v857(0x1) = CONST 
    0x85f: JUMP v38d(0x1491a)

    Begin block 0x1491a
    prev=[0x855], succ=[]
    =================================
    0x1491b: v1491b(0x40) = CONST 
    0x1491e: v1491e = MLOAD v1491b(0x40)
    0x14920: v14920 = ISZERO v857(0x1)
    0x14921: v14921 = ISZERO v14920
    0x14923: MSTORE v1491e, v14921
    0x14924: v14924 = MLOAD v1491b(0x40)
    0x14928: v14928 = SUB v1491e, v14924
    0x14929: v14929(0x20) = CONST 
    0x1492b: v1492b = ADD v14929(0x20), v14928
    0x1492d: RETURN v14924, v1492b

}

function 0x3a9(v3a9arg0) private {
    Begin block 0x3a9
    prev=[], succ=[0x3e9, 0x1494d]
    =================================
    0x3aa: v3aa(0x4) = CONST 
    0x3ad: v3ad = SLOAD v3aa(0x4)
    0x3ae: v3ae(0x40) = CONST 
    0x3b1: v3b1 = MLOAD v3ae(0x40)
    0x3b2: v3b2(0x20) = CONST 
    0x3b4: v3b4(0x2) = CONST 
    0x3b6: v3b6(0x1) = CONST 
    0x3b9: v3b9 = AND v3ad, v3b6(0x1)
    0x3ba: v3ba = ISZERO v3b9
    0x3bb: v3bb(0x100) = CONST 
    0x3be: v3be = MUL v3bb(0x100), v3ba
    0x3bf: v3bf(0x0) = CONST 
    0x3c1: v3c1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v3bf(0x0)
    0x3c2: v3c2 = ADD v3c1(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v3be
    0x3c5: v3c5 = AND v3ad, v3c2
    0x3c9: v3c9 = DIV v3c5, v3b4(0x2)
    0x3ca: v3ca(0x1f) = CONST 
    0x3cd: v3cd = ADD v3c9, v3ca(0x1f)
    0x3d0: v3d0 = DIV v3cd, v3b2(0x20)
    0x3d2: v3d2 = MUL v3b2(0x20), v3d0
    0x3d4: v3d4 = ADD v3b1, v3d2
    0x3d6: v3d6 = ADD v3b2(0x20), v3d4
    0x3d9: MSTORE v3ae(0x40), v3d6
    0x3dc: MSTORE v3b1, v3c9
    0x3e0: v3e0 = ADD v3b1, v3b2(0x20)
    0x3e4: v3e4 = ISZERO v3c9
    0x3e5: v3e5(0x1494d) = CONST 
    0x3e8: JUMPI v3e5(0x1494d), v3e4

    Begin block 0x3e9
    prev=[0x3a9], succ=[0x3f1, 0x4040x3a9]
    =================================
    0x3ea: v3ea(0x1f) = CONST 
    0x3ec: v3ec = LT v3ea(0x1f), v3c9
    0x3ed: v3ed(0x404) = CONST 
    0x3f0: JUMPI v3ed(0x404), v3ec

    Begin block 0x3f1
    prev=[0x3e9], succ=[0x14974]
    =================================
    0x3f1: v3f1(0x100) = CONST 
    0x3f6: v3f6 = SLOAD v3aa(0x4)
    0x3f7: v3f7 = DIV v3f6, v3f1(0x100)
    0x3f8: v3f8 = MUL v3f7, v3f1(0x100)
    0x3fa: MSTORE v3e0, v3f8
    0x3fc: v3fc(0x20) = CONST 
    0x3fe: v3fe = ADD v3fc(0x20), v3e0
    0x400: v400(0x14974) = CONST 
    0x403: JUMP v400(0x14974)

    Begin block 0x14974
    prev=[0x3f1], succ=[]
    =================================
    0x1497b: RETURNPRIVATE v3a9arg0, v3b1, v3a9arg0

    Begin block 0x4040x3a9
    prev=[0x3e9], succ=[0x4120x3a9]
    =================================
    0x4060x3a9: v3a9406 = ADD v3e0, v3c9
    0x4090x3a9: v3a9409(0x0) = CONST 
    0x40b0x3a9: MSTORE v3a9409(0x0), v3aa(0x4)
    0x40c0x3a9: v3a940c(0x20) = CONST 
    0x40e0x3a9: v3a940e(0x0) = CONST 
    0x4100x3a9: v3a9410 = SHA3 v3a940e(0x0), v3a940c(0x20)
    0x2f260x3a9: v3a92f26(0x412) = CONST 
    0x2f460x3a9: JUMP v3a92f26(0x412)

    Begin block 0x4120x3a9
    prev=[0x4120x3a9, 0x4040x3a9], succ=[0x4260x3a9, 0x4120x3a9]
    =================================
    0x4120x3a9_0x0: v4123a9_0 = PHI v3e0, v3a941e
    0x4120x3a9_0x1: v4123a9_1 = PHI v3a9410, v3a941a
    0x4140x3a9: v3a9414 = SLOAD v4123a9_1
    0x4160x3a9: MSTORE v4123a9_0, v3a9414
    0x4180x3a9: v3a9418(0x1) = CONST 
    0x41a0x3a9: v3a941a = ADD v3a9418(0x1), v4123a9_1
    0x41c0x3a9: v3a941c(0x20) = CONST 
    0x41e0x3a9: v3a941e = ADD v3a941c(0x20), v4123a9_0
    0x4210x3a9: v3a9421 = GT v3a9406, v3a941e
    0x4220x3a9: v3a9422(0x412) = CONST 
    0x4250x3a9: JUMPI v3a9422(0x412), v3a9421

    Begin block 0x4260x3a9
    prev=[0x4120x3a9], succ=[0x14a0a0x3a9]
    =================================
    0x4280x3a9: v3a9428 = SUB v3a941e, v3a9406
    0x4290x3a9: v3a9429(0x1f) = CONST 
    0x42b0x3a9: v3a942b = AND v3a9429(0x1f), v3a9428
    0x42d0x3a9: v3a942d = ADD v3a9406, v3a942b
    0x39260x3a9: v3a93926(0x14a0a) = CONST 
    0x39460x3a9: JUMP v3a93926(0x14a0a)

    Begin block 0x14a0a0x3a9
    prev=[0x4260x3a9], succ=[]
    =================================
    0x14a110x3a9: RETURNPRIVATE v3a9arg0, v3b1, v3a9arg0

    Begin block 0x1494d
    prev=[0x3a9], succ=[]
    =================================
    0x14954: RETURNPRIVATE v3a9arg0, v3b1, v3a9arg0

}

function 0x5d8(v5d8arg0) private {
    Begin block 0x5d8
    prev=[], succ=[0x5ec, 0x1499b]
    =================================
    0x5d9: v5d9(0x1) = CONST 
    0x5db: v5db = SLOAD v5d9(0x1)
    0x5dc: v5dc(0x1) = CONST 
    0x5de: v5de(0x1) = CONST 
    0x5e0: v5e0(0xa0) = CONST 
    0x5e2: v5e2(0x10000000000000000000000000000000000000000) = SHL v5e0(0xa0), v5de(0x1)
    0x5e3: v5e3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5e2(0x10000000000000000000000000000000000000000), v5dc(0x1)
    0x5e4: v5e4 = AND v5e3(0xffffffffffffffffffffffffffffffffffffffff), v5db
    0x5e5: v5e5 = CALLER 
    0x5e6: v5e6 = EQ v5e5, v5e4
    0x5e7: v5e7 = ISZERO v5e6
    0x5e8: v5e8(0x1499b) = CONST 
    0x5eb: JUMPI v5e8(0x1499b), v5e7

    Begin block 0x5ec
    prev=[0x5d8], succ=[0x14a52]
    =================================
    0x5ec: v5ec(0x1) = CONST 
    0x5ee: v5ee = SLOAD v5ec(0x1)
    0x5ef: v5ef(0x0) = CONST 
    0x5f2: v5f2 = SLOAD v5ef(0x0)
    0x5f3: v5f3(0x1) = CONST 
    0x5f5: v5f5(0x1) = CONST 
    0x5f7: v5f7(0xa0) = CONST 
    0x5f9: v5f9(0x10000000000000000000000000000000000000000) = SHL v5f7(0xa0), v5f5(0x1)
    0x5fa: v5fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f9(0x10000000000000000000000000000000000000000), v5f3(0x1)
    0x5fb: v5fb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v5fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x5fc: v5fc = AND v5fb(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v5f2
    0x5fd: v5fd(0x1) = CONST 
    0x5ff: v5ff(0x1) = CONST 
    0x601: v601(0xa0) = CONST 
    0x603: v603(0x10000000000000000000000000000000000000000) = SHL v601(0xa0), v5ff(0x1)
    0x604: v604(0xffffffffffffffffffffffffffffffffffffffff) = SUB v603(0x10000000000000000000000000000000000000000), v5fd(0x1)
    0x607: v607 = AND v5ee, v604(0xffffffffffffffffffffffffffffffffffffffff)
    0x60b: v60b = OR v607, v5fc
    0x60d: SSTORE v5ef(0x0), v60b
    0x6126: v6126(0x14a52) = CONST 
    0x6146: JUMP v6126(0x14a52)

    Begin block 0x14a52
    prev=[0x5ec], succ=[]
    =================================
    0x14a53: RETURNPRIVATE v5d8arg0

    Begin block 0x1499b
    prev=[0x5d8], succ=[]
    =================================
    0x1499c: RETURNPRIVATE v5d8arg0

}

function 0x610(v610arg0) private {
    Begin block 0x610
    prev=[], succ=[0x650, 0x149bc]
    =================================
    0x611: v611(0x3) = CONST 
    0x614: v614 = SLOAD v611(0x3)
    0x615: v615(0x40) = CONST 
    0x618: v618 = MLOAD v615(0x40)
    0x619: v619(0x20) = CONST 
    0x61b: v61b(0x2) = CONST 
    0x61d: v61d(0x1) = CONST 
    0x620: v620 = AND v614, v61d(0x1)
    0x621: v621 = ISZERO v620
    0x622: v622(0x100) = CONST 
    0x625: v625 = MUL v622(0x100), v621
    0x626: v626(0x0) = CONST 
    0x628: v628(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v626(0x0)
    0x629: v629 = ADD v628(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v625
    0x62c: v62c = AND v614, v629
    0x630: v630 = DIV v62c, v61b(0x2)
    0x631: v631(0x1f) = CONST 
    0x634: v634 = ADD v630, v631(0x1f)
    0x637: v637 = DIV v634, v619(0x20)
    0x639: v639 = MUL v619(0x20), v637
    0x63b: v63b = ADD v618, v639
    0x63d: v63d = ADD v619(0x20), v63b
    0x640: MSTORE v615(0x40), v63d
    0x643: MSTORE v618, v630
    0x647: v647 = ADD v618, v619(0x20)
    0x64b: v64b = ISZERO v630
    0x64c: v64c(0x149bc) = CONST 
    0x64f: JUMPI v64c(0x149bc), v64b

    Begin block 0x650
    prev=[0x610], succ=[0x658, 0x4040x610]
    =================================
    0x651: v651(0x1f) = CONST 
    0x653: v653 = LT v651(0x1f), v630
    0x654: v654(0x404) = CONST 
    0x657: JUMPI v654(0x404), v653

    Begin block 0x658
    prev=[0x650], succ=[0x149e3]
    =================================
    0x658: v658(0x100) = CONST 
    0x65d: v65d = SLOAD v611(0x3)
    0x65e: v65e = DIV v65d, v658(0x100)
    0x65f: v65f = MUL v65e, v658(0x100)
    0x661: MSTORE v647, v65f
    0x663: v663(0x20) = CONST 
    0x665: v665 = ADD v663(0x20), v647
    0x667: v667(0x149e3) = CONST 
    0x66a: JUMP v667(0x149e3)

    Begin block 0x149e3
    prev=[0x658], succ=[]
    =================================
    0x149ea: RETURNPRIVATE v610arg0, v618, v610arg0

    Begin block 0x4040x610
    prev=[0x650], succ=[0x4120x610]
    =================================
    0x4060x610: v610406 = ADD v647, v630
    0x4090x610: v610409(0x0) = CONST 
    0x40b0x610: MSTORE v610409(0x0), v611(0x3)
    0x40c0x610: v61040c(0x20) = CONST 
    0x40e0x610: v61040e(0x0) = CONST 
    0x4100x610: v610410 = SHA3 v61040e(0x0), v61040c(0x20)
    0x2f260x610: v6102f26(0x412) = CONST 
    0x2f460x610: JUMP v6102f26(0x412)

    Begin block 0x4120x610
    prev=[0x4120x610, 0x4040x610], succ=[0x4260x610, 0x4120x610]
    =================================
    0x4120x610_0x0: v412610_0 = PHI v647, v61041e
    0x4120x610_0x1: v412610_1 = PHI v610410, v61041a
    0x4140x610: v610414 = SLOAD v412610_1
    0x4160x610: MSTORE v412610_0, v610414
    0x4180x610: v610418(0x1) = CONST 
    0x41a0x610: v61041a = ADD v610418(0x1), v412610_1
    0x41c0x610: v61041c(0x20) = CONST 
    0x41e0x610: v61041e = ADD v61041c(0x20), v412610_0
    0x4210x610: v610421 = GT v610406, v61041e
    0x4220x610: v610422(0x412) = CONST 
    0x4250x610: JUMPI v610422(0x412), v610421

    Begin block 0x4260x610
    prev=[0x4120x610], succ=[0x14a0a0x610]
    =================================
    0x4280x610: v610428 = SUB v61041e, v610406
    0x4290x610: v610429(0x1f) = CONST 
    0x42b0x610: v61042b = AND v610429(0x1f), v610428
    0x42d0x610: v61042d = ADD v610406, v61042b
    0x39260x610: v6103926(0x14a0a) = CONST 
    0x39460x610: JUMP v6103926(0x14a0a)

    Begin block 0x14a0a0x610
    prev=[0x4260x610], succ=[]
    =================================
    0x14a110x610: RETURNPRIVATE v610arg0, v618, v610arg0

    Begin block 0x149bc
    prev=[0x610], succ=[]
    =================================
    0x149c3: RETURNPRIVATE v610arg0, v618, v610arg0

}

function fallback()() public {
    Begin block 0xc2
    prev=[], succ=[0xc9, 0x112ac]
    =================================
    0xc3: vc3 = CALLVALUE 
    0xc4: vc4 = ISZERO vc3
    0xc5: vc5(0x112ac) = CONST 
    0xc8: JUMPI vc5(0x112ac), vc4

    Begin block 0xc9
    prev=[0xc2], succ=[0xd2, 0xd3]
    =================================
    0xc9: vc9(0x0) = CONST 
    0xcb: vcb = NUMBER 
    0xcc: vcc = CALLVALUE 
    0xce: vce(0xd3) = CONST 
    0xd1: JUMPI vce(0xd3), vcb

    Begin block 0xd2
    prev=[0xc9], succ=[]
    =================================
    0xd2: THROW 

    Begin block 0xd3
    prev=[0xc9], succ=[0x14a31]
    =================================
    0xd4: vd4(0x2) = CONST 
    0xd7: vd7 = SLOAD vd4(0x2)
    0xdb: vdb = DIV vcc, vcb
    0xde: vde = ADD vdb, vd7
    0xe0: SSTORE vd4(0x2), vde
    0xe1: ve1 = CALLER 
    0xe2: ve2(0x0) = CONST 
    0xe6: MSTORE ve2(0x0), ve1
    0xe7: ve7(0x6) = CONST 
    0xe9: ve9(0x20) = CONST 
    0xeb: MSTORE ve9(0x20), ve7(0x6)
    0xec: vec(0x40) = CONST 
    0xef: vef = SHA3 ve2(0x0), vec(0x40)
    0xf1: vf1 = SLOAD vef
    0xf4: vf4 = ADD vdb, vf1
    0xf6: SSTORE vef, vf4
    0x1126: v1126(0x14a31) = CONST 
    0x1146: JUMP v1126(0x14a31)

    Begin block 0x14a31
    prev=[0xd3], succ=[]
    =================================
    0x14a32: STOP 

    Begin block 0x112ac
    prev=[0xc2], succ=[]
    =================================
    0x112ad: STOP 

}

function name()() public {
    Begin block 0xfa
    prev=[], succ=[0x102, 0x106]
    =================================
    0xfb: vfb = CALLVALUE 
    0xfd: vfd = ISZERO vfb
    0xfe: vfe(0x106) = CONST 
    0x101: JUMPI vfe(0x106), vfd

    Begin block 0x102
    prev=[0xfa], succ=[]
    =================================
    0x102: v102(0x0) = CONST 
    0x105: REVERT v102(0x0), v102(0x0)

    Begin block 0x106
    prev=[0xfa], succ=[0x112cd]
    =================================
    0x108: v108(0x112cd) = CONST 
    0x10b: v10b(0x3a9) = CONST 
    0x10e: v10e_0, v10e_1 = CALLPRIVATE v10b(0x3a9), v108(0x112cd)

    Begin block 0x112cd
    prev=[0x106], succ=[0x1310xfa]
    =================================
    0x112ce: v112ce(0x40) = CONST 
    0x112d1: v112d1 = MLOAD v112ce(0x40)
    0x112d2: v112d2(0x20) = CONST 
    0x112d6: MSTORE v112d1, v112d2(0x20)
    0x112d8: v112d8 = MLOAD v10e_0
    0x112db: v112db = ADD v112d1, v112d2(0x20)
    0x112dc: MSTORE v112db, v112d8
    0x112de: v112de = MLOAD v10e_0
    0x112e5: v112e5 = ADD v112d1, v112ce(0x40)
    0x112e8: v112e8 = ADD v10e_0, v112d2(0x20)
    0x112ed: v112ed(0x0) = CONST 
    0x12ce4: v12ce4(0x131) = CONST 
    0x12d04: JUMP v12ce4(0x131)

    Begin block 0x1310xfa
    prev=[0x13a0xfa, 0x112cd], succ=[0x13a0xfa, 0x1490xfa]
    =================================
    0x1310xfa_0x0: v131fa_0 = PHI v112ed(0x0), vfa144
    0x1340xfa: vfa134 = LT v131fa_0, v112de
    0x1350xfa: vfa135 = ISZERO vfa134
    0x1360xfa: vfa136(0x149) = CONST 
    0x1390xfa: JUMPI vfa136(0x149), vfa135

    Begin block 0x13a0xfa
    prev=[0x1310xfa], succ=[0x1310xfa]
    =================================
    0x13a0xfa_0x0: v13afa_0 = PHI v112ed(0x0), vfa144
    0x13c0xfa: vfa13c = ADD v13afa_0, v112e8
    0x13d0xfa: vfa13d = MLOAD vfa13c
    0x1400xfa: vfa140 = ADD v13afa_0, v112e5
    0x1410xfa: MSTORE vfa140, vfa13d
    0x1420xfa: vfa142(0x20) = CONST 
    0x1440xfa: vfa144 = ADD vfa142(0x20), v13afa_0
    0x1450xfa: vfa145(0x131) = CONST 
    0x1480xfa: JUMP vfa145(0x131)

    Begin block 0x1490xfa
    prev=[0x1310xfa], succ=[0x15d0xfa, 0x1760xfa]
    =================================
    0x1520xfa: vfa152 = ADD v112de, v112e5
    0x1540xfa: vfa154(0x1f) = CONST 
    0x1560xfa: vfa156 = AND vfa154(0x1f), v112de
    0x1580xfa: vfa158 = ISZERO vfa156
    0x1590xfa: vfa159(0x176) = CONST 
    0x15c0xfa: JUMPI vfa159(0x176), vfa158

    Begin block 0x15d0xfa
    prev=[0x1490xfa], succ=[0x1760xfa]
    =================================
    0x15f0xfa: vfa15f = SUB vfa152, vfa156
    0x1610xfa: vfa161 = MLOAD vfa15f
    0x1620xfa: vfa162(0x1) = CONST 
    0x1650xfa: vfa165(0x20) = CONST 
    0x1670xfa: vfa167 = SUB vfa165(0x20), vfa156
    0x1680xfa: vfa168(0x100) = CONST 
    0x16b0xfa: vfa16b = EXP vfa168(0x100), vfa167
    0x16c0xfa: vfa16c = SUB vfa16b, vfa162(0x1)
    0x16d0xfa: vfa16d = NOT vfa16c
    0x16e0xfa: vfa16e = AND vfa16d, vfa161
    0x1700xfa: MSTORE vfa15f, vfa16e
    0x1710xfa: vfa171(0x20) = CONST 
    0x1730xfa: vfa173 = ADD vfa171(0x20), vfa15f
    0x25260xfa: vfa2526(0x176) = CONST 
    0x25460xfa: JUMP vfa2526(0x176)

    Begin block 0x1760xfa
    prev=[0x1490xfa, 0x15d0xfa], succ=[]
    =================================
    0x1760xfa_0x1: v176fa_1 = PHI vfa173, vfa152
    0x17c0xfa: vfa17c(0x40) = CONST 
    0x17e0xfa: vfa17e = MLOAD vfa17c(0x40)
    0x1810xfa: vfa181 = SUB v176fa_1, vfa17e
    0x1830xfa: RETURN vfa17e, vfa181

}

