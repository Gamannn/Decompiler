// ---- Gigahorse recovered facts ----
// Contract: b05_contract_120
// Public functions (24):
//   acceptOwnership()  [0x79ba5097]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   approveAndCall(address,uint256,bytes)  [0xcae9ca51]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   dumpContractCode()  [0x15c19500]
//   fallback()  [0x00000000]
//   getEther(uint256)  [0xf04961ba]
//   getNextPriceAdjustmentTime()  [0x341776d9]
//   getPEG()  [0x9c1a71a]
//   getPoolBalances()  [0x52375bb1]
//   getPriceETH_USD()  [0xe1d1f81b]
//   inflateEtherPool()  [0xc8c8bb2a]
//   name()  [0x6fdde03]
//   newOwner()  [0xd4ee1d90]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferAnyERC20Token(address,uint256)  [0xdc39d06d]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
// Storage (11 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, type: string   [from StorageOffset_Type]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x4_0_0]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0xa, bytes 0-19, width 20 bytes (address-sized)   [stor0xa_0_19]
// Access-guarded functions (3):
//   acceptOwnership() guarded by stor0x1_0_19 [owner/access-guarded]
//   transferAnyERC20Token(address,uint256) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferOwnership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x48bae]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x39bae: v39bae(0x48bae) = CONST 
    0x39bce: JUMPI v39bae(0x48bae), v8

    Begin block 0xd
    prev=[0x0], succ=[0x1e, 0xb6]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0xe0) = CONST 
    0x12: v12 = SHR v10(0xe0), vf
    0x14: v14(0x79ba5097) = CONST 
    0x19: v19 = GT v14(0x79ba5097), v12
    0x1a: v1a(0xb6) = CONST 
    0x1d: JUMPI v1a(0xb6), v19

    Begin block 0x1e
    prev=[0xd], succ=[0x29, 0x6f]
    =================================
    0x1f: v1f(0xd4ee1d90) = CONST 
    0x24: v24 = GT v1f(0xd4ee1d90), v12
    0x25: v25(0x6f) = CONST 
    0x28: JUMPI v25(0x6f), v24

    Begin block 0x29
    prev=[0x1e], succ=[0x34, 0x53fae]
    =================================
    0x2a: v2a(0xd4ee1d90) = CONST 
    0x2f: v2f = EQ v2a(0xd4ee1d90), v12
    0x3a5ae: v3a5ae(0x53fae) = CONST 
    0x3a5ce: JUMPI v3a5ae(0x53fae), v2f

    Begin block 0x34
    prev=[0x29], succ=[0x3f, 0x549ae]
    =================================
    0x35: v35(0xdc39d06d) = CONST 
    0x3a: v3a = EQ v35(0xdc39d06d), v12
    0x3afae: v3afae(0x549ae) = CONST 
    0x3afce: JUMPI v3afae(0x549ae), v3a

    Begin block 0x3f
    prev=[0x34], succ=[0x4a, 0x553ae]
    =================================
    0x40: v40(0xdd62ed3e) = CONST 
    0x45: v45 = EQ v40(0xdd62ed3e), v12
    0x3b9ae: v3b9ae(0x553ae) = CONST 
    0x3b9ce: JUMPI v3b9ae(0x553ae), v45

    Begin block 0x4a
    prev=[0x3f], succ=[0x55, 0x55dae]
    =================================
    0x4b: v4b(0xe1d1f81b) = CONST 
    0x50: v50 = EQ v4b(0xe1d1f81b), v12
    0x3c3ae: v3c3ae(0x55dae) = CONST 
    0x3c3ce: JUMPI v3c3ae(0x55dae), v50

    Begin block 0x55
    prev=[0x4a], succ=[0x60, 0x567ae]
    =================================
    0x56: v56(0xf04961ba) = CONST 
    0x5b: v5b = EQ v56(0xf04961ba), v12
    0x3cdae: v3cdae(0x567ae) = CONST 
    0x3cdce: JUMPI v3cdae(0x567ae), v5b

    Begin block 0x60
    prev=[0x55], succ=[0x6b, 0x571ae]
    =================================
    0x61: v61(0xf2fde38b) = CONST 
    0x66: v66 = EQ v61(0xf2fde38b), v12
    0x3d7ae: v3d7ae(0x571ae) = CONST 
    0x3d7ce: JUMPI v3d7ae(0x571ae), v66

    Begin block 0x6b
    prev=[0x60], succ=[]
    =================================
    0x6b: v6b(0x140) = CONST 
    0x6e: JUMP v6b(0x140)

    Begin block 0x571ae
    prev=[0x60], succ=[]
    =================================
    0x571ce: v571ce(0x5d7) = CONST 
    0x571ee: CALLPRIVATE v571ce(0x5d7)

    Begin block 0x567ae
    prev=[0x55], succ=[]
    =================================
    0x567ce: v567ce(0x5ad) = CONST 
    0x567ee: CALLPRIVATE v567ce(0x5ad)

    Begin block 0x55dae
    prev=[0x4a], succ=[]
    =================================
    0x55dce: v55dce(0x57f) = CONST 
    0x55dee: CALLPRIVATE v55dce(0x57f)

    Begin block 0x553ae
    prev=[0x3f], succ=[]
    =================================
    0x553ce: v553ce(0x544) = CONST 
    0x553ee: CALLPRIVATE v553ce(0x544)

    Begin block 0x549ae
    prev=[0x34], succ=[]
    =================================
    0x549ce: v549ce(0x50b) = CONST 
    0x549ee: CALLPRIVATE v549ce(0x50b)

    Begin block 0x53fae
    prev=[0x29], succ=[]
    =================================
    0x53fce: v53fce(0x4f6) = CONST 
    0x53fee: CALLPRIVATE v53fce(0x4f6)

    Begin block 0x6f
    prev=[0x1e], succ=[0x7b, 0x503ae]
    =================================
    0x71: v71(0x79ba5097) = CONST 
    0x76: v76 = EQ v71(0x79ba5097), v12
    0x3e1ae: v3e1ae(0x503ae) = CONST 
    0x3e1ce: JUMPI v3e1ae(0x503ae), v76

    Begin block 0x7b
    prev=[0x6f], succ=[0x86, 0x50dae]
    =================================
    0x7c: v7c(0x8da5cb5b) = CONST 
    0x81: v81 = EQ v7c(0x8da5cb5b), v12
    0x3ebae: v3ebae(0x50dae) = CONST 
    0x3ebce: JUMPI v3ebae(0x50dae), v81

    Begin block 0x86
    prev=[0x7b], succ=[0x91, 0x517ae]
    =================================
    0x87: v87(0x95d89b41) = CONST 
    0x8c: v8c = EQ v87(0x95d89b41), v12
    0x3f5ae: v3f5ae(0x517ae) = CONST 
    0x3f5ce: JUMPI v3f5ae(0x517ae), v8c

    Begin block 0x91
    prev=[0x86], succ=[0x9c, 0x521ae]
    =================================
    0x92: v92(0xa9059cbb) = CONST 
    0x97: v97 = EQ v92(0xa9059cbb), v12
    0x3ffae: v3ffae(0x521ae) = CONST 
    0x3ffce: JUMPI v3ffae(0x521ae), v97

    Begin block 0x9c
    prev=[0x91], succ=[0xa7, 0x52bae]
    =================================
    0x9d: v9d(0xc8c8bb2a) = CONST 
    0xa2: va2 = EQ v9d(0xc8c8bb2a), v12
    0x409ae: v409ae(0x52bae) = CONST 
    0x409ce: JUMPI v409ae(0x52bae), va2

    Begin block 0xa7
    prev=[0x9c], succ=[0xb2, 0x535ae]
    =================================
    0xa8: va8(0xcae9ca51) = CONST 
    0xad: vad = EQ va8(0xcae9ca51), v12
    0x413ae: v413ae(0x535ae) = CONST 
    0x413ce: JUMPI v413ae(0x535ae), vad

    Begin block 0xb2
    prev=[0xa7], succ=[]
    =================================
    0xb2: vb2(0x140) = CONST 
    0xb5: JUMP vb2(0x140)

    Begin block 0x535ae
    prev=[0xa7], succ=[]
    =================================
    0x535ce: v535ce(0x42e) = CONST 
    0x535ee: CALLPRIVATE v535ce(0x42e)

    Begin block 0x52bae
    prev=[0x9c], succ=[]
    =================================
    0x52bce: v52bce(0x426) = CONST 
    0x52bee: CALLPRIVATE v52bce(0x426)

    Begin block 0x521ae
    prev=[0x91], succ=[]
    =================================
    0x521ce: v521ce(0x3ed) = CONST 
    0x521ee: CALLPRIVATE v521ce(0x3ed)

    Begin block 0x517ae
    prev=[0x86], succ=[]
    =================================
    0x517ce: v517ce(0x3d8) = CONST 
    0x517ee: CALLPRIVATE v517ce(0x3d8)

    Begin block 0x50dae
    prev=[0x7b], succ=[]
    =================================
    0x50dce: v50dce(0x3a7) = CONST 
    0x50dee: CALLPRIVATE v50dce(0x3a7)

    Begin block 0x503ae
    prev=[0x6f], succ=[]
    =================================
    0x503ce: v503ce(0x390) = CONST 
    0x503ee: CALLPRIVATE v503ce(0x390)

    Begin block 0xb6
    prev=[0xd], succ=[0xc2, 0x108]
    =================================
    0xb8: vb8(0x23b872dd) = CONST 
    0xbd: vbd = GT vb8(0x23b872dd), v12
    0xbe: vbe(0x108) = CONST 
    0xc1: JUMPI vbe(0x108), vbd

    Begin block 0xc2
    prev=[0xb6], succ=[0xcd, 0x4c7ae]
    =================================
    0xc3: vc3(0x23b872dd) = CONST 
    0xc8: vc8 = EQ vc3(0x23b872dd), v12
    0x41dae: v41dae(0x4c7ae) = CONST 
    0x41dce: JUMPI v41dae(0x4c7ae), vc8

    Begin block 0xcd
    prev=[0xc2], succ=[0xd8, 0x4d1ae]
    =================================
    0xce: vce(0x313ce567) = CONST 
    0xd3: vd3 = EQ vce(0x313ce567), v12
    0x427ae: v427ae(0x4d1ae) = CONST 
    0x427ce: JUMPI v427ae(0x4d1ae), vd3

    Begin block 0xd8
    prev=[0xcd], succ=[0xe3, 0x4dbae]
    =================================
    0xd9: vd9(0x341776d9) = CONST 
    0xde: vde = EQ vd9(0x341776d9), v12
    0x431ae: v431ae(0x4dbae) = CONST 
    0x431ce: JUMPI v431ae(0x4dbae), vde

    Begin block 0xe3
    prev=[0xd8], succ=[0xee, 0x4e5ae]
    =================================
    0xe4: ve4(0x42966c68) = CONST 
    0xe9: ve9 = EQ ve4(0x42966c68), v12
    0x43bae: v43bae(0x4e5ae) = CONST 
    0x43bce: JUMPI v43bae(0x4e5ae), ve9

    Begin block 0xee
    prev=[0xe3], succ=[0xf9, 0x4efae]
    =================================
    0xef: vef(0x52375bb1) = CONST 
    0xf4: vf4 = EQ vef(0x52375bb1), v12
    0x445ae: v445ae(0x4efae) = CONST 
    0x445ce: JUMPI v445ae(0x4efae), vf4

    Begin block 0xf9
    prev=[0xee], succ=[0x104, 0x4f9ae]
    =================================
    0xfa: vfa(0x70a08231) = CONST 
    0xff: vff = EQ vfa(0x70a08231), v12
    0x44fae: v44fae(0x4f9ae) = CONST 
    0x44fce: JUMPI v44fae(0x4f9ae), vff

    Begin block 0x104
    prev=[0xf9], succ=[]
    =================================
    0x104: v104(0x140) = CONST 
    0x107: JUMP v104(0x140)

    Begin block 0x4f9ae
    prev=[0xf9], succ=[]
    =================================
    0x4f9ce: v4f9ce(0x35d) = CONST 
    0x4f9ee: CALLPRIVATE v4f9ce(0x35d)

    Begin block 0x4efae
    prev=[0xee], succ=[]
    =================================
    0x4efce: v4efce(0x32f) = CONST 
    0x4efee: CALLPRIVATE v4efce(0x32f)

    Begin block 0x4e5ae
    prev=[0xe3], succ=[]
    =================================
    0x4e5ce: v4e5ce(0x305) = CONST 
    0x4e5ee: CALLPRIVATE v4e5ce(0x305)

    Begin block 0x4dbae
    prev=[0xd8], succ=[]
    =================================
    0x4dbce: v4dbce(0x2f0) = CONST 
    0x4dbee: CALLPRIVATE v4dbce(0x2f0)

    Begin block 0x4d1ae
    prev=[0xcd], succ=[]
    =================================
    0x4d1ce: v4d1ce(0x2c5) = CONST 
    0x4d1ee: CALLPRIVATE v4d1ce(0x2c5)

    Begin block 0x4c7ae
    prev=[0xc2], succ=[]
    =================================
    0x4c7ce: v4c7ce(0x282) = CONST 
    0x4c7ee: CALLPRIVATE v4c7ce(0x282)

    Begin block 0x108
    prev=[0xb6], succ=[0x114, 0x495ae]
    =================================
    0x10a: v10a(0x6fdde03) = CONST 
    0x10f: v10f = EQ v10a(0x6fdde03), v12
    0x459ae: v459ae(0x495ae) = CONST 
    0x459ce: JUMPI v459ae(0x495ae), v10f

    Begin block 0x114
    prev=[0x108], succ=[0x11f, 0x49fae]
    =================================
    0x115: v115(0x95ea7b3) = CONST 
    0x11a: v11a = EQ v115(0x95ea7b3), v12
    0x463ae: v463ae(0x49fae) = CONST 
    0x463ce: JUMPI v463ae(0x49fae), v11a

    Begin block 0x11f
    prev=[0x114], succ=[0x12a, 0x4a9ae]
    =================================
    0x120: v120(0x9c1a71a) = CONST 
    0x125: v125 = EQ v120(0x9c1a71a), v12
    0x46dae: v46dae(0x4a9ae) = CONST 
    0x46dce: JUMPI v46dae(0x4a9ae), v125

    Begin block 0x12a
    prev=[0x11f], succ=[0x135, 0x4b3ae]
    =================================
    0x12b: v12b(0x15c19500) = CONST 
    0x130: v130 = EQ v12b(0x15c19500), v12
    0x477ae: v477ae(0x4b3ae) = CONST 
    0x477ce: JUMPI v477ae(0x4b3ae), v130

    Begin block 0x135
    prev=[0x12a], succ=[0x4bdae, 0x48bae]
    =================================
    0x136: v136(0x18160ddd) = CONST 
    0x13b: v13b = EQ v136(0x18160ddd), v12
    0x481ae: v481ae(0x4bdae) = CONST 
    0x481ce: JUMPI v481ae(0x4bdae), v13b

    Begin block 0x4bdae
    prev=[0x135], succ=[]
    =================================
    0x4bdce: v4bdce(0x25b) = CONST 
    0x4bdee: CALLPRIVATE v4bdce(0x25b)

    Begin block 0x48bae
    prev=[0x0, 0x135], succ=[]
    =================================
    0x48bce: v48bce(0x140) = CONST 
    0x48bee: CALLPRIVATE v48bce(0x140)

    Begin block 0x4b3ae
    prev=[0x12a], succ=[]
    =================================
    0x4b3ce: v4b3ce(0x246) = CONST 
    0x4b3ee: CALLPRIVATE v4b3ce(0x246)

    Begin block 0x4a9ae
    prev=[0x11f], succ=[]
    =================================
    0x4a9ce: v4a9ce(0x223) = CONST 
    0x4a9ee: CALLPRIVATE v4a9ce(0x223)

    Begin block 0x49fae
    prev=[0x114], succ=[]
    =================================
    0x49fce: v49fce(0x1d6) = CONST 
    0x49fee: CALLPRIVATE v49fce(0x1d6)

    Begin block 0x495ae
    prev=[0x108], succ=[]
    =================================
    0x495ce: v495ce(0x14c) = CONST 
    0x495ee: CALLPRIVATE v495ce(0x14c)

}

function 0x104c(v104carg0, v104carg1, v104carg2) private {
    Begin block 0x104c
    prev=[], succ=[0x1057, 0x1064]
    =================================
    0x104f: v104f = MUL v104carg0, v104carg1
    0x1051: v1051 = ISZERO v104carg1
    0x1053: v1053(0x1064) = CONST 
    0x1056: JUMPI v1053(0x1064), v1051

    Begin block 0x1057
    prev=[0x104c], succ=[0x1060, 0x1061]
    =================================
    0x105c: v105c(0x1061) = CONST 
    0x105f: JUMPI v105c(0x1061), v104carg1

    Begin block 0x1060
    prev=[0x1057], succ=[]
    =================================
    0x1060: THROW 

    Begin block 0x1061
    prev=[0x1057], succ=[0x1064]
    =================================
    0x1062: v1062 = DIV v104f, v104carg1
    0x1063: v1063 = EQ v1062, v104carg0
    0x9f90: v9f90(0x1064) = CONST 
    0x9fb0: JUMP v9f90(0x1064)

    Begin block 0x1064
    prev=[0x104c, 0x1061], succ=[0x1069, 0x1cbca]
    =================================
    0x1064_0x0: v1064_0 = PHI v1051, v1063
    0x1065: v1065(0x1cbca) = CONST 
    0x1068: JUMPI v1065(0x1cbca), v1064_0

    Begin block 0x1069
    prev=[0x1064], succ=[]
    =================================
    0x1069: v1069(0x0) = CONST 
    0x106c: REVERT v1069(0x0), v1069(0x0)

    Begin block 0x1cbca
    prev=[0x1064], succ=[]
    =================================
    0x1cbcf: RETURNPRIVATE v104carg2, v104f

}

function 0x106d(v106darg0, v106darg1, v106darg2) private {
    Begin block 0x106d
    prev=[], succ=[0x1077, 0x107b]
    =================================
    0x106e: v106e(0x0) = CONST 
    0x1072: v1072 = GT v106darg0, v106e(0x0)
    0x1073: v1073(0x107b) = CONST 
    0x1076: JUMPI v1073(0x107b), v1072

    Begin block 0x1077
    prev=[0x106d], succ=[]
    =================================
    0x1077: v1077(0x0) = CONST 
    0x107a: REVERT v1077(0x0), v1077(0x0)

    Begin block 0x107b
    prev=[0x106d], succ=[0x1083, 0x1084]
    =================================
    0x107f: v107f(0x1084) = CONST 
    0x1082: JUMPI v107f(0x1084), v106darg0

    Begin block 0x1083
    prev=[0x107b], succ=[]
    =================================
    0x1083: THROW 

    Begin block 0x1084
    prev=[0x107b], succ=[]
    =================================
    0x1085: v1085 = DIV v106darg1, v106darg0
    0x108b: RETURNPRIVATE v106darg2, v1085

}

function 0x108c(v108carg0, v108carg1, v108carg2) private {
    Begin block 0x108c
    prev=[], succ=[0x1097, 0x109b]
    =================================
    0x108d: v108d(0x0) = CONST 
    0x1091: v1091 = GT v108carg0, v108carg1
    0x1092: v1092 = ISZERO v1091
    0x1093: v1093(0x109b) = CONST 
    0x1096: JUMPI v1093(0x109b), v1092

    Begin block 0x1097
    prev=[0x108c], succ=[]
    =================================
    0x1097: v1097(0x0) = CONST 
    0x109a: REVERT v1097(0x0), v1097(0x0)

    Begin block 0x109b
    prev=[0x108c], succ=[]
    =================================
    0x109e: v109e = SUB v108carg1, v108carg0
    0x10a0: RETURNPRIVATE v108carg2, v109e

}

function 0x10a1(v10a1arg0, v10a1arg1, v10a1arg2) private {
    Begin block 0x10a1
    prev=[], succ=[0x10ad, 0x1cbef]
    =================================
    0x10a4: v10a4 = ADD v10a1arg0, v10a1arg1
    0x10a7: v10a7 = LT v10a4, v10a1arg1
    0x10a8: v10a8 = ISZERO v10a7
    0x10a9: v10a9(0x1cbef) = CONST 
    0x10ac: JUMPI v10a9(0x1cbef), v10a8

    Begin block 0x10ad
    prev=[0x10a1], succ=[]
    =================================
    0x10ad: v10ad(0x0) = CONST 
    0x10b0: REVERT v10ad(0x0), v10ad(0x0)

    Begin block 0x1cbef
    prev=[0x10a1], succ=[]
    =================================
    0x1cbf4: RETURNPRIVATE v10a1arg2, v10a4

}

function 0x10b1(v10b1arg0) private {
    Begin block 0x10b1
    prev=[], succ=[0x10be]
    =================================
    0x10b2: v10b2(0x0) = CONST 
    0x10b5: v10b5(0x0) = CONST 
    0x10b7: v10b7(0x10be) = CONST 
    0x10ba: v10ba(0xe2a) = CONST 
    0x10bd: v10bd_0, v10bd_1 = CALLPRIVATE v10ba(0xe2a), v10b7(0x10be)

    Begin block 0x10be
    prev=[0x10b1], succ=[0x10c9, 0x110e]
    =================================
    0x10c5: v10c5(0x110e) = CONST 
    0x10c8: JUMPI v10c5(0x110e), v10bd_0

    Begin block 0x10c9
    prev=[0x10be], succ=[0x1cc14]
    =================================
    0x10c9: v10c9 = ADDRESS 
    0x10ca: v10ca(0x0) = CONST 
    0x10ce: MSTORE v10ca(0x0), v10c9
    0x10cf: v10cf(0x8) = CONST 
    0x10d1: v10d1(0x20) = CONST 
    0x10d3: MSTORE v10d1(0x20), v10cf(0x8)
    0x10d4: v10d4(0x40) = CONST 
    0x10d8: v10d8 = SHA3 v10ca(0x0), v10d4(0x40)
    0x10d9: v10d9 = SLOAD v10d8
    0x10da: v10da = TIMESTAMP 
    0x10db: v10db(0x6) = CONST 
    0x10dd: SSTORE v10db(0x6), v10da
    0x10df: v10df = MLOAD v10d4(0x40)
    0x10e3: v10e3(0x75060b8162d3b84be2a572201084a52427a02e230035b5853f74d42a3a6835b8) = CONST 
    0x1106: LOG1 v10df, v10ca(0x0), v10e3(0x75060b8162d3b84be2a572201084a52427a02e230035b5853f74d42a3a6835b8)
    0x1108: v1108(0x1cc14) = CONST 
    0x110d: JUMP v1108(0x1cc14)

    Begin block 0x1cc14
    prev=[0x10c9], succ=[]
    =================================
    0x1cc16: RETURNPRIVATE v10b1arg0, v10d9

    Begin block 0x110e
    prev=[0x10be], succ=[0x1cc36]
    =================================
    0x110f: v110f(0x4) = CONST 
    0x1111: v1111 = SLOAD v110f(0x4)
    0x1112: v1112(0x112c) = CONST 
    0x1116: v1116(0xff) = CONST 
    0x1118: v1118 = AND v1116(0xff), v1111
    0x1119: v1119(0xa) = CONST 
    0x111b: v111b = EXP v1119(0xa), v1118
    0x111c: v111c(0x1cc36) = CONST 
    0x1120: v1120 = ADDRESS 
    0x1121: v1121 = BALANCE v1120
    0x1122: v1122(0xffffffff) = CONST 
    0x1127: v1127(0x104c) = CONST 
    0x112a: v112a(0x104c) = AND v1127(0x104c), v1122(0xffffffff)
    0x112b: v112b_0 = CALLPRIVATE v112a(0x104c), v1121, v10bd_1, v111c(0x1cc36)

    Begin block 0x1cc36
    prev=[0x110e], succ=[0x112c]
    =================================
    0x1cc38: v1cc38(0xffffffff) = CONST 
    0x1cc3d: v1cc3d(0x106d) = CONST 
    0x1cc40: v1cc40(0x106d) = AND v1cc3d(0x106d), v1cc38(0xffffffff)
    0x1cc41: v1cc41_0 = CALLPRIVATE v1cc40(0x106d), v111b, v112b_0, v1112(0x112c)

    Begin block 0x112c
    prev=[0x1cc36], succ=[0x1147, 0x1234]
    =================================
    0x112d: v112d = ADDRESS 
    0x112e: v112e(0x0) = CONST 
    0x1132: MSTORE v112e(0x0), v112d
    0x1133: v1133(0x8) = CONST 
    0x1135: v1135(0x20) = CONST 
    0x1137: MSTORE v1135(0x20), v1133(0x8)
    0x1138: v1138(0x40) = CONST 
    0x113b: v113b = SHA3 v112e(0x0), v1138(0x40)
    0x113c: v113c = SLOAD v113b
    0x1141: v1141 = GT v1cc41_0, v113c
    0x1142: v1142 = ISZERO v1141
    0x1143: v1143(0x1234) = CONST 
    0x1146: JUMPI v1143(0x1234), v1142

    Begin block 0x1147
    prev=[0x112c], succ=[0x1cc61]
    =================================
    0x1147: v1147 = ADDRESS 
    0x1148: v1148(0x0) = CONST 
    0x114c: MSTORE v1148(0x0), v1147
    0x114d: v114d(0x8) = CONST 
    0x114f: v114f(0x20) = CONST 
    0x1151: MSTORE v114f(0x20), v114d(0x8)
    0x1152: v1152(0x40) = CONST 
    0x1155: v1155 = SHA3 v1148(0x0), v1152(0x40)
    0x1156: v1156 = SLOAD v1155
    0x1157: v1157(0x116e) = CONST 
    0x115b: v115b(0xa) = CONST 
    0x115e: v115e(0x1cc61) = CONST 
    0x1164: v1164(0xffffffff) = CONST 
    0x1169: v1169(0x108c) = CONST 
    0x116c: v116c(0x108c) = AND v1169(0x108c), v1164(0xffffffff)
    0x116d: v116d_0 = CALLPRIVATE v116c(0x108c), v1156, v1cc41_0, v115e(0x1cc61)

    Begin block 0x1cc61
    prev=[0x1147], succ=[0x116e]
    =================================
    0x1cc63: v1cc63(0xffffffff) = CONST 
    0x1cc68: v1cc68(0x106d) = CONST 
    0x1cc6b: v1cc6b(0x106d) = AND v1cc68(0x106d), v1cc63(0xffffffff)
    0x1cc6c: v1cc6c_0 = CALLPRIVATE v1cc6b(0x106d), v115b(0xa), v116d_0, v1157(0x116e)

    Begin block 0x116e
    prev=[0x1cc61], succ=[0x1191]
    =================================
    0x116f: v116f = ADDRESS 
    0x1170: v1170(0x0) = CONST 
    0x1174: MSTORE v1170(0x0), v116f
    0x1175: v1175(0x8) = CONST 
    0x1177: v1177(0x20) = CONST 
    0x1179: MSTORE v1177(0x20), v1175(0x8)
    0x117a: v117a(0x40) = CONST 
    0x117d: v117d = SHA3 v1170(0x0), v117a(0x40)
    0x117e: v117e = SLOAD v117d
    0x1182: v1182(0x1191) = CONST 
    0x1187: v1187(0xffffffff) = CONST 
    0x118c: v118c(0x10a1) = CONST 
    0x118f: v118f(0x10a1) = AND v118c(0x10a1), v1187(0xffffffff)
    0x1190: v1190_0 = CALLPRIVATE v118f(0x10a1), v1cc6c_0, v117e, v1182(0x1191)

    Begin block 0x1191
    prev=[0x116e], succ=[0x1cc8c]
    =================================
    0x1192: v1192 = ADDRESS 
    0x1193: v1193(0x0) = CONST 
    0x1197: MSTORE v1193(0x0), v1192
    0x1198: v1198(0x8) = CONST 
    0x119a: v119a(0x20) = CONST 
    0x119e: MSTORE v119a(0x20), v1198(0x8)
    0x119f: v119f(0x40) = CONST 
    0x11a4: v11a4 = SHA3 v1193(0x0), v119f(0x40)
    0x11a5: v11a5 = SLOAD v11a4
    0x11a7: v11a7 = MLOAD v119f(0x40)
    0x11aa: MSTORE v11a7, v11a5
    0x11ad: v11ad = ADD v11a7, v119a(0x20)
    0x11b0: MSTORE v11ad, v1cc6c_0
    0x11b2: v11b2 = MLOAD v119f(0x40)
    0x11b6: v11b6(0xaf455eb3601828170731dd864d1269324088b8f0a30e67ab9dad59e72ca57a7c) = CONST 
    0x11db: v11db = SUB v11a7, v11b2
    0x11de: v11de = ADD v119f(0x40), v11db
    0x11e0: LOG1 v11b2, v11de, v11b6(0xaf455eb3601828170731dd864d1269324088b8f0a30e67ab9dad59e72ca57a7c)
    0x11e1: v11e1(0x40) = CONST 
    0x11e4: v11e4 = MLOAD v11e1(0x40)
    0x11e7: MSTORE v11e4, v1cc6c_0
    0x11e9: v11e9 = MLOAD v11e1(0x40)
    0x11ea: v11ea = ADDRESS 
    0x11ec: v11ec(0x0) = CONST 
    0x11ef: v11ef(0x0) = CONST 
    0x11f2: v11f2 = MLOAD v11ef(0x0)
    0x11f3: v11f3(0x20) = CONST 
    0x11f5: v11f5(0x1374) = CONST 
    0x11fd: MSTORE v11ef(0x0), v11f2
    0x1201: v1201 = SUB v11e4, v11e9
    0x1202: v1202(0x20) = CONST 
    0x1204: v1204 = ADD v1202(0x20), v1201
    0x1206: LOG3 v11e9, v1204, v5d5ce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v11ec(0x0), v11ea
    0x1207: v1207 = ADDRESS 
    0x1208: v1208(0x0) = CONST 
    0x120c: MSTORE v1208(0x0), v1207
    0x120d: v120d(0x8) = CONST 
    0x120f: v120f(0x20) = CONST 
    0x1211: MSTORE v120f(0x20), v120d(0x8)
    0x1212: v1212(0x40) = CONST 
    0x1215: v1215 = SHA3 v1208(0x0), v1212(0x40)
    0x1218: SSTORE v1215, v1190_0
    0x1219: v1219(0x5) = CONST 
    0x121b: v121b = SLOAD v1219(0x5)
    0x121c: v121c(0x1cc8c) = CONST 
    0x1221: v1221(0xffffffff) = CONST 
    0x1226: v1226(0x10a1) = CONST 
    0x1229: v1229(0x10a1) = AND v1226(0x10a1), v1221(0xffffffff)
    0x122a: v122a_0 = CALLPRIVATE v1229(0x10a1), v1cc6c_0, v121b, v121c(0x1cc8c)
    0x5d5ce: v5d5ce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1cc8c
    prev=[0x1191], succ=[0x136a]
    =================================
    0x1cc8d: v1cc8d(0x5) = CONST 
    0x1cc8f: SSTORE v1cc8d(0x5), v122a_0
    0x1cc91: v1cc91(0x136a) = CONST 
    0x1cc94: JUMP v1cc91(0x136a)

    Begin block 0x136a
    prev=[0x132f, 0x1cc8c, 0x1ccdf], succ=[]
    =================================
    0x136a_0x2: v136a_2 = PHI v1340, v1294_0, v1190_0
    0x136d: v136d = TIMESTAMP 
    0x136e: v136e(0x6) = CONST 
    0x1370: SSTORE v136e(0x6), v136d
    0x1372: RETURNPRIVATE v10b1arg0, v136a_2

    Begin block 0x1234
    prev=[0x112c], succ=[0x124c, 0x132f]
    =================================
    0x1235: v1235 = ADDRESS 
    0x1236: v1236(0x0) = CONST 
    0x123a: MSTORE v1236(0x0), v1235
    0x123b: v123b(0x8) = CONST 
    0x123d: v123d(0x20) = CONST 
    0x123f: MSTORE v123d(0x20), v123b(0x8)
    0x1240: v1240(0x40) = CONST 
    0x1243: v1243 = SHA3 v1236(0x0), v1240(0x40)
    0x1244: v1244 = SLOAD v1243
    0x1246: v1246 = LT v1cc41_0, v1244
    0x1247: v1247 = ISZERO v1246
    0x1248: v1248(0x132f) = CONST 
    0x124b: JUMPI v1248(0x132f), v1247

    Begin block 0x124c
    prev=[0x1234], succ=[0x1ccb4]
    =================================
    0x124c: v124c = ADDRESS 
    0x124d: v124d(0x0) = CONST 
    0x1251: MSTORE v124d(0x0), v124c
    0x1252: v1252(0x8) = CONST 
    0x1254: v1254(0x20) = CONST 
    0x1256: MSTORE v1254(0x20), v1252(0x8)
    0x1257: v1257(0x40) = CONST 
    0x125a: v125a = SHA3 v124d(0x0), v1257(0x40)
    0x125b: v125b = SLOAD v125a
    0x125c: v125c(0x1272) = CONST 
    0x1260: v1260(0xa) = CONST 
    0x1263: v1263(0x1ccb4) = CONST 
    0x1268: v1268(0xffffffff) = CONST 
    0x126d: v126d(0x108c) = CONST 
    0x1270: v1270(0x108c) = AND v126d(0x108c), v1268(0xffffffff)
    0x1271: v1271_0 = CALLPRIVATE v1270(0x108c), v1cc41_0, v125b, v1263(0x1ccb4)

    Begin block 0x1ccb4
    prev=[0x124c], succ=[0x1272]
    =================================
    0x1ccb6: v1ccb6(0xffffffff) = CONST 
    0x1ccbb: v1ccbb(0x106d) = CONST 
    0x1ccbe: v1ccbe(0x106d) = AND v1ccbb(0x106d), v1ccb6(0xffffffff)
    0x1ccbf: v1ccbf_0 = CALLPRIVATE v1ccbe(0x106d), v1260(0xa), v1271_0, v125c(0x1272)

    Begin block 0x1272
    prev=[0x1ccb4], succ=[0x1295]
    =================================
    0x1273: v1273 = ADDRESS 
    0x1274: v1274(0x0) = CONST 
    0x1278: MSTORE v1274(0x0), v1273
    0x1279: v1279(0x8) = CONST 
    0x127b: v127b(0x20) = CONST 
    0x127d: MSTORE v127b(0x20), v1279(0x8)
    0x127e: v127e(0x40) = CONST 
    0x1281: v1281 = SHA3 v1274(0x0), v127e(0x40)
    0x1282: v1282 = SLOAD v1281
    0x1286: v1286(0x1295) = CONST 
    0x128b: v128b(0xffffffff) = CONST 
    0x1290: v1290(0x108c) = CONST 
    0x1293: v1293(0x108c) = AND v1290(0x108c), v128b(0xffffffff)
    0x1294: v1294_0 = CALLPRIVATE v1293(0x108c), v1ccbf_0, v1282, v1286(0x1295)

    Begin block 0x1295
    prev=[0x1272], succ=[0x1ccdf]
    =================================
    0x1296: v1296 = ADDRESS 
    0x1297: v1297(0x0) = CONST 
    0x129b: MSTORE v1297(0x0), v1296
    0x129c: v129c(0x8) = CONST 
    0x129e: v129e(0x20) = CONST 
    0x12a2: MSTORE v129e(0x20), v129c(0x8)
    0x12a3: v12a3(0x40) = CONST 
    0x12a8: v12a8 = SHA3 v1297(0x0), v12a3(0x40)
    0x12a9: v12a9 = SLOAD v12a8
    0x12ab: v12ab = MLOAD v12a3(0x40)
    0x12ae: MSTORE v12ab, v12a9
    0x12b1: v12b1 = ADD v12ab, v129e(0x20)
    0x12b4: MSTORE v12b1, v1ccbf_0
    0x12b6: v12b6 = MLOAD v12a3(0x40)
    0x12ba: v12ba(0x736ce3b4042d1c55ca5f8aee68350ae70e8fc4a032e3a229764abbba7cd47629) = CONST 
    0x12df: v12df = SUB v12ab, v12b6
    0x12e2: v12e2 = ADD v12a3(0x40), v12df
    0x12e4: LOG1 v12b6, v12e2, v12ba(0x736ce3b4042d1c55ca5f8aee68350ae70e8fc4a032e3a229764abbba7cd47629)
    0x12e5: v12e5(0x40) = CONST 
    0x12e8: v12e8 = MLOAD v12e5(0x40)
    0x12eb: MSTORE v12e8, v1ccbf_0
    0x12ed: v12ed = MLOAD v12e5(0x40)
    0x12ee: v12ee(0x0) = CONST 
    0x12f1: v12f1 = ADDRESS 
    0x12f3: v12f3(0x0) = CONST 
    0x12f6: v12f6 = MLOAD v12f3(0x0)
    0x12f7: v12f7(0x20) = CONST 
    0x12f9: v12f9(0x1374) = CONST 
    0x1301: MSTORE v12f3(0x0), v12f6
    0x1305: v1305 = SUB v12e8, v12ed
    0x1306: v1306(0x20) = CONST 
    0x1308: v1308 = ADD v1306(0x20), v1305
    0x130a: LOG3 v12ed, v1308, v5e9ce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v12f1, v12ee(0x0)
    0x130b: v130b = ADDRESS 
    0x130c: v130c(0x0) = CONST 
    0x1310: MSTORE v130c(0x0), v130b
    0x1311: v1311(0x8) = CONST 
    0x1313: v1313(0x20) = CONST 
    0x1315: MSTORE v1313(0x20), v1311(0x8)
    0x1316: v1316(0x40) = CONST 
    0x1319: v1319 = SHA3 v130c(0x0), v1316(0x40)
    0x131c: SSTORE v1319, v1294_0
    0x131d: v131d(0x5) = CONST 
    0x131f: v131f = SLOAD v131d(0x5)
    0x1320: v1320(0x1ccdf) = CONST 
    0x1325: v1325(0xffffffff) = CONST 
    0x132a: v132a(0x108c) = CONST 
    0x132d: v132d(0x108c) = AND v132a(0x108c), v1325(0xffffffff)
    0x132e: v132e_0 = CALLPRIVATE v132d(0x108c), v1ccbf_0, v131f, v1320(0x1ccdf)
    0x5e9ce: v5e9ce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1ccdf
    prev=[0x1295], succ=[0x136a]
    =================================
    0x1cce0: v1cce0(0x5) = CONST 
    0x1cce2: SSTORE v1cce0(0x5), v132e_0
    0x1cce4: v1cce4(0x136a) = CONST 
    0x1cce7: JUMP v1cce4(0x136a)

    Begin block 0x132f
    prev=[0x1234], succ=[0x136a]
    =================================
    0x1330: v1330 = ADDRESS 
    0x1331: v1331(0x0) = CONST 
    0x1335: MSTORE v1331(0x0), v1330
    0x1336: v1336(0x8) = CONST 
    0x1338: v1338(0x20) = CONST 
    0x133a: MSTORE v1338(0x20), v1336(0x8)
    0x133b: v133b(0x40) = CONST 
    0x133f: v133f = SHA3 v1331(0x0), v133b(0x40)
    0x1340: v1340 = SLOAD v133f
    0x1342: v1342 = MLOAD v133b(0x40)
    0x1346: v1346(0xf07601ba1b773cee11e77cc56639a225c0dad6216486e99e0df46d90fc9e0748) = CONST 
    0x1369: LOG1 v1342, v1331(0x0), v1346(0xf07601ba1b773cee11e77cc56639a225c0dad6216486e99e0df46d90fc9e0748)
    0xa990: va990(0x136a) = CONST 
    0xa9b0: JUMP va990(0x136a)

}

function fallback()() public {
    Begin block 0x140
    prev=[], succ=[0x148]
    =================================
    0x141: v141(0x148) = CONST 
    0x144: v144(0x60a) = CONST 
    0x147: v147_0, v147_1 = CALLPRIVATE v144(0x60a), v141(0x148)

    Begin block 0x148
    prev=[0x140], succ=[]
    =================================
    0x14b: STOP 

}

function name()() public {
    Begin block 0x14c
    prev=[], succ=[0x154, 0x158]
    =================================
    0x14d: v14d = CALLVALUE 
    0x14f: v14f = ISZERO v14d
    0x150: v150(0x158) = CONST 
    0x153: JUMPI v150(0x158), v14f

    Begin block 0x154
    prev=[0x14c], succ=[]
    =================================
    0x154: v154(0x0) = CONST 
    0x157: REVERT v154(0x0), v154(0x0)

    Begin block 0x158
    prev=[0x14c], succ=[0x15380]
    =================================
    0x15a: v15a(0x15380) = CONST 
    0x15d: v15d(0x733) = CONST 
    0x160: v160_0, v160_1 = CALLPRIVATE v15d(0x733), v15a(0x15380)

    Begin block 0x15380
    prev=[0x158], succ=[0x1830x14c]
    =================================
    0x15381: v15381(0x40) = CONST 
    0x15384: v15384 = MLOAD v15381(0x40)
    0x15385: v15385(0x20) = CONST 
    0x15389: MSTORE v15384, v15385(0x20)
    0x1538b: v1538b = MLOAD v160_0
    0x1538e: v1538e = ADD v15384, v15385(0x20)
    0x1538f: MSTORE v1538e, v1538b
    0x15391: v15391 = MLOAD v160_0
    0x15398: v15398 = ADD v15384, v15381(0x40)
    0x1539b: v1539b = ADD v160_0, v15385(0x20)
    0x153a0: v153a0(0x0) = CONST 
    0x179af: v179af(0x183) = CONST 
    0x179cf: JUMP v179af(0x183)

    Begin block 0x1830x14c
    prev=[0x15380, 0x18c0x14c], succ=[0x19b0x14c, 0x18c0x14c]
    =================================
    0x1830x14c_0x0: v18314c_0 = PHI v153a0(0x0), v14c196
    0x1860x14c: v14c186 = LT v18314c_0, v15391
    0x1870x14c: v14c187 = ISZERO v14c186
    0x1880x14c: v14c188(0x19b) = CONST 
    0x18b0x14c: JUMPI v14c188(0x19b), v14c187

    Begin block 0x19b0x14c
    prev=[0x1830x14c], succ=[0x1c80x14c, 0x1af0x14c]
    =================================
    0x1a40x14c: v14c1a4 = ADD v15391, v15398
    0x1a60x14c: v14c1a6(0x1f) = CONST 
    0x1a80x14c: v14c1a8 = AND v14c1a6(0x1f), v15391
    0x1aa0x14c: v14c1aa = ISZERO v14c1a8
    0x1ab0x14c: v14c1ab(0x1c8) = CONST 
    0x1ae0x14c: JUMPI v14c1ab(0x1c8), v14c1aa

    Begin block 0x1c80x14c
    prev=[0x1af0x14c, 0x19b0x14c], succ=[]
    =================================
    0x1c80x14c_0x1: v1c814c_1 = PHI v14c1a4, v14c1c5
    0x1ce0x14c: v14c1ce(0x40) = CONST 
    0x1d00x14c: v14c1d0 = MLOAD v14c1ce(0x40)
    0x1d30x14c: v14c1d3 = SUB v1c814c_1, v14c1d0
    0x1d50x14c: RETURN v14c1d0, v14c1d3

    Begin block 0x1af0x14c
    prev=[0x19b0x14c], succ=[0x1c80x14c]
    =================================
    0x1b10x14c: v14c1b1 = SUB v14c1a4, v14c1a8
    0x1b30x14c: v14c1b3 = MLOAD v14c1b1
    0x1b40x14c: v14c1b4(0x1) = CONST 
    0x1b70x14c: v14c1b7(0x20) = CONST 
    0x1b90x14c: v14c1b9 = SUB v14c1b7(0x20), v14c1a8
    0x1ba0x14c: v14c1ba(0x100) = CONST 
    0x1bd0x14c: v14c1bd = EXP v14c1ba(0x100), v14c1b9
    0x1be0x14c: v14c1be = SUB v14c1bd, v14c1b4(0x1)
    0x1bf0x14c: v14c1bf = NOT v14c1be
    0x1c00x14c: v14c1c0 = AND v14c1bf, v14c1b3
    0x1c20x14c: MSTORE v14c1b1, v14c1c0
    0x1c30x14c: v14c1c3(0x20) = CONST 
    0x1c50x14c: v14c1c5 = ADD v14c1c3(0x20), v14c1b1
    0x31900x14c: v14c3190(0x1c8) = CONST 
    0x31b00x14c: JUMP v14c3190(0x1c8)

    Begin block 0x18c0x14c
    prev=[0x1830x14c], succ=[0x1830x14c]
    =================================
    0x18c0x14c_0x0: v18c14c_0 = PHI v153a0(0x0), v14c196
    0x18e0x14c: v14c18e = ADD v18c14c_0, v1539b
    0x18f0x14c: v14c18f = MLOAD v14c18e
    0x1920x14c: v14c192 = ADD v18c14c_0, v15398
    0x1930x14c: MSTORE v14c192, v14c18f
    0x1940x14c: v14c194(0x20) = CONST 
    0x1960x14c: v14c196 = ADD v14c194(0x20), v18c14c_0
    0x1970x14c: v14c197(0x183) = CONST 
    0x19a0x14c: JUMP v14c197(0x183)

}

function approve(address,uint256)() public {
    Begin block 0x1d6
    prev=[], succ=[0x1de, 0x1e2]
    =================================
    0x1d7: v1d7 = CALLVALUE 
    0x1d9: v1d9 = ISZERO v1d7
    0x1da: v1da(0x1e2) = CONST 
    0x1dd: JUMPI v1da(0x1e2), v1d9

    Begin block 0x1de
    prev=[0x1d6], succ=[]
    =================================
    0x1de: v1de(0x0) = CONST 
    0x1e1: REVERT v1de(0x0), v1de(0x0)

    Begin block 0x1e2
    prev=[0x1d6], succ=[0x1f5, 0x1f9]
    =================================
    0x1e4: v1e4(0x179ef) = CONST 
    0x1e7: v1e7(0x4) = CONST 
    0x1ea: v1ea = CALLDATASIZE 
    0x1eb: v1eb = SUB v1ea, v1e7(0x4)
    0x1ec: v1ec(0x40) = CONST 
    0x1ef: v1ef = LT v1eb, v1ec(0x40)
    0x1f0: v1f0 = ISZERO v1ef
    0x1f1: v1f1(0x1f9) = CONST 
    0x1f4: JUMPI v1f1(0x1f9), v1f0

    Begin block 0x1f5
    prev=[0x1e2], succ=[]
    =================================
    0x1f5: v1f5(0x0) = CONST 
    0x1f8: REVERT v1f5(0x0), v1f5(0x0)

    Begin block 0x1f9
    prev=[0x1e2], succ=[0x179ef]
    =================================
    0x1fb: v1fb(0x1) = CONST 
    0x1fd: v1fd(0x1) = CONST 
    0x1ff: v1ff(0xa0) = CONST 
    0x201: v201(0x10000000000000000000000000000000000000000) = SHL v1ff(0xa0), v1fd(0x1)
    0x202: v202(0xffffffffffffffffffffffffffffffffffffffff) = SUB v201(0x10000000000000000000000000000000000000000), v1fb(0x1)
    0x204: v204 = CALLDATALOAD v1e7(0x4)
    0x205: v205 = AND v204, v202(0xffffffffffffffffffffffffffffffffffffffff)
    0x207: v207(0x20) = CONST 
    0x209: v209 = ADD v207(0x20), v1e7(0x4)
    0x20a: v20a = CALLDATALOAD v209
    0x20b: v20b(0x7c1) = CONST 
    0x20e: v20e_0 = CALLPRIVATE v20b(0x7c1), v20a, v205, v1e4(0x179ef)

    Begin block 0x179ef
    prev=[0x1f9], succ=[]
    =================================
    0x179f0: v179f0(0x40) = CONST 
    0x179f3: v179f3 = MLOAD v179f0(0x40)
    0x179f5: v179f5 = ISZERO v20e_0
    0x179f6: v179f6 = ISZERO v179f5
    0x179f8: MSTORE v179f3, v179f6
    0x179f9: v179f9 = MLOAD v179f0(0x40)
    0x179fd: v179fd = SUB v179f3, v179f9
    0x179fe: v179fe(0x20) = CONST 
    0x17a00: v17a00 = ADD v179fe(0x20), v179fd
    0x17a02: RETURN v179f9, v17a00

}

function getPEG()() public {
    Begin block 0x223
    prev=[], succ=[0x17a22]
    =================================
    0x224: v224(0x17a22) = CONST 
    0x227: v227(0x60a) = CONST 
    0x22a: v22a_0, v22a_1 = CALLPRIVATE v227(0x60a), v224(0x17a22)

    Begin block 0x17a22
    prev=[0x223], succ=[]
    =================================
    0x17a23: v17a23(0x40) = CONST 
    0x17a26: v17a26 = MLOAD v17a23(0x40)
    0x17a28: v17a28 = ISZERO v22a_1
    0x17a29: v17a29 = ISZERO v17a28
    0x17a2b: MSTORE v17a26, v17a29
    0x17a2c: v17a2c(0x20) = CONST 
    0x17a2f: v17a2f = ADD v17a26, v17a2c(0x20)
    0x17a33: MSTORE v17a2f, v22a_0
    0x17a35: v17a35 = MLOAD v17a23(0x40)
    0x17a39: v17a39 = SUB v17a26, v17a35
    0x17a3a: v17a3a = ADD v17a39, v17a23(0x40)
    0x17a3c: RETURN v17a35, v17a3a

}

function dumpContractCode()() public {
    Begin block 0x246
    prev=[], succ=[0x24e, 0x252]
    =================================
    0x247: v247 = CALLVALUE 
    0x249: v249 = ISZERO v247
    0x24a: v24a(0x252) = CONST 
    0x24d: JUMPI v24a(0x252), v249

    Begin block 0x24e
    prev=[0x246], succ=[]
    =================================
    0x24e: v24e(0x0) = CONST 
    0x251: REVERT v24e(0x0), v24e(0x0)

    Begin block 0x252
    prev=[0x246], succ=[0x828]
    =================================
    0x254: v254(0x17a5c) = CONST 
    0x257: v257(0x828) = CONST 
    0x25a: JUMP v257(0x828)

    Begin block 0x828
    prev=[0x252], succ=[0x17a5c]
    =================================
    0x829: v829(0x40) = CONST 
    0x82c: v82c = MLOAD v829(0x40)
    0x82d: v82d(0x3f) = CONST 
    0x82f: v82f = ADDRESS 
    0x831: v831 = EXTCODESIZE v82f
    0x834: v834 = ADD v831, v82d(0x3f)
    0x835: v835(0x1f) = CONST 
    0x837: v837(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) = NOT v835(0x1f)
    0x838: v838 = AND v837(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0), v834
    0x83a: v83a = ADD v82c, v838
    0x83d: MSTORE v829(0x40), v83a
    0x840: MSTORE v82c, v831
    0x845: v845(0x0) = CONST 
    0x847: v847(0x20) = CONST 
    0x84a: v84a = ADD v82c, v847(0x20)
    0x84c: EXTCODECOPY v82f, v84a, v845(0x0), v831
    0x850: JUMP v254(0x17a5c)

    Begin block 0x17a5c
    prev=[0x828], succ=[0x1830x246]
    =================================
    0x17a5d: v17a5d(0x40) = CONST 
    0x17a60: v17a60 = MLOAD v17a5d(0x40)
    0x17a61: v17a61(0x20) = CONST 
    0x17a65: MSTORE v17a60, v17a61(0x20)
    0x17a67: v17a67 = MLOAD v82c
    0x17a6a: v17a6a = ADD v17a60, v17a61(0x20)
    0x17a6b: MSTORE v17a6a, v17a67
    0x17a6d: v17a6d = MLOAD v82c
    0x17a74: v17a74 = ADD v17a60, v17a5d(0x40)
    0x17a77: v17a77 = ADD v82c, v17a61(0x20)
    0x17a7c: v17a7c(0x0) = CONST 
    0x1a08b: v1a08b(0x183) = CONST 
    0x1a0ab: JUMP v1a08b(0x183)

    Begin block 0x1830x246
    prev=[0x17a5c, 0x18c0x246], succ=[0x18c0x246, 0x19b0x246]
    =================================
    0x1830x246_0x0: v183246_0 = PHI v17a7c(0x0), v246196
    0x1860x246: v246186 = LT v183246_0, v17a6d
    0x1870x246: v246187 = ISZERO v246186
    0x1880x246: v246188(0x19b) = CONST 
    0x18b0x246: JUMPI v246188(0x19b), v246187

    Begin block 0x18c0x246
    prev=[0x1830x246], succ=[0x1830x246]
    =================================
    0x18c0x246_0x0: v18c246_0 = PHI v17a7c(0x0), v246196
    0x18e0x246: v24618e = ADD v18c246_0, v17a77
    0x18f0x246: v24618f = MLOAD v24618e
    0x1920x246: v246192 = ADD v18c246_0, v17a74
    0x1930x246: MSTORE v246192, v24618f
    0x1940x246: v246194(0x20) = CONST 
    0x1960x246: v246196 = ADD v246194(0x20), v18c246_0
    0x1970x246: v246197(0x183) = CONST 
    0x19a0x246: JUMP v246197(0x183)

    Begin block 0x19b0x246
    prev=[0x1830x246], succ=[0x1c80x246, 0x1af0x246]
    =================================
    0x1a40x246: v2461a4 = ADD v17a6d, v17a74
    0x1a60x246: v2461a6(0x1f) = CONST 
    0x1a80x246: v2461a8 = AND v2461a6(0x1f), v17a6d
    0x1aa0x246: v2461aa = ISZERO v2461a8
    0x1ab0x246: v2461ab(0x1c8) = CONST 
    0x1ae0x246: JUMPI v2461ab(0x1c8), v2461aa

    Begin block 0x1c80x246
    prev=[0x1af0x246, 0x19b0x246], succ=[]
    =================================
    0x1c80x246_0x1: v1c8246_1 = PHI v2461a4, v2461c5
    0x1ce0x246: v2461ce(0x40) = CONST 
    0x1d00x246: v2461d0 = MLOAD v2461ce(0x40)
    0x1d30x246: v2461d3 = SUB v1c8246_1, v2461d0
    0x1d50x246: RETURN v2461d0, v2461d3

    Begin block 0x1af0x246
    prev=[0x19b0x246], succ=[0x1c80x246]
    =================================
    0x1b10x246: v2461b1 = SUB v2461a4, v2461a8
    0x1b30x246: v2461b3 = MLOAD v2461b1
    0x1b40x246: v2461b4(0x1) = CONST 
    0x1b70x246: v2461b7(0x20) = CONST 
    0x1b90x246: v2461b9 = SUB v2461b7(0x20), v2461a8
    0x1ba0x246: v2461ba(0x100) = CONST 
    0x1bd0x246: v2461bd = EXP v2461ba(0x100), v2461b9
    0x1be0x246: v2461be = SUB v2461bd, v2461b4(0x1)
    0x1bf0x246: v2461bf = NOT v2461be
    0x1c00x246: v2461c0 = AND v2461bf, v2461b3
    0x1c20x246: MSTORE v2461b1, v2461c0
    0x1c30x246: v2461c3(0x20) = CONST 
    0x1c50x246: v2461c5 = ADD v2461c3(0x20), v2461b1
    0x31900x246: v2463190(0x1c8) = CONST 
    0x31b00x246: JUMP v2463190(0x1c8)

}

function totalSupply()() public {
    Begin block 0x25b
    prev=[], succ=[0x263, 0x267]
    =================================
    0x25c: v25c = CALLVALUE 
    0x25e: v25e = ISZERO v25c
    0x25f: v25f(0x267) = CONST 
    0x262: JUMPI v25f(0x267), v25e

    Begin block 0x263
    prev=[0x25b], succ=[]
    =================================
    0x263: v263(0x0) = CONST 
    0x266: REVERT v263(0x0), v263(0x0)

    Begin block 0x267
    prev=[0x25b], succ=[0x1a0cb]
    =================================
    0x269: v269(0x1a0cb) = CONST 
    0x26c: v26c(0x851) = CONST 
    0x26f: v26f_0 = CALLPRIVATE v26c(0x851), v269(0x1a0cb)

    Begin block 0x1a0cb
    prev=[0x267], succ=[]
    =================================
    0x1a0cc: v1a0cc(0x40) = CONST 
    0x1a0cf: v1a0cf = MLOAD v1a0cc(0x40)
    0x1a0d2: MSTORE v1a0cf, v26f_0
    0x1a0d3: v1a0d3 = MLOAD v1a0cc(0x40)
    0x1a0d7: v1a0d7 = SUB v1a0cf, v1a0d3
    0x1a0d8: v1a0d8(0x20) = CONST 
    0x1a0da: v1a0da = ADD v1a0d8(0x20), v1a0d7
    0x1a0dc: RETURN v1a0d3, v1a0da

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x282
    prev=[], succ=[0x28a, 0x28e]
    =================================
    0x283: v283 = CALLVALUE 
    0x285: v285 = ISZERO v283
    0x286: v286(0x28e) = CONST 
    0x289: JUMPI v286(0x28e), v285

    Begin block 0x28a
    prev=[0x282], succ=[]
    =================================
    0x28a: v28a(0x0) = CONST 
    0x28d: REVERT v28a(0x0), v28a(0x0)

    Begin block 0x28e
    prev=[0x282], succ=[0x2a1, 0x2a5]
    =================================
    0x290: v290(0x1a0fc) = CONST 
    0x293: v293(0x4) = CONST 
    0x296: v296 = CALLDATASIZE 
    0x297: v297 = SUB v296, v293(0x4)
    0x298: v298(0x60) = CONST 
    0x29b: v29b = LT v297, v298(0x60)
    0x29c: v29c = ISZERO v29b
    0x29d: v29d(0x2a5) = CONST 
    0x2a0: JUMPI v29d(0x2a5), v29c

    Begin block 0x2a1
    prev=[0x28e], succ=[]
    =================================
    0x2a1: v2a1(0x0) = CONST 
    0x2a4: REVERT v2a1(0x0), v2a1(0x0)

    Begin block 0x2a5
    prev=[0x28e], succ=[0x858]
    =================================
    0x2a7: v2a7(0x1) = CONST 
    0x2a9: v2a9(0x1) = CONST 
    0x2ab: v2ab(0xa0) = CONST 
    0x2ad: v2ad(0x10000000000000000000000000000000000000000) = SHL v2ab(0xa0), v2a9(0x1)
    0x2ae: v2ae(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2ad(0x10000000000000000000000000000000000000000), v2a7(0x1)
    0x2b0: v2b0 = CALLDATALOAD v293(0x4)
    0x2b2: v2b2 = AND v2ae(0xffffffffffffffffffffffffffffffffffffffff), v2b0
    0x2b4: v2b4(0x20) = CONST 
    0x2b7: v2b7 = ADD v293(0x4), v2b4(0x20)
    0x2b8: v2b8 = CALLDATALOAD v2b7
    0x2bb: v2bb = AND v2ae(0xffffffffffffffffffffffffffffffffffffffff), v2b8
    0x2bd: v2bd(0x40) = CONST 
    0x2bf: v2bf = ADD v2bd(0x40), v293(0x4)
    0x2c0: v2c0 = CALLDATALOAD v2bf
    0x2c1: v2c1(0x858) = CONST 
    0x2c4: JUMP v2c1(0x858)

    Begin block 0x858
    prev=[0x2a5], succ=[0x881]
    =================================
    0x859: v859(0x1) = CONST 
    0x85b: v85b(0x1) = CONST 
    0x85d: v85d(0xa0) = CONST 
    0x85f: v85f(0x10000000000000000000000000000000000000000) = SHL v85d(0xa0), v85b(0x1)
    0x860: v860(0xffffffffffffffffffffffffffffffffffffffff) = SUB v85f(0x10000000000000000000000000000000000000000), v859(0x1)
    0x862: v862 = AND v2b2, v860(0xffffffffffffffffffffffffffffffffffffffff)
    0x863: v863(0x0) = CONST 
    0x867: MSTORE v863(0x0), v862
    0x868: v868(0x8) = CONST 
    0x86a: v86a(0x20) = CONST 
    0x86c: MSTORE v86a(0x20), v868(0x8)
    0x86d: v86d(0x40) = CONST 
    0x870: v870 = SHA3 v863(0x0), v86d(0x40)
    0x871: v871 = SLOAD v870
    0x872: v872(0x881) = CONST 
    0x877: v877(0xffffffff) = CONST 
    0x87c: v87c(0x108c) = CONST 
    0x87f: v87f(0x108c) = AND v87c(0x108c), v877(0xffffffff)
    0x880: v880_0 = CALLPRIVATE v87f(0x108c), v2c0, v871, v872(0x881)

    Begin block 0x881
    prev=[0x858], succ=[0x8be]
    =================================
    0x882: v882(0x1) = CONST 
    0x884: v884(0x1) = CONST 
    0x886: v886(0xa0) = CONST 
    0x888: v888(0x10000000000000000000000000000000000000000) = SHL v886(0xa0), v884(0x1)
    0x889: v889(0xffffffffffffffffffffffffffffffffffffffff) = SUB v888(0x10000000000000000000000000000000000000000), v882(0x1)
    0x88b: v88b = AND v2b2, v889(0xffffffffffffffffffffffffffffffffffffffff)
    0x88c: v88c(0x0) = CONST 
    0x890: MSTORE v88c(0x0), v88b
    0x891: v891(0x8) = CONST 
    0x893: v893(0x20) = CONST 
    0x897: MSTORE v893(0x20), v891(0x8)
    0x898: v898(0x40) = CONST 
    0x89c: v89c = SHA3 v88c(0x0), v898(0x40)
    0x8a0: SSTORE v89c, v880_0
    0x8a1: v8a1(0x9) = CONST 
    0x8a4: MSTORE v893(0x20), v8a1(0x9)
    0x8a7: v8a7 = SHA3 v88c(0x0), v898(0x40)
    0x8a8: v8a8 = CALLER 
    0x8aa: MSTORE v88c(0x0), v8a8
    0x8ac: MSTORE v893(0x20), v8a7
    0x8ad: v8ad = SHA3 v88c(0x0), v898(0x40)
    0x8ae: v8ae = SLOAD v8ad
    0x8af: v8af(0x8be) = CONST 
    0x8b4: v8b4(0xffffffff) = CONST 
    0x8b9: v8b9(0x108c) = CONST 
    0x8bc: v8bc(0x108c) = AND v8b9(0x108c), v8b4(0xffffffff)
    0x8bd: v8bd_0 = CALLPRIVATE v8bc(0x108c), v2c0, v8ae, v8af(0x8be)

    Begin block 0x8be
    prev=[0x881], succ=[0x902]
    =================================
    0x8bf: v8bf(0x1) = CONST 
    0x8c1: v8c1(0x1) = CONST 
    0x8c3: v8c3(0xa0) = CONST 
    0x8c5: v8c5(0x10000000000000000000000000000000000000000) = SHL v8c3(0xa0), v8c1(0x1)
    0x8c6: v8c6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8c5(0x10000000000000000000000000000000000000000), v8bf(0x1)
    0x8c9: v8c9 = AND v2b2, v8c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x8ca: v8ca(0x0) = CONST 
    0x8ce: MSTORE v8ca(0x0), v8c9
    0x8cf: v8cf(0x9) = CONST 
    0x8d1: v8d1(0x20) = CONST 
    0x8d5: MSTORE v8d1(0x20), v8cf(0x9)
    0x8d6: v8d6(0x40) = CONST 
    0x8da: v8da = SHA3 v8ca(0x0), v8d6(0x40)
    0x8db: v8db = CALLER 
    0x8dd: MSTORE v8ca(0x0), v8db
    0x8df: MSTORE v8d1(0x20), v8da
    0x8e2: v8e2 = SHA3 v8ca(0x0), v8d6(0x40)
    0x8e6: SSTORE v8e2, v8bd_0
    0x8e9: v8e9 = AND v2bb, v8c6(0xffffffffffffffffffffffffffffffffffffffff)
    0x8eb: MSTORE v8ca(0x0), v8e9
    0x8ec: v8ec(0x8) = CONST 
    0x8f0: MSTORE v8d1(0x20), v8ec(0x8)
    0x8f1: v8f1 = SHA3 v8ca(0x0), v8d6(0x40)
    0x8f2: v8f2 = SLOAD v8f1
    0x8f3: v8f3(0x902) = CONST 
    0x8f8: v8f8(0xffffffff) = CONST 
    0x8fd: v8fd(0x10a1) = CONST 
    0x900: v900(0x10a1) = AND v8fd(0x10a1), v8f8(0xffffffff)
    0x901: v901_0 = CALLPRIVATE v900(0x10a1), v2c0, v8f2, v8f3(0x902)

    Begin block 0x902
    prev=[0x8be], succ=[0x1a0fc]
    =================================
    0x903: v903(0x1) = CONST 
    0x905: v905(0x1) = CONST 
    0x907: v907(0xa0) = CONST 
    0x909: v909(0x10000000000000000000000000000000000000000) = SHL v907(0xa0), v905(0x1)
    0x90a: v90a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v909(0x10000000000000000000000000000000000000000), v903(0x1)
    0x90d: v90d = AND v2bb, v90a(0xffffffffffffffffffffffffffffffffffffffff)
    0x90e: v90e(0x0) = CONST 
    0x912: MSTORE v90e(0x0), v90d
    0x913: v913(0x8) = CONST 
    0x915: v915(0x20) = CONST 
    0x919: MSTORE v915(0x20), v913(0x8)
    0x91a: v91a(0x40) = CONST 
    0x91f: v91f = SHA3 v90e(0x0), v91a(0x40)
    0x923: SSTORE v91f, v901_0
    0x925: v925 = MLOAD v91a(0x40)
    0x928: MSTORE v925, v2c0
    0x92a: v92a = MLOAD v91a(0x40)
    0x92f: v92f = AND v2b2, v90a(0xffffffffffffffffffffffffffffffffffffffff)
    0x931: v931(0x0) = CONST 
    0x934: v934 = MLOAD v931(0x0)
    0x935: v935(0x20) = CONST 
    0x937: v937(0x1374) = CONST 
    0x93f: MSTORE v931(0x0), v934
    0x944: v944 = SUB v925, v92a
    0x945: v945 = ADD v944, v915(0x20)
    0x947: LOG3 v92a, v945, v599ce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v92f, v90d
    0x949: v949(0x1) = CONST 
    0x950: JUMP v290(0x1a0fc)
    0x599ce: v599ce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x1a0fc
    prev=[0x902], succ=[]
    =================================
    0x1a0fd: v1a0fd(0x40) = CONST 
    0x1a100: v1a100 = MLOAD v1a0fd(0x40)
    0x1a102: v1a102 = ISZERO v949(0x1)
    0x1a103: v1a103 = ISZERO v1a102
    0x1a105: MSTORE v1a100, v1a103
    0x1a106: v1a106 = MLOAD v1a0fd(0x40)
    0x1a10a: v1a10a = SUB v1a100, v1a106
    0x1a10b: v1a10b(0x20) = CONST 
    0x1a10d: v1a10d = ADD v1a10b(0x20), v1a10a
    0x1a10f: RETURN v1a106, v1a10d

}

function decimals()() public {
    Begin block 0x2c5
    prev=[], succ=[0x2cd, 0x2d1]
    =================================
    0x2c6: v2c6 = CALLVALUE 
    0x2c8: v2c8 = ISZERO v2c6
    0x2c9: v2c9(0x2d1) = CONST 
    0x2cc: JUMPI v2c9(0x2d1), v2c8

    Begin block 0x2cd
    prev=[0x2c5], succ=[]
    =================================
    0x2cd: v2cd(0x0) = CONST 
    0x2d0: REVERT v2cd(0x0), v2cd(0x0)

    Begin block 0x2d1
    prev=[0x2c5], succ=[0x951]
    =================================
    0x2d3: v2d3(0x2da) = CONST 
    0x2d6: v2d6(0x951) = CONST 
    0x2d9: JUMP v2d6(0x951)

    Begin block 0x951
    prev=[0x2d1], succ=[0x2da]
    =================================
    0x952: v952(0x4) = CONST 
    0x954: v954 = SLOAD v952(0x4)
    0x955: v955(0xff) = CONST 
    0x957: v957 = AND v955(0xff), v954
    0x959: JUMP v2d3(0x2da)

    Begin block 0x2da
    prev=[0x951], succ=[]
    =================================
    0x2db: v2db(0x40) = CONST 
    0x2de: v2de = MLOAD v2db(0x40)
    0x2df: v2df(0xff) = CONST 
    0x2e3: v2e3 = AND v957, v2df(0xff)
    0x2e5: MSTORE v2de, v2e3
    0x2e6: v2e6 = MLOAD v2db(0x40)
    0x2ea: v2ea = SUB v2de, v2e6
    0x2eb: v2eb(0x20) = CONST 
    0x2ed: v2ed = ADD v2eb(0x20), v2ea
    0x2ef: RETURN v2e6, v2ed

}

function getNextPriceAdjustmentTime()() public {
    Begin block 0x2f0
    prev=[], succ=[0x2f8, 0x2fc]
    =================================
    0x2f1: v2f1 = CALLVALUE 
    0x2f3: v2f3 = ISZERO v2f1
    0x2f4: v2f4(0x2fc) = CONST 
    0x2f7: JUMPI v2f4(0x2fc), v2f3

    Begin block 0x2f8
    prev=[0x2f0], succ=[]
    =================================
    0x2f8: v2f8(0x0) = CONST 
    0x2fb: REVERT v2f8(0x0), v2f8(0x0)

    Begin block 0x2fc
    prev=[0x2f0], succ=[0x1a12f]
    =================================
    0x2fe: v2fe(0x1a12f) = CONST 
    0x301: v301(0x95a) = CONST 
    0x304: v304_0 = CALLPRIVATE v301(0x95a), v2fe(0x1a12f)

    Begin block 0x1a12f
    prev=[0x2fc], succ=[]
    =================================
    0x1a130: v1a130(0x40) = CONST 
    0x1a133: v1a133 = MLOAD v1a130(0x40)
    0x1a136: MSTORE v1a133, v304_0
    0x1a137: v1a137 = MLOAD v1a130(0x40)
    0x1a13b: v1a13b = SUB v1a133, v1a137
    0x1a13c: v1a13c(0x20) = CONST 
    0x1a13e: v1a13e = ADD v1a13c(0x20), v1a13b
    0x1a140: RETURN v1a137, v1a13e

}

function burn(uint256)() public {
    Begin block 0x305
    prev=[], succ=[0x30d, 0x311]
    =================================
    0x306: v306 = CALLVALUE 
    0x308: v308 = ISZERO v306
    0x309: v309(0x311) = CONST 
    0x30c: JUMPI v309(0x311), v308

    Begin block 0x30d
    prev=[0x305], succ=[]
    =================================
    0x30d: v30d(0x0) = CONST 
    0x310: REVERT v30d(0x0), v30d(0x0)

    Begin block 0x311
    prev=[0x305], succ=[0x324, 0x328]
    =================================
    0x313: v313(0x1a160) = CONST 
    0x316: v316(0x4) = CONST 
    0x319: v319 = CALLDATASIZE 
    0x31a: v31a = SUB v319, v316(0x4)
    0x31b: v31b(0x20) = CONST 
    0x31e: v31e = LT v31a, v31b(0x20)
    0x31f: v31f = ISZERO v31e
    0x320: v320(0x328) = CONST 
    0x323: JUMPI v320(0x328), v31f

    Begin block 0x324
    prev=[0x311], succ=[]
    =================================
    0x324: v324(0x0) = CONST 
    0x327: REVERT v324(0x0), v324(0x0)

    Begin block 0x328
    prev=[0x311], succ=[0x981]
    =================================
    0x32a: v32a = CALLDATALOAD v316(0x4)
    0x32b: v32b(0x981) = CONST 
    0x32e: JUMP v32b(0x981)

    Begin block 0x981
    prev=[0x328], succ=[0x997]
    =================================
    0x982: v982(0x5) = CONST 
    0x984: v984 = SLOAD v982(0x5)
    0x985: v985(0x0) = CONST 
    0x988: v988(0x997) = CONST 
    0x98d: v98d(0xffffffff) = CONST 
    0x992: v992(0x108c) = CONST 
    0x995: v995(0x108c) = AND v992(0x108c), v98d(0xffffffff)
    0x996: v996_0 = CALLPRIVATE v995(0x108c), v32a, v984, v988(0x997)

    Begin block 0x997
    prev=[0x981], succ=[0x9ba]
    =================================
    0x998: v998(0x5) = CONST 
    0x99a: SSTORE v998(0x5), v996_0
    0x99b: v99b = CALLER 
    0x99c: v99c(0x0) = CONST 
    0x9a0: MSTORE v99c(0x0), v99b
    0x9a1: v9a1(0x8) = CONST 
    0x9a3: v9a3(0x20) = CONST 
    0x9a5: MSTORE v9a3(0x20), v9a1(0x8)
    0x9a6: v9a6(0x40) = CONST 
    0x9a9: v9a9 = SHA3 v99c(0x0), v9a6(0x40)
    0x9aa: v9aa = SLOAD v9a9
    0x9ab: v9ab(0x9ba) = CONST 
    0x9b0: v9b0(0xffffffff) = CONST 
    0x9b5: v9b5(0x108c) = CONST 
    0x9b8: v9b8(0x108c) = AND v9b5(0x108c), v9b0(0xffffffff)
    0x9b9: v9b9_0 = CALLPRIVATE v9b8(0x108c), v32a, v9aa, v9ab(0x9ba)

    Begin block 0x9ba
    prev=[0x997], succ=[0x1a160]
    =================================
    0x9bb: v9bb = CALLER 
    0x9bc: v9bc(0x0) = CONST 
    0x9c0: MSTORE v9bc(0x0), v9bb
    0x9c1: v9c1(0x8) = CONST 
    0x9c3: v9c3(0x20) = CONST 
    0x9c7: MSTORE v9c3(0x20), v9c1(0x8)
    0x9c8: v9c8(0x40) = CONST 
    0x9cd: v9cd = SHA3 v9bc(0x0), v9c8(0x40)
    0x9cf: v9cf = SLOAD v9cd
    0x9d3: v9d3 = SUB v9cf, v9b9_0
    0x9d6: SSTORE v9cd, v9d3
    0x9d8: v9d8 = MLOAD v9c8(0x40)
    0x9db: MSTORE v9d8, v32a
    0x9dd: v9dd = MLOAD v9c8(0x40)
    0x9e0: v9e0(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xa05: va05 = SUB v9d8, v9dd
    0xa06: va06 = ADD va05, v9c3(0x20)
    0xa08: LOG2 v9dd, va06, v9e0(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v9bb
    0xa0a: va0a(0x1) = CONST 
    0xa0f: JUMP v313(0x1a160)

    Begin block 0x1a160
    prev=[0x9ba], succ=[]
    =================================
    0x1a161: v1a161(0x40) = CONST 
    0x1a164: v1a164 = MLOAD v1a161(0x40)
    0x1a166: v1a166 = ISZERO va0a(0x1)
    0x1a167: v1a167 = ISZERO v1a166
    0x1a169: MSTORE v1a164, v1a167
    0x1a16a: v1a16a = MLOAD v1a161(0x40)
    0x1a16e: v1a16e = SUB v1a164, v1a16a
    0x1a16f: v1a16f(0x20) = CONST 
    0x1a171: v1a171 = ADD v1a16f(0x20), v1a16e
    0x1a173: RETURN v1a16a, v1a171

}

function getPoolBalances()() public {
    Begin block 0x32f
    prev=[], succ=[0x337, 0x33b]
    =================================
    0x330: v330 = CALLVALUE 
    0x332: v332 = ISZERO v330
    0x333: v333(0x33b) = CONST 
    0x336: JUMPI v333(0x33b), v332

    Begin block 0x337
    prev=[0x32f], succ=[]
    =================================
    0x337: v337(0x0) = CONST 
    0x33a: REVERT v337(0x0), v337(0x0)

    Begin block 0x33b
    prev=[0x32f], succ=[0x344]
    =================================
    0x33d: v33d(0x344) = CONST 
    0x340: v340(0xa10) = CONST 
    0x343: v343_0, v343_1 = CALLPRIVATE v340(0xa10), v33d(0x344)

    Begin block 0x344
    prev=[0x33b], succ=[]
    =================================
    0x345: v345(0x40) = CONST 
    0x348: v348 = MLOAD v345(0x40)
    0x34b: MSTORE v348, v343_1
    0x34c: v34c(0x20) = CONST 
    0x34f: v34f = ADD v348, v34c(0x20)
    0x353: MSTORE v34f, v343_0
    0x355: v355 = MLOAD v345(0x40)
    0x359: v359 = SUB v348, v355
    0x35a: v35a = ADD v359, v345(0x40)
    0x35c: RETURN v355, v35a

}

function balanceOf(address)() public {
    Begin block 0x35d
    prev=[], succ=[0x365, 0x369]
    =================================
    0x35e: v35e = CALLVALUE 
    0x360: v360 = ISZERO v35e
    0x361: v361(0x369) = CONST 
    0x364: JUMPI v361(0x369), v360

    Begin block 0x365
    prev=[0x35d], succ=[]
    =================================
    0x365: v365(0x0) = CONST 
    0x368: REVERT v365(0x0), v365(0x0)

    Begin block 0x369
    prev=[0x35d], succ=[0x37c, 0x380]
    =================================
    0x36b: v36b(0x1a193) = CONST 
    0x36e: v36e(0x4) = CONST 
    0x371: v371 = CALLDATASIZE 
    0x372: v372 = SUB v371, v36e(0x4)
    0x373: v373(0x20) = CONST 
    0x376: v376 = LT v372, v373(0x20)
    0x377: v377 = ISZERO v376
    0x378: v378(0x380) = CONST 
    0x37b: JUMPI v378(0x380), v377

    Begin block 0x37c
    prev=[0x369], succ=[]
    =================================
    0x37c: v37c(0x0) = CONST 
    0x37f: REVERT v37c(0x0), v37c(0x0)

    Begin block 0x380
    prev=[0x369], succ=[0x1a193]
    =================================
    0x382: v382 = CALLDATALOAD v36e(0x4)
    0x383: v383(0x1) = CONST 
    0x385: v385(0x1) = CONST 
    0x387: v387(0xa0) = CONST 
    0x389: v389(0x10000000000000000000000000000000000000000) = SHL v387(0xa0), v385(0x1)
    0x38a: v38a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v389(0x10000000000000000000000000000000000000000), v383(0x1)
    0x38b: v38b = AND v38a(0xffffffffffffffffffffffffffffffffffffffff), v382
    0x38c: v38c(0xa2f) = CONST 
    0x38f: v38f_0 = CALLPRIVATE v38c(0xa2f), v38b, v36b(0x1a193)

    Begin block 0x1a193
    prev=[0x380], succ=[]
    =================================
    0x1a194: v1a194(0x40) = CONST 
    0x1a197: v1a197 = MLOAD v1a194(0x40)
    0x1a19a: MSTORE v1a197, v38f_0
    0x1a19b: v1a19b = MLOAD v1a194(0x40)
    0x1a19f: v1a19f = SUB v1a197, v1a19b
    0x1a1a0: v1a1a0(0x20) = CONST 
    0x1a1a2: v1a1a2 = ADD v1a1a0(0x20), v1a19f
    0x1a1a4: RETURN v1a19b, v1a1a2

}

function acceptOwnership()() public {
    Begin block 0x390
    prev=[], succ=[0x398, 0x39c]
    =================================
    0x391: v391 = CALLVALUE 
    0x393: v393 = ISZERO v391
    0x394: v394(0x39c) = CONST 
    0x397: JUMPI v394(0x39c), v393

    Begin block 0x398
    prev=[0x390], succ=[]
    =================================
    0x398: v398(0x0) = CONST 
    0x39b: REVERT v398(0x0), v398(0x0)

    Begin block 0x39c
    prev=[0x390], succ=[0xa4a]
    =================================
    0x39e: v39e(0x1a1c4) = CONST 
    0x3a1: v3a1(0xa4a) = CONST 
    0x3a4: JUMP v3a1(0xa4a)

    Begin block 0xa4a
    prev=[0x39c], succ=[0xa5d, 0xa61]
    =================================
    0xa4b: va4b(0x1) = CONST 
    0xa4d: va4d = SLOAD va4b(0x1)
    0xa4e: va4e(0x1) = CONST 
    0xa50: va50(0x1) = CONST 
    0xa52: va52(0xa0) = CONST 
    0xa54: va54(0x10000000000000000000000000000000000000000) = SHL va52(0xa0), va50(0x1)
    0xa55: va55(0xffffffffffffffffffffffffffffffffffffffff) = SUB va54(0x10000000000000000000000000000000000000000), va4e(0x1)
    0xa56: va56 = AND va55(0xffffffffffffffffffffffffffffffffffffffff), va4d
    0xa57: va57 = CALLER 
    0xa58: va58 = EQ va57, va56
    0xa59: va59(0xa61) = CONST 
    0xa5c: JUMPI va59(0xa61), va58

    Begin block 0xa5d
    prev=[0xa4a], succ=[]
    =================================
    0xa5d: va5d(0x0) = CONST 
    0xa60: REVERT va5d(0x0), va5d(0x0)

    Begin block 0xa61
    prev=[0xa4a], succ=[0x1a1c4]
    =================================
    0xa62: va62(0x1) = CONST 
    0xa64: va64 = SLOAD va62(0x1)
    0xa65: va65(0x0) = CONST 
    0xa68: va68 = SLOAD va65(0x0)
    0xa69: va69(0x40) = CONST 
    0xa6b: va6b = MLOAD va69(0x40)
    0xa6c: va6c(0x1) = CONST 
    0xa6e: va6e(0x1) = CONST 
    0xa70: va70(0xa0) = CONST 
    0xa72: va72(0x10000000000000000000000000000000000000000) = SHL va70(0xa0), va6e(0x1)
    0xa73: va73(0xffffffffffffffffffffffffffffffffffffffff) = SUB va72(0x10000000000000000000000000000000000000000), va6c(0x1)
    0xa76: va76 = AND va73(0xffffffffffffffffffffffffffffffffffffffff), va64
    0xa7a: va7a = AND va68, va73(0xffffffffffffffffffffffffffffffffffffffff)
    0xa7c: va7c(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xa9e: LOG3 va6b, va65(0x0), va7c(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), va7a, va76
    0xa9f: va9f(0x1) = CONST 
    0xaa2: vaa2 = SLOAD va9f(0x1)
    0xaa3: vaa3(0x0) = CONST 
    0xaa6: vaa6 = SLOAD vaa3(0x0)
    0xaa7: vaa7(0x1) = CONST 
    0xaa9: vaa9(0x1) = CONST 
    0xaab: vaab(0xa0) = CONST 
    0xaad: vaad(0x10000000000000000000000000000000000000000) = SHL vaab(0xa0), vaa9(0x1)
    0xaae: vaae(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaad(0x10000000000000000000000000000000000000000), vaa7(0x1)
    0xaaf: vaaf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vaae(0xffffffffffffffffffffffffffffffffffffffff)
    0xab2: vab2 = AND vaaf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vaa6
    0xab3: vab3(0x1) = CONST 
    0xab5: vab5(0x1) = CONST 
    0xab7: vab7(0xa0) = CONST 
    0xab9: vab9(0x10000000000000000000000000000000000000000) = SHL vab7(0xa0), vab5(0x1)
    0xaba: vaba(0xffffffffffffffffffffffffffffffffffffffff) = SUB vab9(0x10000000000000000000000000000000000000000), vab3(0x1)
    0xabc: vabc = AND vaa2, vaba(0xffffffffffffffffffffffffffffffffffffffff)
    0xabd: vabd = OR vabc, vab2
    0xac0: SSTORE vaa3(0x0), vabd
    0xac1: vac1 = AND vaaf(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vaa2
    0xac3: SSTORE va9f(0x1), vac1
    0xac4: JUMP v39e(0x1a1c4)

    Begin block 0x1a1c4
    prev=[0xa61], succ=[]
    =================================
    0x1a1c5: STOP 

}

function owner()() public {
    Begin block 0x3a7
    prev=[], succ=[0x3af, 0x3b3]
    =================================
    0x3a8: v3a8 = CALLVALUE 
    0x3aa: v3aa = ISZERO v3a8
    0x3ab: v3ab(0x3b3) = CONST 
    0x3ae: JUMPI v3ab(0x3b3), v3aa

    Begin block 0x3af
    prev=[0x3a7], succ=[]
    =================================
    0x3af: v3af(0x0) = CONST 
    0x3b2: REVERT v3af(0x0), v3af(0x0)

    Begin block 0x3b3
    prev=[0x3a7], succ=[0xac5]
    =================================
    0x3b5: v3b5(0x1a1e5) = CONST 
    0x3b8: v3b8(0xac5) = CONST 
    0x3bb: JUMP v3b8(0xac5)

    Begin block 0xac5
    prev=[0x3b3], succ=[0x1a1e5]
    =================================
    0xac6: vac6(0x0) = CONST 
    0xac8: vac8 = SLOAD vac6(0x0)
    0xac9: vac9(0x1) = CONST 
    0xacb: vacb(0x1) = CONST 
    0xacd: vacd(0xa0) = CONST 
    0xacf: vacf(0x10000000000000000000000000000000000000000) = SHL vacd(0xa0), vacb(0x1)
    0xad0: vad0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vacf(0x10000000000000000000000000000000000000000), vac9(0x1)
    0xad1: vad1 = AND vad0(0xffffffffffffffffffffffffffffffffffffffff), vac8
    0xad3: JUMP v3b5(0x1a1e5)

    Begin block 0x1a1e5
    prev=[0xac5], succ=[]
    =================================
    0x1a1e6: v1a1e6(0x40) = CONST 
    0x1a1e9: v1a1e9 = MLOAD v1a1e6(0x40)
    0x1a1ea: v1a1ea(0x1) = CONST 
    0x1a1ec: v1a1ec(0x1) = CONST 
    0x1a1ee: v1a1ee(0xa0) = CONST 
    0x1a1f0: v1a1f0(0x10000000000000000000000000000000000000000) = SHL v1a1ee(0xa0), v1a1ec(0x1)
    0x1a1f1: v1a1f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1a1f0(0x10000000000000000000000000000000000000000), v1a1ea(0x1)
    0x1a1f4: v1a1f4 = AND vad1, v1a1f1(0xffffffffffffffffffffffffffffffffffffffff)
    0x1a1f6: MSTORE v1a1e9, v1a1f4
    0x1a1f7: v1a1f7 = MLOAD v1a1e6(0x40)
    0x1a1fb: v1a1fb = SUB v1a1e9, v1a1f7
    0x1a1fc: v1a1fc(0x20) = CONST 
    0x1a1fe: v1a1fe = ADD v1a1fc(0x20), v1a1fb
    0x1a200: RETURN v1a1f7, v1a1fe

}

function symbol()() public {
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
    prev=[0x3d8], succ=[0x1a220]
    =================================
    0x3e6: v3e6(0x1a220) = CONST 
    0x3e9: v3e9(0xad4) = CONST 
    0x3ec: v3ec_0, v3ec_1 = CALLPRIVATE v3e9(0xad4), v3e6(0x1a220)

    Begin block 0x1a220
    prev=[0x3e4], succ=[0x1830x3d8]
    =================================
    0x1a221: v1a221(0x40) = CONST 
    0x1a224: v1a224 = MLOAD v1a221(0x40)
    0x1a225: v1a225(0x20) = CONST 
    0x1a229: MSTORE v1a224, v1a225(0x20)
    0x1a22b: v1a22b = MLOAD v3ec_0
    0x1a22e: v1a22e = ADD v1a224, v1a225(0x20)
    0x1a22f: MSTORE v1a22e, v1a22b
    0x1a231: v1a231 = MLOAD v3ec_0
    0x1a238: v1a238 = ADD v1a224, v1a221(0x40)
    0x1a23b: v1a23b = ADD v3ec_0, v1a225(0x20)
    0x1a240: v1a240(0x0) = CONST 
    0x1c84f: v1c84f(0x183) = CONST 
    0x1c86f: JUMP v1c84f(0x183)

    Begin block 0x1830x3d8
    prev=[0x1a220, 0x18c0x3d8], succ=[0x19b0x3d8, 0x18c0x3d8]
    =================================
    0x1830x3d8_0x0: v1833d8_0 = PHI v1a240(0x0), v3d8196
    0x1860x3d8: v3d8186 = LT v1833d8_0, v1a231
    0x1870x3d8: v3d8187 = ISZERO v3d8186
    0x1880x3d8: v3d8188(0x19b) = CONST 
    0x18b0x3d8: JUMPI v3d8188(0x19b), v3d8187

    Begin block 0x19b0x3d8
    prev=[0x1830x3d8], succ=[0x1af0x3d8, 0x1c80x3d8]
    =================================
    0x1a40x3d8: v3d81a4 = ADD v1a231, v1a238
    0x1a60x3d8: v3d81a6(0x1f) = CONST 
    0x1a80x3d8: v3d81a8 = AND v3d81a6(0x1f), v1a231
    0x1aa0x3d8: v3d81aa = ISZERO v3d81a8
    0x1ab0x3d8: v3d81ab(0x1c8) = CONST 
    0x1ae0x3d8: JUMPI v3d81ab(0x1c8), v3d81aa

    Begin block 0x1af0x3d8
    prev=[0x19b0x3d8], succ=[0x1c80x3d8]
    =================================
    0x1b10x3d8: v3d81b1 = SUB v3d81a4, v3d81a8
    0x1b30x3d8: v3d81b3 = MLOAD v3d81b1
    0x1b40x3d8: v3d81b4(0x1) = CONST 
    0x1b70x3d8: v3d81b7(0x20) = CONST 
    0x1b90x3d8: v3d81b9 = SUB v3d81b7(0x20), v3d81a8
    0x1ba0x3d8: v3d81ba(0x100) = CONST 
    0x1bd0x3d8: v3d81bd = EXP v3d81ba(0x100), v3d81b9
    0x1be0x3d8: v3d81be = SUB v3d81bd, v3d81b4(0x1)
    0x1bf0x3d8: v3d81bf = NOT v3d81be
    0x1c00x3d8: v3d81c0 = AND v3d81bf, v3d81b3
    0x1c20x3d8: MSTORE v3d81b1, v3d81c0
    0x1c30x3d8: v3d81c3(0x20) = CONST 
    0x1c50x3d8: v3d81c5 = ADD v3d81c3(0x20), v3d81b1
    0x31900x3d8: v3d83190(0x1c8) = CONST 
    0x31b00x3d8: JUMP v3d83190(0x1c8)

    Begin block 0x1c80x3d8
    prev=[0x19b0x3d8, 0x1af0x3d8], succ=[]
    =================================
    0x1c80x3d8_0x1: v1c83d8_1 = PHI v3d81c5, v3d81a4
    0x1ce0x3d8: v3d81ce(0x40) = CONST 
    0x1d00x3d8: v3d81d0 = MLOAD v3d81ce(0x40)
    0x1d30x3d8: v3d81d3 = SUB v1c83d8_1, v3d81d0
    0x1d50x3d8: RETURN v3d81d0, v3d81d3

    Begin block 0x18c0x3d8
    prev=[0x1830x3d8], succ=[0x1830x3d8]
    =================================
    0x18c0x3d8_0x0: v18c3d8_0 = PHI v1a240(0x0), v3d8196
    0x18e0x3d8: v3d818e = ADD v18c3d8_0, v1a23b
    0x18f0x3d8: v3d818f = MLOAD v3d818e
    0x1920x3d8: v3d8192 = ADD v18c3d8_0, v1a238
    0x1930x3d8: MSTORE v3d8192, v3d818f
    0x1940x3d8: v3d8194(0x20) = CONST 
    0x1960x3d8: v3d8196 = ADD v3d8194(0x20), v18c3d8_0
    0x1970x3d8: v3d8197(0x183) = CONST 
    0x19a0x3d8: JUMP v3d8197(0x183)

}

function transfer(address,uint256)() public {
    Begin block 0x3ed
    prev=[], succ=[0x3f5, 0x3f9]
    =================================
    0x3ee: v3ee = CALLVALUE 
    0x3f0: v3f0 = ISZERO v3ee
    0x3f1: v3f1(0x3f9) = CONST 
    0x3f4: JUMPI v3f1(0x3f9), v3f0

    Begin block 0x3f5
    prev=[0x3ed], succ=[]
    =================================
    0x3f5: v3f5(0x0) = CONST 
    0x3f8: REVERT v3f5(0x0), v3f5(0x0)

    Begin block 0x3f9
    prev=[0x3ed], succ=[0x40c, 0x410]
    =================================
    0x3fb: v3fb(0x1c88f) = CONST 
    0x3fe: v3fe(0x4) = CONST 
    0x401: v401 = CALLDATASIZE 
    0x402: v402 = SUB v401, v3fe(0x4)
    0x403: v403(0x40) = CONST 
    0x406: v406 = LT v402, v403(0x40)
    0x407: v407 = ISZERO v406
    0x408: v408(0x410) = CONST 
    0x40b: JUMPI v408(0x410), v407

    Begin block 0x40c
    prev=[0x3f9], succ=[]
    =================================
    0x40c: v40c(0x0) = CONST 
    0x40f: REVERT v40c(0x0), v40c(0x0)

    Begin block 0x410
    prev=[0x3f9], succ=[0xb2c]
    =================================
    0x412: v412(0x1) = CONST 
    0x414: v414(0x1) = CONST 
    0x416: v416(0xa0) = CONST 
    0x418: v418(0x10000000000000000000000000000000000000000) = SHL v416(0xa0), v414(0x1)
    0x419: v419(0xffffffffffffffffffffffffffffffffffffffff) = SUB v418(0x10000000000000000000000000000000000000000), v412(0x1)
    0x41b: v41b = CALLDATALOAD v3fe(0x4)
    0x41c: v41c = AND v41b, v419(0xffffffffffffffffffffffffffffffffffffffff)
    0x41e: v41e(0x20) = CONST 
    0x420: v420 = ADD v41e(0x20), v3fe(0x4)
    0x421: v421 = CALLDATALOAD v420
    0x422: v422(0xb2c) = CONST 
    0x425: JUMP v422(0xb2c)

    Begin block 0xb2c
    prev=[0x410], succ=[0xb3d, 0xb41]
    =================================
    0xb2d: vb2d(0x0) = CONST 
    0xb2f: vb2f(0x1) = CONST 
    0xb31: vb31(0x1) = CONST 
    0xb33: vb33(0xa0) = CONST 
    0xb35: vb35(0x10000000000000000000000000000000000000000) = SHL vb33(0xa0), vb31(0x1)
    0xb36: vb36(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb35(0x10000000000000000000000000000000000000000), vb2f(0x1)
    0xb38: vb38 = AND v41c, vb36(0xffffffffffffffffffffffffffffffffffffffff)
    0xb39: vb39(0xb41) = CONST 
    0xb3c: JUMPI vb39(0xb41), vb38

    Begin block 0xb3d
    prev=[0xb2c], succ=[]
    =================================
    0xb3d: vb3d(0x0) = CONST 
    0xb40: REVERT vb3d(0x0), vb3d(0x0)

    Begin block 0xb41
    prev=[0xb2c], succ=[0xb53, 0xb62]
    =================================
    0xb42: vb42(0x1) = CONST 
    0xb44: vb44(0x1) = CONST 
    0xb46: vb46(0xa0) = CONST 
    0xb48: vb48(0x10000000000000000000000000000000000000000) = SHL vb46(0xa0), vb44(0x1)
    0xb49: vb49(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb48(0x10000000000000000000000000000000000000000), vb42(0x1)
    0xb4b: vb4b = AND v41c, vb49(0xffffffffffffffffffffffffffffffffffffffff)
    0xb4c: vb4c = ADDRESS 
    0xb4d: vb4d = EQ vb4c, vb4b
    0xb4e: vb4e = ISZERO vb4d
    0xb4f: vb4f(0xb62) = CONST 
    0xb52: JUMPI vb4f(0xb62), vb4e

    Begin block 0xb53
    prev=[0xb41], succ=[0xb5b]
    =================================
    0xb53: vb53(0xb5b) = CONST 
    0xb57: vb57(0xeb9) = CONST 
    0xb5a: vb5a_0, vb5a_1 = CALLPRIVATE vb57(0xeb9), v421, vb53(0xb5b)

    Begin block 0xb5b
    prev=[0xb53], succ=[0xbf8]
    =================================
    0xb5e: vb5e(0xbf8) = CONST 
    0xb61: JUMP vb5e(0xbf8)

    Begin block 0xbf8
    prev=[0xb5b, 0xbb4], succ=[0x1c88f]
    =================================
    0xbfa: vbfa(0x1) = CONST 
    0xc00: JUMP v3fb(0x1c88f)

    Begin block 0x1c88f
    prev=[0xbf8], succ=[]
    =================================
    0x1c890: v1c890(0x40) = CONST 
    0x1c893: v1c893 = MLOAD v1c890(0x40)
    0x1c895: v1c895 = ISZERO vbfa(0x1)
    0x1c896: v1c896 = ISZERO v1c895
    0x1c898: MSTORE v1c893, v1c896
    0x1c899: v1c899 = MLOAD v1c890(0x40)
    0x1c89d: v1c89d = SUB v1c893, v1c899
    0x1c89e: v1c89e(0x20) = CONST 
    0x1c8a0: v1c8a0 = ADD v1c89e(0x20), v1c89d
    0x1c8a2: RETURN v1c899, v1c8a0

    Begin block 0xb62
    prev=[0xb41], succ=[0xb82]
    =================================
    0xb63: vb63 = CALLER 
    0xb64: vb64(0x0) = CONST 
    0xb68: MSTORE vb64(0x0), vb63
    0xb69: vb69(0x8) = CONST 
    0xb6b: vb6b(0x20) = CONST 
    0xb6d: MSTORE vb6b(0x20), vb69(0x8)
    0xb6e: vb6e(0x40) = CONST 
    0xb71: vb71 = SHA3 vb64(0x0), vb6e(0x40)
    0xb72: vb72 = SLOAD vb71
    0xb73: vb73(0xb82) = CONST 
    0xb78: vb78(0xffffffff) = CONST 
    0xb7d: vb7d(0x108c) = CONST 
    0xb80: vb80(0x108c) = AND vb7d(0x108c), vb78(0xffffffff)
    0xb81: vb81_0 = CALLPRIVATE vb80(0x108c), v421, vb72, vb73(0xb82)

    Begin block 0xb82
    prev=[0xb62], succ=[0xbb4]
    =================================
    0xb83: vb83 = CALLER 
    0xb84: vb84(0x0) = CONST 
    0xb88: MSTORE vb84(0x0), vb83
    0xb89: vb89(0x8) = CONST 
    0xb8b: vb8b(0x20) = CONST 
    0xb8d: MSTORE vb8b(0x20), vb89(0x8)
    0xb8e: vb8e(0x40) = CONST 
    0xb92: vb92 = SHA3 vb84(0x0), vb8e(0x40)
    0xb96: SSTORE vb92, vb81_0
    0xb97: vb97(0x1) = CONST 
    0xb99: vb99(0x1) = CONST 
    0xb9b: vb9b(0xa0) = CONST 
    0xb9d: vb9d(0x10000000000000000000000000000000000000000) = SHL vb9b(0xa0), vb99(0x1)
    0xb9e: vb9e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb9d(0x10000000000000000000000000000000000000000), vb97(0x1)
    0xba0: vba0 = AND v41c, vb9e(0xffffffffffffffffffffffffffffffffffffffff)
    0xba2: MSTORE vb84(0x0), vba0
    0xba3: vba3 = SHA3 vb84(0x0), vb8e(0x40)
    0xba4: vba4 = SLOAD vba3
    0xba5: vba5(0xbb4) = CONST 
    0xbaa: vbaa(0xffffffff) = CONST 
    0xbaf: vbaf(0x10a1) = CONST 
    0xbb2: vbb2(0x10a1) = AND vbaf(0x10a1), vbaa(0xffffffff)
    0xbb3: vbb3_0 = CALLPRIVATE vbb2(0x10a1), v421, vba4, vba5(0xbb4)

    Begin block 0xbb4
    prev=[0xb82], succ=[0xbf8]
    =================================
    0xbb5: vbb5(0x1) = CONST 
    0xbb7: vbb7(0x1) = CONST 
    0xbb9: vbb9(0xa0) = CONST 
    0xbbb: vbbb(0x10000000000000000000000000000000000000000) = SHL vbb9(0xa0), vbb7(0x1)
    0xbbc: vbbc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbbb(0x10000000000000000000000000000000000000000), vbb5(0x1)
    0xbbe: vbbe = AND v41c, vbbc(0xffffffffffffffffffffffffffffffffffffffff)
    0xbbf: vbbf(0x0) = CONST 
    0xbc3: MSTORE vbbf(0x0), vbbe
    0xbc4: vbc4(0x8) = CONST 
    0xbc6: vbc6(0x20) = CONST 
    0xbca: MSTORE vbc6(0x20), vbc4(0x8)
    0xbcb: vbcb(0x40) = CONST 
    0xbd0: vbd0 = SHA3 vbbf(0x0), vbcb(0x40)
    0xbd4: SSTORE vbd0, vbb3_0
    0xbd6: vbd6 = MLOAD vbcb(0x40)
    0xbd9: MSTORE vbd6, v421
    0xbdb: vbdb = MLOAD vbcb(0x40)
    0xbde: vbde = CALLER 
    0xbe0: vbe0(0x0) = CONST 
    0xbe3: vbe3 = MLOAD vbe0(0x0)
    0xbe4: vbe4(0x20) = CONST 
    0xbe6: vbe6(0x1374) = CONST 
    0xbee: MSTORE vbe0(0x0), vbe3
    0xbf2: vbf2 = SUB vbd6, vbdb
    0xbf5: vbf5 = ADD vbc6(0x20), vbf2
    0xbf7: LOG3 vbdb, vbf5, v5adce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vbde, vbbe
    0x7790: v7790(0xbf8) = CONST 
    0x77b0: JUMP v7790(0xbf8)
    0x5adce: v5adce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

}

function inflateEtherPool()() public {
    Begin block 0x426
    prev=[], succ=[0xc01]
    =================================
    0x427: v427(0x1c8c2) = CONST 
    0x42a: v42a(0xc01) = CONST 
    0x42d: JUMP v42a(0xc01)

    Begin block 0xc01
    prev=[0x426], succ=[0x1c8c2]
    =================================
    0xc02: vc02(0x1) = CONST 
    0xc05: JUMP v427(0x1c8c2)

    Begin block 0x1c8c2
    prev=[0xc01], succ=[]
    =================================
    0x1c8c3: v1c8c3(0x40) = CONST 
    0x1c8c6: v1c8c6 = MLOAD v1c8c3(0x40)
    0x1c8c8: v1c8c8 = ISZERO vc02(0x1)
    0x1c8c9: v1c8c9 = ISZERO v1c8c8
    0x1c8cb: MSTORE v1c8c6, v1c8c9
    0x1c8cc: v1c8cc = MLOAD v1c8c3(0x40)
    0x1c8d0: v1c8d0 = SUB v1c8c6, v1c8cc
    0x1c8d1: v1c8d1(0x20) = CONST 
    0x1c8d3: v1c8d3 = ADD v1c8d1(0x20), v1c8d0
    0x1c8d5: RETURN v1c8cc, v1c8d3

}

function approveAndCall(address,uint256,bytes)() public {
    Begin block 0x42e
    prev=[], succ=[0x436, 0x43a]
    =================================
    0x42f: v42f = CALLVALUE 
    0x431: v431 = ISZERO v42f
    0x432: v432(0x43a) = CONST 
    0x435: JUMPI v432(0x43a), v431

    Begin block 0x436
    prev=[0x42e], succ=[]
    =================================
    0x436: v436(0x0) = CONST 
    0x439: REVERT v436(0x0), v436(0x0)

    Begin block 0x43a
    prev=[0x42e], succ=[0x44d, 0x451]
    =================================
    0x43c: v43c(0x1c8f5) = CONST 
    0x43f: v43f(0x4) = CONST 
    0x442: v442 = CALLDATASIZE 
    0x443: v443 = SUB v442, v43f(0x4)
    0x444: v444(0x60) = CONST 
    0x447: v447 = LT v443, v444(0x60)
    0x448: v448 = ISZERO v447
    0x449: v449(0x451) = CONST 
    0x44c: JUMPI v449(0x451), v448

    Begin block 0x44d
    prev=[0x43a], succ=[]
    =================================
    0x44d: v44d(0x0) = CONST 
    0x450: REVERT v44d(0x0), v44d(0x0)

    Begin block 0x451
    prev=[0x43a], succ=[0x47d, 0x481]
    =================================
    0x452: v452(0x1) = CONST 
    0x454: v454(0x1) = CONST 
    0x456: v456(0xa0) = CONST 
    0x458: v458(0x10000000000000000000000000000000000000000) = SHL v456(0xa0), v454(0x1)
    0x459: v459(0xffffffffffffffffffffffffffffffffffffffff) = SUB v458(0x10000000000000000000000000000000000000000), v452(0x1)
    0x45b: v45b = CALLDATALOAD v43f(0x4)
    0x45c: v45c = AND v45b, v459(0xffffffffffffffffffffffffffffffffffffffff)
    0x45e: v45e(0x20) = CONST 
    0x461: v461 = ADD v43f(0x4), v45e(0x20)
    0x462: v462 = CALLDATALOAD v461
    0x465: v465 = ADD v43f(0x4), v443
    0x467: v467(0x60) = CONST 
    0x46a: v46a = ADD v43f(0x4), v467(0x60)
    0x46b: v46b(0x40) = CONST 
    0x46e: v46e = ADD v43f(0x4), v46b(0x40)
    0x46f: v46f = CALLDATALOAD v46e
    0x470: v470(0x100000000) = CONST 
    0x477: v477 = GT v46f, v470(0x100000000)
    0x478: v478 = ISZERO v477
    0x479: v479(0x481) = CONST 
    0x47c: JUMPI v479(0x481), v478

    Begin block 0x47d
    prev=[0x451], succ=[]
    =================================
    0x47d: v47d(0x0) = CONST 
    0x480: REVERT v47d(0x0), v47d(0x0)

    Begin block 0x481
    prev=[0x451], succ=[0x48f, 0x493]
    =================================
    0x483: v483 = ADD v43f(0x4), v46f
    0x485: v485(0x20) = CONST 
    0x488: v488 = ADD v483, v485(0x20)
    0x489: v489 = GT v488, v465
    0x48a: v48a = ISZERO v489
    0x48b: v48b(0x493) = CONST 
    0x48e: JUMPI v48b(0x493), v48a

    Begin block 0x48f
    prev=[0x481], succ=[]
    =================================
    0x48f: v48f(0x0) = CONST 
    0x492: REVERT v48f(0x0), v48f(0x0)

    Begin block 0x493
    prev=[0x481], succ=[0x4b1, 0x4b5]
    =================================
    0x495: v495 = CALLDATALOAD v483
    0x497: v497(0x20) = CONST 
    0x499: v499 = ADD v497(0x20), v483
    0x49c: v49c(0x1) = CONST 
    0x49f: v49f = MUL v495, v49c(0x1)
    0x4a1: v4a1 = ADD v499, v49f
    0x4a2: v4a2 = GT v4a1, v465
    0x4a3: v4a3(0x100000000) = CONST 
    0x4aa: v4aa = GT v495, v4a3(0x100000000)
    0x4ab: v4ab = OR v4aa, v4a2
    0x4ac: v4ac = ISZERO v4ab
    0x4ad: v4ad(0x4b5) = CONST 
    0x4b0: JUMPI v4ad(0x4b5), v4ac

    Begin block 0x4b1
    prev=[0x493], succ=[]
    =================================
    0x4b1: v4b1(0x0) = CONST 
    0x4b4: REVERT v4b1(0x0), v4b1(0x0)

    Begin block 0x4b5
    prev=[0x493], succ=[0xc06]
    =================================
    0x4ba: v4ba(0x1f) = CONST 
    0x4bc: v4bc = ADD v4ba(0x1f), v495
    0x4bd: v4bd(0x20) = CONST 
    0x4c1: v4c1 = DIV v4bc, v4bd(0x20)
    0x4c2: v4c2 = MUL v4c1, v4bd(0x20)
    0x4c3: v4c3(0x20) = CONST 
    0x4c5: v4c5 = ADD v4c3(0x20), v4c2
    0x4c6: v4c6(0x40) = CONST 
    0x4c8: v4c8 = MLOAD v4c6(0x40)
    0x4cb: v4cb = ADD v4c8, v4c5
    0x4cc: v4cc(0x40) = CONST 
    0x4ce: MSTORE v4cc(0x40), v4cb
    0x4d6: MSTORE v4c8, v495
    0x4d7: v4d7(0x20) = CONST 
    0x4d9: v4d9 = ADD v4d7(0x20), v4c8
    0x4df: CALLDATACOPY v4d9, v499, v495
    0x4e0: v4e0(0x0) = CONST 
    0x4e3: v4e3 = ADD v4d9, v495
    0x4e7: MSTORE v4e3, v4e0(0x0)
    0x4ec: v4ec(0xc06) = CONST 
    0x4f5: JUMP v4ec(0xc06)

    Begin block 0xc06
    prev=[0x4b5], succ=[0xcc5]
    =================================
    0xc07: vc07 = CALLER 
    0xc08: vc08(0x0) = CONST 
    0xc0c: MSTORE vc08(0x0), vc07
    0xc0d: vc0d(0x9) = CONST 
    0xc0f: vc0f(0x20) = CONST 
    0xc13: MSTORE vc0f(0x20), vc0d(0x9)
    0xc14: vc14(0x40) = CONST 
    0xc18: vc18 = SHA3 vc08(0x0), vc14(0x40)
    0xc19: vc19(0x1) = CONST 
    0xc1b: vc1b(0x1) = CONST 
    0xc1d: vc1d(0xa0) = CONST 
    0xc1f: vc1f(0x10000000000000000000000000000000000000000) = SHL vc1d(0xa0), vc1b(0x1)
    0xc20: vc20(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc1f(0x10000000000000000000000000000000000000000), vc19(0x1)
    0xc22: vc22 = AND v45c, vc20(0xffffffffffffffffffffffffffffffffffffffff)
    0xc25: MSTORE vc08(0x0), vc22
    0xc28: MSTORE vc0f(0x20), vc18
    0xc2b: vc2b = SHA3 vc08(0x0), vc14(0x40)
    0xc2e: SSTORE vc2b, v462
    0xc30: vc30 = MLOAD vc14(0x40)
    0xc33: MSTORE vc30, v462
    0xc35: vc35 = MLOAD vc14(0x40)
    0xc3c: vc3c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xc60: vc60 = SUB vc30, vc35
    0xc61: vc61 = ADD vc60, vc0f(0x20)
    0xc63: LOG3 vc35, vc61, vc3c(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), vc07, vc22
    0xc64: vc64(0x40) = CONST 
    0xc66: vc66 = MLOAD vc64(0x40)
    0xc67: vc67(0x8f4ffcb1) = CONST 
    0xc6c: vc6c(0xe0) = CONST 
    0xc6e: vc6e(0x8f4ffcb100000000000000000000000000000000000000000000000000000000) = SHL vc6c(0xe0), vc67(0x8f4ffcb1)
    0xc70: MSTORE vc66, vc6e(0x8f4ffcb100000000000000000000000000000000000000000000000000000000)
    0xc71: vc71 = CALLER 
    0xc72: vc72(0x4) = CONST 
    0xc75: vc75 = ADD vc66, vc72(0x4)
    0xc78: MSTORE vc75, vc71
    0xc79: vc79(0x24) = CONST 
    0xc7c: vc7c = ADD vc66, vc79(0x24)
    0xc7f: MSTORE vc7c, v462
    0xc80: vc80 = ADDRESS 
    0xc81: vc81(0x44) = CONST 
    0xc84: vc84 = ADD vc66, vc81(0x44)
    0xc87: MSTORE vc84, vc80
    0xc88: vc88(0x80) = CONST 
    0xc8a: vc8a(0x64) = CONST 
    0xc8d: vc8d = ADD vc66, vc8a(0x64)
    0xc90: MSTORE vc8d, vc88(0x80)
    0xc92: vc92 = MLOAD v4c8
    0xc93: vc93(0x84) = CONST 
    0xc96: vc96 = ADD vc66, vc93(0x84)
    0xc97: MSTORE vc96, vc92
    0xc99: vc99 = MLOAD v4c8
    0xc9a: vc9a(0x1) = CONST 
    0xc9c: vc9c(0x1) = CONST 
    0xc9e: vc9e(0xa0) = CONST 
    0xca0: vca0(0x10000000000000000000000000000000000000000) = SHL vc9e(0xa0), vc9c(0x1)
    0xca1: vca1(0xffffffffffffffffffffffffffffffffffffffff) = SUB vca0(0x10000000000000000000000000000000000000000), vc9a(0x1)
    0xca3: vca3 = AND v45c, vca1(0xffffffffffffffffffffffffffffffffffffffff)
    0xca5: vca5(0x8f4ffcb1) = CONST 
    0xcb5: vcb5(0xa4) = CONST 
    0xcb9: vcb9 = ADD vc66, vcb5(0xa4)
    0xcbb: vcbb(0x20) = CONST 
    0xcbe: vcbe = ADD v4c8, vcbb(0x20)
    0xcc3: vcc3(0x0) = CONST 
    0x8190: v8190(0xcc5) = CONST 
    0x81b0: JUMP v8190(0xcc5)

    Begin block 0xcc5
    prev=[0xc06, 0xcce], succ=[0xcce, 0xcdd]
    =================================
    0xcc5_0x0: vcc5_0 = PHI vcc3(0x0), vcd8
    0xcc8: vcc8 = LT vcc5_0, vc99
    0xcc9: vcc9 = ISZERO vcc8
    0xcca: vcca(0xcdd) = CONST 
    0xccd: JUMPI vcca(0xcdd), vcc9

    Begin block 0xcce
    prev=[0xcc5], succ=[0xcc5]
    =================================
    0xcce_0x0: vcce_0 = PHI vcc3(0x0), vcd8
    0xcd0: vcd0 = ADD vcce_0, vcbe
    0xcd1: vcd1 = MLOAD vcd0
    0xcd4: vcd4 = ADD vcce_0, vcb9
    0xcd5: MSTORE vcd4, vcd1
    0xcd6: vcd6(0x20) = CONST 
    0xcd8: vcd8 = ADD vcd6(0x20), vcce_0
    0xcd9: vcd9(0xcc5) = CONST 
    0xcdc: JUMP vcd9(0xcc5)

    Begin block 0xcdd
    prev=[0xcc5], succ=[0xcf1, 0xd0a]
    =================================
    0xce6: vce6 = ADD vc99, vcb9
    0xce8: vce8(0x1f) = CONST 
    0xcea: vcea = AND vce8(0x1f), vc99
    0xcec: vcec = ISZERO vcea
    0xced: vced(0xd0a) = CONST 
    0xcf0: JUMPI vced(0xd0a), vcec

    Begin block 0xcf1
    prev=[0xcdd], succ=[0xd0a]
    =================================
    0xcf3: vcf3 = SUB vce6, vcea
    0xcf5: vcf5 = MLOAD vcf3
    0xcf6: vcf6(0x1) = CONST 
    0xcf9: vcf9(0x20) = CONST 
    0xcfb: vcfb = SUB vcf9(0x20), vcea
    0xcfc: vcfc(0x100) = CONST 
    0xcff: vcff = EXP vcfc(0x100), vcfb
    0xd00: vd00 = SUB vcff, vcf6(0x1)
    0xd01: vd01 = NOT vd00
    0xd02: vd02 = AND vd01, vcf5
    0xd04: MSTORE vcf3, vd02
    0xd05: vd05(0x20) = CONST 
    0xd07: vd07 = ADD vd05(0x20), vcf3
    0x8b90: v8b90(0xd0a) = CONST 
    0x8bb0: JUMP v8b90(0xd0a)

    Begin block 0xd0a
    prev=[0xcdd, 0xcf1], succ=[0xd28, 0xd2c]
    =================================
    0xd0a_0x1: vd0a_1 = PHI vce6, vd07
    0xd13: vd13(0x0) = CONST 
    0xd15: vd15(0x40) = CONST 
    0xd17: vd17 = MLOAD vd15(0x40)
    0xd1a: vd1a = SUB vd0a_1, vd17
    0xd1c: vd1c(0x0) = CONST 
    0xd20: vd20 = EXTCODESIZE vca3
    0xd21: vd21 = ISZERO vd20
    0xd23: vd23 = ISZERO vd21
    0xd24: vd24(0xd2c) = CONST 
    0xd27: JUMPI vd24(0xd2c), vd23

    Begin block 0xd28
    prev=[0xd0a], succ=[]
    =================================
    0xd28: vd28(0x0) = CONST 
    0xd2b: REVERT vd28(0x0), vd28(0x0)

    Begin block 0xd2c
    prev=[0xd0a], succ=[0xd37, 0xd40]
    =================================
    0xd2e: vd2e = GAS 
    0xd2f: vd2f = CALL vd2e, vca3, vd1c(0x0), vd17, vd1a, vd17, vd13(0x0)
    0xd30: vd30 = ISZERO vd2f
    0xd32: vd32 = ISZERO vd30
    0xd33: vd33(0xd40) = CONST 
    0xd36: JUMPI vd33(0xd40), vd32

    Begin block 0xd37
    prev=[0xd2c], succ=[]
    =================================
    0xd37: vd37 = RETURNDATASIZE 
    0xd38: vd38(0x0) = CONST 
    0xd3b: RETURNDATACOPY vd38(0x0), vd38(0x0), vd37
    0xd3c: vd3c = RETURNDATASIZE 
    0xd3d: vd3d(0x0) = CONST 
    0xd3f: REVERT vd3d(0x0), vd3c

    Begin block 0xd40
    prev=[0xd2c], succ=[0x1c8f5]
    =================================
    0xd42: vd42(0x1) = CONST 
    0xd4d: JUMP v43c(0x1c8f5)

    Begin block 0x1c8f5
    prev=[0xd40], succ=[]
    =================================
    0x1c8f6: v1c8f6(0x40) = CONST 
    0x1c8f9: v1c8f9 = MLOAD v1c8f6(0x40)
    0x1c8fb: v1c8fb = ISZERO vd42(0x1)
    0x1c8fc: v1c8fc = ISZERO v1c8fb
    0x1c8fe: MSTORE v1c8f9, v1c8fc
    0x1c8ff: v1c8ff = MLOAD v1c8f6(0x40)
    0x1c903: v1c903 = SUB v1c8f9, v1c8ff
    0x1c904: v1c904(0x20) = CONST 
    0x1c906: v1c906 = ADD v1c904(0x20), v1c903
    0x1c908: RETURN v1c8ff, v1c906

}

function newOwner()() public {
    Begin block 0x4f6
    prev=[], succ=[0x4fe, 0x502]
    =================================
    0x4f7: v4f7 = CALLVALUE 
    0x4f9: v4f9 = ISZERO v4f7
    0x4fa: v4fa(0x502) = CONST 
    0x4fd: JUMPI v4fa(0x502), v4f9

    Begin block 0x4fe
    prev=[0x4f6], succ=[]
    =================================
    0x4fe: v4fe(0x0) = CONST 
    0x501: REVERT v4fe(0x0), v4fe(0x0)

    Begin block 0x502
    prev=[0x4f6], succ=[0xd4e]
    =================================
    0x504: v504(0x1c928) = CONST 
    0x507: v507(0xd4e) = CONST 
    0x50a: JUMP v507(0xd4e)

    Begin block 0xd4e
    prev=[0x502], succ=[0x1c928]
    =================================
    0xd4f: vd4f(0x1) = CONST 
    0xd51: vd51 = SLOAD vd4f(0x1)
    0xd52: vd52(0x1) = CONST 
    0xd54: vd54(0x1) = CONST 
    0xd56: vd56(0xa0) = CONST 
    0xd58: vd58(0x10000000000000000000000000000000000000000) = SHL vd56(0xa0), vd54(0x1)
    0xd59: vd59(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd58(0x10000000000000000000000000000000000000000), vd52(0x1)
    0xd5a: vd5a = AND vd59(0xffffffffffffffffffffffffffffffffffffffff), vd51
    0xd5c: JUMP v504(0x1c928)

    Begin block 0x1c928
    prev=[0xd4e], succ=[]
    =================================
    0x1c929: v1c929(0x40) = CONST 
    0x1c92c: v1c92c = MLOAD v1c929(0x40)
    0x1c92d: v1c92d(0x1) = CONST 
    0x1c92f: v1c92f(0x1) = CONST 
    0x1c931: v1c931(0xa0) = CONST 
    0x1c933: v1c933(0x10000000000000000000000000000000000000000) = SHL v1c931(0xa0), v1c92f(0x1)
    0x1c934: v1c934(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1c933(0x10000000000000000000000000000000000000000), v1c92d(0x1)
    0x1c937: v1c937 = AND vd5a, v1c934(0xffffffffffffffffffffffffffffffffffffffff)
    0x1c939: MSTORE v1c92c, v1c937
    0x1c93a: v1c93a = MLOAD v1c929(0x40)
    0x1c93e: v1c93e = SUB v1c92c, v1c93a
    0x1c93f: v1c93f(0x20) = CONST 
    0x1c941: v1c941 = ADD v1c93f(0x20), v1c93e
    0x1c943: RETURN v1c93a, v1c941

}

function transferAnyERC20Token(address,uint256)() public {
    Begin block 0x50b
    prev=[], succ=[0x513, 0x517]
    =================================
    0x50c: v50c = CALLVALUE 
    0x50e: v50e = ISZERO v50c
    0x50f: v50f(0x517) = CONST 
    0x512: JUMPI v50f(0x517), v50e

    Begin block 0x513
    prev=[0x50b], succ=[]
    =================================
    0x513: v513(0x0) = CONST 
    0x516: REVERT v513(0x0), v513(0x0)

    Begin block 0x517
    prev=[0x50b], succ=[0x52a, 0x52e]
    =================================
    0x519: v519(0x1c963) = CONST 
    0x51c: v51c(0x4) = CONST 
    0x51f: v51f = CALLDATASIZE 
    0x520: v520 = SUB v51f, v51c(0x4)
    0x521: v521(0x40) = CONST 
    0x524: v524 = LT v520, v521(0x40)
    0x525: v525 = ISZERO v524
    0x526: v526(0x52e) = CONST 
    0x529: JUMPI v526(0x52e), v525

    Begin block 0x52a
    prev=[0x517], succ=[]
    =================================
    0x52a: v52a(0x0) = CONST 
    0x52d: REVERT v52a(0x0), v52a(0x0)

    Begin block 0x52e
    prev=[0x517], succ=[0xd5d]
    =================================
    0x530: v530(0x1) = CONST 
    0x532: v532(0x1) = CONST 
    0x534: v534(0xa0) = CONST 
    0x536: v536(0x10000000000000000000000000000000000000000) = SHL v534(0xa0), v532(0x1)
    0x537: v537(0xffffffffffffffffffffffffffffffffffffffff) = SUB v536(0x10000000000000000000000000000000000000000), v530(0x1)
    0x539: v539 = CALLDATALOAD v51c(0x4)
    0x53a: v53a = AND v539, v537(0xffffffffffffffffffffffffffffffffffffffff)
    0x53c: v53c(0x20) = CONST 
    0x53e: v53e = ADD v53c(0x20), v51c(0x4)
    0x53f: v53f = CALLDATALOAD v53e
    0x540: v540(0xd5d) = CONST 
    0x543: JUMP v540(0xd5d)

    Begin block 0xd5d
    prev=[0x52e], succ=[0xd71, 0xd75]
    =================================
    0xd5e: vd5e(0x0) = CONST 
    0xd61: vd61 = SLOAD vd5e(0x0)
    0xd62: vd62(0x1) = CONST 
    0xd64: vd64(0x1) = CONST 
    0xd66: vd66(0xa0) = CONST 
    0xd68: vd68(0x10000000000000000000000000000000000000000) = SHL vd66(0xa0), vd64(0x1)
    0xd69: vd69(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd68(0x10000000000000000000000000000000000000000), vd62(0x1)
    0xd6a: vd6a = AND vd69(0xffffffffffffffffffffffffffffffffffffffff), vd61
    0xd6b: vd6b = CALLER 
    0xd6c: vd6c = EQ vd6b, vd6a
    0xd6d: vd6d(0xd75) = CONST 
    0xd70: JUMPI vd6d(0xd75), vd6c

    Begin block 0xd71
    prev=[0xd5d], succ=[]
    =================================
    0xd71: vd71(0x0) = CONST 
    0xd74: REVERT vd71(0x0), vd71(0x0)

    Begin block 0xd75
    prev=[0xd5d], succ=[0xdc8, 0xdcc]
    =================================
    0xd76: vd76(0x0) = CONST 
    0xd79: vd79 = SLOAD vd76(0x0)
    0xd7a: vd7a(0x40) = CONST 
    0xd7d: vd7d = MLOAD vd7a(0x40)
    0xd7e: vd7e(0xa9059cbb) = CONST 
    0xd83: vd83(0xe0) = CONST 
    0xd85: vd85(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = SHL vd83(0xe0), vd7e(0xa9059cbb)
    0xd87: MSTORE vd7d, vd85(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0xd88: vd88(0x1) = CONST 
    0xd8a: vd8a(0x1) = CONST 
    0xd8c: vd8c(0xa0) = CONST 
    0xd8e: vd8e(0x10000000000000000000000000000000000000000) = SHL vd8c(0xa0), vd8a(0x1)
    0xd8f: vd8f(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd8e(0x10000000000000000000000000000000000000000), vd88(0x1)
    0xd92: vd92 = AND vd8f(0xffffffffffffffffffffffffffffffffffffffff), vd79
    0xd93: vd93(0x4) = CONST 
    0xd96: vd96 = ADD vd7d, vd93(0x4)
    0xd97: MSTORE vd96, vd92
    0xd98: vd98(0x24) = CONST 
    0xd9b: vd9b = ADD vd7d, vd98(0x24)
    0xd9e: MSTORE vd9b, v53f
    0xda0: vda0 = MLOAD vd7a(0x40)
    0xda3: vda3 = AND v53a, vd8f(0xffffffffffffffffffffffffffffffffffffffff)
    0xda5: vda5(0xa9059cbb) = CONST 
    0xdab: vdab(0x44) = CONST 
    0xdaf: vdaf = ADD vd7d, vdab(0x44)
    0xdb1: vdb1(0x20) = CONST 
    0xdb7: vdb7 = SUB vd7d, vda0
    0xdba: vdba = ADD vdab(0x44), vdb7
    0xdc0: vdc0 = EXTCODESIZE vda3
    0xdc1: vdc1 = ISZERO vdc0
    0xdc3: vdc3 = ISZERO vdc1
    0xdc4: vdc4(0xdcc) = CONST 
    0xdc7: JUMPI vdc4(0xdcc), vdc3

    Begin block 0xdc8
    prev=[0xd75], succ=[]
    =================================
    0xdc8: vdc8(0x0) = CONST 
    0xdcb: REVERT vdc8(0x0), vdc8(0x0)

    Begin block 0xdcc
    prev=[0xd75], succ=[0xdd7, 0xde0]
    =================================
    0xdce: vdce = GAS 
    0xdcf: vdcf = CALL vdce, vda3, vd76(0x0), vda0, vdba, vda0, vdb1(0x20)
    0xdd0: vdd0 = ISZERO vdcf
    0xdd2: vdd2 = ISZERO vdd0
    0xdd3: vdd3(0xde0) = CONST 
    0xdd6: JUMPI vdd3(0xde0), vdd2

    Begin block 0xdd7
    prev=[0xdcc], succ=[]
    =================================
    0xdd7: vdd7 = RETURNDATASIZE 
    0xdd8: vdd8(0x0) = CONST 
    0xddb: RETURNDATACOPY vdd8(0x0), vdd8(0x0), vdd7
    0xddc: vddc = RETURNDATASIZE 
    0xddd: vddd(0x0) = CONST 
    0xddf: REVERT vddd(0x0), vddc

    Begin block 0xde0
    prev=[0xdcc], succ=[0xdf2, 0xdf6]
    =================================
    0xde5: vde5(0x40) = CONST 
    0xde7: vde7 = MLOAD vde5(0x40)
    0xde8: vde8 = RETURNDATASIZE 
    0xde9: vde9(0x20) = CONST 
    0xdec: vdec = LT vde8, vde9(0x20)
    0xded: vded = ISZERO vdec
    0xdee: vdee(0xdf6) = CONST 
    0xdf1: JUMPI vdee(0xdf6), vded

    Begin block 0xdf2
    prev=[0xde0], succ=[]
    =================================
    0xdf2: vdf2(0x0) = CONST 
    0xdf5: REVERT vdf2(0x0), vdf2(0x0)

    Begin block 0xdf6
    prev=[0xde0], succ=[0x1c963]
    =================================
    0xdf8: vdf8 = MLOAD vde7
    0xdfe: JUMP v519(0x1c963)

    Begin block 0x1c963
    prev=[0xdf6], succ=[]
    =================================
    0x1c964: v1c964(0x40) = CONST 
    0x1c967: v1c967 = MLOAD v1c964(0x40)
    0x1c969: v1c969 = ISZERO vdf8
    0x1c96a: v1c96a = ISZERO v1c969
    0x1c96c: MSTORE v1c967, v1c96a
    0x1c96d: v1c96d = MLOAD v1c964(0x40)
    0x1c971: v1c971 = SUB v1c967, v1c96d
    0x1c972: v1c972(0x20) = CONST 
    0x1c974: v1c974 = ADD v1c972(0x20), v1c971
    0x1c976: RETURN v1c96d, v1c974

}

function allowance(address,address)() public {
    Begin block 0x544
    prev=[], succ=[0x54c, 0x550]
    =================================
    0x545: v545 = CALLVALUE 
    0x547: v547 = ISZERO v545
    0x548: v548(0x550) = CONST 
    0x54b: JUMPI v548(0x550), v547

    Begin block 0x54c
    prev=[0x544], succ=[]
    =================================
    0x54c: v54c(0x0) = CONST 
    0x54f: REVERT v54c(0x0), v54c(0x0)

    Begin block 0x550
    prev=[0x544], succ=[0x563, 0x567]
    =================================
    0x552: v552(0x1c996) = CONST 
    0x555: v555(0x4) = CONST 
    0x558: v558 = CALLDATASIZE 
    0x559: v559 = SUB v558, v555(0x4)
    0x55a: v55a(0x40) = CONST 
    0x55d: v55d = LT v559, v55a(0x40)
    0x55e: v55e = ISZERO v55d
    0x55f: v55f(0x567) = CONST 
    0x562: JUMPI v55f(0x567), v55e

    Begin block 0x563
    prev=[0x550], succ=[]
    =================================
    0x563: v563(0x0) = CONST 
    0x566: REVERT v563(0x0), v563(0x0)

    Begin block 0x567
    prev=[0x550], succ=[0xdff]
    =================================
    0x569: v569(0x1) = CONST 
    0x56b: v56b(0x1) = CONST 
    0x56d: v56d(0xa0) = CONST 
    0x56f: v56f(0x10000000000000000000000000000000000000000) = SHL v56d(0xa0), v56b(0x1)
    0x570: v570(0xffffffffffffffffffffffffffffffffffffffff) = SUB v56f(0x10000000000000000000000000000000000000000), v569(0x1)
    0x572: v572 = CALLDATALOAD v555(0x4)
    0x574: v574 = AND v570(0xffffffffffffffffffffffffffffffffffffffff), v572
    0x576: v576(0x20) = CONST 
    0x578: v578 = ADD v576(0x20), v555(0x4)
    0x579: v579 = CALLDATALOAD v578
    0x57a: v57a = AND v579, v570(0xffffffffffffffffffffffffffffffffffffffff)
    0x57b: v57b(0xdff) = CONST 
    0x57e: JUMP v57b(0xdff)

    Begin block 0xdff
    prev=[0x567], succ=[0x1c996]
    =================================
    0xe00: ve00(0x1) = CONST 
    0xe02: ve02(0x1) = CONST 
    0xe04: ve04(0xa0) = CONST 
    0xe06: ve06(0x10000000000000000000000000000000000000000) = SHL ve04(0xa0), ve02(0x1)
    0xe07: ve07(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve06(0x10000000000000000000000000000000000000000), ve00(0x1)
    0xe0a: ve0a = AND ve07(0xffffffffffffffffffffffffffffffffffffffff), v574
    0xe0b: ve0b(0x0) = CONST 
    0xe0f: MSTORE ve0b(0x0), ve0a
    0xe10: ve10(0x9) = CONST 
    0xe12: ve12(0x20) = CONST 
    0xe16: MSTORE ve12(0x20), ve10(0x9)
    0xe17: ve17(0x40) = CONST 
    0xe1b: ve1b = SHA3 ve0b(0x0), ve17(0x40)
    0xe1f: ve1f = AND ve07(0xffffffffffffffffffffffffffffffffffffffff), v57a
    0xe21: MSTORE ve0b(0x0), ve1f
    0xe25: MSTORE ve12(0x20), ve1b
    0xe26: ve26 = SHA3 ve0b(0x0), ve17(0x40)
    0xe27: ve27 = SLOAD ve26
    0xe29: JUMP v552(0x1c996)

    Begin block 0x1c996
    prev=[0xdff], succ=[]
    =================================
    0x1c997: v1c997(0x40) = CONST 
    0x1c99a: v1c99a = MLOAD v1c997(0x40)
    0x1c99d: MSTORE v1c99a, ve27
    0x1c99e: v1c99e = MLOAD v1c997(0x40)
    0x1c9a2: v1c9a2 = SUB v1c99a, v1c99e
    0x1c9a3: v1c9a3(0x20) = CONST 
    0x1c9a5: v1c9a5 = ADD v1c9a3(0x20), v1c9a2
    0x1c9a7: RETURN v1c99e, v1c9a5

}

function getPriceETH_USD()() public {
    Begin block 0x57f
    prev=[], succ=[0x587, 0x58b]
    =================================
    0x580: v580 = CALLVALUE 
    0x582: v582 = ISZERO v580
    0x583: v583(0x58b) = CONST 
    0x586: JUMPI v583(0x58b), v582

    Begin block 0x587
    prev=[0x57f], succ=[]
    =================================
    0x587: v587(0x0) = CONST 
    0x58a: REVERT v587(0x0), v587(0x0)

    Begin block 0x58b
    prev=[0x57f], succ=[0x594]
    =================================
    0x58d: v58d(0x594) = CONST 
    0x590: v590(0xe2a) = CONST 
    0x593: v593_0, v593_1 = CALLPRIVATE v590(0xe2a), v58d(0x594)

    Begin block 0x594
    prev=[0x58b], succ=[]
    =================================
    0x595: v595(0x40) = CONST 
    0x598: v598 = MLOAD v595(0x40)
    0x59b: MSTORE v598, v593_1
    0x59d: v59d = ISZERO v593_0
    0x59e: v59e = ISZERO v59d
    0x59f: v59f(0x20) = CONST 
    0x5a2: v5a2 = ADD v598, v59f(0x20)
    0x5a3: MSTORE v5a2, v59e
    0x5a5: v5a5 = MLOAD v595(0x40)
    0x5a9: v5a9 = SUB v598, v5a5
    0x5aa: v5aa = ADD v5a9, v595(0x40)
    0x5ac: RETURN v5a5, v5aa

}

function getEther(uint256)() public {
    Begin block 0x5ad
    prev=[], succ=[0x5b5, 0x5b9]
    =================================
    0x5ae: v5ae = CALLVALUE 
    0x5b0: v5b0 = ISZERO v5ae
    0x5b1: v5b1(0x5b9) = CONST 
    0x5b4: JUMPI v5b1(0x5b9), v5b0

    Begin block 0x5b5
    prev=[0x5ad], succ=[]
    =================================
    0x5b5: v5b5(0x0) = CONST 
    0x5b8: REVERT v5b5(0x0), v5b5(0x0)

    Begin block 0x5b9
    prev=[0x5ad], succ=[0x5cc, 0x5d0]
    =================================
    0x5bb: v5bb(0x1c9c7) = CONST 
    0x5be: v5be(0x4) = CONST 
    0x5c1: v5c1 = CALLDATASIZE 
    0x5c2: v5c2 = SUB v5c1, v5be(0x4)
    0x5c3: v5c3(0x20) = CONST 
    0x5c6: v5c6 = LT v5c2, v5c3(0x20)
    0x5c7: v5c7 = ISZERO v5c6
    0x5c8: v5c8(0x5d0) = CONST 
    0x5cb: JUMPI v5c8(0x5d0), v5c7

    Begin block 0x5cc
    prev=[0x5b9], succ=[]
    =================================
    0x5cc: v5cc(0x0) = CONST 
    0x5cf: REVERT v5cc(0x0), v5cc(0x0)

    Begin block 0x5d0
    prev=[0x5b9], succ=[0x1c9c7]
    =================================
    0x5d2: v5d2 = CALLDATALOAD v5be(0x4)
    0x5d3: v5d3(0xeb9) = CONST 
    0x5d6: v5d6_0, v5d6_1 = CALLPRIVATE v5d3(0xeb9), v5d2, v5bb(0x1c9c7)

    Begin block 0x1c9c7
    prev=[0x5d0], succ=[]
    =================================
    0x1c9c8: v1c9c8(0x40) = CONST 
    0x1c9cb: v1c9cb = MLOAD v1c9c8(0x40)
    0x1c9cd: v1c9cd = ISZERO v5d6_1
    0x1c9ce: v1c9ce = ISZERO v1c9cd
    0x1c9d0: MSTORE v1c9cb, v1c9ce
    0x1c9d1: v1c9d1(0x20) = CONST 
    0x1c9d4: v1c9d4 = ADD v1c9cb, v1c9d1(0x20)
    0x1c9d8: MSTORE v1c9d4, v5d6_0
    0x1c9da: v1c9da = MLOAD v1c9c8(0x40)
    0x1c9de: v1c9de = SUB v1c9cb, v1c9da
    0x1c9df: v1c9df = ADD v1c9de, v1c9c8(0x40)
    0x1c9e1: RETURN v1c9da, v1c9df

}

function transferOwnership(address)() public {
    Begin block 0x5d7
    prev=[], succ=[0x5df, 0x5e3]
    =================================
    0x5d8: v5d8 = CALLVALUE 
    0x5da: v5da = ISZERO v5d8
    0x5db: v5db(0x5e3) = CONST 
    0x5de: JUMPI v5db(0x5e3), v5da

    Begin block 0x5df
    prev=[0x5d7], succ=[]
    =================================
    0x5df: v5df(0x0) = CONST 
    0x5e2: REVERT v5df(0x0), v5df(0x0)

    Begin block 0x5e3
    prev=[0x5d7], succ=[0x5f6, 0x5fa]
    =================================
    0x5e5: v5e5(0x1ca01) = CONST 
    0x5e8: v5e8(0x4) = CONST 
    0x5eb: v5eb = CALLDATASIZE 
    0x5ec: v5ec = SUB v5eb, v5e8(0x4)
    0x5ed: v5ed(0x20) = CONST 
    0x5f0: v5f0 = LT v5ec, v5ed(0x20)
    0x5f1: v5f1 = ISZERO v5f0
    0x5f2: v5f2(0x5fa) = CONST 
    0x5f5: JUMPI v5f2(0x5fa), v5f1

    Begin block 0x5f6
    prev=[0x5e3], succ=[]
    =================================
    0x5f6: v5f6(0x0) = CONST 
    0x5f9: REVERT v5f6(0x0), v5f6(0x0)

    Begin block 0x5fa
    prev=[0x5e3], succ=[0x1013]
    =================================
    0x5fc: v5fc = CALLDATALOAD v5e8(0x4)
    0x5fd: v5fd(0x1) = CONST 
    0x5ff: v5ff(0x1) = CONST 
    0x601: v601(0xa0) = CONST 
    0x603: v603(0x10000000000000000000000000000000000000000) = SHL v601(0xa0), v5ff(0x1)
    0x604: v604(0xffffffffffffffffffffffffffffffffffffffff) = SUB v603(0x10000000000000000000000000000000000000000), v5fd(0x1)
    0x605: v605 = AND v604(0xffffffffffffffffffffffffffffffffffffffff), v5fc
    0x606: v606(0x1013) = CONST 
    0x609: JUMP v606(0x1013)

    Begin block 0x1013
    prev=[0x5fa], succ=[0x1026, 0x102a]
    =================================
    0x1014: v1014(0x0) = CONST 
    0x1016: v1016 = SLOAD v1014(0x0)
    0x1017: v1017(0x1) = CONST 
    0x1019: v1019(0x1) = CONST 
    0x101b: v101b(0xa0) = CONST 
    0x101d: v101d(0x10000000000000000000000000000000000000000) = SHL v101b(0xa0), v1019(0x1)
    0x101e: v101e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v101d(0x10000000000000000000000000000000000000000), v1017(0x1)
    0x101f: v101f = AND v101e(0xffffffffffffffffffffffffffffffffffffffff), v1016
    0x1020: v1020 = CALLER 
    0x1021: v1021 = EQ v1020, v101f
    0x1022: v1022(0x102a) = CONST 
    0x1025: JUMPI v1022(0x102a), v1021

    Begin block 0x1026
    prev=[0x1013], succ=[]
    =================================
    0x1026: v1026(0x0) = CONST 
    0x1029: REVERT v1026(0x0), v1026(0x0)

    Begin block 0x102a
    prev=[0x1013], succ=[0x1ca01]
    =================================
    0x102b: v102b(0x1) = CONST 
    0x102e: v102e = SLOAD v102b(0x1)
    0x102f: v102f(0x1) = CONST 
    0x1031: v1031(0x1) = CONST 
    0x1033: v1033(0xa0) = CONST 
    0x1035: v1035(0x10000000000000000000000000000000000000000) = SHL v1033(0xa0), v1031(0x1)
    0x1036: v1036(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1035(0x10000000000000000000000000000000000000000), v102f(0x1)
    0x1037: v1037(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v1036(0xffffffffffffffffffffffffffffffffffffffff)
    0x1038: v1038 = AND v1037(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v102e
    0x1039: v1039(0x1) = CONST 
    0x103b: v103b(0x1) = CONST 
    0x103d: v103d(0xa0) = CONST 
    0x103f: v103f(0x10000000000000000000000000000000000000000) = SHL v103d(0xa0), v103b(0x1)
    0x1040: v1040(0xffffffffffffffffffffffffffffffffffffffff) = SUB v103f(0x10000000000000000000000000000000000000000), v1039(0x1)
    0x1044: v1044 = AND v1040(0xffffffffffffffffffffffffffffffffffffffff), v605
    0x1048: v1048 = OR v1044, v1038
    0x104a: SSTORE v102b(0x1), v1048
    0x104b: JUMP v5e5(0x1ca01)

    Begin block 0x1ca01
    prev=[0x102a], succ=[]
    =================================
    0x1ca02: STOP 

}

function 0x60a(v60aarg0) private {
    Begin block 0x60a
    prev=[], succ=[0x1cd2a]
    =================================
    0x60b: v60b(0x0) = CONST 
    0x60e: v60e(0x652) = CONST 
    0x611: v611(0x186a0) = CONST 
    0x615: v615(0x1ca22) = CONST 
    0x618: v618(0x636) = CONST 
    0x61b: v61b = ADDRESS 
    0x61c: v61c = BALANCE v61b
    0x61e: v61e = CALLVALUE 
    0x620: v620(0xffffffff) = CONST 
    0x625: v625(0x104c) = CONST 
    0x628: v628(0x104c) = AND v625(0x104c), v620(0xffffffff)
    0x629: v629_0 = CALLPRIVATE v628(0x104c), v611(0x186a0), v61e, v3b90(0x1cd2a)
    0x3b90: v3b90(0x1cd2a) = CONST 

    Begin block 0x1cd2a
    prev=[0x60a], succ=[0x636]
    =================================
    0x1cd2c: v1cd2c(0xffffffff) = CONST 
    0x1cd31: v1cd31(0x106d) = CONST 
    0x1cd34: v1cd34(0x106d) = AND v1cd31(0x106d), v1cd2c(0xffffffff)
    0x1cd35: v1cd35_0 = CALLPRIVATE v1cd34(0x106d), v61c, v629_0, v618(0x636)

    Begin block 0x636
    prev=[0x1cd2a], succ=[0x1ca22]
    =================================
    0x637: v637 = ADDRESS 
    0x638: v638(0x0) = CONST 
    0x63c: MSTORE v638(0x0), v637
    0x63d: v63d(0x8) = CONST 
    0x63f: v63f(0x20) = CONST 
    0x641: MSTORE v63f(0x20), v63d(0x8)
    0x642: v642(0x40) = CONST 
    0x645: v645 = SHA3 v638(0x0), v642(0x40)
    0x646: v646 = SLOAD v645
    0x648: v648(0xffffffff) = CONST 
    0x64d: v64d(0x104c) = CONST 
    0x650: v650(0x104c) = AND v64d(0x104c), v648(0xffffffff)
    0x651: v651_0 = CALLPRIVATE v650(0x104c), v1cd35_0, v646, v615(0x1ca22)

    Begin block 0x1ca22
    prev=[0x636], succ=[0x652]
    =================================
    0x1ca24: v1ca24(0xffffffff) = CONST 
    0x1ca29: v1ca29(0x106d) = CONST 
    0x1ca2c: v1ca2c(0x106d) = AND v1ca29(0x106d), v1ca24(0xffffffff)
    0x1ca2d: v1ca2d_0 = CALLPRIVATE v1ca2c(0x106d), v611(0x186a0), v651_0, v60e(0x652)

    Begin block 0x652
    prev=[0x1ca22], succ=[0x675]
    =================================
    0x653: v653 = ADDRESS 
    0x654: v654(0x0) = CONST 
    0x658: MSTORE v654(0x0), v653
    0x659: v659(0x8) = CONST 
    0x65b: v65b(0x20) = CONST 
    0x65d: MSTORE v65b(0x20), v659(0x8)
    0x65e: v65e(0x40) = CONST 
    0x661: v661 = SHA3 v654(0x0), v65e(0x40)
    0x662: v662 = SLOAD v661
    0x666: v666(0x675) = CONST 
    0x66b: v66b(0xffffffff) = CONST 
    0x670: v670(0x108c) = CONST 
    0x673: v673(0x108c) = AND v670(0x108c), v66b(0xffffffff)
    0x674: v674_0 = CALLPRIVATE v673(0x108c), v1ca2d_0, v662, v666(0x675)

    Begin block 0x675
    prev=[0x652], succ=[0x69e]
    =================================
    0x676: v676 = ADDRESS 
    0x677: v677(0x0) = CONST 
    0x67b: MSTORE v677(0x0), v676
    0x67c: v67c(0x8) = CONST 
    0x67e: v67e(0x20) = CONST 
    0x680: MSTORE v67e(0x20), v67c(0x8)
    0x681: v681(0x40) = CONST 
    0x685: v685 = SHA3 v677(0x0), v681(0x40)
    0x689: SSTORE v685, v674_0
    0x68a: v68a = CALLER 
    0x68c: MSTORE v677(0x0), v68a
    0x68d: v68d = SHA3 v677(0x0), v681(0x40)
    0x68e: v68e = SLOAD v68d
    0x68f: v68f(0x69e) = CONST 
    0x694: v694(0xffffffff) = CONST 
    0x699: v699(0x10a1) = CONST 
    0x69c: v69c(0x10a1) = AND v699(0x10a1), v694(0xffffffff)
    0x69d: v69d_0 = CALLPRIVATE v69c(0x10a1), v1ca2d_0, v68e, v68f(0x69e)

    Begin block 0x69e
    prev=[0x675], succ=[0x726, 0x1ca4d]
    =================================
    0x69f: v69f = CALLER 
    0x6a0: v6a0(0x0) = CONST 
    0x6a4: MSTORE v6a0(0x0), v69f
    0x6a5: v6a5(0x8) = CONST 
    0x6a7: v6a7(0x20) = CONST 
    0x6ab: MSTORE v6a7(0x20), v6a5(0x8)
    0x6ac: v6ac(0x40) = CONST 
    0x6b1: v6b1 = SHA3 v6a0(0x0), v6ac(0x40)
    0x6b5: SSTORE v6b1, v69d_0
    0x6b7: v6b7 = MLOAD v6ac(0x40)
    0x6b8: v6b8 = CALLVALUE 
    0x6ba: MSTORE v6b7, v6b8
    0x6bd: v6bd = ADD v6b7, v6a7(0x20)
    0x6c0: MSTORE v6bd, v1ca2d_0
    0x6c2: v6c2 = MLOAD v6ac(0x40)
    0x6c5: v6c5(0xd5ee694c0bab078223a60a453ca307d033dbf16e1d491ecf996bff9b08cac962) = CONST 
    0x6ea: v6ea = SUB v6b7, v6c2
    0x6ed: v6ed = ADD v6ac(0x40), v6ea
    0x6ef: LOG2 v6c2, v6ed, v6c5(0xd5ee694c0bab078223a60a453ca307d033dbf16e1d491ecf996bff9b08cac962), v69f
    0x6f0: v6f0(0x40) = CONST 
    0x6f3: v6f3 = MLOAD v6f0(0x40)
    0x6f6: MSTORE v6f3, v1ca2d_0
    0x6f8: v6f8 = MLOAD v6f0(0x40)
    0x6f9: v6f9 = CALLER 
    0x6fb: v6fb = ADDRESS 
    0x6fd: v6fd(0x0) = CONST 
    0x700: v700 = MLOAD v6fd(0x0)
    0x701: v701(0x20) = CONST 
    0x703: v703(0x1374) = CONST 
    0x70b: MSTORE v6fd(0x0), v700
    0x70f: v70f = SUB v6f3, v6f8
    0x710: v710(0x20) = CONST 
    0x712: v712 = ADD v710(0x20), v70f
    0x714: LOG3 v6f8, v712, v585ce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v6fb, v6f9
    0x715: v715(0x1) = CONST 
    0x719: v719(0x7) = CONST 
    0x71b: v71b = SLOAD v719(0x7)
    0x71c: v71c(0x6) = CONST 
    0x71e: v71e = SLOAD v71c(0x6)
    0x71f: v71f = ADD v71e, v71b
    0x720: v720 = TIMESTAMP 
    0x721: v721 = LT v720, v71f
    0x722: v722(0x1ca4d) = CONST 
    0x725: JUMPI v722(0x1ca4d), v721
    0x585ce: v585ce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x726
    prev=[0x69e], succ=[0x72d]
    =================================
    0x726: v726(0x72d) = CONST 
    0x729: v729(0x10b1) = CONST 
    0x72c: v72c_0 = CALLPRIVATE v729(0x10b1), v726(0x72d)

    Begin block 0x72d
    prev=[0x726], succ=[0x1cd07]
    =================================
    0x4590: v4590(0x1cd07) = CONST 
    0x45b0: JUMP v4590(0x1cd07)

    Begin block 0x1cd07
    prev=[0x72d], succ=[]
    =================================
    0x1cd0a: RETURNPRIVATE v60aarg0, v1ca2d_0, v715(0x1)

    Begin block 0x1ca4d
    prev=[0x69e], succ=[]
    =================================
    0x1ca50: RETURNPRIVATE v60aarg0, v1ca2d_0, v715(0x1)

}

function 0x733(v733arg0) private {
    Begin block 0x733
    prev=[], succ=[0x773, 0x1ca70]
    =================================
    0x734: v734(0x3) = CONST 
    0x737: v737 = SLOAD v734(0x3)
    0x738: v738(0x40) = CONST 
    0x73b: v73b = MLOAD v738(0x40)
    0x73c: v73c(0x20) = CONST 
    0x73e: v73e(0x2) = CONST 
    0x740: v740(0x1) = CONST 
    0x743: v743 = AND v737, v740(0x1)
    0x744: v744 = ISZERO v743
    0x745: v745(0x100) = CONST 
    0x748: v748 = MUL v745(0x100), v744
    0x749: v749(0x0) = CONST 
    0x74b: v74b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT v749(0x0)
    0x74c: v74c = ADD v74b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), v748
    0x74f: v74f = AND v737, v74c
    0x753: v753 = DIV v74f, v73e(0x2)
    0x754: v754(0x1f) = CONST 
    0x757: v757 = ADD v753, v754(0x1f)
    0x75a: v75a = DIV v757, v73c(0x20)
    0x75c: v75c = MUL v73c(0x20), v75a
    0x75e: v75e = ADD v73b, v75c
    0x760: v760 = ADD v73c(0x20), v75e
    0x763: MSTORE v738(0x40), v760
    0x766: MSTORE v73b, v753
    0x76a: v76a = ADD v73b, v73c(0x20)
    0x76e: v76e = ISZERO v753
    0x76f: v76f(0x1ca70) = CONST 
    0x772: JUMPI v76f(0x1ca70), v76e

    Begin block 0x773
    prev=[0x733], succ=[0x77b, 0x78e0x733]
    =================================
    0x774: v774(0x1f) = CONST 
    0x776: v776 = LT v774(0x1f), v753
    0x777: v777(0x78e) = CONST 
    0x77a: JUMPI v777(0x78e), v776

    Begin block 0x77b
    prev=[0x773], succ=[0x1ca97]
    =================================
    0x77b: v77b(0x100) = CONST 
    0x780: v780 = SLOAD v734(0x3)
    0x781: v781 = DIV v780, v77b(0x100)
    0x782: v782 = MUL v781, v77b(0x100)
    0x784: MSTORE v76a, v782
    0x786: v786(0x20) = CONST 
    0x788: v788 = ADD v786(0x20), v76a
    0x78a: v78a(0x1ca97) = CONST 
    0x78d: JUMP v78a(0x1ca97)

    Begin block 0x1ca97
    prev=[0x77b], succ=[]
    =================================
    0x1ca9e: RETURNPRIVATE v733arg0, v73b, v733arg0

    Begin block 0x78e0x733
    prev=[0x773], succ=[0x79c0x733]
    =================================
    0x7900x733: v733790 = ADD v76a, v753
    0x7930x733: v733793(0x0) = CONST 
    0x7950x733: MSTORE v733793(0x0), v734(0x3)
    0x7960x733: v733796(0x20) = CONST 
    0x7980x733: v733798(0x0) = CONST 
    0x79a0x733: v73379a = SHA3 v733798(0x0), v733796(0x20)
    0x4f900x733: v7334f90(0x79c) = CONST 
    0x4fb00x733: JUMP v7334f90(0x79c)

    Begin block 0x79c0x733
    prev=[0x79c0x733, 0x78e0x733], succ=[0x7b00x733, 0x79c0x733]
    =================================
    0x79c0x733_0x0: v79c733_0 = PHI v76a, v7337a8
    0x79c0x733_0x1: v79c733_1 = PHI v73379a, v7337a4
    0x79e0x733: v73379e = SLOAD v79c733_1
    0x7a00x733: MSTORE v79c733_0, v73379e
    0x7a20x733: v7337a2(0x1) = CONST 
    0x7a40x733: v7337a4 = ADD v7337a2(0x1), v79c733_1
    0x7a60x733: v7337a6(0x20) = CONST 
    0x7a80x733: v7337a8 = ADD v7337a6(0x20), v79c733_0
    0x7ab0x733: v7337ab = GT v733790, v7337a8
    0x7ac0x733: v7337ac(0x79c) = CONST 
    0x7af0x733: JUMPI v7337ac(0x79c), v7337ab

    Begin block 0x7b00x733
    prev=[0x79c0x733], succ=[0x1cd550x733]
    =================================
    0x7b20x733: v7337b2 = SUB v7337a8, v733790
    0x7b30x733: v7337b3(0x1f) = CONST 
    0x7b50x733: v7337b5 = AND v7337b3(0x1f), v7337b2
    0x7b70x733: v7337b7 = ADD v733790, v7337b5
    0x59900x733: v7335990(0x1cd55) = CONST 
    0x59b00x733: JUMP v7335990(0x1cd55)

    Begin block 0x1cd550x733
    prev=[0x7b00x733], succ=[]
    =================================
    0x1cd5c0x733: RETURNPRIVATE v733arg0, v73b, v733arg0

    Begin block 0x1ca70
    prev=[0x733], succ=[]
    =================================
    0x1ca77: RETURNPRIVATE v733arg0, v73b, v733arg0

}

function 0x7c1(v7c1arg0, v7c1arg1, v7c1arg2) private {
    Begin block 0x7c1
    prev=[], succ=[0x1cd7c]
    =================================
    0x7c2: v7c2 = CALLER 
    0x7c3: v7c3(0x0) = CONST 
    0x7c7: MSTORE v7c3(0x0), v7c2
    0x7c8: v7c8(0x9) = CONST 
    0x7ca: v7ca(0x20) = CONST 
    0x7ce: MSTORE v7ca(0x20), v7c8(0x9)
    0x7cf: v7cf(0x40) = CONST 
    0x7d3: v7d3 = SHA3 v7c3(0x0), v7cf(0x40)
    0x7d4: v7d4(0x1) = CONST 
    0x7d6: v7d6(0x1) = CONST 
    0x7d8: v7d8(0xa0) = CONST 
    0x7da: v7da(0x10000000000000000000000000000000000000000) = SHL v7d8(0xa0), v7d6(0x1)
    0x7db: v7db(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7da(0x10000000000000000000000000000000000000000), v7d4(0x1)
    0x7dd: v7dd = AND v7c1arg1, v7db(0xffffffffffffffffffffffffffffffffffffffff)
    0x7e0: MSTORE v7c3(0x0), v7dd
    0x7e3: MSTORE v7ca(0x20), v7d3
    0x7e6: v7e6 = SHA3 v7c3(0x0), v7cf(0x40)
    0x7e9: SSTORE v7e6, v7c1arg0
    0x7eb: v7eb = MLOAD v7cf(0x40)
    0x7ee: MSTORE v7eb, v7c1arg0
    0x7f0: v7f0 = MLOAD v7cf(0x40)
    0x7f7: v7f7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x81b: v81b = SUB v7eb, v7f0
    0x81c: v81c = ADD v81b, v7ca(0x20)
    0x81e: LOG3 v7f0, v81c, v7f7(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v7c2, v7dd
    0x820: v820(0x1) = CONST 
    0x6390: v6390(0x1cd7c) = CONST 
    0x63b0: JUMP v6390(0x1cd7c)

    Begin block 0x1cd7c
    prev=[0x7c1], succ=[]
    =================================
    0x1cd81: RETURNPRIVATE v7c1arg2, v820(0x1)

}

function 0x851(v851arg0) private {
    Begin block 0x851
    prev=[], succ=[0x1cda1]
    =================================
    0x852: v852(0x5) = CONST 
    0x854: v854 = SLOAD v852(0x5)
    0x6d90: v6d90(0x1cda1) = CONST 
    0x6db0: JUMP v6d90(0x1cda1)

    Begin block 0x1cda1
    prev=[0x851], succ=[]
    =================================
    0x1cda3: RETURNPRIVATE v851arg0, v854

}

function 0x95a(v95aarg0) private {
    Begin block 0x95a
    prev=[], succ=[0x96a, 0x971]
    =================================
    0x95b: v95b(0x0) = CONST 
    0x95d: v95d(0x7) = CONST 
    0x95f: v95f = SLOAD v95d(0x7)
    0x960: v960(0x6) = CONST 
    0x962: v962 = SLOAD v960(0x6)
    0x963: v963 = ADD v962, v95f
    0x964: v964 = TIMESTAMP 
    0x965: v965 = LT v964, v963
    0x966: v966(0x971) = CONST 
    0x969: JUMPI v966(0x971), v965

    Begin block 0x96a
    prev=[0x95a], succ=[0x1cabe]
    =================================
    0x96b: v96b(0x0) = CONST 
    0x96d: v96d(0x1cabe) = CONST 
    0x970: JUMP v96d(0x1cabe)

    Begin block 0x1cabe
    prev=[0x96a], succ=[]
    =================================
    0x1cac0: RETURNPRIVATE v95aarg0, v96b(0x0)

    Begin block 0x971
    prev=[0x95a], succ=[0x1cae0]
    =================================
    0x972: v972 = TIMESTAMP 
    0x973: v973(0x7) = CONST 
    0x975: v975 = SLOAD v973(0x7)
    0x976: v976(0x6) = CONST 
    0x978: v978 = SLOAD v976(0x6)
    0x979: v979 = ADD v978, v975
    0x97a: v97a = SUB v979, v972
    0x97d: v97d(0x1cae0) = CONST 
    0x980: JUMP v97d(0x1cae0)

    Begin block 0x1cae0
    prev=[0x971], succ=[]
    =================================
    0x1cae2: RETURNPRIVATE v95aarg0, v97a

}

function 0xa10(va10arg0) private {
    Begin block 0xa10
    prev=[], succ=[0xa27]
    =================================
    0xa11: va11(0x0) = CONST 
    0xa14: va14 = ADDRESS 
    0xa15: va15(0x1) = CONST 
    0xa17: va17(0x1) = CONST 
    0xa19: va19(0xa0) = CONST 
    0xa1b: va1b(0x10000000000000000000000000000000000000000) = SHL va19(0xa0), va17(0x1)
    0xa1c: va1c(0xffffffffffffffffffffffffffffffffffffffff) = SUB va1b(0x10000000000000000000000000000000000000000), va15(0x1)
    0xa1d: va1d = AND va1c(0xffffffffffffffffffffffffffffffffffffffff), va14
    0xa1e: va1e = BALANCE va1d
    0xa1f: va1f(0xa27) = CONST 
    0xa22: va22 = ADDRESS 
    0xa23: va23(0xa2f) = CONST 
    0xa26: va26_0 = CALLPRIVATE va23(0xa2f), va22, va1f(0xa27)

    Begin block 0xa27
    prev=[0xa10], succ=[]
    =================================
    0xa2e: RETURNPRIVATE va10arg0, va26_0, va1e

}

function 0xa2f(va2farg0, va2farg1) private {
    Begin block 0xa2f
    prev=[], succ=[]
    =================================
    0xa30: va30(0x1) = CONST 
    0xa32: va32(0x1) = CONST 
    0xa34: va34(0xa0) = CONST 
    0xa36: va36(0x10000000000000000000000000000000000000000) = SHL va34(0xa0), va32(0x1)
    0xa37: va37(0xffffffffffffffffffffffffffffffffffffffff) = SUB va36(0x10000000000000000000000000000000000000000), va30(0x1)
    0xa38: va38 = AND va37(0xffffffffffffffffffffffffffffffffffffffff), va2farg0
    0xa39: va39(0x0) = CONST 
    0xa3d: MSTORE va39(0x0), va38
    0xa3e: va3e(0x8) = CONST 
    0xa40: va40(0x20) = CONST 
    0xa42: MSTORE va40(0x20), va3e(0x8)
    0xa43: va43(0x40) = CONST 
    0xa46: va46 = SHA3 va39(0x0), va43(0x40)
    0xa47: va47 = SLOAD va46
    0xa49: RETURNPRIVATE va2farg1, va47

}

function 0xad4(vad4arg0) private {
    Begin block 0xad4
    prev=[], succ=[0xb11, 0x1cb02]
    =================================
    0xad5: vad5(0x2) = CONST 
    0xad8: vad8 = SLOAD vad5(0x2)
    0xad9: vad9(0x40) = CONST 
    0xadc: vadc = MLOAD vad9(0x40)
    0xadd: vadd(0x20) = CONST 
    0xadf: vadf(0x1) = CONST 
    0xae2: vae2 = AND vad8, vadf(0x1)
    0xae3: vae3 = ISZERO vae2
    0xae4: vae4(0x100) = CONST 
    0xae7: vae7 = MUL vae4(0x100), vae3
    0xae8: vae8(0x0) = CONST 
    0xaea: vaea(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) = NOT vae8(0x0)
    0xaeb: vaeb = ADD vaea(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff), vae7
    0xaee: vaee = AND vad8, vaeb
    0xaf1: vaf1 = DIV vaee, vad5(0x2)
    0xaf2: vaf2(0x1f) = CONST 
    0xaf5: vaf5 = ADD vaf1, vaf2(0x1f)
    0xaf8: vaf8 = DIV vaf5, vadd(0x20)
    0xafa: vafa = MUL vadd(0x20), vaf8
    0xafc: vafc = ADD vadc, vafa
    0xafe: vafe = ADD vadd(0x20), vafc
    0xb01: MSTORE vad9(0x40), vafe
    0xb04: MSTORE vadc, vaf1
    0xb08: vb08 = ADD vadc, vadd(0x20)
    0xb0c: vb0c = ISZERO vaf1
    0xb0d: vb0d(0x1cb02) = CONST 
    0xb10: JUMPI vb0d(0x1cb02), vb0c

    Begin block 0xb11
    prev=[0xad4], succ=[0xb19, 0x78e0xad4]
    =================================
    0xb12: vb12(0x1f) = CONST 
    0xb14: vb14 = LT vb12(0x1f), vaf1
    0xb15: vb15(0x78e) = CONST 
    0xb18: JUMPI vb15(0x78e), vb14

    Begin block 0xb19
    prev=[0xb11], succ=[0x1cb29]
    =================================
    0xb19: vb19(0x100) = CONST 
    0xb1e: vb1e = SLOAD vad5(0x2)
    0xb1f: vb1f = DIV vb1e, vb19(0x100)
    0xb20: vb20 = MUL vb1f, vb19(0x100)
    0xb22: MSTORE vb08, vb20
    0xb24: vb24(0x20) = CONST 
    0xb26: vb26 = ADD vb24(0x20), vb08
    0xb28: vb28(0x1cb29) = CONST 
    0xb2b: JUMP vb28(0x1cb29)

    Begin block 0x1cb29
    prev=[0xb19], succ=[]
    =================================
    0x1cb30: RETURNPRIVATE vad4arg0, vadc, vad4arg0

    Begin block 0x78e0xad4
    prev=[0xb11], succ=[0x79c0xad4]
    =================================
    0x7900xad4: vad4790 = ADD vb08, vaf1
    0x7930xad4: vad4793(0x0) = CONST 
    0x7950xad4: MSTORE vad4793(0x0), vad5(0x2)
    0x7960xad4: vad4796(0x20) = CONST 
    0x7980xad4: vad4798(0x0) = CONST 
    0x79a0xad4: vad479a = SHA3 vad4798(0x0), vad4796(0x20)
    0x4f900xad4: vad44f90(0x79c) = CONST 
    0x4fb00xad4: JUMP vad44f90(0x79c)

    Begin block 0x79c0xad4
    prev=[0x79c0xad4, 0x78e0xad4], succ=[0x7b00xad4, 0x79c0xad4]
    =================================
    0x79c0xad4_0x0: v79cad4_0 = PHI vb08, vad47a8
    0x79c0xad4_0x1: v79cad4_1 = PHI vad479a, vad47a4
    0x79e0xad4: vad479e = SLOAD v79cad4_1
    0x7a00xad4: MSTORE v79cad4_0, vad479e
    0x7a20xad4: vad47a2(0x1) = CONST 
    0x7a40xad4: vad47a4 = ADD vad47a2(0x1), v79cad4_1
    0x7a60xad4: vad47a6(0x20) = CONST 
    0x7a80xad4: vad47a8 = ADD vad47a6(0x20), v79cad4_0
    0x7ab0xad4: vad47ab = GT vad4790, vad47a8
    0x7ac0xad4: vad47ac(0x79c) = CONST 
    0x7af0xad4: JUMPI vad47ac(0x79c), vad47ab

    Begin block 0x7b00xad4
    prev=[0x79c0xad4], succ=[0x1cd550xad4]
    =================================
    0x7b20xad4: vad47b2 = SUB vad47a8, vad4790
    0x7b30xad4: vad47b3(0x1f) = CONST 
    0x7b50xad4: vad47b5 = AND vad47b3(0x1f), vad47b2
    0x7b70xad4: vad47b7 = ADD vad4790, vad47b5
    0x59900xad4: vad45990(0x1cd55) = CONST 
    0x59b00xad4: JUMP vad45990(0x1cd55)

    Begin block 0x1cd550xad4
    prev=[0x7b00xad4], succ=[]
    =================================
    0x1cd5c0xad4: RETURNPRIVATE vad4arg0, vadc, vad4arg0

    Begin block 0x1cb02
    prev=[0xad4], succ=[]
    =================================
    0x1cb09: RETURNPRIVATE vad4arg0, vadc, vad4arg0

}

function 0xe2a(ve2aarg0) private {
    Begin block 0xe2a
    prev=[], succ=[0xe78, 0xe7c]
    =================================
    0xe2b: ve2b(0x0) = CONST 
    0xe2e: ve2e(0x0) = CONST 
    0xe30: ve30(0xa) = CONST 
    0xe32: ve32(0x0) = CONST 
    0xe35: ve35 = SLOAD ve30(0xa)
    0xe37: ve37(0x100) = CONST 
    0xe3a: ve3a(0x1) = EXP ve37(0x100), ve32(0x0)
    0xe3c: ve3c = DIV ve35, ve3a(0x1)
    0xe3d: ve3d(0x1) = CONST 
    0xe3f: ve3f(0x1) = CONST 
    0xe41: ve41(0xa0) = CONST 
    0xe43: ve43(0x10000000000000000000000000000000000000000) = SHL ve41(0xa0), ve3f(0x1)
    0xe44: ve44(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve43(0x10000000000000000000000000000000000000000), ve3d(0x1)
    0xe45: ve45 = AND ve44(0xffffffffffffffffffffffffffffffffffffffff), ve3c
    0xe46: ve46(0x1) = CONST 
    0xe48: ve48(0x1) = CONST 
    0xe4a: ve4a(0xa0) = CONST 
    0xe4c: ve4c(0x10000000000000000000000000000000000000000) = SHL ve4a(0xa0), ve48(0x1)
    0xe4d: ve4d(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve4c(0x10000000000000000000000000000000000000000), ve46(0x1)
    0xe4e: ve4e = AND ve4d(0xffffffffffffffffffffffffffffffffffffffff), ve45
    0xe4f: ve4f(0x59e02dd7) = CONST 
    0xe54: ve54(0x40) = CONST 
    0xe56: ve56 = MLOAD ve54(0x40)
    0xe58: ve58(0xffffffff) = CONST 
    0xe5d: ve5d(0x59e02dd7) = AND ve58(0xffffffff), ve4f(0x59e02dd7)
    0xe5e: ve5e(0xe0) = CONST 
    0xe60: ve60(0x59e02dd700000000000000000000000000000000000000000000000000000000) = SHL ve5e(0xe0), ve5d(0x59e02dd7)
    0xe62: MSTORE ve56, ve60(0x59e02dd700000000000000000000000000000000000000000000000000000000)
    0xe63: ve63(0x4) = CONST 
    0xe65: ve65 = ADD ve63(0x4), ve56
    0xe66: ve66(0x40) = CONST 
    0xe69: ve69 = MLOAD ve66(0x40)
    0xe6c: ve6c = SUB ve65, ve69
    0xe70: ve70 = EXTCODESIZE ve4e
    0xe71: ve71 = ISZERO ve70
    0xe73: ve73 = ISZERO ve71
    0xe74: ve74(0xe7c) = CONST 
    0xe77: JUMPI ve74(0xe7c), ve73

    Begin block 0xe78
    prev=[0xe2a], succ=[]
    =================================
    0xe78: ve78(0x0) = CONST 
    0xe7b: REVERT ve78(0x0), ve78(0x0)

    Begin block 0xe7c
    prev=[0xe2a], succ=[0xe87, 0xe90]
    =================================
    0xe7e: ve7e = GAS 
    0xe7f: ve7f = STATICCALL ve7e, ve4e, ve69, ve6c, ve69, ve66(0x40)
    0xe80: ve80 = ISZERO ve7f
    0xe82: ve82 = ISZERO ve80
    0xe83: ve83(0xe90) = CONST 
    0xe86: JUMPI ve83(0xe90), ve82

    Begin block 0xe87
    prev=[0xe7c], succ=[]
    =================================
    0xe87: ve87 = RETURNDATASIZE 
    0xe88: ve88(0x0) = CONST 
    0xe8b: RETURNDATACOPY ve88(0x0), ve88(0x0), ve87
    0xe8c: ve8c = RETURNDATASIZE 
    0xe8d: ve8d(0x0) = CONST 
    0xe8f: REVERT ve8d(0x0), ve8c

    Begin block 0xe90
    prev=[0xe7c], succ=[0xea2, 0xea6]
    =================================
    0xe95: ve95(0x40) = CONST 
    0xe97: ve97 = MLOAD ve95(0x40)
    0xe98: ve98 = RETURNDATASIZE 
    0xe99: ve99(0x40) = CONST 
    0xe9c: ve9c = LT ve98, ve99(0x40)
    0xe9d: ve9d = ISZERO ve9c
    0xe9e: ve9e(0xea6) = CONST 
    0xea1: JUMPI ve9e(0xea6), ve9d

    Begin block 0xea2
    prev=[0xe90], succ=[]
    =================================
    0xea2: vea2(0x0) = CONST 
    0xea5: REVERT vea2(0x0), vea2(0x0)

    Begin block 0xea6
    prev=[0xe90], succ=[]
    =================================
    0xea9: vea9 = MLOAD ve97
    0xeaa: veaa(0x20) = CONST 
    0xeae: veae = ADD ve97, veaa(0x20)
    0xeaf: veaf = MLOAD veae
    0xeb8: RETURNPRIVATE ve2aarg0, veaf, vea9

}

function 0xeb9(veb9arg0, veb9arg1) private {
    Begin block 0xeb9
    prev=[], succ=[0xed6]
    =================================
    0xeba: veba(0x0) = CONST 
    0xebd: vebd(0xf03) = CONST 
    0xec0: vec0(0x186a0) = CONST 
    0xec4: vec4(0x1cb50) = CONST 
    0xec7: vec7(0xef5) = CONST 
    0xeca: veca(0xee2) = CONST 
    0xece: vece(0xed6) = CONST 
    0xed1: ved1 = ADDRESS 
    0xed2: ved2(0xa2f) = CONST 
    0xed5: ved5_0 = CALLPRIVATE ved2(0xa2f), ved1, vece(0xed6)

    Begin block 0xed6
    prev=[0xeb9], succ=[0xee2]
    =================================
    0xed8: ved8(0xffffffff) = CONST 
    0xedd: vedd(0x10a1) = CONST 
    0xee0: vee0(0x10a1) = AND vedd(0x10a1), ved8(0xffffffff)
    0xee1: vee1_0 = CALLPRIVATE vee0(0x10a1), veb9arg0, ved5_0, veca(0xee2)

    Begin block 0xee2
    prev=[0xed6], succ=[0x1cb7b]
    =================================
    0xee3: vee3(0x1cb7b) = CONST 
    0xee7: vee7(0x186a0) = CONST 
    0xeeb: veeb(0xffffffff) = CONST 
    0xef0: vef0(0x104c) = CONST 
    0xef3: vef3(0x104c) = AND vef0(0x104c), veeb(0xffffffff)
    0xef4: vef4_0 = CALLPRIVATE vef3(0x104c), vee7(0x186a0), veb9arg0, vee3(0x1cb7b)

    Begin block 0x1cb7b
    prev=[0xee2], succ=[0xef5]
    =================================
    0x1cb7d: v1cb7d(0xffffffff) = CONST 
    0x1cb82: v1cb82(0x106d) = CONST 
    0x1cb85: v1cb85(0x106d) = AND v1cb82(0x106d), v1cb7d(0xffffffff)
    0x1cb86: v1cb86_0 = CALLPRIVATE v1cb85(0x106d), vee1_0, vef4_0, vec7(0xef5)

    Begin block 0xef5
    prev=[0x1cb7b], succ=[0x1cb50]
    =================================
    0xef6: vef6 = ADDRESS 
    0xef7: vef7 = BALANCE vef6
    0xef9: vef9(0xffffffff) = CONST 
    0xefe: vefe(0x104c) = CONST 
    0xf01: vf01(0x104c) = AND vefe(0x104c), vef9(0xffffffff)
    0xf02: vf02_0 = CALLPRIVATE vf01(0x104c), v1cb86_0, vef7, vec4(0x1cb50)

    Begin block 0x1cb50
    prev=[0xef5], succ=[0xf03]
    =================================
    0x1cb52: v1cb52(0xffffffff) = CONST 
    0x1cb57: v1cb57(0x106d) = CONST 
    0x1cb5a: v1cb5a(0x106d) = AND v1cb57(0x106d), v1cb52(0xffffffff)
    0x1cb5b: v1cb5b_0 = CALLPRIVATE v1cb5a(0x106d), vec0(0x186a0), vf02_0, vebd(0xf03)

    Begin block 0xf03
    prev=[0x1cb50], succ=[0xf26]
    =================================
    0xf04: vf04 = ADDRESS 
    0xf05: vf05(0x0) = CONST 
    0xf09: MSTORE vf05(0x0), vf04
    0xf0a: vf0a(0x8) = CONST 
    0xf0c: vf0c(0x20) = CONST 
    0xf0e: MSTORE vf0c(0x20), vf0a(0x8)
    0xf0f: vf0f(0x40) = CONST 
    0xf12: vf12 = SHA3 vf05(0x0), vf0f(0x40)
    0xf13: vf13 = SLOAD vf12
    0xf17: vf17(0xf26) = CONST 
    0xf1c: vf1c(0xffffffff) = CONST 
    0xf21: vf21(0x10a1) = CONST 
    0xf24: vf24(0x10a1) = AND vf21(0x10a1), vf1c(0xffffffff)
    0xf25: vf25_0 = CALLPRIVATE vf24(0x10a1), veb9arg0, vf13, vf17(0xf26)

    Begin block 0xf26
    prev=[0xf03], succ=[0xf4f]
    =================================
    0xf27: vf27 = ADDRESS 
    0xf28: vf28(0x0) = CONST 
    0xf2c: MSTORE vf28(0x0), vf27
    0xf2d: vf2d(0x8) = CONST 
    0xf2f: vf2f(0x20) = CONST 
    0xf31: MSTORE vf2f(0x20), vf2d(0x8)
    0xf32: vf32(0x40) = CONST 
    0xf36: vf36 = SHA3 vf28(0x0), vf32(0x40)
    0xf3a: SSTORE vf36, vf25_0
    0xf3b: vf3b = CALLER 
    0xf3d: MSTORE vf28(0x0), vf3b
    0xf3e: vf3e = SHA3 vf28(0x0), vf32(0x40)
    0xf3f: vf3f = SLOAD vf3e
    0xf40: vf40(0xf4f) = CONST 
    0xf45: vf45(0xffffffff) = CONST 
    0xf4a: vf4a(0x108c) = CONST 
    0xf4d: vf4d(0x108c) = AND vf4a(0x108c), vf45(0xffffffff)
    0xf4e: vf4e_0 = CALLPRIVATE vf4d(0x108c), veb9arg0, vf3f, vf40(0xf4f)

    Begin block 0xf4f
    prev=[0xf26], succ=[0xfe9, 0xff2]
    =================================
    0xf50: vf50 = CALLER 
    0xf51: vf51(0x0) = CONST 
    0xf55: MSTORE vf51(0x0), vf50
    0xf56: vf56(0x8) = CONST 
    0xf58: vf58(0x20) = CONST 
    0xf5c: MSTORE vf58(0x20), vf56(0x8)
    0xf5d: vf5d(0x40) = CONST 
    0xf62: vf62 = SHA3 vf51(0x0), vf5d(0x40)
    0xf66: SSTORE vf62, vf4e_0
    0xf68: vf68 = MLOAD vf5d(0x40)
    0xf6b: MSTORE vf68, veb9arg0
    0xf6e: vf6e = ADD vf68, vf58(0x20)
    0xf71: MSTORE vf6e, v1cb5b_0
    0xf73: vf73 = MLOAD vf5d(0x40)
    0xf76: vf76(0x4d67734d52034739be58f2ad827afa1d76951a0dfcc506b9e92e0f7d99b81507) = CONST 
    0xf9b: vf9b = SUB vf68, vf73
    0xf9e: vf9e = ADD vf5d(0x40), vf9b
    0xfa0: LOG2 vf73, vf9e, vf76(0x4d67734d52034739be58f2ad827afa1d76951a0dfcc506b9e92e0f7d99b81507), vf50
    0xfa1: vfa1(0x40) = CONST 
    0xfa4: vfa4 = MLOAD vfa1(0x40)
    0xfa7: MSTORE vfa4, veb9arg0
    0xfa9: vfa9 = MLOAD vfa1(0x40)
    0xfaa: vfaa = ADDRESS 
    0xfac: vfac = CALLER 
    0xfae: vfae(0x0) = CONST 
    0xfb1: vfb1 = MLOAD vfae(0x0)
    0xfb2: vfb2(0x20) = CONST 
    0xfb4: vfb4(0x1374) = CONST 
    0xfbc: MSTORE vfae(0x0), vfb1
    0xfc0: vfc0 = SUB vfa4, vfa9
    0xfc1: vfc1(0x20) = CONST 
    0xfc3: vfc3 = ADD vfc1(0x20), vfc0
    0xfc5: LOG3 vfa9, vfc3, v5c1ce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vfac, vfaa
    0xfc6: vfc6(0x40) = CONST 
    0xfc8: vfc8 = MLOAD vfc6(0x40)
    0xfc9: vfc9 = CALLER 
    0xfcc: vfcc = ISZERO v1cb5b_0
    0xfcd: vfcd(0x8fc) = CONST 
    0xfd0: vfd0 = MUL vfcd(0x8fc), vfcc
    0xfd4: vfd4(0x0) = CONST 
    0xfdc: vfdc = CALL vfd0, vfc9, v1cb5b_0, vfc8, vfd4(0x0), vfc8, vfd4(0x0)
    0xfe2: vfe2 = ISZERO vfdc
    0xfe4: vfe4 = ISZERO vfe2
    0xfe5: vfe5(0xff2) = CONST 
    0xfe8: JUMPI vfe5(0xff2), vfe4
    0x5c1ce: v5c1ce(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xfe9
    prev=[0xf4f], succ=[]
    =================================
    0xfe9: vfe9 = RETURNDATASIZE 
    0xfea: vfea(0x0) = CONST 
    0xfed: RETURNDATACOPY vfea(0x0), vfea(0x0), vfe9
    0xfee: vfee = RETURNDATASIZE 
    0xfef: vfef(0x0) = CONST 
    0xff1: REVERT vfef(0x0), vfee

    Begin block 0xff2
    prev=[0xf4f], succ=[0x1005, 0x1cba6]
    =================================
    0xff4: vff4(0x1) = CONST 
    0xff8: vff8(0x7) = CONST 
    0xffa: vffa = SLOAD vff8(0x7)
    0xffb: vffb(0x6) = CONST 
    0xffd: vffd = SLOAD vffb(0x6)
    0xffe: vffe = ADD vffd, vffa
    0xfff: vfff = TIMESTAMP 
    0x1000: v1000 = LT vfff, vffe
    0x1001: v1001(0x1cba6) = CONST 
    0x1004: JUMPI v1001(0x1cba6), v1000

    Begin block 0x1005
    prev=[0xff2], succ=[0x100c]
    =================================
    0x1005: v1005(0x100c) = CONST 
    0x1008: v1008(0x10b1) = CONST 
    0x100b: v100b_0 = CALLPRIVATE v1008(0x10b1), v1005(0x100c)

    Begin block 0x100c
    prev=[0x1005], succ=[0x1cdc3]
    =================================
    0x9590: v9590(0x1cdc3) = CONST 
    0x95b0: JUMP v9590(0x1cdc3)

    Begin block 0x1cdc3
    prev=[0x100c], succ=[]
    =================================
    0x1cdc7: RETURNPRIVATE veb9arg1, v1cb5b_0, vff4(0x1)

    Begin block 0x1cba6
    prev=[0xff2], succ=[]
    =================================
    0x1cbaa: RETURNPRIVATE veb9arg1, v1cb5b_0, vff4(0x1)

}

