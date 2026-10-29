// ---- Gigahorse recovered facts ----
// Contract: b05_contract_194
// Public functions (27):
//   INITIAL_SUPPLY()  [0x2ff2e9dc]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   burnFrom(address,uint256)  [0x79cc6790]
//   changePrice(uint256)  [0xa2b40d19]
//   collectedEthers()  [0x200b10d]
//   collectedTokens()  [0x787e9137]
//   decreaseApproval(address,uint256)  [0x66188463]
//   fallback()  [0x00000000]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   isFinished()  [0x7b352962]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   price()  [0xa035b1fe]
//   startTime()  [0x78e97925]
//   stop()  [0x7da68f5]
//   symbol()  [0x95d89b41]
//   tokenOwner()  [0xa3e67610]
//   tokensSold()  [0x518ab2a8]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   weiRaised()  [0x4042b66f]
//   withdraw()  [0x3ccfd60b]
// Storage (12 entries):
//   slot 0x0, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x1, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x1]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0xa_0_0]
//   slot 0xcaeca7ca587cea9299dbd600331107887518175f7851162f2f92fabb06a9efd8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xcaeca7ca587cea9299dbd600331107887518175f7851162f2f92fabb06a9efd8]
// Access-guarded functions (5):
//   changePrice(uint256) guarded by stor0x3_0_19 [owner/access-guarded]
//   decreaseApproval(address,uint256) guarded by 0x2
//   fallback() guarded by 0x0
//   fallback() guarded by 0x2
//   transfer(address,uint256) guarded by 0x0
//   transferFrom(address,address,uint256) guarded by 0x2
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x2dafc]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x1ccfc: v1ccfc(0x2dafc) = CONST 
    0x1cd1c: JUMPI v1ccfc(0x2dafc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0xd1]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x787e9137) = CONST 
    0x19: v19 = GT v14(0x787e9137), v12
    0x1a: v1a(0xd1) = CONST 
    0x1d: JUMPI v1a(0xd1), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x8a]
    =================================
    0x1f: v1f(0xa035b1fe) = CONST 
    0x24: v24 = GT v1f(0xa035b1fe), v12
    0x25: v25(0x8a) = CONST 
    0x28: JUMPI v25(0x8a), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x64]
    =================================
    0x2a: v2a(0xa9059cbb) = CONST 
    0x2f: v2f = GT v2a(0xa9059cbb), v12
    0x30: v30(0x64) = CONST 
    0x33: JUMPI v30(0x64), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x3c0fc]
    =================================
    0x35: v35(0xa9059cbb) = CONST 
    0x3a: v3a = EQ v35(0xa9059cbb), v12
    0x1d6fc: v1d6fc(0x3c0fc) = CONST 
    0x1d71c: JUMPI v1d6fc(0x3c0fc), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x3cafc]
    =================================
    0x40: v40(0xd73dd623) = CONST 
    0x45: v45 = EQ v40(0xd73dd623), v12
    0x1e0fc: v1e0fc(0x3cafc) = CONST 
    0x1e11c: JUMPI v1e0fc(0x3cafc), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x3d4fc]
    =================================
    0x4b: v4b(0xdd62ed3e) = CONST 
    0x50: v50 = EQ v4b(0xdd62ed3e), v12
    0x1eafc: v1eafc(0x3d4fc) = CONST 
    0x1eb1c: JUMPI v1eafc(0x3d4fc), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x3defc]
    =================================
    0x56: v56(0xf2fde38b) = CONST 
    0x5b: v5b = EQ v56(0xf2fde38b), v12
    0x1f4fc: v1f4fc(0x3defc) = CONST 
    0x1f51c: JUMPI v1f4fc(0x3defc), v5b

    Begin block 0x60
    prev=[0x55], succ=[]
    =================================
    0x60: v60(0x181) = CONST 
    0x63: JUMP v60(0x181)

    Begin block 0x3defc
    prev=[0x55], succ=[]
    =================================
    0x3df1c: v3df1c(0x619) = CONST 
    0x3df3c: CALLPRIVATE v3df1c(0x619)

    Begin block 0x3d4fc
    prev=[0x4a], succ=[]
    =================================
    0x3d51c: v3d51c(0x5de) = CONST 
    0x3d53c: CALLPRIVATE v3d51c(0x5de)

    Begin block 0x3cafc
    prev=[0x3f], succ=[]
    =================================
    0x3cb1c: v3cb1c(0x5a5) = CONST 
    0x3cb3c: CALLPRIVATE v3cb1c(0x5a5)

    Begin block 0x3c0fc
    prev=[0x34], succ=[]
    =================================
    0x3c11c: v3c11c(0x56c) = CONST 
    0x3c13c: CALLPRIVATE v3c11c(0x56c)

    Begin block 0x64
    prev=[0x29], succ=[0x70, 0x3a2fc]
    =================================
    0x66: v66(0xa035b1fe) = CONST 
    0x6b: v6b = EQ v66(0xa035b1fe), v12
    0x1fefc: v1fefc(0x3a2fc) = CONST 
    0x1ff1c: JUMPI v1fefc(0x3a2fc), v6b

    Begin block 0x70
    prev=[0x64], succ=[0x7b, 0x3acfc]
    =================================
    0x71: v71(0xa2b40d19) = CONST 
    0x76: v76 = EQ v71(0xa2b40d19), v12
    0x208fc: v208fc(0x3acfc) = CONST 
    0x2091c: JUMPI v208fc(0x3acfc), v76

    Begin block 0x7b
    prev=[0x70], succ=[0x86, 0x3b6fc]
    =================================
    0x7c: v7c(0xa3e67610) = CONST 
    0x81: v81 = EQ v7c(0xa3e67610), v12
    0x212fc: v212fc(0x3b6fc) = CONST 
    0x2131c: JUMPI v212fc(0x3b6fc), v81

    Begin block 0x86
    prev=[0x7b], succ=[]
    =================================
    0x86: v86(0x181) = CONST 
    0x89: JUMP v86(0x181)

    Begin block 0x3b6fc
    prev=[0x7b], succ=[]
    =================================
    0x3b71c: v3b71c(0x557) = CONST 
    0x3b73c: CALLPRIVATE v3b71c(0x557)

    Begin block 0x3acfc
    prev=[0x70], succ=[]
    =================================
    0x3ad1c: v3ad1c(0x52d) = CONST 
    0x3ad3c: CALLPRIVATE v3ad1c(0x52d)

    Begin block 0x3a2fc
    prev=[0x64], succ=[]
    =================================
    0x3a31c: v3a31c(0x518) = CONST 
    0x3a33c: CALLPRIVATE v3a31c(0x518)

    Begin block 0x8a
    prev=[0x1e], succ=[0x96, 0x366fc]
    =================================
    0x8c: v8c(0x787e9137) = CONST 
    0x91: v91 = EQ v8c(0x787e9137), v12
    0x21cfc: v21cfc(0x366fc) = CONST 
    0x21d1c: JUMPI v21cfc(0x366fc), v91

    Begin block 0x96
    prev=[0x8a], succ=[0xa1, 0x370fc]
    =================================
    0x97: v97(0x78e97925) = CONST 
    0x9c: v9c = EQ v97(0x78e97925), v12
    0x226fc: v226fc(0x370fc) = CONST 
    0x2271c: JUMPI v226fc(0x370fc), v9c

    Begin block 0xa1
    prev=[0x96], succ=[0xac, 0x37afc]
    =================================
    0xa2: va2(0x79cc6790) = CONST 
    0xa7: va7 = EQ va2(0x79cc6790), v12
    0x230fc: v230fc(0x37afc) = CONST 
    0x2311c: JUMPI v230fc(0x37afc), va7

    Begin block 0xac
    prev=[0xa1], succ=[0xb7, 0x384fc]
    =================================
    0xad: vad(0x7b352962) = CONST 
    0xb2: vb2 = EQ vad(0x7b352962), v12
    0x23afc: v23afc(0x384fc) = CONST 
    0x23b1c: JUMPI v23afc(0x384fc), vb2

    Begin block 0xb7
    prev=[0xac], succ=[0xc2, 0x38efc]
    =================================
    0xb8: vb8(0x8da5cb5b) = CONST 
    0xbd: vbd = EQ vb8(0x8da5cb5b), v12
    0x244fc: v244fc(0x38efc) = CONST 
    0x2451c: JUMPI v244fc(0x38efc), vbd

    Begin block 0xc2
    prev=[0xb7], succ=[0xcd, 0x398fc]
    =================================
    0xc3: vc3(0x95d89b41) = CONST 
    0xc8: vc8 = EQ vc3(0x95d89b41), v12
    0x24efc: v24efc(0x398fc) = CONST 
    0x24f1c: JUMPI v24efc(0x398fc), vc8

    Begin block 0xcd
    prev=[0xc2], succ=[]
    =================================
    0xcd: vcd(0x181) = CONST 
    0xd0: JUMP vcd(0x181)

    Begin block 0x398fc
    prev=[0xc2], succ=[]
    =================================
    0x3991c: v3991c(0x503) = CONST 
    0x3993c: CALLPRIVATE v3991c(0x503)

    Begin block 0x38efc
    prev=[0xb7], succ=[]
    =================================
    0x38f1c: v38f1c(0x4d2) = CONST 
    0x38f3c: CALLPRIVATE v38f1c(0x4d2)

    Begin block 0x384fc
    prev=[0xac], succ=[]
    =================================
    0x3851c: v3851c(0x4bd) = CONST 
    0x3853c: CALLPRIVATE v3851c(0x4bd)

    Begin block 0x37afc
    prev=[0xa1], succ=[]
    =================================
    0x37b1c: v37b1c(0x484) = CONST 
    0x37b3c: CALLPRIVATE v37b1c(0x484)

    Begin block 0x370fc
    prev=[0x96], succ=[]
    =================================
    0x3711c: v3711c(0x46f) = CONST 
    0x3713c: CALLPRIVATE v3711c(0x46f)

    Begin block 0x366fc
    prev=[0x8a], succ=[]
    =================================
    0x3671c: v3671c(0x45a) = CONST 
    0x3673c: CALLPRIVATE v3671c(0x45a)

    Begin block 0xd1
    prev=[0xd], succ=[0xdd, 0x13e]
    =================================
    0xd3: vd3(0x2ff2e9dc) = CONST 
    0xd8: vd8 = GT vd3(0x2ff2e9dc), v12
    0xd9: vd9(0x13e) = CONST 
    0xdc: JUMPI vd9(0x13e), vd8

    Begin block 0xdd
    prev=[0xd1], succ=[0xe8, 0x118]
    =================================
    0xde: vde(0x42966c68) = CONST 
    0xe3: ve3 = GT vde(0x42966c68), v12
    0xe4: ve4(0x118) = CONST 
    0xe7: JUMPI ve4(0x118), ve3

    Begin block 0xe8
    prev=[0xdd], succ=[0xf3, 0x33efc]
    =================================
    0xe9: ve9(0x42966c68) = CONST 
    0xee: vee = EQ ve9(0x42966c68), v12
    0x258fc: v258fc(0x33efc) = CONST 
    0x2591c: JUMPI v258fc(0x33efc), vee

    Begin block 0xf3
    prev=[0xe8], succ=[0xfe, 0x348fc]
    =================================
    0xf4: vf4(0x518ab2a8) = CONST 
    0xf9: vf9 = EQ vf4(0x518ab2a8), v12
    0x262fc: v262fc(0x348fc) = CONST 
    0x2631c: JUMPI v262fc(0x348fc), vf9

    Begin block 0xfe
    prev=[0xf3], succ=[0x109, 0x352fc]
    =================================
    0xff: vff(0x66188463) = CONST 
    0x104: v104 = EQ vff(0x66188463), v12
    0x26cfc: v26cfc(0x352fc) = CONST 
    0x26d1c: JUMPI v26cfc(0x352fc), v104

    Begin block 0x109
    prev=[0xfe], succ=[0x114, 0x35cfc]
    =================================
    0x10a: v10a(0x70a08231) = CONST 
    0x10f: v10f = EQ v10a(0x70a08231), v12
    0x276fc: v276fc(0x35cfc) = CONST 
    0x2771c: JUMPI v276fc(0x35cfc), v10f

    Begin block 0x114
    prev=[0x109], succ=[]
    =================================
    0x114: v114(0x181) = CONST 
    0x117: JUMP v114(0x181)

    Begin block 0x35cfc
    prev=[0x109], succ=[]
    =================================
    0x35d1c: v35d1c(0x427) = CONST 
    0x35d3c: CALLPRIVATE v35d1c(0x427)

    Begin block 0x352fc
    prev=[0xfe], succ=[]
    =================================
    0x3531c: v3531c(0x3ee) = CONST 
    0x3533c: CALLPRIVATE v3531c(0x3ee)

    Begin block 0x348fc
    prev=[0xf3], succ=[]
    =================================
    0x3491c: v3491c(0x3d9) = CONST 
    0x3493c: CALLPRIVATE v3491c(0x3d9)

    Begin block 0x33efc
    prev=[0xe8], succ=[]
    =================================
    0x33f1c: v33f1c(0x3ad) = CONST 
    0x33f3c: CALLPRIVATE v33f1c(0x3ad)

    Begin block 0x118
    prev=[0xdd], succ=[0x124, 0x320fc]
    =================================
    0x11a: v11a(0x2ff2e9dc) = CONST 
    0x11f: v11f = EQ v11a(0x2ff2e9dc), v12
    0x280fc: v280fc(0x320fc) = CONST 
    0x2811c: JUMPI v280fc(0x320fc), v11f

    Begin block 0x124
    prev=[0x118], succ=[0x12f, 0x32afc]
    =================================
    0x125: v125(0x3ccfd60b) = CONST 
    0x12a: v12a = EQ v125(0x3ccfd60b), v12
    0x28afc: v28afc(0x32afc) = CONST 
    0x28b1c: JUMPI v28afc(0x32afc), v12a

    Begin block 0x12f
    prev=[0x124], succ=[0x13a, 0x334fc]
    =================================
    0x130: v130(0x4042b66f) = CONST 
    0x135: v135 = EQ v130(0x4042b66f), v12
    0x294fc: v294fc(0x334fc) = CONST 
    0x2951c: JUMPI v294fc(0x334fc), v135

    Begin block 0x13a
    prev=[0x12f], succ=[]
    =================================
    0x13a: v13a(0x181) = CONST 
    0x13d: JUMP v13a(0x181)

    Begin block 0x334fc
    prev=[0x12f], succ=[]
    =================================
    0x3351c: v3351c(0x398) = CONST 
    0x3353c: CALLPRIVATE v3351c(0x398)

    Begin block 0x32afc
    prev=[0x124], succ=[]
    =================================
    0x32b1c: v32b1c(0x383) = CONST 
    0x32b3c: CALLPRIVATE v32b1c(0x383)

    Begin block 0x320fc
    prev=[0x118], succ=[]
    =================================
    0x3211c: v3211c(0x36e) = CONST 
    0x3213c: CALLPRIVATE v3211c(0x36e)

    Begin block 0x13e
    prev=[0xd1], succ=[0x14a, 0x2e4fc]
    =================================
    0x140: v140(0x200b10d) = CONST 
    0x145: v145 = EQ v140(0x200b10d), v12
    0x29efc: v29efc(0x2e4fc) = CONST 
    0x29f1c: JUMPI v29efc(0x2e4fc), v145

    Begin block 0x14a
    prev=[0x13e], succ=[0x155, 0x2eefc]
    =================================
    0x14b: v14b(0x6fdde03) = CONST 
    0x150: v150 = EQ v14b(0x6fdde03), v12
    0x2a8fc: v2a8fc(0x2eefc) = CONST 
    0x2a91c: JUMPI v2a8fc(0x2eefc), v150

    Begin block 0x155
    prev=[0x14a], succ=[0x160, 0x2f8fc]
    =================================
    0x156: v156(0x7da68f5) = CONST 
    0x15b: v15b = EQ v156(0x7da68f5), v12
    0x2b2fc: v2b2fc(0x2f8fc) = CONST 
    0x2b31c: JUMPI v2b2fc(0x2f8fc), v15b

    Begin block 0x160
    prev=[0x155], succ=[0x16b, 0x302fc]
    =================================
    0x161: v161(0x95ea7b3) = CONST 
    0x166: v166 = EQ v161(0x95ea7b3), v12
    0x2bcfc: v2bcfc(0x302fc) = CONST 
    0x2bd1c: JUMPI v2bcfc(0x302fc), v166

    Begin block 0x16b
    prev=[0x160], succ=[0x176, 0x30cfc]
    =================================
    0x16c: v16c(0x18160ddd) = CONST 
    0x171: v171 = EQ v16c(0x18160ddd), v12
    0x2c6fc: v2c6fc(0x30cfc) = CONST 
    0x2c71c: JUMPI v2c6fc(0x30cfc), v171

    Begin block 0x176
    prev=[0x16b], succ=[0x2dafc, 0x316fc]
    =================================
    0x177: v177(0x23b872dd) = CONST 
    0x17c: v17c = EQ v177(0x23b872dd), v12
    0x2d0fc: v2d0fc(0x316fc) = CONST 
    0x2d11c: JUMPI v2d0fc(0x316fc), v17c

    Begin block 0x2dafc
    prev=[0x0, 0x176], succ=[]
    =================================
    0x2db1c: v2db1c(0x181) = CONST 
    0x2db3c: CALLPRIVATE v2db1c(0x181)

    Begin block 0x316fc
    prev=[0x176], succ=[]
    =================================
    0x3171c: v3171c(0x32b) = CONST 
    0x3173c: CALLPRIVATE v3171c(0x32b)

    Begin block 0x30cfc
    prev=[0x16b], succ=[]
    =================================
    0x30d1c: v30d1c(0x316) = CONST 
    0x30d3c: CALLPRIVATE v30d1c(0x316)

    Begin block 0x302fc
    prev=[0x160], succ=[]
    =================================
    0x3031c: v3031c(0x2dd) = CONST 
    0x3033c: CALLPRIVATE v3031c(0x2dd)

    Begin block 0x2f8fc
    prev=[0x155], succ=[]
    =================================
    0x2f91c: v2f91c(0x2b4) = CONST 
    0x2f93c: CALLPRIVATE v2f91c(0x2b4)

    Begin block 0x2eefc
    prev=[0x14a], succ=[]
    =================================
    0x2ef1c: v2ef1c(0x22a) = CONST 
    0x2ef3c: CALLPRIVATE v2ef1c(0x22a)

    Begin block 0x2e4fc
    prev=[0x13e], succ=[]
    =================================
    0x2e51c: v2e51c(0x203) = CONST 
    0x2e53c: CALLPRIVATE v2e51c(0x203)

}

function fallback()() public {
    Begin block 0x181
    prev=[], succ=[0x18d, 0x18e]
    =================================
    0x182: v182(0x7) = CONST 
    0x184: v184 = SLOAD v182(0x7)
    0x186: v186 = TIMESTAMP 
    0x187: v187 = LT v186, v184
    0x188: v188 = ISZERO v187
    0x189: v189(0x18e) = CONST 
    0x18c: JUMPI v189(0x18e), v188

    Begin block 0x18d
    prev=[0x181], succ=[]
    =================================
    0x18d: THROW 

    Begin block 0x18e
    prev=[0x181], succ=[0x19a, 0x19b]
    =================================
    0x18f: v18f(0xa) = CONST 
    0x191: v191 = SLOAD v18f(0xa)
    0x192: v192(0xff) = CONST 
    0x194: v194 = AND v192(0xff), v191
    0x195: v195 = ISZERO v194
    0x196: v196(0x19b) = CONST 
    0x199: JUMPI v196(0x19b), v195

    Begin block 0x19a
    prev=[0x18e], succ=[]
    =================================
    0x19a: THROW 

    Begin block 0x19b
    prev=[0x18e], succ=[0x1b3]
    =================================
    0x19c: v19c = CALLVALUE 
    0x19d: v19d(0x0) = CONST 
    0x19f: v19f(0x1b3) = CONST 
    0x1a2: v1a2(0x4) = CONST 
    0x1a4: v1a4 = SLOAD v1a2(0x4)
    0x1a6: v1a6(0x64c) = CONST 
    0x1ac: v1ac(0xffffffff) = CONST 
    0x1b1: v1b1(0x64c) = AND v1ac(0xffffffff), v1a6(0x64c)
    0x1b2: v1b2_0 = CALLPRIVATE v1b1(0x64c), v1a4, v19c, v19f(0x1b3)

    Begin block 0x1b3
    prev=[0x19b], succ=[0x1cf]
    =================================
    0x1b6: v1b6(0x0) = CONST 
    0x1b8: v1b8(0x1de) = CONST 
    0x1bb: v1bb(0x1cf) = CONST 
    0x1bf: v1bf(0x9) = CONST 
    0x1c1: v1c1 = SLOAD v1bf(0x9)
    0x1c2: v1c2(0x65f) = CONST 
    0x1c8: v1c8(0xffffffff) = CONST 
    0x1cd: v1cd(0x65f) = AND v1c8(0xffffffff), v1c2(0x65f)
    0x1ce: v1ce_0 = CALLPRIVATE v1cd(0x65f), v1b2_0, v1c1, v1bb(0x1cf)

    Begin block 0x1cf
    prev=[0x1b3], succ=[0x1de]
    =================================
    0x1d0: v1d0(0x1) = CONST 
    0x1d2: v1d2 = SLOAD v1d0(0x1)
    0x1d4: v1d4(0xffffffff) = CONST 
    0x1d9: v1d9(0x672) = CONST 
    0x1dc: v1dc(0x672) = AND v1d9(0x672), v1d4(0xffffffff)
    0x1dd: v1dd_0 = CALLPRIVATE v1dc(0x672), v1ce_0, v1d2, v1b8(0x1de)

    Begin block 0x1de
    prev=[0x1cf], succ=[0x1e5, 0x1e6]
    =================================
    0x1df: v1df = LT v1dd_0, v1b6(0x0)
    0x1e0: v1e0 = ISZERO v1df
    0x1e1: v1e1(0x1e6) = CONST 
    0x1e4: JUMPI v1e1(0x1e6), v1e0

    Begin block 0x1e5
    prev=[0x1de], succ=[]
    =================================
    0x1e5: THROW 

    Begin block 0x1e6
    prev=[0x1de], succ=[0x1f2, 0x1f3]
    =================================
    0x1e7: v1e7 = CALLVALUE 
    0x1e8: v1e8(0x4) = CONST 
    0x1ea: v1ea = SLOAD v1e8(0x4)
    0x1ec: v1ec = LT v1e7, v1ea
    0x1ed: v1ed = ISZERO v1ec
    0x1ee: v1ee(0x1f3) = CONST 
    0x1f1: JUMPI v1ee(0x1f3), v1ed

    Begin block 0x1f2
    prev=[0x1e6], succ=[]
    =================================
    0x1f2: THROW 

    Begin block 0x1f3
    prev=[0x1e6], succ=[0x684]
    =================================
    0x1f4: v1f4(0x1fd) = CONST 
    0x1f7: v1f7 = CALLVALUE 
    0x1f8: v1f8 = CALLER 
    0x1f9: v1f9(0x684) = CONST 
    0x1fc: JUMP v1f9(0x684)

    Begin block 0x684
    prev=[0x1f3], succ=[0x69b]
    =================================
    0x685: v685(0x0) = CONST 
    0x687: v687(0x69b) = CONST 
    0x68a: v68a(0x4) = CONST 
    0x68c: v68c = SLOAD v68a(0x4)
    0x68e: v68e(0x64c) = CONST 
    0x694: v694(0xffffffff) = CONST 
    0x699: v699(0x64c) = AND v694(0xffffffff), v68e(0x64c)
    0x69a: v69a_0 = CALLPRIVATE v699(0x64c), v68c, v1f7, v687(0x69b)

    Begin block 0x69b
    prev=[0x684], succ=[0x6ed]
    =================================
    0x69c: v69c(0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02) = CONST 
    0x6b1: v6b1(0x0) = CONST 
    0x6b5: MSTORE v6b1(0x0), v69c(0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02)
    0x6b6: v6b6(0x20) = CONST 
    0x6b8: MSTORE v6b6(0x20), v6b1(0x0)
    0x6b9: v6b9(0xcaeca7ca587cea9299dbd600331107887518175f7851162f2f92fabb06a9efd8) = CONST 
    0x6da: v6da = SLOAD v6b9(0xcaeca7ca587cea9299dbd600331107887518175f7851162f2f92fabb06a9efd8)
    0x6de: v6de(0x6ed) = CONST 
    0x6e3: v6e3(0xffffffff) = CONST 
    0x6e8: v6e8(0x672) = CONST 
    0x6eb: v6eb(0x672) = AND v6e8(0x672), v6e3(0xffffffff)
    0x6ec: v6ec_0 = CALLPRIVATE v6eb(0x672), v69a_0, v6da, v6de(0x6ed)

    Begin block 0x6ed
    prev=[0x69b], succ=[0x73a]
    =================================
    0x6ee: v6ee(0x0) = CONST 
    0x6f0: v6f0(0x20) = CONST 
    0x6f4: MSTORE v6f0(0x20), v6ee(0x0)
    0x6f5: v6f5(0xcaeca7ca587cea9299dbd600331107887518175f7851162f2f92fabb06a9efd8) = CONST 
    0x719: SSTORE v6f5(0xcaeca7ca587cea9299dbd600331107887518175f7851162f2f92fabb06a9efd8), v6ec_0
    0x71a: v71a(0x1) = CONST 
    0x71c: v71c(0x1) = CONST 
    0x71e: v71e(0xa0) = CONST 
    0x720: v720(0x10000000000000000000000000000000000000000) = SHL v71e(0xa0), v71c(0x1)
    0x721: v721(0xffffffffffffffffffffffffffffffffffffffff) = SUB v720(0x10000000000000000000000000000000000000000), v71a(0x1)
    0x723: v723 = AND v1f8, v721(0xffffffffffffffffffffffffffffffffffffffff)
    0x725: MSTORE v6ee(0x0), v723
    0x726: v726(0x40) = CONST 
    0x729: v729 = SHA3 v6ee(0x0), v726(0x40)
    0x72a: v72a = SLOAD v729
    0x72b: v72b(0x73a) = CONST 
    0x730: v730(0xffffffff) = CONST 
    0x735: v735(0x65f) = CONST 
    0x738: v738(0x65f) = AND v735(0x65f), v730(0xffffffff)
    0x739: v739_0 = CALLPRIVATE v738(0x65f), v69a_0, v72a, v72b(0x73a)

    Begin block 0x73a
    prev=[0x6ed], succ=[0x766]
    =================================
    0x73b: v73b(0x1) = CONST 
    0x73d: v73d(0x1) = CONST 
    0x73f: v73f(0xa0) = CONST 
    0x741: v741(0x10000000000000000000000000000000000000000) = SHL v73f(0xa0), v73d(0x1)
    0x742: v742(0xffffffffffffffffffffffffffffffffffffffff) = SUB v741(0x10000000000000000000000000000000000000000), v73b(0x1)
    0x744: v744 = AND v1f8, v742(0xffffffffffffffffffffffffffffffffffffffff)
    0x745: v745(0x0) = CONST 
    0x749: MSTORE v745(0x0), v744
    0x74a: v74a(0x20) = CONST 
    0x74e: MSTORE v74a(0x20), v745(0x0)
    0x74f: v74f(0x40) = CONST 
    0x752: v752 = SHA3 v745(0x0), v74f(0x40)
    0x753: SSTORE v752, v739_0
    0x754: v754(0x5) = CONST 
    0x756: v756 = SLOAD v754(0x5)
    0x757: v757(0x766) = CONST 
    0x75c: v75c(0xffffffff) = CONST 
    0x761: v761(0x65f) = CONST 
    0x764: v764(0x65f) = AND v761(0x65f), v75c(0xffffffff)
    0x765: v765_0 = CALLPRIVATE v764(0x65f), v69a_0, v756, v757(0x766)

    Begin block 0x766
    prev=[0x73a], succ=[0x77c]
    =================================
    0x767: v767(0x5) = CONST 
    0x769: SSTORE v767(0x5), v765_0
    0x76a: v76a(0x6) = CONST 
    0x76c: v76c = SLOAD v76a(0x6)
    0x76d: v76d(0x77c) = CONST 
    0x772: v772(0xffffffff) = CONST 
    0x777: v777(0x65f) = CONST 
    0x77a: v77a(0x65f) = AND v777(0x65f), v772(0xffffffff)
    0x77b: v77b_0 = CALLPRIVATE v77a(0x65f), v1f7, v76c, v76d(0x77c)

    Begin block 0x77c
    prev=[0x766], succ=[0x792]
    =================================
    0x77d: v77d(0x6) = CONST 
    0x77f: SSTORE v77d(0x6), v77b_0
    0x780: v780(0x8) = CONST 
    0x782: v782 = SLOAD v780(0x8)
    0x783: v783(0x792) = CONST 
    0x788: v788(0xffffffff) = CONST 
    0x78d: v78d(0x65f) = CONST 
    0x790: v790(0x65f) = AND v78d(0x65f), v788(0xffffffff)
    0x791: v791_0 = CALLPRIVATE v790(0x65f), v1f7, v782, v783(0x792)

    Begin block 0x792
    prev=[0x77c], succ=[0x7a8]
    =================================
    0x793: v793(0x8) = CONST 
    0x795: SSTORE v793(0x8), v791_0
    0x796: v796(0x9) = CONST 
    0x798: v798 = SLOAD v796(0x9)
    0x799: v799(0x7a8) = CONST 
    0x79e: v79e(0xffffffff) = CONST 
    0x7a3: v7a3(0x65f) = CONST 
    0x7a6: v7a6(0x65f) = AND v7a3(0x65f), v79e(0xffffffff)
    0x7a7: v7a7_0 = CALLPRIVATE v7a6(0x65f), v69a_0, v798, v799(0x7a8)

    Begin block 0x7a8
    prev=[0x792], succ=[0x1fd]
    =================================
    0x7a9: v7a9(0x9) = CONST 
    0x7ab: SSTORE v7a9(0x9), v7a7_0
    0x7ac: v7ac(0x40) = CONST 
    0x7af: v7af = MLOAD v7ac(0x40)
    0x7b2: MSTORE v7af, v69a_0
    0x7b4: v7b4 = MLOAD v7ac(0x40)
    0x7b5: v7b5(0x1) = CONST 
    0x7b7: v7b7(0x1) = CONST 
    0x7b9: v7b9(0xa0) = CONST 
    0x7bb: v7bb(0x10000000000000000000000000000000000000000) = SHL v7b9(0xa0), v7b7(0x1)
    0x7bc: v7bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7bb(0x10000000000000000000000000000000000000000), v7b5(0x1)
    0x7be: v7be = AND v1f8, v7bc(0xffffffffffffffffffffffffffffffffffffffff)
    0x7c0: v7c0(0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02) = CONST 
    0x7d6: v7d6(0x0) = CONST 
    0x7d9: v7d9 = MLOAD v7d6(0x0)
    0x7da: v7da(0x20) = CONST 
    0x7dc: v7dc(0xfc2) = CONST 
    0x7e4: MSTORE v7d6(0x0), v7d9
    0x7e8: v7e8 = SUB v7af, v7b4
    0x7e9: v7e9(0x20) = CONST 
    0x7eb: v7eb = ADD v7e9(0x20), v7e8
    0x7ed: LOG3 v7b4, v7eb, v3f31c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v7c0(0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02), v7be
    0x7f1: JUMP v1f4(0x1fd)
    0x3f31c: v3f31c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1fd
    prev=[0x7a8], succ=[]
    =================================
    0x202: STOP 

}

function collectedEthers()() public {
    Begin block 0x203
    prev=[], succ=[0x20b, 0x20f]
    =================================
    0x204: v204 = CALLVALUE 
    0x206: v206 = ISZERO v204
    0x207: v207(0x20f) = CONST 
    0x20a: JUMPI v207(0x20f), v206

    Begin block 0x20b
    prev=[0x203], succ=[]
    =================================
    0x20b: v20b(0x0) = CONST 
    0x20e: REVERT v20b(0x0), v20b(0x0)

    Begin block 0x20f
    prev=[0x203], succ=[0x7f2]
    =================================
    0x211: v211(0xa4f4) = CONST 
    0x214: v214(0x7f2) = CONST 
    0x217: JUMP v214(0x7f2)

    Begin block 0x7f2
    prev=[0x20f], succ=[0xa4f4]
    =================================
    0x7f3: v7f3(0x6) = CONST 
    0x7f5: v7f5 = SLOAD v7f3(0x6)
    0x7f7: JUMP v211(0xa4f4)

    Begin block 0xa4f4
    prev=[0x7f2], succ=[]
    =================================
    0xa4f5: va4f5(0x40) = CONST 
    0xa4f8: va4f8 = MLOAD va4f5(0x40)
    0xa4fb: MSTORE va4f8, v7f5
    0xa4fc: va4fc = MLOAD va4f5(0x40)
    0xa500: va500 = SUB va4f8, va4fc
    0xa501: va501(0x20) = CONST 
    0xa503: va503 = ADD va501(0x20), va500
    0xa505: RETURN va4fc, va503

}

function name()() public {
    Begin block 0x22a
    prev=[], succ=[0x232, 0x236]
    =================================
    0x22b: v22b = CALLVALUE 
    0x22d: v22d = ISZERO v22b
    0x22e: v22e(0x236) = CONST 
    0x231: JUMPI v22e(0x236), v22d

    Begin block 0x232
    prev=[0x22a], succ=[]
    =================================
    0x232: v232(0x0) = CONST 
    0x235: REVERT v232(0x0), v232(0x0)

    Begin block 0x236
    prev=[0x22a], succ=[0x7f8]
    =================================
    0x238: v238(0xa525) = CONST 
    0x23b: v23b(0x7f8) = CONST 
    0x23e: JUMP v23b(0x7f8)

    Begin block 0x7f8
    prev=[0x236], succ=[0xa525]
    =================================
    0x7f9: v7f9(0x40) = CONST 
    0x7fb: v7fb = MLOAD v7f9(0x40)
    0x7fd: v7fd(0x40) = CONST 
    0x7ff: v7ff = ADD v7fd(0x40), v7fb
    0x800: v800(0x40) = CONST 
    0x802: MSTORE v800(0x40), v7ff
    0x804: v804(0x8) = CONST 
    0x807: MSTORE v7fb, v804(0x8)
    0x808: v808(0x20) = CONST 
    0x80a: v80a = ADD v808(0x20), v7fb
    0x80b: v80b(0x434f494e444f4753) = CONST 
    0x814: v814(0xc0) = CONST 
    0x816: v816(0x434f494e444f4753000000000000000000000000000000000000000000000000) = SHL v814(0xc0), v80b(0x434f494e444f4753)
    0x818: MSTORE v80a, v816(0x434f494e444f4753000000000000000000000000000000000000000000000000)
    0x81b: JUMP v238(0xa525)

    Begin block 0xa525
    prev=[0x7f8], succ=[0x2610x22a]
    =================================
    0xa526: va526(0x40) = CONST 
    0xa529: va529 = MLOAD va526(0x40)
    0xa52a: va52a(0x20) = CONST 
    0xa52e: MSTORE va529, va52a(0x20)
    0xa530: va530 = MLOAD v7fb
    0xa533: va533 = ADD va529, va52a(0x20)
    0xa534: MSTORE va533, va530
    0xa536: va536 = MLOAD v7fb
    0xa53d: va53d = ADD va529, va526(0x40)
    0xa540: va540 = ADD v7fb, va52a(0x20)
    0xa545: va545(0x0) = CONST 
    0xc330: vc330(0x261) = CONST 
    0xc350: JUMP vc330(0x261)

    Begin block 0x2610x22a
    prev=[0xa525, 0x26a0x22a], succ=[0x2790x22a, 0x26a0x22a]
    =================================
    0x2610x22a_0x0: v26122a_0 = PHI va545(0x0), v22a274
    0x2640x22a: v22a264 = LT v26122a_0, va536
    0x2650x22a: v22a265 = ISZERO v22a264
    0x2660x22a: v22a266(0x279) = CONST 
    0x2690x22a: JUMPI v22a266(0x279), v22a265

    Begin block 0x2790x22a
    prev=[0x2610x22a], succ=[0x28d0x22a, 0x2a60x22a]
    =================================
    0x2820x22a: v22a282 = ADD va536, va53d
    0x2840x22a: v22a284(0x1f) = CONST 
    0x2860x22a: v22a286 = AND v22a284(0x1f), va536
    0x2880x22a: v22a288 = ISZERO v22a286
    0x2890x22a: v22a289(0x2a6) = CONST 
    0x28c0x22a: JUMPI v22a289(0x2a6), v22a288

    Begin block 0x28d0x22a
    prev=[0x2790x22a], succ=[0x2a60x22a]
    =================================
    0x28f0x22a: v22a28f = SUB v22a282, v22a286
    0x2910x22a: v22a291 = MLOAD v22a28f
    0x2920x22a: v22a292(0x1) = CONST 
    0x2950x22a: v22a295(0x20) = CONST 
    0x2970x22a: v22a297 = SUB v22a295(0x20), v22a286
    0x2980x22a: v22a298(0x100) = CONST 
    0x29b0x22a: v22a29b = EXP v22a298(0x100), v22a297
    0x29c0x22a: v22a29c = SUB v22a29b, v22a292(0x1)
    0x29d0x22a: v22a29d = NOT v22a29c
    0x29e0x22a: v22a29e = AND v22a29d, v22a291
    0x2a00x22a: MSTORE v22a28f, v22a29e
    0x2a10x22a: v22a2a1(0x20) = CONST 
    0x2a30x22a: v22a2a3 = ADD v22a2a1(0x20), v22a28f
    0x2a4a0x22a: v22a2a4a(0x2a6) = CONST 
    0x2a6a0x22a: JUMP v22a2a4a(0x2a6)

    Begin block 0x2a60x22a
    prev=[0x2790x22a, 0x28d0x22a], succ=[]
    =================================
    0x2a60x22a_0x1: v2a622a_1 = PHI v22a282, v22a2a3
    0x2ac0x22a: v22a2ac(0x40) = CONST 
    0x2ae0x22a: v22a2ae = MLOAD v22a2ac(0x40)
    0x2b10x22a: v22a2b1 = SUB v2a622a_1, v22a2ae
    0x2b30x22a: RETURN v22a2ae, v22a2b1

    Begin block 0x26a0x22a
    prev=[0x2610x22a], succ=[0x2610x22a]
    =================================
    0x26a0x22a_0x0: v26a22a_0 = PHI va545(0x0), v22a274
    0x26c0x22a: v22a26c = ADD v26a22a_0, va540
    0x26d0x22a: v22a26d = MLOAD v22a26c
    0x2700x22a: v22a270 = ADD v26a22a_0, va53d
    0x2710x22a: MSTORE v22a270, v22a26d
    0x2720x22a: v22a272(0x20) = CONST 
    0x2740x22a: v22a274 = ADD v22a272(0x20), v26a22a_0
    0x2750x22a: v22a275(0x261) = CONST 
    0x2780x22a: JUMP v22a275(0x261)

}

function stop()() public {
    Begin block 0x2b4
    prev=[], succ=[0x2bc, 0x2c0]
    =================================
    0x2b5: v2b5 = CALLVALUE 
    0x2b7: v2b7 = ISZERO v2b5
    0x2b8: v2b8(0x2c0) = CONST 
    0x2bb: JUMPI v2b8(0x2c0), v2b7

    Begin block 0x2bc
    prev=[0x2b4], succ=[]
    =================================
    0x2bc: v2bc(0x0) = CONST 
    0x2bf: REVERT v2bc(0x0), v2bc(0x0)

    Begin block 0x2c0
    prev=[0x2b4], succ=[0xc370]
    =================================
    0x2c2: v2c2(0xc370) = CONST 
    0x2c5: v2c5(0x81c) = CONST 
    0x2c8: v2c8_0 = CALLPRIVATE v2c5(0x81c), v2c2(0xc370)

    Begin block 0xc370
    prev=[0x2c0], succ=[]
    =================================
    0xc371: vc371(0x40) = CONST 
    0xc374: vc374 = MLOAD vc371(0x40)
    0xc376: vc376 = ISZERO v2c8_0
    0xc377: vc377 = ISZERO vc376
    0xc379: MSTORE vc374, vc377
    0xc37a: vc37a = MLOAD vc371(0x40)
    0xc37e: vc37e = SUB vc374, vc37a
    0xc37f: vc37f(0x20) = CONST 
    0xc381: vc381 = ADD vc37f(0x20), vc37e
    0xc383: RETURN vc37a, vc381

}

function approve(address,uint256)() public {
    Begin block 0x2dd
    prev=[], succ=[0x2e5, 0x2e9]
    =================================
    0x2de: v2de = CALLVALUE 
    0x2e0: v2e0 = ISZERO v2de
    0x2e1: v2e1(0x2e9) = CONST 
    0x2e4: JUMPI v2e1(0x2e9), v2e0

    Begin block 0x2e5
    prev=[0x2dd], succ=[]
    =================================
    0x2e5: v2e5(0x0) = CONST 
    0x2e8: REVERT v2e5(0x0), v2e5(0x0)

    Begin block 0x2e9
    prev=[0x2dd], succ=[0x2fc, 0x300]
    =================================
    0x2eb: v2eb(0xc3a3) = CONST 
    0x2ee: v2ee(0x4) = CONST 
    0x2f1: v2f1 = CALLDATASIZE 
    0x2f2: v2f2 = SUB v2f1, v2ee(0x4)
    0x2f3: v2f3(0x40) = CONST 
    0x2f6: v2f6 = LT v2f2, v2f3(0x40)
    0x2f7: v2f7 = ISZERO v2f6
    0x2f8: v2f8(0x300) = CONST 
    0x2fb: JUMPI v2f8(0x300), v2f7

    Begin block 0x2fc
    prev=[0x2e9], succ=[]
    =================================
    0x2fc: v2fc(0x0) = CONST 
    0x2ff: REVERT v2fc(0x0), v2fc(0x0)

    Begin block 0x300
    prev=[0x2e9], succ=[0x848]
    =================================
    0x302: v302(0x1) = CONST 
    0x304: v304(0x1) = CONST 
    0x306: v306(0xa0) = CONST 
    0x308: v308(0x10000000000000000000000000000000000000000) = SHL v306(0xa0), v304(0x1)
    0x309: v309(0xffffffffffffffffffffffffffffffffffffffff) = SUB v308(0x10000000000000000000000000000000000000000), v302(0x1)
    0x30b: v30b = CALLDATALOAD v2ee(0x4)
    0x30c: v30c = AND v30b, v309(0xffffffffffffffffffffffffffffffffffffffff)
    0x30e: v30e(0x20) = CONST 
    0x310: v310 = ADD v30e(0x20), v2ee(0x4)
    0x311: v311 = CALLDATALOAD v310
    0x312: v312(0x848) = CONST 
    0x315: JUMP v312(0x848)

    Begin block 0x848
    prev=[0x300], succ=[0xc3a3]
    =================================
    0x849: v849 = CALLER 
    0x84a: v84a(0x0) = CONST 
    0x84e: MSTORE v84a(0x0), v849
    0x84f: v84f(0x2) = CONST 
    0x851: v851(0x20) = CONST 
    0x855: MSTORE v851(0x20), v84f(0x2)
    0x856: v856(0x40) = CONST 
    0x85a: v85a = SHA3 v84a(0x0), v856(0x40)
    0x85b: v85b(0x1) = CONST 
    0x85d: v85d(0x1) = CONST 
    0x85f: v85f(0xa0) = CONST 
    0x861: v861(0x10000000000000000000000000000000000000000) = SHL v85f(0xa0), v85d(0x1)
    0x862: v862(0xffffffffffffffffffffffffffffffffffffffff) = SUB v861(0x10000000000000000000000000000000000000000), v85b(0x1)
    0x864: v864 = AND v30c, v862(0xffffffffffffffffffffffffffffffffffffffff)
    0x867: MSTORE v84a(0x0), v864
    0x86a: MSTORE v851(0x20), v85a
    0x86d: v86d = SHA3 v84a(0x0), v856(0x40)
    0x870: SSTORE v86d, v311
    0x872: v872 = MLOAD v856(0x40)
    0x875: MSTORE v872, v311
    0x877: v877 = MLOAD v856(0x40)
    0x87e: v87e(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x8a2: v8a2 = SUB v872, v877
    0x8a3: v8a3 = ADD v8a2, v851(0x20)
    0x8a5: LOG3 v877, v8a3, v87e(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v849, v864
    0x8a7: v8a7(0x1) = CONST 
    0x8ad: JUMP v2eb(0xc3a3)

    Begin block 0xc3a3
    prev=[0x848], succ=[]
    =================================
    0xc3a4: vc3a4(0x40) = CONST 
    0xc3a7: vc3a7 = MLOAD vc3a4(0x40)
    0xc3a9: vc3a9 = ISZERO v8a7(0x1)
    0xc3aa: vc3aa = ISZERO vc3a9
    0xc3ac: MSTORE vc3a7, vc3aa
    0xc3ad: vc3ad = MLOAD vc3a4(0x40)
    0xc3b1: vc3b1 = SUB vc3a7, vc3ad
    0xc3b2: vc3b2(0x20) = CONST 
    0xc3b4: vc3b4 = ADD vc3b2(0x20), vc3b1
    0xc3b6: RETURN vc3ad, vc3b4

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
    prev=[0x316], succ=[0x8ae]
    =================================
    0x324: v324(0xc3d6) = CONST 
    0x327: v327(0x8ae) = CONST 
    0x32a: JUMP v327(0x8ae)

    Begin block 0x8ae
    prev=[0x322], succ=[0xc3d6]
    =================================
    0x8af: v8af(0x1) = CONST 
    0x8b1: v8b1 = SLOAD v8af(0x1)
    0x8b3: JUMP v324(0xc3d6)

    Begin block 0xc3d6
    prev=[0x8ae], succ=[]
    =================================
    0xc3d7: vc3d7(0x40) = CONST 
    0xc3da: vc3da = MLOAD vc3d7(0x40)
    0xc3dd: MSTORE vc3da, v8b1
    0xc3de: vc3de = MLOAD vc3d7(0x40)
    0xc3e2: vc3e2 = SUB vc3da, vc3de
    0xc3e3: vc3e3(0x20) = CONST 
    0xc3e5: vc3e5 = ADD vc3e3(0x20), vc3e2
    0xc3e7: RETURN vc3de, vc3e5

}

function transferFrom(address,address,uint256)() public {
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
    0x339: v339(0xc407) = CONST 
    0x33c: v33c(0x4) = CONST 
    0x33f: v33f = CALLDATASIZE 
    0x340: v340 = SUB v33f, v33c(0x4)
    0x341: v341(0x60) = CONST 
    0x344: v344 = LT v340, v341(0x60)
    0x345: v345 = ISZERO v344
    0x346: v346(0x34e) = CONST 
    0x349: JUMPI v346(0x34e), v345

    Begin block 0x34a
    prev=[0x337], succ=[]
    =================================
    0x34a: v34a(0x0) = CONST 
    0x34d: REVERT v34a(0x0), v34a(0x0)

    Begin block 0x34e
    prev=[0x337], succ=[0x8b4]
    =================================
    0x350: v350(0x1) = CONST 
    0x352: v352(0x1) = CONST 
    0x354: v354(0xa0) = CONST 
    0x356: v356(0x10000000000000000000000000000000000000000) = SHL v354(0xa0), v352(0x1)
    0x357: v357(0xffffffffffffffffffffffffffffffffffffffff) = SUB v356(0x10000000000000000000000000000000000000000), v350(0x1)
    0x359: v359 = CALLDATALOAD v33c(0x4)
    0x35b: v35b = AND v357(0xffffffffffffffffffffffffffffffffffffffff), v359
    0x35d: v35d(0x20) = CONST 
    0x360: v360 = ADD v33c(0x4), v35d(0x20)
    0x361: v361 = CALLDATALOAD v360
    0x364: v364 = AND v357(0xffffffffffffffffffffffffffffffffffffffff), v361
    0x366: v366(0x40) = CONST 
    0x368: v368 = ADD v366(0x40), v33c(0x4)
    0x369: v369 = CALLDATALOAD v368
    0x36a: v36a(0x8b4) = CONST 
    0x36d: JUMP v36a(0x8b4)

    Begin block 0x8b4
    prev=[0x34e], succ=[0x8c5, 0x8c9]
    =================================
    0x8b5: v8b5(0x0) = CONST 
    0x8b7: v8b7(0x1) = CONST 
    0x8b9: v8b9(0x1) = CONST 
    0x8bb: v8bb(0xa0) = CONST 
    0x8bd: v8bd(0x10000000000000000000000000000000000000000) = SHL v8bb(0xa0), v8b9(0x1)
    0x8be: v8be(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8bd(0x10000000000000000000000000000000000000000), v8b7(0x1)
    0x8c0: v8c0 = AND v364, v8be(0xffffffffffffffffffffffffffffffffffffffff)
    0x8c1: v8c1(0x8c9) = CONST 
    0x8c4: JUMPI v8c1(0x8c9), v8c0

    Begin block 0x8c5
    prev=[0x8b4], succ=[]
    =================================
    0x8c5: v8c5(0x0) = CONST 
    0x8c8: REVERT v8c5(0x0), v8c5(0x0)

    Begin block 0x8c9
    prev=[0x8b4], succ=[0x8ec, 0x90b]
    =================================
    0x8ca: v8ca(0x1) = CONST 
    0x8cc: v8cc(0x1) = CONST 
    0x8ce: v8ce(0xa0) = CONST 
    0x8d0: v8d0(0x10000000000000000000000000000000000000000) = SHL v8ce(0xa0), v8cc(0x1)
    0x8d1: v8d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8d0(0x10000000000000000000000000000000000000000), v8ca(0x1)
    0x8d3: v8d3 = AND v35b, v8d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x8d4: v8d4(0x0) = CONST 
    0x8d8: MSTORE v8d4(0x0), v8d3
    0x8d9: v8d9(0x20) = CONST 
    0x8dd: MSTORE v8d9(0x20), v8d4(0x0)
    0x8de: v8de(0x40) = CONST 
    0x8e1: v8e1 = SHA3 v8d4(0x0), v8de(0x40)
    0x8e2: v8e2 = SLOAD v8e1
    0x8e4: v8e4 = GT v369, v8e2
    0x8e6: v8e6 = ISZERO v8e4
    0x8e8: v8e8(0x90b) = CONST 
    0x8eb: JUMPI v8e8(0x90b), v8e4

    Begin block 0x8ec
    prev=[0x8c9], succ=[0x90b]
    =================================
    0x8ed: v8ed(0x1) = CONST 
    0x8ef: v8ef(0x1) = CONST 
    0x8f1: v8f1(0xa0) = CONST 
    0x8f3: v8f3(0x10000000000000000000000000000000000000000) = SHL v8f1(0xa0), v8ef(0x1)
    0x8f4: v8f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8f3(0x10000000000000000000000000000000000000000), v8ed(0x1)
    0x8f6: v8f6 = AND v364, v8f4(0xffffffffffffffffffffffffffffffffffffffff)
    0x8f7: v8f7(0x0) = CONST 
    0x8fb: MSTORE v8f7(0x0), v8f6
    0x8fc: v8fc(0x20) = CONST 
    0x900: MSTORE v8fc(0x20), v8f7(0x0)
    0x901: v901(0x40) = CONST 
    0x904: v904 = SHA3 v8f7(0x0), v901(0x40)
    0x905: v905 = SLOAD v904
    0x908: v908 = ADD v905, v369
    0x909: v909 = LT v908, v905
    0x90a: v90a = ISZERO v909
    0x3e4a: v3e4a(0x90b) = CONST 
    0x3e6a: JUMP v3e4a(0x90b)

    Begin block 0x90b
    prev=[0x8c9, 0x8ec], succ=[0x910, 0x914]
    =================================
    0x90b_0x0: v90b_0 = PHI v8e6, v90a
    0x90c: v90c(0x914) = CONST 
    0x90f: JUMPI v90c(0x914), v90b_0

    Begin block 0x910
    prev=[0x90b], succ=[]
    =================================
    0x910: v910(0x0) = CONST 
    0x913: REVERT v910(0x0), v910(0x0)

    Begin block 0x914
    prev=[0x90b], succ=[0x940, 0x944]
    =================================
    0x915: v915(0x1) = CONST 
    0x917: v917(0x1) = CONST 
    0x919: v919(0xa0) = CONST 
    0x91b: v91b(0x10000000000000000000000000000000000000000) = SHL v919(0xa0), v917(0x1)
    0x91c: v91c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v91b(0x10000000000000000000000000000000000000000), v915(0x1)
    0x91e: v91e = AND v35b, v91c(0xffffffffffffffffffffffffffffffffffffffff)
    0x91f: v91f(0x0) = CONST 
    0x923: MSTORE v91f(0x0), v91e
    0x924: v924(0x2) = CONST 
    0x926: v926(0x20) = CONST 
    0x92a: MSTORE v926(0x20), v924(0x2)
    0x92b: v92b(0x40) = CONST 
    0x92f: v92f = SHA3 v91f(0x0), v92b(0x40)
    0x930: v930 = CALLER 
    0x932: MSTORE v91f(0x0), v930
    0x935: MSTORE v926(0x20), v92f
    0x937: v937 = SHA3 v91f(0x0), v92b(0x40)
    0x938: v938 = SLOAD v937
    0x93a: v93a = GT v369, v938
    0x93b: v93b = ISZERO v93a
    0x93c: v93c(0x944) = CONST 
    0x93f: JUMPI v93c(0x944), v93b

    Begin block 0x940
    prev=[0x914], succ=[]
    =================================
    0x940: v940(0x0) = CONST 
    0x943: REVERT v940(0x0), v940(0x0)

    Begin block 0x944
    prev=[0x914], succ=[0x96d]
    =================================
    0x945: v945(0x1) = CONST 
    0x947: v947(0x1) = CONST 
    0x949: v949(0xa0) = CONST 
    0x94b: v94b(0x10000000000000000000000000000000000000000) = SHL v949(0xa0), v947(0x1)
    0x94c: v94c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v94b(0x10000000000000000000000000000000000000000), v945(0x1)
    0x94e: v94e = AND v35b, v94c(0xffffffffffffffffffffffffffffffffffffffff)
    0x94f: v94f(0x0) = CONST 
    0x953: MSTORE v94f(0x0), v94e
    0x954: v954(0x20) = CONST 
    0x958: MSTORE v954(0x20), v94f(0x0)
    0x959: v959(0x40) = CONST 
    0x95c: v95c = SHA3 v94f(0x0), v959(0x40)
    0x95d: v95d = SLOAD v95c
    0x95e: v95e(0x96d) = CONST 
    0x963: v963(0xffffffff) = CONST 
    0x968: v968(0x672) = CONST 
    0x96b: v96b(0x672) = AND v968(0x672), v963(0xffffffff)
    0x96c: v96c_0 = CALLPRIVATE v96b(0x672), v369, v95d, v95e(0x96d)

    Begin block 0x96d
    prev=[0x944], succ=[0x9a2]
    =================================
    0x96e: v96e(0x1) = CONST 
    0x970: v970(0x1) = CONST 
    0x972: v972(0xa0) = CONST 
    0x974: v974(0x10000000000000000000000000000000000000000) = SHL v972(0xa0), v970(0x1)
    0x975: v975(0xffffffffffffffffffffffffffffffffffffffff) = SUB v974(0x10000000000000000000000000000000000000000), v96e(0x1)
    0x978: v978 = AND v35b, v975(0xffffffffffffffffffffffffffffffffffffffff)
    0x979: v979(0x0) = CONST 
    0x97d: MSTORE v979(0x0), v978
    0x97e: v97e(0x20) = CONST 
    0x982: MSTORE v97e(0x20), v979(0x0)
    0x983: v983(0x40) = CONST 
    0x987: v987 = SHA3 v979(0x0), v983(0x40)
    0x98b: SSTORE v987, v96c_0
    0x98e: v98e = AND v364, v975(0xffffffffffffffffffffffffffffffffffffffff)
    0x990: MSTORE v979(0x0), v98e
    0x991: v991 = SHA3 v979(0x0), v983(0x40)
    0x992: v992 = SLOAD v991
    0x993: v993(0x9a2) = CONST 
    0x998: v998(0xffffffff) = CONST 
    0x99d: v99d(0x65f) = CONST 
    0x9a0: v9a0(0x65f) = AND v99d(0x65f), v998(0xffffffff)
    0x9a1: v9a1_0 = CALLPRIVATE v9a0(0x65f), v369, v992, v993(0x9a2)

    Begin block 0x9a2
    prev=[0x96d], succ=[0x9e4]
    =================================
    0x9a3: v9a3(0x1) = CONST 
    0x9a5: v9a5(0x1) = CONST 
    0x9a7: v9a7(0xa0) = CONST 
    0x9a9: v9a9(0x10000000000000000000000000000000000000000) = SHL v9a7(0xa0), v9a5(0x1)
    0x9aa: v9aa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9a9(0x10000000000000000000000000000000000000000), v9a3(0x1)
    0x9ad: v9ad = AND v364, v9aa(0xffffffffffffffffffffffffffffffffffffffff)
    0x9ae: v9ae(0x0) = CONST 
    0x9b2: MSTORE v9ae(0x0), v9ad
    0x9b3: v9b3(0x20) = CONST 
    0x9b7: MSTORE v9b3(0x20), v9ae(0x0)
    0x9b8: v9b8(0x40) = CONST 
    0x9bc: v9bc = SHA3 v9ae(0x0), v9b8(0x40)
    0x9c0: SSTORE v9bc, v9a1_0
    0x9c3: v9c3 = AND v35b, v9aa(0xffffffffffffffffffffffffffffffffffffffff)
    0x9c5: MSTORE v9ae(0x0), v9c3
    0x9c6: v9c6(0x2) = CONST 
    0x9c9: MSTORE v9b3(0x20), v9c6(0x2)
    0x9cc: v9cc = SHA3 v9ae(0x0), v9b8(0x40)
    0x9cd: v9cd = CALLER 
    0x9cf: MSTORE v9ae(0x0), v9cd
    0x9d2: MSTORE v9b3(0x20), v9cc
    0x9d3: v9d3 = SHA3 v9ae(0x0), v9b8(0x40)
    0x9d4: v9d4 = SLOAD v9d3
    0x9d5: v9d5(0x9e4) = CONST 
    0x9da: v9da(0xffffffff) = CONST 
    0x9df: v9df(0x672) = CONST 
    0x9e2: v9e2(0x672) = AND v9df(0x672), v9da(0xffffffff)
    0x9e3: v9e3_0 = CALLPRIVATE v9e2(0x672), v369, v9d4, v9d5(0x9e4)

    Begin block 0x9e4
    prev=[0x9a2], succ=[0xc407]
    =================================
    0x9e5: v9e5(0x1) = CONST 
    0x9e7: v9e7(0x1) = CONST 
    0x9e9: v9e9(0xa0) = CONST 
    0x9eb: v9eb(0x10000000000000000000000000000000000000000) = SHL v9e9(0xa0), v9e7(0x1)
    0x9ec: v9ec(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9eb(0x10000000000000000000000000000000000000000), v9e5(0x1)
    0x9ef: v9ef = AND v35b, v9ec(0xffffffffffffffffffffffffffffffffffffffff)
    0x9f0: v9f0(0x0) = CONST 
    0x9f4: MSTORE v9f0(0x0), v9ef
    0x9f5: v9f5(0x2) = CONST 
    0x9f7: v9f7(0x20) = CONST 
    0x9fb: MSTORE v9f7(0x20), v9f5(0x2)
    0x9fc: v9fc(0x40) = CONST 
    0xa00: va00 = SHA3 v9f0(0x0), v9fc(0x40)
    0xa01: va01 = CALLER 
    0xa03: MSTORE v9f0(0x0), va01
    0xa05: MSTORE v9f7(0x20), va00
    0xa09: va09 = SHA3 v9f0(0x0), v9fc(0x40)
    0xa0d: SSTORE va09, v9e3_0
    0xa0f: va0f = MLOAD v9fc(0x40)
    0xa12: MSTORE va0f, v369
    0xa14: va14 = MLOAD v9fc(0x40)
    0xa17: va17 = AND v364, v9ec(0xffffffffffffffffffffffffffffffffffffffff)
    0xa1b: va1b(0x0) = CONST 
    0xa1e: va1e = MLOAD va1b(0x0)
    0xa1f: va1f(0x20) = CONST 
    0xa21: va21(0xfc2) = CONST 
    0xa29: MSTORE va1b(0x0), va1e
    0xa2e: va2e = SUB va0f, va14
    0xa31: va31 = ADD v9f7(0x20), va2e
    0xa33: LOG3 va14, va31, v4071c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v9ef, va17
    0xa35: va35(0x1) = CONST 
    0xa3c: JUMP v339(0xc407)
    0x4071c: v4071c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xc407
    prev=[0x9e4], succ=[]
    =================================
    0xc408: vc408(0x40) = CONST 
    0xc40b: vc40b = MLOAD vc408(0x40)
    0xc40d: vc40d = ISZERO va35(0x1)
    0xc40e: vc40e = ISZERO vc40d
    0xc410: MSTORE vc40b, vc40e
    0xc411: vc411 = MLOAD vc408(0x40)
    0xc415: vc415 = SUB vc40b, vc411
    0xc416: vc416(0x20) = CONST 
    0xc418: vc418 = ADD vc416(0x20), vc415
    0xc41a: RETURN vc411, vc418

}

function INITIAL_SUPPLY()() public {
    Begin block 0x36e
    prev=[], succ=[0x376, 0x37a]
    =================================
    0x36f: v36f = CALLVALUE 
    0x371: v371 = ISZERO v36f
    0x372: v372(0x37a) = CONST 
    0x375: JUMPI v372(0x37a), v371

    Begin block 0x376
    prev=[0x36e], succ=[]
    =================================
    0x376: v376(0x0) = CONST 
    0x379: REVERT v376(0x0), v376(0x0)

    Begin block 0x37a
    prev=[0x36e], succ=[0xa3d]
    =================================
    0x37c: v37c(0xc43a) = CONST 
    0x37f: v37f(0xa3d) = CONST 
    0x382: JUMP v37f(0xa3d)

    Begin block 0xa3d
    prev=[0x37a], succ=[0xc43a]
    =================================
    0xa3e: va3e(0x17d7840) = CONST 
    0xa44: JUMP v37c(0xc43a)

    Begin block 0xc43a
    prev=[0xa3d], succ=[]
    =================================
    0xc43b: vc43b(0x40) = CONST 
    0xc43e: vc43e = MLOAD vc43b(0x40)
    0xc441: MSTORE vc43e, va3e(0x17d7840)
    0xc442: vc442 = MLOAD vc43b(0x40)
    0xc446: vc446 = SUB vc43e, vc442
    0xc447: vc447(0x20) = CONST 
    0xc449: vc449 = ADD vc447(0x20), vc446
    0xc44b: RETURN vc442, vc449

}

function withdraw()() public {
    Begin block 0x383
    prev=[], succ=[0x38b, 0x38f]
    =================================
    0x384: v384 = CALLVALUE 
    0x386: v386 = ISZERO v384
    0x387: v387(0x38f) = CONST 
    0x38a: JUMPI v387(0x38f), v386

    Begin block 0x38b
    prev=[0x383], succ=[]
    =================================
    0x38b: v38b(0x0) = CONST 
    0x38e: REVERT v38b(0x0), v38b(0x0)

    Begin block 0x38f
    prev=[0x383], succ=[0xc46b]
    =================================
    0x391: v391(0xc46b) = CONST 
    0x394: v394(0xa45) = CONST 
    0x397: v397_0 = CALLPRIVATE v394(0xa45), v391(0xc46b)

    Begin block 0xc46b
    prev=[0x38f], succ=[]
    =================================
    0xc46c: vc46c(0x40) = CONST 
    0xc46f: vc46f = MLOAD vc46c(0x40)
    0xc471: vc471 = ISZERO v397_0
    0xc472: vc472 = ISZERO vc471
    0xc474: MSTORE vc46f, vc472
    0xc475: vc475 = MLOAD vc46c(0x40)
    0xc479: vc479 = SUB vc46f, vc475
    0xc47a: vc47a(0x20) = CONST 
    0xc47c: vc47c = ADD vc47a(0x20), vc479
    0xc47e: RETURN vc475, vc47c

}

function weiRaised()() public {
    Begin block 0x398
    prev=[], succ=[0x3a0, 0x3a4]
    =================================
    0x399: v399 = CALLVALUE 
    0x39b: v39b = ISZERO v399
    0x39c: v39c(0x3a4) = CONST 
    0x39f: JUMPI v39c(0x3a4), v39b

    Begin block 0x3a0
    prev=[0x398], succ=[]
    =================================
    0x3a0: v3a0(0x0) = CONST 
    0x3a3: REVERT v3a0(0x0), v3a0(0x0)

    Begin block 0x3a4
    prev=[0x398], succ=[0xaa4]
    =================================
    0x3a6: v3a6(0xc49e) = CONST 
    0x3a9: v3a9(0xaa4) = CONST 
    0x3ac: JUMP v3a9(0xaa4)

    Begin block 0xaa4
    prev=[0x3a4], succ=[0xc49e]
    =================================
    0xaa5: vaa5(0x8) = CONST 
    0xaa7: vaa7 = SLOAD vaa5(0x8)
    0xaa9: JUMP v3a6(0xc49e)

    Begin block 0xc49e
    prev=[0xaa4], succ=[]
    =================================
    0xc49f: vc49f(0x40) = CONST 
    0xc4a2: vc4a2 = MLOAD vc49f(0x40)
    0xc4a5: MSTORE vc4a2, vaa7
    0xc4a6: vc4a6 = MLOAD vc49f(0x40)
    0xc4aa: vc4aa = SUB vc4a2, vc4a6
    0xc4ab: vc4ab(0x20) = CONST 
    0xc4ad: vc4ad = ADD vc4ab(0x20), vc4aa
    0xc4af: RETURN vc4a6, vc4ad

}

function burn(uint256)() public {
    Begin block 0x3ad
    prev=[], succ=[0x3b5, 0x3b9]
    =================================
    0x3ae: v3ae = CALLVALUE 
    0x3b0: v3b0 = ISZERO v3ae
    0x3b1: v3b1(0x3b9) = CONST 
    0x3b4: JUMPI v3b1(0x3b9), v3b0

    Begin block 0x3b5
    prev=[0x3ad], succ=[]
    =================================
    0x3b5: v3b5(0x0) = CONST 
    0x3b8: REVERT v3b5(0x0), v3b5(0x0)

    Begin block 0x3b9
    prev=[0x3ad], succ=[0x3cc, 0x3d0]
    =================================
    0x3bb: v3bb(0xc4cf) = CONST 
    0x3be: v3be(0x4) = CONST 
    0x3c1: v3c1 = CALLDATASIZE 
    0x3c2: v3c2 = SUB v3c1, v3be(0x4)
    0x3c3: v3c3(0x20) = CONST 
    0x3c6: v3c6 = LT v3c2, v3c3(0x20)
    0x3c7: v3c7 = ISZERO v3c6
    0x3c8: v3c8(0x3d0) = CONST 
    0x3cb: JUMPI v3c8(0x3d0), v3c7

    Begin block 0x3cc
    prev=[0x3b9], succ=[]
    =================================
    0x3cc: v3cc(0x0) = CONST 
    0x3cf: REVERT v3cc(0x0), v3cc(0x0)

    Begin block 0x3d0
    prev=[0x3b9], succ=[0xc4cf]
    =================================
    0x3d2: v3d2 = CALLDATALOAD v3be(0x4)
    0x3d3: v3d3(0xaaa) = CONST 
    0x3d6: CALLPRIVATE v3d3(0xaaa), v3d2, v3bb(0xc4cf)

    Begin block 0xc4cf
    prev=[0x3d0], succ=[]
    =================================
    0xc4d0: STOP 

}

function tokensSold()() public {
    Begin block 0x3d9
    prev=[], succ=[0x3e1, 0x3e5]
    =================================
    0x3da: v3da = CALLVALUE 
    0x3dc: v3dc = ISZERO v3da
    0x3dd: v3dd(0x3e5) = CONST 
    0x3e0: JUMPI v3dd(0x3e5), v3dc

    Begin block 0x3e1
    prev=[0x3d9], succ=[]
    =================================
    0x3e1: v3e1(0x0) = CONST 
    0x3e4: REVERT v3e1(0x0), v3e1(0x0)

    Begin block 0x3e5
    prev=[0x3d9], succ=[0xab7]
    =================================
    0x3e7: v3e7(0xc4f0) = CONST 
    0x3ea: v3ea(0xab7) = CONST 
    0x3ed: JUMP v3ea(0xab7)

    Begin block 0xab7
    prev=[0x3e5], succ=[0xc4f0]
    =================================
    0xab8: vab8(0x9) = CONST 
    0xaba: vaba = SLOAD vab8(0x9)
    0xabc: JUMP v3e7(0xc4f0)

    Begin block 0xc4f0
    prev=[0xab7], succ=[]
    =================================
    0xc4f1: vc4f1(0x40) = CONST 
    0xc4f4: vc4f4 = MLOAD vc4f1(0x40)
    0xc4f7: MSTORE vc4f4, vaba
    0xc4f8: vc4f8 = MLOAD vc4f1(0x40)
    0xc4fc: vc4fc = SUB vc4f4, vc4f8
    0xc4fd: vc4fd(0x20) = CONST 
    0xc4ff: vc4ff = ADD vc4fd(0x20), vc4fc
    0xc501: RETURN vc4f8, vc4ff

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x3ee
    prev=[], succ=[0x3f6, 0x3fa]
    =================================
    0x3ef: v3ef = CALLVALUE 
    0x3f1: v3f1 = ISZERO v3ef
    0x3f2: v3f2(0x3fa) = CONST 
    0x3f5: JUMPI v3f2(0x3fa), v3f1

    Begin block 0x3f6
    prev=[0x3ee], succ=[]
    =================================
    0x3f6: v3f6(0x0) = CONST 
    0x3f9: REVERT v3f6(0x0), v3f6(0x0)

    Begin block 0x3fa
    prev=[0x3ee], succ=[0x40d, 0x411]
    =================================
    0x3fc: v3fc(0xc521) = CONST 
    0x3ff: v3ff(0x4) = CONST 
    0x402: v402 = CALLDATASIZE 
    0x403: v403 = SUB v402, v3ff(0x4)
    0x404: v404(0x40) = CONST 
    0x407: v407 = LT v403, v404(0x40)
    0x408: v408 = ISZERO v407
    0x409: v409(0x411) = CONST 
    0x40c: JUMPI v409(0x411), v408

    Begin block 0x40d
    prev=[0x3fa], succ=[]
    =================================
    0x40d: v40d(0x0) = CONST 
    0x410: REVERT v40d(0x0), v40d(0x0)

    Begin block 0x411
    prev=[0x3fa], succ=[0xabd]
    =================================
    0x413: v413(0x1) = CONST 
    0x415: v415(0x1) = CONST 
    0x417: v417(0xa0) = CONST 
    0x419: v419(0x10000000000000000000000000000000000000000) = SHL v417(0xa0), v415(0x1)
    0x41a: v41a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v419(0x10000000000000000000000000000000000000000), v413(0x1)
    0x41c: v41c = CALLDATALOAD v3ff(0x4)
    0x41d: v41d = AND v41c, v41a(0xffffffffffffffffffffffffffffffffffffffff)
    0x41f: v41f(0x20) = CONST 
    0x421: v421 = ADD v41f(0x20), v3ff(0x4)
    0x422: v422 = CALLDATALOAD v421
    0x423: v423(0xabd) = CONST 
    0x426: JUMP v423(0xabd)

    Begin block 0xabd
    prev=[0x411], succ=[0xaea, 0xb12]
    =================================
    0xabe: vabe = CALLER 
    0xabf: vabf(0x0) = CONST 
    0xac3: MSTORE vabf(0x0), vabe
    0xac4: vac4(0x2) = CONST 
    0xac6: vac6(0x20) = CONST 
    0xaca: MSTORE vac6(0x20), vac4(0x2)
    0xacb: vacb(0x40) = CONST 
    0xacf: vacf = SHA3 vabf(0x0), vacb(0x40)
    0xad0: vad0(0x1) = CONST 
    0xad2: vad2(0x1) = CONST 
    0xad4: vad4(0xa0) = CONST 
    0xad6: vad6(0x10000000000000000000000000000000000000000) = SHL vad4(0xa0), vad2(0x1)
    0xad7: vad7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vad6(0x10000000000000000000000000000000000000000), vad0(0x1)
    0xad9: vad9 = AND v41d, vad7(0xffffffffffffffffffffffffffffffffffffffff)
    0xadb: MSTORE vabf(0x0), vad9
    0xade: MSTORE vac6(0x20), vacf
    0xae0: vae0 = SHA3 vabf(0x0), vacb(0x40)
    0xae1: vae1 = SLOAD vae0
    0xae4: vae4 = GT v422, vae1
    0xae5: vae5 = ISZERO vae4
    0xae6: vae6(0xb12) = CONST 
    0xae9: JUMPI vae6(0xb12), vae5

    Begin block 0xaea
    prev=[0xabd], succ=[0xb47]
    =================================
    0xaea: vaea = CALLER 
    0xaeb: vaeb(0x0) = CONST 
    0xaef: MSTORE vaeb(0x0), vaea
    0xaf0: vaf0(0x2) = CONST 
    0xaf2: vaf2(0x20) = CONST 
    0xaf6: MSTORE vaf2(0x20), vaf0(0x2)
    0xaf7: vaf7(0x40) = CONST 
    0xafb: vafb = SHA3 vaeb(0x0), vaf7(0x40)
    0xafc: vafc(0x1) = CONST 
    0xafe: vafe(0x1) = CONST 
    0xb00: vb00(0xa0) = CONST 
    0xb02: vb02(0x10000000000000000000000000000000000000000) = SHL vb00(0xa0), vafe(0x1)
    0xb03: vb03(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb02(0x10000000000000000000000000000000000000000), vafc(0x1)
    0xb05: vb05 = AND v41d, vb03(0xffffffffffffffffffffffffffffffffffffffff)
    0xb07: MSTORE vaeb(0x0), vb05
    0xb0a: MSTORE vaf2(0x20), vafb
    0xb0c: vb0c = SHA3 vaeb(0x0), vaf7(0x40)
    0xb0d: SSTORE vb0c, vaeb(0x0)
    0xb0e: vb0e(0xb47) = CONST 
    0xb11: JUMP vb0e(0xb47)

    Begin block 0xb47
    prev=[0xaea, 0xb22], succ=[0xc521]
    =================================
    0xb48: vb48 = CALLER 
    0xb49: vb49(0x0) = CONST 
    0xb4d: MSTORE vb49(0x0), vb48
    0xb4e: vb4e(0x2) = CONST 
    0xb50: vb50(0x20) = CONST 
    0xb54: MSTORE vb50(0x20), vb4e(0x2)
    0xb55: vb55(0x40) = CONST 
    0xb59: vb59 = SHA3 vb49(0x0), vb55(0x40)
    0xb5a: vb5a(0x1) = CONST 
    0xb5c: vb5c(0x1) = CONST 
    0xb5e: vb5e(0xa0) = CONST 
    0xb60: vb60(0x10000000000000000000000000000000000000000) = SHL vb5e(0xa0), vb5c(0x1)
    0xb61: vb61(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb60(0x10000000000000000000000000000000000000000), vb5a(0x1)
    0xb63: vb63 = AND v41d, vb61(0xffffffffffffffffffffffffffffffffffffffff)
    0xb66: MSTORE vb49(0x0), vb63
    0xb69: MSTORE vb50(0x20), vb59
    0xb6d: vb6d = SHA3 vb49(0x0), vb55(0x40)
    0xb6e: vb6e = SLOAD vb6d
    0xb70: vb70 = MLOAD vb55(0x40)
    0xb73: MSTORE vb70, vb6e
    0xb75: vb75 = MLOAD vb55(0x40)
    0xb79: vb79(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xb9e: vb9e = SUB vb70, vb75
    0xba1: vba1 = ADD vb50(0x20), vb9e
    0xba3: LOG3 vb75, vba1, vb79(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vb48, vb63
    0xba5: vba5(0x1) = CONST 
    0xbac: JUMP v3fc(0xc521)

    Begin block 0xc521
    prev=[0xb47], succ=[]
    =================================
    0xc522: vc522(0x40) = CONST 
    0xc525: vc525 = MLOAD vc522(0x40)
    0xc527: vc527 = ISZERO vba5(0x1)
    0xc528: vc528 = ISZERO vc527
    0xc52a: MSTORE vc525, vc528
    0xc52b: vc52b = MLOAD vc522(0x40)
    0xc52f: vc52f = SUB vc525, vc52b
    0xc530: vc530(0x20) = CONST 
    0xc532: vc532 = ADD vc530(0x20), vc52f
    0xc534: RETURN vc52b, vc532

    Begin block 0xb12
    prev=[0xabd], succ=[0xb22]
    =================================
    0xb13: vb13(0xb22) = CONST 
    0xb18: vb18(0xffffffff) = CONST 
    0xb1d: vb1d(0x672) = CONST 
    0xb20: vb20(0x672) = AND vb1d(0x672), vb18(0xffffffff)
    0xb21: vb21_0 = CALLPRIVATE vb20(0x672), v422, vae1, vb13(0xb22)

    Begin block 0xb22
    prev=[0xb12], succ=[0xb47]
    =================================
    0xb23: vb23 = CALLER 
    0xb24: vb24(0x0) = CONST 
    0xb28: MSTORE vb24(0x0), vb23
    0xb29: vb29(0x2) = CONST 
    0xb2b: vb2b(0x20) = CONST 
    0xb2f: MSTORE vb2b(0x20), vb29(0x2)
    0xb30: vb30(0x40) = CONST 
    0xb34: vb34 = SHA3 vb24(0x0), vb30(0x40)
    0xb35: vb35(0x1) = CONST 
    0xb37: vb37(0x1) = CONST 
    0xb39: vb39(0xa0) = CONST 
    0xb3b: vb3b(0x10000000000000000000000000000000000000000) = SHL vb39(0xa0), vb37(0x1)
    0xb3c: vb3c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb3b(0x10000000000000000000000000000000000000000), vb35(0x1)
    0xb3e: vb3e = AND v41d, vb3c(0xffffffffffffffffffffffffffffffffffffffff)
    0xb40: MSTORE vb24(0x0), vb3e
    0xb43: MSTORE vb2b(0x20), vb34
    0xb45: vb45 = SHA3 vb24(0x0), vb30(0x40)
    0xb46: SSTORE vb45, vb21_0
    0x484a: v484a(0xb47) = CONST 
    0x486a: JUMP v484a(0xb47)

}

function balanceOf(address)() public {
    Begin block 0x427
    prev=[], succ=[0x42f, 0x433]
    =================================
    0x428: v428 = CALLVALUE 
    0x42a: v42a = ISZERO v428
    0x42b: v42b(0x433) = CONST 
    0x42e: JUMPI v42b(0x433), v42a

    Begin block 0x42f
    prev=[0x427], succ=[]
    =================================
    0x42f: v42f(0x0) = CONST 
    0x432: REVERT v42f(0x0), v42f(0x0)

    Begin block 0x433
    prev=[0x427], succ=[0x446, 0x44a]
    =================================
    0x435: v435(0xc554) = CONST 
    0x438: v438(0x4) = CONST 
    0x43b: v43b = CALLDATASIZE 
    0x43c: v43c = SUB v43b, v438(0x4)
    0x43d: v43d(0x20) = CONST 
    0x440: v440 = LT v43c, v43d(0x20)
    0x441: v441 = ISZERO v440
    0x442: v442(0x44a) = CONST 
    0x445: JUMPI v442(0x44a), v441

    Begin block 0x446
    prev=[0x433], succ=[]
    =================================
    0x446: v446(0x0) = CONST 
    0x449: REVERT v446(0x0), v446(0x0)

    Begin block 0x44a
    prev=[0x433], succ=[0xbad]
    =================================
    0x44c: v44c = CALLDATALOAD v438(0x4)
    0x44d: v44d(0x1) = CONST 
    0x44f: v44f(0x1) = CONST 
    0x451: v451(0xa0) = CONST 
    0x453: v453(0x10000000000000000000000000000000000000000) = SHL v451(0xa0), v44f(0x1)
    0x454: v454(0xffffffffffffffffffffffffffffffffffffffff) = SUB v453(0x10000000000000000000000000000000000000000), v44d(0x1)
    0x455: v455 = AND v454(0xffffffffffffffffffffffffffffffffffffffff), v44c
    0x456: v456(0xbad) = CONST 
    0x459: JUMP v456(0xbad)

    Begin block 0xbad
    prev=[0x44a], succ=[0xc554]
    =================================
    0xbae: vbae(0x1) = CONST 
    0xbb0: vbb0(0x1) = CONST 
    0xbb2: vbb2(0xa0) = CONST 
    0xbb4: vbb4(0x10000000000000000000000000000000000000000) = SHL vbb2(0xa0), vbb0(0x1)
    0xbb5: vbb5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbb4(0x10000000000000000000000000000000000000000), vbae(0x1)
    0xbb6: vbb6 = AND vbb5(0xffffffffffffffffffffffffffffffffffffffff), v455
    0xbb7: vbb7(0x0) = CONST 
    0xbbb: MSTORE vbb7(0x0), vbb6
    0xbbc: vbbc(0x20) = CONST 
    0xbc0: MSTORE vbbc(0x20), vbb7(0x0)
    0xbc1: vbc1(0x40) = CONST 
    0xbc4: vbc4 = SHA3 vbb7(0x0), vbc1(0x40)
    0xbc5: vbc5 = SLOAD vbc4
    0xbc7: JUMP v435(0xc554)

    Begin block 0xc554
    prev=[0xbad], succ=[]
    =================================
    0xc555: vc555(0x40) = CONST 
    0xc558: vc558 = MLOAD vc555(0x40)
    0xc55b: MSTORE vc558, vbc5
    0xc55c: vc55c = MLOAD vc555(0x40)
    0xc560: vc560 = SUB vc558, vc55c
    0xc561: vc561(0x20) = CONST 
    0xc563: vc563 = ADD vc561(0x20), vc560
    0xc565: RETURN vc55c, vc563

}

function collectedTokens()() public {
    Begin block 0x45a
    prev=[], succ=[0x462, 0x466]
    =================================
    0x45b: v45b = CALLVALUE 
    0x45d: v45d = ISZERO v45b
    0x45e: v45e(0x466) = CONST 
    0x461: JUMPI v45e(0x466), v45d

    Begin block 0x462
    prev=[0x45a], succ=[]
    =================================
    0x462: v462(0x0) = CONST 
    0x465: REVERT v462(0x0), v462(0x0)

    Begin block 0x466
    prev=[0x45a], succ=[0xbc8]
    =================================
    0x468: v468(0xc585) = CONST 
    0x46b: v46b(0xbc8) = CONST 
    0x46e: JUMP v46b(0xbc8)

    Begin block 0xbc8
    prev=[0x466], succ=[0xc585]
    =================================
    0xbc9: vbc9(0x5) = CONST 
    0xbcb: vbcb = SLOAD vbc9(0x5)
    0xbcd: JUMP v468(0xc585)

    Begin block 0xc585
    prev=[0xbc8], succ=[]
    =================================
    0xc586: vc586(0x40) = CONST 
    0xc589: vc589 = MLOAD vc586(0x40)
    0xc58c: MSTORE vc589, vbcb
    0xc58d: vc58d = MLOAD vc586(0x40)
    0xc591: vc591 = SUB vc589, vc58d
    0xc592: vc592(0x20) = CONST 
    0xc594: vc594 = ADD vc592(0x20), vc591
    0xc596: RETURN vc58d, vc594

}

function startTime()() public {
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
    prev=[0x46f], succ=[0xbce]
    =================================
    0x47d: v47d(0xc5b6) = CONST 
    0x480: v480(0xbce) = CONST 
    0x483: JUMP v480(0xbce)

    Begin block 0xbce
    prev=[0x47b], succ=[0xc5b6]
    =================================
    0xbcf: vbcf(0x7) = CONST 
    0xbd1: vbd1 = SLOAD vbcf(0x7)
    0xbd3: JUMP v47d(0xc5b6)

    Begin block 0xc5b6
    prev=[0xbce], succ=[]
    =================================
    0xc5b7: vc5b7(0x40) = CONST 
    0xc5ba: vc5ba = MLOAD vc5b7(0x40)
    0xc5bd: MSTORE vc5ba, vbd1
    0xc5be: vc5be = MLOAD vc5b7(0x40)
    0xc5c2: vc5c2 = SUB vc5ba, vc5be
    0xc5c3: vc5c3(0x20) = CONST 
    0xc5c5: vc5c5 = ADD vc5c3(0x20), vc5c2
    0xc5c7: RETURN vc5be, vc5c5

}

function burnFrom(address,uint256)() public {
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
    prev=[0x484], succ=[0x4a3, 0x4a7]
    =================================
    0x492: v492(0xc5e7) = CONST 
    0x495: v495(0x4) = CONST 
    0x498: v498 = CALLDATASIZE 
    0x499: v499 = SUB v498, v495(0x4)
    0x49a: v49a(0x40) = CONST 
    0x49d: v49d = LT v499, v49a(0x40)
    0x49e: v49e = ISZERO v49d
    0x49f: v49f(0x4a7) = CONST 
    0x4a2: JUMPI v49f(0x4a7), v49e

    Begin block 0x4a3
    prev=[0x490], succ=[]
    =================================
    0x4a3: v4a3(0x0) = CONST 
    0x4a6: REVERT v4a3(0x0), v4a3(0x0)

    Begin block 0x4a7
    prev=[0x490], succ=[0xc5e7]
    =================================
    0x4a9: v4a9(0x1) = CONST 
    0x4ab: v4ab(0x1) = CONST 
    0x4ad: v4ad(0xa0) = CONST 
    0x4af: v4af(0x10000000000000000000000000000000000000000) = SHL v4ad(0xa0), v4ab(0x1)
    0x4b0: v4b0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4af(0x10000000000000000000000000000000000000000), v4a9(0x1)
    0x4b2: v4b2 = CALLDATALOAD v495(0x4)
    0x4b3: v4b3 = AND v4b2, v4b0(0xffffffffffffffffffffffffffffffffffffffff)
    0x4b5: v4b5(0x20) = CONST 
    0x4b7: v4b7 = ADD v4b5(0x20), v495(0x4)
    0x4b8: v4b8 = CALLDATALOAD v4b7
    0x4b9: v4b9(0xbd4) = CONST 
    0x4bc: CALLPRIVATE v4b9(0xbd4), v4b8, v4b3, v492(0xc5e7)

    Begin block 0xc5e7
    prev=[0x4a7], succ=[]
    =================================
    0xc5e8: STOP 

}

function isFinished()() public {
    Begin block 0x4bd
    prev=[], succ=[0x4c5, 0x4c9]
    =================================
    0x4be: v4be = CALLVALUE 
    0x4c0: v4c0 = ISZERO v4be
    0x4c1: v4c1(0x4c9) = CONST 
    0x4c4: JUMPI v4c1(0x4c9), v4c0

    Begin block 0x4c5
    prev=[0x4bd], succ=[]
    =================================
    0x4c5: v4c5(0x0) = CONST 
    0x4c8: REVERT v4c5(0x0), v4c5(0x0)

    Begin block 0x4c9
    prev=[0x4bd], succ=[0xc6a]
    =================================
    0x4cb: v4cb(0xc608) = CONST 
    0x4ce: v4ce(0xc6a) = CONST 
    0x4d1: JUMP v4ce(0xc6a)

    Begin block 0xc6a
    prev=[0x4c9], succ=[0xc608]
    =================================
    0xc6b: vc6b(0xa) = CONST 
    0xc6d: vc6d = SLOAD vc6b(0xa)
    0xc6e: vc6e(0xff) = CONST 
    0xc70: vc70 = AND vc6e(0xff), vc6d
    0xc72: JUMP v4cb(0xc608)

    Begin block 0xc608
    prev=[0xc6a], succ=[]
    =================================
    0xc609: vc609(0x40) = CONST 
    0xc60c: vc60c = MLOAD vc609(0x40)
    0xc60e: vc60e = ISZERO vc70
    0xc60f: vc60f = ISZERO vc60e
    0xc611: MSTORE vc60c, vc60f
    0xc612: vc612 = MLOAD vc609(0x40)
    0xc616: vc616 = SUB vc60c, vc612
    0xc617: vc617(0x20) = CONST 
    0xc619: vc619 = ADD vc617(0x20), vc616
    0xc61b: RETURN vc612, vc619

}

function owner()() public {
    Begin block 0x4d2
    prev=[], succ=[0x4da, 0x4de]
    =================================
    0x4d3: v4d3 = CALLVALUE 
    0x4d5: v4d5 = ISZERO v4d3
    0x4d6: v4d6(0x4de) = CONST 
    0x4d9: JUMPI v4d6(0x4de), v4d5

    Begin block 0x4da
    prev=[0x4d2], succ=[]
    =================================
    0x4da: v4da(0x0) = CONST 
    0x4dd: REVERT v4da(0x0), v4da(0x0)

    Begin block 0x4de
    prev=[0x4d2], succ=[0xc73]
    =================================
    0x4e0: v4e0(0xc63b) = CONST 
    0x4e3: v4e3(0xc73) = CONST 
    0x4e6: JUMP v4e3(0xc73)

    Begin block 0xc73
    prev=[0x4de], succ=[0xc63b]
    =================================
    0xc74: vc74(0x3) = CONST 
    0xc76: vc76 = SLOAD vc74(0x3)
    0xc77: vc77(0x1) = CONST 
    0xc79: vc79(0x1) = CONST 
    0xc7b: vc7b(0xa0) = CONST 
    0xc7d: vc7d(0x10000000000000000000000000000000000000000) = SHL vc7b(0xa0), vc79(0x1)
    0xc7e: vc7e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc7d(0x10000000000000000000000000000000000000000), vc77(0x1)
    0xc7f: vc7f = AND vc7e(0xffffffffffffffffffffffffffffffffffffffff), vc76
    0xc81: JUMP v4e0(0xc63b)

    Begin block 0xc63b
    prev=[0xc73], succ=[]
    =================================
    0xc63c: vc63c(0x40) = CONST 
    0xc63f: vc63f = MLOAD vc63c(0x40)
    0xc640: vc640(0x1) = CONST 
    0xc642: vc642(0x1) = CONST 
    0xc644: vc644(0xa0) = CONST 
    0xc646: vc646(0x10000000000000000000000000000000000000000) = SHL vc644(0xa0), vc642(0x1)
    0xc647: vc647(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc646(0x10000000000000000000000000000000000000000), vc640(0x1)
    0xc64a: vc64a = AND vc7f, vc647(0xffffffffffffffffffffffffffffffffffffffff)
    0xc64c: MSTORE vc63f, vc64a
    0xc64d: vc64d = MLOAD vc63c(0x40)
    0xc651: vc651 = SUB vc63f, vc64d
    0xc652: vc652(0x20) = CONST 
    0xc654: vc654 = ADD vc652(0x20), vc651
    0xc656: RETURN vc64d, vc654

}

function symbol()() public {
    Begin block 0x503
    prev=[], succ=[0x50b, 0x50f]
    =================================
    0x504: v504 = CALLVALUE 
    0x506: v506 = ISZERO v504
    0x507: v507(0x50f) = CONST 
    0x50a: JUMPI v507(0x50f), v506

    Begin block 0x50b
    prev=[0x503], succ=[]
    =================================
    0x50b: v50b(0x0) = CONST 
    0x50e: REVERT v50b(0x0), v50b(0x0)

    Begin block 0x50f
    prev=[0x503], succ=[0xc82]
    =================================
    0x511: v511(0xc676) = CONST 
    0x514: v514(0xc82) = CONST 
    0x517: JUMP v514(0xc82)

    Begin block 0xc82
    prev=[0x50f], succ=[0xc676]
    =================================
    0xc83: vc83(0x40) = CONST 
    0xc85: vc85 = MLOAD vc83(0x40)
    0xc87: vc87(0x40) = CONST 
    0xc89: vc89 = ADD vc87(0x40), vc85
    0xc8a: vc8a(0x40) = CONST 
    0xc8c: MSTORE vc8a(0x40), vc89
    0xc8e: vc8e(0x3) = CONST 
    0xc91: MSTORE vc85, vc8e(0x3)
    0xc92: vc92(0x20) = CONST 
    0xc94: vc94 = ADD vc92(0x20), vc85
    0xc95: vc95(0x444f47) = CONST 
    0xc99: vc99(0xe8) = CONST 
    0xc9b: vc9b(0x444f470000000000000000000000000000000000000000000000000000000000) = SHL vc99(0xe8), vc95(0x444f47)
    0xc9d: MSTORE vc94, vc9b(0x444f470000000000000000000000000000000000000000000000000000000000)
    0xca0: JUMP v511(0xc676)

    Begin block 0xc676
    prev=[0xc82], succ=[0x2610x503]
    =================================
    0xc677: vc677(0x40) = CONST 
    0xc67a: vc67a = MLOAD vc677(0x40)
    0xc67b: vc67b(0x20) = CONST 
    0xc67f: MSTORE vc67a, vc67b(0x20)
    0xc681: vc681 = MLOAD vc85
    0xc684: vc684 = ADD vc67a, vc67b(0x20)
    0xc685: MSTORE vc684, vc681
    0xc687: vc687 = MLOAD vc85
    0xc68e: vc68e = ADD vc67a, vc677(0x40)
    0xc691: vc691 = ADD vc85, vc67b(0x20)
    0xc696: vc696(0x0) = CONST 
    0xe481: ve481(0x261) = CONST 
    0xe4a1: JUMP ve481(0x261)

    Begin block 0x2610x503
    prev=[0xc676, 0x26a0x503], succ=[0x2790x503, 0x26a0x503]
    =================================
    0x2610x503_0x0: v261503_0 = PHI vc696(0x0), v503274
    0x2640x503: v503264 = LT v261503_0, vc687
    0x2650x503: v503265 = ISZERO v503264
    0x2660x503: v503266(0x279) = CONST 
    0x2690x503: JUMPI v503266(0x279), v503265

    Begin block 0x2790x503
    prev=[0x2610x503], succ=[0x2a60x503, 0x28d0x503]
    =================================
    0x2820x503: v503282 = ADD vc687, vc68e
    0x2840x503: v503284(0x1f) = CONST 
    0x2860x503: v503286 = AND v503284(0x1f), vc687
    0x2880x503: v503288 = ISZERO v503286
    0x2890x503: v503289(0x2a6) = CONST 
    0x28c0x503: JUMPI v503289(0x2a6), v503288

    Begin block 0x2a60x503
    prev=[0x28d0x503, 0x2790x503], succ=[]
    =================================
    0x2a60x503_0x1: v2a6503_1 = PHI v503282, v5032a3
    0x2ac0x503: v5032ac(0x40) = CONST 
    0x2ae0x503: v5032ae = MLOAD v5032ac(0x40)
    0x2b10x503: v5032b1 = SUB v2a6503_1, v5032ae
    0x2b30x503: RETURN v5032ae, v5032b1

    Begin block 0x28d0x503
    prev=[0x2790x503], succ=[0x2a60x503]
    =================================
    0x28f0x503: v50328f = SUB v503282, v503286
    0x2910x503: v503291 = MLOAD v50328f
    0x2920x503: v503292(0x1) = CONST 
    0x2950x503: v503295(0x20) = CONST 
    0x2970x503: v503297 = SUB v503295(0x20), v503286
    0x2980x503: v503298(0x100) = CONST 
    0x29b0x503: v50329b = EXP v503298(0x100), v503297
    0x29c0x503: v50329c = SUB v50329b, v503292(0x1)
    0x29d0x503: v50329d = NOT v50329c
    0x29e0x503: v50329e = AND v50329d, v503291
    0x2a00x503: MSTORE v50328f, v50329e
    0x2a10x503: v5032a1(0x20) = CONST 
    0x2a30x503: v5032a3 = ADD v5032a1(0x20), v50328f
    0x2a4a0x503: v5032a4a(0x2a6) = CONST 
    0x2a6a0x503: JUMP v5032a4a(0x2a6)

    Begin block 0x26a0x503
    prev=[0x2610x503], succ=[0x2610x503]
    =================================
    0x26a0x503_0x0: v26a503_0 = PHI vc696(0x0), v503274
    0x26c0x503: v50326c = ADD v26a503_0, vc691
    0x26d0x503: v50326d = MLOAD v50326c
    0x2700x503: v503270 = ADD v26a503_0, vc68e
    0x2710x503: MSTORE v503270, v50326d
    0x2720x503: v503272(0x20) = CONST 
    0x2740x503: v503274 = ADD v503272(0x20), v26a503_0
    0x2750x503: v503275(0x261) = CONST 
    0x2780x503: JUMP v503275(0x261)

}

function price()() public {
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
    prev=[0x518], succ=[0xca1]
    =================================
    0x526: v526(0xe4c1) = CONST 
    0x529: v529(0xca1) = CONST 
    0x52c: JUMP v529(0xca1)

    Begin block 0xca1
    prev=[0x524], succ=[0xe4c1]
    =================================
    0xca2: vca2(0x4) = CONST 
    0xca4: vca4 = SLOAD vca2(0x4)
    0xca6: JUMP v526(0xe4c1)

    Begin block 0xe4c1
    prev=[0xca1], succ=[]
    =================================
    0xe4c2: ve4c2(0x40) = CONST 
    0xe4c5: ve4c5 = MLOAD ve4c2(0x40)
    0xe4c8: MSTORE ve4c5, vca4
    0xe4c9: ve4c9 = MLOAD ve4c2(0x40)
    0xe4cd: ve4cd = SUB ve4c5, ve4c9
    0xe4ce: ve4ce(0x20) = CONST 
    0xe4d0: ve4d0 = ADD ve4ce(0x20), ve4cd
    0xe4d2: RETURN ve4c9, ve4d0

}

function changePrice(uint256)() public {
    Begin block 0x52d
    prev=[], succ=[0x535, 0x539]
    =================================
    0x52e: v52e = CALLVALUE 
    0x530: v530 = ISZERO v52e
    0x531: v531(0x539) = CONST 
    0x534: JUMPI v531(0x539), v530

    Begin block 0x535
    prev=[0x52d], succ=[]
    =================================
    0x535: v535(0x0) = CONST 
    0x538: REVERT v535(0x0), v535(0x0)

    Begin block 0x539
    prev=[0x52d], succ=[0x54c, 0x550]
    =================================
    0x53b: v53b(0xe4f2) = CONST 
    0x53e: v53e(0x4) = CONST 
    0x541: v541 = CALLDATASIZE 
    0x542: v542 = SUB v541, v53e(0x4)
    0x543: v543(0x20) = CONST 
    0x546: v546 = LT v542, v543(0x20)
    0x547: v547 = ISZERO v546
    0x548: v548(0x550) = CONST 
    0x54b: JUMPI v548(0x550), v547

    Begin block 0x54c
    prev=[0x539], succ=[]
    =================================
    0x54c: v54c(0x0) = CONST 
    0x54f: REVERT v54c(0x0), v54c(0x0)

    Begin block 0x550
    prev=[0x539], succ=[0xca7]
    =================================
    0x552: v552 = CALLDATALOAD v53e(0x4)
    0x553: v553(0xca7) = CONST 
    0x556: JUMP v553(0xca7)

    Begin block 0xca7
    prev=[0x550], succ=[0xcba, 0xcbb]
    =================================
    0xca8: vca8(0x3) = CONST 
    0xcaa: vcaa = SLOAD vca8(0x3)
    0xcab: vcab(0x1) = CONST 
    0xcad: vcad(0x1) = CONST 
    0xcaf: vcaf(0xa0) = CONST 
    0xcb1: vcb1(0x10000000000000000000000000000000000000000) = SHL vcaf(0xa0), vcad(0x1)
    0xcb2: vcb2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcb1(0x10000000000000000000000000000000000000000), vcab(0x1)
    0xcb3: vcb3 = AND vcb2(0xffffffffffffffffffffffffffffffffffffffff), vcaa
    0xcb4: vcb4 = CALLER 
    0xcb5: vcb5 = EQ vcb4, vcb3
    0xcb6: vcb6(0xcbb) = CONST 
    0xcb9: JUMPI vcb6(0xcbb), vcb5

    Begin block 0xcba
    prev=[0xca7], succ=[]
    =================================
    0xcba: THROW 

    Begin block 0xcbb
    prev=[0xca7], succ=[0xe4f2]
    =================================
    0xcbc: vcbc(0x4) = CONST 
    0xcbe: SSTORE vcbc(0x4), v552
    0xcbf: JUMP v53b(0xe4f2)

    Begin block 0xe4f2
    prev=[0xcbb], succ=[]
    =================================
    0xe4f3: STOP 

}

function tokenOwner()() public {
    Begin block 0x557
    prev=[], succ=[0x55f, 0x563]
    =================================
    0x558: v558 = CALLVALUE 
    0x55a: v55a = ISZERO v558
    0x55b: v55b(0x563) = CONST 
    0x55e: JUMPI v55b(0x563), v55a

    Begin block 0x55f
    prev=[0x557], succ=[]
    =================================
    0x55f: v55f(0x0) = CONST 
    0x562: REVERT v55f(0x0), v55f(0x0)

    Begin block 0x563
    prev=[0x557], succ=[0xcc0]
    =================================
    0x565: v565(0xe513) = CONST 
    0x568: v568(0xcc0) = CONST 
    0x56b: JUMP v568(0xcc0)

    Begin block 0xcc0
    prev=[0x563], succ=[0xe513]
    =================================
    0xcc1: vcc1(0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02) = CONST 
    0xcd7: JUMP v565(0xe513)

    Begin block 0xe513
    prev=[0xcc0], succ=[]
    =================================
    0xe514: ve514(0x40) = CONST 
    0xe517: ve517 = MLOAD ve514(0x40)
    0xe518: ve518(0x1) = CONST 
    0xe51a: ve51a(0x1) = CONST 
    0xe51c: ve51c(0xa0) = CONST 
    0xe51e: ve51e(0x10000000000000000000000000000000000000000) = SHL ve51c(0xa0), ve51a(0x1)
    0xe51f: ve51f(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve51e(0x10000000000000000000000000000000000000000), ve518(0x1)
    0xe522: ve522 = AND vcc1(0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02), ve51f(0xffffffffffffffffffffffffffffffffffffffff)
    0xe524: MSTORE ve517, ve522
    0xe525: ve525 = MLOAD ve514(0x40)
    0xe529: ve529 = SUB ve517, ve525
    0xe52a: ve52a(0x20) = CONST 
    0xe52c: ve52c = ADD ve52a(0x20), ve529
    0xe52e: RETURN ve525, ve52c

}

function transfer(address,uint256)() public {
    Begin block 0x56c
    prev=[], succ=[0x574, 0x578]
    =================================
    0x56d: v56d = CALLVALUE 
    0x56f: v56f = ISZERO v56d
    0x570: v570(0x578) = CONST 
    0x573: JUMPI v570(0x578), v56f

    Begin block 0x574
    prev=[0x56c], succ=[]
    =================================
    0x574: v574(0x0) = CONST 
    0x577: REVERT v574(0x0), v574(0x0)

    Begin block 0x578
    prev=[0x56c], succ=[0x58b, 0x58f]
    =================================
    0x57a: v57a(0xe54e) = CONST 
    0x57d: v57d(0x4) = CONST 
    0x580: v580 = CALLDATASIZE 
    0x581: v581 = SUB v580, v57d(0x4)
    0x582: v582(0x40) = CONST 
    0x585: v585 = LT v581, v582(0x40)
    0x586: v586 = ISZERO v585
    0x587: v587(0x58f) = CONST 
    0x58a: JUMPI v587(0x58f), v586

    Begin block 0x58b
    prev=[0x578], succ=[]
    =================================
    0x58b: v58b(0x0) = CONST 
    0x58e: REVERT v58b(0x0), v58b(0x0)

    Begin block 0x58f
    prev=[0x578], succ=[0xcd8]
    =================================
    0x591: v591(0x1) = CONST 
    0x593: v593(0x1) = CONST 
    0x595: v595(0xa0) = CONST 
    0x597: v597(0x10000000000000000000000000000000000000000) = SHL v595(0xa0), v593(0x1)
    0x598: v598(0xffffffffffffffffffffffffffffffffffffffff) = SUB v597(0x10000000000000000000000000000000000000000), v591(0x1)
    0x59a: v59a = CALLDATALOAD v57d(0x4)
    0x59b: v59b = AND v59a, v598(0xffffffffffffffffffffffffffffffffffffffff)
    0x59d: v59d(0x20) = CONST 
    0x59f: v59f = ADD v59d(0x20), v57d(0x4)
    0x5a0: v5a0 = CALLDATALOAD v59f
    0x5a1: v5a1(0xcd8) = CONST 
    0x5a4: JUMP v5a1(0xcd8)

    Begin block 0xcd8
    prev=[0x58f], succ=[0xce9, 0xced]
    =================================
    0xcd9: vcd9(0x0) = CONST 
    0xcdb: vcdb(0x1) = CONST 
    0xcdd: vcdd(0x1) = CONST 
    0xcdf: vcdf(0xa0) = CONST 
    0xce1: vce1(0x10000000000000000000000000000000000000000) = SHL vcdf(0xa0), vcdd(0x1)
    0xce2: vce2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vce1(0x10000000000000000000000000000000000000000), vcdb(0x1)
    0xce4: vce4 = AND v59b, vce2(0xffffffffffffffffffffffffffffffffffffffff)
    0xce5: vce5(0xced) = CONST 
    0xce8: JUMPI vce5(0xced), vce4

    Begin block 0xce9
    prev=[0xcd8], succ=[]
    =================================
    0xce9: vce9(0x0) = CONST 
    0xcec: REVERT vce9(0x0), vce9(0x0)

    Begin block 0xced
    prev=[0xcd8], succ=[0xd07, 0xd26]
    =================================
    0xcee: vcee = CALLER 
    0xcef: vcef(0x0) = CONST 
    0xcf3: MSTORE vcef(0x0), vcee
    0xcf4: vcf4(0x20) = CONST 
    0xcf8: MSTORE vcf4(0x20), vcef(0x0)
    0xcf9: vcf9(0x40) = CONST 
    0xcfc: vcfc = SHA3 vcef(0x0), vcf9(0x40)
    0xcfd: vcfd = SLOAD vcfc
    0xcff: vcff = GT v5a0, vcfd
    0xd01: vd01 = ISZERO vcff
    0xd03: vd03(0xd26) = CONST 
    0xd06: JUMPI vd03(0xd26), vcff

    Begin block 0xd07
    prev=[0xced], succ=[0xd26]
    =================================
    0xd08: vd08(0x1) = CONST 
    0xd0a: vd0a(0x1) = CONST 
    0xd0c: vd0c(0xa0) = CONST 
    0xd0e: vd0e(0x10000000000000000000000000000000000000000) = SHL vd0c(0xa0), vd0a(0x1)
    0xd0f: vd0f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd0e(0x10000000000000000000000000000000000000000), vd08(0x1)
    0xd11: vd11 = AND v59b, vd0f(0xffffffffffffffffffffffffffffffffffffffff)
    0xd12: vd12(0x0) = CONST 
    0xd16: MSTORE vd12(0x0), vd11
    0xd17: vd17(0x20) = CONST 
    0xd1b: MSTORE vd17(0x20), vd12(0x0)
    0xd1c: vd1c(0x40) = CONST 
    0xd1f: vd1f = SHA3 vd12(0x0), vd1c(0x40)
    0xd20: vd20 = SLOAD vd1f
    0xd23: vd23 = ADD vd20, v5a0
    0xd24: vd24 = LT vd23, vd20
    0xd25: vd25 = ISZERO vd24
    0x524a: v524a(0xd26) = CONST 
    0x526a: JUMP v524a(0xd26)

    Begin block 0xd26
    prev=[0xced, 0xd07], succ=[0xd2b, 0xd2f]
    =================================
    0xd26_0x0: vd26_0 = PHI vd01, vd25
    0xd27: vd27(0xd2f) = CONST 
    0xd2a: JUMPI vd27(0xd2f), vd26_0

    Begin block 0xd2b
    prev=[0xd26], succ=[]
    =================================
    0xd2b: vd2b(0x0) = CONST 
    0xd2e: REVERT vd2b(0x0), vd2b(0x0)

    Begin block 0xd2f
    prev=[0xd26], succ=[0xd4f]
    =================================
    0xd30: vd30 = CALLER 
    0xd31: vd31(0x0) = CONST 
    0xd35: MSTORE vd31(0x0), vd30
    0xd36: vd36(0x20) = CONST 
    0xd3a: MSTORE vd36(0x20), vd31(0x0)
    0xd3b: vd3b(0x40) = CONST 
    0xd3e: vd3e = SHA3 vd31(0x0), vd3b(0x40)
    0xd3f: vd3f = SLOAD vd3e
    0xd40: vd40(0xd4f) = CONST 
    0xd45: vd45(0xffffffff) = CONST 
    0xd4a: vd4a(0x672) = CONST 
    0xd4d: vd4d(0x672) = AND vd4a(0x672), vd45(0xffffffff)
    0xd4e: vd4e_0 = CALLPRIVATE vd4d(0x672), v5a0, vd3f, vd40(0xd4f)

    Begin block 0xd4f
    prev=[0xd2f], succ=[0xd81]
    =================================
    0xd50: vd50 = CALLER 
    0xd51: vd51(0x0) = CONST 
    0xd55: MSTORE vd51(0x0), vd50
    0xd56: vd56(0x20) = CONST 
    0xd5a: MSTORE vd56(0x20), vd51(0x0)
    0xd5b: vd5b(0x40) = CONST 
    0xd5f: vd5f = SHA3 vd51(0x0), vd5b(0x40)
    0xd63: SSTORE vd5f, vd4e_0
    0xd64: vd64(0x1) = CONST 
    0xd66: vd66(0x1) = CONST 
    0xd68: vd68(0xa0) = CONST 
    0xd6a: vd6a(0x10000000000000000000000000000000000000000) = SHL vd68(0xa0), vd66(0x1)
    0xd6b: vd6b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd6a(0x10000000000000000000000000000000000000000), vd64(0x1)
    0xd6d: vd6d = AND v59b, vd6b(0xffffffffffffffffffffffffffffffffffffffff)
    0xd6f: MSTORE vd51(0x0), vd6d
    0xd70: vd70 = SHA3 vd51(0x0), vd5b(0x40)
    0xd71: vd71 = SLOAD vd70
    0xd72: vd72(0xd81) = CONST 
    0xd77: vd77(0xffffffff) = CONST 
    0xd7c: vd7c(0x65f) = CONST 
    0xd7f: vd7f(0x65f) = AND vd7c(0x65f), vd77(0xffffffff)
    0xd80: vd80_0 = CALLPRIVATE vd7f(0x65f), v5a0, vd71, vd72(0xd81)

    Begin block 0xd81
    prev=[0xd4f], succ=[0xe54e]
    =================================
    0xd82: vd82(0x1) = CONST 
    0xd84: vd84(0x1) = CONST 
    0xd86: vd86(0xa0) = CONST 
    0xd88: vd88(0x10000000000000000000000000000000000000000) = SHL vd86(0xa0), vd84(0x1)
    0xd89: vd89(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd88(0x10000000000000000000000000000000000000000), vd82(0x1)
    0xd8b: vd8b = AND v59b, vd89(0xffffffffffffffffffffffffffffffffffffffff)
    0xd8c: vd8c(0x0) = CONST 
    0xd90: MSTORE vd8c(0x0), vd8b
    0xd91: vd91(0x20) = CONST 
    0xd95: MSTORE vd91(0x20), vd8c(0x0)
    0xd96: vd96(0x40) = CONST 
    0xd9b: vd9b = SHA3 vd8c(0x0), vd96(0x40)
    0xd9f: SSTORE vd9b, vd80_0
    0xda1: vda1 = MLOAD vd96(0x40)
    0xda4: MSTORE vda1, v5a0
    0xda6: vda6 = MLOAD vd96(0x40)
    0xda9: vda9 = CALLER 
    0xdab: vdab(0x0) = CONST 
    0xdae: vdae = MLOAD vdab(0x0)
    0xdaf: vdaf(0x20) = CONST 
    0xdb1: vdb1(0xfc2) = CONST 
    0xdb9: MSTORE vdab(0x0), vdae
    0xdbd: vdbd = SUB vda1, vda6
    0xdc0: vdc0 = ADD vd91(0x20), vdbd
    0xdc2: LOG3 vda6, vdc0, v41b1c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vda9, vd8b
    0xdc4: vdc4(0x1) = CONST 
    0xdca: JUMP v57a(0xe54e)
    0x41b1c: v41b1c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xe54e
    prev=[0xd81], succ=[]
    =================================
    0xe54f: ve54f(0x40) = CONST 
    0xe552: ve552 = MLOAD ve54f(0x40)
    0xe554: ve554 = ISZERO vdc4(0x1)
    0xe555: ve555 = ISZERO ve554
    0xe557: MSTORE ve552, ve555
    0xe558: ve558 = MLOAD ve54f(0x40)
    0xe55c: ve55c = SUB ve552, ve558
    0xe55d: ve55d(0x20) = CONST 
    0xe55f: ve55f = ADD ve55d(0x20), ve55c
    0xe561: RETURN ve558, ve55f

}

function increaseApproval(address,uint256)() public {
    Begin block 0x5a5
    prev=[], succ=[0x5ad, 0x5b1]
    =================================
    0x5a6: v5a6 = CALLVALUE 
    0x5a8: v5a8 = ISZERO v5a6
    0x5a9: v5a9(0x5b1) = CONST 
    0x5ac: JUMPI v5a9(0x5b1), v5a8

    Begin block 0x5ad
    prev=[0x5a5], succ=[]
    =================================
    0x5ad: v5ad(0x0) = CONST 
    0x5b0: REVERT v5ad(0x0), v5ad(0x0)

    Begin block 0x5b1
    prev=[0x5a5], succ=[0x5c4, 0x5c8]
    =================================
    0x5b3: v5b3(0xe581) = CONST 
    0x5b6: v5b6(0x4) = CONST 
    0x5b9: v5b9 = CALLDATASIZE 
    0x5ba: v5ba = SUB v5b9, v5b6(0x4)
    0x5bb: v5bb(0x40) = CONST 
    0x5be: v5be = LT v5ba, v5bb(0x40)
    0x5bf: v5bf = ISZERO v5be
    0x5c0: v5c0(0x5c8) = CONST 
    0x5c3: JUMPI v5c0(0x5c8), v5bf

    Begin block 0x5c4
    prev=[0x5b1], succ=[]
    =================================
    0x5c4: v5c4(0x0) = CONST 
    0x5c7: REVERT v5c4(0x0), v5c4(0x0)

    Begin block 0x5c8
    prev=[0x5b1], succ=[0xdcb]
    =================================
    0x5ca: v5ca(0x1) = CONST 
    0x5cc: v5cc(0x1) = CONST 
    0x5ce: v5ce(0xa0) = CONST 
    0x5d0: v5d0(0x10000000000000000000000000000000000000000) = SHL v5ce(0xa0), v5cc(0x1)
    0x5d1: v5d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d0(0x10000000000000000000000000000000000000000), v5ca(0x1)
    0x5d3: v5d3 = CALLDATALOAD v5b6(0x4)
    0x5d4: v5d4 = AND v5d3, v5d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d6: v5d6(0x20) = CONST 
    0x5d8: v5d8 = ADD v5d6(0x20), v5b6(0x4)
    0x5d9: v5d9 = CALLDATALOAD v5d8
    0x5da: v5da(0xdcb) = CONST 
    0x5dd: JUMP v5da(0xdcb)

    Begin block 0xdcb
    prev=[0x5c8], succ=[0xdff]
    =================================
    0xdcc: vdcc = CALLER 
    0xdcd: vdcd(0x0) = CONST 
    0xdd1: MSTORE vdcd(0x0), vdcc
    0xdd2: vdd2(0x2) = CONST 
    0xdd4: vdd4(0x20) = CONST 
    0xdd8: MSTORE vdd4(0x20), vdd2(0x2)
    0xdd9: vdd9(0x40) = CONST 
    0xddd: vddd = SHA3 vdcd(0x0), vdd9(0x40)
    0xdde: vdde(0x1) = CONST 
    0xde0: vde0(0x1) = CONST 
    0xde2: vde2(0xa0) = CONST 
    0xde4: vde4(0x10000000000000000000000000000000000000000) = SHL vde2(0xa0), vde0(0x1)
    0xde5: vde5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vde4(0x10000000000000000000000000000000000000000), vdde(0x1)
    0xde7: vde7 = AND v5d4, vde5(0xffffffffffffffffffffffffffffffffffffffff)
    0xde9: MSTORE vdcd(0x0), vde7
    0xdec: MSTORE vdd4(0x20), vddd
    0xdee: vdee = SHA3 vdcd(0x0), vdd9(0x40)
    0xdef: vdef = SLOAD vdee
    0xdf0: vdf0(0xdff) = CONST 
    0xdf5: vdf5(0xffffffff) = CONST 
    0xdfa: vdfa(0x65f) = CONST 
    0xdfd: vdfd(0x65f) = AND vdfa(0x65f), vdf5(0xffffffff)
    0xdfe: vdfe_0 = CALLPRIVATE vdfd(0x65f), v5d9, vdef, vdf0(0xdff)

    Begin block 0xdff
    prev=[0xdcb], succ=[0xe581]
    =================================
    0xe00: ve00 = CALLER 
    0xe01: ve01(0x0) = CONST 
    0xe05: MSTORE ve01(0x0), ve00
    0xe06: ve06(0x2) = CONST 
    0xe08: ve08(0x20) = CONST 
    0xe0c: MSTORE ve08(0x20), ve06(0x2)
    0xe0d: ve0d(0x40) = CONST 
    0xe11: ve11 = SHA3 ve01(0x0), ve0d(0x40)
    0xe12: ve12(0x1) = CONST 
    0xe14: ve14(0x1) = CONST 
    0xe16: ve16(0xa0) = CONST 
    0xe18: ve18(0x10000000000000000000000000000000000000000) = SHL ve16(0xa0), ve14(0x1)
    0xe19: ve19(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve18(0x10000000000000000000000000000000000000000), ve12(0x1)
    0xe1b: ve1b = AND v5d4, ve19(0xffffffffffffffffffffffffffffffffffffffff)
    0xe1e: MSTORE ve01(0x0), ve1b
    0xe21: MSTORE ve08(0x20), ve11
    0xe25: ve25 = SHA3 ve01(0x0), ve0d(0x40)
    0xe28: SSTORE ve25, vdfe_0
    0xe2a: ve2a = MLOAD ve0d(0x40)
    0xe2d: MSTORE ve2a, vdfe_0
    0xe2e: ve2e = MLOAD ve0d(0x40)
    0xe31: ve31(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xe56: ve56 = SUB ve2a, ve2e
    0xe59: ve59 = ADD ve08(0x20), ve56
    0xe5b: LOG3 ve2e, ve59, ve31(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), ve00, ve1b
    0xe5d: ve5d(0x1) = CONST 
    0xe63: JUMP v5b3(0xe581)

    Begin block 0xe581
    prev=[0xdff], succ=[]
    =================================
    0xe582: ve582(0x40) = CONST 
    0xe585: ve585 = MLOAD ve582(0x40)
    0xe587: ve587 = ISZERO ve5d(0x1)
    0xe588: ve588 = ISZERO ve587
    0xe58a: MSTORE ve585, ve588
    0xe58b: ve58b = MLOAD ve582(0x40)
    0xe58f: ve58f = SUB ve585, ve58b
    0xe590: ve590(0x20) = CONST 
    0xe592: ve592 = ADD ve590(0x20), ve58f
    0xe594: RETURN ve58b, ve592

}

function allowance(address,address)() public {
    Begin block 0x5de
    prev=[], succ=[0x5e6, 0x5ea]
    =================================
    0x5df: v5df = CALLVALUE 
    0x5e1: v5e1 = ISZERO v5df
    0x5e2: v5e2(0x5ea) = CONST 
    0x5e5: JUMPI v5e2(0x5ea), v5e1

    Begin block 0x5e6
    prev=[0x5de], succ=[]
    =================================
    0x5e6: v5e6(0x0) = CONST 
    0x5e9: REVERT v5e6(0x0), v5e6(0x0)

    Begin block 0x5ea
    prev=[0x5de], succ=[0x5fd, 0x601]
    =================================
    0x5ec: v5ec(0xe5b4) = CONST 
    0x5ef: v5ef(0x4) = CONST 
    0x5f2: v5f2 = CALLDATASIZE 
    0x5f3: v5f3 = SUB v5f2, v5ef(0x4)
    0x5f4: v5f4(0x40) = CONST 
    0x5f7: v5f7 = LT v5f3, v5f4(0x40)
    0x5f8: v5f8 = ISZERO v5f7
    0x5f9: v5f9(0x601) = CONST 
    0x5fc: JUMPI v5f9(0x601), v5f8

    Begin block 0x5fd
    prev=[0x5ea], succ=[]
    =================================
    0x5fd: v5fd(0x0) = CONST 
    0x600: REVERT v5fd(0x0), v5fd(0x0)

    Begin block 0x601
    prev=[0x5ea], succ=[0xe64]
    =================================
    0x603: v603(0x1) = CONST 
    0x605: v605(0x1) = CONST 
    0x607: v607(0xa0) = CONST 
    0x609: v609(0x10000000000000000000000000000000000000000) = SHL v607(0xa0), v605(0x1)
    0x60a: v60a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v609(0x10000000000000000000000000000000000000000), v603(0x1)
    0x60c: v60c = CALLDATALOAD v5ef(0x4)
    0x60e: v60e = AND v60a(0xffffffffffffffffffffffffffffffffffffffff), v60c
    0x610: v610(0x20) = CONST 
    0x612: v612 = ADD v610(0x20), v5ef(0x4)
    0x613: v613 = CALLDATALOAD v612
    0x614: v614 = AND v613, v60a(0xffffffffffffffffffffffffffffffffffffffff)
    0x615: v615(0xe64) = CONST 
    0x618: JUMP v615(0xe64)

    Begin block 0xe64
    prev=[0x601], succ=[0xe5b4]
    =================================
    0xe65: ve65(0x1) = CONST 
    0xe67: ve67(0x1) = CONST 
    0xe69: ve69(0xa0) = CONST 
    0xe6b: ve6b(0x10000000000000000000000000000000000000000) = SHL ve69(0xa0), ve67(0x1)
    0xe6c: ve6c(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve6b(0x10000000000000000000000000000000000000000), ve65(0x1)
    0xe6f: ve6f = AND ve6c(0xffffffffffffffffffffffffffffffffffffffff), v60e
    0xe70: ve70(0x0) = CONST 
    0xe74: MSTORE ve70(0x0), ve6f
    0xe75: ve75(0x2) = CONST 
    0xe77: ve77(0x20) = CONST 
    0xe7b: MSTORE ve77(0x20), ve75(0x2)
    0xe7c: ve7c(0x40) = CONST 
    0xe80: ve80 = SHA3 ve70(0x0), ve7c(0x40)
    0xe84: ve84 = AND ve6c(0xffffffffffffffffffffffffffffffffffffffff), v614
    0xe86: MSTORE ve70(0x0), ve84
    0xe8a: MSTORE ve77(0x20), ve80
    0xe8b: ve8b = SHA3 ve70(0x0), ve7c(0x40)
    0xe8c: ve8c = SLOAD ve8b
    0xe8e: JUMP v5ec(0xe5b4)

    Begin block 0xe5b4
    prev=[0xe64], succ=[]
    =================================
    0xe5b5: ve5b5(0x40) = CONST 
    0xe5b8: ve5b8 = MLOAD ve5b5(0x40)
    0xe5bb: MSTORE ve5b8, ve8c
    0xe5bc: ve5bc = MLOAD ve5b5(0x40)
    0xe5c0: ve5c0 = SUB ve5b8, ve5bc
    0xe5c1: ve5c1(0x20) = CONST 
    0xe5c3: ve5c3 = ADD ve5c1(0x20), ve5c0
    0xe5c5: RETURN ve5bc, ve5c3

}

function transferOwnership(address)() public {
    Begin block 0x619
    prev=[], succ=[0x621, 0x625]
    =================================
    0x61a: v61a = CALLVALUE 
    0x61c: v61c = ISZERO v61a
    0x61d: v61d(0x625) = CONST 
    0x620: JUMPI v61d(0x625), v61c

    Begin block 0x621
    prev=[0x619], succ=[]
    =================================
    0x621: v621(0x0) = CONST 
    0x624: REVERT v621(0x0), v621(0x0)

    Begin block 0x625
    prev=[0x619], succ=[0x638, 0x63c]
    =================================
    0x627: v627(0xe5e5) = CONST 
    0x62a: v62a(0x4) = CONST 
    0x62d: v62d = CALLDATASIZE 
    0x62e: v62e = SUB v62d, v62a(0x4)
    0x62f: v62f(0x20) = CONST 
    0x632: v632 = LT v62e, v62f(0x20)
    0x633: v633 = ISZERO v632
    0x634: v634(0x63c) = CONST 
    0x637: JUMPI v634(0x63c), v633

    Begin block 0x638
    prev=[0x625], succ=[]
    =================================
    0x638: v638(0x0) = CONST 
    0x63b: REVERT v638(0x0), v638(0x0)

    Begin block 0x63c
    prev=[0x625], succ=[0xe5e5]
    =================================
    0x63e: v63e = CALLDATALOAD v62a(0x4)
    0x63f: v63f(0x1) = CONST 
    0x641: v641(0x1) = CONST 
    0x643: v643(0xa0) = CONST 
    0x645: v645(0x10000000000000000000000000000000000000000) = SHL v643(0xa0), v641(0x1)
    0x646: v646(0xffffffffffffffffffffffffffffffffffffffff) = SUB v645(0x10000000000000000000000000000000000000000), v63f(0x1)
    0x647: v647 = AND v646(0xffffffffffffffffffffffffffffffffffffffff), v63e
    0x648: v648(0xe8f) = CONST 
    0x64b: CALLPRIVATE v648(0xe8f), v647, v627(0xe5e5)

    Begin block 0xe5e5
    prev=[0x63c], succ=[]
    =================================
    0xe5e6: STOP 

}

function 0x64c(v64carg0, v64carg1, v64carg2) private {
    Begin block 0x64c
    prev=[], succ=[0x656, 0x657]
    =================================
    0x64d: v64d(0x0) = CONST 
    0x652: v652(0x657) = CONST 
    0x655: JUMPI v652(0x657), v64carg0

    Begin block 0x656
    prev=[0x64c], succ=[]
    =================================
    0x656: THROW 

    Begin block 0x657
    prev=[0x64c], succ=[]
    =================================
    0x658: v658 = DIV v64carg1, v64carg0
    0x65e: RETURNPRIVATE v64carg2, v658

}

function 0x65f(v65farg0, v65farg1, v65farg2) private {
    Begin block 0x65f
    prev=[], succ=[0x66b, 0x66c]
    =================================
    0x662: v662 = ADD v65farg0, v65farg1
    0x665: v665 = LT v662, v65farg1
    0x666: v666 = ISZERO v665
    0x667: v667(0x66c) = CONST 
    0x66a: JUMPI v667(0x66c), v666

    Begin block 0x66b
    prev=[0x65f], succ=[]
    =================================
    0x66b: THROW 

    Begin block 0x66c
    prev=[0x65f], succ=[]
    =================================
    0x671: RETURNPRIVATE v65farg2, v662

}

function 0x672(v672arg0, v672arg1, v672arg2) private {
    Begin block 0x672
    prev=[], succ=[0x67d, 0x67e]
    =================================
    0x673: v673(0x0) = CONST 
    0x677: v677 = GT v672arg0, v672arg1
    0x678: v678 = ISZERO v677
    0x679: v679(0x67e) = CONST 
    0x67c: JUMPI v679(0x67e), v678

    Begin block 0x67d
    prev=[0x672], succ=[]
    =================================
    0x67d: THROW 

    Begin block 0x67e
    prev=[0x672], succ=[]
    =================================
    0x681: v681 = SUB v672arg1, v672arg0
    0x683: RETURNPRIVATE v672arg2, v681

}

function 0x81c(v81carg0) private {
    Begin block 0x81c
    prev=[], succ=[0x832, 0x833]
    =================================
    0x81d: v81d(0x3) = CONST 
    0x81f: v81f = SLOAD v81d(0x3)
    0x820: v820(0x0) = CONST 
    0x823: v823(0x1) = CONST 
    0x825: v825(0x1) = CONST 
    0x827: v827(0xa0) = CONST 
    0x829: v829(0x10000000000000000000000000000000000000000) = SHL v827(0xa0), v825(0x1)
    0x82a: v82a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v829(0x10000000000000000000000000000000000000000), v823(0x1)
    0x82b: v82b = AND v82a(0xffffffffffffffffffffffffffffffffffffffff), v81f
    0x82c: v82c = CALLER 
    0x82d: v82d = EQ v82c, v82b
    0x82e: v82e(0x833) = CONST 
    0x831: JUMPI v82e(0x833), v82d

    Begin block 0x832
    prev=[0x81c], succ=[]
    =================================
    0x832: THROW 

    Begin block 0x833
    prev=[0x81c], succ=[0xe66c]
    =================================
    0x835: v835(0xa) = CONST 
    0x838: v838 = SLOAD v835(0xa)
    0x839: v839(0xff) = CONST 
    0x83b: v83b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v839(0xff)
    0x83c: v83c = AND v83b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v838
    0x83d: v83d(0x1) = CONST 
    0x841: v841 = OR v83d(0x1), v83c
    0x844: SSTORE v835(0xa), v841
    0x344a: v344a(0xe66c) = CONST 
    0x346a: JUMP v344a(0xe66c)

    Begin block 0xe66c
    prev=[0x833], succ=[]
    =================================
    0xe66e: RETURNPRIVATE v81carg0, v83d(0x1)

}

function 0xa45(va45arg0) private {
    Begin block 0xa45
    prev=[], succ=[0xa5b, 0xa5c]
    =================================
    0xa46: va46(0x3) = CONST 
    0xa48: va48 = SLOAD va46(0x3)
    0xa49: va49(0x0) = CONST 
    0xa4c: va4c(0x1) = CONST 
    0xa4e: va4e(0x1) = CONST 
    0xa50: va50(0xa0) = CONST 
    0xa52: va52(0x10000000000000000000000000000000000000000) = SHL va50(0xa0), va4e(0x1)
    0xa53: va53(0xffffffffffffffffffffffffffffffffffffffff) = SUB va52(0x10000000000000000000000000000000000000000), va4c(0x1)
    0xa54: va54 = AND va53(0xffffffffffffffffffffffffffffffffffffffff), va48
    0xa55: va55 = CALLER 
    0xa56: va56 = EQ va55, va54
    0xa57: va57(0xa5c) = CONST 
    0xa5a: JUMPI va57(0xa5c), va56

    Begin block 0xa5b
    prev=[0xa45], succ=[]
    =================================
    0xa5b: THROW 

    Begin block 0xa5c
    prev=[0xa45], succ=[0xa92, 0xa99]
    =================================
    0xa5d: va5d(0x6) = CONST 
    0xa5f: va5f = SLOAD va5d(0x6)
    0xa60: va60(0x40) = CONST 
    0xa62: va62 = MLOAD va60(0x40)
    0xa63: va63(0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02) = CONST 
    0xa7a: va7a = ISZERO va5f
    0xa7b: va7b(0x8fc) = CONST 
    0xa7e: va7e = MUL va7b(0x8fc), va7a
    0xa80: va80(0x0) = CONST 
    0xa88: va88 = CALL va7e, va63(0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02), va5f, va62, va80(0x0), va62, va80(0x0)
    0xa8e: va8e(0xa99) = CONST 
    0xa91: JUMPI va8e(0xa99), va88

    Begin block 0xa92
    prev=[0xa5c], succ=[0xe606]
    =================================
    0xa93: va93(0x0) = CONST 
    0xa95: va95(0xe606) = CONST 
    0xa98: JUMP va95(0xe606)

    Begin block 0xe606
    prev=[0xa92], succ=[]
    =================================
    0xe608: RETURNPRIVATE va45arg0, va93(0x0)

    Begin block 0xa99
    prev=[0xa5c], succ=[]
    =================================
    0xa9b: va9b(0x0) = CONST 
    0xa9d: va9d(0x6) = CONST 
    0xa9f: SSTORE va9d(0x6), va9b(0x0)
    0xaa0: vaa0(0x1) = CONST 
    0xaa3: RETURNPRIVATE va45arg0, vaa0(0x1)

}

function 0xaaa(vaaaarg0, vaaaarg1) private {
    Begin block 0xaaa
    prev=[], succ=[0xe628]
    =================================
    0xaab: vaab(0xe628) = CONST 
    0xaae: vaae = CALLER 
    0xab0: vab0(0xed2) = CONST 
    0xab3: CALLPRIVATE vab0(0xed2), vaaaarg0, vaae, vaab(0xe628)

    Begin block 0xe628
    prev=[0xaaa], succ=[]
    =================================
    0xe62a: RETURNPRIVATE vaaaarg1

}

function 0xbd4(vbd4arg0, vbd4arg1, vbd4arg2) private {
    Begin block 0xbd4
    prev=[], succ=[0xc00, 0xc04]
    =================================
    0xbd5: vbd5(0x1) = CONST 
    0xbd7: vbd7(0x1) = CONST 
    0xbd9: vbd9(0xa0) = CONST 
    0xbdb: vbdb(0x10000000000000000000000000000000000000000) = SHL vbd9(0xa0), vbd7(0x1)
    0xbdc: vbdc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbdb(0x10000000000000000000000000000000000000000), vbd5(0x1)
    0xbde: vbde = AND vbd4arg1, vbdc(0xffffffffffffffffffffffffffffffffffffffff)
    0xbdf: vbdf(0x0) = CONST 
    0xbe3: MSTORE vbdf(0x0), vbde
    0xbe4: vbe4(0x2) = CONST 
    0xbe6: vbe6(0x20) = CONST 
    0xbea: MSTORE vbe6(0x20), vbe4(0x2)
    0xbeb: vbeb(0x40) = CONST 
    0xbef: vbef = SHA3 vbdf(0x0), vbeb(0x40)
    0xbf0: vbf0 = CALLER 
    0xbf2: MSTORE vbdf(0x0), vbf0
    0xbf5: MSTORE vbe6(0x20), vbef
    0xbf7: vbf7 = SHA3 vbdf(0x0), vbeb(0x40)
    0xbf8: vbf8 = SLOAD vbf7
    0xbfa: vbfa = GT vbd4arg0, vbf8
    0xbfb: vbfb = ISZERO vbfa
    0xbfc: vbfc(0xc04) = CONST 
    0xbff: JUMPI vbfc(0xc04), vbfb

    Begin block 0xc00
    prev=[0xbd4], succ=[]
    =================================
    0xc00: vc00(0x0) = CONST 
    0xc03: REVERT vc00(0x0), vc00(0x0)

    Begin block 0xc04
    prev=[0xbd4], succ=[0xc38]
    =================================
    0xc05: vc05(0x1) = CONST 
    0xc07: vc07(0x1) = CONST 
    0xc09: vc09(0xa0) = CONST 
    0xc0b: vc0b(0x10000000000000000000000000000000000000000) = SHL vc09(0xa0), vc07(0x1)
    0xc0c: vc0c(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc0b(0x10000000000000000000000000000000000000000), vc05(0x1)
    0xc0e: vc0e = AND vbd4arg1, vc0c(0xffffffffffffffffffffffffffffffffffffffff)
    0xc0f: vc0f(0x0) = CONST 
    0xc13: MSTORE vc0f(0x0), vc0e
    0xc14: vc14(0x2) = CONST 
    0xc16: vc16(0x20) = CONST 
    0xc1a: MSTORE vc16(0x20), vc14(0x2)
    0xc1b: vc1b(0x40) = CONST 
    0xc1f: vc1f = SHA3 vc0f(0x0), vc1b(0x40)
    0xc20: vc20 = CALLER 
    0xc22: MSTORE vc0f(0x0), vc20
    0xc25: MSTORE vc16(0x20), vc1f
    0xc27: vc27 = SHA3 vc0f(0x0), vc1b(0x40)
    0xc28: vc28 = SLOAD vc27
    0xc29: vc29(0xc38) = CONST 
    0xc2e: vc2e(0xffffffff) = CONST 
    0xc33: vc33(0x672) = CONST 
    0xc36: vc36(0x672) = AND vc33(0x672), vc2e(0xffffffff)
    0xc37: vc37_0 = CALLPRIVATE vc36(0x672), vbd4arg0, vc28, vc29(0xc38)

    Begin block 0xc38
    prev=[0xc04], succ=[0xc66]
    =================================
    0xc39: vc39(0x1) = CONST 
    0xc3b: vc3b(0x1) = CONST 
    0xc3d: vc3d(0xa0) = CONST 
    0xc3f: vc3f(0x10000000000000000000000000000000000000000) = SHL vc3d(0xa0), vc3b(0x1)
    0xc40: vc40(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc3f(0x10000000000000000000000000000000000000000), vc39(0x1)
    0xc42: vc42 = AND vbd4arg1, vc40(0xffffffffffffffffffffffffffffffffffffffff)
    0xc43: vc43(0x0) = CONST 
    0xc47: MSTORE vc43(0x0), vc42
    0xc48: vc48(0x2) = CONST 
    0xc4a: vc4a(0x20) = CONST 
    0xc4e: MSTORE vc4a(0x20), vc48(0x2)
    0xc4f: vc4f(0x40) = CONST 
    0xc53: vc53 = SHA3 vc43(0x0), vc4f(0x40)
    0xc54: vc54 = CALLER 
    0xc56: MSTORE vc43(0x0), vc54
    0xc59: MSTORE vc4a(0x20), vc53
    0xc5b: vc5b = SHA3 vc43(0x0), vc4f(0x40)
    0xc5c: SSTORE vc5b, vc37_0
    0xc5d: vc5d(0xc66) = CONST 
    0xc62: vc62(0xed2) = CONST 
    0xc65: CALLPRIVATE vc62(0xed2), vbd4arg0, vbd4arg1, vc5d(0xc66)

    Begin block 0xc66
    prev=[0xc38], succ=[]
    =================================
    0xc69: RETURNPRIVATE vbd4arg2

}

function 0xe8f(ve8farg0, ve8farg1) private {
    Begin block 0xe8f
    prev=[], succ=[0xea2, 0xea3]
    =================================
    0xe90: ve90(0x3) = CONST 
    0xe92: ve92 = SLOAD ve90(0x3)
    0xe93: ve93(0x1) = CONST 
    0xe95: ve95(0x1) = CONST 
    0xe97: ve97(0xa0) = CONST 
    0xe99: ve99(0x10000000000000000000000000000000000000000) = SHL ve97(0xa0), ve95(0x1)
    0xe9a: ve9a(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve99(0x10000000000000000000000000000000000000000), ve93(0x1)
    0xe9b: ve9b = AND ve9a(0xffffffffffffffffffffffffffffffffffffffff), ve92
    0xe9c: ve9c = CALLER 
    0xe9d: ve9d = EQ ve9c, ve9b
    0xe9e: ve9e(0xea3) = CONST 
    0xea1: JUMPI ve9e(0xea3), ve9d

    Begin block 0xea2
    prev=[0xe8f], succ=[]
    =================================
    0xea2: THROW 

    Begin block 0xea3
    prev=[0xe8f], succ=[0xeb3, 0xe64a]
    =================================
    0xea4: vea4(0x1) = CONST 
    0xea6: vea6(0x1) = CONST 
    0xea8: vea8(0xa0) = CONST 
    0xeaa: veaa(0x10000000000000000000000000000000000000000) = SHL vea8(0xa0), vea6(0x1)
    0xeab: veab(0xffffffffffffffffffffffffffffffffffffffff) = SUB veaa(0x10000000000000000000000000000000000000000), vea4(0x1)
    0xead: vead = AND ve8farg0, veab(0xffffffffffffffffffffffffffffffffffffffff)
    0xeae: veae = ISZERO vead
    0xeaf: veaf(0xe64a) = CONST 
    0xeb2: JUMPI veaf(0xe64a), veae

    Begin block 0xeb3
    prev=[0xea3], succ=[]
    =================================
    0xeb3: veb3(0x3) = CONST 
    0xeb6: veb6 = SLOAD veb3(0x3)
    0xeb7: veb7(0x1) = CONST 
    0xeb9: veb9(0x1) = CONST 
    0xebb: vebb(0xa0) = CONST 
    0xebd: vebd(0x10000000000000000000000000000000000000000) = SHL vebb(0xa0), veb9(0x1)
    0xebe: vebe(0xffffffffffffffffffffffffffffffffffffffff) = SUB vebd(0x10000000000000000000000000000000000000000), veb7(0x1)
    0xec0: vec0 = AND ve8farg0, vebe(0xffffffffffffffffffffffffffffffffffffffff)
    0xec1: vec1(0x1) = CONST 
    0xec3: vec3(0x1) = CONST 
    0xec5: vec5(0xa0) = CONST 
    0xec7: vec7(0x10000000000000000000000000000000000000000) = SHL vec5(0xa0), vec3(0x1)
    0xec8: vec8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vec7(0x10000000000000000000000000000000000000000), vec1(0x1)
    0xec9: vec9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vec8(0xffffffffffffffffffffffffffffffffffffffff)
    0xecc: vecc = AND veb6, vec9(0xffffffffffffffffffffffff0000000000000000000000000000000000000000)
    0xecd: vecd = OR vecc, vec0
    0xecf: SSTORE veb3(0x3), vecd
    0xed1: RETURNPRIVATE ve8farg1

    Begin block 0xe64a
    prev=[0xea3], succ=[]
    =================================
    0xe64c: RETURNPRIVATE ve8farg1

}

function 0xed2(ved2arg0, ved2arg1, ved2arg2) private {
    Begin block 0xed2
    prev=[], succ=[0xef3, 0xef7]
    =================================
    0xed3: ved3(0x1) = CONST 
    0xed5: ved5(0x1) = CONST 
    0xed7: ved7(0xa0) = CONST 
    0xed9: ved9(0x10000000000000000000000000000000000000000) = SHL ved7(0xa0), ved5(0x1)
    0xeda: veda(0xffffffffffffffffffffffffffffffffffffffff) = SUB ved9(0x10000000000000000000000000000000000000000), ved3(0x1)
    0xedc: vedc = AND ved2arg1, veda(0xffffffffffffffffffffffffffffffffffffffff)
    0xedd: vedd(0x0) = CONST 
    0xee1: MSTORE vedd(0x0), vedc
    0xee2: vee2(0x20) = CONST 
    0xee6: MSTORE vee2(0x20), vedd(0x0)
    0xee7: vee7(0x40) = CONST 
    0xeea: veea = SHA3 vedd(0x0), vee7(0x40)
    0xeeb: veeb = SLOAD veea
    0xeed: veed = GT ved2arg0, veeb
    0xeee: veee = ISZERO veed
    0xeef: veef(0xef7) = CONST 
    0xef2: JUMPI veef(0xef7), veee

    Begin block 0xef3
    prev=[0xed2], succ=[]
    =================================
    0xef3: vef3(0x0) = CONST 
    0xef6: REVERT vef3(0x0), vef3(0x0)

    Begin block 0xef7
    prev=[0xed2], succ=[0xf20]
    =================================
    0xef8: vef8(0x1) = CONST 
    0xefa: vefa(0x1) = CONST 
    0xefc: vefc(0xa0) = CONST 
    0xefe: vefe(0x10000000000000000000000000000000000000000) = SHL vefc(0xa0), vefa(0x1)
    0xeff: veff(0xffffffffffffffffffffffffffffffffffffffff) = SUB vefe(0x10000000000000000000000000000000000000000), vef8(0x1)
    0xf01: vf01 = AND ved2arg1, veff(0xffffffffffffffffffffffffffffffffffffffff)
    0xf02: vf02(0x0) = CONST 
    0xf06: MSTORE vf02(0x0), vf01
    0xf07: vf07(0x20) = CONST 
    0xf0b: MSTORE vf07(0x20), vf02(0x0)
    0xf0c: vf0c(0x40) = CONST 
    0xf0f: vf0f = SHA3 vf02(0x0), vf0c(0x40)
    0xf10: vf10 = SLOAD vf0f
    0xf11: vf11(0xf20) = CONST 
    0xf16: vf16(0xffffffff) = CONST 
    0xf1b: vf1b(0x672) = CONST 
    0xf1e: vf1e(0x672) = AND vf1b(0x672), vf16(0xffffffff)
    0xf1f: vf1f_0 = CALLPRIVATE vf1e(0x672), ved2arg0, vf10, vf11(0xf20)

    Begin block 0xf20
    prev=[0xef7], succ=[0xf4c]
    =================================
    0xf21: vf21(0x1) = CONST 
    0xf23: vf23(0x1) = CONST 
    0xf25: vf25(0xa0) = CONST 
    0xf27: vf27(0x10000000000000000000000000000000000000000) = SHL vf25(0xa0), vf23(0x1)
    0xf28: vf28(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf27(0x10000000000000000000000000000000000000000), vf21(0x1)
    0xf2a: vf2a = AND ved2arg1, vf28(0xffffffffffffffffffffffffffffffffffffffff)
    0xf2b: vf2b(0x0) = CONST 
    0xf2f: MSTORE vf2b(0x0), vf2a
    0xf30: vf30(0x20) = CONST 
    0xf34: MSTORE vf30(0x20), vf2b(0x0)
    0xf35: vf35(0x40) = CONST 
    0xf38: vf38 = SHA3 vf2b(0x0), vf35(0x40)
    0xf39: SSTORE vf38, vf1f_0
    0xf3a: vf3a(0x1) = CONST 
    0xf3c: vf3c = SLOAD vf3a(0x1)
    0xf3d: vf3d(0xf4c) = CONST 
    0xf42: vf42(0xffffffff) = CONST 
    0xf47: vf47(0x672) = CONST 
    0xf4a: vf4a(0x672) = AND vf47(0x672), vf42(0xffffffff)
    0xf4b: vf4b_0 = CALLPRIVATE vf4a(0x672), ved2arg0, vf3c, vf3d(0xf4c)

    Begin block 0xf4c
    prev=[0xf20], succ=[]
    =================================
    0xf4d: vf4d(0x1) = CONST 
    0xf4f: SSTORE vf4d(0x1), vf4b_0
    0xf50: vf50(0x40) = CONST 
    0xf53: vf53 = MLOAD vf50(0x40)
    0xf56: MSTORE vf53, ved2arg0
    0xf58: vf58 = MLOAD vf50(0x40)
    0xf59: vf59(0x1) = CONST 
    0xf5b: vf5b(0x1) = CONST 
    0xf5d: vf5d(0xa0) = CONST 
    0xf5f: vf5f(0x10000000000000000000000000000000000000000) = SHL vf5d(0xa0), vf5b(0x1)
    0xf60: vf60(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf5f(0x10000000000000000000000000000000000000000), vf59(0x1)
    0xf62: vf62 = AND ved2arg1, vf60(0xffffffffffffffffffffffffffffffffffffffff)
    0xf64: vf64(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xf89: vf89 = SUB vf53, vf58
    0xf8a: vf8a(0x20) = CONST 
    0xf8c: vf8c = ADD vf8a(0x20), vf89
    0xf8e: LOG2 vf58, vf8c, vf64(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), vf62
    0xf8f: vf8f(0x40) = CONST 
    0xf92: vf92 = MLOAD vf8f(0x40)
    0xf95: MSTORE vf92, ved2arg0
    0xf97: vf97 = MLOAD vf8f(0x40)
    0xf98: vf98(0x0) = CONST 
    0xf9b: vf9b(0x1) = CONST 
    0xf9d: vf9d(0x1) = CONST 
    0xf9f: vf9f(0xa0) = CONST 
    0xfa1: vfa1(0x10000000000000000000000000000000000000000) = SHL vf9f(0xa0), vf9d(0x1)
    0xfa2: vfa2(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfa1(0x10000000000000000000000000000000000000000), vf9b(0x1)
    0xfa4: vfa4 = AND ved2arg1, vfa2(0xffffffffffffffffffffffffffffffffffffffff)
    0xfa6: vfa6(0x0) = CONST 
    0xfa9: vfa9 = MLOAD vfa6(0x0)
    0xfaa: vfaa(0x20) = CONST 
    0xfac: vfac(0xfc2) = CONST 
    0xfb4: MSTORE vfa6(0x0), vfa9
    0xfb8: vfb8 = SUB vf92, vf97
    0xfb9: vfb9(0x20) = CONST 
    0xfbb: vfbb = ADD vfb9(0x20), vfb8
    0xfbd: LOG3 vf97, vfbb, v42f1c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vfa4, vf98(0x0)
    0xfc0: RETURNPRIVATE ved2arg2
    0x42f1c: v42f1c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

}

