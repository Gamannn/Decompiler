// ---- Gigahorse recovered facts ----
// Contract: b05_contract_064
// Public functions (22):
//   active()  [0x2fb0c5e]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   burn(uint256)  [0x42966c68]
//   decimals()  [0x313ce567]
//   decreaseApproval(address,uint256)  [0x66188463]
//   fallback()  [0x00000000]
//   finalize()  [0x4bb278f3]
//   increaseApproval(address,uint256)  [0xd73dd623]
//   mintTokens(address,uint256)  [0xf0dda65c]
//   multiSigWallet()  [0x4b8feb4f]
//   name()  [0x6fdde03]
//   oneTokenInWei()  [0x84e3ac94]
//   owner()  [0x8da5cb5b]
//   setTokenPriceInWei(uint256)  [0xb597e784]
//   symbol()  [0x95d89b41]
//   token_creation_cap()  [0x8db1296d]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   withdraw()  [0x3ccfd60b]
// Storage (7 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-19, width 20 bytes (address-sized)   [stor0x4_0_19]
//   slot 0x4, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x4_20_20]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
// Access-guarded functions (5):
//   decreaseApproval(address,uint256) guarded by 0x2
//   fallback() guarded by 0x1
//   fallback() guarded by 0x2
//   finalize() guarded by stor0x4_0_19 [owner/access-guarded]
//   mintTokens(address,uint256) guarded by 0x1
//   mintTokens(address,uint256) guarded by 0x2
//   mintTokens(address,uint256) guarded by stor0x4_0_19 [owner/access-guarded]
//   setTokenPriceInWei(uint256) guarded by stor0x4_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x1a9bc]
    =================================
    0x0: v0(0x60) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x60)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0xcdbc: vcdbc(0x1a9bc) = CONST 
    0xcddc: JUMPI vcdbc(0x1a9bc), v8

    Begin block 0xd
    prev=[0x0], succ=[0x41, 0x1b3bc]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x30: v30(0xffffffff) = CONST 
    0x35: v35 = AND v30(0xffffffff), v2f
    0x37: v37(0x2fb0c5e) = CONST 
    0x3c: v3c = EQ v37(0x2fb0c5e), v35
    0xd7bc: vd7bc(0x1b3bc) = CONST 
    0xd7dc: JUMPI vd7bc(0x1b3bc), v3c

    Begin block 0x41
    prev=[0xd], succ=[0x4c, 0x1bdbc]
    =================================
    0x42: v42(0x6fdde03) = CONST 
    0x47: v47 = EQ v42(0x6fdde03), v35
    0xe1bc: ve1bc(0x1bdbc) = CONST 
    0xe1dc: JUMPI ve1bc(0x1bdbc), v47

    Begin block 0x4c
    prev=[0x41], succ=[0x57, 0x1c7bc]
    =================================
    0x4d: v4d(0x95ea7b3) = CONST 
    0x52: v52 = EQ v4d(0x95ea7b3), v35
    0xebbc: vebbc(0x1c7bc) = CONST 
    0xebdc: JUMPI vebbc(0x1c7bc), v52

    Begin block 0x57
    prev=[0x4c], succ=[0x62, 0x1d1bc]
    =================================
    0x58: v58(0x18160ddd) = CONST 
    0x5d: v5d = EQ v58(0x18160ddd), v35
    0xf5bc: vf5bc(0x1d1bc) = CONST 
    0xf5dc: JUMPI vf5bc(0x1d1bc), v5d

    Begin block 0x62
    prev=[0x57], succ=[0x6d, 0x1dbbc]
    =================================
    0x63: v63(0x23b872dd) = CONST 
    0x68: v68 = EQ v63(0x23b872dd), v35
    0xffbc: vffbc(0x1dbbc) = CONST 
    0xffdc: JUMPI vffbc(0x1dbbc), v68

    Begin block 0x6d
    prev=[0x62], succ=[0x78, 0x1e5bc]
    =================================
    0x6e: v6e(0x313ce567) = CONST 
    0x73: v73 = EQ v6e(0x313ce567), v35
    0x109bc: v109bc(0x1e5bc) = CONST 
    0x109dc: JUMPI v109bc(0x1e5bc), v73

    Begin block 0x78
    prev=[0x6d], succ=[0x83, 0x1efbc]
    =================================
    0x79: v79(0x3ccfd60b) = CONST 
    0x7e: v7e = EQ v79(0x3ccfd60b), v35
    0x113bc: v113bc(0x1efbc) = CONST 
    0x113dc: JUMPI v113bc(0x1efbc), v7e

    Begin block 0x83
    prev=[0x78], succ=[0x8e, 0x1f9bc]
    =================================
    0x84: v84(0x42966c68) = CONST 
    0x89: v89 = EQ v84(0x42966c68), v35
    0x11dbc: v11dbc(0x1f9bc) = CONST 
    0x11ddc: JUMPI v11dbc(0x1f9bc), v89

    Begin block 0x8e
    prev=[0x83], succ=[0x99, 0x203bc]
    =================================
    0x8f: v8f(0x4b8feb4f) = CONST 
    0x94: v94 = EQ v8f(0x4b8feb4f), v35
    0x127bc: v127bc(0x203bc) = CONST 
    0x127dc: JUMPI v127bc(0x203bc), v94

    Begin block 0x99
    prev=[0x8e], succ=[0xa4, 0x20dbc]
    =================================
    0x9a: v9a(0x4bb278f3) = CONST 
    0x9f: v9f = EQ v9a(0x4bb278f3), v35
    0x131bc: v131bc(0x20dbc) = CONST 
    0x131dc: JUMPI v131bc(0x20dbc), v9f

    Begin block 0xa4
    prev=[0x99], succ=[0xaf, 0x217bc]
    =================================
    0xa5: va5(0x66188463) = CONST 
    0xaa: vaa = EQ va5(0x66188463), v35
    0x13bbc: v13bbc(0x217bc) = CONST 
    0x13bdc: JUMPI v13bbc(0x217bc), vaa

    Begin block 0xaf
    prev=[0xa4], succ=[0xba, 0x221bc]
    =================================
    0xb0: vb0(0x70a08231) = CONST 
    0xb5: vb5 = EQ vb0(0x70a08231), v35
    0x145bc: v145bc(0x221bc) = CONST 
    0x145dc: JUMPI v145bc(0x221bc), vb5

    Begin block 0xba
    prev=[0xaf], succ=[0xc5, 0x22bbc]
    =================================
    0xbb: vbb(0x84e3ac94) = CONST 
    0xc0: vc0 = EQ vbb(0x84e3ac94), v35
    0x14fbc: v14fbc(0x22bbc) = CONST 
    0x14fdc: JUMPI v14fbc(0x22bbc), vc0

    Begin block 0xc5
    prev=[0xba], succ=[0xd0, 0x235bc]
    =================================
    0xc6: vc6(0x8da5cb5b) = CONST 
    0xcb: vcb = EQ vc6(0x8da5cb5b), v35
    0x159bc: v159bc(0x235bc) = CONST 
    0x159dc: JUMPI v159bc(0x235bc), vcb

    Begin block 0xd0
    prev=[0xc5], succ=[0xdb, 0x23fbc]
    =================================
    0xd1: vd1(0x8db1296d) = CONST 
    0xd6: vd6 = EQ vd1(0x8db1296d), v35
    0x163bc: v163bc(0x23fbc) = CONST 
    0x163dc: JUMPI v163bc(0x23fbc), vd6

    Begin block 0xdb
    prev=[0xd0], succ=[0xe6, 0x249bc]
    =================================
    0xdc: vdc(0x95d89b41) = CONST 
    0xe1: ve1 = EQ vdc(0x95d89b41), v35
    0x16dbc: v16dbc(0x249bc) = CONST 
    0x16ddc: JUMPI v16dbc(0x249bc), ve1

    Begin block 0xe6
    prev=[0xdb], succ=[0xf1, 0x253bc]
    =================================
    0xe7: ve7(0xa9059cbb) = CONST 
    0xec: vec = EQ ve7(0xa9059cbb), v35
    0x177bc: v177bc(0x253bc) = CONST 
    0x177dc: JUMPI v177bc(0x253bc), vec

    Begin block 0xf1
    prev=[0xe6], succ=[0xfc, 0x25dbc]
    =================================
    0xf2: vf2(0xb597e784) = CONST 
    0xf7: vf7 = EQ vf2(0xb597e784), v35
    0x181bc: v181bc(0x25dbc) = CONST 
    0x181dc: JUMPI v181bc(0x25dbc), vf7

    Begin block 0xfc
    prev=[0xf1], succ=[0x107, 0x267bc]
    =================================
    0xfd: vfd(0xd73dd623) = CONST 
    0x102: v102 = EQ vfd(0xd73dd623), v35
    0x18bbc: v18bbc(0x267bc) = CONST 
    0x18bdc: JUMPI v18bbc(0x267bc), v102

    Begin block 0x107
    prev=[0xfc], succ=[0x112, 0x271bc]
    =================================
    0x108: v108(0xdd62ed3e) = CONST 
    0x10d: v10d = EQ v108(0xdd62ed3e), v35
    0x195bc: v195bc(0x271bc) = CONST 
    0x195dc: JUMPI v195bc(0x271bc), v10d

    Begin block 0x112
    prev=[0x107], succ=[0x1a9bc, 0x27bbc]
    =================================
    0x113: v113(0xf0dda65c) = CONST 
    0x118: v118 = EQ v113(0xf0dda65c), v35
    0x19fbc: v19fbc(0x27bbc) = CONST 
    0x19fdc: JUMPI v19fbc(0x27bbc), v118

    Begin block 0x1a9bc
    prev=[0x0, 0x112], succ=[]
    =================================
    0x1a9dc: v1a9dc(0x11d) = CONST 
    0x1a9fc: CALLPRIVATE v1a9dc(0x11d)

    Begin block 0x27bbc
    prev=[0x112], succ=[]
    =================================
    0x27bdc: v27bdc(0x6c8) = CONST 
    0x27bfc: CALLPRIVATE v27bdc(0x6c8)

    Begin block 0x271bc
    prev=[0x107], succ=[]
    =================================
    0x271dc: v271dc(0x65c) = CONST 
    0x271fc: CALLPRIVATE v271dc(0x65c)

    Begin block 0x267bc
    prev=[0xfc], succ=[]
    =================================
    0x267dc: v267dc(0x602) = CONST 
    0x267fc: CALLPRIVATE v267dc(0x602)

    Begin block 0x25dbc
    prev=[0xf1], succ=[]
    =================================
    0x25ddc: v25ddc(0x5df) = CONST 
    0x25dfc: CALLPRIVATE v25ddc(0x5df)

    Begin block 0x253bc
    prev=[0xe6], succ=[]
    =================================
    0x253dc: v253dc(0x585) = CONST 
    0x253fc: CALLPRIVATE v253dc(0x585)

    Begin block 0x249bc
    prev=[0xdb], succ=[]
    =================================
    0x249dc: v249dc(0x4f7) = CONST 
    0x249fc: CALLPRIVATE v249dc(0x4f7)

    Begin block 0x23fbc
    prev=[0xd0], succ=[]
    =================================
    0x23fdc: v23fdc(0x4ce) = CONST 
    0x23ffc: CALLPRIVATE v23fdc(0x4ce)

    Begin block 0x235bc
    prev=[0xc5], succ=[]
    =================================
    0x235dc: v235dc(0x479) = CONST 
    0x235fc: CALLPRIVATE v235dc(0x479)

    Begin block 0x22bbc
    prev=[0xba], succ=[]
    =================================
    0x22bdc: v22bdc(0x450) = CONST 
    0x22bfc: CALLPRIVATE v22bdc(0x450)

    Begin block 0x221bc
    prev=[0xaf], succ=[]
    =================================
    0x221dc: v221dc(0x403) = CONST 
    0x221fc: CALLPRIVATE v221dc(0x403)

    Begin block 0x217bc
    prev=[0xa4], succ=[]
    =================================
    0x217dc: v217dc(0x3a9) = CONST 
    0x217fc: CALLPRIVATE v217dc(0x3a9)

    Begin block 0x20dbc
    prev=[0x99], succ=[]
    =================================
    0x20ddc: v20ddc(0x394) = CONST 
    0x20dfc: CALLPRIVATE v20ddc(0x394)

    Begin block 0x203bc
    prev=[0x8e], succ=[]
    =================================
    0x203dc: v203dc(0x33f) = CONST 
    0x203fc: CALLPRIVATE v203dc(0x33f)

    Begin block 0x1f9bc
    prev=[0x83], succ=[]
    =================================
    0x1f9dc: v1f9dc(0x31c) = CONST 
    0x1f9fc: CALLPRIVATE v1f9dc(0x31c)

    Begin block 0x1efbc
    prev=[0x78], succ=[]
    =================================
    0x1efdc: v1efdc(0x307) = CONST 
    0x1effc: CALLPRIVATE v1efdc(0x307)

    Begin block 0x1e5bc
    prev=[0x6d], succ=[]
    =================================
    0x1e5dc: v1e5dc(0x2de) = CONST 
    0x1e5fc: CALLPRIVATE v1e5dc(0x2de)

    Begin block 0x1dbbc
    prev=[0x62], succ=[]
    =================================
    0x1dbdc: v1dbdc(0x265) = CONST 
    0x1dbfc: CALLPRIVATE v1dbdc(0x265)

    Begin block 0x1d1bc
    prev=[0x57], succ=[]
    =================================
    0x1d1dc: v1d1dc(0x23c) = CONST 
    0x1d1fc: CALLPRIVATE v1d1dc(0x23c)

    Begin block 0x1c7bc
    prev=[0x4c], succ=[]
    =================================
    0x1c7dc: v1c7dc(0x1e2) = CONST 
    0x1c7fc: CALLPRIVATE v1c7dc(0x1e2)

    Begin block 0x1bdbc
    prev=[0x41], succ=[]
    =================================
    0x1bddc: v1bddc(0x154) = CONST 
    0x1bdfc: CALLPRIVATE v1bddc(0x154)

    Begin block 0x1b3bc
    prev=[0xd], succ=[]
    =================================
    0x1b3dc: v1b3dc(0x127) = CONST 
    0x1b3fc: CALLPRIVATE v1b3dc(0x127)

}

function fallback()() public {
    Begin block 0x11d
    prev=[], succ=[0x70a]
    =================================
    0x11e: v11e(0x125) = CONST 
    0x121: v121(0x70a) = CONST 
    0x124: JUMP v121(0x70a)

    Begin block 0x70a
    prev=[0x11d], succ=[0x726, 0x72a]
    =================================
    0x70b: v70b(0x0) = CONST 
    0x70e: v70e(0x0) = CONST 
    0x710: v710(0x4) = CONST 
    0x712: v712(0x14) = CONST 
    0x715: v715 = SLOAD v710(0x4)
    0x717: v717(0x100) = CONST 
    0x71a: v71a(0x10000000000000000000000000000000000000000) = EXP v717(0x100), v712(0x14)
    0x71c: v71c = DIV v715, v71a(0x10000000000000000000000000000000000000000)
    0x71d: v71d(0xff) = CONST 
    0x71f: v71f = AND v71d(0xff), v71c
    0x720: v720 = ISZERO v71f
    0x721: v721 = ISZERO v720
    0x722: v722(0x72a) = CONST 
    0x725: JUMPI v722(0x72a), v721

    Begin block 0x726
    prev=[0x70a], succ=[]
    =================================
    0x726: v726(0x0) = CONST 
    0x729: REVERT v726(0x0), v726(0x0)

    Begin block 0x72a
    prev=[0x70a], succ=[0x735, 0x739]
    =================================
    0x72b: v72b(0x0) = CONST 
    0x72d: v72d = CALLVALUE 
    0x72e: v72e = GT v72d, v72b(0x0)
    0x72f: v72f = ISZERO v72e
    0x730: v730 = ISZERO v72f
    0x731: v731(0x739) = CONST 
    0x734: JUMPI v731(0x739), v730

    Begin block 0x735
    prev=[0x72a], succ=[]
    =================================
    0x735: v735(0x0) = CONST 
    0x738: REVERT v735(0x0), v735(0x0)

    Begin block 0x739
    prev=[0x72a], succ=[0x756]
    =================================
    0x73a: v73a(0x12) = CONST 
    0x73c: v73c(0xa) = CONST 
    0x73e: v73e(0xde0b6b3a7640000) = EXP v73c(0xa), v73a(0x12)
    0x741: v741(0x5) = CONST 
    0x743: v743 = SLOAD v741(0x5)
    0x744: v744(0x756) = CONST 
    0x748: v748 = CALLVALUE 
    0x749: v749(0x19b6) = CONST 
    0x74f: v74f(0xffffffff) = CONST 
    0x754: v754(0x19b6) = AND v74f(0xffffffff), v749(0x19b6)
    0x755: v755_0 = CALLPRIVATE v754(0x19b6), v73e(0xde0b6b3a7640000), v748, v744(0x756)

    Begin block 0x756
    prev=[0x739], succ=[0x75e, 0x75f]
    =================================
    0x758: v758 = ISZERO v743
    0x759: v759 = ISZERO v758
    0x75a: v75a(0x75f) = CONST 
    0x75d: JUMPI v75a(0x75f), v759

    Begin block 0x75e
    prev=[0x756], succ=[]
    =================================
    0x75e: THROW 

    Begin block 0x75f
    prev=[0x756], succ=[0x777]
    =================================
    0x760: v760 = DIV v755_0, v743
    0x763: v763(0x777) = CONST 
    0x767: v767(0x0) = CONST 
    0x769: v769 = SLOAD v767(0x0)
    0x76a: v76a(0x19e9) = CONST 
    0x770: v770(0xffffffff) = CONST 
    0x775: v775(0x19e9) = AND v770(0xffffffff), v76a(0x19e9)
    0x776: v776_0 = CALLPRIVATE v775(0x19e9), v760, v769, v763(0x777)

    Begin block 0x777
    prev=[0x75f], succ=[0x78c, 0x790]
    =================================
    0x77b: v77b(0x12) = CONST 
    0x77d: v77d(0xa) = CONST 
    0x77f: v77f(0xde0b6b3a7640000) = EXP v77d(0xa), v77b(0x12)
    0x780: v780(0x1ad27480) = CONST 
    0x785: v785(0x1743b34e18439b502000000) = MUL v780(0x1ad27480), v77f(0xde0b6b3a7640000)
    0x786: v786 = LT v785(0x1743b34e18439b502000000), v776_0
    0x787: v787 = ISZERO v786
    0x788: v788(0x790) = CONST 
    0x78b: JUMPI v788(0x790), v787

    Begin block 0x78c
    prev=[0x777], succ=[]
    =================================
    0x78c: v78c(0x0) = CONST 
    0x78f: REVERT v78c(0x0), v78c(0x0)

    Begin block 0x790
    prev=[0x777], succ=[0x125]
    =================================
    0x792: v792(0x1) = CONST 
    0x794: v794(0x0) = CONST 
    0x796: v796 = CALLER 
    0x797: v797(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7ac: v7ac = AND v797(0xffffffffffffffffffffffffffffffffffffffff), v796
    0x7ad: v7ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7c2: v7c2 = AND v7ad(0xffffffffffffffffffffffffffffffffffffffff), v7ac
    0x7c4: MSTORE v794(0x0), v7c2
    0x7c5: v7c5(0x20) = CONST 
    0x7c7: v7c7(0x20) = ADD v7c5(0x20), v794(0x0)
    0x7ca: MSTORE v7c7(0x20), v792(0x1)
    0x7cb: v7cb(0x20) = CONST 
    0x7cd: v7cd(0x40) = ADD v7cb(0x20), v7c7(0x20)
    0x7ce: v7ce(0x0) = CONST 
    0x7d0: v7d0 = SHA3 v7ce(0x0), v7cd(0x40)
    0x7d1: v7d1(0x0) = CONST 
    0x7d5: v7d5 = SLOAD v7d0
    0x7d6: v7d6 = ADD v7d5, v760
    0x7dc: SSTORE v7d0, v7d6
    0x7df: v7df(0x0) = CONST 
    0x7e3: SSTORE v7df(0x0), v776_0
    0x7e5: v7e5 = CALLER 
    0x7e6: v7e6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7fb: v7fb = AND v7e6(0xffffffffffffffffffffffffffffffffffffffff), v7e5
    0x7fc: v7fc(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885) = CONST 
    0x81e: v81e(0x40) = CONST 
    0x820: v820 = MLOAD v81e(0x40)
    0x824: MSTORE v820, v760
    0x825: v825(0x20) = CONST 
    0x827: v827 = ADD v825(0x20), v820
    0x82b: v82b(0x40) = CONST 
    0x82d: v82d = MLOAD v82b(0x40)
    0x830: v830 = SUB v827, v82d
    0x832: LOG2 v82d, v830, v7fc(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885), v7fb
    0x833: v833 = CALLER 
    0x834: v834(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x849: v849 = AND v834(0xffffffffffffffffffffffffffffffffffffffff), v833
    0x84a: v84a(0x0) = CONST 
    0x84c: v84c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x861: v861(0x0) = AND v84c(0xffffffffffffffffffffffffffffffffffffffff), v84a(0x0)
    0x862: v862(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x884: v884(0x40) = CONST 
    0x886: v886 = MLOAD v884(0x40)
    0x88a: MSTORE v886, v760
    0x88b: v88b(0x20) = CONST 
    0x88d: v88d = ADD v88b(0x20), v886
    0x891: v891(0x40) = CONST 
    0x893: v893 = MLOAD v891(0x40)
    0x896: v896 = SUB v88d, v893
    0x898: LOG3 v893, v896, v862(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v861(0x0), v849
    0x899: v899 = CALLER 
    0x89a: v89a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8af: v8af = AND v89a(0xffffffffffffffffffffffffffffffffffffffff), v899
    0x8b0: v8b0 = CALLER 
    0x8b1: v8b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8c6: v8c6 = AND v8b1(0xffffffffffffffffffffffffffffffffffffffff), v8b0
    0x8c7: v8c7(0x623b3804fa71d67900d064613da8f94b9617215ee90799290593e1745087ad18) = CONST 
    0x8e8: v8e8 = CALLVALUE 
    0x8ea: v8ea(0x40) = CONST 
    0x8ec: v8ec = MLOAD v8ea(0x40)
    0x8f0: MSTORE v8ec, v8e8
    0x8f1: v8f1(0x20) = CONST 
    0x8f3: v8f3 = ADD v8f1(0x20), v8ec
    0x8f6: MSTORE v8f3, v760
    0x8f7: v8f7(0x20) = CONST 
    0x8f9: v8f9 = ADD v8f7(0x20), v8f3
    0x8fe: v8fe(0x40) = CONST 
    0x900: v900 = MLOAD v8fe(0x40)
    0x903: v903 = SUB v8f9, v900
    0x905: LOG3 v900, v903, v8c7(0x623b3804fa71d67900d064613da8f94b9617215ee90799290593e1745087ad18), v8c6, v8af
    0x909: JUMP v11e(0x125)

    Begin block 0x125
    prev=[0x790], succ=[]
    =================================
    0x126: STOP 

}

function active()() public {
    Begin block 0x127
    prev=[], succ=[0x12e, 0x132]
    =================================
    0x128: v128 = CALLVALUE 
    0x129: v129 = ISZERO v128
    0x12a: v12a(0x132) = CONST 
    0x12d: JUMPI v12a(0x132), v129

    Begin block 0x12e
    prev=[0x127], succ=[]
    =================================
    0x12e: v12e(0x0) = CONST 
    0x131: REVERT v12e(0x0), v12e(0x0)

    Begin block 0x132
    prev=[0x127], succ=[0x90a]
    =================================
    0x133: v133(0x13a) = CONST 
    0x136: v136(0x90a) = CONST 
    0x139: JUMP v136(0x90a)

    Begin block 0x90a
    prev=[0x132], succ=[0x13a]
    =================================
    0x90b: v90b(0x4) = CONST 
    0x90d: v90d(0x14) = CONST 
    0x910: v910 = SLOAD v90b(0x4)
    0x912: v912(0x100) = CONST 
    0x915: v915(0x10000000000000000000000000000000000000000) = EXP v912(0x100), v90d(0x14)
    0x917: v917 = DIV v910, v915(0x10000000000000000000000000000000000000000)
    0x918: v918(0xff) = CONST 
    0x91a: v91a = AND v918(0xff), v917
    0x91c: JUMP v133(0x13a)

    Begin block 0x13a
    prev=[0x90a], succ=[]
    =================================
    0x13b: v13b(0x40) = CONST 
    0x13d: v13d = MLOAD v13b(0x40)
    0x140: v140 = ISZERO v91a
    0x141: v141 = ISZERO v140
    0x142: v142 = ISZERO v141
    0x143: v143 = ISZERO v142
    0x145: MSTORE v13d, v143
    0x146: v146(0x20) = CONST 
    0x148: v148 = ADD v146(0x20), v13d
    0x14c: v14c(0x40) = CONST 
    0x14e: v14e = MLOAD v14c(0x40)
    0x151: v151 = SUB v148, v14e
    0x153: RETURN v14e, v151

}

function name()() public {
    Begin block 0x154
    prev=[], succ=[0x15b, 0x15f]
    =================================
    0x155: v155 = CALLVALUE 
    0x156: v156 = ISZERO v155
    0x157: v157(0x15f) = CONST 
    0x15a: JUMPI v157(0x15f), v156

    Begin block 0x15b
    prev=[0x154], succ=[]
    =================================
    0x15b: v15b(0x0) = CONST 
    0x15e: REVERT v15b(0x0), v15b(0x0)

    Begin block 0x15f
    prev=[0x154], succ=[0x91d]
    =================================
    0x160: v160(0x167) = CONST 
    0x163: v163(0x91d) = CONST 
    0x166: JUMP v163(0x91d)

    Begin block 0x91d
    prev=[0x15f], succ=[0x167]
    =================================
    0x91e: v91e(0x40) = CONST 
    0x921: v921 = MLOAD v91e(0x40)
    0x924: v924 = ADD v921, v91e(0x40)
    0x925: v925(0x40) = CONST 
    0x927: MSTORE v925(0x40), v924
    0x929: v929(0x5) = CONST 
    0x92c: MSTORE v921, v929(0x5)
    0x92d: v92d(0x20) = CONST 
    0x92f: v92f = ADD v92d(0x20), v921
    0x930: v930(0x534f46494e000000000000000000000000000000000000000000000000000000) = CONST 
    0x952: MSTORE v92f, v930(0x534f46494e000000000000000000000000000000000000000000000000000000)
    0x955: JUMP v160(0x167)

    Begin block 0x167
    prev=[0x91d], succ=[0x18c]
    =================================
    0x168: v168(0x40) = CONST 
    0x16a: v16a = MLOAD v168(0x40)
    0x16d: v16d(0x20) = CONST 
    0x16f: v16f = ADD v16d(0x20), v16a
    0x172: v172 = SUB v16f, v16a
    0x174: MSTORE v16a, v172
    0x178: v178 = MLOAD v921
    0x17a: MSTORE v16f, v178
    0x17b: v17b(0x20) = CONST 
    0x17d: v17d = ADD v17b(0x20), v16f
    0x181: v181 = MLOAD v921
    0x183: v183(0x20) = CONST 
    0x185: v185 = ADD v183(0x20), v921
    0x18a: v18a(0x0) = CONST 
    0x34ae: v34ae(0x18c) = CONST 
    0x34ce: JUMP v34ae(0x18c)

    Begin block 0x18c
    prev=[0x167, 0x195], succ=[0x195, 0x1a7]
    =================================
    0x18c_0x0: v18c_0 = PHI v18a(0x0), v1a0
    0x18f: v18f = LT v18c_0, v181
    0x190: v190 = ISZERO v18f
    0x191: v191(0x1a7) = CONST 
    0x194: JUMPI v191(0x1a7), v190

    Begin block 0x195
    prev=[0x18c], succ=[0x18c]
    =================================
    0x195_0x0: v195_0 = PHI v18a(0x0), v1a0
    0x197: v197 = ADD v185, v195_0
    0x198: v198 = MLOAD v197
    0x19b: v19b = ADD v17d, v195_0
    0x19c: MSTORE v19b, v198
    0x19d: v19d(0x20) = CONST 
    0x1a0: v1a0 = ADD v195_0, v19d(0x20)
    0x1a3: v1a3(0x18c) = CONST 
    0x1a6: JUMP v1a3(0x18c)

    Begin block 0x1a7
    prev=[0x18c], succ=[0x1bb, 0x1d4]
    =================================
    0x1b0: v1b0 = ADD v181, v17d
    0x1b2: v1b2(0x1f) = CONST 
    0x1b4: v1b4 = AND v1b2(0x1f), v181
    0x1b6: v1b6 = ISZERO v1b4
    0x1b7: v1b7(0x1d4) = CONST 
    0x1ba: JUMPI v1b7(0x1d4), v1b6

    Begin block 0x1bb
    prev=[0x1a7], succ=[0x1d4]
    =================================
    0x1bd: v1bd = SUB v1b0, v1b4
    0x1bf: v1bf = MLOAD v1bd
    0x1c0: v1c0(0x1) = CONST 
    0x1c3: v1c3(0x20) = CONST 
    0x1c5: v1c5 = SUB v1c3(0x20), v1b4
    0x1c6: v1c6(0x100) = CONST 
    0x1c9: v1c9 = EXP v1c6(0x100), v1c5
    0x1ca: v1ca = SUB v1c9, v1c0(0x1)
    0x1cb: v1cb = NOT v1ca
    0x1cc: v1cc = AND v1cb, v1bf
    0x1ce: MSTORE v1bd, v1cc
    0x1cf: v1cf(0x20) = CONST 
    0x1d1: v1d1 = ADD v1cf(0x20), v1bd
    0x3eae: v3eae(0x1d4) = CONST 
    0x3ece: JUMP v3eae(0x1d4)

    Begin block 0x1d4
    prev=[0x1a7, 0x1bb], succ=[]
    =================================
    0x1d4_0x1: v1d4_1 = PHI v1b0, v1d1
    0x1da: v1da(0x40) = CONST 
    0x1dc: v1dc = MLOAD v1da(0x40)
    0x1df: v1df = SUB v1d4_1, v1dc
    0x1e1: RETURN v1dc, v1df

}

function 0x19b6(v19b6arg0, v19b6arg1, v19b6arg2) private {
    Begin block 0x19b6
    prev=[], succ=[0x19c8, 0x19d7]
    =================================
    0x19b7: v19b7(0x0) = CONST 
    0x19bc: v19bc = MUL v19b6arg1, v19b6arg0
    0x19bf: v19bf(0x0) = CONST 
    0x19c2: v19c2 = EQ v19b6arg1, v19bf(0x0)
    0x19c4: v19c4(0x19d7) = CONST 
    0x19c7: JUMPI v19c4(0x19d7), v19c2

    Begin block 0x19c8
    prev=[0x19b6], succ=[0x19d3, 0x19d4]
    =================================
    0x19cd: v19cd = ISZERO v19b6arg1
    0x19ce: v19ce = ISZERO v19cd
    0x19cf: v19cf(0x19d4) = CONST 
    0x19d2: JUMPI v19cf(0x19d4), v19ce

    Begin block 0x19d3
    prev=[0x19c8], succ=[]
    =================================
    0x19d3: THROW 

    Begin block 0x19d4
    prev=[0x19c8], succ=[0x19d7]
    =================================
    0x19d5: v19d5 = DIV v19bc, v19b6arg1
    0x19d6: v19d6 = EQ v19d5, v19b6arg0
    0x66ae: v66ae(0x19d7) = CONST 
    0x66ce: JUMP v66ae(0x19d7)

    Begin block 0x19d7
    prev=[0x19b6, 0x19d4], succ=[0x19de, 0x19df]
    =================================
    0x19d7_0x0: v19d7_0 = PHI v19c2, v19d6
    0x19d8: v19d8 = ISZERO v19d7_0
    0x19d9: v19d9 = ISZERO v19d8
    0x19da: v19da(0x19df) = CONST 
    0x19dd: JUMPI v19da(0x19df), v19d9

    Begin block 0x19de
    prev=[0x19d7], succ=[]
    =================================
    0x19de: THROW 

    Begin block 0x19df
    prev=[0x19d7], succ=[]
    =================================
    0x19e8: RETURNPRIVATE v19b6arg2, v19bc

}

function 0x19e9(v19e9arg0, v19e9arg1, v19e9arg2) private {
    Begin block 0x19e9
    prev=[], succ=[0x19fc, 0x19fd]
    =================================
    0x19ea: v19ea(0x0) = CONST 
    0x19ef: v19ef = ADD v19e9arg1, v19e9arg0
    0x19f4: v19f4 = LT v19ef, v19e9arg1
    0x19f5: v19f5 = ISZERO v19f4
    0x19f6: v19f6 = ISZERO v19f5
    0x19f7: v19f7 = ISZERO v19f6
    0x19f8: v19f8(0x19fd) = CONST 
    0x19fb: JUMPI v19f8(0x19fd), v19f7

    Begin block 0x19fc
    prev=[0x19e9], succ=[]
    =================================
    0x19fc: THROW 

    Begin block 0x19fd
    prev=[0x19e9], succ=[]
    =================================
    0x1a06: RETURNPRIVATE v19e9arg2, v19ef

}

function 0x1a07(v1a07arg0, v1a07arg1, v1a07arg2) private {
    Begin block 0x1a07
    prev=[], succ=[0x1a14, 0x1a15]
    =================================
    0x1a08: v1a08(0x0) = CONST 
    0x1a0c: v1a0c = GT v1a07arg0, v1a07arg1
    0x1a0d: v1a0d = ISZERO v1a0c
    0x1a0e: v1a0e = ISZERO v1a0d
    0x1a0f: v1a0f = ISZERO v1a0e
    0x1a10: v1a10(0x1a15) = CONST 
    0x1a13: JUMPI v1a10(0x1a15), v1a0f

    Begin block 0x1a14
    prev=[0x1a07], succ=[]
    =================================
    0x1a14: THROW 

    Begin block 0x1a15
    prev=[0x1a07], succ=[]
    =================================
    0x1a18: v1a18 = SUB v1a07arg1, v1a07arg0
    0x1a1f: RETURNPRIVATE v1a07arg2, v1a18

}

function approve(address,uint256)() public {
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
    prev=[0x1e2], succ=[0x956]
    =================================
    0x1ee: v1ee(0x222) = CONST 
    0x1f1: v1f1(0x4) = CONST 
    0x1f5: v1f5 = CALLDATALOAD v1f1(0x4)
    0x1f6: v1f6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x20b: v20b = AND v1f6(0xffffffffffffffffffffffffffffffffffffffff), v1f5
    0x20d: v20d(0x20) = CONST 
    0x20f: v20f(0x24) = ADD v20d(0x20), v1f1(0x4)
    0x214: v214 = CALLDATALOAD v20f(0x24)
    0x216: v216(0x20) = CONST 
    0x218: v218(0x44) = ADD v216(0x20), v20f(0x24)
    0x21e: v21e(0x956) = CONST 
    0x221: JUMP v21e(0x956)

    Begin block 0x956
    prev=[0x1ed], succ=[0x222]
    =================================
    0x957: v957(0x0) = CONST 
    0x95a: v95a(0x2) = CONST 
    0x95c: v95c(0x0) = CONST 
    0x95e: v95e = CALLER 
    0x95f: v95f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x974: v974 = AND v95f(0xffffffffffffffffffffffffffffffffffffffff), v95e
    0x975: v975(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x98a: v98a = AND v975(0xffffffffffffffffffffffffffffffffffffffff), v974
    0x98c: MSTORE v95c(0x0), v98a
    0x98d: v98d(0x20) = CONST 
    0x98f: v98f(0x20) = ADD v98d(0x20), v95c(0x0)
    0x992: MSTORE v98f(0x20), v95a(0x2)
    0x993: v993(0x20) = CONST 
    0x995: v995(0x40) = ADD v993(0x20), v98f(0x20)
    0x996: v996(0x0) = CONST 
    0x998: v998 = SHA3 v996(0x0), v995(0x40)
    0x999: v999(0x0) = CONST 
    0x99c: v99c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9b1: v9b1 = AND v99c(0xffffffffffffffffffffffffffffffffffffffff), v20b
    0x9b2: v9b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9c7: v9c7 = AND v9b2(0xffffffffffffffffffffffffffffffffffffffff), v9b1
    0x9c9: MSTORE v999(0x0), v9c7
    0x9ca: v9ca(0x20) = CONST 
    0x9cc: v9cc(0x20) = ADD v9ca(0x20), v999(0x0)
    0x9cf: MSTORE v9cc(0x20), v998
    0x9d0: v9d0(0x20) = CONST 
    0x9d2: v9d2(0x40) = ADD v9d0(0x20), v9cc(0x20)
    0x9d3: v9d3(0x0) = CONST 
    0x9d5: v9d5 = SHA3 v9d3(0x0), v9d2(0x40)
    0x9d8: SSTORE v9d5, v214
    0x9db: v9db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9f0: v9f0 = AND v9db(0xffffffffffffffffffffffffffffffffffffffff), v20b
    0x9f1: v9f1 = CALLER 
    0x9f2: v9f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa07: va07 = AND v9f2(0xffffffffffffffffffffffffffffffffffffffff), v9f1
    0xa08: va08(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xa2a: va2a(0x40) = CONST 
    0xa2c: va2c = MLOAD va2a(0x40)
    0xa30: MSTORE va2c, v214
    0xa31: va31(0x20) = CONST 
    0xa33: va33 = ADD va31(0x20), va2c
    0xa37: va37(0x40) = CONST 
    0xa39: va39 = MLOAD va37(0x40)
    0xa3c: va3c = SUB va33, va39
    0xa3e: LOG3 va39, va3c, va08(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va07, v9f0
    0xa3f: va3f(0x1) = CONST 
    0xa47: JUMP v1ee(0x222)

    Begin block 0x222
    prev=[0x956], succ=[]
    =================================
    0x223: v223(0x40) = CONST 
    0x225: v225 = MLOAD v223(0x40)
    0x228: v228 = ISZERO va3f(0x1)
    0x229: v229 = ISZERO v228
    0x22a: v22a = ISZERO v229
    0x22b: v22b = ISZERO v22a
    0x22d: MSTORE v225, v22b
    0x22e: v22e(0x20) = CONST 
    0x230: v230 = ADD v22e(0x20), v225
    0x234: v234(0x40) = CONST 
    0x236: v236 = MLOAD v234(0x40)
    0x239: v239 = SUB v230, v236
    0x23b: RETURN v236, v239

}

function totalSupply()() public {
    Begin block 0x23c
    prev=[], succ=[0x243, 0x247]
    =================================
    0x23d: v23d = CALLVALUE 
    0x23e: v23e = ISZERO v23d
    0x23f: v23f(0x247) = CONST 
    0x242: JUMPI v23f(0x247), v23e

    Begin block 0x243
    prev=[0x23c], succ=[]
    =================================
    0x243: v243(0x0) = CONST 
    0x246: REVERT v243(0x0), v243(0x0)

    Begin block 0x247
    prev=[0x23c], succ=[0xa48]
    =================================
    0x248: v248(0x24f) = CONST 
    0x24b: v24b(0xa48) = CONST 
    0x24e: JUMP v24b(0xa48)

    Begin block 0xa48
    prev=[0x247], succ=[0x24f]
    =================================
    0xa49: va49(0x0) = CONST 
    0xa4b: va4b = SLOAD va49(0x0)
    0xa4d: JUMP v248(0x24f)

    Begin block 0x24f
    prev=[0xa48], succ=[]
    =================================
    0x250: v250(0x40) = CONST 
    0x252: v252 = MLOAD v250(0x40)
    0x256: MSTORE v252, va4b
    0x257: v257(0x20) = CONST 
    0x259: v259 = ADD v257(0x20), v252
    0x25d: v25d(0x40) = CONST 
    0x25f: v25f = MLOAD v25d(0x40)
    0x262: v262 = SUB v259, v25f
    0x264: RETURN v25f, v262

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x265
    prev=[], succ=[0x26c, 0x270]
    =================================
    0x266: v266 = CALLVALUE 
    0x267: v267 = ISZERO v266
    0x268: v268(0x270) = CONST 
    0x26b: JUMPI v268(0x270), v267

    Begin block 0x26c
    prev=[0x265], succ=[]
    =================================
    0x26c: v26c(0x0) = CONST 
    0x26f: REVERT v26c(0x0), v26c(0x0)

    Begin block 0x270
    prev=[0x265], succ=[0xa4e]
    =================================
    0x271: v271(0x2c4) = CONST 
    0x274: v274(0x4) = CONST 
    0x278: v278 = CALLDATALOAD v274(0x4)
    0x279: v279(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28e: v28e = AND v279(0xffffffffffffffffffffffffffffffffffffffff), v278
    0x290: v290(0x20) = CONST 
    0x292: v292(0x24) = ADD v290(0x20), v274(0x4)
    0x297: v297 = CALLDATALOAD v292(0x24)
    0x298: v298(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ad: v2ad = AND v298(0xffffffffffffffffffffffffffffffffffffffff), v297
    0x2af: v2af(0x20) = CONST 
    0x2b1: v2b1(0x44) = ADD v2af(0x20), v292(0x24)
    0x2b6: v2b6 = CALLDATALOAD v2b1(0x44)
    0x2b8: v2b8(0x20) = CONST 
    0x2ba: v2ba(0x64) = ADD v2b8(0x20), v2b1(0x44)
    0x2c0: v2c0(0xa4e) = CONST 
    0x2c3: JUMP v2c0(0xa4e)

    Begin block 0xa4e
    prev=[0x270], succ=[0xa89, 0xa8d]
    =================================
    0xa4f: va4f(0x0) = CONST 
    0xa52: va52(0x0) = CONST 
    0xa54: va54(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa69: va69(0x0) = AND va54(0xffffffffffffffffffffffffffffffffffffffff), va52(0x0)
    0xa6b: va6b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa80: va80 = AND va6b(0xffffffffffffffffffffffffffffffffffffffff), v2ad
    0xa81: va81 = EQ va80, va69(0x0)
    0xa82: va82 = ISZERO va81
    0xa83: va83 = ISZERO va82
    0xa84: va84 = ISZERO va83
    0xa85: va85(0xa8d) = CONST 
    0xa88: JUMPI va85(0xa8d), va84

    Begin block 0xa89
    prev=[0xa4e], succ=[]
    =================================
    0xa89: va89(0x0) = CONST 
    0xa8c: REVERT va89(0x0), va89(0x0)

    Begin block 0xa8d
    prev=[0xa4e], succ=[0xb5e]
    =================================
    0xa8e: va8e(0x2) = CONST 
    0xa90: va90(0x0) = CONST 
    0xa93: va93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xaa8: vaa8 = AND va93(0xffffffffffffffffffffffffffffffffffffffff), v28e
    0xaa9: vaa9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xabe: vabe = AND vaa9(0xffffffffffffffffffffffffffffffffffffffff), vaa8
    0xac0: MSTORE va90(0x0), vabe
    0xac1: vac1(0x20) = CONST 
    0xac3: vac3(0x20) = ADD vac1(0x20), va90(0x0)
    0xac6: MSTORE vac3(0x20), va8e(0x2)
    0xac7: vac7(0x20) = CONST 
    0xac9: vac9(0x40) = ADD vac7(0x20), vac3(0x20)
    0xaca: vaca(0x0) = CONST 
    0xacc: vacc = SHA3 vaca(0x0), vac9(0x40)
    0xacd: vacd(0x0) = CONST 
    0xacf: vacf = CALLER 
    0xad0: vad0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xae5: vae5 = AND vad0(0xffffffffffffffffffffffffffffffffffffffff), vacf
    0xae6: vae6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xafb: vafb = AND vae6(0xffffffffffffffffffffffffffffffffffffffff), vae5
    0xafd: MSTORE vacd(0x0), vafb
    0xafe: vafe(0x20) = CONST 
    0xb00: vb00(0x20) = ADD vafe(0x20), vacd(0x0)
    0xb03: MSTORE vb00(0x20), vacc
    0xb04: vb04(0x20) = CONST 
    0xb06: vb06(0x40) = ADD vb04(0x20), vb00(0x20)
    0xb07: vb07(0x0) = CONST 
    0xb09: vb09 = SHA3 vb07(0x0), vb06(0x40)
    0xb0a: vb0a = SLOAD vb09
    0xb0d: vb0d(0xb5e) = CONST 
    0xb11: vb11(0x1) = CONST 
    0xb13: vb13(0x0) = CONST 
    0xb16: vb16(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb2b: vb2b = AND vb16(0xffffffffffffffffffffffffffffffffffffffff), v28e
    0xb2c: vb2c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb41: vb41 = AND vb2c(0xffffffffffffffffffffffffffffffffffffffff), vb2b
    0xb43: MSTORE vb13(0x0), vb41
    0xb44: vb44(0x20) = CONST 
    0xb46: vb46(0x20) = ADD vb44(0x20), vb13(0x0)
    0xb49: MSTORE vb46(0x20), vb11(0x1)
    0xb4a: vb4a(0x20) = CONST 
    0xb4c: vb4c(0x40) = ADD vb4a(0x20), vb46(0x20)
    0xb4d: vb4d(0x0) = CONST 
    0xb4f: vb4f = SHA3 vb4d(0x0), vb4c(0x40)
    0xb50: vb50 = SLOAD vb4f
    0xb51: vb51(0x1a07) = CONST 
    0xb57: vb57(0xffffffff) = CONST 
    0xb5c: vb5c(0x1a07) = AND vb57(0xffffffff), vb51(0x1a07)
    0xb5d: vb5d_0 = CALLPRIVATE vb5c(0x1a07), v2b6, vb50, vb0d(0xb5e)

    Begin block 0xb5e
    prev=[0xa8d], succ=[0xbf3]
    =================================
    0xb5f: vb5f(0x1) = CONST 
    0xb61: vb61(0x0) = CONST 
    0xb64: vb64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb79: vb79 = AND vb64(0xffffffffffffffffffffffffffffffffffffffff), v28e
    0xb7a: vb7a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb8f: vb8f = AND vb7a(0xffffffffffffffffffffffffffffffffffffffff), vb79
    0xb91: MSTORE vb61(0x0), vb8f
    0xb92: vb92(0x20) = CONST 
    0xb94: vb94(0x20) = ADD vb92(0x20), vb61(0x0)
    0xb97: MSTORE vb94(0x20), vb5f(0x1)
    0xb98: vb98(0x20) = CONST 
    0xb9a: vb9a(0x40) = ADD vb98(0x20), vb94(0x20)
    0xb9b: vb9b(0x0) = CONST 
    0xb9d: vb9d = SHA3 vb9b(0x0), vb9a(0x40)
    0xba0: SSTORE vb9d, vb5d_0
    0xba2: vba2(0xbf3) = CONST 
    0xba6: vba6(0x1) = CONST 
    0xba8: vba8(0x0) = CONST 
    0xbab: vbab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbc0: vbc0 = AND vbab(0xffffffffffffffffffffffffffffffffffffffff), v2ad
    0xbc1: vbc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbd6: vbd6 = AND vbc1(0xffffffffffffffffffffffffffffffffffffffff), vbc0
    0xbd8: MSTORE vba8(0x0), vbd6
    0xbd9: vbd9(0x20) = CONST 
    0xbdb: vbdb(0x20) = ADD vbd9(0x20), vba8(0x0)
    0xbde: MSTORE vbdb(0x20), vba6(0x1)
    0xbdf: vbdf(0x20) = CONST 
    0xbe1: vbe1(0x40) = ADD vbdf(0x20), vbdb(0x20)
    0xbe2: vbe2(0x0) = CONST 
    0xbe4: vbe4 = SHA3 vbe2(0x0), vbe1(0x40)
    0xbe5: vbe5 = SLOAD vbe4
    0xbe6: vbe6(0x19e9) = CONST 
    0xbec: vbec(0xffffffff) = CONST 
    0xbf1: vbf1(0x19e9) = AND vbec(0xffffffff), vbe6(0x19e9)
    0xbf2: vbf2_0 = CALLPRIVATE vbf1(0x19e9), v2b6, vbe5, vba2(0xbf3)

    Begin block 0xbf3
    prev=[0xb5e], succ=[0xc49]
    =================================
    0xbf4: vbf4(0x1) = CONST 
    0xbf6: vbf6(0x0) = CONST 
    0xbf9: vbf9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc0e: vc0e = AND vbf9(0xffffffffffffffffffffffffffffffffffffffff), v2ad
    0xc0f: vc0f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc24: vc24 = AND vc0f(0xffffffffffffffffffffffffffffffffffffffff), vc0e
    0xc26: MSTORE vbf6(0x0), vc24
    0xc27: vc27(0x20) = CONST 
    0xc29: vc29(0x20) = ADD vc27(0x20), vbf6(0x0)
    0xc2c: MSTORE vc29(0x20), vbf4(0x1)
    0xc2d: vc2d(0x20) = CONST 
    0xc2f: vc2f(0x40) = ADD vc2d(0x20), vc29(0x20)
    0xc30: vc30(0x0) = CONST 
    0xc32: vc32 = SHA3 vc30(0x0), vc2f(0x40)
    0xc35: SSTORE vc32, vbf2_0
    0xc37: vc37(0xc49) = CONST 
    0xc3c: vc3c(0x1a07) = CONST 
    0xc42: vc42(0xffffffff) = CONST 
    0xc47: vc47(0x1a07) = AND vc42(0xffffffff), vc3c(0x1a07)
    0xc48: vc48_0 = CALLPRIVATE vc47(0x1a07), v2b6, vb0a, vc37(0xc49)

    Begin block 0xc49
    prev=[0xbf3], succ=[0x2c4]
    =================================
    0xc4a: vc4a(0x2) = CONST 
    0xc4c: vc4c(0x0) = CONST 
    0xc4f: vc4f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc64: vc64 = AND vc4f(0xffffffffffffffffffffffffffffffffffffffff), v28e
    0xc65: vc65(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc7a: vc7a = AND vc65(0xffffffffffffffffffffffffffffffffffffffff), vc64
    0xc7c: MSTORE vc4c(0x0), vc7a
    0xc7d: vc7d(0x20) = CONST 
    0xc7f: vc7f(0x20) = ADD vc7d(0x20), vc4c(0x0)
    0xc82: MSTORE vc7f(0x20), vc4a(0x2)
    0xc83: vc83(0x20) = CONST 
    0xc85: vc85(0x40) = ADD vc83(0x20), vc7f(0x20)
    0xc86: vc86(0x0) = CONST 
    0xc88: vc88 = SHA3 vc86(0x0), vc85(0x40)
    0xc89: vc89(0x0) = CONST 
    0xc8b: vc8b = CALLER 
    0xc8c: vc8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xca1: vca1 = AND vc8c(0xffffffffffffffffffffffffffffffffffffffff), vc8b
    0xca2: vca2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcb7: vcb7 = AND vca2(0xffffffffffffffffffffffffffffffffffffffff), vca1
    0xcb9: MSTORE vc89(0x0), vcb7
    0xcba: vcba(0x20) = CONST 
    0xcbc: vcbc(0x20) = ADD vcba(0x20), vc89(0x0)
    0xcbf: MSTORE vcbc(0x20), vc88
    0xcc0: vcc0(0x20) = CONST 
    0xcc2: vcc2(0x40) = ADD vcc0(0x20), vcbc(0x20)
    0xcc3: vcc3(0x0) = CONST 
    0xcc5: vcc5 = SHA3 vcc3(0x0), vcc2(0x40)
    0xcc8: SSTORE vcc5, vc48_0
    0xccb: vccb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xce0: vce0 = AND vccb(0xffffffffffffffffffffffffffffffffffffffff), v2ad
    0xce2: vce2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xcf7: vcf7 = AND vce2(0xffffffffffffffffffffffffffffffffffffffff), v28e
    0xcf8: vcf8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0xd1a: vd1a(0x40) = CONST 
    0xd1c: vd1c = MLOAD vd1a(0x40)
    0xd20: MSTORE vd1c, v2b6
    0xd21: vd21(0x20) = CONST 
    0xd23: vd23 = ADD vd21(0x20), vd1c
    0xd27: vd27(0x40) = CONST 
    0xd29: vd29 = MLOAD vd27(0x40)
    0xd2c: vd2c = SUB vd23, vd29
    0xd2e: LOG3 vd29, vd2c, vcf8(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vcf7, vce0
    0xd2f: vd2f(0x1) = CONST 
    0xd39: JUMP v271(0x2c4)

    Begin block 0x2c4
    prev=[0xc49], succ=[]
    =================================
    0x2c5: v2c5(0x40) = CONST 
    0x2c7: v2c7 = MLOAD v2c5(0x40)
    0x2ca: v2ca = ISZERO vd2f(0x1)
    0x2cb: v2cb = ISZERO v2ca
    0x2cc: v2cc = ISZERO v2cb
    0x2cd: v2cd = ISZERO v2cc
    0x2cf: MSTORE v2c7, v2cd
    0x2d0: v2d0(0x20) = CONST 
    0x2d2: v2d2 = ADD v2d0(0x20), v2c7
    0x2d6: v2d6(0x40) = CONST 
    0x2d8: v2d8 = MLOAD v2d6(0x40)
    0x2db: v2db = SUB v2d2, v2d8
    0x2dd: RETURN v2d8, v2db

}

function decimals()() public {
    Begin block 0x2de
    prev=[], succ=[0x2e5, 0x2e9]
    =================================
    0x2df: v2df = CALLVALUE 
    0x2e0: v2e0 = ISZERO v2df
    0x2e1: v2e1(0x2e9) = CONST 
    0x2e4: JUMPI v2e1(0x2e9), v2e0

    Begin block 0x2e5
    prev=[0x2de], succ=[]
    =================================
    0x2e5: v2e5(0x0) = CONST 
    0x2e8: REVERT v2e5(0x0), v2e5(0x0)

    Begin block 0x2e9
    prev=[0x2de], succ=[0xd3a]
    =================================
    0x2ea: v2ea(0x2f1) = CONST 
    0x2ed: v2ed(0xd3a) = CONST 
    0x2f0: JUMP v2ed(0xd3a)

    Begin block 0xd3a
    prev=[0x2e9], succ=[0x2f1]
    =================================
    0xd3b: vd3b(0x12) = CONST 
    0xd3e: JUMP v2ea(0x2f1)

    Begin block 0x2f1
    prev=[0xd3a], succ=[]
    =================================
    0x2f2: v2f2(0x40) = CONST 
    0x2f4: v2f4 = MLOAD v2f2(0x40)
    0x2f8: MSTORE v2f4, vd3b(0x12)
    0x2f9: v2f9(0x20) = CONST 
    0x2fb: v2fb = ADD v2f9(0x20), v2f4
    0x2ff: v2ff(0x40) = CONST 
    0x301: v301 = MLOAD v2ff(0x40)
    0x304: v304 = SUB v2fb, v301
    0x306: RETURN v301, v304

}

function withdraw()() public {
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
    prev=[0x307], succ=[0x31a]
    =================================
    0x313: v313(0x31a) = CONST 
    0x316: v316(0xd3f) = CONST 
    0x319: CALLPRIVATE v316(0xd3f), v313(0x31a)

    Begin block 0x31a
    prev=[0x312], succ=[]
    =================================
    0x31b: STOP 

}

function burn(uint256)() public {
    Begin block 0x31c
    prev=[], succ=[0x323, 0x327]
    =================================
    0x31d: v31d = CALLVALUE 
    0x31e: v31e = ISZERO v31d
    0x31f: v31f(0x327) = CONST 
    0x322: JUMPI v31f(0x327), v31e

    Begin block 0x323
    prev=[0x31c], succ=[]
    =================================
    0x323: v323(0x0) = CONST 
    0x326: REVERT v323(0x0), v323(0x0)

    Begin block 0x327
    prev=[0x31c], succ=[0xe16]
    =================================
    0x328: v328(0x33d) = CONST 
    0x32b: v32b(0x4) = CONST 
    0x32f: v32f = CALLDATALOAD v32b(0x4)
    0x331: v331(0x20) = CONST 
    0x333: v333(0x24) = ADD v331(0x20), v32b(0x4)
    0x339: v339(0xe16) = CONST 
    0x33c: JUMP v339(0xe16)

    Begin block 0xe16
    prev=[0x327], succ=[0xe22, 0xe26]
    =================================
    0xe17: ve17(0x0) = CONST 
    0xe1b: ve1b = GT v32f, ve17(0x0)
    0xe1c: ve1c = ISZERO ve1b
    0xe1d: ve1d = ISZERO ve1c
    0xe1e: ve1e(0xe26) = CONST 
    0xe21: JUMPI ve1e(0xe26), ve1d

    Begin block 0xe22
    prev=[0xe16], succ=[]
    =================================
    0xe22: ve22(0x0) = CONST 
    0xe25: REVERT ve22(0x0), ve22(0x0)

    Begin block 0xe26
    prev=[0xe16], succ=[0xe7b]
    =================================
    0xe27: ve27 = CALLER 
    0xe2a: ve2a(0xe7b) = CONST 
    0xe2e: ve2e(0x1) = CONST 
    0xe30: ve30(0x0) = CONST 
    0xe33: ve33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe48: ve48 = AND ve33(0xffffffffffffffffffffffffffffffffffffffff), ve27
    0xe49: ve49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe5e: ve5e = AND ve49(0xffffffffffffffffffffffffffffffffffffffff), ve48
    0xe60: MSTORE ve30(0x0), ve5e
    0xe61: ve61(0x20) = CONST 
    0xe63: ve63(0x20) = ADD ve61(0x20), ve30(0x0)
    0xe66: MSTORE ve63(0x20), ve2e(0x1)
    0xe67: ve67(0x20) = CONST 
    0xe69: ve69(0x40) = ADD ve67(0x20), ve63(0x20)
    0xe6a: ve6a(0x0) = CONST 
    0xe6c: ve6c = SHA3 ve6a(0x0), ve69(0x40)
    0xe6d: ve6d = SLOAD ve6c
    0xe6e: ve6e(0x1a07) = CONST 
    0xe74: ve74(0xffffffff) = CONST 
    0xe79: ve79(0x1a07) = AND ve74(0xffffffff), ve6e(0x1a07)
    0xe7a: ve7a_0 = CALLPRIVATE ve79(0x1a07), v32f, ve6d, ve2a(0xe7b)

    Begin block 0xe7b
    prev=[0xe26], succ=[0xed3]
    =================================
    0xe7c: ve7c(0x1) = CONST 
    0xe7e: ve7e(0x0) = CONST 
    0xe81: ve81(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe96: ve96 = AND ve81(0xffffffffffffffffffffffffffffffffffffffff), ve27
    0xe97: ve97(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xeac: veac = AND ve97(0xffffffffffffffffffffffffffffffffffffffff), ve96
    0xeae: MSTORE ve7e(0x0), veac
    0xeaf: veaf(0x20) = CONST 
    0xeb1: veb1(0x20) = ADD veaf(0x20), ve7e(0x0)
    0xeb4: MSTORE veb1(0x20), ve7c(0x1)
    0xeb5: veb5(0x20) = CONST 
    0xeb7: veb7(0x40) = ADD veb5(0x20), veb1(0x20)
    0xeb8: veb8(0x0) = CONST 
    0xeba: veba = SHA3 veb8(0x0), veb7(0x40)
    0xebd: SSTORE veba, ve7a_0
    0xebf: vebf(0xed3) = CONST 
    0xec3: vec3(0x0) = CONST 
    0xec5: vec5 = SLOAD vec3(0x0)
    0xec6: vec6(0x1a07) = CONST 
    0xecc: vecc(0xffffffff) = CONST 
    0xed1: ved1(0x1a07) = AND vecc(0xffffffff), vec6(0x1a07)
    0xed2: ved2_0 = CALLPRIVATE ved1(0x1a07), v32f, vec5, vebf(0xed3)

    Begin block 0xed3
    prev=[0xe7b], succ=[0x33d]
    =================================
    0xed4: ved4(0x0) = CONST 
    0xed8: SSTORE ved4(0x0), ved2_0
    0xedb: vedb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xef0: vef0 = AND vedb(0xffffffffffffffffffffffffffffffffffffffff), ve27
    0xef1: vef1(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0xf13: vf13(0x40) = CONST 
    0xf15: vf15 = MLOAD vf13(0x40)
    0xf19: MSTORE vf15, v32f
    0xf1a: vf1a(0x20) = CONST 
    0xf1c: vf1c = ADD vf1a(0x20), vf15
    0xf20: vf20(0x40) = CONST 
    0xf22: vf22 = MLOAD vf20(0x40)
    0xf25: vf25 = SUB vf1c, vf22
    0xf27: LOG2 vf22, vf25, vef1(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), vef0
    0xf2a: JUMP v328(0x33d)

    Begin block 0x33d
    prev=[0xed3], succ=[]
    =================================
    0x33e: STOP 

}

function multiSigWallet()() public {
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
    prev=[0x33f], succ=[0xf2b]
    =================================
    0x34b: v34b(0x352) = CONST 
    0x34e: v34e(0xf2b) = CONST 
    0x351: JUMP v34e(0xf2b)

    Begin block 0xf2b
    prev=[0x34a], succ=[0x352]
    =================================
    0xf2c: vf2c(0x3) = CONST 
    0xf2e: vf2e(0x0) = CONST 
    0xf31: vf31 = SLOAD vf2c(0x3)
    0xf33: vf33(0x100) = CONST 
    0xf36: vf36(0x1) = EXP vf33(0x100), vf2e(0x0)
    0xf38: vf38 = DIV vf31, vf36(0x1)
    0xf39: vf39(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf4e: vf4e = AND vf39(0xffffffffffffffffffffffffffffffffffffffff), vf38
    0xf50: JUMP v34b(0x352)

    Begin block 0x352
    prev=[0xf2b], succ=[]
    =================================
    0x353: v353(0x40) = CONST 
    0x355: v355 = MLOAD v353(0x40)
    0x358: v358(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36d: v36d = AND v358(0xffffffffffffffffffffffffffffffffffffffff), vf4e
    0x36e: v36e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x383: v383 = AND v36e(0xffffffffffffffffffffffffffffffffffffffff), v36d
    0x385: MSTORE v355, v383
    0x386: v386(0x20) = CONST 
    0x388: v388 = ADD v386(0x20), v355
    0x38c: v38c(0x40) = CONST 
    0x38e: v38e = MLOAD v38c(0x40)
    0x391: v391 = SUB v388, v38e
    0x393: RETURN v38e, v391

}

function finalize()() public {
    Begin block 0x394
    prev=[], succ=[0x39b, 0x39f]
    =================================
    0x395: v395 = CALLVALUE 
    0x396: v396 = ISZERO v395
    0x397: v397(0x39f) = CONST 
    0x39a: JUMPI v397(0x39f), v396

    Begin block 0x39b
    prev=[0x394], succ=[]
    =================================
    0x39b: v39b(0x0) = CONST 
    0x39e: REVERT v39b(0x0), v39b(0x0)

    Begin block 0x39f
    prev=[0x394], succ=[0xf51]
    =================================
    0x3a0: v3a0(0x3a7) = CONST 
    0x3a3: v3a3(0xf51) = CONST 
    0x3a6: JUMP v3a3(0xf51)

    Begin block 0xf51
    prev=[0x39f], succ=[0xfa9, 0xfad]
    =================================
    0xf52: vf52 = CALLER 
    0xf53: vf53(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf68: vf68 = AND vf53(0xffffffffffffffffffffffffffffffffffffffff), vf52
    0xf69: vf69(0x4) = CONST 
    0xf6b: vf6b(0x0) = CONST 
    0xf6e: vf6e = SLOAD vf69(0x4)
    0xf70: vf70(0x100) = CONST 
    0xf73: vf73(0x1) = EXP vf70(0x100), vf6b(0x0)
    0xf75: vf75 = DIV vf6e, vf73(0x1)
    0xf76: vf76(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf8b: vf8b = AND vf76(0xffffffffffffffffffffffffffffffffffffffff), vf75
    0xf8c: vf8c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xfa1: vfa1 = AND vf8c(0xffffffffffffffffffffffffffffffffffffffff), vf8b
    0xfa2: vfa2 = EQ vfa1, vf68
    0xfa3: vfa3 = ISZERO vfa2
    0xfa4: vfa4 = ISZERO vfa3
    0xfa5: vfa5(0xfad) = CONST 
    0xfa8: JUMPI vfa5(0xfad), vfa4

    Begin block 0xfa9
    prev=[0xf51], succ=[]
    =================================
    0xfa9: vfa9(0x0) = CONST 
    0xfac: REVERT vfa9(0x0), vfa9(0x0)

    Begin block 0xfad
    prev=[0xf51], succ=[0x3a7]
    =================================
    0xfae: vfae(0x0) = CONST 
    0xfb0: vfb0(0x4) = CONST 
    0xfb2: vfb2(0x14) = CONST 
    0xfb4: vfb4(0x100) = CONST 
    0xfb7: vfb7(0x10000000000000000000000000000000000000000) = EXP vfb4(0x100), vfb2(0x14)
    0xfb9: vfb9 = SLOAD vfb0(0x4)
    0xfbb: vfbb(0xff) = CONST 
    0xfbd: vfbd(0xff0000000000000000000000000000000000000000) = MUL vfbb(0xff), vfb7(0x10000000000000000000000000000000000000000)
    0xfbe: vfbe(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT vfbd(0xff0000000000000000000000000000000000000000)
    0xfbf: vfbf = AND vfbe(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), vfb9
    0xfc2: vfc2(0x1) = ISZERO vfae(0x0)
    0xfc3: vfc3(0x0) = ISZERO vfc2(0x1)
    0xfc4: vfc4(0x0) = MUL vfc3(0x0), vfb7(0x10000000000000000000000000000000000000000)
    0xfc5: vfc5 = OR vfc4(0x0), vfbf
    0xfc7: SSTORE vfb0(0x4), vfc5
    0xfc9: vfc9(0xae5184fba832cb2b1f702aca6117b8d265eaf03ad33eb133f19dde0f5920fa08) = CONST 
    0xfea: vfea(0x40) = CONST 
    0xfec: vfec = MLOAD vfea(0x40)
    0xfed: vfed(0x40) = CONST 
    0xfef: vfef = MLOAD vfed(0x40)
    0xff2: vff2 = SUB vfec, vfef
    0xff4: LOG1 vfef, vff2, vfc9(0xae5184fba832cb2b1f702aca6117b8d265eaf03ad33eb133f19dde0f5920fa08)
    0xff5: JUMP v3a0(0x3a7)

    Begin block 0x3a7
    prev=[0xfad], succ=[]
    =================================
    0x3a8: STOP 

}

function decreaseApproval(address,uint256)() public {
    Begin block 0x3a9
    prev=[], succ=[0x3b0, 0x3b4]
    =================================
    0x3aa: v3aa = CALLVALUE 
    0x3ab: v3ab = ISZERO v3aa
    0x3ac: v3ac(0x3b4) = CONST 
    0x3af: JUMPI v3ac(0x3b4), v3ab

    Begin block 0x3b0
    prev=[0x3a9], succ=[]
    =================================
    0x3b0: v3b0(0x0) = CONST 
    0x3b3: REVERT v3b0(0x0), v3b0(0x0)

    Begin block 0x3b4
    prev=[0x3a9], succ=[0xff6]
    =================================
    0x3b5: v3b5(0x3e9) = CONST 
    0x3b8: v3b8(0x4) = CONST 
    0x3bc: v3bc = CALLDATALOAD v3b8(0x4)
    0x3bd: v3bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d2: v3d2 = AND v3bd(0xffffffffffffffffffffffffffffffffffffffff), v3bc
    0x3d4: v3d4(0x20) = CONST 
    0x3d6: v3d6(0x24) = ADD v3d4(0x20), v3b8(0x4)
    0x3db: v3db = CALLDATALOAD v3d6(0x24)
    0x3dd: v3dd(0x20) = CONST 
    0x3df: v3df(0x44) = ADD v3dd(0x20), v3d6(0x24)
    0x3e5: v3e5(0xff6) = CONST 
    0x3e8: JUMP v3e5(0xff6)

    Begin block 0xff6
    prev=[0x3b4], succ=[0x1081, 0x1107]
    =================================
    0xff7: vff7(0x0) = CONST 
    0xffa: vffa(0x2) = CONST 
    0xffc: vffc(0x0) = CONST 
    0xffe: vffe = CALLER 
    0xfff: vfff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1014: v1014 = AND vfff(0xffffffffffffffffffffffffffffffffffffffff), vffe
    0x1015: v1015(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x102a: v102a = AND v1015(0xffffffffffffffffffffffffffffffffffffffff), v1014
    0x102c: MSTORE vffc(0x0), v102a
    0x102d: v102d(0x20) = CONST 
    0x102f: v102f(0x20) = ADD v102d(0x20), vffc(0x0)
    0x1032: MSTORE v102f(0x20), vffa(0x2)
    0x1033: v1033(0x20) = CONST 
    0x1035: v1035(0x40) = ADD v1033(0x20), v102f(0x20)
    0x1036: v1036(0x0) = CONST 
    0x1038: v1038 = SHA3 v1036(0x0), v1035(0x40)
    0x1039: v1039(0x0) = CONST 
    0x103c: v103c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1051: v1051 = AND v103c(0xffffffffffffffffffffffffffffffffffffffff), v3d2
    0x1052: v1052(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1067: v1067 = AND v1052(0xffffffffffffffffffffffffffffffffffffffff), v1051
    0x1069: MSTORE v1039(0x0), v1067
    0x106a: v106a(0x20) = CONST 
    0x106c: v106c(0x20) = ADD v106a(0x20), v1039(0x0)
    0x106f: MSTORE v106c(0x20), v1038
    0x1070: v1070(0x20) = CONST 
    0x1072: v1072(0x40) = ADD v1070(0x20), v106c(0x20)
    0x1073: v1073(0x0) = CONST 
    0x1075: v1075 = SHA3 v1073(0x0), v1072(0x40)
    0x1076: v1076 = SLOAD v1075
    0x107b: v107b = GT v3db, v1076
    0x107c: v107c = ISZERO v107b
    0x107d: v107d(0x1107) = CONST 
    0x1080: JUMPI v107d(0x1107), v107c

    Begin block 0x1081
    prev=[0xff6], succ=[0x119b]
    =================================
    0x1081: v1081(0x0) = CONST 
    0x1083: v1083(0x2) = CONST 
    0x1085: v1085(0x0) = CONST 
    0x1087: v1087 = CALLER 
    0x1088: v1088(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x109d: v109d = AND v1088(0xffffffffffffffffffffffffffffffffffffffff), v1087
    0x109e: v109e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10b3: v10b3 = AND v109e(0xffffffffffffffffffffffffffffffffffffffff), v109d
    0x10b5: MSTORE v1085(0x0), v10b3
    0x10b6: v10b6(0x20) = CONST 
    0x10b8: v10b8(0x20) = ADD v10b6(0x20), v1085(0x0)
    0x10bb: MSTORE v10b8(0x20), v1083(0x2)
    0x10bc: v10bc(0x20) = CONST 
    0x10be: v10be(0x40) = ADD v10bc(0x20), v10b8(0x20)
    0x10bf: v10bf(0x0) = CONST 
    0x10c1: v10c1 = SHA3 v10bf(0x0), v10be(0x40)
    0x10c2: v10c2(0x0) = CONST 
    0x10c5: v10c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10da: v10da = AND v10c5(0xffffffffffffffffffffffffffffffffffffffff), v3d2
    0x10db: v10db(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10f0: v10f0 = AND v10db(0xffffffffffffffffffffffffffffffffffffffff), v10da
    0x10f2: MSTORE v10c2(0x0), v10f0
    0x10f3: v10f3(0x20) = CONST 
    0x10f5: v10f5(0x20) = ADD v10f3(0x20), v10c2(0x0)
    0x10f8: MSTORE v10f5(0x20), v10c1
    0x10f9: v10f9(0x20) = CONST 
    0x10fb: v10fb(0x40) = ADD v10f9(0x20), v10f5(0x20)
    0x10fc: v10fc(0x0) = CONST 
    0x10fe: v10fe = SHA3 v10fc(0x0), v10fb(0x40)
    0x1101: SSTORE v10fe, v1081(0x0)
    0x1103: v1103(0x119b) = CONST 
    0x1106: JUMP v1103(0x119b)

    Begin block 0x119b
    prev=[0x1081, 0x111a], succ=[0x3e9]
    =================================
    0x119d: v119d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11b2: v11b2 = AND v119d(0xffffffffffffffffffffffffffffffffffffffff), v3d2
    0x11b3: v11b3 = CALLER 
    0x11b4: v11b4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x11c9: v11c9 = AND v11b4(0xffffffffffffffffffffffffffffffffffffffff), v11b3
    0x11ca: v11ca(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x11eb: v11eb(0x2) = CONST 
    0x11ed: v11ed(0x0) = CONST 
    0x11ef: v11ef = CALLER 
    0x11f0: v11f0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1205: v1205 = AND v11f0(0xffffffffffffffffffffffffffffffffffffffff), v11ef
    0x1206: v1206(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x121b: v121b = AND v1206(0xffffffffffffffffffffffffffffffffffffffff), v1205
    0x121d: MSTORE v11ed(0x0), v121b
    0x121e: v121e(0x20) = CONST 
    0x1220: v1220(0x20) = ADD v121e(0x20), v11ed(0x0)
    0x1223: MSTORE v1220(0x20), v11eb(0x2)
    0x1224: v1224(0x20) = CONST 
    0x1226: v1226(0x40) = ADD v1224(0x20), v1220(0x20)
    0x1227: v1227(0x0) = CONST 
    0x1229: v1229 = SHA3 v1227(0x0), v1226(0x40)
    0x122a: v122a(0x0) = CONST 
    0x122d: v122d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1242: v1242 = AND v122d(0xffffffffffffffffffffffffffffffffffffffff), v3d2
    0x1243: v1243(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1258: v1258 = AND v1243(0xffffffffffffffffffffffffffffffffffffffff), v1242
    0x125a: MSTORE v122a(0x0), v1258
    0x125b: v125b(0x20) = CONST 
    0x125d: v125d(0x20) = ADD v125b(0x20), v122a(0x0)
    0x1260: MSTORE v125d(0x20), v1229
    0x1261: v1261(0x20) = CONST 
    0x1263: v1263(0x40) = ADD v1261(0x20), v125d(0x20)
    0x1264: v1264(0x0) = CONST 
    0x1266: v1266 = SHA3 v1264(0x0), v1263(0x40)
    0x1267: v1267 = SLOAD v1266
    0x1268: v1268(0x40) = CONST 
    0x126a: v126a = MLOAD v1268(0x40)
    0x126e: MSTORE v126a, v1267
    0x126f: v126f(0x20) = CONST 
    0x1271: v1271 = ADD v126f(0x20), v126a
    0x1275: v1275(0x40) = CONST 
    0x1277: v1277 = MLOAD v1275(0x40)
    0x127a: v127a = SUB v1271, v1277
    0x127c: LOG3 v1277, v127a, v11ca(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v11c9, v11b2
    0x127d: v127d(0x1) = CONST 
    0x1286: JUMP v3b5(0x3e9)

    Begin block 0x3e9
    prev=[0x119b], succ=[]
    =================================
    0x3ea: v3ea(0x40) = CONST 
    0x3ec: v3ec = MLOAD v3ea(0x40)
    0x3ef: v3ef = ISZERO v127d(0x1)
    0x3f0: v3f0 = ISZERO v3ef
    0x3f1: v3f1 = ISZERO v3f0
    0x3f2: v3f2 = ISZERO v3f1
    0x3f4: MSTORE v3ec, v3f2
    0x3f5: v3f5(0x20) = CONST 
    0x3f7: v3f7 = ADD v3f5(0x20), v3ec
    0x3fb: v3fb(0x40) = CONST 
    0x3fd: v3fd = MLOAD v3fb(0x40)
    0x400: v400 = SUB v3f7, v3fd
    0x402: RETURN v3fd, v400

    Begin block 0x1107
    prev=[0xff6], succ=[0x111a]
    =================================
    0x1108: v1108(0x111a) = CONST 
    0x110d: v110d(0x1a07) = CONST 
    0x1113: v1113(0xffffffff) = CONST 
    0x1118: v1118(0x1a07) = AND v1113(0xffffffff), v110d(0x1a07)
    0x1119: v1119_0 = CALLPRIVATE v1118(0x1a07), v3db, v1076, v1108(0x111a)

    Begin block 0x111a
    prev=[0x1107], succ=[0x119b]
    =================================
    0x111b: v111b(0x2) = CONST 
    0x111d: v111d(0x0) = CONST 
    0x111f: v111f = CALLER 
    0x1120: v1120(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1135: v1135 = AND v1120(0xffffffffffffffffffffffffffffffffffffffff), v111f
    0x1136: v1136(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114b: v114b = AND v1136(0xffffffffffffffffffffffffffffffffffffffff), v1135
    0x114d: MSTORE v111d(0x0), v114b
    0x114e: v114e(0x20) = CONST 
    0x1150: v1150(0x20) = ADD v114e(0x20), v111d(0x0)
    0x1153: MSTORE v1150(0x20), v111b(0x2)
    0x1154: v1154(0x20) = CONST 
    0x1156: v1156(0x40) = ADD v1154(0x20), v1150(0x20)
    0x1157: v1157(0x0) = CONST 
    0x1159: v1159 = SHA3 v1157(0x0), v1156(0x40)
    0x115a: v115a(0x0) = CONST 
    0x115d: v115d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1172: v1172 = AND v115d(0xffffffffffffffffffffffffffffffffffffffff), v3d2
    0x1173: v1173(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1188: v1188 = AND v1173(0xffffffffffffffffffffffffffffffffffffffff), v1172
    0x118a: MSTORE v115a(0x0), v1188
    0x118b: v118b(0x20) = CONST 
    0x118d: v118d(0x20) = ADD v118b(0x20), v115a(0x0)
    0x1190: MSTORE v118d(0x20), v1159
    0x1191: v1191(0x20) = CONST 
    0x1193: v1193(0x40) = ADD v1191(0x20), v118d(0x20)
    0x1194: v1194(0x0) = CONST 
    0x1196: v1196 = SHA3 v1194(0x0), v1193(0x40)
    0x1199: SSTORE v1196, v1119_0
    0x5cae: v5cae(0x119b) = CONST 
    0x5cce: JUMP v5cae(0x119b)

}

function balanceOf(address)() public {
    Begin block 0x403
    prev=[], succ=[0x40a, 0x40e]
    =================================
    0x404: v404 = CALLVALUE 
    0x405: v405 = ISZERO v404
    0x406: v406(0x40e) = CONST 
    0x409: JUMPI v406(0x40e), v405

    Begin block 0x40a
    prev=[0x403], succ=[]
    =================================
    0x40a: v40a(0x0) = CONST 
    0x40d: REVERT v40a(0x0), v40a(0x0)

    Begin block 0x40e
    prev=[0x403], succ=[0x1287]
    =================================
    0x40f: v40f(0x43a) = CONST 
    0x412: v412(0x4) = CONST 
    0x416: v416 = CALLDATALOAD v412(0x4)
    0x417: v417(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42c: v42c = AND v417(0xffffffffffffffffffffffffffffffffffffffff), v416
    0x42e: v42e(0x20) = CONST 
    0x430: v430(0x24) = ADD v42e(0x20), v412(0x4)
    0x436: v436(0x1287) = CONST 
    0x439: JUMP v436(0x1287)

    Begin block 0x1287
    prev=[0x40e], succ=[0x43a]
    =================================
    0x1288: v1288(0x0) = CONST 
    0x128a: v128a(0x1) = CONST 
    0x128c: v128c(0x0) = CONST 
    0x128f: v128f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12a4: v12a4 = AND v128f(0xffffffffffffffffffffffffffffffffffffffff), v42c
    0x12a5: v12a5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ba: v12ba = AND v12a5(0xffffffffffffffffffffffffffffffffffffffff), v12a4
    0x12bc: MSTORE v128c(0x0), v12ba
    0x12bd: v12bd(0x20) = CONST 
    0x12bf: v12bf(0x20) = ADD v12bd(0x20), v128c(0x0)
    0x12c2: MSTORE v12bf(0x20), v128a(0x1)
    0x12c3: v12c3(0x20) = CONST 
    0x12c5: v12c5(0x40) = ADD v12c3(0x20), v12bf(0x20)
    0x12c6: v12c6(0x0) = CONST 
    0x12c8: v12c8 = SHA3 v12c6(0x0), v12c5(0x40)
    0x12c9: v12c9 = SLOAD v12c8
    0x12cf: JUMP v40f(0x43a)

    Begin block 0x43a
    prev=[0x1287], succ=[]
    =================================
    0x43b: v43b(0x40) = CONST 
    0x43d: v43d = MLOAD v43b(0x40)
    0x441: MSTORE v43d, v12c9
    0x442: v442(0x20) = CONST 
    0x444: v444 = ADD v442(0x20), v43d
    0x448: v448(0x40) = CONST 
    0x44a: v44a = MLOAD v448(0x40)
    0x44d: v44d = SUB v444, v44a
    0x44f: RETURN v44a, v44d

}

function oneTokenInWei()() public {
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
    prev=[0x450], succ=[0x12d0]
    =================================
    0x45c: v45c(0x463) = CONST 
    0x45f: v45f(0x12d0) = CONST 
    0x462: JUMP v45f(0x12d0)

    Begin block 0x12d0
    prev=[0x45b], succ=[0x463]
    =================================
    0x12d1: v12d1(0x5) = CONST 
    0x12d3: v12d3 = SLOAD v12d1(0x5)
    0x12d5: JUMP v45c(0x463)

    Begin block 0x463
    prev=[0x12d0], succ=[]
    =================================
    0x464: v464(0x40) = CONST 
    0x466: v466 = MLOAD v464(0x40)
    0x46a: MSTORE v466, v12d3
    0x46b: v46b(0x20) = CONST 
    0x46d: v46d = ADD v46b(0x20), v466
    0x471: v471(0x40) = CONST 
    0x473: v473 = MLOAD v471(0x40)
    0x476: v476 = SUB v46d, v473
    0x478: RETURN v473, v476

}

function owner()() public {
    Begin block 0x479
    prev=[], succ=[0x480, 0x484]
    =================================
    0x47a: v47a = CALLVALUE 
    0x47b: v47b = ISZERO v47a
    0x47c: v47c(0x484) = CONST 
    0x47f: JUMPI v47c(0x484), v47b

    Begin block 0x480
    prev=[0x479], succ=[]
    =================================
    0x480: v480(0x0) = CONST 
    0x483: REVERT v480(0x0), v480(0x0)

    Begin block 0x484
    prev=[0x479], succ=[0x12d6]
    =================================
    0x485: v485(0x48c) = CONST 
    0x488: v488(0x12d6) = CONST 
    0x48b: JUMP v488(0x12d6)

    Begin block 0x12d6
    prev=[0x484], succ=[0x48c]
    =================================
    0x12d7: v12d7(0x4) = CONST 
    0x12d9: v12d9(0x0) = CONST 
    0x12dc: v12dc = SLOAD v12d7(0x4)
    0x12de: v12de(0x100) = CONST 
    0x12e1: v12e1(0x1) = EXP v12de(0x100), v12d9(0x0)
    0x12e3: v12e3 = DIV v12dc, v12e1(0x1)
    0x12e4: v12e4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12f9: v12f9 = AND v12e4(0xffffffffffffffffffffffffffffffffffffffff), v12e3
    0x12fb: JUMP v485(0x48c)

    Begin block 0x48c
    prev=[0x12d6], succ=[]
    =================================
    0x48d: v48d(0x40) = CONST 
    0x48f: v48f = MLOAD v48d(0x40)
    0x492: v492(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4a7: v4a7 = AND v492(0xffffffffffffffffffffffffffffffffffffffff), v12f9
    0x4a8: v4a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4bd: v4bd = AND v4a8(0xffffffffffffffffffffffffffffffffffffffff), v4a7
    0x4bf: MSTORE v48f, v4bd
    0x4c0: v4c0(0x20) = CONST 
    0x4c2: v4c2 = ADD v4c0(0x20), v48f
    0x4c6: v4c6(0x40) = CONST 
    0x4c8: v4c8 = MLOAD v4c6(0x40)
    0x4cb: v4cb = SUB v4c2, v4c8
    0x4cd: RETURN v4c8, v4cb

}

function token_creation_cap()() public {
    Begin block 0x4ce
    prev=[], succ=[0x4d5, 0x4d9]
    =================================
    0x4cf: v4cf = CALLVALUE 
    0x4d0: v4d0 = ISZERO v4cf
    0x4d1: v4d1(0x4d9) = CONST 
    0x4d4: JUMPI v4d1(0x4d9), v4d0

    Begin block 0x4d5
    prev=[0x4ce], succ=[]
    =================================
    0x4d5: v4d5(0x0) = CONST 
    0x4d8: REVERT v4d5(0x0), v4d5(0x0)

    Begin block 0x4d9
    prev=[0x4ce], succ=[0x12fc]
    =================================
    0x4da: v4da(0x4e1) = CONST 
    0x4dd: v4dd(0x12fc) = CONST 
    0x4e0: JUMP v4dd(0x12fc)

    Begin block 0x12fc
    prev=[0x4d9], succ=[0x4e1]
    =================================
    0x12fd: v12fd(0x12) = CONST 
    0x12ff: v12ff(0xa) = CONST 
    0x1301: v1301(0xde0b6b3a7640000) = EXP v12ff(0xa), v12fd(0x12)
    0x1302: v1302(0x1ad27480) = CONST 
    0x1307: v1307(0x1743b34e18439b502000000) = MUL v1302(0x1ad27480), v1301(0xde0b6b3a7640000)
    0x1309: JUMP v4da(0x4e1)

    Begin block 0x4e1
    prev=[0x12fc], succ=[]
    =================================
    0x4e2: v4e2(0x40) = CONST 
    0x4e4: v4e4 = MLOAD v4e2(0x40)
    0x4e8: MSTORE v4e4, v1307(0x1743b34e18439b502000000)
    0x4e9: v4e9(0x20) = CONST 
    0x4eb: v4eb = ADD v4e9(0x20), v4e4
    0x4ef: v4ef(0x40) = CONST 
    0x4f1: v4f1 = MLOAD v4ef(0x40)
    0x4f4: v4f4 = SUB v4eb, v4f1
    0x4f6: RETURN v4f1, v4f4

}

function symbol()() public {
    Begin block 0x4f7
    prev=[], succ=[0x4fe, 0x502]
    =================================
    0x4f8: v4f8 = CALLVALUE 
    0x4f9: v4f9 = ISZERO v4f8
    0x4fa: v4fa(0x502) = CONST 
    0x4fd: JUMPI v4fa(0x502), v4f9

    Begin block 0x4fe
    prev=[0x4f7], succ=[]
    =================================
    0x4fe: v4fe(0x0) = CONST 
    0x501: REVERT v4fe(0x0), v4fe(0x0)

    Begin block 0x502
    prev=[0x4f7], succ=[0x130a]
    =================================
    0x503: v503(0x50a) = CONST 
    0x506: v506(0x130a) = CONST 
    0x509: JUMP v506(0x130a)

    Begin block 0x130a
    prev=[0x502], succ=[0x50a]
    =================================
    0x130b: v130b(0x40) = CONST 
    0x130e: v130e = MLOAD v130b(0x40)
    0x1311: v1311 = ADD v130e, v130b(0x40)
    0x1312: v1312(0x40) = CONST 
    0x1314: MSTORE v1312(0x40), v1311
    0x1316: v1316(0x5) = CONST 
    0x1319: MSTORE v130e, v1316(0x5)
    0x131a: v131a(0x20) = CONST 
    0x131c: v131c = ADD v131a(0x20), v130e
    0x131d: v131d(0x534f46494e000000000000000000000000000000000000000000000000000000) = CONST 
    0x133f: MSTORE v131c, v131d(0x534f46494e000000000000000000000000000000000000000000000000000000)
    0x1342: JUMP v503(0x50a)

    Begin block 0x50a
    prev=[0x130a], succ=[0x52f]
    =================================
    0x50b: v50b(0x40) = CONST 
    0x50d: v50d = MLOAD v50b(0x40)
    0x510: v510(0x20) = CONST 
    0x512: v512 = ADD v510(0x20), v50d
    0x515: v515 = SUB v512, v50d
    0x517: MSTORE v50d, v515
    0x51b: v51b = MLOAD v130e
    0x51d: MSTORE v512, v51b
    0x51e: v51e(0x20) = CONST 
    0x520: v520 = ADD v51e(0x20), v512
    0x524: v524 = MLOAD v130e
    0x526: v526(0x20) = CONST 
    0x528: v528 = ADD v526(0x20), v130e
    0x52d: v52d(0x0) = CONST 
    0x48ae: v48ae(0x52f) = CONST 
    0x48ce: JUMP v48ae(0x52f)

    Begin block 0x52f
    prev=[0x50a, 0x538], succ=[0x538, 0x54a]
    =================================
    0x52f_0x0: v52f_0 = PHI v52d(0x0), v543
    0x532: v532 = LT v52f_0, v524
    0x533: v533 = ISZERO v532
    0x534: v534(0x54a) = CONST 
    0x537: JUMPI v534(0x54a), v533

    Begin block 0x538
    prev=[0x52f], succ=[0x52f]
    =================================
    0x538_0x0: v538_0 = PHI v52d(0x0), v543
    0x53a: v53a = ADD v528, v538_0
    0x53b: v53b = MLOAD v53a
    0x53e: v53e = ADD v520, v538_0
    0x53f: MSTORE v53e, v53b
    0x540: v540(0x20) = CONST 
    0x543: v543 = ADD v538_0, v540(0x20)
    0x546: v546(0x52f) = CONST 
    0x549: JUMP v546(0x52f)

    Begin block 0x54a
    prev=[0x52f], succ=[0x55e, 0x577]
    =================================
    0x553: v553 = ADD v524, v520
    0x555: v555(0x1f) = CONST 
    0x557: v557 = AND v555(0x1f), v524
    0x559: v559 = ISZERO v557
    0x55a: v55a(0x577) = CONST 
    0x55d: JUMPI v55a(0x577), v559

    Begin block 0x55e
    prev=[0x54a], succ=[0x577]
    =================================
    0x560: v560 = SUB v553, v557
    0x562: v562 = MLOAD v560
    0x563: v563(0x1) = CONST 
    0x566: v566(0x20) = CONST 
    0x568: v568 = SUB v566(0x20), v557
    0x569: v569(0x100) = CONST 
    0x56c: v56c = EXP v569(0x100), v568
    0x56d: v56d = SUB v56c, v563(0x1)
    0x56e: v56e = NOT v56d
    0x56f: v56f = AND v56e, v562
    0x571: MSTORE v560, v56f
    0x572: v572(0x20) = CONST 
    0x574: v574 = ADD v572(0x20), v560
    0x52ae: v52ae(0x577) = CONST 
    0x52ce: JUMP v52ae(0x577)

    Begin block 0x577
    prev=[0x54a, 0x55e], succ=[]
    =================================
    0x577_0x1: v577_1 = PHI v553, v574
    0x57d: v57d(0x40) = CONST 
    0x57f: v57f = MLOAD v57d(0x40)
    0x582: v582 = SUB v577_1, v57f
    0x584: RETURN v57f, v582

}

function transfer(address,uint256)() public {
    Begin block 0x585
    prev=[], succ=[0x58c, 0x590]
    =================================
    0x586: v586 = CALLVALUE 
    0x587: v587 = ISZERO v586
    0x588: v588(0x590) = CONST 
    0x58b: JUMPI v588(0x590), v587

    Begin block 0x58c
    prev=[0x585], succ=[]
    =================================
    0x58c: v58c(0x0) = CONST 
    0x58f: REVERT v58c(0x0), v58c(0x0)

    Begin block 0x590
    prev=[0x585], succ=[0x1343]
    =================================
    0x591: v591(0x5c5) = CONST 
    0x594: v594(0x4) = CONST 
    0x598: v598 = CALLDATALOAD v594(0x4)
    0x599: v599(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x5ae: v5ae = AND v599(0xffffffffffffffffffffffffffffffffffffffff), v598
    0x5b0: v5b0(0x20) = CONST 
    0x5b2: v5b2(0x24) = ADD v5b0(0x20), v594(0x4)
    0x5b7: v5b7 = CALLDATALOAD v5b2(0x24)
    0x5b9: v5b9(0x20) = CONST 
    0x5bb: v5bb(0x44) = ADD v5b9(0x20), v5b2(0x24)
    0x5c1: v5c1(0x1343) = CONST 
    0x5c4: JUMP v5c1(0x1343)

    Begin block 0x1343
    prev=[0x590], succ=[0x137c, 0x1380]
    =================================
    0x1344: v1344(0x0) = CONST 
    0x1347: v1347(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x135c: v135c(0x0) = AND v1347(0xffffffffffffffffffffffffffffffffffffffff), v1344(0x0)
    0x135e: v135e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1373: v1373 = AND v135e(0xffffffffffffffffffffffffffffffffffffffff), v5ae
    0x1374: v1374 = EQ v1373, v135c(0x0)
    0x1375: v1375 = ISZERO v1374
    0x1376: v1376 = ISZERO v1375
    0x1377: v1377 = ISZERO v1376
    0x1378: v1378(0x1380) = CONST 
    0x137b: JUMPI v1378(0x1380), v1377

    Begin block 0x137c
    prev=[0x1343], succ=[]
    =================================
    0x137c: v137c(0x0) = CONST 
    0x137f: REVERT v137c(0x0), v137c(0x0)

    Begin block 0x1380
    prev=[0x1343], succ=[0x13d2]
    =================================
    0x1381: v1381(0x13d2) = CONST 
    0x1385: v1385(0x1) = CONST 
    0x1387: v1387(0x0) = CONST 
    0x1389: v1389 = CALLER 
    0x138a: v138a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x139f: v139f = AND v138a(0xffffffffffffffffffffffffffffffffffffffff), v1389
    0x13a0: v13a0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13b5: v13b5 = AND v13a0(0xffffffffffffffffffffffffffffffffffffffff), v139f
    0x13b7: MSTORE v1387(0x0), v13b5
    0x13b8: v13b8(0x20) = CONST 
    0x13ba: v13ba(0x20) = ADD v13b8(0x20), v1387(0x0)
    0x13bd: MSTORE v13ba(0x20), v1385(0x1)
    0x13be: v13be(0x20) = CONST 
    0x13c0: v13c0(0x40) = ADD v13be(0x20), v13ba(0x20)
    0x13c1: v13c1(0x0) = CONST 
    0x13c3: v13c3 = SHA3 v13c1(0x0), v13c0(0x40)
    0x13c4: v13c4 = SLOAD v13c3
    0x13c5: v13c5(0x1a07) = CONST 
    0x13cb: v13cb(0xffffffff) = CONST 
    0x13d0: v13d0(0x1a07) = AND v13cb(0xffffffff), v13c5(0x1a07)
    0x13d1: v13d1_0 = CALLPRIVATE v13d0(0x1a07), v5b7, v13c4, v1381(0x13d2)

    Begin block 0x13d2
    prev=[0x1380], succ=[0x1467]
    =================================
    0x13d3: v13d3(0x1) = CONST 
    0x13d5: v13d5(0x0) = CONST 
    0x13d7: v13d7 = CALLER 
    0x13d8: v13d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x13ed: v13ed = AND v13d8(0xffffffffffffffffffffffffffffffffffffffff), v13d7
    0x13ee: v13ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1403: v1403 = AND v13ee(0xffffffffffffffffffffffffffffffffffffffff), v13ed
    0x1405: MSTORE v13d5(0x0), v1403
    0x1406: v1406(0x20) = CONST 
    0x1408: v1408(0x20) = ADD v1406(0x20), v13d5(0x0)
    0x140b: MSTORE v1408(0x20), v13d3(0x1)
    0x140c: v140c(0x20) = CONST 
    0x140e: v140e(0x40) = ADD v140c(0x20), v1408(0x20)
    0x140f: v140f(0x0) = CONST 
    0x1411: v1411 = SHA3 v140f(0x0), v140e(0x40)
    0x1414: SSTORE v1411, v13d1_0
    0x1416: v1416(0x1467) = CONST 
    0x141a: v141a(0x1) = CONST 
    0x141c: v141c(0x0) = CONST 
    0x141f: v141f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1434: v1434 = AND v141f(0xffffffffffffffffffffffffffffffffffffffff), v5ae
    0x1435: v1435(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x144a: v144a = AND v1435(0xffffffffffffffffffffffffffffffffffffffff), v1434
    0x144c: MSTORE v141c(0x0), v144a
    0x144d: v144d(0x20) = CONST 
    0x144f: v144f(0x20) = ADD v144d(0x20), v141c(0x0)
    0x1452: MSTORE v144f(0x20), v141a(0x1)
    0x1453: v1453(0x20) = CONST 
    0x1455: v1455(0x40) = ADD v1453(0x20), v144f(0x20)
    0x1456: v1456(0x0) = CONST 
    0x1458: v1458 = SHA3 v1456(0x0), v1455(0x40)
    0x1459: v1459 = SLOAD v1458
    0x145a: v145a(0x19e9) = CONST 
    0x1460: v1460(0xffffffff) = CONST 
    0x1465: v1465(0x19e9) = AND v1460(0xffffffff), v145a(0x19e9)
    0x1466: v1466_0 = CALLPRIVATE v1465(0x19e9), v5b7, v1459, v1416(0x1467)

    Begin block 0x1467
    prev=[0x13d2], succ=[0x5c5]
    =================================
    0x1468: v1468(0x1) = CONST 
    0x146a: v146a(0x0) = CONST 
    0x146d: v146d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1482: v1482 = AND v146d(0xffffffffffffffffffffffffffffffffffffffff), v5ae
    0x1483: v1483(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1498: v1498 = AND v1483(0xffffffffffffffffffffffffffffffffffffffff), v1482
    0x149a: MSTORE v146a(0x0), v1498
    0x149b: v149b(0x20) = CONST 
    0x149d: v149d(0x20) = ADD v149b(0x20), v146a(0x0)
    0x14a0: MSTORE v149d(0x20), v1468(0x1)
    0x14a1: v14a1(0x20) = CONST 
    0x14a3: v14a3(0x40) = ADD v14a1(0x20), v149d(0x20)
    0x14a4: v14a4(0x0) = CONST 
    0x14a6: v14a6 = SHA3 v14a4(0x0), v14a3(0x40)
    0x14a9: SSTORE v14a6, v1466_0
    0x14ac: v14ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14c1: v14c1 = AND v14ac(0xffffffffffffffffffffffffffffffffffffffff), v5ae
    0x14c2: v14c2 = CALLER 
    0x14c3: v14c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14d8: v14d8 = AND v14c3(0xffffffffffffffffffffffffffffffffffffffff), v14c2
    0x14d9: v14d9(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x14fb: v14fb(0x40) = CONST 
    0x14fd: v14fd = MLOAD v14fb(0x40)
    0x1501: MSTORE v14fd, v5b7
    0x1502: v1502(0x20) = CONST 
    0x1504: v1504 = ADD v1502(0x20), v14fd
    0x1508: v1508(0x40) = CONST 
    0x150a: v150a = MLOAD v1508(0x40)
    0x150d: v150d = SUB v1504, v150a
    0x150f: LOG3 v150a, v150d, v14d9(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v14d8, v14c1
    0x1510: v1510(0x1) = CONST 
    0x1518: JUMP v591(0x5c5)

    Begin block 0x5c5
    prev=[0x1467], succ=[]
    =================================
    0x5c6: v5c6(0x40) = CONST 
    0x5c8: v5c8 = MLOAD v5c6(0x40)
    0x5cb: v5cb = ISZERO v1510(0x1)
    0x5cc: v5cc = ISZERO v5cb
    0x5cd: v5cd = ISZERO v5cc
    0x5ce: v5ce = ISZERO v5cd
    0x5d0: MSTORE v5c8, v5ce
    0x5d1: v5d1(0x20) = CONST 
    0x5d3: v5d3 = ADD v5d1(0x20), v5c8
    0x5d7: v5d7(0x40) = CONST 
    0x5d9: v5d9 = MLOAD v5d7(0x40)
    0x5dc: v5dc = SUB v5d3, v5d9
    0x5de: RETURN v5d9, v5dc

}

function setTokenPriceInWei(uint256)() public {
    Begin block 0x5df
    prev=[], succ=[0x5e6, 0x5ea]
    =================================
    0x5e0: v5e0 = CALLVALUE 
    0x5e1: v5e1 = ISZERO v5e0
    0x5e2: v5e2(0x5ea) = CONST 
    0x5e5: JUMPI v5e2(0x5ea), v5e1

    Begin block 0x5e6
    prev=[0x5df], succ=[]
    =================================
    0x5e6: v5e6(0x0) = CONST 
    0x5e9: REVERT v5e6(0x0), v5e6(0x0)

    Begin block 0x5ea
    prev=[0x5df], succ=[0x1519]
    =================================
    0x5eb: v5eb(0x600) = CONST 
    0x5ee: v5ee(0x4) = CONST 
    0x5f2: v5f2 = CALLDATALOAD v5ee(0x4)
    0x5f4: v5f4(0x20) = CONST 
    0x5f6: v5f6(0x24) = ADD v5f4(0x20), v5ee(0x4)
    0x5fc: v5fc(0x1519) = CONST 
    0x5ff: JUMP v5fc(0x1519)

    Begin block 0x1519
    prev=[0x5ea], succ=[0x1571, 0x1575]
    =================================
    0x151a: v151a = CALLER 
    0x151b: v151b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1530: v1530 = AND v151b(0xffffffffffffffffffffffffffffffffffffffff), v151a
    0x1531: v1531(0x4) = CONST 
    0x1533: v1533(0x0) = CONST 
    0x1536: v1536 = SLOAD v1531(0x4)
    0x1538: v1538(0x100) = CONST 
    0x153b: v153b(0x1) = EXP v1538(0x100), v1533(0x0)
    0x153d: v153d = DIV v1536, v153b(0x1)
    0x153e: v153e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1553: v1553 = AND v153e(0xffffffffffffffffffffffffffffffffffffffff), v153d
    0x1554: v1554(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1569: v1569 = AND v1554(0xffffffffffffffffffffffffffffffffffffffff), v1553
    0x156a: v156a = EQ v1569, v1530
    0x156b: v156b = ISZERO v156a
    0x156c: v156c = ISZERO v156b
    0x156d: v156d(0x1575) = CONST 
    0x1570: JUMPI v156d(0x1575), v156c

    Begin block 0x1571
    prev=[0x1519], succ=[]
    =================================
    0x1571: v1571(0x0) = CONST 
    0x1574: REVERT v1571(0x0), v1571(0x0)

    Begin block 0x1575
    prev=[0x1519], succ=[0x600]
    =================================
    0x1577: v1577(0x5) = CONST 
    0x157b: SSTORE v1577(0x5), v5f2
    0x157e: JUMP v5eb(0x600)

    Begin block 0x600
    prev=[0x1575], succ=[]
    =================================
    0x601: STOP 

}

function increaseApproval(address,uint256)() public {
    Begin block 0x602
    prev=[], succ=[0x609, 0x60d]
    =================================
    0x603: v603 = CALLVALUE 
    0x604: v604 = ISZERO v603
    0x605: v605(0x60d) = CONST 
    0x608: JUMPI v605(0x60d), v604

    Begin block 0x609
    prev=[0x602], succ=[]
    =================================
    0x609: v609(0x0) = CONST 
    0x60c: REVERT v609(0x0), v609(0x0)

    Begin block 0x60d
    prev=[0x602], succ=[0x157f]
    =================================
    0x60e: v60e(0x642) = CONST 
    0x611: v611(0x4) = CONST 
    0x615: v615 = CALLDATALOAD v611(0x4)
    0x616: v616(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x62b: v62b = AND v616(0xffffffffffffffffffffffffffffffffffffffff), v615
    0x62d: v62d(0x20) = CONST 
    0x62f: v62f(0x24) = ADD v62d(0x20), v611(0x4)
    0x634: v634 = CALLDATALOAD v62f(0x24)
    0x636: v636(0x20) = CONST 
    0x638: v638(0x44) = ADD v636(0x20), v62f(0x24)
    0x63e: v63e(0x157f) = CONST 
    0x641: JUMP v63e(0x157f)

    Begin block 0x157f
    prev=[0x60d], succ=[0x1610]
    =================================
    0x1580: v1580(0x0) = CONST 
    0x1582: v1582(0x1610) = CONST 
    0x1586: v1586(0x2) = CONST 
    0x1588: v1588(0x0) = CONST 
    0x158a: v158a = CALLER 
    0x158b: v158b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a0: v15a0 = AND v158b(0xffffffffffffffffffffffffffffffffffffffff), v158a
    0x15a1: v15a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15b6: v15b6 = AND v15a1(0xffffffffffffffffffffffffffffffffffffffff), v15a0
    0x15b8: MSTORE v1588(0x0), v15b6
    0x15b9: v15b9(0x20) = CONST 
    0x15bb: v15bb(0x20) = ADD v15b9(0x20), v1588(0x0)
    0x15be: MSTORE v15bb(0x20), v1586(0x2)
    0x15bf: v15bf(0x20) = CONST 
    0x15c1: v15c1(0x40) = ADD v15bf(0x20), v15bb(0x20)
    0x15c2: v15c2(0x0) = CONST 
    0x15c4: v15c4 = SHA3 v15c2(0x0), v15c1(0x40)
    0x15c5: v15c5(0x0) = CONST 
    0x15c8: v15c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15dd: v15dd = AND v15c8(0xffffffffffffffffffffffffffffffffffffffff), v62b
    0x15de: v15de(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15f3: v15f3 = AND v15de(0xffffffffffffffffffffffffffffffffffffffff), v15dd
    0x15f5: MSTORE v15c5(0x0), v15f3
    0x15f6: v15f6(0x20) = CONST 
    0x15f8: v15f8(0x20) = ADD v15f6(0x20), v15c5(0x0)
    0x15fb: MSTORE v15f8(0x20), v15c4
    0x15fc: v15fc(0x20) = CONST 
    0x15fe: v15fe(0x40) = ADD v15fc(0x20), v15f8(0x20)
    0x15ff: v15ff(0x0) = CONST 
    0x1601: v1601 = SHA3 v15ff(0x0), v15fe(0x40)
    0x1602: v1602 = SLOAD v1601
    0x1603: v1603(0x19e9) = CONST 
    0x1609: v1609(0xffffffff) = CONST 
    0x160e: v160e(0x19e9) = AND v1609(0xffffffff), v1603(0x19e9)
    0x160f: v160f_0 = CALLPRIVATE v160e(0x19e9), v634, v1602, v1582(0x1610)

    Begin block 0x1610
    prev=[0x157f], succ=[0x642]
    =================================
    0x1611: v1611(0x2) = CONST 
    0x1613: v1613(0x0) = CONST 
    0x1615: v1615 = CALLER 
    0x1616: v1616(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x162b: v162b = AND v1616(0xffffffffffffffffffffffffffffffffffffffff), v1615
    0x162c: v162c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1641: v1641 = AND v162c(0xffffffffffffffffffffffffffffffffffffffff), v162b
    0x1643: MSTORE v1613(0x0), v1641
    0x1644: v1644(0x20) = CONST 
    0x1646: v1646(0x20) = ADD v1644(0x20), v1613(0x0)
    0x1649: MSTORE v1646(0x20), v1611(0x2)
    0x164a: v164a(0x20) = CONST 
    0x164c: v164c(0x40) = ADD v164a(0x20), v1646(0x20)
    0x164d: v164d(0x0) = CONST 
    0x164f: v164f = SHA3 v164d(0x0), v164c(0x40)
    0x1650: v1650(0x0) = CONST 
    0x1653: v1653(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1668: v1668 = AND v1653(0xffffffffffffffffffffffffffffffffffffffff), v62b
    0x1669: v1669(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x167e: v167e = AND v1669(0xffffffffffffffffffffffffffffffffffffffff), v1668
    0x1680: MSTORE v1650(0x0), v167e
    0x1681: v1681(0x20) = CONST 
    0x1683: v1683(0x20) = ADD v1681(0x20), v1650(0x0)
    0x1686: MSTORE v1683(0x20), v164f
    0x1687: v1687(0x20) = CONST 
    0x1689: v1689(0x40) = ADD v1687(0x20), v1683(0x20)
    0x168a: v168a(0x0) = CONST 
    0x168c: v168c = SHA3 v168a(0x0), v1689(0x40)
    0x168f: SSTORE v168c, v160f_0
    0x1692: v1692(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16a7: v16a7 = AND v1692(0xffffffffffffffffffffffffffffffffffffffff), v62b
    0x16a8: v16a8 = CALLER 
    0x16a9: v16a9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16be: v16be = AND v16a9(0xffffffffffffffffffffffffffffffffffffffff), v16a8
    0x16bf: v16bf(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x16e0: v16e0(0x2) = CONST 
    0x16e2: v16e2(0x0) = CONST 
    0x16e4: v16e4 = CALLER 
    0x16e5: v16e5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16fa: v16fa = AND v16e5(0xffffffffffffffffffffffffffffffffffffffff), v16e4
    0x16fb: v16fb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1710: v1710 = AND v16fb(0xffffffffffffffffffffffffffffffffffffffff), v16fa
    0x1712: MSTORE v16e2(0x0), v1710
    0x1713: v1713(0x20) = CONST 
    0x1715: v1715(0x20) = ADD v1713(0x20), v16e2(0x0)
    0x1718: MSTORE v1715(0x20), v16e0(0x2)
    0x1719: v1719(0x20) = CONST 
    0x171b: v171b(0x40) = ADD v1719(0x20), v1715(0x20)
    0x171c: v171c(0x0) = CONST 
    0x171e: v171e = SHA3 v171c(0x0), v171b(0x40)
    0x171f: v171f(0x0) = CONST 
    0x1722: v1722(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1737: v1737 = AND v1722(0xffffffffffffffffffffffffffffffffffffffff), v62b
    0x1738: v1738(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x174d: v174d = AND v1738(0xffffffffffffffffffffffffffffffffffffffff), v1737
    0x174f: MSTORE v171f(0x0), v174d
    0x1750: v1750(0x20) = CONST 
    0x1752: v1752(0x20) = ADD v1750(0x20), v171f(0x0)
    0x1755: MSTORE v1752(0x20), v171e
    0x1756: v1756(0x20) = CONST 
    0x1758: v1758(0x40) = ADD v1756(0x20), v1752(0x20)
    0x1759: v1759(0x0) = CONST 
    0x175b: v175b = SHA3 v1759(0x0), v1758(0x40)
    0x175c: v175c = SLOAD v175b
    0x175d: v175d(0x40) = CONST 
    0x175f: v175f = MLOAD v175d(0x40)
    0x1763: MSTORE v175f, v175c
    0x1764: v1764(0x20) = CONST 
    0x1766: v1766 = ADD v1764(0x20), v175f
    0x176a: v176a(0x40) = CONST 
    0x176c: v176c = MLOAD v176a(0x40)
    0x176f: v176f = SUB v1766, v176c
    0x1771: LOG3 v176c, v176f, v16bf(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v16be, v16a7
    0x1772: v1772(0x1) = CONST 
    0x177a: JUMP v60e(0x642)

    Begin block 0x642
    prev=[0x1610], succ=[]
    =================================
    0x643: v643(0x40) = CONST 
    0x645: v645 = MLOAD v643(0x40)
    0x648: v648 = ISZERO v1772(0x1)
    0x649: v649 = ISZERO v648
    0x64a: v64a = ISZERO v649
    0x64b: v64b = ISZERO v64a
    0x64d: MSTORE v645, v64b
    0x64e: v64e(0x20) = CONST 
    0x650: v650 = ADD v64e(0x20), v645
    0x654: v654(0x40) = CONST 
    0x656: v656 = MLOAD v654(0x40)
    0x659: v659 = SUB v650, v656
    0x65b: RETURN v656, v659

}

function allowance(address,address)() public {
    Begin block 0x65c
    prev=[], succ=[0x663, 0x667]
    =================================
    0x65d: v65d = CALLVALUE 
    0x65e: v65e = ISZERO v65d
    0x65f: v65f(0x667) = CONST 
    0x662: JUMPI v65f(0x667), v65e

    Begin block 0x663
    prev=[0x65c], succ=[]
    =================================
    0x663: v663(0x0) = CONST 
    0x666: REVERT v663(0x0), v663(0x0)

    Begin block 0x667
    prev=[0x65c], succ=[0x177b]
    =================================
    0x668: v668(0x6b2) = CONST 
    0x66b: v66b(0x4) = CONST 
    0x66f: v66f = CALLDATALOAD v66b(0x4)
    0x670: v670(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x685: v685 = AND v670(0xffffffffffffffffffffffffffffffffffffffff), v66f
    0x687: v687(0x20) = CONST 
    0x689: v689(0x24) = ADD v687(0x20), v66b(0x4)
    0x68e: v68e = CALLDATALOAD v689(0x24)
    0x68f: v68f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6a4: v6a4 = AND v68f(0xffffffffffffffffffffffffffffffffffffffff), v68e
    0x6a6: v6a6(0x20) = CONST 
    0x6a8: v6a8(0x44) = ADD v6a6(0x20), v689(0x24)
    0x6ae: v6ae(0x177b) = CONST 
    0x6b1: JUMP v6ae(0x177b)

    Begin block 0x177b
    prev=[0x667], succ=[0x6b2]
    =================================
    0x177c: v177c(0x0) = CONST 
    0x177e: v177e(0x2) = CONST 
    0x1780: v1780(0x0) = CONST 
    0x1783: v1783(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1798: v1798 = AND v1783(0xffffffffffffffffffffffffffffffffffffffff), v685
    0x1799: v1799(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17ae: v17ae = AND v1799(0xffffffffffffffffffffffffffffffffffffffff), v1798
    0x17b0: MSTORE v1780(0x0), v17ae
    0x17b1: v17b1(0x20) = CONST 
    0x17b3: v17b3(0x20) = ADD v17b1(0x20), v1780(0x0)
    0x17b6: MSTORE v17b3(0x20), v177e(0x2)
    0x17b7: v17b7(0x20) = CONST 
    0x17b9: v17b9(0x40) = ADD v17b7(0x20), v17b3(0x20)
    0x17ba: v17ba(0x0) = CONST 
    0x17bc: v17bc = SHA3 v17ba(0x0), v17b9(0x40)
    0x17bd: v17bd(0x0) = CONST 
    0x17c0: v17c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17d5: v17d5 = AND v17c0(0xffffffffffffffffffffffffffffffffffffffff), v6a4
    0x17d6: v17d6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17eb: v17eb = AND v17d6(0xffffffffffffffffffffffffffffffffffffffff), v17d5
    0x17ed: MSTORE v17bd(0x0), v17eb
    0x17ee: v17ee(0x20) = CONST 
    0x17f0: v17f0(0x20) = ADD v17ee(0x20), v17bd(0x0)
    0x17f3: MSTORE v17f0(0x20), v17bc
    0x17f4: v17f4(0x20) = CONST 
    0x17f6: v17f6(0x40) = ADD v17f4(0x20), v17f0(0x20)
    0x17f7: v17f7(0x0) = CONST 
    0x17f9: v17f9 = SHA3 v17f7(0x0), v17f6(0x40)
    0x17fa: v17fa = SLOAD v17f9
    0x1801: JUMP v668(0x6b2)

    Begin block 0x6b2
    prev=[0x177b], succ=[]
    =================================
    0x6b3: v6b3(0x40) = CONST 
    0x6b5: v6b5 = MLOAD v6b3(0x40)
    0x6b9: MSTORE v6b5, v17fa
    0x6ba: v6ba(0x20) = CONST 
    0x6bc: v6bc = ADD v6ba(0x20), v6b5
    0x6c0: v6c0(0x40) = CONST 
    0x6c2: v6c2 = MLOAD v6c0(0x40)
    0x6c5: v6c5 = SUB v6bc, v6c2
    0x6c7: RETURN v6c2, v6c5

}

function mintTokens(address,uint256)() public {
    Begin block 0x6c8
    prev=[], succ=[0x6cf, 0x6d3]
    =================================
    0x6c9: v6c9 = CALLVALUE 
    0x6ca: v6ca = ISZERO v6c9
    0x6cb: v6cb(0x6d3) = CONST 
    0x6ce: JUMPI v6cb(0x6d3), v6ca

    Begin block 0x6cf
    prev=[0x6c8], succ=[]
    =================================
    0x6cf: v6cf(0x0) = CONST 
    0x6d2: REVERT v6cf(0x0), v6cf(0x0)

    Begin block 0x6d3
    prev=[0x6c8], succ=[0x1802]
    =================================
    0x6d4: v6d4(0x708) = CONST 
    0x6d7: v6d7(0x4) = CONST 
    0x6db: v6db = CALLDATALOAD v6d7(0x4)
    0x6dc: v6dc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6f1: v6f1 = AND v6dc(0xffffffffffffffffffffffffffffffffffffffff), v6db
    0x6f3: v6f3(0x20) = CONST 
    0x6f5: v6f5(0x24) = ADD v6f3(0x20), v6d7(0x4)
    0x6fa: v6fa = CALLDATALOAD v6f5(0x24)
    0x6fc: v6fc(0x20) = CONST 
    0x6fe: v6fe(0x44) = ADD v6fc(0x20), v6f5(0x24)
    0x704: v704(0x1802) = CONST 
    0x707: JUMP v704(0x1802)

    Begin block 0x1802
    prev=[0x6d3], succ=[0x185d, 0x1861]
    =================================
    0x1803: v1803(0x0) = CONST 
    0x1806: v1806 = CALLER 
    0x1807: v1807(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x181c: v181c = AND v1807(0xffffffffffffffffffffffffffffffffffffffff), v1806
    0x181d: v181d(0x4) = CONST 
    0x181f: v181f(0x0) = CONST 
    0x1822: v1822 = SLOAD v181d(0x4)
    0x1824: v1824(0x100) = CONST 
    0x1827: v1827(0x1) = EXP v1824(0x100), v181f(0x0)
    0x1829: v1829 = DIV v1822, v1827(0x1)
    0x182a: v182a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x183f: v183f = AND v182a(0xffffffffffffffffffffffffffffffffffffffff), v1829
    0x1840: v1840(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1855: v1855 = AND v1840(0xffffffffffffffffffffffffffffffffffffffff), v183f
    0x1856: v1856 = EQ v1855, v181c
    0x1857: v1857 = ISZERO v1856
    0x1858: v1858 = ISZERO v1857
    0x1859: v1859(0x1861) = CONST 
    0x185c: JUMPI v1859(0x1861), v1858

    Begin block 0x185d
    prev=[0x1802], succ=[]
    =================================
    0x185d: v185d(0x0) = CONST 
    0x1860: REVERT v185d(0x0), v185d(0x0)

    Begin block 0x1861
    prev=[0x1802], succ=[0x1878]
    =================================
    0x1862: v1862(0x1878) = CONST 
    0x1865: v1865(0x12) = CONST 
    0x1867: v1867(0xa) = CONST 
    0x1869: v1869(0xde0b6b3a7640000) = EXP v1867(0xa), v1865(0x12)
    0x186b: v186b(0x19b6) = CONST 
    0x1871: v1871(0xffffffff) = CONST 
    0x1876: v1876(0x19b6) = AND v1871(0xffffffff), v186b(0x19b6)
    0x1877: v1877_0 = CALLPRIVATE v1876(0x19b6), v1869(0xde0b6b3a7640000), v6fa, v1862(0x1878)

    Begin block 0x1878
    prev=[0x1861], succ=[0x188f]
    =================================
    0x187b: v187b(0x188f) = CONST 
    0x187f: v187f(0x0) = CONST 
    0x1881: v1881 = SLOAD v187f(0x0)
    0x1882: v1882(0x19e9) = CONST 
    0x1888: v1888(0xffffffff) = CONST 
    0x188d: v188d(0x19e9) = AND v1888(0xffffffff), v1882(0x19e9)
    0x188e: v188e_0 = CALLPRIVATE v188d(0x19e9), v1877_0, v1881, v187b(0x188f)

    Begin block 0x188f
    prev=[0x1878], succ=[0x18a4, 0x18a8]
    =================================
    0x1893: v1893(0x12) = CONST 
    0x1895: v1895(0xa) = CONST 
    0x1897: v1897(0xde0b6b3a7640000) = EXP v1895(0xa), v1893(0x12)
    0x1898: v1898(0x1ad27480) = CONST 
    0x189d: v189d(0x1743b34e18439b502000000) = MUL v1898(0x1ad27480), v1897(0xde0b6b3a7640000)
    0x189e: v189e = LT v189d(0x1743b34e18439b502000000), v188e_0
    0x189f: v189f = ISZERO v189e
    0x18a0: v18a0(0x18a8) = CONST 
    0x18a3: JUMPI v18a0(0x18a8), v189f

    Begin block 0x18a4
    prev=[0x188f], succ=[]
    =================================
    0x18a4: v18a4(0x0) = CONST 
    0x18a7: REVERT v18a4(0x0), v18a4(0x0)

    Begin block 0x18a8
    prev=[0x188f], succ=[0x708]
    =================================
    0x18aa: v18aa(0x1) = CONST 
    0x18ac: v18ac(0x0) = CONST 
    0x18af: v18af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18c4: v18c4 = AND v18af(0xffffffffffffffffffffffffffffffffffffffff), v6f1
    0x18c5: v18c5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x18da: v18da = AND v18c5(0xffffffffffffffffffffffffffffffffffffffff), v18c4
    0x18dc: MSTORE v18ac(0x0), v18da
    0x18dd: v18dd(0x20) = CONST 
    0x18df: v18df(0x20) = ADD v18dd(0x20), v18ac(0x0)
    0x18e2: MSTORE v18df(0x20), v18aa(0x1)
    0x18e3: v18e3(0x20) = CONST 
    0x18e5: v18e5(0x40) = ADD v18e3(0x20), v18df(0x20)
    0x18e6: v18e6(0x0) = CONST 
    0x18e8: v18e8 = SHA3 v18e6(0x0), v18e5(0x40)
    0x18e9: v18e9(0x0) = CONST 
    0x18ed: v18ed = SLOAD v18e8
    0x18ee: v18ee = ADD v18ed, v1877_0
    0x18f4: SSTORE v18e8, v18ee
    0x18f7: v18f7(0x0) = CONST 
    0x18fb: SSTORE v18f7(0x0), v188e_0
    0x18fe: v18fe(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1913: v1913 = AND v18fe(0xffffffffffffffffffffffffffffffffffffffff), v6f1
    0x1914: v1914(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885) = CONST 
    0x1936: v1936(0x40) = CONST 
    0x1938: v1938 = MLOAD v1936(0x40)
    0x193c: MSTORE v1938, v1877_0
    0x193d: v193d(0x20) = CONST 
    0x193f: v193f = ADD v193d(0x20), v1938
    0x1943: v1943(0x40) = CONST 
    0x1945: v1945 = MLOAD v1943(0x40)
    0x1948: v1948 = SUB v193f, v1945
    0x194a: LOG2 v1945, v1948, v1914(0xf6798a560793a54c3bcfe86a93cde1e73087d944c0ea20544137d4121396885), v1913
    0x194c: v194c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1961: v1961 = AND v194c(0xffffffffffffffffffffffffffffffffffffffff), v6f1
    0x1962: v1962(0x0) = CONST 
    0x1964: v1964(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1979: v1979(0x0) = AND v1964(0xffffffffffffffffffffffffffffffffffffffff), v1962(0x0)
    0x197a: v197a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x199c: v199c(0x40) = CONST 
    0x199e: v199e = MLOAD v199c(0x40)
    0x19a2: MSTORE v199e, v1877_0
    0x19a3: v19a3(0x20) = CONST 
    0x19a5: v19a5 = ADD v19a3(0x20), v199e
    0x19a9: v19a9(0x40) = CONST 
    0x19ab: v19ab = MLOAD v19a9(0x40)
    0x19ae: v19ae = SUB v19a5, v19ab
    0x19b0: LOG3 v19ab, v19ae, v197a(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1979(0x0), v1961
    0x19b5: JUMP v6d4(0x708)

    Begin block 0x708
    prev=[0x18a8], succ=[]
    =================================
    0x709: STOP 

}

function 0xd3f(vd3farg0) private {
    Begin block 0xd3f
    prev=[], succ=[0xd97, 0xd9b]
    =================================
    0xd40: vd40 = CALLER 
    0xd41: vd41(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd56: vd56 = AND vd41(0xffffffffffffffffffffffffffffffffffffffff), vd40
    0xd57: vd57(0x4) = CONST 
    0xd59: vd59(0x0) = CONST 
    0xd5c: vd5c = SLOAD vd57(0x4)
    0xd5e: vd5e(0x100) = CONST 
    0xd61: vd61(0x1) = EXP vd5e(0x100), vd59(0x0)
    0xd63: vd63 = DIV vd5c, vd61(0x1)
    0xd64: vd64(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd79: vd79 = AND vd64(0xffffffffffffffffffffffffffffffffffffffff), vd63
    0xd7a: vd7a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd8f: vd8f = AND vd7a(0xffffffffffffffffffffffffffffffffffffffff), vd79
    0xd90: vd90 = EQ vd8f, vd56
    0xd91: vd91 = ISZERO vd90
    0xd92: vd92 = ISZERO vd91
    0xd93: vd93(0xd9b) = CONST 
    0xd96: JUMPI vd93(0xd9b), vd92

    Begin block 0xd97
    prev=[0xd3f], succ=[]
    =================================
    0xd97: vd97(0x0) = CONST 
    0xd9a: REVERT vd97(0x0), vd97(0x0)

    Begin block 0xd9b
    prev=[0xd3f], succ=[0xe10, 0xe14]
    =================================
    0xd9c: vd9c(0x3) = CONST 
    0xd9e: vd9e(0x0) = CONST 
    0xda1: vda1 = SLOAD vd9c(0x3)
    0xda3: vda3(0x100) = CONST 
    0xda6: vda6(0x1) = EXP vda3(0x100), vd9e(0x0)
    0xda8: vda8 = DIV vda1, vda6(0x1)
    0xda9: vda9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdbe: vdbe = AND vda9(0xffffffffffffffffffffffffffffffffffffffff), vda8
    0xdbf: vdbf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdd4: vdd4 = AND vdbf(0xffffffffffffffffffffffffffffffffffffffff), vdbe
    0xdd5: vdd5(0x8fc) = CONST 
    0xdd8: vdd8 = ADDRESS 
    0xdd9: vdd9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xdee: vdee = AND vdd9(0xffffffffffffffffffffffffffffffffffffffff), vdd8
    0xdef: vdef = BALANCE vdee
    0xdf2: vdf2 = ISZERO vdef
    0xdf3: vdf3 = MUL vdf2, vdd5(0x8fc)
    0xdf5: vdf5(0x40) = CONST 
    0xdf7: vdf7 = MLOAD vdf5(0x40)
    0xdf8: vdf8(0x0) = CONST 
    0xdfa: vdfa(0x40) = CONST 
    0xdfc: vdfc = MLOAD vdfa(0x40)
    0xdff: vdff = SUB vdf7, vdfc
    0xe04: ve04 = CALL vdf3, vdd4, vdef, vdfc, vdff, vdfc, vdf8(0x0)
    0xe0a: ve0a = ISZERO ve04
    0xe0b: ve0b = ISZERO ve0a
    0xe0c: ve0c(0xe14) = CONST 
    0xe0f: JUMPI ve0c(0xe14), ve0b

    Begin block 0xe10
    prev=[0xd9b], succ=[]
    =================================
    0xe10: ve10(0x0) = CONST 
    0xe13: REVERT ve10(0x0), ve10(0x0)

    Begin block 0xe14
    prev=[0xd9b], succ=[]
    =================================
    0xe15: RETURNPRIVATE vd3farg0

}

