// ---- Gigahorse recovered facts ----
// Contract: b05_contract_199
// Public functions (18):
//   BlockTime()  [0x85a596d]
//   Price()  [0x9dfde201]
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   changeOwner(address)  [0xa6f9dae1]
//   chartPrice(uint256)  [0xc384ce82]
//   chartVolume(uint256)  [0xb1b2dfee]
//   confirmOwner()  [0xbd9b6d86]
//   decimals()  [0x313ce567]
//   fallback()  [0x00000000]
//   money()  [0x4ddd108a]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   symbol()  [0x95d89b41]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
// Storage (12 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x2]
//   slot 0x3, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x4, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xa, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
// Access-guarded functions (4):
//   changeOwner(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   confirmOwner() guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x4
//   transferFrom(address,address,uint256) guarded by 0x3
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x30650]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x25250: v25250(0x30650) = CONST 
    0x25270: JUMPI v25250(0x30650), v8

    Begin block 0xd
    prev=[0x0], succ=[0x40, 0x31050]
    =================================
    0xd: vd(0xffffffff) = CONST 
    0x12: v12(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x30: v30(0x0) = CONST 
    0x32: v32 = CALLDATALOAD v30(0x0)
    0x33: v33 = DIV v32, v12(0x100000000000000000000000000000000000000000000000000000000)
    0x34: v34 = AND v33, vd(0xffffffff)
    0x35: v35(0x6fdde03) = CONST 
    0x3b: v3b = EQ v34, v35(0x6fdde03)
    0x25c50: v25c50(0x31050) = CONST 
    0x25c70: JUMPI v25c50(0x31050), v3b

    Begin block 0x40
    prev=[0xd], succ=[0x4b, 0x31a50]
    =================================
    0x41: v41(0x85a596d) = CONST 
    0x46: v46 = EQ v41(0x85a596d), v34
    0x26650: v26650(0x31a50) = CONST 
    0x26670: JUMPI v26650(0x31a50), v46

    Begin block 0x4b
    prev=[0x40], succ=[0x56, 0x32450]
    =================================
    0x4c: v4c(0x95ea7b3) = CONST 
    0x51: v51 = EQ v4c(0x95ea7b3), v34
    0x27050: v27050(0x32450) = CONST 
    0x27070: JUMPI v27050(0x32450), v51

    Begin block 0x56
    prev=[0x4b], succ=[0x61, 0x32e50]
    =================================
    0x57: v57(0x18160ddd) = CONST 
    0x5c: v5c = EQ v57(0x18160ddd), v34
    0x27a50: v27a50(0x32e50) = CONST 
    0x27a70: JUMPI v27a50(0x32e50), v5c

    Begin block 0x61
    prev=[0x56], succ=[0x6c, 0x33850]
    =================================
    0x62: v62(0x23b872dd) = CONST 
    0x67: v67 = EQ v62(0x23b872dd), v34
    0x28450: v28450(0x33850) = CONST 
    0x28470: JUMPI v28450(0x33850), v67

    Begin block 0x6c
    prev=[0x61], succ=[0x77, 0x34250]
    =================================
    0x6d: v6d(0x313ce567) = CONST 
    0x72: v72 = EQ v6d(0x313ce567), v34
    0x28e50: v28e50(0x34250) = CONST 
    0x28e70: JUMPI v28e50(0x34250), v72

    Begin block 0x77
    prev=[0x6c], succ=[0x82, 0x34c50]
    =================================
    0x78: v78(0x4ddd108a) = CONST 
    0x7d: v7d = EQ v78(0x4ddd108a), v34
    0x29850: v29850(0x34c50) = CONST 
    0x29870: JUMPI v29850(0x34c50), v7d

    Begin block 0x82
    prev=[0x77], succ=[0x8d, 0x35650]
    =================================
    0x83: v83(0x70a08231) = CONST 
    0x88: v88 = EQ v83(0x70a08231), v34
    0x2a250: v2a250(0x35650) = CONST 
    0x2a270: JUMPI v2a250(0x35650), v88

    Begin block 0x8d
    prev=[0x82], succ=[0x98, 0x36050]
    =================================
    0x8e: v8e(0x8da5cb5b) = CONST 
    0x93: v93 = EQ v8e(0x8da5cb5b), v34
    0x2ac50: v2ac50(0x36050) = CONST 
    0x2ac70: JUMPI v2ac50(0x36050), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x36a50]
    =================================
    0x99: v99(0x95d89b41) = CONST 
    0x9e: v9e = EQ v99(0x95d89b41), v34
    0x2b650: v2b650(0x36a50) = CONST 
    0x2b670: JUMPI v2b650(0x36a50), v9e

    Begin block 0xa3
    prev=[0x98], succ=[0xae, 0x37450]
    =================================
    0xa4: va4(0x9dfde201) = CONST 
    0xa9: va9 = EQ va4(0x9dfde201), v34
    0x2c050: v2c050(0x37450) = CONST 
    0x2c070: JUMPI v2c050(0x37450), va9

    Begin block 0xae
    prev=[0xa3], succ=[0xb9, 0x37e50]
    =================================
    0xaf: vaf(0xa6f9dae1) = CONST 
    0xb4: vb4 = EQ vaf(0xa6f9dae1), v34
    0x2ca50: v2ca50(0x37e50) = CONST 
    0x2ca70: JUMPI v2ca50(0x37e50), vb4

    Begin block 0xb9
    prev=[0xae], succ=[0xc4, 0x38850]
    =================================
    0xba: vba(0xa9059cbb) = CONST 
    0xbf: vbf = EQ vba(0xa9059cbb), v34
    0x2d450: v2d450(0x38850) = CONST 
    0x2d470: JUMPI v2d450(0x38850), vbf

    Begin block 0xc4
    prev=[0xb9], succ=[0xcf, 0x39250]
    =================================
    0xc5: vc5(0xb1b2dfee) = CONST 
    0xca: vca = EQ vc5(0xb1b2dfee), v34
    0x2de50: v2de50(0x39250) = CONST 
    0x2de70: JUMPI v2de50(0x39250), vca

    Begin block 0xcf
    prev=[0xc4], succ=[0xda, 0x39c50]
    =================================
    0xd0: vd0(0xbd9b6d86) = CONST 
    0xd5: vd5 = EQ vd0(0xbd9b6d86), v34
    0x2e850: v2e850(0x39c50) = CONST 
    0x2e870: JUMPI v2e850(0x39c50), vd5

    Begin block 0xda
    prev=[0xcf], succ=[0xe5, 0x3a650]
    =================================
    0xdb: vdb(0xc384ce82) = CONST 
    0xe0: ve0 = EQ vdb(0xc384ce82), v34
    0x2f250: v2f250(0x3a650) = CONST 
    0x2f270: JUMPI v2f250(0x3a650), ve0

    Begin block 0xe5
    prev=[0xda], succ=[0x30650, 0x3b050]
    =================================
    0xe6: ve6(0xdd62ed3e) = CONST 
    0xeb: veb = EQ ve6(0xdd62ed3e), v34
    0x2fc50: v2fc50(0x3b050) = CONST 
    0x2fc70: JUMPI v2fc50(0x3b050), veb

    Begin block 0x30650
    prev=[0x0, 0xe5], succ=[]
    =================================
    0x30670: v30670(0xf0) = CONST 
    0x30690: CALLPRIVATE v30670(0xf0)

    Begin block 0x3b050
    prev=[0xe5], succ=[]
    =================================
    0x3b070: v3b070(0x395) = CONST 
    0x3b090: CALLPRIVATE v3b070(0x395)

    Begin block 0x3a650
    prev=[0xda], succ=[]
    =================================
    0x3a670: v3a670(0x37d) = CONST 
    0x3a690: CALLPRIVATE v3a670(0x37d)

    Begin block 0x39c50
    prev=[0xcf], succ=[]
    =================================
    0x39c70: v39c70(0x368) = CONST 
    0x39c90: CALLPRIVATE v39c70(0x368)

    Begin block 0x39250
    prev=[0xc4], succ=[]
    =================================
    0x39270: v39270(0x350) = CONST 
    0x39290: CALLPRIVATE v39270(0x350)

    Begin block 0x38850
    prev=[0xb9], succ=[]
    =================================
    0x38870: v38870(0x32c) = CONST 
    0x38890: CALLPRIVATE v38870(0x32c)

    Begin block 0x37e50
    prev=[0xae], succ=[]
    =================================
    0x37e70: v37e70(0x30b) = CONST 
    0x37e90: CALLPRIVATE v37e70(0x30b)

    Begin block 0x37450
    prev=[0xa3], succ=[]
    =================================
    0x37470: v37470(0x2f6) = CONST 
    0x37490: CALLPRIVATE v37470(0x2f6)

    Begin block 0x36a50
    prev=[0x98], succ=[]
    =================================
    0x36a70: v36a70(0x2e1) = CONST 
    0x36a90: CALLPRIVATE v36a70(0x2e1)

    Begin block 0x36050
    prev=[0x8d], succ=[]
    =================================
    0x36070: v36070(0x2b0) = CONST 
    0x36090: CALLPRIVATE v36070(0x2b0)

    Begin block 0x35650
    prev=[0x82], succ=[]
    =================================
    0x35670: v35670(0x28f) = CONST 
    0x35690: CALLPRIVATE v35670(0x28f)

    Begin block 0x34c50
    prev=[0x77], succ=[]
    =================================
    0x34c70: v34c70(0x27a) = CONST 
    0x34c90: CALLPRIVATE v34c70(0x27a)

    Begin block 0x34250
    prev=[0x6c], succ=[]
    =================================
    0x34270: v34270(0x24f) = CONST 
    0x34290: CALLPRIVATE v34270(0x24f)

    Begin block 0x33850
    prev=[0x61], succ=[]
    =================================
    0x33870: v33870(0x211) = CONST 
    0x33890: CALLPRIVATE v33870(0x211)

    Begin block 0x32e50
    prev=[0x56], succ=[]
    =================================
    0x32e70: v32e70(0x1fc) = CONST 
    0x32e90: CALLPRIVATE v32e70(0x1fc)

    Begin block 0x32450
    prev=[0x4b], succ=[]
    =================================
    0x32470: v32470(0x1d8) = CONST 
    0x32490: CALLPRIVATE v32470(0x1d8)

    Begin block 0x31a50
    prev=[0x40], succ=[]
    =================================
    0x31a70: v31a70(0x1b1) = CONST 
    0x31a90: CALLPRIVATE v31a70(0x1b1)

    Begin block 0x31050
    prev=[0xd], succ=[]
    =================================
    0x31070: v31070(0x127) = CONST 
    0x31090: CALLPRIVATE v31070(0x127)

}

function name()() public {
    Begin block 0x127
    prev=[], succ=[0x12f, 0x133]
    =================================
    0x128: v128 = CALLVALUE 
    0x12a: v12a = ISZERO v128
    0x12b: v12b(0x133) = CONST 
    0x12e: JUMPI v12b(0x133), v12a

    Begin block 0x12f
    prev=[0x127], succ=[]
    =================================
    0x12f: v12f(0x0) = CONST 
    0x132: REVERT v12f(0x0), v12f(0x0)

    Begin block 0x133
    prev=[0x127], succ=[0x57d]
    =================================
    0x135: v135(0xee3d) = CONST 
    0x138: v138(0x57d) = CONST 
    0x13b: JUMP v138(0x57d)

    Begin block 0x57d
    prev=[0x133], succ=[0xee3d]
    =================================
    0x57e: v57e(0x40) = CONST 
    0x581: v581 = MLOAD v57e(0x40)
    0x584: v584 = ADD v57e(0x40), v581
    0x587: MSTORE v57e(0x40), v584
    0x588: v588(0xf) = CONST 
    0x58b: MSTORE v581, v588(0xf)
    0x58c: v58c(0x44524956455220455448455245554d0000000000000000000000000000000000) = CONST 
    0x5ad: v5ad(0x20) = CONST 
    0x5b0: v5b0 = ADD v581, v5ad(0x20)
    0x5b1: MSTORE v5b0, v58c(0x44524956455220455448455245554d0000000000000000000000000000000000)
    0x5b3: JUMP v135(0xee3d)

    Begin block 0xee3d
    prev=[0x57d], succ=[0x15e0x127]
    =================================
    0xee3e: vee3e(0x40) = CONST 
    0xee41: vee41 = MLOAD vee3e(0x40)
    0xee42: vee42(0x20) = CONST 
    0xee46: MSTORE vee41, vee42(0x20)
    0xee48: vee48 = MLOAD v581
    0xee4b: vee4b = ADD vee41, vee42(0x20)
    0xee4c: MSTORE vee4b, vee48
    0xee4e: vee4e = MLOAD v581
    0xee55: vee55 = ADD vee41, vee3e(0x40)
    0xee58: vee58 = ADD v581, vee42(0x20)
    0xee5d: vee5d(0x0) = CONST 
    0x109df: v109df(0x15e) = CONST 
    0x109ff: JUMP v109df(0x15e)

    Begin block 0x15e0x127
    prev=[0xee3d, 0x1670x127], succ=[0x1760x127, 0x1670x127]
    =================================
    0x15e0x127_0x0: v15e127_0 = PHI vee5d(0x0), v127171
    0x1610x127: v127161 = LT v15e127_0, vee4e
    0x1620x127: v127162 = ISZERO v127161
    0x1630x127: v127163(0x176) = CONST 
    0x1660x127: JUMPI v127163(0x176), v127162

    Begin block 0x1760x127
    prev=[0x15e0x127], succ=[0x18a0x127, 0x1a30x127]
    =================================
    0x17f0x127: v12717f = ADD vee4e, vee55
    0x1810x127: v127181(0x1f) = CONST 
    0x1830x127: v127183 = AND v127181(0x1f), vee4e
    0x1850x127: v127185 = ISZERO v127183
    0x1860x127: v127186(0x1a3) = CONST 
    0x1890x127: JUMPI v127186(0x1a3), v127185

    Begin block 0x18a0x127
    prev=[0x1760x127], succ=[0x1a30x127]
    =================================
    0x18c0x127: v12718c = SUB v12717f, v127183
    0x18e0x127: v12718e = MLOAD v12718c
    0x18f0x127: v12718f(0x1) = CONST 
    0x1920x127: v127192(0x20) = CONST 
    0x1940x127: v127194 = SUB v127192(0x20), v127183
    0x1950x127: v127195(0x100) = CONST 
    0x1980x127: v127198 = EXP v127195(0x100), v127194
    0x1990x127: v127199 = SUB v127198, v12718f(0x1)
    0x19a0x127: v12719a = NOT v127199
    0x19b0x127: v12719b = AND v12719a, v12718e
    0x19d0x127: MSTORE v12718c, v12719b
    0x19e0x127: v12719e(0x20) = CONST 
    0x1a00x127: v1271a0 = ADD v12719e(0x20), v12718c
    0x26de0x127: v12726de(0x1a3) = CONST 
    0x26fe0x127: JUMP v12726de(0x1a3)

    Begin block 0x1a30x127
    prev=[0x1760x127, 0x18a0x127], succ=[]
    =================================
    0x1a30x127_0x1: v1a3127_1 = PHI v12717f, v1271a0
    0x1a90x127: v1271a9(0x40) = CONST 
    0x1ab0x127: v1271ab = MLOAD v1271a9(0x40)
    0x1ae0x127: v1271ae = SUB v1a3127_1, v1271ab
    0x1b00x127: RETURN v1271ab, v1271ae

    Begin block 0x1670x127
    prev=[0x15e0x127], succ=[0x15e0x127]
    =================================
    0x1670x127_0x0: v167127_0 = PHI vee5d(0x0), v127171
    0x1690x127: v127169 = ADD v167127_0, vee58
    0x16a0x127: v12716a = MLOAD v127169
    0x16d0x127: v12716d = ADD v167127_0, vee55
    0x16e0x127: MSTORE v12716d, v12716a
    0x16f0x127: v12716f(0x20) = CONST 
    0x1710x127: v127171 = ADD v12716f(0x20), v167127_0
    0x1720x127: v127172(0x15e) = CONST 
    0x1750x127: JUMP v127172(0x15e)

}

function BlockTime()() public {
    Begin block 0x1b1
    prev=[], succ=[0x1b9, 0x1bd]
    =================================
    0x1b2: v1b2 = CALLVALUE 
    0x1b4: v1b4 = ISZERO v1b2
    0x1b5: v1b5(0x1bd) = CONST 
    0x1b8: JUMPI v1b5(0x1bd), v1b4

    Begin block 0x1b9
    prev=[0x1b1], succ=[]
    =================================
    0x1b9: v1b9(0x0) = CONST 
    0x1bc: REVERT v1b9(0x0), v1b9(0x0)

    Begin block 0x1bd
    prev=[0x1b1], succ=[0x5b4]
    =================================
    0x1bf: v1bf(0x10a1f) = CONST 
    0x1c2: v1c2(0x5b4) = CONST 
    0x1c5: JUMP v1c2(0x5b4)

    Begin block 0x5b4
    prev=[0x1bd], succ=[0x10a1f]
    =================================
    0x5b5: v5b5(0xb) = CONST 
    0x5b7: v5b7 = SLOAD v5b5(0xb)
    0x5b9: JUMP v1bf(0x10a1f)

    Begin block 0x10a1f
    prev=[0x5b4], succ=[]
    =================================
    0x10a20: v10a20(0x40) = CONST 
    0x10a23: v10a23 = MLOAD v10a20(0x40)
    0x10a26: MSTORE v10a23, v5b7
    0x10a27: v10a27 = MLOAD v10a20(0x40)
    0x10a2b: v10a2b = SUB v10a23, v10a27
    0x10a2c: v10a2c(0x20) = CONST 
    0x10a2e: v10a2e = ADD v10a2c(0x20), v10a2b
    0x10a30: RETURN v10a27, v10a2e

}

function approve(address,uint256)() public {
    Begin block 0x1d8
    prev=[], succ=[0x1e0, 0x1e4]
    =================================
    0x1d9: v1d9 = CALLVALUE 
    0x1db: v1db = ISZERO v1d9
    0x1dc: v1dc(0x1e4) = CONST 
    0x1df: JUMPI v1dc(0x1e4), v1db

    Begin block 0x1e0
    prev=[0x1d8], succ=[]
    =================================
    0x1e0: v1e0(0x0) = CONST 
    0x1e3: REVERT v1e0(0x0), v1e0(0x0)

    Begin block 0x1e4
    prev=[0x1d8], succ=[0x5ba]
    =================================
    0x1e6: v1e6(0x10a50) = CONST 
    0x1e9: v1e9(0x1) = CONST 
    0x1eb: v1eb(0xa0) = CONST 
    0x1ed: v1ed(0x2) = CONST 
    0x1ef: v1ef(0x10000000000000000000000000000000000000000) = EXP v1ed(0x2), v1eb(0xa0)
    0x1f0: v1f0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1ef(0x10000000000000000000000000000000000000000), v1e9(0x1)
    0x1f1: v1f1(0x4) = CONST 
    0x1f3: v1f3 = CALLDATALOAD v1f1(0x4)
    0x1f4: v1f4 = AND v1f3, v1f0(0xffffffffffffffffffffffffffffffffffffffff)
    0x1f5: v1f5(0x24) = CONST 
    0x1f7: v1f7 = CALLDATALOAD v1f5(0x24)
    0x1f8: v1f8(0x5ba) = CONST 
    0x1fb: JUMP v1f8(0x5ba)

    Begin block 0x5ba
    prev=[0x1e4], succ=[0x10a50]
    =================================
    0x5bb: v5bb = CALLER 
    0x5bc: v5bc(0x0) = CONST 
    0x5c0: MSTORE v5bc(0x0), v5bb
    0x5c1: v5c1(0x3) = CONST 
    0x5c3: v5c3(0x20) = CONST 
    0x5c7: MSTORE v5c3(0x20), v5c1(0x3)
    0x5c8: v5c8(0x40) = CONST 
    0x5cc: v5cc = SHA3 v5bc(0x0), v5c8(0x40)
    0x5cd: v5cd(0x1) = CONST 
    0x5cf: v5cf(0xa0) = CONST 
    0x5d1: v5d1(0x2) = CONST 
    0x5d3: v5d3(0x10000000000000000000000000000000000000000) = EXP v5d1(0x2), v5cf(0xa0)
    0x5d4: v5d4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5d3(0x10000000000000000000000000000000000000000), v5cd(0x1)
    0x5d6: v5d6 = AND v1f4, v5d4(0xffffffffffffffffffffffffffffffffffffffff)
    0x5d9: MSTORE v5bc(0x0), v5d6
    0x5dc: MSTORE v5c3(0x20), v5cc
    0x5e0: v5e0 = SHA3 v5bc(0x0), v5c8(0x40)
    0x5e3: SSTORE v5e0, v1f7
    0x5e5: v5e5 = MLOAD v5c8(0x40)
    0x5e8: MSTORE v5e5, v1f7
    0x5ea: v5ea = MLOAD v5c8(0x40)
    0x5ee: v5ee(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x613: v613 = SUB v5e5, v5ea
    0x616: v616 = ADD v5c3(0x20), v613
    0x618: LOG3 v5ea, v616, v5ee(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v5bb, v5d6
    0x61b: JUMP v1e6(0x10a50)

    Begin block 0x10a50
    prev=[0x5ba], succ=[]
    =================================
    0x10a51: STOP 

}

function totalSupply()() public {
    Begin block 0x1fc
    prev=[], succ=[0x204, 0x208]
    =================================
    0x1fd: v1fd = CALLVALUE 
    0x1ff: v1ff = ISZERO v1fd
    0x200: v200(0x208) = CONST 
    0x203: JUMPI v200(0x208), v1ff

    Begin block 0x204
    prev=[0x1fc], succ=[]
    =================================
    0x204: v204(0x0) = CONST 
    0x207: REVERT v204(0x0), v204(0x0)

    Begin block 0x208
    prev=[0x1fc], succ=[0x61c]
    =================================
    0x20a: v20a(0x10a71) = CONST 
    0x20d: v20d(0x61c) = CONST 
    0x210: JUMP v20d(0x61c)

    Begin block 0x61c
    prev=[0x208], succ=[0x10a71]
    =================================
    0x61d: v61d(0x2) = CONST 
    0x61f: v61f = SLOAD v61d(0x2)
    0x621: JUMP v20a(0x10a71)

    Begin block 0x10a71
    prev=[0x61c], succ=[]
    =================================
    0x10a72: v10a72(0x40) = CONST 
    0x10a75: v10a75 = MLOAD v10a72(0x40)
    0x10a78: MSTORE v10a75, v61f
    0x10a79: v10a79 = MLOAD v10a72(0x40)
    0x10a7d: v10a7d = SUB v10a75, v10a79
    0x10a7e: v10a7e(0x20) = CONST 
    0x10a80: v10a80 = ADD v10a7e(0x20), v10a7d
    0x10a82: RETURN v10a79, v10a80

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x211
    prev=[], succ=[0x219, 0x21d]
    =================================
    0x212: v212 = CALLVALUE 
    0x214: v214 = ISZERO v212
    0x215: v215(0x21d) = CONST 
    0x218: JUMPI v215(0x21d), v214

    Begin block 0x219
    prev=[0x211], succ=[]
    =================================
    0x219: v219(0x0) = CONST 
    0x21c: REVERT v219(0x0), v219(0x0)

    Begin block 0x21d
    prev=[0x211], succ=[0x622]
    =================================
    0x21f: v21f(0x10aa2) = CONST 
    0x222: v222(0x1) = CONST 
    0x224: v224(0xa0) = CONST 
    0x226: v226(0x2) = CONST 
    0x228: v228(0x10000000000000000000000000000000000000000) = EXP v226(0x2), v224(0xa0)
    0x229: v229(0xffffffffffffffffffffffffffffffffffffffff) = SUB v228(0x10000000000000000000000000000000000000000), v222(0x1)
    0x22a: v22a(0x4) = CONST 
    0x22c: v22c = CALLDATALOAD v22a(0x4)
    0x22e: v22e = AND v229(0xffffffffffffffffffffffffffffffffffffffff), v22c
    0x230: v230(0x24) = CONST 
    0x232: v232 = CALLDATALOAD v230(0x24)
    0x233: v233 = AND v232, v229(0xffffffffffffffffffffffffffffffffffffffff)
    0x234: v234(0x44) = CONST 
    0x236: v236 = CALLDATALOAD v234(0x44)
    0x237: v237(0x622) = CONST 
    0x23a: JUMP v237(0x622)

    Begin block 0x622
    prev=[0x21d], succ=[0x632, 0x636]
    =================================
    0x623: v623(0x0) = CONST 
    0x627: v627(0x60) = CONST 
    0x629: v629(0x64) = CONST 
    0x62b: v62b = CALLDATASIZE 
    0x62c: v62c = LT v62b, v629(0x64)
    0x62d: v62d = ISZERO v62c
    0x62e: v62e(0x636) = CONST 
    0x631: JUMPI v62e(0x636), v62d

    Begin block 0x632
    prev=[0x622], succ=[]
    =================================
    0x632: v632(0x0) = CONST 
    0x635: REVERT v632(0x0), v632(0x0)

    Begin block 0x636
    prev=[0x622], succ=[0x657, 0x65b]
    =================================
    0x637: v637(0x1) = CONST 
    0x639: v639(0xa0) = CONST 
    0x63b: v63b(0x2) = CONST 
    0x63d: v63d(0x10000000000000000000000000000000000000000) = EXP v63b(0x2), v639(0xa0)
    0x63e: v63e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v63d(0x10000000000000000000000000000000000000000), v637(0x1)
    0x640: v640 = AND v22e, v63e(0xffffffffffffffffffffffffffffffffffffffff)
    0x641: v641(0x0) = CONST 
    0x645: MSTORE v641(0x0), v640
    0x646: v646(0x4) = CONST 
    0x648: v648(0x20) = CONST 
    0x64a: MSTORE v648(0x20), v646(0x4)
    0x64b: v64b(0x40) = CONST 
    0x64e: v64e = SHA3 v641(0x0), v64b(0x40)
    0x64f: v64f = SLOAD v64e
    0x651: v651 = GT v236, v64f
    0x652: v652 = ISZERO v651
    0x653: v653(0x65b) = CONST 
    0x656: JUMPI v653(0x65b), v652

    Begin block 0x657
    prev=[0x636], succ=[]
    =================================
    0x657: v657(0x0) = CONST 
    0x65a: REVERT v657(0x0), v657(0x0)

    Begin block 0x65b
    prev=[0x636], succ=[0x687, 0x68b]
    =================================
    0x65c: v65c(0x1) = CONST 
    0x65e: v65e(0xa0) = CONST 
    0x660: v660(0x2) = CONST 
    0x662: v662(0x10000000000000000000000000000000000000000) = EXP v660(0x2), v65e(0xa0)
    0x663: v663(0xffffffffffffffffffffffffffffffffffffffff) = SUB v662(0x10000000000000000000000000000000000000000), v65c(0x1)
    0x665: v665 = AND v22e, v663(0xffffffffffffffffffffffffffffffffffffffff)
    0x666: v666(0x0) = CONST 
    0x66a: MSTORE v666(0x0), v665
    0x66b: v66b(0x3) = CONST 
    0x66d: v66d(0x20) = CONST 
    0x671: MSTORE v66d(0x20), v66b(0x3)
    0x672: v672(0x40) = CONST 
    0x676: v676 = SHA3 v666(0x0), v672(0x40)
    0x677: v677 = CALLER 
    0x679: MSTORE v666(0x0), v677
    0x67c: MSTORE v66d(0x20), v676
    0x67e: v67e = SHA3 v666(0x0), v672(0x40)
    0x67f: v67f = SLOAD v67e
    0x681: v681 = GT v236, v67f
    0x682: v682 = ISZERO v681
    0x683: v683(0x68b) = CONST 
    0x686: JUMPI v683(0x68b), v682

    Begin block 0x687
    prev=[0x65b], succ=[]
    =================================
    0x687: v687(0x0) = CONST 
    0x68a: REVERT v687(0x0), v687(0x0)

    Begin block 0x68b
    prev=[0x65b], succ=[0x69c, 0x735]
    =================================
    0x68c: v68c(0x1) = CONST 
    0x68e: v68e(0xa0) = CONST 
    0x690: v690(0x2) = CONST 
    0x692: v692(0x10000000000000000000000000000000000000000) = EXP v690(0x2), v68e(0xa0)
    0x693: v693(0xffffffffffffffffffffffffffffffffffffffff) = SUB v692(0x10000000000000000000000000000000000000000), v68c(0x1)
    0x695: v695 = AND v233, v693(0xffffffffffffffffffffffffffffffffffffffff)
    0x696: v696 = ADDRESS 
    0x697: v697 = EQ v696, v695
    0x698: v698(0x735) = CONST 
    0x69b: JUMPI v698(0x735), v697

    Begin block 0x69c
    prev=[0x68b], succ=[0x6be, 0x6c2]
    =================================
    0x69c: v69c(0x1) = CONST 
    0x69e: v69e(0xa0) = CONST 
    0x6a0: v6a0(0x2) = CONST 
    0x6a2: v6a2(0x10000000000000000000000000000000000000000) = EXP v6a0(0x2), v69e(0xa0)
    0x6a3: v6a3(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6a2(0x10000000000000000000000000000000000000000), v69c(0x1)
    0x6a5: v6a5 = AND v233, v6a3(0xffffffffffffffffffffffffffffffffffffffff)
    0x6a6: v6a6(0x0) = CONST 
    0x6aa: MSTORE v6a6(0x0), v6a5
    0x6ab: v6ab(0x4) = CONST 
    0x6ad: v6ad(0x20) = CONST 
    0x6af: MSTORE v6ad(0x20), v6ab(0x4)
    0x6b0: v6b0(0x40) = CONST 
    0x6b3: v6b3 = SHA3 v6a6(0x0), v6b0(0x40)
    0x6b4: v6b4 = SLOAD v6b3
    0x6b7: v6b7 = ADD v6b4, v236
    0x6b8: v6b8 = LT v6b7, v6b4
    0x6b9: v6b9 = ISZERO v6b8
    0x6ba: v6ba(0x6c2) = CONST 
    0x6bd: JUMPI v6ba(0x6c2), v6b9

    Begin block 0x6be
    prev=[0x69c], succ=[]
    =================================
    0x6be: v6be(0x0) = CONST 
    0x6c1: REVERT v6be(0x0), v6be(0x0)

    Begin block 0x6c2
    prev=[0x69c], succ=[0x97f]
    =================================
    0x6c3: v6c3(0x1) = CONST 
    0x6c5: v6c5(0xa0) = CONST 
    0x6c7: v6c7(0x2) = CONST 
    0x6c9: v6c9(0x10000000000000000000000000000000000000000) = EXP v6c7(0x2), v6c5(0xa0)
    0x6ca: v6ca(0xffffffffffffffffffffffffffffffffffffffff) = SUB v6c9(0x10000000000000000000000000000000000000000), v6c3(0x1)
    0x6cd: v6cd = AND v22e, v6ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x6ce: v6ce(0x0) = CONST 
    0x6d2: MSTORE v6ce(0x0), v6cd
    0x6d3: v6d3(0x4) = CONST 
    0x6d5: v6d5(0x20) = CONST 
    0x6d9: MSTORE v6d5(0x20), v6d3(0x4)
    0x6da: v6da(0x40) = CONST 
    0x6de: v6de = SHA3 v6ce(0x0), v6da(0x40)
    0x6e0: v6e0 = SLOAD v6de
    0x6e3: v6e3 = SUB v6e0, v236
    0x6e5: SSTORE v6de, v6e3
    0x6e8: v6e8 = AND v233, v6ca(0xffffffffffffffffffffffffffffffffffffffff)
    0x6eb: MSTORE v6ce(0x0), v6e8
    0x6ee: v6ee = SHA3 v6ce(0x0), v6da(0x40)
    0x6f0: v6f0 = SLOAD v6ee
    0x6f2: v6f2 = ADD v236, v6f0
    0x6f4: SSTORE v6ee, v6f2
    0x6f7: MSTORE v6ce(0x0), v6cd
    0x6f8: v6f8(0x3) = CONST 
    0x6fb: MSTORE v6d5(0x20), v6f8(0x3)
    0x6fe: v6fe = SHA3 v6ce(0x0), v6da(0x40)
    0x6ff: v6ff = CALLER 
    0x701: MSTORE v6ce(0x0), v6ff
    0x703: MSTORE v6d5(0x20), v6fe
    0x707: v707 = SHA3 v6ce(0x0), v6da(0x40)
    0x709: v709 = SLOAD v707
    0x70c: v70c = SUB v709, v236
    0x70e: SSTORE v707, v70c
    0x710: v710 = MLOAD v6da(0x40)
    0x713: MSTORE v710, v236
    0x715: v715 = MLOAD v6da(0x40)
    0x718: v718(0x0) = CONST 
    0x71b: v71b = MLOAD v718(0x0)
    0x71c: v71c(0x20) = CONST 
    0x71e: v71e(0xe25) = CONST 
    0x726: MSTORE v718(0x0), v71b
    0x72b: v72b = SUB v710, v715
    0x72e: v72e = ADD v6d5(0x20), v72b
    0x730: LOG3 v715, v72e, v3d870(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v6cd, v6e8
    0x731: v731(0x97f) = CONST 
    0x734: JUMP v731(0x97f)
    0x3d870: v3d870(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x97f
    prev=[0x6c2, 0x97d], succ=[0x10aa2]
    =================================
    0x981: v981(0x1) = CONST 
    0x98b: JUMP v21f(0x10aa2)

    Begin block 0x10aa2
    prev=[0x97f], succ=[]
    =================================
    0x10aa3: v10aa3(0x40) = CONST 
    0x10aa6: v10aa6 = MLOAD v10aa3(0x40)
    0x10aa8: v10aa8 = ISZERO v981(0x1)
    0x10aa9: v10aa9 = ISZERO v10aa8
    0x10aab: MSTORE v10aa6, v10aa9
    0x10aac: v10aac = MLOAD v10aa3(0x40)
    0x10ab0: v10ab0 = SUB v10aa6, v10aac
    0x10ab1: v10ab1(0x20) = CONST 
    0x10ab3: v10ab3 = ADD v10ab1(0x20), v10ab0
    0x10ab5: RETURN v10aac, v10ab3

    Begin block 0x735
    prev=[0x68b], succ=[0x768]
    =================================
    0x736: v736(0x1) = CONST 
    0x738: v738(0xa0) = CONST 
    0x73a: v73a(0x2) = CONST 
    0x73c: v73c(0x10000000000000000000000000000000000000000) = EXP v73a(0x2), v738(0xa0)
    0x73d: v73d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v73c(0x10000000000000000000000000000000000000000), v736(0x1)
    0x73f: v73f = AND v22e, v73d(0xffffffffffffffffffffffffffffffffffffffff)
    0x740: v740(0x0) = CONST 
    0x744: MSTORE v740(0x0), v73f
    0x745: v745(0x4) = CONST 
    0x747: v747(0x20) = CONST 
    0x749: MSTORE v747(0x20), v745(0x4)
    0x74a: v74a(0x40) = CONST 
    0x74d: v74d = SHA3 v740(0x0), v74a(0x40)
    0x74f: v74f = SLOAD v74d
    0x752: v752 = SUB v74f, v236
    0x754: SSTORE v74d, v752
    0x755: v755(0x5) = CONST 
    0x757: v757 = SLOAD v755(0x5)
    0x758: v758(0x768) = CONST 
    0x75e: v75e(0xffffffff) = CONST 
    0x763: v763(0xda4) = CONST 
    0x766: v766(0xda4) = AND v763(0xda4), v75e(0xffffffff)
    0x767: v767_0 = CALLPRIVATE v766(0xda4), v757, v236, v758(0x768)

    Begin block 0x768
    prev=[0x735], succ=[0x774, 0x778]
    =================================
    0x76b: v76b = ADDRESS 
    0x76c: v76c = BALANCE v76b
    0x76e: v76e = GT v767_0, v76c
    0x76f: v76f = ISZERO v76e
    0x770: v770(0x778) = CONST 
    0x773: JUMPI v770(0x778), v76f

    Begin block 0x774
    prev=[0x768], succ=[]
    =================================
    0x774: v774(0x0) = CONST 
    0x777: REVERT v774(0x0), v774(0x0)

    Begin block 0x778
    prev=[0x768], succ=[0x783, 0x856]
    =================================
    0x77a: v77a(0x2) = CONST 
    0x77c: v77c = SLOAD v77a(0x2)
    0x77d: v77d = GT v77c, v236
    0x77e: v77e = ISZERO v77d
    0x77f: v77f(0x856) = CONST 
    0x782: JUMPI v77f(0x856), v77e

    Begin block 0x783
    prev=[0x778], succ=[0x7a5]
    =================================
    0x783: v783(0x7a5) = CONST 
    0x786: v786(0x2) = CONST 
    0x788: v788 = SLOAD v786(0x2)
    0x789: v789(0x8) = CONST 
    0x78b: v78b = SLOAD v789(0x8)
    0x78c: v78c = ADDRESS 
    0x78d: v78d(0x1) = CONST 
    0x78f: v78f(0xa0) = CONST 
    0x791: v791(0x2) = CONST 
    0x793: v793(0x10000000000000000000000000000000000000000) = EXP v791(0x2), v78f(0xa0)
    0x794: v794(0xffffffffffffffffffffffffffffffffffffffff) = SUB v793(0x10000000000000000000000000000000000000000), v78d(0x1)
    0x795: v795 = AND v794(0xffffffffffffffffffffffffffffffffffffffff), v78c
    0x796: v796 = BALANCE v795
    0x797: v797 = SUB v796, v78b
    0x798: v798(0xd88) = CONST 
    0x79e: v79e(0xffffffff) = CONST 
    0x7a3: v7a3(0xd88) = AND v79e(0xffffffff), v798(0xd88)
    0x7a4: v7a4_0 = CALLPRIVATE v7a3(0xd88), v788, v797, v783(0x7a5)

    Begin block 0x7a5
    prev=[0x783], succ=[0x7c9]
    =================================
    0x7a6: v7a6(0x8) = CONST 
    0x7a9: v7a9 = SLOAD v7a6(0x8)
    0x7ac: v7ac = SUB v7a9, v767_0
    0x7ae: SSTORE v7a6(0x8), v7ac
    0x7af: v7af(0x2) = CONST 
    0x7b2: v7b2 = SLOAD v7af(0x2)
    0x7b5: v7b5 = SUB v7b2, v236
    0x7b7: SSTORE v7af(0x2), v7b5
    0x7ba: v7ba(0x7c9) = CONST 
    0x7bf: v7bf(0xffffffff) = CONST 
    0x7c4: v7c4(0xda4) = CONST 
    0x7c7: v7c7(0xda4) = AND v7c4(0xda4), v7bf(0xffffffff)
    0x7c8: v7c8_0 = CALLPRIVATE v7c7(0xda4), v236, v7a4_0, v7ba(0x7c9)

    Begin block 0x7c9
    prev=[0x7a5], succ=[0x7e7]
    =================================
    0x7ca: v7ca(0x8) = CONST 
    0x7cd: v7cd = SLOAD v7ca(0x8)
    0x7d0: v7d0 = ADD v7c8_0, v7cd
    0x7d4: SSTORE v7ca(0x8), v7d0
    0x7d5: v7d5(0x2) = CONST 
    0x7d7: v7d7 = SLOAD v7d5(0x2)
    0x7d8: v7d8(0x7e7) = CONST 
    0x7dd: v7dd(0xffffffff) = CONST 
    0x7e2: v7e2(0xd88) = CONST 
    0x7e5: v7e5(0xd88) = AND v7e2(0xd88), v7dd(0xffffffff)
    0x7e6: v7e6_0 = CALLPRIVATE v7e5(0xd88), v7d7, v7d0, v7d8(0x7e7)

    Begin block 0x7e7
    prev=[0x7c9], succ=[0x7f2]
    =================================
    0x7e8: v7e8(0x5) = CONST 
    0x7ea: SSTORE v7e8(0x5), v7e6_0
    0x7eb: v7eb(0x7f2) = CONST 
    0x7ee: v7ee(0xdd6) = CONST 
    0x7f1: CALLPRIVATE v7ee(0xdd6), v7eb(0x7f2)

    Begin block 0x7f2
    prev=[0x7e7], succ=[0x856]
    =================================
    0x7f4: v7f4(0x1) = CONST 
    0x7f6: v7f6(0xa0) = CONST 
    0x7f8: v7f8(0x2) = CONST 
    0x7fa: v7fa(0x10000000000000000000000000000000000000000) = EXP v7f8(0x2), v7f6(0xa0)
    0x7fb: v7fb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v7fa(0x10000000000000000000000000000000000000000), v7f4(0x1)
    0x7fc: v7fc = AND v7fb(0xffffffffffffffffffffffffffffffffffffffff), v233
    0x7fe: v7fe(0x1) = CONST 
    0x800: v800(0xa0) = CONST 
    0x802: v802(0x2) = CONST 
    0x804: v804(0x10000000000000000000000000000000000000000) = EXP v802(0x2), v800(0xa0)
    0x805: v805(0xffffffffffffffffffffffffffffffffffffffff) = SUB v804(0x10000000000000000000000000000000000000000), v7fe(0x1)
    0x806: v806 = AND v805(0xffffffffffffffffffffffffffffffffffffffff), v22e
    0x807: v807(0x0) = CONST 
    0x80a: v80a = MLOAD v807(0x0)
    0x80b: v80b(0x20) = CONST 
    0x80d: v80d(0xe25) = CONST 
    0x815: MSTORE v807(0x0), v80a
    0x817: v817(0x40) = CONST 
    0x819: v819 = MLOAD v817(0x40)
    0x81d: MSTORE v819, v236
    0x81e: v81e(0x20) = CONST 
    0x820: v820 = ADD v81e(0x20), v819
    0x824: v824(0x40) = CONST 
    0x826: v826 = MLOAD v824(0x40)
    0x829: v829 = SUB v820, v826
    0x82b: LOG3 v826, v829, v3ec70(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v806, v7fc
    0x82c: v82c(0x1) = CONST 
    0x82e: v82e(0xa0) = CONST 
    0x830: v830(0x2) = CONST 
    0x832: v832(0x10000000000000000000000000000000000000000) = EXP v830(0x2), v82e(0xa0)
    0x833: v833(0xffffffffffffffffffffffffffffffffffffffff) = SUB v832(0x10000000000000000000000000000000000000000), v82c(0x1)
    0x835: v835 = AND v22e, v833(0xffffffffffffffffffffffffffffffffffffffff)
    0x836: v836(0x0) = CONST 
    0x83a: MSTORE v836(0x0), v835
    0x83b: v83b(0x3) = CONST 
    0x83d: v83d(0x20) = CONST 
    0x841: MSTORE v83d(0x20), v83b(0x3)
    0x842: v842(0x40) = CONST 
    0x846: v846 = SHA3 v836(0x0), v842(0x40)
    0x847: v847 = CALLER 
    0x849: MSTORE v836(0x0), v847
    0x84c: MSTORE v83d(0x20), v846
    0x84e: v84e = SHA3 v836(0x0), v842(0x40)
    0x850: v850 = SLOAD v84e
    0x853: v853 = SUB v850, v236
    0x855: SSTORE v84e, v853
    0x30de: v30de(0x856) = CONST 
    0x30fe: JUMP v30de(0x856)
    0x3ec70: v3ec70(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x856
    prev=[0x778, 0x7f2], succ=[0x861, 0x947]
    =================================
    0x858: v858(0x2) = CONST 
    0x85a: v85a = SLOAD v858(0x2)
    0x85b: v85b = EQ v85a, v236
    0x85c: v85c = ISZERO v85b
    0x85d: v85d(0x947) = CONST 
    0x860: JUMPI v85d(0x947), v85c

    Begin block 0x861
    prev=[0x856], succ=[0x86d, 0x86e]
    =================================
    0x861: v861(0x2) = CONST 
    0x863: v863 = SLOAD v861(0x2)
    0x864: v864 = ADDRESS 
    0x865: v865 = BALANCE v864
    0x867: v867 = ISZERO v863
    0x868: v868 = ISZERO v867
    0x869: v869(0x86e) = CONST 
    0x86c: JUMPI v869(0x86e), v868

    Begin block 0x86d
    prev=[0x861], succ=[]
    =================================
    0x86d: THROW 

    Begin block 0x86e
    prev=[0x861], succ=[0x12852]
    =================================
    0x86f: v86f = DIV v865, v863
    0x870: v870(0x5) = CONST 
    0x874: SSTORE v870(0x5), v86f
    0x875: v875(0x898) = CONST 
    0x879: v879(0x64) = CONST 
    0x87c: v87c(0x12852) = CONST 
    0x880: v880(0x66) = CONST 
    0x882: v882(0xffffffff) = CONST 
    0x887: v887(0xda4) = CONST 
    0x88a: v88a(0xda4) = AND v887(0xda4), v882(0xffffffff)
    0x88b: v88b_0 = CALLPRIVATE v88a(0xda4), v880(0x66), v86f, v87c(0x12852)

    Begin block 0x12852
    prev=[0x86e], succ=[0x898]
    =================================
    0x12854: v12854(0xffffffff) = CONST 
    0x12859: v12859(0xd88) = CONST 
    0x1285c: v1285c(0xd88) = AND v12859(0xd88), v12854(0xffffffff)
    0x1285d: v1285d_0 = CALLPRIVATE v1285c(0xd88), v879(0x64), v88b_0, v875(0x898)

    Begin block 0x898
    prev=[0x12852], succ=[0x8ad]
    =================================
    0x899: v899(0x5) = CONST 
    0x89b: SSTORE v899(0x5), v1285d_0
    0x89c: v89c(0x0) = CONST 
    0x89e: v89e(0x2) = CONST 
    0x8a2: SSTORE v89e(0x2), v89c(0x0)
    0x8a3: v8a3(0x8) = CONST 
    0x8a5: SSTORE v8a3(0x8), v89c(0x0)
    0x8a6: v8a6(0x8ad) = CONST 
    0x8a9: v8a9(0xdd6) = CONST 
    0x8ac: CALLPRIVATE v8a9(0xdd6), v8a6(0x8ad)

    Begin block 0x8ad
    prev=[0x898], succ=[0x93c, 0x945]
    =================================
    0x8af: v8af(0x1) = CONST 
    0x8b1: v8b1(0xa0) = CONST 
    0x8b3: v8b3(0x2) = CONST 
    0x8b5: v8b5(0x10000000000000000000000000000000000000000) = EXP v8b3(0x2), v8b1(0xa0)
    0x8b6: v8b6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8b5(0x10000000000000000000000000000000000000000), v8af(0x1)
    0x8b7: v8b7 = AND v8b6(0xffffffffffffffffffffffffffffffffffffffff), v233
    0x8b9: v8b9(0x1) = CONST 
    0x8bb: v8bb(0xa0) = CONST 
    0x8bd: v8bd(0x2) = CONST 
    0x8bf: v8bf(0x10000000000000000000000000000000000000000) = EXP v8bd(0x2), v8bb(0xa0)
    0x8c0: v8c0(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8bf(0x10000000000000000000000000000000000000000), v8b9(0x1)
    0x8c1: v8c1 = AND v8c0(0xffffffffffffffffffffffffffffffffffffffff), v22e
    0x8c2: v8c2(0x0) = CONST 
    0x8c5: v8c5 = MLOAD v8c2(0x0)
    0x8c6: v8c6(0x20) = CONST 
    0x8c8: v8c8(0xe25) = CONST 
    0x8d0: MSTORE v8c2(0x0), v8c5
    0x8d2: v8d2(0x40) = CONST 
    0x8d4: v8d4 = MLOAD v8d2(0x40)
    0x8d8: MSTORE v8d4, v236
    0x8d9: v8d9(0x20) = CONST 
    0x8db: v8db = ADD v8d9(0x20), v8d4
    0x8df: v8df(0x40) = CONST 
    0x8e1: v8e1 = MLOAD v8df(0x40)
    0x8e4: v8e4 = SUB v8db, v8e1
    0x8e6: LOG3 v8e1, v8e4, v40070(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v8c1, v8b7
    0x8e7: v8e7(0x1) = CONST 
    0x8e9: v8e9(0xa0) = CONST 
    0x8eb: v8eb(0x2) = CONST 
    0x8ed: v8ed(0x10000000000000000000000000000000000000000) = EXP v8eb(0x2), v8e9(0xa0)
    0x8ee: v8ee(0xffffffffffffffffffffffffffffffffffffffff) = SUB v8ed(0x10000000000000000000000000000000000000000), v8e7(0x1)
    0x8f1: v8f1 = AND v22e, v8ee(0xffffffffffffffffffffffffffffffffffffffff)
    0x8f2: v8f2(0x0) = CONST 
    0x8f6: MSTORE v8f2(0x0), v8f1
    0x8f7: v8f7(0x3) = CONST 
    0x8f9: v8f9(0x20) = CONST 
    0x8fd: MSTORE v8f9(0x20), v8f7(0x3)
    0x8fe: v8fe(0x40) = CONST 
    0x902: v902 = SHA3 v8f2(0x0), v8fe(0x40)
    0x903: v903 = CALLER 
    0x905: MSTORE v8f2(0x0), v903
    0x908: MSTORE v8f9(0x20), v902
    0x90b: v90b = SHA3 v8f2(0x0), v8fe(0x40)
    0x90d: v90d = SLOAD v90b
    0x910: v910 = SUB v90d, v236
    0x912: SSTORE v90b, v910
    0x914: v914 = SLOAD v8f2(0x0)
    0x916: v916 = MLOAD v8fe(0x40)
    0x918: v918 = AND v8ee(0xffffffffffffffffffffffffffffffffffffffff), v914
    0x91a: v91a = ADDRESS 
    0x91b: v91b = BALANCE v91a
    0x91e: v91e = SUB v91b, v767_0
    0x920: v920 = ISZERO v91e
    0x921: v921(0x8fc) = CONST 
    0x924: v924 = MUL v921(0x8fc), v920
    0x92f: v92f = CALL v924, v918, v91e, v916, v8f2(0x0), v916, v8f2(0x0)
    0x935: v935 = ISZERO v92f
    0x937: v937 = ISZERO v935
    0x938: v938(0x945) = CONST 
    0x93b: JUMPI v938(0x945), v937
    0x40070: v40070(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x93c
    prev=[0x8ad], succ=[]
    =================================
    0x93c: v93c = RETURNDATASIZE 
    0x93d: v93d(0x0) = CONST 
    0x940: RETURNDATACOPY v93d(0x0), v93d(0x0), v93c
    0x941: v941 = RETURNDATASIZE 
    0x942: v942(0x0) = CONST 
    0x944: REVERT v942(0x0), v941

    Begin block 0x945
    prev=[0x8ad], succ=[0x947]
    =================================
    0x3ade: v3ade(0x947) = CONST 
    0x3afe: JUMP v3ade(0x947)

    Begin block 0x947
    prev=[0x856, 0x945], succ=[0x974, 0x97d]
    =================================
    0x948: v948(0x40) = CONST 
    0x94a: v94a = MLOAD v948(0x40)
    0x94b: v94b(0x1) = CONST 
    0x94d: v94d(0xa0) = CONST 
    0x94f: v94f(0x2) = CONST 
    0x951: v951(0x10000000000000000000000000000000000000000) = EXP v94f(0x2), v94d(0xa0)
    0x952: v952(0xffffffffffffffffffffffffffffffffffffffff) = SUB v951(0x10000000000000000000000000000000000000000), v94b(0x1)
    0x954: v954 = AND v22e, v952(0xffffffffffffffffffffffffffffffffffffffff)
    0x957: v957 = ISZERO v767_0
    0x958: v958(0x8fc) = CONST 
    0x95b: v95b = MUL v958(0x8fc), v957
    0x95f: v95f(0x0) = CONST 
    0x967: v967 = CALL v95b, v954, v767_0, v94a, v95f(0x0), v94a, v95f(0x0)
    0x96d: v96d = ISZERO v967
    0x96f: v96f = ISZERO v96d
    0x970: v970(0x97d) = CONST 
    0x973: JUMPI v970(0x97d), v96f

    Begin block 0x974
    prev=[0x947], succ=[]
    =================================
    0x974: v974 = RETURNDATASIZE 
    0x975: v975(0x0) = CONST 
    0x978: RETURNDATACOPY v975(0x0), v975(0x0), v974
    0x979: v979 = RETURNDATASIZE 
    0x97a: v97a(0x0) = CONST 
    0x97c: REVERT v97a(0x0), v979

    Begin block 0x97d
    prev=[0x947], succ=[0x97f]
    =================================
    0x44de: v44de(0x97f) = CONST 
    0x44fe: JUMP v44de(0x97f)

}

function decimals()() public {
    Begin block 0x24f
    prev=[], succ=[0x257, 0x25b]
    =================================
    0x250: v250 = CALLVALUE 
    0x252: v252 = ISZERO v250
    0x253: v253(0x25b) = CONST 
    0x256: JUMPI v253(0x25b), v252

    Begin block 0x257
    prev=[0x24f], succ=[]
    =================================
    0x257: v257(0x0) = CONST 
    0x25a: REVERT v257(0x0), v257(0x0)

    Begin block 0x25b
    prev=[0x24f], succ=[0x98c]
    =================================
    0x25d: v25d(0x264) = CONST 
    0x260: v260(0x98c) = CONST 
    0x263: JUMP v260(0x98c)

    Begin block 0x98c
    prev=[0x25b], succ=[0x264]
    =================================
    0x98d: v98d(0x6) = CONST 
    0x990: JUMP v25d(0x264)

    Begin block 0x264
    prev=[0x98c], succ=[]
    =================================
    0x265: v265(0x40) = CONST 
    0x268: v268 = MLOAD v265(0x40)
    0x269: v269(0xff) = CONST 
    0x26d: v26d = AND v98d(0x6), v269(0xff)
    0x26f: MSTORE v268, v26d
    0x270: v270 = MLOAD v265(0x40)
    0x274: v274 = SUB v268, v270
    0x275: v275(0x20) = CONST 
    0x277: v277 = ADD v275(0x20), v274
    0x279: RETURN v270, v277

}

function money()() public {
    Begin block 0x27a
    prev=[], succ=[0x282, 0x286]
    =================================
    0x27b: v27b = CALLVALUE 
    0x27d: v27d = ISZERO v27b
    0x27e: v27e(0x286) = CONST 
    0x281: JUMPI v27e(0x286), v27d

    Begin block 0x282
    prev=[0x27a], succ=[]
    =================================
    0x282: v282(0x0) = CONST 
    0x285: REVERT v282(0x0), v282(0x0)

    Begin block 0x286
    prev=[0x27a], succ=[0x991]
    =================================
    0x288: v288(0x10ad5) = CONST 
    0x28b: v28b(0x991) = CONST 
    0x28e: JUMP v28b(0x991)

    Begin block 0x991
    prev=[0x286], succ=[0x10ad5]
    =================================
    0x992: v992 = ADDRESS 
    0x993: v993 = BALANCE v992
    0x995: JUMP v288(0x10ad5)

    Begin block 0x10ad5
    prev=[0x991], succ=[]
    =================================
    0x10ad6: v10ad6(0x40) = CONST 
    0x10ad9: v10ad9 = MLOAD v10ad6(0x40)
    0x10adc: MSTORE v10ad9, v993
    0x10add: v10add = MLOAD v10ad6(0x40)
    0x10ae1: v10ae1 = SUB v10ad9, v10add
    0x10ae2: v10ae2(0x20) = CONST 
    0x10ae4: v10ae4 = ADD v10ae2(0x20), v10ae1
    0x10ae6: RETURN v10add, v10ae4

}

function balanceOf(address)() public {
    Begin block 0x28f
    prev=[], succ=[0x297, 0x29b]
    =================================
    0x290: v290 = CALLVALUE 
    0x292: v292 = ISZERO v290
    0x293: v293(0x29b) = CONST 
    0x296: JUMPI v293(0x29b), v292

    Begin block 0x297
    prev=[0x28f], succ=[]
    =================================
    0x297: v297(0x0) = CONST 
    0x29a: REVERT v297(0x0), v297(0x0)

    Begin block 0x29b
    prev=[0x28f], succ=[0x996]
    =================================
    0x29d: v29d(0x10b06) = CONST 
    0x2a0: v2a0(0x1) = CONST 
    0x2a2: v2a2(0xa0) = CONST 
    0x2a4: v2a4(0x2) = CONST 
    0x2a6: v2a6(0x10000000000000000000000000000000000000000) = EXP v2a4(0x2), v2a2(0xa0)
    0x2a7: v2a7(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a6(0x10000000000000000000000000000000000000000), v2a0(0x1)
    0x2a8: v2a8(0x4) = CONST 
    0x2aa: v2aa = CALLDATALOAD v2a8(0x4)
    0x2ab: v2ab = AND v2aa, v2a7(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ac: v2ac(0x996) = CONST 
    0x2af: JUMP v2ac(0x996)

    Begin block 0x996
    prev=[0x29b], succ=[0x10b06]
    =================================
    0x997: v997(0x1) = CONST 
    0x999: v999(0xa0) = CONST 
    0x99b: v99b(0x2) = CONST 
    0x99d: v99d(0x10000000000000000000000000000000000000000) = EXP v99b(0x2), v999(0xa0)
    0x99e: v99e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v99d(0x10000000000000000000000000000000000000000), v997(0x1)
    0x99f: v99f = AND v99e(0xffffffffffffffffffffffffffffffffffffffff), v2ab
    0x9a0: v9a0(0x0) = CONST 
    0x9a4: MSTORE v9a0(0x0), v99f
    0x9a5: v9a5(0x4) = CONST 
    0x9a7: v9a7(0x20) = CONST 
    0x9a9: MSTORE v9a7(0x20), v9a5(0x4)
    0x9aa: v9aa(0x40) = CONST 
    0x9ad: v9ad = SHA3 v9a0(0x0), v9aa(0x40)
    0x9ae: v9ae = SLOAD v9ad
    0x9b0: JUMP v29d(0x10b06)

    Begin block 0x10b06
    prev=[0x996], succ=[]
    =================================
    0x10b07: v10b07(0x40) = CONST 
    0x10b0a: v10b0a = MLOAD v10b07(0x40)
    0x10b0d: MSTORE v10b0a, v9ae
    0x10b0e: v10b0e = MLOAD v10b07(0x40)
    0x10b12: v10b12 = SUB v10b0a, v10b0e
    0x10b13: v10b13(0x20) = CONST 
    0x10b15: v10b15 = ADD v10b13(0x20), v10b12
    0x10b17: RETURN v10b0e, v10b15

}

function owner()() public {
    Begin block 0x2b0
    prev=[], succ=[0x2b8, 0x2bc]
    =================================
    0x2b1: v2b1 = CALLVALUE 
    0x2b3: v2b3 = ISZERO v2b1
    0x2b4: v2b4(0x2bc) = CONST 
    0x2b7: JUMPI v2b4(0x2bc), v2b3

    Begin block 0x2b8
    prev=[0x2b0], succ=[]
    =================================
    0x2b8: v2b8(0x0) = CONST 
    0x2bb: REVERT v2b8(0x0), v2b8(0x0)

    Begin block 0x2bc
    prev=[0x2b0], succ=[0x9b1]
    =================================
    0x2be: v2be(0x2c5) = CONST 
    0x2c1: v2c1(0x9b1) = CONST 
    0x2c4: JUMP v2c1(0x9b1)

    Begin block 0x9b1
    prev=[0x2bc], succ=[0x2c5]
    =================================
    0x9b2: v9b2(0x0) = CONST 
    0x9b4: v9b4 = SLOAD v9b2(0x0)
    0x9b5: v9b5(0x1) = CONST 
    0x9b7: v9b7(0xa0) = CONST 
    0x9b9: v9b9(0x2) = CONST 
    0x9bb: v9bb(0x10000000000000000000000000000000000000000) = EXP v9b9(0x2), v9b7(0xa0)
    0x9bc: v9bc(0xffffffffffffffffffffffffffffffffffffffff) = SUB v9bb(0x10000000000000000000000000000000000000000), v9b5(0x1)
    0x9bd: v9bd = AND v9bc(0xffffffffffffffffffffffffffffffffffffffff), v9b4
    0x9bf: JUMP v2be(0x2c5)

    Begin block 0x2c5
    prev=[0x9b1], succ=[]
    =================================
    0x2c6: v2c6(0x40) = CONST 
    0x2c9: v2c9 = MLOAD v2c6(0x40)
    0x2ca: v2ca(0x1) = CONST 
    0x2cc: v2cc(0xa0) = CONST 
    0x2ce: v2ce(0x2) = CONST 
    0x2d0: v2d0(0x10000000000000000000000000000000000000000) = EXP v2ce(0x2), v2cc(0xa0)
    0x2d1: v2d1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2d0(0x10000000000000000000000000000000000000000), v2ca(0x1)
    0x2d4: v2d4 = AND v9bd, v2d1(0xffffffffffffffffffffffffffffffffffffffff)
    0x2d6: MSTORE v2c9, v2d4
    0x2d7: v2d7 = MLOAD v2c6(0x40)
    0x2db: v2db = SUB v2c9, v2d7
    0x2dc: v2dc(0x20) = CONST 
    0x2de: v2de = ADD v2dc(0x20), v2db
    0x2e0: RETURN v2d7, v2de

}

function symbol()() public {
    Begin block 0x2e1
    prev=[], succ=[0x2e9, 0x2ed]
    =================================
    0x2e2: v2e2 = CALLVALUE 
    0x2e4: v2e4 = ISZERO v2e2
    0x2e5: v2e5(0x2ed) = CONST 
    0x2e8: JUMPI v2e5(0x2ed), v2e4

    Begin block 0x2e9
    prev=[0x2e1], succ=[]
    =================================
    0x2e9: v2e9(0x0) = CONST 
    0x2ec: REVERT v2e9(0x0), v2e9(0x0)

    Begin block 0x2ed
    prev=[0x2e1], succ=[0x9c0]
    =================================
    0x2ef: v2ef(0x10b37) = CONST 
    0x2f2: v2f2(0x9c0) = CONST 
    0x2f5: JUMP v2f2(0x9c0)

    Begin block 0x9c0
    prev=[0x2ed], succ=[0x10b37]
    =================================
    0x9c1: v9c1(0x40) = CONST 
    0x9c4: v9c4 = MLOAD v9c1(0x40)
    0x9c7: v9c7 = ADD v9c1(0x40), v9c4
    0x9ca: MSTORE v9c1(0x40), v9c7
    0x9cb: v9cb(0x5) = CONST 
    0x9ce: MSTORE v9c4, v9cb(0x5)
    0x9cf: v9cf(0x4452455448000000000000000000000000000000000000000000000000000000) = CONST 
    0x9f0: v9f0(0x20) = CONST 
    0x9f3: v9f3 = ADD v9c4, v9f0(0x20)
    0x9f4: MSTORE v9f3, v9cf(0x4452455448000000000000000000000000000000000000000000000000000000)
    0x9f6: JUMP v2ef(0x10b37)

    Begin block 0x10b37
    prev=[0x9c0], succ=[0x15e0x2e1]
    =================================
    0x10b38: v10b38(0x40) = CONST 
    0x10b3b: v10b3b = MLOAD v10b38(0x40)
    0x10b3c: v10b3c(0x20) = CONST 
    0x10b40: MSTORE v10b3b, v10b3c(0x20)
    0x10b42: v10b42 = MLOAD v9c4
    0x10b45: v10b45 = ADD v10b3b, v10b3c(0x20)
    0x10b46: MSTORE v10b45, v10b42
    0x10b48: v10b48 = MLOAD v9c4
    0x10b4f: v10b4f = ADD v10b3b, v10b38(0x40)
    0x10b52: v10b52 = ADD v9c4, v10b3c(0x20)
    0x10b57: v10b57(0x0) = CONST 
    0x126d9: v126d9(0x15e) = CONST 
    0x126f9: JUMP v126d9(0x15e)

    Begin block 0x15e0x2e1
    prev=[0x10b37, 0x1670x2e1], succ=[0x1760x2e1, 0x1670x2e1]
    =================================
    0x15e0x2e1_0x0: v15e2e1_0 = PHI v10b57(0x0), v2e1171
    0x1610x2e1: v2e1161 = LT v15e2e1_0, v10b48
    0x1620x2e1: v2e1162 = ISZERO v2e1161
    0x1630x2e1: v2e1163(0x176) = CONST 
    0x1660x2e1: JUMPI v2e1163(0x176), v2e1162

    Begin block 0x1760x2e1
    prev=[0x15e0x2e1], succ=[0x18a0x2e1, 0x1a30x2e1]
    =================================
    0x17f0x2e1: v2e117f = ADD v10b48, v10b4f
    0x1810x2e1: v2e1181(0x1f) = CONST 
    0x1830x2e1: v2e1183 = AND v2e1181(0x1f), v10b48
    0x1850x2e1: v2e1185 = ISZERO v2e1183
    0x1860x2e1: v2e1186(0x1a3) = CONST 
    0x1890x2e1: JUMPI v2e1186(0x1a3), v2e1185

    Begin block 0x18a0x2e1
    prev=[0x1760x2e1], succ=[0x1a30x2e1]
    =================================
    0x18c0x2e1: v2e118c = SUB v2e117f, v2e1183
    0x18e0x2e1: v2e118e = MLOAD v2e118c
    0x18f0x2e1: v2e118f(0x1) = CONST 
    0x1920x2e1: v2e1192(0x20) = CONST 
    0x1940x2e1: v2e1194 = SUB v2e1192(0x20), v2e1183
    0x1950x2e1: v2e1195(0x100) = CONST 
    0x1980x2e1: v2e1198 = EXP v2e1195(0x100), v2e1194
    0x1990x2e1: v2e1199 = SUB v2e1198, v2e118f(0x1)
    0x19a0x2e1: v2e119a = NOT v2e1199
    0x19b0x2e1: v2e119b = AND v2e119a, v2e118e
    0x19d0x2e1: MSTORE v2e118c, v2e119b
    0x19e0x2e1: v2e119e(0x20) = CONST 
    0x1a00x2e1: v2e11a0 = ADD v2e119e(0x20), v2e118c
    0x26de0x2e1: v2e126de(0x1a3) = CONST 
    0x26fe0x2e1: JUMP v2e126de(0x1a3)

    Begin block 0x1a30x2e1
    prev=[0x1760x2e1, 0x18a0x2e1], succ=[]
    =================================
    0x1a30x2e1_0x1: v1a32e1_1 = PHI v2e117f, v2e11a0
    0x1a90x2e1: v2e11a9(0x40) = CONST 
    0x1ab0x2e1: v2e11ab = MLOAD v2e11a9(0x40)
    0x1ae0x2e1: v2e11ae = SUB v1a32e1_1, v2e11ab
    0x1b00x2e1: RETURN v2e11ab, v2e11ae

    Begin block 0x1670x2e1
    prev=[0x15e0x2e1], succ=[0x15e0x2e1]
    =================================
    0x1670x2e1_0x0: v1672e1_0 = PHI v10b57(0x0), v2e1171
    0x1690x2e1: v2e1169 = ADD v1672e1_0, v10b52
    0x16a0x2e1: v2e116a = MLOAD v2e1169
    0x16d0x2e1: v2e116d = ADD v1672e1_0, v10b4f
    0x16e0x2e1: MSTORE v2e116d, v2e116a
    0x16f0x2e1: v2e116f(0x20) = CONST 
    0x1710x2e1: v2e1171 = ADD v2e116f(0x20), v1672e1_0
    0x1720x2e1: v2e1172(0x15e) = CONST 
    0x1750x2e1: JUMP v2e1172(0x15e)

}

function Price()() public {
    Begin block 0x2f6
    prev=[], succ=[0x2fe, 0x302]
    =================================
    0x2f7: v2f7 = CALLVALUE 
    0x2f9: v2f9 = ISZERO v2f7
    0x2fa: v2fa(0x302) = CONST 
    0x2fd: JUMPI v2fa(0x302), v2f9

    Begin block 0x2fe
    prev=[0x2f6], succ=[]
    =================================
    0x2fe: v2fe(0x0) = CONST 
    0x301: REVERT v2fe(0x0), v2fe(0x0)

    Begin block 0x302
    prev=[0x2f6], succ=[0x9f7]
    =================================
    0x304: v304(0x12719) = CONST 
    0x307: v307(0x9f7) = CONST 
    0x30a: JUMP v307(0x9f7)

    Begin block 0x9f7
    prev=[0x302], succ=[0x12719]
    =================================
    0x9f8: v9f8(0x5) = CONST 
    0x9fa: v9fa = SLOAD v9f8(0x5)
    0x9fc: JUMP v304(0x12719)

    Begin block 0x12719
    prev=[0x9f7], succ=[]
    =================================
    0x1271a: v1271a(0x40) = CONST 
    0x1271d: v1271d = MLOAD v1271a(0x40)
    0x12720: MSTORE v1271d, v9fa
    0x12721: v12721 = MLOAD v1271a(0x40)
    0x12725: v12725 = SUB v1271d, v12721
    0x12726: v12726(0x20) = CONST 
    0x12728: v12728 = ADD v12726(0x20), v12725
    0x1272a: RETURN v12721, v12728

}

function changeOwner(address)() public {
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
    prev=[0x30b], succ=[0x9fd]
    =================================
    0x319: v319(0x1274a) = CONST 
    0x31c: v31c(0x1) = CONST 
    0x31e: v31e(0xa0) = CONST 
    0x320: v320(0x2) = CONST 
    0x322: v322(0x10000000000000000000000000000000000000000) = EXP v320(0x2), v31e(0xa0)
    0x323: v323(0xffffffffffffffffffffffffffffffffffffffff) = SUB v322(0x10000000000000000000000000000000000000000), v31c(0x1)
    0x324: v324(0x4) = CONST 
    0x326: v326 = CALLDATALOAD v324(0x4)
    0x327: v327 = AND v326, v323(0xffffffffffffffffffffffffffffffffffffffff)
    0x328: v328(0x9fd) = CONST 
    0x32b: JUMP v328(0x9fd)

    Begin block 0x9fd
    prev=[0x317], succ=[0xa10, 0xa14]
    =================================
    0x9fe: v9fe(0x0) = CONST 
    0xa00: va00 = SLOAD v9fe(0x0)
    0xa01: va01(0x1) = CONST 
    0xa03: va03(0xa0) = CONST 
    0xa05: va05(0x2) = CONST 
    0xa07: va07(0x10000000000000000000000000000000000000000) = EXP va05(0x2), va03(0xa0)
    0xa08: va08(0xffffffffffffffffffffffffffffffffffffffff) = SUB va07(0x10000000000000000000000000000000000000000), va01(0x1)
    0xa09: va09 = AND va08(0xffffffffffffffffffffffffffffffffffffffff), va00
    0xa0a: va0a = CALLER 
    0xa0b: va0b = EQ va0a, va09
    0xa0c: va0c(0xa14) = CONST 
    0xa0f: JUMPI va0c(0xa14), va0b

    Begin block 0xa10
    prev=[0x9fd], succ=[]
    =================================
    0xa10: va10(0x0) = CONST 
    0xa13: REVERT va10(0x0), va10(0x0)

    Begin block 0xa14
    prev=[0x9fd], succ=[0xa25, 0xa29]
    =================================
    0xa15: va15(0x1) = CONST 
    0xa17: va17(0xa0) = CONST 
    0xa19: va19(0x2) = CONST 
    0xa1b: va1b(0x10000000000000000000000000000000000000000) = EXP va19(0x2), va17(0xa0)
    0xa1c: va1c(0xffffffffffffffffffffffffffffffffffffffff) = SUB va1b(0x10000000000000000000000000000000000000000), va15(0x1)
    0xa1e: va1e = AND v327, va1c(0xffffffffffffffffffffffffffffffffffffffff)
    0xa1f: va1f = ISZERO va1e
    0xa20: va20 = ISZERO va1f
    0xa21: va21(0xa29) = CONST 
    0xa24: JUMPI va21(0xa29), va20

    Begin block 0xa25
    prev=[0xa14], succ=[]
    =================================
    0xa25: va25(0x0) = CONST 
    0xa28: REVERT va25(0x0), va25(0x0)

    Begin block 0xa29
    prev=[0xa14], succ=[0x1274a]
    =================================
    0xa2a: va2a(0x1) = CONST 
    0xa2d: va2d = SLOAD va2a(0x1)
    0xa2e: va2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa43: va43(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT va2e(0xffffffffffffffffffffffffffffffffffffffff)
    0xa44: va44 = AND va43(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), va2d
    0xa45: va45(0x1) = CONST 
    0xa47: va47(0xa0) = CONST 
    0xa49: va49(0x2) = CONST 
    0xa4b: va4b(0x10000000000000000000000000000000000000000) = EXP va49(0x2), va47(0xa0)
    0xa4c: va4c(0xffffffffffffffffffffffffffffffffffffffff) = SUB va4b(0x10000000000000000000000000000000000000000), va45(0x1)
    0xa50: va50 = AND va4c(0xffffffffffffffffffffffffffffffffffffffff), v327
    0xa54: va54 = OR va50, va44
    0xa56: SSTORE va2a(0x1), va54
    0xa57: JUMP v319(0x1274a)

    Begin block 0x1274a
    prev=[0xa29], succ=[]
    =================================
    0x1274b: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x32c
    prev=[], succ=[0x334, 0x338]
    =================================
    0x32d: v32d = CALLVALUE 
    0x32f: v32f = ISZERO v32d
    0x330: v330(0x338) = CONST 
    0x333: JUMPI v330(0x338), v32f

    Begin block 0x334
    prev=[0x32c], succ=[]
    =================================
    0x334: v334(0x0) = CONST 
    0x337: REVERT v334(0x0), v334(0x0)

    Begin block 0x338
    prev=[0x32c], succ=[0xa58]
    =================================
    0x33a: v33a(0x1276b) = CONST 
    0x33d: v33d(0x1) = CONST 
    0x33f: v33f(0xa0) = CONST 
    0x341: v341(0x2) = CONST 
    0x343: v343(0x10000000000000000000000000000000000000000) = EXP v341(0x2), v33f(0xa0)
    0x344: v344(0xffffffffffffffffffffffffffffffffffffffff) = SUB v343(0x10000000000000000000000000000000000000000), v33d(0x1)
    0x345: v345(0x4) = CONST 
    0x347: v347 = CALLDATALOAD v345(0x4)
    0x348: v348 = AND v347, v344(0xffffffffffffffffffffffffffffffffffffffff)
    0x349: v349(0x24) = CONST 
    0x34b: v34b = CALLDATALOAD v349(0x24)
    0x34c: v34c(0xa58) = CONST 
    0x34f: JUMP v34c(0xa58)

    Begin block 0xa58
    prev=[0x338], succ=[0xa68, 0xa6c]
    =================================
    0xa59: va59(0x0) = CONST 
    0xa5d: va5d(0x40) = CONST 
    0xa5f: va5f(0x44) = CONST 
    0xa61: va61 = CALLDATASIZE 
    0xa62: va62 = LT va61, va5f(0x44)
    0xa63: va63 = ISZERO va62
    0xa64: va64(0xa6c) = CONST 
    0xa67: JUMPI va64(0xa6c), va63

    Begin block 0xa68
    prev=[0xa58], succ=[]
    =================================
    0xa68: va68(0x0) = CONST 
    0xa6b: REVERT va68(0x0), va68(0x0)

    Begin block 0xa6c
    prev=[0xa58], succ=[0xa84, 0xa88]
    =================================
    0xa6d: va6d = CALLER 
    0xa6e: va6e(0x0) = CONST 
    0xa72: MSTORE va6e(0x0), va6d
    0xa73: va73(0x4) = CONST 
    0xa75: va75(0x20) = CONST 
    0xa77: MSTORE va75(0x20), va73(0x4)
    0xa78: va78(0x40) = CONST 
    0xa7b: va7b = SHA3 va6e(0x0), va78(0x40)
    0xa7c: va7c = SLOAD va7b
    0xa7e: va7e = GT v34b, va7c
    0xa7f: va7f = ISZERO va7e
    0xa80: va80(0xa88) = CONST 
    0xa83: JUMPI va80(0xa88), va7f

    Begin block 0xa84
    prev=[0xa6c], succ=[]
    =================================
    0xa84: va84(0x0) = CONST 
    0xa87: REVERT va84(0x0), va84(0x0)

    Begin block 0xa88
    prev=[0xa6c], succ=[0xa99, 0xb17]
    =================================
    0xa89: va89(0x1) = CONST 
    0xa8b: va8b(0xa0) = CONST 
    0xa8d: va8d(0x2) = CONST 
    0xa8f: va8f(0x10000000000000000000000000000000000000000) = EXP va8d(0x2), va8b(0xa0)
    0xa90: va90(0xffffffffffffffffffffffffffffffffffffffff) = SUB va8f(0x10000000000000000000000000000000000000000), va89(0x1)
    0xa92: va92 = AND v348, va90(0xffffffffffffffffffffffffffffffffffffffff)
    0xa93: va93 = ADDRESS 
    0xa94: va94 = EQ va93, va92
    0xa95: va95(0xb17) = CONST 
    0xa98: JUMPI va95(0xb17), va94

    Begin block 0xa99
    prev=[0xa88], succ=[0xabb, 0xabf]
    =================================
    0xa99: va99(0x1) = CONST 
    0xa9b: va9b(0xa0) = CONST 
    0xa9d: va9d(0x2) = CONST 
    0xa9f: va9f(0x10000000000000000000000000000000000000000) = EXP va9d(0x2), va9b(0xa0)
    0xaa0: vaa0(0xffffffffffffffffffffffffffffffffffffffff) = SUB va9f(0x10000000000000000000000000000000000000000), va99(0x1)
    0xaa2: vaa2 = AND v348, vaa0(0xffffffffffffffffffffffffffffffffffffffff)
    0xaa3: vaa3(0x0) = CONST 
    0xaa7: MSTORE vaa3(0x0), vaa2
    0xaa8: vaa8(0x4) = CONST 
    0xaaa: vaaa(0x20) = CONST 
    0xaac: MSTORE vaaa(0x20), vaa8(0x4)
    0xaad: vaad(0x40) = CONST 
    0xab0: vab0 = SHA3 vaa3(0x0), vaad(0x40)
    0xab1: vab1 = SLOAD vab0
    0xab4: vab4 = ADD vab1, v34b
    0xab5: vab5 = LT vab4, vab1
    0xab6: vab6 = ISZERO vab5
    0xab7: vab7(0xabf) = CONST 
    0xaba: JUMPI vab7(0xabf), vab6

    Begin block 0xabb
    prev=[0xa99], succ=[]
    =================================
    0xabb: vabb(0x0) = CONST 
    0xabe: REVERT vabb(0x0), vabb(0x0)

    Begin block 0xabf
    prev=[0xa99], succ=[0xce2]
    =================================
    0xac0: vac0 = CALLER 
    0xac1: vac1(0x0) = CONST 
    0xac5: MSTORE vac1(0x0), vac0
    0xac6: vac6(0x4) = CONST 
    0xac8: vac8(0x20) = CONST 
    0xacc: MSTORE vac8(0x20), vac6(0x4)
    0xacd: vacd(0x40) = CONST 
    0xad1: vad1 = SHA3 vac1(0x0), vacd(0x40)
    0xad3: vad3 = SLOAD vad1
    0xad6: vad6 = SUB vad3, v34b
    0xad8: SSTORE vad1, vad6
    0xad9: vad9(0x1) = CONST 
    0xadb: vadb(0xa0) = CONST 
    0xadd: vadd(0x2) = CONST 
    0xadf: vadf(0x10000000000000000000000000000000000000000) = EXP vadd(0x2), vadb(0xa0)
    0xae0: vae0(0xffffffffffffffffffffffffffffffffffffffff) = SUB vadf(0x10000000000000000000000000000000000000000), vad9(0x1)
    0xae2: vae2 = AND v348, vae0(0xffffffffffffffffffffffffffffffffffffffff)
    0xae5: MSTORE vac1(0x0), vae2
    0xae9: vae9 = SHA3 vac1(0x0), vacd(0x40)
    0xaeb: vaeb = SLOAD vae9
    0xaed: vaed = ADD v34b, vaeb
    0xaef: SSTORE vae9, vaed
    0xaf1: vaf1 = MLOAD vacd(0x40)
    0xaf4: MSTORE vaf1, v34b
    0xaf6: vaf6 = MLOAD vacd(0x40)
    0xafa: vafa(0x0) = CONST 
    0xafd: vafd = MLOAD vafa(0x0)
    0xafe: vafe(0x20) = CONST 
    0xb00: vb00(0xe25) = CONST 
    0xb08: MSTORE vafa(0x0), vafd
    0xb0d: vb0d = SUB vaf1, vaf6
    0xb10: vb10 = ADD vac8(0x20), vb0d
    0xb12: LOG3 vaf6, vb10, v41470(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vac0, vae2
    0xb13: vb13(0xce2) = CONST 
    0xb16: JUMP vb13(0xce2)
    0x41470: v41470(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xce2
    prev=[0xabf, 0xce0], succ=[0x1276b]
    =================================
    0xce4: vce4(0x1) = CONST 
    0xced: JUMP v33a(0x1276b)

    Begin block 0x1276b
    prev=[0xce2], succ=[]
    =================================
    0x1276c: v1276c(0x40) = CONST 
    0x1276f: v1276f = MLOAD v1276c(0x40)
    0x12771: v12771 = ISZERO vce4(0x1)
    0x12772: v12772 = ISZERO v12771
    0x12774: MSTORE v1276f, v12772
    0x12775: v12775 = MLOAD v1276c(0x40)
    0x12779: v12779 = SUB v1276f, v12775
    0x1277a: v1277a(0x20) = CONST 
    0x1277c: v1277c = ADD v1277a(0x20), v12779
    0x1277e: RETURN v12775, v1277c

    Begin block 0xb17
    prev=[0xa88], succ=[0xb41]
    =================================
    0xb18: vb18 = CALLER 
    0xb19: vb19(0x0) = CONST 
    0xb1d: MSTORE vb19(0x0), vb18
    0xb1e: vb1e(0x4) = CONST 
    0xb20: vb20(0x20) = CONST 
    0xb22: MSTORE vb20(0x20), vb1e(0x4)
    0xb23: vb23(0x40) = CONST 
    0xb26: vb26 = SHA3 vb19(0x0), vb23(0x40)
    0xb28: vb28 = SLOAD vb26
    0xb2b: vb2b = SUB vb28, v34b
    0xb2d: SSTORE vb26, vb2b
    0xb2e: vb2e(0x5) = CONST 
    0xb30: vb30 = SLOAD vb2e(0x5)
    0xb31: vb31(0xb41) = CONST 
    0xb37: vb37(0xffffffff) = CONST 
    0xb3c: vb3c(0xda4) = CONST 
    0xb3f: vb3f(0xda4) = AND vb3c(0xda4), vb37(0xffffffff)
    0xb40: vb40_0 = CALLPRIVATE vb3f(0xda4), vb30, v34b, vb31(0xb41)

    Begin block 0xb41
    prev=[0xb17], succ=[0xb4d, 0xb51]
    =================================
    0xb44: vb44 = ADDRESS 
    0xb45: vb45 = BALANCE vb44
    0xb47: vb47 = GT vb40_0, vb45
    0xb48: vb48 = ISZERO vb47
    0xb49: vb49(0xb51) = CONST 
    0xb4c: JUMPI vb49(0xb51), vb48

    Begin block 0xb4d
    prev=[0xb41], succ=[]
    =================================
    0xb4d: vb4d(0x0) = CONST 
    0xb50: REVERT vb4d(0x0), vb4d(0x0)

    Begin block 0xb51
    prev=[0xb41], succ=[0xb5c, 0xbfa]
    =================================
    0xb53: vb53(0x2) = CONST 
    0xb55: vb55 = SLOAD vb53(0x2)
    0xb56: vb56 = GT vb55, v34b
    0xb57: vb57 = ISZERO vb56
    0xb58: vb58(0xbfa) = CONST 
    0xb5b: JUMPI vb58(0xbfa), vb57

    Begin block 0xb5c
    prev=[0xb51], succ=[0xb7e]
    =================================
    0xb5c: vb5c(0xb7e) = CONST 
    0xb5f: vb5f(0x2) = CONST 
    0xb61: vb61 = SLOAD vb5f(0x2)
    0xb62: vb62(0x8) = CONST 
    0xb64: vb64 = SLOAD vb62(0x8)
    0xb65: vb65 = ADDRESS 
    0xb66: vb66(0x1) = CONST 
    0xb68: vb68(0xa0) = CONST 
    0xb6a: vb6a(0x2) = CONST 
    0xb6c: vb6c(0x10000000000000000000000000000000000000000) = EXP vb6a(0x2), vb68(0xa0)
    0xb6d: vb6d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb6c(0x10000000000000000000000000000000000000000), vb66(0x1)
    0xb6e: vb6e = AND vb6d(0xffffffffffffffffffffffffffffffffffffffff), vb65
    0xb6f: vb6f = BALANCE vb6e
    0xb70: vb70 = SUB vb6f, vb64
    0xb71: vb71(0xd88) = CONST 
    0xb77: vb77(0xffffffff) = CONST 
    0xb7c: vb7c(0xd88) = AND vb77(0xffffffff), vb71(0xd88)
    0xb7d: vb7d_0 = CALLPRIVATE vb7c(0xd88), vb61, vb70, vb5c(0xb7e)

    Begin block 0xb7e
    prev=[0xb5c], succ=[0xba2]
    =================================
    0xb7f: vb7f(0x8) = CONST 
    0xb82: vb82 = SLOAD vb7f(0x8)
    0xb85: vb85 = SUB vb82, vb40_0
    0xb87: SSTORE vb7f(0x8), vb85
    0xb88: vb88(0x2) = CONST 
    0xb8b: vb8b = SLOAD vb88(0x2)
    0xb8e: vb8e = SUB vb8b, v34b
    0xb90: SSTORE vb88(0x2), vb8e
    0xb93: vb93(0xba2) = CONST 
    0xb98: vb98(0xffffffff) = CONST 
    0xb9d: vb9d(0xda4) = CONST 
    0xba0: vba0(0xda4) = AND vb9d(0xda4), vb98(0xffffffff)
    0xba1: vba1_0 = CALLPRIVATE vba0(0xda4), v34b, vb7d_0, vb93(0xba2)

    Begin block 0xba2
    prev=[0xb7e], succ=[0xbc0]
    =================================
    0xba3: vba3(0x8) = CONST 
    0xba6: vba6 = SLOAD vba3(0x8)
    0xba9: vba9 = ADD vba1_0, vba6
    0xbad: SSTORE vba3(0x8), vba9
    0xbae: vbae(0x2) = CONST 
    0xbb0: vbb0 = SLOAD vbae(0x2)
    0xbb1: vbb1(0xbc0) = CONST 
    0xbb6: vbb6(0xffffffff) = CONST 
    0xbbb: vbbb(0xd88) = CONST 
    0xbbe: vbbe(0xd88) = AND vbbb(0xd88), vbb6(0xffffffff)
    0xbbf: vbbf_0 = CALLPRIVATE vbbe(0xd88), vbb0, vba9, vbb1(0xbc0)

    Begin block 0xbc0
    prev=[0xba2], succ=[0xbcb]
    =================================
    0xbc1: vbc1(0x5) = CONST 
    0xbc3: SSTORE vbc1(0x5), vbbf_0
    0xbc4: vbc4(0xbcb) = CONST 
    0xbc7: vbc7(0xdd6) = CONST 
    0xbca: CALLPRIVATE vbc7(0xdd6), vbc4(0xbcb)

    Begin block 0xbcb
    prev=[0xbc0], succ=[0xbfa]
    =================================
    0xbcc: vbcc(0x40) = CONST 
    0xbcf: vbcf = MLOAD vbcc(0x40)
    0xbd2: MSTORE vbcf, v34b
    0xbd4: vbd4 = MLOAD vbcc(0x40)
    0xbd5: vbd5(0x1) = CONST 
    0xbd7: vbd7(0xa0) = CONST 
    0xbd9: vbd9(0x2) = CONST 
    0xbdb: vbdb(0x10000000000000000000000000000000000000000) = EXP vbd9(0x2), vbd7(0xa0)
    0xbdc: vbdc(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbdb(0x10000000000000000000000000000000000000000), vbd5(0x1)
    0xbde: vbde = AND v348, vbdc(0xffffffffffffffffffffffffffffffffffffffff)
    0xbe0: vbe0 = CALLER 
    0xbe2: vbe2(0x0) = CONST 
    0xbe5: vbe5 = MLOAD vbe2(0x0)
    0xbe6: vbe6(0x20) = CONST 
    0xbe8: vbe8(0xe25) = CONST 
    0xbf0: MSTORE vbe2(0x0), vbe5
    0xbf4: vbf4 = SUB vbcf, vbd4
    0xbf5: vbf5(0x20) = CONST 
    0xbf7: vbf7 = ADD vbf5(0x20), vbf4
    0xbf9: LOG3 vbd4, vbf7, v42870(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vbe0, vbde
    0x4ede: v4ede(0xbfa) = CONST 
    0x4efe: JUMP v4ede(0xbfa)
    0x42870: v42870(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xbfa
    prev=[0xb51, 0xbcb], succ=[0xc05, 0xcb3]
    =================================
    0xbfc: vbfc(0x2) = CONST 
    0xbfe: vbfe = SLOAD vbfc(0x2)
    0xbff: vbff = EQ vbfe, v34b
    0xc00: vc00 = ISZERO vbff
    0xc01: vc01(0xcb3) = CONST 
    0xc04: JUMPI vc01(0xcb3), vc00

    Begin block 0xc05
    prev=[0xbfa], succ=[0xc11, 0xc12]
    =================================
    0xc05: vc05(0x2) = CONST 
    0xc07: vc07 = SLOAD vc05(0x2)
    0xc08: vc08 = ADDRESS 
    0xc09: vc09 = BALANCE vc08
    0xc0b: vc0b = ISZERO vc07
    0xc0c: vc0c = ISZERO vc0b
    0xc0d: vc0d(0xc12) = CONST 
    0xc10: JUMPI vc0d(0xc12), vc0c

    Begin block 0xc11
    prev=[0xc05], succ=[]
    =================================
    0xc11: THROW 

    Begin block 0xc12
    prev=[0xc05], succ=[0x1287d]
    =================================
    0xc13: vc13 = DIV vc09, vc07
    0xc14: vc14(0x5) = CONST 
    0xc18: SSTORE vc14(0x5), vc13
    0xc19: vc19(0xc30) = CONST 
    0xc1d: vc1d(0x64) = CONST 
    0xc20: vc20(0x1287d) = CONST 
    0xc24: vc24(0x66) = CONST 
    0xc26: vc26(0xffffffff) = CONST 
    0xc2b: vc2b(0xda4) = CONST 
    0xc2e: vc2e(0xda4) = AND vc2b(0xda4), vc26(0xffffffff)
    0xc2f: vc2f_0 = CALLPRIVATE vc2e(0xda4), vc24(0x66), vc13, vc20(0x1287d)

    Begin block 0x1287d
    prev=[0xc12], succ=[0xc30]
    =================================
    0x1287f: v1287f(0xffffffff) = CONST 
    0x12884: v12884(0xd88) = CONST 
    0x12887: v12887(0xd88) = AND v12884(0xd88), v1287f(0xffffffff)
    0x12888: v12888_0 = CALLPRIVATE v12887(0xd88), vc1d(0x64), vc2f_0, vc19(0xc30)

    Begin block 0xc30
    prev=[0x1287d], succ=[0xc45]
    =================================
    0xc31: vc31(0x5) = CONST 
    0xc33: SSTORE vc31(0x5), v12888_0
    0xc34: vc34(0x0) = CONST 
    0xc36: vc36(0x2) = CONST 
    0xc3a: SSTORE vc36(0x2), vc34(0x0)
    0xc3b: vc3b(0x8) = CONST 
    0xc3d: SSTORE vc3b(0x8), vc34(0x0)
    0xc3e: vc3e(0xc45) = CONST 
    0xc41: vc41(0xdd6) = CONST 
    0xc44: CALLPRIVATE vc41(0xdd6), vc3e(0xc45)

    Begin block 0xc45
    prev=[0xc30], succ=[0xca8, 0xcb1]
    =================================
    0xc46: vc46(0x40) = CONST 
    0xc49: vc49 = MLOAD vc46(0x40)
    0xc4c: MSTORE vc49, v34b
    0xc4e: vc4e = MLOAD vc46(0x40)
    0xc4f: vc4f(0x1) = CONST 
    0xc51: vc51(0xa0) = CONST 
    0xc53: vc53(0x2) = CONST 
    0xc55: vc55(0x10000000000000000000000000000000000000000) = EXP vc53(0x2), vc51(0xa0)
    0xc56: vc56(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc55(0x10000000000000000000000000000000000000000), vc4f(0x1)
    0xc58: vc58 = AND v348, vc56(0xffffffffffffffffffffffffffffffffffffffff)
    0xc5a: vc5a = CALLER 
    0xc5c: vc5c(0x0) = CONST 
    0xc5f: vc5f = MLOAD vc5c(0x0)
    0xc60: vc60(0x20) = CONST 
    0xc62: vc62(0xe25) = CONST 
    0xc6a: MSTORE vc5c(0x0), vc5f
    0xc6e: vc6e = SUB vc49, vc4e
    0xc6f: vc6f(0x20) = CONST 
    0xc71: vc71 = ADD vc6f(0x20), vc6e
    0xc73: LOG3 vc4e, vc71, v43c70(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vc5a, vc58
    0xc74: vc74(0x0) = CONST 
    0xc77: vc77 = SLOAD vc74(0x0)
    0xc78: vc78(0x40) = CONST 
    0xc7a: vc7a = MLOAD vc78(0x40)
    0xc7b: vc7b(0x1) = CONST 
    0xc7d: vc7d(0xa0) = CONST 
    0xc7f: vc7f(0x2) = CONST 
    0xc81: vc81(0x10000000000000000000000000000000000000000) = EXP vc7f(0x2), vc7d(0xa0)
    0xc82: vc82(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc81(0x10000000000000000000000000000000000000000), vc7b(0x1)
    0xc85: vc85 = AND vc77, vc82(0xffffffffffffffffffffffffffffffffffffffff)
    0xc87: vc87 = ADDRESS 
    0xc88: vc88 = BALANCE vc87
    0xc8b: vc8b = SUB vc88, vb40_0
    0xc8d: vc8d = ISZERO vc8b
    0xc8e: vc8e(0x8fc) = CONST 
    0xc91: vc91 = MUL vc8e(0x8fc), vc8d
    0xc9b: vc9b = CALL vc91, vc85, vc8b, vc7a, vc74(0x0), vc7a, vc74(0x0)
    0xca1: vca1 = ISZERO vc9b
    0xca3: vca3 = ISZERO vca1
    0xca4: vca4(0xcb1) = CONST 
    0xca7: JUMPI vca4(0xcb1), vca3
    0x43c70: v43c70(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0xca8
    prev=[0xc45], succ=[]
    =================================
    0xca8: vca8 = RETURNDATASIZE 
    0xca9: vca9(0x0) = CONST 
    0xcac: RETURNDATACOPY vca9(0x0), vca9(0x0), vca8
    0xcad: vcad = RETURNDATASIZE 
    0xcae: vcae(0x0) = CONST 
    0xcb0: REVERT vcae(0x0), vcad

    Begin block 0xcb1
    prev=[0xc45], succ=[0xcb3]
    =================================
    0x58de: v58de(0xcb3) = CONST 
    0x58fe: JUMP v58de(0xcb3)

    Begin block 0xcb3
    prev=[0xbfa, 0xcb1], succ=[0xcd7, 0xce0]
    =================================
    0xcb4: vcb4(0x40) = CONST 
    0xcb6: vcb6 = MLOAD vcb4(0x40)
    0xcb7: vcb7 = CALLER 
    0xcba: vcba = ISZERO vb40_0
    0xcbb: vcbb(0x8fc) = CONST 
    0xcbe: vcbe = MUL vcbb(0x8fc), vcba
    0xcc2: vcc2(0x0) = CONST 
    0xcca: vcca = CALL vcbe, vcb7, vb40_0, vcb6, vcc2(0x0), vcb6, vcc2(0x0)
    0xcd0: vcd0 = ISZERO vcca
    0xcd2: vcd2 = ISZERO vcd0
    0xcd3: vcd3(0xce0) = CONST 
    0xcd6: JUMPI vcd3(0xce0), vcd2

    Begin block 0xcd7
    prev=[0xcb3], succ=[]
    =================================
    0xcd7: vcd7 = RETURNDATASIZE 
    0xcd8: vcd8(0x0) = CONST 
    0xcdb: RETURNDATACOPY vcd8(0x0), vcd8(0x0), vcd7
    0xcdc: vcdc = RETURNDATASIZE 
    0xcdd: vcdd(0x0) = CONST 
    0xcdf: REVERT vcdd(0x0), vcdc

    Begin block 0xce0
    prev=[0xcb3], succ=[0xce2]
    =================================
    0x62de: v62de(0xce2) = CONST 
    0x62fe: JUMP v62de(0xce2)

}

function chartVolume(uint256)() public {
    Begin block 0x350
    prev=[], succ=[0x358, 0x35c]
    =================================
    0x351: v351 = CALLVALUE 
    0x353: v353 = ISZERO v351
    0x354: v354(0x35c) = CONST 
    0x357: JUMPI v354(0x35c), v353

    Begin block 0x358
    prev=[0x350], succ=[]
    =================================
    0x358: v358(0x0) = CONST 
    0x35b: REVERT v358(0x0), v358(0x0)

    Begin block 0x35c
    prev=[0x350], succ=[0xcee]
    =================================
    0x35e: v35e(0x1279e) = CONST 
    0x361: v361(0x4) = CONST 
    0x363: v363 = CALLDATALOAD v361(0x4)
    0x364: v364(0xcee) = CONST 
    0x367: JUMP v364(0xcee)

    Begin block 0xcee
    prev=[0x35c], succ=[0x1279e]
    =================================
    0xcef: vcef(0xa) = CONST 
    0xcf1: vcf1(0x20) = CONST 
    0xcf3: MSTORE vcf1(0x20), vcef(0xa)
    0xcf4: vcf4(0x0) = CONST 
    0xcf8: MSTORE vcf4(0x0), v363
    0xcf9: vcf9(0x40) = CONST 
    0xcfc: vcfc = SHA3 vcf4(0x0), vcf9(0x40)
    0xcfd: vcfd = SLOAD vcfc
    0xcff: JUMP v35e(0x1279e)

    Begin block 0x1279e
    prev=[0xcee], succ=[]
    =================================
    0x1279f: v1279f(0x40) = CONST 
    0x127a2: v127a2 = MLOAD v1279f(0x40)
    0x127a5: MSTORE v127a2, vcfd
    0x127a6: v127a6 = MLOAD v1279f(0x40)
    0x127aa: v127aa = SUB v127a2, v127a6
    0x127ab: v127ab(0x20) = CONST 
    0x127ad: v127ad = ADD v127ab(0x20), v127aa
    0x127af: RETURN v127a6, v127ad

}

function confirmOwner()() public {
    Begin block 0x368
    prev=[], succ=[0x370, 0x374]
    =================================
    0x369: v369 = CALLVALUE 
    0x36b: v36b = ISZERO v369
    0x36c: v36c(0x374) = CONST 
    0x36f: JUMPI v36c(0x374), v36b

    Begin block 0x370
    prev=[0x368], succ=[]
    =================================
    0x370: v370(0x0) = CONST 
    0x373: REVERT v370(0x0), v370(0x0)

    Begin block 0x374
    prev=[0x368], succ=[0xd00]
    =================================
    0x376: v376(0x127cf) = CONST 
    0x379: v379(0xd00) = CONST 
    0x37c: JUMP v379(0xd00)

    Begin block 0xd00
    prev=[0x374], succ=[0xd13, 0xd17]
    =================================
    0xd01: vd01(0x1) = CONST 
    0xd03: vd03 = SLOAD vd01(0x1)
    0xd04: vd04(0x1) = CONST 
    0xd06: vd06(0xa0) = CONST 
    0xd08: vd08(0x2) = CONST 
    0xd0a: vd0a(0x10000000000000000000000000000000000000000) = EXP vd08(0x2), vd06(0xa0)
    0xd0b: vd0b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd0a(0x10000000000000000000000000000000000000000), vd04(0x1)
    0xd0c: vd0c = AND vd0b(0xffffffffffffffffffffffffffffffffffffffff), vd03
    0xd0d: vd0d = CALLER 
    0xd0e: vd0e = EQ vd0d, vd0c
    0xd0f: vd0f(0xd17) = CONST 
    0xd12: JUMPI vd0f(0xd17), vd0e

    Begin block 0xd13
    prev=[0xd00], succ=[]
    =================================
    0xd13: vd13(0x0) = CONST 
    0xd16: REVERT vd13(0x0), vd13(0x0)

    Begin block 0xd17
    prev=[0xd00], succ=[0x127cf]
    =================================
    0xd18: vd18(0x1) = CONST 
    0xd1b: vd1b = SLOAD vd18(0x1)
    0xd1c: vd1c(0x0) = CONST 
    0xd1f: vd1f = SLOAD vd1c(0x0)
    0xd20: vd20(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xd35: vd35(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT vd20(0xffffffffffffffffffffffffffffffffffffffff)
    0xd38: vd38 = AND vd35(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vd1f
    0xd39: vd39(0x1) = CONST 
    0xd3b: vd3b(0xa0) = CONST 
    0xd3d: vd3d(0x2) = CONST 
    0xd3f: vd3f(0x10000000000000000000000000000000000000000) = EXP vd3d(0x2), vd3b(0xa0)
    0xd40: vd40(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd3f(0x10000000000000000000000000000000000000000), vd39(0x1)
    0xd42: vd42 = AND vd1b, vd40(0xffffffffffffffffffffffffffffffffffffffff)
    0xd43: vd43 = OR vd42, vd38
    0xd46: SSTORE vd1c(0x0), vd43
    0xd47: vd47 = AND vd35(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), vd1b
    0xd49: SSTORE vd18(0x1), vd47
    0xd4a: JUMP v376(0x127cf)

    Begin block 0x127cf
    prev=[0xd17], succ=[]
    =================================
    0x127d0: STOP 

}

function chartPrice(uint256)() public {
    Begin block 0x37d
    prev=[], succ=[0x385, 0x389]
    =================================
    0x37e: v37e = CALLVALUE 
    0x380: v380 = ISZERO v37e
    0x381: v381(0x389) = CONST 
    0x384: JUMPI v381(0x389), v380

    Begin block 0x385
    prev=[0x37d], succ=[]
    =================================
    0x385: v385(0x0) = CONST 
    0x388: REVERT v385(0x0), v385(0x0)

    Begin block 0x389
    prev=[0x37d], succ=[0xd4b]
    =================================
    0x38b: v38b(0x127f0) = CONST 
    0x38e: v38e(0x4) = CONST 
    0x390: v390 = CALLDATALOAD v38e(0x4)
    0x391: v391(0xd4b) = CONST 
    0x394: JUMP v391(0xd4b)

    Begin block 0xd4b
    prev=[0x389], succ=[0x127f0]
    =================================
    0xd4c: vd4c(0x9) = CONST 
    0xd4e: vd4e(0x20) = CONST 
    0xd50: MSTORE vd4e(0x20), vd4c(0x9)
    0xd51: vd51(0x0) = CONST 
    0xd55: MSTORE vd51(0x0), v390
    0xd56: vd56(0x40) = CONST 
    0xd59: vd59 = SHA3 vd51(0x0), vd56(0x40)
    0xd5a: vd5a = SLOAD vd59
    0xd5c: JUMP v38b(0x127f0)

    Begin block 0x127f0
    prev=[0xd4b], succ=[]
    =================================
    0x127f1: v127f1(0x40) = CONST 
    0x127f4: v127f4 = MLOAD v127f1(0x40)
    0x127f7: MSTORE v127f4, vd5a
    0x127f8: v127f8 = MLOAD v127f1(0x40)
    0x127fc: v127fc = SUB v127f4, v127f8
    0x127fd: v127fd(0x20) = CONST 
    0x127ff: v127ff = ADD v127fd(0x20), v127fc
    0x12801: RETURN v127f8, v127ff

}

function allowance(address,address)() public {
    Begin block 0x395
    prev=[], succ=[0x39d, 0x3a1]
    =================================
    0x396: v396 = CALLVALUE 
    0x398: v398 = ISZERO v396
    0x399: v399(0x3a1) = CONST 
    0x39c: JUMPI v399(0x3a1), v398

    Begin block 0x39d
    prev=[0x395], succ=[]
    =================================
    0x39d: v39d(0x0) = CONST 
    0x3a0: REVERT v39d(0x0), v39d(0x0)

    Begin block 0x3a1
    prev=[0x395], succ=[0xd5d]
    =================================
    0x3a3: v3a3(0x12821) = CONST 
    0x3a6: v3a6(0x1) = CONST 
    0x3a8: v3a8(0xa0) = CONST 
    0x3aa: v3aa(0x2) = CONST 
    0x3ac: v3ac(0x10000000000000000000000000000000000000000) = EXP v3aa(0x2), v3a8(0xa0)
    0x3ad: v3ad(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3ac(0x10000000000000000000000000000000000000000), v3a6(0x1)
    0x3ae: v3ae(0x4) = CONST 
    0x3b0: v3b0 = CALLDATALOAD v3ae(0x4)
    0x3b2: v3b2 = AND v3ad(0xffffffffffffffffffffffffffffffffffffffff), v3b0
    0x3b4: v3b4(0x24) = CONST 
    0x3b6: v3b6 = CALLDATALOAD v3b4(0x24)
    0x3b7: v3b7 = AND v3b6, v3ad(0xffffffffffffffffffffffffffffffffffffffff)
    0x3b8: v3b8(0xd5d) = CONST 
    0x3bb: JUMP v3b8(0xd5d)

    Begin block 0xd5d
    prev=[0x3a1], succ=[0x12821]
    =================================
    0xd5e: vd5e(0x1) = CONST 
    0xd60: vd60(0xa0) = CONST 
    0xd62: vd62(0x2) = CONST 
    0xd64: vd64(0x10000000000000000000000000000000000000000) = EXP vd62(0x2), vd60(0xa0)
    0xd65: vd65(0xffffffffffffffffffffffffffffffffffffffff) = SUB vd64(0x10000000000000000000000000000000000000000), vd5e(0x1)
    0xd68: vd68 = AND vd65(0xffffffffffffffffffffffffffffffffffffffff), v3b2
    0xd69: vd69(0x0) = CONST 
    0xd6d: MSTORE vd69(0x0), vd68
    0xd6e: vd6e(0x3) = CONST 
    0xd70: vd70(0x20) = CONST 
    0xd74: MSTORE vd70(0x20), vd6e(0x3)
    0xd75: vd75(0x40) = CONST 
    0xd79: vd79 = SHA3 vd69(0x0), vd75(0x40)
    0xd7d: vd7d = AND vd65(0xffffffffffffffffffffffffffffffffffffffff), v3b7
    0xd7f: MSTORE vd69(0x0), vd7d
    0xd83: MSTORE vd70(0x20), vd79
    0xd84: vd84 = SHA3 vd69(0x0), vd75(0x40)
    0xd85: vd85 = SLOAD vd84
    0xd87: JUMP v3a3(0x12821)

    Begin block 0x12821
    prev=[0xd5d], succ=[]
    =================================
    0x12822: v12822(0x40) = CONST 
    0x12825: v12825 = MLOAD v12822(0x40)
    0x12828: MSTORE v12825, vd85
    0x12829: v12829 = MLOAD v12822(0x40)
    0x1282d: v1282d = SUB v12825, v12829
    0x1282e: v1282e(0x20) = CONST 
    0x12830: v12830 = ADD v1282e(0x20), v1282d
    0x12832: RETURN v12829, v12830

}

function 0x3bc(v3bcarg0, v3bcarg1, v3bcarg2) private {
    Begin block 0x3bc
    prev=[], succ=[0x3ce, 0x3d2]
    =================================
    0x3bd: v3bd(0x0) = CONST 
    0x3c0: v3c0(0x0) = CONST 
    0x3c2: v3c2(0x6) = CONST 
    0x3c4: v3c4 = SLOAD v3c2(0x6)
    0x3c6: v3c6 = LT v3bcarg0, v3c4
    0x3c7: v3c7 = ISZERO v3c6
    0x3c8: v3c8 = ISZERO v3c7
    0x3c9: v3c9 = ISZERO v3c8
    0x3ca: v3ca(0x3d2) = CONST 
    0x3cd: JUMPI v3ca(0x3d2), v3c9

    Begin block 0x3ce
    prev=[0x3bc], succ=[]
    =================================
    0x3ce: v3ce(0x0) = CONST 
    0x3d1: REVERT v3ce(0x0), v3ce(0x0)

    Begin block 0x3d2
    prev=[0x3bc], succ=[0x3dd, 0x3e1]
    =================================
    0x3d3: v3d3(0x7) = CONST 
    0x3d5: v3d5 = SLOAD v3d3(0x7)
    0x3d7: v3d7 = GT v3bcarg0, v3d5
    0x3d8: v3d8 = ISZERO v3d7
    0x3d9: v3d9(0x3e1) = CONST 
    0x3dc: JUMPI v3d9(0x3e1), v3d8

    Begin block 0x3dd
    prev=[0x3d2], succ=[]
    =================================
    0x3dd: v3dd(0x0) = CONST 
    0x3e0: REVERT v3dd(0x0), v3dd(0x0)

    Begin block 0x3e1
    prev=[0x3d2], succ=[0x3f4, 0x3f5]
    =================================
    0x3e2: v3e2(0x5) = CONST 
    0x3e4: v3e4 = SLOAD v3e2(0x5)
    0x3e5: v3e5(0x8) = CONST 
    0x3e8: v3e8(0xa) = CONST 
    0x3ea: v3ea = MUL v3e8(0xa), v3e4
    0x3eb: v3eb = DIV v3ea, v3e5(0x8)
    0x3ee: v3ee = ISZERO v3eb
    0x3ef: v3ef = ISZERO v3ee
    0x3f0: v3f0(0x3f5) = CONST 
    0x3f3: JUMPI v3f0(0x3f5), v3ef

    Begin block 0x3f4
    prev=[0x3e1], succ=[]
    =================================
    0x3f4: THROW 

    Begin block 0x3f5
    prev=[0x3e1], succ=[0x401, 0x405]
    =================================
    0x3f6: v3f6 = DIV v3bcarg0, v3eb
    0x3f9: v3f9(0x0) = CONST 
    0x3fc: v3fc = GT v3f6, v3f9(0x0)
    0x3fd: v3fd(0x405) = CONST 
    0x400: JUMPI v3fd(0x405), v3fc

    Begin block 0x401
    prev=[0x3f5], succ=[]
    =================================
    0x401: v401(0x0) = CONST 
    0x404: REVERT v401(0x0), v401(0x0)

    Begin block 0x405
    prev=[0x3f5], succ=[0x427, 0x42b]
    =================================
    0x406: v406(0x1) = CONST 
    0x408: v408(0xa0) = CONST 
    0x40a: v40a(0x2) = CONST 
    0x40c: v40c(0x10000000000000000000000000000000000000000) = EXP v40a(0x2), v408(0xa0)
    0x40d: v40d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v40c(0x10000000000000000000000000000000000000000), v406(0x1)
    0x40f: v40f = AND v3bcarg1, v40d(0xffffffffffffffffffffffffffffffffffffffff)
    0x410: v410(0x0) = CONST 
    0x414: MSTORE v410(0x0), v40f
    0x415: v415(0x4) = CONST 
    0x417: v417(0x20) = CONST 
    0x419: MSTORE v417(0x20), v415(0x4)
    0x41a: v41a(0x40) = CONST 
    0x41d: v41d = SHA3 v410(0x0), v41a(0x40)
    0x41e: v41e = SLOAD v41d
    0x421: v421 = ADD v41e, v3f6
    0x422: v422 = GT v421, v41e
    0x423: v423(0x42b) = CONST 
    0x426: JUMPI v423(0x42b), v422

    Begin block 0x427
    prev=[0x405], succ=[]
    =================================
    0x427: v427(0x0) = CONST 
    0x42a: REVERT v427(0x0), v427(0x0)

    Begin block 0x42b
    prev=[0x405], succ=[0x462]
    =================================
    0x42c: v42c(0x2) = CONST 
    0x42f: v42f = SLOAD v42c(0x2)
    0x431: v431 = ADD v3f6, v42f
    0x433: SSTORE v42c(0x2), v431
    0x434: v434(0x1) = CONST 
    0x436: v436(0xa0) = CONST 
    0x438: v438(0x2) = CONST 
    0x43a: v43a(0x10000000000000000000000000000000000000000) = EXP v438(0x2), v436(0xa0)
    0x43b: v43b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v43a(0x10000000000000000000000000000000000000000), v434(0x1)
    0x43d: v43d = AND v3bcarg1, v43b(0xffffffffffffffffffffffffffffffffffffffff)
    0x43e: v43e(0x0) = CONST 
    0x442: MSTORE v43e(0x0), v43d
    0x443: v443(0x4) = CONST 
    0x445: v445(0x20) = CONST 
    0x447: MSTORE v445(0x20), v443(0x4)
    0x448: v448(0x40) = CONST 
    0x44b: v44b = SHA3 v43e(0x0), v448(0x40)
    0x44d: v44d = SLOAD v44b
    0x44f: v44f = ADD v3f6, v44d
    0x451: SSTORE v44b, v44f
    0x452: v452(0x462) = CONST 
    0x456: v456(0x64) = CONST 
    0x458: v458(0xffffffff) = CONST 
    0x45d: v45d(0xd88) = CONST 
    0x460: v460(0xd88) = AND v45d(0xd88), v458(0xffffffff)
    0x461: v461_0 = CALLPRIVATE v460(0xd88), v456(0x64), v3bcarg0, v452(0x462)

    Begin block 0x462
    prev=[0x42b], succ=[0x475]
    =================================
    0x465: v465(0x475) = CONST 
    0x469: v469(0x57) = CONST 
    0x46b: v46b(0xffffffff) = CONST 
    0x470: v470(0xda4) = CONST 
    0x473: v473(0xda4) = AND v470(0xda4), v46b(0xffffffff)
    0x474: v474_0 = CALLPRIVATE v473(0xda4), v469(0x57), v461_0, v465(0x475)

    Begin block 0x475
    prev=[0x462], succ=[0x493]
    =================================
    0x476: v476(0x8) = CONST 
    0x479: v479 = SLOAD v476(0x8)
    0x47c: v47c = ADD v474_0, v479
    0x480: SSTORE v476(0x8), v47c
    0x481: v481(0x2) = CONST 
    0x483: v483 = SLOAD v481(0x2)
    0x484: v484(0x493) = CONST 
    0x489: v489(0xffffffff) = CONST 
    0x48e: v48e(0xd88) = CONST 
    0x491: v491(0xd88) = AND v48e(0xd88), v489(0xffffffff)
    0x492: v492_0 = CALLPRIVATE v491(0xd88), v483, v47c, v484(0x493)

    Begin block 0x493
    prev=[0x475], succ=[0x4a8, 0x4a9]
    =================================
    0x494: v494(0x5) = CONST 
    0x498: SSTORE v494(0x5), v492_0
    0x499: v499(0x8) = CONST 
    0x49c: v49c(0xa) = CONST 
    0x49e: v49e = MUL v49c(0xa), v492_0
    0x49f: v49f = DIV v49e, v499(0x8)
    0x4a2: v4a2 = ISZERO v49f
    0x4a3: v4a3 = ISZERO v4a2
    0x4a4: v4a4(0x4a9) = CONST 
    0x4a7: JUMPI v4a4(0x4a9), v4a3

    Begin block 0x4a8
    prev=[0x493], succ=[]
    =================================
    0x4a8: THROW 

    Begin block 0x4a9
    prev=[0x493], succ=[0x4b5, 0x4b9]
    =================================
    0x4aa: v4aa = MOD v3bcarg0, v49f
    0x4ad: v4ad(0x0) = CONST 
    0x4b0: v4b0 = GT v4aa, v4ad(0x0)
    0x4b1: v4b1(0x4b9) = CONST 
    0x4b4: JUMPI v4b1(0x4b9), v4b0

    Begin block 0x4b5
    prev=[0x4a9], succ=[]
    =================================
    0x4b5: v4b5(0x0) = CONST 
    0x4b8: REVERT v4b5(0x0), v4b5(0x0)

    Begin block 0x4b9
    prev=[0x4a9], succ=[0x4c1]
    =================================
    0x4ba: v4ba(0x4c1) = CONST 
    0x4bd: v4bd(0xdd6) = CONST 
    0x4c0: CALLPRIVATE v4bd(0xdd6), v4ba(0x4c1)

    Begin block 0x4c1
    prev=[0x4b9], succ=[0x516]
    =================================
    0x4c2: v4c2(0x40) = CONST 
    0x4c5: v4c5 = MLOAD v4c2(0x40)
    0x4c8: MSTORE v4c5, v3f6
    0x4ca: v4ca = MLOAD v4c2(0x40)
    0x4cb: v4cb(0x1) = CONST 
    0x4cd: v4cd(0xa0) = CONST 
    0x4cf: v4cf(0x2) = CONST 
    0x4d1: v4d1(0x10000000000000000000000000000000000000000) = EXP v4cf(0x2), v4cd(0xa0)
    0x4d2: v4d2(0xffffffffffffffffffffffffffffffffffffffff) = SUB v4d1(0x10000000000000000000000000000000000000000), v4cb(0x1)
    0x4d4: v4d4 = AND v3bcarg1, v4d2(0xffffffffffffffffffffffffffffffffffffffff)
    0x4d6: v4d6 = ADDRESS 
    0x4d8: v4d8(0x0) = CONST 
    0x4db: v4db = MLOAD v4d8(0x0)
    0x4dc: v4dc(0x20) = CONST 
    0x4de: v4de(0xe25) = CONST 
    0x4e6: MSTORE v4d8(0x0), v4db
    0x4ea: v4ea = SUB v4c5, v4ca
    0x4eb: v4eb(0x20) = CONST 
    0x4ed: v4ed = ADD v4eb(0x20), v4ea
    0x4ef: LOG3 v4ca, v4ed, v3c470(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v4d6, v4d4
    0x4f0: v4f0(0x0) = CONST 
    0x4f3: v4f3 = SLOAD v4f0(0x0)
    0x4fa: v4fa(0x1) = CONST 
    0x4fc: v4fc(0xa0) = CONST 
    0x4fe: v4fe(0x2) = CONST 
    0x500: v500(0x10000000000000000000000000000000000000000) = EXP v4fe(0x2), v4fc(0xa0)
    0x501: v501(0xffffffffffffffffffffffffffffffffffffffff) = SUB v500(0x10000000000000000000000000000000000000000), v4fa(0x1)
    0x502: v502 = AND v501(0xffffffffffffffffffffffffffffffffffffffff), v4f3
    0x503: v503(0x8fc) = CONST 
    0x506: v506(0x516) = CONST 
    0x50a: v50a(0x6) = CONST 
    0x50c: v50c(0xffffffff) = CONST 
    0x511: v511(0xda4) = CONST 
    0x514: v514(0xda4) = AND v511(0xda4), v50c(0xffffffff)
    0x515: v515_0 = CALLPRIVATE v514(0xda4), v50a(0x6), v461_0, v506(0x516)
    0x3c470: v3c470(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x516
    prev=[0x4c1], succ=[0x535, 0x53e]
    =================================
    0x517: v517(0x40) = CONST 
    0x519: v519 = MLOAD v517(0x40)
    0x51b: v51b = ISZERO v515_0
    0x51e: v51e = MUL v503(0x8fc), v51b
    0x520: v520(0x0) = CONST 
    0x528: v528 = CALL v51e, v502, v515_0, v519, v520(0x0), v519, v520(0x0)
    0x52e: v52e = ISZERO v528
    0x530: v530 = ISZERO v52e
    0x531: v531(0x53e) = CONST 
    0x534: JUMPI v531(0x53e), v530

    Begin block 0x535
    prev=[0x516], succ=[]
    =================================
    0x535: v535 = RETURNDATASIZE 
    0x536: v536(0x0) = CONST 
    0x539: RETURNDATACOPY v536(0x0), v536(0x0), v535
    0x53a: v53a = RETURNDATASIZE 
    0x53b: v53b(0x0) = CONST 
    0x53d: REVERT v53b(0x0), v53a

    Begin block 0x53e
    prev=[0x516], succ=[0x56c, 0x575]
    =================================
    0x540: v540(0x40) = CONST 
    0x542: v542 = MLOAD v540(0x40)
    0x543: v543(0x1) = CONST 
    0x545: v545(0xa0) = CONST 
    0x547: v547(0x2) = CONST 
    0x549: v549(0x10000000000000000000000000000000000000000) = EXP v547(0x2), v545(0xa0)
    0x54a: v54a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v549(0x10000000000000000000000000000000000000000), v543(0x1)
    0x54c: v54c = AND v3bcarg1, v54a(0xffffffffffffffffffffffffffffffffffffffff)
    0x54f: v54f = ISZERO v4aa
    0x550: v550(0x8fc) = CONST 
    0x553: v553 = MUL v550(0x8fc), v54f
    0x557: v557(0x0) = CONST 
    0x55f: v55f = CALL v553, v54c, v4aa, v542, v557(0x0), v542, v557(0x0)
    0x565: v565 = ISZERO v55f
    0x567: v567 = ISZERO v565
    0x568: v568(0x575) = CONST 
    0x56b: JUMPI v568(0x575), v567

    Begin block 0x56c
    prev=[0x53e], succ=[]
    =================================
    0x56c: v56c = RETURNDATASIZE 
    0x56d: v56d(0x0) = CONST 
    0x570: RETURNDATACOPY v56d(0x0), v56d(0x0), v56c
    0x571: v571 = RETURNDATASIZE 
    0x572: v572(0x0) = CONST 
    0x574: REVERT v572(0x0), v571

    Begin block 0x575
    prev=[0x53e], succ=[]
    =================================
    0x57c: RETURNPRIVATE v3bcarg2

}

function 0xd88(vd88arg0, vd88arg1, vd88arg2) private {
    Begin block 0xd88
    prev=[], succ=[0xd95, 0xd96]
    =================================
    0xd89: vd89(0x0) = CONST 
    0xd8f: vd8f = ISZERO vd88arg0
    0xd90: vd90 = ISZERO vd8f
    0xd91: vd91(0xd96) = CONST 
    0xd94: JUMPI vd91(0xd96), vd90

    Begin block 0xd95
    prev=[0xd88], succ=[]
    =================================
    0xd95: THROW 

    Begin block 0xd96
    prev=[0xd88], succ=[0x128f0]
    =================================
    0xd97: vd97 = DIV vd88arg1, vd88arg0
    0x6cde: v6cde(0x128f0) = CONST 
    0x6cfe: JUMP v6cde(0x128f0)

    Begin block 0x128f0
    prev=[0xd96], succ=[]
    =================================
    0x128f6: RETURNPRIVATE vd88arg2, vd97

}

function 0xda4(vda4arg0, vda4arg1, vda4arg2) private {
    Begin block 0xda4
    prev=[], succ=[0xdaf, 0xdb7]
    =================================
    0xda5: vda5(0x0) = CONST 
    0xda9: vda9 = ISZERO vda4arg1
    0xdaa: vdaa = ISZERO vda9
    0xdab: vdab(0xdb7) = CONST 
    0xdae: JUMPI vdab(0xdb7), vdaa

    Begin block 0xdaf
    prev=[0xda4], succ=[0x128a8]
    =================================
    0xdaf: vdaf(0x0) = CONST 
    0xdb3: vdb3(0x128a8) = CONST 
    0xdb6: JUMP vdb3(0x128a8)

    Begin block 0x128a8
    prev=[0xdaf], succ=[]
    =================================
    0x128ae: RETURNPRIVATE vda4arg2, vdaf(0x0)

    Begin block 0xdb7
    prev=[0xda4], succ=[0xdc6, 0xdc7]
    =================================
    0xdbb: vdbb = MUL vda4arg0, vda4arg1
    0xdc0: vdc0 = ISZERO vda4arg1
    0xdc1: vdc1 = ISZERO vdc0
    0xdc2: vdc2(0xdc7) = CONST 
    0xdc5: JUMPI vdc2(0xdc7), vdc1

    Begin block 0xdc6
    prev=[0xdb7], succ=[]
    =================================
    0xdc6: THROW 

    Begin block 0xdc7
    prev=[0xdb7], succ=[0xdce, 0xdcf]
    =================================
    0xdc8: vdc8 = DIV vdbb, vda4arg1
    0xdc9: vdc9 = EQ vdc8, vda4arg0
    0xdca: vdca(0xdcf) = CONST 
    0xdcd: JUMPI vdca(0xdcf), vdc9

    Begin block 0xdce
    prev=[0xdc7], succ=[]
    =================================
    0xdce: THROW 

    Begin block 0xdcf
    prev=[0xdc7], succ=[]
    =================================
    0xdd5: RETURNPRIVATE vda4arg2, vdbb

}

function 0xdd6(vdd6arg0) private {
    Begin block 0xdd6
    prev=[], succ=[0xdea]
    =================================
    0xdd7: vdd7(0x0) = CONST 
    0xdd9: vdd9(0xdea) = CONST 
    0xddc: vddc = TIMESTAMP 
    0xddd: vddd(0x708) = CONST 
    0xde0: vde0(0xffffffff) = CONST 
    0xde5: vde5(0xd88) = CONST 
    0xde8: vde8(0xd88) = AND vde5(0xd88), vde0(0xffffffff)
    0xde9: vde9_0 = CALLPRIVATE vde8(0xd88), vddd(0x708), vddc, vdd9(0xdea)

    Begin block 0xdea
    prev=[0xdd6], succ=[0xdf7, 0x128ce]
    =================================
    0xded: vded(0xb) = CONST 
    0xdef: vdef = SLOAD vded(0xb)
    0xdf1: vdf1 = GT vde9_0, vdef
    0xdf2: vdf2 = ISZERO vdf1
    0xdf3: vdf3(0x128ce) = CONST 
    0xdf6: JUMPI vdf3(0x128ce), vdf2

    Begin block 0xdf7
    prev=[0xdea], succ=[0x12916]
    =================================
    0xdf7: vdf7(0xb) = CONST 
    0xdfb: SSTORE vdf7(0xb), vde9_0
    0xdfc: vdfc(0x5) = CONST 
    0xdfe: vdfe = SLOAD vdfc(0x5)
    0xdff: vdff(0x0) = CONST 
    0xe03: MSTORE vdff(0x0), vde9_0
    0xe04: ve04(0x9) = CONST 
    0xe06: ve06(0x20) = CONST 
    0xe0a: MSTORE ve06(0x20), ve04(0x9)
    0xe0b: ve0b(0x40) = CONST 
    0xe0f: ve0f = SHA3 vdff(0x0), ve0b(0x40)
    0xe13: SSTORE ve0f, vdfe
    0xe14: ve14(0x2) = CONST 
    0xe16: ve16 = SLOAD ve14(0x2)
    0xe18: ve18 = SLOAD vdf7(0xb)
    0xe1a: MSTORE vdff(0x0), ve18
    0xe1b: ve1b(0xa) = CONST 
    0xe1e: MSTORE ve06(0x20), ve1b(0xa)
    0xe1f: ve1f = SHA3 vdff(0x0), ve0b(0x40)
    0xe20: SSTORE ve1f, ve16
    0x76de: v76de(0x12916) = CONST 
    0x76fe: JUMP v76de(0x12916)

    Begin block 0x12916
    prev=[0xdf7], succ=[]
    =================================
    0x12918: RETURNPRIVATE vdd6arg0

    Begin block 0x128ce
    prev=[0xdea], succ=[]
    =================================
    0x128d0: RETURNPRIVATE vdd6arg0

}

function fallback()() public {
    Begin block 0xf0
    prev=[], succ=[0xf9, 0xfd]
    =================================
    0xf1: vf1(0x0) = CONST 
    0xf3: vf3 = CALLVALUE 
    0xf4: vf4 = GT vf3, vf1(0x0)
    0xf5: vf5(0xfd) = CONST 
    0xf8: JUMPI vf5(0xfd), vf4

    Begin block 0xf9
    prev=[0xf0], succ=[]
    =================================
    0xf9: vf9(0x0) = CONST 
    0xfc: REVERT vf9(0x0), vf9(0x0)

    Begin block 0xfd
    prev=[0xf0], succ=[0x108, 0x10c]
    =================================
    0xfe: vfe(0x6) = CONST 
    0x100: v100 = SLOAD vfe(0x6)
    0x101: v101 = CALLVALUE 
    0x102: v102 = LT v101, v100
    0x103: v103 = ISZERO v102
    0x104: v104(0x10c) = CONST 
    0x107: JUMPI v104(0x10c), v103

    Begin block 0x108
    prev=[0xfd], succ=[]
    =================================
    0x108: v108(0x0) = CONST 
    0x10b: REVERT v108(0x0), v108(0x0)

    Begin block 0x10c
    prev=[0xfd], succ=[0x117, 0x11b]
    =================================
    0x10d: v10d(0x7) = CONST 
    0x10f: v10f = SLOAD v10d(0x7)
    0x110: v110 = CALLVALUE 
    0x111: v111 = GT v110, v10f
    0x112: v112 = ISZERO v111
    0x113: v113(0x11b) = CONST 
    0x116: JUMPI v113(0x11b), v112

    Begin block 0x117
    prev=[0x10c], succ=[]
    =================================
    0x117: v117(0x0) = CONST 
    0x11a: REVERT v117(0x0), v117(0x0)

    Begin block 0x11b
    prev=[0x10c], succ=[0xee1c]
    =================================
    0x11c: v11c(0xee1c) = CONST 
    0x11f: v11f = CALLER 
    0x120: v120 = CALLVALUE 
    0x121: v121(0x3bc) = CONST 
    0x124: CALLPRIVATE v121(0x3bc), v120, v11f, v11c(0xee1c)

    Begin block 0xee1c
    prev=[0x11b], succ=[]
    =================================
    0xee1d: STOP 

}

