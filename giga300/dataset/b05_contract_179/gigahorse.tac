// ---- Gigahorse recovered facts ----
// Contract: b05_contract_179
// Public functions (17):
//   activate_kill_switch(string)  [0xd4701c35]
//   add_to_buy_bounty()  [0x88a89dd0]
//   add_to_withdraw_bounty()  [0x36bee178]
//   balances(address)  [0x27e235e3]
//   bought_tokens()  [0x6360fc3f]
//   buy_bounty()  [0x15248362]
//   claim_bounty()  [0x2f58015]
//   contract_eth_value()  [0xc42bb1e4]
//   developer()  [0xca4b208b]
//   earliest_buy_time()  [0xf79dcf8d]
//   eth_cap()  [0xdbfeb17f]
//   kill_switch()  [0xa089feea]
//   sale()  [0x6ad1fe02]
//   set_addresses(address,address)  [0x471efe66]
//   token()  [0xfc0c546a]
//   withdraw(address)  [0x51cff8d9]
//   withdraw_bounty()  [0xa9726c1e]
// Storage (12 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x3_0_0]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x5_0_0]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, bytes 0-19, width 20 bytes (address-sized)   [stor0xa_0_19]
//   slot 0xb, bytes 0-19, width 20 bytes (address-sized)   [stor0xb_0_19]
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
    prev=[0x0], succ=[0x25, 0x5dfda]
    =================================
    0xb: vb(0xffffffff) = CONST 
    0x10: v10(0xe0) = CONST 
    0x12: v12(0x2) = CONST 
    0x14: v14(0x100000000000000000000000000000000000000000000000000000000) = EXP v12(0x2), v10(0xe0)
    0x15: v15(0x0) = CONST 
    0x17: v17 = CALLDATALOAD v15(0x0)
    0x18: v18 = DIV v17, v14(0x100000000000000000000000000000000000000000000000000000000)
    0x19: v19 = AND v18, vb(0xffffffff)
    0x1a: v1a(0x2f58015) = CONST 
    0x20: v20 = EQ v19, v1a(0x2f58015)
    0x535da: v535da(0x5dfda) = CONST 
    0x535fa: JUMPI v535da(0x5dfda), v20

    Begin block 0x25
    prev=[0xb], succ=[0x30, 0x5e9da]
    =================================
    0x26: v26(0x15248362) = CONST 
    0x2b: v2b = EQ v26(0x15248362), v19
    0x53fda: v53fda(0x5e9da) = CONST 
    0x53ffa: JUMPI v53fda(0x5e9da), v2b

    Begin block 0x30
    prev=[0x25], succ=[0x3b, 0x5f3da]
    =================================
    0x31: v31(0x27e235e3) = CONST 
    0x36: v36 = EQ v31(0x27e235e3), v19
    0x549da: v549da(0x5f3da) = CONST 
    0x549fa: JUMPI v549da(0x5f3da), v36

    Begin block 0x3b
    prev=[0x30], succ=[0x46, 0x5fdda]
    =================================
    0x3c: v3c(0x36bee178) = CONST 
    0x41: v41 = EQ v3c(0x36bee178), v19
    0x553da: v553da(0x5fdda) = CONST 
    0x553fa: JUMPI v553da(0x5fdda), v41

    Begin block 0x46
    prev=[0x3b], succ=[0x51, 0x607da]
    =================================
    0x47: v47(0x471efe66) = CONST 
    0x4c: v4c = EQ v47(0x471efe66), v19
    0x55dda: v55dda(0x607da) = CONST 
    0x55dfa: JUMPI v55dda(0x607da), v4c

    Begin block 0x51
    prev=[0x46], succ=[0x5c, 0x611da]
    =================================
    0x52: v52(0x51cff8d9) = CONST 
    0x57: v57 = EQ v52(0x51cff8d9), v19
    0x567da: v567da(0x611da) = CONST 
    0x567fa: JUMPI v567da(0x611da), v57

    Begin block 0x5c
    prev=[0x51], succ=[0x67, 0x61bda]
    =================================
    0x5d: v5d(0x6360fc3f) = CONST 
    0x62: v62 = EQ v5d(0x6360fc3f), v19
    0x571da: v571da(0x61bda) = CONST 
    0x571fa: JUMPI v571da(0x61bda), v62

    Begin block 0x67
    prev=[0x5c], succ=[0x72, 0x625da]
    =================================
    0x68: v68(0x6ad1fe02) = CONST 
    0x6d: v6d = EQ v68(0x6ad1fe02), v19
    0x57bda: v57bda(0x625da) = CONST 
    0x57bfa: JUMPI v57bda(0x625da), v6d

    Begin block 0x72
    prev=[0x67], succ=[0x7d, 0x62fda]
    =================================
    0x73: v73(0x88a89dd0) = CONST 
    0x78: v78 = EQ v73(0x88a89dd0), v19
    0x585da: v585da(0x62fda) = CONST 
    0x585fa: JUMPI v585da(0x62fda), v78

    Begin block 0x7d
    prev=[0x72], succ=[0x88, 0x639da]
    =================================
    0x7e: v7e(0xa089feea) = CONST 
    0x83: v83 = EQ v7e(0xa089feea), v19
    0x58fda: v58fda(0x639da) = CONST 
    0x58ffa: JUMPI v58fda(0x639da), v83

    Begin block 0x88
    prev=[0x7d], succ=[0x93, 0x643da]
    =================================
    0x89: v89(0xa9726c1e) = CONST 
    0x8e: v8e = EQ v89(0xa9726c1e), v19
    0x599da: v599da(0x643da) = CONST 
    0x599fa: JUMPI v599da(0x643da), v8e

    Begin block 0x93
    prev=[0x88], succ=[0x9e, 0x64dda]
    =================================
    0x94: v94(0xc42bb1e4) = CONST 
    0x99: v99 = EQ v94(0xc42bb1e4), v19
    0x5a3da: v5a3da(0x64dda) = CONST 
    0x5a3fa: JUMPI v5a3da(0x64dda), v99

    Begin block 0x9e
    prev=[0x93], succ=[0xa9, 0x657da]
    =================================
    0x9f: v9f(0xca4b208b) = CONST 
    0xa4: va4 = EQ v9f(0xca4b208b), v19
    0x5adda: v5adda(0x657da) = CONST 
    0x5adfa: JUMPI v5adda(0x657da), va4

    Begin block 0xa9
    prev=[0x9e], succ=[0xb4, 0x661da]
    =================================
    0xaa: vaa(0xd4701c35) = CONST 
    0xaf: vaf = EQ vaa(0xd4701c35), v19
    0x5b7da: v5b7da(0x661da) = CONST 
    0x5b7fa: JUMPI v5b7da(0x661da), vaf

    Begin block 0xb4
    prev=[0xa9], succ=[0xbf, 0x66bda]
    =================================
    0xb5: vb5(0xdbfeb17f) = CONST 
    0xba: vba = EQ vb5(0xdbfeb17f), v19
    0x5c1da: v5c1da(0x66bda) = CONST 
    0x5c1fa: JUMPI v5c1da(0x66bda), vba

    Begin block 0xbf
    prev=[0xb4], succ=[0xca, 0x675da]
    =================================
    0xc0: vc0(0xf79dcf8d) = CONST 
    0xc5: vc5 = EQ vc0(0xf79dcf8d), v19
    0x5cbda: v5cbda(0x675da) = CONST 
    0x5cbfa: JUMPI v5cbda(0x675da), vc5

    Begin block 0xca
    prev=[0xbf], succ=[0xd5, 0x67fda]
    =================================
    0xcb: vcb(0xfc0c546a) = CONST 
    0xd0: vd0 = EQ vcb(0xfc0c546a), v19
    0x5d5da: v5d5da(0x67fda) = CONST 
    0x5d5fa: JUMPI v5d5da(0x67fda), vd0

    Begin block 0xd5
    prev=[0x0, 0xca], succ=[0xd6]
    =================================
    0x1362: v1362(0xd6) = CONST 
    0x1382: JUMP v1362(0xd6)

    Begin block 0xd6
    prev=[0xd5], succ=[0xe2, 0xe6]
    =================================
    0xd7: vd7(0x5) = CONST 
    0xd9: vd9 = SLOAD vd7(0x5)
    0xda: vda(0xff) = CONST 
    0xdc: vdc = AND vda(0xff), vd9
    0xdd: vdd = ISZERO vdc
    0xde: vde(0xe6) = CONST 
    0xe1: JUMPI vde(0xe6), vdd

    Begin block 0xe2
    prev=[0xd6], succ=[]
    =================================
    0xe2: ve2(0x0) = CONST 
    0xe5: REVERT ve2(0x0), ve2(0x0)

    Begin block 0xe6
    prev=[0xd6], succ=[0xf2, 0xf6]
    =================================
    0xe7: ve7(0x3) = CONST 
    0xe9: ve9 = SLOAD ve7(0x3)
    0xea: vea(0xff) = CONST 
    0xec: vec = AND vea(0xff), ve9
    0xed: ved = ISZERO vec
    0xee: vee(0xf6) = CONST 
    0xf1: JUMPI vee(0xf6), ved

    Begin block 0xf2
    prev=[0xe6], succ=[]
    =================================
    0xf2: vf2(0x0) = CONST 
    0xf5: REVERT vf2(0x0), vf2(0x0)

    Begin block 0xf6
    prev=[0xe6], succ=[0x10a, 0x10e]
    =================================
    0xf7: vf7(0x8) = CONST 
    0xf9: vf9 = SLOAD vf7(0x8)
    0xfa: vfa(0x1) = CONST 
    0xfc: vfc(0xa0) = CONST 
    0xfe: vfe(0x2) = CONST 
    0x100: v100(0x10000000000000000000000000000000000000000) = EXP vfe(0x2), vfc(0xa0)
    0x101: v101(0xffffffffffffffffffffffffffffffffffffffff) = SUB v100(0x10000000000000000000000000000000000000000), vfa(0x1)
    0x102: v102 = ADDRESS 
    0x103: v103 = AND v102, v101(0xffffffffffffffffffffffffffffffffffffffff)
    0x104: v104 = BALANCE v103
    0x105: v105 = LT v104, vf9
    0x106: v106(0x10e) = CONST 
    0x109: JUMPI v106(0x10e), v105

    Begin block 0x10a
    prev=[0xf6], succ=[]
    =================================
    0x10a: v10a(0x0) = CONST 
    0x10d: REVERT v10a(0x0), v10a(0x0)

    Begin block 0x10e
    prev=[0xf6], succ=[0x2999a]
    =================================
    0x10f: v10f(0x1) = CONST 
    0x111: v111(0xa0) = CONST 
    0x113: v113(0x2) = CONST 
    0x115: v115(0x10000000000000000000000000000000000000000) = EXP v113(0x2), v111(0xa0)
    0x116: v116(0xffffffffffffffffffffffffffffffffffffffff) = SUB v115(0x10000000000000000000000000000000000000000), v10f(0x1)
    0x117: v117 = CALLER 
    0x118: v118 = AND v117, v116(0xffffffffffffffffffffffffffffffffffffffff)
    0x119: v119(0x0) = CONST 
    0x11d: MSTORE v119(0x0), v118
    0x11e: v11e(0x20) = CONST 
    0x122: MSTORE v11e(0x20), v119(0x0)
    0x123: v123(0x40) = CONST 
    0x126: v126 = SHA3 v119(0x0), v123(0x40)
    0x128: v128 = SLOAD v126
    0x129: v129 = CALLVALUE 
    0x12a: v12a = ADD v129, v128
    0x12c: SSTORE v126, v12a
    0x1d62: v1d62(0x2999a) = CONST 
    0x1d82: JUMP v1d62(0x2999a)

    Begin block 0x2999a
    prev=[0x10e], succ=[]
    =================================
    0x2999b: STOP 

    Begin block 0x67fda
    prev=[0xca], succ=[]
    =================================
    0x67ffa: v67ffa(0x389) = CONST 
    0x6801a: CALLPRIVATE v67ffa(0x389)

    Begin block 0x675da
    prev=[0xbf], succ=[]
    =================================
    0x675fa: v675fa(0x364) = CONST 
    0x6761a: CALLPRIVATE v675fa(0x364)

    Begin block 0x66bda
    prev=[0xb4], succ=[]
    =================================
    0x66bfa: v66bfa(0x33f) = CONST 
    0x66c1a: CALLPRIVATE v66bfa(0x33f)

    Begin block 0x661da
    prev=[0xa9], succ=[]
    =================================
    0x661fa: v661fa(0x2ec) = CONST 
    0x6621a: CALLPRIVATE v661fa(0x2ec)

    Begin block 0x657da
    prev=[0x9e], succ=[]
    =================================
    0x657fa: v657fa(0x2bd) = CONST 
    0x6581a: CALLPRIVATE v657fa(0x2bd)

    Begin block 0x64dda
    prev=[0x93], succ=[]
    =================================
    0x64dfa: v64dfa(0x298) = CONST 
    0x64e1a: CALLPRIVATE v64dfa(0x298)

    Begin block 0x643da
    prev=[0x88], succ=[]
    =================================
    0x643fa: v643fa(0x273) = CONST 
    0x6441a: CALLPRIVATE v643fa(0x273)

    Begin block 0x639da
    prev=[0x7d], succ=[]
    =================================
    0x639fa: v639fa(0x24c) = CONST 
    0x63a1a: CALLPRIVATE v639fa(0x24c)

    Begin block 0x62fda
    prev=[0x72], succ=[]
    =================================
    0x62ffa: v62ffa(0x242) = CONST 
    0x6301a: CALLPRIVATE v62ffa(0x242)

    Begin block 0x625da
    prev=[0x67], succ=[]
    =================================
    0x625fa: v625fa(0x213) = CONST 
    0x6261a: CALLPRIVATE v625fa(0x213)

    Begin block 0x61bda
    prev=[0x5c], succ=[]
    =================================
    0x61bfa: v61bfa(0x1ec) = CONST 
    0x61c1a: CALLPRIVATE v61bfa(0x1ec)

    Begin block 0x611da
    prev=[0x51], succ=[]
    =================================
    0x611fa: v611fa(0x1cb) = CONST 
    0x6121a: CALLPRIVATE v611fa(0x1cb)

    Begin block 0x607da
    prev=[0x46], succ=[]
    =================================
    0x607fa: v607fa(0x1a4) = CONST 
    0x6081a: CALLPRIVATE v607fa(0x1a4)

    Begin block 0x5fdda
    prev=[0x3b], succ=[]
    =================================
    0x5fdfa: v5fdfa(0x19a) = CONST 
    0x5fe1a: CALLPRIVATE v5fdfa(0x19a)

    Begin block 0x5f3da
    prev=[0x30], succ=[]
    =================================
    0x5f3fa: v5f3fa(0x169) = CONST 
    0x5f41a: CALLPRIVATE v5f3fa(0x169)

    Begin block 0x5e9da
    prev=[0x25], succ=[]
    =================================
    0x5e9fa: v5e9fa(0x144) = CONST 
    0x5ea1a: CALLPRIVATE v5e9fa(0x144)

    Begin block 0x5dfda
    prev=[0xb], succ=[]
    =================================
    0x5dffa: v5dffa(0x12f) = CONST 
    0x5e01a: CALLPRIVATE v5dffa(0x12f)

}

function claim_bounty()() public {
    Begin block 0x12f
    prev=[], succ=[0x136, 0x13a]
    =================================
    0x130: v130 = CALLVALUE 
    0x131: v131 = ISZERO v130
    0x132: v132(0x13a) = CONST 
    0x135: JUMPI v132(0x13a), v131

    Begin block 0x136
    prev=[0x12f], succ=[]
    =================================
    0x136: v136(0x0) = CONST 
    0x139: REVERT v136(0x0), v136(0x0)

    Begin block 0x13a
    prev=[0x12f], succ=[0x13f24]
    =================================
    0x13b: v13b(0x13f24) = CONST 
    0x13e: v13e(0x3b8) = CONST 
    0x141: CALLPRIVATE v13e(0x3b8), v13b(0x13f24)

    Begin block 0x13f24
    prev=[0x13a], succ=[]
    =================================
    0x13f25: STOP 

}

function buy_bounty()() public {
    Begin block 0x144
    prev=[], succ=[0x14b, 0x14f]
    =================================
    0x145: v145 = CALLVALUE 
    0x146: v146 = ISZERO v145
    0x147: v147(0x14f) = CONST 
    0x14a: JUMPI v147(0x14f), v146

    Begin block 0x14b
    prev=[0x144], succ=[]
    =================================
    0x14b: v14b(0x0) = CONST 
    0x14e: REVERT v14b(0x0), v14b(0x0)

    Begin block 0x14f
    prev=[0x144], succ=[0x492]
    =================================
    0x150: v150(0x13f45) = CONST 
    0x153: v153(0x492) = CONST 
    0x156: JUMP v153(0x492)

    Begin block 0x492
    prev=[0x14f], succ=[0x13f45]
    =================================
    0x493: v493(0x1) = CONST 
    0x495: v495 = SLOAD v493(0x1)
    0x497: JUMP v150(0x13f45)

    Begin block 0x13f45
    prev=[0x492], succ=[]
    =================================
    0x13f46: v13f46(0x40) = CONST 
    0x13f48: v13f48 = MLOAD v13f46(0x40)
    0x13f4b: MSTORE v13f48, v495
    0x13f4c: v13f4c(0x20) = CONST 
    0x13f4e: v13f4e = ADD v13f4c(0x20), v13f48
    0x13f4f: v13f4f(0x40) = CONST 
    0x13f51: v13f51 = MLOAD v13f4f(0x40)
    0x13f54: v13f54 = SUB v13f4e, v13f51
    0x13f56: RETURN v13f51, v13f54

}

function balances(address)() public {
    Begin block 0x169
    prev=[], succ=[0x170, 0x174]
    =================================
    0x16a: v16a = CALLVALUE 
    0x16b: v16b = ISZERO v16a
    0x16c: v16c(0x174) = CONST 
    0x16f: JUMPI v16c(0x174), v16b

    Begin block 0x170
    prev=[0x169], succ=[]
    =================================
    0x170: v170(0x0) = CONST 
    0x173: REVERT v170(0x0), v170(0x0)

    Begin block 0x174
    prev=[0x169], succ=[0x498]
    =================================
    0x175: v175(0x13f76) = CONST 
    0x178: v178(0x1) = CONST 
    0x17a: v17a(0xa0) = CONST 
    0x17c: v17c(0x2) = CONST 
    0x17e: v17e(0x10000000000000000000000000000000000000000) = EXP v17c(0x2), v17a(0xa0)
    0x17f: v17f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17e(0x10000000000000000000000000000000000000000), v178(0x1)
    0x180: v180(0x4) = CONST 
    0x182: v182 = CALLDATALOAD v180(0x4)
    0x183: v183 = AND v182, v17f(0xffffffffffffffffffffffffffffffffffffffff)
    0x184: v184(0x498) = CONST 
    0x187: JUMP v184(0x498)

    Begin block 0x498
    prev=[0x174], succ=[0x13f76]
    =================================
    0x499: v499(0x0) = CONST 
    0x49b: v49b(0x20) = CONST 
    0x49f: MSTORE v49b(0x20), v499(0x0)
    0x4a2: MSTORE v499(0x0), v183
    0x4a3: v4a3(0x40) = CONST 
    0x4a6: v4a6 = SHA3 v499(0x0), v4a3(0x40)
    0x4a7: v4a7 = SLOAD v4a6
    0x4a9: JUMP v175(0x13f76)

    Begin block 0x13f76
    prev=[0x498], succ=[]
    =================================
    0x13f77: v13f77(0x40) = CONST 
    0x13f79: v13f79 = MLOAD v13f77(0x40)
    0x13f7c: MSTORE v13f79, v4a7
    0x13f7d: v13f7d(0x20) = CONST 
    0x13f7f: v13f7f = ADD v13f7d(0x20), v13f79
    0x13f80: v13f80(0x40) = CONST 
    0x13f82: v13f82 = MLOAD v13f80(0x40)
    0x13f85: v13f85 = SUB v13f7f, v13f82
    0x13f87: RETURN v13f82, v13f85

}

function add_to_withdraw_bounty()() public {
    Begin block 0x19a
    prev=[], succ=[0x13fa7]
    =================================
    0x19b: v19b(0x13fa7) = CONST 
    0x19e: v19e(0x4aa) = CONST 
    0x1a1: CALLPRIVATE v19e(0x4aa), v19b(0x13fa7)

    Begin block 0x13fa7
    prev=[0x19a], succ=[]
    =================================
    0x13fa8: STOP 

}

function set_addresses(address,address)() public {
    Begin block 0x1a4
    prev=[], succ=[0x1ab, 0x1af]
    =================================
    0x1a5: v1a5 = CALLVALUE 
    0x1a6: v1a6 = ISZERO v1a5
    0x1a7: v1a7(0x1af) = CONST 
    0x1aa: JUMPI v1a7(0x1af), v1a6

    Begin block 0x1ab
    prev=[0x1a4], succ=[]
    =================================
    0x1ab: v1ab(0x0) = CONST 
    0x1ae: REVERT v1ab(0x0), v1ab(0x0)

    Begin block 0x1af
    prev=[0x1a4], succ=[0x13fc8]
    =================================
    0x1b0: v1b0(0x13fc8) = CONST 
    0x1b3: v1b3(0x1) = CONST 
    0x1b5: v1b5(0xa0) = CONST 
    0x1b7: v1b7(0x2) = CONST 
    0x1b9: v1b9(0x10000000000000000000000000000000000000000) = EXP v1b7(0x2), v1b5(0xa0)
    0x1ba: v1ba(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b9(0x10000000000000000000000000000000000000000), v1b3(0x1)
    0x1bb: v1bb(0x4) = CONST 
    0x1bd: v1bd = CALLDATALOAD v1bb(0x4)
    0x1bf: v1bf = AND v1ba(0xffffffffffffffffffffffffffffffffffffffff), v1bd
    0x1c1: v1c1(0x24) = CONST 
    0x1c3: v1c3 = CALLDATALOAD v1c1(0x24)
    0x1c4: v1c4 = AND v1c3, v1ba(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c5: v1c5(0x4d0) = CONST 
    0x1c8: CALLPRIVATE v1c5(0x4d0), v1c4, v1bf, v1b0(0x13fc8)

    Begin block 0x13fc8
    prev=[0x1af], succ=[]
    =================================
    0x13fc9: STOP 

}

function withdraw(address)() public {
    Begin block 0x1cb
    prev=[], succ=[0x1d2, 0x1d6]
    =================================
    0x1cc: v1cc = CALLVALUE 
    0x1cd: v1cd = ISZERO v1cc
    0x1ce: v1ce(0x1d6) = CONST 
    0x1d1: JUMPI v1ce(0x1d6), v1cd

    Begin block 0x1d2
    prev=[0x1cb], succ=[]
    =================================
    0x1d2: v1d2(0x0) = CONST 
    0x1d5: REVERT v1d2(0x0), v1d2(0x0)

    Begin block 0x1d6
    prev=[0x1cb], succ=[0x13fe9]
    =================================
    0x1d7: v1d7(0x13fe9) = CONST 
    0x1da: v1da(0x1) = CONST 
    0x1dc: v1dc(0xa0) = CONST 
    0x1de: v1de(0x2) = CONST 
    0x1e0: v1e0(0x10000000000000000000000000000000000000000) = EXP v1de(0x2), v1dc(0xa0)
    0x1e1: v1e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e0(0x10000000000000000000000000000000000000000), v1da(0x1)
    0x1e2: v1e2(0x4) = CONST 
    0x1e4: v1e4 = CALLDATALOAD v1e2(0x4)
    0x1e5: v1e5 = AND v1e4, v1e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x1e6: v1e6(0x543) = CONST 
    0x1e9: CALLPRIVATE v1e6(0x543), v1e5, v1d7(0x13fe9)

    Begin block 0x13fe9
    prev=[0x1d6], succ=[]
    =================================
    0x13fea: STOP 

}

function bought_tokens()() public {
    Begin block 0x1ec
    prev=[], succ=[0x1f3, 0x1f7]
    =================================
    0x1ed: v1ed = CALLVALUE 
    0x1ee: v1ee = ISZERO v1ed
    0x1ef: v1ef(0x1f7) = CONST 
    0x1f2: JUMPI v1ef(0x1f7), v1ee

    Begin block 0x1f3
    prev=[0x1ec], succ=[]
    =================================
    0x1f3: v1f3(0x0) = CONST 
    0x1f6: REVERT v1f3(0x0), v1f3(0x0)

    Begin block 0x1f7
    prev=[0x1ec], succ=[0x82b]
    =================================
    0x1f8: v1f8(0x1400a) = CONST 
    0x1fb: v1fb(0x82b) = CONST 
    0x1fe: JUMP v1fb(0x82b)

    Begin block 0x82b
    prev=[0x1f7], succ=[0x1400a]
    =================================
    0x82c: v82c(0x3) = CONST 
    0x82e: v82e = SLOAD v82c(0x3)
    0x82f: v82f(0xff) = CONST 
    0x831: v831 = AND v82f(0xff), v82e
    0x833: JUMP v1f8(0x1400a)

    Begin block 0x1400a
    prev=[0x82b], succ=[]
    =================================
    0x1400b: v1400b(0x40) = CONST 
    0x1400d: v1400d = MLOAD v1400b(0x40)
    0x1400f: v1400f = ISZERO v831
    0x14010: v14010 = ISZERO v1400f
    0x14012: MSTORE v1400d, v14010
    0x14013: v14013(0x20) = CONST 
    0x14015: v14015 = ADD v14013(0x20), v1400d
    0x14016: v14016(0x40) = CONST 
    0x14018: v14018 = MLOAD v14016(0x40)
    0x1401b: v1401b = SUB v14015, v14018
    0x1401d: RETURN v14018, v1401b

}

function sale()() public {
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
    prev=[0x213], succ=[0x834]
    =================================
    0x21f: v21f(0x1403d) = CONST 
    0x222: v222(0x834) = CONST 
    0x225: JUMP v222(0x834)

    Begin block 0x834
    prev=[0x21e], succ=[0x1403d]
    =================================
    0x835: v835(0xa) = CONST 
    0x837: v837 = SLOAD v835(0xa)
    0x838: v838(0x1) = CONST 
    0x83a: v83a(0xa0) = CONST 
    0x83c: v83c(0x2) = CONST 
    0x83e: v83e(0x10000000000000000000000000000000000000000) = EXP v83c(0x2), v83a(0xa0)
    0x83f: v83f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v83e(0x10000000000000000000000000000000000000000), v838(0x1)
    0x840: v840 = AND v83f(0xffffffffffffffffffffffffffffffffffffffff), v837
    0x842: JUMP v21f(0x1403d)

    Begin block 0x1403d
    prev=[0x834], succ=[]
    =================================
    0x1403e: v1403e(0x40) = CONST 
    0x14040: v14040 = MLOAD v1403e(0x40)
    0x14041: v14041(0x1) = CONST 
    0x14043: v14043(0xa0) = CONST 
    0x14045: v14045(0x2) = CONST 
    0x14047: v14047(0x10000000000000000000000000000000000000000) = EXP v14045(0x2), v14043(0xa0)
    0x14048: v14048(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14047(0x10000000000000000000000000000000000000000), v14041(0x1)
    0x1404b: v1404b = AND v840, v14048(0xffffffffffffffffffffffffffffffffffffffff)
    0x1404d: MSTORE v14040, v1404b
    0x1404e: v1404e(0x20) = CONST 
    0x14050: v14050 = ADD v1404e(0x20), v14040
    0x14051: v14051(0x40) = CONST 
    0x14053: v14053 = MLOAD v14051(0x40)
    0x14056: v14056 = SUB v14050, v14053
    0x14058: RETURN v14053, v14056

}

function add_to_buy_bounty()() public {
    Begin block 0x242
    prev=[], succ=[0x14078]
    =================================
    0x243: v243(0x14078) = CONST 
    0x246: v246(0x843) = CONST 
    0x249: CALLPRIVATE v246(0x843), v243(0x14078)

    Begin block 0x14078
    prev=[0x242], succ=[]
    =================================
    0x14079: STOP 

}

function kill_switch()() public {
    Begin block 0x24c
    prev=[], succ=[0x253, 0x257]
    =================================
    0x24d: v24d = CALLVALUE 
    0x24e: v24e = ISZERO v24d
    0x24f: v24f(0x257) = CONST 
    0x252: JUMPI v24f(0x257), v24e

    Begin block 0x253
    prev=[0x24c], succ=[]
    =================================
    0x253: v253(0x0) = CONST 
    0x256: REVERT v253(0x0), v253(0x0)

    Begin block 0x257
    prev=[0x24c], succ=[0x869]
    =================================
    0x258: v258(0x14099) = CONST 
    0x25b: v25b(0x869) = CONST 
    0x25e: JUMP v25b(0x869)

    Begin block 0x869
    prev=[0x257], succ=[0x14099]
    =================================
    0x86a: v86a(0x5) = CONST 
    0x86c: v86c = SLOAD v86a(0x5)
    0x86d: v86d(0xff) = CONST 
    0x86f: v86f = AND v86d(0xff), v86c
    0x871: JUMP v258(0x14099)

    Begin block 0x14099
    prev=[0x869], succ=[]
    =================================
    0x1409a: v1409a(0x40) = CONST 
    0x1409c: v1409c = MLOAD v1409a(0x40)
    0x1409e: v1409e = ISZERO v86f
    0x1409f: v1409f = ISZERO v1409e
    0x140a1: MSTORE v1409c, v1409f
    0x140a2: v140a2(0x20) = CONST 
    0x140a4: v140a4 = ADD v140a2(0x20), v1409c
    0x140a5: v140a5(0x40) = CONST 
    0x140a7: v140a7 = MLOAD v140a5(0x40)
    0x140aa: v140aa = SUB v140a4, v140a7
    0x140ac: RETURN v140a7, v140aa

}

function withdraw_bounty()() public {
    Begin block 0x273
    prev=[], succ=[0x27a, 0x27e]
    =================================
    0x274: v274 = CALLVALUE 
    0x275: v275 = ISZERO v274
    0x276: v276(0x27e) = CONST 
    0x279: JUMPI v276(0x27e), v275

    Begin block 0x27a
    prev=[0x273], succ=[]
    =================================
    0x27a: v27a(0x0) = CONST 
    0x27d: REVERT v27a(0x0), v27a(0x0)

    Begin block 0x27e
    prev=[0x273], succ=[0x872]
    =================================
    0x27f: v27f(0x140cc) = CONST 
    0x282: v282(0x872) = CONST 
    0x285: JUMP v282(0x872)

    Begin block 0x872
    prev=[0x27e], succ=[0x140cc]
    =================================
    0x873: v873(0x2) = CONST 
    0x875: v875 = SLOAD v873(0x2)
    0x877: JUMP v27f(0x140cc)

    Begin block 0x140cc
    prev=[0x872], succ=[]
    =================================
    0x140cd: v140cd(0x40) = CONST 
    0x140cf: v140cf = MLOAD v140cd(0x40)
    0x140d2: MSTORE v140cf, v875
    0x140d3: v140d3(0x20) = CONST 
    0x140d5: v140d5 = ADD v140d3(0x20), v140cf
    0x140d6: v140d6(0x40) = CONST 
    0x140d8: v140d8 = MLOAD v140d6(0x40)
    0x140db: v140db = SUB v140d5, v140d8
    0x140dd: RETURN v140d8, v140db

}

function contract_eth_value()() public {
    Begin block 0x298
    prev=[], succ=[0x29f, 0x2a3]
    =================================
    0x299: v299 = CALLVALUE 
    0x29a: v29a = ISZERO v299
    0x29b: v29b(0x2a3) = CONST 
    0x29e: JUMPI v29b(0x2a3), v29a

    Begin block 0x29f
    prev=[0x298], succ=[]
    =================================
    0x29f: v29f(0x0) = CONST 
    0x2a2: REVERT v29f(0x0), v29f(0x0)

    Begin block 0x2a3
    prev=[0x298], succ=[0x878]
    =================================
    0x2a4: v2a4(0x140fd) = CONST 
    0x2a7: v2a7(0x878) = CONST 
    0x2aa: JUMP v2a7(0x878)

    Begin block 0x878
    prev=[0x2a3], succ=[0x140fd]
    =================================
    0x879: v879(0x4) = CONST 
    0x87b: v87b = SLOAD v879(0x4)
    0x87d: JUMP v2a4(0x140fd)

    Begin block 0x140fd
    prev=[0x878], succ=[]
    =================================
    0x140fe: v140fe(0x40) = CONST 
    0x14100: v14100 = MLOAD v140fe(0x40)
    0x14103: MSTORE v14100, v87b
    0x14104: v14104(0x20) = CONST 
    0x14106: v14106 = ADD v14104(0x20), v14100
    0x14107: v14107(0x40) = CONST 
    0x14109: v14109 = MLOAD v14107(0x40)
    0x1410c: v1410c = SUB v14106, v14109
    0x1410e: RETURN v14109, v1410c

}

function developer()() public {
    Begin block 0x2bd
    prev=[], succ=[0x2c4, 0x2c8]
    =================================
    0x2be: v2be = CALLVALUE 
    0x2bf: v2bf = ISZERO v2be
    0x2c0: v2c0(0x2c8) = CONST 
    0x2c3: JUMPI v2c0(0x2c8), v2bf

    Begin block 0x2c4
    prev=[0x2bd], succ=[]
    =================================
    0x2c4: v2c4(0x0) = CONST 
    0x2c7: REVERT v2c4(0x0), v2c4(0x0)

    Begin block 0x2c8
    prev=[0x2bd], succ=[0x87e]
    =================================
    0x2c9: v2c9(0x1412e) = CONST 
    0x2cc: v2cc(0x87e) = CONST 
    0x2cf: JUMP v2cc(0x87e)

    Begin block 0x87e
    prev=[0x2c8], succ=[0x1412e]
    =================================
    0x87f: v87f(0x9) = CONST 
    0x881: v881 = SLOAD v87f(0x9)
    0x882: v882(0x1) = CONST 
    0x884: v884(0xa0) = CONST 
    0x886: v886(0x2) = CONST 
    0x888: v888(0x10000000000000000000000000000000000000000) = EXP v886(0x2), v884(0xa0)
    0x889: v889(0xffffffffffffffffffffffffffffffffffffffff) = SUB v888(0x10000000000000000000000000000000000000000), v882(0x1)
    0x88a: v88a = AND v889(0xffffffffffffffffffffffffffffffffffffffff), v881
    0x88c: JUMP v2c9(0x1412e)

    Begin block 0x1412e
    prev=[0x87e], succ=[]
    =================================
    0x1412f: v1412f(0x40) = CONST 
    0x14131: v14131 = MLOAD v1412f(0x40)
    0x14132: v14132(0x1) = CONST 
    0x14134: v14134(0xa0) = CONST 
    0x14136: v14136(0x2) = CONST 
    0x14138: v14138(0x10000000000000000000000000000000000000000) = EXP v14136(0x2), v14134(0xa0)
    0x14139: v14139(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14138(0x10000000000000000000000000000000000000000), v14132(0x1)
    0x1413c: v1413c = AND v88a, v14139(0xffffffffffffffffffffffffffffffffffffffff)
    0x1413e: MSTORE v14131, v1413c
    0x1413f: v1413f(0x20) = CONST 
    0x14141: v14141 = ADD v1413f(0x20), v14131
    0x14142: v14142(0x40) = CONST 
    0x14144: v14144 = MLOAD v14142(0x40)
    0x14147: v14147 = SUB v14141, v14144
    0x14149: RETURN v14144, v14147

}

function activate_kill_switch(string)() public {
    Begin block 0x2ec
    prev=[], succ=[0x2f3, 0x2f7]
    =================================
    0x2ed: v2ed = CALLVALUE 
    0x2ee: v2ee = ISZERO v2ed
    0x2ef: v2ef(0x2f7) = CONST 
    0x2f2: JUMPI v2ef(0x2f7), v2ee

    Begin block 0x2f3
    prev=[0x2ec], succ=[]
    =================================
    0x2f3: v2f3(0x0) = CONST 
    0x2f6: REVERT v2f3(0x0), v2f3(0x0)

    Begin block 0x2f7
    prev=[0x2ec], succ=[0x14169]
    =================================
    0x2f8: v2f8(0x14169) = CONST 
    0x2fb: v2fb(0x4) = CONST 
    0x2fd: v2fd(0x24) = CONST 
    0x300: v300 = CALLDATALOAD v2fb(0x4)
    0x303: v303 = ADD v300, v2fd(0x24)
    0x306: v306 = ADD v2fb(0x4), v300
    0x307: v307 = CALLDATALOAD v306
    0x309: v309(0x20) = CONST 
    0x30b: v30b(0x1f) = CONST 
    0x30e: v30e = ADD v307, v30b(0x1f)
    0x311: v311 = DIV v30e, v309(0x20)
    0x313: v313 = MUL v309(0x20), v311
    0x314: v314 = ADD v313, v309(0x20)
    0x315: v315(0x40) = CONST 
    0x317: v317 = MLOAD v315(0x40)
    0x31a: v31a = ADD v317, v314
    0x31b: v31b(0x40) = CONST 
    0x31d: MSTORE v31b(0x40), v31a
    0x320: MSTORE v317, v307
    0x324: v324(0x20) = CONST 
    0x327: v327 = ADD v317, v324(0x20)
    0x32d: CALLDATACOPY v327, v303, v307
    0x332: v332(0x88d) = CONST 
    0x33c: CALLPRIVATE v332(0x88d), v317, v2f8(0x14169)

    Begin block 0x14169
    prev=[0x2f7], succ=[]
    =================================
    0x1416a: STOP 

}

function eth_cap()() public {
    Begin block 0x33f
    prev=[], succ=[0x346, 0x34a]
    =================================
    0x340: v340 = CALLVALUE 
    0x341: v341 = ISZERO v340
    0x342: v342(0x34a) = CONST 
    0x345: JUMPI v342(0x34a), v341

    Begin block 0x346
    prev=[0x33f], succ=[]
    =================================
    0x346: v346(0x0) = CONST 
    0x349: REVERT v346(0x0), v346(0x0)

    Begin block 0x34a
    prev=[0x33f], succ=[0x963]
    =================================
    0x34b: v34b(0x1418a) = CONST 
    0x34e: v34e(0x963) = CONST 
    0x351: JUMP v34e(0x963)

    Begin block 0x963
    prev=[0x34a], succ=[0x1418a]
    =================================
    0x964: v964(0x8) = CONST 
    0x966: v966 = SLOAD v964(0x8)
    0x968: JUMP v34b(0x1418a)

    Begin block 0x1418a
    prev=[0x963], succ=[]
    =================================
    0x1418b: v1418b(0x40) = CONST 
    0x1418d: v1418d = MLOAD v1418b(0x40)
    0x14190: MSTORE v1418d, v966
    0x14191: v14191(0x20) = CONST 
    0x14193: v14193 = ADD v14191(0x20), v1418d
    0x14194: v14194(0x40) = CONST 
    0x14196: v14196 = MLOAD v14194(0x40)
    0x14199: v14199 = SUB v14193, v14196
    0x1419b: RETURN v14196, v14199

}

function earliest_buy_time()() public {
    Begin block 0x364
    prev=[], succ=[0x36b, 0x36f]
    =================================
    0x365: v365 = CALLVALUE 
    0x366: v366 = ISZERO v365
    0x367: v367(0x36f) = CONST 
    0x36a: JUMPI v367(0x36f), v366

    Begin block 0x36b
    prev=[0x364], succ=[]
    =================================
    0x36b: v36b(0x0) = CONST 
    0x36e: REVERT v36b(0x0), v36b(0x0)

    Begin block 0x36f
    prev=[0x364], succ=[0x969]
    =================================
    0x370: v370(0x141bb) = CONST 
    0x373: v373(0x969) = CONST 
    0x376: JUMP v373(0x969)

    Begin block 0x969
    prev=[0x36f], succ=[0x141bb]
    =================================
    0x96a: v96a(0x7) = CONST 
    0x96c: v96c = SLOAD v96a(0x7)
    0x96e: JUMP v370(0x141bb)

    Begin block 0x141bb
    prev=[0x969], succ=[]
    =================================
    0x141bc: v141bc(0x40) = CONST 
    0x141be: v141be = MLOAD v141bc(0x40)
    0x141c1: MSTORE v141be, v96c
    0x141c2: v141c2(0x20) = CONST 
    0x141c4: v141c4 = ADD v141c2(0x20), v141be
    0x141c5: v141c5(0x40) = CONST 
    0x141c7: v141c7 = MLOAD v141c5(0x40)
    0x141ca: v141ca = SUB v141c4, v141c7
    0x141cc: RETURN v141c7, v141ca

}

function token()() public {
    Begin block 0x389
    prev=[], succ=[0x390, 0x394]
    =================================
    0x38a: v38a = CALLVALUE 
    0x38b: v38b = ISZERO v38a
    0x38c: v38c(0x394) = CONST 
    0x38f: JUMPI v38c(0x394), v38b

    Begin block 0x390
    prev=[0x389], succ=[]
    =================================
    0x390: v390(0x0) = CONST 
    0x393: REVERT v390(0x0), v390(0x0)

    Begin block 0x394
    prev=[0x389], succ=[0x96f]
    =================================
    0x395: v395(0x141ec) = CONST 
    0x398: v398(0x96f) = CONST 
    0x39b: JUMP v398(0x96f)

    Begin block 0x96f
    prev=[0x394], succ=[0x141ec]
    =================================
    0x970: v970(0xb) = CONST 
    0x972: v972 = SLOAD v970(0xb)
    0x973: v973(0x1) = CONST 
    0x975: v975(0xa0) = CONST 
    0x977: v977(0x2) = CONST 
    0x979: v979(0x10000000000000000000000000000000000000000) = EXP v977(0x2), v975(0xa0)
    0x97a: v97a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v979(0x10000000000000000000000000000000000000000), v973(0x1)
    0x97b: v97b = AND v97a(0xffffffffffffffffffffffffffffffffffffffff), v972
    0x97d: JUMP v395(0x141ec)

    Begin block 0x141ec
    prev=[0x96f], succ=[]
    =================================
    0x141ed: v141ed(0x40) = CONST 
    0x141ef: v141ef = MLOAD v141ed(0x40)
    0x141f0: v141f0(0x1) = CONST 
    0x141f2: v141f2(0xa0) = CONST 
    0x141f4: v141f4(0x2) = CONST 
    0x141f6: v141f6(0x10000000000000000000000000000000000000000) = EXP v141f4(0x2), v141f2(0xa0)
    0x141f7: v141f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v141f6(0x10000000000000000000000000000000000000000), v141f0(0x1)
    0x141fa: v141fa = AND v97b, v141f7(0xffffffffffffffffffffffffffffffffffffffff)
    0x141fc: MSTORE v141ef, v141fa
    0x141fd: v141fd(0x20) = CONST 
    0x141ff: v141ff = ADD v141fd(0x20), v141ef
    0x14200: v14200(0x40) = CONST 
    0x14202: v14202 = MLOAD v14200(0x40)
    0x14205: v14205 = SUB v141ff, v14202
    0x14207: RETURN v14202, v14205

}

function 0x3b8(v3b8arg0) private {
    Begin block 0x3b8
    prev=[], succ=[0x3c7, 0x3cb]
    =================================
    0x3b9: v3b9(0x3) = CONST 
    0x3bb: v3bb = SLOAD v3b9(0x3)
    0x3bc: v3bc(0x0) = CONST 
    0x3bf: v3bf(0xff) = CONST 
    0x3c1: v3c1 = AND v3bf(0xff), v3bb
    0x3c2: v3c2 = ISZERO v3c1
    0x3c3: v3c3(0x3cb) = CONST 
    0x3c6: JUMPI v3c3(0x3cb), v3c2

    Begin block 0x3c7
    prev=[0x3b8], succ=[0x14227]
    =================================
    0x3c7: v3c7(0x14227) = CONST 
    0x3ca: JUMP v3c7(0x14227)

    Begin block 0x14227
    prev=[0x3c7], succ=[0x29a8d]
    =================================
    0x164fb: v164fb(0x29a8d) = CONST 
    0x1651b: JUMP v164fb(0x29a8d)

    Begin block 0x29a8d
    prev=[0x14227], succ=[]
    =================================
    0x29a8f: RETURNPRIVATE v3b8arg0

    Begin block 0x3cb
    prev=[0x3b8], succ=[0x3d6, 0x3da]
    =================================
    0x3cc: v3cc(0x7) = CONST 
    0x3ce: v3ce = SLOAD v3cc(0x7)
    0x3cf: v3cf = TIMESTAMP 
    0x3d0: v3d0 = LT v3cf, v3ce
    0x3d1: v3d1 = ISZERO v3d0
    0x3d2: v3d2(0x3da) = CONST 
    0x3d5: JUMPI v3d2(0x3da), v3d1

    Begin block 0x3d6
    prev=[0x3cb], succ=[0x1653b]
    =================================
    0x3d6: v3d6(0x1653b) = CONST 
    0x3d9: JUMP v3d6(0x1653b)

    Begin block 0x1653b
    prev=[0x3d6], succ=[0x29a6b]
    =================================
    0x1880f: v1880f(0x29a6b) = CONST 
    0x1882f: JUMP v1880f(0x29a6b)

    Begin block 0x29a6b
    prev=[0x1653b], succ=[]
    =================================
    0x29a6d: RETURNPRIVATE v3b8arg0

    Begin block 0x3da
    prev=[0x3cb], succ=[0x3e6, 0x3ea]
    =================================
    0x3db: v3db(0x5) = CONST 
    0x3dd: v3dd = SLOAD v3db(0x5)
    0x3de: v3de(0xff) = CONST 
    0x3e0: v3e0 = AND v3de(0xff), v3dd
    0x3e1: v3e1 = ISZERO v3e0
    0x3e2: v3e2(0x3ea) = CONST 
    0x3e5: JUMPI v3e2(0x3ea), v3e1

    Begin block 0x3e6
    prev=[0x3da], succ=[0x1884f]
    =================================
    0x3e6: v3e6(0x1884f) = CONST 
    0x3e9: JUMP v3e6(0x1884f)

    Begin block 0x1884f
    prev=[0x3e6], succ=[0x29a49]
    =================================
    0x1ab23: v1ab23(0x29a49) = CONST 
    0x1ab43: JUMP v1ab23(0x29a49)

    Begin block 0x29a49
    prev=[0x1884f], succ=[]
    =================================
    0x29a4b: RETURNPRIVATE v3b8arg0

    Begin block 0x3ea
    prev=[0x3da], succ=[0x3fd, 0x401]
    =================================
    0x3eb: v3eb(0xa) = CONST 
    0x3ed: v3ed = SLOAD v3eb(0xa)
    0x3ee: v3ee(0x1) = CONST 
    0x3f0: v3f0(0xa0) = CONST 
    0x3f2: v3f2(0x2) = CONST 
    0x3f4: v3f4(0x10000000000000000000000000000000000000000) = EXP v3f2(0x2), v3f0(0xa0)
    0x3f5: v3f5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3f4(0x10000000000000000000000000000000000000000), v3ee(0x1)
    0x3f6: v3f6 = AND v3f5(0xffffffffffffffffffffffffffffffffffffffff), v3ed
    0x3f7: v3f7 = ISZERO v3f6
    0x3f8: v3f8 = ISZERO v3f7
    0x3f9: v3f9(0x401) = CONST 
    0x3fc: JUMPI v3f9(0x401), v3f8

    Begin block 0x3fd
    prev=[0x3ea], succ=[]
    =================================
    0x3fd: v3fd(0x0) = CONST 
    0x400: REVERT v3fd(0x0), v3fd(0x0)

    Begin block 0x401
    prev=[0x3ea], succ=[0x459, 0x45d]
    =================================
    0x403: v403(0x3) = CONST 
    0x406: v406 = SLOAD v403(0x3)
    0x407: v407(0xff) = CONST 
    0x409: v409(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v407(0xff)
    0x40a: v40a = AND v409(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v406
    0x40b: v40b(0x1) = CONST 
    0x40f: v40f = OR v40b(0x1), v40a
    0x412: SSTORE v403(0x3), v40f
    0x414: v414 = SLOAD v40b(0x1)
    0x415: v415(0x0) = CONST 
    0x419: SSTORE v40b(0x1), v415(0x0)
    0x41a: v41a(0x2) = CONST 
    0x41c: v41c = SLOAD v41a(0x2)
    0x41e: v41e = ADD v414, v41c
    0x41f: v41f(0x1) = CONST 
    0x421: v421(0xa0) = CONST 
    0x423: v423(0x2) = CONST 
    0x425: v425(0x10000000000000000000000000000000000000000) = EXP v423(0x2), v421(0xa0)
    0x426: v426(0xffffffffffffffffffffffffffffffffffffffff) = SUB v425(0x10000000000000000000000000000000000000000), v41f(0x1)
    0x427: v427 = ADDRESS 
    0x429: v429 = AND v426(0xffffffffffffffffffffffffffffffffffffffff), v427
    0x42a: v42a = BALANCE v429
    0x42e: v42e = SUB v42a, v41e
    0x42f: v42f(0x4) = CONST 
    0x433: SSTORE v42f(0x4), v42e
    0x434: v434(0xa) = CONST 
    0x436: v436 = SLOAD v434(0xa)
    0x439: v439 = AND v426(0xffffffffffffffffffffffffffffffffffffffff), v436
    0x43b: v43b(0x40) = CONST 
    0x43d: v43d = MLOAD v43b(0x40)
    0x43e: v43e(0x0) = CONST 
    0x440: v440(0x40) = CONST 
    0x442: v442 = MLOAD v440(0x40)
    0x445: v445 = SUB v43d, v442
    0x449: v449(0x8796) = CONST 
    0x44c: v44c = GAS 
    0x44d: v44d = SUB v44c, v449(0x8796)
    0x44e: v44e = CALL v44d, v439, v42e, v442, v445, v442, v43e(0x0)
    0x453: v453 = ISZERO v44e
    0x454: v454 = ISZERO v453
    0x455: v455(0x45d) = CONST 
    0x458: JUMPI v455(0x45d), v454

    Begin block 0x459
    prev=[0x401], succ=[]
    =================================
    0x459: v459(0x0) = CONST 
    0x45c: REVERT v459(0x0), v459(0x0)

    Begin block 0x45d
    prev=[0x401], succ=[0x48a, 0x1ab63]
    =================================
    0x45e: v45e(0x1) = CONST 
    0x460: v460(0xa0) = CONST 
    0x462: v462(0x2) = CONST 
    0x464: v464(0x10000000000000000000000000000000000000000) = EXP v462(0x2), v460(0xa0)
    0x465: v465(0xffffffffffffffffffffffffffffffffffffffff) = SUB v464(0x10000000000000000000000000000000000000000), v45e(0x1)
    0x466: v466 = CALLER 
    0x467: v467 = AND v466, v465(0xffffffffffffffffffffffffffffffffffffffff)
    0x469: v469 = ISZERO v414
    0x46a: v46a(0x8fc) = CONST 
    0x46d: v46d = MUL v46a(0x8fc), v469
    0x46f: v46f(0x40) = CONST 
    0x471: v471 = MLOAD v46f(0x40)
    0x472: v472(0x0) = CONST 
    0x474: v474(0x40) = CONST 
    0x476: v476 = MLOAD v474(0x40)
    0x479: v479 = SUB v471, v476
    0x47e: v47e = CALL v46d, v467, v414, v476, v479, v476, v472(0x0)
    0x484: v484 = ISZERO v47e
    0x485: v485 = ISZERO v484
    0x486: v486(0x1ab63) = CONST 
    0x489: JUMPI v486(0x1ab63), v485

    Begin block 0x48a
    prev=[0x45d], succ=[]
    =================================
    0x48a: v48a(0x0) = CONST 
    0x48d: REVERT v48a(0x0), v48a(0x0)

    Begin block 0x1ab63
    prev=[0x45d], succ=[0x29a27]
    =================================
    0x1ce37: v1ce37(0x29a27) = CONST 
    0x1ce57: JUMP v1ce37(0x29a27)

    Begin block 0x29a27
    prev=[0x1ab63], succ=[]
    =================================
    0x29a29: RETURNPRIVATE v3b8arg0

}

function 0x4aa(v4aaarg0) private {
    Begin block 0x4aa
    prev=[], succ=[0x4c1, 0x4c5]
    =================================
    0x4ab: v4ab(0x9) = CONST 
    0x4ad: v4ad = SLOAD v4ab(0x9)
    0x4ae: v4ae = CALLER 
    0x4af: v4af(0x1) = CONST 
    0x4b1: v4b1(0xa0) = CONST 
    0x4b3: v4b3(0x2) = CONST 
    0x4b5: v4b5(0x10000000000000000000000000000000000000000) = EXP v4b3(0x2), v4b1(0xa0)
    0x4b6: v4b6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4b5(0x10000000000000000000000000000000000000000), v4af(0x1)
    0x4b9: v4b9 = AND v4b6(0xffffffffffffffffffffffffffffffffffffffff), v4ae
    0x4bb: v4bb = AND v4ad, v4b6(0xffffffffffffffffffffffffffffffffffffffff)
    0x4bc: v4bc = EQ v4bb, v4b9
    0x4bd: v4bd(0x4c5) = CONST 
    0x4c0: JUMPI v4bd(0x4c5), v4bc

    Begin block 0x4c1
    prev=[0x4aa], succ=[]
    =================================
    0x4c1: v4c1(0x0) = CONST 
    0x4c4: REVERT v4c1(0x0), v4c1(0x0)

    Begin block 0x4c5
    prev=[0x4aa], succ=[0x4ce]
    =================================
    0x4c6: v4c6(0x2) = CONST 
    0x4c9: v4c9 = SLOAD v4c6(0x2)
    0x4ca: v4ca = CALLVALUE 
    0x4cb: v4cb = ADD v4ca, v4c9
    0x4cd: SSTORE v4c6(0x2), v4cb
    0x3162: v3162(0x4ce) = CONST 
    0x3182: JUMP v3162(0x4ce)

    Begin block 0x4ce
    prev=[0x4c5], succ=[]
    =================================
    0x4cf: RETURNPRIVATE v4aaarg0

}

function 0x4d0(v4d0arg0, v4d0arg1, v4d0arg2) private {
    Begin block 0x4d0
    prev=[], succ=[0x4e7, 0x4eb]
    =================================
    0x4d1: v4d1(0x9) = CONST 
    0x4d3: v4d3 = SLOAD v4d1(0x9)
    0x4d4: v4d4 = CALLER 
    0x4d5: v4d5(0x1) = CONST 
    0x4d7: v4d7(0xa0) = CONST 
    0x4d9: v4d9(0x2) = CONST 
    0x4db: v4db(0x10000000000000000000000000000000000000000) = EXP v4d9(0x2), v4d7(0xa0)
    0x4dc: v4dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4db(0x10000000000000000000000000000000000000000), v4d5(0x1)
    0x4df: v4df = AND v4dc(0xffffffffffffffffffffffffffffffffffffffff), v4d4
    0x4e1: v4e1 = AND v4d3, v4dc(0xffffffffffffffffffffffffffffffffffffffff)
    0x4e2: v4e2 = EQ v4e1, v4df
    0x4e3: v4e3(0x4eb) = CONST 
    0x4e6: JUMPI v4e3(0x4eb), v4e2

    Begin block 0x4e7
    prev=[0x4d0], succ=[]
    =================================
    0x4e7: v4e7(0x0) = CONST 
    0x4ea: REVERT v4e7(0x0), v4e7(0x0)

    Begin block 0x4eb
    prev=[0x4d0], succ=[0x4fd, 0x501]
    =================================
    0x4ec: v4ec(0xa) = CONST 
    0x4ee: v4ee = SLOAD v4ec(0xa)
    0x4ef: v4ef(0x1) = CONST 
    0x4f1: v4f1(0xa0) = CONST 
    0x4f3: v4f3(0x2) = CONST 
    0x4f5: v4f5(0x10000000000000000000000000000000000000000) = EXP v4f3(0x2), v4f1(0xa0)
    0x4f6: v4f6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4f5(0x10000000000000000000000000000000000000000), v4ef(0x1)
    0x4f7: v4f7 = AND v4f6(0xffffffffffffffffffffffffffffffffffffffff), v4ee
    0x4f8: v4f8 = ISZERO v4f7
    0x4f9: v4f9(0x501) = CONST 
    0x4fc: JUMPI v4f9(0x501), v4f8

    Begin block 0x4fd
    prev=[0x4eb], succ=[]
    =================================
    0x4fd: v4fd(0x0) = CONST 
    0x500: REVERT v4fd(0x0), v4fd(0x0)

    Begin block 0x501
    prev=[0x4eb], succ=[0x299dd]
    =================================
    0x502: v502(0xa) = CONST 
    0x505: v505 = SLOAD v502(0xa)
    0x506: v506(0x1) = CONST 
    0x508: v508(0xa0) = CONST 
    0x50a: v50a(0x2) = CONST 
    0x50c: v50c(0x10000000000000000000000000000000000000000) = EXP v50a(0x2), v508(0xa0)
    0x50d: v50d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v50c(0x10000000000000000000000000000000000000000), v506(0x1)
    0x510: v510 = AND v4d0arg1, v50d(0xffffffffffffffffffffffffffffffffffffffff)
    0x511: v511(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x526: v526(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v511(0xffffffffffffffffffffffffffffffffffffffff)
    0x529: v529 = AND v526(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v505
    0x52a: v52a = OR v529, v510
    0x52d: SSTORE v502(0xa), v52a
    0x52e: v52e(0xb) = CONST 
    0x531: v531 = SLOAD v52e(0xb)
    0x534: v534 = AND v4d0arg0, v50d(0xffffffffffffffffffffffffffffffffffffffff)
    0x538: v538 = AND v526(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v531
    0x53c: v53c = OR v538, v534
    0x53e: SSTORE v52e(0xb), v53c
    0x3b62: v3b62(0x299dd) = CONST 
    0x3b82: JUMP v3b62(0x299dd)

    Begin block 0x299dd
    prev=[0x501], succ=[]
    =================================
    0x299e0: RETURNPRIVATE v4d0arg2

}

function 0x543(v543arg0, v543arg1) private {
    Begin block 0x543
    prev=[], succ=[0x55a, 0x564]
    =================================
    0x544: v544(0x3) = CONST 
    0x546: v546 = SLOAD v544(0x3)
    0x547: v547(0x0) = CONST 
    0x552: v552(0xff) = CONST 
    0x554: v554 = AND v552(0xff), v546
    0x556: v556(0x564) = CONST 
    0x559: JUMPI v556(0x564), v554

    Begin block 0x55a
    prev=[0x543], succ=[0x564]
    =================================
    0x55b: v55b(0x7) = CONST 
    0x55d: v55d = SLOAD v55b(0x7)
    0x55e: v55e(0xe10) = CONST 
    0x561: v561 = ADD v55e(0xe10), v55d
    0x562: v562 = TIMESTAMP 
    0x563: v563 = GT v562, v561
    0x4562: v4562(0x564) = CONST 
    0x4582: JUMP v4562(0x564)

    Begin block 0x564
    prev=[0x543, 0x55a], succ=[0x56b, 0x56f]
    =================================
    0x564_0x0: v564_0 = PHI v554, v563
    0x565: v565 = ISZERO v564_0
    0x566: v566 = ISZERO v565
    0x567: v567(0x56f) = CONST 
    0x56a: JUMPI v567(0x56f), v566

    Begin block 0x56b
    prev=[0x564], succ=[]
    =================================
    0x56b: v56b(0x0) = CONST 
    0x56e: REVERT v56b(0x0), v56b(0x0)

    Begin block 0x56f
    prev=[0x564], succ=[0x58f, 0x593]
    =================================
    0x570: v570(0x1) = CONST 
    0x572: v572(0xa0) = CONST 
    0x574: v574(0x2) = CONST 
    0x576: v576(0x10000000000000000000000000000000000000000) = EXP v574(0x2), v572(0xa0)
    0x577: v577(0xffffffffffffffffffffffffffffffffffffffff) = SUB v576(0x10000000000000000000000000000000000000000), v570(0x1)
    0x579: v579 = AND v543arg0, v577(0xffffffffffffffffffffffffffffffffffffffff)
    0x57a: v57a(0x0) = CONST 
    0x57e: MSTORE v57a(0x0), v579
    0x57f: v57f(0x20) = CONST 
    0x583: MSTORE v57f(0x20), v57a(0x0)
    0x584: v584(0x40) = CONST 
    0x587: v587 = SHA3 v57a(0x0), v584(0x40)
    0x588: v588 = SLOAD v587
    0x589: v589 = ISZERO v588
    0x58a: v58a = ISZERO v589
    0x58b: v58b(0x593) = CONST 
    0x58e: JUMPI v58b(0x593), v58a

    Begin block 0x58f
    prev=[0x56f], succ=[0x1ce77]
    =================================
    0x58f: v58f(0x1ce77) = CONST 
    0x592: JUMP v58f(0x1ce77)

    Begin block 0x1ce77
    prev=[0x58f], succ=[0x29ad6]
    =================================
    0x233b7: v233b7(0x29ad6) = CONST 
    0x233d7: JUMP v233b7(0x29ad6)

    Begin block 0x29ad6
    prev=[0x1ce77], succ=[]
    =================================
    0x29add: RETURNPRIVATE v543arg1

    Begin block 0x593
    prev=[0x56f], succ=[0x5a0, 0x5ec]
    =================================
    0x594: v594(0x3) = CONST 
    0x596: v596 = SLOAD v594(0x3)
    0x597: v597(0xff) = CONST 
    0x599: v599 = AND v597(0xff), v596
    0x59a: v59a = ISZERO v599
    0x59b: v59b = ISZERO v59a
    0x59c: v59c(0x5ec) = CONST 
    0x59f: JUMPI v59c(0x5ec), v59b

    Begin block 0x5a0
    prev=[0x593], succ=[0x5e3, 0x5e7]
    =================================
    0x5a0: v5a0(0x1) = CONST 
    0x5a2: v5a2(0xa0) = CONST 
    0x5a4: v5a4(0x2) = CONST 
    0x5a6: v5a6(0x10000000000000000000000000000000000000000) = EXP v5a4(0x2), v5a2(0xa0)
    0x5a7: v5a7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5a6(0x10000000000000000000000000000000000000000), v5a0(0x1)
    0x5a9: v5a9 = AND v543arg0, v5a7(0xffffffffffffffffffffffffffffffffffffffff)
    0x5aa: v5aa(0x0) = CONST 
    0x5ae: MSTORE v5aa(0x0), v5a9
    0x5af: v5af(0x20) = CONST 
    0x5b3: MSTORE v5af(0x20), v5aa(0x0)
    0x5b4: v5b4(0x40) = CONST 
    0x5b8: v5b8 = SHA3 v5aa(0x0), v5b4(0x40)
    0x5ba: v5ba = SLOAD v5b8
    0x5bd: SSTORE v5b8, v5aa(0x0)
    0x5c2: v5c2 = ISZERO v5ba
    0x5c3: v5c3(0x8fc) = CONST 
    0x5c6: v5c6 = MUL v5c3(0x8fc), v5c2
    0x5ca: v5ca = MLOAD v5b4(0x40)
    0x5cb: v5cb(0x0) = CONST 
    0x5cd: v5cd(0x40) = CONST 
    0x5cf: v5cf = MLOAD v5cd(0x40)
    0x5d2: v5d2 = SUB v5ca, v5cf
    0x5d7: v5d7 = CALL v5c6, v5a9, v5ba, v5cf, v5d2, v5cf, v5cb(0x0)
    0x5dd: v5dd = ISZERO v5d7
    0x5de: v5de = ISZERO v5dd
    0x5df: v5df(0x5e7) = CONST 
    0x5e2: JUMPI v5df(0x5e7), v5de

    Begin block 0x5e3
    prev=[0x5a0], succ=[]
    =================================
    0x5e3: v5e3(0x0) = CONST 
    0x5e6: REVERT v5e3(0x0), v5e3(0x0)

    Begin block 0x5e7
    prev=[0x5a0], succ=[0x7d9]
    =================================
    0x5e8: v5e8(0x7d9) = CONST 
    0x5eb: JUMP v5e8(0x7d9)

    Begin block 0x7d9
    prev=[0x7c4, 0x5e7], succ=[0x7da]
    =================================
    0x5962: v5962(0x7da) = CONST 
    0x5982: JUMP v5962(0x7da)

    Begin block 0x7da
    prev=[0x7d9], succ=[0x7e1]
    =================================
    0x7db: v7db(0x2) = CONST 
    0x7dd: v7dd = SLOAD v7db(0x2)
    0x7de: v7de(0x64) = CONST 
    0x6362: v6362(0x7e1) = CONST 
    0x6382: JUMP v6362(0x7e1)

    Begin block 0x7e1
    prev=[0x7da], succ=[0x81e, 0x233f7]
    =================================
    0x7e2: v7e2(0x2) = CONST 
    0x7e5: v7e5 = SLOAD v7e2(0x2)
    0x7e9: v7e9 = DIV v7dd, v7de(0x64)
    0x7ed: v7ed = SUB v7e5, v7e9
    0x7ef: SSTORE v7e2(0x2), v7ed
    0x7f2: v7f2(0x1) = CONST 
    0x7f4: v7f4(0xa0) = CONST 
    0x7f6: v7f6(0x2) = CONST 
    0x7f8: v7f8(0x10000000000000000000000000000000000000000) = EXP v7f6(0x2), v7f4(0xa0)
    0x7f9: v7f9(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7f8(0x10000000000000000000000000000000000000000), v7f2(0x1)
    0x7fa: v7fa = CALLER 
    0x7fb: v7fb = AND v7fa, v7f9(0xffffffffffffffffffffffffffffffffffffffff)
    0x7fd: v7fd = ISZERO v7e9
    0x7fe: v7fe(0x8fc) = CONST 
    0x801: v801 = MUL v7fe(0x8fc), v7fd
    0x803: v803(0x40) = CONST 
    0x805: v805 = MLOAD v803(0x40)
    0x806: v806(0x0) = CONST 
    0x808: v808(0x40) = CONST 
    0x80a: v80a = MLOAD v808(0x40)
    0x80d: v80d = SUB v805, v80a
    0x812: v812 = CALL v801, v7fb, v7e9, v80a, v80d, v80a, v806(0x0)
    0x818: v818 = ISZERO v812
    0x819: v819 = ISZERO v818
    0x81a: v81a(0x233f7) = CONST 
    0x81d: JUMPI v81a(0x233f7), v819

    Begin block 0x81e
    prev=[0x7e1], succ=[]
    =================================
    0x81e: v81e(0x0) = CONST 
    0x821: REVERT v81e(0x0), v81e(0x0)

    Begin block 0x233f7
    prev=[0x7e1], succ=[0x29aaf]
    =================================
    0x29937: v29937(0x29aaf) = CONST 
    0x29957: JUMP v29937(0x29aaf)

    Begin block 0x29aaf
    prev=[0x233f7], succ=[]
    =================================
    0x29ab6: RETURNPRIVATE v543arg1

    Begin block 0x5ec
    prev=[0x593], succ=[0x641, 0x645]
    =================================
    0x5ed: v5ed(0xb) = CONST 
    0x5ef: v5ef = SLOAD v5ed(0xb)
    0x5f0: v5f0(0x1) = CONST 
    0x5f2: v5f2(0xa0) = CONST 
    0x5f4: v5f4(0x2) = CONST 
    0x5f6: v5f6(0x10000000000000000000000000000000000000000) = EXP v5f4(0x2), v5f2(0xa0)
    0x5f7: v5f7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5f6(0x10000000000000000000000000000000000000000), v5f0(0x1)
    0x5f8: v5f8 = AND v5f7(0xffffffffffffffffffffffffffffffffffffffff), v5ef
    0x5f9: v5f9(0x70a08231) = CONST 
    0x5fe: v5fe = ADDRESS 
    0x5ff: v5ff(0x0) = CONST 
    0x601: v601(0x40) = CONST 
    0x603: v603 = MLOAD v601(0x40)
    0x604: v604(0x20) = CONST 
    0x606: v606 = ADD v604(0x20), v603
    0x607: MSTORE v606, v5ff(0x0)
    0x608: v608(0x40) = CONST 
    0x60a: v60a = MLOAD v608(0x40)
    0x60b: v60b(0xe0) = CONST 
    0x60d: v60d(0x2) = CONST 
    0x60f: v60f(0x100000000000000000000000000000000000000000000000000000000) = EXP v60d(0x2), v60b(0xe0)
    0x610: v610(0xffffffff) = CONST 
    0x616: v616(0x70a08231) = AND v5f9(0x70a08231), v610(0xffffffff)
    0x617: v617(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v616(0x70a08231), v60f(0x100000000000000000000000000000000000000000000000000000000)
    0x619: MSTORE v60a, v617(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x61a: v61a(0x1) = CONST 
    0x61c: v61c(0xa0) = CONST 
    0x61e: v61e(0x2) = CONST 
    0x620: v620(0x10000000000000000000000000000000000000000) = EXP v61e(0x2), v61c(0xa0)
    0x621: v621(0xffffffffffffffffffffffffffffffffffffffff) = SUB v620(0x10000000000000000000000000000000000000000), v61a(0x1)
    0x624: v624 = AND v5fe, v621(0xffffffffffffffffffffffffffffffffffffffff)
    0x625: v625(0x4) = CONST 
    0x628: v628 = ADD v60a, v625(0x4)
    0x629: MSTORE v628, v624
    0x62a: v62a(0x24) = CONST 
    0x62c: v62c = ADD v62a(0x24), v60a
    0x62d: v62d(0x20) = CONST 
    0x62f: v62f(0x40) = CONST 
    0x631: v631 = MLOAD v62f(0x40)
    0x634: v634 = SUB v62c, v631
    0x636: v636(0x0) = CONST 
    0x63a: v63a = EXTCODESIZE v5f8
    0x63b: v63b = ISZERO v63a
    0x63c: v63c = ISZERO v63b
    0x63d: v63d(0x645) = CONST 
    0x640: JUMPI v63d(0x645), v63c

    Begin block 0x641
    prev=[0x5ec], succ=[]
    =================================
    0x641: v641(0x0) = CONST 
    0x644: REVERT v641(0x0), v641(0x0)

    Begin block 0x645
    prev=[0x5ec], succ=[0x652, 0x656]
    =================================
    0x646: v646(0x2c6) = CONST 
    0x649: v649 = GAS 
    0x64a: v64a = SUB v649, v646(0x2c6)
    0x64b: v64b = CALL v64a, v5f8, v636(0x0), v631, v634, v631, v62d(0x20)
    0x64c: v64c = ISZERO v64b
    0x64d: v64d = ISZERO v64c
    0x64e: v64e(0x656) = CONST 
    0x651: JUMPI v64e(0x656), v64d

    Begin block 0x652
    prev=[0x645], succ=[]
    =================================
    0x652: v652(0x0) = CONST 
    0x655: REVERT v652(0x0), v652(0x0)

    Begin block 0x656
    prev=[0x645], succ=[0x669, 0x66d]
    =================================
    0x65a: v65a(0x40) = CONST 
    0x65c: v65c = MLOAD v65a(0x40)
    0x65e: v65e = MLOAD v65c
    0x663: v663 = ISZERO v65e
    0x664: v664 = ISZERO v663
    0x665: v665(0x66d) = CONST 
    0x668: JUMPI v665(0x66d), v664

    Begin block 0x669
    prev=[0x656], succ=[]
    =================================
    0x669: v669(0x0) = CONST 
    0x66c: REVERT v669(0x0), v669(0x0)

    Begin block 0x66d
    prev=[0x656], succ=[0x693, 0x694]
    =================================
    0x66e: v66e(0x4) = CONST 
    0x670: v670 = SLOAD v66e(0x4)
    0x671: v671(0x1) = CONST 
    0x673: v673(0xa0) = CONST 
    0x675: v675(0x2) = CONST 
    0x677: v677(0x10000000000000000000000000000000000000000) = EXP v675(0x2), v673(0xa0)
    0x678: v678(0xffffffffffffffffffffffffffffffffffffffff) = SUB v677(0x10000000000000000000000000000000000000000), v671(0x1)
    0x67a: v67a = AND v543arg0, v678(0xffffffffffffffffffffffffffffffffffffffff)
    0x67b: v67b(0x0) = CONST 
    0x67f: MSTORE v67b(0x0), v67a
    0x680: v680(0x20) = CONST 
    0x684: MSTORE v680(0x20), v67b(0x0)
    0x685: v685(0x40) = CONST 
    0x688: v688 = SHA3 v67b(0x0), v685(0x40)
    0x689: v689 = SLOAD v688
    0x68b: v68b = MUL v65e, v689
    0x68d: v68d = ISZERO v670
    0x68e: v68e = ISZERO v68d
    0x68f: v68f(0x694) = CONST 
    0x692: JUMPI v68f(0x694), v68e

    Begin block 0x693
    prev=[0x66d], succ=[]
    =================================
    0x693: THROW 

    Begin block 0x694
    prev=[0x66d], succ=[0x6c0]
    =================================
    0x695: v695(0x1) = CONST 
    0x697: v697(0xa0) = CONST 
    0x699: v699(0x2) = CONST 
    0x69b: v69b(0x10000000000000000000000000000000000000000) = EXP v699(0x2), v697(0xa0)
    0x69c: v69c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v69b(0x10000000000000000000000000000000000000000), v695(0x1)
    0x69e: v69e = AND v543arg0, v69c(0xffffffffffffffffffffffffffffffffffffffff)
    0x69f: v69f(0x0) = CONST 
    0x6a3: MSTORE v69f(0x0), v69e
    0x6a4: v6a4(0x20) = CONST 
    0x6a8: MSTORE v6a4(0x20), v69f(0x0)
    0x6a9: v6a9(0x40) = CONST 
    0x6ac: v6ac = SHA3 v69f(0x0), v6a9(0x40)
    0x6ae: v6ae = SLOAD v6ac
    0x6af: v6af(0x4) = CONST 
    0x6b2: v6b2 = SLOAD v6af(0x4)
    0x6b6: v6b6 = SUB v6b2, v6ae
    0x6b8: SSTORE v6af(0x4), v6b6
    0x6b9: SSTORE v6ac, v69f(0x0)
    0x6ba: v6ba = DIV v68b, v670
    0x6bd: v6bd(0x64) = CONST 
    0x4f62: v4f62(0x6c0) = CONST 
    0x4f82: JUMP v4f62(0x6c0)

    Begin block 0x6c0
    prev=[0x694], succ=[0x728, 0x72c]
    =================================
    0x6c1: v6c1(0xb) = CONST 
    0x6c3: v6c3 = SLOAD v6c1(0xb)
    0x6c4: v6c4(0x9) = CONST 
    0x6c6: v6c6 = SLOAD v6c4(0x9)
    0x6ca: v6ca = DIV v6ba, v6bd(0x64)
    0x6cd: v6cd(0x1) = CONST 
    0x6cf: v6cf(0xa0) = CONST 
    0x6d1: v6d1(0x2) = CONST 
    0x6d3: v6d3(0x10000000000000000000000000000000000000000) = EXP v6d1(0x2), v6cf(0xa0)
    0x6d4: v6d4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d3(0x10000000000000000000000000000000000000000), v6cd(0x1)
    0x6d7: v6d7 = AND v6d4(0xffffffffffffffffffffffffffffffffffffffff), v6c3
    0x6d9: v6d9(0xa9059cbb) = CONST 
    0x6df: v6df = AND v6d4(0xffffffffffffffffffffffffffffffffffffffff), v6c6
    0x6e1: v6e1(0x0) = CONST 
    0x6e3: v6e3(0x40) = CONST 
    0x6e5: v6e5 = MLOAD v6e3(0x40)
    0x6e6: v6e6(0x20) = CONST 
    0x6e8: v6e8 = ADD v6e6(0x20), v6e5
    0x6e9: MSTORE v6e8, v6e1(0x0)
    0x6ea: v6ea(0x40) = CONST 
    0x6ec: v6ec = MLOAD v6ea(0x40)
    0x6ed: v6ed(0xe0) = CONST 
    0x6ef: v6ef(0x2) = CONST 
    0x6f1: v6f1(0x100000000000000000000000000000000000000000000000000000000) = EXP v6ef(0x2), v6ed(0xe0)
    0x6f2: v6f2(0xffffffff) = CONST 
    0x6f8: v6f8(0xa9059cbb) = AND v6d9(0xa9059cbb), v6f2(0xffffffff)
    0x6f9: v6f9(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v6f8(0xa9059cbb), v6f1(0x100000000000000000000000000000000000000000000000000000000)
    0x6fb: MSTORE v6ec, v6f9(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x6fc: v6fc(0x1) = CONST 
    0x6fe: v6fe(0xa0) = CONST 
    0x700: v700(0x2) = CONST 
    0x702: v702(0x10000000000000000000000000000000000000000) = EXP v700(0x2), v6fe(0xa0)
    0x703: v703(0xffffffffffffffffffffffffffffffffffffffff) = SUB v702(0x10000000000000000000000000000000000000000), v6fc(0x1)
    0x706: v706 = AND v6df, v703(0xffffffffffffffffffffffffffffffffffffffff)
    0x707: v707(0x4) = CONST 
    0x70a: v70a = ADD v6ec, v707(0x4)
    0x70b: MSTORE v70a, v706
    0x70c: v70c(0x24) = CONST 
    0x70f: v70f = ADD v6ec, v70c(0x24)
    0x710: MSTORE v70f, v6ca
    0x711: v711(0x44) = CONST 
    0x713: v713 = ADD v711(0x44), v6ec
    0x714: v714(0x20) = CONST 
    0x716: v716(0x40) = CONST 
    0x718: v718 = MLOAD v716(0x40)
    0x71b: v71b = SUB v713, v718
    0x71d: v71d(0x0) = CONST 
    0x721: v721 = EXTCODESIZE v6d7
    0x722: v722 = ISZERO v721
    0x723: v723 = ISZERO v722
    0x724: v724(0x72c) = CONST 
    0x727: JUMPI v724(0x72c), v723

    Begin block 0x728
    prev=[0x6c0], succ=[]
    =================================
    0x728: v728(0x0) = CONST 
    0x72b: REVERT v728(0x0), v728(0x0)

    Begin block 0x72c
    prev=[0x6c0], succ=[0x739, 0x73d]
    =================================
    0x72d: v72d(0x2c6) = CONST 
    0x730: v730 = GAS 
    0x731: v731 = SUB v730, v72d(0x2c6)
    0x732: v732 = CALL v731, v6d7, v71d(0x0), v718, v71b, v718, v714(0x20)
    0x733: v733 = ISZERO v732
    0x734: v734 = ISZERO v733
    0x735: v735(0x73d) = CONST 
    0x738: JUMPI v735(0x73d), v734

    Begin block 0x739
    prev=[0x72c], succ=[]
    =================================
    0x739: v739(0x0) = CONST 
    0x73c: REVERT v739(0x0), v739(0x0)

    Begin block 0x73d
    prev=[0x72c], succ=[0x74e, 0x752]
    =================================
    0x741: v741(0x40) = CONST 
    0x743: v743 = MLOAD v741(0x40)
    0x745: v745 = MLOAD v743
    0x748: v748 = ISZERO v745
    0x749: v749 = ISZERO v748
    0x74a: v74a(0x752) = CONST 
    0x74d: JUMPI v74a(0x752), v749

    Begin block 0x74e
    prev=[0x73d], succ=[]
    =================================
    0x74e: v74e(0x0) = CONST 
    0x751: REVERT v74e(0x0), v74e(0x0)

    Begin block 0x752
    prev=[0x73d], succ=[0x7af, 0x7b3]
    =================================
    0x753: v753(0xb) = CONST 
    0x755: v755 = SLOAD v753(0xb)
    0x756: v756(0x1) = CONST 
    0x758: v758(0xa0) = CONST 
    0x75a: v75a(0x2) = CONST 
    0x75c: v75c(0x10000000000000000000000000000000000000000) = EXP v75a(0x2), v758(0xa0)
    0x75d: v75d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v75c(0x10000000000000000000000000000000000000000), v756(0x1)
    0x75e: v75e = AND v75d(0xffffffffffffffffffffffffffffffffffffffff), v755
    0x75f: v75f(0xa9059cbb) = CONST 
    0x767: v767 = SUB v6ba, v6ca
    0x768: v768(0x0) = CONST 
    0x76a: v76a(0x40) = CONST 
    0x76c: v76c = MLOAD v76a(0x40)
    0x76d: v76d(0x20) = CONST 
    0x76f: v76f = ADD v76d(0x20), v76c
    0x770: MSTORE v76f, v768(0x0)
    0x771: v771(0x40) = CONST 
    0x773: v773 = MLOAD v771(0x40)
    0x774: v774(0xe0) = CONST 
    0x776: v776(0x2) = CONST 
    0x778: v778(0x100000000000000000000000000000000000000000000000000000000) = EXP v776(0x2), v774(0xe0)
    0x779: v779(0xffffffff) = CONST 
    0x77f: v77f(0xa9059cbb) = AND v75f(0xa9059cbb), v779(0xffffffff)
    0x780: v780(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v77f(0xa9059cbb), v778(0x100000000000000000000000000000000000000000000000000000000)
    0x782: MSTORE v773, v780(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x783: v783(0x1) = CONST 
    0x785: v785(0xa0) = CONST 
    0x787: v787(0x2) = CONST 
    0x789: v789(0x10000000000000000000000000000000000000000) = EXP v787(0x2), v785(0xa0)
    0x78a: v78a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v789(0x10000000000000000000000000000000000000000), v783(0x1)
    0x78d: v78d = AND v543arg0, v78a(0xffffffffffffffffffffffffffffffffffffffff)
    0x78e: v78e(0x4) = CONST 
    0x791: v791 = ADD v773, v78e(0x4)
    0x792: MSTORE v791, v78d
    0x793: v793(0x24) = CONST 
    0x796: v796 = ADD v773, v793(0x24)
    0x797: MSTORE v796, v767
    0x798: v798(0x44) = CONST 
    0x79a: v79a = ADD v798(0x44), v773
    0x79b: v79b(0x20) = CONST 
    0x79d: v79d(0x40) = CONST 
    0x79f: v79f = MLOAD v79d(0x40)
    0x7a2: v7a2 = SUB v79a, v79f
    0x7a4: v7a4(0x0) = CONST 
    0x7a8: v7a8 = EXTCODESIZE v75e
    0x7a9: v7a9 = ISZERO v7a8
    0x7aa: v7aa = ISZERO v7a9
    0x7ab: v7ab(0x7b3) = CONST 
    0x7ae: JUMPI v7ab(0x7b3), v7aa

    Begin block 0x7af
    prev=[0x752], succ=[]
    =================================
    0x7af: v7af(0x0) = CONST 
    0x7b2: REVERT v7af(0x0), v7af(0x0)

    Begin block 0x7b3
    prev=[0x752], succ=[0x7c0, 0x7c4]
    =================================
    0x7b4: v7b4(0x2c6) = CONST 
    0x7b7: v7b7 = GAS 
    0x7b8: v7b8 = SUB v7b7, v7b4(0x2c6)
    0x7b9: v7b9 = CALL v7b8, v75e, v7a4(0x0), v79f, v7a2, v79f, v79b(0x20)
    0x7ba: v7ba = ISZERO v7b9
    0x7bb: v7bb = ISZERO v7ba
    0x7bc: v7bc(0x7c4) = CONST 
    0x7bf: JUMPI v7bc(0x7c4), v7bb

    Begin block 0x7c0
    prev=[0x7b3], succ=[]
    =================================
    0x7c0: v7c0(0x0) = CONST 
    0x7c3: REVERT v7c0(0x0), v7c0(0x0)

    Begin block 0x7c4
    prev=[0x7b3], succ=[0x7d5, 0x7d9]
    =================================
    0x7c8: v7c8(0x40) = CONST 
    0x7ca: v7ca = MLOAD v7c8(0x40)
    0x7cc: v7cc = MLOAD v7ca
    0x7cf: v7cf = ISZERO v7cc
    0x7d0: v7d0 = ISZERO v7cf
    0x7d1: v7d1(0x7d9) = CONST 
    0x7d4: JUMPI v7d1(0x7d9), v7d0

    Begin block 0x7d5
    prev=[0x7c4], succ=[]
    =================================
    0x7d5: v7d5(0x0) = CONST 
    0x7d8: REVERT v7d5(0x0), v7d5(0x0)

}

function 0x843(v843arg0) private {
    Begin block 0x843
    prev=[], succ=[0x85a, 0x85e]
    =================================
    0x844: v844(0x9) = CONST 
    0x846: v846 = SLOAD v844(0x9)
    0x847: v847 = CALLER 
    0x848: v848(0x1) = CONST 
    0x84a: v84a(0xa0) = CONST 
    0x84c: v84c(0x2) = CONST 
    0x84e: v84e(0x10000000000000000000000000000000000000000) = EXP v84c(0x2), v84a(0xa0)
    0x84f: v84f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v84e(0x10000000000000000000000000000000000000000), v848(0x1)
    0x852: v852 = AND v84f(0xffffffffffffffffffffffffffffffffffffffff), v847
    0x854: v854 = AND v846, v84f(0xffffffffffffffffffffffffffffffffffffffff)
    0x855: v855 = EQ v854, v852
    0x856: v856(0x85e) = CONST 
    0x859: JUMPI v856(0x85e), v855

    Begin block 0x85a
    prev=[0x843], succ=[]
    =================================
    0x85a: v85a(0x0) = CONST 
    0x85d: REVERT v85a(0x0), v85a(0x0)

    Begin block 0x85e
    prev=[0x843], succ=[0x867]
    =================================
    0x85f: v85f(0x1) = CONST 
    0x862: v862 = SLOAD v85f(0x1)
    0x863: v863 = CALLVALUE 
    0x864: v864 = ADD v863, v862
    0x866: SSTORE v85f(0x1), v864
    0x7762: v7762(0x867) = CONST 
    0x7782: JUMP v7762(0x867)

    Begin block 0x867
    prev=[0x85e], succ=[]
    =================================
    0x868: RETURNPRIVATE v843arg0

}

function 0x88d(v88darg0, v88darg1) private {
    Begin block 0x88d
    prev=[], succ=[0x8a8, 0x90b]
    =================================
    0x88e: v88e(0x9) = CONST 
    0x890: v890 = SLOAD v88e(0x9)
    0x891: v891(0x0) = CONST 
    0x894: v894 = CALLER 
    0x895: v895(0x1) = CONST 
    0x897: v897(0xa0) = CONST 
    0x899: v899(0x2) = CONST 
    0x89b: v89b(0x10000000000000000000000000000000000000000) = EXP v899(0x2), v897(0xa0)
    0x89c: v89c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v89b(0x10000000000000000000000000000000000000000), v895(0x1)
    0x89f: v89f = AND v89c(0xffffffffffffffffffffffffffffffffffffffff), v894
    0x8a1: v8a1 = AND v890, v89c(0xffffffffffffffffffffffffffffffffffffffff)
    0x8a2: v8a2 = EQ v8a1, v89f
    0x8a4: v8a4(0x90b) = CONST 
    0x8a7: JUMPI v8a4(0x90b), v8a2

    Begin block 0x8a8
    prev=[0x88d], succ=[0x8bc]
    =================================
    0x8a9: v8a9(0x6) = CONST 
    0x8ab: v8ab = SLOAD v8a9(0x6)
    0x8ad: v8ad(0x40) = CONST 
    0x8af: v8af = MLOAD v8ad(0x40)
    0x8b3: v8b3 = MLOAD v88darg0
    0x8b5: v8b5(0x20) = CONST 
    0x8b7: v8b7 = ADD v8b5(0x20), v88darg0
    0x8162: v8162(0x8bc) = CONST 
    0x8182: JUMP v8162(0x8bc)

    Begin block 0x8bc
    prev=[0x8a8, 0x8c9], succ=[0x8c5, 0x8dc]
    =================================
    0x8bc_0x2: v8bc_2 = PHI v8b3, v8cf
    0x8bd: v8bd(0x20) = CONST 
    0x8c0: v8c0 = LT v8bc_2, v8bd(0x20)
    0x8c1: v8c1(0x8dc) = CONST 
    0x8c4: JUMPI v8c1(0x8dc), v8c0

    Begin block 0x8c5
    prev=[0x8bc], succ=[0x8c9]
    =================================
    0x8c5_0x0: v8c5_0 = PHI v8b7, v8d7
    0x8c5_0x1: v8c5_1 = PHI v8af, v8d5
    0x8c6: v8c6 = MLOAD v8c5_0
    0x8c8: MSTORE v8c5_1, v8c6
    0x8b62: v8b62(0x8c9) = CONST 
    0x8b82: JUMP v8b62(0x8c9)

    Begin block 0x8c9
    prev=[0x8c5], succ=[0x8bc]
    =================================
    0x8c9_0x0: v8c9_0 = PHI v8b7, v8d7
    0x8c9_0x1: v8c9_1 = PHI v8af, v8d5
    0x8c9_0x2: v8c9_2 = PHI v8b3, v8cf
    0x8ca: v8ca(0x1f) = CONST 
    0x8cc: v8cc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v8ca(0x1f)
    0x8cf: v8cf = ADD v8c9_2, v8cc(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x8d1: v8d1(0x20) = CONST 
    0x8d5: v8d5 = ADD v8d1(0x20), v8c9_1
    0x8d7: v8d7 = ADD v8d1(0x20), v8c9_0
    0x8d8: v8d8(0x8bc) = CONST 
    0x8db: JUMP v8d8(0x8bc)

    Begin block 0x8dc
    prev=[0x8bc], succ=[0x90b]
    =================================
    0x8dc_0x0: v8dc_0 = PHI v8b7, v8d7
    0x8dc_0x1: v8dc_1 = PHI v8af, v8d5
    0x8dc_0x2: v8dc_2 = PHI v8b3, v8cf
    0x8dd: v8dd(0x1) = CONST 
    0x8e0: v8e0(0x20) = CONST 
    0x8e2: v8e2 = SUB v8e0(0x20), v8dc_2
    0x8e3: v8e3(0x100) = CONST 
    0x8e6: v8e6 = EXP v8e3(0x100), v8e2
    0x8e7: v8e7 = SUB v8e6, v8dd(0x1)
    0x8e9: v8e9 = NOT v8e7
    0x8eb: v8eb = MLOAD v8dc_0
    0x8ec: v8ec = AND v8eb, v8e9
    0x8ef: v8ef = MLOAD v8dc_1
    0x8f0: v8f0 = AND v8ef, v8e7
    0x8f1: v8f1 = OR v8f0, v8ec
    0x8f4: MSTORE v8dc_1, v8f1
    0x8fb: v8fb = ADD v8b3, v8af
    0x8fe: v8fe(0x40) = CONST 
    0x903: v903 = MLOAD v8fe(0x40)
    0x907: v907 = SUB v8fb, v903
    0x909: v909 = SHA3 v903, v907
    0x90a: v90a = EQ v909, v8ab
    0x9562: v9562(0x90b) = CONST 
    0x9582: JUMP v9562(0x90b)

    Begin block 0x90b
    prev=[0x88d, 0x8dc], succ=[0x912, 0x916]
    =================================
    0x90b_0x0: v90b_0 = PHI v8a2, v90a
    0x90c: v90c = ISZERO v90b_0
    0x90d: v90d = ISZERO v90c
    0x90e: v90e(0x916) = CONST 
    0x911: JUMPI v90e(0x916), v90d

    Begin block 0x912
    prev=[0x90b], succ=[]
    =================================
    0x912: v912(0x0) = CONST 
    0x915: REVERT v912(0x0), v912(0x0)

    Begin block 0x916
    prev=[0x90b], succ=[0x95a, 0x29977]
    =================================
    0x918: v918(0x1) = CONST 
    0x91b: v91b = SLOAD v918(0x1)
    0x91c: v91c(0x0) = CONST 
    0x91f: SSTORE v918(0x1), v91c(0x0)
    0x920: v920(0x5) = CONST 
    0x923: v923 = SLOAD v920(0x5)
    0x924: v924(0xff) = CONST 
    0x926: v926(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v924(0xff)
    0x927: v927 = AND v926(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v923
    0x92a: v92a = OR v918(0x1), v927
    0x92d: SSTORE v920(0x5), v92a
    0x92e: v92e(0x1) = CONST 
    0x930: v930(0xa0) = CONST 
    0x932: v932(0x2) = CONST 
    0x934: v934(0x10000000000000000000000000000000000000000) = EXP v932(0x2), v930(0xa0)
    0x935: v935(0xffffffffffffffffffffffffffffffffffffffff) = SUB v934(0x10000000000000000000000000000000000000000), v92e(0x1)
    0x936: v936 = CALLER 
    0x937: v937 = AND v936, v935(0xffffffffffffffffffffffffffffffffffffffff)
    0x939: v939 = ISZERO v91b
    0x93a: v93a(0x8fc) = CONST 
    0x93d: v93d = MUL v93a(0x8fc), v939
    0x93f: v93f(0x40) = CONST 
    0x941: v941 = MLOAD v93f(0x40)
    0x942: v942(0x0) = CONST 
    0x944: v944(0x40) = CONST 
    0x946: v946 = MLOAD v944(0x40)
    0x949: v949 = SUB v941, v946
    0x94e: v94e = CALL v93d, v937, v91b, v946, v949, v946, v942(0x0)
    0x954: v954 = ISZERO v94e
    0x955: v955 = ISZERO v954
    0x956: v956(0x29977) = CONST 
    0x959: JUMPI v956(0x29977), v955

    Begin block 0x95a
    prev=[0x916], succ=[]
    =================================
    0x95a: v95a(0x0) = CONST 
    0x95d: REVERT v95a(0x0), v95a(0x0)

    Begin block 0x29977
    prev=[0x916], succ=[]
    =================================
    0x2997a: RETURNPRIVATE v88darg1

}

