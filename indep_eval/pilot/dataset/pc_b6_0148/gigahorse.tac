// ---- Gigahorse recovered facts ----
// Contract: contract_0148
// Public functions (28):
//   allowance(address,address)  [0xdd62ed3e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   contribute(address)  [0x73e888fd]
//   decentralize()  [0x83357052]
//   decentralized()  [0x5b410881]
//   decimals()  [0x313ce567]
//   dividendOf(address)  [0x91b89fba]
//   dividends(address)  [0x68306e43]
//   fallback()  [0x00000000]
//   invest(address)  [0x3f9c793]
//   isOwner()  [0x8f32d59b]
//   lottery()  [0xba13a572]
//   name()  [0x6fdde03]
//   owner()  [0x8da5cb5b]
//   payout(address)  [0xb7e9c44]
//   profitPerShare()  [0x8650e92a]
//   renounceOwnership()  [0x715018a6]
//   stake(uint256)  [0xa694fc3a]
//   stakesOf(address)  [0x33b69c4c]
//   symbol()  [0x95d89b41]
//   totalStakes()  [0xbf9befb1]
//   totalSupply()  [0x18160ddd]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferOwnership(address)  [0xf2fde38b]
//   unstake(uint256)  [0x2e17de78]
//   withdrawDividends()  [0x2e92abdd]
// Storage (11 entries):
//   slot 0x0, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x0]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x3, bytes 0-19, width 20 bytes (address-sized)   [stor0x3_0_19]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x5]
//   slot 0x6, bytes 0-19, width 20 bytes (address-sized)   [stor0x6_0_19]
//   slot 0x6, bytes 20-20, width 1 byte (bool/uint8-sized)   [stor0x6_20_20]
//   slot 0x7, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x8, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x9, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// Access-guarded functions (2):
//   decentralize() guarded by stor0x6_0_19 [owner/access-guarded]
//   renounceOwnership() guarded by stor0x3_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x43b2c]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x3232c: v3232c(0x43b2c) = CONST 
    0x3234c: JUMPI v3232c(0x43b2c), v8

    Begin block 0xd
    prev=[0x0], succ=[0x3b, 0x109]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x31: v31(0x715018a6) = CONST 
    0x36: v36 = GT v31(0x715018a6), v2f
    0x37: v37(0x109) = CONST 
    0x3a: JUMPI v37(0x109), v36

    Begin block 0x3b
    prev=[0xd], succ=[0x46, 0xa7]
    =================================
    0x3c: v3c(0x95d89b41) = CONST 
    0x41: v41 = GT v3c(0x95d89b41), v2f
    0x42: v42(0xa7) = CONST 
    0x45: JUMPI v42(0xa7), v41

    Begin block 0x46
    prev=[0x3b], succ=[0x51, 0x81]
    =================================
    0x47: v47(0xba13a572) = CONST 
    0x4c: v4c = GT v47(0xba13a572), v2f
    0x4d: v4d(0x81) = CONST 
    0x50: JUMPI v4d(0x81), v4c

    Begin block 0x51
    prev=[0x46], succ=[0x5c, 0x52b2c]
    =================================
    0x52: v52(0xba13a572) = CONST 
    0x57: v57 = EQ v52(0xba13a572), v2f
    0x32d2c: v32d2c(0x52b2c) = CONST 
    0x32d4c: JUMPI v32d2c(0x52b2c), v57

    Begin block 0x5c
    prev=[0x51], succ=[0x67, 0x5352c]
    =================================
    0x5d: v5d(0xbf9befb1) = CONST 
    0x62: v62 = EQ v5d(0xbf9befb1), v2f
    0x3372c: v3372c(0x5352c) = CONST 
    0x3374c: JUMPI v3372c(0x5352c), v62

    Begin block 0x67
    prev=[0x5c], succ=[0x72, 0x53f2c]
    =================================
    0x68: v68(0xdd62ed3e) = CONST 
    0x6d: v6d = EQ v68(0xdd62ed3e), v2f
    0x3412c: v3412c(0x53f2c) = CONST 
    0x3414c: JUMPI v3412c(0x53f2c), v6d

    Begin block 0x72
    prev=[0x67], succ=[0x7d, 0x5492c]
    =================================
    0x73: v73(0xf2fde38b) = CONST 
    0x78: v78 = EQ v73(0xf2fde38b), v2f
    0x34b2c: v34b2c(0x5492c) = CONST 
    0x34b4c: JUMPI v34b2c(0x5492c), v78

    Begin block 0x7d
    prev=[0x72], succ=[]
    =================================
    0x7d: v7d(0x1b9) = CONST 
    0x80: JUMP v7d(0x1b9)

    Begin block 0x5492c
    prev=[0x72], succ=[]
    =================================
    0x5494c: v5494c(0x621) = CONST 
    0x5496c: CALLPRIVATE v5494c(0x621)

    Begin block 0x53f2c
    prev=[0x67], succ=[]
    =================================
    0x53f4c: v53f4c(0x5e6) = CONST 
    0x53f6c: CALLPRIVATE v53f4c(0x5e6)

    Begin block 0x5352c
    prev=[0x5c], succ=[]
    =================================
    0x5354c: v5354c(0x5d1) = CONST 
    0x5356c: CALLPRIVATE v5354c(0x5d1)

    Begin block 0x52b2c
    prev=[0x51], succ=[]
    =================================
    0x52b4c: v52b4c(0x5bc) = CONST 
    0x52b6c: CALLPRIVATE v52b4c(0x5bc)

    Begin block 0x81
    prev=[0x46], succ=[0x8d, 0x50d2c]
    =================================
    0x83: v83(0x95d89b41) = CONST 
    0x88: v88 = EQ v83(0x95d89b41), v2f
    0x3552c: v3552c(0x50d2c) = CONST 
    0x3554c: JUMPI v3552c(0x50d2c), v88

    Begin block 0x8d
    prev=[0x81], succ=[0x98, 0x5172c]
    =================================
    0x8e: v8e(0xa694fc3a) = CONST 
    0x93: v93 = EQ v8e(0xa694fc3a), v2f
    0x35f2c: v35f2c(0x5172c) = CONST 
    0x35f4c: JUMPI v35f2c(0x5172c), v93

    Begin block 0x98
    prev=[0x8d], succ=[0xa3, 0x5212c]
    =================================
    0x99: v99(0xa9059cbb) = CONST 
    0x9e: v9e = EQ v99(0xa9059cbb), v2f
    0x3692c: v3692c(0x5212c) = CONST 
    0x3694c: JUMPI v3692c(0x5212c), v9e

    Begin block 0xa3
    prev=[0x98], succ=[]
    =================================
    0xa3: va3(0x1b9) = CONST 
    0xa6: JUMP va3(0x1b9)

    Begin block 0x5212c
    prev=[0x98], succ=[]
    =================================
    0x5214c: v5214c(0x583) = CONST 
    0x5216c: CALLPRIVATE v5214c(0x583)

    Begin block 0x5172c
    prev=[0x8d], succ=[]
    =================================
    0x5174c: v5174c(0x559) = CONST 
    0x5176c: CALLPRIVATE v5174c(0x559)

    Begin block 0x50d2c
    prev=[0x81], succ=[]
    =================================
    0x50d4c: v50d4c(0x544) = CONST 
    0x50d6c: CALLPRIVATE v50d4c(0x544)

    Begin block 0xa7
    prev=[0x3b], succ=[0xb3, 0xe3]
    =================================
    0xa9: va9(0x8650e92a) = CONST 
    0xae: vae = GT va9(0x8650e92a), v2f
    0xaf: vaf(0xe3) = CONST 
    0xb2: JUMPI vaf(0xe3), vae

    Begin block 0xb3
    prev=[0xa7], succ=[0xbe, 0x4e52c]
    =================================
    0xb4: vb4(0x8650e92a) = CONST 
    0xb9: vb9 = EQ vb4(0x8650e92a), v2f
    0x3732c: v3732c(0x4e52c) = CONST 
    0x3734c: JUMPI v3732c(0x4e52c), vb9

    Begin block 0xbe
    prev=[0xb3], succ=[0xc9, 0x4ef2c]
    =================================
    0xbf: vbf(0x8da5cb5b) = CONST 
    0xc4: vc4 = EQ vbf(0x8da5cb5b), v2f
    0x37d2c: v37d2c(0x4ef2c) = CONST 
    0x37d4c: JUMPI v37d2c(0x4ef2c), vc4

    Begin block 0xc9
    prev=[0xbe], succ=[0xd4, 0x4f92c]
    =================================
    0xca: vca(0x8f32d59b) = CONST 
    0xcf: vcf = EQ vca(0x8f32d59b), v2f
    0x3872c: v3872c(0x4f92c) = CONST 
    0x3874c: JUMPI v3872c(0x4f92c), vcf

    Begin block 0xd4
    prev=[0xc9], succ=[0xdf, 0x5032c]
    =================================
    0xd5: vd5(0x91b89fba) = CONST 
    0xda: vda = EQ vd5(0x91b89fba), v2f
    0x3912c: v3912c(0x5032c) = CONST 
    0x3914c: JUMPI v3912c(0x5032c), vda

    Begin block 0xdf
    prev=[0xd4], succ=[]
    =================================
    0xdf: vdf(0x1b9) = CONST 
    0xe2: JUMP vdf(0x1b9)

    Begin block 0x5032c
    prev=[0xd4], succ=[]
    =================================
    0x5034c: v5034c(0x511) = CONST 
    0x5036c: CALLPRIVATE v5034c(0x511)

    Begin block 0x4f92c
    prev=[0xc9], succ=[]
    =================================
    0x4f94c: v4f94c(0x4fc) = CONST 
    0x4f96c: CALLPRIVATE v4f94c(0x4fc)

    Begin block 0x4ef2c
    prev=[0xbe], succ=[]
    =================================
    0x4ef4c: v4ef4c(0x4cb) = CONST 
    0x4ef6c: CALLPRIVATE v4ef4c(0x4cb)

    Begin block 0x4e52c
    prev=[0xb3], succ=[]
    =================================
    0x4e54c: v4e54c(0x4b6) = CONST 
    0x4e56c: CALLPRIVATE v4e54c(0x4b6)

    Begin block 0xe3
    prev=[0xa7], succ=[0xef, 0x4c72c]
    =================================
    0xe5: ve5(0x715018a6) = CONST 
    0xea: vea = EQ ve5(0x715018a6), v2f
    0x39b2c: v39b2c(0x4c72c) = CONST 
    0x39b4c: JUMPI v39b2c(0x4c72c), vea

    Begin block 0xef
    prev=[0xe3], succ=[0xfa, 0x4d12c]
    =================================
    0xf0: vf0(0x73e888fd) = CONST 
    0xf5: vf5 = EQ vf0(0x73e888fd), v2f
    0x3a52c: v3a52c(0x4d12c) = CONST 
    0x3a54c: JUMPI v3a52c(0x4d12c), vf5

    Begin block 0xfa
    prev=[0xef], succ=[0x105, 0x4db2c]
    =================================
    0xfb: vfb(0x83357052) = CONST 
    0x100: v100 = EQ vfb(0x83357052), v2f
    0x3af2c: v3af2c(0x4db2c) = CONST 
    0x3af4c: JUMPI v3af2c(0x4db2c), v100

    Begin block 0x105
    prev=[0xfa], succ=[]
    =================================
    0x105: v105(0x1b9) = CONST 
    0x108: JUMP v105(0x1b9)

    Begin block 0x4db2c
    prev=[0xfa], succ=[]
    =================================
    0x4db4c: v4db4c(0x4a1) = CONST 
    0x4db6c: CALLPRIVATE v4db4c(0x4a1)

    Begin block 0x4d12c
    prev=[0xef], succ=[]
    =================================
    0x4d14c: v4d14c(0x47b) = CONST 
    0x4d16c: CALLPRIVATE v4d14c(0x47b)

    Begin block 0x4c72c
    prev=[0xe3], succ=[]
    =================================
    0x4c74c: v4c74c(0x466) = CONST 
    0x4c76c: CALLPRIVATE v4c74c(0x466)

    Begin block 0x109
    prev=[0xd], succ=[0x115, 0x176]
    =================================
    0x10b: v10b(0x2e17de78) = CONST 
    0x110: v110 = GT v10b(0x2e17de78), v2f
    0x111: v111(0x176) = CONST 
    0x114: JUMPI v111(0x176), v110

    Begin block 0x115
    prev=[0x109], succ=[0x120, 0x150]
    =================================
    0x116: v116(0x33b69c4c) = CONST 
    0x11b: v11b = GT v116(0x33b69c4c), v2f
    0x11c: v11c(0x150) = CONST 
    0x11f: JUMPI v11c(0x150), v11b

    Begin block 0x120
    prev=[0x115], succ=[0x12b, 0x49f2c]
    =================================
    0x121: v121(0x33b69c4c) = CONST 
    0x126: v126 = EQ v121(0x33b69c4c), v2f
    0x3b92c: v3b92c(0x49f2c) = CONST 
    0x3b94c: JUMPI v3b92c(0x49f2c), v126

    Begin block 0x12b
    prev=[0x120], succ=[0x136, 0x4a92c]
    =================================
    0x12c: v12c(0x5b410881) = CONST 
    0x131: v131 = EQ v12c(0x5b410881), v2f
    0x3c32c: v3c32c(0x4a92c) = CONST 
    0x3c34c: JUMPI v3c32c(0x4a92c), v131

    Begin block 0x136
    prev=[0x12b], succ=[0x141, 0x4b32c]
    =================================
    0x137: v137(0x68306e43) = CONST 
    0x13c: v13c = EQ v137(0x68306e43), v2f
    0x3cd2c: v3cd2c(0x4b32c) = CONST 
    0x3cd4c: JUMPI v3cd2c(0x4b32c), v13c

    Begin block 0x141
    prev=[0x136], succ=[0x14c, 0x4bd2c]
    =================================
    0x142: v142(0x70a08231) = CONST 
    0x147: v147 = EQ v142(0x70a08231), v2f
    0x3d72c: v3d72c(0x4bd2c) = CONST 
    0x3d74c: JUMPI v3d72c(0x4bd2c), v147

    Begin block 0x14c
    prev=[0x141], succ=[]
    =================================
    0x14c: v14c(0x1b9) = CONST 
    0x14f: JUMP v14c(0x1b9)

    Begin block 0x4bd2c
    prev=[0x141], succ=[]
    =================================
    0x4bd4c: v4bd4c(0x433) = CONST 
    0x4bd6c: CALLPRIVATE v4bd4c(0x433)

    Begin block 0x4b32c
    prev=[0x136], succ=[]
    =================================
    0x4b34c: v4b34c(0x400) = CONST 
    0x4b36c: CALLPRIVATE v4b34c(0x400)

    Begin block 0x4a92c
    prev=[0x12b], succ=[]
    =================================
    0x4a94c: v4a94c(0x3eb) = CONST 
    0x4a96c: CALLPRIVATE v4a94c(0x3eb)

    Begin block 0x49f2c
    prev=[0x120], succ=[]
    =================================
    0x49f4c: v49f4c(0x3b8) = CONST 
    0x49f6c: CALLPRIVATE v49f4c(0x3b8)

    Begin block 0x150
    prev=[0x115], succ=[0x15c, 0x4812c]
    =================================
    0x152: v152(0x2e17de78) = CONST 
    0x157: v157 = EQ v152(0x2e17de78), v2f
    0x3e12c: v3e12c(0x4812c) = CONST 
    0x3e14c: JUMPI v3e12c(0x4812c), v157

    Begin block 0x15c
    prev=[0x150], succ=[0x167, 0x48b2c]
    =================================
    0x15d: v15d(0x2e92abdd) = CONST 
    0x162: v162 = EQ v15d(0x2e92abdd), v2f
    0x3eb2c: v3eb2c(0x48b2c) = CONST 
    0x3eb4c: JUMPI v3eb2c(0x48b2c), v162

    Begin block 0x167
    prev=[0x15c], succ=[0x172, 0x4952c]
    =================================
    0x168: v168(0x313ce567) = CONST 
    0x16d: v16d = EQ v168(0x313ce567), v2f
    0x3f52c: v3f52c(0x4952c) = CONST 
    0x3f54c: JUMPI v3f52c(0x4952c), v16d

    Begin block 0x172
    prev=[0x167], succ=[]
    =================================
    0x172: v172(0x1b9) = CONST 
    0x175: JUMP v172(0x1b9)

    Begin block 0x4952c
    prev=[0x167], succ=[]
    =================================
    0x4954c: v4954c(0x3a3) = CONST 
    0x4956c: CALLPRIVATE v4954c(0x3a3)

    Begin block 0x48b2c
    prev=[0x15c], succ=[]
    =================================
    0x48b4c: v48b4c(0x38e) = CONST 
    0x48b6c: CALLPRIVATE v48b4c(0x38e)

    Begin block 0x4812c
    prev=[0x150], succ=[]
    =================================
    0x4814c: v4814c(0x364) = CONST 
    0x4816c: CALLPRIVATE v4814c(0x364)

    Begin block 0x176
    prev=[0x109], succ=[0x182, 0x4452c]
    =================================
    0x178: v178(0x3f9c793) = CONST 
    0x17d: v17d = EQ v178(0x3f9c793), v2f
    0x3ff2c: v3ff2c(0x4452c) = CONST 
    0x3ff4c: JUMPI v3ff2c(0x4452c), v17d

    Begin block 0x182
    prev=[0x176], succ=[0x18d, 0x44f2c]
    =================================
    0x183: v183(0x6fdde03) = CONST 
    0x188: v188 = EQ v183(0x6fdde03), v2f
    0x4092c: v4092c(0x44f2c) = CONST 
    0x4094c: JUMPI v4092c(0x44f2c), v188

    Begin block 0x18d
    prev=[0x182], succ=[0x198, 0x4592c]
    =================================
    0x18e: v18e(0x95ea7b3) = CONST 
    0x193: v193 = EQ v18e(0x95ea7b3), v2f
    0x4132c: v4132c(0x4592c) = CONST 
    0x4134c: JUMPI v4132c(0x4592c), v193

    Begin block 0x198
    prev=[0x18d], succ=[0x1a3, 0x4632c]
    =================================
    0x199: v199(0xb7e9c44) = CONST 
    0x19e: v19e = EQ v199(0xb7e9c44), v2f
    0x41d2c: v41d2c(0x4632c) = CONST 
    0x41d4c: JUMPI v41d2c(0x4632c), v19e

    Begin block 0x1a3
    prev=[0x198], succ=[0x1ae, 0x46d2c]
    =================================
    0x1a4: v1a4(0x18160ddd) = CONST 
    0x1a9: v1a9 = EQ v1a4(0x18160ddd), v2f
    0x4272c: v4272c(0x46d2c) = CONST 
    0x4274c: JUMPI v4272c(0x46d2c), v1a9

    Begin block 0x1ae
    prev=[0x1a3], succ=[0x43b2c, 0x4772c]
    =================================
    0x1af: v1af(0x23b872dd) = CONST 
    0x1b4: v1b4 = EQ v1af(0x23b872dd), v2f
    0x4312c: v4312c(0x4772c) = CONST 
    0x4314c: JUMPI v4312c(0x4772c), v1b4

    Begin block 0x43b2c
    prev=[0x0, 0x1ae], succ=[]
    =================================
    0x43b4c: v43b4c(0x1b9) = CONST 
    0x43b6c: CALLPRIVATE v43b4c(0x1b9)

    Begin block 0x4772c
    prev=[0x1ae], succ=[]
    =================================
    0x4774c: v4774c(0x321) = CONST 
    0x4776c: CALLPRIVATE v4774c(0x321)

    Begin block 0x46d2c
    prev=[0x1a3], succ=[]
    =================================
    0x46d4c: v46d4c(0x30c) = CONST 
    0x46d6c: CALLPRIVATE v46d4c(0x30c)

    Begin block 0x4632c
    prev=[0x198], succ=[]
    =================================
    0x4634c: v4634c(0x2c7) = CONST 
    0x4636c: CALLPRIVATE v4634c(0x2c7)

    Begin block 0x4592c
    prev=[0x18d], succ=[]
    =================================
    0x4594c: v4594c(0x27a) = CONST 
    0x4596c: CALLPRIVATE v4594c(0x27a)

    Begin block 0x44f2c
    prev=[0x182], succ=[]
    =================================
    0x44f4c: v44f4c(0x1f0) = CONST 
    0x44f6c: CALLPRIVATE v44f4c(0x1f0)

    Begin block 0x4452c
    prev=[0x176], succ=[]
    =================================
    0x4454c: v4454c(0x1c8) = CONST 
    0x4456c: CALLPRIVATE v4454c(0x1c8)

}

function 0x1039(v1039arg0) private {
    Begin block 0x1039
    prev=[], succ=[]
    =================================
    0x103a: v103a(0x3) = CONST 
    0x103c: v103c = SLOAD v103a(0x3)
    0x103d: v103d(0x1) = CONST 
    0x103f: v103f(0xa0) = CONST 
    0x1041: v1041(0x2) = CONST 
    0x1043: v1043(0x10000000000000000000000000000000000000000) = EXP v1041(0x2), v103f(0xa0)
    0x1044: v1044(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1043(0x10000000000000000000000000000000000000000), v103d(0x1)
    0x1045: v1045 = AND v1044(0xffffffffffffffffffffffffffffffffffffffff), v103c
    0x1047: RETURNPRIVATE v1039arg0, v1045

}

function 0x1048(v1048arg0) private {
    Begin block 0x1048
    prev=[], succ=[0x1501]
    =================================
    0x1049: v1049(0x3) = CONST 
    0x104b: v104b = SLOAD v1049(0x3)
    0x104c: v104c(0x0) = CONST 
    0x104f: v104f(0x1) = CONST 
    0x1051: v1051(0xa0) = CONST 
    0x1053: v1053(0x2) = CONST 
    0x1055: v1055(0x10000000000000000000000000000000000000000) = EXP v1053(0x2), v1051(0xa0)
    0x1056: v1056(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1055(0x10000000000000000000000000000000000000000), v104f(0x1)
    0x1057: v1057 = AND v1056(0xffffffffffffffffffffffffffffffffffffffff), v104b
    0x1058: v1058(0x105f) = CONST 
    0x105b: v105b(0x1501) = CONST 
    0x105e: JUMP v105b(0x1501)

    Begin block 0x1501
    prev=[0x1048], succ=[0x105f]
    =================================
    0x1502: v1502 = CALLER 
    0x1504: JUMP v1058(0x105f)

    Begin block 0x105f
    prev=[0x1501], succ=[]
    =================================
    0x1060: v1060(0x1) = CONST 
    0x1062: v1062(0xa0) = CONST 
    0x1064: v1064(0x2) = CONST 
    0x1066: v1066(0x10000000000000000000000000000000000000000) = EXP v1064(0x2), v1062(0xa0)
    0x1067: v1067(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1066(0x10000000000000000000000000000000000000000), v1060(0x1)
    0x1068: v1068 = AND v1067(0xffffffffffffffffffffffffffffffffffffffff), v1502
    0x1069: v1069 = EQ v1068, v1057
    0x106d: RETURNPRIVATE v1048arg0, v1069

}

function 0x106e(v106earg0, v106earg1) private {
    Begin block 0x106e
    prev=[], succ=[]
    =================================
    0x106f: v106f(0x1) = CONST 
    0x1071: v1071(0xa0) = CONST 
    0x1073: v1073(0x2) = CONST 
    0x1075: v1075(0x10000000000000000000000000000000000000000) = EXP v1073(0x2), v1071(0xa0)
    0x1076: v1076(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1075(0x10000000000000000000000000000000000000000), v106f(0x1)
    0x1077: v1077 = AND v1076(0xffffffffffffffffffffffffffffffffffffffff), v106earg0
    0x1078: v1078(0x0) = CONST 
    0x107c: MSTORE v1078(0x0), v1077
    0x107d: v107d(0x9) = CONST 
    0x107f: v107f(0x20) = CONST 
    0x1083: MSTORE v107f(0x20), v107d(0x9)
    0x1084: v1084(0x40) = CONST 
    0x1088: v1088 = SHA3 v1078(0x0), v1084(0x40)
    0x1089: v1089 = SLOAD v1088
    0x108a: v108a(0x8) = CONST 
    0x108d: MSTORE v107f(0x20), v108a(0x8)
    0x1090: v1090 = SHA3 v1078(0x0), v1084(0x40)
    0x1091: v1091 = SLOAD v1090
    0x1092: v1092(0x7) = CONST 
    0x1096: MSTORE v107f(0x20), v1092(0x7)
    0x1098: v1098 = SHA3 v1078(0x0), v1084(0x40)
    0x1099: v1099 = SLOAD v1098
    0x109a: v109a(0x4) = CONST 
    0x109c: v109c = SLOAD v109a(0x4)
    0x109d: v109d(0x10000000000000000) = CONST 
    0x10a8: v10a8 = MUL v1099, v109c
    0x10ac: v10ac = SUB v10a8, v1091
    0x10ad: v10ad = DIV v10ac, v109d(0x10000000000000000)
    0x10ae: v10ae = ADD v10ad, v1089
    0x10b0: RETURNPRIVATE v106earg1, v10ae

}

function 0x115d(v115darg0, v115darg1, v115darg2) private {
    Begin block 0x115d
    prev=[], succ=[0x116a]
    =================================
    0x115e: v115e(0x0) = CONST 
    0x1160: v1160(0x116a) = CONST 
    0x1163: v1163 = CALLER 
    0x1166: v1166(0xad3) = CONST 
    0x1169: v1169_0 = CALLPRIVATE v1166(0xad3), v115darg0, v115darg1, v1163, v1160(0x116a)

    Begin block 0x116a
    prev=[0x115d], succ=[]
    =================================
    0x1170: RETURNPRIVATE v115darg2, v1169_0

}

function 0x11b1(v11b1arg0, v11b1arg1) private {
    Begin block 0x11b1
    prev=[], succ=[0x11b9]
    =================================
    0x11b2: v11b2(0x11b9) = CONST 
    0x11b5: v11b5(0x1048) = CONST 
    0x11b8: v11b8_0 = CALLPRIVATE v11b5(0x1048), v11b2(0x11b9)

    Begin block 0x11b9
    prev=[0x11b1], succ=[0x11c0, 0x120f]
    =================================
    0x11ba: v11ba = ISZERO v11b8_0
    0x11bb: v11bb = ISZERO v11ba
    0x11bc: v11bc(0x120f) = CONST 
    0x11bf: JUMPI v11bc(0x120f), v11bb

    Begin block 0x11c0
    prev=[0x11b9], succ=[]
    =================================
    0x11c0: v11c0(0x40) = CONST 
    0x11c3: v11c3 = MLOAD v11c0(0x40)
    0x11c4: v11c4(0xe5) = CONST 
    0x11c6: v11c6(0x2) = CONST 
    0x11c8: v11c8(0x2000000000000000000000000000000000000000000000000000000000) = EXP v11c6(0x2), v11c4(0xe5)
    0x11c9: v11c9(0x461bcd) = CONST 
    0x11cd: v11cd(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v11c9(0x461bcd), v11c8(0x2000000000000000000000000000000000000000000000000000000000)
    0x11cf: MSTORE v11c3, v11cd(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x11d0: v11d0(0x20) = CONST 
    0x11d2: v11d2(0x4) = CONST 
    0x11d5: v11d5 = ADD v11c3, v11d2(0x4)
    0x11d8: MSTORE v11d5, v11d0(0x20)
    0x11d9: v11d9(0x24) = CONST 
    0x11dc: v11dc = ADD v11c3, v11d9(0x24)
    0x11dd: MSTORE v11dc, v11d0(0x20)
    0x11de: v11de(0x4f776e61626c653a2063616c6c6572206973206e6f7420746865206f776e6572) = CONST 
    0x11ff: v11ff(0x44) = CONST 
    0x1202: v1202 = ADD v11c3, v11ff(0x44)
    0x1203: MSTORE v1202, v11de(0x4f776e61626c653a2063616c6c6572206973206e6f7420746865206f776e6572)
    0x1205: v1205 = MLOAD v11c0(0x40)
    0x1209: v1209 = SUB v11c3, v1205
    0x120a: v120a(0x64) = CONST 
    0x120c: v120c = ADD v120a(0x64), v1209
    0x120e: REVERT v1205, v120c

    Begin block 0x120f
    prev=[0x11b9], succ=[0x1505]
    =================================
    0x1210: v1210(0x190cf) = CONST 
    0x1214: v1214(0x1505) = CONST 
    0x1217: JUMP v1214(0x1505)

    Begin block 0x1505
    prev=[0x120f], succ=[0x1516, 0x154f]
    =================================
    0x1506: v1506(0x1) = CONST 
    0x1508: v1508(0xa0) = CONST 
    0x150a: v150a(0x2) = CONST 
    0x150c: v150c(0x10000000000000000000000000000000000000000) = EXP v150a(0x2), v1508(0xa0)
    0x150d: v150d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v150c(0x10000000000000000000000000000000000000000), v1506(0x1)
    0x150f: v150f = AND v11b1arg0, v150d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1510: v1510 = ISZERO v150f
    0x1511: v1511 = ISZERO v1510
    0x1512: v1512(0x154f) = CONST 
    0x1515: JUMPI v1512(0x154f), v1511

    Begin block 0x1516
    prev=[0x1505], succ=[]
    =================================
    0x1516: v1516(0x40) = CONST 
    0x1518: v1518 = MLOAD v1516(0x40)
    0x1519: v1519(0xe5) = CONST 
    0x151b: v151b(0x2) = CONST 
    0x151d: v151d(0x2000000000000000000000000000000000000000000000000000000000) = EXP v151b(0x2), v1519(0xe5)
    0x151e: v151e(0x461bcd) = CONST 
    0x1522: v1522(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v151e(0x461bcd), v151d(0x2000000000000000000000000000000000000000000000000000000000)
    0x1524: MSTORE v1518, v1522(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1525: v1525(0x4) = CONST 
    0x1527: v1527 = ADD v1525(0x4), v1518
    0x152a: v152a(0x20) = CONST 
    0x152c: v152c = ADD v152a(0x20), v1527
    0x152f: v152f = SUB v152c, v1527
    0x1531: MSTORE v1527, v152f
    0x1532: v1532(0x26) = CONST 
    0x1535: MSTORE v152c, v1532(0x26)
    0x1536: v1536(0x20) = CONST 
    0x1538: v1538 = ADD v1536(0x20), v152c
    0x153a: v153a(0x15f2) = CONST 
    0x153d: v153d(0x26) = CONST 
    0x1540: CODECOPY v1538, v153a(0x15f2), v153d(0x26)
    0x1541: v1541(0x40) = CONST 
    0x1543: v1543 = ADD v1541(0x40), v1538
    0x1547: v1547(0x40) = CONST 
    0x1549: v1549 = MLOAD v1547(0x40)
    0x154c: v154c = SUB v1543, v1549
    0x154e: REVERT v1549, v154c

    Begin block 0x154f
    prev=[0x1505], succ=[0x190cf]
    =================================
    0x1550: v1550(0x3) = CONST 
    0x1552: v1552 = SLOAD v1550(0x3)
    0x1553: v1553(0x40) = CONST 
    0x1555: v1555 = MLOAD v1553(0x40)
    0x1556: v1556(0x1) = CONST 
    0x1558: v1558(0xa0) = CONST 
    0x155a: v155a(0x2) = CONST 
    0x155c: v155c(0x10000000000000000000000000000000000000000) = EXP v155a(0x2), v1558(0xa0)
    0x155d: v155d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v155c(0x10000000000000000000000000000000000000000), v1556(0x1)
    0x1560: v1560 = AND v11b1arg0, v155d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1562: v1562 = AND v1552, v155d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1564: v1564(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0x1586: v1586(0x0) = CONST 
    0x1589: LOG3 v1555, v1586(0x0), v1564(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), v1562, v1560
    0x158a: v158a(0x3) = CONST 
    0x158d: v158d = SLOAD v158a(0x3)
    0x158e: v158e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15a3: v15a3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v158e(0xffffffffffffffffffffffffffffffffffffffff)
    0x15a4: v15a4 = AND v15a3(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v158d
    0x15a5: v15a5(0x1) = CONST 
    0x15a7: v15a7(0xa0) = CONST 
    0x15a9: v15a9(0x2) = CONST 
    0x15ab: v15ab(0x10000000000000000000000000000000000000000) = EXP v15a9(0x2), v15a7(0xa0)
    0x15ac: v15ac(0xffffffffffffffffffffffffffffffffffffffff) = SUB v15ab(0x10000000000000000000000000000000000000000), v15a5(0x1)
    0x15b0: v15b0 = AND v15ac(0xffffffffffffffffffffffffffffffffffffffff), v11b1arg0
    0x15b4: v15b4 = OR v15b0, v15a4
    0x15b6: SSTORE v158a(0x3), v15b4
    0x15b7: JUMP v1210(0x190cf)

    Begin block 0x190cf
    prev=[0x154f], succ=[]
    =================================
    0x190d1: RETURNPRIVATE v11b1arg1

}

function 0x12a7(v12a7arg0, v12a7arg1) private {
    Begin block 0x12a7
    prev=[], succ=[0x12e2]
    =================================
    0x12a8: v12a8(0x0) = CONST 
    0x12aa: v12aa(0x1) = CONST 
    0x12ac: v12ac(0x152d3a4abc1994100000) = CONST 
    0x12b7: v12b7(0x12e2) = CONST 
    0x12bb: v12bb(0x34f086f3b33b684000000) = CONST 
    0x12c7: v12c7 = MUL v12bb(0x34f086f3b33b684000000), v12a7arg0
    0x12c8: v12c8(0x1c0738dce6846558db66d45c0c2810000000000) = CONST 
    0x12dd: v12dd = ADD v12c8(0x1c0738dce6846558db66d45c0c2810000000000), v12c7
    0x12de: v12de(0x15b8) = CONST 
    0x12e1: v12e1_0 = CALLPRIVATE v12de(0x15b8), v12dd, v12b7(0x12e2)

    Begin block 0x12e2
    prev=[0x12a7], succ=[]
    =================================
    0x12e3: v12e3(0x2) = CONST 
    0x12e8: v12e8 = EXP v12e3(0x2), v12aa(0x1)
    0x12ea: v12ea = SUB v12e1_0, v12ac(0x152d3a4abc1994100000)
    0x12eb: v12eb = DIV v12ea, v12e8
    0x12f0: RETURNPRIVATE v12a7arg1, v12eb

}

function 0x12f1(v12f1arg0, v12f1arg1, v12f1arg2) private {
    Begin block 0x12f1
    prev=[], succ=[0x12fd, 0x190f1]
    =================================
    0x12f4: v12f4 = SUB v12f1arg1, v12f1arg0
    0x12f7: v12f7 = GT v12f4, v12f1arg1
    0x12f8: v12f8 = ISZERO v12f7
    0x12f9: v12f9(0x190f1) = CONST 
    0x12fc: JUMPI v12f9(0x190f1), v12f8

    Begin block 0x12fd
    prev=[0x12f1], succ=[]
    =================================
    0x12fd: THROW 

    Begin block 0x190f1
    prev=[0x12f1], succ=[]
    =================================
    0x190f6: RETURNPRIVATE v12f1arg2, v12f4

}

function 0x12fe(v12fearg0, v12fearg1, v12fearg2) private {
    Begin block 0x12fe
    prev=[], succ=[0x130a, 0x19116]
    =================================
    0x1301: v1301 = ADD v12fearg1, v12fearg0
    0x1304: v1304 = LT v1301, v12fearg1
    0x1305: v1305 = ISZERO v1304
    0x1306: v1306(0x19116) = CONST 
    0x1309: JUMPI v1306(0x19116), v1305

    Begin block 0x130a
    prev=[0x12fe], succ=[]
    =================================
    0x130a: THROW 

    Begin block 0x19116
    prev=[0x12fe], succ=[]
    =================================
    0x1911b: RETURNPRIVATE v12fearg2, v1301

}

function 0x130b(v130barg0, v130barg1) private {
    Begin block 0x130b
    prev=[], succ=[0x1316]
    =================================
    0x130c: v130c(0x0) = CONST 
    0x130e: v130e(0x1316) = CONST 
    0x1312: v1312(0x106e) = CONST 
    0x1315: v1315_0 = CALLPRIVATE v1312(0x106e), v130barg0, v130e(0x1316)

    Begin block 0x1316
    prev=[0x130b], succ=[0x1322, 0x1913b]
    =================================
    0x1319: v1319(0x0) = CONST 
    0x131c: v131c = GT v1315_0, v1319(0x0)
    0x131d: v131d = ISZERO v131c
    0x131e: v131e(0x1913b) = CONST 
    0x1321: JUMPI v131e(0x1913b), v131d

    Begin block 0x1322
    prev=[0x1316], succ=[0x1360, 0x1379]
    =================================
    0x1322: v1322(0x1) = CONST 
    0x1324: v1324(0xa0) = CONST 
    0x1326: v1326(0x2) = CONST 
    0x1328: v1328(0x10000000000000000000000000000000000000000) = EXP v1326(0x2), v1324(0xa0)
    0x1329: v1329(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1328(0x10000000000000000000000000000000000000000), v1322(0x1)
    0x132b: v132b = AND v130barg0, v1329(0xffffffffffffffffffffffffffffffffffffffff)
    0x132c: v132c(0x0) = CONST 
    0x1330: MSTORE v132c(0x0), v132b
    0x1331: v1331(0x9) = CONST 
    0x1333: v1333(0x20) = CONST 
    0x1337: MSTORE v1333(0x20), v1331(0x9)
    0x1338: v1338(0x40) = CONST 
    0x133c: v133c = SHA3 v132c(0x0), v1338(0x40)
    0x133d: v133d = SLOAD v133c
    0x133e: v133e(0x8) = CONST 
    0x1342: MSTORE v1333(0x20), v133e(0x8)
    0x1344: v1344 = SHA3 v132c(0x0), v1338(0x40)
    0x1346: v1346 = SLOAD v1344
    0x1349: v1349 = SUB v1315_0, v133d
    0x134a: v134a(0x10000000000000000) = CONST 
    0x1354: v1354 = MUL v134a(0x10000000000000000), v1349
    0x1355: v1355 = ADD v1354, v1346
    0x1357: SSTORE v1344, v1355
    0x135a: v135a = GT v133d, v132c(0x0)
    0x135b: v135b = ISZERO v135a
    0x135c: v135c(0x1379) = CONST 
    0x135f: JUMPI v135c(0x1379), v135b

    Begin block 0x1360
    prev=[0x1322], succ=[0x1379]
    =================================
    0x1360: v1360(0x1) = CONST 
    0x1362: v1362(0xa0) = CONST 
    0x1364: v1364(0x2) = CONST 
    0x1366: v1366(0x10000000000000000000000000000000000000000) = EXP v1364(0x2), v1362(0xa0)
    0x1367: v1367(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1366(0x10000000000000000000000000000000000000000), v1360(0x1)
    0x1369: v1369 = AND v130barg0, v1367(0xffffffffffffffffffffffffffffffffffffffff)
    0x136a: v136a(0x0) = CONST 
    0x136e: MSTORE v136a(0x0), v1369
    0x136f: v136f(0x9) = CONST 
    0x1371: v1371(0x20) = CONST 
    0x1373: MSTORE v1371(0x20), v136f(0x9)
    0x1374: v1374(0x40) = CONST 
    0x1377: v1377 = SHA3 v136a(0x0), v1374(0x40)
    0x1378: SSTORE v1377, v136a(0x0)
    0x86dc: v86dc(0x1379) = CONST 
    0x86fc: JUMP v86dc(0x1379)

    Begin block 0x1379
    prev=[0x1322, 0x1360], succ=[0x13a6, 0x13af]
    =================================
    0x137a: v137a(0x40) = CONST 
    0x137c: v137c = MLOAD v137a(0x40)
    0x137d: v137d(0x1) = CONST 
    0x137f: v137f(0xa0) = CONST 
    0x1381: v1381(0x2) = CONST 
    0x1383: v1383(0x10000000000000000000000000000000000000000) = EXP v1381(0x2), v137f(0xa0)
    0x1384: v1384(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1383(0x10000000000000000000000000000000000000000), v137d(0x1)
    0x1386: v1386 = AND v130barg0, v1384(0xffffffffffffffffffffffffffffffffffffffff)
    0x1389: v1389 = ISZERO v1315_0
    0x138a: v138a(0x8fc) = CONST 
    0x138d: v138d = MUL v138a(0x8fc), v1389
    0x1391: v1391(0x0) = CONST 
    0x1399: v1399 = CALL v138d, v1386, v1315_0, v137c, v1391(0x0), v137c, v1391(0x0)
    0x139f: v139f = ISZERO v1399
    0x13a1: v13a1 = ISZERO v139f
    0x13a2: v13a2(0x13af) = CONST 
    0x13a5: JUMPI v13a2(0x13af), v13a1

    Begin block 0x13a6
    prev=[0x1379], succ=[]
    =================================
    0x13a6: v13a6 = RETURNDATASIZE 
    0x13a7: v13a7(0x0) = CONST 
    0x13aa: RETURNDATACOPY v13a7(0x0), v13a7(0x0), v13a6
    0x13ab: v13ab = RETURNDATASIZE 
    0x13ac: v13ac(0x0) = CONST 
    0x13ae: REVERT v13ac(0x0), v13ab

    Begin block 0x13af
    prev=[0x1379], succ=[0x19183]
    =================================
    0x13b1: v13b1(0x40) = CONST 
    0x13b4: v13b4 = MLOAD v13b1(0x40)
    0x13b7: MSTORE v13b4, v1315_0
    0x13b9: v13b9 = MLOAD v13b1(0x40)
    0x13ba: v13ba(0x1) = CONST 
    0x13bc: v13bc(0xa0) = CONST 
    0x13be: v13be(0x2) = CONST 
    0x13c0: v13c0(0x10000000000000000000000000000000000000000) = EXP v13be(0x2), v13bc(0xa0)
    0x13c1: v13c1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13c0(0x10000000000000000000000000000000000000000), v13ba(0x1)
    0x13c3: v13c3 = AND v130barg0, v13c1(0xffffffffffffffffffffffffffffffffffffffff)
    0x13c5: v13c5(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364) = CONST 
    0x13ea: v13ea = SUB v13b4, v13b9
    0x13eb: v13eb(0x20) = CONST 
    0x13ed: v13ed = ADD v13eb(0x20), v13ea
    0x13ef: LOG2 v13b9, v13ed, v13c5(0x884edad9ce6fa2440d8a54cc123490eb96d2768479d49ff9c7366125a9424364), v13c3
    0x90dc: v90dc(0x19183) = CONST 
    0x90fc: JUMP v90dc(0x19183)

    Begin block 0x19183
    prev=[0x13af], succ=[]
    =================================
    0x19186: RETURNPRIVATE v130barg1

    Begin block 0x1913b
    prev=[0x1316], succ=[]
    =================================
    0x1913e: RETURNPRIVATE v130barg1

}

function 0x13f5(v13f5arg0, v13f5arg1, v13f5arg2, v13f5arg3) private {
    Begin block 0x13f5
    prev=[], succ=[0x1416, 0x1465]
    =================================
    0x13f6: v13f6(0x1) = CONST 
    0x13f8: v13f8(0xa0) = CONST 
    0x13fa: v13fa(0x2) = CONST 
    0x13fc: v13fc(0x10000000000000000000000000000000000000000) = EXP v13fa(0x2), v13f8(0xa0)
    0x13fd: v13fd(0xffffffffffffffffffffffffffffffffffffffff) = SUB v13fc(0x10000000000000000000000000000000000000000), v13f6(0x1)
    0x13ff: v13ff = AND v13f5arg2, v13fd(0xffffffffffffffffffffffffffffffffffffffff)
    0x1400: v1400(0x0) = CONST 
    0x1404: MSTORE v1400(0x0), v13ff
    0x1405: v1405(0x1) = CONST 
    0x1407: v1407(0x20) = CONST 
    0x1409: MSTORE v1407(0x20), v1405(0x1)
    0x140a: v140a(0x40) = CONST 
    0x140d: v140d = SHA3 v1400(0x0), v140a(0x40)
    0x140e: v140e = SLOAD v140d
    0x1410: v1410 = GT v13f5arg0, v140e
    0x1411: v1411 = ISZERO v1410
    0x1412: v1412(0x1465) = CONST 
    0x1415: JUMPI v1412(0x1465), v1411

    Begin block 0x1416
    prev=[0x13f5], succ=[]
    =================================
    0x1416: v1416(0x40) = CONST 
    0x1419: v1419 = MLOAD v1416(0x40)
    0x141a: v141a(0xe5) = CONST 
    0x141c: v141c(0x2) = CONST 
    0x141e: v141e(0x2000000000000000000000000000000000000000000000000000000000) = EXP v141c(0x2), v141a(0xe5)
    0x141f: v141f(0x461bcd) = CONST 
    0x1423: v1423(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v141f(0x461bcd), v141e(0x2000000000000000000000000000000000000000000000000000000000)
    0x1425: MSTORE v1419, v1423(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x1426: v1426(0x20) = CONST 
    0x1428: v1428(0x4) = CONST 
    0x142b: v142b = ADD v1419, v1428(0x4)
    0x142c: MSTORE v142b, v1426(0x20)
    0x142d: v142d(0x1d) = CONST 
    0x142f: v142f(0x24) = CONST 
    0x1432: v1432 = ADD v1419, v142f(0x24)
    0x1433: MSTORE v1432, v142d(0x1d)
    0x1434: v1434(0x64732d746f6b656e2d696e73756666696369656e742d62616c616e6365000000) = CONST 
    0x1455: v1455(0x44) = CONST 
    0x1458: v1458 = ADD v1419, v1455(0x44)
    0x1459: MSTORE v1458, v1434(0x64732d746f6b656e2d696e73756666696369656e742d62616c616e6365000000)
    0x145b: v145b = MLOAD v1416(0x40)
    0x145f: v145f = SUB v1419, v145b
    0x1460: v1460(0x64) = CONST 
    0x1462: v1462 = ADD v1460(0x64), v145f
    0x1464: REVERT v145b, v1462

    Begin block 0x1465
    prev=[0x13f5], succ=[0x1488]
    =================================
    0x1466: v1466(0x1) = CONST 
    0x1468: v1468(0xa0) = CONST 
    0x146a: v146a(0x2) = CONST 
    0x146c: v146c(0x10000000000000000000000000000000000000000) = EXP v146a(0x2), v1468(0xa0)
    0x146d: v146d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v146c(0x10000000000000000000000000000000000000000), v1466(0x1)
    0x146f: v146f = AND v13f5arg2, v146d(0xffffffffffffffffffffffffffffffffffffffff)
    0x1470: v1470(0x0) = CONST 
    0x1474: MSTORE v1470(0x0), v146f
    0x1475: v1475(0x1) = CONST 
    0x1477: v1477(0x20) = CONST 
    0x1479: MSTORE v1477(0x20), v1475(0x1)
    0x147a: v147a(0x40) = CONST 
    0x147d: v147d = SHA3 v1470(0x0), v147a(0x40)
    0x147e: v147e = SLOAD v147d
    0x147f: v147f(0x1488) = CONST 
    0x1484: v1484(0x12f1) = CONST 
    0x1487: v1487_0 = CALLPRIVATE v1484(0x12f1), v13f5arg0, v147e, v147f(0x1488)

    Begin block 0x1488
    prev=[0x1465], succ=[0x14b7]
    =================================
    0x1489: v1489(0x1) = CONST 
    0x148b: v148b(0xa0) = CONST 
    0x148d: v148d(0x2) = CONST 
    0x148f: v148f(0x10000000000000000000000000000000000000000) = EXP v148d(0x2), v148b(0xa0)
    0x1490: v1490(0xffffffffffffffffffffffffffffffffffffffff) = SUB v148f(0x10000000000000000000000000000000000000000), v1489(0x1)
    0x1493: v1493 = AND v13f5arg2, v1490(0xffffffffffffffffffffffffffffffffffffffff)
    0x1494: v1494(0x0) = CONST 
    0x1498: MSTORE v1494(0x0), v1493
    0x1499: v1499(0x1) = CONST 
    0x149b: v149b(0x20) = CONST 
    0x149d: MSTORE v149b(0x20), v1499(0x1)
    0x149e: v149e(0x40) = CONST 
    0x14a2: v14a2 = SHA3 v1494(0x0), v149e(0x40)
    0x14a6: SSTORE v14a2, v1487_0
    0x14a9: v14a9 = AND v13f5arg1, v1490(0xffffffffffffffffffffffffffffffffffffffff)
    0x14ab: MSTORE v1494(0x0), v14a9
    0x14ac: v14ac = SHA3 v1494(0x0), v149e(0x40)
    0x14ad: v14ad = SLOAD v14ac
    0x14ae: v14ae(0x14b7) = CONST 
    0x14b3: v14b3(0x12fe) = CONST 
    0x14b6: v14b6_0 = CALLPRIVATE v14b3(0x12fe), v13f5arg0, v14ad, v14ae(0x14b7)

    Begin block 0x14b7
    prev=[0x1488], succ=[]
    =================================
    0x14b8: v14b8(0x1) = CONST 
    0x14ba: v14ba(0xa0) = CONST 
    0x14bc: v14bc(0x2) = CONST 
    0x14be: v14be(0x10000000000000000000000000000000000000000) = EXP v14bc(0x2), v14ba(0xa0)
    0x14bf: v14bf(0xffffffffffffffffffffffffffffffffffffffff) = SUB v14be(0x10000000000000000000000000000000000000000), v14b8(0x1)
    0x14c2: v14c2 = AND v13f5arg1, v14bf(0xffffffffffffffffffffffffffffffffffffffff)
    0x14c3: v14c3(0x0) = CONST 
    0x14c7: MSTORE v14c3(0x0), v14c2
    0x14c8: v14c8(0x1) = CONST 
    0x14ca: v14ca(0x20) = CONST 
    0x14ce: MSTORE v14ca(0x20), v14c8(0x1)
    0x14cf: v14cf(0x40) = CONST 
    0x14d4: v14d4 = SHA3 v14c3(0x0), v14cf(0x40)
    0x14d8: SSTORE v14d4, v14b6_0
    0x14da: v14da = MLOAD v14cf(0x40)
    0x14dd: MSTORE v14da, v13f5arg0
    0x14df: v14df = MLOAD v14cf(0x40)
    0x14e4: v14e4 = AND v13f5arg2, v14bf(0xffffffffffffffffffffffffffffffffffffffff)
    0x14e6: v14e6(0x0) = CONST 
    0x14e9: v14e9 = MLOAD v14e6(0x0)
    0x14ea: v14ea(0x20) = CONST 
    0x14ec: v14ec(0x1618) = CONST 
    0x14f4: MSTORE v14e6(0x0), v14e9
    0x14f9: v14f9 = SUB v14da, v14df
    0x14fa: v14fa = ADD v14f9, v14ca(0x20)
    0x14fc: LOG3 v14df, v14fa, v5c14c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v14e4, v14c2
    0x1500: RETURNPRIVATE v13f5arg3
    0x5c14c: v5c14c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

}

function 0x15b8(v15b8arg0, v15b8arg1) private {
    Begin block 0x15b8
    prev=[], succ=[0x15c1]
    =================================
    0x15ba: v15ba(0x2) = CONST 
    0x15bc: v15bc(0x1) = CONST 
    0x15bf: v15bf = ADD v15b8arg0, v15bc(0x1)
    0x15c0: v15c0 = DIV v15bf, v15ba(0x2)
    0x9adc: v9adc(0x15c1) = CONST 
    0x9afc: JUMP v9adc(0x15c1)

    Begin block 0x15c1
    prev=[0x15b8, 0x15da], succ=[0x15ca, 0x15eb]
    =================================
    0x15c1_0x0: v15c1_0 = PHI v15c0, v15e4
    0x15c1_0x1: v15c1_1 = PHI v15c0, v15e4, v15b8arg0
    0x15c4: v15c4 = LT v15c1_0, v15c1_1
    0x15c5: v15c5 = ISZERO v15c4
    0x15c6: v15c6(0x15eb) = CONST 
    0x15c9: JUMPI v15c6(0x15eb), v15c5

    Begin block 0x15ca
    prev=[0x15c1], succ=[0x15d9, 0x15da]
    =================================
    0x15ca_0x0: v15ca_0 = PHI v15c0, v15e4
    0x15cd: v15cd(0x1) = CONST 
    0x15d3: v15d3 = ISZERO v15ca_0
    0x15d4: v15d4 = ISZERO v15d3
    0x15d5: v15d5(0x15da) = CONST 
    0x15d8: JUMPI v15d5(0x15da), v15d4

    Begin block 0x15d9
    prev=[0x15ca], succ=[]
    =================================
    0x15d9: THROW 

    Begin block 0x15da
    prev=[0x15ca], succ=[0x15c1]
    =================================
    0x15da_0x1: v15da_1 = PHI v15c0, v15e4
    0x15da_0x2: v15da_2 = PHI v15c0, v15e4
    0x15db: v15db(0x2) = CONST 
    0x15e0: v15e0 = EXP v15db(0x2), v15cd(0x1)
    0x15e2: v15e2 = DIV v15b8arg0, v15da_1
    0x15e3: v15e3 = ADD v15e2, v15da_2
    0x15e4: v15e4 = DIV v15e3, v15e0
    0x15e7: v15e7(0x15c1) = CONST 
    0x15ea: JUMP v15e7(0x15c1)

    Begin block 0x15eb
    prev=[0x15c1], succ=[]
    =================================
    0x15eb_0x1: v15eb_1 = PHI v15c0, v15e4, v15b8arg0
    0x15f0: RETURNPRIVATE v15b8arg1, v15eb_1

}

function fallback()() public {
    Begin block 0x1b9
    prev=[], succ=[0x1c1, 0x1c5]
    =================================
    0x1ba: v1ba = CALLVALUE 
    0x1bc: v1bc = ISZERO v1ba
    0x1bd: v1bd(0x1c5) = CONST 
    0x1c0: JUMPI v1bd(0x1c5), v1bc

    Begin block 0x1c1
    prev=[0x1b9], succ=[]
    =================================
    0x1c1: v1c1(0x0) = CONST 
    0x1c4: REVERT v1c1(0x0), v1c1(0x0)

    Begin block 0x1c5
    prev=[0x1b9], succ=[]
    =================================
    0x1c7: STOP 

}

function invest(address)() public {
    Begin block 0x1c8
    prev=[], succ=[0x1da, 0x1de]
    =================================
    0x1c9: v1c9(0x13618) = CONST 
    0x1cc: v1cc(0x4) = CONST 
    0x1cf: v1cf = CALLDATASIZE 
    0x1d0: v1d0 = SUB v1cf, v1cc(0x4)
    0x1d1: v1d1(0x20) = CONST 
    0x1d4: v1d4 = LT v1d0, v1d1(0x20)
    0x1d5: v1d5 = ISZERO v1d4
    0x1d6: v1d6(0x1de) = CONST 
    0x1d9: JUMPI v1d6(0x1de), v1d5

    Begin block 0x1da
    prev=[0x1c8], succ=[]
    =================================
    0x1da: v1da(0x0) = CONST 
    0x1dd: REVERT v1da(0x0), v1da(0x0)

    Begin block 0x1de
    prev=[0x1c8], succ=[0x654]
    =================================
    0x1e0: v1e0 = CALLDATALOAD v1cc(0x4)
    0x1e1: v1e1(0x1) = CONST 
    0x1e3: v1e3(0xa0) = CONST 
    0x1e5: v1e5(0x2) = CONST 
    0x1e7: v1e7(0x10000000000000000000000000000000000000000) = EXP v1e5(0x2), v1e3(0xa0)
    0x1e8: v1e8(0xffffffffffffffffffffffffffffffffffffffff) = SUB v1e7(0x10000000000000000000000000000000000000000), v1e1(0x1)
    0x1e9: v1e9 = AND v1e8(0xffffffffffffffffffffffffffffffffffffffff), v1e0
    0x1ea: v1ea(0x654) = CONST 
    0x1ed: JUMP v1ea(0x654)

    Begin block 0x654
    prev=[0x1de], succ=[0x1218]
    =================================
    0x655: v655(0x0) = CONST 
    0x657: v657(0x65e) = CONST 
    0x65a: v65a(0x1218) = CONST 
    0x65d: JUMP v65a(0x1218)

    Begin block 0x1218
    prev=[0x654], succ=[0x1272, 0x1276]
    =================================
    0x1219: v1219(0x6) = CONST 
    0x121b: v121b = SLOAD v1219(0x6)
    0x121c: v121c(0x40) = CONST 
    0x121f: v121f = MLOAD v121c(0x40)
    0x1220: v1220(0x99cdfd4d00000000000000000000000000000000000000000000000000000000) = CONST 
    0x1242: MSTORE v121f, v1220(0x99cdfd4d00000000000000000000000000000000000000000000000000000000)
    0x1244: v1244 = MLOAD v121c(0x40)
    0x1245: v1245(0x0) = CONST 
    0x1248: v1248(0x1) = CONST 
    0x124a: v124a(0xa0) = CONST 
    0x124c: v124c(0x2) = CONST 
    0x124e: v124e(0x10000000000000000000000000000000000000000) = EXP v124c(0x2), v124a(0xa0)
    0x124f: v124f(0xffffffffffffffffffffffffffffffffffffffff) = SUB v124e(0x10000000000000000000000000000000000000000), v1248(0x1)
    0x1250: v1250 = AND v124f(0xffffffffffffffffffffffffffffffffffffffff), v121b
    0x1252: v1252(0x99cdfd4d) = CONST 
    0x1258: v1258(0x4) = CONST 
    0x125c: v125c = ADD v121f, v1258(0x4)
    0x125e: v125e(0x20) = CONST 
    0x1265: v1265 = SUB v121f, v1244
    0x1266: v1266 = ADD v1265, v1258(0x4)
    0x126a: v126a = EXTCODESIZE v1250
    0x126b: v126b = ISZERO v126a
    0x126d: v126d = ISZERO v126b
    0x126e: v126e(0x1276) = CONST 
    0x1271: JUMPI v126e(0x1276), v126d

    Begin block 0x1272
    prev=[0x1218], succ=[]
    =================================
    0x1272: v1272(0x0) = CONST 
    0x1275: REVERT v1272(0x0), v1272(0x0)

    Begin block 0x1276
    prev=[0x1218], succ=[0x1281, 0x128a]
    =================================
    0x1278: v1278 = GAS 
    0x1279: v1279 = STATICCALL v1278, v1250, v1244, v1266, v1244, v125e(0x20)
    0x127a: v127a = ISZERO v1279
    0x127c: v127c = ISZERO v127a
    0x127d: v127d(0x128a) = CONST 
    0x1280: JUMPI v127d(0x128a), v127c

    Begin block 0x1281
    prev=[0x1276], succ=[]
    =================================
    0x1281: v1281 = RETURNDATASIZE 
    0x1282: v1282(0x0) = CONST 
    0x1285: RETURNDATACOPY v1282(0x0), v1282(0x0), v1281
    0x1286: v1286 = RETURNDATASIZE 
    0x1287: v1287(0x0) = CONST 
    0x1289: REVERT v1287(0x0), v1286

    Begin block 0x128a
    prev=[0x1276], succ=[0x129c, 0x12a0]
    =================================
    0x128f: v128f(0x40) = CONST 
    0x1291: v1291 = MLOAD v128f(0x40)
    0x1292: v1292 = RETURNDATASIZE 
    0x1293: v1293(0x20) = CONST 
    0x1296: v1296 = LT v1292, v1293(0x20)
    0x1297: v1297 = ISZERO v1296
    0x1298: v1298(0x12a0) = CONST 
    0x129b: JUMPI v1298(0x12a0), v1297

    Begin block 0x129c
    prev=[0x128a], succ=[]
    =================================
    0x129c: v129c(0x0) = CONST 
    0x129f: REVERT v129c(0x0), v129c(0x0)

    Begin block 0x12a0
    prev=[0x128a], succ=[0x65e]
    =================================
    0x12a2: v12a2 = MLOAD v1291
    0x12a6: JUMP v657(0x65e)

    Begin block 0x65e
    prev=[0x12a0], succ=[0x672, 0x6c1]
    =================================
    0x661: v661(0xa968163f0a57b400000) = CONST 
    0x66d: v66d = LT v12a2, v661(0xa968163f0a57b400000)
    0x66e: v66e(0x6c1) = CONST 
    0x671: JUMPI v66e(0x6c1), v66d

    Begin block 0x672
    prev=[0x65e], succ=[]
    =================================
    0x672: v672(0x40) = CONST 
    0x675: v675 = MLOAD v672(0x40)
    0x676: v676(0xe5) = CONST 
    0x678: v678(0x2) = CONST 
    0x67a: v67a(0x2000000000000000000000000000000000000000000000000000000000) = EXP v678(0x2), v676(0xe5)
    0x67b: v67b(0x461bcd) = CONST 
    0x67f: v67f(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v67b(0x461bcd), v67a(0x2000000000000000000000000000000000000000000000000000000000)
    0x681: MSTORE v675, v67f(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x682: v682(0x20) = CONST 
    0x684: v684(0x4) = CONST 
    0x687: v687 = ADD v675, v684(0x4)
    0x688: MSTORE v687, v682(0x20)
    0x689: v689(0xf) = CONST 
    0x68b: v68b(0x24) = CONST 
    0x68e: v68e = ADD v675, v68b(0x24)
    0x68f: MSTORE v68e, v689(0xf)
    0x690: v690(0x7072697a6520697320656e6f7567680000000000000000000000000000000000) = CONST 
    0x6b1: v6b1(0x44) = CONST 
    0x6b4: v6b4 = ADD v675, v6b1(0x44)
    0x6b5: MSTORE v6b4, v690(0x7072697a6520697320656e6f7567680000000000000000000000000000000000)
    0x6b7: v6b7 = MLOAD v672(0x40)
    0x6bb: v6bb = SUB v675, v6b7
    0x6bc: v6bc(0x64) = CONST 
    0x6be: v6be = ADD v6bc(0x64), v6bb
    0x6c0: REVERT v6b7, v6be

    Begin block 0x6c1
    prev=[0x65e], succ=[0x6ce, 0x6fd]
    =================================
    0x6c2: v6c2(0x0) = CONST 
    0x6c5: v6c5(0x5) = CONST 
    0x6c7: v6c7 = SLOAD v6c5(0x5)
    0x6c8: v6c8 = GT v6c7, v6c2(0x0)
    0x6c9: v6c9 = ISZERO v6c8
    0x6ca: v6ca(0x6fd) = CONST 
    0x6cd: JUMPI v6ca(0x6fd), v6c9

    Begin block 0x6ce
    prev=[0x6c1], succ=[0x6ee, 0x6ef]
    =================================
    0x6ce: v6ce(0x3e8) = CONST 
    0x6d1: v6d1 = CALLVALUE 
    0x6d2: v6d2(0x78) = CONST 
    0x6d4: v6d4 = MUL v6d2(0x78), v6d1
    0x6d5: v6d5 = DIV v6d4, v6ce(0x3e8)
    0x6d8: v6d8(0x5) = CONST 
    0x6da: v6da = SLOAD v6d8(0x5)
    0x6db: v6db(0x10000000000000000) = CONST 
    0x6e6: v6e6 = MUL v6d5, v6db(0x10000000000000000)
    0x6e8: v6e8 = ISZERO v6da
    0x6e9: v6e9 = ISZERO v6e8
    0x6ea: v6ea(0x6ef) = CONST 
    0x6ed: JUMPI v6ea(0x6ef), v6e9

    Begin block 0x6ee
    prev=[0x6ce], succ=[]
    =================================
    0x6ee: THROW 

    Begin block 0x6ef
    prev=[0x6ce], succ=[0x6fd]
    =================================
    0x6f0: v6f0(0x4) = CONST 
    0x6f3: v6f3 = SLOAD v6f0(0x4)
    0x6f7: v6f7 = DIV v6e6, v6da
    0x6fa: v6fa = ADD v6f3, v6f7
    0x6fc: SSTORE v6f0(0x4), v6fa
    0x40dc: v40dc(0x6fd) = CONST 
    0x40fc: JUMP v40dc(0x6fd)

    Begin block 0x6fd
    prev=[0x6c1, 0x6ef], succ=[0x730, 0x739]
    =================================
    0x6fd_0x0: v6fd_0 = PHI v6c2(0x0), v6d5
    0x6fe: v6fe(0x6) = CONST 
    0x700: v700 = SLOAD v6fe(0x6)
    0x701: v701(0x40) = CONST 
    0x703: v703 = MLOAD v701(0x40)
    0x704: v704(0x1) = CONST 
    0x706: v706(0xa0) = CONST 
    0x708: v708(0x2) = CONST 
    0x70a: v70a(0x10000000000000000000000000000000000000000) = EXP v708(0x2), v706(0xa0)
    0x70b: v70b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v70a(0x10000000000000000000000000000000000000000), v704(0x1)
    0x70e: v70e = AND v700, v70b(0xffffffffffffffffffffffffffffffffffffffff)
    0x710: v710 = CALLVALUE 
    0x713: v713 = SUB v710, v6fd_0
    0x715: v715 = ISZERO v713
    0x716: v716(0x8fc) = CONST 
    0x719: v719 = MUL v716(0x8fc), v715
    0x71b: v71b(0x0) = CONST 
    0x723: v723 = CALL v719, v70e, v713, v703, v71b(0x0), v703, v71b(0x0)
    0x729: v729 = ISZERO v723
    0x72b: v72b = ISZERO v729
    0x72c: v72c(0x739) = CONST 
    0x72f: JUMPI v72c(0x739), v72b

    Begin block 0x730
    prev=[0x6fd], succ=[]
    =================================
    0x730: v730 = RETURNDATASIZE 
    0x731: v731(0x0) = CONST 
    0x734: RETURNDATACOPY v731(0x0), v731(0x0), v730
    0x735: v735 = RETURNDATASIZE 
    0x736: v736(0x0) = CONST 
    0x738: REVERT v736(0x0), v735

    Begin block 0x739
    prev=[0x6fd], succ=[0x745]
    =================================
    0x73b: v73b(0x0) = CONST 
    0x73d: v73d(0x745) = CONST 
    0x741: v741(0x12a7) = CONST 
    0x744: v744_0 = CALLPRIVATE v741(0x12a7), v12a2, v73d(0x745)

    Begin block 0x745
    prev=[0x739], succ=[0x754]
    =================================
    0x748: v748(0x0) = CONST 
    0x74a: v74a(0x754) = CONST 
    0x74d: v74d = CALLVALUE 
    0x74f: v74f = ADD v12a2, v74d
    0x750: v750(0x12a7) = CONST 
    0x753: v753_0 = CALLPRIVATE v750(0x12a7), v74f, v74a(0x754)

    Begin block 0x754
    prev=[0x745], succ=[0x775, 0x783]
    =================================
    0x757: v757(0xe8d4a51000) = CONST 
    0x75f: v75f = SUB v753_0, v744_0
    0x760: v760 = DIV v75f, v757(0xe8d4a51000)
    0x761: v761(0x0) = CONST 
    0x763: v763(0x1) = CONST 
    0x765: v765(0xa0) = CONST 
    0x767: v767(0x2) = CONST 
    0x769: v769(0x10000000000000000000000000000000000000000) = EXP v767(0x2), v765(0xa0)
    0x76a: v76a(0xffffffffffffffffffffffffffffffffffffffff) = SUB v769(0x10000000000000000000000000000000000000000), v763(0x1)
    0x76c: v76c = AND v1e9, v76a(0xffffffffffffffffffffffffffffffffffffffff)
    0x76d: v76d = ISZERO v76c
    0x76f: v76f = ISZERO v76d
    0x771: v771(0x783) = CONST 
    0x774: JUMPI v771(0x783), v76d

    Begin block 0x775
    prev=[0x754], succ=[0x783]
    =================================
    0x776: v776(0x1) = CONST 
    0x778: v778(0xa0) = CONST 
    0x77a: v77a(0x2) = CONST 
    0x77c: v77c(0x10000000000000000000000000000000000000000) = EXP v77a(0x2), v778(0xa0)
    0x77d: v77d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v77c(0x10000000000000000000000000000000000000000), v776(0x1)
    0x77f: v77f = AND v1e9, v77d(0xffffffffffffffffffffffffffffffffffffffff)
    0x780: v780 = CALLER 
    0x781: v781 = EQ v780, v77f
    0x782: v782 = ISZERO v781
    0x4adc: v4adc(0x783) = CONST 
    0x4afc: JUMP v4adc(0x783)

    Begin block 0x783
    prev=[0x754, 0x775], succ=[0x789, 0x8a3]
    =================================
    0x783_0x0: v783_0 = PHI v76f, v782
    0x784: v784 = ISZERO v783_0
    0x785: v785(0x8a3) = CONST 
    0x788: JUMPI v785(0x8a3), v784

    Begin block 0x789
    prev=[0x783], succ=[0x8a3]
    =================================
    0x789: v789(0x14) = CONST 
    0x78c: v78c(0x1) = CONST 
    0x78e: v78e(0xa0) = CONST 
    0x790: v790(0x2) = CONST 
    0x792: v792(0x10000000000000000000000000000000000000000) = EXP v790(0x2), v78e(0xa0)
    0x793: v793(0xffffffffffffffffffffffffffffffffffffffff) = SUB v792(0x10000000000000000000000000000000000000000), v78c(0x1)
    0x795: v795 = AND v1e9, v793(0xffffffffffffffffffffffffffffffffffffffff)
    0x796: v796(0x0) = CONST 
    0x79a: MSTORE v796(0x0), v795
    0x79b: v79b(0x7) = CONST 
    0x79d: v79d(0x20) = CONST 
    0x7a1: MSTORE v79d(0x20), v79b(0x7)
    0x7a2: v7a2(0x40) = CONST 
    0x7a6: v7a6 = SHA3 v796(0x0), v7a2(0x40)
    0x7a8: v7a8 = SLOAD v7a6
    0x7ac: v7ac = DIV v760, v789(0x14)
    0x7af: v7af = ADD v7ac, v7a8
    0x7b2: SSTORE v7a6, v7af
    0x7b3: v7b3(0x4) = CONST 
    0x7b5: v7b5 = SLOAD v7b3(0x4)
    0x7b6: v7b6(0x8) = CONST 
    0x7b9: MSTORE v79d(0x20), v7b6(0x8)
    0x7bc: v7bc = SHA3 v796(0x0), v7a2(0x40)
    0x7be: v7be = SLOAD v7bc
    0x7c1: v7c1 = MUL v7ac, v7b5
    0x7c5: v7c5 = ADD v7c1, v7be
    0x7c7: SSTORE v7bc, v7c5
    0x7c9: v7c9 = MLOAD v7a2(0x40)
    0x7cc: MSTORE v7c9, v796(0x0)
    0x7ce: v7ce = ADD v7c9, v79d(0x20)
    0x7d1: MSTORE v7ce, v7ac
    0x7d2: v7d2 = CALLER 
    0x7d5: v7d5 = ADD v7a2(0x40), v7c9
    0x7d6: MSTORE v7d5, v7d2
    0x7d8: v7d8 = MLOAD v7a2(0x40)
    0x7dd: v7dd(0xa9608ebe3ce4aa0c633e40e88c837a5c35701fd72d36b3afc96057d08828d19) = CONST 
    0x801: v801 = SUB v7c9, v7d8
    0x802: v802(0x60) = CONST 
    0x804: v804 = ADD v802(0x60), v801
    0x806: LOG2 v7d8, v804, v7dd(0xa9608ebe3ce4aa0c633e40e88c837a5c35701fd72d36b3afc96057d08828d19), v795
    0x807: v807(0x40) = CONST 
    0x80a: v80a = MLOAD v807(0x40)
    0x80d: MSTORE v80a, v7ac
    0x80f: v80f = MLOAD v807(0x40)
    0x810: v810(0x1) = CONST 
    0x812: v812(0xa0) = CONST 
    0x814: v814(0x2) = CONST 
    0x816: v816(0x10000000000000000000000000000000000000000) = EXP v814(0x2), v812(0xa0)
    0x817: v817(0xffffffffffffffffffffffffffffffffffffffff) = SUB v816(0x10000000000000000000000000000000000000000), v810(0x1)
    0x819: v819 = AND v1e9, v817(0xffffffffffffffffffffffffffffffffffffffff)
    0x81b: v81b(0x0) = CONST 
    0x81e: v81e(0x0) = CONST 
    0x821: v821 = MLOAD v81e(0x0)
    0x822: v822(0x20) = CONST 
    0x824: v824(0x1618) = CONST 
    0x82c: MSTORE v81e(0x0), v821
    0x830: v830 = SUB v80a, v80f
    0x831: v831(0x20) = CONST 
    0x833: v833 = ADD v831(0x20), v830
    0x835: LOG3 v80f, v833, v55d4c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v81b(0x0), v819
    0x836: v836(0x40) = CONST 
    0x839: v839 = MLOAD v836(0x40)
    0x83c: MSTORE v839, v7ac
    0x83e: v83e = MLOAD v836(0x40)
    0x83f: v83f = ADDRESS 
    0x841: v841(0x1) = CONST 
    0x843: v843(0xa0) = CONST 
    0x845: v845(0x2) = CONST 
    0x847: v847(0x10000000000000000000000000000000000000000) = EXP v845(0x2), v843(0xa0)
    0x848: v848(0xffffffffffffffffffffffffffffffffffffffff) = SUB v847(0x10000000000000000000000000000000000000000), v841(0x1)
    0x84a: v84a = AND v1e9, v848(0xffffffffffffffffffffffffffffffffffffffff)
    0x84c: v84c(0x0) = CONST 
    0x84f: v84f = MLOAD v84c(0x0)
    0x850: v850(0x20) = CONST 
    0x852: v852(0x1618) = CONST 
    0x85a: MSTORE v84c(0x0), v84f
    0x85e: v85e = SUB v839, v83e
    0x85f: v85f(0x20) = CONST 
    0x861: v861 = ADD v85f(0x20), v85e
    0x863: LOG3 v83e, v861, v5714c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v84a, v83f
    0x864: v864(0x40) = CONST 
    0x867: v867 = MLOAD v864(0x40)
    0x86a: MSTORE v867, v7ac
    0x86c: v86c = MLOAD v864(0x40)
    0x86d: v86d(0x1) = CONST 
    0x86f: v86f(0xa0) = CONST 
    0x871: v871(0x2) = CONST 
    0x873: v873(0x10000000000000000000000000000000000000000) = EXP v871(0x2), v86f(0xa0)
    0x874: v874(0xffffffffffffffffffffffffffffffffffffffff) = SUB v873(0x10000000000000000000000000000000000000000), v86d(0x1)
    0x876: v876 = AND v1e9, v874(0xffffffffffffffffffffffffffffffffffffffff)
    0x878: v878(0xebedb8b3c678666e7f36970bc8f57abf6d8fa2e828c0da91ea5b75bf68ed101a) = CONST 
    0x89d: v89d = SUB v867, v86c
    0x89e: v89e(0x20) = CONST 
    0x8a0: v8a0 = ADD v89e(0x20), v89d
    0x8a2: LOG2 v86c, v8a0, v878(0xebedb8b3c678666e7f36970bc8f57abf6d8fa2e828c0da91ea5b75bf68ed101a), v876
    0x54dc: v54dc(0x8a3) = CONST 
    0x54fc: JUMP v54dc(0x8a3)
    0x55d4c: v55d4c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x5714c: v5714c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x8a3
    prev=[0x783, 0x789], succ=[0x8ba, 0x909]
    =================================
    0x8a3_0x0: v8a3_0 = PHI v761(0x0), v7ac
    0x8a4: v8a4(0x0) = CONST 
    0x8a6: v8a6 = SLOAD v8a4(0x0)
    0x8a9: v8a9 = ADD v760, v8a3_0
    0x8ab: v8ab(0x746a528800) = CONST 
    0x8b3: v8b3 = ADD v8a9, v8a6
    0x8b4: v8b4 = GT v8b3, v8ab(0x746a528800)
    0x8b5: v8b5 = ISZERO v8b4
    0x8b6: v8b6(0x909) = CONST 
    0x8b9: JUMPI v8b6(0x909), v8b5

    Begin block 0x8ba
    prev=[0x8a3], succ=[]
    =================================
    0x8ba: v8ba(0x40) = CONST 
    0x8bd: v8bd = MLOAD v8ba(0x40)
    0x8be: v8be(0xe5) = CONST 
    0x8c0: v8c0(0x2) = CONST 
    0x8c2: v8c2(0x2000000000000000000000000000000000000000000000000000000000) = EXP v8c0(0x2), v8be(0xe5)
    0x8c3: v8c3(0x461bcd) = CONST 
    0x8c7: v8c7(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL v8c3(0x461bcd), v8c2(0x2000000000000000000000000000000000000000000000000000000000)
    0x8c9: MSTORE v8bd, v8c7(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0x8ca: v8ca(0x20) = CONST 
    0x8cc: v8cc(0x4) = CONST 
    0x8cf: v8cf = ADD v8bd, v8cc(0x4)
    0x8d0: MSTORE v8cf, v8ca(0x20)
    0x8d1: v8d1(0x11) = CONST 
    0x8d3: v8d3(0x24) = CONST 
    0x8d6: v8d6 = ADD v8bd, v8d3(0x24)
    0x8d7: MSTORE v8d6, v8d1(0x11)
    0x8d8: v8d8(0x657863656564206d617820737570706c79000000000000000000000000000000) = CONST 
    0x8f9: v8f9(0x44) = CONST 
    0x8fc: v8fc = ADD v8bd, v8f9(0x44)
    0x8fd: MSTORE v8fc, v8d8(0x657863656564206d617820737570706c79000000000000000000000000000000)
    0x8ff: v8ff = MLOAD v8ba(0x40)
    0x903: v903 = SUB v8bd, v8ff
    0x904: v904(0x64) = CONST 
    0x906: v906 = ADD v904(0x64), v903
    0x908: REVERT v8ff, v906

    Begin block 0x909
    prev=[0x8a3], succ=[0x13618]
    =================================
    0x90a: v90a = CALLER 
    0x90b: v90b(0x0) = CONST 
    0x90f: MSTORE v90b(0x0), v90a
    0x910: v910(0x7) = CONST 
    0x912: v912(0x20) = CONST 
    0x916: MSTORE v912(0x20), v910(0x7)
    0x917: v917(0x40) = CONST 
    0x91b: v91b = SHA3 v90b(0x0), v917(0x40)
    0x91d: v91d = SLOAD v91b
    0x91f: v91f = ADD v760, v91d
    0x921: SSTORE v91b, v91f
    0x922: v922(0x4) = CONST 
    0x924: v924 = SLOAD v922(0x4)
    0x925: v925(0x8) = CONST 
    0x928: MSTORE v912(0x20), v925(0x8)
    0x92b: v92b = SHA3 v90b(0x0), v917(0x40)
    0x92d: v92d = SLOAD v92b
    0x930: v930 = MUL v760, v924
    0x934: v934 = ADD v930, v92d
    0x936: SSTORE v92b, v934
    0x938: v938 = SLOAD v90b(0x0)
    0x93a: v93a = ADD v8a9, v938
    0x93c: SSTORE v90b(0x0), v93a
    0x93d: v93d(0x5) = CONST 
    0x940: v940 = SLOAD v93d(0x5)
    0x942: v942 = ADD v8a9, v940
    0x944: SSTORE v93d(0x5), v942
    0x945: v945 = ADDRESS 
    0x947: MSTORE v90b(0x0), v945
    0x948: v948(0x1) = CONST 
    0x94b: MSTORE v912(0x20), v948(0x1)
    0x94e: v94e = SHA3 v90b(0x0), v917(0x40)
    0x950: v950 = SLOAD v94e
    0x952: v952 = ADD v8a9, v950
    0x954: SSTORE v94e, v952
    0x956: v956 = MLOAD v917(0x40)
    0x957: v957 = CALLVALUE 
    0x959: MSTORE v956, v957
    0x95c: v95c = ADD v956, v912(0x20)
    0x95f: MSTORE v95c, v760
    0x962: v962 = ADD v917(0x40), v956
    0x966: MSTORE v962, v90b(0x0)
    0x968: v968 = MLOAD v917(0x40)
    0x969: v969(0xa9608ebe3ce4aa0c633e40e88c837a5c35701fd72d36b3afc96057d08828d19) = CONST 
    0x98d: v98d = SUB v956, v968
    0x98e: v98e(0x60) = CONST 
    0x990: v990 = ADD v98e(0x60), v98d
    0x992: LOG2 v968, v990, v969(0xa9608ebe3ce4aa0c633e40e88c837a5c35701fd72d36b3afc96057d08828d19), v90a
    0x993: v993(0x40) = CONST 
    0x996: v996 = MLOAD v993(0x40)
    0x999: MSTORE v996, v760
    0x99b: v99b = MLOAD v993(0x40)
    0x99c: v99c = CALLER 
    0x99e: v99e(0x0) = CONST 
    0x9a1: v9a1(0x0) = CONST 
    0x9a4: v9a4 = MLOAD v9a1(0x0)
    0x9a5: v9a5(0x20) = CONST 
    0x9a7: v9a7(0x1618) = CONST 
    0x9af: MSTORE v9a1(0x0), v9a4
    0x9b3: v9b3 = SUB v996, v99b
    0x9b4: v9b4(0x20) = CONST 
    0x9b6: v9b6 = ADD v9b4(0x20), v9b3
    0x9b8: LOG3 v99b, v9b6, v5854c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v99e(0x0), v99c
    0x9b9: v9b9(0x40) = CONST 
    0x9bc: v9bc = MLOAD v9b9(0x40)
    0x9bf: MSTORE v9bc, v760
    0x9c1: v9c1 = MLOAD v9b9(0x40)
    0x9c2: v9c2 = ADDRESS 
    0x9c4: v9c4 = CALLER 
    0x9c6: v9c6(0x0) = CONST 
    0x9c9: v9c9 = MLOAD v9c6(0x0)
    0x9ca: v9ca(0x20) = CONST 
    0x9cc: v9cc(0x1618) = CONST 
    0x9d4: MSTORE v9c6(0x0), v9c9
    0x9d8: v9d8 = SUB v9bc, v9c1
    0x9d9: v9d9(0x20) = CONST 
    0x9db: v9db = ADD v9d9(0x20), v9d8
    0x9dd: LOG3 v9c1, v9db, v5994c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v9c4, v9c2
    0x9de: v9de(0x40) = CONST 
    0x9e1: v9e1 = MLOAD v9de(0x40)
    0x9e4: MSTORE v9e1, v760
    0x9e6: v9e6 = MLOAD v9de(0x40)
    0x9e7: v9e7 = CALLER 
    0x9e9: v9e9(0xebedb8b3c678666e7f36970bc8f57abf6d8fa2e828c0da91ea5b75bf68ed101a) = CONST 
    0xa0e: va0e = SUB v9e1, v9e6
    0xa0f: va0f(0x20) = CONST 
    0xa11: va11 = ADD va0f(0x20), va0e
    0xa13: LOG2 v9e6, va11, v9e9(0xebedb8b3c678666e7f36970bc8f57abf6d8fa2e828c0da91ea5b75bf68ed101a), v9e7
    0xa1c: JUMP v1c9(0x13618)
    0x5854c: v5854c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x5994c: v5994c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

    Begin block 0x13618
    prev=[0x909], succ=[]
    =================================
    0x13619: STOP 

}

function name()() public {
    Begin block 0x1f0
    prev=[], succ=[0x1f8, 0x1fc]
    =================================
    0x1f1: v1f1 = CALLVALUE 
    0x1f3: v1f3 = ISZERO v1f1
    0x1f4: v1f4(0x1fc) = CONST 
    0x1f7: JUMPI v1f4(0x1fc), v1f3

    Begin block 0x1f8
    prev=[0x1f0], succ=[]
    =================================
    0x1f8: v1f8(0x0) = CONST 
    0x1fb: REVERT v1f8(0x0), v1f8(0x0)

    Begin block 0x1fc
    prev=[0x1f0], succ=[0xa1d]
    =================================
    0x1fe: v1fe(0x13639) = CONST 
    0x201: v201(0xa1d) = CONST 
    0x204: JUMP v201(0xa1d)

    Begin block 0xa1d
    prev=[0x1fc], succ=[0x13639]
    =================================
    0xa1e: va1e(0x40) = CONST 
    0xa21: va21 = MLOAD va1e(0x40)
    0xa24: va24 = ADD va1e(0x40), va21
    0xa27: MSTORE va1e(0x40), va24
    0xa28: va28(0x8) = CONST 
    0xa2b: MSTORE va21, va28(0x8)
    0xa2c: va2c(0x4c6f74746f736869000000000000000000000000000000000000000000000000) = CONST 
    0xa4d: va4d(0x20) = CONST 
    0xa50: va50 = ADD va21, va4d(0x20)
    0xa51: MSTORE va50, va2c(0x4c6f74746f736869000000000000000000000000000000000000000000000000)
    0xa53: JUMP v1fe(0x13639)

    Begin block 0x13639
    prev=[0xa1d], succ=[0x2270x1f0]
    =================================
    0x1363a: v1363a(0x40) = CONST 
    0x1363d: v1363d = MLOAD v1363a(0x40)
    0x1363e: v1363e(0x20) = CONST 
    0x13642: MSTORE v1363d, v1363e(0x20)
    0x13644: v13644 = MLOAD va21
    0x13647: v13647 = ADD v1363d, v1363e(0x20)
    0x13648: MSTORE v13647, v13644
    0x1364a: v1364a = MLOAD va21
    0x13651: v13651 = ADD v1363d, v1363a(0x40)
    0x13654: v13654 = ADD va21, v1363e(0x20)
    0x13659: v13659(0x0) = CONST 
    0x16110: v16110(0x227) = CONST 
    0x16130: JUMP v16110(0x227)

    Begin block 0x2270x1f0
    prev=[0x13639, 0x2300x1f0], succ=[0x23f0x1f0, 0x2300x1f0]
    =================================
    0x2270x1f0_0x0: v2271f0_0 = PHI v13659(0x0), v1f023a
    0x22a0x1f0: v1f022a = LT v2271f0_0, v1364a
    0x22b0x1f0: v1f022b = ISZERO v1f022a
    0x22c0x1f0: v1f022c(0x23f) = CONST 
    0x22f0x1f0: JUMPI v1f022c(0x23f), v1f022b

    Begin block 0x23f0x1f0
    prev=[0x2270x1f0], succ=[0x2530x1f0, 0x26c0x1f0]
    =================================
    0x2480x1f0: v1f0248 = ADD v1364a, v13651
    0x24a0x1f0: v1f024a(0x1f) = CONST 
    0x24c0x1f0: v1f024c = AND v1f024a(0x1f), v1364a
    0x24e0x1f0: v1f024e = ISZERO v1f024c
    0x24f0x1f0: v1f024f(0x26c) = CONST 
    0x2520x1f0: JUMPI v1f024f(0x26c), v1f024e

    Begin block 0x2530x1f0
    prev=[0x23f0x1f0], succ=[0x26c0x1f0]
    =================================
    0x2550x1f0: v1f0255 = SUB v1f0248, v1f024c
    0x2570x1f0: v1f0257 = MLOAD v1f0255
    0x2580x1f0: v1f0258(0x1) = CONST 
    0x25b0x1f0: v1f025b(0x20) = CONST 
    0x25d0x1f0: v1f025d = SUB v1f025b(0x20), v1f024c
    0x25e0x1f0: v1f025e(0x100) = CONST 
    0x2610x1f0: v1f0261 = EXP v1f025e(0x100), v1f025d
    0x2620x1f0: v1f0262 = SUB v1f0261, v1f0258(0x1)
    0x2630x1f0: v1f0263 = NOT v1f0262
    0x2640x1f0: v1f0264 = AND v1f0263, v1f0257
    0x2660x1f0: MSTORE v1f0255, v1f0264
    0x2670x1f0: v1f0267(0x20) = CONST 
    0x2690x1f0: v1f0269 = ADD v1f0267(0x20), v1f0255
    0x36dc0x1f0: v1f036dc(0x26c) = CONST 
    0x36fc0x1f0: JUMP v1f036dc(0x26c)

    Begin block 0x26c0x1f0
    prev=[0x23f0x1f0, 0x2530x1f0], succ=[]
    =================================
    0x26c0x1f0_0x1: v26c1f0_1 = PHI v1f0248, v1f0269
    0x2720x1f0: v1f0272(0x40) = CONST 
    0x2740x1f0: v1f0274 = MLOAD v1f0272(0x40)
    0x2770x1f0: v1f0277 = SUB v26c1f0_1, v1f0274
    0x2790x1f0: RETURN v1f0274, v1f0277

    Begin block 0x2300x1f0
    prev=[0x2270x1f0], succ=[0x2270x1f0]
    =================================
    0x2300x1f0_0x0: v2301f0_0 = PHI v13659(0x0), v1f023a
    0x2320x1f0: v1f0232 = ADD v2301f0_0, v13654
    0x2330x1f0: v1f0233 = MLOAD v1f0232
    0x2360x1f0: v1f0236 = ADD v2301f0_0, v13651
    0x2370x1f0: MSTORE v1f0236, v1f0233
    0x2380x1f0: v1f0238(0x20) = CONST 
    0x23a0x1f0: v1f023a = ADD v1f0238(0x20), v2301f0_0
    0x23b0x1f0: v1f023b(0x227) = CONST 
    0x23e0x1f0: JUMP v1f023b(0x227)

}

function approve(address,uint256)() public {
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
    prev=[0x27a], succ=[0x299, 0x29d]
    =================================
    0x288: v288(0x16150) = CONST 
    0x28b: v28b(0x4) = CONST 
    0x28e: v28e = CALLDATASIZE 
    0x28f: v28f = SUB v28e, v28b(0x4)
    0x290: v290(0x40) = CONST 
    0x293: v293 = LT v28f, v290(0x40)
    0x294: v294 = ISZERO v293
    0x295: v295(0x29d) = CONST 
    0x298: JUMPI v295(0x29d), v294

    Begin block 0x299
    prev=[0x286], succ=[]
    =================================
    0x299: v299(0x0) = CONST 
    0x29c: REVERT v299(0x0), v299(0x0)

    Begin block 0x29d
    prev=[0x286], succ=[0x16150]
    =================================
    0x29f: v29f(0x1) = CONST 
    0x2a1: v2a1(0xa0) = CONST 
    0x2a3: v2a3(0x2) = CONST 
    0x2a5: v2a5(0x10000000000000000000000000000000000000000) = EXP v2a3(0x2), v2a1(0xa0)
    0x2a6: v2a6(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2a5(0x10000000000000000000000000000000000000000), v29f(0x1)
    0x2a8: v2a8 = CALLDATALOAD v28b(0x4)
    0x2a9: v2a9 = AND v2a8, v2a6(0xffffffffffffffffffffffffffffffffffffffff)
    0x2ab: v2ab(0x20) = CONST 
    0x2ad: v2ad = ADD v2ab(0x20), v28b(0x4)
    0x2ae: v2ae = CALLDATALOAD v2ad
    0x2af: v2af(0xa54) = CONST 
    0x2b2: v2b2_0 = CALLPRIVATE v2af(0xa54), v2ae, v2a9, v288(0x16150)

    Begin block 0x16150
    prev=[0x29d], succ=[]
    =================================
    0x16151: v16151(0x40) = CONST 
    0x16154: v16154 = MLOAD v16151(0x40)
    0x16156: v16156 = ISZERO v2b2_0
    0x16157: v16157 = ISZERO v16156
    0x16159: MSTORE v16154, v16157
    0x1615a: v1615a = MLOAD v16151(0x40)
    0x1615e: v1615e = SUB v16154, v1615a
    0x1615f: v1615f(0x20) = CONST 
    0x16161: v16161 = ADD v1615f(0x20), v1615e
    0x16163: RETURN v1615a, v16161

}

function payout(address)() public {
    Begin block 0x2c7
    prev=[], succ=[0x2cf, 0x2d3]
    =================================
    0x2c8: v2c8 = CALLVALUE 
    0x2ca: v2ca = ISZERO v2c8
    0x2cb: v2cb(0x2d3) = CONST 
    0x2ce: JUMPI v2cb(0x2d3), v2ca

    Begin block 0x2cf
    prev=[0x2c7], succ=[]
    =================================
    0x2cf: v2cf(0x0) = CONST 
    0x2d2: REVERT v2cf(0x0), v2cf(0x0)

    Begin block 0x2d3
    prev=[0x2c7], succ=[0x2e6, 0x2ea]
    =================================
    0x2d5: v2d5(0x16183) = CONST 
    0x2d8: v2d8(0x4) = CONST 
    0x2db: v2db = CALLDATASIZE 
    0x2dc: v2dc = SUB v2db, v2d8(0x4)
    0x2dd: v2dd(0x20) = CONST 
    0x2e0: v2e0 = LT v2dc, v2dd(0x20)
    0x2e1: v2e1 = ISZERO v2e0
    0x2e2: v2e2(0x2ea) = CONST 
    0x2e5: JUMPI v2e2(0x2ea), v2e1

    Begin block 0x2e6
    prev=[0x2d3], succ=[]
    =================================
    0x2e6: v2e6(0x0) = CONST 
    0x2e9: REVERT v2e6(0x0), v2e6(0x0)

    Begin block 0x2ea
    prev=[0x2d3], succ=[0xabb]
    =================================
    0x2ec: v2ec = CALLDATALOAD v2d8(0x4)
    0x2ed: v2ed(0x1) = CONST 
    0x2ef: v2ef(0xa0) = CONST 
    0x2f1: v2f1(0x2) = CONST 
    0x2f3: v2f3(0x10000000000000000000000000000000000000000) = EXP v2f1(0x2), v2ef(0xa0)
    0x2f4: v2f4(0xffffffffffffffffffffffffffffffffffffffff) = SUB v2f3(0x10000000000000000000000000000000000000000), v2ed(0x1)
    0x2f5: v2f5 = AND v2f4(0xffffffffffffffffffffffffffffffffffffffff), v2ec
    0x2f6: v2f6(0xabb) = CONST 
    0x2f9: JUMP v2f6(0xabb)

    Begin block 0xabb
    prev=[0x2ea], succ=[0x16183]
    =================================
    0xabc: vabc(0x8) = CONST 
    0xabe: vabe(0x20) = CONST 
    0xac0: MSTORE vabe(0x20), vabc(0x8)
    0xac1: vac1(0x0) = CONST 
    0xac5: MSTORE vac1(0x0), v2f5
    0xac6: vac6(0x40) = CONST 
    0xac9: vac9 = SHA3 vac1(0x0), vac6(0x40)
    0xaca: vaca = SLOAD vac9
    0xacc: JUMP v2d5(0x16183)

    Begin block 0x16183
    prev=[0xabb], succ=[]
    =================================
    0x16184: v16184(0x40) = CONST 
    0x16187: v16187 = MLOAD v16184(0x40)
    0x1618a: MSTORE v16187, vaca
    0x1618b: v1618b = MLOAD v16184(0x40)
    0x1618f: v1618f = SUB v16187, v1618b
    0x16190: v16190(0x20) = CONST 
    0x16192: v16192 = ADD v16190(0x20), v1618f
    0x16194: RETURN v1618b, v16192

}

function totalSupply()() public {
    Begin block 0x30c
    prev=[], succ=[0x314, 0x318]
    =================================
    0x30d: v30d = CALLVALUE 
    0x30f: v30f = ISZERO v30d
    0x310: v310(0x318) = CONST 
    0x313: JUMPI v310(0x318), v30f

    Begin block 0x314
    prev=[0x30c], succ=[]
    =================================
    0x314: v314(0x0) = CONST 
    0x317: REVERT v314(0x0), v314(0x0)

    Begin block 0x318
    prev=[0x30c], succ=[0xacd]
    =================================
    0x31a: v31a(0x161b4) = CONST 
    0x31d: v31d(0xacd) = CONST 
    0x320: JUMP v31d(0xacd)

    Begin block 0xacd
    prev=[0x318], succ=[0x161b4]
    =================================
    0xace: vace(0x0) = CONST 
    0xad0: vad0 = SLOAD vace(0x0)
    0xad2: JUMP v31a(0x161b4)

    Begin block 0x161b4
    prev=[0xacd], succ=[]
    =================================
    0x161b5: v161b5(0x40) = CONST 
    0x161b8: v161b8 = MLOAD v161b5(0x40)
    0x161bb: MSTORE v161b8, vad0
    0x161bc: v161bc = MLOAD v161b5(0x40)
    0x161c0: v161c0 = SUB v161b8, v161bc
    0x161c1: v161c1(0x20) = CONST 
    0x161c3: v161c3 = ADD v161c1(0x20), v161c0
    0x161c5: RETURN v161bc, v161c3

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x321
    prev=[], succ=[0x329, 0x32d]
    =================================
    0x322: v322 = CALLVALUE 
    0x324: v324 = ISZERO v322
    0x325: v325(0x32d) = CONST 
    0x328: JUMPI v325(0x32d), v324

    Begin block 0x329
    prev=[0x321], succ=[]
    =================================
    0x329: v329(0x0) = CONST 
    0x32c: REVERT v329(0x0), v329(0x0)

    Begin block 0x32d
    prev=[0x321], succ=[0x340, 0x344]
    =================================
    0x32f: v32f(0x161e5) = CONST 
    0x332: v332(0x4) = CONST 
    0x335: v335 = CALLDATASIZE 
    0x336: v336 = SUB v335, v332(0x4)
    0x337: v337(0x60) = CONST 
    0x33a: v33a = LT v336, v337(0x60)
    0x33b: v33b = ISZERO v33a
    0x33c: v33c(0x344) = CONST 
    0x33f: JUMPI v33c(0x344), v33b

    Begin block 0x340
    prev=[0x32d], succ=[]
    =================================
    0x340: v340(0x0) = CONST 
    0x343: REVERT v340(0x0), v340(0x0)

    Begin block 0x344
    prev=[0x32d], succ=[0x161e5]
    =================================
    0x346: v346(0x1) = CONST 
    0x348: v348(0xa0) = CONST 
    0x34a: v34a(0x2) = CONST 
    0x34c: v34c(0x10000000000000000000000000000000000000000) = EXP v34a(0x2), v348(0xa0)
    0x34d: v34d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v34c(0x10000000000000000000000000000000000000000), v346(0x1)
    0x34f: v34f = CALLDATALOAD v332(0x4)
    0x351: v351 = AND v34d(0xffffffffffffffffffffffffffffffffffffffff), v34f
    0x353: v353(0x20) = CONST 
    0x356: v356 = ADD v332(0x4), v353(0x20)
    0x357: v357 = CALLDATALOAD v356
    0x35a: v35a = AND v34d(0xffffffffffffffffffffffffffffffffffffffff), v357
    0x35c: v35c(0x40) = CONST 
    0x35e: v35e = ADD v35c(0x40), v332(0x4)
    0x35f: v35f = CALLDATALOAD v35e
    0x360: v360(0xad3) = CONST 
    0x363: v363_0 = CALLPRIVATE v360(0xad3), v35f, v35a, v351, v32f(0x161e5)

    Begin block 0x161e5
    prev=[0x344], succ=[]
    =================================
    0x161e6: v161e6(0x40) = CONST 
    0x161e9: v161e9 = MLOAD v161e6(0x40)
    0x161eb: v161eb = ISZERO v363_0
    0x161ec: v161ec = ISZERO v161eb
    0x161ee: MSTORE v161e9, v161ec
    0x161ef: v161ef = MLOAD v161e6(0x40)
    0x161f3: v161f3 = SUB v161e9, v161ef
    0x161f4: v161f4(0x20) = CONST 
    0x161f6: v161f6 = ADD v161f4(0x20), v161f3
    0x161f8: RETURN v161ef, v161f6

}

function unstake(uint256)() public {
    Begin block 0x364
    prev=[], succ=[0x36c, 0x370]
    =================================
    0x365: v365 = CALLVALUE 
    0x367: v367 = ISZERO v365
    0x368: v368(0x370) = CONST 
    0x36b: JUMPI v368(0x370), v367

    Begin block 0x36c
    prev=[0x364], succ=[]
    =================================
    0x36c: v36c(0x0) = CONST 
    0x36f: REVERT v36c(0x0), v36c(0x0)

    Begin block 0x370
    prev=[0x364], succ=[0x383, 0x387]
    =================================
    0x372: v372(0x16218) = CONST 
    0x375: v375(0x4) = CONST 
    0x378: v378 = CALLDATASIZE 
    0x379: v379 = SUB v378, v375(0x4)
    0x37a: v37a(0x20) = CONST 
    0x37d: v37d = LT v379, v37a(0x20)
    0x37e: v37e = ISZERO v37d
    0x37f: v37f(0x387) = CONST 
    0x382: JUMPI v37f(0x387), v37e

    Begin block 0x383
    prev=[0x370], succ=[]
    =================================
    0x383: v383(0x0) = CONST 
    0x386: REVERT v383(0x0), v383(0x0)

    Begin block 0x387
    prev=[0x370], succ=[0x16218]
    =================================
    0x389: v389 = CALLDATALOAD v375(0x4)
    0x38a: v38a(0xcc4) = CONST 
    0x38d: CALLPRIVATE v38a(0xcc4), v389, v372(0x16218)

    Begin block 0x16218
    prev=[0x387], succ=[]
    =================================
    0x16219: STOP 

}

function withdrawDividends()() public {
    Begin block 0x38e
    prev=[], succ=[0x396, 0x39a]
    =================================
    0x38f: v38f = CALLVALUE 
    0x391: v391 = ISZERO v38f
    0x392: v392(0x39a) = CONST 
    0x395: JUMPI v392(0x39a), v391

    Begin block 0x396
    prev=[0x38e], succ=[]
    =================================
    0x396: v396(0x0) = CONST 
    0x399: REVERT v396(0x0), v396(0x0)

    Begin block 0x39a
    prev=[0x38e], succ=[0x16239]
    =================================
    0x39c: v39c(0x16239) = CONST 
    0x39f: v39f(0xdae) = CONST 
    0x3a2: CALLPRIVATE v39f(0xdae), v39c(0x16239)

    Begin block 0x16239
    prev=[0x39a], succ=[]
    =================================
    0x1623a: STOP 

}

function decimals()() public {
    Begin block 0x3a3
    prev=[], succ=[0x3ab, 0x3af]
    =================================
    0x3a4: v3a4 = CALLVALUE 
    0x3a6: v3a6 = ISZERO v3a4
    0x3a7: v3a7(0x3af) = CONST 
    0x3aa: JUMPI v3a7(0x3af), v3a6

    Begin block 0x3ab
    prev=[0x3a3], succ=[]
    =================================
    0x3ab: v3ab(0x0) = CONST 
    0x3ae: REVERT v3ab(0x0), v3ab(0x0)

    Begin block 0x3af
    prev=[0x3a3], succ=[0xdb9]
    =================================
    0x3b1: v3b1(0x1625a) = CONST 
    0x3b4: v3b4(0xdb9) = CONST 
    0x3b7: JUMP v3b4(0xdb9)

    Begin block 0xdb9
    prev=[0x3af], succ=[0x1625a]
    =================================
    0xdba: vdba(0x6) = CONST 
    0xdbd: JUMP v3b1(0x1625a)

    Begin block 0x1625a
    prev=[0xdb9], succ=[]
    =================================
    0x1625b: v1625b(0x40) = CONST 
    0x1625e: v1625e = MLOAD v1625b(0x40)
    0x16261: MSTORE v1625e, vdba(0x6)
    0x16262: v16262 = MLOAD v1625b(0x40)
    0x16266: v16266 = SUB v1625e, v16262
    0x16267: v16267(0x20) = CONST 
    0x16269: v16269 = ADD v16267(0x20), v16266
    0x1626b: RETURN v16262, v16269

}

function stakesOf(address)() public {
    Begin block 0x3b8
    prev=[], succ=[0x3c0, 0x3c4]
    =================================
    0x3b9: v3b9 = CALLVALUE 
    0x3bb: v3bb = ISZERO v3b9
    0x3bc: v3bc(0x3c4) = CONST 
    0x3bf: JUMPI v3bc(0x3c4), v3bb

    Begin block 0x3c0
    prev=[0x3b8], succ=[]
    =================================
    0x3c0: v3c0(0x0) = CONST 
    0x3c3: REVERT v3c0(0x0), v3c0(0x0)

    Begin block 0x3c4
    prev=[0x3b8], succ=[0x3d7, 0x3db]
    =================================
    0x3c6: v3c6(0x1628b) = CONST 
    0x3c9: v3c9(0x4) = CONST 
    0x3cc: v3cc = CALLDATASIZE 
    0x3cd: v3cd = SUB v3cc, v3c9(0x4)
    0x3ce: v3ce(0x20) = CONST 
    0x3d1: v3d1 = LT v3cd, v3ce(0x20)
    0x3d2: v3d2 = ISZERO v3d1
    0x3d3: v3d3(0x3db) = CONST 
    0x3d6: JUMPI v3d3(0x3db), v3d2

    Begin block 0x3d7
    prev=[0x3c4], succ=[]
    =================================
    0x3d7: v3d7(0x0) = CONST 
    0x3da: REVERT v3d7(0x0), v3d7(0x0)

    Begin block 0x3db
    prev=[0x3c4], succ=[0xdbe]
    =================================
    0x3dd: v3dd = CALLDATALOAD v3c9(0x4)
    0x3de: v3de(0x1) = CONST 
    0x3e0: v3e0(0xa0) = CONST 
    0x3e2: v3e2(0x2) = CONST 
    0x3e4: v3e4(0x10000000000000000000000000000000000000000) = EXP v3e2(0x2), v3e0(0xa0)
    0x3e5: v3e5(0xffffffffffffffffffffffffffffffffffffffff) = SUB v3e4(0x10000000000000000000000000000000000000000), v3de(0x1)
    0x3e6: v3e6 = AND v3e5(0xffffffffffffffffffffffffffffffffffffffff), v3dd
    0x3e7: v3e7(0xdbe) = CONST 
    0x3ea: JUMP v3e7(0xdbe)

    Begin block 0xdbe
    prev=[0x3db], succ=[0x1628b]
    =================================
    0xdbf: vdbf(0x7) = CONST 
    0xdc1: vdc1(0x20) = CONST 
    0xdc3: MSTORE vdc1(0x20), vdbf(0x7)
    0xdc4: vdc4(0x0) = CONST 
    0xdc8: MSTORE vdc4(0x0), v3e6
    0xdc9: vdc9(0x40) = CONST 
    0xdcc: vdcc = SHA3 vdc4(0x0), vdc9(0x40)
    0xdcd: vdcd = SLOAD vdcc
    0xdcf: JUMP v3c6(0x1628b)

    Begin block 0x1628b
    prev=[0xdbe], succ=[]
    =================================
    0x1628c: v1628c(0x40) = CONST 
    0x1628f: v1628f = MLOAD v1628c(0x40)
    0x16292: MSTORE v1628f, vdcd
    0x16293: v16293 = MLOAD v1628c(0x40)
    0x16297: v16297 = SUB v1628f, v16293
    0x16298: v16298(0x20) = CONST 
    0x1629a: v1629a = ADD v16298(0x20), v16297
    0x1629c: RETURN v16293, v1629a

}

function decentralized()() public {
    Begin block 0x3eb
    prev=[], succ=[0x3f3, 0x3f7]
    =================================
    0x3ec: v3ec = CALLVALUE 
    0x3ee: v3ee = ISZERO v3ec
    0x3ef: v3ef(0x3f7) = CONST 
    0x3f2: JUMPI v3ef(0x3f7), v3ee

    Begin block 0x3f3
    prev=[0x3eb], succ=[]
    =================================
    0x3f3: v3f3(0x0) = CONST 
    0x3f6: REVERT v3f3(0x0), v3f3(0x0)

    Begin block 0x3f7
    prev=[0x3eb], succ=[0xdd0]
    =================================
    0x3f9: v3f9(0x162bc) = CONST 
    0x3fc: v3fc(0xdd0) = CONST 
    0x3ff: JUMP v3fc(0xdd0)

    Begin block 0xdd0
    prev=[0x3f7], succ=[0x162bc]
    =================================
    0xdd1: vdd1(0x6) = CONST 
    0xdd3: vdd3 = SLOAD vdd1(0x6)
    0xdd4: vdd4(0x10000000000000000000000000000000000000000) = CONST 
    0xdeb: vdeb = DIV vdd3, vdd4(0x10000000000000000000000000000000000000000)
    0xdec: vdec(0xff) = CONST 
    0xdee: vdee = AND vdec(0xff), vdeb
    0xdf0: JUMP v3f9(0x162bc)

    Begin block 0x162bc
    prev=[0xdd0], succ=[]
    =================================
    0x162bd: v162bd(0x40) = CONST 
    0x162c0: v162c0 = MLOAD v162bd(0x40)
    0x162c2: v162c2 = ISZERO vdee
    0x162c3: v162c3 = ISZERO v162c2
    0x162c5: MSTORE v162c0, v162c3
    0x162c6: v162c6 = MLOAD v162bd(0x40)
    0x162ca: v162ca = SUB v162c0, v162c6
    0x162cb: v162cb(0x20) = CONST 
    0x162cd: v162cd = ADD v162cb(0x20), v162ca
    0x162cf: RETURN v162c6, v162cd

}

function dividends(address)() public {
    Begin block 0x400
    prev=[], succ=[0x408, 0x40c]
    =================================
    0x401: v401 = CALLVALUE 
    0x403: v403 = ISZERO v401
    0x404: v404(0x40c) = CONST 
    0x407: JUMPI v404(0x40c), v403

    Begin block 0x408
    prev=[0x400], succ=[]
    =================================
    0x408: v408(0x0) = CONST 
    0x40b: REVERT v408(0x0), v408(0x0)

    Begin block 0x40c
    prev=[0x400], succ=[0x41f, 0x423]
    =================================
    0x40e: v40e(0x162ef) = CONST 
    0x411: v411(0x4) = CONST 
    0x414: v414 = CALLDATASIZE 
    0x415: v415 = SUB v414, v411(0x4)
    0x416: v416(0x20) = CONST 
    0x419: v419 = LT v415, v416(0x20)
    0x41a: v41a = ISZERO v419
    0x41b: v41b(0x423) = CONST 
    0x41e: JUMPI v41b(0x423), v41a

    Begin block 0x41f
    prev=[0x40c], succ=[]
    =================================
    0x41f: v41f(0x0) = CONST 
    0x422: REVERT v41f(0x0), v41f(0x0)

    Begin block 0x423
    prev=[0x40c], succ=[0xdf1]
    =================================
    0x425: v425 = CALLDATALOAD v411(0x4)
    0x426: v426(0x1) = CONST 
    0x428: v428(0xa0) = CONST 
    0x42a: v42a(0x2) = CONST 
    0x42c: v42c(0x10000000000000000000000000000000000000000) = EXP v42a(0x2), v428(0xa0)
    0x42d: v42d(0xffffffffffffffffffffffffffffffffffffffff) = SUB v42c(0x10000000000000000000000000000000000000000), v426(0x1)
    0x42e: v42e = AND v42d(0xffffffffffffffffffffffffffffffffffffffff), v425
    0x42f: v42f(0xdf1) = CONST 
    0x432: JUMP v42f(0xdf1)

    Begin block 0xdf1
    prev=[0x423], succ=[0x162ef]
    =================================
    0xdf2: vdf2(0x9) = CONST 
    0xdf4: vdf4(0x20) = CONST 
    0xdf6: MSTORE vdf4(0x20), vdf2(0x9)
    0xdf7: vdf7(0x0) = CONST 
    0xdfb: MSTORE vdf7(0x0), v42e
    0xdfc: vdfc(0x40) = CONST 
    0xdff: vdff = SHA3 vdf7(0x0), vdfc(0x40)
    0xe00: ve00 = SLOAD vdff
    0xe02: JUMP v40e(0x162ef)

    Begin block 0x162ef
    prev=[0xdf1], succ=[]
    =================================
    0x162f0: v162f0(0x40) = CONST 
    0x162f3: v162f3 = MLOAD v162f0(0x40)
    0x162f6: MSTORE v162f3, ve00
    0x162f7: v162f7 = MLOAD v162f0(0x40)
    0x162fb: v162fb = SUB v162f3, v162f7
    0x162fc: v162fc(0x20) = CONST 
    0x162fe: v162fe = ADD v162fc(0x20), v162fb
    0x16300: RETURN v162f7, v162fe

}

function balanceOf(address)() public {
    Begin block 0x433
    prev=[], succ=[0x43b, 0x43f]
    =================================
    0x434: v434 = CALLVALUE 
    0x436: v436 = ISZERO v434
    0x437: v437(0x43f) = CONST 
    0x43a: JUMPI v437(0x43f), v436

    Begin block 0x43b
    prev=[0x433], succ=[]
    =================================
    0x43b: v43b(0x0) = CONST 
    0x43e: REVERT v43b(0x0), v43b(0x0)

    Begin block 0x43f
    prev=[0x433], succ=[0x452, 0x456]
    =================================
    0x441: v441(0x16320) = CONST 
    0x444: v444(0x4) = CONST 
    0x447: v447 = CALLDATASIZE 
    0x448: v448 = SUB v447, v444(0x4)
    0x449: v449(0x20) = CONST 
    0x44c: v44c = LT v448, v449(0x20)
    0x44d: v44d = ISZERO v44c
    0x44e: v44e(0x456) = CONST 
    0x451: JUMPI v44e(0x456), v44d

    Begin block 0x452
    prev=[0x43f], succ=[]
    =================================
    0x452: v452(0x0) = CONST 
    0x455: REVERT v452(0x0), v452(0x0)

    Begin block 0x456
    prev=[0x43f], succ=[0xe03]
    =================================
    0x458: v458 = CALLDATALOAD v444(0x4)
    0x459: v459(0x1) = CONST 
    0x45b: v45b(0xa0) = CONST 
    0x45d: v45d(0x2) = CONST 
    0x45f: v45f(0x10000000000000000000000000000000000000000) = EXP v45d(0x2), v45b(0xa0)
    0x460: v460(0xffffffffffffffffffffffffffffffffffffffff) = SUB v45f(0x10000000000000000000000000000000000000000), v459(0x1)
    0x461: v461 = AND v460(0xffffffffffffffffffffffffffffffffffffffff), v458
    0x462: v462(0xe03) = CONST 
    0x465: JUMP v462(0xe03)

    Begin block 0xe03
    prev=[0x456], succ=[0x16320]
    =================================
    0xe04: ve04(0x1) = CONST 
    0xe06: ve06(0xa0) = CONST 
    0xe08: ve08(0x2) = CONST 
    0xe0a: ve0a(0x10000000000000000000000000000000000000000) = EXP ve08(0x2), ve06(0xa0)
    0xe0b: ve0b(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve0a(0x10000000000000000000000000000000000000000), ve04(0x1)
    0xe0c: ve0c = AND ve0b(0xffffffffffffffffffffffffffffffffffffffff), v461
    0xe0d: ve0d(0x0) = CONST 
    0xe11: MSTORE ve0d(0x0), ve0c
    0xe12: ve12(0x1) = CONST 
    0xe14: ve14(0x20) = CONST 
    0xe16: MSTORE ve14(0x20), ve12(0x1)
    0xe17: ve17(0x40) = CONST 
    0xe1a: ve1a = SHA3 ve0d(0x0), ve17(0x40)
    0xe1b: ve1b = SLOAD ve1a
    0xe1d: JUMP v441(0x16320)

    Begin block 0x16320
    prev=[0xe03], succ=[]
    =================================
    0x16321: v16321(0x40) = CONST 
    0x16324: v16324 = MLOAD v16321(0x40)
    0x16327: MSTORE v16324, ve1b
    0x16328: v16328 = MLOAD v16321(0x40)
    0x1632c: v1632c = SUB v16324, v16328
    0x1632d: v1632d(0x20) = CONST 
    0x1632f: v1632f = ADD v1632d(0x20), v1632c
    0x16331: RETURN v16328, v1632f

}

function renounceOwnership()() public {
    Begin block 0x466
    prev=[], succ=[0x46e, 0x472]
    =================================
    0x467: v467 = CALLVALUE 
    0x469: v469 = ISZERO v467
    0x46a: v46a(0x472) = CONST 
    0x46d: JUMPI v46a(0x472), v469

    Begin block 0x46e
    prev=[0x466], succ=[]
    =================================
    0x46e: v46e(0x0) = CONST 
    0x471: REVERT v46e(0x0), v46e(0x0)

    Begin block 0x472
    prev=[0x466], succ=[0xe1e]
    =================================
    0x474: v474(0x16351) = CONST 
    0x477: v477(0xe1e) = CONST 
    0x47a: JUMP v477(0xe1e)

    Begin block 0xe1e
    prev=[0x472], succ=[0xe26]
    =================================
    0xe1f: ve1f(0xe26) = CONST 
    0xe22: ve22(0x1048) = CONST 
    0xe25: ve25_0 = CALLPRIVATE ve22(0x1048), ve1f(0xe26)

    Begin block 0xe26
    prev=[0xe1e], succ=[0xe2d, 0xe7c]
    =================================
    0xe27: ve27 = ISZERO ve25_0
    0xe28: ve28 = ISZERO ve27
    0xe29: ve29(0xe7c) = CONST 
    0xe2c: JUMPI ve29(0xe7c), ve28

    Begin block 0xe2d
    prev=[0xe26], succ=[]
    =================================
    0xe2d: ve2d(0x40) = CONST 
    0xe30: ve30 = MLOAD ve2d(0x40)
    0xe31: ve31(0xe5) = CONST 
    0xe33: ve33(0x2) = CONST 
    0xe35: ve35(0x2000000000000000000000000000000000000000000000000000000000) = EXP ve33(0x2), ve31(0xe5)
    0xe36: ve36(0x461bcd) = CONST 
    0xe3a: ve3a(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL ve36(0x461bcd), ve35(0x2000000000000000000000000000000000000000000000000000000000)
    0xe3c: MSTORE ve30, ve3a(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xe3d: ve3d(0x20) = CONST 
    0xe3f: ve3f(0x4) = CONST 
    0xe42: ve42 = ADD ve30, ve3f(0x4)
    0xe45: MSTORE ve42, ve3d(0x20)
    0xe46: ve46(0x24) = CONST 
    0xe49: ve49 = ADD ve30, ve46(0x24)
    0xe4a: MSTORE ve49, ve3d(0x20)
    0xe4b: ve4b(0x4f776e61626c653a2063616c6c6572206973206e6f7420746865206f776e6572) = CONST 
    0xe6c: ve6c(0x44) = CONST 
    0xe6f: ve6f = ADD ve30, ve6c(0x44)
    0xe70: MSTORE ve6f, ve4b(0x4f776e61626c653a2063616c6c6572206973206e6f7420746865206f776e6572)
    0xe72: ve72 = MLOAD ve2d(0x40)
    0xe76: ve76 = SUB ve30, ve72
    0xe77: ve77(0x64) = CONST 
    0xe79: ve79 = ADD ve77(0x64), ve76
    0xe7b: REVERT ve72, ve79

    Begin block 0xe7c
    prev=[0xe26], succ=[0x16351]
    =================================
    0xe7d: ve7d(0x3) = CONST 
    0xe7f: ve7f = SLOAD ve7d(0x3)
    0xe80: ve80(0x40) = CONST 
    0xe82: ve82 = MLOAD ve80(0x40)
    0xe83: ve83(0x0) = CONST 
    0xe86: ve86(0x1) = CONST 
    0xe88: ve88(0xa0) = CONST 
    0xe8a: ve8a(0x2) = CONST 
    0xe8c: ve8c(0x10000000000000000000000000000000000000000) = EXP ve8a(0x2), ve88(0xa0)
    0xe8d: ve8d(0xffffffffffffffffffffffffffffffffffffffff) = SUB ve8c(0x10000000000000000000000000000000000000000), ve86(0x1)
    0xe8e: ve8e = AND ve8d(0xffffffffffffffffffffffffffffffffffffffff), ve7f
    0xe90: ve90(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0) = CONST 
    0xeb4: LOG3 ve82, ve83(0x0), ve90(0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0), ve8e, ve83(0x0)
    0xeb5: veb5(0x3) = CONST 
    0xeb8: veb8 = SLOAD veb5(0x3)
    0xeb9: veb9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xece: vece(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT veb9(0xffffffffffffffffffffffffffffffffffffffff)
    0xecf: vecf = AND vece(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), veb8
    0xed1: SSTORE veb5(0x3), vecf
    0xed2: JUMP v474(0x16351)

    Begin block 0x16351
    prev=[0xe7c], succ=[]
    =================================
    0x16352: STOP 

}

function contribute(address)() public {
    Begin block 0x47b
    prev=[], succ=[0x48d, 0x491]
    =================================
    0x47c: v47c(0x16372) = CONST 
    0x47f: v47f(0x4) = CONST 
    0x482: v482 = CALLDATASIZE 
    0x483: v483 = SUB v482, v47f(0x4)
    0x484: v484(0x20) = CONST 
    0x487: v487 = LT v483, v484(0x20)
    0x488: v488 = ISZERO v487
    0x489: v489(0x491) = CONST 
    0x48c: JUMPI v489(0x491), v488

    Begin block 0x48d
    prev=[0x47b], succ=[]
    =================================
    0x48d: v48d(0x0) = CONST 
    0x490: REVERT v48d(0x0), v48d(0x0)

    Begin block 0x491
    prev=[0x47b], succ=[0xed3]
    =================================
    0x493: v493 = CALLDATALOAD v47f(0x4)
    0x494: v494(0x1) = CONST 
    0x496: v496(0xa0) = CONST 
    0x498: v498(0x2) = CONST 
    0x49a: v49a(0x10000000000000000000000000000000000000000) = EXP v498(0x2), v496(0xa0)
    0x49b: v49b(0xffffffffffffffffffffffffffffffffffffffff) = SUB v49a(0x10000000000000000000000000000000000000000), v494(0x1)
    0x49c: v49c = AND v49b(0xffffffffffffffffffffffffffffffffffffffff), v493
    0x49d: v49d(0xed3) = CONST 
    0x4a0: JUMP v49d(0xed3)

    Begin block 0xed3
    prev=[0x491], succ=[0xee5, 0xf0e]
    =================================
    0xed4: ved4(0x0) = CONST 
    0xed6: ved6(0x1) = CONST 
    0xed8: ved8(0xa0) = CONST 
    0xeda: veda(0x2) = CONST 
    0xedc: vedc(0x10000000000000000000000000000000000000000) = EXP veda(0x2), ved8(0xa0)
    0xedd: vedd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vedc(0x10000000000000000000000000000000000000000), ved6(0x1)
    0xedf: vedf = AND v49c, vedd(0xffffffffffffffffffffffffffffffffffffffff)
    0xee0: vee0 = ISZERO vedf
    0xee1: vee1(0xf0e) = CONST 
    0xee4: JUMPI vee1(0xf0e), vee0

    Begin block 0xee5
    prev=[0xed3], succ=[0xf0e]
    =================================
    0xee6: vee6(0x1) = CONST 
    0xee8: vee8(0xa0) = CONST 
    0xeea: veea(0x2) = CONST 
    0xeec: veec(0x10000000000000000000000000000000000000000) = EXP veea(0x2), vee8(0xa0)
    0xeed: veed(0xffffffffffffffffffffffffffffffffffffffff) = SUB veec(0x10000000000000000000000000000000000000000), vee6(0x1)
    0xeef: veef = AND v49c, veed(0xffffffffffffffffffffffffffffffffffffffff)
    0xef0: vef0(0x0) = CONST 
    0xef4: MSTORE vef0(0x0), veef
    0xef5: vef5(0x9) = CONST 
    0xef7: vef7(0x20) = CONST 
    0xef9: MSTORE vef7(0x20), vef5(0x9)
    0xefa: vefa(0x40) = CONST 
    0xefd: vefd = SHA3 vef0(0x0), vefa(0x40)
    0xeff: veff = SLOAD vefd
    0xf00: vf00(0x12c) = CONST 
    0xf03: vf03(0x32) = CONST 
    0xf05: vf05 = CALLVALUE 
    0xf06: vf06 = MUL vf05, vf03(0x32)
    0xf07: vf07 = DIV vf06, vf00(0x12c)
    0xf0a: vf0a = ADD vf07, veff
    0xf0d: SSTORE vefd, vf0a
    0x72dc: v72dc(0xf0e) = CONST 
    0x72fc: JUMP v72dc(0xf0e)

    Begin block 0xf0e
    prev=[0xed3, 0xee5], succ=[0xf36, 0xf6c]
    =================================
    0xf0f: vf0f(0x6) = CONST 
    0xf11: vf11 = SLOAD vf0f(0x6)
    0xf12: vf12(0x0) = CONST 
    0xf15: vf15(0x10000000000000000000000000000000000000000) = CONST 
    0xf2c: vf2c = DIV vf11, vf15(0x10000000000000000000000000000000000000000)
    0xf2d: vf2d(0xff) = CONST 
    0xf2f: vf2f = AND vf2d(0xff), vf2c
    0xf30: vf30 = ISZERO vf2f
    0xf31: vf31 = ISZERO vf30
    0xf32: vf32(0xf6c) = CONST 
    0xf35: JUMPI vf32(0xf6c), vf31

    Begin block 0xf36
    prev=[0xf0e], succ=[0xf4b]
    =================================
    0xf37: vf37(0x12c) = CONST 
    0xf3a: vf3a(0x4b) = CONST 
    0xf3c: vf3c = CALLVALUE 
    0xf3d: vf3d = MUL vf3c, vf3a(0x4b)
    0xf3e: vf3e = DIV vf3d, vf37(0x12c)
    0xf40: vf40(0x9) = CONST 
    0xf42: vf42(0x0) = CONST 
    0xf44: vf44(0xf4b) = CONST 
    0xf47: vf47(0x1039) = CONST 
    0xf4a: vf4a_0 = CALLPRIVATE vf47(0x1039), vf44(0xf4b)

    Begin block 0xf4b
    prev=[0xf36], succ=[0xf6c]
    =================================
    0xf4c: vf4c(0x1) = CONST 
    0xf4e: vf4e(0xa0) = CONST 
    0xf50: vf50(0x2) = CONST 
    0xf52: vf52(0x10000000000000000000000000000000000000000) = EXP vf50(0x2), vf4e(0xa0)
    0xf53: vf53(0xffffffffffffffffffffffffffffffffffffffff) = SUB vf52(0x10000000000000000000000000000000000000000), vf4c(0x1)
    0xf54: vf54 = AND vf53(0xffffffffffffffffffffffffffffffffffffffff), vf4a_0
    0xf56: MSTORE vf42(0x0), vf54
    0xf57: vf57(0x20) = CONST 
    0xf5a: vf5a = ADD vf42(0x0), vf57(0x20)
    0xf5e: MSTORE vf5a, vf40(0x9)
    0xf5f: vf5f(0x40) = CONST 
    0xf61: vf61 = ADD vf5f(0x40), vf42(0x0)
    0xf62: vf62(0x0) = CONST 
    0xf64: vf64 = SHA3 vf62(0x0), vf61
    0xf66: vf66 = SLOAD vf64
    0xf69: vf69 = ADD vf3e, vf66
    0xf6b: SSTORE vf64, vf69
    0x7cdc: v7cdc(0xf6c) = CONST 
    0x7cfc: JUMP v7cdc(0xf6c)

    Begin block 0xf6c
    prev=[0xf0e, 0xf4b], succ=[0xf87, 0xf88]
    =================================
    0xf6c_0x0: vf6c_0 = PHI vf12(0x0), vf3e
    0xf6c_0x1: vf6c_1 = PHI ved4(0x0), vf07
    0xf6d: vf6d(0x5) = CONST 
    0xf6f: vf6f = SLOAD vf6d(0x5)
    0xf70: vf70(0x10000000000000000) = CONST 
    0xf7c: vf7c = CALLVALUE 
    0xf7d: vf7d = SUB vf7c, vf6c_0
    0xf7e: vf7e = SUB vf7d, vf6c_1
    0xf7f: vf7f = MUL vf7e, vf70(0x10000000000000000)
    0xf81: vf81 = ISZERO vf6f
    0xf82: vf82 = ISZERO vf81
    0xf83: vf83(0xf88) = CONST 
    0xf86: JUMPI vf83(0xf88), vf82

    Begin block 0xf87
    prev=[0xf6c], succ=[]
    =================================
    0xf87: THROW 

    Begin block 0xf88
    prev=[0xf6c], succ=[0x16372]
    =================================
    0xf89: vf89(0x4) = CONST 
    0xf8c: vf8c = SLOAD vf89(0x4)
    0xf90: vf90 = DIV vf7f, vf6f
    0xf93: vf93 = ADD vf8c, vf90
    0xf95: SSTORE vf89(0x4), vf93
    0xf99: JUMP v47c(0x16372)

    Begin block 0x16372
    prev=[0xf88], succ=[]
    =================================
    0x16373: STOP 

}

function decentralize()() public {
    Begin block 0x4a1
    prev=[], succ=[0x4a9, 0x4ad]
    =================================
    0x4a2: v4a2 = CALLVALUE 
    0x4a4: v4a4 = ISZERO v4a2
    0x4a5: v4a5(0x4ad) = CONST 
    0x4a8: JUMPI v4a5(0x4ad), v4a4

    Begin block 0x4a9
    prev=[0x4a1], succ=[]
    =================================
    0x4a9: v4a9(0x0) = CONST 
    0x4ac: REVERT v4a9(0x0), v4a9(0x0)

    Begin block 0x4ad
    prev=[0x4a1], succ=[0xf9a]
    =================================
    0x4af: v4af(0x16393) = CONST 
    0x4b2: v4b2(0xf9a) = CONST 
    0x4b5: JUMP v4b2(0xf9a)

    Begin block 0xf9a
    prev=[0x4ad], succ=[0xfad, 0xffc]
    =================================
    0xf9b: vf9b(0x6) = CONST 
    0xf9d: vf9d = SLOAD vf9b(0x6)
    0xf9e: vf9e(0x1) = CONST 
    0xfa0: vfa0(0xa0) = CONST 
    0xfa2: vfa2(0x2) = CONST 
    0xfa4: vfa4(0x10000000000000000000000000000000000000000) = EXP vfa2(0x2), vfa0(0xa0)
    0xfa5: vfa5(0xffffffffffffffffffffffffffffffffffffffff) = SUB vfa4(0x10000000000000000000000000000000000000000), vf9e(0x1)
    0xfa6: vfa6 = AND vfa5(0xffffffffffffffffffffffffffffffffffffffff), vf9d
    0xfa7: vfa7 = CALLER 
    0xfa8: vfa8 = EQ vfa7, vfa6
    0xfa9: vfa9(0xffc) = CONST 
    0xfac: JUMPI vfa9(0xffc), vfa8

    Begin block 0xfad
    prev=[0xf9a], succ=[]
    =================================
    0xfad: vfad(0x40) = CONST 
    0xfb0: vfb0 = MLOAD vfad(0x40)
    0xfb1: vfb1(0xe5) = CONST 
    0xfb3: vfb3(0x2) = CONST 
    0xfb5: vfb5(0x2000000000000000000000000000000000000000000000000000000000) = EXP vfb3(0x2), vfb1(0xe5)
    0xfb6: vfb6(0x461bcd) = CONST 
    0xfba: vfba(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL vfb6(0x461bcd), vfb5(0x2000000000000000000000000000000000000000000000000000000000)
    0xfbc: MSTORE vfb0, vfba(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xfbd: vfbd(0x20) = CONST 
    0xfbf: vfbf(0x4) = CONST 
    0xfc2: vfc2 = ADD vfb0, vfbf(0x4)
    0xfc3: MSTORE vfc2, vfbd(0x20)
    0xfc4: vfc4(0xe) = CONST 
    0xfc6: vfc6(0x24) = CONST 
    0xfc9: vfc9 = ADD vfb0, vfc6(0x24)
    0xfca: MSTORE vfc9, vfc4(0xe)
    0xfcb: vfcb(0x696e76616c69642073656e646572000000000000000000000000000000000000) = CONST 
    0xfec: vfec(0x44) = CONST 
    0xfef: vfef = ADD vfb0, vfec(0x44)
    0xff0: MSTORE vfef, vfcb(0x696e76616c69642073656e646572000000000000000000000000000000000000)
    0xff2: vff2 = MLOAD vfad(0x40)
    0xff6: vff6 = SUB vfb0, vff2
    0xff7: vff7(0x64) = CONST 
    0xff9: vff9 = ADD vff7(0x64), vff6
    0xffb: REVERT vff2, vff9

    Begin block 0xffc
    prev=[0xf9a], succ=[0x16393]
    =================================
    0xffd: vffd(0x6) = CONST 
    0x1000: v1000 = SLOAD vffd(0x6)
    0x1001: v1001(0xff0000000000000000000000000000000000000000) = CONST 
    0x1017: v1017(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff) = NOT v1001(0xff0000000000000000000000000000000000000000)
    0x1018: v1018 = AND v1017(0xffffffffffffffffffffff00ffffffffffffffffffffffffffffffffffffffff), v1000
    0x1019: v1019(0x10000000000000000000000000000000000000000) = CONST 
    0x102f: v102f = OR v1019(0x10000000000000000000000000000000000000000), v1018
    0x1031: SSTORE vffd(0x6), v102f
    0x1032: JUMP v4af(0x16393)

    Begin block 0x16393
    prev=[0xffc], succ=[]
    =================================
    0x16394: STOP 

}

function profitPerShare()() public {
    Begin block 0x4b6
    prev=[], succ=[0x4be, 0x4c2]
    =================================
    0x4b7: v4b7 = CALLVALUE 
    0x4b9: v4b9 = ISZERO v4b7
    0x4ba: v4ba(0x4c2) = CONST 
    0x4bd: JUMPI v4ba(0x4c2), v4b9

    Begin block 0x4be
    prev=[0x4b6], succ=[]
    =================================
    0x4be: v4be(0x0) = CONST 
    0x4c1: REVERT v4be(0x0), v4be(0x0)

    Begin block 0x4c2
    prev=[0x4b6], succ=[0x1033]
    =================================
    0x4c4: v4c4(0x163b4) = CONST 
    0x4c7: v4c7(0x1033) = CONST 
    0x4ca: JUMP v4c7(0x1033)

    Begin block 0x1033
    prev=[0x4c2], succ=[0x163b4]
    =================================
    0x1034: v1034(0x4) = CONST 
    0x1036: v1036 = SLOAD v1034(0x4)
    0x1038: JUMP v4c4(0x163b4)

    Begin block 0x163b4
    prev=[0x1033], succ=[]
    =================================
    0x163b5: v163b5(0x40) = CONST 
    0x163b8: v163b8 = MLOAD v163b5(0x40)
    0x163bb: MSTORE v163b8, v1036
    0x163bc: v163bc = MLOAD v163b5(0x40)
    0x163c0: v163c0 = SUB v163b8, v163bc
    0x163c1: v163c1(0x20) = CONST 
    0x163c3: v163c3 = ADD v163c1(0x20), v163c0
    0x163c5: RETURN v163bc, v163c3

}

function owner()() public {
    Begin block 0x4cb
    prev=[], succ=[0x4d3, 0x4d7]
    =================================
    0x4cc: v4cc = CALLVALUE 
    0x4ce: v4ce = ISZERO v4cc
    0x4cf: v4cf(0x4d7) = CONST 
    0x4d2: JUMPI v4cf(0x4d7), v4ce

    Begin block 0x4d3
    prev=[0x4cb], succ=[]
    =================================
    0x4d3: v4d3(0x0) = CONST 
    0x4d6: REVERT v4d3(0x0), v4d3(0x0)

    Begin block 0x4d7
    prev=[0x4cb], succ=[0x163e5]
    =================================
    0x4d9: v4d9(0x163e5) = CONST 
    0x4dc: v4dc(0x1039) = CONST 
    0x4df: v4df_0 = CALLPRIVATE v4dc(0x1039), v4d9(0x163e5)

    Begin block 0x163e5
    prev=[0x4d7], succ=[]
    =================================
    0x163e6: v163e6(0x40) = CONST 
    0x163e9: v163e9 = MLOAD v163e6(0x40)
    0x163ea: v163ea(0x1) = CONST 
    0x163ec: v163ec(0xa0) = CONST 
    0x163ee: v163ee(0x2) = CONST 
    0x163f0: v163f0(0x10000000000000000000000000000000000000000) = EXP v163ee(0x2), v163ec(0xa0)
    0x163f1: v163f1(0xffffffffffffffffffffffffffffffffffffffff) = SUB v163f0(0x10000000000000000000000000000000000000000), v163ea(0x1)
    0x163f4: v163f4 = AND v4df_0, v163f1(0xffffffffffffffffffffffffffffffffffffffff)
    0x163f6: MSTORE v163e9, v163f4
    0x163f7: v163f7 = MLOAD v163e6(0x40)
    0x163fb: v163fb = SUB v163e9, v163f7
    0x163fc: v163fc(0x20) = CONST 
    0x163fe: v163fe = ADD v163fc(0x20), v163fb
    0x16400: RETURN v163f7, v163fe

}

function isOwner()() public {
    Begin block 0x4fc
    prev=[], succ=[0x504, 0x508]
    =================================
    0x4fd: v4fd = CALLVALUE 
    0x4ff: v4ff = ISZERO v4fd
    0x500: v500(0x508) = CONST 
    0x503: JUMPI v500(0x508), v4ff

    Begin block 0x504
    prev=[0x4fc], succ=[]
    =================================
    0x504: v504(0x0) = CONST 
    0x507: REVERT v504(0x0), v504(0x0)

    Begin block 0x508
    prev=[0x4fc], succ=[0x16420]
    =================================
    0x50a: v50a(0x16420) = CONST 
    0x50d: v50d(0x1048) = CONST 
    0x510: v510_0 = CALLPRIVATE v50d(0x1048), v50a(0x16420)

    Begin block 0x16420
    prev=[0x508], succ=[]
    =================================
    0x16421: v16421(0x40) = CONST 
    0x16424: v16424 = MLOAD v16421(0x40)
    0x16426: v16426 = ISZERO v510_0
    0x16427: v16427 = ISZERO v16426
    0x16429: MSTORE v16424, v16427
    0x1642a: v1642a = MLOAD v16421(0x40)
    0x1642e: v1642e = SUB v16424, v1642a
    0x1642f: v1642f(0x20) = CONST 
    0x16431: v16431 = ADD v1642f(0x20), v1642e
    0x16433: RETURN v1642a, v16431

}

function dividendOf(address)() public {
    Begin block 0x511
    prev=[], succ=[0x519, 0x51d]
    =================================
    0x512: v512 = CALLVALUE 
    0x514: v514 = ISZERO v512
    0x515: v515(0x51d) = CONST 
    0x518: JUMPI v515(0x51d), v514

    Begin block 0x519
    prev=[0x511], succ=[]
    =================================
    0x519: v519(0x0) = CONST 
    0x51c: REVERT v519(0x0), v519(0x0)

    Begin block 0x51d
    prev=[0x511], succ=[0x530, 0x534]
    =================================
    0x51f: v51f(0x16453) = CONST 
    0x522: v522(0x4) = CONST 
    0x525: v525 = CALLDATASIZE 
    0x526: v526 = SUB v525, v522(0x4)
    0x527: v527(0x20) = CONST 
    0x52a: v52a = LT v526, v527(0x20)
    0x52b: v52b = ISZERO v52a
    0x52c: v52c(0x534) = CONST 
    0x52f: JUMPI v52c(0x534), v52b

    Begin block 0x530
    prev=[0x51d], succ=[]
    =================================
    0x530: v530(0x0) = CONST 
    0x533: REVERT v530(0x0), v530(0x0)

    Begin block 0x534
    prev=[0x51d], succ=[0x16453]
    =================================
    0x536: v536 = CALLDATALOAD v522(0x4)
    0x537: v537(0x1) = CONST 
    0x539: v539(0xa0) = CONST 
    0x53b: v53b(0x2) = CONST 
    0x53d: v53d(0x10000000000000000000000000000000000000000) = EXP v53b(0x2), v539(0xa0)
    0x53e: v53e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v53d(0x10000000000000000000000000000000000000000), v537(0x1)
    0x53f: v53f = AND v53e(0xffffffffffffffffffffffffffffffffffffffff), v536
    0x540: v540(0x106e) = CONST 
    0x543: v543_0 = CALLPRIVATE v540(0x106e), v53f, v51f(0x16453)

    Begin block 0x16453
    prev=[0x534], succ=[]
    =================================
    0x16454: v16454(0x40) = CONST 
    0x16457: v16457 = MLOAD v16454(0x40)
    0x1645a: MSTORE v16457, v543_0
    0x1645b: v1645b = MLOAD v16454(0x40)
    0x1645f: v1645f = SUB v16457, v1645b
    0x16460: v16460(0x20) = CONST 
    0x16462: v16462 = ADD v16460(0x20), v1645f
    0x16464: RETURN v1645b, v16462

}

function symbol()() public {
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
    prev=[0x544], succ=[0x10b1]
    =================================
    0x552: v552(0x16484) = CONST 
    0x555: v555(0x10b1) = CONST 
    0x558: JUMP v555(0x10b1)

    Begin block 0x10b1
    prev=[0x550], succ=[0x16484]
    =================================
    0x10b2: v10b2(0x40) = CONST 
    0x10b5: v10b5 = MLOAD v10b2(0x40)
    0x10b8: v10b8 = ADD v10b2(0x40), v10b5
    0x10bb: MSTORE v10b2(0x40), v10b8
    0x10bc: v10bc(0x3) = CONST 
    0x10bf: MSTORE v10b5, v10bc(0x3)
    0x10c0: v10c0(0x4c54530000000000000000000000000000000000000000000000000000000000) = CONST 
    0x10e1: v10e1(0x20) = CONST 
    0x10e4: v10e4 = ADD v10b5, v10e1(0x20)
    0x10e5: MSTORE v10e4, v10c0(0x4c54530000000000000000000000000000000000000000000000000000000000)
    0x10e7: JUMP v552(0x16484)

    Begin block 0x16484
    prev=[0x10b1], succ=[0x2270x544]
    =================================
    0x16485: v16485(0x40) = CONST 
    0x16488: v16488 = MLOAD v16485(0x40)
    0x16489: v16489(0x20) = CONST 
    0x1648d: MSTORE v16488, v16489(0x20)
    0x1648f: v1648f = MLOAD v10b5
    0x16492: v16492 = ADD v16488, v16489(0x20)
    0x16493: MSTORE v16492, v1648f
    0x16495: v16495 = MLOAD v10b5
    0x1649c: v1649c = ADD v16488, v16485(0x40)
    0x1649f: v1649f = ADD v10b5, v16489(0x20)
    0x164a4: v164a4(0x0) = CONST 
    0x18f5b: v18f5b(0x227) = CONST 
    0x18f7b: JUMP v18f5b(0x227)

    Begin block 0x2270x544
    prev=[0x16484, 0x2300x544], succ=[0x23f0x544, 0x2300x544]
    =================================
    0x2270x544_0x0: v227544_0 = PHI v164a4(0x0), v54423a
    0x22a0x544: v54422a = LT v227544_0, v16495
    0x22b0x544: v54422b = ISZERO v54422a
    0x22c0x544: v54422c(0x23f) = CONST 
    0x22f0x544: JUMPI v54422c(0x23f), v54422b

    Begin block 0x23f0x544
    prev=[0x2270x544], succ=[0x2530x544, 0x26c0x544]
    =================================
    0x2480x544: v544248 = ADD v16495, v1649c
    0x24a0x544: v54424a(0x1f) = CONST 
    0x24c0x544: v54424c = AND v54424a(0x1f), v16495
    0x24e0x544: v54424e = ISZERO v54424c
    0x24f0x544: v54424f(0x26c) = CONST 
    0x2520x544: JUMPI v54424f(0x26c), v54424e

    Begin block 0x2530x544
    prev=[0x23f0x544], succ=[0x26c0x544]
    =================================
    0x2550x544: v544255 = SUB v544248, v54424c
    0x2570x544: v544257 = MLOAD v544255
    0x2580x544: v544258(0x1) = CONST 
    0x25b0x544: v54425b(0x20) = CONST 
    0x25d0x544: v54425d = SUB v54425b(0x20), v54424c
    0x25e0x544: v54425e(0x100) = CONST 
    0x2610x544: v544261 = EXP v54425e(0x100), v54425d
    0x2620x544: v544262 = SUB v544261, v544258(0x1)
    0x2630x544: v544263 = NOT v544262
    0x2640x544: v544264 = AND v544263, v544257
    0x2660x544: MSTORE v544255, v544264
    0x2670x544: v544267(0x20) = CONST 
    0x2690x544: v544269 = ADD v544267(0x20), v544255
    0x36dc0x544: v54436dc(0x26c) = CONST 
    0x36fc0x544: JUMP v54436dc(0x26c)

    Begin block 0x26c0x544
    prev=[0x23f0x544, 0x2530x544], succ=[]
    =================================
    0x26c0x544_0x1: v26c544_1 = PHI v544248, v544269
    0x2720x544: v544272(0x40) = CONST 
    0x2740x544: v544274 = MLOAD v544272(0x40)
    0x2770x544: v544277 = SUB v26c544_1, v544274
    0x2790x544: RETURN v544274, v544277

    Begin block 0x2300x544
    prev=[0x2270x544], succ=[0x2270x544]
    =================================
    0x2300x544_0x0: v230544_0 = PHI v164a4(0x0), v54423a
    0x2320x544: v544232 = ADD v230544_0, v1649f
    0x2330x544: v544233 = MLOAD v544232
    0x2360x544: v544236 = ADD v230544_0, v1649c
    0x2370x544: MSTORE v544236, v544233
    0x2380x544: v544238(0x20) = CONST 
    0x23a0x544: v54423a = ADD v544238(0x20), v230544_0
    0x23b0x544: v54423b(0x227) = CONST 
    0x23e0x544: JUMP v54423b(0x227)

}

function stake(uint256)() public {
    Begin block 0x559
    prev=[], succ=[0x561, 0x565]
    =================================
    0x55a: v55a = CALLVALUE 
    0x55c: v55c = ISZERO v55a
    0x55d: v55d(0x565) = CONST 
    0x560: JUMPI v55d(0x565), v55c

    Begin block 0x561
    prev=[0x559], succ=[]
    =================================
    0x561: v561(0x0) = CONST 
    0x564: REVERT v561(0x0), v561(0x0)

    Begin block 0x565
    prev=[0x559], succ=[0x578, 0x57c]
    =================================
    0x567: v567(0x18f9b) = CONST 
    0x56a: v56a(0x4) = CONST 
    0x56d: v56d = CALLDATASIZE 
    0x56e: v56e = SUB v56d, v56a(0x4)
    0x56f: v56f(0x20) = CONST 
    0x572: v572 = LT v56e, v56f(0x20)
    0x573: v573 = ISZERO v572
    0x574: v574(0x57c) = CONST 
    0x577: JUMPI v574(0x57c), v573

    Begin block 0x578
    prev=[0x565], succ=[]
    =================================
    0x578: v578(0x0) = CONST 
    0x57b: REVERT v578(0x0), v578(0x0)

    Begin block 0x57c
    prev=[0x565], succ=[0x10e8]
    =================================
    0x57e: v57e = CALLDATALOAD v56a(0x4)
    0x57f: v57f(0x10e8) = CONST 
    0x582: JUMP v57f(0x10e8)

    Begin block 0x10e8
    prev=[0x57c], succ=[0x10f3]
    =================================
    0x10e9: v10e9(0x10f3) = CONST 
    0x10ec: v10ec = CALLER 
    0x10ed: v10ed = ADDRESS 
    0x10ef: v10ef(0x13f5) = CONST 
    0x10f2: CALLPRIVATE v10ef(0x13f5), v57e, v10ed, v10ec, v10e9(0x10f3)

    Begin block 0x10f3
    prev=[0x10e8], succ=[0x18f9b]
    =================================
    0x10f4: v10f4 = CALLER 
    0x10f5: v10f5(0x0) = CONST 
    0x10f9: MSTORE v10f5(0x0), v10f4
    0x10fa: v10fa(0x7) = CONST 
    0x10fc: v10fc(0x20) = CONST 
    0x1100: MSTORE v10fc(0x20), v10fa(0x7)
    0x1101: v1101(0x40) = CONST 
    0x1105: v1105 = SHA3 v10f5(0x0), v1101(0x40)
    0x1107: v1107 = SLOAD v1105
    0x1109: v1109 = ADD v57e, v1107
    0x110b: SSTORE v1105, v1109
    0x110c: v110c(0x4) = CONST 
    0x110e: v110e = SLOAD v110c(0x4)
    0x110f: v110f(0x8) = CONST 
    0x1112: MSTORE v10fc(0x20), v110f(0x8)
    0x1116: v1116 = SHA3 v10f5(0x0), v1101(0x40)
    0x1118: v1118 = SLOAD v1116
    0x111b: v111b = MUL v57e, v110e
    0x111e: v111e = ADD v1118, v111b
    0x1121: SSTORE v1116, v111e
    0x1122: v1122(0x5) = CONST 
    0x1125: v1125 = SLOAD v1122(0x5)
    0x1127: v1127 = ADD v57e, v1125
    0x1129: SSTORE v1122(0x5), v1127
    0x112b: v112b = MLOAD v1101(0x40)
    0x112e: MSTORE v112b, v57e
    0x1130: v1130 = MLOAD v1101(0x40)
    0x1131: v1131(0xebedb8b3c678666e7f36970bc8f57abf6d8fa2e828c0da91ea5b75bf68ed101a) = CONST 
    0x1155: v1155 = SUB v112b, v1130
    0x1158: v1158 = ADD v10fc(0x20), v1155
    0x115a: LOG2 v1130, v1158, v1131(0xebedb8b3c678666e7f36970bc8f57abf6d8fa2e828c0da91ea5b75bf68ed101a), v10f4
    0x115c: JUMP v567(0x18f9b)

    Begin block 0x18f9b
    prev=[0x10f3], succ=[]
    =================================
    0x18f9c: STOP 

}

function transfer(address,uint256)() public {
    Begin block 0x583
    prev=[], succ=[0x58b, 0x58f]
    =================================
    0x584: v584 = CALLVALUE 
    0x586: v586 = ISZERO v584
    0x587: v587(0x58f) = CONST 
    0x58a: JUMPI v587(0x58f), v586

    Begin block 0x58b
    prev=[0x583], succ=[]
    =================================
    0x58b: v58b(0x0) = CONST 
    0x58e: REVERT v58b(0x0), v58b(0x0)

    Begin block 0x58f
    prev=[0x583], succ=[0x5a2, 0x5a6]
    =================================
    0x591: v591(0x18fbc) = CONST 
    0x594: v594(0x4) = CONST 
    0x597: v597 = CALLDATASIZE 
    0x598: v598 = SUB v597, v594(0x4)
    0x599: v599(0x40) = CONST 
    0x59c: v59c = LT v598, v599(0x40)
    0x59d: v59d = ISZERO v59c
    0x59e: v59e(0x5a6) = CONST 
    0x5a1: JUMPI v59e(0x5a6), v59d

    Begin block 0x5a2
    prev=[0x58f], succ=[]
    =================================
    0x5a2: v5a2(0x0) = CONST 
    0x5a5: REVERT v5a2(0x0), v5a2(0x0)

    Begin block 0x5a6
    prev=[0x58f], succ=[0x18fbc]
    =================================
    0x5a8: v5a8(0x1) = CONST 
    0x5aa: v5aa(0xa0) = CONST 
    0x5ac: v5ac(0x2) = CONST 
    0x5ae: v5ae(0x10000000000000000000000000000000000000000) = EXP v5ac(0x2), v5aa(0xa0)
    0x5af: v5af(0xffffffffffffffffffffffffffffffffffffffff) = SUB v5ae(0x10000000000000000000000000000000000000000), v5a8(0x1)
    0x5b1: v5b1 = CALLDATALOAD v594(0x4)
    0x5b2: v5b2 = AND v5b1, v5af(0xffffffffffffffffffffffffffffffffffffffff)
    0x5b4: v5b4(0x20) = CONST 
    0x5b6: v5b6 = ADD v5b4(0x20), v594(0x4)
    0x5b7: v5b7 = CALLDATALOAD v5b6
    0x5b8: v5b8(0x115d) = CONST 
    0x5bb: v5bb_0 = CALLPRIVATE v5b8(0x115d), v5b7, v5b2, v591(0x18fbc)

    Begin block 0x18fbc
    prev=[0x5a6], succ=[]
    =================================
    0x18fbd: v18fbd(0x40) = CONST 
    0x18fc0: v18fc0 = MLOAD v18fbd(0x40)
    0x18fc2: v18fc2 = ISZERO v5bb_0
    0x18fc3: v18fc3 = ISZERO v18fc2
    0x18fc5: MSTORE v18fc0, v18fc3
    0x18fc6: v18fc6 = MLOAD v18fbd(0x40)
    0x18fca: v18fca = SUB v18fc0, v18fc6
    0x18fcb: v18fcb(0x20) = CONST 
    0x18fcd: v18fcd = ADD v18fcb(0x20), v18fca
    0x18fcf: RETURN v18fc6, v18fcd

}

function lottery()() public {
    Begin block 0x5bc
    prev=[], succ=[0x5c4, 0x5c8]
    =================================
    0x5bd: v5bd = CALLVALUE 
    0x5bf: v5bf = ISZERO v5bd
    0x5c0: v5c0(0x5c8) = CONST 
    0x5c3: JUMPI v5c0(0x5c8), v5bf

    Begin block 0x5c4
    prev=[0x5bc], succ=[]
    =================================
    0x5c4: v5c4(0x0) = CONST 
    0x5c7: REVERT v5c4(0x0), v5c4(0x0)

    Begin block 0x5c8
    prev=[0x5bc], succ=[0x1171]
    =================================
    0x5ca: v5ca(0x18fef) = CONST 
    0x5cd: v5cd(0x1171) = CONST 
    0x5d0: JUMP v5cd(0x1171)

    Begin block 0x1171
    prev=[0x5c8], succ=[0x18fef]
    =================================
    0x1172: v1172(0x6) = CONST 
    0x1174: v1174 = SLOAD v1172(0x6)
    0x1175: v1175(0x1) = CONST 
    0x1177: v1177(0xa0) = CONST 
    0x1179: v1179(0x2) = CONST 
    0x117b: v117b(0x10000000000000000000000000000000000000000) = EXP v1179(0x2), v1177(0xa0)
    0x117c: v117c(0xffffffffffffffffffffffffffffffffffffffff) = SUB v117b(0x10000000000000000000000000000000000000000), v1175(0x1)
    0x117d: v117d = AND v117c(0xffffffffffffffffffffffffffffffffffffffff), v1174
    0x117f: JUMP v5ca(0x18fef)

    Begin block 0x18fef
    prev=[0x1171], succ=[]
    =================================
    0x18ff0: v18ff0(0x40) = CONST 
    0x18ff3: v18ff3 = MLOAD v18ff0(0x40)
    0x18ff4: v18ff4(0x1) = CONST 
    0x18ff6: v18ff6(0xa0) = CONST 
    0x18ff8: v18ff8(0x2) = CONST 
    0x18ffa: v18ffa(0x10000000000000000000000000000000000000000) = EXP v18ff8(0x2), v18ff6(0xa0)
    0x18ffb: v18ffb(0xffffffffffffffffffffffffffffffffffffffff) = SUB v18ffa(0x10000000000000000000000000000000000000000), v18ff4(0x1)
    0x18ffe: v18ffe = AND v117d, v18ffb(0xffffffffffffffffffffffffffffffffffffffff)
    0x19000: MSTORE v18ff3, v18ffe
    0x19001: v19001 = MLOAD v18ff0(0x40)
    0x19005: v19005 = SUB v18ff3, v19001
    0x19006: v19006(0x20) = CONST 
    0x19008: v19008 = ADD v19006(0x20), v19005
    0x1900a: RETURN v19001, v19008

}

function totalStakes()() public {
    Begin block 0x5d1
    prev=[], succ=[0x5d9, 0x5dd]
    =================================
    0x5d2: v5d2 = CALLVALUE 
    0x5d4: v5d4 = ISZERO v5d2
    0x5d5: v5d5(0x5dd) = CONST 
    0x5d8: JUMPI v5d5(0x5dd), v5d4

    Begin block 0x5d9
    prev=[0x5d1], succ=[]
    =================================
    0x5d9: v5d9(0x0) = CONST 
    0x5dc: REVERT v5d9(0x0), v5d9(0x0)

    Begin block 0x5dd
    prev=[0x5d1], succ=[0x1180]
    =================================
    0x5df: v5df(0x1902a) = CONST 
    0x5e2: v5e2(0x1180) = CONST 
    0x5e5: JUMP v5e2(0x1180)

    Begin block 0x1180
    prev=[0x5dd], succ=[0x1902a]
    =================================
    0x1181: v1181(0x5) = CONST 
    0x1183: v1183 = SLOAD v1181(0x5)
    0x1185: JUMP v5df(0x1902a)

    Begin block 0x1902a
    prev=[0x1180], succ=[]
    =================================
    0x1902b: v1902b(0x40) = CONST 
    0x1902e: v1902e = MLOAD v1902b(0x40)
    0x19031: MSTORE v1902e, v1183
    0x19032: v19032 = MLOAD v1902b(0x40)
    0x19036: v19036 = SUB v1902e, v19032
    0x19037: v19037(0x20) = CONST 
    0x19039: v19039 = ADD v19037(0x20), v19036
    0x1903b: RETURN v19032, v19039

}

function allowance(address,address)() public {
    Begin block 0x5e6
    prev=[], succ=[0x5ee, 0x5f2]
    =================================
    0x5e7: v5e7 = CALLVALUE 
    0x5e9: v5e9 = ISZERO v5e7
    0x5ea: v5ea(0x5f2) = CONST 
    0x5ed: JUMPI v5ea(0x5f2), v5e9

    Begin block 0x5ee
    prev=[0x5e6], succ=[]
    =================================
    0x5ee: v5ee(0x0) = CONST 
    0x5f1: REVERT v5ee(0x0), v5ee(0x0)

    Begin block 0x5f2
    prev=[0x5e6], succ=[0x605, 0x609]
    =================================
    0x5f4: v5f4(0x1905b) = CONST 
    0x5f7: v5f7(0x4) = CONST 
    0x5fa: v5fa = CALLDATASIZE 
    0x5fb: v5fb = SUB v5fa, v5f7(0x4)
    0x5fc: v5fc(0x40) = CONST 
    0x5ff: v5ff = LT v5fb, v5fc(0x40)
    0x600: v600 = ISZERO v5ff
    0x601: v601(0x609) = CONST 
    0x604: JUMPI v601(0x609), v600

    Begin block 0x605
    prev=[0x5f2], succ=[]
    =================================
    0x605: v605(0x0) = CONST 
    0x608: REVERT v605(0x0), v605(0x0)

    Begin block 0x609
    prev=[0x5f2], succ=[0x1186]
    =================================
    0x60b: v60b(0x1) = CONST 
    0x60d: v60d(0xa0) = CONST 
    0x60f: v60f(0x2) = CONST 
    0x611: v611(0x10000000000000000000000000000000000000000) = EXP v60f(0x2), v60d(0xa0)
    0x612: v612(0xffffffffffffffffffffffffffffffffffffffff) = SUB v611(0x10000000000000000000000000000000000000000), v60b(0x1)
    0x614: v614 = CALLDATALOAD v5f7(0x4)
    0x616: v616 = AND v612(0xffffffffffffffffffffffffffffffffffffffff), v614
    0x618: v618(0x20) = CONST 
    0x61a: v61a = ADD v618(0x20), v5f7(0x4)
    0x61b: v61b = CALLDATALOAD v61a
    0x61c: v61c = AND v61b, v612(0xffffffffffffffffffffffffffffffffffffffff)
    0x61d: v61d(0x1186) = CONST 
    0x620: JUMP v61d(0x1186)

    Begin block 0x1186
    prev=[0x609], succ=[0x1905b]
    =================================
    0x1187: v1187(0x1) = CONST 
    0x1189: v1189(0xa0) = CONST 
    0x118b: v118b(0x2) = CONST 
    0x118d: v118d(0x10000000000000000000000000000000000000000) = EXP v118b(0x2), v1189(0xa0)
    0x118e: v118e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v118d(0x10000000000000000000000000000000000000000), v1187(0x1)
    0x1191: v1191 = AND v118e(0xffffffffffffffffffffffffffffffffffffffff), v616
    0x1192: v1192(0x0) = CONST 
    0x1196: MSTORE v1192(0x0), v1191
    0x1197: v1197(0x2) = CONST 
    0x1199: v1199(0x20) = CONST 
    0x119d: MSTORE v1199(0x20), v1197(0x2)
    0x119e: v119e(0x40) = CONST 
    0x11a2: v11a2 = SHA3 v1192(0x0), v119e(0x40)
    0x11a6: v11a6 = AND v118e(0xffffffffffffffffffffffffffffffffffffffff), v61c
    0x11a8: MSTORE v1192(0x0), v11a6
    0x11ac: MSTORE v1199(0x20), v11a2
    0x11ad: v11ad = SHA3 v1192(0x0), v119e(0x40)
    0x11ae: v11ae = SLOAD v11ad
    0x11b0: JUMP v5f4(0x1905b)

    Begin block 0x1905b
    prev=[0x1186], succ=[]
    =================================
    0x1905c: v1905c(0x40) = CONST 
    0x1905f: v1905f = MLOAD v1905c(0x40)
    0x19062: MSTORE v1905f, v11ae
    0x19063: v19063 = MLOAD v1905c(0x40)
    0x19067: v19067 = SUB v1905f, v19063
    0x19068: v19068(0x20) = CONST 
    0x1906a: v1906a = ADD v19068(0x20), v19067
    0x1906c: RETURN v19063, v1906a

}

function transferOwnership(address)() public {
    Begin block 0x621
    prev=[], succ=[0x629, 0x62d]
    =================================
    0x622: v622 = CALLVALUE 
    0x624: v624 = ISZERO v622
    0x625: v625(0x62d) = CONST 
    0x628: JUMPI v625(0x62d), v624

    Begin block 0x629
    prev=[0x621], succ=[]
    =================================
    0x629: v629(0x0) = CONST 
    0x62c: REVERT v629(0x0), v629(0x0)

    Begin block 0x62d
    prev=[0x621], succ=[0x640, 0x644]
    =================================
    0x62f: v62f(0x1908c) = CONST 
    0x632: v632(0x4) = CONST 
    0x635: v635 = CALLDATASIZE 
    0x636: v636 = SUB v635, v632(0x4)
    0x637: v637(0x20) = CONST 
    0x63a: v63a = LT v636, v637(0x20)
    0x63b: v63b = ISZERO v63a
    0x63c: v63c(0x644) = CONST 
    0x63f: JUMPI v63c(0x644), v63b

    Begin block 0x640
    prev=[0x62d], succ=[]
    =================================
    0x640: v640(0x0) = CONST 
    0x643: REVERT v640(0x0), v640(0x0)

    Begin block 0x644
    prev=[0x62d], succ=[0x1908c]
    =================================
    0x646: v646 = CALLDATALOAD v632(0x4)
    0x647: v647(0x1) = CONST 
    0x649: v649(0xa0) = CONST 
    0x64b: v64b(0x2) = CONST 
    0x64d: v64d(0x10000000000000000000000000000000000000000) = EXP v64b(0x2), v649(0xa0)
    0x64e: v64e(0xffffffffffffffffffffffffffffffffffffffff) = SUB v64d(0x10000000000000000000000000000000000000000), v647(0x1)
    0x64f: v64f = AND v64e(0xffffffffffffffffffffffffffffffffffffffff), v646
    0x650: v650(0x11b1) = CONST 
    0x653: CALLPRIVATE v650(0x11b1), v64f, v62f(0x1908c)

    Begin block 0x1908c
    prev=[0x644], succ=[]
    =================================
    0x1908d: STOP 

}

function 0xa54(va54arg0, va54arg1, va54arg2) private {
    Begin block 0xa54
    prev=[], succ=[0x1915e]
    =================================
    0xa55: va55 = CALLER 
    0xa56: va56(0x0) = CONST 
    0xa5a: MSTORE va56(0x0), va55
    0xa5b: va5b(0x2) = CONST 
    0xa5d: va5d(0x20) = CONST 
    0xa61: MSTORE va5d(0x20), va5b(0x2)
    0xa62: va62(0x40) = CONST 
    0xa66: va66 = SHA3 va56(0x0), va62(0x40)
    0xa67: va67(0x1) = CONST 
    0xa69: va69(0xa0) = CONST 
    0xa6b: va6b(0x2) = CONST 
    0xa6d: va6d(0x10000000000000000000000000000000000000000) = EXP va6b(0x2), va69(0xa0)
    0xa6e: va6e(0xffffffffffffffffffffffffffffffffffffffff) = SUB va6d(0x10000000000000000000000000000000000000000), va67(0x1)
    0xa70: va70 = AND va54arg1, va6e(0xffffffffffffffffffffffffffffffffffffffff)
    0xa73: MSTORE va56(0x0), va70
    0xa76: MSTORE va5d(0x20), va66
    0xa79: va79 = SHA3 va56(0x0), va62(0x40)
    0xa7c: SSTORE va79, va54arg0
    0xa7e: va7e = MLOAD va62(0x40)
    0xa81: MSTORE va7e, va54arg0
    0xa83: va83 = MLOAD va62(0x40)
    0xa8a: va8a(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0xaae: vaae = SUB va7e, va83
    0xaaf: vaaf = ADD vaae, va5d(0x20)
    0xab1: LOG3 va83, vaaf, va8a(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), va55, va70
    0xab3: vab3(0x1) = CONST 
    0x5edc: v5edc(0x1915e) = CONST 
    0x5efc: JUMP v5edc(0x1915e)

    Begin block 0x1915e
    prev=[0xa54], succ=[]
    =================================
    0x19163: RETURNPRIVATE va54arg2, vab3(0x1)

}

function 0xad3(vad3arg0, vad3arg1, vad3arg2, vad3arg3) private {
    Begin block 0xad3
    prev=[], succ=[0xae6, 0xbb3]
    =================================
    0xad4: vad4(0x0) = CONST 
    0xad6: vad6(0x1) = CONST 
    0xad8: vad8(0xa0) = CONST 
    0xada: vada(0x2) = CONST 
    0xadc: vadc(0x10000000000000000000000000000000000000000) = EXP vada(0x2), vad8(0xa0)
    0xadd: vadd(0xffffffffffffffffffffffffffffffffffffffff) = SUB vadc(0x10000000000000000000000000000000000000000), vad6(0x1)
    0xadf: vadf = AND vad3arg2, vadd(0xffffffffffffffffffffffffffffffffffffffff)
    0xae0: vae0 = CALLER 
    0xae1: vae1 = EQ vae0, vadf
    0xae2: vae2(0xbb3) = CONST 
    0xae5: JUMPI vae2(0xbb3), vae1

    Begin block 0xae6
    prev=[0xad3], succ=[0xb11, 0xb60]
    =================================
    0xae6: vae6(0x1) = CONST 
    0xae8: vae8(0xa0) = CONST 
    0xaea: vaea(0x2) = CONST 
    0xaec: vaec(0x10000000000000000000000000000000000000000) = EXP vaea(0x2), vae8(0xa0)
    0xaed: vaed(0xffffffffffffffffffffffffffffffffffffffff) = SUB vaec(0x10000000000000000000000000000000000000000), vae6(0x1)
    0xaef: vaef = AND vad3arg2, vaed(0xffffffffffffffffffffffffffffffffffffffff)
    0xaf0: vaf0(0x0) = CONST 
    0xaf4: MSTORE vaf0(0x0), vaef
    0xaf5: vaf5(0x2) = CONST 
    0xaf7: vaf7(0x20) = CONST 
    0xafb: MSTORE vaf7(0x20), vaf5(0x2)
    0xafc: vafc(0x40) = CONST 
    0xb00: vb00 = SHA3 vaf0(0x0), vafc(0x40)
    0xb01: vb01 = CALLER 
    0xb03: MSTORE vaf0(0x0), vb01
    0xb06: MSTORE vaf7(0x20), vb00
    0xb08: vb08 = SHA3 vaf0(0x0), vafc(0x40)
    0xb09: vb09 = SLOAD vb08
    0xb0b: vb0b = GT vad3arg0, vb09
    0xb0c: vb0c = ISZERO vb0b
    0xb0d: vb0d(0xb60) = CONST 
    0xb10: JUMPI vb0d(0xb60), vb0c

    Begin block 0xb11
    prev=[0xae6], succ=[]
    =================================
    0xb11: vb11(0x40) = CONST 
    0xb14: vb14 = MLOAD vb11(0x40)
    0xb15: vb15(0xe5) = CONST 
    0xb17: vb17(0x2) = CONST 
    0xb19: vb19(0x2000000000000000000000000000000000000000000000000000000000) = EXP vb17(0x2), vb15(0xe5)
    0xb1a: vb1a(0x461bcd) = CONST 
    0xb1e: vb1e(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL vb1a(0x461bcd), vb19(0x2000000000000000000000000000000000000000000000000000000000)
    0xb20: MSTORE vb14, vb1e(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xb21: vb21(0x20) = CONST 
    0xb23: vb23(0x4) = CONST 
    0xb26: vb26 = ADD vb14, vb23(0x4)
    0xb27: MSTORE vb26, vb21(0x20)
    0xb28: vb28(0x1e) = CONST 
    0xb2a: vb2a(0x24) = CONST 
    0xb2d: vb2d = ADD vb14, vb2a(0x24)
    0xb2e: MSTORE vb2d, vb28(0x1e)
    0xb2f: vb2f(0x64732d746f6b656e2d696e73756666696369656e742d617070726f76616c0000) = CONST 
    0xb50: vb50(0x44) = CONST 
    0xb53: vb53 = ADD vb14, vb50(0x44)
    0xb54: MSTORE vb53, vb2f(0x64732d746f6b656e2d696e73756666696369656e742d617070726f76616c0000)
    0xb56: vb56 = MLOAD vb11(0x40)
    0xb5a: vb5a = SUB vb14, vb56
    0xb5b: vb5b(0x64) = CONST 
    0xb5d: vb5d = ADD vb5b(0x64), vb5a
    0xb5f: REVERT vb56, vb5d

    Begin block 0xb60
    prev=[0xae6], succ=[0xb8e]
    =================================
    0xb61: vb61(0x1) = CONST 
    0xb63: vb63(0xa0) = CONST 
    0xb65: vb65(0x2) = CONST 
    0xb67: vb67(0x10000000000000000000000000000000000000000) = EXP vb65(0x2), vb63(0xa0)
    0xb68: vb68(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb67(0x10000000000000000000000000000000000000000), vb61(0x1)
    0xb6a: vb6a = AND vad3arg2, vb68(0xffffffffffffffffffffffffffffffffffffffff)
    0xb6b: vb6b(0x0) = CONST 
    0xb6f: MSTORE vb6b(0x0), vb6a
    0xb70: vb70(0x2) = CONST 
    0xb72: vb72(0x20) = CONST 
    0xb76: MSTORE vb72(0x20), vb70(0x2)
    0xb77: vb77(0x40) = CONST 
    0xb7b: vb7b = SHA3 vb6b(0x0), vb77(0x40)
    0xb7c: vb7c = CALLER 
    0xb7e: MSTORE vb6b(0x0), vb7c
    0xb81: MSTORE vb72(0x20), vb7b
    0xb83: vb83 = SHA3 vb6b(0x0), vb77(0x40)
    0xb84: vb84 = SLOAD vb83
    0xb85: vb85(0xb8e) = CONST 
    0xb8a: vb8a(0x12f1) = CONST 
    0xb8d: vb8d_0 = CALLPRIVATE vb8a(0x12f1), vad3arg0, vb84, vb85(0xb8e)

    Begin block 0xb8e
    prev=[0xb60], succ=[0xbb3]
    =================================
    0xb8f: vb8f(0x1) = CONST 
    0xb91: vb91(0xa0) = CONST 
    0xb93: vb93(0x2) = CONST 
    0xb95: vb95(0x10000000000000000000000000000000000000000) = EXP vb93(0x2), vb91(0xa0)
    0xb96: vb96(0xffffffffffffffffffffffffffffffffffffffff) = SUB vb95(0x10000000000000000000000000000000000000000), vb8f(0x1)
    0xb98: vb98 = AND vad3arg2, vb96(0xffffffffffffffffffffffffffffffffffffffff)
    0xb99: vb99(0x0) = CONST 
    0xb9d: MSTORE vb99(0x0), vb98
    0xb9e: vb9e(0x2) = CONST 
    0xba0: vba0(0x20) = CONST 
    0xba4: MSTORE vba0(0x20), vb9e(0x2)
    0xba5: vba5(0x40) = CONST 
    0xba9: vba9 = SHA3 vb99(0x0), vba5(0x40)
    0xbaa: vbaa = CALLER 
    0xbac: MSTORE vb99(0x0), vbaa
    0xbaf: MSTORE vba0(0x20), vba9
    0xbb1: vbb1 = SHA3 vb99(0x0), vba5(0x40)
    0xbb2: SSTORE vbb1, vb8d_0
    0x68dc: v68dc(0xbb3) = CONST 
    0x68fc: JUMP v68dc(0xbb3)

    Begin block 0xbb3
    prev=[0xad3, 0xb8e], succ=[0xbd4, 0xc23]
    =================================
    0xbb4: vbb4(0x1) = CONST 
    0xbb6: vbb6(0xa0) = CONST 
    0xbb8: vbb8(0x2) = CONST 
    0xbba: vbba(0x10000000000000000000000000000000000000000) = EXP vbb8(0x2), vbb6(0xa0)
    0xbbb: vbbb(0xffffffffffffffffffffffffffffffffffffffff) = SUB vbba(0x10000000000000000000000000000000000000000), vbb4(0x1)
    0xbbd: vbbd = AND vad3arg2, vbbb(0xffffffffffffffffffffffffffffffffffffffff)
    0xbbe: vbbe(0x0) = CONST 
    0xbc2: MSTORE vbbe(0x0), vbbd
    0xbc3: vbc3(0x1) = CONST 
    0xbc5: vbc5(0x20) = CONST 
    0xbc7: MSTORE vbc5(0x20), vbc3(0x1)
    0xbc8: vbc8(0x40) = CONST 
    0xbcb: vbcb = SHA3 vbbe(0x0), vbc8(0x40)
    0xbcc: vbcc = SLOAD vbcb
    0xbce: vbce = GT vad3arg0, vbcc
    0xbcf: vbcf = ISZERO vbce
    0xbd0: vbd0(0xc23) = CONST 
    0xbd3: JUMPI vbd0(0xc23), vbcf

    Begin block 0xbd4
    prev=[0xbb3], succ=[]
    =================================
    0xbd4: vbd4(0x40) = CONST 
    0xbd7: vbd7 = MLOAD vbd4(0x40)
    0xbd8: vbd8(0xe5) = CONST 
    0xbda: vbda(0x2) = CONST 
    0xbdc: vbdc(0x2000000000000000000000000000000000000000000000000000000000) = EXP vbda(0x2), vbd8(0xe5)
    0xbdd: vbdd(0x461bcd) = CONST 
    0xbe1: vbe1(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL vbdd(0x461bcd), vbdc(0x2000000000000000000000000000000000000000000000000000000000)
    0xbe3: MSTORE vbd7, vbe1(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xbe4: vbe4(0x20) = CONST 
    0xbe6: vbe6(0x4) = CONST 
    0xbe9: vbe9 = ADD vbd7, vbe6(0x4)
    0xbea: MSTORE vbe9, vbe4(0x20)
    0xbeb: vbeb(0x1d) = CONST 
    0xbed: vbed(0x24) = CONST 
    0xbf0: vbf0 = ADD vbd7, vbed(0x24)
    0xbf1: MSTORE vbf0, vbeb(0x1d)
    0xbf2: vbf2(0x64732d746f6b656e2d696e73756666696369656e742d62616c616e6365000000) = CONST 
    0xc13: vc13(0x44) = CONST 
    0xc16: vc16 = ADD vbd7, vc13(0x44)
    0xc17: MSTORE vc16, vbf2(0x64732d746f6b656e2d696e73756666696369656e742d62616c616e6365000000)
    0xc19: vc19 = MLOAD vbd4(0x40)
    0xc1d: vc1d = SUB vbd7, vc19
    0xc1e: vc1e(0x64) = CONST 
    0xc20: vc20 = ADD vc1e(0x64), vc1d
    0xc22: REVERT vc19, vc20

    Begin block 0xc23
    prev=[0xbb3], succ=[0xc46]
    =================================
    0xc24: vc24(0x1) = CONST 
    0xc26: vc26(0xa0) = CONST 
    0xc28: vc28(0x2) = CONST 
    0xc2a: vc2a(0x10000000000000000000000000000000000000000) = EXP vc28(0x2), vc26(0xa0)
    0xc2b: vc2b(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc2a(0x10000000000000000000000000000000000000000), vc24(0x1)
    0xc2d: vc2d = AND vad3arg2, vc2b(0xffffffffffffffffffffffffffffffffffffffff)
    0xc2e: vc2e(0x0) = CONST 
    0xc32: MSTORE vc2e(0x0), vc2d
    0xc33: vc33(0x1) = CONST 
    0xc35: vc35(0x20) = CONST 
    0xc37: MSTORE vc35(0x20), vc33(0x1)
    0xc38: vc38(0x40) = CONST 
    0xc3b: vc3b = SHA3 vc2e(0x0), vc38(0x40)
    0xc3c: vc3c = SLOAD vc3b
    0xc3d: vc3d(0xc46) = CONST 
    0xc42: vc42(0x12f1) = CONST 
    0xc45: vc45_0 = CALLPRIVATE vc42(0x12f1), vad3arg0, vc3c, vc3d(0xc46)

    Begin block 0xc46
    prev=[0xc23], succ=[0xc75]
    =================================
    0xc47: vc47(0x1) = CONST 
    0xc49: vc49(0xa0) = CONST 
    0xc4b: vc4b(0x2) = CONST 
    0xc4d: vc4d(0x10000000000000000000000000000000000000000) = EXP vc4b(0x2), vc49(0xa0)
    0xc4e: vc4e(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc4d(0x10000000000000000000000000000000000000000), vc47(0x1)
    0xc51: vc51 = AND vad3arg2, vc4e(0xffffffffffffffffffffffffffffffffffffffff)
    0xc52: vc52(0x0) = CONST 
    0xc56: MSTORE vc52(0x0), vc51
    0xc57: vc57(0x1) = CONST 
    0xc59: vc59(0x20) = CONST 
    0xc5b: MSTORE vc59(0x20), vc57(0x1)
    0xc5c: vc5c(0x40) = CONST 
    0xc60: vc60 = SHA3 vc52(0x0), vc5c(0x40)
    0xc64: SSTORE vc60, vc45_0
    0xc67: vc67 = AND vad3arg1, vc4e(0xffffffffffffffffffffffffffffffffffffffff)
    0xc69: MSTORE vc52(0x0), vc67
    0xc6a: vc6a = SHA3 vc52(0x0), vc5c(0x40)
    0xc6b: vc6b = SLOAD vc6a
    0xc6c: vc6c(0xc75) = CONST 
    0xc71: vc71(0x12fe) = CONST 
    0xc74: vc74_0 = CALLPRIVATE vc71(0x12fe), vad3arg0, vc6b, vc6c(0xc75)

    Begin block 0xc75
    prev=[0xc46], succ=[]
    =================================
    0xc76: vc76(0x1) = CONST 
    0xc78: vc78(0xa0) = CONST 
    0xc7a: vc7a(0x2) = CONST 
    0xc7c: vc7c(0x10000000000000000000000000000000000000000) = EXP vc7a(0x2), vc78(0xa0)
    0xc7d: vc7d(0xffffffffffffffffffffffffffffffffffffffff) = SUB vc7c(0x10000000000000000000000000000000000000000), vc76(0x1)
    0xc80: vc80 = AND vad3arg1, vc7d(0xffffffffffffffffffffffffffffffffffffffff)
    0xc81: vc81(0x0) = CONST 
    0xc85: MSTORE vc81(0x0), vc80
    0xc86: vc86(0x1) = CONST 
    0xc88: vc88(0x20) = CONST 
    0xc8c: MSTORE vc88(0x20), vc86(0x1)
    0xc8d: vc8d(0x40) = CONST 
    0xc92: vc92 = SHA3 vc81(0x0), vc8d(0x40)
    0xc96: SSTORE vc92, vc74_0
    0xc98: vc98 = MLOAD vc8d(0x40)
    0xc9b: MSTORE vc98, vad3arg0
    0xc9d: vc9d = MLOAD vc8d(0x40)
    0xca2: vca2 = AND vad3arg2, vc7d(0xffffffffffffffffffffffffffffffffffffffff)
    0xca4: vca4(0x0) = CONST 
    0xca7: vca7 = MLOAD vca4(0x0)
    0xca8: vca8(0x20) = CONST 
    0xcaa: vcaa(0x1618) = CONST 
    0xcb2: MSTORE vca4(0x0), vca7
    0xcb7: vcb7 = SUB vc98, vc9d
    0xcb8: vcb8 = ADD vcb7, vc88(0x20)
    0xcba: LOG3 vc9d, vcb8, v5ad4c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), vca2, vc80
    0xcbc: vcbc(0x1) = CONST 
    0xcc3: RETURNPRIVATE vad3arg3, vcbc(0x1)
    0x5ad4c: v5ad4c(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 

}

function 0xcc4(vcc4arg0, vcc4arg1) private {
    Begin block 0xcc4
    prev=[], succ=[0xcdc, 0xd2b]
    =================================
    0xcc5: vcc5 = CALLER 
    0xcc6: vcc6(0x0) = CONST 
    0xcca: MSTORE vcc6(0x0), vcc5
    0xccb: vccb(0x7) = CONST 
    0xccd: vccd(0x20) = CONST 
    0xccf: MSTORE vccd(0x20), vccb(0x7)
    0xcd0: vcd0(0x40) = CONST 
    0xcd3: vcd3 = SHA3 vcc6(0x0), vcd0(0x40)
    0xcd4: vcd4 = SLOAD vcd3
    0xcd6: vcd6 = GT vcc4arg0, vcd4
    0xcd7: vcd7 = ISZERO vcd6
    0xcd8: vcd8(0xd2b) = CONST 
    0xcdb: JUMPI vcd8(0xd2b), vcd7

    Begin block 0xcdc
    prev=[0xcc4], succ=[]
    =================================
    0xcdc: vcdc(0x40) = CONST 
    0xcdf: vcdf = MLOAD vcdc(0x40)
    0xce0: vce0(0xe5) = CONST 
    0xce2: vce2(0x2) = CONST 
    0xce4: vce4(0x2000000000000000000000000000000000000000000000000000000000) = EXP vce2(0x2), vce0(0xe5)
    0xce5: vce5(0x461bcd) = CONST 
    0xce9: vce9(0x8c379a000000000000000000000000000000000000000000000000000000000) = MUL vce5(0x461bcd), vce4(0x2000000000000000000000000000000000000000000000000000000000)
    0xceb: MSTORE vcdf, vce9(0x8c379a000000000000000000000000000000000000000000000000000000000)
    0xcec: vcec(0x20) = CONST 
    0xcee: vcee(0x4) = CONST 
    0xcf1: vcf1 = ADD vcdf, vcee(0x4)
    0xcf2: MSTORE vcf1, vcec(0x20)
    0xcf3: vcf3(0x13) = CONST 
    0xcf5: vcf5(0x24) = CONST 
    0xcf8: vcf8 = ADD vcdf, vcf5(0x24)
    0xcf9: MSTORE vcf8, vcf3(0x13)
    0xcfa: vcfa(0x7374616b65734f66206e6f7420656e6f75676800000000000000000000000000) = CONST 
    0xd1b: vd1b(0x44) = CONST 
    0xd1e: vd1e = ADD vcdf, vd1b(0x44)
    0xd1f: MSTORE vd1e, vcfa(0x7374616b65734f66206e6f7420656e6f75676800000000000000000000000000)
    0xd21: vd21 = MLOAD vcdc(0x40)
    0xd25: vd25 = SUB vcdf, vd21
    0xd26: vd26(0x64) = CONST 
    0xd28: vd28 = ADD vd26(0x64), vd25
    0xd2a: REVERT vd21, vd28

    Begin block 0xd2b
    prev=[0xcc4], succ=[0xd34]
    =================================
    0xd2c: vd2c(0xd34) = CONST 
    0xd2f: vd2f = CALLER 
    0xd30: vd30(0x130b) = CONST 
    0xd33: CALLPRIVATE vd30(0x130b), vd2f, vd2c(0xd34)

    Begin block 0xd34
    prev=[0xd2b], succ=[0x190ad]
    =================================
    0xd35: vd35(0x4) = CONST 
    0xd37: vd37 = SLOAD vd35(0x4)
    0xd38: vd38 = CALLER 
    0xd39: vd39(0x0) = CONST 
    0xd3d: MSTORE vd39(0x0), vd38
    0xd3e: vd3e(0x8) = CONST 
    0xd40: vd40(0x20) = CONST 
    0xd44: MSTORE vd40(0x20), vd3e(0x8)
    0xd45: vd45(0x40) = CONST 
    0xd49: vd49 = SHA3 vd39(0x0), vd45(0x40)
    0xd4b: vd4b = SLOAD vd49
    0xd4e: vd4e = MUL vcc4arg0, vd37
    0xd51: vd51 = SUB vd4b, vd4e
    0xd54: SSTORE vd49, vd51
    0xd55: vd55(0x7) = CONST 
    0xd58: MSTORE vd40(0x20), vd55(0x7)
    0xd5c: vd5c = SHA3 vd39(0x0), vd45(0x40)
    0xd5e: vd5e = SLOAD vd5c
    0xd61: vd61 = SUB vd5e, vcc4arg0
    0xd63: SSTORE vd5c, vd61
    0xd64: vd64(0x5) = CONST 
    0xd67: vd67 = SLOAD vd64(0x5)
    0xd6a: vd6a = SUB vd67, vcc4arg0
    0xd6c: SSTORE vd64(0x5), vd6a
    0xd6e: vd6e = MLOAD vd45(0x40)
    0xd71: MSTORE vd6e, vcc4arg0
    0xd73: vd73 = MLOAD vd45(0x40)
    0xd76: vd76(0x85082129d87b2fe11527cb1b3b7a520aeb5aa6913f88a3d8757fe40d1db02fdd) = CONST 
    0xd9b: vd9b = SUB vd6e, vd73
    0xd9e: vd9e = ADD vd40(0x20), vd9b
    0xda0: LOG2 vd73, vd9e, vd76(0x85082129d87b2fe11527cb1b3b7a520aeb5aa6913f88a3d8757fe40d1db02fdd), vd38
    0xda1: vda1(0x190ad) = CONST 
    0xda4: vda4 = ADDRESS 
    0xda5: vda5 = CALLER 
    0xda7: vda7(0x13f5) = CONST 
    0xdaa: CALLPRIVATE vda7(0x13f5), vcc4arg0, vda5, vda4, vda1(0x190ad)

    Begin block 0x190ad
    prev=[0xd34], succ=[]
    =================================
    0x190af: RETURNPRIVATE vcc4arg1

}

function 0xdae(vdaearg0) private {
    Begin block 0xdae
    prev=[], succ=[0xdb7]
    =================================
    0xdaf: vdaf(0xdb7) = CONST 
    0xdb2: vdb2 = CALLER 
    0xdb3: vdb3(0x130b) = CONST 
    0xdb6: CALLPRIVATE vdb3(0x130b), vdb2, vdaf(0xdb7)

    Begin block 0xdb7
    prev=[0xdae], succ=[]
    =================================
    0xdb8: RETURNPRIVATE vdaearg0

}

