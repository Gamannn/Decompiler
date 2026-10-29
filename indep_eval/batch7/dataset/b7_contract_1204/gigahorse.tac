// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1204
// Public functions (36):
//   INIT_DATE()  [0xb642d58f]
//   IS_SIGNATORY(address)  [0xd65e3e7]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveBountyTransfer(address)  [0x257ef522]
//   approveCompanyAllocation(address)  [0xce158ba2]
//   approvePartnerAllocation(address)  [0x6da246ac]
//   approvePauseChange(bool)  [0xda26c241]
//   balanceOf(address)  [0x70a08231]
//   circulatingSupply()  [0x9358928b]
//   claimTokens()  [0x48c54b9d]
//   decimals()  [0x313ce567]
//   erc20TokenTransfer(address,address)  [0xb07ee0d2]
//   fallback()  [0x00000000]
//   getBountyTransfers(uint256)  [0xe78d6306]
//   getCompanyAllocation(uint256)  [0x24eb4b]
//   getPartnerAllocation(uint256)  [0xdc5b87cf]
//   getRemainingBountyTokens()  [0x552a41a3]
//   getRemainingCompanyTokensAllocation()  [0xd032623]
//   getRemainingPartnerTokensAllocation()  [0x44f96b36]
//   name()  [0x6fdde03]
//   pauseProposer()  [0x5763ff7]
//   paused()  [0x5c975abb]
//   proposeBountyTransfer(address,uint256)  [0x639bd0bf]
//   proposeCompanyAllocation(address,uint256)  [0x8c0e299a]
//   proposePartnerAllocation(address,uint256)  [0xa47fcc7c]
//   proposePauseChange(bool)  [0xc06fff76]
//   rejectBountyTransfer(address)  [0xbe0f27cf]
//   rejectCompanyAllocation(address)  [0x4a7e00de]
//   rejectPartnerAllocation(address)  [0x950f9813]
//   rejectPauseChange(bool)  [0xe981c803]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transfer(address,uint256,bytes)  [0xbe45fd62]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (10 entries):
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, type: mapping (uint256 => bool)   [from StorageOffset_Type]
//   slot 0x8, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x8_0_0]
//   slot 0x8, bytes 1-20, width 20 bytes (address-sized)   [stor0x8_1_20]
//   slot 0x9, bytes 0-19, width 20 bytes (address-sized)   [stor0x9_0_19]
//   slot 0xa, bytes 0-19, width 20 bytes (address-sized)   [stor0xa_0_19]
//   slot 0xb, bytes 0-19, width 20 bytes (address-sized)   [stor0xb_0_19]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
// Access-guarded functions (5):
//   approvePauseChange(bool) guarded by 0x7
//   approvePauseChange(bool) guarded by stor0x8_1_20 [owner/access-guarded]
//   erc20TokenTransfer(address,address) guarded by 0x7
//   proposePauseChange(bool) guarded by 0x7
//   rejectPauseChange(bool) guarded by 0x7
//   transferFrom(address,address,uint256) guarded by 0x5
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x5b8ca]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x450ca: v450ca(0x5b8ca) = CONST 
    0x450ea: JUMPI v450ca(0x5b8ca), v8

    Begin block 0xd
    prev=[0x0], succ=[0x26, 0x5c2ca]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0xe0) = CONST 
    0x14: v14(0x2) = CONST 
    0x16: v16(0x100000000000000000000000000000000000000000000000000000000) = EXP v14(0x2), v12(0xe0)
    0x17: v17(0x0) = CONST 
    0x19: v19 = CALLDATALOAD v17(0x0)
    0x1a: v1a = DIV v19, v16(0x100000000000000000000000000000000000000000000000000000000)
    0x1b: v1b = AND v1a, vd(0xffffffff)
    0x1c: v1c(0x24eb4b) = CONST 
    0x21: v21 = EQ v1b, v1c(0x24eb4b)
    0x45aca: v45aca(0x5c2ca) = CONST 
    0x45aea: JUMPI v45aca(0x5c2ca), v21

    Begin block 0x26
    prev=[0xd], succ=[0x31, 0x5ccca]
    =================================
    0x27: v27(0x5763ff7) = CONST 
    0x2c: v2c = EQ v27(0x5763ff7), v1b
    0x464ca: v464ca(0x5ccca) = CONST 
    0x464ea: JUMPI v464ca(0x5ccca), v2c

    Begin block 0x31
    prev=[0x26], succ=[0x3c, 0x5d6ca]
    =================================
    0x32: v32(0x6fdde03) = CONST 
    0x37: v37 = EQ v32(0x6fdde03), v1b
    0x46eca: v46eca(0x5d6ca) = CONST 
    0x46eea: JUMPI v46eca(0x5d6ca), v37

    Begin block 0x3c
    prev=[0x31], succ=[0x47, 0x5e0ca]
    =================================
    0x3d: v3d(0x95ea7b3) = CONST 
    0x42: v42 = EQ v3d(0x95ea7b3), v1b
    0x478ca: v478ca(0x5e0ca) = CONST 
    0x478ea: JUMPI v478ca(0x5e0ca), v42

    Begin block 0x47
    prev=[0x3c], succ=[0x52, 0x5eaca]
    =================================
    0x48: v48(0xd032623) = CONST 
    0x4d: v4d = EQ v48(0xd032623), v1b
    0x482ca: v482ca(0x5eaca) = CONST 
    0x482ea: JUMPI v482ca(0x5eaca), v4d

    Begin block 0x52
    prev=[0x47], succ=[0x5d, 0x5f4ca]
    =================================
    0x53: v53(0xd65e3e7) = CONST 
    0x58: v58 = EQ v53(0xd65e3e7), v1b
    0x48cca: v48cca(0x5f4ca) = CONST 
    0x48cea: JUMPI v48cca(0x5f4ca), v58

    Begin block 0x5d
    prev=[0x52], succ=[0x68, 0x5feca]
    =================================
    0x5e: v5e(0x18160ddd) = CONST 
    0x63: v63 = EQ v5e(0x18160ddd), v1b
    0x496ca: v496ca(0x5feca) = CONST 
    0x496ea: JUMPI v496ca(0x5feca), v63

    Begin block 0x68
    prev=[0x5d], succ=[0x73, 0x608ca]
    =================================
    0x69: v69(0x23b872dd) = CONST 
    0x6e: v6e = EQ v69(0x23b872dd), v1b
    0x4a0ca: v4a0ca(0x608ca) = CONST 
    0x4a0ea: JUMPI v4a0ca(0x608ca), v6e

    Begin block 0x73
    prev=[0x68], succ=[0x7e, 0x612ca]
    =================================
    0x74: v74(0x257ef522) = CONST 
    0x79: v79 = EQ v74(0x257ef522), v1b
    0x4aaca: v4aaca(0x612ca) = CONST 
    0x4aaea: JUMPI v4aaca(0x612ca), v79

    Begin block 0x7e
    prev=[0x73], succ=[0x89, 0x61cca]
    =================================
    0x7f: v7f(0x313ce567) = CONST 
    0x84: v84 = EQ v7f(0x313ce567), v1b
    0x4b4ca: v4b4ca(0x61cca) = CONST 
    0x4b4ea: JUMPI v4b4ca(0x61cca), v84

    Begin block 0x89
    prev=[0x7e], succ=[0x94, 0x626ca]
    =================================
    0x8a: v8a(0x44f96b36) = CONST 
    0x8f: v8f = EQ v8a(0x44f96b36), v1b
    0x4beca: v4beca(0x626ca) = CONST 
    0x4beea: JUMPI v4beca(0x626ca), v8f

    Begin block 0x94
    prev=[0x89], succ=[0x9f, 0x630ca]
    =================================
    0x95: v95(0x48c54b9d) = CONST 
    0x9a: v9a = EQ v95(0x48c54b9d), v1b
    0x4c8ca: v4c8ca(0x630ca) = CONST 
    0x4c8ea: JUMPI v4c8ca(0x630ca), v9a

    Begin block 0x9f
    prev=[0x94], succ=[0xaa, 0x63aca]
    =================================
    0xa0: va0(0x4a7e00de) = CONST 
    0xa5: va5 = EQ va0(0x4a7e00de), v1b
    0x4d2ca: v4d2ca(0x63aca) = CONST 
    0x4d2ea: JUMPI v4d2ca(0x63aca), va5

    Begin block 0xaa
    prev=[0x9f], succ=[0xb5, 0x644ca]
    =================================
    0xab: vab(0x552a41a3) = CONST 
    0xb0: vb0 = EQ vab(0x552a41a3), v1b
    0x4dcca: v4dcca(0x644ca) = CONST 
    0x4dcea: JUMPI v4dcca(0x644ca), vb0

    Begin block 0xb5
    prev=[0xaa], succ=[0xc0, 0x64eca]
    =================================
    0xb6: vb6(0x5c975abb) = CONST 
    0xbb: vbb = EQ vb6(0x5c975abb), v1b
    0x4e6ca: v4e6ca(0x64eca) = CONST 
    0x4e6ea: JUMPI v4e6ca(0x64eca), vbb

    Begin block 0xc0
    prev=[0xb5], succ=[0xcb, 0x658ca]
    =================================
    0xc1: vc1(0x639bd0bf) = CONST 
    0xc6: vc6 = EQ vc1(0x639bd0bf), v1b
    0x4f0ca: v4f0ca(0x658ca) = CONST 
    0x4f0ea: JUMPI v4f0ca(0x658ca), vc6

    Begin block 0xcb
    prev=[0xc0], succ=[0xd6, 0x662ca]
    =================================
    0xcc: vcc(0x6da246ac) = CONST 
    0xd1: vd1 = EQ vcc(0x6da246ac), v1b
    0x4faca: v4faca(0x662ca) = CONST 
    0x4faea: JUMPI v4faca(0x662ca), vd1

    Begin block 0xd6
    prev=[0xcb], succ=[0xe1, 0x66cca]
    =================================
    0xd7: vd7(0x70a08231) = CONST 
    0xdc: vdc = EQ vd7(0x70a08231), v1b
    0x504ca: v504ca(0x66cca) = CONST 
    0x504ea: JUMPI v504ca(0x66cca), vdc

    Begin block 0xe1
    prev=[0xd6], succ=[0xec, 0x676ca]
    =================================
    0xe2: ve2(0x8c0e299a) = CONST 
    0xe7: ve7 = EQ ve2(0x8c0e299a), v1b
    0x50eca: v50eca(0x676ca) = CONST 
    0x50eea: JUMPI v50eca(0x676ca), ve7

    Begin block 0xec
    prev=[0xe1], succ=[0xf7, 0x680ca]
    =================================
    0xed: ved(0x9358928b) = CONST 
    0xf2: vf2 = EQ ved(0x9358928b), v1b
    0x518ca: v518ca(0x680ca) = CONST 
    0x518ea: JUMPI v518ca(0x680ca), vf2

    Begin block 0xf7
    prev=[0xec], succ=[0x102, 0x68aca]
    =================================
    0xf8: vf8(0x950f9813) = CONST 
    0xfd: vfd = EQ vf8(0x950f9813), v1b
    0x522ca: v522ca(0x68aca) = CONST 
    0x522ea: JUMPI v522ca(0x68aca), vfd

    Begin block 0x102
    prev=[0xf7], succ=[0x10d, 0x694ca]
    =================================
    0x103: v103(0x95d89b41) = CONST 
    0x108: v108 = EQ v103(0x95d89b41), v1b
    0x52cca: v52cca(0x694ca) = CONST 
    0x52cea: JUMPI v52cca(0x694ca), v108

    Begin block 0x10d
    prev=[0x102], succ=[0x118, 0x69eca]
    =================================
    0x10e: v10e(0xa47fcc7c) = CONST 
    0x113: v113 = EQ v10e(0xa47fcc7c), v1b
    0x536ca: v536ca(0x69eca) = CONST 
    0x536ea: JUMPI v536ca(0x69eca), v113

    Begin block 0x118
    prev=[0x10d], succ=[0x123, 0x6a8ca]
    =================================
    0x119: v119(0xa9059cbb) = CONST 
    0x11e: v11e = EQ v119(0xa9059cbb), v1b
    0x540ca: v540ca(0x6a8ca) = CONST 
    0x540ea: JUMPI v540ca(0x6a8ca), v11e

    Begin block 0x123
    prev=[0x118], succ=[0x12e, 0x6b2ca]
    =================================
    0x124: v124(0xb07ee0d2) = CONST 
    0x129: v129 = EQ v124(0xb07ee0d2), v1b
    0x54aca: v54aca(0x6b2ca) = CONST 
    0x54aea: JUMPI v54aca(0x6b2ca), v129

    Begin block 0x12e
    prev=[0x123], succ=[0x139, 0x6bcca]
    =================================
    0x12f: v12f(0xb642d58f) = CONST 
    0x134: v134 = EQ v12f(0xb642d58f), v1b
    0x554ca: v554ca(0x6bcca) = CONST 
    0x554ea: JUMPI v554ca(0x6bcca), v134

    Begin block 0x139
    prev=[0x12e], succ=[0x144, 0x6c6ca]
    =================================
    0x13a: v13a(0xbe0f27cf) = CONST 
    0x13f: v13f = EQ v13a(0xbe0f27cf), v1b
    0x55eca: v55eca(0x6c6ca) = CONST 
    0x55eea: JUMPI v55eca(0x6c6ca), v13f

    Begin block 0x144
    prev=[0x139], succ=[0x14f, 0x6d0ca]
    =================================
    0x145: v145(0xbe45fd62) = CONST 
    0x14a: v14a = EQ v145(0xbe45fd62), v1b
    0x568ca: v568ca(0x6d0ca) = CONST 
    0x568ea: JUMPI v568ca(0x6d0ca), v14a

    Begin block 0x14f
    prev=[0x144], succ=[0x15a, 0x6daca]
    =================================
    0x150: v150(0xc06fff76) = CONST 
    0x155: v155 = EQ v150(0xc06fff76), v1b
    0x572ca: v572ca(0x6daca) = CONST 
    0x572ea: JUMPI v572ca(0x6daca), v155

    Begin block 0x15a
    prev=[0x14f], succ=[0x165, 0x6e4ca]
    =================================
    0x15b: v15b(0xce158ba2) = CONST 
    0x160: v160 = EQ v15b(0xce158ba2), v1b
    0x57cca: v57cca(0x6e4ca) = CONST 
    0x57cea: JUMPI v57cca(0x6e4ca), v160

    Begin block 0x165
    prev=[0x15a], succ=[0x170, 0x6eeca]
    =================================
    0x166: v166(0xda26c241) = CONST 
    0x16b: v16b = EQ v166(0xda26c241), v1b
    0x586ca: v586ca(0x6eeca) = CONST 
    0x586ea: JUMPI v586ca(0x6eeca), v16b

    Begin block 0x170
    prev=[0x165], succ=[0x17b, 0x6f8ca]
    =================================
    0x171: v171(0xdc5b87cf) = CONST 
    0x176: v176 = EQ v171(0xdc5b87cf), v1b
    0x590ca: v590ca(0x6f8ca) = CONST 
    0x590ea: JUMPI v590ca(0x6f8ca), v176

    Begin block 0x17b
    prev=[0x170], succ=[0x186, 0x702ca]
    =================================
    0x17c: v17c(0xdd62ed3e) = CONST 
    0x181: v181 = EQ v17c(0xdd62ed3e), v1b
    0x59aca: v59aca(0x702ca) = CONST 
    0x59aea: JUMPI v59aca(0x702ca), v181

    Begin block 0x186
    prev=[0x17b], succ=[0x191, 0x70cca]
    =================================
    0x187: v187(0xe78d6306) = CONST 
    0x18c: v18c = EQ v187(0xe78d6306), v1b
    0x5a4ca: v5a4ca(0x70cca) = CONST 
    0x5a4ea: JUMPI v5a4ca(0x70cca), v18c

    Begin block 0x191
    prev=[0x186], succ=[0x5b8ca, 0x716ca]
    =================================
    0x192: v192(0xe981c803) = CONST 
    0x197: v197 = EQ v192(0xe981c803), v1b
    0x5aeca: v5aeca(0x716ca) = CONST 
    0x5aeea: JUMPI v5aeca(0x716ca), v197

    Begin block 0x5b8ca
    prev=[0x0, 0x191], succ=[]
    =================================
    0x5b8ea: v5b8ea(0x19c) = CONST 
    0x5b90a: CALLPRIVATE v5b8ea(0x19c)

    Begin block 0x716ca
    prev=[0x191], succ=[]
    =================================
    0x716ea: v716ea(0x6f1) = CONST 
    0x7170a: CALLPRIVATE v716ea(0x6f1)

    Begin block 0x70cca
    prev=[0x186], succ=[]
    =================================
    0x70cea: v70cea(0x687) = CONST 
    0x70d0a: CALLPRIVATE v70cea(0x687)

    Begin block 0x702ca
    prev=[0x17b], succ=[]
    =================================
    0x702ea: v702ea(0x662) = CONST 
    0x7030a: CALLPRIVATE v702ea(0x662)

    Begin block 0x6f8ca
    prev=[0x170], succ=[]
    =================================
    0x6f8ea: v6f8ea(0x64c) = CONST 
    0x6f90a: CALLPRIVATE v6f8ea(0x64c)

    Begin block 0x6eeca
    prev=[0x165], succ=[]
    =================================
    0x6eeea: v6eeea(0x634) = CONST 
    0x6ef0a: CALLPRIVATE v6eeea(0x634)

    Begin block 0x6e4ca
    prev=[0x15a], succ=[]
    =================================
    0x6e4ea: v6e4ea(0x615) = CONST 
    0x6e50a: CALLPRIVATE v6e4ea(0x615)

    Begin block 0x6daca
    prev=[0x14f], succ=[]
    =================================
    0x6daea: v6daea(0x5fd) = CONST 
    0x6db0a: CALLPRIVATE v6daea(0x5fd)

    Begin block 0x6d0ca
    prev=[0x144], succ=[]
    =================================
    0x6d0ea: v6d0ea(0x598) = CONST 
    0x6d10a: CALLPRIVATE v6d0ea(0x598)

    Begin block 0x6c6ca
    prev=[0x139], succ=[]
    =================================
    0x6c6ea: v6c6ea(0x579) = CONST 
    0x6c70a: CALLPRIVATE v6c6ea(0x579)

    Begin block 0x6bcca
    prev=[0x12e], succ=[]
    =================================
    0x6bcea: v6bcea(0x566) = CONST 
    0x6bd0a: CALLPRIVATE v6bcea(0x566)

    Begin block 0x6b2ca
    prev=[0x123], succ=[]
    =================================
    0x6b2ea: v6b2ea(0x541) = CONST 
    0x6b30a: CALLPRIVATE v6b2ea(0x541)

    Begin block 0x6a8ca
    prev=[0x118], succ=[]
    =================================
    0x6a8ea: v6a8ea(0x51f) = CONST 
    0x6a90a: CALLPRIVATE v6a8ea(0x51f)

    Begin block 0x69eca
    prev=[0x10d], succ=[]
    =================================
    0x69eea: v69eea(0x4fd) = CONST 
    0x69f0a: CALLPRIVATE v69eea(0x4fd)

    Begin block 0x694ca
    prev=[0x102], succ=[]
    =================================
    0x694ea: v694ea(0x4ea) = CONST 
    0x6950a: CALLPRIVATE v694ea(0x4ea)

    Begin block 0x68aca
    prev=[0xf7], succ=[]
    =================================
    0x68aea: v68aea(0x4cb) = CONST 
    0x68b0a: CALLPRIVATE v68aea(0x4cb)

    Begin block 0x680ca
    prev=[0xec], succ=[]
    =================================
    0x680ea: v680ea(0x4b8) = CONST 
    0x6810a: CALLPRIVATE v680ea(0x4b8)

    Begin block 0x676ca
    prev=[0xe1], succ=[]
    =================================
    0x676ea: v676ea(0x496) = CONST 
    0x6770a: CALLPRIVATE v676ea(0x496)

    Begin block 0x66cca
    prev=[0xd6], succ=[]
    =================================
    0x66cea: v66cea(0x477) = CONST 
    0x66d0a: CALLPRIVATE v66cea(0x477)

    Begin block 0x662ca
    prev=[0xcb], succ=[]
    =================================
    0x662ea: v662ea(0x458) = CONST 
    0x6630a: CALLPRIVATE v662ea(0x458)

    Begin block 0x658ca
    prev=[0xc0], succ=[]
    =================================
    0x658ea: v658ea(0x436) = CONST 
    0x6590a: CALLPRIVATE v658ea(0x436)

    Begin block 0x64eca
    prev=[0xb5], succ=[]
    =================================
    0x64eea: v64eea(0x423) = CONST 
    0x64f0a: CALLPRIVATE v64eea(0x423)

    Begin block 0x644ca
    prev=[0xaa], succ=[]
    =================================
    0x644ea: v644ea(0x410) = CONST 
    0x6450a: CALLPRIVATE v644ea(0x410)

    Begin block 0x63aca
    prev=[0x9f], succ=[]
    =================================
    0x63aea: v63aea(0x3f1) = CONST 
    0x63b0a: CALLPRIVATE v63aea(0x3f1)

    Begin block 0x630ca
    prev=[0x94], succ=[]
    =================================
    0x630ea: v630ea(0x3de) = CONST 
    0x6310a: CALLPRIVATE v630ea(0x3de)

    Begin block 0x626ca
    prev=[0x89], succ=[]
    =================================
    0x626ea: v626ea(0x3cb) = CONST 
    0x6270a: CALLPRIVATE v626ea(0x3cb)

    Begin block 0x61cca
    prev=[0x7e], succ=[]
    =================================
    0x61cea: v61cea(0x3a2) = CONST 
    0x61d0a: CALLPRIVATE v61cea(0x3a2)

    Begin block 0x612ca
    prev=[0x73], succ=[]
    =================================
    0x612ea: v612ea(0x381) = CONST 
    0x6130a: CALLPRIVATE v612ea(0x381)

    Begin block 0x608ca
    prev=[0x68], succ=[]
    =================================
    0x608ea: v608ea(0x359) = CONST 
    0x6090a: CALLPRIVATE v608ea(0x359)

    Begin block 0x5feca
    prev=[0x5d], succ=[]
    =================================
    0x5feea: v5feea(0x346) = CONST 
    0x5ff0a: CALLPRIVATE v5feea(0x346)

    Begin block 0x5f4ca
    prev=[0x52], succ=[]
    =================================
    0x5f4ea: v5f4ea(0x327) = CONST 
    0x5f50a: CALLPRIVATE v5f4ea(0x327)

    Begin block 0x5eaca
    prev=[0x47], succ=[]
    =================================
    0x5eaea: v5eaea(0x302) = CONST 
    0x5eb0a: CALLPRIVATE v5eaea(0x302)

    Begin block 0x5e0ca
    prev=[0x3c], succ=[]
    =================================
    0x5e0ea: v5e0ea(0x2cc) = CONST 
    0x5e10a: CALLPRIVATE v5e0ea(0x2cc)

    Begin block 0x5d6ca
    prev=[0x31], succ=[]
    =================================
    0x5d6ea: v5d6ea(0x242) = CONST 
    0x5d70a: CALLPRIVATE v5d6ea(0x242)

    Begin block 0x5ccca
    prev=[0x26], succ=[]
    =================================
    0x5ccea: v5ccea(0x213) = CONST 
    0x5cd0a: CALLPRIVATE v5ccea(0x213)

    Begin block 0x5c2ca
    prev=[0xd], succ=[]
    =================================
    0x5c2ea: v5c2ea(0x1a1) = CONST 
    0x5c30a: CALLPRIVATE v5c2ea(0x1a1)

}

function 0x1002(v1002arg0, v1002arg1) private {
    Begin block 0x1002
    prev=[], succ=[0x1025, 0x1029]
    =================================
    0x1003: v1003(0x1) = CONST 
    0x1005: v1005(0xa0) = CONST 
    0x1007: v1007(0x2) = CONST 
    0x1009: v1009(0x10000000000000000000000000000000000000000) = EXP v1007(0x2), v1005(0xa0)
    0x100a: v100a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1009(0x10000000000000000000000000000000000000000), v1003(0x1)
    0x100b: v100b = CALLER 
    0x100c: v100c = AND v100b, v100a(0xffffffffffffffffffffffffffffffffffffffff)
    0x100d: v100d(0x0) = CONST 
    0x1011: MSTORE v100d(0x0), v100c
    0x1012: v1012(0x7) = CONST 
    0x1014: v1014(0x20) = CONST 
    0x1016: MSTORE v1014(0x20), v1012(0x7)
    0x1017: v1017(0x40) = CONST 
    0x101a: v101a = SHA3 v100d(0x0), v1017(0x40)
    0x101b: v101b = SLOAD v101a
    0x101c: v101c(0xff) = CONST 
    0x101e: v101e = AND v101c(0xff), v101b
    0x101f: v101f = ISZERO v101e
    0x1020: v1020 = ISZERO v101f
    0x1021: v1021(0x1029) = CONST 
    0x1024: JUMPI v1021(0x1029), v1020

    Begin block 0x1025
    prev=[0x1002], succ=[]
    =================================
    0x1025: v1025(0x0) = CONST 
    0x1028: REVERT v1025(0x0), v1025(0x0)

    Begin block 0x1029
    prev=[0x1002], succ=[0x1075, 0xdc90x1002]
    =================================
    0x102a: v102a(0x9) = CONST 
    0x102c: v102c = SLOAD v102a(0x9)
    0x102d: v102d(0x1) = CONST 
    0x102f: v102f(0xa0) = CONST 
    0x1031: v1031(0x2) = CONST 
    0x1033: v1033(0x10000000000000000000000000000000000000000) = EXP v1031(0x2), v102f(0xa0)
    0x1034: v1034(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1033(0x10000000000000000000000000000000000000000), v102d(0x1)
    0x1035: v1035 = AND v1034(0xffffffffffffffffffffffffffffffffffffffff), v102c
    0x1036: v1036(0xbd952178) = CONST 
    0x103c: v103c(0x40) = CONST 
    0x103e: v103e = MLOAD v103c(0x40)
    0x103f: v103f(0xe0) = CONST 
    0x1041: v1041(0x2) = CONST 
    0x1043: v1043(0x100000000000000000000000000000000000000000000000000000000) = EXP v1041(0x2), v103f(0xe0)
    0x1044: v1044(0xffffffff) = CONST 
    0x104a: v104a(0xbd952178) = AND v1036(0xbd952178), v1044(0xffffffff)
    0x104b: v104b(0xbd95217800000000000000000000000000000000000000000000000000000000) = MUL v104a(0xbd952178), v1043(0x100000000000000000000000000000000000000000000000000000000)
    0x104d: MSTORE v103e, v104b(0xbd95217800000000000000000000000000000000000000000000000000000000)
    0x104e: v104e(0x1) = CONST 
    0x1050: v1050(0xa0) = CONST 
    0x1052: v1052(0x2) = CONST 
    0x1054: v1054(0x10000000000000000000000000000000000000000) = EXP v1052(0x2), v1050(0xa0)
    0x1055: v1055(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1054(0x10000000000000000000000000000000000000000), v104e(0x1)
    0x1058: v1058 = AND v1002arg0, v1055(0xffffffffffffffffffffffffffffffffffffffff)
    0x1059: v1059(0x4) = CONST 
    0x105c: v105c = ADD v103e, v1059(0x4)
    0x105d: MSTORE v105c, v1058
    0x105e: v105e(0x24) = CONST 
    0x1060: v1060 = ADD v105e(0x24), v103e
    0x1061: v1061(0x0) = CONST 
    0x1063: v1063(0x40) = CONST 
    0x1065: v1065 = MLOAD v1063(0x40)
    0x1068: v1068 = SUB v1060, v1065
    0x106a: v106a(0x0) = CONST 
    0x106e: v106e = EXTCODESIZE v1035
    0x106f: v106f = ISZERO v106e
    0x1070: v1070 = ISZERO v106f
    0x1071: v1071(0xdc9) = CONST 
    0x1074: JUMPI v1071(0xdc9), v1070

    Begin block 0x1075
    prev=[0x1029], succ=[]
    =================================
    0x1075: v1075(0x0) = CONST 
    0x1078: REVERT v1075(0x0), v1075(0x0)

    Begin block 0xdc90x1002
    prev=[0x1029], succ=[0xdda0x1002, 0xdd60x1002]
    =================================
    0xdca0x1002: v1002dca(0x2c6) = CONST 
    0xdcd0x1002: v1002dcd = GAS 
    0xdce0x1002: v1002dce = SUB v1002dcd, v1002dca(0x2c6)
    0xdcf0x1002: v1002dcf = CALL v1002dce, v1035, v106a(0x0), v1065, v1068, v1065, v1061(0x0)
    0xdd00x1002: v1002dd0 = ISZERO v1002dcf
    0xdd10x1002: v1002dd1 = ISZERO v1002dd0
    0xdd20x1002: v1002dd2(0xdda) = CONST 
    0xdd50x1002: JUMPI v1002dd2(0xdda), v1002dd1

    Begin block 0xdda0x1002
    prev=[0xdc90x1002], succ=[]
    =================================
    0xddf0x1002: RETURNPRIVATE v1002arg1

    Begin block 0xdd60x1002
    prev=[0xdc90x1002], succ=[]
    =================================
    0xdd60x1002: v1002dd6(0x0) = CONST 
    0xdd90x1002: REVERT v1002dd6(0x0), v1002dd6(0x0)

}

function 0x109d(v109darg0, v109darg1, v109darg2) private {
    Begin block 0x109d
    prev=[], succ=[0x10c0, 0x10c4]
    =================================
    0x109e: v109e(0x1) = CONST 
    0x10a0: v10a0(0xa0) = CONST 
    0x10a2: v10a2(0x2) = CONST 
    0x10a4: v10a4(0x10000000000000000000000000000000000000000) = EXP v10a2(0x2), v10a0(0xa0)
    0x10a5: v10a5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10a4(0x10000000000000000000000000000000000000000), v109e(0x1)
    0x10a6: v10a6 = CALLER 
    0x10a7: v10a7 = AND v10a6, v10a5(0xffffffffffffffffffffffffffffffffffffffff)
    0x10a8: v10a8(0x0) = CONST 
    0x10ac: MSTORE v10a8(0x0), v10a7
    0x10ad: v10ad(0x7) = CONST 
    0x10af: v10af(0x20) = CONST 
    0x10b1: MSTORE v10af(0x20), v10ad(0x7)
    0x10b2: v10b2(0x40) = CONST 
    0x10b5: v10b5 = SHA3 v10a8(0x0), v10b2(0x40)
    0x10b6: v10b6 = SLOAD v10b5
    0x10b7: v10b7(0xff) = CONST 
    0x10b9: v10b9 = AND v10b7(0xff), v10b6
    0x10ba: v10ba = ISZERO v10b9
    0x10bb: v10bb = ISZERO v10ba
    0x10bc: v10bc(0x10c4) = CONST 
    0x10bf: JUMPI v10bc(0x10c4), v10bb

    Begin block 0x10c0
    prev=[0x109d], succ=[]
    =================================
    0x10c0: v10c0(0x0) = CONST 
    0x10c3: REVERT v10c0(0x0), v10c0(0x0)

    Begin block 0x10c4
    prev=[0x109d], succ=[0x10cf, 0x10d0]
    =================================
    0x10c5: v10c5(0x40) = CONST 
    0x10c7: v10c7 = CALLDATASIZE 
    0x10c8: v10c8(0x44) = CONST 
    0x10ca: v10ca = EQ v10c8(0x44), v10c7
    0x10cb: v10cb(0x10d0) = CONST 
    0x10ce: JUMPI v10cb(0x10d0), v10ca

    Begin block 0x10cf
    prev=[0x10c4], succ=[]
    =================================
    0x10cf: THROW 

    Begin block 0x10d0
    prev=[0x10c4], succ=[0x112f, 0xebc0x109d]
    =================================
    0x10d1: v10d1(0x9) = CONST 
    0x10d3: v10d3 = SLOAD v10d1(0x9)
    0x10d4: v10d4(0x1) = CONST 
    0x10d6: v10d6(0xa0) = CONST 
    0x10d8: v10d8(0x2) = CONST 
    0x10da: v10da(0x10000000000000000000000000000000000000000) = EXP v10d8(0x2), v10d6(0xa0)
    0x10db: v10db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10da(0x10000000000000000000000000000000000000000), v10d4(0x1)
    0x10dc: v10dc = AND v10db(0xffffffffffffffffffffffffffffffffffffffff), v10d3
    0x10dd: v10dd(0x39b8e0ff) = CONST 
    0x10e2: v10e2 = CALLER 
    0x10e5: v10e5(0x40) = CONST 
    0x10e7: v10e7 = MLOAD v10e5(0x40)
    0x10e8: v10e8(0xe0) = CONST 
    0x10ea: v10ea(0x2) = CONST 
    0x10ec: v10ec(0x100000000000000000000000000000000000000000000000000000000) = EXP v10ea(0x2), v10e8(0xe0)
    0x10ed: v10ed(0xffffffff) = CONST 
    0x10f3: v10f3(0x39b8e0ff) = AND v10dd(0x39b8e0ff), v10ed(0xffffffff)
    0x10f4: v10f4(0x39b8e0ff00000000000000000000000000000000000000000000000000000000) = MUL v10f3(0x39b8e0ff), v10ec(0x100000000000000000000000000000000000000000000000000000000)
    0x10f6: MSTORE v10e7, v10f4(0x39b8e0ff00000000000000000000000000000000000000000000000000000000)
    0x10f7: v10f7(0x1) = CONST 
    0x10f9: v10f9(0xa0) = CONST 
    0x10fb: v10fb(0x2) = CONST 
    0x10fd: v10fd(0x10000000000000000000000000000000000000000) = EXP v10fb(0x2), v10f9(0xa0)
    0x10fe: v10fe(0xffffffffffffffffffffffffffffffffffffffff) = SUB v10fd(0x10000000000000000000000000000000000000000), v10f7(0x1)
    0x1101: v1101 = AND v10fe(0xffffffffffffffffffffffffffffffffffffffff), v10e2
    0x1102: v1102(0x4) = CONST 
    0x1105: v1105 = ADD v10e7, v1102(0x4)
    0x1106: MSTORE v1105, v1101
    0x110a: v110a = AND v10fe(0xffffffffffffffffffffffffffffffffffffffff), v109darg1
    0x110b: v110b(0x24) = CONST 
    0x110e: v110e = ADD v10e7, v110b(0x24)
    0x110f: MSTORE v110e, v110a
    0x1110: v1110(0x44) = CONST 
    0x1113: v1113 = ADD v10e7, v1110(0x44)
    0x1117: MSTORE v1113, v109darg0
    0x1118: v1118(0x64) = CONST 
    0x111a: v111a = ADD v1118(0x64), v10e7
    0x111b: v111b(0x0) = CONST 
    0x111d: v111d(0x40) = CONST 
    0x111f: v111f = MLOAD v111d(0x40)
    0x1122: v1122 = SUB v111a, v111f
    0x1124: v1124(0x0) = CONST 
    0x1128: v1128 = EXTCODESIZE v10dc
    0x1129: v1129 = ISZERO v1128
    0x112a: v112a = ISZERO v1129
    0x112b: v112b(0xebc) = CONST 
    0x112e: JUMPI v112b(0xebc), v112a

    Begin block 0x112f
    prev=[0x10d0], succ=[]
    =================================
    0x112f: v112f(0x0) = CONST 
    0x1132: REVERT v112f(0x0), v112f(0x0)

    Begin block 0xebc0x109d
    prev=[0x10d0], succ=[0xec90x109d, 0xecd0x109d]
    =================================
    0xebd0x109d: v109debd(0x2c6) = CONST 
    0xec00x109d: v109dec0 = GAS 
    0xec10x109d: v109dec1 = SUB v109dec0, v109debd(0x2c6)
    0xec20x109d: v109dec2 = CALL v109dec1, v10dc, v1124(0x0), v111f, v1122, v111f, v111b(0x0)
    0xec30x109d: v109dec3 = ISZERO v109dec2
    0xec40x109d: v109dec4 = ISZERO v109dec3
    0xec50x109d: v109dec5(0xecd) = CONST 
    0xec80x109d: JUMPI v109dec5(0xecd), v109dec4

    Begin block 0xec90x109d
    prev=[0xebc0x109d], succ=[]
    =================================
    0xec90x109d: v109dec9(0x0) = CONST 
    0xecc0x109d: REVERT v109dec9(0x0), v109dec9(0x0)

    Begin block 0xecd0x109d
    prev=[0xebc0x109d], succ=[]
    =================================
    0xed40x109d: RETURNPRIVATE v109darg2

}

function 0x1133(v1133arg0, v1133arg1, v1133arg2) private {
    Begin block 0x1133
    prev=[], succ=[0x1144, 0x1148]
    =================================
    0x1134: v1134(0x8) = CONST 
    0x1136: v1136 = SLOAD v1134(0x8)
    0x1137: v1137(0x0) = CONST 
    0x113c: v113c(0xff) = CONST 
    0x113e: v113e = AND v113c(0xff), v1136
    0x113f: v113f = ISZERO v113e
    0x1140: v1140(0x1148) = CONST 
    0x1143: JUMPI v1140(0x1148), v113f

    Begin block 0x1144
    prev=[0x1133], succ=[]
    =================================
    0x1144: v1144(0x0) = CONST 
    0x1147: REVERT v1144(0x0), v1144(0x0)

    Begin block 0x1148
    prev=[0x1133], succ=[0x17e9]
    =================================
    0x1149: v1149(0x1958d) = CONST 
    0x114e: v114e(0x17e9) = CONST 
    0x1151: JUMP v114e(0x17e9)

    Begin block 0x17e9
    prev=[0x1148], succ=[0x17f4]
    =================================
    0x17ea: v17ea(0x0) = CONST 
    0x17ed: v17ed(0x17f4) = CONST 
    0x17f0: v17f0(0x1dd8) = CONST 
    0x17f3: v17f3_0 = CALLPRIVATE v17f0(0x1dd8), v17ed(0x17f4)

    Begin block 0x17f4
    prev=[0x17e9], succ=[0x1816, 0x181a]
    =================================
    0x17f5: v17f5(0x1) = CONST 
    0x17f7: v17f7(0xa0) = CONST 
    0x17f9: v17f9(0x2) = CONST 
    0x17fb: v17fb(0x10000000000000000000000000000000000000000) = EXP v17f9(0x2), v17f7(0xa0)
    0x17fc: v17fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v17fb(0x10000000000000000000000000000000000000000), v17f5(0x1)
    0x17fd: v17fd = CALLER 
    0x17fe: v17fe = AND v17fd, v17fc(0xffffffffffffffffffffffffffffffffffffffff)
    0x17ff: v17ff(0x0) = CONST 
    0x1803: MSTORE v17ff(0x0), v17fe
    0x1804: v1804(0x4) = CONST 
    0x1806: v1806(0x20) = CONST 
    0x1808: MSTORE v1806(0x20), v1804(0x4)
    0x1809: v1809(0x40) = CONST 
    0x180c: v180c = SHA3 v17ff(0x0), v1809(0x40)
    0x180d: v180d = SLOAD v180c
    0x1810: v1810 = LT v180d, v1133arg0
    0x1811: v1811 = ISZERO v1810
    0x1812: v1812(0x181a) = CONST 
    0x1815: JUMPI v1812(0x181a), v1811

    Begin block 0x1816
    prev=[0x17f4], succ=[]
    =================================
    0x1816: v1816(0x0) = CONST 
    0x1819: REVERT v1816(0x0), v1816(0x0)

    Begin block 0x181a
    prev=[0x17f4], succ=[0x1856]
    =================================
    0x181b: v181b(0x1) = CONST 
    0x181d: v181d(0xa0) = CONST 
    0x181f: v181f(0x2) = CONST 
    0x1821: v1821(0x10000000000000000000000000000000000000000) = EXP v181f(0x2), v181d(0xa0)
    0x1822: v1822(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1821(0x10000000000000000000000000000000000000000), v181b(0x1)
    0x1823: v1823 = CALLER 
    0x1825: v1825 = AND v1822(0xffffffffffffffffffffffffffffffffffffffff), v1823
    0x1826: v1826(0x0) = CONST 
    0x182a: MSTORE v1826(0x0), v1825
    0x182b: v182b(0x4) = CONST 
    0x182d: v182d(0x20) = CONST 
    0x182f: MSTORE v182d(0x20), v182b(0x4)
    0x1830: v1830(0x40) = CONST 
    0x1834: v1834 = SHA3 v1826(0x0), v1830(0x40)
    0x1836: v1836 = SLOAD v1834
    0x1839: v1839 = SUB v1836, v1133arg0
    0x183b: SSTORE v1834, v1839
    0x183e: v183e = AND v1133arg1, v1822(0xffffffffffffffffffffffffffffffffffffffff)
    0x1840: MSTORE v1826(0x0), v183e
    0x1841: v1841 = SHA3 v1826(0x0), v1830(0x40)
    0x1842: v1842 = SLOAD v1841
    0x1844: v1844 = EXTCODESIZE v1133arg1
    0x1847: v1847(0x1856) = CONST 
    0x184c: v184c(0xffffffff) = CONST 
    0x1851: v1851(0x1778) = CONST 
    0x1854: v1854(0x1778) = AND v1851(0x1778), v184c(0xffffffff)
    0x1855: v1855_0 = CALLPRIVATE v1854(0x1778), v1133arg0, v1842, v1847(0x1856)

    Begin block 0x1856
    prev=[0x181a], succ=[0x187a, 0x195c]
    =================================
    0x1857: v1857(0x1) = CONST 
    0x1859: v1859(0xa0) = CONST 
    0x185b: v185b(0x2) = CONST 
    0x185d: v185d(0x10000000000000000000000000000000000000000) = EXP v185b(0x2), v1859(0xa0)
    0x185e: v185e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v185d(0x10000000000000000000000000000000000000000), v1857(0x1)
    0x1860: v1860 = AND v1133arg1, v185e(0xffffffffffffffffffffffffffffffffffffffff)
    0x1861: v1861(0x0) = CONST 
    0x1865: MSTORE v1861(0x0), v1860
    0x1866: v1866(0x4) = CONST 
    0x1868: v1868(0x20) = CONST 
    0x186a: MSTORE v1868(0x20), v1866(0x4)
    0x186b: v186b(0x40) = CONST 
    0x186e: v186e = SHA3 v1861(0x0), v186b(0x40)
    0x1872: SSTORE v186e, v1855_0
    0x1874: v1874 = GT v1844, v1861(0x0)
    0x1875: v1875 = ISZERO v1874
    0x1876: v1876(0x195c) = CONST 
    0x1879: JUMPI v1876(0x195c), v1875

    Begin block 0x187a
    prev=[0x1856], succ=[0x18e2]
    =================================
    0x187c: v187c(0x1) = CONST 
    0x187e: v187e(0xa0) = CONST 
    0x1880: v1880(0x2) = CONST 
    0x1882: v1882(0x10000000000000000000000000000000000000000) = EXP v1880(0x2), v187e(0xa0)
    0x1883: v1883(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1882(0x10000000000000000000000000000000000000000), v187c(0x1)
    0x1885: v1885 = AND v1133arg1, v1883(0xffffffffffffffffffffffffffffffffffffffff)
    0x1886: v1886(0xc0ee0b8a) = CONST 
    0x188b: v188b = CALLER 
    0x188e: v188e(0x40) = CONST 
    0x1890: v1890 = MLOAD v188e(0x40)
    0x1892: v1892(0xffffffff) = CONST 
    0x1897: v1897(0xc0ee0b8a) = AND v1892(0xffffffff), v1886(0xc0ee0b8a)
    0x1898: v1898(0xe0) = CONST 
    0x189a: v189a(0x2) = CONST 
    0x189c: v189c(0x100000000000000000000000000000000000000000000000000000000) = EXP v189a(0x2), v1898(0xe0)
    0x189d: v189d(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000) = MUL v189c(0x100000000000000000000000000000000000000000000000000000000), v1897(0xc0ee0b8a)
    0x189f: MSTORE v1890, v189d(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000)
    0x18a0: v18a0(0x4) = CONST 
    0x18a2: v18a2 = ADD v18a0(0x4), v1890
    0x18a5: v18a5(0x1) = CONST 
    0x18a7: v18a7(0xa0) = CONST 
    0x18a9: v18a9(0x2) = CONST 
    0x18ab: v18ab(0x10000000000000000000000000000000000000000) = EXP v18a9(0x2), v18a7(0xa0)
    0x18ac: v18ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18ab(0x10000000000000000000000000000000000000000), v18a5(0x1)
    0x18ad: v18ad = AND v18ac(0xffffffffffffffffffffffffffffffffffffffff), v188b
    0x18ae: v18ae(0x1) = CONST 
    0x18b0: v18b0(0xa0) = CONST 
    0x18b2: v18b2(0x2) = CONST 
    0x18b4: v18b4(0x10000000000000000000000000000000000000000) = EXP v18b2(0x2), v18b0(0xa0)
    0x18b5: v18b5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18b4(0x10000000000000000000000000000000000000000), v18ae(0x1)
    0x18b6: v18b6 = AND v18b5(0xffffffffffffffffffffffffffffffffffffffff), v18ad
    0x18b8: MSTORE v18a2, v18b6
    0x18b9: v18b9(0x20) = CONST 
    0x18bb: v18bb = ADD v18b9(0x20), v18a2
    0x18be: MSTORE v18bb, v1133arg0
    0x18bf: v18bf(0x20) = CONST 
    0x18c1: v18c1 = ADD v18bf(0x20), v18bb
    0x18c3: v18c3(0x20) = CONST 
    0x18c5: v18c5 = ADD v18c3(0x20), v18c1
    0x18c8: v18c8 = SUB v18c5, v18a2
    0x18ca: MSTORE v18c1, v18c8
    0x18ce: v18ce = MLOAD v17f3_0
    0x18d0: MSTORE v18c5, v18ce
    0x18d1: v18d1(0x20) = CONST 
    0x18d3: v18d3 = ADD v18d1(0x20), v18c5
    0x18d7: v18d7 = MLOAD v17f3_0
    0x18d9: v18d9(0x20) = CONST 
    0x18db: v18db = ADD v18d9(0x20), v17f3_0
    0x18e0: v18e0(0x0) = CONST 
    0x643a: v643a(0x18e2) = CONST 
    0x645a: JUMP v643a(0x18e2)

    Begin block 0x18e2
    prev=[0x187a, 0x18eb], succ=[0x18eb, 0x18fa]
    =================================
    0x18e2_0x0: v18e2_0 = PHI v18e0(0x0), v18f5
    0x18e5: v18e5 = LT v18e2_0, v18d7
    0x18e6: v18e6 = ISZERO v18e5
    0x18e7: v18e7(0x18fa) = CONST 
    0x18ea: JUMPI v18e7(0x18fa), v18e6

    Begin block 0x18eb
    prev=[0x18e2], succ=[0x18e2]
    =================================
    0x18eb_0x0: v18eb_0 = PHI v18e0(0x0), v18f5
    0x18ed: v18ed = ADD v18db, v18eb_0
    0x18ee: v18ee = MLOAD v18ed
    0x18f1: v18f1 = ADD v18eb_0, v18d3
    0x18f2: MSTORE v18f1, v18ee
    0x18f3: v18f3(0x20) = CONST 
    0x18f5: v18f5 = ADD v18f3(0x20), v18eb_0
    0x18f6: v18f6(0x18e2) = CONST 
    0x18f9: JUMP v18f6(0x18e2)

    Begin block 0x18fa
    prev=[0x18e2], succ=[0x190e, 0x1927]
    =================================
    0x1903: v1903 = ADD v18d7, v18d3
    0x1905: v1905(0x1f) = CONST 
    0x1907: v1907 = AND v1905(0x1f), v18d7
    0x1909: v1909 = ISZERO v1907
    0x190a: v190a(0x1927) = CONST 
    0x190d: JUMPI v190a(0x1927), v1909

    Begin block 0x190e
    prev=[0x18fa], succ=[0x1927]
    =================================
    0x1910: v1910 = SUB v1903, v1907
    0x1912: v1912 = MLOAD v1910
    0x1913: v1913(0x1) = CONST 
    0x1916: v1916(0x20) = CONST 
    0x1918: v1918 = SUB v1916(0x20), v1907
    0x1919: v1919(0x100) = CONST 
    0x191c: v191c = EXP v1919(0x100), v1918
    0x191d: v191d = SUB v191c, v1913(0x1)
    0x191e: v191e = NOT v191d
    0x191f: v191f = AND v191e, v1912
    0x1921: MSTORE v1910, v191f
    0x1922: v1922(0x20) = CONST 
    0x1924: v1924 = ADD v1922(0x20), v1910
    0x6e3a: v6e3a(0x1927) = CONST 
    0x6e5a: JUMP v6e3a(0x1927)

    Begin block 0x1927
    prev=[0x18fa, 0x190e], succ=[0x1943, 0x1947]
    =================================
    0x1927_0x1: v1927_1 = PHI v1903, v1924
    0x192f: v192f(0x0) = CONST 
    0x1931: v1931(0x40) = CONST 
    0x1933: v1933 = MLOAD v1931(0x40)
    0x1936: v1936 = SUB v1927_1, v1933
    0x1938: v1938(0x0) = CONST 
    0x193c: v193c = EXTCODESIZE v1885
    0x193d: v193d = ISZERO v193c
    0x193e: v193e = ISZERO v193d
    0x193f: v193f(0x1947) = CONST 
    0x1942: JUMPI v193f(0x1947), v193e

    Begin block 0x1943
    prev=[0x1927], succ=[]
    =================================
    0x1943: v1943(0x0) = CONST 
    0x1946: REVERT v1943(0x0), v1943(0x0)

    Begin block 0x1947
    prev=[0x1927], succ=[0x1954, 0x1958]
    =================================
    0x1948: v1948(0x2c6) = CONST 
    0x194b: v194b = GAS 
    0x194c: v194c = SUB v194b, v1948(0x2c6)
    0x194d: v194d = CALL v194c, v1885, v1938(0x0), v1933, v1936, v1933, v192f(0x0)
    0x194e: v194e = ISZERO v194d
    0x194f: v194f = ISZERO v194e
    0x1950: v1950(0x1958) = CONST 
    0x1953: JUMPI v1950(0x1958), v194f

    Begin block 0x1954
    prev=[0x1947], succ=[]
    =================================
    0x1954: v1954(0x0) = CONST 
    0x1957: REVERT v1954(0x0), v1954(0x0)

    Begin block 0x1958
    prev=[0x1947], succ=[0x195c]
    =================================
    0x783a: v783a(0x195c) = CONST 
    0x785a: JUMP v783a(0x195c)

    Begin block 0x195c
    prev=[0x1856, 0x1958], succ=[0x196d]
    =================================
    0x195e: v195e(0x40) = CONST 
    0x1960: v1960 = MLOAD v195e(0x40)
    0x1964: v1964 = MLOAD v17f3_0
    0x1966: v1966(0x20) = CONST 
    0x1968: v1968 = ADD v1966(0x20), v17f3_0
    0x823a: v823a(0x196d) = CONST 
    0x825a: JUMP v823a(0x196d)

    Begin block 0x196d
    prev=[0x195c, 0x1976], succ=[0x1976, 0x198c]
    =================================
    0x196d_0x2: v196d_2 = PHI v1964, v197f
    0x196e: v196e(0x20) = CONST 
    0x1971: v1971 = LT v196d_2, v196e(0x20)
    0x1972: v1972(0x198c) = CONST 
    0x1975: JUMPI v1972(0x198c), v1971

    Begin block 0x1976
    prev=[0x196d], succ=[0x196d]
    =================================
    0x1976_0x0: v1976_0 = PHI v1968, v1987
    0x1976_0x1: v1976_1 = PHI v1960, v1985
    0x1976_0x2: v1976_2 = PHI v1964, v197f
    0x1977: v1977 = MLOAD v1976_0
    0x1979: MSTORE v1976_1, v1977
    0x197a: v197a(0x1f) = CONST 
    0x197c: v197c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v197a(0x1f)
    0x197f: v197f = ADD v1976_2, v197c(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x1981: v1981(0x20) = CONST 
    0x1985: v1985 = ADD v1981(0x20), v1976_1
    0x1987: v1987 = ADD v1981(0x20), v1976_0
    0x1988: v1988(0x196d) = CONST 
    0x198b: JUMP v1988(0x196d)

    Begin block 0x198c
    prev=[0x196d], succ=[0x1958d]
    =================================
    0x198c_0x0: v198c_0 = PHI v1968, v1987
    0x198c_0x1: v198c_1 = PHI v1960, v1985
    0x198c_0x2: v198c_2 = PHI v1964, v197f
    0x198d: v198d(0x1) = CONST 
    0x1990: v1990(0x20) = CONST 
    0x1992: v1992 = SUB v1990(0x20), v198c_2
    0x1993: v1993(0x100) = CONST 
    0x1996: v1996 = EXP v1993(0x100), v1992
    0x1997: v1997 = SUB v1996, v198d(0x1)
    0x1999: v1999 = NOT v1997
    0x199b: v199b = MLOAD v198c_0
    0x199c: v199c = AND v199b, v1999
    0x199f: v199f = MLOAD v198c_1
    0x19a0: v19a0 = AND v199f, v1997
    0x19a1: v19a1 = OR v19a0, v199c
    0x19a4: MSTORE v198c_1, v19a1
    0x19ab: v19ab = ADD v1964, v1960
    0x19ae: v19ae(0x40) = CONST 
    0x19b3: v19b3 = MLOAD v19ae(0x40)
    0x19b6: v19b6 = SUB v19ab, v19b3
    0x19b8: v19b8 = SHA3 v19b3, v19b6
    0x19ba: v19ba(0x1) = CONST 
    0x19bc: v19bc(0xa0) = CONST 
    0x19be: v19be(0x2) = CONST 
    0x19c0: v19c0(0x10000000000000000000000000000000000000000) = EXP v19be(0x2), v19bc(0xa0)
    0x19c1: v19c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19c0(0x10000000000000000000000000000000000000000), v19ba(0x1)
    0x19c2: v19c2 = AND v19c1(0xffffffffffffffffffffffffffffffffffffffff), v1133arg1
    0x19c3: v19c3 = CALLER 
    0x19c4: v19c4(0x1) = CONST 
    0x19c6: v19c6(0xa0) = CONST 
    0x19c8: v19c8(0x2) = CONST 
    0x19ca: v19ca(0x10000000000000000000000000000000000000000) = EXP v19c8(0x2), v19c6(0xa0)
    0x19cb: v19cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v19ca(0x10000000000000000000000000000000000000000), v19c4(0x1)
    0x19cc: v19cc = AND v19cb(0xffffffffffffffffffffffffffffffffffffffff), v19c3
    0x19cd: v19cd(0x9bfafdc2ae8835972d7b64ef3f8f307165ac22ceffde4a742c52da5487f45fd1) = CONST 
    0x19ef: v19ef(0x40) = CONST 
    0x19f1: v19f1 = MLOAD v19ef(0x40)
    0x19f4: MSTORE v19f1, v1133arg0
    0x19f5: v19f5(0x20) = CONST 
    0x19f7: v19f7 = ADD v19f5(0x20), v19f1
    0x19f8: v19f8(0x40) = CONST 
    0x19fa: v19fa = MLOAD v19f8(0x40)
    0x19fd: v19fd = SUB v19f7, v19fa
    0x19ff: LOG4 v19fa, v19fd, v19cd(0x9bfafdc2ae8835972d7b64ef3f8f307165ac22ceffde4a742c52da5487f45fd1), v19cc, v19c2, v19b8
    0x1a01: v1a01(0x1) = CONST 
    0x1a03: v1a03(0xa0) = CONST 
    0x1a05: v1a05(0x2) = CONST 
    0x1a07: v1a07(0x10000000000000000000000000000000000000000) = EXP v1a05(0x2), v1a03(0xa0)
    0x1a08: v1a08(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a07(0x10000000000000000000000000000000000000000), v1a01(0x1)
    0x1a09: v1a09 = AND v1a08(0xffffffffffffffffffffffffffffffffffffffff), v1133arg1
    0x1a0a: v1a0a = CALLER 
    0x1a0b: v1a0b(0x1) = CONST 
    0x1a0d: v1a0d(0xa0) = CONST 
    0x1a0f: v1a0f(0x2) = CONST 
    0x1a11: v1a11(0x10000000000000000000000000000000000000000) = EXP v1a0f(0x2), v1a0d(0xa0)
    0x1a12: v1a12(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a11(0x10000000000000000000000000000000000000000), v1a0b(0x1)
    0x1a13: v1a13 = AND v1a12(0xffffffffffffffffffffffffffffffffffffffff), v1a0a
    0x1a14: v1a14(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1a36: v1a36(0x40) = CONST 
    0x1a38: v1a38 = MLOAD v1a36(0x40)
    0x1a3b: MSTORE v1a38, v1133arg0
    0x1a3c: v1a3c(0x20) = CONST 
    0x1a3e: v1a3e = ADD v1a3c(0x20), v1a38
    0x1a3f: v1a3f(0x40) = CONST 
    0x1a41: v1a41 = MLOAD v1a3f(0x40)
    0x1a44: v1a44 = SUB v1a3e, v1a41
    0x1a46: LOG3 v1a41, v1a44, v1a14(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1a13, v1a09
    0x1a48: v1a48(0x1) = CONST 
    0x1a51: JUMP v1149(0x1958d)

    Begin block 0x1958d
    prev=[0x198c], succ=[0x2284f]
    =================================
    0x1de75: v1de75(0x2284f) = CONST 
    0x1de95: JUMP v1de75(0x2284f)

    Begin block 0x2284f
    prev=[0x1958d], succ=[]
    =================================
    0x22855: RETURNPRIVATE v1133arg2, v1a48(0x1)

}

function 0x1270(v1270arg0, v1270arg1) private {
    Begin block 0x1270
    prev=[], succ=[0x1293, 0x1297]
    =================================
    0x1271: v1271(0x1) = CONST 
    0x1273: v1273(0xa0) = CONST 
    0x1275: v1275(0x2) = CONST 
    0x1277: v1277(0x10000000000000000000000000000000000000000) = EXP v1275(0x2), v1273(0xa0)
    0x1278: v1278(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1277(0x10000000000000000000000000000000000000000), v1271(0x1)
    0x1279: v1279 = CALLER 
    0x127a: v127a = AND v1279, v1278(0xffffffffffffffffffffffffffffffffffffffff)
    0x127b: v127b(0x0) = CONST 
    0x127f: MSTORE v127b(0x0), v127a
    0x1280: v1280(0x7) = CONST 
    0x1282: v1282(0x20) = CONST 
    0x1284: MSTORE v1282(0x20), v1280(0x7)
    0x1285: v1285(0x40) = CONST 
    0x1288: v1288 = SHA3 v127b(0x0), v1285(0x40)
    0x1289: v1289 = SLOAD v1288
    0x128a: v128a(0xff) = CONST 
    0x128c: v128c = AND v128a(0xff), v1289
    0x128d: v128d = ISZERO v128c
    0x128e: v128e = ISZERO v128d
    0x128f: v128f(0x1297) = CONST 
    0x1292: JUMPI v128f(0x1297), v128e

    Begin block 0x1293
    prev=[0x1270], succ=[]
    =================================
    0x1293: v1293(0x0) = CONST 
    0x1296: REVERT v1293(0x0), v1293(0x0)

    Begin block 0x1297
    prev=[0x1270], succ=[0x12e3, 0xdc90x1270]
    =================================
    0x1298: v1298(0xb) = CONST 
    0x129a: v129a = SLOAD v1298(0xb)
    0x129b: v129b(0x1) = CONST 
    0x129d: v129d(0xa0) = CONST 
    0x129f: v129f(0x2) = CONST 
    0x12a1: v12a1(0x10000000000000000000000000000000000000000) = EXP v129f(0x2), v129d(0xa0)
    0x12a2: v12a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12a1(0x10000000000000000000000000000000000000000), v129b(0x1)
    0x12a3: v12a3 = AND v12a2(0xffffffffffffffffffffffffffffffffffffffff), v129a
    0x12a4: v12a4(0xbe0f27cf) = CONST 
    0x12aa: v12aa(0x40) = CONST 
    0x12ac: v12ac = MLOAD v12aa(0x40)
    0x12ad: v12ad(0xe0) = CONST 
    0x12af: v12af(0x2) = CONST 
    0x12b1: v12b1(0x100000000000000000000000000000000000000000000000000000000) = EXP v12af(0x2), v12ad(0xe0)
    0x12b2: v12b2(0xffffffff) = CONST 
    0x12b8: v12b8(0xbe0f27cf) = AND v12a4(0xbe0f27cf), v12b2(0xffffffff)
    0x12b9: v12b9(0xbe0f27cf00000000000000000000000000000000000000000000000000000000) = MUL v12b8(0xbe0f27cf), v12b1(0x100000000000000000000000000000000000000000000000000000000)
    0x12bb: MSTORE v12ac, v12b9(0xbe0f27cf00000000000000000000000000000000000000000000000000000000)
    0x12bc: v12bc(0x1) = CONST 
    0x12be: v12be(0xa0) = CONST 
    0x12c0: v12c0(0x2) = CONST 
    0x12c2: v12c2(0x10000000000000000000000000000000000000000) = EXP v12c0(0x2), v12be(0xa0)
    0x12c3: v12c3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v12c2(0x10000000000000000000000000000000000000000), v12bc(0x1)
    0x12c6: v12c6 = AND v1270arg0, v12c3(0xffffffffffffffffffffffffffffffffffffffff)
    0x12c7: v12c7(0x4) = CONST 
    0x12ca: v12ca = ADD v12ac, v12c7(0x4)
    0x12cb: MSTORE v12ca, v12c6
    0x12cc: v12cc(0x24) = CONST 
    0x12ce: v12ce = ADD v12cc(0x24), v12ac
    0x12cf: v12cf(0x0) = CONST 
    0x12d1: v12d1(0x40) = CONST 
    0x12d3: v12d3 = MLOAD v12d1(0x40)
    0x12d6: v12d6 = SUB v12ce, v12d3
    0x12d8: v12d8(0x0) = CONST 
    0x12dc: v12dc = EXTCODESIZE v12a3
    0x12dd: v12dd = ISZERO v12dc
    0x12de: v12de = ISZERO v12dd
    0x12df: v12df(0xdc9) = CONST 
    0x12e2: JUMPI v12df(0xdc9), v12de

    Begin block 0x12e3
    prev=[0x1297], succ=[]
    =================================
    0x12e3: v12e3(0x0) = CONST 
    0x12e6: REVERT v12e3(0x0), v12e3(0x0)

    Begin block 0xdc90x1270
    prev=[0x1297], succ=[0xdd60x1270, 0xdda0x1270]
    =================================
    0xdca0x1270: v1270dca(0x2c6) = CONST 
    0xdcd0x1270: v1270dcd = GAS 
    0xdce0x1270: v1270dce = SUB v1270dcd, v1270dca(0x2c6)
    0xdcf0x1270: v1270dcf = CALL v1270dce, v12a3, v12d8(0x0), v12d3, v12d6, v12d3, v12cf(0x0)
    0xdd00x1270: v1270dd0 = ISZERO v1270dcf
    0xdd10x1270: v1270dd1 = ISZERO v1270dd0
    0xdd20x1270: v1270dd2(0xdda) = CONST 
    0xdd50x1270: JUMPI v1270dd2(0xdda), v1270dd1

    Begin block 0xdd60x1270
    prev=[0xdc90x1270], succ=[]
    =================================
    0xdd60x1270: v1270dd6(0x0) = CONST 
    0xdd90x1270: REVERT v1270dd6(0x0), v1270dd6(0x0)

    Begin block 0xdda0x1270
    prev=[0xdc90x1270], succ=[]
    =================================
    0xddf0x1270: RETURNPRIVATE v1270arg1

}

function 0x12e7(v12e7arg0, v12e7arg1, v12e7arg2, v12e7arg3) private {
    Begin block 0x12e7
    prev=[], succ=[0x12f8, 0x12fc]
    =================================
    0x12e8: v12e8(0x8) = CONST 
    0x12ea: v12ea = SLOAD v12e8(0x8)
    0x12eb: v12eb(0x0) = CONST 
    0x12f0: v12f0(0xff) = CONST 
    0x12f2: v12f2 = AND v12f0(0xff), v12ea
    0x12f3: v12f3 = ISZERO v12f2
    0x12f4: v12f4(0x12fc) = CONST 
    0x12f7: JUMPI v12f4(0x12fc), v12f3

    Begin block 0x12f8
    prev=[0x12e7], succ=[]
    =================================
    0x12f8: v12f8(0x0) = CONST 
    0x12fb: REVERT v12f8(0x0), v12f8(0x0)

    Begin block 0x12fc
    prev=[0x12e7], succ=[0x1a52]
    =================================
    0x12fd: v12fd(0x1307) = CONST 
    0x1303: v1303(0x1a52) = CONST 
    0x1306: JUMP v1303(0x1a52)

    Begin block 0x1a52
    prev=[0x12fc], succ=[0x1a78, 0x1a7c]
    =================================
    0x1a53: v1a53(0x1) = CONST 
    0x1a55: v1a55(0xa0) = CONST 
    0x1a57: v1a57(0x2) = CONST 
    0x1a59: v1a59(0x10000000000000000000000000000000000000000) = EXP v1a57(0x2), v1a55(0xa0)
    0x1a5a: v1a5a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a59(0x10000000000000000000000000000000000000000), v1a53(0x1)
    0x1a5b: v1a5b = CALLER 
    0x1a5c: v1a5c = AND v1a5b, v1a5a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a5d: v1a5d(0x0) = CONST 
    0x1a61: MSTORE v1a5d(0x0), v1a5c
    0x1a62: v1a62(0x4) = CONST 
    0x1a64: v1a64(0x20) = CONST 
    0x1a66: MSTORE v1a64(0x20), v1a62(0x4)
    0x1a67: v1a67(0x40) = CONST 
    0x1a6a: v1a6a = SHA3 v1a5d(0x0), v1a67(0x40)
    0x1a6b: v1a6b = SLOAD v1a6a
    0x1a72: v1a72 = LT v1a6b, v12e7arg1
    0x1a73: v1a73 = ISZERO v1a72
    0x1a74: v1a74(0x1a7c) = CONST 
    0x1a77: JUMPI v1a74(0x1a7c), v1a73

    Begin block 0x1a78
    prev=[0x1a52], succ=[]
    =================================
    0x1a78: v1a78(0x0) = CONST 
    0x1a7b: REVERT v1a78(0x0), v1a78(0x0)

    Begin block 0x1a7c
    prev=[0x1a52], succ=[0x1ab8]
    =================================
    0x1a7d: v1a7d(0x1) = CONST 
    0x1a7f: v1a7f(0xa0) = CONST 
    0x1a81: v1a81(0x2) = CONST 
    0x1a83: v1a83(0x10000000000000000000000000000000000000000) = EXP v1a81(0x2), v1a7f(0xa0)
    0x1a84: v1a84(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a83(0x10000000000000000000000000000000000000000), v1a7d(0x1)
    0x1a85: v1a85 = CALLER 
    0x1a87: v1a87 = AND v1a84(0xffffffffffffffffffffffffffffffffffffffff), v1a85
    0x1a88: v1a88(0x0) = CONST 
    0x1a8c: MSTORE v1a88(0x0), v1a87
    0x1a8d: v1a8d(0x4) = CONST 
    0x1a8f: v1a8f(0x20) = CONST 
    0x1a91: MSTORE v1a8f(0x20), v1a8d(0x4)
    0x1a92: v1a92(0x40) = CONST 
    0x1a96: v1a96 = SHA3 v1a88(0x0), v1a92(0x40)
    0x1a98: v1a98 = SLOAD v1a96
    0x1a9b: v1a9b = SUB v1a98, v12e7arg1
    0x1a9d: SSTORE v1a96, v1a9b
    0x1aa0: v1aa0 = AND v12e7arg2, v1a84(0xffffffffffffffffffffffffffffffffffffffff)
    0x1aa2: MSTORE v1a88(0x0), v1aa0
    0x1aa3: v1aa3 = SHA3 v1a88(0x0), v1a92(0x40)
    0x1aa4: v1aa4 = SLOAD v1aa3
    0x1aa6: v1aa6 = EXTCODESIZE v12e7arg2
    0x1aa9: v1aa9(0x1ab8) = CONST 
    0x1aae: v1aae(0xffffffff) = CONST 
    0x1ab3: v1ab3(0x1778) = CONST 
    0x1ab6: v1ab6(0x1778) = AND v1ab3(0x1778), v1aae(0xffffffff)
    0x1ab7: v1ab7_0 = CALLPRIVATE v1ab6(0x1778), v12e7arg1, v1aa4, v1aa9(0x1ab8)

    Begin block 0x1ab8
    prev=[0x1a7c], succ=[0x1adc, 0x1bbe]
    =================================
    0x1ab9: v1ab9(0x1) = CONST 
    0x1abb: v1abb(0xa0) = CONST 
    0x1abd: v1abd(0x2) = CONST 
    0x1abf: v1abf(0x10000000000000000000000000000000000000000) = EXP v1abd(0x2), v1abb(0xa0)
    0x1ac0: v1ac0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1abf(0x10000000000000000000000000000000000000000), v1ab9(0x1)
    0x1ac2: v1ac2 = AND v12e7arg2, v1ac0(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ac3: v1ac3(0x0) = CONST 
    0x1ac7: MSTORE v1ac3(0x0), v1ac2
    0x1ac8: v1ac8(0x4) = CONST 
    0x1aca: v1aca(0x20) = CONST 
    0x1acc: MSTORE v1aca(0x20), v1ac8(0x4)
    0x1acd: v1acd(0x40) = CONST 
    0x1ad0: v1ad0 = SHA3 v1ac3(0x0), v1acd(0x40)
    0x1ad4: SSTORE v1ad0, v1ab7_0
    0x1ad6: v1ad6 = GT v1aa6, v1ac3(0x0)
    0x1ad7: v1ad7 = ISZERO v1ad6
    0x1ad8: v1ad8(0x1bbe) = CONST 
    0x1adb: JUMPI v1ad8(0x1bbe), v1ad7

    Begin block 0x1adc
    prev=[0x1ab8], succ=[0x1b44]
    =================================
    0x1ade: v1ade(0x1) = CONST 
    0x1ae0: v1ae0(0xa0) = CONST 
    0x1ae2: v1ae2(0x2) = CONST 
    0x1ae4: v1ae4(0x10000000000000000000000000000000000000000) = EXP v1ae2(0x2), v1ae0(0xa0)
    0x1ae5: v1ae5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ae4(0x10000000000000000000000000000000000000000), v1ade(0x1)
    0x1ae7: v1ae7 = AND v12e7arg2, v1ae5(0xffffffffffffffffffffffffffffffffffffffff)
    0x1ae8: v1ae8(0xc0ee0b8a) = CONST 
    0x1aed: v1aed = CALLER 
    0x1af0: v1af0(0x40) = CONST 
    0x1af2: v1af2 = MLOAD v1af0(0x40)
    0x1af4: v1af4(0xffffffff) = CONST 
    0x1af9: v1af9(0xc0ee0b8a) = AND v1af4(0xffffffff), v1ae8(0xc0ee0b8a)
    0x1afa: v1afa(0xe0) = CONST 
    0x1afc: v1afc(0x2) = CONST 
    0x1afe: v1afe(0x100000000000000000000000000000000000000000000000000000000) = EXP v1afc(0x2), v1afa(0xe0)
    0x1aff: v1aff(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000) = MUL v1afe(0x100000000000000000000000000000000000000000000000000000000), v1af9(0xc0ee0b8a)
    0x1b01: MSTORE v1af2, v1aff(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000)
    0x1b02: v1b02(0x4) = CONST 
    0x1b04: v1b04 = ADD v1b02(0x4), v1af2
    0x1b07: v1b07(0x1) = CONST 
    0x1b09: v1b09(0xa0) = CONST 
    0x1b0b: v1b0b(0x2) = CONST 
    0x1b0d: v1b0d(0x10000000000000000000000000000000000000000) = EXP v1b0b(0x2), v1b09(0xa0)
    0x1b0e: v1b0e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b0d(0x10000000000000000000000000000000000000000), v1b07(0x1)
    0x1b0f: v1b0f = AND v1b0e(0xffffffffffffffffffffffffffffffffffffffff), v1aed
    0x1b10: v1b10(0x1) = CONST 
    0x1b12: v1b12(0xa0) = CONST 
    0x1b14: v1b14(0x2) = CONST 
    0x1b16: v1b16(0x10000000000000000000000000000000000000000) = EXP v1b14(0x2), v1b12(0xa0)
    0x1b17: v1b17(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1b16(0x10000000000000000000000000000000000000000), v1b10(0x1)
    0x1b18: v1b18 = AND v1b17(0xffffffffffffffffffffffffffffffffffffffff), v1b0f
    0x1b1a: MSTORE v1b04, v1b18
    0x1b1b: v1b1b(0x20) = CONST 
    0x1b1d: v1b1d = ADD v1b1b(0x20), v1b04
    0x1b20: MSTORE v1b1d, v12e7arg1
    0x1b21: v1b21(0x20) = CONST 
    0x1b23: v1b23 = ADD v1b21(0x20), v1b1d
    0x1b25: v1b25(0x20) = CONST 
    0x1b27: v1b27 = ADD v1b25(0x20), v1b23
    0x1b2a: v1b2a = SUB v1b27, v1b04
    0x1b2c: MSTORE v1b23, v1b2a
    0x1b30: v1b30 = MLOAD v12e7arg0
    0x1b32: MSTORE v1b27, v1b30
    0x1b33: v1b33(0x20) = CONST 
    0x1b35: v1b35 = ADD v1b33(0x20), v1b27
    0x1b39: v1b39 = MLOAD v12e7arg0
    0x1b3b: v1b3b(0x20) = CONST 
    0x1b3d: v1b3d = ADD v1b3b(0x20), v12e7arg0
    0x1b42: v1b42(0x0) = CONST 
    0x8c3a: v8c3a(0x1b44) = CONST 
    0x8c5a: JUMP v8c3a(0x1b44)

    Begin block 0x1b44
    prev=[0x1adc, 0x1b4d], succ=[0x1b4d, 0x1b5c]
    =================================
    0x1b44_0x0: v1b44_0 = PHI v1b42(0x0), v1b57
    0x1b47: v1b47 = LT v1b44_0, v1b39
    0x1b48: v1b48 = ISZERO v1b47
    0x1b49: v1b49(0x1b5c) = CONST 
    0x1b4c: JUMPI v1b49(0x1b5c), v1b48

    Begin block 0x1b4d
    prev=[0x1b44], succ=[0x1b44]
    =================================
    0x1b4d_0x0: v1b4d_0 = PHI v1b42(0x0), v1b57
    0x1b4f: v1b4f = ADD v1b3d, v1b4d_0
    0x1b50: v1b50 = MLOAD v1b4f
    0x1b53: v1b53 = ADD v1b4d_0, v1b35
    0x1b54: MSTORE v1b53, v1b50
    0x1b55: v1b55(0x20) = CONST 
    0x1b57: v1b57 = ADD v1b55(0x20), v1b4d_0
    0x1b58: v1b58(0x1b44) = CONST 
    0x1b5b: JUMP v1b58(0x1b44)

    Begin block 0x1b5c
    prev=[0x1b44], succ=[0x1b70, 0x1b89]
    =================================
    0x1b65: v1b65 = ADD v1b39, v1b35
    0x1b67: v1b67(0x1f) = CONST 
    0x1b69: v1b69 = AND v1b67(0x1f), v1b39
    0x1b6b: v1b6b = ISZERO v1b69
    0x1b6c: v1b6c(0x1b89) = CONST 
    0x1b6f: JUMPI v1b6c(0x1b89), v1b6b

    Begin block 0x1b70
    prev=[0x1b5c], succ=[0x1b89]
    =================================
    0x1b72: v1b72 = SUB v1b65, v1b69
    0x1b74: v1b74 = MLOAD v1b72
    0x1b75: v1b75(0x1) = CONST 
    0x1b78: v1b78(0x20) = CONST 
    0x1b7a: v1b7a = SUB v1b78(0x20), v1b69
    0x1b7b: v1b7b(0x100) = CONST 
    0x1b7e: v1b7e = EXP v1b7b(0x100), v1b7a
    0x1b7f: v1b7f = SUB v1b7e, v1b75(0x1)
    0x1b80: v1b80 = NOT v1b7f
    0x1b81: v1b81 = AND v1b80, v1b74
    0x1b83: MSTORE v1b72, v1b81
    0x1b84: v1b84(0x20) = CONST 
    0x1b86: v1b86 = ADD v1b84(0x20), v1b72
    0x963a: v963a(0x1b89) = CONST 
    0x965a: JUMP v963a(0x1b89)

    Begin block 0x1b89
    prev=[0x1b5c, 0x1b70], succ=[0x1ba5, 0x1ba9]
    =================================
    0x1b89_0x1: v1b89_1 = PHI v1b65, v1b86
    0x1b91: v1b91(0x0) = CONST 
    0x1b93: v1b93(0x40) = CONST 
    0x1b95: v1b95 = MLOAD v1b93(0x40)
    0x1b98: v1b98 = SUB v1b89_1, v1b95
    0x1b9a: v1b9a(0x0) = CONST 
    0x1b9e: v1b9e = EXTCODESIZE v1ae7
    0x1b9f: v1b9f = ISZERO v1b9e
    0x1ba0: v1ba0 = ISZERO v1b9f
    0x1ba1: v1ba1(0x1ba9) = CONST 
    0x1ba4: JUMPI v1ba1(0x1ba9), v1ba0

    Begin block 0x1ba5
    prev=[0x1b89], succ=[]
    =================================
    0x1ba5: v1ba5(0x0) = CONST 
    0x1ba8: REVERT v1ba5(0x0), v1ba5(0x0)

    Begin block 0x1ba9
    prev=[0x1b89], succ=[0x1bb6, 0x1bba]
    =================================
    0x1baa: v1baa(0x2c6) = CONST 
    0x1bad: v1bad = GAS 
    0x1bae: v1bae = SUB v1bad, v1baa(0x2c6)
    0x1baf: v1baf = CALL v1bae, v1ae7, v1b9a(0x0), v1b95, v1b98, v1b95, v1b91(0x0)
    0x1bb0: v1bb0 = ISZERO v1baf
    0x1bb1: v1bb1 = ISZERO v1bb0
    0x1bb2: v1bb2(0x1bba) = CONST 
    0x1bb5: JUMPI v1bb2(0x1bba), v1bb1

    Begin block 0x1bb6
    prev=[0x1ba9], succ=[]
    =================================
    0x1bb6: v1bb6(0x0) = CONST 
    0x1bb9: REVERT v1bb6(0x0), v1bb6(0x0)

    Begin block 0x1bba
    prev=[0x1ba9], succ=[0x1bbe]
    =================================
    0xa03a: va03a(0x1bbe) = CONST 
    0xa05a: JUMP va03a(0x1bbe)

    Begin block 0x1bbe
    prev=[0x1ab8, 0x1bba], succ=[0x1bcf]
    =================================
    0x1bc0: v1bc0(0x40) = CONST 
    0x1bc2: v1bc2 = MLOAD v1bc0(0x40)
    0x1bc6: v1bc6 = MLOAD v12e7arg0
    0x1bc8: v1bc8(0x20) = CONST 
    0x1bca: v1bca = ADD v1bc8(0x20), v12e7arg0
    0xaa3a: vaa3a(0x1bcf) = CONST 
    0xaa5a: JUMP vaa3a(0x1bcf)

    Begin block 0x1bcf
    prev=[0x1bbe, 0x1bd8], succ=[0x1bd8, 0x1bee]
    =================================
    0x1bcf_0x2: v1bcf_2 = PHI v1bc6, v1be1
    0x1bd0: v1bd0(0x20) = CONST 
    0x1bd3: v1bd3 = LT v1bcf_2, v1bd0(0x20)
    0x1bd4: v1bd4(0x1bee) = CONST 
    0x1bd7: JUMPI v1bd4(0x1bee), v1bd3

    Begin block 0x1bd8
    prev=[0x1bcf], succ=[0x1bcf]
    =================================
    0x1bd8_0x0: v1bd8_0 = PHI v1bca, v1be9
    0x1bd8_0x1: v1bd8_1 = PHI v1bc2, v1be7
    0x1bd8_0x2: v1bd8_2 = PHI v1bc6, v1be1
    0x1bd9: v1bd9 = MLOAD v1bd8_0
    0x1bdb: MSTORE v1bd8_1, v1bd9
    0x1bdc: v1bdc(0x1f) = CONST 
    0x1bde: v1bde(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v1bdc(0x1f)
    0x1be1: v1be1 = ADD v1bd8_2, v1bde(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0x1be3: v1be3(0x20) = CONST 
    0x1be7: v1be7 = ADD v1be3(0x20), v1bd8_1
    0x1be9: v1be9 = ADD v1be3(0x20), v1bd8_0
    0x1bea: v1bea(0x1bcf) = CONST 
    0x1bed: JUMP v1bea(0x1bcf)

    Begin block 0x1bee
    prev=[0x1bcf], succ=[0x1307]
    =================================
    0x1bee_0x0: v1bee_0 = PHI v1bca, v1be9
    0x1bee_0x1: v1bee_1 = PHI v1bc2, v1be7
    0x1bee_0x2: v1bee_2 = PHI v1bc6, v1be1
    0x1bef: v1bef(0x1) = CONST 
    0x1bf2: v1bf2(0x20) = CONST 
    0x1bf4: v1bf4 = SUB v1bf2(0x20), v1bee_2
    0x1bf5: v1bf5(0x100) = CONST 
    0x1bf8: v1bf8 = EXP v1bf5(0x100), v1bf4
    0x1bf9: v1bf9 = SUB v1bf8, v1bef(0x1)
    0x1bfb: v1bfb = NOT v1bf9
    0x1bfd: v1bfd = MLOAD v1bee_0
    0x1bfe: v1bfe = AND v1bfd, v1bfb
    0x1c01: v1c01 = MLOAD v1bee_1
    0x1c02: v1c02 = AND v1c01, v1bf9
    0x1c03: v1c03 = OR v1c02, v1bfe
    0x1c06: MSTORE v1bee_1, v1c03
    0x1c0d: v1c0d = ADD v1bc6, v1bc2
    0x1c10: v1c10(0x40) = CONST 
    0x1c15: v1c15 = MLOAD v1c10(0x40)
    0x1c18: v1c18 = SUB v1c0d, v1c15
    0x1c1a: v1c1a = SHA3 v1c15, v1c18
    0x1c1c: v1c1c(0x1) = CONST 
    0x1c1e: v1c1e(0xa0) = CONST 
    0x1c20: v1c20(0x2) = CONST 
    0x1c22: v1c22(0x10000000000000000000000000000000000000000) = EXP v1c20(0x2), v1c1e(0xa0)
    0x1c23: v1c23(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c22(0x10000000000000000000000000000000000000000), v1c1c(0x1)
    0x1c24: v1c24 = AND v1c23(0xffffffffffffffffffffffffffffffffffffffff), v12e7arg2
    0x1c25: v1c25 = CALLER 
    0x1c26: v1c26(0x1) = CONST 
    0x1c28: v1c28(0xa0) = CONST 
    0x1c2a: v1c2a(0x2) = CONST 
    0x1c2c: v1c2c(0x10000000000000000000000000000000000000000) = EXP v1c2a(0x2), v1c28(0xa0)
    0x1c2d: v1c2d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c2c(0x10000000000000000000000000000000000000000), v1c26(0x1)
    0x1c2e: v1c2e = AND v1c2d(0xffffffffffffffffffffffffffffffffffffffff), v1c25
    0x1c2f: v1c2f(0x9bfafdc2ae8835972d7b64ef3f8f307165ac22ceffde4a742c52da5487f45fd1) = CONST 
    0x1c51: v1c51(0x40) = CONST 
    0x1c53: v1c53 = MLOAD v1c51(0x40)
    0x1c56: MSTORE v1c53, v12e7arg1
    0x1c57: v1c57(0x20) = CONST 
    0x1c59: v1c59 = ADD v1c57(0x20), v1c53
    0x1c5a: v1c5a(0x40) = CONST 
    0x1c5c: v1c5c = MLOAD v1c5a(0x40)
    0x1c5f: v1c5f = SUB v1c59, v1c5c
    0x1c61: LOG4 v1c5c, v1c5f, v1c2f(0x9bfafdc2ae8835972d7b64ef3f8f307165ac22ceffde4a742c52da5487f45fd1), v1c2e, v1c24, v1c1a
    0x1c63: v1c63(0x1) = CONST 
    0x1c6c: JUMP v12fd(0x1307)

    Begin block 0x1307
    prev=[0x1bee], succ=[]
    =================================
    0x130f: RETURNPRIVATE v12e7arg3, v1c63(0x1)

}

function 0x1399(v1399arg0, v1399arg1) private {
    Begin block 0x1399
    prev=[], succ=[0x13bc, 0x13c0]
    =================================
    0x139a: v139a(0x1) = CONST 
    0x139c: v139c(0xa0) = CONST 
    0x139e: v139e(0x2) = CONST 
    0x13a0: v13a0(0x10000000000000000000000000000000000000000) = EXP v139e(0x2), v139c(0xa0)
    0x13a1: v13a1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13a0(0x10000000000000000000000000000000000000000), v139a(0x1)
    0x13a2: v13a2 = CALLER 
    0x13a3: v13a3 = AND v13a2, v13a1(0xffffffffffffffffffffffffffffffffffffffff)
    0x13a4: v13a4(0x0) = CONST 
    0x13a8: MSTORE v13a4(0x0), v13a3
    0x13a9: v13a9(0x7) = CONST 
    0x13ab: v13ab(0x20) = CONST 
    0x13ad: MSTORE v13ab(0x20), v13a9(0x7)
    0x13ae: v13ae(0x40) = CONST 
    0x13b1: v13b1 = SHA3 v13a4(0x0), v13ae(0x40)
    0x13b2: v13b2 = SLOAD v13b1
    0x13b3: v13b3(0xff) = CONST 
    0x13b5: v13b5 = AND v13b3(0xff), v13b2
    0x13b6: v13b6 = ISZERO v13b5
    0x13b7: v13b7 = ISZERO v13b6
    0x13b8: v13b8(0x13c0) = CONST 
    0x13bb: JUMPI v13b8(0x13c0), v13b7

    Begin block 0x13bc
    prev=[0x1399], succ=[]
    =================================
    0x13bc: v13bc(0x0) = CONST 
    0x13bf: REVERT v13bc(0x0), v13bc(0x0)

    Begin block 0x13c0
    prev=[0x1399], succ=[0x1414, 0xdc90x1399]
    =================================
    0x13c1: v13c1(0xa) = CONST 
    0x13c3: v13c3 = SLOAD v13c1(0xa)
    0x13c4: v13c4(0x1) = CONST 
    0x13c6: v13c6(0xa0) = CONST 
    0x13c8: v13c8(0x2) = CONST 
    0x13ca: v13ca(0x10000000000000000000000000000000000000000) = EXP v13c8(0x2), v13c6(0xa0)
    0x13cb: v13cb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13ca(0x10000000000000000000000000000000000000000), v13c4(0x1)
    0x13cc: v13cc = AND v13cb(0xffffffffffffffffffffffffffffffffffffffff), v13c3
    0x13cd: v13cd(0x1a62c928) = CONST 
    0x13d2: v13d2 = CALLER 
    0x13d4: v13d4(0x40) = CONST 
    0x13d6: v13d6 = MLOAD v13d4(0x40)
    0x13d7: v13d7(0xe0) = CONST 
    0x13d9: v13d9(0x2) = CONST 
    0x13db: v13db(0x100000000000000000000000000000000000000000000000000000000) = EXP v13d9(0x2), v13d7(0xe0)
    0x13dc: v13dc(0xffffffff) = CONST 
    0x13e2: v13e2(0x1a62c928) = AND v13cd(0x1a62c928), v13dc(0xffffffff)
    0x13e3: v13e3(0x1a62c92800000000000000000000000000000000000000000000000000000000) = MUL v13e2(0x1a62c928), v13db(0x100000000000000000000000000000000000000000000000000000000)
    0x13e5: MSTORE v13d6, v13e3(0x1a62c92800000000000000000000000000000000000000000000000000000000)
    0x13e6: v13e6(0x1) = CONST 
    0x13e8: v13e8(0xa0) = CONST 
    0x13ea: v13ea(0x2) = CONST 
    0x13ec: v13ec(0x10000000000000000000000000000000000000000) = EXP v13ea(0x2), v13e8(0xa0)
    0x13ed: v13ed(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13ec(0x10000000000000000000000000000000000000000), v13e6(0x1)
    0x13f0: v13f0 = AND v13ed(0xffffffffffffffffffffffffffffffffffffffff), v13d2
    0x13f1: v13f1(0x4) = CONST 
    0x13f4: v13f4 = ADD v13d6, v13f1(0x4)
    0x13f5: MSTORE v13f4, v13f0
    0x13f7: v13f7 = AND v13ed(0xffffffffffffffffffffffffffffffffffffffff), v1399arg0
    0x13f8: v13f8(0x24) = CONST 
    0x13fb: v13fb = ADD v13d6, v13f8(0x24)
    0x13fc: MSTORE v13fb, v13f7
    0x13fd: v13fd(0x44) = CONST 
    0x13ff: v13ff = ADD v13fd(0x44), v13d6
    0x1400: v1400(0x0) = CONST 
    0x1402: v1402(0x40) = CONST 
    0x1404: v1404 = MLOAD v1402(0x40)
    0x1407: v1407 = SUB v13ff, v1404
    0x1409: v1409(0x0) = CONST 
    0x140d: v140d = EXTCODESIZE v13cc
    0x140e: v140e = ISZERO v140d
    0x140f: v140f = ISZERO v140e
    0x1410: v1410(0xdc9) = CONST 
    0x1413: JUMPI v1410(0xdc9), v140f

    Begin block 0x1414
    prev=[0x13c0], succ=[]
    =================================
    0x1414: v1414(0x0) = CONST 
    0x1417: REVERT v1414(0x0), v1414(0x0)

    Begin block 0xdc90x1399
    prev=[0x13c0], succ=[0xdd60x1399, 0xdda0x1399]
    =================================
    0xdca0x1399: v1399dca(0x2c6) = CONST 
    0xdcd0x1399: v1399dcd = GAS 
    0xdce0x1399: v1399dce = SUB v1399dcd, v1399dca(0x2c6)
    0xdcf0x1399: v1399dcf = CALL v1399dce, v13cc, v1409(0x0), v1404, v1407, v1404, v1400(0x0)
    0xdd00x1399: v1399dd0 = ISZERO v1399dcf
    0xdd10x1399: v1399dd1 = ISZERO v1399dd0
    0xdd20x1399: v1399dd2(0xdda) = CONST 
    0xdd50x1399: JUMPI v1399dd2(0xdda), v1399dd1

    Begin block 0xdd60x1399
    prev=[0xdc90x1399], succ=[]
    =================================
    0xdd60x1399: v1399dd6(0x0) = CONST 
    0xdd90x1399: REVERT v1399dd6(0x0), v1399dd6(0x0)

    Begin block 0xdda0x1399
    prev=[0xdc90x1399], succ=[]
    =================================
    0xddf0x1399: RETURNPRIVATE v1399arg1

}

function 0x14f2(v14f2arg0, v14f2arg1) private {
    Begin block 0x14f2
    prev=[], succ=[0x1561, 0x1565]
    =================================
    0x14f3: v14f3(0x0) = CONST 
    0x14f6: v14f6(0x0) = CONST 
    0x14f9: v14f9(0x0) = CONST 
    0x14fc: v14fc(0x0) = CONST 
    0x14ff: v14ff(0x0) = CONST 
    0x1502: v1502(0x9) = CONST 
    0x1504: v1504(0x0) = CONST 
    0x1507: v1507 = SLOAD v1502(0x9)
    0x1509: v1509(0x100) = CONST 
    0x150c: v150c(0x1) = EXP v1509(0x100), v1504(0x0)
    0x150e: v150e = DIV v1507, v150c(0x1)
    0x150f: v150f(0x1) = CONST 
    0x1511: v1511(0xa0) = CONST 
    0x1513: v1513(0x2) = CONST 
    0x1515: v1515(0x10000000000000000000000000000000000000000) = EXP v1513(0x2), v1511(0xa0)
    0x1516: v1516(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1515(0x10000000000000000000000000000000000000000), v150f(0x1)
    0x1517: v1517 = AND v1516(0xffffffffffffffffffffffffffffffffffffffff), v150e
    0x1518: v1518(0x1) = CONST 
    0x151a: v151a(0xa0) = CONST 
    0x151c: v151c(0x2) = CONST 
    0x151e: v151e(0x10000000000000000000000000000000000000000) = EXP v151c(0x2), v151a(0xa0)
    0x151f: v151f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v151e(0x10000000000000000000000000000000000000000), v1518(0x1)
    0x1520: v1520 = AND v151f(0xffffffffffffffffffffffffffffffffffffffff), v1517
    0x1521: v1521(0x4f22bcf8) = CONST 
    0x1527: v1527(0x0) = CONST 
    0x1529: v1529(0x40) = CONST 
    0x152b: v152b = MLOAD v1529(0x40)
    0x152c: v152c(0x20) = CONST 
    0x152e: v152e = ADD v152c(0x20), v152b
    0x152f: MSTORE v152e, v1527(0x0)
    0x1530: v1530(0x40) = CONST 
    0x1532: v1532 = MLOAD v1530(0x40)
    0x1533: v1533(0xe0) = CONST 
    0x1535: v1535(0x2) = CONST 
    0x1537: v1537(0x100000000000000000000000000000000000000000000000000000000) = EXP v1535(0x2), v1533(0xe0)
    0x1538: v1538(0xffffffff) = CONST 
    0x153e: v153e(0x4f22bcf8) = AND v1521(0x4f22bcf8), v1538(0xffffffff)
    0x153f: v153f(0x4f22bcf800000000000000000000000000000000000000000000000000000000) = MUL v153e(0x4f22bcf8), v1537(0x100000000000000000000000000000000000000000000000000000000)
    0x1541: MSTORE v1532, v153f(0x4f22bcf800000000000000000000000000000000000000000000000000000000)
    0x1542: v1542(0x4) = CONST 
    0x1545: v1545 = ADD v1532, v1542(0x4)
    0x1549: MSTORE v1545, v14f2arg0
    0x154a: v154a(0x24) = CONST 
    0x154c: v154c = ADD v154a(0x24), v1532
    0x154d: v154d(0x20) = CONST 
    0x154f: v154f(0x40) = CONST 
    0x1551: v1551 = MLOAD v154f(0x40)
    0x1554: v1554 = SUB v154c, v1551
    0x1556: v1556(0x0) = CONST 
    0x155a: v155a = EXTCODESIZE v1520
    0x155b: v155b = ISZERO v155a
    0x155c: v155c = ISZERO v155b
    0x155d: v155d(0x1565) = CONST 
    0x1560: JUMPI v155d(0x1565), v155c

    Begin block 0x1561
    prev=[0x14f2], succ=[]
    =================================
    0x1561: v1561(0x0) = CONST 
    0x1564: REVERT v1561(0x0), v1561(0x0)

    Begin block 0x1565
    prev=[0x14f2], succ=[0x1572, 0x1576]
    =================================
    0x1566: v1566(0x2c6) = CONST 
    0x1569: v1569 = GAS 
    0x156a: v156a = SUB v1569, v1566(0x2c6)
    0x156b: v156b = CALL v156a, v1520, v1556(0x0), v1551, v1554, v1551, v154d(0x20)
    0x156c: v156c = ISZERO v156b
    0x156d: v156d = ISZERO v156c
    0x156e: v156e(0x1576) = CONST 
    0x1571: JUMPI v156e(0x1576), v156d

    Begin block 0x1572
    prev=[0x1565], succ=[]
    =================================
    0x1572: v1572(0x0) = CONST 
    0x1575: REVERT v1572(0x0), v1572(0x0)

    Begin block 0x1576
    prev=[0x1565], succ=[0x15d8, 0x7f30x14f2]
    =================================
    0x157a: v157a(0x40) = CONST 
    0x157c: v157c = MLOAD v157a(0x40)
    0x157e: v157e = MLOAD v157c
    0x157f: v157f(0x9) = CONST 
    0x1581: v1581 = SLOAD v157f(0x9)
    0x1585: v1585(0x1) = CONST 
    0x1587: v1587(0xa0) = CONST 
    0x1589: v1589(0x2) = CONST 
    0x158b: v158b(0x10000000000000000000000000000000000000000) = EXP v1589(0x2), v1587(0xa0)
    0x158c: v158c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v158b(0x10000000000000000000000000000000000000000), v1585(0x1)
    0x158d: v158d = AND v158c(0xffffffffffffffffffffffffffffffffffffffff), v1581
    0x1590: v1590(0xa4f82f27) = CONST 
    0x1596: v1596(0x0) = CONST 
    0x1598: v1598(0x40) = CONST 
    0x159a: v159a = MLOAD v1598(0x40)
    0x159b: v159b(0x80) = CONST 
    0x159d: v159d = ADD v159b(0x80), v159a
    0x159e: MSTORE v159d, v1596(0x0)
    0x159f: v159f(0x40) = CONST 
    0x15a1: v15a1 = MLOAD v159f(0x40)
    0x15a2: v15a2(0xe0) = CONST 
    0x15a4: v15a4(0x2) = CONST 
    0x15a6: v15a6(0x100000000000000000000000000000000000000000000000000000000) = EXP v15a4(0x2), v15a2(0xe0)
    0x15a7: v15a7(0xffffffff) = CONST 
    0x15ad: v15ad(0xa4f82f27) = AND v1590(0xa4f82f27), v15a7(0xffffffff)
    0x15ae: v15ae(0xa4f82f2700000000000000000000000000000000000000000000000000000000) = MUL v15ad(0xa4f82f27), v15a6(0x100000000000000000000000000000000000000000000000000000000)
    0x15b0: MSTORE v15a1, v15ae(0xa4f82f2700000000000000000000000000000000000000000000000000000000)
    0x15b1: v15b1(0x1) = CONST 
    0x15b3: v15b3(0xa0) = CONST 
    0x15b5: v15b5(0x2) = CONST 
    0x15b7: v15b7(0x10000000000000000000000000000000000000000) = EXP v15b5(0x2), v15b3(0xa0)
    0x15b8: v15b8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15b7(0x10000000000000000000000000000000000000000), v15b1(0x1)
    0x15bb: v15bb = AND v157e, v15b8(0xffffffffffffffffffffffffffffffffffffffff)
    0x15bc: v15bc(0x4) = CONST 
    0x15bf: v15bf = ADD v15a1, v15bc(0x4)
    0x15c0: MSTORE v15bf, v15bb
    0x15c1: v15c1(0x24) = CONST 
    0x15c3: v15c3 = ADD v15c1(0x24), v15a1
    0x15c4: v15c4(0x80) = CONST 
    0x15c6: v15c6(0x40) = CONST 
    0x15c8: v15c8 = MLOAD v15c6(0x40)
    0x15cb: v15cb = SUB v15c3, v15c8
    0x15cd: v15cd(0x0) = CONST 
    0x15d1: v15d1 = EXTCODESIZE v158d
    0x15d2: v15d2 = ISZERO v15d1
    0x15d3: v15d3 = ISZERO v15d2
    0x15d4: v15d4(0x7f3) = CONST 
    0x15d7: JUMPI v15d4(0x7f3), v15d3

    Begin block 0x15d8
    prev=[0x1576], succ=[]
    =================================
    0x15d8: v15d8(0x0) = CONST 
    0x15db: REVERT v15d8(0x0), v15d8(0x0)

    Begin block 0x7f30x14f2
    prev=[0x1576], succ=[0x8040x14f2, 0x8000x14f2]
    =================================
    0x7f40x14f2: v14f27f4(0x2c6) = CONST 
    0x7f70x14f2: v14f27f7 = GAS 
    0x7f80x14f2: v14f27f8 = SUB v14f27f7, v14f27f4(0x2c6)
    0x7f90x14f2: v14f27f9 = CALL v14f27f8, v158d, v15cd(0x0), v15c8, v15cb, v15c8, v15c4(0x80)
    0x7fa0x14f2: v14f27fa = ISZERO v14f27f9
    0x7fb0x14f2: v14f27fb = ISZERO v14f27fa
    0x7fc0x14f2: v14f27fc(0x804) = CONST 
    0x7ff0x14f2: JUMPI v14f27fc(0x804), v14f27fb

    Begin block 0x8040x14f2
    prev=[0x7f30x14f2], succ=[]
    =================================
    0x8080x14f2: v14f2808(0x40) = CONST 
    0x80a0x14f2: v14f280a = MLOAD v14f2808(0x40)
    0x80c0x14f2: v14f280c = MLOAD v14f280a
    0x80e0x14f2: v14f280e(0x20) = CONST 
    0x8100x14f2: v14f2810 = ADD v14f280e(0x20), v14f280a
    0x8120x14f2: v14f2812 = MLOAD v14f2810
    0x8140x14f2: v14f2814(0x20) = CONST 
    0x8160x14f2: v14f2816 = ADD v14f2814(0x20), v14f2810
    0x8180x14f2: v14f2818 = MLOAD v14f2816
    0x81a0x14f2: v14f281a(0x20) = CONST 
    0x81c0x14f2: v14f281c = ADD v14f281a(0x20), v14f2816
    0x81e0x14f2: v14f281e = MLOAD v14f281c
    0x8360x14f2: RETURNPRIVATE v14f2arg1, v157e, v14f281e, v14f2818, v14f2812, v14f280c

    Begin block 0x8000x14f2
    prev=[0x7f30x14f2], succ=[]
    =================================
    0x8000x14f2: v14f2800(0x0) = CONST 
    0x8030x14f2: REVERT v14f2800(0x0), v14f2800(0x0)

}

function 0x1778(v1778arg0, v1778arg1, v1778arg2) private {
    Begin block 0x1778
    prev=[], succ=[0x1786, 0x1787]
    =================================
    0x1779: v1779(0x0) = CONST 
    0x177d: v177d = ADD v1778arg0, v1778arg1
    0x1780: v1780 = LT v177d, v1778arg1
    0x1781: v1781 = ISZERO v1780
    0x1782: v1782(0x1787) = CONST 
    0x1785: JUMPI v1782(0x1787), v1781

    Begin block 0x1786
    prev=[0x1778], succ=[]
    =================================
    0x1786: THROW 

    Begin block 0x1787
    prev=[0x1778], succ=[]
    =================================
    0x178d: RETURNPRIVATE v1778arg2, v177d

}

function 0x178e(v178earg0, v178earg1, v178earg2) private {
    Begin block 0x178e
    prev=[], succ=[0x179f0x178e, 0x17a30x178e]
    =================================
    0x178f: v178f(0x8) = CONST 
    0x1791: v1791 = SLOAD v178f(0x8)
    0x1792: v1792(0x0) = CONST 
    0x1797: v1797(0xff) = CONST 
    0x1799: v1799 = AND v1797(0xff), v1791
    0x179a: v179a = ISZERO v1799
    0x179b: v179b(0x17a3) = CONST 
    0x179e: JUMPI v179b(0x17a3), v179a

    Begin block 0x179f0x178e
    prev=[0x178e], succ=[]
    =================================
    0x179f0x178e: v178e179f(0x0) = CONST 
    0x17a20x178e: REVERT v178e179f(0x0), v178e179f(0x0)

    Begin block 0x17a30x178e
    prev=[0x178e], succ=[0x17c30x178e]
    =================================
    0x17a40x178e: v178e17a4(0x6) = CONST 
    0x17a60x178e: v178e17a6 = SLOAD v178e17a4(0x6)
    0x17a70x178e: v178e17a7(0x41ae9209d689ea12740c00) = CONST 
    0x17b40x178e: v178e17b4(0x17c3) = CONST 
    0x17b90x178e: v178e17b9(0xffffffff) = CONST 
    0x17be0x178e: v178e17be(0x1778) = CONST 
    0x17c10x178e: v178e17c1(0x1778) = AND v178e17be(0x1778), v178e17b9(0xffffffff)
    0x17c20x178e: v178e17c2_0 = CALLPRIVATE v178e17c1(0x1778), v178earg0, v178e17a6, v178e17b4(0x17c3)

    Begin block 0x17c30x178e
    prev=[0x17a30x178e], succ=[0x17ca0x178e, 0x17df0x178e]
    =================================
    0x17c40x178e: v178e17c4 = GT v178e17c2_0, v178e17a7(0x41ae9209d689ea12740c00)
    0x17c50x178e: v178e17c5 = ISZERO v178e17c4
    0x17c60x178e: v178e17c6(0x17df) = CONST 
    0x17c90x178e: JUMPI v178e17c6(0x17df), v178e17c5

    Begin block 0x17ca0x178e
    prev=[0x17c30x178e], succ=[0x1deb50x178e]
    =================================
    0x17ca0x178e: v178e17ca(0x8) = CONST 
    0x17cd0x178e: v178e17cd = SLOAD v178e17ca(0x8)
    0x17ce0x178e: v178e17ce(0xff) = CONST 
    0x17d00x178e: v178e17d0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v178e17ce(0xff)
    0x17d10x178e: v178e17d1 = AND v178e17d0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v178e17cd
    0x17d20x178e: v178e17d2(0x1) = CONST 
    0x17d40x178e: v178e17d4 = OR v178e17d2(0x1), v178e17d1
    0x17d60x178e: SSTORE v178e17ca(0x8), v178e17d4
    0x17d70x178e: v178e17d7(0x0) = CONST 
    0x17db0x178e: v178e17db(0x1deb5) = CONST 
    0x17de0x178e: JUMP v178e17db(0x1deb5)

    Begin block 0x1deb50x178e
    prev=[0x17ca0x178e], succ=[]
    =================================
    0x1debb0x178e: RETURNPRIVATE v178earg2, v178e17d7(0x0)

    Begin block 0x17df0x178e
    prev=[0x17c30x178e], succ=[0x1c6d0x178e]
    =================================
    0x17e00x178e: v178e17e0(0x1dedb) = CONST 
    0x17e50x178e: v178e17e5(0x1c6d) = CONST 
    0x17e80x178e: JUMP v178e17e5(0x1c6d)

    Begin block 0x1c6d0x178e
    prev=[0x17df0x178e], succ=[0x1c7a0x178e]
    =================================
    0x1c6e0x178e: v178e1c6e(0x0) = CONST 
    0x1c710x178e: v178e1c71(0x0) = CONST 
    0x1c730x178e: v178e1c73(0x1c7a) = CONST 
    0x1c760x178e: v178e1c76(0x1dd8) = CONST 
    0x1c790x178e: v178e1c79_0 = CALLPRIVATE v178e1c76(0x1dd8), v178e1c73(0x1c7a)

    Begin block 0x1c7a0x178e
    prev=[0x1c6d0x178e], succ=[0x1d8f0x178e, 0x1cac0x178e]
    =================================
    0x1c7b0x178e: v178e1c7b(0x6) = CONST 
    0x1c7e0x178e: v178e1c7e = SLOAD v178e1c7b(0x6)
    0x1c800x178e: v178e1c80 = ADD v178earg0, v178e1c7e
    0x1c820x178e: SSTORE v178e1c7b(0x6), v178e1c80
    0x1c830x178e: v178e1c83(0x1) = CONST 
    0x1c850x178e: v178e1c85(0xa0) = CONST 
    0x1c870x178e: v178e1c87(0x2) = CONST 
    0x1c890x178e: v178e1c89(0x10000000000000000000000000000000000000000) = EXP v178e1c87(0x2), v178e1c85(0xa0)
    0x1c8a0x178e: v178e1c8a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v178e1c89(0x10000000000000000000000000000000000000000), v178e1c83(0x1)
    0x1c8c0x178e: v178e1c8c = AND v178earg1, v178e1c8a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c8d0x178e: v178e1c8d(0x0) = CONST 
    0x1c910x178e: MSTORE v178e1c8d(0x0), v178e1c8c
    0x1c920x178e: v178e1c92(0x4) = CONST 
    0x1c940x178e: v178e1c94(0x20) = CONST 
    0x1c960x178e: MSTORE v178e1c94(0x20), v178e1c92(0x4)
    0x1c970x178e: v178e1c97(0x40) = CONST 
    0x1c9a0x178e: v178e1c9a = SHA3 v178e1c8d(0x0), v178e1c97(0x40)
    0x1c9c0x178e: v178e1c9c = SLOAD v178e1c9a
    0x1c9e0x178e: v178e1c9e = ADD v178earg0, v178e1c9c
    0x1ca00x178e: SSTORE v178e1c9a, v178e1c9e
    0x1ca20x178e: v178e1ca2 = EXTCODESIZE v178earg1
    0x1ca60x178e: v178e1ca6 = GT v178e1ca2, v178e1c8d(0x0)
    0x1ca70x178e: v178e1ca7 = ISZERO v178e1ca6
    0x1ca80x178e: v178e1ca8(0x1d8f) = CONST 
    0x1cab0x178e: JUMPI v178e1ca8(0x1d8f), v178e1ca7

    Begin block 0x1d8f0x178e
    prev=[0x1c7a0x178e, 0x1d8b0x178e], succ=[0x1dedb0x178e]
    =================================
    0x1d910x178e: v178e1d91(0x1) = CONST 
    0x1d930x178e: v178e1d93(0xa0) = CONST 
    0x1d950x178e: v178e1d95(0x2) = CONST 
    0x1d970x178e: v178e1d97(0x10000000000000000000000000000000000000000) = EXP v178e1d95(0x2), v178e1d93(0xa0)
    0x1d980x178e: v178e1d98(0xffffffffffffffffffffffffffffffffffffffff) = SUB v178e1d97(0x10000000000000000000000000000000000000000), v178e1d91(0x1)
    0x1d990x178e: v178e1d99 = AND v178e1d98(0xffffffffffffffffffffffffffffffffffffffff), v178earg1
    0x1d9a0x178e: v178e1d9a(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885) = CONST 
    0x1dbc0x178e: v178e1dbc(0x40) = CONST 
    0x1dbe0x178e: v178e1dbe = MLOAD v178e1dbc(0x40)
    0x1dc10x178e: MSTORE v178e1dbe, v178earg0
    0x1dc20x178e: v178e1dc2(0x20) = CONST 
    0x1dc40x178e: v178e1dc4 = ADD v178e1dc2(0x20), v178e1dbe
    0x1dc50x178e: v178e1dc5(0x40) = CONST 
    0x1dc70x178e: v178e1dc7 = MLOAD v178e1dc5(0x40)
    0x1dca0x178e: v178e1dca = SUB v178e1dc4, v178e1dc7
    0x1dcc0x178e: LOG2 v178e1dc7, v178e1dca, v178e1d9a(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885), v178e1d99
    0x1dce0x178e: v178e1dce(0x1) = CONST 
    0x1dd70x178e: JUMP v178e17e0(0x1dedb)

    Begin block 0x1dedb0x178e
    prev=[0x1d8f0x178e], succ=[0x228290x178e]
    =================================
    0x227c30x178e: v178e227c3(0x22829) = CONST 
    0x227e30x178e: JUMP v178e227c3(0x22829)

    Begin block 0x228290x178e
    prev=[0x1dedb0x178e], succ=[]
    =================================
    0x2282f0x178e: RETURNPRIVATE v178earg2, v178e1dce(0x1)

    Begin block 0x1cac0x178e
    prev=[0x1c7a0x178e], succ=[0x1d150x178e]
    =================================
    0x1cb00x178e: v178e1cb0(0x1) = CONST 
    0x1cb20x178e: v178e1cb2(0xa0) = CONST 
    0x1cb40x178e: v178e1cb4(0x2) = CONST 
    0x1cb60x178e: v178e1cb6(0x10000000000000000000000000000000000000000) = EXP v178e1cb4(0x2), v178e1cb2(0xa0)
    0x1cb70x178e: v178e1cb7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v178e1cb6(0x10000000000000000000000000000000000000000), v178e1cb0(0x1)
    0x1cb80x178e: v178e1cb8 = AND v178e1cb7(0xffffffffffffffffffffffffffffffffffffffff), v178earg1
    0x1cb90x178e: v178e1cb9(0xc0ee0b8a) = CONST 
    0x1cbe0x178e: v178e1cbe = CALLER 
    0x1cc10x178e: v178e1cc1(0x40) = CONST 
    0x1cc30x178e: v178e1cc3 = MLOAD v178e1cc1(0x40)
    0x1cc50x178e: v178e1cc5(0xffffffff) = CONST 
    0x1cca0x178e: v178e1cca(0xc0ee0b8a) = AND v178e1cc5(0xffffffff), v178e1cb9(0xc0ee0b8a)
    0x1ccb0x178e: v178e1ccb(0xe0) = CONST 
    0x1ccd0x178e: v178e1ccd(0x2) = CONST 
    0x1ccf0x178e: v178e1ccf(0x100000000000000000000000000000000000000000000000000000000) = EXP v178e1ccd(0x2), v178e1ccb(0xe0)
    0x1cd00x178e: v178e1cd0(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000) = MUL v178e1ccf(0x100000000000000000000000000000000000000000000000000000000), v178e1cca(0xc0ee0b8a)
    0x1cd20x178e: MSTORE v178e1cc3, v178e1cd0(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000)
    0x1cd30x178e: v178e1cd3(0x4) = CONST 
    0x1cd50x178e: v178e1cd5 = ADD v178e1cd3(0x4), v178e1cc3
    0x1cd80x178e: v178e1cd8(0x1) = CONST 
    0x1cda0x178e: v178e1cda(0xa0) = CONST 
    0x1cdc0x178e: v178e1cdc(0x2) = CONST 
    0x1cde0x178e: v178e1cde(0x10000000000000000000000000000000000000000) = EXP v178e1cdc(0x2), v178e1cda(0xa0)
    0x1cdf0x178e: v178e1cdf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v178e1cde(0x10000000000000000000000000000000000000000), v178e1cd8(0x1)
    0x1ce00x178e: v178e1ce0 = AND v178e1cdf(0xffffffffffffffffffffffffffffffffffffffff), v178e1cbe
    0x1ce10x178e: v178e1ce1(0x1) = CONST 
    0x1ce30x178e: v178e1ce3(0xa0) = CONST 
    0x1ce50x178e: v178e1ce5(0x2) = CONST 
    0x1ce70x178e: v178e1ce7(0x10000000000000000000000000000000000000000) = EXP v178e1ce5(0x2), v178e1ce3(0xa0)
    0x1ce80x178e: v178e1ce8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v178e1ce7(0x10000000000000000000000000000000000000000), v178e1ce1(0x1)
    0x1ce90x178e: v178e1ce9 = AND v178e1ce8(0xffffffffffffffffffffffffffffffffffffffff), v178e1ce0
    0x1ceb0x178e: MSTORE v178e1cd5, v178e1ce9
    0x1cec0x178e: v178e1cec(0x20) = CONST 
    0x1cee0x178e: v178e1cee = ADD v178e1cec(0x20), v178e1cd5
    0x1cf10x178e: MSTORE v178e1cee, v178earg0
    0x1cf20x178e: v178e1cf2(0x20) = CONST 
    0x1cf40x178e: v178e1cf4 = ADD v178e1cf2(0x20), v178e1cee
    0x1cf60x178e: v178e1cf6(0x20) = CONST 
    0x1cf80x178e: v178e1cf8 = ADD v178e1cf6(0x20), v178e1cf4
    0x1cfb0x178e: v178e1cfb = SUB v178e1cf8, v178e1cd5
    0x1cfd0x178e: MSTORE v178e1cf4, v178e1cfb
    0x1d010x178e: v178e1d01 = MLOAD v178e1c79_0
    0x1d030x178e: MSTORE v178e1cf8, v178e1d01
    0x1d040x178e: v178e1d04(0x20) = CONST 
    0x1d060x178e: v178e1d06 = ADD v178e1d04(0x20), v178e1cf8
    0x1d0a0x178e: v178e1d0a = MLOAD v178e1c79_0
    0x1d0c0x178e: v178e1d0c(0x20) = CONST 
    0x1d0e0x178e: v178e1d0e = ADD v178e1d0c(0x20), v178e1c79_0
    0x1d130x178e: v178e1d13(0x0) = CONST 
    0xb43a0x178e: v178eb43a(0x1d15) = CONST 
    0xb45a0x178e: JUMP v178eb43a(0x1d15)

    Begin block 0x1d150x178e
    prev=[0x1d1e0x178e, 0x1cac0x178e], succ=[0x1d2d0x178e, 0x1d1e0x178e]
    =================================
    0x1d150x178e_0x0: v1d15178e_0 = PHI v178e1d13(0x0), v178e1d28
    0x1d180x178e: v178e1d18 = LT v1d15178e_0, v178e1d0a
    0x1d190x178e: v178e1d19 = ISZERO v178e1d18
    0x1d1a0x178e: v178e1d1a(0x1d2d) = CONST 
    0x1d1d0x178e: JUMPI v178e1d1a(0x1d2d), v178e1d19

    Begin block 0x1d2d0x178e
    prev=[0x1d150x178e], succ=[0x1d410x178e, 0x1d5a0x178e]
    =================================
    0x1d360x178e: v178e1d36 = ADD v178e1d0a, v178e1d06
    0x1d380x178e: v178e1d38(0x1f) = CONST 
    0x1d3a0x178e: v178e1d3a = AND v178e1d38(0x1f), v178e1d0a
    0x1d3c0x178e: v178e1d3c = ISZERO v178e1d3a
    0x1d3d0x178e: v178e1d3d(0x1d5a) = CONST 
    0x1d400x178e: JUMPI v178e1d3d(0x1d5a), v178e1d3c

    Begin block 0x1d410x178e
    prev=[0x1d2d0x178e], succ=[0x1d5a0x178e]
    =================================
    0x1d430x178e: v178e1d43 = SUB v178e1d36, v178e1d3a
    0x1d450x178e: v178e1d45 = MLOAD v178e1d43
    0x1d460x178e: v178e1d46(0x1) = CONST 
    0x1d490x178e: v178e1d49(0x20) = CONST 
    0x1d4b0x178e: v178e1d4b = SUB v178e1d49(0x20), v178e1d3a
    0x1d4c0x178e: v178e1d4c(0x100) = CONST 
    0x1d4f0x178e: v178e1d4f = EXP v178e1d4c(0x100), v178e1d4b
    0x1d500x178e: v178e1d50 = SUB v178e1d4f, v178e1d46(0x1)
    0x1d510x178e: v178e1d51 = NOT v178e1d50
    0x1d520x178e: v178e1d52 = AND v178e1d51, v178e1d45
    0x1d540x178e: MSTORE v178e1d43, v178e1d52
    0x1d550x178e: v178e1d55(0x20) = CONST 
    0x1d570x178e: v178e1d57 = ADD v178e1d55(0x20), v178e1d43
    0xbe3a0x178e: v178ebe3a(0x1d5a) = CONST 
    0xbe5a0x178e: JUMP v178ebe3a(0x1d5a)

    Begin block 0x1d5a0x178e
    prev=[0x1d2d0x178e, 0x1d410x178e], succ=[0x1d7a0x178e, 0x1d760x178e]
    =================================
    0x1d5a0x178e_0x1: v1d5a178e_1 = PHI v178e1d36, v178e1d57
    0x1d620x178e: v178e1d62(0x0) = CONST 
    0x1d640x178e: v178e1d64(0x40) = CONST 
    0x1d660x178e: v178e1d66 = MLOAD v178e1d64(0x40)
    0x1d690x178e: v178e1d69 = SUB v1d5a178e_1, v178e1d66
    0x1d6b0x178e: v178e1d6b(0x0) = CONST 
    0x1d6f0x178e: v178e1d6f = EXTCODESIZE v178e1cb8
    0x1d700x178e: v178e1d70 = ISZERO v178e1d6f
    0x1d710x178e: v178e1d71 = ISZERO v178e1d70
    0x1d720x178e: v178e1d72(0x1d7a) = CONST 
    0x1d750x178e: JUMPI v178e1d72(0x1d7a), v178e1d71

    Begin block 0x1d7a0x178e
    prev=[0x1d5a0x178e], succ=[0x1d870x178e, 0x1d8b0x178e]
    =================================
    0x1d7b0x178e: v178e1d7b(0x2c6) = CONST 
    0x1d7e0x178e: v178e1d7e = GAS 
    0x1d7f0x178e: v178e1d7f = SUB v178e1d7e, v178e1d7b(0x2c6)
    0x1d800x178e: v178e1d80 = CALL v178e1d7f, v178e1cb8, v178e1d6b(0x0), v178e1d66, v178e1d69, v178e1d66, v178e1d62(0x0)
    0x1d810x178e: v178e1d81 = ISZERO v178e1d80
    0x1d820x178e: v178e1d82 = ISZERO v178e1d81
    0x1d830x178e: v178e1d83(0x1d8b) = CONST 
    0x1d860x178e: JUMPI v178e1d83(0x1d8b), v178e1d82

    Begin block 0x1d870x178e
    prev=[0x1d7a0x178e], succ=[]
    =================================
    0x1d870x178e: v178e1d87(0x0) = CONST 
    0x1d8a0x178e: REVERT v178e1d87(0x0), v178e1d87(0x0)

    Begin block 0x1d8b0x178e
    prev=[0x1d7a0x178e], succ=[0x1d8f0x178e]
    =================================
    0xc83a0x178e: v178ec83a(0x1d8f) = CONST 
    0xc85a0x178e: JUMP v178ec83a(0x1d8f)

    Begin block 0x1d760x178e
    prev=[0x1d5a0x178e], succ=[]
    =================================
    0x1d760x178e: v178e1d76(0x0) = CONST 
    0x1d790x178e: REVERT v178e1d76(0x0), v178e1d76(0x0)

    Begin block 0x1d1e0x178e
    prev=[0x1d150x178e], succ=[0x1d150x178e]
    =================================
    0x1d1e0x178e_0x0: v1d1e178e_0 = PHI v178e1d13(0x0), v178e1d28
    0x1d200x178e: v178e1d20 = ADD v178e1d0e, v1d1e178e_0
    0x1d210x178e: v178e1d21 = MLOAD v178e1d20
    0x1d240x178e: v178e1d24 = ADD v1d1e178e_0, v178e1d06
    0x1d250x178e: MSTORE v178e1d24, v178e1d21
    0x1d260x178e: v178e1d26(0x20) = CONST 
    0x1d280x178e: v178e1d28 = ADD v178e1d26(0x20), v1d1e178e_0
    0x1d290x178e: v178e1d29(0x1d15) = CONST 
    0x1d2c0x178e: JUMP v178e1d29(0x1d15)

}

function fallback()() public {
    Begin block 0x19c
    prev=[], succ=[]
    =================================
    0x19d: v19d(0x0) = CONST 
    0x1a0: REVERT v19d(0x0), v19d(0x0)

}

function getCompanyAllocation(uint256)() public {
    Begin block 0x1a1
    prev=[], succ=[0x1a8, 0x1ac]
    =================================
    0x1a2: v1a2 = CALLVALUE 
    0x1a3: v1a3 = ISZERO v1a2
    0x1a4: v1a4(0x1ac) = CONST 
    0x1a7: JUMPI v1a4(0x1ac), v1a3

    Begin block 0x1a8
    prev=[0x1a1], succ=[]
    =================================
    0x1a8: v1a8(0x0) = CONST 
    0x1ab: REVERT v1a8(0x0), v1a8(0x0)

    Begin block 0x1ac
    prev=[0x1a1], succ=[0x1b70x1a1]
    =================================
    0x1ad: v1ad(0x1b7) = CONST 
    0x1b0: v1b0(0x4) = CONST 
    0x1b2: v1b2 = CALLDATALOAD v1b0(0x4)
    0x1b3: v1b3(0x709) = CONST 
    0x1b6: v1b6_0, v1b6_1, v1b6_2, v1b6_3, v1b6_4 = CALLPRIVATE v1b3(0x709), v1b2, v1ad(0x1b7)

    Begin block 0x1b70x1a1
    prev=[0x1ac], succ=[0x1e30x1a1, 0x1e20x1a1]
    =================================
    0x1b80x1a1: v1a11b8(0x40) = CONST 
    0x1ba0x1a1: v1a11ba = MLOAD v1a11b8(0x40)
    0x1bd0x1a1: MSTORE v1a11ba, v1b6_4
    0x1be0x1a1: v1a11be(0x1) = CONST 
    0x1c00x1a1: v1a11c0(0xa0) = CONST 
    0x1c20x1a1: v1a11c2(0x2) = CONST 
    0x1c40x1a1: v1a11c4(0x10000000000000000000000000000000000000000) = EXP v1a11c2(0x2), v1a11c0(0xa0)
    0x1c50x1a1: v1a11c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a11c4(0x10000000000000000000000000000000000000000), v1a11be(0x1)
    0x1c70x1a1: v1a11c7 = AND v1b6_3, v1a11c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c80x1a1: v1a11c8(0x20) = CONST 
    0x1cb0x1a1: v1a11cb = ADD v1a11ba, v1a11c8(0x20)
    0x1cc0x1a1: MSTORE v1a11cb, v1a11c7
    0x1cd0x1a1: v1a11cd(0x40) = CONST 
    0x1d00x1a1: v1a11d0 = ADD v1a11ba, v1a11cd(0x40)
    0x1d30x1a1: MSTORE v1a11d0, v1b6_2
    0x1d40x1a1: v1a11d4(0x60) = CONST 
    0x1d70x1a1: v1a11d7 = ADD v1a11ba, v1a11d4(0x60)
    0x1d90x1a1: v1a11d9(0x2) = CONST 
    0x1dc0x1a1: v1a11dc = GT v1b6_1, v1a11d9(0x2)
    0x1dd0x1a1: v1a11dd = ISZERO v1a11dc
    0x1de0x1a1: v1a11de(0x1e3) = CONST 
    0x1e10x1a1: JUMPI v1a11de(0x1e3), v1a11dd

    Begin block 0x1e30x1a1
    prev=[0x1b70x1a1], succ=[]
    =================================
    0x1e40x1a1: v1a11e4(0xff) = CONST 
    0x1e60x1a1: v1a11e6 = AND v1a11e4(0xff), v1b6_1
    0x1e80x1a1: MSTORE v1a11d7, v1a11e6
    0x1e90x1a1: v1a11e9(0x20) = CONST 
    0x1eb0x1a1: v1a11eb = ADD v1a11e9(0x20), v1a11d7
    0x1ed0x1a1: v1a11ed(0x1) = CONST 
    0x1ef0x1a1: v1a11ef(0xa0) = CONST 
    0x1f10x1a1: v1a11f1(0x2) = CONST 
    0x1f30x1a1: v1a11f3(0x10000000000000000000000000000000000000000) = EXP v1a11f1(0x2), v1a11ef(0xa0)
    0x1f40x1a1: v1a11f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a11f3(0x10000000000000000000000000000000000000000), v1a11ed(0x1)
    0x1f50x1a1: v1a11f5 = AND v1a11f4(0xffffffffffffffffffffffffffffffffffffffff), v1b6_0
    0x1f60x1a1: v1a11f6(0x1) = CONST 
    0x1f80x1a1: v1a11f8(0xa0) = CONST 
    0x1fa0x1a1: v1a11fa(0x2) = CONST 
    0x1fc0x1a1: v1a11fc(0x10000000000000000000000000000000000000000) = EXP v1a11fa(0x2), v1a11f8(0xa0)
    0x1fd0x1a1: v1a11fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a11fc(0x10000000000000000000000000000000000000000), v1a11f6(0x1)
    0x1fe0x1a1: v1a11fe = AND v1a11fd(0xffffffffffffffffffffffffffffffffffffffff), v1a11f5
    0x2000x1a1: MSTORE v1a11eb, v1a11fe
    0x2010x1a1: v1a1201(0x20) = CONST 
    0x2030x1a1: v1a1203 = ADD v1a1201(0x20), v1a11eb
    0x20b0x1a1: v1a120b(0x40) = CONST 
    0x20d0x1a1: v1a120d = MLOAD v1a120b(0x40)
    0x2100x1a1: v1a1210 = SUB v1a1203, v1a120d
    0x2120x1a1: RETURN v1a120d, v1a1210

    Begin block 0x1e20x1a1
    prev=[0x1b70x1a1], succ=[]
    =================================
    0x1e20x1a1: THROW 

}

function 0x1dd8(v1dd8arg0) private {
    Begin block 0x1dd8
    prev=[], succ=[]
    =================================
    0x1dd9: v1dd9(0x20) = CONST 
    0x1ddb: v1ddb(0x40) = CONST 
    0x1ddd: v1ddd = MLOAD v1ddb(0x40)
    0x1de0: v1de0 = ADD v1ddd, v1dd9(0x20)
    0x1de1: v1de1(0x40) = CONST 
    0x1de3: MSTORE v1de1(0x40), v1de0
    0x1de4: v1de4(0x0) = CONST 
    0x1de7: MSTORE v1ddd, v1de4(0x0)
    0x1de9: RETURNPRIVATE v1dd8arg0, v1ddd

}

function pauseProposer()() public {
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
    prev=[0x213], succ=[0x837]
    =================================
    0x21f: v21f(0x226) = CONST 
    0x222: v222(0x837) = CONST 
    0x225: JUMP v222(0x837)

    Begin block 0x837
    prev=[0x21e], succ=[0x226]
    =================================
    0x838: v838(0x8) = CONST 
    0x83a: v83a = SLOAD v838(0x8)
    0x83b: v83b(0x100) = CONST 
    0x83f: v83f = DIV v83a, v83b(0x100)
    0x840: v840(0x1) = CONST 
    0x842: v842(0xa0) = CONST 
    0x844: v844(0x2) = CONST 
    0x846: v846(0x10000000000000000000000000000000000000000) = EXP v844(0x2), v842(0xa0)
    0x847: v847(0xffffffffffffffffffffffffffffffffffffffff) = SUB v846(0x10000000000000000000000000000000000000000), v840(0x1)
    0x848: v848 = AND v847(0xffffffffffffffffffffffffffffffffffffffff), v83f
    0x84a: JUMP v21f(0x226)

    Begin block 0x226
    prev=[0x837], succ=[]
    =================================
    0x227: v227(0x40) = CONST 
    0x229: v229 = MLOAD v227(0x40)
    0x22a: v22a(0x1) = CONST 
    0x22c: v22c(0xa0) = CONST 
    0x22e: v22e(0x2) = CONST 
    0x230: v230(0x10000000000000000000000000000000000000000) = EXP v22e(0x2), v22c(0xa0)
    0x231: v231(0xffffffffffffffffffffffffffffffffffffffff) = SUB v230(0x10000000000000000000000000000000000000000), v22a(0x1)
    0x234: v234 = AND v848, v231(0xffffffffffffffffffffffffffffffffffffffff)
    0x236: MSTORE v229, v234
    0x237: v237(0x20) = CONST 
    0x239: v239 = ADD v237(0x20), v229
    0x23a: v23a(0x40) = CONST 
    0x23c: v23c = MLOAD v23a(0x40)
    0x23f: v23f = SUB v239, v23c
    0x241: RETURN v23c, v23f

}

function name()() public {
    Begin block 0x242
    prev=[], succ=[0x249, 0x24d]
    =================================
    0x243: v243 = CALLVALUE 
    0x244: v244 = ISZERO v243
    0x245: v245(0x24d) = CONST 
    0x248: JUMPI v245(0x24d), v244

    Begin block 0x249
    prev=[0x242], succ=[]
    =================================
    0x249: v249(0x0) = CONST 
    0x24c: REVERT v249(0x0), v249(0x0)

    Begin block 0x24d
    prev=[0x242], succ=[0x84b]
    =================================
    0x24e: v24e(0x255) = CONST 
    0x251: v251(0x84b) = CONST 
    0x254: JUMP v251(0x84b)

    Begin block 0x84b
    prev=[0x24d], succ=[0x255]
    =================================
    0x84c: v84c(0x40) = CONST 
    0x84f: v84f = MLOAD v84c(0x40)
    0x852: v852 = ADD v84f, v84c(0x40)
    0x853: v853(0x40) = CONST 
    0x855: MSTORE v853(0x40), v852
    0x856: v856(0xd) = CONST 
    0x859: MSTORE v84f, v856(0xd)
    0x85a: v85a(0x4578706572747920546f6b656e00000000000000000000000000000000000000) = CONST 
    0x87b: v87b(0x20) = CONST 
    0x87e: v87e = ADD v84f, v87b(0x20)
    0x87f: MSTORE v87e, v85a(0x4578706572747920546f6b656e00000000000000000000000000000000000000)
    0x881: JUMP v24e(0x255)

    Begin block 0x255
    prev=[0x84b], succ=[0x279]
    =================================
    0x256: v256(0x40) = CONST 
    0x258: v258 = MLOAD v256(0x40)
    0x259: v259(0x20) = CONST 
    0x25d: MSTORE v258, v259(0x20)
    0x261: v261 = ADD v258, v259(0x20)
    0x265: v265 = MLOAD v84f
    0x267: MSTORE v261, v265
    0x268: v268(0x20) = CONST 
    0x26a: v26a = ADD v268(0x20), v261
    0x26e: v26e = MLOAD v84f
    0x270: v270(0x20) = CONST 
    0x272: v272 = ADD v270(0x20), v84f
    0x277: v277(0x0) = CONST 
    0x3c3a: v3c3a(0x279) = CONST 
    0x3c5a: JUMP v3c3a(0x279)

    Begin block 0x279
    prev=[0x255, 0x282], succ=[0x282, 0x291]
    =================================
    0x279_0x0: v279_0 = PHI v277(0x0), v28c
    0x27c: v27c = LT v279_0, v26e
    0x27d: v27d = ISZERO v27c
    0x27e: v27e(0x291) = CONST 
    0x281: JUMPI v27e(0x291), v27d

    Begin block 0x282
    prev=[0x279], succ=[0x279]
    =================================
    0x282_0x0: v282_0 = PHI v277(0x0), v28c
    0x284: v284 = ADD v272, v282_0
    0x285: v285 = MLOAD v284
    0x288: v288 = ADD v282_0, v26a
    0x289: MSTORE v288, v285
    0x28a: v28a(0x20) = CONST 
    0x28c: v28c = ADD v28a(0x20), v282_0
    0x28d: v28d(0x279) = CONST 
    0x290: JUMP v28d(0x279)

    Begin block 0x291
    prev=[0x279], succ=[0x2a5, 0x2be]
    =================================
    0x29a: v29a = ADD v26e, v26a
    0x29c: v29c(0x1f) = CONST 
    0x29e: v29e = AND v29c(0x1f), v26e
    0x2a0: v2a0 = ISZERO v29e
    0x2a1: v2a1(0x2be) = CONST 
    0x2a4: JUMPI v2a1(0x2be), v2a0

    Begin block 0x2a5
    prev=[0x291], succ=[0x2be]
    =================================
    0x2a7: v2a7 = SUB v29a, v29e
    0x2a9: v2a9 = MLOAD v2a7
    0x2aa: v2aa(0x1) = CONST 
    0x2ad: v2ad(0x20) = CONST 
    0x2af: v2af = SUB v2ad(0x20), v29e
    0x2b0: v2b0(0x100) = CONST 
    0x2b3: v2b3 = EXP v2b0(0x100), v2af
    0x2b4: v2b4 = SUB v2b3, v2aa(0x1)
    0x2b5: v2b5 = NOT v2b4
    0x2b6: v2b6 = AND v2b5, v2a9
    0x2b8: MSTORE v2a7, v2b6
    0x2b9: v2b9(0x20) = CONST 
    0x2bb: v2bb = ADD v2b9(0x20), v2a7
    0x463a: v463a(0x2be) = CONST 
    0x465a: JUMP v463a(0x2be)

    Begin block 0x2be
    prev=[0x291, 0x2a5], succ=[]
    =================================
    0x2be_0x1: v2be_1 = PHI v29a, v2bb
    0x2c4: v2c4(0x40) = CONST 
    0x2c6: v2c6 = MLOAD v2c4(0x40)
    0x2c9: v2c9 = SUB v2be_1, v2c6
    0x2cb: RETURN v2c6, v2c9

}

function approve(address,uint256)() public {
    Begin block 0x2cc
    prev=[], succ=[0x2d3, 0x2d7]
    =================================
    0x2cd: v2cd = CALLVALUE 
    0x2ce: v2ce = ISZERO v2cd
    0x2cf: v2cf(0x2d7) = CONST 
    0x2d2: JUMPI v2cf(0x2d7), v2ce

    Begin block 0x2d3
    prev=[0x2cc], succ=[]
    =================================
    0x2d3: v2d3(0x0) = CONST 
    0x2d6: REVERT v2d3(0x0), v2d3(0x0)

    Begin block 0x2d7
    prev=[0x2cc], succ=[0x882]
    =================================
    0x2d8: v2d8(0x190d4) = CONST 
    0x2db: v2db(0x1) = CONST 
    0x2dd: v2dd(0xa0) = CONST 
    0x2df: v2df(0x2) = CONST 
    0x2e1: v2e1(0x10000000000000000000000000000000000000000) = EXP v2df(0x2), v2dd(0xa0)
    0x2e2: v2e2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2e1(0x10000000000000000000000000000000000000000), v2db(0x1)
    0x2e3: v2e3(0x4) = CONST 
    0x2e5: v2e5 = CALLDATALOAD v2e3(0x4)
    0x2e6: v2e6 = AND v2e5, v2e2(0xffffffffffffffffffffffffffffffffffffffff)
    0x2e7: v2e7(0x24) = CONST 
    0x2e9: v2e9 = CALLDATALOAD v2e7(0x24)
    0x2ea: v2ea(0x882) = CONST 
    0x2ed: JUMP v2ea(0x882)

    Begin block 0x882
    prev=[0x2d7], succ=[0x190d4]
    =================================
    0x883: v883(0x1) = CONST 
    0x885: v885(0xa0) = CONST 
    0x887: v887(0x2) = CONST 
    0x889: v889(0x10000000000000000000000000000000000000000) = EXP v887(0x2), v885(0xa0)
    0x88a: v88a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v889(0x10000000000000000000000000000000000000000), v883(0x1)
    0x88b: v88b = CALLER 
    0x88d: v88d = AND v88a(0xffffffffffffffffffffffffffffffffffffffff), v88b
    0x88e: v88e(0x0) = CONST 
    0x892: MSTORE v88e(0x0), v88d
    0x893: v893(0x5) = CONST 
    0x895: v895(0x20) = CONST 
    0x899: MSTORE v895(0x20), v893(0x5)
    0x89a: v89a(0x40) = CONST 
    0x89e: v89e = SHA3 v88e(0x0), v89a(0x40)
    0x8a1: v8a1 = AND v2e6, v88a(0xffffffffffffffffffffffffffffffffffffffff)
    0x8a4: MSTORE v88e(0x0), v8a1
    0x8a8: MSTORE v895(0x20), v89e
    0x8ab: v8ab = SHA3 v88e(0x0), v89a(0x40)
    0x8ae: SSTORE v8ab, v2e9
    0x8b3: v8b3(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x8d7: v8d7 = MLOAD v89a(0x40)
    0x8da: MSTORE v8d7, v2e9
    0x8db: v8db(0x20) = CONST 
    0x8dd: v8dd = ADD v8db(0x20), v8d7
    0x8de: v8de(0x40) = CONST 
    0x8e0: v8e0 = MLOAD v8de(0x40)
    0x8e3: v8e3 = SUB v8dd, v8e0
    0x8e5: LOG3 v8e0, v8e3, v8b3(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v88d, v8a1
    0x8e7: v8e7(0x1) = CONST 
    0x8ed: JUMP v2d8(0x190d4)

    Begin block 0x190d4
    prev=[0x882], succ=[]
    =================================
    0x190d5: v190d5(0x40) = CONST 
    0x190d7: v190d7 = MLOAD v190d5(0x40)
    0x190d9: v190d9 = ISZERO v8e7(0x1)
    0x190da: v190da = ISZERO v190d9
    0x190dc: MSTORE v190d7, v190da
    0x190dd: v190dd(0x20) = CONST 
    0x190df: v190df = ADD v190dd(0x20), v190d7
    0x190e0: v190e0(0x40) = CONST 
    0x190e2: v190e2 = MLOAD v190e0(0x40)
    0x190e5: v190e5 = SUB v190df, v190e2
    0x190e7: RETURN v190e2, v190e5

}

function getRemainingCompanyTokensAllocation()() public {
    Begin block 0x302
    prev=[], succ=[0x309, 0x30d]
    =================================
    0x303: v303 = CALLVALUE 
    0x304: v304 = ISZERO v303
    0x305: v305(0x30d) = CONST 
    0x308: JUMPI v305(0x30d), v304

    Begin block 0x309
    prev=[0x302], succ=[]
    =================================
    0x309: v309(0x0) = CONST 
    0x30c: REVERT v309(0x0), v309(0x0)

    Begin block 0x30d
    prev=[0x302], succ=[0x19107]
    =================================
    0x30e: v30e(0x19107) = CONST 
    0x311: v311(0x8ee) = CONST 
    0x314: v314_0 = CALLPRIVATE v311(0x8ee), v30e(0x19107)

    Begin block 0x19107
    prev=[0x30d], succ=[]
    =================================
    0x19108: v19108(0x40) = CONST 
    0x1910a: v1910a = MLOAD v19108(0x40)
    0x1910d: MSTORE v1910a, v314_0
    0x1910e: v1910e(0x20) = CONST 
    0x19110: v19110 = ADD v1910e(0x20), v1910a
    0x19111: v19111(0x40) = CONST 
    0x19113: v19113 = MLOAD v19111(0x40)
    0x19116: v19116 = SUB v19110, v19113
    0x19118: RETURN v19113, v19116

}

function IS_SIGNATORY(address)() public {
    Begin block 0x327
    prev=[], succ=[0x32e, 0x332]
    =================================
    0x328: v328 = CALLVALUE 
    0x329: v329 = ISZERO v328
    0x32a: v32a(0x332) = CONST 
    0x32d: JUMPI v32a(0x332), v329

    Begin block 0x32e
    prev=[0x327], succ=[]
    =================================
    0x32e: v32e(0x0) = CONST 
    0x331: REVERT v32e(0x0), v32e(0x0)

    Begin block 0x332
    prev=[0x327], succ=[0x957]
    =================================
    0x333: v333(0x19138) = CONST 
    0x336: v336(0x1) = CONST 
    0x338: v338(0xa0) = CONST 
    0x33a: v33a(0x2) = CONST 
    0x33c: v33c(0x10000000000000000000000000000000000000000) = EXP v33a(0x2), v338(0xa0)
    0x33d: v33d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v33c(0x10000000000000000000000000000000000000000), v336(0x1)
    0x33e: v33e(0x4) = CONST 
    0x340: v340 = CALLDATALOAD v33e(0x4)
    0x341: v341 = AND v340, v33d(0xffffffffffffffffffffffffffffffffffffffff)
    0x342: v342(0x957) = CONST 
    0x345: JUMP v342(0x957)

    Begin block 0x957
    prev=[0x332], succ=[0x19138]
    =================================
    0x958: v958(0x7) = CONST 
    0x95a: v95a(0x20) = CONST 
    0x95c: MSTORE v95a(0x20), v958(0x7)
    0x95d: v95d(0x0) = CONST 
    0x961: MSTORE v95d(0x0), v341
    0x962: v962(0x40) = CONST 
    0x965: v965 = SHA3 v95d(0x0), v962(0x40)
    0x966: v966 = SLOAD v965
    0x967: v967(0xff) = CONST 
    0x969: v969 = AND v967(0xff), v966
    0x96b: JUMP v333(0x19138)

    Begin block 0x19138
    prev=[0x957], succ=[]
    =================================
    0x19139: v19139(0x40) = CONST 
    0x1913b: v1913b = MLOAD v19139(0x40)
    0x1913d: v1913d = ISZERO v969
    0x1913e: v1913e = ISZERO v1913d
    0x19140: MSTORE v1913b, v1913e
    0x19141: v19141(0x20) = CONST 
    0x19143: v19143 = ADD v19141(0x20), v1913b
    0x19144: v19144(0x40) = CONST 
    0x19146: v19146 = MLOAD v19144(0x40)
    0x19149: v19149 = SUB v19143, v19146
    0x1914b: RETURN v19146, v19149

}

function totalSupply()() public {
    Begin block 0x346
    prev=[], succ=[0x34d, 0x351]
    =================================
    0x347: v347 = CALLVALUE 
    0x348: v348 = ISZERO v347
    0x349: v349(0x351) = CONST 
    0x34c: JUMPI v349(0x351), v348

    Begin block 0x34d
    prev=[0x346], succ=[]
    =================================
    0x34d: v34d(0x0) = CONST 
    0x350: REVERT v34d(0x0), v34d(0x0)

    Begin block 0x351
    prev=[0x346], succ=[0x96c]
    =================================
    0x352: v352(0x1916b) = CONST 
    0x355: v355(0x96c) = CONST 
    0x358: JUMP v355(0x96c)

    Begin block 0x96c
    prev=[0x351], succ=[0x1916b]
    =================================
    0x96d: v96d(0x41ae9209d689ea12740c00) = CONST 
    0x97a: JUMP v352(0x1916b)

    Begin block 0x1916b
    prev=[0x96c], succ=[]
    =================================
    0x1916c: v1916c(0x40) = CONST 
    0x1916e: v1916e = MLOAD v1916c(0x40)
    0x19171: MSTORE v1916e, v96d(0x41ae9209d689ea12740c00)
    0x19172: v19172(0x20) = CONST 
    0x19174: v19174 = ADD v19172(0x20), v1916e
    0x19175: v19175(0x40) = CONST 
    0x19177: v19177 = MLOAD v19175(0x40)
    0x1917a: v1917a = SUB v19174, v19177
    0x1917c: RETURN v19177, v1917a

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x359
    prev=[], succ=[0x360, 0x364]
    =================================
    0x35a: v35a = CALLVALUE 
    0x35b: v35b = ISZERO v35a
    0x35c: v35c(0x364) = CONST 
    0x35f: JUMPI v35c(0x364), v35b

    Begin block 0x360
    prev=[0x359], succ=[]
    =================================
    0x360: v360(0x0) = CONST 
    0x363: REVERT v360(0x0), v360(0x0)

    Begin block 0x364
    prev=[0x359], succ=[0x97b]
    =================================
    0x365: v365(0x1919c) = CONST 
    0x368: v368(0x1) = CONST 
    0x36a: v36a(0xa0) = CONST 
    0x36c: v36c(0x2) = CONST 
    0x36e: v36e(0x10000000000000000000000000000000000000000) = EXP v36c(0x2), v36a(0xa0)
    0x36f: v36f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v36e(0x10000000000000000000000000000000000000000), v368(0x1)
    0x370: v370(0x4) = CONST 
    0x372: v372 = CALLDATALOAD v370(0x4)
    0x374: v374 = AND v36f(0xffffffffffffffffffffffffffffffffffffffff), v372
    0x376: v376(0x24) = CONST 
    0x378: v378 = CALLDATALOAD v376(0x24)
    0x379: v379 = AND v378, v36f(0xffffffffffffffffffffffffffffffffffffffff)
    0x37a: v37a(0x44) = CONST 
    0x37c: v37c = CALLDATALOAD v37a(0x44)
    0x37d: v37d(0x97b) = CONST 
    0x380: JUMP v37d(0x97b)

    Begin block 0x97b
    prev=[0x364], succ=[0x985]
    =================================
    0x97c: v97c(0x0) = CONST 
    0x97e: v97e(0x985) = CONST 
    0x981: v981(0x1dd8) = CONST 
    0x984: v984_0 = CALLPRIVATE v981(0x1dd8), v97e(0x985)

    Begin block 0x985
    prev=[0x97b], succ=[0x996, 0x99a]
    =================================
    0x986: v986(0x1) = CONST 
    0x988: v988(0xa0) = CONST 
    0x98a: v98a(0x2) = CONST 
    0x98c: v98c(0x10000000000000000000000000000000000000000) = EXP v98a(0x2), v988(0xa0)
    0x98d: v98d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v98c(0x10000000000000000000000000000000000000000), v986(0x1)
    0x98f: v98f = AND v379, v98d(0xffffffffffffffffffffffffffffffffffffffff)
    0x990: v990 = ISZERO v98f
    0x991: v991 = ISZERO v990
    0x992: v992(0x99a) = CONST 
    0x995: JUMPI v992(0x99a), v991

    Begin block 0x996
    prev=[0x985], succ=[]
    =================================
    0x996: v996(0x0) = CONST 
    0x999: REVERT v996(0x0), v996(0x0)

    Begin block 0x99a
    prev=[0x985], succ=[0x9bb, 0x9bf]
    =================================
    0x99b: v99b(0x1) = CONST 
    0x99d: v99d(0xa0) = CONST 
    0x99f: v99f(0x2) = CONST 
    0x9a1: v9a1(0x10000000000000000000000000000000000000000) = EXP v99f(0x2), v99d(0xa0)
    0x9a2: v9a2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9a1(0x10000000000000000000000000000000000000000), v99b(0x1)
    0x9a4: v9a4 = AND v374, v9a2(0xffffffffffffffffffffffffffffffffffffffff)
    0x9a5: v9a5(0x0) = CONST 
    0x9a9: MSTORE v9a5(0x0), v9a4
    0x9aa: v9aa(0x4) = CONST 
    0x9ac: v9ac(0x20) = CONST 
    0x9ae: MSTORE v9ac(0x20), v9aa(0x4)
    0x9af: v9af(0x40) = CONST 
    0x9b2: v9b2 = SHA3 v9a5(0x0), v9af(0x40)
    0x9b3: v9b3 = SLOAD v9b2
    0x9b5: v9b5 = GT v37c, v9b3
    0x9b6: v9b6 = ISZERO v9b5
    0x9b7: v9b7(0x9bf) = CONST 
    0x9ba: JUMPI v9b7(0x9bf), v9b6

    Begin block 0x9bb
    prev=[0x99a], succ=[]
    =================================
    0x9bb: v9bb(0x0) = CONST 
    0x9be: REVERT v9bb(0x0), v9bb(0x0)

    Begin block 0x9bf
    prev=[0x99a], succ=[0x9ee, 0x9f2]
    =================================
    0x9c0: v9c0(0x1) = CONST 
    0x9c2: v9c2(0xa0) = CONST 
    0x9c4: v9c4(0x2) = CONST 
    0x9c6: v9c6(0x10000000000000000000000000000000000000000) = EXP v9c4(0x2), v9c2(0xa0)
    0x9c7: v9c7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9c6(0x10000000000000000000000000000000000000000), v9c0(0x1)
    0x9ca: v9ca = AND v374, v9c7(0xffffffffffffffffffffffffffffffffffffffff)
    0x9cb: v9cb(0x0) = CONST 
    0x9cf: MSTORE v9cb(0x0), v9ca
    0x9d0: v9d0(0x5) = CONST 
    0x9d2: v9d2(0x20) = CONST 
    0x9d6: MSTORE v9d2(0x20), v9d0(0x5)
    0x9d7: v9d7(0x40) = CONST 
    0x9db: v9db = SHA3 v9cb(0x0), v9d7(0x40)
    0x9dc: v9dc = CALLER 
    0x9df: v9df = AND v9c7(0xffffffffffffffffffffffffffffffffffffffff), v9dc
    0x9e1: MSTORE v9cb(0x0), v9df
    0x9e4: MSTORE v9d2(0x20), v9db
    0x9e5: v9e5 = SHA3 v9cb(0x0), v9d7(0x40)
    0x9e6: v9e6 = SLOAD v9e5
    0x9e8: v9e8 = GT v37c, v9e6
    0x9e9: v9e9 = ISZERO v9e8
    0x9ea: v9ea(0x9f2) = CONST 
    0x9ed: JUMPI v9ea(0x9f2), v9e9

    Begin block 0x9ee
    prev=[0x9bf], succ=[]
    =================================
    0x9ee: v9ee(0x0) = CONST 
    0x9f1: REVERT v9ee(0x0), v9ee(0x0)

    Begin block 0x9f2
    prev=[0x9bf], succ=[0xa45]
    =================================
    0x9f3: v9f3(0x1) = CONST 
    0x9f5: v9f5(0xa0) = CONST 
    0x9f7: v9f7(0x2) = CONST 
    0x9f9: v9f9(0x10000000000000000000000000000000000000000) = EXP v9f7(0x2), v9f5(0xa0)
    0x9fa: v9fa(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9f9(0x10000000000000000000000000000000000000000), v9f3(0x1)
    0x9fd: v9fd = AND v374, v9fa(0xffffffffffffffffffffffffffffffffffffffff)
    0x9fe: v9fe(0x0) = CONST 
    0xa02: MSTORE v9fe(0x0), v9fd
    0xa03: va03(0x4) = CONST 
    0xa05: va05(0x20) = CONST 
    0xa09: MSTORE va05(0x20), va03(0x4)
    0xa0a: va0a(0x40) = CONST 
    0xa0e: va0e = SHA3 v9fe(0x0), va0a(0x40)
    0xa10: va10 = SLOAD va0e
    0xa13: va13 = SUB va10, v37c
    0xa15: SSTORE va0e, va13
    0xa16: va16(0x5) = CONST 
    0xa19: MSTORE va05(0x20), va16(0x5)
    0xa1c: va1c = SHA3 v9fe(0x0), va0a(0x40)
    0xa1d: va1d = CALLER 
    0xa1f: va1f = AND v9fa(0xffffffffffffffffffffffffffffffffffffffff), va1d
    0xa21: MSTORE v9fe(0x0), va1f
    0xa23: MSTORE va05(0x20), va1c
    0xa26: va26 = SHA3 v9fe(0x0), va0a(0x40)
    0xa28: va28 = SLOAD va26
    0xa2b: va2b = SUB va28, v37c
    0xa2d: SSTORE va26, va2b
    0xa30: va30 = AND v379, v9fa(0xffffffffffffffffffffffffffffffffffffffff)
    0xa32: MSTORE v9fe(0x0), va30
    0xa33: MSTORE va05(0x20), va03(0x4)
    0xa34: va34 = SHA3 v9fe(0x0), va0a(0x40)
    0xa35: va35 = SLOAD va34
    0xa36: va36(0xa45) = CONST 
    0xa3b: va3b(0xffffffff) = CONST 
    0xa40: va40(0x1778) = CONST 
    0xa43: va43(0x1778) = AND va40(0x1778), va3b(0xffffffff)
    0xa44: va44_0 = CALLPRIVATE va43(0x1778), v37c, va35, va36(0xa45)

    Begin block 0xa45
    prev=[0x9f2], succ=[0xa73]
    =================================
    0xa46: va46(0x1) = CONST 
    0xa48: va48(0xa0) = CONST 
    0xa4a: va4a(0x2) = CONST 
    0xa4c: va4c(0x10000000000000000000000000000000000000000) = EXP va4a(0x2), va48(0xa0)
    0xa4d: va4d(0xffffffffffffffffffffffffffffffffffffffff) = SUB va4c(0x10000000000000000000000000000000000000000), va46(0x1)
    0xa4f: va4f = AND v379, va4d(0xffffffffffffffffffffffffffffffffffffffff)
    0xa50: va50(0x0) = CONST 
    0xa54: MSTORE va50(0x0), va4f
    0xa55: va55(0x4) = CONST 
    0xa57: va57(0x20) = CONST 
    0xa59: MSTORE va57(0x20), va55(0x4)
    0xa5a: va5a(0x40) = CONST 
    0xa5f: va5f = SHA3 va50(0x0), va5a(0x40)
    0xa63: SSTORE va5f, va44_0
    0xa66: va66 = MLOAD va5a(0x40)
    0xa6a: va6a = MLOAD v984_0
    0xa6c: va6c(0x20) = CONST 
    0xa6e: va6e = ADD va6c(0x20), v984_0
    0x503a: v503a(0xa73) = CONST 
    0x505a: JUMP v503a(0xa73)

    Begin block 0xa73
    prev=[0xa45, 0xa7c], succ=[0xa7c, 0xa92]
    =================================
    0xa73_0x2: va73_2 = PHI va6a, va85
    0xa74: va74(0x20) = CONST 
    0xa77: va77 = LT va73_2, va74(0x20)
    0xa78: va78(0xa92) = CONST 
    0xa7b: JUMPI va78(0xa92), va77

    Begin block 0xa7c
    prev=[0xa73], succ=[0xa73]
    =================================
    0xa7c_0x0: va7c_0 = PHI va6e, va8d
    0xa7c_0x1: va7c_1 = PHI va66, va8b
    0xa7c_0x2: va7c_2 = PHI va6a, va85
    0xa7d: va7d = MLOAD va7c_0
    0xa7f: MSTORE va7c_1, va7d
    0xa80: va80(0x1f) = CONST 
    0xa82: va82(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT va80(0x1f)
    0xa85: va85 = ADD va7c_2, va82(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0)
    0xa87: va87(0x20) = CONST 
    0xa8b: va8b = ADD va87(0x20), va7c_1
    0xa8d: va8d = ADD va87(0x20), va7c_0
    0xa8e: va8e(0xa73) = CONST 
    0xa91: JUMP va8e(0xa73)

    Begin block 0xa92
    prev=[0xa73], succ=[0x1919c]
    =================================
    0xa92_0x0: va92_0 = PHI va6e, va8d
    0xa92_0x1: va92_1 = PHI va66, va8b
    0xa92_0x2: va92_2 = PHI va6a, va85
    0xa93: va93(0x1) = CONST 
    0xa96: va96(0x20) = CONST 
    0xa98: va98 = SUB va96(0x20), va92_2
    0xa99: va99(0x100) = CONST 
    0xa9c: va9c = EXP va99(0x100), va98
    0xa9d: va9d = SUB va9c, va93(0x1)
    0xa9f: va9f = NOT va9d
    0xaa1: vaa1 = MLOAD va92_0
    0xaa2: vaa2 = AND vaa1, va9f
    0xaa5: vaa5 = MLOAD va92_1
    0xaa6: vaa6 = AND vaa5, va9d
    0xaa7: vaa7 = OR vaa6, vaa2
    0xaaa: MSTORE va92_1, vaa7
    0xab1: vab1 = ADD va6a, va66
    0xab4: vab4(0x40) = CONST 
    0xab9: vab9 = MLOAD vab4(0x40)
    0xabc: vabc = SUB vab1, vab9
    0xabe: vabe = SHA3 vab9, vabc
    0xac0: vac0(0x1) = CONST 
    0xac2: vac2(0xa0) = CONST 
    0xac4: vac4(0x2) = CONST 
    0xac6: vac6(0x10000000000000000000000000000000000000000) = EXP vac4(0x2), vac2(0xa0)
    0xac7: vac7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vac6(0x10000000000000000000000000000000000000000), vac0(0x1)
    0xac8: vac8 = AND vac7(0xffffffffffffffffffffffffffffffffffffffff), v379
    0xaca: vaca(0x1) = CONST 
    0xacc: vacc(0xa0) = CONST 
    0xace: vace(0x2) = CONST 
    0xad0: vad0(0x10000000000000000000000000000000000000000) = EXP vace(0x2), vacc(0xa0)
    0xad1: vad1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vad0(0x10000000000000000000000000000000000000000), vaca(0x1)
    0xad2: vad2 = AND vad1(0xffffffffffffffffffffffffffffffffffffffff), v374
    0xad3: vad3(0x9bfafdc2ae8835972d7b64ef3f8f307165ac22ceffde4a742c52da5487f45fd1) = CONST 
    0xaf5: vaf5(0x40) = CONST 
    0xaf7: vaf7 = MLOAD vaf5(0x40)
    0xafa: MSTORE vaf7, v37c
    0xafb: vafb(0x20) = CONST 
    0xafd: vafd = ADD vafb(0x20), vaf7
    0xafe: vafe(0x40) = CONST 
    0xb00: vb00 = MLOAD vafe(0x40)
    0xb03: vb03 = SUB vafd, vb00
    0xb05: LOG4 vb00, vb03, vad3(0x9bfafdc2ae8835972d7b64ef3f8f307165ac22ceffde4a742c52da5487f45fd1), vad2, vac8, vabe
    0xb07: vb07(0x1) = CONST 
    0xb09: vb09(0xa0) = CONST 
    0xb0b: vb0b(0x2) = CONST 
    0xb0d: vb0d(0x10000000000000000000000000000000000000000) = EXP vb0b(0x2), vb09(0xa0)
    0xb0e: vb0e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb0d(0x10000000000000000000000000000000000000000), vb07(0x1)
    0xb0f: vb0f = AND vb0e(0xffffffffffffffffffffffffffffffffffffffff), v379
    0xb11: vb11(0x1) = CONST 
    0xb13: vb13(0xa0) = CONST 
    0xb15: vb15(0x2) = CONST 
    0xb17: vb17(0x10000000000000000000000000000000000000000) = EXP vb15(0x2), vb13(0xa0)
    0xb18: vb18(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb17(0x10000000000000000000000000000000000000000), vb11(0x1)
    0xb19: vb19 = AND vb18(0xffffffffffffffffffffffffffffffffffffffff), v374
    0xb1a: vb1a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xb3c: vb3c(0x40) = CONST 
    0xb3e: vb3e = MLOAD vb3c(0x40)
    0xb41: MSTORE vb3e, v37c
    0xb42: vb42(0x20) = CONST 
    0xb44: vb44 = ADD vb42(0x20), vb3e
    0xb45: vb45(0x40) = CONST 
    0xb47: vb47 = MLOAD vb45(0x40)
    0xb4a: vb4a = SUB vb44, vb47
    0xb4c: LOG3 vb47, vb4a, vb1a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vb19, vb0f
    0xb4e: vb4e(0x1) = CONST 
    0xb56: JUMP v365(0x1919c)

    Begin block 0x1919c
    prev=[0xa92], succ=[]
    =================================
    0x1919d: v1919d(0x40) = CONST 
    0x1919f: v1919f = MLOAD v1919d(0x40)
    0x191a1: v191a1 = ISZERO vb4e(0x1)
    0x191a2: v191a2 = ISZERO v191a1
    0x191a4: MSTORE v1919f, v191a2
    0x191a5: v191a5(0x20) = CONST 
    0x191a7: v191a7 = ADD v191a5(0x20), v1919f
    0x191a8: v191a8(0x40) = CONST 
    0x191aa: v191aa = MLOAD v191a8(0x40)
    0x191ad: v191ad = SUB v191a7, v191aa
    0x191af: RETURN v191aa, v191ad

}

function approveBountyTransfer(address)() public {
    Begin block 0x381
    prev=[], succ=[0x388, 0x38c]
    =================================
    0x382: v382 = CALLVALUE 
    0x383: v383 = ISZERO v382
    0x384: v384(0x38c) = CONST 
    0x387: JUMPI v384(0x38c), v383

    Begin block 0x388
    prev=[0x381], succ=[]
    =================================
    0x388: v388(0x0) = CONST 
    0x38b: REVERT v388(0x0), v388(0x0)

    Begin block 0x38c
    prev=[0x381], succ=[0x191cf]
    =================================
    0x38d: v38d(0x191cf) = CONST 
    0x390: v390(0x1) = CONST 
    0x392: v392(0xa0) = CONST 
    0x394: v394(0x2) = CONST 
    0x396: v396(0x10000000000000000000000000000000000000000) = EXP v394(0x2), v392(0xa0)
    0x397: v397(0xffffffffffffffffffffffffffffffffffffffff) = SUB v396(0x10000000000000000000000000000000000000000), v390(0x1)
    0x398: v398(0x4) = CONST 
    0x39a: v39a = CALLDATALOAD v398(0x4)
    0x39b: v39b = AND v39a, v397(0xffffffffffffffffffffffffffffffffffffffff)
    0x39c: v39c(0xb57) = CONST 
    0x39f: CALLPRIVATE v39c(0xb57), v39b, v38d(0x191cf)

    Begin block 0x191cf
    prev=[0x38c], succ=[]
    =================================
    0x191d0: STOP 

}

function decimals()() public {
    Begin block 0x3a2
    prev=[], succ=[0x3a9, 0x3ad]
    =================================
    0x3a3: v3a3 = CALLVALUE 
    0x3a4: v3a4 = ISZERO v3a3
    0x3a5: v3a5(0x3ad) = CONST 
    0x3a8: JUMPI v3a5(0x3ad), v3a4

    Begin block 0x3a9
    prev=[0x3a2], succ=[]
    =================================
    0x3a9: v3a9(0x0) = CONST 
    0x3ac: REVERT v3a9(0x0), v3a9(0x0)

    Begin block 0x3ad
    prev=[0x3a2], succ=[0xc0b]
    =================================
    0x3ae: v3ae(0x3b5) = CONST 
    0x3b1: v3b1(0xc0b) = CONST 
    0x3b4: JUMP v3b1(0xc0b)

    Begin block 0xc0b
    prev=[0x3ad], succ=[0x3b5]
    =================================
    0xc0c: vc0c(0x12) = CONST 
    0xc0f: JUMP v3ae(0x3b5)

    Begin block 0x3b5
    prev=[0xc0b], succ=[]
    =================================
    0x3b6: v3b6(0x40) = CONST 
    0x3b8: v3b8 = MLOAD v3b6(0x40)
    0x3b9: v3b9(0xff) = CONST 
    0x3bd: v3bd = AND vc0c(0x12), v3b9(0xff)
    0x3bf: MSTORE v3b8, v3bd
    0x3c0: v3c0(0x20) = CONST 
    0x3c2: v3c2 = ADD v3c0(0x20), v3b8
    0x3c3: v3c3(0x40) = CONST 
    0x3c5: v3c5 = MLOAD v3c3(0x40)
    0x3c8: v3c8 = SUB v3c2, v3c5
    0x3ca: RETURN v3c5, v3c8

}

function getRemainingPartnerTokensAllocation()() public {
    Begin block 0x3cb
    prev=[], succ=[0x3d2, 0x3d6]
    =================================
    0x3cc: v3cc = CALLVALUE 
    0x3cd: v3cd = ISZERO v3cc
    0x3ce: v3ce(0x3d6) = CONST 
    0x3d1: JUMPI v3ce(0x3d6), v3cd

    Begin block 0x3d2
    prev=[0x3cb], succ=[]
    =================================
    0x3d2: v3d2(0x0) = CONST 
    0x3d5: REVERT v3d2(0x0), v3d2(0x0)

    Begin block 0x3d6
    prev=[0x3cb], succ=[0x191f0]
    =================================
    0x3d7: v3d7(0x191f0) = CONST 
    0x3da: v3da(0xc10) = CONST 
    0x3dd: v3dd_0 = CALLPRIVATE v3da(0xc10), v3d7(0x191f0)

    Begin block 0x191f0
    prev=[0x3d6], succ=[]
    =================================
    0x191f1: v191f1(0x40) = CONST 
    0x191f3: v191f3 = MLOAD v191f1(0x40)
    0x191f6: MSTORE v191f3, v3dd_0
    0x191f7: v191f7(0x20) = CONST 
    0x191f9: v191f9 = ADD v191f7(0x20), v191f3
    0x191fa: v191fa(0x40) = CONST 
    0x191fc: v191fc = MLOAD v191fa(0x40)
    0x191ff: v191ff = SUB v191f9, v191fc
    0x19201: RETURN v191fc, v191ff

}

function claimTokens()() public {
    Begin block 0x3de
    prev=[], succ=[0x3e5, 0x3e9]
    =================================
    0x3df: v3df = CALLVALUE 
    0x3e0: v3e0 = ISZERO v3df
    0x3e1: v3e1(0x3e9) = CONST 
    0x3e4: JUMPI v3e1(0x3e9), v3e0

    Begin block 0x3e5
    prev=[0x3de], succ=[]
    =================================
    0x3e5: v3e5(0x0) = CONST 
    0x3e8: REVERT v3e5(0x0), v3e5(0x0)

    Begin block 0x3e9
    prev=[0x3de], succ=[0x19221]
    =================================
    0x3ea: v3ea(0x19221) = CONST 
    0x3ed: v3ed(0xc5a) = CONST 
    0x3f0: CALLPRIVATE v3ed(0xc5a), v3ea(0x19221)

    Begin block 0x19221
    prev=[0x3e9], succ=[]
    =================================
    0x19222: STOP 

}

function rejectCompanyAllocation(address)() public {
    Begin block 0x3f1
    prev=[], succ=[0x3f8, 0x3fc]
    =================================
    0x3f2: v3f2 = CALLVALUE 
    0x3f3: v3f3 = ISZERO v3f2
    0x3f4: v3f4(0x3fc) = CONST 
    0x3f7: JUMPI v3f4(0x3fc), v3f3

    Begin block 0x3f8
    prev=[0x3f1], succ=[]
    =================================
    0x3f8: v3f8(0x0) = CONST 
    0x3fb: REVERT v3f8(0x0), v3f8(0x0)

    Begin block 0x3fc
    prev=[0x3f1], succ=[0x19242]
    =================================
    0x3fd: v3fd(0x19242) = CONST 
    0x400: v400(0x1) = CONST 
    0x402: v402(0xa0) = CONST 
    0x404: v404(0x2) = CONST 
    0x406: v406(0x10000000000000000000000000000000000000000) = EXP v404(0x2), v402(0xa0)
    0x407: v407(0xffffffffffffffffffffffffffffffffffffffff) = SUB v406(0x10000000000000000000000000000000000000000), v400(0x1)
    0x408: v408(0x4) = CONST 
    0x40a: v40a = CALLDATALOAD v408(0x4)
    0x40b: v40b = AND v40a, v407(0xffffffffffffffffffffffffffffffffffffffff)
    0x40c: v40c(0xd52) = CONST 
    0x40f: CALLPRIVATE v40c(0xd52), v40b, v3fd(0x19242)

    Begin block 0x19242
    prev=[0x3fc], succ=[]
    =================================
    0x19243: STOP 

}

function getRemainingBountyTokens()() public {
    Begin block 0x410
    prev=[], succ=[0x417, 0x41b]
    =================================
    0x411: v411 = CALLVALUE 
    0x412: v412 = ISZERO v411
    0x413: v413(0x41b) = CONST 
    0x416: JUMPI v413(0x41b), v412

    Begin block 0x417
    prev=[0x410], succ=[]
    =================================
    0x417: v417(0x0) = CONST 
    0x41a: REVERT v417(0x0), v417(0x0)

    Begin block 0x41b
    prev=[0x410], succ=[0x19263]
    =================================
    0x41c: v41c(0x19263) = CONST 
    0x41f: v41f(0xde0) = CONST 
    0x422: v422_0 = CALLPRIVATE v41f(0xde0), v41c(0x19263)

    Begin block 0x19263
    prev=[0x41b], succ=[]
    =================================
    0x19264: v19264(0x40) = CONST 
    0x19266: v19266 = MLOAD v19264(0x40)
    0x19269: MSTORE v19266, v422_0
    0x1926a: v1926a(0x20) = CONST 
    0x1926c: v1926c = ADD v1926a(0x20), v19266
    0x1926d: v1926d(0x40) = CONST 
    0x1926f: v1926f = MLOAD v1926d(0x40)
    0x19272: v19272 = SUB v1926c, v1926f
    0x19274: RETURN v1926f, v19272

}

function paused()() public {
    Begin block 0x423
    prev=[], succ=[0x42a, 0x42e]
    =================================
    0x424: v424 = CALLVALUE 
    0x425: v425 = ISZERO v424
    0x426: v426(0x42e) = CONST 
    0x429: JUMPI v426(0x42e), v425

    Begin block 0x42a
    prev=[0x423], succ=[]
    =================================
    0x42a: v42a(0x0) = CONST 
    0x42d: REVERT v42a(0x0), v42a(0x0)

    Begin block 0x42e
    prev=[0x423], succ=[0xe2a]
    =================================
    0x42f: v42f(0x19294) = CONST 
    0x432: v432(0xe2a) = CONST 
    0x435: JUMP v432(0xe2a)

    Begin block 0xe2a
    prev=[0x42e], succ=[0x19294]
    =================================
    0xe2b: ve2b(0x8) = CONST 
    0xe2d: ve2d = SLOAD ve2b(0x8)
    0xe2e: ve2e(0xff) = CONST 
    0xe30: ve30 = AND ve2e(0xff), ve2d
    0xe32: JUMP v42f(0x19294)

    Begin block 0x19294
    prev=[0xe2a], succ=[]
    =================================
    0x19295: v19295(0x40) = CONST 
    0x19297: v19297 = MLOAD v19295(0x40)
    0x19299: v19299 = ISZERO ve30
    0x1929a: v1929a = ISZERO v19299
    0x1929c: MSTORE v19297, v1929a
    0x1929d: v1929d(0x20) = CONST 
    0x1929f: v1929f = ADD v1929d(0x20), v19297
    0x192a0: v192a0(0x40) = CONST 
    0x192a2: v192a2 = MLOAD v192a0(0x40)
    0x192a5: v192a5 = SUB v1929f, v192a2
    0x192a7: RETURN v192a2, v192a5

}

function proposeBountyTransfer(address,uint256)() public {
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
    prev=[0x436], succ=[0x192c7]
    =================================
    0x442: v442(0x192c7) = CONST 
    0x445: v445(0x1) = CONST 
    0x447: v447(0xa0) = CONST 
    0x449: v449(0x2) = CONST 
    0x44b: v44b(0x10000000000000000000000000000000000000000) = EXP v449(0x2), v447(0xa0)
    0x44c: v44c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v44b(0x10000000000000000000000000000000000000000), v445(0x1)
    0x44d: v44d(0x4) = CONST 
    0x44f: v44f = CALLDATALOAD v44d(0x4)
    0x450: v450 = AND v44f, v44c(0xffffffffffffffffffffffffffffffffffffffff)
    0x451: v451(0x24) = CONST 
    0x453: v453 = CALLDATALOAD v451(0x24)
    0x454: v454(0xe33) = CONST 
    0x457: CALLPRIVATE v454(0xe33), v453, v450, v442(0x192c7)

    Begin block 0x192c7
    prev=[0x441], succ=[]
    =================================
    0x192c8: STOP 

}

function approvePartnerAllocation(address)() public {
    Begin block 0x458
    prev=[], succ=[0x45f, 0x463]
    =================================
    0x459: v459 = CALLVALUE 
    0x45a: v45a = ISZERO v459
    0x45b: v45b(0x463) = CONST 
    0x45e: JUMPI v45b(0x463), v45a

    Begin block 0x45f
    prev=[0x458], succ=[]
    =================================
    0x45f: v45f(0x0) = CONST 
    0x462: REVERT v45f(0x0), v45f(0x0)

    Begin block 0x463
    prev=[0x458], succ=[0x192e8]
    =================================
    0x464: v464(0x192e8) = CONST 
    0x467: v467(0x1) = CONST 
    0x469: v469(0xa0) = CONST 
    0x46b: v46b(0x2) = CONST 
    0x46d: v46d(0x10000000000000000000000000000000000000000) = EXP v46b(0x2), v469(0xa0)
    0x46e: v46e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v46d(0x10000000000000000000000000000000000000000), v467(0x1)
    0x46f: v46f(0x4) = CONST 
    0x471: v471 = CALLDATALOAD v46f(0x4)
    0x472: v472 = AND v471, v46e(0xffffffffffffffffffffffffffffffffffffffff)
    0x473: v473(0xed5) = CONST 
    0x476: CALLPRIVATE v473(0xed5), v472, v464(0x192e8)

    Begin block 0x192e8
    prev=[0x463], succ=[]
    =================================
    0x192e9: STOP 

}

function balanceOf(address)() public {
    Begin block 0x477
    prev=[], succ=[0x47e, 0x482]
    =================================
    0x478: v478 = CALLVALUE 
    0x479: v479 = ISZERO v478
    0x47a: v47a(0x482) = CONST 
    0x47d: JUMPI v47a(0x482), v479

    Begin block 0x47e
    prev=[0x477], succ=[]
    =================================
    0x47e: v47e(0x0) = CONST 
    0x481: REVERT v47e(0x0), v47e(0x0)

    Begin block 0x482
    prev=[0x477], succ=[0xf54]
    =================================
    0x483: v483(0x19309) = CONST 
    0x486: v486(0x1) = CONST 
    0x488: v488(0xa0) = CONST 
    0x48a: v48a(0x2) = CONST 
    0x48c: v48c(0x10000000000000000000000000000000000000000) = EXP v48a(0x2), v488(0xa0)
    0x48d: v48d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v48c(0x10000000000000000000000000000000000000000), v486(0x1)
    0x48e: v48e(0x4) = CONST 
    0x490: v490 = CALLDATALOAD v48e(0x4)
    0x491: v491 = AND v490, v48d(0xffffffffffffffffffffffffffffffffffffffff)
    0x492: v492(0xf54) = CONST 
    0x495: JUMP v492(0xf54)

    Begin block 0xf54
    prev=[0x482], succ=[0x19309]
    =================================
    0xf55: vf55(0x4) = CONST 
    0xf57: vf57(0x20) = CONST 
    0xf59: MSTORE vf57(0x20), vf55(0x4)
    0xf5a: vf5a(0x0) = CONST 
    0xf5e: MSTORE vf5a(0x0), v491
    0xf5f: vf5f(0x40) = CONST 
    0xf62: vf62 = SHA3 vf5a(0x0), vf5f(0x40)
    0xf63: vf63 = SLOAD vf62
    0xf65: JUMP v483(0x19309)

    Begin block 0x19309
    prev=[0xf54], succ=[]
    =================================
    0x1930a: v1930a(0x40) = CONST 
    0x1930c: v1930c = MLOAD v1930a(0x40)
    0x1930f: MSTORE v1930c, vf63
    0x19310: v19310(0x20) = CONST 
    0x19312: v19312 = ADD v19310(0x20), v1930c
    0x19313: v19313(0x40) = CONST 
    0x19315: v19315 = MLOAD v19313(0x40)
    0x19318: v19318 = SUB v19312, v19315
    0x1931a: RETURN v19315, v19318

}

function proposeCompanyAllocation(address,uint256)() public {
    Begin block 0x496
    prev=[], succ=[0x49d, 0x4a1]
    =================================
    0x497: v497 = CALLVALUE 
    0x498: v498 = ISZERO v497
    0x499: v499(0x4a1) = CONST 
    0x49c: JUMPI v499(0x4a1), v498

    Begin block 0x49d
    prev=[0x496], succ=[]
    =================================
    0x49d: v49d(0x0) = CONST 
    0x4a0: REVERT v49d(0x0), v49d(0x0)

    Begin block 0x4a1
    prev=[0x496], succ=[0x1933a]
    =================================
    0x4a2: v4a2(0x1933a) = CONST 
    0x4a5: v4a5(0x1) = CONST 
    0x4a7: v4a7(0xa0) = CONST 
    0x4a9: v4a9(0x2) = CONST 
    0x4ab: v4ab(0x10000000000000000000000000000000000000000) = EXP v4a9(0x2), v4a7(0xa0)
    0x4ac: v4ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4ab(0x10000000000000000000000000000000000000000), v4a5(0x1)
    0x4ad: v4ad(0x4) = CONST 
    0x4af: v4af = CALLDATALOAD v4ad(0x4)
    0x4b0: v4b0 = AND v4af, v4ac(0xffffffffffffffffffffffffffffffffffffffff)
    0x4b1: v4b1(0x24) = CONST 
    0x4b3: v4b3 = CALLDATALOAD v4b1(0x24)
    0x4b4: v4b4(0xf66) = CONST 
    0x4b7: CALLPRIVATE v4b4(0xf66), v4b3, v4b0, v4a2(0x1933a)

    Begin block 0x1933a
    prev=[0x4a1], succ=[]
    =================================
    0x1933b: STOP 

}

function circulatingSupply()() public {
    Begin block 0x4b8
    prev=[], succ=[0x4bf, 0x4c3]
    =================================
    0x4b9: v4b9 = CALLVALUE 
    0x4ba: v4ba = ISZERO v4b9
    0x4bb: v4bb(0x4c3) = CONST 
    0x4be: JUMPI v4bb(0x4c3), v4ba

    Begin block 0x4bf
    prev=[0x4b8], succ=[]
    =================================
    0x4bf: v4bf(0x0) = CONST 
    0x4c2: REVERT v4bf(0x0), v4bf(0x0)

    Begin block 0x4c3
    prev=[0x4b8], succ=[0xffc]
    =================================
    0x4c4: v4c4(0x1935b) = CONST 
    0x4c7: v4c7(0xffc) = CONST 
    0x4ca: JUMP v4c7(0xffc)

    Begin block 0xffc
    prev=[0x4c3], succ=[0x1935b]
    =================================
    0xffd: vffd(0x6) = CONST 
    0xfff: vfff = SLOAD vffd(0x6)
    0x1001: JUMP v4c4(0x1935b)

    Begin block 0x1935b
    prev=[0xffc], succ=[]
    =================================
    0x1935c: v1935c(0x40) = CONST 
    0x1935e: v1935e = MLOAD v1935c(0x40)
    0x19361: MSTORE v1935e, vfff
    0x19362: v19362(0x20) = CONST 
    0x19364: v19364 = ADD v19362(0x20), v1935e
    0x19365: v19365(0x40) = CONST 
    0x19367: v19367 = MLOAD v19365(0x40)
    0x1936a: v1936a = SUB v19364, v19367
    0x1936c: RETURN v19367, v1936a

}

function rejectPartnerAllocation(address)() public {
    Begin block 0x4cb
    prev=[], succ=[0x4d2, 0x4d6]
    =================================
    0x4cc: v4cc = CALLVALUE 
    0x4cd: v4cd = ISZERO v4cc
    0x4ce: v4ce(0x4d6) = CONST 
    0x4d1: JUMPI v4ce(0x4d6), v4cd

    Begin block 0x4d2
    prev=[0x4cb], succ=[]
    =================================
    0x4d2: v4d2(0x0) = CONST 
    0x4d5: REVERT v4d2(0x0), v4d2(0x0)

    Begin block 0x4d6
    prev=[0x4cb], succ=[0x1938c]
    =================================
    0x4d7: v4d7(0x1938c) = CONST 
    0x4da: v4da(0x1) = CONST 
    0x4dc: v4dc(0xa0) = CONST 
    0x4de: v4de(0x2) = CONST 
    0x4e0: v4e0(0x10000000000000000000000000000000000000000) = EXP v4de(0x2), v4dc(0xa0)
    0x4e1: v4e1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4e0(0x10000000000000000000000000000000000000000), v4da(0x1)
    0x4e2: v4e2(0x4) = CONST 
    0x4e4: v4e4 = CALLDATALOAD v4e2(0x4)
    0x4e5: v4e5 = AND v4e4, v4e1(0xffffffffffffffffffffffffffffffffffffffff)
    0x4e6: v4e6(0x1002) = CONST 
    0x4e9: CALLPRIVATE v4e6(0x1002), v4e5, v4d7(0x1938c)

    Begin block 0x1938c
    prev=[0x4d6], succ=[]
    =================================
    0x1938d: STOP 

}

function symbol()() public {
    Begin block 0x4ea
    prev=[], succ=[0x4f1, 0x4f5]
    =================================
    0x4eb: v4eb = CALLVALUE 
    0x4ec: v4ec = ISZERO v4eb
    0x4ed: v4ed(0x4f5) = CONST 
    0x4f0: JUMPI v4ed(0x4f5), v4ec

    Begin block 0x4f1
    prev=[0x4ea], succ=[]
    =================================
    0x4f1: v4f1(0x0) = CONST 
    0x4f4: REVERT v4f1(0x0), v4f1(0x0)

    Begin block 0x4f5
    prev=[0x4ea], succ=[0x1079]
    =================================
    0x4f6: v4f6(0x193ad) = CONST 
    0x4f9: v4f9(0x1079) = CONST 
    0x4fc: JUMP v4f9(0x1079)

    Begin block 0x1079
    prev=[0x4f5], succ=[0x193ad]
    =================================
    0x107a: v107a(0x4558590000000000000000000000000000000000000000000000000000000000) = CONST 
    0x109c: JUMP v4f6(0x193ad)

    Begin block 0x193ad
    prev=[0x1079], succ=[]
    =================================
    0x193ae: v193ae(0x40) = CONST 
    0x193b0: v193b0 = MLOAD v193ae(0x40)
    0x193b3: MSTORE v193b0, v107a(0x4558590000000000000000000000000000000000000000000000000000000000)
    0x193b4: v193b4(0x20) = CONST 
    0x193b6: v193b6 = ADD v193b4(0x20), v193b0
    0x193b7: v193b7(0x40) = CONST 
    0x193b9: v193b9 = MLOAD v193b7(0x40)
    0x193bc: v193bc = SUB v193b6, v193b9
    0x193be: RETURN v193b9, v193bc

}

function proposePartnerAllocation(address,uint256)() public {
    Begin block 0x4fd
    prev=[], succ=[0x504, 0x508]
    =================================
    0x4fe: v4fe = CALLVALUE 
    0x4ff: v4ff = ISZERO v4fe
    0x500: v500(0x508) = CONST 
    0x503: JUMPI v500(0x508), v4ff

    Begin block 0x504
    prev=[0x4fd], succ=[]
    =================================
    0x504: v504(0x0) = CONST 
    0x507: REVERT v504(0x0), v504(0x0)

    Begin block 0x508
    prev=[0x4fd], succ=[0x193de]
    =================================
    0x509: v509(0x193de) = CONST 
    0x50c: v50c(0x1) = CONST 
    0x50e: v50e(0xa0) = CONST 
    0x510: v510(0x2) = CONST 
    0x512: v512(0x10000000000000000000000000000000000000000) = EXP v510(0x2), v50e(0xa0)
    0x513: v513(0xffffffffffffffffffffffffffffffffffffffff) = SUB v512(0x10000000000000000000000000000000000000000), v50c(0x1)
    0x514: v514(0x4) = CONST 
    0x516: v516 = CALLDATALOAD v514(0x4)
    0x517: v517 = AND v516, v513(0xffffffffffffffffffffffffffffffffffffffff)
    0x518: v518(0x24) = CONST 
    0x51a: v51a = CALLDATALOAD v518(0x24)
    0x51b: v51b(0x109d) = CONST 
    0x51e: CALLPRIVATE v51b(0x109d), v51a, v517, v509(0x193de)

    Begin block 0x193de
    prev=[0x508], succ=[]
    =================================
    0x193df: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x51f
    prev=[], succ=[0x526, 0x52a]
    =================================
    0x520: v520 = CALLVALUE 
    0x521: v521 = ISZERO v520
    0x522: v522(0x52a) = CONST 
    0x525: JUMPI v522(0x52a), v521

    Begin block 0x526
    prev=[0x51f], succ=[]
    =================================
    0x526: v526(0x0) = CONST 
    0x529: REVERT v526(0x0), v526(0x0)

    Begin block 0x52a
    prev=[0x51f], succ=[0x193ff]
    =================================
    0x52b: v52b(0x193ff) = CONST 
    0x52e: v52e(0x1) = CONST 
    0x530: v530(0xa0) = CONST 
    0x532: v532(0x2) = CONST 
    0x534: v534(0x10000000000000000000000000000000000000000) = EXP v532(0x2), v530(0xa0)
    0x535: v535(0xffffffffffffffffffffffffffffffffffffffff) = SUB v534(0x10000000000000000000000000000000000000000), v52e(0x1)
    0x536: v536(0x4) = CONST 
    0x538: v538 = CALLDATALOAD v536(0x4)
    0x539: v539 = AND v538, v535(0xffffffffffffffffffffffffffffffffffffffff)
    0x53a: v53a(0x24) = CONST 
    0x53c: v53c = CALLDATALOAD v53a(0x24)
    0x53d: v53d(0x1133) = CONST 
    0x540: v540_0 = CALLPRIVATE v53d(0x1133), v53c, v539, v52b(0x193ff)

    Begin block 0x193ff
    prev=[0x52a], succ=[]
    =================================
    0x19400: v19400(0x40) = CONST 
    0x19402: v19402 = MLOAD v19400(0x40)
    0x19404: v19404 = ISZERO v540_0
    0x19405: v19405 = ISZERO v19404
    0x19407: MSTORE v19402, v19405
    0x19408: v19408(0x20) = CONST 
    0x1940a: v1940a = ADD v19408(0x20), v19402
    0x1940b: v1940b(0x40) = CONST 
    0x1940d: v1940d = MLOAD v1940b(0x40)
    0x19410: v19410 = SUB v1940a, v1940d
    0x19412: RETURN v1940d, v19410

}

function erc20TokenTransfer(address,address)() public {
    Begin block 0x541
    prev=[], succ=[0x548, 0x54c]
    =================================
    0x542: v542 = CALLVALUE 
    0x543: v543 = ISZERO v542
    0x544: v544(0x54c) = CONST 
    0x547: JUMPI v544(0x54c), v543

    Begin block 0x548
    prev=[0x541], succ=[]
    =================================
    0x548: v548(0x0) = CONST 
    0x54b: REVERT v548(0x0), v548(0x0)

    Begin block 0x54c
    prev=[0x541], succ=[0x115c]
    =================================
    0x54d: v54d(0x19432) = CONST 
    0x550: v550(0x1) = CONST 
    0x552: v552(0xa0) = CONST 
    0x554: v554(0x2) = CONST 
    0x556: v556(0x10000000000000000000000000000000000000000) = EXP v554(0x2), v552(0xa0)
    0x557: v557(0xffffffffffffffffffffffffffffffffffffffff) = SUB v556(0x10000000000000000000000000000000000000000), v550(0x1)
    0x558: v558(0x4) = CONST 
    0x55a: v55a = CALLDATALOAD v558(0x4)
    0x55c: v55c = AND v557(0xffffffffffffffffffffffffffffffffffffffff), v55a
    0x55e: v55e(0x24) = CONST 
    0x560: v560 = CALLDATALOAD v55e(0x24)
    0x561: v561 = AND v560, v557(0xffffffffffffffffffffffffffffffffffffffff)
    0x562: v562(0x115c) = CONST 
    0x565: JUMP v562(0x115c)

    Begin block 0x115c
    prev=[0x54c], succ=[0x117f, 0x1183]
    =================================
    0x115d: v115d(0x1) = CONST 
    0x115f: v115f(0xa0) = CONST 
    0x1161: v1161(0x2) = CONST 
    0x1163: v1163(0x10000000000000000000000000000000000000000) = EXP v1161(0x2), v115f(0xa0)
    0x1164: v1164(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1163(0x10000000000000000000000000000000000000000), v115d(0x1)
    0x1165: v1165 = CALLER 
    0x1166: v1166 = AND v1165, v1164(0xffffffffffffffffffffffffffffffffffffffff)
    0x1167: v1167(0x0) = CONST 
    0x116b: MSTORE v1167(0x0), v1166
    0x116c: v116c(0x7) = CONST 
    0x116e: v116e(0x20) = CONST 
    0x1170: MSTORE v116e(0x20), v116c(0x7)
    0x1171: v1171(0x40) = CONST 
    0x1174: v1174 = SHA3 v1167(0x0), v1171(0x40)
    0x1175: v1175 = SLOAD v1174
    0x1176: v1176(0xff) = CONST 
    0x1178: v1178 = AND v1176(0xff), v1175
    0x1179: v1179 = ISZERO v1178
    0x117a: v117a = ISZERO v1179
    0x117b: v117b(0x1183) = CONST 
    0x117e: JUMPI v117b(0x1183), v117a

    Begin block 0x117f
    prev=[0x115c], succ=[]
    =================================
    0x117f: v117f(0x0) = CONST 
    0x1182: REVERT v117f(0x0), v117f(0x0)

    Begin block 0x1183
    prev=[0x115c], succ=[0x11df, 0x11e3]
    =================================
    0x1186: v1186(0x1) = CONST 
    0x1188: v1188(0xa0) = CONST 
    0x118a: v118a(0x2) = CONST 
    0x118c: v118c(0x10000000000000000000000000000000000000000) = EXP v118a(0x2), v1188(0xa0)
    0x118d: v118d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v118c(0x10000000000000000000000000000000000000000), v1186(0x1)
    0x118f: v118f = AND v55c, v118d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1190: v1190(0xa9059cbb) = CONST 
    0x1197: v1197(0x70a08231) = CONST 
    0x119c: v119c = ADDRESS 
    0x119d: v119d(0x0) = CONST 
    0x119f: v119f(0x40) = CONST 
    0x11a1: v11a1 = MLOAD v119f(0x40)
    0x11a2: v11a2(0x20) = CONST 
    0x11a4: v11a4 = ADD v11a2(0x20), v11a1
    0x11a5: MSTORE v11a4, v119d(0x0)
    0x11a6: v11a6(0x40) = CONST 
    0x11a8: v11a8 = MLOAD v11a6(0x40)
    0x11a9: v11a9(0xe0) = CONST 
    0x11ab: v11ab(0x2) = CONST 
    0x11ad: v11ad(0x100000000000000000000000000000000000000000000000000000000) = EXP v11ab(0x2), v11a9(0xe0)
    0x11ae: v11ae(0xffffffff) = CONST 
    0x11b4: v11b4(0x70a08231) = AND v1197(0x70a08231), v11ae(0xffffffff)
    0x11b5: v11b5(0x70a0823100000000000000000000000000000000000000000000000000000000) = MUL v11b4(0x70a08231), v11ad(0x100000000000000000000000000000000000000000000000000000000)
    0x11b7: MSTORE v11a8, v11b5(0x70a0823100000000000000000000000000000000000000000000000000000000)
    0x11b8: v11b8(0x1) = CONST 
    0x11ba: v11ba(0xa0) = CONST 
    0x11bc: v11bc(0x2) = CONST 
    0x11be: v11be(0x10000000000000000000000000000000000000000) = EXP v11bc(0x2), v11ba(0xa0)
    0x11bf: v11bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v11be(0x10000000000000000000000000000000000000000), v11b8(0x1)
    0x11c2: v11c2 = AND v119c, v11bf(0xffffffffffffffffffffffffffffffffffffffff)
    0x11c3: v11c3(0x4) = CONST 
    0x11c6: v11c6 = ADD v11a8, v11c3(0x4)
    0x11c7: MSTORE v11c6, v11c2
    0x11c8: v11c8(0x24) = CONST 
    0x11ca: v11ca = ADD v11c8(0x24), v11a8
    0x11cb: v11cb(0x20) = CONST 
    0x11cd: v11cd(0x40) = CONST 
    0x11cf: v11cf = MLOAD v11cd(0x40)
    0x11d2: v11d2 = SUB v11ca, v11cf
    0x11d4: v11d4(0x0) = CONST 
    0x11d8: v11d8 = EXTCODESIZE v118f
    0x11d9: v11d9 = ISZERO v11d8
    0x11da: v11da = ISZERO v11d9
    0x11db: v11db(0x11e3) = CONST 
    0x11de: JUMPI v11db(0x11e3), v11da

    Begin block 0x11df
    prev=[0x1183], succ=[]
    =================================
    0x11df: v11df(0x0) = CONST 
    0x11e2: REVERT v11df(0x0), v11df(0x0)

    Begin block 0x11e3
    prev=[0x1183], succ=[0x11f0, 0x11f4]
    =================================
    0x11e4: v11e4(0x2c6) = CONST 
    0x11e7: v11e7 = GAS 
    0x11e8: v11e8 = SUB v11e7, v11e4(0x2c6)
    0x11e9: v11e9 = CALL v11e8, v118f, v11d4(0x0), v11cf, v11d2, v11cf, v11cb(0x20)
    0x11ea: v11ea = ISZERO v11e9
    0x11eb: v11eb = ISZERO v11ea
    0x11ec: v11ec(0x11f4) = CONST 
    0x11ef: JUMPI v11ec(0x11f4), v11eb

    Begin block 0x11f0
    prev=[0x11e3], succ=[]
    =================================
    0x11f0: v11f0(0x0) = CONST 
    0x11f3: REVERT v11f0(0x0), v11f0(0x0)

    Begin block 0x11f4
    prev=[0x11e3], succ=[0x1246, 0x124a]
    =================================
    0x11f8: v11f8(0x40) = CONST 
    0x11fa: v11fa = MLOAD v11f8(0x40)
    0x11fc: v11fc = MLOAD v11fa
    0x11ff: v11ff(0x0) = CONST 
    0x1201: v1201(0x40) = CONST 
    0x1203: v1203 = MLOAD v1201(0x40)
    0x1204: v1204(0x20) = CONST 
    0x1206: v1206 = ADD v1204(0x20), v1203
    0x1207: MSTORE v1206, v11ff(0x0)
    0x1208: v1208(0x40) = CONST 
    0x120a: v120a = MLOAD v1208(0x40)
    0x120b: v120b(0xe0) = CONST 
    0x120d: v120d(0x2) = CONST 
    0x120f: v120f(0x100000000000000000000000000000000000000000000000000000000) = EXP v120d(0x2), v120b(0xe0)
    0x1210: v1210(0xffffffff) = CONST 
    0x1216: v1216 = AND v1190(0xa9059cbb), v1210(0xffffffff)
    0x1217: v1217 = MUL v1216, v120f(0x100000000000000000000000000000000000000000000000000000000)
    0x1219: MSTORE v120a, v1217
    0x121a: v121a(0x1) = CONST 
    0x121c: v121c(0xa0) = CONST 
    0x121e: v121e(0x2) = CONST 
    0x1220: v1220(0x10000000000000000000000000000000000000000) = EXP v121e(0x2), v121c(0xa0)
    0x1221: v1221(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1220(0x10000000000000000000000000000000000000000), v121a(0x1)
    0x1224: v1224 = AND v561, v1221(0xffffffffffffffffffffffffffffffffffffffff)
    0x1225: v1225(0x4) = CONST 
    0x1228: v1228 = ADD v120a, v1225(0x4)
    0x1229: MSTORE v1228, v1224
    0x122a: v122a(0x24) = CONST 
    0x122d: v122d = ADD v120a, v122a(0x24)
    0x122e: MSTORE v122d, v11fc
    0x122f: v122f(0x44) = CONST 
    0x1231: v1231 = ADD v122f(0x44), v120a
    0x1232: v1232(0x20) = CONST 
    0x1234: v1234(0x40) = CONST 
    0x1236: v1236 = MLOAD v1234(0x40)
    0x1239: v1239 = SUB v1231, v1236
    0x123b: v123b(0x0) = CONST 
    0x123f: v123f = EXTCODESIZE v118f
    0x1240: v1240 = ISZERO v123f
    0x1241: v1241 = ISZERO v1240
    0x1242: v1242(0x124a) = CONST 
    0x1245: JUMPI v1242(0x124a), v1241

    Begin block 0x1246
    prev=[0x11f4], succ=[]
    =================================
    0x1246: v1246(0x0) = CONST 
    0x1249: REVERT v1246(0x0), v1246(0x0)

    Begin block 0x124a
    prev=[0x11f4], succ=[0x1257, 0x125b]
    =================================
    0x124b: v124b(0x2c6) = CONST 
    0x124e: v124e = GAS 
    0x124f: v124f = SUB v124e, v124b(0x2c6)
    0x1250: v1250 = CALL v124f, v118f, v123b(0x0), v1236, v1239, v1236, v1232(0x20)
    0x1251: v1251 = ISZERO v1250
    0x1252: v1252 = ISZERO v1251
    0x1253: v1253(0x125b) = CONST 
    0x1256: JUMPI v1253(0x125b), v1252

    Begin block 0x1257
    prev=[0x124a], succ=[]
    =================================
    0x1257: v1257(0x0) = CONST 
    0x125a: REVERT v1257(0x0), v1257(0x0)

    Begin block 0x125b
    prev=[0x124a], succ=[0x19432]
    =================================
    0x125f: v125f(0x40) = CONST 
    0x1261: v1261 = MLOAD v125f(0x40)
    0x1263: v1263 = MLOAD v1261
    0x1269: JUMP v54d(0x19432)

    Begin block 0x19432
    prev=[0x125b], succ=[]
    =================================
    0x19433: STOP 

}

function INIT_DATE()() public {
    Begin block 0x566
    prev=[], succ=[0x56d, 0x571]
    =================================
    0x567: v567 = CALLVALUE 
    0x568: v568 = ISZERO v567
    0x569: v569(0x571) = CONST 
    0x56c: JUMPI v569(0x571), v568

    Begin block 0x56d
    prev=[0x566], succ=[]
    =================================
    0x56d: v56d(0x0) = CONST 
    0x570: REVERT v56d(0x0), v56d(0x0)

    Begin block 0x571
    prev=[0x566], succ=[0x126a]
    =================================
    0x572: v572(0x19453) = CONST 
    0x575: v575(0x126a) = CONST 
    0x578: JUMP v575(0x126a)

    Begin block 0x126a
    prev=[0x571], succ=[0x19453]
    =================================
    0x126b: v126b(0xc) = CONST 
    0x126d: v126d = SLOAD v126b(0xc)
    0x126f: JUMP v572(0x19453)

    Begin block 0x19453
    prev=[0x126a], succ=[]
    =================================
    0x19454: v19454(0x40) = CONST 
    0x19456: v19456 = MLOAD v19454(0x40)
    0x19459: MSTORE v19456, v126d
    0x1945a: v1945a(0x20) = CONST 
    0x1945c: v1945c = ADD v1945a(0x20), v19456
    0x1945d: v1945d(0x40) = CONST 
    0x1945f: v1945f = MLOAD v1945d(0x40)
    0x19462: v19462 = SUB v1945c, v1945f
    0x19464: RETURN v1945f, v19462

}

function rejectBountyTransfer(address)() public {
    Begin block 0x579
    prev=[], succ=[0x580, 0x584]
    =================================
    0x57a: v57a = CALLVALUE 
    0x57b: v57b = ISZERO v57a
    0x57c: v57c(0x584) = CONST 
    0x57f: JUMPI v57c(0x584), v57b

    Begin block 0x580
    prev=[0x579], succ=[]
    =================================
    0x580: v580(0x0) = CONST 
    0x583: REVERT v580(0x0), v580(0x0)

    Begin block 0x584
    prev=[0x579], succ=[0x19484]
    =================================
    0x585: v585(0x19484) = CONST 
    0x588: v588(0x1) = CONST 
    0x58a: v58a(0xa0) = CONST 
    0x58c: v58c(0x2) = CONST 
    0x58e: v58e(0x10000000000000000000000000000000000000000) = EXP v58c(0x2), v58a(0xa0)
    0x58f: v58f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v58e(0x10000000000000000000000000000000000000000), v588(0x1)
    0x590: v590(0x4) = CONST 
    0x592: v592 = CALLDATALOAD v590(0x4)
    0x593: v593 = AND v592, v58f(0xffffffffffffffffffffffffffffffffffffffff)
    0x594: v594(0x1270) = CONST 
    0x597: CALLPRIVATE v594(0x1270), v593, v585(0x19484)

    Begin block 0x19484
    prev=[0x584], succ=[]
    =================================
    0x19485: STOP 

}

function transfer(address,uint256,bytes)() public {
    Begin block 0x598
    prev=[], succ=[0x59f, 0x5a3]
    =================================
    0x599: v599 = CALLVALUE 
    0x59a: v59a = ISZERO v599
    0x59b: v59b(0x5a3) = CONST 
    0x59e: JUMPI v59b(0x5a3), v59a

    Begin block 0x59f
    prev=[0x598], succ=[]
    =================================
    0x59f: v59f(0x0) = CONST 
    0x5a2: REVERT v59f(0x0), v59f(0x0)

    Begin block 0x5a3
    prev=[0x598], succ=[0x194a5]
    =================================
    0x5a4: v5a4(0x194a5) = CONST 
    0x5a7: v5a7(0x4) = CONST 
    0x5aa: v5aa = CALLDATALOAD v5a7(0x4)
    0x5ab: v5ab(0x1) = CONST 
    0x5ad: v5ad(0xa0) = CONST 
    0x5af: v5af(0x2) = CONST 
    0x5b1: v5b1(0x10000000000000000000000000000000000000000) = EXP v5af(0x2), v5ad(0xa0)
    0x5b2: v5b2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5b1(0x10000000000000000000000000000000000000000), v5ab(0x1)
    0x5b3: v5b3 = AND v5b2(0xffffffffffffffffffffffffffffffffffffffff), v5aa
    0x5b5: v5b5(0x24) = CONST 
    0x5b8: v5b8 = CALLDATALOAD v5b5(0x24)
    0x5bb: v5bb(0x64) = CONST 
    0x5be: v5be(0x44) = CONST 
    0x5c0: v5c0 = CALLDATALOAD v5be(0x44)
    0x5c3: v5c3 = ADD v5c0, v5b5(0x24)
    0x5c6: v5c6 = ADD v5a7(0x4), v5c0
    0x5c7: v5c7 = CALLDATALOAD v5c6
    0x5c9: v5c9(0x20) = CONST 
    0x5cb: v5cb(0x1f) = CONST 
    0x5ce: v5ce = ADD v5c7, v5cb(0x1f)
    0x5d1: v5d1 = DIV v5ce, v5c9(0x20)
    0x5d3: v5d3 = MUL v5c9(0x20), v5d1
    0x5d4: v5d4 = ADD v5d3, v5c9(0x20)
    0x5d5: v5d5(0x40) = CONST 
    0x5d7: v5d7 = MLOAD v5d5(0x40)
    0x5da: v5da = ADD v5d7, v5d4
    0x5db: v5db(0x40) = CONST 
    0x5dd: MSTORE v5db(0x40), v5da
    0x5e0: MSTORE v5d7, v5c7
    0x5e4: v5e4(0x20) = CONST 
    0x5e7: v5e7 = ADD v5d7, v5e4(0x20)
    0x5ed: CALLDATACOPY v5e7, v5c3, v5c7
    0x5f2: v5f2(0x12e7) = CONST 
    0x5fc: v5fc_0 = CALLPRIVATE v5f2(0x12e7), v5d7, v5b8, v5b3, v5a4(0x194a5)

    Begin block 0x194a5
    prev=[0x5a3], succ=[]
    =================================
    0x194a6: v194a6(0x40) = CONST 
    0x194a8: v194a8 = MLOAD v194a6(0x40)
    0x194aa: v194aa = ISZERO v5fc_0
    0x194ab: v194ab = ISZERO v194aa
    0x194ad: MSTORE v194a8, v194ab
    0x194ae: v194ae(0x20) = CONST 
    0x194b0: v194b0 = ADD v194ae(0x20), v194a8
    0x194b1: v194b1(0x40) = CONST 
    0x194b3: v194b3 = MLOAD v194b1(0x40)
    0x194b6: v194b6 = SUB v194b0, v194b3
    0x194b8: RETURN v194b3, v194b6

}

function proposePauseChange(bool)() public {
    Begin block 0x5fd
    prev=[], succ=[0x604, 0x608]
    =================================
    0x5fe: v5fe = CALLVALUE 
    0x5ff: v5ff = ISZERO v5fe
    0x600: v600(0x608) = CONST 
    0x603: JUMPI v600(0x608), v5ff

    Begin block 0x604
    prev=[0x5fd], succ=[]
    =================================
    0x604: v604(0x0) = CONST 
    0x607: REVERT v604(0x0), v604(0x0)

    Begin block 0x608
    prev=[0x5fd], succ=[0x1310]
    =================================
    0x609: v609(0x194d8) = CONST 
    0x60c: v60c(0x4) = CONST 
    0x60e: v60e = CALLDATALOAD v60c(0x4)
    0x60f: v60f = ISZERO v60e
    0x610: v610 = ISZERO v60f
    0x611: v611(0x1310) = CONST 
    0x614: JUMP v611(0x1310)

    Begin block 0x1310
    prev=[0x608], succ=[0x1333, 0x1337]
    =================================
    0x1311: v1311(0x1) = CONST 
    0x1313: v1313(0xa0) = CONST 
    0x1315: v1315(0x2) = CONST 
    0x1317: v1317(0x10000000000000000000000000000000000000000) = EXP v1315(0x2), v1313(0xa0)
    0x1318: v1318(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1317(0x10000000000000000000000000000000000000000), v1311(0x1)
    0x1319: v1319 = CALLER 
    0x131a: v131a = AND v1319, v1318(0xffffffffffffffffffffffffffffffffffffffff)
    0x131b: v131b(0x0) = CONST 
    0x131f: MSTORE v131b(0x0), v131a
    0x1320: v1320(0x7) = CONST 
    0x1322: v1322(0x20) = CONST 
    0x1324: MSTORE v1322(0x20), v1320(0x7)
    0x1325: v1325(0x40) = CONST 
    0x1328: v1328 = SHA3 v131b(0x0), v1325(0x40)
    0x1329: v1329 = SLOAD v1328
    0x132a: v132a(0xff) = CONST 
    0x132c: v132c = AND v132a(0xff), v1329
    0x132d: v132d = ISZERO v132c
    0x132e: v132e = ISZERO v132d
    0x132f: v132f(0x1337) = CONST 
    0x1332: JUMPI v132f(0x1337), v132e

    Begin block 0x1333
    prev=[0x1310], succ=[]
    =================================
    0x1333: v1333(0x0) = CONST 
    0x1336: REVERT v1333(0x0), v1333(0x0)

    Begin block 0x1337
    prev=[0x1310], succ=[0x1349, 0x134d]
    =================================
    0x1338: v1338(0x8) = CONST 
    0x133a: v133a = SLOAD v1338(0x8)
    0x133c: v133c = ISZERO v610
    0x133e: v133e(0xff) = CONST 
    0x1340: v1340 = AND v133e(0xff), v133a
    0x1341: v1341 = ISZERO v1340
    0x1342: v1342 = ISZERO v1341
    0x1344: v1344 = EQ v133c, v1342
    0x1345: v1345(0x134d) = CONST 
    0x1348: JUMPI v1345(0x134d), v1344

    Begin block 0x1349
    prev=[0x1337], succ=[]
    =================================
    0x1349: v1349(0x0) = CONST 
    0x134c: REVERT v1349(0x0), v1349(0x0)

    Begin block 0x134d
    prev=[0x1337], succ=[0x1364, 0x1368]
    =================================
    0x134e: v134e(0x8) = CONST 
    0x1350: v1350 = SLOAD v134e(0x8)
    0x1351: v1351(0x100) = CONST 
    0x1355: v1355 = DIV v1350, v1351(0x100)
    0x1356: v1356(0x1) = CONST 
    0x1358: v1358(0xa0) = CONST 
    0x135a: v135a(0x2) = CONST 
    0x135c: v135c(0x10000000000000000000000000000000000000000) = EXP v135a(0x2), v1358(0xa0)
    0x135d: v135d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v135c(0x10000000000000000000000000000000000000000), v1356(0x1)
    0x135e: v135e = AND v135d(0xffffffffffffffffffffffffffffffffffffffff), v1355
    0x135f: v135f = ISZERO v135e
    0x1360: v1360(0x1368) = CONST 
    0x1363: JUMPI v1360(0x1368), v135f

    Begin block 0x1364
    prev=[0x134d], succ=[]
    =================================
    0x1364: v1364(0x0) = CONST 
    0x1367: REVERT v1364(0x0), v1364(0x0)

    Begin block 0x1368
    prev=[0x134d], succ=[0x194d8]
    =================================
    0x136b: v136b(0x8) = CONST 
    0x136e: v136e = SLOAD v136b(0x8)
    0x136f: v136f(0xffffffffffffffffffffffffffffffffffffffff00) = CONST 
    0x1385: v1385(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff) = NOT v136f(0xffffffffffffffffffffffffffffffffffffffff00)
    0x1386: v1386 = AND v1385(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff), v136e
    0x1387: v1387(0x100) = CONST 
    0x138a: v138a = CALLER 
    0x138b: v138b(0x1) = CONST 
    0x138d: v138d(0xa0) = CONST 
    0x138f: v138f(0x2) = CONST 
    0x1391: v1391(0x10000000000000000000000000000000000000000) = EXP v138f(0x2), v138d(0xa0)
    0x1392: v1392(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1391(0x10000000000000000000000000000000000000000), v138b(0x1)
    0x1393: v1393 = AND v1392(0xffffffffffffffffffffffffffffffffffffffff), v138a
    0x1394: v1394 = MUL v1393, v1387(0x100)
    0x1395: v1395 = OR v1394, v1386
    0x1397: SSTORE v136b(0x8), v1395
    0x1398: JUMP v609(0x194d8)

    Begin block 0x194d8
    prev=[0x1368], succ=[]
    =================================
    0x194d9: STOP 

}

function approveCompanyAllocation(address)() public {
    Begin block 0x615
    prev=[], succ=[0x61c, 0x620]
    =================================
    0x616: v616 = CALLVALUE 
    0x617: v617 = ISZERO v616
    0x618: v618(0x620) = CONST 
    0x61b: JUMPI v618(0x620), v617

    Begin block 0x61c
    prev=[0x615], succ=[]
    =================================
    0x61c: v61c(0x0) = CONST 
    0x61f: REVERT v61c(0x0), v61c(0x0)

    Begin block 0x620
    prev=[0x615], succ=[0x194f9]
    =================================
    0x621: v621(0x194f9) = CONST 
    0x624: v624(0x1) = CONST 
    0x626: v626(0xa0) = CONST 
    0x628: v628(0x2) = CONST 
    0x62a: v62a(0x10000000000000000000000000000000000000000) = EXP v628(0x2), v626(0xa0)
    0x62b: v62b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v62a(0x10000000000000000000000000000000000000000), v624(0x1)
    0x62c: v62c(0x4) = CONST 
    0x62e: v62e = CALLDATALOAD v62c(0x4)
    0x62f: v62f = AND v62e, v62b(0xffffffffffffffffffffffffffffffffffffffff)
    0x630: v630(0x1399) = CONST 
    0x633: CALLPRIVATE v630(0x1399), v62f, v621(0x194f9)

    Begin block 0x194f9
    prev=[0x620], succ=[]
    =================================
    0x194fa: STOP 

}

function approvePauseChange(bool)() public {
    Begin block 0x634
    prev=[], succ=[0x63b, 0x63f]
    =================================
    0x635: v635 = CALLVALUE 
    0x636: v636 = ISZERO v635
    0x637: v637(0x63f) = CONST 
    0x63a: JUMPI v637(0x63f), v636

    Begin block 0x63b
    prev=[0x634], succ=[]
    =================================
    0x63b: v63b(0x0) = CONST 
    0x63e: REVERT v63b(0x0), v63b(0x0)

    Begin block 0x63f
    prev=[0x634], succ=[0x1418]
    =================================
    0x640: v640(0x1951a) = CONST 
    0x643: v643(0x4) = CONST 
    0x645: v645 = CALLDATALOAD v643(0x4)
    0x646: v646 = ISZERO v645
    0x647: v647 = ISZERO v646
    0x648: v648(0x1418) = CONST 
    0x64b: JUMP v648(0x1418)

    Begin block 0x1418
    prev=[0x63f], succ=[0x143b, 0x143f]
    =================================
    0x1419: v1419(0x1) = CONST 
    0x141b: v141b(0xa0) = CONST 
    0x141d: v141d(0x2) = CONST 
    0x141f: v141f(0x10000000000000000000000000000000000000000) = EXP v141d(0x2), v141b(0xa0)
    0x1420: v1420(0xffffffffffffffffffffffffffffffffffffffff) = SUB v141f(0x10000000000000000000000000000000000000000), v1419(0x1)
    0x1421: v1421 = CALLER 
    0x1422: v1422 = AND v1421, v1420(0xffffffffffffffffffffffffffffffffffffffff)
    0x1423: v1423(0x0) = CONST 
    0x1427: MSTORE v1423(0x0), v1422
    0x1428: v1428(0x7) = CONST 
    0x142a: v142a(0x20) = CONST 
    0x142c: MSTORE v142a(0x20), v1428(0x7)
    0x142d: v142d(0x40) = CONST 
    0x1430: v1430 = SHA3 v1423(0x0), v142d(0x40)
    0x1431: v1431 = SLOAD v1430
    0x1432: v1432(0xff) = CONST 
    0x1434: v1434 = AND v1432(0xff), v1431
    0x1435: v1435 = ISZERO v1434
    0x1436: v1436 = ISZERO v1435
    0x1437: v1437(0x143f) = CONST 
    0x143a: JUMPI v1437(0x143f), v1436

    Begin block 0x143b
    prev=[0x1418], succ=[]
    =================================
    0x143b: v143b(0x0) = CONST 
    0x143e: REVERT v143b(0x0), v143b(0x0)

    Begin block 0x143f
    prev=[0x1418], succ=[0x1451, 0x1455]
    =================================
    0x1440: v1440(0x8) = CONST 
    0x1442: v1442 = SLOAD v1440(0x8)
    0x1444: v1444 = ISZERO v647
    0x1446: v1446(0xff) = CONST 
    0x1448: v1448 = AND v1446(0xff), v1442
    0x1449: v1449 = ISZERO v1448
    0x144a: v144a = ISZERO v1449
    0x144c: v144c = EQ v1444, v144a
    0x144d: v144d(0x1455) = CONST 
    0x1450: JUMPI v144d(0x1455), v144c

    Begin block 0x1451
    prev=[0x143f], succ=[]
    =================================
    0x1451: v1451(0x0) = CONST 
    0x1454: REVERT v1451(0x0), v1451(0x0)

    Begin block 0x1455
    prev=[0x143f], succ=[0x146d, 0x1471]
    =================================
    0x1456: v1456(0x8) = CONST 
    0x1458: v1458 = SLOAD v1456(0x8)
    0x1459: v1459(0x100) = CONST 
    0x145d: v145d = DIV v1458, v1459(0x100)
    0x145e: v145e(0x1) = CONST 
    0x1460: v1460(0xa0) = CONST 
    0x1462: v1462(0x2) = CONST 
    0x1464: v1464(0x10000000000000000000000000000000000000000) = EXP v1462(0x2), v1460(0xa0)
    0x1465: v1465(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1464(0x10000000000000000000000000000000000000000), v145e(0x1)
    0x1466: v1466 = AND v1465(0xffffffffffffffffffffffffffffffffffffffff), v145d
    0x1467: v1467 = ISZERO v1466
    0x1468: v1468 = ISZERO v1467
    0x1469: v1469(0x1471) = CONST 
    0x146c: JUMPI v1469(0x1471), v1468

    Begin block 0x146d
    prev=[0x1455], succ=[]
    =================================
    0x146d: v146d(0x0) = CONST 
    0x1470: REVERT v146d(0x0), v146d(0x0)

    Begin block 0x1471
    prev=[0x1455], succ=[0x148e, 0x1492]
    =================================
    0x1472: v1472(0x8) = CONST 
    0x1474: v1474 = SLOAD v1472(0x8)
    0x1475: v1475 = CALLER 
    0x1476: v1476(0x1) = CONST 
    0x1478: v1478(0xa0) = CONST 
    0x147a: v147a(0x2) = CONST 
    0x147c: v147c(0x10000000000000000000000000000000000000000) = EXP v147a(0x2), v1478(0xa0)
    0x147d: v147d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v147c(0x10000000000000000000000000000000000000000), v1476(0x1)
    0x1480: v1480 = AND v147d(0xffffffffffffffffffffffffffffffffffffffff), v1475
    0x1481: v1481(0x100) = CONST 
    0x1486: v1486 = DIV v1474, v1481(0x100)
    0x1487: v1487 = AND v1486, v147d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1488: v1488 = EQ v1487, v1480
    0x1489: v1489 = ISZERO v1488
    0x148a: v148a(0x1492) = CONST 
    0x148d: JUMPI v148a(0x1492), v1489

    Begin block 0x148e
    prev=[0x1471], succ=[]
    =================================
    0x148e: v148e(0x0) = CONST 
    0x1491: REVERT v148e(0x0), v148e(0x0)

    Begin block 0x1492
    prev=[0x1471], succ=[0x1951a]
    =================================
    0x1493: v1493(0x8) = CONST 
    0x1496: v1496 = SLOAD v1493(0x8)
    0x1497: v1497(0xffffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14ad: v14ad(0xffffffffffffffffffffff000000000000000000000000000000000000000000) = NOT v1497(0xffffffffffffffffffffffffffffffffffffffffff)
    0x14ae: v14ae = AND v14ad(0xffffffffffffffffffffff000000000000000000000000000000000000000000), v1496
    0x14b0: v14b0 = ISZERO v647
    0x14b1: v14b1 = ISZERO v14b0
    0x14b2: v14b2 = OR v14b1, v14ae
    0x14b6: SSTORE v1493(0x8), v14b2
    0x14b7: v14b7(0xdd7221e8fae38eadd917726db6aa1477e63320aea2609f225f90fe8bb2ff6010) = CONST 
    0x14d9: v14d9(0xff) = CONST 
    0x14db: v14db = AND v14d9(0xff), v14b2
    0x14dc: v14dc(0x40) = CONST 
    0x14de: v14de = MLOAD v14dc(0x40)
    0x14e0: v14e0 = ISZERO v14db
    0x14e1: v14e1 = ISZERO v14e0
    0x14e3: MSTORE v14de, v14e1
    0x14e4: v14e4(0x20) = CONST 
    0x14e6: v14e6 = ADD v14e4(0x20), v14de
    0x14e7: v14e7(0x40) = CONST 
    0x14e9: v14e9 = MLOAD v14e7(0x40)
    0x14ec: v14ec = SUB v14e6, v14e9
    0x14ee: LOG1 v14e9, v14ec, v14b7(0xdd7221e8fae38eadd917726db6aa1477e63320aea2609f225f90fe8bb2ff6010)
    0x14f1: JUMP v640(0x1951a)

    Begin block 0x1951a
    prev=[0x1492], succ=[]
    =================================
    0x1951b: STOP 

}

function getPartnerAllocation(uint256)() public {
    Begin block 0x64c
    prev=[], succ=[0x653, 0x657]
    =================================
    0x64d: v64d = CALLVALUE 
    0x64e: v64e = ISZERO v64d
    0x64f: v64f(0x657) = CONST 
    0x652: JUMPI v64f(0x657), v64e

    Begin block 0x653
    prev=[0x64c], succ=[]
    =================================
    0x653: v653(0x0) = CONST 
    0x656: REVERT v653(0x0), v653(0x0)

    Begin block 0x657
    prev=[0x64c], succ=[0x1b70x64c]
    =================================
    0x658: v658(0x1b7) = CONST 
    0x65b: v65b(0x4) = CONST 
    0x65d: v65d = CALLDATALOAD v65b(0x4)
    0x65e: v65e(0x14f2) = CONST 
    0x661: v661_0, v661_1, v661_2, v661_3, v661_4 = CALLPRIVATE v65e(0x14f2), v65d, v658(0x1b7)

    Begin block 0x1b70x64c
    prev=[0x657], succ=[0x1e20x64c, 0x1e30x64c]
    =================================
    0x1b80x64c: v64c1b8(0x40) = CONST 
    0x1ba0x64c: v64c1ba = MLOAD v64c1b8(0x40)
    0x1bd0x64c: MSTORE v64c1ba, v661_4
    0x1be0x64c: v64c1be(0x1) = CONST 
    0x1c00x64c: v64c1c0(0xa0) = CONST 
    0x1c20x64c: v64c1c2(0x2) = CONST 
    0x1c40x64c: v64c1c4(0x10000000000000000000000000000000000000000) = EXP v64c1c2(0x2), v64c1c0(0xa0)
    0x1c50x64c: v64c1c5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64c1c4(0x10000000000000000000000000000000000000000), v64c1be(0x1)
    0x1c70x64c: v64c1c7 = AND v661_3, v64c1c5(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c80x64c: v64c1c8(0x20) = CONST 
    0x1cb0x64c: v64c1cb = ADD v64c1ba, v64c1c8(0x20)
    0x1cc0x64c: MSTORE v64c1cb, v64c1c7
    0x1cd0x64c: v64c1cd(0x40) = CONST 
    0x1d00x64c: v64c1d0 = ADD v64c1ba, v64c1cd(0x40)
    0x1d30x64c: MSTORE v64c1d0, v661_2
    0x1d40x64c: v64c1d4(0x60) = CONST 
    0x1d70x64c: v64c1d7 = ADD v64c1ba, v64c1d4(0x60)
    0x1d90x64c: v64c1d9(0x2) = CONST 
    0x1dc0x64c: v64c1dc = GT v661_1, v64c1d9(0x2)
    0x1dd0x64c: v64c1dd = ISZERO v64c1dc
    0x1de0x64c: v64c1de(0x1e3) = CONST 
    0x1e10x64c: JUMPI v64c1de(0x1e3), v64c1dd

    Begin block 0x1e20x64c
    prev=[0x1b70x64c], succ=[]
    =================================
    0x1e20x64c: THROW 

    Begin block 0x1e30x64c
    prev=[0x1b70x64c], succ=[]
    =================================
    0x1e40x64c: v64c1e4(0xff) = CONST 
    0x1e60x64c: v64c1e6 = AND v64c1e4(0xff), v661_1
    0x1e80x64c: MSTORE v64c1d7, v64c1e6
    0x1e90x64c: v64c1e9(0x20) = CONST 
    0x1eb0x64c: v64c1eb = ADD v64c1e9(0x20), v64c1d7
    0x1ed0x64c: v64c1ed(0x1) = CONST 
    0x1ef0x64c: v64c1ef(0xa0) = CONST 
    0x1f10x64c: v64c1f1(0x2) = CONST 
    0x1f30x64c: v64c1f3(0x10000000000000000000000000000000000000000) = EXP v64c1f1(0x2), v64c1ef(0xa0)
    0x1f40x64c: v64c1f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64c1f3(0x10000000000000000000000000000000000000000), v64c1ed(0x1)
    0x1f50x64c: v64c1f5 = AND v64c1f4(0xffffffffffffffffffffffffffffffffffffffff), v661_0
    0x1f60x64c: v64c1f6(0x1) = CONST 
    0x1f80x64c: v64c1f8(0xa0) = CONST 
    0x1fa0x64c: v64c1fa(0x2) = CONST 
    0x1fc0x64c: v64c1fc(0x10000000000000000000000000000000000000000) = EXP v64c1fa(0x2), v64c1f8(0xa0)
    0x1fd0x64c: v64c1fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64c1fc(0x10000000000000000000000000000000000000000), v64c1f6(0x1)
    0x1fe0x64c: v64c1fe = AND v64c1fd(0xffffffffffffffffffffffffffffffffffffffff), v64c1f5
    0x2000x64c: MSTORE v64c1eb, v64c1fe
    0x2010x64c: v64c201(0x20) = CONST 
    0x2030x64c: v64c203 = ADD v64c201(0x20), v64c1eb
    0x20b0x64c: v64c20b(0x40) = CONST 
    0x20d0x64c: v64c20d = MLOAD v64c20b(0x40)
    0x2100x64c: v64c210 = SUB v64c203, v64c20d
    0x2120x64c: RETURN v64c20d, v64c210

}

function allowance(address,address)() public {
    Begin block 0x662
    prev=[], succ=[0x669, 0x66d]
    =================================
    0x663: v663 = CALLVALUE 
    0x664: v664 = ISZERO v663
    0x665: v665(0x66d) = CONST 
    0x668: JUMPI v665(0x66d), v664

    Begin block 0x669
    prev=[0x662], succ=[]
    =================================
    0x669: v669(0x0) = CONST 
    0x66c: REVERT v669(0x0), v669(0x0)

    Begin block 0x66d
    prev=[0x662], succ=[0x15dc]
    =================================
    0x66e: v66e(0x1953b) = CONST 
    0x671: v671(0x1) = CONST 
    0x673: v673(0xa0) = CONST 
    0x675: v675(0x2) = CONST 
    0x677: v677(0x10000000000000000000000000000000000000000) = EXP v675(0x2), v673(0xa0)
    0x678: v678(0xffffffffffffffffffffffffffffffffffffffff) = SUB v677(0x10000000000000000000000000000000000000000), v671(0x1)
    0x679: v679(0x4) = CONST 
    0x67b: v67b = CALLDATALOAD v679(0x4)
    0x67d: v67d = AND v678(0xffffffffffffffffffffffffffffffffffffffff), v67b
    0x67f: v67f(0x24) = CONST 
    0x681: v681 = CALLDATALOAD v67f(0x24)
    0x682: v682 = AND v681, v678(0xffffffffffffffffffffffffffffffffffffffff)
    0x683: v683(0x15dc) = CONST 
    0x686: JUMP v683(0x15dc)

    Begin block 0x15dc
    prev=[0x66d], succ=[0x1953b]
    =================================
    0x15dd: v15dd(0x1) = CONST 
    0x15df: v15df(0xa0) = CONST 
    0x15e1: v15e1(0x2) = CONST 
    0x15e3: v15e3(0x10000000000000000000000000000000000000000) = EXP v15e1(0x2), v15df(0xa0)
    0x15e4: v15e4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15e3(0x10000000000000000000000000000000000000000), v15dd(0x1)
    0x15e7: v15e7 = AND v15e4(0xffffffffffffffffffffffffffffffffffffffff), v67d
    0x15e8: v15e8(0x0) = CONST 
    0x15ec: MSTORE v15e8(0x0), v15e7
    0x15ed: v15ed(0x5) = CONST 
    0x15ef: v15ef(0x20) = CONST 
    0x15f3: MSTORE v15ef(0x20), v15ed(0x5)
    0x15f4: v15f4(0x40) = CONST 
    0x15f8: v15f8 = SHA3 v15e8(0x0), v15f4(0x40)
    0x15fc: v15fc = AND v15e4(0xffffffffffffffffffffffffffffffffffffffff), v682
    0x15fe: MSTORE v15e8(0x0), v15fc
    0x1602: MSTORE v15ef(0x20), v15f8
    0x1603: v1603 = SHA3 v15e8(0x0), v15f4(0x40)
    0x1604: v1604 = SLOAD v1603
    0x1606: JUMP v66e(0x1953b)

    Begin block 0x1953b
    prev=[0x15dc], succ=[]
    =================================
    0x1953c: v1953c(0x40) = CONST 
    0x1953e: v1953e = MLOAD v1953c(0x40)
    0x19541: MSTORE v1953e, v1604
    0x19542: v19542(0x20) = CONST 
    0x19544: v19544 = ADD v19542(0x20), v1953e
    0x19545: v19545(0x40) = CONST 
    0x19547: v19547 = MLOAD v19545(0x40)
    0x1954a: v1954a = SUB v19544, v19547
    0x1954c: RETURN v19547, v1954a

}

function getBountyTransfers(uint256)() public {
    Begin block 0x687
    prev=[], succ=[0x68e, 0x692]
    =================================
    0x688: v688 = CALLVALUE 
    0x689: v689 = ISZERO v688
    0x68a: v68a(0x692) = CONST 
    0x68d: JUMPI v68a(0x692), v689

    Begin block 0x68e
    prev=[0x687], succ=[]
    =================================
    0x68e: v68e(0x0) = CONST 
    0x691: REVERT v68e(0x0), v68e(0x0)

    Begin block 0x692
    prev=[0x687], succ=[0x1607]
    =================================
    0x693: v693(0x69d) = CONST 
    0x696: v696(0x4) = CONST 
    0x698: v698 = CALLDATALOAD v696(0x4)
    0x699: v699(0x1607) = CONST 
    0x69c: JUMP v699(0x1607)

    Begin block 0x1607
    prev=[0x692], succ=[0x1664, 0x1668]
    =================================
    0x1608: v1608(0xb) = CONST 
    0x160a: v160a = SLOAD v1608(0xb)
    0x160b: v160b(0x0) = CONST 
    0x161c: v161c(0x1) = CONST 
    0x161e: v161e(0xa0) = CONST 
    0x1620: v1620(0x2) = CONST 
    0x1622: v1622(0x10000000000000000000000000000000000000000) = EXP v1620(0x2), v161e(0xa0)
    0x1623: v1623(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1622(0x10000000000000000000000000000000000000000), v161c(0x1)
    0x1624: v1624 = AND v1623(0xffffffffffffffffffffffffffffffffffffffff), v160a
    0x1625: v1625(0x4f22bcf8) = CONST 
    0x162c: v162c(0x40) = CONST 
    0x162e: v162e = MLOAD v162c(0x40)
    0x162f: v162f(0x20) = CONST 
    0x1631: v1631 = ADD v162f(0x20), v162e
    0x1632: MSTORE v1631, v160b(0x0)
    0x1633: v1633(0x40) = CONST 
    0x1635: v1635 = MLOAD v1633(0x40)
    0x1636: v1636(0xe0) = CONST 
    0x1638: v1638(0x2) = CONST 
    0x163a: v163a(0x100000000000000000000000000000000000000000000000000000000) = EXP v1638(0x2), v1636(0xe0)
    0x163b: v163b(0xffffffff) = CONST 
    0x1641: v1641(0x4f22bcf8) = AND v1625(0x4f22bcf8), v163b(0xffffffff)
    0x1642: v1642(0x4f22bcf800000000000000000000000000000000000000000000000000000000) = MUL v1641(0x4f22bcf8), v163a(0x100000000000000000000000000000000000000000000000000000000)
    0x1644: MSTORE v1635, v1642(0x4f22bcf800000000000000000000000000000000000000000000000000000000)
    0x1645: v1645(0x4) = CONST 
    0x1648: v1648 = ADD v1635, v1645(0x4)
    0x164c: MSTORE v1648, v698
    0x164d: v164d(0x24) = CONST 
    0x164f: v164f = ADD v164d(0x24), v1635
    0x1650: v1650(0x20) = CONST 
    0x1652: v1652(0x40) = CONST 
    0x1654: v1654 = MLOAD v1652(0x40)
    0x1657: v1657 = SUB v164f, v1654
    0x1659: v1659(0x0) = CONST 
    0x165d: v165d = EXTCODESIZE v1624
    0x165e: v165e = ISZERO v165d
    0x165f: v165f = ISZERO v165e
    0x1660: v1660(0x1668) = CONST 
    0x1663: JUMPI v1660(0x1668), v165f

    Begin block 0x1664
    prev=[0x1607], succ=[]
    =================================
    0x1664: v1664(0x0) = CONST 
    0x1667: REVERT v1664(0x0), v1664(0x0)

    Begin block 0x1668
    prev=[0x1607], succ=[0x1675, 0x1679]
    =================================
    0x1669: v1669(0x2c6) = CONST 
    0x166c: v166c = GAS 
    0x166d: v166d = SUB v166c, v1669(0x2c6)
    0x166e: v166e = CALL v166d, v1624, v1659(0x0), v1654, v1657, v1654, v1650(0x20)
    0x166f: v166f = ISZERO v166e
    0x1670: v1670 = ISZERO v166f
    0x1671: v1671(0x1679) = CONST 
    0x1674: JUMPI v1671(0x1679), v1670

    Begin block 0x1675
    prev=[0x1668], succ=[]
    =================================
    0x1675: v1675(0x0) = CONST 
    0x1678: REVERT v1675(0x0), v1675(0x0)

    Begin block 0x1679
    prev=[0x1668], succ=[0x16db, 0x16df]
    =================================
    0x167d: v167d(0x40) = CONST 
    0x167f: v167f = MLOAD v167d(0x40)
    0x1681: v1681 = MLOAD v167f
    0x1682: v1682(0xb) = CONST 
    0x1684: v1684 = SLOAD v1682(0xb)
    0x1688: v1688(0x1) = CONST 
    0x168a: v168a(0xa0) = CONST 
    0x168c: v168c(0x2) = CONST 
    0x168e: v168e(0x10000000000000000000000000000000000000000) = EXP v168c(0x2), v168a(0xa0)
    0x168f: v168f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v168e(0x10000000000000000000000000000000000000000), v1688(0x1)
    0x1690: v1690 = AND v168f(0xffffffffffffffffffffffffffffffffffffffff), v1684
    0x1693: v1693(0x94412943) = CONST 
    0x1699: v1699(0x0) = CONST 
    0x169b: v169b(0x40) = CONST 
    0x169d: v169d = MLOAD v169b(0x40)
    0x169e: v169e(0x60) = CONST 
    0x16a0: v16a0 = ADD v169e(0x60), v169d
    0x16a1: MSTORE v16a0, v1699(0x0)
    0x16a2: v16a2(0x40) = CONST 
    0x16a4: v16a4 = MLOAD v16a2(0x40)
    0x16a5: v16a5(0xe0) = CONST 
    0x16a7: v16a7(0x2) = CONST 
    0x16a9: v16a9(0x100000000000000000000000000000000000000000000000000000000) = EXP v16a7(0x2), v16a5(0xe0)
    0x16aa: v16aa(0xffffffff) = CONST 
    0x16b0: v16b0(0x94412943) = AND v1693(0x94412943), v16aa(0xffffffff)
    0x16b1: v16b1(0x9441294300000000000000000000000000000000000000000000000000000000) = MUL v16b0(0x94412943), v16a9(0x100000000000000000000000000000000000000000000000000000000)
    0x16b3: MSTORE v16a4, v16b1(0x9441294300000000000000000000000000000000000000000000000000000000)
    0x16b4: v16b4(0x1) = CONST 
    0x16b6: v16b6(0xa0) = CONST 
    0x16b8: v16b8(0x2) = CONST 
    0x16ba: v16ba(0x10000000000000000000000000000000000000000) = EXP v16b8(0x2), v16b6(0xa0)
    0x16bb: v16bb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v16ba(0x10000000000000000000000000000000000000000), v16b4(0x1)
    0x16be: v16be = AND v1681, v16bb(0xffffffffffffffffffffffffffffffffffffffff)
    0x16bf: v16bf(0x4) = CONST 
    0x16c2: v16c2 = ADD v16a4, v16bf(0x4)
    0x16c3: MSTORE v16c2, v16be
    0x16c4: v16c4(0x24) = CONST 
    0x16c6: v16c6 = ADD v16c4(0x24), v16a4
    0x16c7: v16c7(0x60) = CONST 
    0x16c9: v16c9(0x40) = CONST 
    0x16cb: v16cb = MLOAD v16c9(0x40)
    0x16ce: v16ce = SUB v16c6, v16cb
    0x16d0: v16d0(0x0) = CONST 
    0x16d4: v16d4 = EXTCODESIZE v1690
    0x16d5: v16d5 = ISZERO v16d4
    0x16d6: v16d6 = ISZERO v16d5
    0x16d7: v16d7(0x16df) = CONST 
    0x16da: JUMPI v16d7(0x16df), v16d6

    Begin block 0x16db
    prev=[0x1679], succ=[]
    =================================
    0x16db: v16db(0x0) = CONST 
    0x16de: REVERT v16db(0x0), v16db(0x0)

    Begin block 0x16df
    prev=[0x1679], succ=[0x16ec, 0x16f0]
    =================================
    0x16e0: v16e0(0x2c6) = CONST 
    0x16e3: v16e3 = GAS 
    0x16e4: v16e4 = SUB v16e3, v16e0(0x2c6)
    0x16e5: v16e5 = CALL v16e4, v1690, v16d0(0x0), v16cb, v16ce, v16cb, v16c7(0x60)
    0x16e6: v16e6 = ISZERO v16e5
    0x16e7: v16e7 = ISZERO v16e6
    0x16e8: v16e8(0x16f0) = CONST 
    0x16eb: JUMPI v16e8(0x16f0), v16e7

    Begin block 0x16ec
    prev=[0x16df], succ=[]
    =================================
    0x16ec: v16ec(0x0) = CONST 
    0x16ef: REVERT v16ec(0x0), v16ec(0x0)

    Begin block 0x16f0
    prev=[0x16df], succ=[0x69d]
    =================================
    0x16f4: v16f4(0x40) = CONST 
    0x16f6: v16f6 = MLOAD v16f4(0x40)
    0x16f8: v16f8 = MLOAD v16f6
    0x16fa: v16fa(0x20) = CONST 
    0x16fc: v16fc = ADD v16fa(0x20), v16f6
    0x16fe: v16fe = MLOAD v16fc
    0x1700: v1700(0x20) = CONST 
    0x1702: v1702 = ADD v1700(0x20), v16fc
    0x1704: v1704 = MLOAD v1702
    0x1718: JUMP v693(0x69d)

    Begin block 0x69d
    prev=[0x16f0], succ=[0x6c1, 0x6c2]
    =================================
    0x69e: v69e(0x40) = CONST 
    0x6a0: v6a0 = MLOAD v69e(0x40)
    0x6a3: MSTORE v6a0, v16f8
    0x6a4: v6a4(0x1) = CONST 
    0x6a6: v6a6(0xa0) = CONST 
    0x6a8: v6a8(0x2) = CONST 
    0x6aa: v6aa(0x10000000000000000000000000000000000000000) = EXP v6a8(0x2), v6a6(0xa0)
    0x6ab: v6ab(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6aa(0x10000000000000000000000000000000000000000), v6a4(0x1)
    0x6ad: v6ad = AND v16fe, v6ab(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ae: v6ae(0x20) = CONST 
    0x6b1: v6b1 = ADD v6a0, v6ae(0x20)
    0x6b2: MSTORE v6b1, v6ad
    0x6b3: v6b3(0x40) = CONST 
    0x6b6: v6b6 = ADD v6a0, v6b3(0x40)
    0x6b8: v6b8(0x2) = CONST 
    0x6bb: v6bb = GT v1704, v6b8(0x2)
    0x6bc: v6bc = ISZERO v6bb
    0x6bd: v6bd(0x6c2) = CONST 
    0x6c0: JUMPI v6bd(0x6c2), v6bc

    Begin block 0x6c1
    prev=[0x69d], succ=[]
    =================================
    0x6c1: THROW 

    Begin block 0x6c2
    prev=[0x69d], succ=[]
    =================================
    0x6c3: v6c3(0xff) = CONST 
    0x6c5: v6c5 = AND v6c3(0xff), v1704
    0x6c7: MSTORE v6b6, v6c5
    0x6c8: v6c8(0x20) = CONST 
    0x6ca: v6ca = ADD v6c8(0x20), v6b6
    0x6cc: v6cc(0x1) = CONST 
    0x6ce: v6ce(0xa0) = CONST 
    0x6d0: v6d0(0x2) = CONST 
    0x6d2: v6d2(0x10000000000000000000000000000000000000000) = EXP v6d0(0x2), v6ce(0xa0)
    0x6d3: v6d3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6d2(0x10000000000000000000000000000000000000000), v6cc(0x1)
    0x6d4: v6d4 = AND v6d3(0xffffffffffffffffffffffffffffffffffffffff), v1681
    0x6d5: v6d5(0x1) = CONST 
    0x6d7: v6d7(0xa0) = CONST 
    0x6d9: v6d9(0x2) = CONST 
    0x6db: v6db(0x10000000000000000000000000000000000000000) = EXP v6d9(0x2), v6d7(0xa0)
    0x6dc: v6dc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6db(0x10000000000000000000000000000000000000000), v6d5(0x1)
    0x6dd: v6dd = AND v6dc(0xffffffffffffffffffffffffffffffffffffffff), v6d4
    0x6df: MSTORE v6ca, v6dd
    0x6e0: v6e0(0x20) = CONST 
    0x6e2: v6e2 = ADD v6e0(0x20), v6ca
    0x6e9: v6e9(0x40) = CONST 
    0x6eb: v6eb = MLOAD v6e9(0x40)
    0x6ee: v6ee = SUB v6e2, v6eb
    0x6f0: RETURN v6eb, v6ee

}

function rejectPauseChange(bool)() public {
    Begin block 0x6f1
    prev=[], succ=[0x6f8, 0x6fc]
    =================================
    0x6f2: v6f2 = CALLVALUE 
    0x6f3: v6f3 = ISZERO v6f2
    0x6f4: v6f4(0x6fc) = CONST 
    0x6f7: JUMPI v6f4(0x6fc), v6f3

    Begin block 0x6f8
    prev=[0x6f1], succ=[]
    =================================
    0x6f8: v6f8(0x0) = CONST 
    0x6fb: REVERT v6f8(0x0), v6f8(0x0)

    Begin block 0x6fc
    prev=[0x6f1], succ=[0x1719]
    =================================
    0x6fd: v6fd(0x1956c) = CONST 
    0x700: v700(0x4) = CONST 
    0x702: v702 = CALLDATALOAD v700(0x4)
    0x703: v703 = ISZERO v702
    0x704: v704 = ISZERO v703
    0x705: v705(0x1719) = CONST 
    0x708: JUMP v705(0x1719)

    Begin block 0x1719
    prev=[0x6fc], succ=[0x173c, 0x1740]
    =================================
    0x171a: v171a(0x1) = CONST 
    0x171c: v171c(0xa0) = CONST 
    0x171e: v171e(0x2) = CONST 
    0x1720: v1720(0x10000000000000000000000000000000000000000) = EXP v171e(0x2), v171c(0xa0)
    0x1721: v1721(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1720(0x10000000000000000000000000000000000000000), v171a(0x1)
    0x1722: v1722 = CALLER 
    0x1723: v1723 = AND v1722, v1721(0xffffffffffffffffffffffffffffffffffffffff)
    0x1724: v1724(0x0) = CONST 
    0x1728: MSTORE v1724(0x0), v1723
    0x1729: v1729(0x7) = CONST 
    0x172b: v172b(0x20) = CONST 
    0x172d: MSTORE v172b(0x20), v1729(0x7)
    0x172e: v172e(0x40) = CONST 
    0x1731: v1731 = SHA3 v1724(0x0), v172e(0x40)
    0x1732: v1732 = SLOAD v1731
    0x1733: v1733(0xff) = CONST 
    0x1735: v1735 = AND v1733(0xff), v1732
    0x1736: v1736 = ISZERO v1735
    0x1737: v1737 = ISZERO v1736
    0x1738: v1738(0x1740) = CONST 
    0x173b: JUMPI v1738(0x1740), v1737

    Begin block 0x173c
    prev=[0x1719], succ=[]
    =================================
    0x173c: v173c(0x0) = CONST 
    0x173f: REVERT v173c(0x0), v173c(0x0)

    Begin block 0x1740
    prev=[0x1719], succ=[0x1752, 0x1756]
    =================================
    0x1741: v1741(0x8) = CONST 
    0x1743: v1743 = SLOAD v1741(0x8)
    0x1745: v1745 = ISZERO v704
    0x1747: v1747(0xff) = CONST 
    0x1749: v1749 = AND v1747(0xff), v1743
    0x174a: v174a = ISZERO v1749
    0x174b: v174b = ISZERO v174a
    0x174d: v174d = EQ v1745, v174b
    0x174e: v174e(0x1756) = CONST 
    0x1751: JUMPI v174e(0x1756), v174d

    Begin block 0x1752
    prev=[0x1740], succ=[]
    =================================
    0x1752: v1752(0x0) = CONST 
    0x1755: REVERT v1752(0x0), v1752(0x0)

    Begin block 0x1756
    prev=[0x1740], succ=[0x1956c]
    =================================
    0x1759: v1759(0x8) = CONST 
    0x175c: v175c = SLOAD v1759(0x8)
    0x175d: v175d(0xffffffffffffffffffffffffffffffffffffffff00) = CONST 
    0x1773: v1773(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff) = NOT v175d(0xffffffffffffffffffffffffffffffffffffffff00)
    0x1774: v1774 = AND v1773(0xffffffffffffffffffffff0000000000000000000000000000000000000000ff), v175c
    0x1776: SSTORE v1759(0x8), v1774
    0x1777: JUMP v6fd(0x1956c)

    Begin block 0x1956c
    prev=[0x1756], succ=[]
    =================================
    0x1956d: STOP 

}

function 0x709(v709arg0, v709arg1) private {
    Begin block 0x709
    prev=[], succ=[0x778, 0x77c]
    =================================
    0x70a: v70a(0x0) = CONST 
    0x70d: v70d(0x0) = CONST 
    0x710: v710(0x0) = CONST 
    0x713: v713(0x0) = CONST 
    0x716: v716(0x0) = CONST 
    0x719: v719(0xa) = CONST 
    0x71b: v71b(0x0) = CONST 
    0x71e: v71e = SLOAD v719(0xa)
    0x720: v720(0x100) = CONST 
    0x723: v723(0x1) = EXP v720(0x100), v71b(0x0)
    0x725: v725 = DIV v71e, v723(0x1)
    0x726: v726(0x1) = CONST 
    0x728: v728(0xa0) = CONST 
    0x72a: v72a(0x2) = CONST 
    0x72c: v72c(0x10000000000000000000000000000000000000000) = EXP v72a(0x2), v728(0xa0)
    0x72d: v72d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v72c(0x10000000000000000000000000000000000000000), v726(0x1)
    0x72e: v72e = AND v72d(0xffffffffffffffffffffffffffffffffffffffff), v725
    0x72f: v72f(0x1) = CONST 
    0x731: v731(0xa0) = CONST 
    0x733: v733(0x2) = CONST 
    0x735: v735(0x10000000000000000000000000000000000000000) = EXP v733(0x2), v731(0xa0)
    0x736: v736(0xffffffffffffffffffffffffffffffffffffffff) = SUB v735(0x10000000000000000000000000000000000000000), v72f(0x1)
    0x737: v737 = AND v736(0xffffffffffffffffffffffffffffffffffffffff), v72e
    0x738: v738(0x4f22bcf8) = CONST 
    0x73e: v73e(0x0) = CONST 
    0x740: v740(0x40) = CONST 
    0x742: v742 = MLOAD v740(0x40)
    0x743: v743(0x20) = CONST 
    0x745: v745 = ADD v743(0x20), v742
    0x746: MSTORE v745, v73e(0x0)
    0x747: v747(0x40) = CONST 
    0x749: v749 = MLOAD v747(0x40)
    0x74a: v74a(0xe0) = CONST 
    0x74c: v74c(0x2) = CONST 
    0x74e: v74e(0x100000000000000000000000000000000000000000000000000000000) = EXP v74c(0x2), v74a(0xe0)
    0x74f: v74f(0xffffffff) = CONST 
    0x755: v755(0x4f22bcf8) = AND v738(0x4f22bcf8), v74f(0xffffffff)
    0x756: v756(0x4f22bcf800000000000000000000000000000000000000000000000000000000) = MUL v755(0x4f22bcf8), v74e(0x100000000000000000000000000000000000000000000000000000000)
    0x758: MSTORE v749, v756(0x4f22bcf800000000000000000000000000000000000000000000000000000000)
    0x759: v759(0x4) = CONST 
    0x75c: v75c = ADD v749, v759(0x4)
    0x760: MSTORE v75c, v709arg0
    0x761: v761(0x24) = CONST 
    0x763: v763 = ADD v761(0x24), v749
    0x764: v764(0x20) = CONST 
    0x766: v766(0x40) = CONST 
    0x768: v768 = MLOAD v766(0x40)
    0x76b: v76b = SUB v763, v768
    0x76d: v76d(0x0) = CONST 
    0x771: v771 = EXTCODESIZE v737
    0x772: v772 = ISZERO v771
    0x773: v773 = ISZERO v772
    0x774: v774(0x77c) = CONST 
    0x777: JUMPI v774(0x77c), v773

    Begin block 0x778
    prev=[0x709], succ=[]
    =================================
    0x778: v778(0x0) = CONST 
    0x77b: REVERT v778(0x0), v778(0x0)

    Begin block 0x77c
    prev=[0x709], succ=[0x789, 0x78d]
    =================================
    0x77d: v77d(0x2c6) = CONST 
    0x780: v780 = GAS 
    0x781: v781 = SUB v780, v77d(0x2c6)
    0x782: v782 = CALL v781, v737, v76d(0x0), v768, v76b, v768, v764(0x20)
    0x783: v783 = ISZERO v782
    0x784: v784 = ISZERO v783
    0x785: v785(0x78d) = CONST 
    0x788: JUMPI v785(0x78d), v784

    Begin block 0x789
    prev=[0x77c], succ=[]
    =================================
    0x789: v789(0x0) = CONST 
    0x78c: REVERT v789(0x0), v789(0x0)

    Begin block 0x78d
    prev=[0x77c], succ=[0x7ef, 0x7f30x709]
    =================================
    0x791: v791(0x40) = CONST 
    0x793: v793 = MLOAD v791(0x40)
    0x795: v795 = MLOAD v793
    0x796: v796(0xa) = CONST 
    0x798: v798 = SLOAD v796(0xa)
    0x79c: v79c(0x1) = CONST 
    0x79e: v79e(0xa0) = CONST 
    0x7a0: v7a0(0x2) = CONST 
    0x7a2: v7a2(0x10000000000000000000000000000000000000000) = EXP v7a0(0x2), v79e(0xa0)
    0x7a3: v7a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7a2(0x10000000000000000000000000000000000000000), v79c(0x1)
    0x7a4: v7a4 = AND v7a3(0xffffffffffffffffffffffffffffffffffffffff), v798
    0x7a7: v7a7(0xa4f82f27) = CONST 
    0x7ad: v7ad(0x0) = CONST 
    0x7af: v7af(0x40) = CONST 
    0x7b1: v7b1 = MLOAD v7af(0x40)
    0x7b2: v7b2(0x80) = CONST 
    0x7b4: v7b4 = ADD v7b2(0x80), v7b1
    0x7b5: MSTORE v7b4, v7ad(0x0)
    0x7b6: v7b6(0x40) = CONST 
    0x7b8: v7b8 = MLOAD v7b6(0x40)
    0x7b9: v7b9(0xe0) = CONST 
    0x7bb: v7bb(0x2) = CONST 
    0x7bd: v7bd(0x100000000000000000000000000000000000000000000000000000000) = EXP v7bb(0x2), v7b9(0xe0)
    0x7be: v7be(0xffffffff) = CONST 
    0x7c4: v7c4(0xa4f82f27) = AND v7a7(0xa4f82f27), v7be(0xffffffff)
    0x7c5: v7c5(0xa4f82f2700000000000000000000000000000000000000000000000000000000) = MUL v7c4(0xa4f82f27), v7bd(0x100000000000000000000000000000000000000000000000000000000)
    0x7c7: MSTORE v7b8, v7c5(0xa4f82f2700000000000000000000000000000000000000000000000000000000)
    0x7c8: v7c8(0x1) = CONST 
    0x7ca: v7ca(0xa0) = CONST 
    0x7cc: v7cc(0x2) = CONST 
    0x7ce: v7ce(0x10000000000000000000000000000000000000000) = EXP v7cc(0x2), v7ca(0xa0)
    0x7cf: v7cf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7ce(0x10000000000000000000000000000000000000000), v7c8(0x1)
    0x7d2: v7d2 = AND v795, v7cf(0xffffffffffffffffffffffffffffffffffffffff)
    0x7d3: v7d3(0x4) = CONST 
    0x7d6: v7d6 = ADD v7b8, v7d3(0x4)
    0x7d7: MSTORE v7d6, v7d2
    0x7d8: v7d8(0x24) = CONST 
    0x7da: v7da = ADD v7d8(0x24), v7b8
    0x7db: v7db(0x80) = CONST 
    0x7dd: v7dd(0x40) = CONST 
    0x7df: v7df = MLOAD v7dd(0x40)
    0x7e2: v7e2 = SUB v7da, v7df
    0x7e4: v7e4(0x0) = CONST 
    0x7e8: v7e8 = EXTCODESIZE v7a4
    0x7e9: v7e9 = ISZERO v7e8
    0x7ea: v7ea = ISZERO v7e9
    0x7eb: v7eb(0x7f3) = CONST 
    0x7ee: JUMPI v7eb(0x7f3), v7ea

    Begin block 0x7ef
    prev=[0x78d], succ=[]
    =================================
    0x7ef: v7ef(0x0) = CONST 
    0x7f2: REVERT v7ef(0x0), v7ef(0x0)

    Begin block 0x7f30x709
    prev=[0x78d], succ=[0x8000x709, 0x8040x709]
    =================================
    0x7f40x709: v7097f4(0x2c6) = CONST 
    0x7f70x709: v7097f7 = GAS 
    0x7f80x709: v7097f8 = SUB v7097f7, v7097f4(0x2c6)
    0x7f90x709: v7097f9 = CALL v7097f8, v7a4, v7e4(0x0), v7df, v7e2, v7df, v7db(0x80)
    0x7fa0x709: v7097fa = ISZERO v7097f9
    0x7fb0x709: v7097fb = ISZERO v7097fa
    0x7fc0x709: v7097fc(0x804) = CONST 
    0x7ff0x709: JUMPI v7097fc(0x804), v7097fb

    Begin block 0x8000x709
    prev=[0x7f30x709], succ=[]
    =================================
    0x8000x709: v709800(0x0) = CONST 
    0x8030x709: REVERT v709800(0x0), v709800(0x0)

    Begin block 0x8040x709
    prev=[0x7f30x709], succ=[]
    =================================
    0x8080x709: v709808(0x40) = CONST 
    0x80a0x709: v70980a = MLOAD v709808(0x40)
    0x80c0x709: v70980c = MLOAD v70980a
    0x80e0x709: v70980e(0x20) = CONST 
    0x8100x709: v709810 = ADD v70980e(0x20), v70980a
    0x8120x709: v709812 = MLOAD v709810
    0x8140x709: v709814(0x20) = CONST 
    0x8160x709: v709816 = ADD v709814(0x20), v709810
    0x8180x709: v709818 = MLOAD v709816
    0x81a0x709: v70981a(0x20) = CONST 
    0x81c0x709: v70981c = ADD v70981a(0x20), v709816
    0x81e0x709: v70981e = MLOAD v70981c
    0x8360x709: RETURNPRIVATE v709arg1, v795, v70981e, v709818, v709812, v70980c

}

function 0x8ee(v8eearg0) private {
    Begin block 0x8ee
    prev=[], succ=[0x934, 0x9380x8ee]
    =================================
    0x8ef: v8ef(0xa) = CONST 
    0x8f1: v8f1 = SLOAD v8ef(0xa)
    0x8f2: v8f2(0x0) = CONST 
    0x8f5: v8f5(0x1) = CONST 
    0x8f7: v8f7(0xa0) = CONST 
    0x8f9: v8f9(0x2) = CONST 
    0x8fb: v8fb(0x10000000000000000000000000000000000000000) = EXP v8f9(0x2), v8f7(0xa0)
    0x8fc: v8fc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8fb(0x10000000000000000000000000000000000000000), v8f5(0x1)
    0x8fd: v8fd = AND v8fc(0xffffffffffffffffffffffffffffffffffffffff), v8f1
    0x8fe: v8fe(0x6db66268) = CONST 
    0x904: v904(0x40) = CONST 
    0x906: v906 = MLOAD v904(0x40)
    0x907: v907(0x20) = CONST 
    0x909: v909 = ADD v907(0x20), v906
    0x90a: MSTORE v909, v8f2(0x0)
    0x90b: v90b(0x40) = CONST 
    0x90d: v90d = MLOAD v90b(0x40)
    0x90f: v90f(0xffffffff) = CONST 
    0x914: v914(0x6db66268) = AND v90f(0xffffffff), v8fe(0x6db66268)
    0x915: v915(0xe0) = CONST 
    0x917: v917(0x2) = CONST 
    0x919: v919(0x100000000000000000000000000000000000000000000000000000000) = EXP v917(0x2), v915(0xe0)
    0x91a: v91a(0x6db6626800000000000000000000000000000000000000000000000000000000) = MUL v919(0x100000000000000000000000000000000000000000000000000000000), v914(0x6db66268)
    0x91c: MSTORE v90d, v91a(0x6db6626800000000000000000000000000000000000000000000000000000000)
    0x91d: v91d(0x4) = CONST 
    0x91f: v91f = ADD v91d(0x4), v90d
    0x920: v920(0x20) = CONST 
    0x922: v922(0x40) = CONST 
    0x924: v924 = MLOAD v922(0x40)
    0x927: v927 = SUB v91f, v924
    0x929: v929(0x0) = CONST 
    0x92d: v92d = EXTCODESIZE v8fd
    0x92e: v92e = ISZERO v92d
    0x92f: v92f = ISZERO v92e
    0x930: v930(0x938) = CONST 
    0x933: JUMPI v930(0x938), v92f

    Begin block 0x934
    prev=[0x8ee], succ=[]
    =================================
    0x934: v934(0x0) = CONST 
    0x937: REVERT v934(0x0), v934(0x0)

    Begin block 0x9380x8ee
    prev=[0x8ee], succ=[0x9490x8ee, 0x9450x8ee]
    =================================
    0x9390x8ee: v8ee939(0x2c6) = CONST 
    0x93c0x8ee: v8ee93c = GAS 
    0x93d0x8ee: v8ee93d = SUB v8ee93c, v8ee939(0x2c6)
    0x93e0x8ee: v8ee93e = CALL v8ee93d, v8fd, v929(0x0), v924, v927, v924, v920(0x20)
    0x93f0x8ee: v8ee93f = ISZERO v8ee93e
    0x9400x8ee: v8ee940 = ISZERO v8ee93f
    0x9410x8ee: v8ee941(0x949) = CONST 
    0x9440x8ee: JUMPI v8ee941(0x949), v8ee940

    Begin block 0x9490x8ee
    prev=[0x9380x8ee], succ=[]
    =================================
    0x94d0x8ee: v8ee94d(0x40) = CONST 
    0x94f0x8ee: v8ee94f = MLOAD v8ee94d(0x40)
    0x9510x8ee: v8ee951 = MLOAD v8ee94f
    0x9560x8ee: RETURNPRIVATE v8eearg0, v8ee951

    Begin block 0x9450x8ee
    prev=[0x9380x8ee], succ=[]
    =================================
    0x9450x8ee: v8ee945(0x0) = CONST 
    0x9480x8ee: REVERT v8ee945(0x0), v8ee945(0x0)

}

function 0xb57(vb57arg0, vb57arg1) private {
    Begin block 0xb57
    prev=[], succ=[0xb7a, 0xb7e]
    =================================
    0xb58: vb58(0x1) = CONST 
    0xb5a: vb5a(0xa0) = CONST 
    0xb5c: vb5c(0x2) = CONST 
    0xb5e: vb5e(0x10000000000000000000000000000000000000000) = EXP vb5c(0x2), vb5a(0xa0)
    0xb5f: vb5f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb5e(0x10000000000000000000000000000000000000000), vb58(0x1)
    0xb60: vb60 = CALLER 
    0xb61: vb61 = AND vb60, vb5f(0xffffffffffffffffffffffffffffffffffffffff)
    0xb62: vb62(0x0) = CONST 
    0xb66: MSTORE vb62(0x0), vb61
    0xb67: vb67(0x7) = CONST 
    0xb69: vb69(0x20) = CONST 
    0xb6b: MSTORE vb69(0x20), vb67(0x7)
    0xb6c: vb6c(0x40) = CONST 
    0xb6f: vb6f = SHA3 vb62(0x0), vb6c(0x40)
    0xb70: vb70 = SLOAD vb6f
    0xb71: vb71(0xff) = CONST 
    0xb73: vb73 = AND vb71(0xff), vb70
    0xb74: vb74 = ISZERO vb73
    0xb75: vb75 = ISZERO vb74
    0xb76: vb76(0xb7e) = CONST 
    0xb79: JUMPI vb76(0xb7e), vb75

    Begin block 0xb7a
    prev=[0xb57], succ=[]
    =================================
    0xb7a: vb7a(0x0) = CONST 
    0xb7d: REVERT vb7a(0x0), vb7a(0x0)

    Begin block 0xb7e
    prev=[0xb57], succ=[0xbdb, 0xbdf]
    =================================
    0xb7f: vb7f(0xb) = CONST 
    0xb81: vb81 = SLOAD vb7f(0xb)
    0xb82: vb82(0x1) = CONST 
    0xb84: vb84(0xa0) = CONST 
    0xb86: vb86(0x2) = CONST 
    0xb88: vb88(0x10000000000000000000000000000000000000000) = EXP vb86(0x2), vb84(0xa0)
    0xb89: vb89(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb88(0x10000000000000000000000000000000000000000), vb82(0x1)
    0xb8a: vb8a = AND vb89(0xffffffffffffffffffffffffffffffffffffffff), vb81
    0xb8b: vb8b(0x849a7337) = CONST 
    0xb90: vb90 = CALLER 
    0xb92: vb92(0x0) = CONST 
    0xb94: vb94(0x40) = CONST 
    0xb96: vb96 = MLOAD vb94(0x40)
    0xb97: vb97(0x20) = CONST 
    0xb99: vb99 = ADD vb97(0x20), vb96
    0xb9a: MSTORE vb99, vb92(0x0)
    0xb9b: vb9b(0x40) = CONST 
    0xb9d: vb9d = MLOAD vb9b(0x40)
    0xb9e: vb9e(0xe0) = CONST 
    0xba0: vba0(0x2) = CONST 
    0xba2: vba2(0x100000000000000000000000000000000000000000000000000000000) = EXP vba0(0x2), vb9e(0xe0)
    0xba3: vba3(0xffffffff) = CONST 
    0xba9: vba9(0x849a7337) = AND vb8b(0x849a7337), vba3(0xffffffff)
    0xbaa: vbaa(0x849a733700000000000000000000000000000000000000000000000000000000) = MUL vba9(0x849a7337), vba2(0x100000000000000000000000000000000000000000000000000000000)
    0xbac: MSTORE vb9d, vbaa(0x849a733700000000000000000000000000000000000000000000000000000000)
    0xbad: vbad(0x1) = CONST 
    0xbaf: vbaf(0xa0) = CONST 
    0xbb1: vbb1(0x2) = CONST 
    0xbb3: vbb3(0x10000000000000000000000000000000000000000) = EXP vbb1(0x2), vbaf(0xa0)
    0xbb4: vbb4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbb3(0x10000000000000000000000000000000000000000), vbad(0x1)
    0xbb7: vbb7 = AND vbb4(0xffffffffffffffffffffffffffffffffffffffff), vb90
    0xbb8: vbb8(0x4) = CONST 
    0xbbb: vbbb = ADD vb9d, vbb8(0x4)
    0xbbc: MSTORE vbbb, vbb7
    0xbbe: vbbe = AND vbb4(0xffffffffffffffffffffffffffffffffffffffff), vb57arg0
    0xbbf: vbbf(0x24) = CONST 
    0xbc2: vbc2 = ADD vb9d, vbbf(0x24)
    0xbc3: MSTORE vbc2, vbbe
    0xbc4: vbc4(0x44) = CONST 
    0xbc6: vbc6 = ADD vbc4(0x44), vb9d
    0xbc7: vbc7(0x20) = CONST 
    0xbc9: vbc9(0x40) = CONST 
    0xbcb: vbcb = MLOAD vbc9(0x40)
    0xbce: vbce = SUB vbc6, vbcb
    0xbd0: vbd0(0x0) = CONST 
    0xbd4: vbd4 = EXTCODESIZE vb8a
    0xbd5: vbd5 = ISZERO vbd4
    0xbd6: vbd6 = ISZERO vbd5
    0xbd7: vbd7(0xbdf) = CONST 
    0xbda: JUMPI vbd7(0xbdf), vbd6

    Begin block 0xbdb
    prev=[0xb7e], succ=[]
    =================================
    0xbdb: vbdb(0x0) = CONST 
    0xbde: REVERT vbdb(0x0), vbdb(0x0)

    Begin block 0xbdf
    prev=[0xb7e], succ=[0xbec, 0xbf0]
    =================================
    0xbe0: vbe0(0x2c6) = CONST 
    0xbe3: vbe3 = GAS 
    0xbe4: vbe4 = SUB vbe3, vbe0(0x2c6)
    0xbe5: vbe5 = CALL vbe4, vb8a, vbd0(0x0), vbcb, vbce, vbcb, vbc7(0x20)
    0xbe6: vbe6 = ISZERO vbe5
    0xbe7: vbe7 = ISZERO vbe6
    0xbe8: vbe8(0xbf0) = CONST 
    0xbeb: JUMPI vbe8(0xbf0), vbe7

    Begin block 0xbec
    prev=[0xbdf], succ=[]
    =================================
    0xbec: vbec(0x0) = CONST 
    0xbef: REVERT vbec(0x0), vbec(0x0)

    Begin block 0xbf0
    prev=[0xbdf], succ=[0xc06]
    =================================
    0xbf4: vbf4(0x40) = CONST 
    0xbf6: vbf6 = MLOAD vbf4(0x40)
    0xbf8: vbf8 = MLOAD vbf6
    0xbfd: vbfd(0xc06) = CONST 
    0xc02: vc02(0x178e) = CONST 
    0xc05: vc05_0 = CALLPRIVATE vc02(0x178e), vbf8, vb57arg0, vbfd(0xc06)

    Begin block 0xc06
    prev=[0xbf0], succ=[]
    =================================
    0xc0a: RETURNPRIVATE vb57arg1

}

function 0xc10(vc10arg0) private {
    Begin block 0xc10
    prev=[], succ=[0xc56, 0x9380xc10]
    =================================
    0xc11: vc11(0x9) = CONST 
    0xc13: vc13 = SLOAD vc11(0x9)
    0xc14: vc14(0x0) = CONST 
    0xc17: vc17(0x1) = CONST 
    0xc19: vc19(0xa0) = CONST 
    0xc1b: vc1b(0x2) = CONST 
    0xc1d: vc1d(0x10000000000000000000000000000000000000000) = EXP vc1b(0x2), vc19(0xa0)
    0xc1e: vc1e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc1d(0x10000000000000000000000000000000000000000), vc17(0x1)
    0xc1f: vc1f = AND vc1e(0xffffffffffffffffffffffffffffffffffffffff), vc13
    0xc20: vc20(0x6db66268) = CONST 
    0xc26: vc26(0x40) = CONST 
    0xc28: vc28 = MLOAD vc26(0x40)
    0xc29: vc29(0x20) = CONST 
    0xc2b: vc2b = ADD vc29(0x20), vc28
    0xc2c: MSTORE vc2b, vc14(0x0)
    0xc2d: vc2d(0x40) = CONST 
    0xc2f: vc2f = MLOAD vc2d(0x40)
    0xc31: vc31(0xffffffff) = CONST 
    0xc36: vc36(0x6db66268) = AND vc31(0xffffffff), vc20(0x6db66268)
    0xc37: vc37(0xe0) = CONST 
    0xc39: vc39(0x2) = CONST 
    0xc3b: vc3b(0x100000000000000000000000000000000000000000000000000000000) = EXP vc39(0x2), vc37(0xe0)
    0xc3c: vc3c(0x6db6626800000000000000000000000000000000000000000000000000000000) = MUL vc3b(0x100000000000000000000000000000000000000000000000000000000), vc36(0x6db66268)
    0xc3e: MSTORE vc2f, vc3c(0x6db6626800000000000000000000000000000000000000000000000000000000)
    0xc3f: vc3f(0x4) = CONST 
    0xc41: vc41 = ADD vc3f(0x4), vc2f
    0xc42: vc42(0x20) = CONST 
    0xc44: vc44(0x40) = CONST 
    0xc46: vc46 = MLOAD vc44(0x40)
    0xc49: vc49 = SUB vc41, vc46
    0xc4b: vc4b(0x0) = CONST 
    0xc4f: vc4f = EXTCODESIZE vc1f
    0xc50: vc50 = ISZERO vc4f
    0xc51: vc51 = ISZERO vc50
    0xc52: vc52(0x938) = CONST 
    0xc55: JUMPI vc52(0x938), vc51

    Begin block 0xc56
    prev=[0xc10], succ=[]
    =================================
    0xc56: vc56(0x0) = CONST 
    0xc59: REVERT vc56(0x0), vc56(0x0)

    Begin block 0x9380xc10
    prev=[0xc10], succ=[0x9490xc10, 0x9450xc10]
    =================================
    0x9390xc10: vc10939(0x2c6) = CONST 
    0x93c0xc10: vc1093c = GAS 
    0x93d0xc10: vc1093d = SUB vc1093c, vc10939(0x2c6)
    0x93e0xc10: vc1093e = CALL vc1093d, vc1f, vc4b(0x0), vc46, vc49, vc46, vc42(0x20)
    0x93f0xc10: vc1093f = ISZERO vc1093e
    0x9400xc10: vc10940 = ISZERO vc1093f
    0x9410xc10: vc10941(0x949) = CONST 
    0x9440xc10: JUMPI vc10941(0x949), vc10940

    Begin block 0x9490xc10
    prev=[0x9380xc10], succ=[]
    =================================
    0x94d0xc10: vc1094d(0x40) = CONST 
    0x94f0xc10: vc1094f = MLOAD vc1094d(0x40)
    0x9510xc10: vc10951 = MLOAD vc1094f
    0x9560xc10: RETURNPRIVATE vc10arg0, vc10951

    Begin block 0x9450xc10
    prev=[0x9380xc10], succ=[]
    =================================
    0x9450xc10: vc10945(0x0) = CONST 
    0x9480xc10: REVERT vc10945(0x0), vc10945(0x0)

}

function 0xc5a(vc5aarg0) private {
    Begin block 0xc5a
    prev=[], succ=[0xcb5, 0xcb9]
    =================================
    0xc5b: vc5b(0xa) = CONST 
    0xc5d: vc5d = SLOAD vc5b(0xa)
    0xc5e: vc5e(0xd4f) = CONST 
    0xc62: vc62 = CALLER 
    0xc64: vc64(0x1) = CONST 
    0xc66: vc66(0xa0) = CONST 
    0xc68: vc68(0x2) = CONST 
    0xc6a: vc6a(0x10000000000000000000000000000000000000000) = EXP vc68(0x2), vc66(0xa0)
    0xc6b: vc6b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc6a(0x10000000000000000000000000000000000000000), vc64(0x1)
    0xc6c: vc6c = AND vc6b(0xffffffffffffffffffffffffffffffffffffffff), vc5d
    0xc6d: vc6d(0xdf8de3e7) = CONST 
    0xc73: vc73(0x0) = CONST 
    0xc75: vc75(0x40) = CONST 
    0xc77: vc77 = MLOAD vc75(0x40)
    0xc78: vc78(0x20) = CONST 
    0xc7a: vc7a = ADD vc78(0x20), vc77
    0xc7b: MSTORE vc7a, vc73(0x0)
    0xc7c: vc7c(0x40) = CONST 
    0xc7e: vc7e = MLOAD vc7c(0x40)
    0xc7f: vc7f(0xe0) = CONST 
    0xc81: vc81(0x2) = CONST 
    0xc83: vc83(0x100000000000000000000000000000000000000000000000000000000) = EXP vc81(0x2), vc7f(0xe0)
    0xc84: vc84(0xffffffff) = CONST 
    0xc8a: vc8a(0xdf8de3e7) = AND vc6d(0xdf8de3e7), vc84(0xffffffff)
    0xc8b: vc8b(0xdf8de3e700000000000000000000000000000000000000000000000000000000) = MUL vc8a(0xdf8de3e7), vc83(0x100000000000000000000000000000000000000000000000000000000)
    0xc8d: MSTORE vc7e, vc8b(0xdf8de3e700000000000000000000000000000000000000000000000000000000)
    0xc8e: vc8e(0x1) = CONST 
    0xc90: vc90(0xa0) = CONST 
    0xc92: vc92(0x2) = CONST 
    0xc94: vc94(0x10000000000000000000000000000000000000000) = EXP vc92(0x2), vc90(0xa0)
    0xc95: vc95(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc94(0x10000000000000000000000000000000000000000), vc8e(0x1)
    0xc98: vc98 = AND vc62, vc95(0xffffffffffffffffffffffffffffffffffffffff)
    0xc99: vc99(0x4) = CONST 
    0xc9c: vc9c = ADD vc7e, vc99(0x4)
    0xc9d: MSTORE vc9c, vc98
    0xc9e: vc9e(0x24) = CONST 
    0xca0: vca0 = ADD vc9e(0x24), vc7e
    0xca1: vca1(0x20) = CONST 
    0xca3: vca3(0x40) = CONST 
    0xca5: vca5 = MLOAD vca3(0x40)
    0xca8: vca8 = SUB vca0, vca5
    0xcaa: vcaa(0x0) = CONST 
    0xcae: vcae = EXTCODESIZE vc6c
    0xcaf: vcaf = ISZERO vcae
    0xcb0: vcb0 = ISZERO vcaf
    0xcb1: vcb1(0xcb9) = CONST 
    0xcb4: JUMPI vcb1(0xcb9), vcb0

    Begin block 0xcb5
    prev=[0xc5a], succ=[]
    =================================
    0xcb5: vcb5(0x0) = CONST 
    0xcb8: REVERT vcb5(0x0), vcb5(0x0)

    Begin block 0xcb9
    prev=[0xc5a], succ=[0xcc6, 0xcca]
    =================================
    0xcba: vcba(0x2c6) = CONST 
    0xcbd: vcbd = GAS 
    0xcbe: vcbe = SUB vcbd, vcba(0x2c6)
    0xcbf: vcbf = CALL vcbe, vc6c, vcaa(0x0), vca5, vca8, vca5, vca1(0x20)
    0xcc0: vcc0 = ISZERO vcbf
    0xcc1: vcc1 = ISZERO vcc0
    0xcc2: vcc2(0xcca) = CONST 
    0xcc5: JUMPI vcc2(0xcca), vcc1

    Begin block 0xcc6
    prev=[0xcb9], succ=[]
    =================================
    0xcc6: vcc6(0x0) = CONST 
    0xcc9: REVERT vcc6(0x0), vcc6(0x0)

    Begin block 0xcca
    prev=[0xcb9], succ=[0xd2a, 0xd2e]
    =================================
    0xcce: vcce(0x40) = CONST 
    0xcd0: vcd0 = MLOAD vcce(0x40)
    0xcd2: vcd2 = MLOAD vcd0
    0xcd3: vcd3(0x9) = CONST 
    0xcd5: vcd5 = SLOAD vcd3(0x9)
    0xcd9: vcd9(0x1) = CONST 
    0xcdb: vcdb(0xa0) = CONST 
    0xcdd: vcdd(0x2) = CONST 
    0xcdf: vcdf(0x10000000000000000000000000000000000000000) = EXP vcdd(0x2), vcdb(0xa0)
    0xce0: vce0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vcdf(0x10000000000000000000000000000000000000000), vcd9(0x1)
    0xce1: vce1 = AND vce0(0xffffffffffffffffffffffffffffffffffffffff), vcd5
    0xce2: vce2(0xdf8de3e7) = CONST 
    0xce7: vce7 = CALLER 
    0xce8: vce8(0x0) = CONST 
    0xcea: vcea(0x40) = CONST 
    0xcec: vcec = MLOAD vcea(0x40)
    0xced: vced(0x20) = CONST 
    0xcef: vcef = ADD vced(0x20), vcec
    0xcf0: MSTORE vcef, vce8(0x0)
    0xcf1: vcf1(0x40) = CONST 
    0xcf3: vcf3 = MLOAD vcf1(0x40)
    0xcf4: vcf4(0xe0) = CONST 
    0xcf6: vcf6(0x2) = CONST 
    0xcf8: vcf8(0x100000000000000000000000000000000000000000000000000000000) = EXP vcf6(0x2), vcf4(0xe0)
    0xcf9: vcf9(0xffffffff) = CONST 
    0xcff: vcff(0xdf8de3e7) = AND vce2(0xdf8de3e7), vcf9(0xffffffff)
    0xd00: vd00(0xdf8de3e700000000000000000000000000000000000000000000000000000000) = MUL vcff(0xdf8de3e7), vcf8(0x100000000000000000000000000000000000000000000000000000000)
    0xd02: MSTORE vcf3, vd00(0xdf8de3e700000000000000000000000000000000000000000000000000000000)
    0xd03: vd03(0x1) = CONST 
    0xd05: vd05(0xa0) = CONST 
    0xd07: vd07(0x2) = CONST 
    0xd09: vd09(0x10000000000000000000000000000000000000000) = EXP vd07(0x2), vd05(0xa0)
    0xd0a: vd0a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd09(0x10000000000000000000000000000000000000000), vd03(0x1)
    0xd0d: vd0d = AND vce7, vd0a(0xffffffffffffffffffffffffffffffffffffffff)
    0xd0e: vd0e(0x4) = CONST 
    0xd11: vd11 = ADD vcf3, vd0e(0x4)
    0xd12: MSTORE vd11, vd0d
    0xd13: vd13(0x24) = CONST 
    0xd15: vd15 = ADD vd13(0x24), vcf3
    0xd16: vd16(0x20) = CONST 
    0xd18: vd18(0x40) = CONST 
    0xd1a: vd1a = MLOAD vd18(0x40)
    0xd1d: vd1d = SUB vd15, vd1a
    0xd1f: vd1f(0x0) = CONST 
    0xd23: vd23 = EXTCODESIZE vce1
    0xd24: vd24 = ISZERO vd23
    0xd25: vd25 = ISZERO vd24
    0xd26: vd26(0xd2e) = CONST 
    0xd29: JUMPI vd26(0xd2e), vd25

    Begin block 0xd2a
    prev=[0xcca], succ=[]
    =================================
    0xd2a: vd2a(0x0) = CONST 
    0xd2d: REVERT vd2a(0x0), vd2a(0x0)

    Begin block 0xd2e
    prev=[0xcca], succ=[0xd3b, 0xd3f]
    =================================
    0xd2f: vd2f(0x2c6) = CONST 
    0xd32: vd32 = GAS 
    0xd33: vd33 = SUB vd32, vd2f(0x2c6)
    0xd34: vd34 = CALL vd33, vce1, vd1f(0x0), vd1a, vd1d, vd1a, vd16(0x20)
    0xd35: vd35 = ISZERO vd34
    0xd36: vd36 = ISZERO vd35
    0xd37: vd37(0xd3f) = CONST 
    0xd3a: JUMPI vd37(0xd3f), vd36

    Begin block 0xd3b
    prev=[0xd2e], succ=[]
    =================================
    0xd3b: vd3b(0x0) = CONST 
    0xd3e: REVERT vd3b(0x0), vd3b(0x0)

    Begin block 0xd3f
    prev=[0xd2e], succ=[0x178e0xc5a]
    =================================
    0xd43: vd43(0x40) = CONST 
    0xd45: vd45 = MLOAD vd43(0x40)
    0xd47: vd47 = MLOAD vd45
    0xd4a: vd4a = ADD vd47, vcd2
    0xd4b: vd4b(0x178e) = CONST 
    0xd4e: JUMP vd4b(0x178e)

    Begin block 0x178e0xc5a
    prev=[0xd3f], succ=[0x17a30xc5a, 0x179f0xc5a]
    =================================
    0x178f0xc5a: vc5a178f(0x8) = CONST 
    0x17910xc5a: vc5a1791 = SLOAD vc5a178f(0x8)
    0x17920xc5a: vc5a1792(0x0) = CONST 
    0x17970xc5a: vc5a1797(0xff) = CONST 
    0x17990xc5a: vc5a1799 = AND vc5a1797(0xff), vc5a1791
    0x179a0xc5a: vc5a179a = ISZERO vc5a1799
    0x179b0xc5a: vc5a179b(0x17a3) = CONST 
    0x179e0xc5a: JUMPI vc5a179b(0x17a3), vc5a179a

    Begin block 0x17a30xc5a
    prev=[0x178e0xc5a], succ=[0x17c30xc5a]
    =================================
    0x17a40xc5a: vc5a17a4(0x6) = CONST 
    0x17a60xc5a: vc5a17a6 = SLOAD vc5a17a4(0x6)
    0x17a70xc5a: vc5a17a7(0x41ae9209d689ea12740c00) = CONST 
    0x17b40xc5a: vc5a17b4(0x17c3) = CONST 
    0x17b90xc5a: vc5a17b9(0xffffffff) = CONST 
    0x17be0xc5a: vc5a17be(0x1778) = CONST 
    0x17c10xc5a: vc5a17c1(0x1778) = AND vc5a17be(0x1778), vc5a17b9(0xffffffff)
    0x17c20xc5a: vc5a17c2_0 = CALLPRIVATE vc5a17c1(0x1778), vd4a, vc5a17a6, vc5a17b4(0x17c3)

    Begin block 0x17c30xc5a
    prev=[0x17a30xc5a], succ=[0x17df0xc5a, 0x17ca0xc5a]
    =================================
    0x17c40xc5a: vc5a17c4 = GT vc5a17c2_0, vc5a17a7(0x41ae9209d689ea12740c00)
    0x17c50xc5a: vc5a17c5 = ISZERO vc5a17c4
    0x17c60xc5a: vc5a17c6(0x17df) = CONST 
    0x17c90xc5a: JUMPI vc5a17c6(0x17df), vc5a17c5

    Begin block 0x17df0xc5a
    prev=[0x17c30xc5a], succ=[0x1c6d0xc5a]
    =================================
    0x17e00xc5a: vc5a17e0(0x1dedb) = CONST 
    0x17e50xc5a: vc5a17e5(0x1c6d) = CONST 
    0x17e80xc5a: JUMP vc5a17e5(0x1c6d)

    Begin block 0x1c6d0xc5a
    prev=[0x17df0xc5a], succ=[0x1c7a0xc5a]
    =================================
    0x1c6e0xc5a: vc5a1c6e(0x0) = CONST 
    0x1c710xc5a: vc5a1c71(0x0) = CONST 
    0x1c730xc5a: vc5a1c73(0x1c7a) = CONST 
    0x1c760xc5a: vc5a1c76(0x1dd8) = CONST 
    0x1c790xc5a: vc5a1c79_0 = CALLPRIVATE vc5a1c76(0x1dd8), vc5a1c73(0x1c7a)

    Begin block 0x1c7a0xc5a
    prev=[0x1c6d0xc5a], succ=[0x1cac0xc5a, 0x1d8f0xc5a]
    =================================
    0x1c7b0xc5a: vc5a1c7b(0x6) = CONST 
    0x1c7e0xc5a: vc5a1c7e = SLOAD vc5a1c7b(0x6)
    0x1c800xc5a: vc5a1c80 = ADD vd4a, vc5a1c7e
    0x1c820xc5a: SSTORE vc5a1c7b(0x6), vc5a1c80
    0x1c830xc5a: vc5a1c83(0x1) = CONST 
    0x1c850xc5a: vc5a1c85(0xa0) = CONST 
    0x1c870xc5a: vc5a1c87(0x2) = CONST 
    0x1c890xc5a: vc5a1c89(0x10000000000000000000000000000000000000000) = EXP vc5a1c87(0x2), vc5a1c85(0xa0)
    0x1c8a0xc5a: vc5a1c8a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc5a1c89(0x10000000000000000000000000000000000000000), vc5a1c83(0x1)
    0x1c8c0xc5a: vc5a1c8c = AND vc62, vc5a1c8a(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c8d0xc5a: vc5a1c8d(0x0) = CONST 
    0x1c910xc5a: MSTORE vc5a1c8d(0x0), vc5a1c8c
    0x1c920xc5a: vc5a1c92(0x4) = CONST 
    0x1c940xc5a: vc5a1c94(0x20) = CONST 
    0x1c960xc5a: MSTORE vc5a1c94(0x20), vc5a1c92(0x4)
    0x1c970xc5a: vc5a1c97(0x40) = CONST 
    0x1c9a0xc5a: vc5a1c9a = SHA3 vc5a1c8d(0x0), vc5a1c97(0x40)
    0x1c9c0xc5a: vc5a1c9c = SLOAD vc5a1c9a
    0x1c9e0xc5a: vc5a1c9e = ADD vd4a, vc5a1c9c
    0x1ca00xc5a: SSTORE vc5a1c9a, vc5a1c9e
    0x1ca20xc5a: vc5a1ca2 = EXTCODESIZE vc62
    0x1ca60xc5a: vc5a1ca6 = GT vc5a1ca2, vc5a1c8d(0x0)
    0x1ca70xc5a: vc5a1ca7 = ISZERO vc5a1ca6
    0x1ca80xc5a: vc5a1ca8(0x1d8f) = CONST 
    0x1cab0xc5a: JUMPI vc5a1ca8(0x1d8f), vc5a1ca7

    Begin block 0x1cac0xc5a
    prev=[0x1c7a0xc5a], succ=[0x1d150xc5a]
    =================================
    0x1cb00xc5a: vc5a1cb0(0x1) = CONST 
    0x1cb20xc5a: vc5a1cb2(0xa0) = CONST 
    0x1cb40xc5a: vc5a1cb4(0x2) = CONST 
    0x1cb60xc5a: vc5a1cb6(0x10000000000000000000000000000000000000000) = EXP vc5a1cb4(0x2), vc5a1cb2(0xa0)
    0x1cb70xc5a: vc5a1cb7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc5a1cb6(0x10000000000000000000000000000000000000000), vc5a1cb0(0x1)
    0x1cb80xc5a: vc5a1cb8 = AND vc5a1cb7(0xffffffffffffffffffffffffffffffffffffffff), vc62
    0x1cb90xc5a: vc5a1cb9(0xc0ee0b8a) = CONST 
    0x1cbe0xc5a: vc5a1cbe = CALLER 
    0x1cc10xc5a: vc5a1cc1(0x40) = CONST 
    0x1cc30xc5a: vc5a1cc3 = MLOAD vc5a1cc1(0x40)
    0x1cc50xc5a: vc5a1cc5(0xffffffff) = CONST 
    0x1cca0xc5a: vc5a1cca(0xc0ee0b8a) = AND vc5a1cc5(0xffffffff), vc5a1cb9(0xc0ee0b8a)
    0x1ccb0xc5a: vc5a1ccb(0xe0) = CONST 
    0x1ccd0xc5a: vc5a1ccd(0x2) = CONST 
    0x1ccf0xc5a: vc5a1ccf(0x100000000000000000000000000000000000000000000000000000000) = EXP vc5a1ccd(0x2), vc5a1ccb(0xe0)
    0x1cd00xc5a: vc5a1cd0(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000) = MUL vc5a1ccf(0x100000000000000000000000000000000000000000000000000000000), vc5a1cca(0xc0ee0b8a)
    0x1cd20xc5a: MSTORE vc5a1cc3, vc5a1cd0(0xc0ee0b8a00000000000000000000000000000000000000000000000000000000)
    0x1cd30xc5a: vc5a1cd3(0x4) = CONST 
    0x1cd50xc5a: vc5a1cd5 = ADD vc5a1cd3(0x4), vc5a1cc3
    0x1cd80xc5a: vc5a1cd8(0x1) = CONST 
    0x1cda0xc5a: vc5a1cda(0xa0) = CONST 
    0x1cdc0xc5a: vc5a1cdc(0x2) = CONST 
    0x1cde0xc5a: vc5a1cde(0x10000000000000000000000000000000000000000) = EXP vc5a1cdc(0x2), vc5a1cda(0xa0)
    0x1cdf0xc5a: vc5a1cdf(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc5a1cde(0x10000000000000000000000000000000000000000), vc5a1cd8(0x1)
    0x1ce00xc5a: vc5a1ce0 = AND vc5a1cdf(0xffffffffffffffffffffffffffffffffffffffff), vc5a1cbe
    0x1ce10xc5a: vc5a1ce1(0x1) = CONST 
    0x1ce30xc5a: vc5a1ce3(0xa0) = CONST 
    0x1ce50xc5a: vc5a1ce5(0x2) = CONST 
    0x1ce70xc5a: vc5a1ce7(0x10000000000000000000000000000000000000000) = EXP vc5a1ce5(0x2), vc5a1ce3(0xa0)
    0x1ce80xc5a: vc5a1ce8(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc5a1ce7(0x10000000000000000000000000000000000000000), vc5a1ce1(0x1)
    0x1ce90xc5a: vc5a1ce9 = AND vc5a1ce8(0xffffffffffffffffffffffffffffffffffffffff), vc5a1ce0
    0x1ceb0xc5a: MSTORE vc5a1cd5, vc5a1ce9
    0x1cec0xc5a: vc5a1cec(0x20) = CONST 
    0x1cee0xc5a: vc5a1cee = ADD vc5a1cec(0x20), vc5a1cd5
    0x1cf10xc5a: MSTORE vc5a1cee, vd4a
    0x1cf20xc5a: vc5a1cf2(0x20) = CONST 
    0x1cf40xc5a: vc5a1cf4 = ADD vc5a1cf2(0x20), vc5a1cee
    0x1cf60xc5a: vc5a1cf6(0x20) = CONST 
    0x1cf80xc5a: vc5a1cf8 = ADD vc5a1cf6(0x20), vc5a1cf4
    0x1cfb0xc5a: vc5a1cfb = SUB vc5a1cf8, vc5a1cd5
    0x1cfd0xc5a: MSTORE vc5a1cf4, vc5a1cfb
    0x1d010xc5a: vc5a1d01 = MLOAD vc5a1c79_0
    0x1d030xc5a: MSTORE vc5a1cf8, vc5a1d01
    0x1d040xc5a: vc5a1d04(0x20) = CONST 
    0x1d060xc5a: vc5a1d06 = ADD vc5a1d04(0x20), vc5a1cf8
    0x1d0a0xc5a: vc5a1d0a = MLOAD vc5a1c79_0
    0x1d0c0xc5a: vc5a1d0c(0x20) = CONST 
    0x1d0e0xc5a: vc5a1d0e = ADD vc5a1d0c(0x20), vc5a1c79_0
    0x1d130xc5a: vc5a1d13(0x0) = CONST 
    0xb43a0xc5a: vc5ab43a(0x1d15) = CONST 
    0xb45a0xc5a: JUMP vc5ab43a(0x1d15)

    Begin block 0x1d150xc5a
    prev=[0x1cac0xc5a, 0x1d1e0xc5a], succ=[0x1d1e0xc5a, 0x1d2d0xc5a]
    =================================
    0x1d150xc5a_0x0: v1d15c5a_0 = PHI vc5a1d13(0x0), vc5a1d28
    0x1d180xc5a: vc5a1d18 = LT v1d15c5a_0, vc5a1d0a
    0x1d190xc5a: vc5a1d19 = ISZERO vc5a1d18
    0x1d1a0xc5a: vc5a1d1a(0x1d2d) = CONST 
    0x1d1d0xc5a: JUMPI vc5a1d1a(0x1d2d), vc5a1d19

    Begin block 0x1d1e0xc5a
    prev=[0x1d150xc5a], succ=[0x1d150xc5a]
    =================================
    0x1d1e0xc5a_0x0: v1d1ec5a_0 = PHI vc5a1d13(0x0), vc5a1d28
    0x1d200xc5a: vc5a1d20 = ADD vc5a1d0e, v1d1ec5a_0
    0x1d210xc5a: vc5a1d21 = MLOAD vc5a1d20
    0x1d240xc5a: vc5a1d24 = ADD v1d1ec5a_0, vc5a1d06
    0x1d250xc5a: MSTORE vc5a1d24, vc5a1d21
    0x1d260xc5a: vc5a1d26(0x20) = CONST 
    0x1d280xc5a: vc5a1d28 = ADD vc5a1d26(0x20), v1d1ec5a_0
    0x1d290xc5a: vc5a1d29(0x1d15) = CONST 
    0x1d2c0xc5a: JUMP vc5a1d29(0x1d15)

    Begin block 0x1d2d0xc5a
    prev=[0x1d150xc5a], succ=[0x1d410xc5a, 0x1d5a0xc5a]
    =================================
    0x1d360xc5a: vc5a1d36 = ADD vc5a1d0a, vc5a1d06
    0x1d380xc5a: vc5a1d38(0x1f) = CONST 
    0x1d3a0xc5a: vc5a1d3a = AND vc5a1d38(0x1f), vc5a1d0a
    0x1d3c0xc5a: vc5a1d3c = ISZERO vc5a1d3a
    0x1d3d0xc5a: vc5a1d3d(0x1d5a) = CONST 
    0x1d400xc5a: JUMPI vc5a1d3d(0x1d5a), vc5a1d3c

    Begin block 0x1d410xc5a
    prev=[0x1d2d0xc5a], succ=[0x1d5a0xc5a]
    =================================
    0x1d430xc5a: vc5a1d43 = SUB vc5a1d36, vc5a1d3a
    0x1d450xc5a: vc5a1d45 = MLOAD vc5a1d43
    0x1d460xc5a: vc5a1d46(0x1) = CONST 
    0x1d490xc5a: vc5a1d49(0x20) = CONST 
    0x1d4b0xc5a: vc5a1d4b = SUB vc5a1d49(0x20), vc5a1d3a
    0x1d4c0xc5a: vc5a1d4c(0x100) = CONST 
    0x1d4f0xc5a: vc5a1d4f = EXP vc5a1d4c(0x100), vc5a1d4b
    0x1d500xc5a: vc5a1d50 = SUB vc5a1d4f, vc5a1d46(0x1)
    0x1d510xc5a: vc5a1d51 = NOT vc5a1d50
    0x1d520xc5a: vc5a1d52 = AND vc5a1d51, vc5a1d45
    0x1d540xc5a: MSTORE vc5a1d43, vc5a1d52
    0x1d550xc5a: vc5a1d55(0x20) = CONST 
    0x1d570xc5a: vc5a1d57 = ADD vc5a1d55(0x20), vc5a1d43
    0xbe3a0xc5a: vc5abe3a(0x1d5a) = CONST 
    0xbe5a0xc5a: JUMP vc5abe3a(0x1d5a)

    Begin block 0x1d5a0xc5a
    prev=[0x1d2d0xc5a, 0x1d410xc5a], succ=[0x1d7a0xc5a, 0x1d760xc5a]
    =================================
    0x1d5a0xc5a_0x1: v1d5ac5a_1 = PHI vc5a1d57, vc5a1d36
    0x1d620xc5a: vc5a1d62(0x0) = CONST 
    0x1d640xc5a: vc5a1d64(0x40) = CONST 
    0x1d660xc5a: vc5a1d66 = MLOAD vc5a1d64(0x40)
    0x1d690xc5a: vc5a1d69 = SUB v1d5ac5a_1, vc5a1d66
    0x1d6b0xc5a: vc5a1d6b(0x0) = CONST 
    0x1d6f0xc5a: vc5a1d6f = EXTCODESIZE vc5a1cb8
    0x1d700xc5a: vc5a1d70 = ISZERO vc5a1d6f
    0x1d710xc5a: vc5a1d71 = ISZERO vc5a1d70
    0x1d720xc5a: vc5a1d72(0x1d7a) = CONST 
    0x1d750xc5a: JUMPI vc5a1d72(0x1d7a), vc5a1d71

    Begin block 0x1d7a0xc5a
    prev=[0x1d5a0xc5a], succ=[0x1d8b0xc5a, 0x1d870xc5a]
    =================================
    0x1d7b0xc5a: vc5a1d7b(0x2c6) = CONST 
    0x1d7e0xc5a: vc5a1d7e = GAS 
    0x1d7f0xc5a: vc5a1d7f = SUB vc5a1d7e, vc5a1d7b(0x2c6)
    0x1d800xc5a: vc5a1d80 = CALL vc5a1d7f, vc5a1cb8, vc5a1d6b(0x0), vc5a1d66, vc5a1d69, vc5a1d66, vc5a1d62(0x0)
    0x1d810xc5a: vc5a1d81 = ISZERO vc5a1d80
    0x1d820xc5a: vc5a1d82 = ISZERO vc5a1d81
    0x1d830xc5a: vc5a1d83(0x1d8b) = CONST 
    0x1d860xc5a: JUMPI vc5a1d83(0x1d8b), vc5a1d82

    Begin block 0x1d8b0xc5a
    prev=[0x1d7a0xc5a], succ=[0x1d8f0xc5a]
    =================================
    0xc83a0xc5a: vc5ac83a(0x1d8f) = CONST 
    0xc85a0xc5a: JUMP vc5ac83a(0x1d8f)

    Begin block 0x1d8f0xc5a
    prev=[0x1c7a0xc5a, 0x1d8b0xc5a], succ=[0x1dedb0xc5a]
    =================================
    0x1d910xc5a: vc5a1d91(0x1) = CONST 
    0x1d930xc5a: vc5a1d93(0xa0) = CONST 
    0x1d950xc5a: vc5a1d95(0x2) = CONST 
    0x1d970xc5a: vc5a1d97(0x10000000000000000000000000000000000000000) = EXP vc5a1d95(0x2), vc5a1d93(0xa0)
    0x1d980xc5a: vc5a1d98(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc5a1d97(0x10000000000000000000000000000000000000000), vc5a1d91(0x1)
    0x1d990xc5a: vc5a1d99 = AND vc5a1d98(0xffffffffffffffffffffffffffffffffffffffff), vc62
    0x1d9a0xc5a: vc5a1d9a(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885) = CONST 
    0x1dbc0xc5a: vc5a1dbc(0x40) = CONST 
    0x1dbe0xc5a: vc5a1dbe = MLOAD vc5a1dbc(0x40)
    0x1dc10xc5a: MSTORE vc5a1dbe, vd4a
    0x1dc20xc5a: vc5a1dc2(0x20) = CONST 
    0x1dc40xc5a: vc5a1dc4 = ADD vc5a1dc2(0x20), vc5a1dbe
    0x1dc50xc5a: vc5a1dc5(0x40) = CONST 
    0x1dc70xc5a: vc5a1dc7 = MLOAD vc5a1dc5(0x40)
    0x1dca0xc5a: vc5a1dca = SUB vc5a1dc4, vc5a1dc7
    0x1dcc0xc5a: LOG2 vc5a1dc7, vc5a1dca, vc5a1d9a(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885), vc5a1d99
    0x1dce0xc5a: vc5a1dce(0x1) = CONST 
    0x1dd70xc5a: JUMP vc5a17e0(0x1dedb)

    Begin block 0x1dedb0xc5a
    prev=[0x1d8f0xc5a], succ=[0x228290xc5a]
    =================================
    0x227c30xc5a: vc5a227c3(0x22829) = CONST 
    0x227e30xc5a: JUMP vc5a227c3(0x22829)

    Begin block 0x228290xc5a
    prev=[0x1dedb0xc5a], succ=[0xd4f]
    =================================
    0x2282f0xc5a: JUMP vc5e(0xd4f)

    Begin block 0xd4f
    prev=[0x1deb50xc5a, 0x228290xc5a], succ=[]
    =================================
    0xd51: RETURNPRIVATE vc5aarg0

    Begin block 0x1d870xc5a
    prev=[0x1d7a0xc5a], succ=[]
    =================================
    0x1d870xc5a: vc5a1d87(0x0) = CONST 
    0x1d8a0xc5a: REVERT vc5a1d87(0x0), vc5a1d87(0x0)

    Begin block 0x1d760xc5a
    prev=[0x1d5a0xc5a], succ=[]
    =================================
    0x1d760xc5a: vc5a1d76(0x0) = CONST 
    0x1d790xc5a: REVERT vc5a1d76(0x0), vc5a1d76(0x0)

    Begin block 0x17ca0xc5a
    prev=[0x17c30xc5a], succ=[0x1deb50xc5a]
    =================================
    0x17ca0xc5a: vc5a17ca(0x8) = CONST 
    0x17cd0xc5a: vc5a17cd = SLOAD vc5a17ca(0x8)
    0x17ce0xc5a: vc5a17ce(0xff) = CONST 
    0x17d00xc5a: vc5a17d0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT vc5a17ce(0xff)
    0x17d10xc5a: vc5a17d1 = AND vc5a17d0(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), vc5a17cd
    0x17d20xc5a: vc5a17d2(0x1) = CONST 
    0x17d40xc5a: vc5a17d4 = OR vc5a17d2(0x1), vc5a17d1
    0x17d60xc5a: SSTORE vc5a17ca(0x8), vc5a17d4
    0x17d70xc5a: vc5a17d7(0x0) = CONST 
    0x17db0xc5a: vc5a17db(0x1deb5) = CONST 
    0x17de0xc5a: JUMP vc5a17db(0x1deb5)

    Begin block 0x1deb50xc5a
    prev=[0x17ca0xc5a], succ=[0xd4f]
    =================================
    0x1debb0xc5a: JUMP vc5e(0xd4f)

    Begin block 0x179f0xc5a
    prev=[0x178e0xc5a], succ=[]
    =================================
    0x179f0xc5a: vc5a179f(0x0) = CONST 
    0x17a20xc5a: REVERT vc5a179f(0x0), vc5a179f(0x0)

}

function 0xd52(vd52arg0, vd52arg1) private {
    Begin block 0xd52
    prev=[], succ=[0xd75, 0xd79]
    =================================
    0xd53: vd53(0x1) = CONST 
    0xd55: vd55(0xa0) = CONST 
    0xd57: vd57(0x2) = CONST 
    0xd59: vd59(0x10000000000000000000000000000000000000000) = EXP vd57(0x2), vd55(0xa0)
    0xd5a: vd5a(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd59(0x10000000000000000000000000000000000000000), vd53(0x1)
    0xd5b: vd5b = CALLER 
    0xd5c: vd5c = AND vd5b, vd5a(0xffffffffffffffffffffffffffffffffffffffff)
    0xd5d: vd5d(0x0) = CONST 
    0xd61: MSTORE vd5d(0x0), vd5c
    0xd62: vd62(0x7) = CONST 
    0xd64: vd64(0x20) = CONST 
    0xd66: MSTORE vd64(0x20), vd62(0x7)
    0xd67: vd67(0x40) = CONST 
    0xd6a: vd6a = SHA3 vd5d(0x0), vd67(0x40)
    0xd6b: vd6b = SLOAD vd6a
    0xd6c: vd6c(0xff) = CONST 
    0xd6e: vd6e = AND vd6c(0xff), vd6b
    0xd6f: vd6f = ISZERO vd6e
    0xd70: vd70 = ISZERO vd6f
    0xd71: vd71(0xd79) = CONST 
    0xd74: JUMPI vd71(0xd79), vd70

    Begin block 0xd75
    prev=[0xd52], succ=[]
    =================================
    0xd75: vd75(0x0) = CONST 
    0xd78: REVERT vd75(0x0), vd75(0x0)

    Begin block 0xd79
    prev=[0xd52], succ=[0xdc5, 0xdc90xd52]
    =================================
    0xd7a: vd7a(0xa) = CONST 
    0xd7c: vd7c = SLOAD vd7a(0xa)
    0xd7d: vd7d(0x1) = CONST 
    0xd7f: vd7f(0xa0) = CONST 
    0xd81: vd81(0x2) = CONST 
    0xd83: vd83(0x10000000000000000000000000000000000000000) = EXP vd81(0x2), vd7f(0xa0)
    0xd84: vd84(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd83(0x10000000000000000000000000000000000000000), vd7d(0x1)
    0xd85: vd85 = AND vd84(0xffffffffffffffffffffffffffffffffffffffff), vd7c
    0xd86: vd86(0xbd952178) = CONST 
    0xd8c: vd8c(0x40) = CONST 
    0xd8e: vd8e = MLOAD vd8c(0x40)
    0xd8f: vd8f(0xe0) = CONST 
    0xd91: vd91(0x2) = CONST 
    0xd93: vd93(0x100000000000000000000000000000000000000000000000000000000) = EXP vd91(0x2), vd8f(0xe0)
    0xd94: vd94(0xffffffff) = CONST 
    0xd9a: vd9a(0xbd952178) = AND vd86(0xbd952178), vd94(0xffffffff)
    0xd9b: vd9b(0xbd95217800000000000000000000000000000000000000000000000000000000) = MUL vd9a(0xbd952178), vd93(0x100000000000000000000000000000000000000000000000000000000)
    0xd9d: MSTORE vd8e, vd9b(0xbd95217800000000000000000000000000000000000000000000000000000000)
    0xd9e: vd9e(0x1) = CONST 
    0xda0: vda0(0xa0) = CONST 
    0xda2: vda2(0x2) = CONST 
    0xda4: vda4(0x10000000000000000000000000000000000000000) = EXP vda2(0x2), vda0(0xa0)
    0xda5: vda5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vda4(0x10000000000000000000000000000000000000000), vd9e(0x1)
    0xda8: vda8 = AND vd52arg0, vda5(0xffffffffffffffffffffffffffffffffffffffff)
    0xda9: vda9(0x4) = CONST 
    0xdac: vdac = ADD vd8e, vda9(0x4)
    0xdad: MSTORE vdac, vda8
    0xdae: vdae(0x24) = CONST 
    0xdb0: vdb0 = ADD vdae(0x24), vd8e
    0xdb1: vdb1(0x0) = CONST 
    0xdb3: vdb3(0x40) = CONST 
    0xdb5: vdb5 = MLOAD vdb3(0x40)
    0xdb8: vdb8 = SUB vdb0, vdb5
    0xdba: vdba(0x0) = CONST 
    0xdbe: vdbe = EXTCODESIZE vd85
    0xdbf: vdbf = ISZERO vdbe
    0xdc0: vdc0 = ISZERO vdbf
    0xdc1: vdc1(0xdc9) = CONST 
    0xdc4: JUMPI vdc1(0xdc9), vdc0

    Begin block 0xdc5
    prev=[0xd79], succ=[]
    =================================
    0xdc5: vdc5(0x0) = CONST 
    0xdc8: REVERT vdc5(0x0), vdc5(0x0)

    Begin block 0xdc90xd52
    prev=[0xd79], succ=[0xdda0xd52, 0xdd60xd52]
    =================================
    0xdca0xd52: vd52dca(0x2c6) = CONST 
    0xdcd0xd52: vd52dcd = GAS 
    0xdce0xd52: vd52dce = SUB vd52dcd, vd52dca(0x2c6)
    0xdcf0xd52: vd52dcf = CALL vd52dce, vd85, vdba(0x0), vdb5, vdb8, vdb5, vdb1(0x0)
    0xdd00xd52: vd52dd0 = ISZERO vd52dcf
    0xdd10xd52: vd52dd1 = ISZERO vd52dd0
    0xdd20xd52: vd52dd2(0xdda) = CONST 
    0xdd50xd52: JUMPI vd52dd2(0xdda), vd52dd1

    Begin block 0xdda0xd52
    prev=[0xdc90xd52], succ=[]
    =================================
    0xddf0xd52: RETURNPRIVATE vd52arg1

    Begin block 0xdd60xd52
    prev=[0xdc90xd52], succ=[]
    =================================
    0xdd60xd52: vd52dd6(0x0) = CONST 
    0xdd90xd52: REVERT vd52dd6(0x0), vd52dd6(0x0)

}

function 0xde0(vde0arg0) private {
    Begin block 0xde0
    prev=[], succ=[0xe26, 0x9380xde0]
    =================================
    0xde1: vde1(0xb) = CONST 
    0xde3: vde3 = SLOAD vde1(0xb)
    0xde4: vde4(0x0) = CONST 
    0xde7: vde7(0x1) = CONST 
    0xde9: vde9(0xa0) = CONST 
    0xdeb: vdeb(0x2) = CONST 
    0xded: vded(0x10000000000000000000000000000000000000000) = EXP vdeb(0x2), vde9(0xa0)
    0xdee: vdee(0xffffffffffffffffffffffffffffffffffffffff) = SUB vded(0x10000000000000000000000000000000000000000), vde7(0x1)
    0xdef: vdef = AND vdee(0xffffffffffffffffffffffffffffffffffffffff), vde3
    0xdf0: vdf0(0x78f8eea8) = CONST 
    0xdf6: vdf6(0x40) = CONST 
    0xdf8: vdf8 = MLOAD vdf6(0x40)
    0xdf9: vdf9(0x20) = CONST 
    0xdfb: vdfb = ADD vdf9(0x20), vdf8
    0xdfc: MSTORE vdfb, vde4(0x0)
    0xdfd: vdfd(0x40) = CONST 
    0xdff: vdff = MLOAD vdfd(0x40)
    0xe01: ve01(0xffffffff) = CONST 
    0xe06: ve06(0x78f8eea8) = AND ve01(0xffffffff), vdf0(0x78f8eea8)
    0xe07: ve07(0xe0) = CONST 
    0xe09: ve09(0x2) = CONST 
    0xe0b: ve0b(0x100000000000000000000000000000000000000000000000000000000) = EXP ve09(0x2), ve07(0xe0)
    0xe0c: ve0c(0x78f8eea800000000000000000000000000000000000000000000000000000000) = MUL ve0b(0x100000000000000000000000000000000000000000000000000000000), ve06(0x78f8eea8)
    0xe0e: MSTORE vdff, ve0c(0x78f8eea800000000000000000000000000000000000000000000000000000000)
    0xe0f: ve0f(0x4) = CONST 
    0xe11: ve11 = ADD ve0f(0x4), vdff
    0xe12: ve12(0x20) = CONST 
    0xe14: ve14(0x40) = CONST 
    0xe16: ve16 = MLOAD ve14(0x40)
    0xe19: ve19 = SUB ve11, ve16
    0xe1b: ve1b(0x0) = CONST 
    0xe1f: ve1f = EXTCODESIZE vdef
    0xe20: ve20 = ISZERO ve1f
    0xe21: ve21 = ISZERO ve20
    0xe22: ve22(0x938) = CONST 
    0xe25: JUMPI ve22(0x938), ve21

    Begin block 0xe26
    prev=[0xde0], succ=[]
    =================================
    0xe26: ve26(0x0) = CONST 
    0xe29: REVERT ve26(0x0), ve26(0x0)

    Begin block 0x9380xde0
    prev=[0xde0], succ=[0x9450xde0, 0x9490xde0]
    =================================
    0x9390xde0: vde0939(0x2c6) = CONST 
    0x93c0xde0: vde093c = GAS 
    0x93d0xde0: vde093d = SUB vde093c, vde0939(0x2c6)
    0x93e0xde0: vde093e = CALL vde093d, vdef, ve1b(0x0), ve16, ve19, ve16, ve12(0x20)
    0x93f0xde0: vde093f = ISZERO vde093e
    0x9400xde0: vde0940 = ISZERO vde093f
    0x9410xde0: vde0941(0x949) = CONST 
    0x9440xde0: JUMPI vde0941(0x949), vde0940

    Begin block 0x9450xde0
    prev=[0x9380xde0], succ=[]
    =================================
    0x9450xde0: vde0945(0x0) = CONST 
    0x9480xde0: REVERT vde0945(0x0), vde0945(0x0)

    Begin block 0x9490xde0
    prev=[0x9380xde0], succ=[]
    =================================
    0x94d0xde0: vde094d(0x40) = CONST 
    0x94f0xde0: vde094f = MLOAD vde094d(0x40)
    0x9510xde0: vde0951 = MLOAD vde094f
    0x9560xde0: RETURNPRIVATE vde0arg0, vde0951

}

function 0xe33(ve33arg0, ve33arg1, ve33arg2) private {
    Begin block 0xe33
    prev=[], succ=[0xe56, 0xe5a]
    =================================
    0xe34: ve34(0x1) = CONST 
    0xe36: ve36(0xa0) = CONST 
    0xe38: ve38(0x2) = CONST 
    0xe3a: ve3a(0x10000000000000000000000000000000000000000) = EXP ve38(0x2), ve36(0xa0)
    0xe3b: ve3b(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve3a(0x10000000000000000000000000000000000000000), ve34(0x1)
    0xe3c: ve3c = CALLER 
    0xe3d: ve3d = AND ve3c, ve3b(0xffffffffffffffffffffffffffffffffffffffff)
    0xe3e: ve3e(0x0) = CONST 
    0xe42: MSTORE ve3e(0x0), ve3d
    0xe43: ve43(0x7) = CONST 
    0xe45: ve45(0x20) = CONST 
    0xe47: MSTORE ve45(0x20), ve43(0x7)
    0xe48: ve48(0x40) = CONST 
    0xe4b: ve4b = SHA3 ve3e(0x0), ve48(0x40)
    0xe4c: ve4c = SLOAD ve4b
    0xe4d: ve4d(0xff) = CONST 
    0xe4f: ve4f = AND ve4d(0xff), ve4c
    0xe50: ve50 = ISZERO ve4f
    0xe51: ve51 = ISZERO ve50
    0xe52: ve52(0xe5a) = CONST 
    0xe55: JUMPI ve52(0xe5a), ve51

    Begin block 0xe56
    prev=[0xe33], succ=[]
    =================================
    0xe56: ve56(0x0) = CONST 
    0xe59: REVERT ve56(0x0), ve56(0x0)

    Begin block 0xe5a
    prev=[0xe33], succ=[0xe65, 0xe66]
    =================================
    0xe5b: ve5b(0x40) = CONST 
    0xe5d: ve5d = CALLDATASIZE 
    0xe5e: ve5e(0x44) = CONST 
    0xe60: ve60 = EQ ve5e(0x44), ve5d
    0xe61: ve61(0xe66) = CONST 
    0xe64: JUMPI ve61(0xe66), ve60

    Begin block 0xe65
    prev=[0xe5a], succ=[]
    =================================
    0xe65: THROW 

    Begin block 0xe66
    prev=[0xe5a], succ=[0xeb8, 0xebc0xe33]
    =================================
    0xe67: ve67(0xb) = CONST 
    0xe69: ve69 = SLOAD ve67(0xb)
    0xe6a: ve6a(0x1) = CONST 
    0xe6c: ve6c(0xa0) = CONST 
    0xe6e: ve6e(0x2) = CONST 
    0xe70: ve70(0x10000000000000000000000000000000000000000) = EXP ve6e(0x2), ve6c(0xa0)
    0xe71: ve71(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve70(0x10000000000000000000000000000000000000000), ve6a(0x1)
    0xe72: ve72 = AND ve71(0xffffffffffffffffffffffffffffffffffffffff), ve69
    0xe73: ve73(0x639bd0bf) = CONST 
    0xe7a: ve7a(0x40) = CONST 
    0xe7c: ve7c = MLOAD ve7a(0x40)
    0xe7d: ve7d(0xe0) = CONST 
    0xe7f: ve7f(0x2) = CONST 
    0xe81: ve81(0x100000000000000000000000000000000000000000000000000000000) = EXP ve7f(0x2), ve7d(0xe0)
    0xe82: ve82(0xffffffff) = CONST 
    0xe88: ve88(0x639bd0bf) = AND ve73(0x639bd0bf), ve82(0xffffffff)
    0xe89: ve89(0x639bd0bf00000000000000000000000000000000000000000000000000000000) = MUL ve88(0x639bd0bf), ve81(0x100000000000000000000000000000000000000000000000000000000)
    0xe8b: MSTORE ve7c, ve89(0x639bd0bf00000000000000000000000000000000000000000000000000000000)
    0xe8c: ve8c(0x1) = CONST 
    0xe8e: ve8e(0xa0) = CONST 
    0xe90: ve90(0x2) = CONST 
    0xe92: ve92(0x10000000000000000000000000000000000000000) = EXP ve90(0x2), ve8e(0xa0)
    0xe93: ve93(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve92(0x10000000000000000000000000000000000000000), ve8c(0x1)
    0xe96: ve96 = AND ve33arg1, ve93(0xffffffffffffffffffffffffffffffffffffffff)
    0xe97: ve97(0x4) = CONST 
    0xe9a: ve9a = ADD ve7c, ve97(0x4)
    0xe9b: MSTORE ve9a, ve96
    0xe9c: ve9c(0x24) = CONST 
    0xe9f: ve9f = ADD ve7c, ve9c(0x24)
    0xea0: MSTORE ve9f, ve33arg0
    0xea1: vea1(0x44) = CONST 
    0xea3: vea3 = ADD vea1(0x44), ve7c
    0xea4: vea4(0x0) = CONST 
    0xea6: vea6(0x40) = CONST 
    0xea8: vea8 = MLOAD vea6(0x40)
    0xeab: veab = SUB vea3, vea8
    0xead: vead(0x0) = CONST 
    0xeb1: veb1 = EXTCODESIZE ve72
    0xeb2: veb2 = ISZERO veb1
    0xeb3: veb3 = ISZERO veb2
    0xeb4: veb4(0xebc) = CONST 
    0xeb7: JUMPI veb4(0xebc), veb3

    Begin block 0xeb8
    prev=[0xe66], succ=[]
    =================================
    0xeb8: veb8(0x0) = CONST 
    0xebb: REVERT veb8(0x0), veb8(0x0)

    Begin block 0xebc0xe33
    prev=[0xe66], succ=[0xec90xe33, 0xecd0xe33]
    =================================
    0xebd0xe33: ve33ebd(0x2c6) = CONST 
    0xec00xe33: ve33ec0 = GAS 
    0xec10xe33: ve33ec1 = SUB ve33ec0, ve33ebd(0x2c6)
    0xec20xe33: ve33ec2 = CALL ve33ec1, ve72, vead(0x0), vea8, veab, vea8, vea4(0x0)
    0xec30xe33: ve33ec3 = ISZERO ve33ec2
    0xec40xe33: ve33ec4 = ISZERO ve33ec3
    0xec50xe33: ve33ec5(0xecd) = CONST 
    0xec80xe33: JUMPI ve33ec5(0xecd), ve33ec4

    Begin block 0xec90xe33
    prev=[0xebc0xe33], succ=[]
    =================================
    0xec90xe33: ve33ec9(0x0) = CONST 
    0xecc0xe33: REVERT ve33ec9(0x0), ve33ec9(0x0)

    Begin block 0xecd0xe33
    prev=[0xebc0xe33], succ=[]
    =================================
    0xed40xe33: RETURNPRIVATE ve33arg2

}

function 0xed5(ved5arg0, ved5arg1) private {
    Begin block 0xed5
    prev=[], succ=[0xef8, 0xefc]
    =================================
    0xed6: ved6(0x1) = CONST 
    0xed8: ved8(0xa0) = CONST 
    0xeda: veda(0x2) = CONST 
    0xedc: vedc(0x10000000000000000000000000000000000000000) = EXP veda(0x2), ved8(0xa0)
    0xedd: vedd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vedc(0x10000000000000000000000000000000000000000), ved6(0x1)
    0xede: vede = CALLER 
    0xedf: vedf = AND vede, vedd(0xffffffffffffffffffffffffffffffffffffffff)
    0xee0: vee0(0x0) = CONST 
    0xee4: MSTORE vee0(0x0), vedf
    0xee5: vee5(0x7) = CONST 
    0xee7: vee7(0x20) = CONST 
    0xee9: MSTORE vee7(0x20), vee5(0x7)
    0xeea: veea(0x40) = CONST 
    0xeed: veed = SHA3 vee0(0x0), veea(0x40)
    0xeee: veee = SLOAD veed
    0xeef: veef(0xff) = CONST 
    0xef1: vef1 = AND veef(0xff), veee
    0xef2: vef2 = ISZERO vef1
    0xef3: vef3 = ISZERO vef2
    0xef4: vef4(0xefc) = CONST 
    0xef7: JUMPI vef4(0xefc), vef3

    Begin block 0xef8
    prev=[0xed5], succ=[]
    =================================
    0xef8: vef8(0x0) = CONST 
    0xefb: REVERT vef8(0x0), vef8(0x0)

    Begin block 0xefc
    prev=[0xed5], succ=[0xf50, 0xdc90xed5]
    =================================
    0xefd: vefd(0x9) = CONST 
    0xeff: veff = SLOAD vefd(0x9)
    0xf00: vf00(0x1) = CONST 
    0xf02: vf02(0xa0) = CONST 
    0xf04: vf04(0x2) = CONST 
    0xf06: vf06(0x10000000000000000000000000000000000000000) = EXP vf04(0x2), vf02(0xa0)
    0xf07: vf07(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf06(0x10000000000000000000000000000000000000000), vf00(0x1)
    0xf08: vf08 = AND vf07(0xffffffffffffffffffffffffffffffffffffffff), veff
    0xf09: vf09(0x1a62c928) = CONST 
    0xf0e: vf0e = CALLER 
    0xf10: vf10(0x40) = CONST 
    0xf12: vf12 = MLOAD vf10(0x40)
    0xf13: vf13(0xe0) = CONST 
    0xf15: vf15(0x2) = CONST 
    0xf17: vf17(0x100000000000000000000000000000000000000000000000000000000) = EXP vf15(0x2), vf13(0xe0)
    0xf18: vf18(0xffffffff) = CONST 
    0xf1e: vf1e(0x1a62c928) = AND vf09(0x1a62c928), vf18(0xffffffff)
    0xf1f: vf1f(0x1a62c92800000000000000000000000000000000000000000000000000000000) = MUL vf1e(0x1a62c928), vf17(0x100000000000000000000000000000000000000000000000000000000)
    0xf21: MSTORE vf12, vf1f(0x1a62c92800000000000000000000000000000000000000000000000000000000)
    0xf22: vf22(0x1) = CONST 
    0xf24: vf24(0xa0) = CONST 
    0xf26: vf26(0x2) = CONST 
    0xf28: vf28(0x10000000000000000000000000000000000000000) = EXP vf26(0x2), vf24(0xa0)
    0xf29: vf29(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf28(0x10000000000000000000000000000000000000000), vf22(0x1)
    0xf2c: vf2c = AND vf29(0xffffffffffffffffffffffffffffffffffffffff), vf0e
    0xf2d: vf2d(0x4) = CONST 
    0xf30: vf30 = ADD vf12, vf2d(0x4)
    0xf31: MSTORE vf30, vf2c
    0xf33: vf33 = AND vf29(0xffffffffffffffffffffffffffffffffffffffff), ved5arg0
    0xf34: vf34(0x24) = CONST 
    0xf37: vf37 = ADD vf12, vf34(0x24)
    0xf38: MSTORE vf37, vf33
    0xf39: vf39(0x44) = CONST 
    0xf3b: vf3b = ADD vf39(0x44), vf12
    0xf3c: vf3c(0x0) = CONST 
    0xf3e: vf3e(0x40) = CONST 
    0xf40: vf40 = MLOAD vf3e(0x40)
    0xf43: vf43 = SUB vf3b, vf40
    0xf45: vf45(0x0) = CONST 
    0xf49: vf49 = EXTCODESIZE vf08
    0xf4a: vf4a = ISZERO vf49
    0xf4b: vf4b = ISZERO vf4a
    0xf4c: vf4c(0xdc9) = CONST 
    0xf4f: JUMPI vf4c(0xdc9), vf4b

    Begin block 0xf50
    prev=[0xefc], succ=[]
    =================================
    0xf50: vf50(0x0) = CONST 
    0xf53: REVERT vf50(0x0), vf50(0x0)

    Begin block 0xdc90xed5
    prev=[0xefc], succ=[0xdd60xed5, 0xdda0xed5]
    =================================
    0xdca0xed5: ved5dca(0x2c6) = CONST 
    0xdcd0xed5: ved5dcd = GAS 
    0xdce0xed5: ved5dce = SUB ved5dcd, ved5dca(0x2c6)
    0xdcf0xed5: ved5dcf = CALL ved5dce, vf08, vf45(0x0), vf40, vf43, vf40, vf3c(0x0)
    0xdd00xed5: ved5dd0 = ISZERO ved5dcf
    0xdd10xed5: ved5dd1 = ISZERO ved5dd0
    0xdd20xed5: ved5dd2(0xdda) = CONST 
    0xdd50xed5: JUMPI ved5dd2(0xdda), ved5dd1

    Begin block 0xdd60xed5
    prev=[0xdc90xed5], succ=[]
    =================================
    0xdd60xed5: ved5dd6(0x0) = CONST 
    0xdd90xed5: REVERT ved5dd6(0x0), ved5dd6(0x0)

    Begin block 0xdda0xed5
    prev=[0xdc90xed5], succ=[]
    =================================
    0xddf0xed5: RETURNPRIVATE ved5arg1

}

function 0xf66(vf66arg0, vf66arg1, vf66arg2) private {
    Begin block 0xf66
    prev=[], succ=[0xf89, 0xf8d]
    =================================
    0xf67: vf67(0x1) = CONST 
    0xf69: vf69(0xa0) = CONST 
    0xf6b: vf6b(0x2) = CONST 
    0xf6d: vf6d(0x10000000000000000000000000000000000000000) = EXP vf6b(0x2), vf69(0xa0)
    0xf6e: vf6e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf6d(0x10000000000000000000000000000000000000000), vf67(0x1)
    0xf6f: vf6f = CALLER 
    0xf70: vf70 = AND vf6f, vf6e(0xffffffffffffffffffffffffffffffffffffffff)
    0xf71: vf71(0x0) = CONST 
    0xf75: MSTORE vf71(0x0), vf70
    0xf76: vf76(0x7) = CONST 
    0xf78: vf78(0x20) = CONST 
    0xf7a: MSTORE vf78(0x20), vf76(0x7)
    0xf7b: vf7b(0x40) = CONST 
    0xf7e: vf7e = SHA3 vf71(0x0), vf7b(0x40)
    0xf7f: vf7f = SLOAD vf7e
    0xf80: vf80(0xff) = CONST 
    0xf82: vf82 = AND vf80(0xff), vf7f
    0xf83: vf83 = ISZERO vf82
    0xf84: vf84 = ISZERO vf83
    0xf85: vf85(0xf8d) = CONST 
    0xf88: JUMPI vf85(0xf8d), vf84

    Begin block 0xf89
    prev=[0xf66], succ=[]
    =================================
    0xf89: vf89(0x0) = CONST 
    0xf8c: REVERT vf89(0x0), vf89(0x0)

    Begin block 0xf8d
    prev=[0xf66], succ=[0xf98, 0xf99]
    =================================
    0xf8e: vf8e(0x40) = CONST 
    0xf90: vf90 = CALLDATASIZE 
    0xf91: vf91(0x44) = CONST 
    0xf93: vf93 = EQ vf91(0x44), vf90
    0xf94: vf94(0xf99) = CONST 
    0xf97: JUMPI vf94(0xf99), vf93

    Begin block 0xf98
    prev=[0xf8d], succ=[]
    =================================
    0xf98: THROW 

    Begin block 0xf99
    prev=[0xf8d], succ=[0xff8, 0xebc0xf66]
    =================================
    0xf9a: vf9a(0xa) = CONST 
    0xf9c: vf9c = SLOAD vf9a(0xa)
    0xf9d: vf9d(0x1) = CONST 
    0xf9f: vf9f(0xa0) = CONST 
    0xfa1: vfa1(0x2) = CONST 
    0xfa3: vfa3(0x10000000000000000000000000000000000000000) = EXP vfa1(0x2), vf9f(0xa0)
    0xfa4: vfa4(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfa3(0x10000000000000000000000000000000000000000), vf9d(0x1)
    0xfa5: vfa5 = AND vfa4(0xffffffffffffffffffffffffffffffffffffffff), vf9c
    0xfa6: vfa6(0x39b8e0ff) = CONST 
    0xfab: vfab = CALLER 
    0xfae: vfae(0x40) = CONST 
    0xfb0: vfb0 = MLOAD vfae(0x40)
    0xfb1: vfb1(0xe0) = CONST 
    0xfb3: vfb3(0x2) = CONST 
    0xfb5: vfb5(0x100000000000000000000000000000000000000000000000000000000) = EXP vfb3(0x2), vfb1(0xe0)
    0xfb6: vfb6(0xffffffff) = CONST 
    0xfbc: vfbc(0x39b8e0ff) = AND vfa6(0x39b8e0ff), vfb6(0xffffffff)
    0xfbd: vfbd(0x39b8e0ff00000000000000000000000000000000000000000000000000000000) = MUL vfbc(0x39b8e0ff), vfb5(0x100000000000000000000000000000000000000000000000000000000)
    0xfbf: MSTORE vfb0, vfbd(0x39b8e0ff00000000000000000000000000000000000000000000000000000000)
    0xfc0: vfc0(0x1) = CONST 
    0xfc2: vfc2(0xa0) = CONST 
    0xfc4: vfc4(0x2) = CONST 
    0xfc6: vfc6(0x10000000000000000000000000000000000000000) = EXP vfc4(0x2), vfc2(0xa0)
    0xfc7: vfc7(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfc6(0x10000000000000000000000000000000000000000), vfc0(0x1)
    0xfca: vfca = AND vfc7(0xffffffffffffffffffffffffffffffffffffffff), vfab
    0xfcb: vfcb(0x4) = CONST 
    0xfce: vfce = ADD vfb0, vfcb(0x4)
    0xfcf: MSTORE vfce, vfca
    0xfd3: vfd3 = AND vfc7(0xffffffffffffffffffffffffffffffffffffffff), vf66arg1
    0xfd4: vfd4(0x24) = CONST 
    0xfd7: vfd7 = ADD vfb0, vfd4(0x24)
    0xfd8: MSTORE vfd7, vfd3
    0xfd9: vfd9(0x44) = CONST 
    0xfdc: vfdc = ADD vfb0, vfd9(0x44)
    0xfe0: MSTORE vfdc, vf66arg0
    0xfe1: vfe1(0x64) = CONST 
    0xfe3: vfe3 = ADD vfe1(0x64), vfb0
    0xfe4: vfe4(0x0) = CONST 
    0xfe6: vfe6(0x40) = CONST 
    0xfe8: vfe8 = MLOAD vfe6(0x40)
    0xfeb: vfeb = SUB vfe3, vfe8
    0xfed: vfed(0x0) = CONST 
    0xff1: vff1 = EXTCODESIZE vfa5
    0xff2: vff2 = ISZERO vff1
    0xff3: vff3 = ISZERO vff2
    0xff4: vff4(0xebc) = CONST 
    0xff7: JUMPI vff4(0xebc), vff3

    Begin block 0xff8
    prev=[0xf99], succ=[]
    =================================
    0xff8: vff8(0x0) = CONST 
    0xffb: REVERT vff8(0x0), vff8(0x0)

    Begin block 0xebc0xf66
    prev=[0xf99], succ=[0xecd0xf66, 0xec90xf66]
    =================================
    0xebd0xf66: vf66ebd(0x2c6) = CONST 
    0xec00xf66: vf66ec0 = GAS 
    0xec10xf66: vf66ec1 = SUB vf66ec0, vf66ebd(0x2c6)
    0xec20xf66: vf66ec2 = CALL vf66ec1, vfa5, vfed(0x0), vfe8, vfeb, vfe8, vfe4(0x0)
    0xec30xf66: vf66ec3 = ISZERO vf66ec2
    0xec40xf66: vf66ec4 = ISZERO vf66ec3
    0xec50xf66: vf66ec5(0xecd) = CONST 
    0xec80xf66: JUMPI vf66ec5(0xecd), vf66ec4

    Begin block 0xecd0xf66
    prev=[0xebc0xf66], succ=[]
    =================================
    0xed40xf66: RETURNPRIVATE vf66arg2

    Begin block 0xec90xf66
    prev=[0xebc0xf66], succ=[]
    =================================
    0xec90xf66: vf66ec9(0x0) = CONST 
    0xecc0xf66: REVERT vf66ec9(0x0), vf66ec9(0x0)

}

