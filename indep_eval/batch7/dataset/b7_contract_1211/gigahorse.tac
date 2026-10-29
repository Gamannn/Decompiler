// ---- Gigahorse recovered facts ----
// Contract: b7_contract_1211
// Public functions (65):
//   advisorIssueVesting(address,uint256)  [0x1eff2b2f]
//   advisorVestingDate()  [0x4b86ba8a]
//   advisorVestingSupplyPerTime()  [0xa915713a]
//   advisorVestingTime()  [0x6298124b]
//   advisorVestingTimeAtSupply(uint256)  [0x3474044b]
//   allowance(address,address)  [0xdd62ed3e]
//   approvals(address,address)  [0xa32ce11e]
//   approve(address,uint256)  [0x95ea7b3]
//   balanceOf(address)  [0x70a08231]
//   balances(address)  [0x27e235e3]
//   bdevIssue(address,uint256)  [0x410e05b3]
//   burnToken(uint256)  [0x7b47ec1a]
//   burnTokenSupply()  [0x22b0aa47]
//   close()  [0x43d726d6]
//   decimals()  [0x313ce567]
//   endSale()  [0x380d831b]
//   endSaleTime()  [0x58371ccd]
//   fallback()  [0x00000000]
//   issuer()  [0x1d143848]
//   manager()  [0x481c6a75]
//   master()  [0xee97f7f3]
//   maxAdvisorSupply()  [0xa711b664]
//   maxBdevSupply()  [0x9447cca0]
//   maxMktSupply()  [0xa4381450]
//   maxReserveSupply()  [0xcffb47cf]
//   maxRndSupply()  [0x95ecb450]
//   maxSaleSupply()  [0xb29418d5]
//   maxTeamSupply()  [0x4b2596c7]
//   maxTotalSupply()  [0x2ab4d052]
//   mktIssue(address,uint256)  [0xc57c7b62]
//   name()  [0x6fdde03]
//   privateFirstWallet(address)  [0x6f5d75c7]
//   privateIssue(address,uint256)  [0xe3c9563]
//   privateIssuedSale()  [0x45b781b3]
//   privateSecondWallet(address)  [0xb6e2d313]
//   privateUnlock(address)  [0xd8f5d098]
//   publicIssue(address,uint256)  [0xdc60457c]
//   publicIssuedSale()  [0x882e17f6]
//   reserveIssue(address,uint256)  [0x7f3a2472]
//   rndIssue(address,uint256)  [0x805d2679]
//   saleTime()  [0x1596facb]
//   setTokenLock()  [0x8ece19f6]
//   setTokenUnlock()  [0x84300859]
//   symbol()  [0x95d89b41]
//   teamIssueVesting(address,uint256)  [0x4168de57]
//   teamVestingDate()  [0xf98ed23f]
//   teamVestingSupplyPerTime()  [0x53b37a04]
//   teamVestingTime()  [0xb35c7218]
//   teamVestingTimeAtSupply(uint256)  [0xb3ddbab4]
//   tokenIssuedAdvisor()  [0xa04d4aa2]
//   tokenIssuedBdev()  [0x55bd5e8e]
//   tokenIssuedMkt()  [0xde85a4a9]
//   tokenIssuedReserve()  [0xf73997b5]
//   tokenIssuedRnd()  [0x9f346761]
//   tokenIssuedSale()  [0x206bc0a0]
//   tokenIssuedTeam()  [0xcfa15bcd]
//   tokenLock()  [0xe718234d]
//   totalSupply()  [0x18160ddd]
//   totalTokenSupply()  [0x1ca8b6cb]
//   transfer(address,uint256)  [0xa9059cbb]
//   transferFrom(address,address,uint256)  [0x23b872dd]
//   transferIssuer(address)  [0x6849cb9d]
//   transferManager(address)  [0xba0e930a]
//   transferMastership(address)  [0xc3f59687]
//   withdrawTokens(address,uint256,uint256)  [0x4c1d1fde]
// Storage (26 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, bytes 0-19, width 20 bytes (address-sized)   [stor0x1_0_19]
//   slot 0x2, bytes 0-19, width 20 bytes (address-sized)   [stor0x2_0_19]
//   slot 0x3, type: string   [from StorageOffset_Type]
//   slot 0x4, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x4]
//   slot 0x5, type: string   [from StorageOffset_Type]
//   slot 0x6, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x6]
//   slot 0x7, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x7]
//   slot 0x8, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x8]
//   slot 0x9, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x9]
//   slot 0xa, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xa]
//   slot 0xb, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xb]
//   slot 0xc, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xc]
//   slot 0xd, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xd]
//   slot 0xe, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xe]
//   slot 0xf, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0xf]
//   slot 0x10, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x10]
//   slot 0x11, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x12, type: mapping (uint256 => mapping (uint256 => uint256))   [from StorageOffset_Type]
//   slot 0x13, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x14, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x15, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x16, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x17, bytes 0-0, width 1 byte (bool/uint8-sized)   [stor0x17_0_0]
//   slot 0x17, bytes 1-1, width 1 byte (bool/uint8-sized)   [stor0x17_1_1]
//   slot 0x18, bytes 0-31, width 32 bytes (uint256/bytes32-sized)   [stor0x18]
// Access-guarded functions (19):
//   advisorIssueVesting(address,uint256) guarded by 0x11
//   advisorIssueVesting(address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   approve(address,uint256) guarded by 0x11
//   bdevIssue(address,uint256) guarded by 0x11
//   bdevIssue(address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   burnToken(uint256) guarded by 0x11
//   burnToken(uint256) guarded by stor0x2_0_19 [owner/access-guarded]
//   close() guarded by stor0x0_0_19 [owner/access-guarded]
//   mktIssue(address,uint256) guarded by 0x11
//   mktIssue(address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   privateIssue(address,uint256) guarded by 0x11
//   privateIssue(address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   privateUnlock(address) guarded by 0x11
//   privateUnlock(address) guarded by stor0x2_0_19 [owner/access-guarded]
//   publicIssue(address,uint256) guarded by 0x11
//   publicIssue(address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   reserveIssue(address,uint256) guarded by 0x11
//   reserveIssue(address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   rndIssue(address,uint256) guarded by 0x11
//   rndIssue(address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   setTokenLock() guarded by stor0x2_0_19 [owner/access-guarded]
//   setTokenUnlock() guarded by stor0x2_0_19 [owner/access-guarded]
//   teamIssueVesting(address,uint256) guarded by 0x11
//   teamIssueVesting(address,uint256) guarded by stor0x1_0_19 [owner/access-guarded]
//   transfer(address,uint256) guarded by 0x11
//   transferFrom(address,address,uint256) guarded by 0x12
//   transferIssuer(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferManager(address) guarded by stor0x0_0_19 [owner/access-guarded]
//   transferMastership(address) guarded by stor0x0_0_19 [owner/access-guarded]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0xd, 0x78968]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x4: MSTORE v2(0x40), v0(0x80)
    0x5: v5(0x4) = CONST 
    0x7: v7 = CALLDATASIZE 
    0x8: v8 = LT v7, v5(0x4)
    0x4ff68: v4ff68(0x78968) = CONST 
    0x4ff88: JUMPI v4ff68(0x78968), v8

    Begin block 0xd
    prev=[0x0], succ=[0x3b, 0x79368]
    =================================
    0xd: vd(0x0) = CONST 
    0xf: vf = CALLDATALOAD vd(0x0)
    0x10: v10(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2f: v2f = DIV vf, v10(0x100000000000000000000000000000000000000000000000000000000)
    0x31: v31(0x6fdde03) = CONST 
    0x36: v36 = EQ v31(0x6fdde03), v2f
    0x50968: v50968(0x79368) = CONST 
    0x50988: JUMPI v50968(0x79368), v36

    Begin block 0x3b
    prev=[0xd], succ=[0x46, 0x79d68]
    =================================
    0x3c: v3c(0x95ea7b3) = CONST 
    0x41: v41 = EQ v3c(0x95ea7b3), v2f
    0x51368: v51368(0x79d68) = CONST 
    0x51388: JUMPI v51368(0x79d68), v41

    Begin block 0x46
    prev=[0x3b], succ=[0x51, 0x7a768]
    =================================
    0x47: v47(0xe3c9563) = CONST 
    0x4c: v4c = EQ v47(0xe3c9563), v2f
    0x51d68: v51d68(0x7a768) = CONST 
    0x51d88: JUMPI v51d68(0x7a768), v4c

    Begin block 0x51
    prev=[0x46], succ=[0x5c, 0x7b168]
    =================================
    0x52: v52(0x1596facb) = CONST 
    0x57: v57 = EQ v52(0x1596facb), v2f
    0x52768: v52768(0x7b168) = CONST 
    0x52788: JUMPI v52768(0x7b168), v57

    Begin block 0x5c
    prev=[0x51], succ=[0x67, 0x7bb68]
    =================================
    0x5d: v5d(0x18160ddd) = CONST 
    0x62: v62 = EQ v5d(0x18160ddd), v2f
    0x53168: v53168(0x7bb68) = CONST 
    0x53188: JUMPI v53168(0x7bb68), v62

    Begin block 0x67
    prev=[0x5c], succ=[0x72, 0x7c568]
    =================================
    0x68: v68(0x1ca8b6cb) = CONST 
    0x6d: v6d = EQ v68(0x1ca8b6cb), v2f
    0x53b68: v53b68(0x7c568) = CONST 
    0x53b88: JUMPI v53b68(0x7c568), v6d

    Begin block 0x72
    prev=[0x67], succ=[0x7d, 0x7cf68]
    =================================
    0x73: v73(0x1d143848) = CONST 
    0x78: v78 = EQ v73(0x1d143848), v2f
    0x54568: v54568(0x7cf68) = CONST 
    0x54588: JUMPI v54568(0x7cf68), v78

    Begin block 0x7d
    prev=[0x72], succ=[0x88, 0x7d968]
    =================================
    0x7e: v7e(0x1eff2b2f) = CONST 
    0x83: v83 = EQ v7e(0x1eff2b2f), v2f
    0x54f68: v54f68(0x7d968) = CONST 
    0x54f88: JUMPI v54f68(0x7d968), v83

    Begin block 0x88
    prev=[0x7d], succ=[0x93, 0x7e368]
    =================================
    0x89: v89(0x206bc0a0) = CONST 
    0x8e: v8e = EQ v89(0x206bc0a0), v2f
    0x55968: v55968(0x7e368) = CONST 
    0x55988: JUMPI v55968(0x7e368), v8e

    Begin block 0x93
    prev=[0x88], succ=[0x9e, 0x7ed68]
    =================================
    0x94: v94(0x22b0aa47) = CONST 
    0x99: v99 = EQ v94(0x22b0aa47), v2f
    0x56368: v56368(0x7ed68) = CONST 
    0x56388: JUMPI v56368(0x7ed68), v99

    Begin block 0x9e
    prev=[0x93], succ=[0xa9, 0x7f768]
    =================================
    0x9f: v9f(0x23b872dd) = CONST 
    0xa4: va4 = EQ v9f(0x23b872dd), v2f
    0x56d68: v56d68(0x7f768) = CONST 
    0x56d88: JUMPI v56d68(0x7f768), va4

    Begin block 0xa9
    prev=[0x9e], succ=[0xb4, 0x80168]
    =================================
    0xaa: vaa(0x27e235e3) = CONST 
    0xaf: vaf = EQ vaa(0x27e235e3), v2f
    0x57768: v57768(0x80168) = CONST 
    0x57788: JUMPI v57768(0x80168), vaf

    Begin block 0xb4
    prev=[0xa9], succ=[0xbf, 0x80b68]
    =================================
    0xb5: vb5(0x2ab4d052) = CONST 
    0xba: vba = EQ vb5(0x2ab4d052), v2f
    0x58168: v58168(0x80b68) = CONST 
    0x58188: JUMPI v58168(0x80b68), vba

    Begin block 0xbf
    prev=[0xb4], succ=[0xca, 0x81568]
    =================================
    0xc0: vc0(0x313ce567) = CONST 
    0xc5: vc5 = EQ vc0(0x313ce567), v2f
    0x58b68: v58b68(0x81568) = CONST 
    0x58b88: JUMPI v58b68(0x81568), vc5

    Begin block 0xca
    prev=[0xbf], succ=[0xd5, 0x81f68]
    =================================
    0xcb: vcb(0x3474044b) = CONST 
    0xd0: vd0 = EQ vcb(0x3474044b), v2f
    0x59568: v59568(0x81f68) = CONST 
    0x59588: JUMPI v59568(0x81f68), vd0

    Begin block 0xd5
    prev=[0xca], succ=[0xe0, 0x82968]
    =================================
    0xd6: vd6(0x380d831b) = CONST 
    0xdb: vdb = EQ vd6(0x380d831b), v2f
    0x59f68: v59f68(0x82968) = CONST 
    0x59f88: JUMPI v59f68(0x82968), vdb

    Begin block 0xe0
    prev=[0xd5], succ=[0xeb, 0x83368]
    =================================
    0xe1: ve1(0x410e05b3) = CONST 
    0xe6: ve6 = EQ ve1(0x410e05b3), v2f
    0x5a968: v5a968(0x83368) = CONST 
    0x5a988: JUMPI v5a968(0x83368), ve6

    Begin block 0xeb
    prev=[0xe0], succ=[0xf6, 0x83d68]
    =================================
    0xec: vec(0x4168de57) = CONST 
    0xf1: vf1 = EQ vec(0x4168de57), v2f
    0x5b368: v5b368(0x83d68) = CONST 
    0x5b388: JUMPI v5b368(0x83d68), vf1

    Begin block 0xf6
    prev=[0xeb], succ=[0x101, 0x84768]
    =================================
    0xf7: vf7(0x43d726d6) = CONST 
    0xfc: vfc = EQ vf7(0x43d726d6), v2f
    0x5bd68: v5bd68(0x84768) = CONST 
    0x5bd88: JUMPI v5bd68(0x84768), vfc

    Begin block 0x101
    prev=[0xf6], succ=[0x10c, 0x85168]
    =================================
    0x102: v102(0x45b781b3) = CONST 
    0x107: v107 = EQ v102(0x45b781b3), v2f
    0x5c768: v5c768(0x85168) = CONST 
    0x5c788: JUMPI v5c768(0x85168), v107

    Begin block 0x10c
    prev=[0x101], succ=[0x117, 0x85b68]
    =================================
    0x10d: v10d(0x481c6a75) = CONST 
    0x112: v112 = EQ v10d(0x481c6a75), v2f
    0x5d168: v5d168(0x85b68) = CONST 
    0x5d188: JUMPI v5d168(0x85b68), v112

    Begin block 0x117
    prev=[0x10c], succ=[0x122, 0x86568]
    =================================
    0x118: v118(0x4b2596c7) = CONST 
    0x11d: v11d = EQ v118(0x4b2596c7), v2f
    0x5db68: v5db68(0x86568) = CONST 
    0x5db88: JUMPI v5db68(0x86568), v11d

    Begin block 0x122
    prev=[0x117], succ=[0x12d, 0x86f68]
    =================================
    0x123: v123(0x4b86ba8a) = CONST 
    0x128: v128 = EQ v123(0x4b86ba8a), v2f
    0x5e568: v5e568(0x86f68) = CONST 
    0x5e588: JUMPI v5e568(0x86f68), v128

    Begin block 0x12d
    prev=[0x122], succ=[0x138, 0x87968]
    =================================
    0x12e: v12e(0x4c1d1fde) = CONST 
    0x133: v133 = EQ v12e(0x4c1d1fde), v2f
    0x5ef68: v5ef68(0x87968) = CONST 
    0x5ef88: JUMPI v5ef68(0x87968), v133

    Begin block 0x138
    prev=[0x12d], succ=[0x143, 0x88368]
    =================================
    0x139: v139(0x53b37a04) = CONST 
    0x13e: v13e = EQ v139(0x53b37a04), v2f
    0x5f968: v5f968(0x88368) = CONST 
    0x5f988: JUMPI v5f968(0x88368), v13e

    Begin block 0x143
    prev=[0x138], succ=[0x14e, 0x88d68]
    =================================
    0x144: v144(0x55bd5e8e) = CONST 
    0x149: v149 = EQ v144(0x55bd5e8e), v2f
    0x60368: v60368(0x88d68) = CONST 
    0x60388: JUMPI v60368(0x88d68), v149

    Begin block 0x14e
    prev=[0x143], succ=[0x159, 0x89768]
    =================================
    0x14f: v14f(0x58371ccd) = CONST 
    0x154: v154 = EQ v14f(0x58371ccd), v2f
    0x60d68: v60d68(0x89768) = CONST 
    0x60d88: JUMPI v60d68(0x89768), v154

    Begin block 0x159
    prev=[0x14e], succ=[0x164, 0x8a168]
    =================================
    0x15a: v15a(0x6298124b) = CONST 
    0x15f: v15f = EQ v15a(0x6298124b), v2f
    0x61768: v61768(0x8a168) = CONST 
    0x61788: JUMPI v61768(0x8a168), v15f

    Begin block 0x164
    prev=[0x159], succ=[0x16f, 0x8ab68]
    =================================
    0x165: v165(0x6849cb9d) = CONST 
    0x16a: v16a = EQ v165(0x6849cb9d), v2f
    0x62168: v62168(0x8ab68) = CONST 
    0x62188: JUMPI v62168(0x8ab68), v16a

    Begin block 0x16f
    prev=[0x164], succ=[0x17a, 0x8b568]
    =================================
    0x170: v170(0x6f5d75c7) = CONST 
    0x175: v175 = EQ v170(0x6f5d75c7), v2f
    0x62b68: v62b68(0x8b568) = CONST 
    0x62b88: JUMPI v62b68(0x8b568), v175

    Begin block 0x17a
    prev=[0x16f], succ=[0x185, 0x8bf68]
    =================================
    0x17b: v17b(0x70a08231) = CONST 
    0x180: v180 = EQ v17b(0x70a08231), v2f
    0x63568: v63568(0x8bf68) = CONST 
    0x63588: JUMPI v63568(0x8bf68), v180

    Begin block 0x185
    prev=[0x17a], succ=[0x190, 0x8c968]
    =================================
    0x186: v186(0x7b47ec1a) = CONST 
    0x18b: v18b = EQ v186(0x7b47ec1a), v2f
    0x63f68: v63f68(0x8c968) = CONST 
    0x63f88: JUMPI v63f68(0x8c968), v18b

    Begin block 0x190
    prev=[0x185], succ=[0x19b, 0x8d368]
    =================================
    0x191: v191(0x7f3a2472) = CONST 
    0x196: v196 = EQ v191(0x7f3a2472), v2f
    0x64968: v64968(0x8d368) = CONST 
    0x64988: JUMPI v64968(0x8d368), v196

    Begin block 0x19b
    prev=[0x190], succ=[0x1a6, 0x8dd68]
    =================================
    0x19c: v19c(0x805d2679) = CONST 
    0x1a1: v1a1 = EQ v19c(0x805d2679), v2f
    0x65368: v65368(0x8dd68) = CONST 
    0x65388: JUMPI v65368(0x8dd68), v1a1

    Begin block 0x1a6
    prev=[0x19b], succ=[0x1b1, 0x8e768]
    =================================
    0x1a7: v1a7(0x84300859) = CONST 
    0x1ac: v1ac = EQ v1a7(0x84300859), v2f
    0x65d68: v65d68(0x8e768) = CONST 
    0x65d88: JUMPI v65d68(0x8e768), v1ac

    Begin block 0x1b1
    prev=[0x1a6], succ=[0x1bc, 0x8f168]
    =================================
    0x1b2: v1b2(0x882e17f6) = CONST 
    0x1b7: v1b7 = EQ v1b2(0x882e17f6), v2f
    0x66768: v66768(0x8f168) = CONST 
    0x66788: JUMPI v66768(0x8f168), v1b7

    Begin block 0x1bc
    prev=[0x1b1], succ=[0x1c7, 0x8fb68]
    =================================
    0x1bd: v1bd(0x8ece19f6) = CONST 
    0x1c2: v1c2 = EQ v1bd(0x8ece19f6), v2f
    0x67168: v67168(0x8fb68) = CONST 
    0x67188: JUMPI v67168(0x8fb68), v1c2

    Begin block 0x1c7
    prev=[0x1bc], succ=[0x1d2, 0x90568]
    =================================
    0x1c8: v1c8(0x9447cca0) = CONST 
    0x1cd: v1cd = EQ v1c8(0x9447cca0), v2f
    0x67b68: v67b68(0x90568) = CONST 
    0x67b88: JUMPI v67b68(0x90568), v1cd

    Begin block 0x1d2
    prev=[0x1c7], succ=[0x1dd, 0x90f68]
    =================================
    0x1d3: v1d3(0x95d89b41) = CONST 
    0x1d8: v1d8 = EQ v1d3(0x95d89b41), v2f
    0x68568: v68568(0x90f68) = CONST 
    0x68588: JUMPI v68568(0x90f68), v1d8

    Begin block 0x1dd
    prev=[0x1d2], succ=[0x1e8, 0x91968]
    =================================
    0x1de: v1de(0x95ecb450) = CONST 
    0x1e3: v1e3 = EQ v1de(0x95ecb450), v2f
    0x68f68: v68f68(0x91968) = CONST 
    0x68f88: JUMPI v68f68(0x91968), v1e3

    Begin block 0x1e8
    prev=[0x1dd], succ=[0x1f3, 0x92368]
    =================================
    0x1e9: v1e9(0x9f346761) = CONST 
    0x1ee: v1ee = EQ v1e9(0x9f346761), v2f
    0x69968: v69968(0x92368) = CONST 
    0x69988: JUMPI v69968(0x92368), v1ee

    Begin block 0x1f3
    prev=[0x1e8], succ=[0x1fe, 0x92d68]
    =================================
    0x1f4: v1f4(0xa04d4aa2) = CONST 
    0x1f9: v1f9 = EQ v1f4(0xa04d4aa2), v2f
    0x6a368: v6a368(0x92d68) = CONST 
    0x6a388: JUMPI v6a368(0x92d68), v1f9

    Begin block 0x1fe
    prev=[0x1f3], succ=[0x209, 0x93768]
    =================================
    0x1ff: v1ff(0xa32ce11e) = CONST 
    0x204: v204 = EQ v1ff(0xa32ce11e), v2f
    0x6ad68: v6ad68(0x93768) = CONST 
    0x6ad88: JUMPI v6ad68(0x93768), v204

    Begin block 0x209
    prev=[0x1fe], succ=[0x214, 0x94168]
    =================================
    0x20a: v20a(0xa4381450) = CONST 
    0x20f: v20f = EQ v20a(0xa4381450), v2f
    0x6b768: v6b768(0x94168) = CONST 
    0x6b788: JUMPI v6b768(0x94168), v20f

    Begin block 0x214
    prev=[0x209], succ=[0x21f, 0x94b68]
    =================================
    0x215: v215(0xa711b664) = CONST 
    0x21a: v21a = EQ v215(0xa711b664), v2f
    0x6c168: v6c168(0x94b68) = CONST 
    0x6c188: JUMPI v6c168(0x94b68), v21a

    Begin block 0x21f
    prev=[0x214], succ=[0x22a, 0x95568]
    =================================
    0x220: v220(0xa9059cbb) = CONST 
    0x225: v225 = EQ v220(0xa9059cbb), v2f
    0x6cb68: v6cb68(0x95568) = CONST 
    0x6cb88: JUMPI v6cb68(0x95568), v225

    Begin block 0x22a
    prev=[0x21f], succ=[0x235, 0x95f68]
    =================================
    0x22b: v22b(0xa915713a) = CONST 
    0x230: v230 = EQ v22b(0xa915713a), v2f
    0x6d568: v6d568(0x95f68) = CONST 
    0x6d588: JUMPI v6d568(0x95f68), v230

    Begin block 0x235
    prev=[0x22a], succ=[0x240, 0x96968]
    =================================
    0x236: v236(0xb29418d5) = CONST 
    0x23b: v23b = EQ v236(0xb29418d5), v2f
    0x6df68: v6df68(0x96968) = CONST 
    0x6df88: JUMPI v6df68(0x96968), v23b

    Begin block 0x240
    prev=[0x235], succ=[0x24b, 0x97368]
    =================================
    0x241: v241(0xb35c7218) = CONST 
    0x246: v246 = EQ v241(0xb35c7218), v2f
    0x6e968: v6e968(0x97368) = CONST 
    0x6e988: JUMPI v6e968(0x97368), v246

    Begin block 0x24b
    prev=[0x240], succ=[0x256, 0x97d68]
    =================================
    0x24c: v24c(0xb3ddbab4) = CONST 
    0x251: v251 = EQ v24c(0xb3ddbab4), v2f
    0x6f368: v6f368(0x97d68) = CONST 
    0x6f388: JUMPI v6f368(0x97d68), v251

    Begin block 0x256
    prev=[0x24b], succ=[0x261, 0x98768]
    =================================
    0x257: v257(0xb6e2d313) = CONST 
    0x25c: v25c = EQ v257(0xb6e2d313), v2f
    0x6fd68: v6fd68(0x98768) = CONST 
    0x6fd88: JUMPI v6fd68(0x98768), v25c

    Begin block 0x261
    prev=[0x256], succ=[0x26c, 0x99168]
    =================================
    0x262: v262(0xba0e930a) = CONST 
    0x267: v267 = EQ v262(0xba0e930a), v2f
    0x70768: v70768(0x99168) = CONST 
    0x70788: JUMPI v70768(0x99168), v267

    Begin block 0x26c
    prev=[0x261], succ=[0x277, 0x99b68]
    =================================
    0x26d: v26d(0xc3f59687) = CONST 
    0x272: v272 = EQ v26d(0xc3f59687), v2f
    0x71168: v71168(0x99b68) = CONST 
    0x71188: JUMPI v71168(0x99b68), v272

    Begin block 0x277
    prev=[0x26c], succ=[0x282, 0x9a568]
    =================================
    0x278: v278(0xc57c7b62) = CONST 
    0x27d: v27d = EQ v278(0xc57c7b62), v2f
    0x71b68: v71b68(0x9a568) = CONST 
    0x71b88: JUMPI v71b68(0x9a568), v27d

    Begin block 0x282
    prev=[0x277], succ=[0x28d, 0x9af68]
    =================================
    0x283: v283(0xcfa15bcd) = CONST 
    0x288: v288 = EQ v283(0xcfa15bcd), v2f
    0x72568: v72568(0x9af68) = CONST 
    0x72588: JUMPI v72568(0x9af68), v288

    Begin block 0x28d
    prev=[0x282], succ=[0x298, 0x9b968]
    =================================
    0x28e: v28e(0xcffb47cf) = CONST 
    0x293: v293 = EQ v28e(0xcffb47cf), v2f
    0x72f68: v72f68(0x9b968) = CONST 
    0x72f88: JUMPI v72f68(0x9b968), v293

    Begin block 0x298
    prev=[0x28d], succ=[0x2a3, 0x9c368]
    =================================
    0x299: v299(0xd8f5d098) = CONST 
    0x29e: v29e = EQ v299(0xd8f5d098), v2f
    0x73968: v73968(0x9c368) = CONST 
    0x73988: JUMPI v73968(0x9c368), v29e

    Begin block 0x2a3
    prev=[0x298], succ=[0x2ae, 0x9cd68]
    =================================
    0x2a4: v2a4(0xdc60457c) = CONST 
    0x2a9: v2a9 = EQ v2a4(0xdc60457c), v2f
    0x74368: v74368(0x9cd68) = CONST 
    0x74388: JUMPI v74368(0x9cd68), v2a9

    Begin block 0x2ae
    prev=[0x2a3], succ=[0x2b9, 0x9d768]
    =================================
    0x2af: v2af(0xdd62ed3e) = CONST 
    0x2b4: v2b4 = EQ v2af(0xdd62ed3e), v2f
    0x74d68: v74d68(0x9d768) = CONST 
    0x74d88: JUMPI v74d68(0x9d768), v2b4

    Begin block 0x2b9
    prev=[0x2ae], succ=[0x2c4, 0x9e168]
    =================================
    0x2ba: v2ba(0xde85a4a9) = CONST 
    0x2bf: v2bf = EQ v2ba(0xde85a4a9), v2f
    0x75768: v75768(0x9e168) = CONST 
    0x75788: JUMPI v75768(0x9e168), v2bf

    Begin block 0x2c4
    prev=[0x2b9], succ=[0x2cf, 0x9eb68]
    =================================
    0x2c5: v2c5(0xe718234d) = CONST 
    0x2ca: v2ca = EQ v2c5(0xe718234d), v2f
    0x76168: v76168(0x9eb68) = CONST 
    0x76188: JUMPI v76168(0x9eb68), v2ca

    Begin block 0x2cf
    prev=[0x2c4], succ=[0x2da, 0x9f568]
    =================================
    0x2d0: v2d0(0xee97f7f3) = CONST 
    0x2d5: v2d5 = EQ v2d0(0xee97f7f3), v2f
    0x76b68: v76b68(0x9f568) = CONST 
    0x76b88: JUMPI v76b68(0x9f568), v2d5

    Begin block 0x2da
    prev=[0x2cf], succ=[0x2e5, 0x9ff68]
    =================================
    0x2db: v2db(0xf73997b5) = CONST 
    0x2e0: v2e0 = EQ v2db(0xf73997b5), v2f
    0x77568: v77568(0x9ff68) = CONST 
    0x77588: JUMPI v77568(0x9ff68), v2e0

    Begin block 0x2e5
    prev=[0x2da], succ=[0x78968, 0xa0968]
    =================================
    0x2e6: v2e6(0xf98ed23f) = CONST 
    0x2eb: v2eb = EQ v2e6(0xf98ed23f), v2f
    0x77f68: v77f68(0xa0968) = CONST 
    0x77f88: JUMPI v77f68(0xa0968), v2eb

    Begin block 0x78968
    prev=[0x0, 0x2e5], succ=[]
    =================================
    0x78988: v78988(0x2f0) = CONST 
    0x789a8: CALLPRIVATE v78988(0x2f0)

    Begin block 0xa0968
    prev=[0x2e5], succ=[]
    =================================
    0xa0988: va0988(0x13ce) = CONST 
    0xa09a8: CALLPRIVATE va0988(0x13ce)

    Begin block 0x9ff68
    prev=[0x2da], succ=[]
    =================================
    0x9ff88: v9ff88(0x13a3) = CONST 
    0x9ffa8: CALLPRIVATE v9ff88(0x13a3)

    Begin block 0x9f568
    prev=[0x2cf], succ=[]
    =================================
    0x9f588: v9f588(0x134c) = CONST 
    0x9f5a8: CALLPRIVATE v9f588(0x134c)

    Begin block 0x9eb68
    prev=[0x2c4], succ=[]
    =================================
    0x9eb88: v9eb88(0x131d) = CONST 
    0x9eba8: CALLPRIVATE v9eb88(0x131d)

    Begin block 0x9e168
    prev=[0x2b9], succ=[]
    =================================
    0x9e188: v9e188(0x12f2) = CONST 
    0x9e1a8: CALLPRIVATE v9e188(0x12f2)

    Begin block 0x9d768
    prev=[0x2ae], succ=[]
    =================================
    0x9d788: v9d788(0x126d) = CONST 
    0x9d7a8: CALLPRIVATE v9d788(0x126d)

    Begin block 0x9cd68
    prev=[0x2a3], succ=[]
    =================================
    0x9cd88: v9cd88(0x1212) = CONST 
    0x9cda8: CALLPRIVATE v9cd88(0x1212)

    Begin block 0x9c368
    prev=[0x298], succ=[]
    =================================
    0x9c388: v9c388(0x11c1) = CONST 
    0x9c3a8: CALLPRIVATE v9c388(0x11c1)

    Begin block 0x9b968
    prev=[0x28d], succ=[]
    =================================
    0x9b988: v9b988(0x1196) = CONST 
    0x9b9a8: CALLPRIVATE v9b988(0x1196)

    Begin block 0x9af68
    prev=[0x282], succ=[]
    =================================
    0x9af88: v9af88(0x116b) = CONST 
    0x9afa8: CALLPRIVATE v9af88(0x116b)

    Begin block 0x9a568
    prev=[0x277], succ=[]
    =================================
    0x9a588: v9a588(0x1110) = CONST 
    0x9a5a8: CALLPRIVATE v9a588(0x1110)

    Begin block 0x99b68
    prev=[0x26c], succ=[]
    =================================
    0x99b88: v99b88(0x10bf) = CONST 
    0x99ba8: CALLPRIVATE v99b88(0x10bf)

    Begin block 0x99168
    prev=[0x261], succ=[]
    =================================
    0x99188: v99188(0x106e) = CONST 
    0x991a8: CALLPRIVATE v99188(0x106e)

    Begin block 0x98768
    prev=[0x256], succ=[]
    =================================
    0x98788: v98788(0x1009) = CONST 
    0x987a8: CALLPRIVATE v98788(0x1009)

    Begin block 0x97d68
    prev=[0x24b], succ=[]
    =================================
    0x97d88: v97d88(0xfba) = CONST 
    0x97da8: CALLPRIVATE v97d88(0xfba)

    Begin block 0x97368
    prev=[0x240], succ=[]
    =================================
    0x97388: v97388(0xf8f) = CONST 
    0x973a8: CALLPRIVATE v97388(0xf8f)

    Begin block 0x96968
    prev=[0x235], succ=[]
    =================================
    0x96988: v96988(0xf64) = CONST 
    0x969a8: CALLPRIVATE v96988(0xf64)

    Begin block 0x95f68
    prev=[0x22a], succ=[]
    =================================
    0x95f88: v95f88(0xf39) = CONST 
    0x95fa8: CALLPRIVATE v95f88(0xf39)

    Begin block 0x95568
    prev=[0x21f], succ=[]
    =================================
    0x95588: v95588(0xec6) = CONST 
    0x955a8: CALLPRIVATE v95588(0xec6)

    Begin block 0x94b68
    prev=[0x214], succ=[]
    =================================
    0x94b88: v94b88(0xe9b) = CONST 
    0x94ba8: CALLPRIVATE v94b88(0xe9b)

    Begin block 0x94168
    prev=[0x209], succ=[]
    =================================
    0x94188: v94188(0xe70) = CONST 
    0x941a8: CALLPRIVATE v94188(0xe70)

    Begin block 0x93768
    prev=[0x1fe], succ=[]
    =================================
    0x93788: v93788(0xdeb) = CONST 
    0x937a8: CALLPRIVATE v93788(0xdeb)

    Begin block 0x92d68
    prev=[0x1f3], succ=[]
    =================================
    0x92d88: v92d88(0xdc0) = CONST 
    0x92da8: CALLPRIVATE v92d88(0xdc0)

    Begin block 0x92368
    prev=[0x1e8], succ=[]
    =================================
    0x92388: v92388(0xd95) = CONST 
    0x923a8: CALLPRIVATE v92388(0xd95)

    Begin block 0x91968
    prev=[0x1dd], succ=[]
    =================================
    0x91988: v91988(0xd6a) = CONST 
    0x919a8: CALLPRIVATE v91988(0xd6a)

    Begin block 0x90f68
    prev=[0x1d2], succ=[]
    =================================
    0x90f88: v90f88(0xcda) = CONST 
    0x90fa8: CALLPRIVATE v90f88(0xcda)

    Begin block 0x90568
    prev=[0x1c7], succ=[]
    =================================
    0x90588: v90588(0xcaf) = CONST 
    0x905a8: CALLPRIVATE v90588(0xcaf)

    Begin block 0x8fb68
    prev=[0x1bc], succ=[]
    =================================
    0x8fb88: v8fb88(0xc98) = CONST 
    0x8fba8: CALLPRIVATE v8fb88(0xc98)

    Begin block 0x8f168
    prev=[0x1b1], succ=[]
    =================================
    0x8f188: v8f188(0xc6d) = CONST 
    0x8f1a8: CALLPRIVATE v8f188(0xc6d)

    Begin block 0x8e768
    prev=[0x1a6], succ=[]
    =================================
    0x8e788: v8e788(0xc56) = CONST 
    0x8e7a8: CALLPRIVATE v8e788(0xc56)

    Begin block 0x8dd68
    prev=[0x19b], succ=[]
    =================================
    0x8dd88: v8dd88(0xbfb) = CONST 
    0x8dda8: CALLPRIVATE v8dd88(0xbfb)

    Begin block 0x8d368
    prev=[0x190], succ=[]
    =================================
    0x8d388: v8d388(0xba0) = CONST 
    0x8d3a8: CALLPRIVATE v8d388(0xba0)

    Begin block 0x8c968
    prev=[0x185], succ=[]
    =================================
    0x8c988: v8c988(0xb65) = CONST 
    0x8c9a8: CALLPRIVATE v8c988(0xb65)

    Begin block 0x8bf68
    prev=[0x17a], succ=[]
    =================================
    0x8bf88: v8bf88(0xb00) = CONST 
    0x8bfa8: CALLPRIVATE v8bf88(0xb00)

    Begin block 0x8b568
    prev=[0x16f], succ=[]
    =================================
    0x8b588: v8b588(0xa9b) = CONST 
    0x8b5a8: CALLPRIVATE v8b588(0xa9b)

    Begin block 0x8ab68
    prev=[0x164], succ=[]
    =================================
    0x8ab88: v8ab88(0xa4a) = CONST 
    0x8aba8: CALLPRIVATE v8ab88(0xa4a)

    Begin block 0x8a168
    prev=[0x159], succ=[]
    =================================
    0x8a188: v8a188(0xa1f) = CONST 
    0x8a1a8: CALLPRIVATE v8a188(0xa1f)

    Begin block 0x89768
    prev=[0x14e], succ=[]
    =================================
    0x89788: v89788(0x9f4) = CONST 
    0x897a8: CALLPRIVATE v89788(0x9f4)

    Begin block 0x88d68
    prev=[0x143], succ=[]
    =================================
    0x88d88: v88d88(0x9c9) = CONST 
    0x88da8: CALLPRIVATE v88d88(0x9c9)

    Begin block 0x88368
    prev=[0x138], succ=[]
    =================================
    0x88388: v88388(0x99e) = CONST 
    0x883a8: CALLPRIVATE v88388(0x99e)

    Begin block 0x87968
    prev=[0x12d], succ=[]
    =================================
    0x87988: v87988(0x939) = CONST 
    0x879a8: CALLPRIVATE v87988(0x939)

    Begin block 0x86f68
    prev=[0x122], succ=[]
    =================================
    0x86f88: v86f88(0x90e) = CONST 
    0x86fa8: CALLPRIVATE v86f88(0x90e)

    Begin block 0x86568
    prev=[0x117], succ=[]
    =================================
    0x86588: v86588(0x8e3) = CONST 
    0x865a8: CALLPRIVATE v86588(0x8e3)

    Begin block 0x85b68
    prev=[0x10c], succ=[]
    =================================
    0x85b88: v85b88(0x88c) = CONST 
    0x85ba8: CALLPRIVATE v85b88(0x88c)

    Begin block 0x85168
    prev=[0x101], succ=[]
    =================================
    0x85188: v85188(0x861) = CONST 
    0x851a8: CALLPRIVATE v85188(0x861)

    Begin block 0x84768
    prev=[0xf6], succ=[]
    =================================
    0x84788: v84788(0x84a) = CONST 
    0x847a8: CALLPRIVATE v84788(0x84a)

    Begin block 0x83d68
    prev=[0xeb], succ=[]
    =================================
    0x83d88: v83d88(0x7ef) = CONST 
    0x83da8: CALLPRIVATE v83d88(0x7ef)

    Begin block 0x83368
    prev=[0xe0], succ=[]
    =================================
    0x83388: v83388(0x794) = CONST 
    0x833a8: CALLPRIVATE v83388(0x794)

    Begin block 0x82968
    prev=[0xd5], succ=[]
    =================================
    0x82988: v82988(0x77d) = CONST 
    0x829a8: CALLPRIVATE v82988(0x77d)

    Begin block 0x81f68
    prev=[0xca], succ=[]
    =================================
    0x81f88: v81f88(0x72e) = CONST 
    0x81fa8: CALLPRIVATE v81f88(0x72e)

    Begin block 0x81568
    prev=[0xbf], succ=[]
    =================================
    0x81588: v81588(0x703) = CONST 
    0x815a8: CALLPRIVATE v81588(0x703)

    Begin block 0x80b68
    prev=[0xb4], succ=[]
    =================================
    0x80b88: v80b88(0x6d8) = CONST 
    0x80ba8: CALLPRIVATE v80b88(0x6d8)

    Begin block 0x80168
    prev=[0xa9], succ=[]
    =================================
    0x80188: v80188(0x673) = CONST 
    0x801a8: CALLPRIVATE v80188(0x673)

    Begin block 0x7f768
    prev=[0x9e], succ=[]
    =================================
    0x7f788: v7f788(0x5e0) = CONST 
    0x7f7a8: CALLPRIVATE v7f788(0x5e0)

    Begin block 0x7ed68
    prev=[0x93], succ=[]
    =================================
    0x7ed88: v7ed88(0x5b5) = CONST 
    0x7eda8: CALLPRIVATE v7ed88(0x5b5)

    Begin block 0x7e368
    prev=[0x88], succ=[]
    =================================
    0x7e388: v7e388(0x58a) = CONST 
    0x7e3a8: CALLPRIVATE v7e388(0x58a)

    Begin block 0x7d968
    prev=[0x7d], succ=[]
    =================================
    0x7d988: v7d988(0x52f) = CONST 
    0x7d9a8: CALLPRIVATE v7d988(0x52f)

    Begin block 0x7cf68
    prev=[0x72], succ=[]
    =================================
    0x7cf88: v7cf88(0x4d8) = CONST 
    0x7cfa8: CALLPRIVATE v7cf88(0x4d8)

    Begin block 0x7c568
    prev=[0x67], succ=[]
    =================================
    0x7c588: v7c588(0x4ad) = CONST 
    0x7c5a8: CALLPRIVATE v7c588(0x4ad)

    Begin block 0x7bb68
    prev=[0x5c], succ=[]
    =================================
    0x7bb88: v7bb88(0x482) = CONST 
    0x7bba8: CALLPRIVATE v7bb88(0x482)

    Begin block 0x7b168
    prev=[0x51], succ=[]
    =================================
    0x7b188: v7b188(0x453) = CONST 
    0x7b1a8: CALLPRIVATE v7b188(0x453)

    Begin block 0x7a768
    prev=[0x46], succ=[]
    =================================
    0x7a788: v7a788(0x3f8) = CONST 
    0x7a7a8: CALLPRIVATE v7a788(0x3f8)

    Begin block 0x79d68
    prev=[0x3b], succ=[]
    =================================
    0x79d88: v79d88(0x385) = CONST 
    0x79da8: CALLPRIVATE v79d88(0x385)

    Begin block 0x79368
    prev=[0xd], succ=[]
    =================================
    0x79388: v79388(0x2f5) = CONST 
    0x793a8: CALLPRIVATE v79388(0x2f5)

}

function privateSecondWallet(address)() public {
    Begin block 0x1009
    prev=[], succ=[0x1011, 0x1015]
    =================================
    0x100a: v100a = CALLVALUE 
    0x100c: v100c = ISZERO v100a
    0x100d: v100d(0x1015) = CONST 
    0x1010: JUMPI v100d(0x1015), v100c

    Begin block 0x1011
    prev=[0x1009], succ=[]
    =================================
    0x1011: v1011(0x0) = CONST 
    0x1014: REVERT v1011(0x0), v1011(0x0)

    Begin block 0x1015
    prev=[0x1009], succ=[0x1028, 0x102c]
    =================================
    0x1017: v1017(0x1058) = CONST 
    0x101a: v101a(0x4) = CONST 
    0x101d: v101d = CALLDATASIZE 
    0x101e: v101e = SUB v101d, v101a(0x4)
    0x101f: v101f(0x20) = CONST 
    0x1022: v1022 = LT v101e, v101f(0x20)
    0x1023: v1023 = ISZERO v1022
    0x1024: v1024(0x102c) = CONST 
    0x1027: JUMPI v1024(0x102c), v1023

    Begin block 0x1028
    prev=[0x1015], succ=[]
    =================================
    0x1028: v1028(0x0) = CONST 
    0x102b: REVERT v1028(0x0), v1028(0x0)

    Begin block 0x102c
    prev=[0x1015], succ=[0x3615]
    =================================
    0x102e: v102e = ADD v101a(0x4), v101e
    0x1032: v1032 = CALLDATALOAD v101a(0x4)
    0x1033: v1033(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1048: v1048 = AND v1033(0xffffffffffffffffffffffffffffffffffffffff), v1032
    0x104a: v104a(0x20) = CONST 
    0x104c: v104c = ADD v104a(0x20), v101a(0x4)
    0x1054: v1054(0x3615) = CONST 
    0x1057: JUMP v1054(0x3615)

    Begin block 0x3615
    prev=[0x102c], succ=[0x1058]
    =================================
    0x3616: v3616(0x14) = CONST 
    0x3618: v3618(0x20) = CONST 
    0x361a: MSTORE v3618(0x20), v3616(0x14)
    0x361c: v361c(0x0) = CONST 
    0x361e: MSTORE v361c(0x0), v1048
    0x361f: v361f(0x40) = CONST 
    0x3621: v3621(0x0) = CONST 
    0x3623: v3623 = SHA3 v3621(0x0), v361f(0x40)
    0x3624: v3624(0x0) = CONST 
    0x362a: v362a = SLOAD v3623
    0x362c: JUMP v1017(0x1058)

    Begin block 0x1058
    prev=[0x3615], succ=[]
    =================================
    0x1059: v1059(0x40) = CONST 
    0x105b: v105b = MLOAD v1059(0x40)
    0x105f: MSTORE v105b, v362a
    0x1060: v1060(0x20) = CONST 
    0x1062: v1062 = ADD v1060(0x20), v105b
    0x1066: v1066(0x40) = CONST 
    0x1068: v1068 = MLOAD v1066(0x40)
    0x106b: v106b = SUB v1062, v1068
    0x106d: RETURN v1068, v106b

}

function transferManager(address)() public {
    Begin block 0x106e
    prev=[], succ=[0x1076, 0x107a]
    =================================
    0x106f: v106f = CALLVALUE 
    0x1071: v1071 = ISZERO v106f
    0x1072: v1072(0x107a) = CONST 
    0x1075: JUMPI v1072(0x107a), v1071

    Begin block 0x1076
    prev=[0x106e], succ=[]
    =================================
    0x1076: v1076(0x0) = CONST 
    0x1079: REVERT v1076(0x0), v1076(0x0)

    Begin block 0x107a
    prev=[0x106e], succ=[0x108d, 0x1091]
    =================================
    0x107c: v107c(0x10bd) = CONST 
    0x107f: v107f(0x4) = CONST 
    0x1082: v1082 = CALLDATASIZE 
    0x1083: v1083 = SUB v1082, v107f(0x4)
    0x1084: v1084(0x20) = CONST 
    0x1087: v1087 = LT v1083, v1084(0x20)
    0x1088: v1088 = ISZERO v1087
    0x1089: v1089(0x1091) = CONST 
    0x108c: JUMPI v1089(0x1091), v1088

    Begin block 0x108d
    prev=[0x107a], succ=[]
    =================================
    0x108d: v108d(0x0) = CONST 
    0x1090: REVERT v108d(0x0), v108d(0x0)

    Begin block 0x1091
    prev=[0x107a], succ=[0x362d]
    =================================
    0x1093: v1093 = ADD v107f(0x4), v1083
    0x1097: v1097 = CALLDATALOAD v107f(0x4)
    0x1098: v1098(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10ad: v10ad = AND v1098(0xffffffffffffffffffffffffffffffffffffffff), v1097
    0x10af: v10af(0x20) = CONST 
    0x10b1: v10b1 = ADD v10af(0x20), v107f(0x4)
    0x10b9: v10b9(0x362d) = CONST 
    0x10bc: JUMP v10b9(0x362d)

    Begin block 0x362d
    prev=[0x1091], succ=[0x3684, 0x3688]
    =================================
    0x362e: v362e(0x0) = CONST 
    0x3632: v3632 = SLOAD v362e(0x0)
    0x3634: v3634(0x100) = CONST 
    0x3637: v3637(0x1) = EXP v3634(0x100), v362e(0x0)
    0x3639: v3639 = DIV v3632, v3637(0x1)
    0x363a: v363a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x364f: v364f = AND v363a(0xffffffffffffffffffffffffffffffffffffffff), v3639
    0x3650: v3650(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3665: v3665 = AND v3650(0xffffffffffffffffffffffffffffffffffffffff), v364f
    0x3666: v3666 = CALLER 
    0x3667: v3667(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x367c: v367c = AND v3667(0xffffffffffffffffffffffffffffffffffffffff), v3666
    0x367d: v367d = EQ v367c, v3665
    0x367e: v367e = ISZERO v367d
    0x367f: v367f = ISZERO v367e
    0x3680: v3680(0x3688) = CONST 
    0x3683: JUMPI v3680(0x3688), v367f

    Begin block 0x3684
    prev=[0x362d], succ=[]
    =================================
    0x3684: v3684(0x0) = CONST 
    0x3687: REVERT v3684(0x0), v3684(0x0)

    Begin block 0x3688
    prev=[0x362d], succ=[0x36e0, 0x36e4]
    =================================
    0x3689: v3689(0x0) = CONST 
    0x368d: v368d = SLOAD v3689(0x0)
    0x368f: v368f(0x100) = CONST 
    0x3692: v3692(0x1) = EXP v368f(0x100), v3689(0x0)
    0x3694: v3694 = DIV v368d, v3692(0x1)
    0x3695: v3695(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36aa: v36aa = AND v3695(0xffffffffffffffffffffffffffffffffffffffff), v3694
    0x36ab: v36ab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36c0: v36c0 = AND v36ab(0xffffffffffffffffffffffffffffffffffffffff), v36aa
    0x36c2: v36c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x36d7: v36d7 = AND v36c2(0xffffffffffffffffffffffffffffffffffffffff), v10ad
    0x36d8: v36d8 = EQ v36d7, v36c0
    0x36d9: v36d9 = ISZERO v36d8
    0x36da: v36da = ISZERO v36d9
    0x36db: v36db = ISZERO v36da
    0x36dc: v36dc(0x36e4) = CONST 
    0x36df: JUMPI v36dc(0x36e4), v36db

    Begin block 0x36e0
    prev=[0x3688], succ=[]
    =================================
    0x36e0: v36e0(0x0) = CONST 
    0x36e3: REVERT v36e0(0x0), v36e0(0x0)

    Begin block 0x36e4
    prev=[0x3688], succ=[0x373d, 0x3741]
    =================================
    0x36e5: v36e5(0x1) = CONST 
    0x36e7: v36e7(0x0) = CONST 
    0x36ea: v36ea = SLOAD v36e5(0x1)
    0x36ec: v36ec(0x100) = CONST 
    0x36ef: v36ef(0x1) = EXP v36ec(0x100), v36e7(0x0)
    0x36f1: v36f1 = DIV v36ea, v36ef(0x1)
    0x36f2: v36f2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3707: v3707 = AND v36f2(0xffffffffffffffffffffffffffffffffffffffff), v36f1
    0x3708: v3708(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x371d: v371d = AND v3708(0xffffffffffffffffffffffffffffffffffffffff), v3707
    0x371f: v371f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3734: v3734 = AND v371f(0xffffffffffffffffffffffffffffffffffffffff), v10ad
    0x3735: v3735 = EQ v3734, v371d
    0x3736: v3736 = ISZERO v3735
    0x3737: v3737 = ISZERO v3736
    0x3738: v3738 = ISZERO v3737
    0x3739: v3739(0x3741) = CONST 
    0x373c: JUMPI v3739(0x3741), v3738

    Begin block 0x373d
    prev=[0x36e4], succ=[]
    =================================
    0x373d: v373d(0x0) = CONST 
    0x3740: REVERT v373d(0x0), v373d(0x0)

    Begin block 0x3741
    prev=[0x36e4], succ=[0x379a, 0x379e]
    =================================
    0x3742: v3742(0x2) = CONST 
    0x3744: v3744(0x0) = CONST 
    0x3747: v3747 = SLOAD v3742(0x2)
    0x3749: v3749(0x100) = CONST 
    0x374c: v374c(0x1) = EXP v3749(0x100), v3744(0x0)
    0x374e: v374e = DIV v3747, v374c(0x1)
    0x374f: v374f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3764: v3764 = AND v374f(0xffffffffffffffffffffffffffffffffffffffff), v374e
    0x3765: v3765(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x377a: v377a = AND v3765(0xffffffffffffffffffffffffffffffffffffffff), v3764
    0x377c: v377c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3791: v3791 = AND v377c(0xffffffffffffffffffffffffffffffffffffffff), v10ad
    0x3792: v3792 = EQ v3791, v377a
    0x3793: v3793 = ISZERO v3792
    0x3794: v3794 = ISZERO v3793
    0x3795: v3795 = ISZERO v3794
    0x3796: v3796(0x379e) = CONST 
    0x3799: JUMPI v3796(0x379e), v3795

    Begin block 0x379a
    prev=[0x3741], succ=[]
    =================================
    0x379a: v379a(0x0) = CONST 
    0x379d: REVERT v379a(0x0), v379a(0x0)

    Begin block 0x379e
    prev=[0x3741], succ=[0x37d6, 0x37da]
    =================================
    0x379f: v379f(0x0) = CONST 
    0x37a1: v37a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37b6: v37b6(0x0) = AND v37a1(0xffffffffffffffffffffffffffffffffffffffff), v379f(0x0)
    0x37b8: v37b8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37cd: v37cd = AND v37b8(0xffffffffffffffffffffffffffffffffffffffff), v10ad
    0x37ce: v37ce = EQ v37cd, v37b6(0x0)
    0x37cf: v37cf = ISZERO v37ce
    0x37d0: v37d0 = ISZERO v37cf
    0x37d1: v37d1 = ISZERO v37d0
    0x37d2: v37d2(0x37da) = CONST 
    0x37d5: JUMPI v37d2(0x37da), v37d1

    Begin block 0x37d6
    prev=[0x379e], succ=[]
    =================================
    0x37d6: v37d6(0x0) = CONST 
    0x37d9: REVERT v37d6(0x0), v37d6(0x0)

    Begin block 0x37da
    prev=[0x379e], succ=[0x10bd]
    =================================
    0x37db: v37db(0x0) = CONST 
    0x37dd: v37dd(0x2) = CONST 
    0x37df: v37df(0x0) = CONST 
    0x37e2: v37e2 = SLOAD v37dd(0x2)
    0x37e4: v37e4(0x100) = CONST 
    0x37e7: v37e7(0x1) = EXP v37e4(0x100), v37df(0x0)
    0x37e9: v37e9 = DIV v37e2, v37e7(0x1)
    0x37ea: v37ea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x37ff: v37ff = AND v37ea(0xffffffffffffffffffffffffffffffffffffffff), v37e9
    0x3803: v3803(0x2) = CONST 
    0x3805: v3805(0x0) = CONST 
    0x3807: v3807(0x100) = CONST 
    0x380a: v380a(0x1) = EXP v3807(0x100), v3805(0x0)
    0x380c: v380c = SLOAD v3803(0x2)
    0x380e: v380e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3823: v3823(0xffffffffffffffffffffffffffffffffffffffff) = MUL v380e(0xffffffffffffffffffffffffffffffffffffffff), v380a(0x1)
    0x3824: v3824(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v3823(0xffffffffffffffffffffffffffffffffffffffff)
    0x3825: v3825 = AND v3824(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v380c
    0x3828: v3828(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x383d: v383d = AND v3828(0xffffffffffffffffffffffffffffffffffffffff), v10ad
    0x383e: v383e = MUL v383d, v380a(0x1)
    0x383f: v383f = OR v383e, v3825
    0x3841: SSTORE v3803(0x2), v383f
    0x3844: v3844(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3859: v3859 = AND v3844(0xffffffffffffffffffffffffffffffffffffffff), v10ad
    0x385b: v385b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3870: v3870 = AND v385b(0xffffffffffffffffffffffffffffffffffffffff), v37ff
    0x3871: v3871(0x34ab062c9c6c8ddd60650a40372b1d413588174682d4ca1a4e53aa37589ab2d) = CONST 
    0x3892: v3892(0x40) = CONST 
    0x3894: v3894 = MLOAD v3892(0x40)
    0x3895: v3895(0x40) = CONST 
    0x3897: v3897 = MLOAD v3895(0x40)
    0x389a: v389a = SUB v3894, v3897
    0x389c: LOG3 v3897, v389a, v3871(0x34ab062c9c6c8ddd60650a40372b1d413588174682d4ca1a4e53aa37589ab2d), v3870, v3859
    0x389f: JUMP v107c(0x10bd)

    Begin block 0x10bd
    prev=[0x37da], succ=[]
    =================================
    0x10be: STOP 

}

function transferMastership(address)() public {
    Begin block 0x10bf
    prev=[], succ=[0x10c7, 0x10cb]
    =================================
    0x10c0: v10c0 = CALLVALUE 
    0x10c2: v10c2 = ISZERO v10c0
    0x10c3: v10c3(0x10cb) = CONST 
    0x10c6: JUMPI v10c3(0x10cb), v10c2

    Begin block 0x10c7
    prev=[0x10bf], succ=[]
    =================================
    0x10c7: v10c7(0x0) = CONST 
    0x10ca: REVERT v10c7(0x0), v10c7(0x0)

    Begin block 0x10cb
    prev=[0x10bf], succ=[0x10de, 0x10e2]
    =================================
    0x10cd: v10cd(0x110e) = CONST 
    0x10d0: v10d0(0x4) = CONST 
    0x10d3: v10d3 = CALLDATASIZE 
    0x10d4: v10d4 = SUB v10d3, v10d0(0x4)
    0x10d5: v10d5(0x20) = CONST 
    0x10d8: v10d8 = LT v10d4, v10d5(0x20)
    0x10d9: v10d9 = ISZERO v10d8
    0x10da: v10da(0x10e2) = CONST 
    0x10dd: JUMPI v10da(0x10e2), v10d9

    Begin block 0x10de
    prev=[0x10cb], succ=[]
    =================================
    0x10de: v10de(0x0) = CONST 
    0x10e1: REVERT v10de(0x0), v10de(0x0)

    Begin block 0x10e2
    prev=[0x10cb], succ=[0x38a0]
    =================================
    0x10e4: v10e4 = ADD v10d0(0x4), v10d4
    0x10e8: v10e8 = CALLDATALOAD v10d0(0x4)
    0x10e9: v10e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x10fe: v10fe = AND v10e9(0xffffffffffffffffffffffffffffffffffffffff), v10e8
    0x1100: v1100(0x20) = CONST 
    0x1102: v1102 = ADD v1100(0x20), v10d0(0x4)
    0x110a: v110a(0x38a0) = CONST 
    0x110d: JUMP v110a(0x38a0)

    Begin block 0x38a0
    prev=[0x10e2], succ=[0x38f7, 0x38fb]
    =================================
    0x38a1: v38a1(0x0) = CONST 
    0x38a5: v38a5 = SLOAD v38a1(0x0)
    0x38a7: v38a7(0x100) = CONST 
    0x38aa: v38aa(0x1) = EXP v38a7(0x100), v38a1(0x0)
    0x38ac: v38ac = DIV v38a5, v38aa(0x1)
    0x38ad: v38ad(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x38c2: v38c2 = AND v38ad(0xffffffffffffffffffffffffffffffffffffffff), v38ac
    0x38c3: v38c3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x38d8: v38d8 = AND v38c3(0xffffffffffffffffffffffffffffffffffffffff), v38c2
    0x38d9: v38d9 = CALLER 
    0x38da: v38da(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x38ef: v38ef = AND v38da(0xffffffffffffffffffffffffffffffffffffffff), v38d9
    0x38f0: v38f0 = EQ v38ef, v38d8
    0x38f1: v38f1 = ISZERO v38f0
    0x38f2: v38f2 = ISZERO v38f1
    0x38f3: v38f3(0x38fb) = CONST 
    0x38f6: JUMPI v38f3(0x38fb), v38f2

    Begin block 0x38f7
    prev=[0x38a0], succ=[]
    =================================
    0x38f7: v38f7(0x0) = CONST 
    0x38fa: REVERT v38f7(0x0), v38f7(0x0)

    Begin block 0x38fb
    prev=[0x38a0], succ=[0x3953, 0x3957]
    =================================
    0x38fc: v38fc(0x0) = CONST 
    0x3900: v3900 = SLOAD v38fc(0x0)
    0x3902: v3902(0x100) = CONST 
    0x3905: v3905(0x1) = EXP v3902(0x100), v38fc(0x0)
    0x3907: v3907 = DIV v3900, v3905(0x1)
    0x3908: v3908(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x391d: v391d = AND v3908(0xffffffffffffffffffffffffffffffffffffffff), v3907
    0x391e: v391e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3933: v3933 = AND v391e(0xffffffffffffffffffffffffffffffffffffffff), v391d
    0x3935: v3935(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x394a: v394a = AND v3935(0xffffffffffffffffffffffffffffffffffffffff), v10fe
    0x394b: v394b = EQ v394a, v3933
    0x394c: v394c = ISZERO v394b
    0x394d: v394d = ISZERO v394c
    0x394e: v394e = ISZERO v394d
    0x394f: v394f(0x3957) = CONST 
    0x3952: JUMPI v394f(0x3957), v394e

    Begin block 0x3953
    prev=[0x38fb], succ=[]
    =================================
    0x3953: v3953(0x0) = CONST 
    0x3956: REVERT v3953(0x0), v3953(0x0)

    Begin block 0x3957
    prev=[0x38fb], succ=[0x39b0, 0x39b4]
    =================================
    0x3958: v3958(0x1) = CONST 
    0x395a: v395a(0x0) = CONST 
    0x395d: v395d = SLOAD v3958(0x1)
    0x395f: v395f(0x100) = CONST 
    0x3962: v3962(0x1) = EXP v395f(0x100), v395a(0x0)
    0x3964: v3964 = DIV v395d, v3962(0x1)
    0x3965: v3965(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x397a: v397a = AND v3965(0xffffffffffffffffffffffffffffffffffffffff), v3964
    0x397b: v397b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3990: v3990 = AND v397b(0xffffffffffffffffffffffffffffffffffffffff), v397a
    0x3992: v3992(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x39a7: v39a7 = AND v3992(0xffffffffffffffffffffffffffffffffffffffff), v10fe
    0x39a8: v39a8 = EQ v39a7, v3990
    0x39a9: v39a9 = ISZERO v39a8
    0x39aa: v39aa = ISZERO v39a9
    0x39ab: v39ab = ISZERO v39aa
    0x39ac: v39ac(0x39b4) = CONST 
    0x39af: JUMPI v39ac(0x39b4), v39ab

    Begin block 0x39b0
    prev=[0x3957], succ=[]
    =================================
    0x39b0: v39b0(0x0) = CONST 
    0x39b3: REVERT v39b0(0x0), v39b0(0x0)

    Begin block 0x39b4
    prev=[0x3957], succ=[0x3a0d, 0x3a11]
    =================================
    0x39b5: v39b5(0x2) = CONST 
    0x39b7: v39b7(0x0) = CONST 
    0x39ba: v39ba = SLOAD v39b5(0x2)
    0x39bc: v39bc(0x100) = CONST 
    0x39bf: v39bf(0x1) = EXP v39bc(0x100), v39b7(0x0)
    0x39c1: v39c1 = DIV v39ba, v39bf(0x1)
    0x39c2: v39c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x39d7: v39d7 = AND v39c2(0xffffffffffffffffffffffffffffffffffffffff), v39c1
    0x39d8: v39d8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x39ed: v39ed = AND v39d8(0xffffffffffffffffffffffffffffffffffffffff), v39d7
    0x39ef: v39ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a04: v3a04 = AND v39ef(0xffffffffffffffffffffffffffffffffffffffff), v10fe
    0x3a05: v3a05 = EQ v3a04, v39ed
    0x3a06: v3a06 = ISZERO v3a05
    0x3a07: v3a07 = ISZERO v3a06
    0x3a08: v3a08 = ISZERO v3a07
    0x3a09: v3a09(0x3a11) = CONST 
    0x3a0c: JUMPI v3a09(0x3a11), v3a08

    Begin block 0x3a0d
    prev=[0x39b4], succ=[]
    =================================
    0x3a0d: v3a0d(0x0) = CONST 
    0x3a10: REVERT v3a0d(0x0), v3a0d(0x0)

    Begin block 0x3a11
    prev=[0x39b4], succ=[0x3a49, 0x3a4d]
    =================================
    0x3a12: v3a12(0x0) = CONST 
    0x3a14: v3a14(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a29: v3a29(0x0) = AND v3a14(0xffffffffffffffffffffffffffffffffffffffff), v3a12(0x0)
    0x3a2b: v3a2b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a40: v3a40 = AND v3a2b(0xffffffffffffffffffffffffffffffffffffffff), v10fe
    0x3a41: v3a41 = EQ v3a40, v3a29(0x0)
    0x3a42: v3a42 = ISZERO v3a41
    0x3a43: v3a43 = ISZERO v3a42
    0x3a44: v3a44 = ISZERO v3a43
    0x3a45: v3a45(0x3a4d) = CONST 
    0x3a48: JUMPI v3a45(0x3a4d), v3a44

    Begin block 0x3a49
    prev=[0x3a11], succ=[]
    =================================
    0x3a49: v3a49(0x0) = CONST 
    0x3a4c: REVERT v3a49(0x0), v3a49(0x0)

    Begin block 0x3a4d
    prev=[0x3a11], succ=[0x110e]
    =================================
    0x3a4e: v3a4e(0x0) = CONST 
    0x3a51: v3a51(0x0) = CONST 
    0x3a54: v3a54 = SLOAD v3a4e(0x0)
    0x3a56: v3a56(0x100) = CONST 
    0x3a59: v3a59(0x1) = EXP v3a56(0x100), v3a51(0x0)
    0x3a5b: v3a5b = DIV v3a54, v3a59(0x1)
    0x3a5c: v3a5c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a71: v3a71 = AND v3a5c(0xffffffffffffffffffffffffffffffffffffffff), v3a5b
    0x3a75: v3a75(0x0) = CONST 
    0x3a78: v3a78(0x100) = CONST 
    0x3a7b: v3a7b(0x1) = EXP v3a78(0x100), v3a75(0x0)
    0x3a7d: v3a7d = SLOAD v3a75(0x0)
    0x3a7f: v3a7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3a94: v3a94(0xffffffffffffffffffffffffffffffffffffffff) = MUL v3a7f(0xffffffffffffffffffffffffffffffffffffffff), v3a7b(0x1)
    0x3a95: v3a95(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v3a94(0xffffffffffffffffffffffffffffffffffffffff)
    0x3a96: v3a96 = AND v3a95(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v3a7d
    0x3a99: v3a99(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3aae: v3aae = AND v3a99(0xffffffffffffffffffffffffffffffffffffffff), v10fe
    0x3aaf: v3aaf = MUL v3aae, v3a7b(0x1)
    0x3ab0: v3ab0 = OR v3aaf, v3a96
    0x3ab2: SSTORE v3a75(0x0), v3ab0
    0x3ab5: v3ab5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3aca: v3aca = AND v3ab5(0xffffffffffffffffffffffffffffffffffffffff), v10fe
    0x3acc: v3acc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ae1: v3ae1 = AND v3acc(0xffffffffffffffffffffffffffffffffffffffff), v3a71
    0x3ae2: v3ae2(0xafdef03f445192706b5a78764c79537b329794ddc270a432de8af7cc1e350b5b) = CONST 
    0x3b03: v3b03(0x40) = CONST 
    0x3b05: v3b05 = MLOAD v3b03(0x40)
    0x3b06: v3b06(0x40) = CONST 
    0x3b08: v3b08 = MLOAD v3b06(0x40)
    0x3b0b: v3b0b = SUB v3b05, v3b08
    0x3b0d: LOG3 v3b08, v3b0b, v3ae2(0xafdef03f445192706b5a78764c79537b329794ddc270a432de8af7cc1e350b5b), v3ae1, v3aca
    0x3b10: JUMP v10cd(0x110e)

    Begin block 0x110e
    prev=[0x3a4d], succ=[]
    =================================
    0x110f: STOP 

}

function mktIssue(address,uint256)() public {
    Begin block 0x1110
    prev=[], succ=[0x1118, 0x111c]
    =================================
    0x1111: v1111 = CALLVALUE 
    0x1113: v1113 = ISZERO v1111
    0x1114: v1114(0x111c) = CONST 
    0x1117: JUMPI v1114(0x111c), v1113

    Begin block 0x1118
    prev=[0x1110], succ=[]
    =================================
    0x1118: v1118(0x0) = CONST 
    0x111b: REVERT v1118(0x0), v1118(0x0)

    Begin block 0x111c
    prev=[0x1110], succ=[0x112f, 0x1133]
    =================================
    0x111e: v111e(0x1169) = CONST 
    0x1121: v1121(0x4) = CONST 
    0x1124: v1124 = CALLDATASIZE 
    0x1125: v1125 = SUB v1124, v1121(0x4)
    0x1126: v1126(0x40) = CONST 
    0x1129: v1129 = LT v1125, v1126(0x40)
    0x112a: v112a = ISZERO v1129
    0x112b: v112b(0x1133) = CONST 
    0x112e: JUMPI v112b(0x1133), v112a

    Begin block 0x112f
    prev=[0x111c], succ=[]
    =================================
    0x112f: v112f(0x0) = CONST 
    0x1132: REVERT v112f(0x0), v112f(0x0)

    Begin block 0x1133
    prev=[0x111c], succ=[0x3b11]
    =================================
    0x1135: v1135 = ADD v1121(0x4), v1125
    0x1139: v1139 = CALLDATALOAD v1121(0x4)
    0x113a: v113a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x114f: v114f = AND v113a(0xffffffffffffffffffffffffffffffffffffffff), v1139
    0x1151: v1151(0x20) = CONST 
    0x1153: v1153 = ADD v1151(0x20), v1121(0x4)
    0x1159: v1159 = CALLDATALOAD v1153
    0x115b: v115b(0x20) = CONST 
    0x115d: v115d = ADD v115b(0x20), v1153
    0x1165: v1165(0x3b11) = CONST 
    0x1168: JUMP v1165(0x3b11)

    Begin block 0x3b11
    prev=[0x1133], succ=[0x3b69, 0x3b6d]
    =================================
    0x3b12: v3b12(0x1) = CONST 
    0x3b14: v3b14(0x0) = CONST 
    0x3b17: v3b17 = SLOAD v3b12(0x1)
    0x3b19: v3b19(0x100) = CONST 
    0x3b1c: v3b1c(0x1) = EXP v3b19(0x100), v3b14(0x0)
    0x3b1e: v3b1e = DIV v3b17, v3b1c(0x1)
    0x3b1f: v3b1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b34: v3b34 = AND v3b1f(0xffffffffffffffffffffffffffffffffffffffff), v3b1e
    0x3b35: v3b35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b4a: v3b4a = AND v3b35(0xffffffffffffffffffffffffffffffffffffffff), v3b34
    0x3b4b: v3b4b = CALLER 
    0x3b4c: v3b4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3b61: v3b61 = AND v3b4c(0xffffffffffffffffffffffffffffffffffffffff), v3b4b
    0x3b62: v3b62 = EQ v3b61, v3b4a
    0x3b63: v3b63 = ISZERO v3b62
    0x3b64: v3b64 = ISZERO v3b63
    0x3b65: v3b65(0x3b6d) = CONST 
    0x3b68: JUMPI v3b65(0x3b6d), v3b64

    Begin block 0x3b69
    prev=[0x3b11], succ=[]
    =================================
    0x3b69: v3b69(0x0) = CONST 
    0x3b6c: REVERT v3b69(0x0), v3b69(0x0)

    Begin block 0x3b6d
    prev=[0x3b11], succ=[0x3b91]
    =================================
    0x3b6e: v3b6e(0x0) = CONST 
    0x3b70: v3b70(0xde0b6b3a7640000) = CONST 
    0x3b7a: v3b7a = MUL v1159, v3b70(0xde0b6b3a7640000)
    0x3b7d: v3b7d(0x3b91) = CONST 
    0x3b81: v3b81(0xb) = CONST 
    0x3b83: v3b83 = SLOAD v3b81(0xb)
    0x3b84: v3b84(0x44ce) = CONST 
    0x3b8a: v3b8a(0xffffffff) = CONST 
    0x3b8f: v3b8f(0x44ce) = AND v3b8a(0xffffffff), v3b84(0x44ce)
    0x3b90: v3b90_0 = CALLPRIVATE v3b8f(0x44ce), v3b7a, v3b83, v3b7d(0x3b91)

    Begin block 0x3b91
    prev=[0x3b6d], succ=[0x3baa, 0x3bae]
    =================================
    0x3b92: v3b92(0xde0b6b3a7640000) = CONST 
    0x3b9b: v3b9b(0x1f6779780) = CONST 
    0x3ba1: v3ba1(0x1b3d21efb3e0390bae000000) = MUL v3b9b(0x1f6779780), v3b92(0xde0b6b3a7640000)
    0x3ba2: v3ba2 = LT v3ba1(0x1b3d21efb3e0390bae000000), v3b90_0
    0x3ba3: v3ba3 = ISZERO v3ba2
    0x3ba4: v3ba4 = ISZERO v3ba3
    0x3ba5: v3ba5 = ISZERO v3ba4
    0x3ba6: v3ba6(0x3bae) = CONST 
    0x3ba9: JUMPI v3ba6(0x3bae), v3ba5

    Begin block 0x3baa
    prev=[0x3b91], succ=[]
    =================================
    0x3baa: v3baa(0x0) = CONST 
    0x3bad: REVERT v3baa(0x0), v3baa(0x0)

    Begin block 0x3bae
    prev=[0x3b91], succ=[0x3c00]
    =================================
    0x3baf: v3baf(0x3c00) = CONST 
    0x3bb3: v3bb3(0x11) = CONST 
    0x3bb5: v3bb5(0x0) = CONST 
    0x3bb8: v3bb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3bcd: v3bcd = AND v3bb8(0xffffffffffffffffffffffffffffffffffffffff), v114f
    0x3bce: v3bce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3be3: v3be3 = AND v3bce(0xffffffffffffffffffffffffffffffffffffffff), v3bcd
    0x3be5: MSTORE v3bb5(0x0), v3be3
    0x3be6: v3be6(0x20) = CONST 
    0x3be8: v3be8(0x20) = ADD v3be6(0x20), v3bb5(0x0)
    0x3beb: MSTORE v3be8(0x20), v3bb3(0x11)
    0x3bec: v3bec(0x20) = CONST 
    0x3bee: v3bee(0x40) = ADD v3bec(0x20), v3be8(0x20)
    0x3bef: v3bef(0x0) = CONST 
    0x3bf1: v3bf1 = SHA3 v3bef(0x0), v3bee(0x40)
    0x3bf2: v3bf2 = SLOAD v3bf1
    0x3bf3: v3bf3(0x44ce) = CONST 
    0x3bf9: v3bf9(0xffffffff) = CONST 
    0x3bfe: v3bfe(0x44ce) = AND v3bf9(0xffffffff), v3bf3(0x44ce)
    0x3bff: v3bff_0 = CALLPRIVATE v3bfe(0x44ce), v3b7a, v3bf2, v3baf(0x3c00)

    Begin block 0x3c00
    prev=[0x3bae], succ=[0x3c58]
    =================================
    0x3c01: v3c01(0x11) = CONST 
    0x3c03: v3c03(0x0) = CONST 
    0x3c06: v3c06(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c1b: v3c1b = AND v3c06(0xffffffffffffffffffffffffffffffffffffffff), v114f
    0x3c1c: v3c1c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c31: v3c31 = AND v3c1c(0xffffffffffffffffffffffffffffffffffffffff), v3c1b
    0x3c33: MSTORE v3c03(0x0), v3c31
    0x3c34: v3c34(0x20) = CONST 
    0x3c36: v3c36(0x20) = ADD v3c34(0x20), v3c03(0x0)
    0x3c39: MSTORE v3c36(0x20), v3c01(0x11)
    0x3c3a: v3c3a(0x20) = CONST 
    0x3c3c: v3c3c(0x40) = ADD v3c3a(0x20), v3c36(0x20)
    0x3c3d: v3c3d(0x0) = CONST 
    0x3c3f: v3c3f = SHA3 v3c3d(0x0), v3c3c(0x40)
    0x3c42: SSTORE v3c3f, v3bff_0
    0x3c44: v3c44(0x3c58) = CONST 
    0x3c48: v3c48(0x6) = CONST 
    0x3c4a: v3c4a = SLOAD v3c48(0x6)
    0x3c4b: v3c4b(0x44ce) = CONST 
    0x3c51: v3c51(0xffffffff) = CONST 
    0x3c56: v3c56(0x44ce) = AND v3c51(0xffffffff), v3c4b(0x44ce)
    0x3c57: v3c57_0 = CALLPRIVATE v3c56(0x44ce), v3b7a, v3c4a, v3c44(0x3c58)

    Begin block 0x3c58
    prev=[0x3c00], succ=[0x3c73]
    =================================
    0x3c59: v3c59(0x6) = CONST 
    0x3c5d: SSTORE v3c59(0x6), v3c57_0
    0x3c5f: v3c5f(0x3c73) = CONST 
    0x3c63: v3c63(0xb) = CONST 
    0x3c65: v3c65 = SLOAD v3c63(0xb)
    0x3c66: v3c66(0x44ce) = CONST 
    0x3c6c: v3c6c(0xffffffff) = CONST 
    0x3c71: v3c71(0x44ce) = AND v3c6c(0xffffffff), v3c66(0x44ce)
    0x3c72: v3c72_0 = CALLPRIVATE v3c71(0x44ce), v3b7a, v3c65, v3c5f(0x3c73)

    Begin block 0x3c73
    prev=[0x3c58], succ=[0x1169]
    =================================
    0x3c74: v3c74(0xb) = CONST 
    0x3c78: SSTORE v3c74(0xb), v3c72_0
    0x3c7b: v3c7b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c90: v3c90 = AND v3c7b(0xffffffffffffffffffffffffffffffffffffffff), v114f
    0x3c91: v3c91(0xc17226450db6e575fa6cef1e6c9972cb00d826dbd529639acc6bca7b663b3a9) = CONST 
    0x3cb3: v3cb3(0x40) = CONST 
    0x3cb5: v3cb5 = MLOAD v3cb3(0x40)
    0x3cb9: MSTORE v3cb5, v3b7a
    0x3cba: v3cba(0x20) = CONST 
    0x3cbc: v3cbc = ADD v3cba(0x20), v3cb5
    0x3cc0: v3cc0(0x40) = CONST 
    0x3cc2: v3cc2 = MLOAD v3cc0(0x40)
    0x3cc5: v3cc5 = SUB v3cbc, v3cc2
    0x3cc7: LOG2 v3cc2, v3cc5, v3c91(0xc17226450db6e575fa6cef1e6c9972cb00d826dbd529639acc6bca7b663b3a9), v3c90
    0x3ccb: JUMP v111e(0x1169)

    Begin block 0x1169
    prev=[0x3c73], succ=[]
    =================================
    0x116a: STOP 

}

function tokenIssuedTeam()() public {
    Begin block 0x116b
    prev=[], succ=[0x1173, 0x1177]
    =================================
    0x116c: v116c = CALLVALUE 
    0x116e: v116e = ISZERO v116c
    0x116f: v116f(0x1177) = CONST 
    0x1172: JUMPI v116f(0x1177), v116e

    Begin block 0x1173
    prev=[0x116b], succ=[]
    =================================
    0x1173: v1173(0x0) = CONST 
    0x1176: REVERT v1173(0x0), v1173(0x0)

    Begin block 0x1177
    prev=[0x116b], succ=[0x3ccc]
    =================================
    0x1179: v1179(0x1180) = CONST 
    0x117c: v117c(0x3ccc) = CONST 
    0x117f: JUMP v117c(0x3ccc)

    Begin block 0x3ccc
    prev=[0x1177], succ=[0x1180]
    =================================
    0x3ccd: v3ccd(0xd) = CONST 
    0x3ccf: v3ccf = SLOAD v3ccd(0xd)
    0x3cd1: JUMP v1179(0x1180)

    Begin block 0x1180
    prev=[0x3ccc], succ=[]
    =================================
    0x1181: v1181(0x40) = CONST 
    0x1183: v1183 = MLOAD v1181(0x40)
    0x1187: MSTORE v1183, v3ccf
    0x1188: v1188(0x20) = CONST 
    0x118a: v118a = ADD v1188(0x20), v1183
    0x118e: v118e(0x40) = CONST 
    0x1190: v1190 = MLOAD v118e(0x40)
    0x1193: v1193 = SUB v118a, v1190
    0x1195: RETURN v1190, v1193

}

function maxReserveSupply()() public {
    Begin block 0x1196
    prev=[], succ=[0x119e, 0x11a2]
    =================================
    0x1197: v1197 = CALLVALUE 
    0x1199: v1199 = ISZERO v1197
    0x119a: v119a(0x11a2) = CONST 
    0x119d: JUMPI v119a(0x11a2), v1199

    Begin block 0x119e
    prev=[0x1196], succ=[]
    =================================
    0x119e: v119e(0x0) = CONST 
    0x11a1: REVERT v119e(0x0), v119e(0x0)

    Begin block 0x11a2
    prev=[0x1196], succ=[0x3cd2]
    =================================
    0x11a4: v11a4(0x11ab) = CONST 
    0x11a7: v11a7(0x3cd2) = CONST 
    0x11aa: JUMP v11a7(0x3cd2)

    Begin block 0x3cd2
    prev=[0x11a2], succ=[0x11ab]
    =================================
    0x3cd3: v3cd3(0xde0b6b3a7640000) = CONST 
    0x3cdc: v3cdc(0xa77d3280) = CONST 
    0x3ce1: v3ce1(0x91460a53bf568593a000000) = MUL v3cdc(0xa77d3280), v3cd3(0xde0b6b3a7640000)
    0x3ce3: JUMP v11a4(0x11ab)

    Begin block 0x11ab
    prev=[0x3cd2], succ=[]
    =================================
    0x11ac: v11ac(0x40) = CONST 
    0x11ae: v11ae = MLOAD v11ac(0x40)
    0x11b2: MSTORE v11ae, v3ce1(0x91460a53bf568593a000000)
    0x11b3: v11b3(0x20) = CONST 
    0x11b5: v11b5 = ADD v11b3(0x20), v11ae
    0x11b9: v11b9(0x40) = CONST 
    0x11bb: v11bb = MLOAD v11b9(0x40)
    0x11be: v11be = SUB v11b5, v11bb
    0x11c0: RETURN v11bb, v11be

}

function privateUnlock(address)() public {
    Begin block 0x11c1
    prev=[], succ=[0x11c9, 0x11cd]
    =================================
    0x11c2: v11c2 = CALLVALUE 
    0x11c4: v11c4 = ISZERO v11c2
    0x11c5: v11c5(0x11cd) = CONST 
    0x11c8: JUMPI v11c5(0x11cd), v11c4

    Begin block 0x11c9
    prev=[0x11c1], succ=[]
    =================================
    0x11c9: v11c9(0x0) = CONST 
    0x11cc: REVERT v11c9(0x0), v11c9(0x0)

    Begin block 0x11cd
    prev=[0x11c1], succ=[0x11e0, 0x11e4]
    =================================
    0x11cf: v11cf(0x1210) = CONST 
    0x11d2: v11d2(0x4) = CONST 
    0x11d5: v11d5 = CALLDATASIZE 
    0x11d6: v11d6 = SUB v11d5, v11d2(0x4)
    0x11d7: v11d7(0x20) = CONST 
    0x11da: v11da = LT v11d6, v11d7(0x20)
    0x11db: v11db = ISZERO v11da
    0x11dc: v11dc(0x11e4) = CONST 
    0x11df: JUMPI v11dc(0x11e4), v11db

    Begin block 0x11e0
    prev=[0x11cd], succ=[]
    =================================
    0x11e0: v11e0(0x0) = CONST 
    0x11e3: REVERT v11e0(0x0), v11e0(0x0)

    Begin block 0x11e4
    prev=[0x11cd], succ=[0x3ce4]
    =================================
    0x11e6: v11e6 = ADD v11d2(0x4), v11d6
    0x11ea: v11ea = CALLDATALOAD v11d2(0x4)
    0x11eb: v11eb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1200: v1200 = AND v11eb(0xffffffffffffffffffffffffffffffffffffffff), v11ea
    0x1202: v1202(0x20) = CONST 
    0x1204: v1204 = ADD v1202(0x20), v11d2(0x4)
    0x120c: v120c(0x3ce4) = CONST 
    0x120f: JUMP v120c(0x3ce4)

    Begin block 0x3ce4
    prev=[0x11e4], succ=[0x3d3c, 0x3d40]
    =================================
    0x3ce5: v3ce5(0x2) = CONST 
    0x3ce7: v3ce7(0x0) = CONST 
    0x3cea: v3cea = SLOAD v3ce5(0x2)
    0x3cec: v3cec(0x100) = CONST 
    0x3cef: v3cef(0x1) = EXP v3cec(0x100), v3ce7(0x0)
    0x3cf1: v3cf1 = DIV v3cea, v3cef(0x1)
    0x3cf2: v3cf2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d07: v3d07 = AND v3cf2(0xffffffffffffffffffffffffffffffffffffffff), v3cf1
    0x3d08: v3d08(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d1d: v3d1d = AND v3d08(0xffffffffffffffffffffffffffffffffffffffff), v3d07
    0x3d1e: v3d1e = CALLER 
    0x3d1f: v3d1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3d34: v3d34 = AND v3d1f(0xffffffffffffffffffffffffffffffffffffffff), v3d1e
    0x3d35: v3d35 = EQ v3d34, v3d1d
    0x3d36: v3d36 = ISZERO v3d35
    0x3d37: v3d37 = ISZERO v3d36
    0x3d38: v3d38(0x3d40) = CONST 
    0x3d3b: JUMPI v3d38(0x3d40), v3d37

    Begin block 0x3d3c
    prev=[0x3ce4], succ=[]
    =================================
    0x3d3c: v3d3c(0x0) = CONST 
    0x3d3f: REVERT v3d3c(0x0), v3d3c(0x0)

    Begin block 0x3d40
    prev=[0x3ce4], succ=[0x3d5e, 0x3d62]
    =================================
    0x3d41: v3d41(0x0) = CONST 
    0x3d43: v3d43(0x1) = ISZERO v3d41(0x0)
    0x3d44: v3d44(0x0) = ISZERO v3d43(0x1)
    0x3d45: v3d45(0x17) = CONST 
    0x3d47: v3d47(0x0) = CONST 
    0x3d4a: v3d4a = SLOAD v3d45(0x17)
    0x3d4c: v3d4c(0x100) = CONST 
    0x3d4f: v3d4f(0x1) = EXP v3d4c(0x100), v3d47(0x0)
    0x3d51: v3d51 = DIV v3d4a, v3d4f(0x1)
    0x3d52: v3d52(0xff) = CONST 
    0x3d54: v3d54 = AND v3d52(0xff), v3d51
    0x3d55: v3d55 = ISZERO v3d54
    0x3d56: v3d56 = ISZERO v3d55
    0x3d57: v3d57 = EQ v3d56, v3d44(0x0)
    0x3d58: v3d58 = ISZERO v3d57
    0x3d59: v3d59 = ISZERO v3d58
    0x3d5a: v3d5a(0x3d62) = CONST 
    0x3d5d: JUMPI v3d5a(0x3d62), v3d59

    Begin block 0x3d5e
    prev=[0x3d40], succ=[]
    =================================
    0x3d5e: v3d5e(0x0) = CONST 
    0x3d61: REVERT v3d5e(0x0), v3d5e(0x0)

    Begin block 0x3d62
    prev=[0x3d40], succ=[0x3d80, 0x3d84]
    =================================
    0x3d63: v3d63(0x0) = CONST 
    0x3d65: v3d65(0x1) = ISZERO v3d63(0x0)
    0x3d66: v3d66(0x0) = ISZERO v3d65(0x1)
    0x3d67: v3d67(0x17) = CONST 
    0x3d69: v3d69(0x1) = CONST 
    0x3d6c: v3d6c = SLOAD v3d67(0x17)
    0x3d6e: v3d6e(0x100) = CONST 
    0x3d71: v3d71(0x100) = EXP v3d6e(0x100), v3d69(0x1)
    0x3d73: v3d73 = DIV v3d6c, v3d71(0x100)
    0x3d74: v3d74(0xff) = CONST 
    0x3d76: v3d76 = AND v3d74(0xff), v3d73
    0x3d77: v3d77 = ISZERO v3d76
    0x3d78: v3d78 = ISZERO v3d77
    0x3d79: v3d79 = EQ v3d78, v3d66(0x0)
    0x3d7a: v3d7a = ISZERO v3d79
    0x3d7b: v3d7b = ISZERO v3d7a
    0x3d7c: v3d7c(0x3d84) = CONST 
    0x3d7f: JUMPI v3d7c(0x3d84), v3d7b

    Begin block 0x3d80
    prev=[0x3d62], succ=[]
    =================================
    0x3d80: v3d80(0x0) = CONST 
    0x3d83: REVERT v3d80(0x0), v3d80(0x0)

    Begin block 0x3d84
    prev=[0x3d62], succ=[0x3da6]
    =================================
    0x3d85: v3d85(0x0) = CONST 
    0x3d87: v3d87 = TIMESTAMP 
    0x3d8a: v3d8a(0x0) = CONST 
    0x3d8f: v3d8f(0x3da6) = CONST 
    0x3d92: v3d92(0x278d00) = CONST 
    0x3d96: v3d96(0x18) = CONST 
    0x3d98: v3d98 = SLOAD v3d96(0x18)
    0x3d99: v3d99(0x44ce) = CONST 
    0x3d9f: v3d9f(0xffffffff) = CONST 
    0x3da4: v3da4(0x44ce) = AND v3d9f(0xffffffff), v3d99(0x44ce)
    0x3da5: v3da5_0 = CALLPRIVATE v3da4(0x44ce), v3d92(0x278d00), v3d98, v3d8f(0x3da6)

    Begin block 0x3da6
    prev=[0x3d84], succ=[0x3db0, 0x3df4]
    =================================
    0x3da8: v3da8 = LT v3d87, v3da5_0
    0x3da9: v3da9 = ISZERO v3da8
    0x3dab: v3dab = ISZERO v3da9
    0x3dac: v3dac(0x3df4) = CONST 
    0x3daf: JUMPI v3dac(0x3df4), v3dab

    Begin block 0x3db0
    prev=[0x3da6], succ=[0x3df4]
    =================================
    0x3db1: v3db1(0x0) = CONST 
    0x3db3: v3db3(0x13) = CONST 
    0x3db5: v3db5(0x0) = CONST 
    0x3db8: v3db8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3dcd: v3dcd = AND v3db8(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x3dce: v3dce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3de3: v3de3 = AND v3dce(0xffffffffffffffffffffffffffffffffffffffff), v3dcd
    0x3de5: MSTORE v3db5(0x0), v3de3
    0x3de6: v3de6(0x20) = CONST 
    0x3de8: v3de8(0x20) = ADD v3de6(0x20), v3db5(0x0)
    0x3deb: MSTORE v3de8(0x20), v3db3(0x13)
    0x3dec: v3dec(0x20) = CONST 
    0x3dee: v3dee(0x40) = ADD v3dec(0x20), v3de8(0x20)
    0x3def: v3def(0x0) = CONST 
    0x3df1: v3df1 = SHA3 v3def(0x0), v3dee(0x40)
    0x3df2: v3df2 = SLOAD v3df1
    0x3df3: v3df3 = GT v3df2, v3db1(0x0)
    0x10ce6: v10ce6(0x3df4) = CONST 
    0x10d06: JUMP v10ce6(0x3df4)

    Begin block 0x3df4
    prev=[0x3da6, 0x3db0], succ=[0x3dfa, 0x3f67]
    =================================
    0x3df4_0x0: v3df4_0 = PHI v3da9, v3df3
    0x3df5: v3df5 = ISZERO v3df4_0
    0x3df6: v3df6(0x3f67) = CONST 
    0x3df9: JUMPI v3df6(0x3f67), v3df5

    Begin block 0x3dfa
    prev=[0x3df4], succ=[0x3e8a]
    =================================
    0x3dfa: v3dfa(0x3e8a) = CONST 
    0x3dfd: v3dfd(0x13) = CONST 
    0x3dff: v3dff(0x0) = CONST 
    0x3e02: v3e02(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e17: v3e17 = AND v3e02(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x3e18: v3e18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e2d: v3e2d = AND v3e18(0xffffffffffffffffffffffffffffffffffffffff), v3e17
    0x3e2f: MSTORE v3dff(0x0), v3e2d
    0x3e30: v3e30(0x20) = CONST 
    0x3e32: v3e32(0x20) = ADD v3e30(0x20), v3dff(0x0)
    0x3e35: MSTORE v3e32(0x20), v3dfd(0x13)
    0x3e36: v3e36(0x20) = CONST 
    0x3e38: v3e38(0x40) = ADD v3e36(0x20), v3e32(0x20)
    0x3e39: v3e39(0x0) = CONST 
    0x3e3b: v3e3b = SHA3 v3e39(0x0), v3e38(0x40)
    0x3e3c: v3e3c = SLOAD v3e3b
    0x3e3d: v3e3d(0x11) = CONST 
    0x3e3f: v3e3f(0x0) = CONST 
    0x3e42: v3e42(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e57: v3e57 = AND v3e42(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x3e58: v3e58(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3e6d: v3e6d = AND v3e58(0xffffffffffffffffffffffffffffffffffffffff), v3e57
    0x3e6f: MSTORE v3e3f(0x0), v3e6d
    0x3e70: v3e70(0x20) = CONST 
    0x3e72: v3e72(0x20) = ADD v3e70(0x20), v3e3f(0x0)
    0x3e75: MSTORE v3e72(0x20), v3e3d(0x11)
    0x3e76: v3e76(0x20) = CONST 
    0x3e78: v3e78(0x40) = ADD v3e76(0x20), v3e72(0x20)
    0x3e79: v3e79(0x0) = CONST 
    0x3e7b: v3e7b = SHA3 v3e79(0x0), v3e78(0x40)
    0x3e7c: v3e7c = SLOAD v3e7b
    0x3e7d: v3e7d(0x44ce) = CONST 
    0x3e83: v3e83(0xffffffff) = CONST 
    0x3e88: v3e88(0x44ce) = AND v3e83(0xffffffff), v3e7d(0x44ce)
    0x3e89: v3e89_0 = CALLPRIVATE v3e88(0x44ce), v3e3c, v3e7c, v3dfa(0x3e8a)

    Begin block 0x3e8a
    prev=[0x3dfa], succ=[0x3f1f]
    =================================
    0x3e8b: v3e8b(0x11) = CONST 
    0x3e8d: v3e8d(0x0) = CONST 
    0x3e90: v3e90(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ea5: v3ea5 = AND v3e90(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x3ea6: v3ea6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ebb: v3ebb = AND v3ea6(0xffffffffffffffffffffffffffffffffffffffff), v3ea5
    0x3ebd: MSTORE v3e8d(0x0), v3ebb
    0x3ebe: v3ebe(0x20) = CONST 
    0x3ec0: v3ec0(0x20) = ADD v3ebe(0x20), v3e8d(0x0)
    0x3ec3: MSTORE v3ec0(0x20), v3e8b(0x11)
    0x3ec4: v3ec4(0x20) = CONST 
    0x3ec6: v3ec6(0x40) = ADD v3ec4(0x20), v3ec0(0x20)
    0x3ec7: v3ec7(0x0) = CONST 
    0x3ec9: v3ec9 = SHA3 v3ec7(0x0), v3ec6(0x40)
    0x3ecc: SSTORE v3ec9, v3e89_0
    0x3ece: v3ece(0x3f1f) = CONST 
    0x3ed1: v3ed1(0x13) = CONST 
    0x3ed3: v3ed3(0x0) = CONST 
    0x3ed6: v3ed6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3eeb: v3eeb = AND v3ed6(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x3eec: v3eec(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3f01: v3f01 = AND v3eec(0xffffffffffffffffffffffffffffffffffffffff), v3eeb
    0x3f03: MSTORE v3ed3(0x0), v3f01
    0x3f04: v3f04(0x20) = CONST 
    0x3f06: v3f06(0x20) = ADD v3f04(0x20), v3ed3(0x0)
    0x3f09: MSTORE v3f06(0x20), v3ed1(0x13)
    0x3f0a: v3f0a(0x20) = CONST 
    0x3f0c: v3f0c(0x40) = ADD v3f0a(0x20), v3f06(0x20)
    0x3f0d: v3f0d(0x0) = CONST 
    0x3f0f: v3f0f = SHA3 v3f0d(0x0), v3f0c(0x40)
    0x3f10: v3f10 = SLOAD v3f0f
    0x3f12: v3f12(0x44ce) = CONST 
    0x3f18: v3f18(0xffffffff) = CONST 
    0x3f1d: v3f1d(0x44ce) = AND v3f18(0xffffffff), v3f12(0x44ce)
    0x3f1e: v3f1e_0 = CALLPRIVATE v3f1d(0x44ce), v3f10, v3d8a(0x0), v3ece(0x3f1f)

    Begin block 0x3f1f
    prev=[0x3e8a], succ=[0x3f67]
    =================================
    0x3f22: v3f22(0x0) = CONST 
    0x3f24: v3f24(0x13) = CONST 
    0x3f26: v3f26(0x0) = CONST 
    0x3f29: v3f29(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3f3e: v3f3e = AND v3f29(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x3f3f: v3f3f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3f54: v3f54 = AND v3f3f(0xffffffffffffffffffffffffffffffffffffffff), v3f3e
    0x3f56: MSTORE v3f26(0x0), v3f54
    0x3f57: v3f57(0x20) = CONST 
    0x3f59: v3f59(0x20) = ADD v3f57(0x20), v3f26(0x0)
    0x3f5c: MSTORE v3f59(0x20), v3f24(0x13)
    0x3f5d: v3f5d(0x20) = CONST 
    0x3f5f: v3f5f(0x40) = ADD v3f5d(0x20), v3f59(0x20)
    0x3f60: v3f60(0x0) = CONST 
    0x3f62: v3f62 = SHA3 v3f60(0x0), v3f5f(0x40)
    0x3f65: SSTORE v3f62, v3f22(0x0)
    0x116e6: v116e6(0x3f67) = CONST 
    0x11706: JUMP v116e6(0x3f67)

    Begin block 0x3f67
    prev=[0x3df4, 0x3f1f], succ=[0x3f82]
    =================================
    0x3f68: v3f68(0x3f82) = CONST 
    0x3f6b: v3f6b(0x2) = CONST 
    0x3f6d: v3f6d(0x278d00) = CONST 
    0x3f71: v3f71(0x4f1a00) = MUL v3f6d(0x278d00), v3f6b(0x2)
    0x3f72: v3f72(0x18) = CONST 
    0x3f74: v3f74 = SLOAD v3f72(0x18)
    0x3f75: v3f75(0x44ce) = CONST 
    0x3f7b: v3f7b(0xffffffff) = CONST 
    0x3f80: v3f80(0x44ce) = AND v3f7b(0xffffffff), v3f75(0x44ce)
    0x3f81: v3f81_0 = CALLPRIVATE v3f80(0x44ce), v3f71(0x4f1a00), v3f74, v3f68(0x3f82)

    Begin block 0x3f82
    prev=[0x3f67], succ=[0x3f8c, 0x3fd0]
    =================================
    0x3f84: v3f84 = LT v3d87, v3f81_0
    0x3f85: v3f85 = ISZERO v3f84
    0x3f87: v3f87 = ISZERO v3f85
    0x3f88: v3f88(0x3fd0) = CONST 
    0x3f8b: JUMPI v3f88(0x3fd0), v3f87

    Begin block 0x3f8c
    prev=[0x3f82], succ=[0x3fd0]
    =================================
    0x3f8d: v3f8d(0x0) = CONST 
    0x3f8f: v3f8f(0x14) = CONST 
    0x3f91: v3f91(0x0) = CONST 
    0x3f94: v3f94(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3fa9: v3fa9 = AND v3f94(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x3faa: v3faa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3fbf: v3fbf = AND v3faa(0xffffffffffffffffffffffffffffffffffffffff), v3fa9
    0x3fc1: MSTORE v3f91(0x0), v3fbf
    0x3fc2: v3fc2(0x20) = CONST 
    0x3fc4: v3fc4(0x20) = ADD v3fc2(0x20), v3f91(0x0)
    0x3fc7: MSTORE v3fc4(0x20), v3f8f(0x14)
    0x3fc8: v3fc8(0x20) = CONST 
    0x3fca: v3fca(0x40) = ADD v3fc8(0x20), v3fc4(0x20)
    0x3fcb: v3fcb(0x0) = CONST 
    0x3fcd: v3fcd = SHA3 v3fcb(0x0), v3fca(0x40)
    0x3fce: v3fce = SLOAD v3fcd
    0x3fcf: v3fcf = GT v3fce, v3f8d(0x0)
    0x120e6: v120e6(0x3fd0) = CONST 
    0x12106: JUMP v120e6(0x3fd0)

    Begin block 0x3fd0
    prev=[0x3f82, 0x3f8c], succ=[0x3fd6, 0x4143]
    =================================
    0x3fd0_0x0: v3fd0_0 = PHI v3f85, v3fcf
    0x3fd1: v3fd1 = ISZERO v3fd0_0
    0x3fd2: v3fd2(0x4143) = CONST 
    0x3fd5: JUMPI v3fd2(0x4143), v3fd1

    Begin block 0x3fd6
    prev=[0x3fd0], succ=[0x4066]
    =================================
    0x3fd6: v3fd6(0x4066) = CONST 
    0x3fd9: v3fd9(0x14) = CONST 
    0x3fdb: v3fdb(0x0) = CONST 
    0x3fde: v3fde(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3ff3: v3ff3 = AND v3fde(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x3ff4: v3ff4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4009: v4009 = AND v3ff4(0xffffffffffffffffffffffffffffffffffffffff), v3ff3
    0x400b: MSTORE v3fdb(0x0), v4009
    0x400c: v400c(0x20) = CONST 
    0x400e: v400e(0x20) = ADD v400c(0x20), v3fdb(0x0)
    0x4011: MSTORE v400e(0x20), v3fd9(0x14)
    0x4012: v4012(0x20) = CONST 
    0x4014: v4014(0x40) = ADD v4012(0x20), v400e(0x20)
    0x4015: v4015(0x0) = CONST 
    0x4017: v4017 = SHA3 v4015(0x0), v4014(0x40)
    0x4018: v4018 = SLOAD v4017
    0x4019: v4019(0x11) = CONST 
    0x401b: v401b(0x0) = CONST 
    0x401e: v401e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4033: v4033 = AND v401e(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x4034: v4034(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4049: v4049 = AND v4034(0xffffffffffffffffffffffffffffffffffffffff), v4033
    0x404b: MSTORE v401b(0x0), v4049
    0x404c: v404c(0x20) = CONST 
    0x404e: v404e(0x20) = ADD v404c(0x20), v401b(0x0)
    0x4051: MSTORE v404e(0x20), v4019(0x11)
    0x4052: v4052(0x20) = CONST 
    0x4054: v4054(0x40) = ADD v4052(0x20), v404e(0x20)
    0x4055: v4055(0x0) = CONST 
    0x4057: v4057 = SHA3 v4055(0x0), v4054(0x40)
    0x4058: v4058 = SLOAD v4057
    0x4059: v4059(0x44ce) = CONST 
    0x405f: v405f(0xffffffff) = CONST 
    0x4064: v4064(0x44ce) = AND v405f(0xffffffff), v4059(0x44ce)
    0x4065: v4065_0 = CALLPRIVATE v4064(0x44ce), v4018, v4058, v3fd6(0x4066)

    Begin block 0x4066
    prev=[0x3fd6], succ=[0x40fb]
    =================================
    0x4066_0x1: v4066_1 = PHI v3d8a(0x0), v3f1e_0
    0x4067: v4067(0x11) = CONST 
    0x4069: v4069(0x0) = CONST 
    0x406c: v406c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4081: v4081 = AND v406c(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x4082: v4082(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4097: v4097 = AND v4082(0xffffffffffffffffffffffffffffffffffffffff), v4081
    0x4099: MSTORE v4069(0x0), v4097
    0x409a: v409a(0x20) = CONST 
    0x409c: v409c(0x20) = ADD v409a(0x20), v4069(0x0)
    0x409f: MSTORE v409c(0x20), v4067(0x11)
    0x40a0: v40a0(0x20) = CONST 
    0x40a2: v40a2(0x40) = ADD v40a0(0x20), v409c(0x20)
    0x40a3: v40a3(0x0) = CONST 
    0x40a5: v40a5 = SHA3 v40a3(0x0), v40a2(0x40)
    0x40a8: SSTORE v40a5, v4065_0
    0x40aa: v40aa(0x40fb) = CONST 
    0x40ad: v40ad(0x14) = CONST 
    0x40af: v40af(0x0) = CONST 
    0x40b2: v40b2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x40c7: v40c7 = AND v40b2(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x40c8: v40c8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x40dd: v40dd = AND v40c8(0xffffffffffffffffffffffffffffffffffffffff), v40c7
    0x40df: MSTORE v40af(0x0), v40dd
    0x40e0: v40e0(0x20) = CONST 
    0x40e2: v40e2(0x20) = ADD v40e0(0x20), v40af(0x0)
    0x40e5: MSTORE v40e2(0x20), v40ad(0x14)
    0x40e6: v40e6(0x20) = CONST 
    0x40e8: v40e8(0x40) = ADD v40e6(0x20), v40e2(0x20)
    0x40e9: v40e9(0x0) = CONST 
    0x40eb: v40eb = SHA3 v40e9(0x0), v40e8(0x40)
    0x40ec: v40ec = SLOAD v40eb
    0x40ee: v40ee(0x44ce) = CONST 
    0x40f4: v40f4(0xffffffff) = CONST 
    0x40f9: v40f9(0x44ce) = AND v40f4(0xffffffff), v40ee(0x44ce)
    0x40fa: v40fa_0 = CALLPRIVATE v40f9(0x44ce), v40ec, v4066_1, v40aa(0x40fb)

    Begin block 0x40fb
    prev=[0x4066], succ=[0x4143]
    =================================
    0x40fe: v40fe(0x0) = CONST 
    0x4100: v4100(0x14) = CONST 
    0x4102: v4102(0x0) = CONST 
    0x4105: v4105(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x411a: v411a = AND v4105(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x411b: v411b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4130: v4130 = AND v411b(0xffffffffffffffffffffffffffffffffffffffff), v411a
    0x4132: MSTORE v4102(0x0), v4130
    0x4133: v4133(0x20) = CONST 
    0x4135: v4135(0x20) = ADD v4133(0x20), v4102(0x0)
    0x4138: MSTORE v4135(0x20), v4100(0x14)
    0x4139: v4139(0x20) = CONST 
    0x413b: v413b(0x40) = ADD v4139(0x20), v4135(0x20)
    0x413c: v413c(0x0) = CONST 
    0x413e: v413e = SHA3 v413c(0x0), v413b(0x40)
    0x4141: SSTORE v413e, v40fe(0x0)
    0x12ae6: v12ae6(0x4143) = CONST 
    0x12b06: JUMP v12ae6(0x4143)

    Begin block 0x4143
    prev=[0x3fd0, 0x40fb], succ=[0x1210]
    =================================
    0x4143_0x0: v4143_0 = PHI v3d8a(0x0), v40fa_0, v3f1e_0
    0x4145: v4145(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x415a: v415a = AND v4145(0xffffffffffffffffffffffffffffffffffffffff), v1200
    0x415b: v415b(0xb12f43980a4ffdbc281c198aa32f5ea64a390cb206d1b275dc1d8ebeb4ea4f31) = CONST 
    0x417d: v417d(0x40) = CONST 
    0x417f: v417f = MLOAD v417d(0x40)
    0x4183: MSTORE v417f, v4143_0
    0x4184: v4184(0x20) = CONST 
    0x4186: v4186 = ADD v4184(0x20), v417f
    0x418a: v418a(0x40) = CONST 
    0x418c: v418c = MLOAD v418a(0x40)
    0x418f: v418f = SUB v4186, v418c
    0x4191: LOG2 v418c, v418f, v415b(0xb12f43980a4ffdbc281c198aa32f5ea64a390cb206d1b275dc1d8ebeb4ea4f31), v415a
    0x4195: JUMP v11cf(0x1210)

    Begin block 0x1210
    prev=[0x4143], succ=[]
    =================================
    0x1211: STOP 

}

function publicIssue(address,uint256)() public {
    Begin block 0x1212
    prev=[], succ=[0x121a, 0x121e]
    =================================
    0x1213: v1213 = CALLVALUE 
    0x1215: v1215 = ISZERO v1213
    0x1216: v1216(0x121e) = CONST 
    0x1219: JUMPI v1216(0x121e), v1215

    Begin block 0x121a
    prev=[0x1212], succ=[]
    =================================
    0x121a: v121a(0x0) = CONST 
    0x121d: REVERT v121a(0x0), v121a(0x0)

    Begin block 0x121e
    prev=[0x1212], succ=[0x1231, 0x1235]
    =================================
    0x1220: v1220(0x126b) = CONST 
    0x1223: v1223(0x4) = CONST 
    0x1226: v1226 = CALLDATASIZE 
    0x1227: v1227 = SUB v1226, v1223(0x4)
    0x1228: v1228(0x40) = CONST 
    0x122b: v122b = LT v1227, v1228(0x40)
    0x122c: v122c = ISZERO v122b
    0x122d: v122d(0x1235) = CONST 
    0x1230: JUMPI v122d(0x1235), v122c

    Begin block 0x1231
    prev=[0x121e], succ=[]
    =================================
    0x1231: v1231(0x0) = CONST 
    0x1234: REVERT v1231(0x0), v1231(0x0)

    Begin block 0x1235
    prev=[0x121e], succ=[0x4196]
    =================================
    0x1237: v1237 = ADD v1223(0x4), v1227
    0x123b: v123b = CALLDATALOAD v1223(0x4)
    0x123c: v123c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1251: v1251 = AND v123c(0xffffffffffffffffffffffffffffffffffffffff), v123b
    0x1253: v1253(0x20) = CONST 
    0x1255: v1255 = ADD v1253(0x20), v1223(0x4)
    0x125b: v125b = CALLDATALOAD v1255
    0x125d: v125d(0x20) = CONST 
    0x125f: v125f = ADD v125d(0x20), v1255
    0x1267: v1267(0x4196) = CONST 
    0x126a: JUMP v1267(0x4196)

    Begin block 0x4196
    prev=[0x1235], succ=[0x41ee, 0x41f2]
    =================================
    0x4197: v4197(0x1) = CONST 
    0x4199: v4199(0x0) = CONST 
    0x419c: v419c = SLOAD v4197(0x1)
    0x419e: v419e(0x100) = CONST 
    0x41a1: v41a1(0x1) = EXP v419e(0x100), v4199(0x0)
    0x41a3: v41a3 = DIV v419c, v41a1(0x1)
    0x41a4: v41a4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x41b9: v41b9 = AND v41a4(0xffffffffffffffffffffffffffffffffffffffff), v41a3
    0x41ba: v41ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x41cf: v41cf = AND v41ba(0xffffffffffffffffffffffffffffffffffffffff), v41b9
    0x41d0: v41d0 = CALLER 
    0x41d1: v41d1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x41e6: v41e6 = AND v41d1(0xffffffffffffffffffffffffffffffffffffffff), v41d0
    0x41e7: v41e7 = EQ v41e6, v41cf
    0x41e8: v41e8 = ISZERO v41e7
    0x41e9: v41e9 = ISZERO v41e8
    0x41ea: v41ea(0x41f2) = CONST 
    0x41ed: JUMPI v41ea(0x41f2), v41e9

    Begin block 0x41ee
    prev=[0x4196], succ=[]
    =================================
    0x41ee: v41ee(0x0) = CONST 
    0x41f1: REVERT v41ee(0x0), v41ee(0x0)

    Begin block 0x41f2
    prev=[0x4196], succ=[0x4216]
    =================================
    0x41f3: v41f3(0x0) = CONST 
    0x41f5: v41f5(0xde0b6b3a7640000) = CONST 
    0x41ff: v41ff = MUL v125b, v41f5(0xde0b6b3a7640000)
    0x4202: v4202(0x4216) = CONST 
    0x4206: v4206(0x7) = CONST 
    0x4208: v4208 = SLOAD v4206(0x7)
    0x4209: v4209(0x44ce) = CONST 
    0x420f: v420f(0xffffffff) = CONST 
    0x4214: v4214(0x44ce) = AND v420f(0xffffffff), v4209(0x44ce)
    0x4215: v4215_0 = CALLPRIVATE v4214(0x44ce), v41ff, v4208, v4202(0x4216)

    Begin block 0x4216
    prev=[0x41f2], succ=[0x422f, 0x4233]
    =================================
    0x4217: v4217(0xde0b6b3a7640000) = CONST 
    0x4220: v4220(0x4946c6180) = CONST 
    0x4226: v4226(0x3f8ea484a3b5da7096000000) = MUL v4220(0x4946c6180), v4217(0xde0b6b3a7640000)
    0x4227: v4227 = LT v4226(0x3f8ea484a3b5da7096000000), v4215_0
    0x4228: v4228 = ISZERO v4227
    0x4229: v4229 = ISZERO v4228
    0x422a: v422a = ISZERO v4229
    0x422b: v422b(0x4233) = CONST 
    0x422e: JUMPI v422b(0x4233), v422a

    Begin block 0x422f
    prev=[0x4216], succ=[]
    =================================
    0x422f: v422f(0x0) = CONST 
    0x4232: REVERT v422f(0x0), v422f(0x0)

    Begin block 0x4233
    prev=[0x4216], succ=[0x4285]
    =================================
    0x4234: v4234(0x4285) = CONST 
    0x4238: v4238(0x11) = CONST 
    0x423a: v423a(0x0) = CONST 
    0x423d: v423d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4252: v4252 = AND v423d(0xffffffffffffffffffffffffffffffffffffffff), v1251
    0x4253: v4253(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4268: v4268 = AND v4253(0xffffffffffffffffffffffffffffffffffffffff), v4252
    0x426a: MSTORE v423a(0x0), v4268
    0x426b: v426b(0x20) = CONST 
    0x426d: v426d(0x20) = ADD v426b(0x20), v423a(0x0)
    0x4270: MSTORE v426d(0x20), v4238(0x11)
    0x4271: v4271(0x20) = CONST 
    0x4273: v4273(0x40) = ADD v4271(0x20), v426d(0x20)
    0x4274: v4274(0x0) = CONST 
    0x4276: v4276 = SHA3 v4274(0x0), v4273(0x40)
    0x4277: v4277 = SLOAD v4276
    0x4278: v4278(0x44ce) = CONST 
    0x427e: v427e(0xffffffff) = CONST 
    0x4283: v4283(0x44ce) = AND v427e(0xffffffff), v4278(0x44ce)
    0x4284: v4284_0 = CALLPRIVATE v4283(0x44ce), v41ff, v4277, v4234(0x4285)

    Begin block 0x4285
    prev=[0x4233], succ=[0x42dd]
    =================================
    0x4286: v4286(0x11) = CONST 
    0x4288: v4288(0x0) = CONST 
    0x428b: v428b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42a0: v42a0 = AND v428b(0xffffffffffffffffffffffffffffffffffffffff), v1251
    0x42a1: v42a1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x42b6: v42b6 = AND v42a1(0xffffffffffffffffffffffffffffffffffffffff), v42a0
    0x42b8: MSTORE v4288(0x0), v42b6
    0x42b9: v42b9(0x20) = CONST 
    0x42bb: v42bb(0x20) = ADD v42b9(0x20), v4288(0x0)
    0x42be: MSTORE v42bb(0x20), v4286(0x11)
    0x42bf: v42bf(0x20) = CONST 
    0x42c1: v42c1(0x40) = ADD v42bf(0x20), v42bb(0x20)
    0x42c2: v42c2(0x0) = CONST 
    0x42c4: v42c4 = SHA3 v42c2(0x0), v42c1(0x40)
    0x42c7: SSTORE v42c4, v4284_0
    0x42c9: v42c9(0x42dd) = CONST 
    0x42cd: v42cd(0x6) = CONST 
    0x42cf: v42cf = SLOAD v42cd(0x6)
    0x42d0: v42d0(0x44ce) = CONST 
    0x42d6: v42d6(0xffffffff) = CONST 
    0x42db: v42db(0x44ce) = AND v42d6(0xffffffff), v42d0(0x44ce)
    0x42dc: v42dc_0 = CALLPRIVATE v42db(0x44ce), v41ff, v42cf, v42c9(0x42dd)

    Begin block 0x42dd
    prev=[0x4285], succ=[0x42f8]
    =================================
    0x42de: v42de(0x6) = CONST 
    0x42e2: SSTORE v42de(0x6), v42dc_0
    0x42e4: v42e4(0x42f8) = CONST 
    0x42e8: v42e8(0x7) = CONST 
    0x42ea: v42ea = SLOAD v42e8(0x7)
    0x42eb: v42eb(0x44ce) = CONST 
    0x42f1: v42f1(0xffffffff) = CONST 
    0x42f6: v42f6(0x44ce) = AND v42f1(0xffffffff), v42eb(0x44ce)
    0x42f7: v42f7_0 = CALLPRIVATE v42f6(0x44ce), v41ff, v42ea, v42e4(0x42f8)

    Begin block 0x42f8
    prev=[0x42dd], succ=[0x4313]
    =================================
    0x42f9: v42f9(0x7) = CONST 
    0x42fd: SSTORE v42f9(0x7), v42f7_0
    0x42ff: v42ff(0x4313) = CONST 
    0x4303: v4303(0x9) = CONST 
    0x4305: v4305 = SLOAD v4303(0x9)
    0x4306: v4306(0x44ce) = CONST 
    0x430c: v430c(0xffffffff) = CONST 
    0x4311: v4311(0x44ce) = AND v430c(0xffffffff), v4306(0x44ce)
    0x4312: v4312_0 = CALLPRIVATE v4311(0x44ce), v41ff, v4305, v42ff(0x4313)

    Begin block 0x4313
    prev=[0x42f8], succ=[0x126b]
    =================================
    0x4314: v4314(0x9) = CONST 
    0x4318: SSTORE v4314(0x9), v4312_0
    0x431b: v431b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4330: v4330 = AND v431b(0xffffffffffffffffffffffffffffffffffffffff), v1251
    0x4331: v4331(0x7c5eb0c2da0dd34a57523f87ea471b21890f00a504311f9959b3fd2d8120864) = CONST 
    0x4353: v4353(0x40) = CONST 
    0x4355: v4355 = MLOAD v4353(0x40)
    0x4359: MSTORE v4355, v41ff
    0x435a: v435a(0x20) = CONST 
    0x435c: v435c = ADD v435a(0x20), v4355
    0x4360: v4360(0x40) = CONST 
    0x4362: v4362 = MLOAD v4360(0x40)
    0x4365: v4365 = SUB v435c, v4362
    0x4367: LOG2 v4362, v4365, v4331(0x7c5eb0c2da0dd34a57523f87ea471b21890f00a504311f9959b3fd2d8120864), v4330
    0x436b: JUMP v1220(0x126b)

    Begin block 0x126b
    prev=[0x4313], succ=[]
    =================================
    0x126c: STOP 

}

function allowance(address,address)() public {
    Begin block 0x126d
    prev=[], succ=[0x1275, 0x1279]
    =================================
    0x126e: v126e = CALLVALUE 
    0x1270: v1270 = ISZERO v126e
    0x1271: v1271(0x1279) = CONST 
    0x1274: JUMPI v1271(0x1279), v1270

    Begin block 0x1275
    prev=[0x126d], succ=[]
    =================================
    0x1275: v1275(0x0) = CONST 
    0x1278: REVERT v1275(0x0), v1275(0x0)

    Begin block 0x1279
    prev=[0x126d], succ=[0x128c, 0x1290]
    =================================
    0x127b: v127b(0x12dc) = CONST 
    0x127e: v127e(0x4) = CONST 
    0x1281: v1281 = CALLDATASIZE 
    0x1282: v1282 = SUB v1281, v127e(0x4)
    0x1283: v1283(0x40) = CONST 
    0x1286: v1286 = LT v1282, v1283(0x40)
    0x1287: v1287 = ISZERO v1286
    0x1288: v1288(0x1290) = CONST 
    0x128b: JUMPI v1288(0x1290), v1287

    Begin block 0x128c
    prev=[0x1279], succ=[]
    =================================
    0x128c: v128c(0x0) = CONST 
    0x128f: REVERT v128c(0x0), v128c(0x0)

    Begin block 0x1290
    prev=[0x1279], succ=[0x436c]
    =================================
    0x1292: v1292 = ADD v127e(0x4), v1282
    0x1296: v1296 = CALLDATALOAD v127e(0x4)
    0x1297: v1297(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12ac: v12ac = AND v1297(0xffffffffffffffffffffffffffffffffffffffff), v1296
    0x12ae: v12ae(0x20) = CONST 
    0x12b0: v12b0 = ADD v12ae(0x20), v127e(0x4)
    0x12b6: v12b6 = CALLDATALOAD v12b0
    0x12b7: v12b7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x12cc: v12cc = AND v12b7(0xffffffffffffffffffffffffffffffffffffffff), v12b6
    0x12ce: v12ce(0x20) = CONST 
    0x12d0: v12d0 = ADD v12ce(0x20), v12b0
    0x12d8: v12d8(0x436c) = CONST 
    0x12db: JUMP v12d8(0x436c)

    Begin block 0x436c
    prev=[0x1290], succ=[0x12dc]
    =================================
    0x436d: v436d(0x0) = CONST 
    0x436f: v436f(0x12) = CONST 
    0x4371: v4371(0x0) = CONST 
    0x4374: v4374(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x4389: v4389 = AND v4374(0xffffffffffffffffffffffffffffffffffffffff), v12ac
    0x438a: v438a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x439f: v439f = AND v438a(0xffffffffffffffffffffffffffffffffffffffff), v4389
    0x43a1: MSTORE v4371(0x0), v439f
    0x43a2: v43a2(0x20) = CONST 
    0x43a4: v43a4(0x20) = ADD v43a2(0x20), v4371(0x0)
    0x43a7: MSTORE v43a4(0x20), v436f(0x12)
    0x43a8: v43a8(0x20) = CONST 
    0x43aa: v43aa(0x40) = ADD v43a8(0x20), v43a4(0x20)
    0x43ab: v43ab(0x0) = CONST 
    0x43ad: v43ad = SHA3 v43ab(0x0), v43aa(0x40)
    0x43ae: v43ae(0x0) = CONST 
    0x43b1: v43b1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43c6: v43c6 = AND v43b1(0xffffffffffffffffffffffffffffffffffffffff), v12cc
    0x43c7: v43c7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x43dc: v43dc = AND v43c7(0xffffffffffffffffffffffffffffffffffffffff), v43c6
    0x43de: MSTORE v43ae(0x0), v43dc
    0x43df: v43df(0x20) = CONST 
    0x43e1: v43e1(0x20) = ADD v43df(0x20), v43ae(0x0)
    0x43e4: MSTORE v43e1(0x20), v43ad
    0x43e5: v43e5(0x20) = CONST 
    0x43e7: v43e7(0x40) = ADD v43e5(0x20), v43e1(0x20)
    0x43e8: v43e8(0x0) = CONST 
    0x43ea: v43ea = SHA3 v43e8(0x0), v43e7(0x40)
    0x43eb: v43eb = SLOAD v43ea
    0x43f2: JUMP v127b(0x12dc)

    Begin block 0x12dc
    prev=[0x436c], succ=[]
    =================================
    0x12dd: v12dd(0x40) = CONST 
    0x12df: v12df = MLOAD v12dd(0x40)
    0x12e3: MSTORE v12df, v43eb
    0x12e4: v12e4(0x20) = CONST 
    0x12e6: v12e6 = ADD v12e4(0x20), v12df
    0x12ea: v12ea(0x40) = CONST 
    0x12ec: v12ec = MLOAD v12ea(0x40)
    0x12ef: v12ef = SUB v12e6, v12ec
    0x12f1: RETURN v12ec, v12ef

}

function tokenIssuedMkt()() public {
    Begin block 0x12f2
    prev=[], succ=[0x12fa, 0x12fe]
    =================================
    0x12f3: v12f3 = CALLVALUE 
    0x12f5: v12f5 = ISZERO v12f3
    0x12f6: v12f6(0x12fe) = CONST 
    0x12f9: JUMPI v12f6(0x12fe), v12f5

    Begin block 0x12fa
    prev=[0x12f2], succ=[]
    =================================
    0x12fa: v12fa(0x0) = CONST 
    0x12fd: REVERT v12fa(0x0), v12fa(0x0)

    Begin block 0x12fe
    prev=[0x12f2], succ=[0x43f3]
    =================================
    0x1300: v1300(0x1307) = CONST 
    0x1303: v1303(0x43f3) = CONST 
    0x1306: JUMP v1303(0x43f3)

    Begin block 0x43f3
    prev=[0x12fe], succ=[0x1307]
    =================================
    0x43f4: v43f4(0xb) = CONST 
    0x43f6: v43f6 = SLOAD v43f4(0xb)
    0x43f8: JUMP v1300(0x1307)

    Begin block 0x1307
    prev=[0x43f3], succ=[]
    =================================
    0x1308: v1308(0x40) = CONST 
    0x130a: v130a = MLOAD v1308(0x40)
    0x130e: MSTORE v130a, v43f6
    0x130f: v130f(0x20) = CONST 
    0x1311: v1311 = ADD v130f(0x20), v130a
    0x1315: v1315(0x40) = CONST 
    0x1317: v1317 = MLOAD v1315(0x40)
    0x131a: v131a = SUB v1311, v1317
    0x131c: RETURN v1317, v131a

}

function tokenLock()() public {
    Begin block 0x131d
    prev=[], succ=[0x1325, 0x1329]
    =================================
    0x131e: v131e = CALLVALUE 
    0x1320: v1320 = ISZERO v131e
    0x1321: v1321(0x1329) = CONST 
    0x1324: JUMPI v1321(0x1329), v1320

    Begin block 0x1325
    prev=[0x131d], succ=[]
    =================================
    0x1325: v1325(0x0) = CONST 
    0x1328: REVERT v1325(0x0), v1325(0x0)

    Begin block 0x1329
    prev=[0x131d], succ=[0x43f9]
    =================================
    0x132b: v132b(0x1332) = CONST 
    0x132e: v132e(0x43f9) = CONST 
    0x1331: JUMP v132e(0x43f9)

    Begin block 0x43f9
    prev=[0x1329], succ=[0x1332]
    =================================
    0x43fa: v43fa(0x17) = CONST 
    0x43fc: v43fc(0x0) = CONST 
    0x43ff: v43ff = SLOAD v43fa(0x17)
    0x4401: v4401(0x100) = CONST 
    0x4404: v4404(0x1) = EXP v4401(0x100), v43fc(0x0)
    0x4406: v4406 = DIV v43ff, v4404(0x1)
    0x4407: v4407(0xff) = CONST 
    0x4409: v4409 = AND v4407(0xff), v4406
    0x440b: JUMP v132b(0x1332)

    Begin block 0x1332
    prev=[0x43f9], succ=[]
    =================================
    0x1333: v1333(0x40) = CONST 
    0x1335: v1335 = MLOAD v1333(0x40)
    0x1338: v1338 = ISZERO v4409
    0x1339: v1339 = ISZERO v1338
    0x133a: v133a = ISZERO v1339
    0x133b: v133b = ISZERO v133a
    0x133d: MSTORE v1335, v133b
    0x133e: v133e(0x20) = CONST 
    0x1340: v1340 = ADD v133e(0x20), v1335
    0x1344: v1344(0x40) = CONST 
    0x1346: v1346 = MLOAD v1344(0x40)
    0x1349: v1349 = SUB v1340, v1346
    0x134b: RETURN v1346, v1349

}

function master()() public {
    Begin block 0x134c
    prev=[], succ=[0x1354, 0x1358]
    =================================
    0x134d: v134d = CALLVALUE 
    0x134f: v134f = ISZERO v134d
    0x1350: v1350(0x1358) = CONST 
    0x1353: JUMPI v1350(0x1358), v134f

    Begin block 0x1354
    prev=[0x134c], succ=[]
    =================================
    0x1354: v1354(0x0) = CONST 
    0x1357: REVERT v1354(0x0), v1354(0x0)

    Begin block 0x1358
    prev=[0x134c], succ=[0x440c]
    =================================
    0x135a: v135a(0x1361) = CONST 
    0x135d: v135d(0x440c) = CONST 
    0x1360: JUMP v135d(0x440c)

    Begin block 0x440c
    prev=[0x1358], succ=[0x1361]
    =================================
    0x440d: v440d(0x0) = CONST 
    0x4411: v4411 = SLOAD v440d(0x0)
    0x4413: v4413(0x100) = CONST 
    0x4416: v4416(0x1) = EXP v4413(0x100), v440d(0x0)
    0x4418: v4418 = DIV v4411, v4416(0x1)
    0x4419: v4419(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x442e: v442e = AND v4419(0xffffffffffffffffffffffffffffffffffffffff), v4418
    0x4430: JUMP v135a(0x1361)

    Begin block 0x1361
    prev=[0x440c], succ=[]
    =================================
    0x1362: v1362(0x40) = CONST 
    0x1364: v1364 = MLOAD v1362(0x40)
    0x1367: v1367(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x137c: v137c = AND v1367(0xffffffffffffffffffffffffffffffffffffffff), v442e
    0x137d: v137d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1392: v1392 = AND v137d(0xffffffffffffffffffffffffffffffffffffffff), v137c
    0x1394: MSTORE v1364, v1392
    0x1395: v1395(0x20) = CONST 
    0x1397: v1397 = ADD v1395(0x20), v1364
    0x139b: v139b(0x40) = CONST 
    0x139d: v139d = MLOAD v139b(0x40)
    0x13a0: v13a0 = SUB v1397, v139d
    0x13a2: RETURN v139d, v13a0

}

function tokenIssuedReserve()() public {
    Begin block 0x13a3
    prev=[], succ=[0x13ab, 0x13af]
    =================================
    0x13a4: v13a4 = CALLVALUE 
    0x13a6: v13a6 = ISZERO v13a4
    0x13a7: v13a7(0x13af) = CONST 
    0x13aa: JUMPI v13a7(0x13af), v13a6

    Begin block 0x13ab
    prev=[0x13a3], succ=[]
    =================================
    0x13ab: v13ab(0x0) = CONST 
    0x13ae: REVERT v13ab(0x0), v13ab(0x0)

    Begin block 0x13af
    prev=[0x13a3], succ=[0x4431]
    =================================
    0x13b1: v13b1(0x13b8) = CONST 
    0x13b4: v13b4(0x4431) = CONST 
    0x13b7: JUMP v13b4(0x4431)

    Begin block 0x4431
    prev=[0x13af], succ=[0x13b8]
    =================================
    0x4432: v4432(0xe) = CONST 
    0x4434: v4434 = SLOAD v4432(0xe)
    0x4436: JUMP v13b1(0x13b8)

    Begin block 0x13b8
    prev=[0x4431], succ=[]
    =================================
    0x13b9: v13b9(0x40) = CONST 
    0x13bb: v13bb = MLOAD v13b9(0x40)
    0x13bf: MSTORE v13bb, v4434
    0x13c0: v13c0(0x20) = CONST 
    0x13c2: v13c2 = ADD v13c0(0x20), v13bb
    0x13c6: v13c6(0x40) = CONST 
    0x13c8: v13c8 = MLOAD v13c6(0x40)
    0x13cb: v13cb = SUB v13c2, v13c8
    0x13cd: RETURN v13c8, v13cb

}

function teamVestingDate()() public {
    Begin block 0x13ce
    prev=[], succ=[0x13d6, 0x13da]
    =================================
    0x13cf: v13cf = CALLVALUE 
    0x13d1: v13d1 = ISZERO v13cf
    0x13d2: v13d2(0x13da) = CONST 
    0x13d5: JUMPI v13d2(0x13da), v13d1

    Begin block 0x13d6
    prev=[0x13ce], succ=[]
    =================================
    0x13d6: v13d6(0x0) = CONST 
    0x13d9: REVERT v13d6(0x0), v13d6(0x0)

    Begin block 0x13da
    prev=[0x13ce], succ=[0x4437]
    =================================
    0x13dc: v13dc(0x13e3) = CONST 
    0x13df: v13df(0x4437) = CONST 
    0x13e2: JUMP v13df(0x4437)

    Begin block 0x4437
    prev=[0x13da], succ=[0x13e3]
    =================================
    0x4438: v4438(0x278d00) = CONST 
    0x443c: v443c(0x2) = CONST 
    0x443e: v443e(0x4f1a00) = MUL v443c(0x2), v4438(0x278d00)
    0x4440: JUMP v13dc(0x13e3)

    Begin block 0x13e3
    prev=[0x4437], succ=[]
    =================================
    0x13e4: v13e4(0x40) = CONST 
    0x13e6: v13e6 = MLOAD v13e4(0x40)
    0x13ea: MSTORE v13e6, v443e(0x4f1a00)
    0x13eb: v13eb(0x20) = CONST 
    0x13ed: v13ed = ADD v13eb(0x20), v13e6
    0x13f1: v13f1(0x40) = CONST 
    0x13f3: v13f3 = MLOAD v13f1(0x40)
    0x13f6: v13f6 = SUB v13ed, v13f3
    0x13f8: RETURN v13f3, v13f6

}

function 0x13f9(v13f9arg0) private {
    Begin block 0x13f9
    prev=[], succ=[0x1449, 0x27e2c]
    =================================
    0x13fa: v13fa(0x3) = CONST 
    0x13fd: v13fd = SLOAD v13fa(0x3)
    0x13fe: v13fe(0x1) = CONST 
    0x1401: v1401(0x1) = CONST 
    0x1403: v1403 = AND v1401(0x1), v13fd
    0x1404: v1404 = ISZERO v1403
    0x1405: v1405(0x100) = CONST 
    0x1408: v1408 = MUL v1405(0x100), v1404
    0x1409: v1409 = SUB v1408, v13fe(0x1)
    0x140a: v140a = AND v1409, v13fd
    0x140b: v140b(0x2) = CONST 
    0x140e: v140e = DIV v140a, v140b(0x2)
    0x1410: v1410(0x1f) = CONST 
    0x1412: v1412 = ADD v1410(0x1f), v140e
    0x1413: v1413(0x20) = CONST 
    0x1417: v1417 = DIV v1412, v1413(0x20)
    0x1418: v1418 = MUL v1417, v1413(0x20)
    0x1419: v1419(0x20) = CONST 
    0x141b: v141b = ADD v1419(0x20), v1418
    0x141c: v141c(0x40) = CONST 
    0x141e: v141e = MLOAD v141c(0x40)
    0x1421: v1421 = ADD v141e, v141b
    0x1422: v1422(0x40) = CONST 
    0x1424: MSTORE v1422(0x40), v1421
    0x142b: MSTORE v141e, v140e
    0x142c: v142c(0x20) = CONST 
    0x142e: v142e = ADD v142c(0x20), v141e
    0x1431: v1431 = SLOAD v13fa(0x3)
    0x1432: v1432(0x1) = CONST 
    0x1435: v1435(0x1) = CONST 
    0x1437: v1437 = AND v1435(0x1), v1431
    0x1438: v1438 = ISZERO v1437
    0x1439: v1439(0x100) = CONST 
    0x143c: v143c = MUL v1439(0x100), v1438
    0x143d: v143d = SUB v143c, v1432(0x1)
    0x143e: v143e = AND v143d, v1431
    0x143f: v143f(0x2) = CONST 
    0x1442: v1442 = DIV v143e, v143f(0x2)
    0x1444: v1444 = ISZERO v1442
    0x1445: v1445(0x27e2c) = CONST 
    0x1448: JUMPI v1445(0x27e2c), v1444

    Begin block 0x1449
    prev=[0x13f9], succ=[0x1451, 0x1464]
    =================================
    0x144a: v144a(0x1f) = CONST 
    0x144c: v144c = LT v144a(0x1f), v1442
    0x144d: v144d(0x1464) = CONST 
    0x1450: JUMPI v144d(0x1464), v144c

    Begin block 0x1451
    prev=[0x1449], succ=[0x27e53]
    =================================
    0x1451: v1451(0x100) = CONST 
    0x1456: v1456 = SLOAD v13fa(0x3)
    0x1457: v1457 = DIV v1456, v1451(0x100)
    0x1458: v1458 = MUL v1457, v1451(0x100)
    0x145a: MSTORE v142e, v1458
    0x145c: v145c(0x20) = CONST 
    0x145e: v145e = ADD v145c(0x20), v142e
    0x1460: v1460(0x27e53) = CONST 
    0x1463: JUMP v1460(0x27e53)

    Begin block 0x27e53
    prev=[0x1451], succ=[]
    =================================
    0x27e5a: RETURNPRIVATE v13f9arg0, v141e, v13f9arg0

    Begin block 0x1464
    prev=[0x1449], succ=[0x1472]
    =================================
    0x1466: v1466 = ADD v142e, v1442
    0x1469: v1469(0x0) = CONST 
    0x146b: MSTORE v1469(0x0), v13fa(0x3)
    0x146c: v146c(0x20) = CONST 
    0x146e: v146e(0x0) = CONST 
    0x1470: v1470 = SHA3 v146e(0x0), v146c(0x20)
    0xb2e6: vb2e6(0x1472) = CONST 
    0xb306: JUMP vb2e6(0x1472)

    Begin block 0x1472
    prev=[0x1464, 0x1472], succ=[0x1472, 0x1486]
    =================================
    0x1472_0x0: v1472_0 = PHI v142e, v147e
    0x1472_0x1: v1472_1 = PHI v1470, v147a
    0x1474: v1474 = SLOAD v1472_1
    0x1476: MSTORE v1472_0, v1474
    0x1478: v1478(0x1) = CONST 
    0x147a: v147a = ADD v1478(0x1), v1472_1
    0x147c: v147c(0x20) = CONST 
    0x147e: v147e = ADD v147c(0x20), v1472_0
    0x1481: v1481 = GT v1466, v147e
    0x1482: v1482(0x1472) = CONST 
    0x1485: JUMPI v1482(0x1472), v1481

    Begin block 0x1486
    prev=[0x1472], succ=[0x27f30]
    =================================
    0x1488: v1488 = SUB v147e, v1466
    0x1489: v1489(0x1f) = CONST 
    0x148b: v148b = AND v1489(0x1f), v1488
    0x148d: v148d = ADD v1466, v148b
    0xbce6: vbce6(0x27f30) = CONST 
    0xbd06: JUMP vbce6(0x27f30)

    Begin block 0x27f30
    prev=[0x1486], succ=[]
    =================================
    0x27f37: RETURNPRIVATE v13f9arg0, v141e, v13f9arg0

    Begin block 0x27e2c
    prev=[0x13f9], succ=[]
    =================================
    0x27e33: RETURNPRIVATE v13f9arg0, v141e, v13f9arg0

}

function 0x1fdc(v1fdcarg0) private {
    Begin block 0x1fdc
    prev=[], succ=[0x2034, 0x2038]
    =================================
    0x1fdd: v1fdd(0x2) = CONST 
    0x1fdf: v1fdf(0x0) = CONST 
    0x1fe2: v1fe2 = SLOAD v1fdd(0x2)
    0x1fe4: v1fe4(0x100) = CONST 
    0x1fe7: v1fe7(0x1) = EXP v1fe4(0x100), v1fdf(0x0)
    0x1fe9: v1fe9 = DIV v1fe2, v1fe7(0x1)
    0x1fea: v1fea(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1fff: v1fff = AND v1fea(0xffffffffffffffffffffffffffffffffffffffff), v1fe9
    0x2000: v2000(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2015: v2015 = AND v2000(0xffffffffffffffffffffffffffffffffffffffff), v1fff
    0x2016: v2016 = CALLER 
    0x2017: v2017(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x202c: v202c = AND v2017(0xffffffffffffffffffffffffffffffffffffffff), v2016
    0x202d: v202d = EQ v202c, v2015
    0x202e: v202e = ISZERO v202d
    0x202f: v202f = ISZERO v202e
    0x2030: v2030(0x2038) = CONST 
    0x2033: JUMPI v2030(0x2038), v202f

    Begin block 0x2034
    prev=[0x1fdc], succ=[]
    =================================
    0x2034: v2034(0x0) = CONST 
    0x2037: REVERT v2034(0x0), v2034(0x0)

    Begin block 0x2038
    prev=[0x1fdc], succ=[0x2056, 0x205a]
    =================================
    0x2039: v2039(0x1) = CONST 
    0x203b: v203b(0x0) = ISZERO v2039(0x1)
    0x203c: v203c(0x1) = ISZERO v203b(0x0)
    0x203d: v203d(0x17) = CONST 
    0x203f: v203f(0x1) = CONST 
    0x2042: v2042 = SLOAD v203d(0x17)
    0x2044: v2044(0x100) = CONST 
    0x2047: v2047(0x100) = EXP v2044(0x100), v203f(0x1)
    0x2049: v2049 = DIV v2042, v2047(0x100)
    0x204a: v204a(0xff) = CONST 
    0x204c: v204c = AND v204a(0xff), v2049
    0x204d: v204d = ISZERO v204c
    0x204e: v204e = ISZERO v204d
    0x204f: v204f = EQ v204e, v203c(0x1)
    0x2050: v2050 = ISZERO v204f
    0x2051: v2051 = ISZERO v2050
    0x2052: v2052(0x205a) = CONST 
    0x2055: JUMPI v2052(0x205a), v2051

    Begin block 0x2056
    prev=[0x2038], succ=[]
    =================================
    0x2056: v2056(0x0) = CONST 
    0x2059: REVERT v2056(0x0), v2056(0x0)

    Begin block 0x205a
    prev=[0x2038], succ=[0x2088]
    =================================
    0x205b: v205b(0x0) = CONST 
    0x205d: v205d(0x17) = CONST 
    0x205f: v205f(0x1) = CONST 
    0x2061: v2061(0x100) = CONST 
    0x2064: v2064(0x100) = EXP v2061(0x100), v205f(0x1)
    0x2066: v2066 = SLOAD v205d(0x17)
    0x2068: v2068(0xff) = CONST 
    0x206a: v206a(0xff00) = MUL v2068(0xff), v2064(0x100)
    0x206b: v206b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff) = NOT v206a(0xff00)
    0x206c: v206c = AND v206b(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00ff), v2066
    0x206f: v206f(0x1) = ISZERO v205b(0x0)
    0x2070: v2070(0x0) = ISZERO v206f(0x1)
    0x2071: v2071(0x0) = MUL v2070(0x0), v2064(0x100)
    0x2072: v2072 = OR v2071(0x0), v206c
    0x2074: SSTORE v205d(0x17), v2072
    0x2076: v2076(0x0) = CONST 
    0x2078: v2078 = TIMESTAMP 
    0x207c: v207c(0x18) = CONST 
    0x2080: SSTORE v207c(0x18), v2078
    0x2082: v2082(0x0) = CONST 
    0x2084: v2084(0x1) = CONST 
    0xd0e6: vd0e6(0x2088) = CONST 
    0xd106: JUMP vd0e6(0x2088)

    Begin block 0x2088
    prev=[0x205a, 0x20c6], succ=[0x2093, 0x20ea]
    =================================
    0x2088_0x0: v2088_0 = PHI v2084(0x1), v20e2
    0x2089: v2089(0x10) = CONST 
    0x208c: v208c = GT v2088_0, v2089(0x10)
    0x208d: v208d = ISZERO v208c
    0x208e: v208e = ISZERO v208d
    0x208f: v208f(0x20ea) = CONST 
    0x2092: JUMPI v208f(0x20ea), v208e

    Begin block 0x2093
    prev=[0x2088], succ=[0x20c6]
    =================================
    0x2093: v2093(0x20c6) = CONST 
    0x2093_0x0: v2093_0 = PHI v2084(0x1), v20e2
    0x2096: v2096(0xde0b6b3a7640000) = CONST 
    0x209f: v209f(0x14efa650) = CONST 
    0x20a4: v20a4(0x1228c14a77ead0b27400000) = MUL v209f(0x14efa650), v2096(0xde0b6b3a7640000)
    0x20a5: v20a5(0x15) = CONST 
    0x20a7: v20a7(0x0) = CONST 
    0x20ab: MSTORE v20a7(0x0), v2093_0
    0x20ac: v20ac(0x20) = CONST 
    0x20ae: v20ae(0x20) = ADD v20ac(0x20), v20a7(0x0)
    0x20b1: MSTORE v20ae(0x20), v20a5(0x15)
    0x20b2: v20b2(0x20) = CONST 
    0x20b4: v20b4(0x40) = ADD v20b2(0x20), v20ae(0x20)
    0x20b5: v20b5(0x0) = CONST 
    0x20b7: v20b7 = SHA3 v20b5(0x0), v20b4(0x40)
    0x20b8: v20b8 = SLOAD v20b7
    0x20b9: v20b9(0x44ce) = CONST 
    0x20bf: v20bf(0xffffffff) = CONST 
    0x20c4: v20c4(0x44ce) = AND v20bf(0xffffffff), v20b9(0x44ce)
    0x20c5: v20c5_0 = CALLPRIVATE v20c4(0x44ce), v20a4(0x1228c14a77ead0b27400000), v20b8, v2093(0x20c6)

    Begin block 0x20c6
    prev=[0x2093], succ=[0x2088]
    =================================
    0x20c6_0x1: v20c6_1 = PHI v2084(0x1), v20e2
    0x20c7: v20c7(0x15) = CONST 
    0x20c9: v20c9(0x0) = CONST 
    0x20cd: MSTORE v20c9(0x0), v20c6_1
    0x20ce: v20ce(0x20) = CONST 
    0x20d0: v20d0(0x20) = ADD v20ce(0x20), v20c9(0x0)
    0x20d3: MSTORE v20d0(0x20), v20c7(0x15)
    0x20d4: v20d4(0x20) = CONST 
    0x20d6: v20d6(0x40) = ADD v20d4(0x20), v20d0(0x20)
    0x20d7: v20d7(0x0) = CONST 
    0x20d9: v20d9 = SHA3 v20d7(0x0), v20d6(0x40)
    0x20dc: SSTORE v20d9, v20c5_0
    0x20e0: v20e0(0x1) = CONST 
    0x20e2: v20e2 = ADD v20e0(0x1), v20c6_1
    0x20e6: v20e6(0x2088) = CONST 
    0x20e9: JUMP v20e6(0x2088)

    Begin block 0x20ea
    prev=[0x2088], succ=[0x20f2]
    =================================
    0x20ec: v20ec(0x0) = CONST 
    0x20ee: v20ee(0x1) = CONST 
    0xdae6: vdae6(0x20f2) = CONST 
    0xdb06: JUMP vdae6(0x20f2)

    Begin block 0x20f2
    prev=[0x20ea, 0x2130], succ=[0x20fd, 0x2154]
    =================================
    0x20f2_0x0: v20f2_0 = PHI v20ee(0x1), v214c
    0x20f3: v20f3(0x4) = CONST 
    0x20f6: v20f6 = GT v20f2_0, v20f3(0x4)
    0x20f7: v20f7 = ISZERO v20f6
    0x20f8: v20f8 = ISZERO v20f7
    0x20f9: v20f9(0x2154) = CONST 
    0x20fc: JUMPI v20f9(0x2154), v20f8

    Begin block 0x20fd
    prev=[0x20f2], succ=[0x2130]
    =================================
    0x20fd: v20fd(0x2130) = CONST 
    0x20fd_0x0: v20fd_0 = PHI v20ee(0x1), v214c
    0x2100: v2100(0xde0b6b3a7640000) = CONST 
    0x2109: v2109(0x29df4ca0) = CONST 
    0x210e: v210e(0x24518294efd5a164e800000) = MUL v2109(0x29df4ca0), v2100(0xde0b6b3a7640000)
    0x210f: v210f(0x16) = CONST 
    0x2111: v2111(0x0) = CONST 
    0x2115: MSTORE v2111(0x0), v20fd_0
    0x2116: v2116(0x20) = CONST 
    0x2118: v2118(0x20) = ADD v2116(0x20), v2111(0x0)
    0x211b: MSTORE v2118(0x20), v210f(0x16)
    0x211c: v211c(0x20) = CONST 
    0x211e: v211e(0x40) = ADD v211c(0x20), v2118(0x20)
    0x211f: v211f(0x0) = CONST 
    0x2121: v2121 = SHA3 v211f(0x0), v211e(0x40)
    0x2122: v2122 = SLOAD v2121
    0x2123: v2123(0x44ce) = CONST 
    0x2129: v2129(0xffffffff) = CONST 
    0x212e: v212e(0x44ce) = AND v2129(0xffffffff), v2123(0x44ce)
    0x212f: v212f_0 = CALLPRIVATE v212e(0x44ce), v210e(0x24518294efd5a164e800000), v2122, v20fd(0x2130)

    Begin block 0x2130
    prev=[0x20fd], succ=[0x20f2]
    =================================
    0x2130_0x1: v2130_1 = PHI v20ee(0x1), v214c
    0x2131: v2131(0x16) = CONST 
    0x2133: v2133(0x0) = CONST 
    0x2137: MSTORE v2133(0x0), v2130_1
    0x2138: v2138(0x20) = CONST 
    0x213a: v213a(0x20) = ADD v2138(0x20), v2133(0x0)
    0x213d: MSTORE v213a(0x20), v2131(0x16)
    0x213e: v213e(0x20) = CONST 
    0x2140: v2140(0x40) = ADD v213e(0x20), v213a(0x20)
    0x2141: v2141(0x0) = CONST 
    0x2143: v2143 = SHA3 v2141(0x0), v2140(0x40)
    0x2146: SSTORE v2143, v212f_0
    0x214a: v214a(0x1) = CONST 
    0x214c: v214c = ADD v214a(0x1), v2130_1
    0x2150: v2150(0x20f2) = CONST 
    0x2153: JUMP v2150(0x20f2)

    Begin block 0x2154
    prev=[0x20f2], succ=[]
    =================================
    0x2157: RETURNPRIVATE v1fdcarg0

}

function 0x261e(v261earg0, v261earg1, v261earg2, v261earg3) private {
    Begin block 0x261e
    prev=[], succ=[0x2676, 0x267a]
    =================================
    0x261f: v261f(0x2) = CONST 
    0x2621: v2621(0x0) = CONST 
    0x2624: v2624 = SLOAD v261f(0x2)
    0x2626: v2626(0x100) = CONST 
    0x2629: v2629(0x1) = EXP v2626(0x100), v2621(0x0)
    0x262b: v262b = DIV v2624, v2629(0x1)
    0x262c: v262c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2641: v2641 = AND v262c(0xffffffffffffffffffffffffffffffffffffffff), v262b
    0x2642: v2642(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2657: v2657 = AND v2642(0xffffffffffffffffffffffffffffffffffffffff), v2641
    0x2658: v2658 = CALLER 
    0x2659: v2659(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x266e: v266e = AND v2659(0xffffffffffffffffffffffffffffffffffffffff), v2658
    0x266f: v266f = EQ v266e, v2657
    0x2670: v2670 = ISZERO v266f
    0x2671: v2671 = ISZERO v2670
    0x2672: v2672(0x267a) = CONST 
    0x2675: JUMPI v2672(0x267a), v2671

    Begin block 0x2676
    prev=[0x261e], succ=[]
    =================================
    0x2676: v2676(0x0) = CONST 
    0x2679: REVERT v2676(0x0), v2676(0x0)

    Begin block 0x267a
    prev=[0x261e], succ=[0x26b0, 0x2716]
    =================================
    0x267b: v267b(0x0) = CONST 
    0x267d: v267d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2692: v2692(0x0) = AND v267d(0xffffffffffffffffffffffffffffffffffffffff), v267b(0x0)
    0x2694: v2694(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26a9: v26a9 = AND v2694(0xffffffffffffffffffffffffffffffffffffffff), v261earg2
    0x26aa: v26aa = EQ v26a9, v2692(0x0)
    0x26ab: v26ab = ISZERO v26aa
    0x26ac: v26ac(0x2716) = CONST 
    0x26af: JUMPI v26ac(0x2716), v26ab

    Begin block 0x26b0
    prev=[0x267a], succ=[0x26c7]
    =================================
    0x26b0: v26b0(0x0) = CONST 
    0x26b2: v26b2(0x26c7) = CONST 
    0x26b6: v26b6(0xa) = CONST 
    0x26b8: v26b8 = EXP v26b6(0xa), v261earg1
    0x26ba: v26ba(0x44ec) = CONST 
    0x26c0: v26c0(0xffffffff) = CONST 
    0x26c5: v26c5(0x44ec) = AND v26c0(0xffffffff), v26ba(0x44ec)
    0x26c6: v26c6_0 = CALLPRIVATE v26c5(0x44ec), v26b8, v261earg0, v26b2(0x26c7)

    Begin block 0x26c7
    prev=[0x26b0], succ=[0x2706, 0x270f]
    =================================
    0x26ca: v26ca = CALLER 
    0x26cb: v26cb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x26e0: v26e0 = AND v26cb(0xffffffffffffffffffffffffffffffffffffffff), v26ca
    0x26e1: v26e1(0x8fc) = CONST 
    0x26e7: v26e7 = ISZERO v26c6_0
    0x26e8: v26e8 = MUL v26e7, v26e1(0x8fc)
    0x26ea: v26ea(0x40) = CONST 
    0x26ec: v26ec = MLOAD v26ea(0x40)
    0x26ed: v26ed(0x0) = CONST 
    0x26ef: v26ef(0x40) = CONST 
    0x26f1: v26f1 = MLOAD v26ef(0x40)
    0x26f4: v26f4 = SUB v26ec, v26f1
    0x26f9: v26f9 = CALL v26e8, v26e0, v26c6_0, v26f1, v26f4, v26f1, v26ed(0x0)
    0x26ff: v26ff = ISZERO v26f9
    0x2701: v2701 = ISZERO v26ff
    0x2702: v2702(0x270f) = CONST 
    0x2705: JUMPI v2702(0x270f), v2701

    Begin block 0x2706
    prev=[0x26c7], succ=[]
    =================================
    0x2706: v2706 = RETURNDATASIZE 
    0x2707: v2707(0x0) = CONST 
    0x270a: RETURNDATACOPY v2707(0x0), v2707(0x0), v2706
    0x270b: v270b = RETURNDATASIZE 
    0x270c: v270c(0x0) = CONST 
    0x270e: REVERT v270c(0x0), v270b

    Begin block 0x270f
    prev=[0x26c7], succ=[0x27e7a]
    =================================
    0x2712: v2712(0x27e7a) = CONST 
    0x2715: JUMP v2712(0x27e7a)

    Begin block 0x27e7a
    prev=[0x270f], succ=[]
    =================================
    0x27e7e: RETURNPRIVATE v261earg3

    Begin block 0x2716
    prev=[0x267a], succ=[0x272e]
    =================================
    0x2717: v2717(0x0) = CONST 
    0x2719: v2719(0x272e) = CONST 
    0x271d: v271d(0xa) = CONST 
    0x271f: v271f = EXP v271d(0xa), v261earg1
    0x2721: v2721(0x44ec) = CONST 
    0x2727: v2727(0xffffffff) = CONST 
    0x272c: v272c(0x44ec) = AND v2727(0xffffffff), v2721(0x44ec)
    0x272d: v272d_0 = CALLPRIVATE v272c(0x44ec), v271f, v261earg0, v2719(0x272e)

    Begin block 0x272e
    prev=[0x2716], succ=[0x27cf, 0x27d3]
    =================================
    0x2732: v2732(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2747: v2747 = AND v2732(0xffffffffffffffffffffffffffffffffffffffff), v261earg2
    0x2748: v2748(0xa9059cbb) = CONST 
    0x274d: v274d = CALLER 
    0x274f: v274f(0x40) = CONST 
    0x2751: v2751 = MLOAD v274f(0x40)
    0x2753: v2753(0xffffffff) = CONST 
    0x2758: v2758(0xa9059cbb) = AND v2753(0xffffffff), v2748(0xa9059cbb)
    0x2759: v2759(0x100000000000000000000000000000000000000000000000000000000) = CONST 
    0x2777: v2777(0xa9059cbb00000000000000000000000000000000000000000000000000000000) = MUL v2759(0x100000000000000000000000000000000000000000000000000000000), v2758(0xa9059cbb)
    0x2779: MSTORE v2751, v2777(0xa9059cbb00000000000000000000000000000000000000000000000000000000)
    0x277a: v277a(0x4) = CONST 
    0x277c: v277c = ADD v277a(0x4), v2751
    0x277f: v277f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2794: v2794 = AND v277f(0xffffffffffffffffffffffffffffffffffffffff), v274d
    0x2795: v2795(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x27aa: v27aa = AND v2795(0xffffffffffffffffffffffffffffffffffffffff), v2794
    0x27ac: MSTORE v277c, v27aa
    0x27ad: v27ad(0x20) = CONST 
    0x27af: v27af = ADD v27ad(0x20), v277c
    0x27b2: MSTORE v27af, v272d_0
    0x27b3: v27b3(0x20) = CONST 
    0x27b5: v27b5 = ADD v27b3(0x20), v27af
    0x27ba: v27ba(0x20) = CONST 
    0x27bc: v27bc(0x40) = CONST 
    0x27be: v27be = MLOAD v27bc(0x40)
    0x27c1: v27c1 = SUB v27b5, v27be
    0x27c3: v27c3(0x0) = CONST 
    0x27c7: v27c7 = EXTCODESIZE v2747
    0x27c8: v27c8 = ISZERO v27c7
    0x27ca: v27ca = ISZERO v27c8
    0x27cb: v27cb(0x27d3) = CONST 
    0x27ce: JUMPI v27cb(0x27d3), v27ca

    Begin block 0x27cf
    prev=[0x272e], succ=[]
    =================================
    0x27cf: v27cf(0x0) = CONST 
    0x27d2: REVERT v27cf(0x0), v27cf(0x0)

    Begin block 0x27d3
    prev=[0x272e], succ=[0x27de, 0x27e7]
    =================================
    0x27d5: v27d5 = GAS 
    0x27d6: v27d6 = CALL v27d5, v2747, v27c3(0x0), v27be, v27c1, v27be, v27ba(0x20)
    0x27d7: v27d7 = ISZERO v27d6
    0x27d9: v27d9 = ISZERO v27d7
    0x27da: v27da(0x27e7) = CONST 
    0x27dd: JUMPI v27da(0x27e7), v27d9

    Begin block 0x27de
    prev=[0x27d3], succ=[]
    =================================
    0x27de: v27de = RETURNDATASIZE 
    0x27df: v27df(0x0) = CONST 
    0x27e2: RETURNDATACOPY v27df(0x0), v27df(0x0), v27de
    0x27e3: v27e3 = RETURNDATASIZE 
    0x27e4: v27e4(0x0) = CONST 
    0x27e6: REVERT v27e4(0x0), v27e3

    Begin block 0x27e7
    prev=[0x27d3], succ=[0x27f9, 0x27fd]
    =================================
    0x27ec: v27ec(0x40) = CONST 
    0x27ee: v27ee = MLOAD v27ec(0x40)
    0x27ef: v27ef = RETURNDATASIZE 
    0x27f0: v27f0(0x20) = CONST 
    0x27f3: v27f3 = LT v27ef, v27f0(0x20)
    0x27f4: v27f4 = ISZERO v27f3
    0x27f5: v27f5(0x27fd) = CONST 
    0x27f8: JUMPI v27f5(0x27fd), v27f4

    Begin block 0x27f9
    prev=[0x27e7], succ=[]
    =================================
    0x27f9: v27f9(0x0) = CONST 
    0x27fc: REVERT v27f9(0x0), v27f9(0x0)

    Begin block 0x27fd
    prev=[0x27e7], succ=[0x27f57]
    =================================
    0x27ff: v27ff = ADD v27ee, v27ef
    0x2803: v2803 = MLOAD v27ee
    0x2805: v2805(0x20) = CONST 
    0x2807: v2807 = ADD v2805(0x20), v27ee
    0x2810: v2810 = CALLER 
    0x2811: v2811(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2826: v2826 = AND v2811(0xffffffffffffffffffffffffffffffffffffffff), v2810
    0x2827: v2827(0x0) = CONST 
    0x2829: v2829(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x283e: v283e(0x0) = AND v2829(0xffffffffffffffffffffffffffffffffffffffff), v2827(0x0)
    0x283f: v283f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x2861: v2861(0x40) = CONST 
    0x2863: v2863 = MLOAD v2861(0x40)
    0x2867: MSTORE v2863, v272d_0
    0x2868: v2868(0x20) = CONST 
    0x286a: v286a = ADD v2868(0x20), v2863
    0x286e: v286e(0x40) = CONST 
    0x2870: v2870 = MLOAD v286e(0x40)
    0x2873: v2873 = SUB v286a, v2870
    0x2875: LOG3 v2870, v2873, v283f(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v283e(0x0), v2826
    0xeee6: veee6(0x27f57) = CONST 
    0xef06: JUMP veee6(0x27f57)

    Begin block 0x27f57
    prev=[0x27fd], succ=[]
    =================================
    0x27f5b: RETURNPRIVATE v261earg3

}

function 0x2b2a(v2b2aarg0, v2b2aarg1) private {
    Begin block 0x2b2a
    prev=[], succ=[0x2c02]
    =================================
    0x2b2b: v2b2b(0x0) = CONST 
    0x2b2e: v2b2e(0x11) = CONST 
    0x2b30: v2b30(0x0) = CONST 
    0x2b33: v2b33(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b48: v2b48 = AND v2b33(0xffffffffffffffffffffffffffffffffffffffff), v2b2aarg0
    0x2b49: v2b49(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b5e: v2b5e = AND v2b49(0xffffffffffffffffffffffffffffffffffffffff), v2b48
    0x2b60: MSTORE v2b30(0x0), v2b5e
    0x2b61: v2b61(0x20) = CONST 
    0x2b63: v2b63(0x20) = ADD v2b61(0x20), v2b30(0x0)
    0x2b66: MSTORE v2b63(0x20), v2b2e(0x11)
    0x2b67: v2b67(0x20) = CONST 
    0x2b69: v2b69(0x40) = ADD v2b67(0x20), v2b63(0x20)
    0x2b6a: v2b6a(0x0) = CONST 
    0x2b6c: v2b6c = SHA3 v2b6a(0x0), v2b69(0x40)
    0x2b6d: v2b6d = SLOAD v2b6c
    0x2b70: v2b70(0x2c02) = CONST 
    0x2b73: v2b73(0x14) = CONST 
    0x2b75: v2b75(0x0) = CONST 
    0x2b78: v2b78(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2b8d: v2b8d = AND v2b78(0xffffffffffffffffffffffffffffffffffffffff), v2b2aarg0
    0x2b8e: v2b8e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ba3: v2ba3 = AND v2b8e(0xffffffffffffffffffffffffffffffffffffffff), v2b8d
    0x2ba5: MSTORE v2b75(0x0), v2ba3
    0x2ba6: v2ba6(0x20) = CONST 
    0x2ba8: v2ba8(0x20) = ADD v2ba6(0x20), v2b75(0x0)
    0x2bab: MSTORE v2ba8(0x20), v2b73(0x14)
    0x2bac: v2bac(0x20) = CONST 
    0x2bae: v2bae(0x40) = ADD v2bac(0x20), v2ba8(0x20)
    0x2baf: v2baf(0x0) = CONST 
    0x2bb1: v2bb1 = SHA3 v2baf(0x0), v2bae(0x40)
    0x2bb2: v2bb2 = SLOAD v2bb1
    0x2bb3: v2bb3(0x13) = CONST 
    0x2bb5: v2bb5(0x0) = CONST 
    0x2bb8: v2bb8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2bcd: v2bcd = AND v2bb8(0xffffffffffffffffffffffffffffffffffffffff), v2b2aarg0
    0x2bce: v2bce(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2be3: v2be3 = AND v2bce(0xffffffffffffffffffffffffffffffffffffffff), v2bcd
    0x2be5: MSTORE v2bb5(0x0), v2be3
    0x2be6: v2be6(0x20) = CONST 
    0x2be8: v2be8(0x20) = ADD v2be6(0x20), v2bb5(0x0)
    0x2beb: MSTORE v2be8(0x20), v2bb3(0x13)
    0x2bec: v2bec(0x20) = CONST 
    0x2bee: v2bee(0x40) = ADD v2bec(0x20), v2be8(0x20)
    0x2bef: v2bef(0x0) = CONST 
    0x2bf1: v2bf1 = SHA3 v2bef(0x0), v2bee(0x40)
    0x2bf2: v2bf2 = SLOAD v2bf1
    0x2bf3: v2bf3 = ADD v2bf2, v2bb2
    0x2bf5: v2bf5(0x44ce) = CONST 
    0x2bfb: v2bfb(0xffffffff) = CONST 
    0x2c00: v2c00(0x44ce) = AND v2bfb(0xffffffff), v2bf5(0x44ce)
    0x2c01: v2c01_0 = CALLPRIVATE v2c00(0x44ce), v2bf3, v2b6d, v2b70(0x2c02)

    Begin block 0x2c02
    prev=[0x2b2a], succ=[]
    =================================
    0x2c0c: RETURNPRIVATE v2b2aarg1, v2c01_0

}

function fallback()() public {
    Begin block 0x2f0
    prev=[], succ=[]
    =================================
    0x2f1: v2f1(0x0) = CONST 
    0x2f4: REVERT v2f1(0x0), v2f1(0x0)

}

function name()() public {
    Begin block 0x2f5
    prev=[], succ=[0x2fd, 0x301]
    =================================
    0x2f6: v2f6 = CALLVALUE 
    0x2f8: v2f8 = ISZERO v2f6
    0x2f9: v2f9(0x301) = CONST 
    0x2fc: JUMPI v2f9(0x301), v2f8

    Begin block 0x2fd
    prev=[0x2f5], succ=[]
    =================================
    0x2fd: v2fd(0x0) = CONST 
    0x300: REVERT v2fd(0x0), v2fd(0x0)

    Begin block 0x301
    prev=[0x2f5], succ=[0x30a]
    =================================
    0x303: v303(0x30a) = CONST 
    0x306: v306(0x13f9) = CONST 
    0x309: v309_0, v309_1 = CALLPRIVATE v306(0x13f9), v303(0x30a)

    Begin block 0x30a
    prev=[0x301], succ=[0x32f]
    =================================
    0x30b: v30b(0x40) = CONST 
    0x30d: v30d = MLOAD v30b(0x40)
    0x310: v310(0x20) = CONST 
    0x312: v312 = ADD v310(0x20), v30d
    0x315: v315 = SUB v312, v30d
    0x317: MSTORE v30d, v315
    0x31b: v31b = MLOAD v309_0
    0x31d: MSTORE v312, v31b
    0x31e: v31e(0x20) = CONST 
    0x320: v320 = ADD v31e(0x20), v312
    0x324: v324 = MLOAD v309_0
    0x326: v326(0x20) = CONST 
    0x328: v328 = ADD v326(0x20), v309_0
    0x32d: v32d(0x0) = CONST 
    0x8ae6: v8ae6(0x32f) = CONST 
    0x8b06: JUMP v8ae6(0x32f)

    Begin block 0x32f
    prev=[0x30a, 0x338], succ=[0x338, 0x34a]
    =================================
    0x32f_0x0: v32f_0 = PHI v32d(0x0), v343
    0x332: v332 = LT v32f_0, v324
    0x333: v333 = ISZERO v332
    0x334: v334(0x34a) = CONST 
    0x337: JUMPI v334(0x34a), v333

    Begin block 0x338
    prev=[0x32f], succ=[0x32f]
    =================================
    0x338_0x0: v338_0 = PHI v32d(0x0), v343
    0x33a: v33a = ADD v328, v338_0
    0x33b: v33b = MLOAD v33a
    0x33e: v33e = ADD v320, v338_0
    0x33f: MSTORE v33e, v33b
    0x340: v340(0x20) = CONST 
    0x343: v343 = ADD v338_0, v340(0x20)
    0x346: v346(0x32f) = CONST 
    0x349: JUMP v346(0x32f)

    Begin block 0x34a
    prev=[0x32f], succ=[0x35e, 0x377]
    =================================
    0x353: v353 = ADD v324, v320
    0x355: v355(0x1f) = CONST 
    0x357: v357 = AND v355(0x1f), v324
    0x359: v359 = ISZERO v357
    0x35a: v35a(0x377) = CONST 
    0x35d: JUMPI v35a(0x377), v359

    Begin block 0x35e
    prev=[0x34a], succ=[0x377]
    =================================
    0x360: v360 = SUB v353, v357
    0x362: v362 = MLOAD v360
    0x363: v363(0x1) = CONST 
    0x366: v366(0x20) = CONST 
    0x368: v368 = SUB v366(0x20), v357
    0x369: v369(0x100) = CONST 
    0x36c: v36c = EXP v369(0x100), v368
    0x36d: v36d = SUB v36c, v363(0x1)
    0x36e: v36e = NOT v36d
    0x36f: v36f = AND v36e, v362
    0x371: MSTORE v360, v36f
    0x372: v372(0x20) = CONST 
    0x374: v374 = ADD v372(0x20), v360
    0x94e6: v94e6(0x377) = CONST 
    0x9506: JUMP v94e6(0x377)

    Begin block 0x377
    prev=[0x34a, 0x35e], succ=[]
    =================================
    0x377_0x1: v377_1 = PHI v353, v374
    0x37d: v37d(0x40) = CONST 
    0x37f: v37f = MLOAD v37d(0x40)
    0x382: v382 = SUB v377_1, v37f
    0x384: RETURN v37f, v382

}

function 0x32c9(v32c9arg0) private {
    Begin block 0x32c9
    prev=[], succ=[0x3319, 0x27e9e]
    =================================
    0x32ca: v32ca(0x5) = CONST 
    0x32cd: v32cd = SLOAD v32ca(0x5)
    0x32ce: v32ce(0x1) = CONST 
    0x32d1: v32d1(0x1) = CONST 
    0x32d3: v32d3 = AND v32d1(0x1), v32cd
    0x32d4: v32d4 = ISZERO v32d3
    0x32d5: v32d5(0x100) = CONST 
    0x32d8: v32d8 = MUL v32d5(0x100), v32d4
    0x32d9: v32d9 = SUB v32d8, v32ce(0x1)
    0x32da: v32da = AND v32d9, v32cd
    0x32db: v32db(0x2) = CONST 
    0x32de: v32de = DIV v32da, v32db(0x2)
    0x32e0: v32e0(0x1f) = CONST 
    0x32e2: v32e2 = ADD v32e0(0x1f), v32de
    0x32e3: v32e3(0x20) = CONST 
    0x32e7: v32e7 = DIV v32e2, v32e3(0x20)
    0x32e8: v32e8 = MUL v32e7, v32e3(0x20)
    0x32e9: v32e9(0x20) = CONST 
    0x32eb: v32eb = ADD v32e9(0x20), v32e8
    0x32ec: v32ec(0x40) = CONST 
    0x32ee: v32ee = MLOAD v32ec(0x40)
    0x32f1: v32f1 = ADD v32ee, v32eb
    0x32f2: v32f2(0x40) = CONST 
    0x32f4: MSTORE v32f2(0x40), v32f1
    0x32fb: MSTORE v32ee, v32de
    0x32fc: v32fc(0x20) = CONST 
    0x32fe: v32fe = ADD v32fc(0x20), v32ee
    0x3301: v3301 = SLOAD v32ca(0x5)
    0x3302: v3302(0x1) = CONST 
    0x3305: v3305(0x1) = CONST 
    0x3307: v3307 = AND v3305(0x1), v3301
    0x3308: v3308 = ISZERO v3307
    0x3309: v3309(0x100) = CONST 
    0x330c: v330c = MUL v3309(0x100), v3308
    0x330d: v330d = SUB v330c, v3302(0x1)
    0x330e: v330e = AND v330d, v3301
    0x330f: v330f(0x2) = CONST 
    0x3312: v3312 = DIV v330e, v330f(0x2)
    0x3314: v3314 = ISZERO v3312
    0x3315: v3315(0x27e9e) = CONST 
    0x3318: JUMPI v3315(0x27e9e), v3314

    Begin block 0x3319
    prev=[0x32c9], succ=[0x3321, 0x3334]
    =================================
    0x331a: v331a(0x1f) = CONST 
    0x331c: v331c = LT v331a(0x1f), v3312
    0x331d: v331d(0x3334) = CONST 
    0x3320: JUMPI v331d(0x3334), v331c

    Begin block 0x3321
    prev=[0x3319], succ=[0x27ec5]
    =================================
    0x3321: v3321(0x100) = CONST 
    0x3326: v3326 = SLOAD v32ca(0x5)
    0x3327: v3327 = DIV v3326, v3321(0x100)
    0x3328: v3328 = MUL v3327, v3321(0x100)
    0x332a: MSTORE v32fe, v3328
    0x332c: v332c(0x20) = CONST 
    0x332e: v332e = ADD v332c(0x20), v32fe
    0x3330: v3330(0x27ec5) = CONST 
    0x3333: JUMP v3330(0x27ec5)

    Begin block 0x27ec5
    prev=[0x3321], succ=[]
    =================================
    0x27ecc: RETURNPRIVATE v32c9arg0, v32ee, v32c9arg0

    Begin block 0x3334
    prev=[0x3319], succ=[0x3342]
    =================================
    0x3336: v3336 = ADD v32fe, v3312
    0x3339: v3339(0x0) = CONST 
    0x333b: MSTORE v3339(0x0), v32ca(0x5)
    0x333c: v333c(0x20) = CONST 
    0x333e: v333e(0x0) = CONST 
    0x3340: v3340 = SHA3 v333e(0x0), v333c(0x20)
    0xf8e6: vf8e6(0x3342) = CONST 
    0xf906: JUMP vf8e6(0x3342)

    Begin block 0x3342
    prev=[0x3334, 0x3342], succ=[0x3342, 0x3356]
    =================================
    0x3342_0x0: v3342_0 = PHI v32fe, v334e
    0x3342_0x1: v3342_1 = PHI v3340, v334a
    0x3344: v3344 = SLOAD v3342_1
    0x3346: MSTORE v3342_0, v3344
    0x3348: v3348(0x1) = CONST 
    0x334a: v334a = ADD v3348(0x1), v3342_1
    0x334c: v334c(0x20) = CONST 
    0x334e: v334e = ADD v334c(0x20), v3342_0
    0x3351: v3351 = GT v3336, v334e
    0x3352: v3352(0x3342) = CONST 
    0x3355: JUMPI v3352(0x3342), v3351

    Begin block 0x3356
    prev=[0x3342], succ=[0x27f7b]
    =================================
    0x3358: v3358 = SUB v334e, v3336
    0x3359: v3359(0x1f) = CONST 
    0x335b: v335b = AND v3359(0x1f), v3358
    0x335d: v335d = ADD v3336, v335b
    0x102e6: v102e6(0x27f7b) = CONST 
    0x10306: JUMP v102e6(0x27f7b)

    Begin block 0x27f7b
    prev=[0x3356], succ=[]
    =================================
    0x27f82: RETURNPRIVATE v32c9arg0, v32ee, v32c9arg0

    Begin block 0x27e9e
    prev=[0x32c9], succ=[]
    =================================
    0x27ea5: RETURNPRIVATE v32c9arg0, v32ee, v32c9arg0

}

function approve(address,uint256)() public {
    Begin block 0x385
    prev=[], succ=[0x38d, 0x391]
    =================================
    0x386: v386 = CALLVALUE 
    0x388: v388 = ISZERO v386
    0x389: v389(0x391) = CONST 
    0x38c: JUMPI v389(0x391), v388

    Begin block 0x38d
    prev=[0x385], succ=[]
    =================================
    0x38d: v38d(0x0) = CONST 
    0x390: REVERT v38d(0x0), v38d(0x0)

    Begin block 0x391
    prev=[0x385], succ=[0x3a4, 0x3a8]
    =================================
    0x393: v393(0x3de) = CONST 
    0x396: v396(0x4) = CONST 
    0x399: v399 = CALLDATASIZE 
    0x39a: v39a = SUB v399, v396(0x4)
    0x39b: v39b(0x40) = CONST 
    0x39e: v39e = LT v39a, v39b(0x40)
    0x39f: v39f = ISZERO v39e
    0x3a0: v3a0(0x3a8) = CONST 
    0x3a3: JUMPI v3a0(0x3a8), v39f

    Begin block 0x3a4
    prev=[0x391], succ=[]
    =================================
    0x3a4: v3a4(0x0) = CONST 
    0x3a7: REVERT v3a4(0x0), v3a4(0x0)

    Begin block 0x3a8
    prev=[0x391], succ=[0x1497]
    =================================
    0x3aa: v3aa = ADD v396(0x4), v39a
    0x3ae: v3ae = CALLDATALOAD v396(0x4)
    0x3af: v3af(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3c4: v3c4 = AND v3af(0xffffffffffffffffffffffffffffffffffffffff), v3ae
    0x3c6: v3c6(0x20) = CONST 
    0x3c8: v3c8 = ADD v3c6(0x20), v396(0x4)
    0x3ce: v3ce = CALLDATALOAD v3c8
    0x3d0: v3d0(0x20) = CONST 
    0x3d2: v3d2 = ADD v3d0(0x20), v3c8
    0x3da: v3da(0x1497) = CONST 
    0x3dd: JUMP v3da(0x1497)

    Begin block 0x1497
    prev=[0x3a8], succ=[0x14a5]
    =================================
    0x1498: v1498(0x0) = CONST 
    0x149a: v149a(0x1) = CONST 
    0x149c: v149c(0x0) = ISZERO v149a(0x1)
    0x149d: v149d(0x1) = ISZERO v149c(0x0)
    0x149e: v149e(0x14a5) = CONST 
    0x14a1: v14a1(0x4441) = CONST 
    0x14a4: v14a4_0 = CALLPRIVATE v14a1(0x4441), v149e(0x14a5)

    Begin block 0x14a5
    prev=[0x1497], succ=[0x14af, 0x14b3]
    =================================
    0x14a6: v14a6 = ISZERO v14a4_0
    0x14a7: v14a7 = ISZERO v14a6
    0x14a8: v14a8 = EQ v14a7, v149d(0x1)
    0x14a9: v14a9 = ISZERO v14a8
    0x14aa: v14aa = ISZERO v14a9
    0x14ab: v14ab(0x14b3) = CONST 
    0x14ae: JUMPI v14ab(0x14b3), v14aa

    Begin block 0x14af
    prev=[0x14a5], succ=[]
    =================================
    0x14af: v14af(0x0) = CONST 
    0x14b2: REVERT v14af(0x0), v14af(0x0)

    Begin block 0x14b3
    prev=[0x14a5], succ=[0x14fd, 0x1501]
    =================================
    0x14b5: v14b5(0x11) = CONST 
    0x14b7: v14b7(0x0) = CONST 
    0x14b9: v14b9 = CALLER 
    0x14ba: v14ba(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14cf: v14cf = AND v14ba(0xffffffffffffffffffffffffffffffffffffffff), v14b9
    0x14d0: v14d0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x14e5: v14e5 = AND v14d0(0xffffffffffffffffffffffffffffffffffffffff), v14cf
    0x14e7: MSTORE v14b7(0x0), v14e5
    0x14e8: v14e8(0x20) = CONST 
    0x14ea: v14ea(0x20) = ADD v14e8(0x20), v14b7(0x0)
    0x14ed: MSTORE v14ea(0x20), v14b5(0x11)
    0x14ee: v14ee(0x20) = CONST 
    0x14f0: v14f0(0x40) = ADD v14ee(0x20), v14ea(0x20)
    0x14f1: v14f1(0x0) = CONST 
    0x14f3: v14f3 = SHA3 v14f1(0x0), v14f0(0x40)
    0x14f4: v14f4 = SLOAD v14f3
    0x14f5: v14f5 = LT v14f4, v3ce
    0x14f6: v14f6 = ISZERO v14f5
    0x14f7: v14f7 = ISZERO v14f6
    0x14f8: v14f8 = ISZERO v14f7
    0x14f9: v14f9(0x1501) = CONST 
    0x14fc: JUMPI v14f9(0x1501), v14f8

    Begin block 0x14fd
    prev=[0x14b3], succ=[]
    =================================
    0x14fd: v14fd(0x0) = CONST 
    0x1500: REVERT v14fd(0x0), v14fd(0x0)

    Begin block 0x1501
    prev=[0x14b3], succ=[0x3de]
    =================================
    0x1503: v1503(0x12) = CONST 
    0x1505: v1505(0x0) = CONST 
    0x1507: v1507 = CALLER 
    0x1508: v1508(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x151d: v151d = AND v1508(0xffffffffffffffffffffffffffffffffffffffff), v1507
    0x151e: v151e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1533: v1533 = AND v151e(0xffffffffffffffffffffffffffffffffffffffff), v151d
    0x1535: MSTORE v1505(0x0), v1533
    0x1536: v1536(0x20) = CONST 
    0x1538: v1538(0x20) = ADD v1536(0x20), v1505(0x0)
    0x153b: MSTORE v1538(0x20), v1503(0x12)
    0x153c: v153c(0x20) = CONST 
    0x153e: v153e(0x40) = ADD v153c(0x20), v1538(0x20)
    0x153f: v153f(0x0) = CONST 
    0x1541: v1541 = SHA3 v153f(0x0), v153e(0x40)
    0x1542: v1542(0x0) = CONST 
    0x1545: v1545(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x155a: v155a = AND v1545(0xffffffffffffffffffffffffffffffffffffffff), v3c4
    0x155b: v155b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1570: v1570 = AND v155b(0xffffffffffffffffffffffffffffffffffffffff), v155a
    0x1572: MSTORE v1542(0x0), v1570
    0x1573: v1573(0x20) = CONST 
    0x1575: v1575(0x20) = ADD v1573(0x20), v1542(0x0)
    0x1578: MSTORE v1575(0x20), v1541
    0x1579: v1579(0x20) = CONST 
    0x157b: v157b(0x40) = ADD v1579(0x20), v1575(0x20)
    0x157c: v157c(0x0) = CONST 
    0x157e: v157e = SHA3 v157c(0x0), v157b(0x40)
    0x1581: SSTORE v157e, v3ce
    0x1584: v1584(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1599: v1599 = AND v1584(0xffffffffffffffffffffffffffffffffffffffff), v3c4
    0x159a: v159a = CALLER 
    0x159b: v159b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x15b0: v15b0 = AND v159b(0xffffffffffffffffffffffffffffffffffffffff), v159a
    0x15b1: v15b1(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925) = CONST 
    0x15d3: v15d3(0x40) = CONST 
    0x15d5: v15d5 = MLOAD v15d3(0x40)
    0x15d9: MSTORE v15d5, v3ce
    0x15da: v15da(0x20) = CONST 
    0x15dc: v15dc = ADD v15da(0x20), v15d5
    0x15e0: v15e0(0x40) = CONST 
    0x15e2: v15e2 = MLOAD v15e0(0x40)
    0x15e5: v15e5 = SUB v15dc, v15e2
    0x15e7: LOG3 v15e2, v15e5, v15b1(0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925), v15b0, v1599
    0x15e8: v15e8(0x1) = CONST 
    0x15f0: JUMP v393(0x3de)

    Begin block 0x3de
    prev=[0x1501], succ=[]
    =================================
    0x3df: v3df(0x40) = CONST 
    0x3e1: v3e1 = MLOAD v3df(0x40)
    0x3e4: v3e4 = ISZERO v15e8(0x1)
    0x3e5: v3e5 = ISZERO v3e4
    0x3e6: v3e6 = ISZERO v3e5
    0x3e7: v3e7 = ISZERO v3e6
    0x3e9: MSTORE v3e1, v3e7
    0x3ea: v3ea(0x20) = CONST 
    0x3ec: v3ec = ADD v3ea(0x20), v3e1
    0x3f0: v3f0(0x40) = CONST 
    0x3f2: v3f2 = MLOAD v3f0(0x40)
    0x3f5: v3f5 = SUB v3ec, v3f2
    0x3f7: RETURN v3f2, v3f5

}

function privateIssue(address,uint256)() public {
    Begin block 0x3f8
    prev=[], succ=[0x400, 0x404]
    =================================
    0x3f9: v3f9 = CALLVALUE 
    0x3fb: v3fb = ISZERO v3f9
    0x3fc: v3fc(0x404) = CONST 
    0x3ff: JUMPI v3fc(0x404), v3fb

    Begin block 0x400
    prev=[0x3f8], succ=[]
    =================================
    0x400: v400(0x0) = CONST 
    0x403: REVERT v400(0x0), v400(0x0)

    Begin block 0x404
    prev=[0x3f8], succ=[0x417, 0x41b]
    =================================
    0x406: v406(0x451) = CONST 
    0x409: v409(0x4) = CONST 
    0x40c: v40c = CALLDATASIZE 
    0x40d: v40d = SUB v40c, v409(0x4)
    0x40e: v40e(0x40) = CONST 
    0x411: v411 = LT v40d, v40e(0x40)
    0x412: v412 = ISZERO v411
    0x413: v413(0x41b) = CONST 
    0x416: JUMPI v413(0x41b), v412

    Begin block 0x417
    prev=[0x404], succ=[]
    =================================
    0x417: v417(0x0) = CONST 
    0x41a: REVERT v417(0x0), v417(0x0)

    Begin block 0x41b
    prev=[0x404], succ=[0x15f1]
    =================================
    0x41d: v41d = ADD v409(0x4), v40d
    0x421: v421 = CALLDATALOAD v409(0x4)
    0x422: v422(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x437: v437 = AND v422(0xffffffffffffffffffffffffffffffffffffffff), v421
    0x439: v439(0x20) = CONST 
    0x43b: v43b = ADD v439(0x20), v409(0x4)
    0x441: v441 = CALLDATALOAD v43b
    0x443: v443(0x20) = CONST 
    0x445: v445 = ADD v443(0x20), v43b
    0x44d: v44d(0x15f1) = CONST 
    0x450: JUMP v44d(0x15f1)

    Begin block 0x15f1
    prev=[0x41b], succ=[0x1649, 0x164d]
    =================================
    0x15f2: v15f2(0x1) = CONST 
    0x15f4: v15f4(0x0) = CONST 
    0x15f7: v15f7 = SLOAD v15f2(0x1)
    0x15f9: v15f9(0x100) = CONST 
    0x15fc: v15fc(0x1) = EXP v15f9(0x100), v15f4(0x0)
    0x15fe: v15fe = DIV v15f7, v15fc(0x1)
    0x15ff: v15ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1614: v1614 = AND v15ff(0xffffffffffffffffffffffffffffffffffffffff), v15fe
    0x1615: v1615(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x162a: v162a = AND v1615(0xffffffffffffffffffffffffffffffffffffffff), v1614
    0x162b: v162b = CALLER 
    0x162c: v162c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1641: v1641 = AND v162c(0xffffffffffffffffffffffffffffffffffffffff), v162b
    0x1642: v1642 = EQ v1641, v162a
    0x1643: v1643 = ISZERO v1642
    0x1644: v1644 = ISZERO v1643
    0x1645: v1645(0x164d) = CONST 
    0x1648: JUMPI v1645(0x164d), v1644

    Begin block 0x1649
    prev=[0x15f1], succ=[]
    =================================
    0x1649: v1649(0x0) = CONST 
    0x164c: REVERT v1649(0x0), v1649(0x0)

    Begin block 0x164d
    prev=[0x15f1], succ=[0x1671]
    =================================
    0x164e: v164e(0x0) = CONST 
    0x1650: v1650(0xde0b6b3a7640000) = CONST 
    0x165a: v165a = MUL v441, v1650(0xde0b6b3a7640000)
    0x165d: v165d(0x1671) = CONST 
    0x1661: v1661(0x7) = CONST 
    0x1663: v1663 = SLOAD v1661(0x7)
    0x1664: v1664(0x44ce) = CONST 
    0x166a: v166a(0xffffffff) = CONST 
    0x166f: v166f(0x44ce) = AND v166a(0xffffffff), v1664(0x44ce)
    0x1670: v1670_0 = CALLPRIVATE v166f(0x44ce), v165a, v1663, v165d(0x1671)

    Begin block 0x1671
    prev=[0x164d], succ=[0x168a, 0x168e]
    =================================
    0x1672: v1672(0xde0b6b3a7640000) = CONST 
    0x167b: v167b(0x4946c6180) = CONST 
    0x1681: v1681(0x3f8ea484a3b5da7096000000) = MUL v167b(0x4946c6180), v1672(0xde0b6b3a7640000)
    0x1682: v1682 = LT v1681(0x3f8ea484a3b5da7096000000), v1670_0
    0x1683: v1683 = ISZERO v1682
    0x1684: v1684 = ISZERO v1683
    0x1685: v1685 = ISZERO v1684
    0x1686: v1686(0x168e) = CONST 
    0x1689: JUMPI v1686(0x168e), v1685

    Begin block 0x168a
    prev=[0x1671], succ=[]
    =================================
    0x168a: v168a(0x0) = CONST 
    0x168d: REVERT v168a(0x0), v168a(0x0)

    Begin block 0x168e
    prev=[0x1671], succ=[0x16a9]
    =================================
    0x168f: v168f(0x1701) = CONST 
    0x1692: v1692(0x3e8) = CONST 
    0x1695: v1695(0x16a9) = CONST 
    0x1698: v1698(0x1b3) = CONST 
    0x169c: v169c(0x44ec) = CONST 
    0x16a2: v16a2(0xffffffff) = CONST 
    0x16a7: v16a7(0x44ec) = AND v16a2(0xffffffff), v169c(0x44ec)
    0x16a8: v16a8_0 = CALLPRIVATE v16a7(0x44ec), v1698(0x1b3), v165a, v1695(0x16a9)

    Begin block 0x16a9
    prev=[0x168e], succ=[0x16b1, 0x16b2]
    =================================
    0x16ab: v16ab = ISZERO v1692(0x3e8)
    0x16ac: v16ac = ISZERO v16ab
    0x16ad: v16ad(0x16b2) = CONST 
    0x16b0: JUMPI v16ad(0x16b2), v16ac

    Begin block 0x16b1
    prev=[0x16a9], succ=[]
    =================================
    0x16b1: THROW 

    Begin block 0x16b2
    prev=[0x16a9], succ=[0x44ce0x3f8]
    =================================
    0x16b3: v16b3 = DIV v16a8_0, v1692(0x3e8)
    0x16b4: v16b4(0x11) = CONST 
    0x16b6: v16b6(0x0) = CONST 
    0x16b9: v16b9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16ce: v16ce = AND v16b9(0xffffffffffffffffffffffffffffffffffffffff), v437
    0x16cf: v16cf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x16e4: v16e4 = AND v16cf(0xffffffffffffffffffffffffffffffffffffffff), v16ce
    0x16e6: MSTORE v16b6(0x0), v16e4
    0x16e7: v16e7(0x20) = CONST 
    0x16e9: v16e9(0x20) = ADD v16e7(0x20), v16b6(0x0)
    0x16ec: MSTORE v16e9(0x20), v16b4(0x11)
    0x16ed: v16ed(0x20) = CONST 
    0x16ef: v16ef(0x40) = ADD v16ed(0x20), v16e9(0x20)
    0x16f0: v16f0(0x0) = CONST 
    0x16f2: v16f2 = SHA3 v16f0(0x0), v16ef(0x40)
    0x16f3: v16f3 = SLOAD v16f2
    0x16f4: v16f4(0x44ce) = CONST 
    0x16fa: v16fa(0xffffffff) = CONST 
    0x16ff: v16ff(0x44ce) = AND v16fa(0xffffffff), v16f4(0x44ce)
    0x1700: JUMP v16ff(0x44ce)

    Begin block 0x44ce0x3f8
    prev=[0x16b2, 0x1768, 0x181d], succ=[0x44e10x3f8, 0x44e20x3f8]
    =================================
    0x44ce0x3f8_0x0: v44ce3f8_0 = PHI v16b3, v1769, v181e
    0x44ce0x3f8_0x1: v44ce3f8_1 = PHI v16f3, v17a9, v185e
    0x44cf0x3f8: v3f844cf(0x0) = CONST 
    0x44d40x3f8: v3f844d4 = ADD v44ce3f8_1, v44ce3f8_0
    0x44d90x3f8: v3f844d9 = LT v3f844d4, v44ce3f8_1
    0x44da0x3f8: v3f844da = ISZERO v3f844d9
    0x44db0x3f8: v3f844db = ISZERO v3f844da
    0x44dc0x3f8: v3f844dc = ISZERO v3f844db
    0x44dd0x3f8: v3f844dd(0x44e2) = CONST 
    0x44e00x3f8: JUMPI v3f844dd(0x44e2), v3f844dc

    Begin block 0x44e10x3f8
    prev=[0x44ce0x3f8], succ=[]
    =================================
    0x44e10x3f8: THROW 

    Begin block 0x44e20x3f8
    prev=[0x44ce0x3f8], succ=[0x1701, 0x17b7, 0x186c]
    =================================
    0x44e20x3f8_0x4: v44e23f8_4 = PHI v168f(0x1701), v1745(0x17b7), v17fb(0x186c)
    0x44eb0x3f8: JUMP v44e23f8_4

    Begin block 0x1701
    prev=[0x44e20x3f8], succ=[0x175f]
    =================================
    0x1702: v1702(0x11) = CONST 
    0x1704: v1704(0x0) = CONST 
    0x1707: v1707(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x171c: v171c = AND v1707(0xffffffffffffffffffffffffffffffffffffffff), v437
    0x171d: v171d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1732: v1732 = AND v171d(0xffffffffffffffffffffffffffffffffffffffff), v171c
    0x1734: MSTORE v1704(0x0), v1732
    0x1735: v1735(0x20) = CONST 
    0x1737: v1737(0x20) = ADD v1735(0x20), v1704(0x0)
    0x173a: MSTORE v1737(0x20), v1702(0x11)
    0x173b: v173b(0x20) = CONST 
    0x173d: v173d(0x40) = ADD v173b(0x20), v1737(0x20)
    0x173e: v173e(0x0) = CONST 
    0x1740: v1740 = SHA3 v173e(0x0), v173d(0x40)
    0x1743: SSTORE v1740, v3f844d4
    0x1745: v1745(0x17b7) = CONST 
    0x1748: v1748(0x3e8) = CONST 
    0x174b: v174b(0x175f) = CONST 
    0x174e: v174e(0x1b3) = CONST 
    0x1752: v1752(0x44ec) = CONST 
    0x1758: v1758(0xffffffff) = CONST 
    0x175d: v175d(0x44ec) = AND v1758(0xffffffff), v1752(0x44ec)
    0x175e: v175e_0 = CALLPRIVATE v175d(0x44ec), v174e(0x1b3), v165a, v174b(0x175f)

    Begin block 0x175f
    prev=[0x1701], succ=[0x1767, 0x1768]
    =================================
    0x1761: v1761 = ISZERO v1748(0x3e8)
    0x1762: v1762 = ISZERO v1761
    0x1763: v1763(0x1768) = CONST 
    0x1766: JUMPI v1763(0x1768), v1762

    Begin block 0x1767
    prev=[0x175f], succ=[]
    =================================
    0x1767: THROW 

    Begin block 0x1768
    prev=[0x175f], succ=[0x44ce0x3f8]
    =================================
    0x1769: v1769 = DIV v175e_0, v1748(0x3e8)
    0x176a: v176a(0x13) = CONST 
    0x176c: v176c(0x0) = CONST 
    0x176f: v176f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1784: v1784 = AND v176f(0xffffffffffffffffffffffffffffffffffffffff), v437
    0x1785: v1785(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x179a: v179a = AND v1785(0xffffffffffffffffffffffffffffffffffffffff), v1784
    0x179c: MSTORE v176c(0x0), v179a
    0x179d: v179d(0x20) = CONST 
    0x179f: v179f(0x20) = ADD v179d(0x20), v176c(0x0)
    0x17a2: MSTORE v179f(0x20), v176a(0x13)
    0x17a3: v17a3(0x20) = CONST 
    0x17a5: v17a5(0x40) = ADD v17a3(0x20), v179f(0x20)
    0x17a6: v17a6(0x0) = CONST 
    0x17a8: v17a8 = SHA3 v17a6(0x0), v17a5(0x40)
    0x17a9: v17a9 = SLOAD v17a8
    0x17aa: v17aa(0x44ce) = CONST 
    0x17b0: v17b0(0xffffffff) = CONST 
    0x17b5: v17b5(0x44ce) = AND v17b0(0xffffffff), v17aa(0x44ce)
    0x17b6: JUMP v17b5(0x44ce)

    Begin block 0x17b7
    prev=[0x44e20x3f8], succ=[0x1814]
    =================================
    0x17b8: v17b8(0x13) = CONST 
    0x17ba: v17ba(0x0) = CONST 
    0x17bd: v17bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17d2: v17d2 = AND v17bd(0xffffffffffffffffffffffffffffffffffffffff), v437
    0x17d3: v17d3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x17e8: v17e8 = AND v17d3(0xffffffffffffffffffffffffffffffffffffffff), v17d2
    0x17ea: MSTORE v17ba(0x0), v17e8
    0x17eb: v17eb(0x20) = CONST 
    0x17ed: v17ed(0x20) = ADD v17eb(0x20), v17ba(0x0)
    0x17f0: MSTORE v17ed(0x20), v17b8(0x13)
    0x17f1: v17f1(0x20) = CONST 
    0x17f3: v17f3(0x40) = ADD v17f1(0x20), v17ed(0x20)
    0x17f4: v17f4(0x0) = CONST 
    0x17f6: v17f6 = SHA3 v17f4(0x0), v17f3(0x40)
    0x17f9: SSTORE v17f6, v3f844d4
    0x17fb: v17fb(0x186c) = CONST 
    0x17fe: v17fe(0x3e8) = CONST 
    0x1801: v1801(0x1814) = CONST 
    0x1804: v1804(0x82) = CONST 
    0x1807: v1807(0x44ec) = CONST 
    0x180d: v180d(0xffffffff) = CONST 
    0x1812: v1812(0x44ec) = AND v180d(0xffffffff), v1807(0x44ec)
    0x1813: v1813_0 = CALLPRIVATE v1812(0x44ec), v1804(0x82), v165a, v1801(0x1814)

    Begin block 0x1814
    prev=[0x17b7], succ=[0x181c, 0x181d]
    =================================
    0x1816: v1816 = ISZERO v17fe(0x3e8)
    0x1817: v1817 = ISZERO v1816
    0x1818: v1818(0x181d) = CONST 
    0x181b: JUMPI v1818(0x181d), v1817

    Begin block 0x181c
    prev=[0x1814], succ=[]
    =================================
    0x181c: THROW 

    Begin block 0x181d
    prev=[0x1814], succ=[0x44ce0x3f8]
    =================================
    0x181e: v181e = DIV v1813_0, v17fe(0x3e8)
    0x181f: v181f(0x14) = CONST 
    0x1821: v1821(0x0) = CONST 
    0x1824: v1824(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1839: v1839 = AND v1824(0xffffffffffffffffffffffffffffffffffffffff), v437
    0x183a: v183a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x184f: v184f = AND v183a(0xffffffffffffffffffffffffffffffffffffffff), v1839
    0x1851: MSTORE v1821(0x0), v184f
    0x1852: v1852(0x20) = CONST 
    0x1854: v1854(0x20) = ADD v1852(0x20), v1821(0x0)
    0x1857: MSTORE v1854(0x20), v181f(0x14)
    0x1858: v1858(0x20) = CONST 
    0x185a: v185a(0x40) = ADD v1858(0x20), v1854(0x20)
    0x185b: v185b(0x0) = CONST 
    0x185d: v185d = SHA3 v185b(0x0), v185a(0x40)
    0x185e: v185e = SLOAD v185d
    0x185f: v185f(0x44ce) = CONST 
    0x1865: v1865(0xffffffff) = CONST 
    0x186a: v186a(0x44ce) = AND v1865(0xffffffff), v185f(0x44ce)
    0x186b: JUMP v186a(0x44ce)

    Begin block 0x186c
    prev=[0x44e20x3f8], succ=[0x18c4]
    =================================
    0x186d: v186d(0x14) = CONST 
    0x186f: v186f(0x0) = CONST 
    0x1872: v1872(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1887: v1887 = AND v1872(0xffffffffffffffffffffffffffffffffffffffff), v437
    0x1888: v1888(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x189d: v189d = AND v1888(0xffffffffffffffffffffffffffffffffffffffff), v1887
    0x189f: MSTORE v186f(0x0), v189d
    0x18a0: v18a0(0x20) = CONST 
    0x18a2: v18a2(0x20) = ADD v18a0(0x20), v186f(0x0)
    0x18a5: MSTORE v18a2(0x20), v186d(0x14)
    0x18a6: v18a6(0x20) = CONST 
    0x18a8: v18a8(0x40) = ADD v18a6(0x20), v18a2(0x20)
    0x18a9: v18a9(0x0) = CONST 
    0x18ab: v18ab = SHA3 v18a9(0x0), v18a8(0x40)
    0x18ae: SSTORE v18ab, v3f844d4
    0x18b0: v18b0(0x18c4) = CONST 
    0x18b4: v18b4(0x6) = CONST 
    0x18b6: v18b6 = SLOAD v18b4(0x6)
    0x18b7: v18b7(0x44ce) = CONST 
    0x18bd: v18bd(0xffffffff) = CONST 
    0x18c2: v18c2(0x44ce) = AND v18bd(0xffffffff), v18b7(0x44ce)
    0x18c3: v18c3_0 = CALLPRIVATE v18c2(0x44ce), v165a, v18b6, v18b0(0x18c4)

    Begin block 0x18c4
    prev=[0x186c], succ=[0x18df]
    =================================
    0x18c5: v18c5(0x6) = CONST 
    0x18c9: SSTORE v18c5(0x6), v18c3_0
    0x18cb: v18cb(0x18df) = CONST 
    0x18cf: v18cf(0x7) = CONST 
    0x18d1: v18d1 = SLOAD v18cf(0x7)
    0x18d2: v18d2(0x44ce) = CONST 
    0x18d8: v18d8(0xffffffff) = CONST 
    0x18dd: v18dd(0x44ce) = AND v18d8(0xffffffff), v18d2(0x44ce)
    0x18de: v18de_0 = CALLPRIVATE v18dd(0x44ce), v165a, v18d1, v18cb(0x18df)

    Begin block 0x18df
    prev=[0x18c4], succ=[0x18fa]
    =================================
    0x18e0: v18e0(0x7) = CONST 
    0x18e4: SSTORE v18e0(0x7), v18de_0
    0x18e6: v18e6(0x18fa) = CONST 
    0x18ea: v18ea(0x8) = CONST 
    0x18ec: v18ec = SLOAD v18ea(0x8)
    0x18ed: v18ed(0x44ce) = CONST 
    0x18f3: v18f3(0xffffffff) = CONST 
    0x18f8: v18f8(0x44ce) = AND v18f3(0xffffffff), v18ed(0x44ce)
    0x18f9: v18f9_0 = CALLPRIVATE v18f8(0x44ce), v165a, v18ec, v18e6(0x18fa)

    Begin block 0x18fa
    prev=[0x18df], succ=[0x451]
    =================================
    0x18fb: v18fb(0x8) = CONST 
    0x18ff: SSTORE v18fb(0x8), v18f9_0
    0x1902: v1902(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1917: v1917 = AND v1902(0xffffffffffffffffffffffffffffffffffffffff), v437
    0x1918: v1918(0x7c5eb0c2da0dd34a57523f87ea471b21890f00a504311f9959b3fd2d8120864) = CONST 
    0x193a: v193a(0x40) = CONST 
    0x193c: v193c = MLOAD v193a(0x40)
    0x1940: MSTORE v193c, v165a
    0x1941: v1941(0x20) = CONST 
    0x1943: v1943 = ADD v1941(0x20), v193c
    0x1947: v1947(0x40) = CONST 
    0x1949: v1949 = MLOAD v1947(0x40)
    0x194c: v194c = SUB v1943, v1949
    0x194e: LOG2 v1949, v194c, v1918(0x7c5eb0c2da0dd34a57523f87ea471b21890f00a504311f9959b3fd2d8120864), v1917
    0x1952: JUMP v406(0x451)

    Begin block 0x451
    prev=[0x18fa], succ=[]
    =================================
    0x452: STOP 

}

function 0x4441(v4441arg0) private {
    Begin block 0x4441
    prev=[], succ=[0x445f, 0x4467]
    =================================
    0x4442: v4442(0x0) = CONST 
    0x4445: v4445(0x1) = ISZERO v4442(0x0)
    0x4446: v4446(0x0) = ISZERO v4445(0x1)
    0x4447: v4447(0x17) = CONST 
    0x4449: v4449(0x0) = CONST 
    0x444c: v444c = SLOAD v4447(0x17)
    0x444e: v444e(0x100) = CONST 
    0x4451: v4451(0x1) = EXP v444e(0x100), v4449(0x0)
    0x4453: v4453 = DIV v444c, v4451(0x1)
    0x4454: v4454(0xff) = CONST 
    0x4456: v4456 = AND v4454(0xff), v4453
    0x4457: v4457 = ISZERO v4456
    0x4458: v4458 = ISZERO v4457
    0x4459: v4459 = EQ v4458, v4446(0x0)
    0x445a: v445a = ISZERO v4459
    0x445b: v445b(0x4467) = CONST 
    0x445e: JUMPI v445b(0x4467), v445a

    Begin block 0x445f
    prev=[0x4441], succ=[0x27eec]
    =================================
    0x445f: v445f(0x1) = CONST 
    0x4463: v4463(0x27eec) = CONST 
    0x4466: JUMP v4463(0x27eec)

    Begin block 0x27eec
    prev=[0x445f], succ=[]
    =================================
    0x27eee: RETURNPRIVATE v4441arg0, v445f(0x1)

    Begin block 0x4467
    prev=[0x4441], succ=[0x44be, 0x44c6]
    =================================
    0x4468: v4468(0x2) = CONST 
    0x446a: v446a(0x0) = CONST 
    0x446d: v446d = SLOAD v4468(0x2)
    0x446f: v446f(0x100) = CONST 
    0x4472: v4472(0x1) = EXP v446f(0x100), v446a(0x0)
    0x4474: v4474 = DIV v446d, v4472(0x1)
    0x4475: v4475(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x448a: v448a = AND v4475(0xffffffffffffffffffffffffffffffffffffffff), v4474
    0x448b: v448b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x44a0: v44a0 = AND v448b(0xffffffffffffffffffffffffffffffffffffffff), v448a
    0x44a1: v44a1 = CALLER 
    0x44a2: v44a2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x44b7: v44b7 = AND v44a2(0xffffffffffffffffffffffffffffffffffffffff), v44a1
    0x44b8: v44b8 = EQ v44b7, v44a0
    0x44b9: v44b9 = ISZERO v44b8
    0x44ba: v44ba(0x44c6) = CONST 
    0x44bd: JUMPI v44ba(0x44c6), v44b9

    Begin block 0x44be
    prev=[0x4467], succ=[0x27f0e]
    =================================
    0x44be: v44be(0x1) = CONST 
    0x44c2: v44c2(0x27f0e) = CONST 
    0x44c5: JUMP v44c2(0x27f0e)

    Begin block 0x27f0e
    prev=[0x44be], succ=[]
    =================================
    0x27f10: RETURNPRIVATE v4441arg0, v44be(0x1)

    Begin block 0x44c6
    prev=[0x4467], succ=[0x27fa2]
    =================================
    0x44c7: v44c7(0x0) = CONST 
    0x134e6: v134e6(0x27fa2) = CONST 
    0x13506: JUMP v134e6(0x27fa2)

    Begin block 0x27fa2
    prev=[0x44c6], succ=[]
    =================================
    0x27fa4: RETURNPRIVATE v4441arg0, v44c7(0x0)

}

function 0x44ce(v44cearg0, v44cearg1, v44cearg2) private {
    Begin block 0x44ce
    prev=[], succ=[0x44e20x44ce, 0x44e10x44ce]
    =================================
    0x44cf: v44cf(0x0) = CONST 
    0x44d4: v44d4 = ADD v44cearg1, v44cearg0
    0x44d9: v44d9 = LT v44d4, v44cearg1
    0x44da: v44da = ISZERO v44d9
    0x44db: v44db = ISZERO v44da
    0x44dc: v44dc = ISZERO v44db
    0x44dd: v44dd(0x44e2) = CONST 
    0x44e0: JUMPI v44dd(0x44e2), v44dc

    Begin block 0x44e20x44ce
    prev=[0x44ce], succ=[]
    =================================
    0x44eb0x44ce: RETURNPRIVATE v44cearg2, v44d4

    Begin block 0x44e10x44ce
    prev=[0x44ce], succ=[]
    =================================
    0x44e10x44ce: THROW 

}

function 0x44ec(v44ecarg0, v44ecarg1, v44ecarg2) private {
    Begin block 0x44ec
    prev=[], succ=[0x44fe, 0x450d]
    =================================
    0x44ed: v44ed(0x0) = CONST 
    0x44f2: v44f2 = MUL v44ecarg1, v44ecarg0
    0x44f5: v44f5(0x0) = CONST 
    0x44f8: v44f8 = EQ v44ecarg1, v44f5(0x0)
    0x44fa: v44fa(0x450d) = CONST 
    0x44fd: JUMPI v44fa(0x450d), v44f8

    Begin block 0x44fe
    prev=[0x44ec], succ=[0x4509, 0x450a]
    =================================
    0x4503: v4503 = ISZERO v44ecarg1
    0x4504: v4504 = ISZERO v4503
    0x4505: v4505(0x450a) = CONST 
    0x4508: JUMPI v4505(0x450a), v4504

    Begin block 0x4509
    prev=[0x44fe], succ=[]
    =================================
    0x4509: THROW 

    Begin block 0x450a
    prev=[0x44fe], succ=[0x450d]
    =================================
    0x450b: v450b = DIV v44f2, v44ecarg1
    0x450c: v450c = EQ v450b, v44ecarg0
    0x13ee6: v13ee6(0x450d) = CONST 
    0x13f06: JUMP v13ee6(0x450d)

    Begin block 0x450d
    prev=[0x44ec, 0x450a], succ=[0x4514, 0x4515]
    =================================
    0x450d_0x0: v450d_0 = PHI v44f8, v450c
    0x450e: v450e = ISZERO v450d_0
    0x450f: v450f = ISZERO v450e
    0x4510: v4510(0x4515) = CONST 
    0x4513: JUMPI v4510(0x4515), v450f

    Begin block 0x4514
    prev=[0x450d], succ=[]
    =================================
    0x4514: THROW 

    Begin block 0x4515
    prev=[0x450d], succ=[]
    =================================
    0x451e: RETURNPRIVATE v44ecarg2, v44f2

}

function 0x451f(v451farg0, v451farg1, v451farg2) private {
    Begin block 0x451f
    prev=[], succ=[0x452c, 0x452d]
    =================================
    0x4520: v4520(0x0) = CONST 
    0x4524: v4524 = GT v451farg0, v451farg1
    0x4525: v4525 = ISZERO v4524
    0x4526: v4526 = ISZERO v4525
    0x4527: v4527 = ISZERO v4526
    0x4528: v4528(0x452d) = CONST 
    0x452b: JUMPI v4528(0x452d), v4527

    Begin block 0x452c
    prev=[0x451f], succ=[]
    =================================
    0x452c: THROW 

    Begin block 0x452d
    prev=[0x451f], succ=[]
    =================================
    0x4530: v4530 = SUB v451farg1, v451farg0
    0x4537: RETURNPRIVATE v451farg2, v4530

}

function saleTime()() public {
    Begin block 0x453
    prev=[], succ=[0x45b, 0x45f]
    =================================
    0x454: v454 = CALLVALUE 
    0x456: v456 = ISZERO v454
    0x457: v457(0x45f) = CONST 
    0x45a: JUMPI v457(0x45f), v456

    Begin block 0x45b
    prev=[0x453], succ=[]
    =================================
    0x45b: v45b(0x0) = CONST 
    0x45e: REVERT v45b(0x0), v45b(0x0)

    Begin block 0x45f
    prev=[0x453], succ=[0x1953]
    =================================
    0x461: v461(0x468) = CONST 
    0x464: v464(0x1953) = CONST 
    0x467: JUMP v464(0x1953)

    Begin block 0x1953
    prev=[0x45f], succ=[0x468]
    =================================
    0x1954: v1954(0x17) = CONST 
    0x1956: v1956(0x1) = CONST 
    0x1959: v1959 = SLOAD v1954(0x17)
    0x195b: v195b(0x100) = CONST 
    0x195e: v195e(0x100) = EXP v195b(0x100), v1956(0x1)
    0x1960: v1960 = DIV v1959, v195e(0x100)
    0x1961: v1961(0xff) = CONST 
    0x1963: v1963 = AND v1961(0xff), v1960
    0x1965: JUMP v461(0x468)

    Begin block 0x468
    prev=[0x1953], succ=[]
    =================================
    0x469: v469(0x40) = CONST 
    0x46b: v46b = MLOAD v469(0x40)
    0x46e: v46e = ISZERO v1963
    0x46f: v46f = ISZERO v46e
    0x470: v470 = ISZERO v46f
    0x471: v471 = ISZERO v470
    0x473: MSTORE v46b, v471
    0x474: v474(0x20) = CONST 
    0x476: v476 = ADD v474(0x20), v46b
    0x47a: v47a(0x40) = CONST 
    0x47c: v47c = MLOAD v47a(0x40)
    0x47f: v47f = SUB v476, v47c
    0x481: RETURN v47c, v47f

}

function totalSupply()() public {
    Begin block 0x482
    prev=[], succ=[0x48a, 0x48e]
    =================================
    0x483: v483 = CALLVALUE 
    0x485: v485 = ISZERO v483
    0x486: v486(0x48e) = CONST 
    0x489: JUMPI v486(0x48e), v485

    Begin block 0x48a
    prev=[0x482], succ=[]
    =================================
    0x48a: v48a(0x0) = CONST 
    0x48d: REVERT v48a(0x0), v48a(0x0)

    Begin block 0x48e
    prev=[0x482], succ=[0x1966]
    =================================
    0x490: v490(0x497) = CONST 
    0x493: v493(0x1966) = CONST 
    0x496: JUMP v493(0x1966)

    Begin block 0x1966
    prev=[0x48e], succ=[0x497]
    =================================
    0x1967: v1967(0x0) = CONST 
    0x1969: v1969(0x6) = CONST 
    0x196b: v196b = SLOAD v1969(0x6)
    0x196f: JUMP v490(0x497)

    Begin block 0x497
    prev=[0x1966], succ=[]
    =================================
    0x498: v498(0x40) = CONST 
    0x49a: v49a = MLOAD v498(0x40)
    0x49e: MSTORE v49a, v196b
    0x49f: v49f(0x20) = CONST 
    0x4a1: v4a1 = ADD v49f(0x20), v49a
    0x4a5: v4a5(0x40) = CONST 
    0x4a7: v4a7 = MLOAD v4a5(0x40)
    0x4aa: v4aa = SUB v4a1, v4a7
    0x4ac: RETURN v4a7, v4aa

}

function totalTokenSupply()() public {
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
    prev=[0x4ad], succ=[0x1970]
    =================================
    0x4bb: v4bb(0x4c2) = CONST 
    0x4be: v4be(0x1970) = CONST 
    0x4c1: JUMP v4be(0x1970)

    Begin block 0x1970
    prev=[0x4b9], succ=[0x4c2]
    =================================
    0x1971: v1971(0x6) = CONST 
    0x1973: v1973 = SLOAD v1971(0x6)
    0x1975: JUMP v4bb(0x4c2)

    Begin block 0x4c2
    prev=[0x1970], succ=[]
    =================================
    0x4c3: v4c3(0x40) = CONST 
    0x4c5: v4c5 = MLOAD v4c3(0x40)
    0x4c9: MSTORE v4c5, v1973
    0x4ca: v4ca(0x20) = CONST 
    0x4cc: v4cc = ADD v4ca(0x20), v4c5
    0x4d0: v4d0(0x40) = CONST 
    0x4d2: v4d2 = MLOAD v4d0(0x40)
    0x4d5: v4d5 = SUB v4cc, v4d2
    0x4d7: RETURN v4d2, v4d5

}

function issuer()() public {
    Begin block 0x4d8
    prev=[], succ=[0x4e0, 0x4e4]
    =================================
    0x4d9: v4d9 = CALLVALUE 
    0x4db: v4db = ISZERO v4d9
    0x4dc: v4dc(0x4e4) = CONST 
    0x4df: JUMPI v4dc(0x4e4), v4db

    Begin block 0x4e0
    prev=[0x4d8], succ=[]
    =================================
    0x4e0: v4e0(0x0) = CONST 
    0x4e3: REVERT v4e0(0x0), v4e0(0x0)

    Begin block 0x4e4
    prev=[0x4d8], succ=[0x1976]
    =================================
    0x4e6: v4e6(0x4ed) = CONST 
    0x4e9: v4e9(0x1976) = CONST 
    0x4ec: JUMP v4e9(0x1976)

    Begin block 0x1976
    prev=[0x4e4], succ=[0x4ed]
    =================================
    0x1977: v1977(0x1) = CONST 
    0x1979: v1979(0x0) = CONST 
    0x197c: v197c = SLOAD v1977(0x1)
    0x197e: v197e(0x100) = CONST 
    0x1981: v1981(0x1) = EXP v197e(0x100), v1979(0x0)
    0x1983: v1983 = DIV v197c, v1981(0x1)
    0x1984: v1984(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1999: v1999 = AND v1984(0xffffffffffffffffffffffffffffffffffffffff), v1983
    0x199b: JUMP v4e6(0x4ed)

    Begin block 0x4ed
    prev=[0x1976], succ=[]
    =================================
    0x4ee: v4ee(0x40) = CONST 
    0x4f0: v4f0 = MLOAD v4ee(0x40)
    0x4f3: v4f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x508: v508 = AND v4f3(0xffffffffffffffffffffffffffffffffffffffff), v1999
    0x509: v509(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x51e: v51e = AND v509(0xffffffffffffffffffffffffffffffffffffffff), v508
    0x520: MSTORE v4f0, v51e
    0x521: v521(0x20) = CONST 
    0x523: v523 = ADD v521(0x20), v4f0
    0x527: v527(0x40) = CONST 
    0x529: v529 = MLOAD v527(0x40)
    0x52c: v52c = SUB v523, v529
    0x52e: RETURN v529, v52c

}

function advisorIssueVesting(address,uint256)() public {
    Begin block 0x52f
    prev=[], succ=[0x537, 0x53b]
    =================================
    0x530: v530 = CALLVALUE 
    0x532: v532 = ISZERO v530
    0x533: v533(0x53b) = CONST 
    0x536: JUMPI v533(0x53b), v532

    Begin block 0x537
    prev=[0x52f], succ=[]
    =================================
    0x537: v537(0x0) = CONST 
    0x53a: REVERT v537(0x0), v537(0x0)

    Begin block 0x53b
    prev=[0x52f], succ=[0x54e, 0x552]
    =================================
    0x53d: v53d(0x588) = CONST 
    0x540: v540(0x4) = CONST 
    0x543: v543 = CALLDATASIZE 
    0x544: v544 = SUB v543, v540(0x4)
    0x545: v545(0x40) = CONST 
    0x548: v548 = LT v544, v545(0x40)
    0x549: v549 = ISZERO v548
    0x54a: v54a(0x552) = CONST 
    0x54d: JUMPI v54a(0x552), v549

    Begin block 0x54e
    prev=[0x53b], succ=[]
    =================================
    0x54e: v54e(0x0) = CONST 
    0x551: REVERT v54e(0x0), v54e(0x0)

    Begin block 0x552
    prev=[0x53b], succ=[0x199c]
    =================================
    0x554: v554 = ADD v540(0x4), v544
    0x558: v558 = CALLDATALOAD v540(0x4)
    0x559: v559(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x56e: v56e = AND v559(0xffffffffffffffffffffffffffffffffffffffff), v558
    0x570: v570(0x20) = CONST 
    0x572: v572 = ADD v570(0x20), v540(0x4)
    0x578: v578 = CALLDATALOAD v572
    0x57a: v57a(0x20) = CONST 
    0x57c: v57c = ADD v57a(0x20), v572
    0x584: v584(0x199c) = CONST 
    0x587: JUMP v584(0x199c)

    Begin block 0x199c
    prev=[0x552], succ=[0x19f4, 0x19f8]
    =================================
    0x199d: v199d(0x1) = CONST 
    0x199f: v199f(0x0) = CONST 
    0x19a2: v19a2 = SLOAD v199d(0x1)
    0x19a4: v19a4(0x100) = CONST 
    0x19a7: v19a7(0x1) = EXP v19a4(0x100), v199f(0x0)
    0x19a9: v19a9 = DIV v19a2, v19a7(0x1)
    0x19aa: v19aa(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19bf: v19bf = AND v19aa(0xffffffffffffffffffffffffffffffffffffffff), v19a9
    0x19c0: v19c0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19d5: v19d5 = AND v19c0(0xffffffffffffffffffffffffffffffffffffffff), v19bf
    0x19d6: v19d6 = CALLER 
    0x19d7: v19d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x19ec: v19ec = AND v19d7(0xffffffffffffffffffffffffffffffffffffffff), v19d6
    0x19ed: v19ed = EQ v19ec, v19d5
    0x19ee: v19ee = ISZERO v19ed
    0x19ef: v19ef = ISZERO v19ee
    0x19f0: v19f0(0x19f8) = CONST 
    0x19f3: JUMPI v19f0(0x19f8), v19ef

    Begin block 0x19f4
    prev=[0x199c], succ=[]
    =================================
    0x19f4: v19f4(0x0) = CONST 
    0x19f7: REVERT v19f4(0x0), v19f4(0x0)

    Begin block 0x19f8
    prev=[0x199c], succ=[0x1a16, 0x1a1a]
    =================================
    0x19f9: v19f9(0x0) = CONST 
    0x19fb: v19fb(0x1) = ISZERO v19f9(0x0)
    0x19fc: v19fc(0x0) = ISZERO v19fb(0x1)
    0x19fd: v19fd(0x17) = CONST 
    0x19ff: v19ff(0x1) = CONST 
    0x1a02: v1a02 = SLOAD v19fd(0x17)
    0x1a04: v1a04(0x100) = CONST 
    0x1a07: v1a07(0x100) = EXP v1a04(0x100), v19ff(0x1)
    0x1a09: v1a09 = DIV v1a02, v1a07(0x100)
    0x1a0a: v1a0a(0xff) = CONST 
    0x1a0c: v1a0c = AND v1a0a(0xff), v1a09
    0x1a0d: v1a0d = ISZERO v1a0c
    0x1a0e: v1a0e = ISZERO v1a0d
    0x1a0f: v1a0f = EQ v1a0e, v19fc(0x0)
    0x1a10: v1a10 = ISZERO v1a0f
    0x1a11: v1a11 = ISZERO v1a10
    0x1a12: v1a12(0x1a1a) = CONST 
    0x1a15: JUMPI v1a12(0x1a1a), v1a11

    Begin block 0x1a16
    prev=[0x19f8], succ=[]
    =================================
    0x1a16: v1a16(0x0) = CONST 
    0x1a19: REVERT v1a16(0x0), v1a16(0x0)

    Begin block 0x1a1a
    prev=[0x19f8], succ=[0x1a26, 0x1a2a]
    =================================
    0x1a1c: v1a1c(0x4) = CONST 
    0x1a1e: v1a1e = LT v1a1c(0x4), v578
    0x1a1f: v1a1f = ISZERO v1a1e
    0x1a20: v1a20 = ISZERO v1a1f
    0x1a21: v1a21 = ISZERO v1a20
    0x1a22: v1a22(0x1a2a) = CONST 
    0x1a25: JUMPI v1a22(0x1a2a), v1a21

    Begin block 0x1a26
    prev=[0x1a1a], succ=[]
    =================================
    0x1a26: v1a26(0x0) = CONST 
    0x1a29: REVERT v1a26(0x0), v1a26(0x0)

    Begin block 0x1a2a
    prev=[0x1a1a], succ=[0x1a45, 0x1a5d]
    =================================
    0x1a2b: v1a2b(0x0) = CONST 
    0x1a2d: v1a2d = TIMESTAMP 
    0x1a31: v1a31(0x278d00) = CONST 
    0x1a35: v1a35(0x3) = CONST 
    0x1a37: v1a37(0x76a700) = MUL v1a35(0x3), v1a31(0x278d00)
    0x1a39: v1a39 = MUL v578, v1a37(0x76a700)
    0x1a3a: v1a3a(0x18) = CONST 
    0x1a3c: v1a3c = SLOAD v1a3a(0x18)
    0x1a3d: v1a3d = ADD v1a3c, v1a39
    0x1a3e: v1a3e = LT v1a3d, v1a2d
    0x1a40: v1a40 = ISZERO v1a3e
    0x1a41: v1a41(0x1a5d) = CONST 
    0x1a44: JUMPI v1a41(0x1a5d), v1a40

    Begin block 0x1a45
    prev=[0x1a2a], succ=[0x1a5d]
    =================================
    0x1a46: v1a46(0x0) = CONST 
    0x1a48: v1a48(0x16) = CONST 
    0x1a4a: v1a4a(0x0) = CONST 
    0x1a4e: MSTORE v1a4a(0x0), v578
    0x1a4f: v1a4f(0x20) = CONST 
    0x1a51: v1a51(0x20) = ADD v1a4f(0x20), v1a4a(0x0)
    0x1a54: MSTORE v1a51(0x20), v1a48(0x16)
    0x1a55: v1a55(0x20) = CONST 
    0x1a57: v1a57(0x40) = ADD v1a55(0x20), v1a51(0x20)
    0x1a58: v1a58(0x0) = CONST 
    0x1a5a: v1a5a = SHA3 v1a58(0x0), v1a57(0x40)
    0x1a5b: v1a5b = SLOAD v1a5a
    0x1a5c: v1a5c = GT v1a5b, v1a46(0x0)
    0xc6e6: vc6e6(0x1a5d) = CONST 
    0xc706: JUMP vc6e6(0x1a5d)

    Begin block 0x1a5d
    prev=[0x1a2a, 0x1a45], succ=[0x1a64, 0x1a68]
    =================================
    0x1a5d_0x0: v1a5d_0 = PHI v1a3e, v1a5c
    0x1a5e: v1a5e = ISZERO v1a5d_0
    0x1a5f: v1a5f = ISZERO v1a5e
    0x1a60: v1a60(0x1a68) = CONST 
    0x1a63: JUMPI v1a60(0x1a68), v1a5f

    Begin block 0x1a64
    prev=[0x1a5d], succ=[]
    =================================
    0x1a64: v1a64(0x0) = CONST 
    0x1a67: REVERT v1a64(0x0), v1a64(0x0)

    Begin block 0x1a68
    prev=[0x1a5d], succ=[0x1a95]
    =================================
    0x1a69: v1a69(0x0) = CONST 
    0x1a6b: v1a6b(0x16) = CONST 
    0x1a6d: v1a6d(0x0) = CONST 
    0x1a71: MSTORE v1a6d(0x0), v578
    0x1a72: v1a72(0x20) = CONST 
    0x1a74: v1a74(0x20) = ADD v1a72(0x20), v1a6d(0x0)
    0x1a77: MSTORE v1a74(0x20), v1a6b(0x16)
    0x1a78: v1a78(0x20) = CONST 
    0x1a7a: v1a7a(0x40) = ADD v1a78(0x20), v1a74(0x20)
    0x1a7b: v1a7b(0x0) = CONST 
    0x1a7d: v1a7d = SHA3 v1a7b(0x0), v1a7a(0x40)
    0x1a7e: v1a7e = SLOAD v1a7d
    0x1a81: v1a81(0x1a95) = CONST 
    0x1a85: v1a85(0xf) = CONST 
    0x1a87: v1a87 = SLOAD v1a85(0xf)
    0x1a88: v1a88(0x44ce) = CONST 
    0x1a8e: v1a8e(0xffffffff) = CONST 
    0x1a93: v1a93(0x44ce) = AND v1a8e(0xffffffff), v1a88(0x44ce)
    0x1a94: v1a94_0 = CALLPRIVATE v1a93(0x44ce), v1a7e, v1a87, v1a81(0x1a95)

    Begin block 0x1a95
    prev=[0x1a68], succ=[0x1aad, 0x1ab1]
    =================================
    0x1a96: v1a96(0xde0b6b3a7640000) = CONST 
    0x1a9f: v1a9f(0xa77d3280) = CONST 
    0x1aa4: v1aa4(0x91460a53bf568593a000000) = MUL v1a9f(0xa77d3280), v1a96(0xde0b6b3a7640000)
    0x1aa5: v1aa5 = LT v1aa4(0x91460a53bf568593a000000), v1a94_0
    0x1aa6: v1aa6 = ISZERO v1aa5
    0x1aa7: v1aa7 = ISZERO v1aa6
    0x1aa8: v1aa8 = ISZERO v1aa7
    0x1aa9: v1aa9(0x1ab1) = CONST 
    0x1aac: JUMPI v1aa9(0x1ab1), v1aa8

    Begin block 0x1aad
    prev=[0x1a95], succ=[]
    =================================
    0x1aad: v1aad(0x0) = CONST 
    0x1ab0: REVERT v1aad(0x0), v1aad(0x0)

    Begin block 0x1ab1
    prev=[0x1a95], succ=[0x1b03]
    =================================
    0x1ab2: v1ab2(0x1b03) = CONST 
    0x1ab6: v1ab6(0x11) = CONST 
    0x1ab8: v1ab8(0x0) = CONST 
    0x1abb: v1abb(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ad0: v1ad0 = AND v1abb(0xffffffffffffffffffffffffffffffffffffffff), v56e
    0x1ad1: v1ad1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ae6: v1ae6 = AND v1ad1(0xffffffffffffffffffffffffffffffffffffffff), v1ad0
    0x1ae8: MSTORE v1ab8(0x0), v1ae6
    0x1ae9: v1ae9(0x20) = CONST 
    0x1aeb: v1aeb(0x20) = ADD v1ae9(0x20), v1ab8(0x0)
    0x1aee: MSTORE v1aeb(0x20), v1ab6(0x11)
    0x1aef: v1aef(0x20) = CONST 
    0x1af1: v1af1(0x40) = ADD v1aef(0x20), v1aeb(0x20)
    0x1af2: v1af2(0x0) = CONST 
    0x1af4: v1af4 = SHA3 v1af2(0x0), v1af1(0x40)
    0x1af5: v1af5 = SLOAD v1af4
    0x1af6: v1af6(0x44ce) = CONST 
    0x1afc: v1afc(0xffffffff) = CONST 
    0x1b01: v1b01(0x44ce) = AND v1afc(0xffffffff), v1af6(0x44ce)
    0x1b02: v1b02_0 = CALLPRIVATE v1b01(0x44ce), v1a7e, v1af5, v1ab2(0x1b03)

    Begin block 0x1b03
    prev=[0x1ab1], succ=[0x1b74]
    =================================
    0x1b04: v1b04(0x11) = CONST 
    0x1b06: v1b06(0x0) = CONST 
    0x1b09: v1b09(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b1e: v1b1e = AND v1b09(0xffffffffffffffffffffffffffffffffffffffff), v56e
    0x1b1f: v1b1f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1b34: v1b34 = AND v1b1f(0xffffffffffffffffffffffffffffffffffffffff), v1b1e
    0x1b36: MSTORE v1b06(0x0), v1b34
    0x1b37: v1b37(0x20) = CONST 
    0x1b39: v1b39(0x20) = ADD v1b37(0x20), v1b06(0x0)
    0x1b3c: MSTORE v1b39(0x20), v1b04(0x11)
    0x1b3d: v1b3d(0x20) = CONST 
    0x1b3f: v1b3f(0x40) = ADD v1b3d(0x20), v1b39(0x20)
    0x1b40: v1b40(0x0) = CONST 
    0x1b42: v1b42 = SHA3 v1b40(0x0), v1b3f(0x40)
    0x1b45: SSTORE v1b42, v1b02_0
    0x1b47: v1b47(0x0) = CONST 
    0x1b49: v1b49(0x16) = CONST 
    0x1b4b: v1b4b(0x0) = CONST 
    0x1b4f: MSTORE v1b4b(0x0), v578
    0x1b50: v1b50(0x20) = CONST 
    0x1b52: v1b52(0x20) = ADD v1b50(0x20), v1b4b(0x0)
    0x1b55: MSTORE v1b52(0x20), v1b49(0x16)
    0x1b56: v1b56(0x20) = CONST 
    0x1b58: v1b58(0x40) = ADD v1b56(0x20), v1b52(0x20)
    0x1b59: v1b59(0x0) = CONST 
    0x1b5b: v1b5b = SHA3 v1b59(0x0), v1b58(0x40)
    0x1b5e: SSTORE v1b5b, v1b47(0x0)
    0x1b60: v1b60(0x1b74) = CONST 
    0x1b64: v1b64(0x6) = CONST 
    0x1b66: v1b66 = SLOAD v1b64(0x6)
    0x1b67: v1b67(0x44ce) = CONST 
    0x1b6d: v1b6d(0xffffffff) = CONST 
    0x1b72: v1b72(0x44ce) = AND v1b6d(0xffffffff), v1b67(0x44ce)
    0x1b73: v1b73_0 = CALLPRIVATE v1b72(0x44ce), v1a7e, v1b66, v1b60(0x1b74)

    Begin block 0x1b74
    prev=[0x1b03], succ=[0x1b8f]
    =================================
    0x1b75: v1b75(0x6) = CONST 
    0x1b79: SSTORE v1b75(0x6), v1b73_0
    0x1b7b: v1b7b(0x1b8f) = CONST 
    0x1b7f: v1b7f(0xf) = CONST 
    0x1b81: v1b81 = SLOAD v1b7f(0xf)
    0x1b82: v1b82(0x44ce) = CONST 
    0x1b88: v1b88(0xffffffff) = CONST 
    0x1b8d: v1b8d(0x44ce) = AND v1b88(0xffffffff), v1b82(0x44ce)
    0x1b8e: v1b8e_0 = CALLPRIVATE v1b8d(0x44ce), v1a7e, v1b81, v1b7b(0x1b8f)

    Begin block 0x1b8f
    prev=[0x1b74], succ=[0x588]
    =================================
    0x1b90: v1b90(0xf) = CONST 
    0x1b94: SSTORE v1b90(0xf), v1b8e_0
    0x1b97: v1b97(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1bac: v1bac = AND v1b97(0xffffffffffffffffffffffffffffffffffffffff), v56e
    0x1bad: v1bad(0x9efd2e6c1f6a2e7fb0cb8af4985b9fa767eeaf48be0f79f7fcb48d41616821b2) = CONST 
    0x1bcf: v1bcf(0x40) = CONST 
    0x1bd1: v1bd1 = MLOAD v1bcf(0x40)
    0x1bd5: MSTORE v1bd1, v1a7e
    0x1bd6: v1bd6(0x20) = CONST 
    0x1bd8: v1bd8 = ADD v1bd6(0x20), v1bd1
    0x1bdc: v1bdc(0x40) = CONST 
    0x1bde: v1bde = MLOAD v1bdc(0x40)
    0x1be1: v1be1 = SUB v1bd8, v1bde
    0x1be3: LOG2 v1bde, v1be1, v1bad(0x9efd2e6c1f6a2e7fb0cb8af4985b9fa767eeaf48be0f79f7fcb48d41616821b2), v1bac
    0x1be8: JUMP v53d(0x588)

    Begin block 0x588
    prev=[0x1b8f], succ=[]
    =================================
    0x589: STOP 

}

function tokenIssuedSale()() public {
    Begin block 0x58a
    prev=[], succ=[0x592, 0x596]
    =================================
    0x58b: v58b = CALLVALUE 
    0x58d: v58d = ISZERO v58b
    0x58e: v58e(0x596) = CONST 
    0x591: JUMPI v58e(0x596), v58d

    Begin block 0x592
    prev=[0x58a], succ=[]
    =================================
    0x592: v592(0x0) = CONST 
    0x595: REVERT v592(0x0), v592(0x0)

    Begin block 0x596
    prev=[0x58a], succ=[0x1be9]
    =================================
    0x598: v598(0x59f) = CONST 
    0x59b: v59b(0x1be9) = CONST 
    0x59e: JUMP v59b(0x1be9)

    Begin block 0x1be9
    prev=[0x596], succ=[0x59f]
    =================================
    0x1bea: v1bea(0x7) = CONST 
    0x1bec: v1bec = SLOAD v1bea(0x7)
    0x1bee: JUMP v598(0x59f)

    Begin block 0x59f
    prev=[0x1be9], succ=[]
    =================================
    0x5a0: v5a0(0x40) = CONST 
    0x5a2: v5a2 = MLOAD v5a0(0x40)
    0x5a6: MSTORE v5a2, v1bec
    0x5a7: v5a7(0x20) = CONST 
    0x5a9: v5a9 = ADD v5a7(0x20), v5a2
    0x5ad: v5ad(0x40) = CONST 
    0x5af: v5af = MLOAD v5ad(0x40)
    0x5b2: v5b2 = SUB v5a9, v5af
    0x5b4: RETURN v5af, v5b2

}

function burnTokenSupply()() public {
    Begin block 0x5b5
    prev=[], succ=[0x5bd, 0x5c1]
    =================================
    0x5b6: v5b6 = CALLVALUE 
    0x5b8: v5b8 = ISZERO v5b6
    0x5b9: v5b9(0x5c1) = CONST 
    0x5bc: JUMPI v5b9(0x5c1), v5b8

    Begin block 0x5bd
    prev=[0x5b5], succ=[]
    =================================
    0x5bd: v5bd(0x0) = CONST 
    0x5c0: REVERT v5bd(0x0), v5bd(0x0)

    Begin block 0x5c1
    prev=[0x5b5], succ=[0x1bef]
    =================================
    0x5c3: v5c3(0x5ca) = CONST 
    0x5c6: v5c6(0x1bef) = CONST 
    0x5c9: JUMP v5c6(0x1bef)

    Begin block 0x1bef
    prev=[0x5c1], succ=[0x5ca]
    =================================
    0x1bf0: v1bf0(0x10) = CONST 
    0x1bf2: v1bf2 = SLOAD v1bf0(0x10)
    0x1bf4: JUMP v5c3(0x5ca)

    Begin block 0x5ca
    prev=[0x1bef], succ=[]
    =================================
    0x5cb: v5cb(0x40) = CONST 
    0x5cd: v5cd = MLOAD v5cb(0x40)
    0x5d1: MSTORE v5cd, v1bf2
    0x5d2: v5d2(0x20) = CONST 
    0x5d4: v5d4 = ADD v5d2(0x20), v5cd
    0x5d8: v5d8(0x40) = CONST 
    0x5da: v5da = MLOAD v5d8(0x40)
    0x5dd: v5dd = SUB v5d4, v5da
    0x5df: RETURN v5da, v5dd

}

function transferFrom(address,address,uint256)() public {
    Begin block 0x5e0
    prev=[], succ=[0x5e8, 0x5ec]
    =================================
    0x5e1: v5e1 = CALLVALUE 
    0x5e3: v5e3 = ISZERO v5e1
    0x5e4: v5e4(0x5ec) = CONST 
    0x5e7: JUMPI v5e4(0x5ec), v5e3

    Begin block 0x5e8
    prev=[0x5e0], succ=[]
    =================================
    0x5e8: v5e8(0x0) = CONST 
    0x5eb: REVERT v5e8(0x0), v5e8(0x0)

    Begin block 0x5ec
    prev=[0x5e0], succ=[0x5ff, 0x603]
    =================================
    0x5ee: v5ee(0x659) = CONST 
    0x5f1: v5f1(0x4) = CONST 
    0x5f4: v5f4 = CALLDATASIZE 
    0x5f5: v5f5 = SUB v5f4, v5f1(0x4)
    0x5f6: v5f6(0x60) = CONST 
    0x5f9: v5f9 = LT v5f5, v5f6(0x60)
    0x5fa: v5fa = ISZERO v5f9
    0x5fb: v5fb(0x603) = CONST 
    0x5fe: JUMPI v5fb(0x603), v5fa

    Begin block 0x5ff
    prev=[0x5ec], succ=[]
    =================================
    0x5ff: v5ff(0x0) = CONST 
    0x602: REVERT v5ff(0x0), v5ff(0x0)

    Begin block 0x603
    prev=[0x5ec], succ=[0x1bf5]
    =================================
    0x605: v605 = ADD v5f1(0x4), v5f5
    0x609: v609 = CALLDATALOAD v5f1(0x4)
    0x60a: v60a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x61f: v61f = AND v60a(0xffffffffffffffffffffffffffffffffffffffff), v609
    0x621: v621(0x20) = CONST 
    0x623: v623 = ADD v621(0x20), v5f1(0x4)
    0x629: v629 = CALLDATALOAD v623
    0x62a: v62a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x63f: v63f = AND v62a(0xffffffffffffffffffffffffffffffffffffffff), v629
    0x641: v641(0x20) = CONST 
    0x643: v643 = ADD v641(0x20), v623
    0x649: v649 = CALLDATALOAD v643
    0x64b: v64b(0x20) = CONST 
    0x64d: v64d = ADD v64b(0x20), v643
    0x655: v655(0x1bf5) = CONST 
    0x658: JUMP v655(0x1bf5)

    Begin block 0x1bf5
    prev=[0x603], succ=[0x1c03]
    =================================
    0x1bf6: v1bf6(0x0) = CONST 
    0x1bf8: v1bf8(0x1) = CONST 
    0x1bfa: v1bfa(0x0) = ISZERO v1bf8(0x1)
    0x1bfb: v1bfb(0x1) = ISZERO v1bfa(0x0)
    0x1bfc: v1bfc(0x1c03) = CONST 
    0x1bff: v1bff(0x4441) = CONST 
    0x1c02: v1c02_0 = CALLPRIVATE v1bff(0x4441), v1bfc(0x1c03)

    Begin block 0x1c03
    prev=[0x1bf5], succ=[0x1c0d, 0x1c11]
    =================================
    0x1c04: v1c04 = ISZERO v1c02_0
    0x1c05: v1c05 = ISZERO v1c04
    0x1c06: v1c06 = EQ v1c05, v1bfb(0x1)
    0x1c07: v1c07 = ISZERO v1c06
    0x1c08: v1c08 = ISZERO v1c07
    0x1c09: v1c09(0x1c11) = CONST 
    0x1c0c: JUMPI v1c09(0x1c11), v1c08

    Begin block 0x1c0d
    prev=[0x1c03], succ=[]
    =================================
    0x1c0d: v1c0d(0x0) = CONST 
    0x1c10: REVERT v1c0d(0x0), v1c0d(0x0)

    Begin block 0x1c11
    prev=[0x1c03], succ=[0x1c5b, 0x1c5f]
    =================================
    0x1c13: v1c13(0x11) = CONST 
    0x1c15: v1c15(0x0) = CONST 
    0x1c18: v1c18(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c2d: v1c2d = AND v1c18(0xffffffffffffffffffffffffffffffffffffffff), v61f
    0x1c2e: v1c2e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c43: v1c43 = AND v1c2e(0xffffffffffffffffffffffffffffffffffffffff), v1c2d
    0x1c45: MSTORE v1c15(0x0), v1c43
    0x1c46: v1c46(0x20) = CONST 
    0x1c48: v1c48(0x20) = ADD v1c46(0x20), v1c15(0x0)
    0x1c4b: MSTORE v1c48(0x20), v1c13(0x11)
    0x1c4c: v1c4c(0x20) = CONST 
    0x1c4e: v1c4e(0x40) = ADD v1c4c(0x20), v1c48(0x20)
    0x1c4f: v1c4f(0x0) = CONST 
    0x1c51: v1c51 = SHA3 v1c4f(0x0), v1c4e(0x40)
    0x1c52: v1c52 = SLOAD v1c51
    0x1c53: v1c53 = LT v1c52, v649
    0x1c54: v1c54 = ISZERO v1c53
    0x1c55: v1c55 = ISZERO v1c54
    0x1c56: v1c56 = ISZERO v1c55
    0x1c57: v1c57(0x1c5f) = CONST 
    0x1c5a: JUMPI v1c57(0x1c5f), v1c56

    Begin block 0x1c5b
    prev=[0x1c11], succ=[]
    =================================
    0x1c5b: v1c5b(0x0) = CONST 
    0x1c5e: REVERT v1c5b(0x0), v1c5b(0x0)

    Begin block 0x1c5f
    prev=[0x1c11], succ=[0x1ce6, 0x1cea]
    =================================
    0x1c61: v1c61(0x12) = CONST 
    0x1c63: v1c63(0x0) = CONST 
    0x1c66: v1c66(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c7b: v1c7b = AND v1c66(0xffffffffffffffffffffffffffffffffffffffff), v61f
    0x1c7c: v1c7c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1c91: v1c91 = AND v1c7c(0xffffffffffffffffffffffffffffffffffffffff), v1c7b
    0x1c93: MSTORE v1c63(0x0), v1c91
    0x1c94: v1c94(0x20) = CONST 
    0x1c96: v1c96(0x20) = ADD v1c94(0x20), v1c63(0x0)
    0x1c99: MSTORE v1c96(0x20), v1c61(0x12)
    0x1c9a: v1c9a(0x20) = CONST 
    0x1c9c: v1c9c(0x40) = ADD v1c9a(0x20), v1c96(0x20)
    0x1c9d: v1c9d(0x0) = CONST 
    0x1c9f: v1c9f = SHA3 v1c9d(0x0), v1c9c(0x40)
    0x1ca0: v1ca0(0x0) = CONST 
    0x1ca2: v1ca2 = CALLER 
    0x1ca3: v1ca3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cb8: v1cb8 = AND v1ca3(0xffffffffffffffffffffffffffffffffffffffff), v1ca2
    0x1cb9: v1cb9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1cce: v1cce = AND v1cb9(0xffffffffffffffffffffffffffffffffffffffff), v1cb8
    0x1cd0: MSTORE v1ca0(0x0), v1cce
    0x1cd1: v1cd1(0x20) = CONST 
    0x1cd3: v1cd3(0x20) = ADD v1cd1(0x20), v1ca0(0x0)
    0x1cd6: MSTORE v1cd3(0x20), v1c9f
    0x1cd7: v1cd7(0x20) = CONST 
    0x1cd9: v1cd9(0x40) = ADD v1cd7(0x20), v1cd3(0x20)
    0x1cda: v1cda(0x0) = CONST 
    0x1cdc: v1cdc = SHA3 v1cda(0x0), v1cd9(0x40)
    0x1cdd: v1cdd = SLOAD v1cdc
    0x1cde: v1cde = LT v1cdd, v649
    0x1cdf: v1cdf = ISZERO v1cde
    0x1ce0: v1ce0 = ISZERO v1cdf
    0x1ce1: v1ce1 = ISZERO v1ce0
    0x1ce2: v1ce2(0x1cea) = CONST 
    0x1ce5: JUMPI v1ce2(0x1cea), v1ce1

    Begin block 0x1ce6
    prev=[0x1c5f], succ=[]
    =================================
    0x1ce6: v1ce6(0x0) = CONST 
    0x1ce9: REVERT v1ce6(0x0), v1ce6(0x0)

    Begin block 0x1cea
    prev=[0x1c5f], succ=[0x1d79]
    =================================
    0x1ceb: v1ceb(0x1d79) = CONST 
    0x1cef: v1cef(0x12) = CONST 
    0x1cf1: v1cf1(0x0) = CONST 
    0x1cf4: v1cf4(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d09: v1d09 = AND v1cf4(0xffffffffffffffffffffffffffffffffffffffff), v61f
    0x1d0a: v1d0a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d1f: v1d1f = AND v1d0a(0xffffffffffffffffffffffffffffffffffffffff), v1d09
    0x1d21: MSTORE v1cf1(0x0), v1d1f
    0x1d22: v1d22(0x20) = CONST 
    0x1d24: v1d24(0x20) = ADD v1d22(0x20), v1cf1(0x0)
    0x1d27: MSTORE v1d24(0x20), v1cef(0x12)
    0x1d28: v1d28(0x20) = CONST 
    0x1d2a: v1d2a(0x40) = ADD v1d28(0x20), v1d24(0x20)
    0x1d2b: v1d2b(0x0) = CONST 
    0x1d2d: v1d2d = SHA3 v1d2b(0x0), v1d2a(0x40)
    0x1d2e: v1d2e(0x0) = CONST 
    0x1d30: v1d30 = CALLER 
    0x1d31: v1d31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d46: v1d46 = AND v1d31(0xffffffffffffffffffffffffffffffffffffffff), v1d30
    0x1d47: v1d47(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d5c: v1d5c = AND v1d47(0xffffffffffffffffffffffffffffffffffffffff), v1d46
    0x1d5e: MSTORE v1d2e(0x0), v1d5c
    0x1d5f: v1d5f(0x20) = CONST 
    0x1d61: v1d61(0x20) = ADD v1d5f(0x20), v1d2e(0x0)
    0x1d64: MSTORE v1d61(0x20), v1d2d
    0x1d65: v1d65(0x20) = CONST 
    0x1d67: v1d67(0x40) = ADD v1d65(0x20), v1d61(0x20)
    0x1d68: v1d68(0x0) = CONST 
    0x1d6a: v1d6a = SHA3 v1d68(0x0), v1d67(0x40)
    0x1d6b: v1d6b = SLOAD v1d6a
    0x1d6c: v1d6c(0x451f) = CONST 
    0x1d72: v1d72(0xffffffff) = CONST 
    0x1d77: v1d77(0x451f) = AND v1d72(0xffffffff), v1d6c(0x451f)
    0x1d78: v1d78_0 = CALLPRIVATE v1d77(0x451f), v649, v1d6b, v1ceb(0x1d79)

    Begin block 0x1d79
    prev=[0x1cea], succ=[0x1e4b]
    =================================
    0x1d7a: v1d7a(0x12) = CONST 
    0x1d7c: v1d7c(0x0) = CONST 
    0x1d7f: v1d7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1d94: v1d94 = AND v1d7f(0xffffffffffffffffffffffffffffffffffffffff), v61f
    0x1d95: v1d95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1daa: v1daa = AND v1d95(0xffffffffffffffffffffffffffffffffffffffff), v1d94
    0x1dac: MSTORE v1d7c(0x0), v1daa
    0x1dad: v1dad(0x20) = CONST 
    0x1daf: v1daf(0x20) = ADD v1dad(0x20), v1d7c(0x0)
    0x1db2: MSTORE v1daf(0x20), v1d7a(0x12)
    0x1db3: v1db3(0x20) = CONST 
    0x1db5: v1db5(0x40) = ADD v1db3(0x20), v1daf(0x20)
    0x1db6: v1db6(0x0) = CONST 
    0x1db8: v1db8 = SHA3 v1db6(0x0), v1db5(0x40)
    0x1db9: v1db9(0x0) = CONST 
    0x1dbb: v1dbb = CALLER 
    0x1dbc: v1dbc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1dd1: v1dd1 = AND v1dbc(0xffffffffffffffffffffffffffffffffffffffff), v1dbb
    0x1dd2: v1dd2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1de7: v1de7 = AND v1dd2(0xffffffffffffffffffffffffffffffffffffffff), v1dd1
    0x1de9: MSTORE v1db9(0x0), v1de7
    0x1dea: v1dea(0x20) = CONST 
    0x1dec: v1dec(0x20) = ADD v1dea(0x20), v1db9(0x0)
    0x1def: MSTORE v1dec(0x20), v1db8
    0x1df0: v1df0(0x20) = CONST 
    0x1df2: v1df2(0x40) = ADD v1df0(0x20), v1dec(0x20)
    0x1df3: v1df3(0x0) = CONST 
    0x1df5: v1df5 = SHA3 v1df3(0x0), v1df2(0x40)
    0x1df8: SSTORE v1df5, v1d78_0
    0x1dfa: v1dfa(0x1e4b) = CONST 
    0x1dfe: v1dfe(0x11) = CONST 
    0x1e00: v1e00(0x0) = CONST 
    0x1e03: v1e03(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e18: v1e18 = AND v1e03(0xffffffffffffffffffffffffffffffffffffffff), v61f
    0x1e19: v1e19(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e2e: v1e2e = AND v1e19(0xffffffffffffffffffffffffffffffffffffffff), v1e18
    0x1e30: MSTORE v1e00(0x0), v1e2e
    0x1e31: v1e31(0x20) = CONST 
    0x1e33: v1e33(0x20) = ADD v1e31(0x20), v1e00(0x0)
    0x1e36: MSTORE v1e33(0x20), v1dfe(0x11)
    0x1e37: v1e37(0x20) = CONST 
    0x1e39: v1e39(0x40) = ADD v1e37(0x20), v1e33(0x20)
    0x1e3a: v1e3a(0x0) = CONST 
    0x1e3c: v1e3c = SHA3 v1e3a(0x0), v1e39(0x40)
    0x1e3d: v1e3d = SLOAD v1e3c
    0x1e3e: v1e3e(0x451f) = CONST 
    0x1e44: v1e44(0xffffffff) = CONST 
    0x1e49: v1e49(0x451f) = AND v1e44(0xffffffff), v1e3e(0x451f)
    0x1e4a: v1e4a_0 = CALLPRIVATE v1e49(0x451f), v649, v1e3d, v1dfa(0x1e4b)

    Begin block 0x1e4b
    prev=[0x1d79], succ=[0x1ee0]
    =================================
    0x1e4c: v1e4c(0x11) = CONST 
    0x1e4e: v1e4e(0x0) = CONST 
    0x1e51: v1e51(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e66: v1e66 = AND v1e51(0xffffffffffffffffffffffffffffffffffffffff), v61f
    0x1e67: v1e67(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1e7c: v1e7c = AND v1e67(0xffffffffffffffffffffffffffffffffffffffff), v1e66
    0x1e7e: MSTORE v1e4e(0x0), v1e7c
    0x1e7f: v1e7f(0x20) = CONST 
    0x1e81: v1e81(0x20) = ADD v1e7f(0x20), v1e4e(0x0)
    0x1e84: MSTORE v1e81(0x20), v1e4c(0x11)
    0x1e85: v1e85(0x20) = CONST 
    0x1e87: v1e87(0x40) = ADD v1e85(0x20), v1e81(0x20)
    0x1e88: v1e88(0x0) = CONST 
    0x1e8a: v1e8a = SHA3 v1e88(0x0), v1e87(0x40)
    0x1e8d: SSTORE v1e8a, v1e4a_0
    0x1e8f: v1e8f(0x1ee0) = CONST 
    0x1e93: v1e93(0x11) = CONST 
    0x1e95: v1e95(0x0) = CONST 
    0x1e98: v1e98(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ead: v1ead = AND v1e98(0xffffffffffffffffffffffffffffffffffffffff), v63f
    0x1eae: v1eae(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1ec3: v1ec3 = AND v1eae(0xffffffffffffffffffffffffffffffffffffffff), v1ead
    0x1ec5: MSTORE v1e95(0x0), v1ec3
    0x1ec6: v1ec6(0x20) = CONST 
    0x1ec8: v1ec8(0x20) = ADD v1ec6(0x20), v1e95(0x0)
    0x1ecb: MSTORE v1ec8(0x20), v1e93(0x11)
    0x1ecc: v1ecc(0x20) = CONST 
    0x1ece: v1ece(0x40) = ADD v1ecc(0x20), v1ec8(0x20)
    0x1ecf: v1ecf(0x0) = CONST 
    0x1ed1: v1ed1 = SHA3 v1ecf(0x0), v1ece(0x40)
    0x1ed2: v1ed2 = SLOAD v1ed1
    0x1ed3: v1ed3(0x44ce) = CONST 
    0x1ed9: v1ed9(0xffffffff) = CONST 
    0x1ede: v1ede(0x44ce) = AND v1ed9(0xffffffff), v1ed3(0x44ce)
    0x1edf: v1edf_0 = CALLPRIVATE v1ede(0x44ce), v649, v1ed2, v1e8f(0x1ee0)

    Begin block 0x1ee0
    prev=[0x1e4b], succ=[0x659]
    =================================
    0x1ee1: v1ee1(0x11) = CONST 
    0x1ee3: v1ee3(0x0) = CONST 
    0x1ee6: v1ee6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1efb: v1efb = AND v1ee6(0xffffffffffffffffffffffffffffffffffffffff), v63f
    0x1efc: v1efc(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f11: v1f11 = AND v1efc(0xffffffffffffffffffffffffffffffffffffffff), v1efb
    0x1f13: MSTORE v1ee3(0x0), v1f11
    0x1f14: v1f14(0x20) = CONST 
    0x1f16: v1f16(0x20) = ADD v1f14(0x20), v1ee3(0x0)
    0x1f19: MSTORE v1f16(0x20), v1ee1(0x11)
    0x1f1a: v1f1a(0x20) = CONST 
    0x1f1c: v1f1c(0x40) = ADD v1f1a(0x20), v1f16(0x20)
    0x1f1d: v1f1d(0x0) = CONST 
    0x1f1f: v1f1f = SHA3 v1f1d(0x0), v1f1c(0x40)
    0x1f22: SSTORE v1f1f, v1edf_0
    0x1f25: v1f25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f3a: v1f3a = AND v1f25(0xffffffffffffffffffffffffffffffffffffffff), v63f
    0x1f3c: v1f3c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x1f51: v1f51 = AND v1f3c(0xffffffffffffffffffffffffffffffffffffffff), v61f
    0x1f52: v1f52(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x1f74: v1f74(0x40) = CONST 
    0x1f76: v1f76 = MLOAD v1f74(0x40)
    0x1f7a: MSTORE v1f76, v649
    0x1f7b: v1f7b(0x20) = CONST 
    0x1f7d: v1f7d = ADD v1f7b(0x20), v1f76
    0x1f81: v1f81(0x40) = CONST 
    0x1f83: v1f83 = MLOAD v1f81(0x40)
    0x1f86: v1f86 = SUB v1f7d, v1f83
    0x1f88: LOG3 v1f83, v1f86, v1f52(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v1f51, v1f3a
    0x1f89: v1f89(0x1) = CONST 
    0x1f92: JUMP v5ee(0x659)

    Begin block 0x659
    prev=[0x1ee0], succ=[]
    =================================
    0x65a: v65a(0x40) = CONST 
    0x65c: v65c = MLOAD v65a(0x40)
    0x65f: v65f = ISZERO v1f89(0x1)
    0x660: v660 = ISZERO v65f
    0x661: v661 = ISZERO v660
    0x662: v662 = ISZERO v661
    0x664: MSTORE v65c, v662
    0x665: v665(0x20) = CONST 
    0x667: v667 = ADD v665(0x20), v65c
    0x66b: v66b(0x40) = CONST 
    0x66d: v66d = MLOAD v66b(0x40)
    0x670: v670 = SUB v667, v66d
    0x672: RETURN v66d, v670

}

function balances(address)() public {
    Begin block 0x673
    prev=[], succ=[0x67b, 0x67f]
    =================================
    0x674: v674 = CALLVALUE 
    0x676: v676 = ISZERO v674
    0x677: v677(0x67f) = CONST 
    0x67a: JUMPI v677(0x67f), v676

    Begin block 0x67b
    prev=[0x673], succ=[]
    =================================
    0x67b: v67b(0x0) = CONST 
    0x67e: REVERT v67b(0x0), v67b(0x0)

    Begin block 0x67f
    prev=[0x673], succ=[0x692, 0x696]
    =================================
    0x681: v681(0x6c2) = CONST 
    0x684: v684(0x4) = CONST 
    0x687: v687 = CALLDATASIZE 
    0x688: v688 = SUB v687, v684(0x4)
    0x689: v689(0x20) = CONST 
    0x68c: v68c = LT v688, v689(0x20)
    0x68d: v68d = ISZERO v68c
    0x68e: v68e(0x696) = CONST 
    0x691: JUMPI v68e(0x696), v68d

    Begin block 0x692
    prev=[0x67f], succ=[]
    =================================
    0x692: v692(0x0) = CONST 
    0x695: REVERT v692(0x0), v692(0x0)

    Begin block 0x696
    prev=[0x67f], succ=[0x1f93]
    =================================
    0x698: v698 = ADD v684(0x4), v688
    0x69c: v69c = CALLDATALOAD v684(0x4)
    0x69d: v69d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x6b2: v6b2 = AND v69d(0xffffffffffffffffffffffffffffffffffffffff), v69c
    0x6b4: v6b4(0x20) = CONST 
    0x6b6: v6b6 = ADD v6b4(0x20), v684(0x4)
    0x6be: v6be(0x1f93) = CONST 
    0x6c1: JUMP v6be(0x1f93)

    Begin block 0x1f93
    prev=[0x696], succ=[0x6c2]
    =================================
    0x1f94: v1f94(0x11) = CONST 
    0x1f96: v1f96(0x20) = CONST 
    0x1f98: MSTORE v1f96(0x20), v1f94(0x11)
    0x1f9a: v1f9a(0x0) = CONST 
    0x1f9c: MSTORE v1f9a(0x0), v6b2
    0x1f9d: v1f9d(0x40) = CONST 
    0x1f9f: v1f9f(0x0) = CONST 
    0x1fa1: v1fa1 = SHA3 v1f9f(0x0), v1f9d(0x40)
    0x1fa2: v1fa2(0x0) = CONST 
    0x1fa8: v1fa8 = SLOAD v1fa1
    0x1faa: JUMP v681(0x6c2)

    Begin block 0x6c2
    prev=[0x1f93], succ=[]
    =================================
    0x6c3: v6c3(0x40) = CONST 
    0x6c5: v6c5 = MLOAD v6c3(0x40)
    0x6c9: MSTORE v6c5, v1fa8
    0x6ca: v6ca(0x20) = CONST 
    0x6cc: v6cc = ADD v6ca(0x20), v6c5
    0x6d0: v6d0(0x40) = CONST 
    0x6d2: v6d2 = MLOAD v6d0(0x40)
    0x6d5: v6d5 = SUB v6cc, v6d2
    0x6d7: RETURN v6d2, v6d5

}

function maxTotalSupply()() public {
    Begin block 0x6d8
    prev=[], succ=[0x6e0, 0x6e4]
    =================================
    0x6d9: v6d9 = CALLVALUE 
    0x6db: v6db = ISZERO v6d9
    0x6dc: v6dc(0x6e4) = CONST 
    0x6df: JUMPI v6dc(0x6e4), v6db

    Begin block 0x6e0
    prev=[0x6d8], succ=[]
    =================================
    0x6e0: v6e0(0x0) = CONST 
    0x6e3: REVERT v6e0(0x0), v6e0(0x0)

    Begin block 0x6e4
    prev=[0x6d8], succ=[0x1fab]
    =================================
    0x6e6: v6e6(0x6ed) = CONST 
    0x6e9: v6e9(0x1fab) = CONST 
    0x6ec: JUMP v6e9(0x1fab)

    Begin block 0x1fab
    prev=[0x6e4], succ=[0x6ed]
    =================================
    0x1fac: v1fac(0xde0b6b3a7640000) = CONST 
    0x1fb5: v1fb5(0xd15c7f200) = CONST 
    0x1fbb: v1fbb(0xb5978ce8af2c26f888000000) = MUL v1fb5(0xd15c7f200), v1fac(0xde0b6b3a7640000)
    0x1fbd: JUMP v6e6(0x6ed)

    Begin block 0x6ed
    prev=[0x1fab], succ=[]
    =================================
    0x6ee: v6ee(0x40) = CONST 
    0x6f0: v6f0 = MLOAD v6ee(0x40)
    0x6f4: MSTORE v6f0, v1fbb(0xb5978ce8af2c26f888000000)
    0x6f5: v6f5(0x20) = CONST 
    0x6f7: v6f7 = ADD v6f5(0x20), v6f0
    0x6fb: v6fb(0x40) = CONST 
    0x6fd: v6fd = MLOAD v6fb(0x40)
    0x700: v700 = SUB v6f7, v6fd
    0x702: RETURN v6fd, v700

}

function decimals()() public {
    Begin block 0x703
    prev=[], succ=[0x70b, 0x70f]
    =================================
    0x704: v704 = CALLVALUE 
    0x706: v706 = ISZERO v704
    0x707: v707(0x70f) = CONST 
    0x70a: JUMPI v707(0x70f), v706

    Begin block 0x70b
    prev=[0x703], succ=[]
    =================================
    0x70b: v70b(0x0) = CONST 
    0x70e: REVERT v70b(0x0), v70b(0x0)

    Begin block 0x70f
    prev=[0x703], succ=[0x1fbe]
    =================================
    0x711: v711(0x718) = CONST 
    0x714: v714(0x1fbe) = CONST 
    0x717: JUMP v714(0x1fbe)

    Begin block 0x1fbe
    prev=[0x70f], succ=[0x718]
    =================================
    0x1fbf: v1fbf(0x4) = CONST 
    0x1fc1: v1fc1 = SLOAD v1fbf(0x4)
    0x1fc3: JUMP v711(0x718)

    Begin block 0x718
    prev=[0x1fbe], succ=[]
    =================================
    0x719: v719(0x40) = CONST 
    0x71b: v71b = MLOAD v719(0x40)
    0x71f: MSTORE v71b, v1fc1
    0x720: v720(0x20) = CONST 
    0x722: v722 = ADD v720(0x20), v71b
    0x726: v726(0x40) = CONST 
    0x728: v728 = MLOAD v726(0x40)
    0x72b: v72b = SUB v722, v728
    0x72d: RETURN v728, v72b

}

function advisorVestingTimeAtSupply(uint256)() public {
    Begin block 0x72e
    prev=[], succ=[0x736, 0x73a]
    =================================
    0x72f: v72f = CALLVALUE 
    0x731: v731 = ISZERO v72f
    0x732: v732(0x73a) = CONST 
    0x735: JUMPI v732(0x73a), v731

    Begin block 0x736
    prev=[0x72e], succ=[]
    =================================
    0x736: v736(0x0) = CONST 
    0x739: REVERT v736(0x0), v736(0x0)

    Begin block 0x73a
    prev=[0x72e], succ=[0x74d, 0x751]
    =================================
    0x73c: v73c(0x767) = CONST 
    0x73f: v73f(0x4) = CONST 
    0x742: v742 = CALLDATASIZE 
    0x743: v743 = SUB v742, v73f(0x4)
    0x744: v744(0x20) = CONST 
    0x747: v747 = LT v743, v744(0x20)
    0x748: v748 = ISZERO v747
    0x749: v749(0x751) = CONST 
    0x74c: JUMPI v749(0x751), v748

    Begin block 0x74d
    prev=[0x73a], succ=[]
    =================================
    0x74d: v74d(0x0) = CONST 
    0x750: REVERT v74d(0x0), v74d(0x0)

    Begin block 0x751
    prev=[0x73a], succ=[0x1fc4]
    =================================
    0x753: v753 = ADD v73f(0x4), v743
    0x757: v757 = CALLDATALOAD v73f(0x4)
    0x759: v759(0x20) = CONST 
    0x75b: v75b = ADD v759(0x20), v73f(0x4)
    0x763: v763(0x1fc4) = CONST 
    0x766: JUMP v763(0x1fc4)

    Begin block 0x1fc4
    prev=[0x751], succ=[0x767]
    =================================
    0x1fc5: v1fc5(0x16) = CONST 
    0x1fc7: v1fc7(0x20) = CONST 
    0x1fc9: MSTORE v1fc7(0x20), v1fc5(0x16)
    0x1fcb: v1fcb(0x0) = CONST 
    0x1fcd: MSTORE v1fcb(0x0), v757
    0x1fce: v1fce(0x40) = CONST 
    0x1fd0: v1fd0(0x0) = CONST 
    0x1fd2: v1fd2 = SHA3 v1fd0(0x0), v1fce(0x40)
    0x1fd3: v1fd3(0x0) = CONST 
    0x1fd9: v1fd9 = SLOAD v1fd2
    0x1fdb: JUMP v73c(0x767)

    Begin block 0x767
    prev=[0x1fc4], succ=[]
    =================================
    0x768: v768(0x40) = CONST 
    0x76a: v76a = MLOAD v768(0x40)
    0x76e: MSTORE v76a, v1fd9
    0x76f: v76f(0x20) = CONST 
    0x771: v771 = ADD v76f(0x20), v76a
    0x775: v775(0x40) = CONST 
    0x777: v777 = MLOAD v775(0x40)
    0x77a: v77a = SUB v771, v777
    0x77c: RETURN v777, v77a

}

function endSale()() public {
    Begin block 0x77d
    prev=[], succ=[0x785, 0x789]
    =================================
    0x77e: v77e = CALLVALUE 
    0x780: v780 = ISZERO v77e
    0x781: v781(0x789) = CONST 
    0x784: JUMPI v781(0x789), v780

    Begin block 0x785
    prev=[0x77d], succ=[]
    =================================
    0x785: v785(0x0) = CONST 
    0x788: REVERT v785(0x0), v785(0x0)

    Begin block 0x789
    prev=[0x77d], succ=[0x792]
    =================================
    0x78b: v78b(0x792) = CONST 
    0x78e: v78e(0x1fdc) = CONST 
    0x791: CALLPRIVATE v78e(0x1fdc), v78b(0x792)

    Begin block 0x792
    prev=[0x789], succ=[]
    =================================
    0x793: STOP 

}

function bdevIssue(address,uint256)() public {
    Begin block 0x794
    prev=[], succ=[0x79c, 0x7a0]
    =================================
    0x795: v795 = CALLVALUE 
    0x797: v797 = ISZERO v795
    0x798: v798(0x7a0) = CONST 
    0x79b: JUMPI v798(0x7a0), v797

    Begin block 0x79c
    prev=[0x794], succ=[]
    =================================
    0x79c: v79c(0x0) = CONST 
    0x79f: REVERT v79c(0x0), v79c(0x0)

    Begin block 0x7a0
    prev=[0x794], succ=[0x7b3, 0x7b7]
    =================================
    0x7a2: v7a2(0x7ed) = CONST 
    0x7a5: v7a5(0x4) = CONST 
    0x7a8: v7a8 = CALLDATASIZE 
    0x7a9: v7a9 = SUB v7a8, v7a5(0x4)
    0x7aa: v7aa(0x40) = CONST 
    0x7ad: v7ad = LT v7a9, v7aa(0x40)
    0x7ae: v7ae = ISZERO v7ad
    0x7af: v7af(0x7b7) = CONST 
    0x7b2: JUMPI v7af(0x7b7), v7ae

    Begin block 0x7b3
    prev=[0x7a0], succ=[]
    =================================
    0x7b3: v7b3(0x0) = CONST 
    0x7b6: REVERT v7b3(0x0), v7b3(0x0)

    Begin block 0x7b7
    prev=[0x7a0], succ=[0x2158]
    =================================
    0x7b9: v7b9 = ADD v7a5(0x4), v7a9
    0x7bd: v7bd = CALLDATALOAD v7a5(0x4)
    0x7be: v7be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x7d3: v7d3 = AND v7be(0xffffffffffffffffffffffffffffffffffffffff), v7bd
    0x7d5: v7d5(0x20) = CONST 
    0x7d7: v7d7 = ADD v7d5(0x20), v7a5(0x4)
    0x7dd: v7dd = CALLDATALOAD v7d7
    0x7df: v7df(0x20) = CONST 
    0x7e1: v7e1 = ADD v7df(0x20), v7d7
    0x7e9: v7e9(0x2158) = CONST 
    0x7ec: JUMP v7e9(0x2158)

    Begin block 0x2158
    prev=[0x7b7], succ=[0x21b0, 0x21b4]
    =================================
    0x2159: v2159(0x1) = CONST 
    0x215b: v215b(0x0) = CONST 
    0x215e: v215e = SLOAD v2159(0x1)
    0x2160: v2160(0x100) = CONST 
    0x2163: v2163(0x1) = EXP v2160(0x100), v215b(0x0)
    0x2165: v2165 = DIV v215e, v2163(0x1)
    0x2166: v2166(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x217b: v217b = AND v2166(0xffffffffffffffffffffffffffffffffffffffff), v2165
    0x217c: v217c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2191: v2191 = AND v217c(0xffffffffffffffffffffffffffffffffffffffff), v217b
    0x2192: v2192 = CALLER 
    0x2193: v2193(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x21a8: v21a8 = AND v2193(0xffffffffffffffffffffffffffffffffffffffff), v2192
    0x21a9: v21a9 = EQ v21a8, v2191
    0x21aa: v21aa = ISZERO v21a9
    0x21ab: v21ab = ISZERO v21aa
    0x21ac: v21ac(0x21b4) = CONST 
    0x21af: JUMPI v21ac(0x21b4), v21ab

    Begin block 0x21b0
    prev=[0x2158], succ=[]
    =================================
    0x21b0: v21b0(0x0) = CONST 
    0x21b3: REVERT v21b0(0x0), v21b0(0x0)

    Begin block 0x21b4
    prev=[0x2158], succ=[0x21d8]
    =================================
    0x21b5: v21b5(0x0) = CONST 
    0x21b7: v21b7(0xde0b6b3a7640000) = CONST 
    0x21c1: v21c1 = MUL v7dd, v21b7(0xde0b6b3a7640000)
    0x21c4: v21c4(0x21d8) = CONST 
    0x21c8: v21c8(0xa) = CONST 
    0x21ca: v21ca = SLOAD v21c8(0xa)
    0x21cb: v21cb(0x44ce) = CONST 
    0x21d1: v21d1(0xffffffff) = CONST 
    0x21d6: v21d6(0x44ce) = AND v21d1(0xffffffff), v21cb(0x44ce)
    0x21d7: v21d7_0 = CALLPRIVATE v21d6(0x44ce), v21c1, v21ca, v21c4(0x21d8)

    Begin block 0x21d8
    prev=[0x21b4], succ=[0x21f1, 0x21f5]
    =================================
    0x21d9: v21d9(0xde0b6b3a7640000) = CONST 
    0x21e2: v21e2(0x1f6779780) = CONST 
    0x21e8: v21e8(0x1b3d21efb3e0390bae000000) = MUL v21e2(0x1f6779780), v21d9(0xde0b6b3a7640000)
    0x21e9: v21e9 = LT v21e8(0x1b3d21efb3e0390bae000000), v21d7_0
    0x21ea: v21ea = ISZERO v21e9
    0x21eb: v21eb = ISZERO v21ea
    0x21ec: v21ec = ISZERO v21eb
    0x21ed: v21ed(0x21f5) = CONST 
    0x21f0: JUMPI v21ed(0x21f5), v21ec

    Begin block 0x21f1
    prev=[0x21d8], succ=[]
    =================================
    0x21f1: v21f1(0x0) = CONST 
    0x21f4: REVERT v21f1(0x0), v21f1(0x0)

    Begin block 0x21f5
    prev=[0x21d8], succ=[0x2247]
    =================================
    0x21f6: v21f6(0x2247) = CONST 
    0x21fa: v21fa(0x11) = CONST 
    0x21fc: v21fc(0x0) = CONST 
    0x21ff: v21ff(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2214: v2214 = AND v21ff(0xffffffffffffffffffffffffffffffffffffffff), v7d3
    0x2215: v2215(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x222a: v222a = AND v2215(0xffffffffffffffffffffffffffffffffffffffff), v2214
    0x222c: MSTORE v21fc(0x0), v222a
    0x222d: v222d(0x20) = CONST 
    0x222f: v222f(0x20) = ADD v222d(0x20), v21fc(0x0)
    0x2232: MSTORE v222f(0x20), v21fa(0x11)
    0x2233: v2233(0x20) = CONST 
    0x2235: v2235(0x40) = ADD v2233(0x20), v222f(0x20)
    0x2236: v2236(0x0) = CONST 
    0x2238: v2238 = SHA3 v2236(0x0), v2235(0x40)
    0x2239: v2239 = SLOAD v2238
    0x223a: v223a(0x44ce) = CONST 
    0x2240: v2240(0xffffffff) = CONST 
    0x2245: v2245(0x44ce) = AND v2240(0xffffffff), v223a(0x44ce)
    0x2246: v2246_0 = CALLPRIVATE v2245(0x44ce), v21c1, v2239, v21f6(0x2247)

    Begin block 0x2247
    prev=[0x21f5], succ=[0x229f]
    =================================
    0x2248: v2248(0x11) = CONST 
    0x224a: v224a(0x0) = CONST 
    0x224d: v224d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2262: v2262 = AND v224d(0xffffffffffffffffffffffffffffffffffffffff), v7d3
    0x2263: v2263(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2278: v2278 = AND v2263(0xffffffffffffffffffffffffffffffffffffffff), v2262
    0x227a: MSTORE v224a(0x0), v2278
    0x227b: v227b(0x20) = CONST 
    0x227d: v227d(0x20) = ADD v227b(0x20), v224a(0x0)
    0x2280: MSTORE v227d(0x20), v2248(0x11)
    0x2281: v2281(0x20) = CONST 
    0x2283: v2283(0x40) = ADD v2281(0x20), v227d(0x20)
    0x2284: v2284(0x0) = CONST 
    0x2286: v2286 = SHA3 v2284(0x0), v2283(0x40)
    0x2289: SSTORE v2286, v2246_0
    0x228b: v228b(0x229f) = CONST 
    0x228f: v228f(0x6) = CONST 
    0x2291: v2291 = SLOAD v228f(0x6)
    0x2292: v2292(0x44ce) = CONST 
    0x2298: v2298(0xffffffff) = CONST 
    0x229d: v229d(0x44ce) = AND v2298(0xffffffff), v2292(0x44ce)
    0x229e: v229e_0 = CALLPRIVATE v229d(0x44ce), v21c1, v2291, v228b(0x229f)

    Begin block 0x229f
    prev=[0x2247], succ=[0x22ba]
    =================================
    0x22a0: v22a0(0x6) = CONST 
    0x22a4: SSTORE v22a0(0x6), v229e_0
    0x22a6: v22a6(0x22ba) = CONST 
    0x22aa: v22aa(0xa) = CONST 
    0x22ac: v22ac = SLOAD v22aa(0xa)
    0x22ad: v22ad(0x44ce) = CONST 
    0x22b3: v22b3(0xffffffff) = CONST 
    0x22b8: v22b8(0x44ce) = AND v22b3(0xffffffff), v22ad(0x44ce)
    0x22b9: v22b9_0 = CALLPRIVATE v22b8(0x44ce), v21c1, v22ac, v22a6(0x22ba)

    Begin block 0x22ba
    prev=[0x229f], succ=[0x7ed]
    =================================
    0x22bb: v22bb(0xa) = CONST 
    0x22bf: SSTORE v22bb(0xa), v22b9_0
    0x22c2: v22c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x22d7: v22d7 = AND v22c2(0xffffffffffffffffffffffffffffffffffffffff), v7d3
    0x22d8: v22d8(0x51552d9f6541e690275906f6c85574847daeaeec9b0354b98672972612cb4c98) = CONST 
    0x22fa: v22fa(0x40) = CONST 
    0x22fc: v22fc = MLOAD v22fa(0x40)
    0x2300: MSTORE v22fc, v21c1
    0x2301: v2301(0x20) = CONST 
    0x2303: v2303 = ADD v2301(0x20), v22fc
    0x2307: v2307(0x40) = CONST 
    0x2309: v2309 = MLOAD v2307(0x40)
    0x230c: v230c = SUB v2303, v2309
    0x230e: LOG2 v2309, v230c, v22d8(0x51552d9f6541e690275906f6c85574847daeaeec9b0354b98672972612cb4c98), v22d7
    0x2312: JUMP v7a2(0x7ed)

    Begin block 0x7ed
    prev=[0x22ba], succ=[]
    =================================
    0x7ee: STOP 

}

function teamIssueVesting(address,uint256)() public {
    Begin block 0x7ef
    prev=[], succ=[0x7f7, 0x7fb]
    =================================
    0x7f0: v7f0 = CALLVALUE 
    0x7f2: v7f2 = ISZERO v7f0
    0x7f3: v7f3(0x7fb) = CONST 
    0x7f6: JUMPI v7f3(0x7fb), v7f2

    Begin block 0x7f7
    prev=[0x7ef], succ=[]
    =================================
    0x7f7: v7f7(0x0) = CONST 
    0x7fa: REVERT v7f7(0x0), v7f7(0x0)

    Begin block 0x7fb
    prev=[0x7ef], succ=[0x80e, 0x812]
    =================================
    0x7fd: v7fd(0x848) = CONST 
    0x800: v800(0x4) = CONST 
    0x803: v803 = CALLDATASIZE 
    0x804: v804 = SUB v803, v800(0x4)
    0x805: v805(0x40) = CONST 
    0x808: v808 = LT v804, v805(0x40)
    0x809: v809 = ISZERO v808
    0x80a: v80a(0x812) = CONST 
    0x80d: JUMPI v80a(0x812), v809

    Begin block 0x80e
    prev=[0x7fb], succ=[]
    =================================
    0x80e: v80e(0x0) = CONST 
    0x811: REVERT v80e(0x0), v80e(0x0)

    Begin block 0x812
    prev=[0x7fb], succ=[0x2313]
    =================================
    0x814: v814 = ADD v800(0x4), v804
    0x818: v818 = CALLDATALOAD v800(0x4)
    0x819: v819(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x82e: v82e = AND v819(0xffffffffffffffffffffffffffffffffffffffff), v818
    0x830: v830(0x20) = CONST 
    0x832: v832 = ADD v830(0x20), v800(0x4)
    0x838: v838 = CALLDATALOAD v832
    0x83a: v83a(0x20) = CONST 
    0x83c: v83c = ADD v83a(0x20), v832
    0x844: v844(0x2313) = CONST 
    0x847: JUMP v844(0x2313)

    Begin block 0x2313
    prev=[0x812], succ=[0x236b, 0x236f]
    =================================
    0x2314: v2314(0x1) = CONST 
    0x2316: v2316(0x0) = CONST 
    0x2319: v2319 = SLOAD v2314(0x1)
    0x231b: v231b(0x100) = CONST 
    0x231e: v231e(0x1) = EXP v231b(0x100), v2316(0x0)
    0x2320: v2320 = DIV v2319, v231e(0x1)
    0x2321: v2321(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2336: v2336 = AND v2321(0xffffffffffffffffffffffffffffffffffffffff), v2320
    0x2337: v2337(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x234c: v234c = AND v2337(0xffffffffffffffffffffffffffffffffffffffff), v2336
    0x234d: v234d = CALLER 
    0x234e: v234e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2363: v2363 = AND v234e(0xffffffffffffffffffffffffffffffffffffffff), v234d
    0x2364: v2364 = EQ v2363, v234c
    0x2365: v2365 = ISZERO v2364
    0x2366: v2366 = ISZERO v2365
    0x2367: v2367(0x236f) = CONST 
    0x236a: JUMPI v2367(0x236f), v2366

    Begin block 0x236b
    prev=[0x2313], succ=[]
    =================================
    0x236b: v236b(0x0) = CONST 
    0x236e: REVERT v236b(0x0), v236b(0x0)

    Begin block 0x236f
    prev=[0x2313], succ=[0x238d, 0x2391]
    =================================
    0x2370: v2370(0x0) = CONST 
    0x2372: v2372(0x1) = ISZERO v2370(0x0)
    0x2373: v2373(0x0) = ISZERO v2372(0x1)
    0x2374: v2374(0x17) = CONST 
    0x2376: v2376(0x1) = CONST 
    0x2379: v2379 = SLOAD v2374(0x17)
    0x237b: v237b(0x100) = CONST 
    0x237e: v237e(0x100) = EXP v237b(0x100), v2376(0x1)
    0x2380: v2380 = DIV v2379, v237e(0x100)
    0x2381: v2381(0xff) = CONST 
    0x2383: v2383 = AND v2381(0xff), v2380
    0x2384: v2384 = ISZERO v2383
    0x2385: v2385 = ISZERO v2384
    0x2386: v2386 = EQ v2385, v2373(0x0)
    0x2387: v2387 = ISZERO v2386
    0x2388: v2388 = ISZERO v2387
    0x2389: v2389(0x2391) = CONST 
    0x238c: JUMPI v2389(0x2391), v2388

    Begin block 0x238d
    prev=[0x236f], succ=[]
    =================================
    0x238d: v238d(0x0) = CONST 
    0x2390: REVERT v238d(0x0), v238d(0x0)

    Begin block 0x2391
    prev=[0x236f], succ=[0x239d, 0x23a1]
    =================================
    0x2393: v2393(0x10) = CONST 
    0x2395: v2395 = LT v2393(0x10), v838
    0x2396: v2396 = ISZERO v2395
    0x2397: v2397 = ISZERO v2396
    0x2398: v2398 = ISZERO v2397
    0x2399: v2399(0x23a1) = CONST 
    0x239c: JUMPI v2399(0x23a1), v2398

    Begin block 0x239d
    prev=[0x2391], succ=[]
    =================================
    0x239d: v239d(0x0) = CONST 
    0x23a0: REVERT v239d(0x0), v239d(0x0)

    Begin block 0x23a1
    prev=[0x2391], succ=[0x23bc, 0x23d4]
    =================================
    0x23a2: v23a2(0x0) = CONST 
    0x23a4: v23a4 = TIMESTAMP 
    0x23a8: v23a8(0x278d00) = CONST 
    0x23ac: v23ac(0x2) = CONST 
    0x23ae: v23ae(0x4f1a00) = MUL v23ac(0x2), v23a8(0x278d00)
    0x23b0: v23b0 = MUL v838, v23ae(0x4f1a00)
    0x23b1: v23b1(0x18) = CONST 
    0x23b3: v23b3 = SLOAD v23b1(0x18)
    0x23b4: v23b4 = ADD v23b3, v23b0
    0x23b5: v23b5 = LT v23b4, v23a4
    0x23b7: v23b7 = ISZERO v23b5
    0x23b8: v23b8(0x23d4) = CONST 
    0x23bb: JUMPI v23b8(0x23d4), v23b7

    Begin block 0x23bc
    prev=[0x23a1], succ=[0x23d4]
    =================================
    0x23bd: v23bd(0x0) = CONST 
    0x23bf: v23bf(0x15) = CONST 
    0x23c1: v23c1(0x0) = CONST 
    0x23c5: MSTORE v23c1(0x0), v838
    0x23c6: v23c6(0x20) = CONST 
    0x23c8: v23c8(0x20) = ADD v23c6(0x20), v23c1(0x0)
    0x23cb: MSTORE v23c8(0x20), v23bf(0x15)
    0x23cc: v23cc(0x20) = CONST 
    0x23ce: v23ce(0x40) = ADD v23cc(0x20), v23c8(0x20)
    0x23cf: v23cf(0x0) = CONST 
    0x23d1: v23d1 = SHA3 v23cf(0x0), v23ce(0x40)
    0x23d2: v23d2 = SLOAD v23d1
    0x23d3: v23d3 = GT v23d2, v23bd(0x0)
    0xe4e6: ve4e6(0x23d4) = CONST 
    0xe506: JUMP ve4e6(0x23d4)

    Begin block 0x23d4
    prev=[0x23a1, 0x23bc], succ=[0x23db, 0x23df]
    =================================
    0x23d4_0x0: v23d4_0 = PHI v23b5, v23d3
    0x23d5: v23d5 = ISZERO v23d4_0
    0x23d6: v23d6 = ISZERO v23d5
    0x23d7: v23d7(0x23df) = CONST 
    0x23da: JUMPI v23d7(0x23df), v23d6

    Begin block 0x23db
    prev=[0x23d4], succ=[]
    =================================
    0x23db: v23db(0x0) = CONST 
    0x23de: REVERT v23db(0x0), v23db(0x0)

    Begin block 0x23df
    prev=[0x23d4], succ=[0x240c]
    =================================
    0x23e0: v23e0(0x0) = CONST 
    0x23e2: v23e2(0x15) = CONST 
    0x23e4: v23e4(0x0) = CONST 
    0x23e8: MSTORE v23e4(0x0), v838
    0x23e9: v23e9(0x20) = CONST 
    0x23eb: v23eb(0x20) = ADD v23e9(0x20), v23e4(0x0)
    0x23ee: MSTORE v23eb(0x20), v23e2(0x15)
    0x23ef: v23ef(0x20) = CONST 
    0x23f1: v23f1(0x40) = ADD v23ef(0x20), v23eb(0x20)
    0x23f2: v23f2(0x0) = CONST 
    0x23f4: v23f4 = SHA3 v23f2(0x0), v23f1(0x40)
    0x23f5: v23f5 = SLOAD v23f4
    0x23f8: v23f8(0x240c) = CONST 
    0x23fc: v23fc(0xd) = CONST 
    0x23fe: v23fe = SLOAD v23fc(0xd)
    0x23ff: v23ff(0x44ce) = CONST 
    0x2405: v2405(0xffffffff) = CONST 
    0x240a: v240a(0x44ce) = AND v2405(0xffffffff), v23ff(0x44ce)
    0x240b: v240b_0 = CALLPRIVATE v240a(0x44ce), v23f5, v23fe, v23f8(0x240c)

    Begin block 0x240c
    prev=[0x23df], succ=[0x2425, 0x2429]
    =================================
    0x240d: v240d(0xde0b6b3a7640000) = CONST 
    0x2416: v2416(0x14efa6500) = CONST 
    0x241c: v241c(0x1228c14a77ead0b274000000) = MUL v2416(0x14efa6500), v240d(0xde0b6b3a7640000)
    0x241d: v241d = LT v241c(0x1228c14a77ead0b274000000), v240b_0
    0x241e: v241e = ISZERO v241d
    0x241f: v241f = ISZERO v241e
    0x2420: v2420 = ISZERO v241f
    0x2421: v2421(0x2429) = CONST 
    0x2424: JUMPI v2421(0x2429), v2420

    Begin block 0x2425
    prev=[0x240c], succ=[]
    =================================
    0x2425: v2425(0x0) = CONST 
    0x2428: REVERT v2425(0x0), v2425(0x0)

    Begin block 0x2429
    prev=[0x240c], succ=[0x247b]
    =================================
    0x242a: v242a(0x247b) = CONST 
    0x242e: v242e(0x11) = CONST 
    0x2430: v2430(0x0) = CONST 
    0x2433: v2433(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2448: v2448 = AND v2433(0xffffffffffffffffffffffffffffffffffffffff), v82e
    0x2449: v2449(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x245e: v245e = AND v2449(0xffffffffffffffffffffffffffffffffffffffff), v2448
    0x2460: MSTORE v2430(0x0), v245e
    0x2461: v2461(0x20) = CONST 
    0x2463: v2463(0x20) = ADD v2461(0x20), v2430(0x0)
    0x2466: MSTORE v2463(0x20), v242e(0x11)
    0x2467: v2467(0x20) = CONST 
    0x2469: v2469(0x40) = ADD v2467(0x20), v2463(0x20)
    0x246a: v246a(0x0) = CONST 
    0x246c: v246c = SHA3 v246a(0x0), v2469(0x40)
    0x246d: v246d = SLOAD v246c
    0x246e: v246e(0x44ce) = CONST 
    0x2474: v2474(0xffffffff) = CONST 
    0x2479: v2479(0x44ce) = AND v2474(0xffffffff), v246e(0x44ce)
    0x247a: v247a_0 = CALLPRIVATE v2479(0x44ce), v23f5, v246d, v242a(0x247b)

    Begin block 0x247b
    prev=[0x2429], succ=[0x24ec]
    =================================
    0x247c: v247c(0x11) = CONST 
    0x247e: v247e(0x0) = CONST 
    0x2481: v2481(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2496: v2496 = AND v2481(0xffffffffffffffffffffffffffffffffffffffff), v82e
    0x2497: v2497(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24ac: v24ac = AND v2497(0xffffffffffffffffffffffffffffffffffffffff), v2496
    0x24ae: MSTORE v247e(0x0), v24ac
    0x24af: v24af(0x20) = CONST 
    0x24b1: v24b1(0x20) = ADD v24af(0x20), v247e(0x0)
    0x24b4: MSTORE v24b1(0x20), v247c(0x11)
    0x24b5: v24b5(0x20) = CONST 
    0x24b7: v24b7(0x40) = ADD v24b5(0x20), v24b1(0x20)
    0x24b8: v24b8(0x0) = CONST 
    0x24ba: v24ba = SHA3 v24b8(0x0), v24b7(0x40)
    0x24bd: SSTORE v24ba, v247a_0
    0x24bf: v24bf(0x0) = CONST 
    0x24c1: v24c1(0x15) = CONST 
    0x24c3: v24c3(0x0) = CONST 
    0x24c7: MSTORE v24c3(0x0), v838
    0x24c8: v24c8(0x20) = CONST 
    0x24ca: v24ca(0x20) = ADD v24c8(0x20), v24c3(0x0)
    0x24cd: MSTORE v24ca(0x20), v24c1(0x15)
    0x24ce: v24ce(0x20) = CONST 
    0x24d0: v24d0(0x40) = ADD v24ce(0x20), v24ca(0x20)
    0x24d1: v24d1(0x0) = CONST 
    0x24d3: v24d3 = SHA3 v24d1(0x0), v24d0(0x40)
    0x24d6: SSTORE v24d3, v24bf(0x0)
    0x24d8: v24d8(0x24ec) = CONST 
    0x24dc: v24dc(0x6) = CONST 
    0x24de: v24de = SLOAD v24dc(0x6)
    0x24df: v24df(0x44ce) = CONST 
    0x24e5: v24e5(0xffffffff) = CONST 
    0x24ea: v24ea(0x44ce) = AND v24e5(0xffffffff), v24df(0x44ce)
    0x24eb: v24eb_0 = CALLPRIVATE v24ea(0x44ce), v23f5, v24de, v24d8(0x24ec)

    Begin block 0x24ec
    prev=[0x247b], succ=[0x2507]
    =================================
    0x24ed: v24ed(0x6) = CONST 
    0x24f1: SSTORE v24ed(0x6), v24eb_0
    0x24f3: v24f3(0x2507) = CONST 
    0x24f7: v24f7(0xd) = CONST 
    0x24f9: v24f9 = SLOAD v24f7(0xd)
    0x24fa: v24fa(0x44ce) = CONST 
    0x2500: v2500(0xffffffff) = CONST 
    0x2505: v2505(0x44ce) = AND v2500(0xffffffff), v24fa(0x44ce)
    0x2506: v2506_0 = CALLPRIVATE v2505(0x44ce), v23f5, v24f9, v24f3(0x2507)

    Begin block 0x2507
    prev=[0x24ec], succ=[0x848]
    =================================
    0x2508: v2508(0xd) = CONST 
    0x250c: SSTORE v2508(0xd), v2506_0
    0x250f: v250f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2524: v2524 = AND v250f(0xffffffffffffffffffffffffffffffffffffffff), v82e
    0x2525: v2525(0xb07ce9bd9a0d0e9adec838711c53cbe1430a690e9c520e9232dc9478dbd85f31) = CONST 
    0x2547: v2547(0x40) = CONST 
    0x2549: v2549 = MLOAD v2547(0x40)
    0x254d: MSTORE v2549, v23f5
    0x254e: v254e(0x20) = CONST 
    0x2550: v2550 = ADD v254e(0x20), v2549
    0x2554: v2554(0x40) = CONST 
    0x2556: v2556 = MLOAD v2554(0x40)
    0x2559: v2559 = SUB v2550, v2556
    0x255b: LOG2 v2556, v2559, v2525(0xb07ce9bd9a0d0e9adec838711c53cbe1430a690e9c520e9232dc9478dbd85f31), v2524
    0x2560: JUMP v7fd(0x848)

    Begin block 0x848
    prev=[0x2507], succ=[]
    =================================
    0x849: STOP 

}

function close()() public {
    Begin block 0x84a
    prev=[], succ=[0x852, 0x856]
    =================================
    0x84b: v84b = CALLVALUE 
    0x84d: v84d = ISZERO v84b
    0x84e: v84e(0x856) = CONST 
    0x851: JUMPI v84e(0x856), v84d

    Begin block 0x852
    prev=[0x84a], succ=[]
    =================================
    0x852: v852(0x0) = CONST 
    0x855: REVERT v852(0x0), v852(0x0)

    Begin block 0x856
    prev=[0x84a], succ=[0x2561]
    =================================
    0x858: v858(0x85f) = CONST 
    0x85b: v85b(0x2561) = CONST 
    0x85e: JUMP v85b(0x2561)

    Begin block 0x2561
    prev=[0x856], succ=[0x25b8, 0x25bc]
    =================================
    0x2562: v2562(0x0) = CONST 
    0x2566: v2566 = SLOAD v2562(0x0)
    0x2568: v2568(0x100) = CONST 
    0x256b: v256b(0x1) = EXP v2568(0x100), v2562(0x0)
    0x256d: v256d = DIV v2566, v256b(0x1)
    0x256e: v256e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2583: v2583 = AND v256e(0xffffffffffffffffffffffffffffffffffffffff), v256d
    0x2584: v2584(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2599: v2599 = AND v2584(0xffffffffffffffffffffffffffffffffffffffff), v2583
    0x259a: v259a = CALLER 
    0x259b: v259b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25b0: v25b0 = AND v259b(0xffffffffffffffffffffffffffffffffffffffff), v259a
    0x25b1: v25b1 = EQ v25b0, v2599
    0x25b2: v25b2 = ISZERO v25b1
    0x25b3: v25b3 = ISZERO v25b2
    0x25b4: v25b4(0x25bc) = CONST 
    0x25b7: JUMPI v25b4(0x25bc), v25b3

    Begin block 0x25b8
    prev=[0x2561], succ=[]
    =================================
    0x25b8: v25b8(0x0) = CONST 
    0x25bb: REVERT v25b8(0x0), v25b8(0x0)

    Begin block 0x25bc
    prev=[0x2561], succ=[]
    =================================
    0x25bd: v25bd = CALLER 
    0x25be: v25be(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25d3: v25d3 = AND v25be(0xffffffffffffffffffffffffffffffffffffffff), v25bd
    0x25d4: SELFDESTRUCT v25d3

}

function privateIssuedSale()() public {
    Begin block 0x861
    prev=[], succ=[0x869, 0x86d]
    =================================
    0x862: v862 = CALLVALUE 
    0x864: v864 = ISZERO v862
    0x865: v865(0x86d) = CONST 
    0x868: JUMPI v865(0x86d), v864

    Begin block 0x869
    prev=[0x861], succ=[]
    =================================
    0x869: v869(0x0) = CONST 
    0x86c: REVERT v869(0x0), v869(0x0)

    Begin block 0x86d
    prev=[0x861], succ=[0x25d5]
    =================================
    0x86f: v86f(0x876) = CONST 
    0x872: v872(0x25d5) = CONST 
    0x875: JUMP v872(0x25d5)

    Begin block 0x25d5
    prev=[0x86d], succ=[0x876]
    =================================
    0x25d6: v25d6(0x8) = CONST 
    0x25d8: v25d8 = SLOAD v25d6(0x8)
    0x25da: JUMP v86f(0x876)

    Begin block 0x876
    prev=[0x25d5], succ=[]
    =================================
    0x877: v877(0x40) = CONST 
    0x879: v879 = MLOAD v877(0x40)
    0x87d: MSTORE v879, v25d8
    0x87e: v87e(0x20) = CONST 
    0x880: v880 = ADD v87e(0x20), v879
    0x884: v884(0x40) = CONST 
    0x886: v886 = MLOAD v884(0x40)
    0x889: v889 = SUB v880, v886
    0x88b: RETURN v886, v889

}

function manager()() public {
    Begin block 0x88c
    prev=[], succ=[0x894, 0x898]
    =================================
    0x88d: v88d = CALLVALUE 
    0x88f: v88f = ISZERO v88d
    0x890: v890(0x898) = CONST 
    0x893: JUMPI v890(0x898), v88f

    Begin block 0x894
    prev=[0x88c], succ=[]
    =================================
    0x894: v894(0x0) = CONST 
    0x897: REVERT v894(0x0), v894(0x0)

    Begin block 0x898
    prev=[0x88c], succ=[0x25db]
    =================================
    0x89a: v89a(0x8a1) = CONST 
    0x89d: v89d(0x25db) = CONST 
    0x8a0: JUMP v89d(0x25db)

    Begin block 0x25db
    prev=[0x898], succ=[0x8a1]
    =================================
    0x25dc: v25dc(0x2) = CONST 
    0x25de: v25de(0x0) = CONST 
    0x25e1: v25e1 = SLOAD v25dc(0x2)
    0x25e3: v25e3(0x100) = CONST 
    0x25e6: v25e6(0x1) = EXP v25e3(0x100), v25de(0x0)
    0x25e8: v25e8 = DIV v25e1, v25e6(0x1)
    0x25e9: v25e9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x25fe: v25fe = AND v25e9(0xffffffffffffffffffffffffffffffffffffffff), v25e8
    0x2600: JUMP v89a(0x8a1)

    Begin block 0x8a1
    prev=[0x25db], succ=[]
    =================================
    0x8a2: v8a2(0x40) = CONST 
    0x8a4: v8a4 = MLOAD v8a2(0x40)
    0x8a7: v8a7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8bc: v8bc = AND v8a7(0xffffffffffffffffffffffffffffffffffffffff), v25fe
    0x8bd: v8bd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x8d2: v8d2 = AND v8bd(0xffffffffffffffffffffffffffffffffffffffff), v8bc
    0x8d4: MSTORE v8a4, v8d2
    0x8d5: v8d5(0x20) = CONST 
    0x8d7: v8d7 = ADD v8d5(0x20), v8a4
    0x8db: v8db(0x40) = CONST 
    0x8dd: v8dd = MLOAD v8db(0x40)
    0x8e0: v8e0 = SUB v8d7, v8dd
    0x8e2: RETURN v8dd, v8e0

}

function maxTeamSupply()() public {
    Begin block 0x8e3
    prev=[], succ=[0x8eb, 0x8ef]
    =================================
    0x8e4: v8e4 = CALLVALUE 
    0x8e6: v8e6 = ISZERO v8e4
    0x8e7: v8e7(0x8ef) = CONST 
    0x8ea: JUMPI v8e7(0x8ef), v8e6

    Begin block 0x8eb
    prev=[0x8e3], succ=[]
    =================================
    0x8eb: v8eb(0x0) = CONST 
    0x8ee: REVERT v8eb(0x0), v8eb(0x0)

    Begin block 0x8ef
    prev=[0x8e3], succ=[0x2601]
    =================================
    0x8f1: v8f1(0x8f8) = CONST 
    0x8f4: v8f4(0x2601) = CONST 
    0x8f7: JUMP v8f4(0x2601)

    Begin block 0x2601
    prev=[0x8ef], succ=[0x8f8]
    =================================
    0x2602: v2602(0xde0b6b3a7640000) = CONST 
    0x260b: v260b(0x14efa6500) = CONST 
    0x2611: v2611(0x1228c14a77ead0b274000000) = MUL v260b(0x14efa6500), v2602(0xde0b6b3a7640000)
    0x2613: JUMP v8f1(0x8f8)

    Begin block 0x8f8
    prev=[0x2601], succ=[]
    =================================
    0x8f9: v8f9(0x40) = CONST 
    0x8fb: v8fb = MLOAD v8f9(0x40)
    0x8ff: MSTORE v8fb, v2611(0x1228c14a77ead0b274000000)
    0x900: v900(0x20) = CONST 
    0x902: v902 = ADD v900(0x20), v8fb
    0x906: v906(0x40) = CONST 
    0x908: v908 = MLOAD v906(0x40)
    0x90b: v90b = SUB v902, v908
    0x90d: RETURN v908, v90b

}

function advisorVestingDate()() public {
    Begin block 0x90e
    prev=[], succ=[0x916, 0x91a]
    =================================
    0x90f: v90f = CALLVALUE 
    0x911: v911 = ISZERO v90f
    0x912: v912(0x91a) = CONST 
    0x915: JUMPI v912(0x91a), v911

    Begin block 0x916
    prev=[0x90e], succ=[]
    =================================
    0x916: v916(0x0) = CONST 
    0x919: REVERT v916(0x0), v916(0x0)

    Begin block 0x91a
    prev=[0x90e], succ=[0x2614]
    =================================
    0x91c: v91c(0x923) = CONST 
    0x91f: v91f(0x2614) = CONST 
    0x922: JUMP v91f(0x2614)

    Begin block 0x2614
    prev=[0x91a], succ=[0x923]
    =================================
    0x2615: v2615(0x278d00) = CONST 
    0x2619: v2619(0x3) = CONST 
    0x261b: v261b(0x76a700) = MUL v2619(0x3), v2615(0x278d00)
    0x261d: JUMP v91c(0x923)

    Begin block 0x923
    prev=[0x2614], succ=[]
    =================================
    0x924: v924(0x40) = CONST 
    0x926: v926 = MLOAD v924(0x40)
    0x92a: MSTORE v926, v261b(0x76a700)
    0x92b: v92b(0x20) = CONST 
    0x92d: v92d = ADD v92b(0x20), v926
    0x931: v931(0x40) = CONST 
    0x933: v933 = MLOAD v931(0x40)
    0x936: v936 = SUB v92d, v933
    0x938: RETURN v933, v936

}

function withdrawTokens(address,uint256,uint256)() public {
    Begin block 0x939
    prev=[], succ=[0x941, 0x945]
    =================================
    0x93a: v93a = CALLVALUE 
    0x93c: v93c = ISZERO v93a
    0x93d: v93d(0x945) = CONST 
    0x940: JUMPI v93d(0x945), v93c

    Begin block 0x941
    prev=[0x939], succ=[]
    =================================
    0x941: v941(0x0) = CONST 
    0x944: REVERT v941(0x0), v941(0x0)

    Begin block 0x945
    prev=[0x939], succ=[0x958, 0x95c]
    =================================
    0x947: v947(0x99c) = CONST 
    0x94a: v94a(0x4) = CONST 
    0x94d: v94d = CALLDATASIZE 
    0x94e: v94e = SUB v94d, v94a(0x4)
    0x94f: v94f(0x60) = CONST 
    0x952: v952 = LT v94e, v94f(0x60)
    0x953: v953 = ISZERO v952
    0x954: v954(0x95c) = CONST 
    0x957: JUMPI v954(0x95c), v953

    Begin block 0x958
    prev=[0x945], succ=[]
    =================================
    0x958: v958(0x0) = CONST 
    0x95b: REVERT v958(0x0), v958(0x0)

    Begin block 0x95c
    prev=[0x945], succ=[0x99c]
    =================================
    0x95e: v95e = ADD v94a(0x4), v94e
    0x962: v962 = CALLDATALOAD v94a(0x4)
    0x963: v963(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x978: v978 = AND v963(0xffffffffffffffffffffffffffffffffffffffff), v962
    0x97a: v97a(0x20) = CONST 
    0x97c: v97c = ADD v97a(0x20), v94a(0x4)
    0x982: v982 = CALLDATALOAD v97c
    0x984: v984(0x20) = CONST 
    0x986: v986 = ADD v984(0x20), v97c
    0x98c: v98c = CALLDATALOAD v986
    0x98e: v98e(0x20) = CONST 
    0x990: v990 = ADD v98e(0x20), v986
    0x998: v998(0x261e) = CONST 
    0x99b: CALLPRIVATE v998(0x261e), v98c, v982, v978, v947(0x99c)

    Begin block 0x99c
    prev=[0x95c], succ=[]
    =================================
    0x99d: STOP 

}

function teamVestingSupplyPerTime()() public {
    Begin block 0x99e
    prev=[], succ=[0x9a6, 0x9aa]
    =================================
    0x99f: v99f = CALLVALUE 
    0x9a1: v9a1 = ISZERO v99f
    0x9a2: v9a2(0x9aa) = CONST 
    0x9a5: JUMPI v9a2(0x9aa), v9a1

    Begin block 0x9a6
    prev=[0x99e], succ=[]
    =================================
    0x9a6: v9a6(0x0) = CONST 
    0x9a9: REVERT v9a6(0x0), v9a6(0x0)

    Begin block 0x9aa
    prev=[0x99e], succ=[0x287c]
    =================================
    0x9ac: v9ac(0x9b3) = CONST 
    0x9af: v9af(0x287c) = CONST 
    0x9b2: JUMP v9af(0x287c)

    Begin block 0x287c
    prev=[0x9aa], succ=[0x9b3]
    =================================
    0x287d: v287d(0xde0b6b3a7640000) = CONST 
    0x2886: v2886(0x14efa650) = CONST 
    0x288b: v288b(0x1228c14a77ead0b27400000) = MUL v2886(0x14efa650), v287d(0xde0b6b3a7640000)
    0x288d: JUMP v9ac(0x9b3)

    Begin block 0x9b3
    prev=[0x287c], succ=[]
    =================================
    0x9b4: v9b4(0x40) = CONST 
    0x9b6: v9b6 = MLOAD v9b4(0x40)
    0x9ba: MSTORE v9b6, v288b(0x1228c14a77ead0b27400000)
    0x9bb: v9bb(0x20) = CONST 
    0x9bd: v9bd = ADD v9bb(0x20), v9b6
    0x9c1: v9c1(0x40) = CONST 
    0x9c3: v9c3 = MLOAD v9c1(0x40)
    0x9c6: v9c6 = SUB v9bd, v9c3
    0x9c8: RETURN v9c3, v9c6

}

function tokenIssuedBdev()() public {
    Begin block 0x9c9
    prev=[], succ=[0x9d1, 0x9d5]
    =================================
    0x9ca: v9ca = CALLVALUE 
    0x9cc: v9cc = ISZERO v9ca
    0x9cd: v9cd(0x9d5) = CONST 
    0x9d0: JUMPI v9cd(0x9d5), v9cc

    Begin block 0x9d1
    prev=[0x9c9], succ=[]
    =================================
    0x9d1: v9d1(0x0) = CONST 
    0x9d4: REVERT v9d1(0x0), v9d1(0x0)

    Begin block 0x9d5
    prev=[0x9c9], succ=[0x288e]
    =================================
    0x9d7: v9d7(0x9de) = CONST 
    0x9da: v9da(0x288e) = CONST 
    0x9dd: JUMP v9da(0x288e)

    Begin block 0x288e
    prev=[0x9d5], succ=[0x9de]
    =================================
    0x288f: v288f(0xa) = CONST 
    0x2891: v2891 = SLOAD v288f(0xa)
    0x2893: JUMP v9d7(0x9de)

    Begin block 0x9de
    prev=[0x288e], succ=[]
    =================================
    0x9df: v9df(0x40) = CONST 
    0x9e1: v9e1 = MLOAD v9df(0x40)
    0x9e5: MSTORE v9e1, v2891
    0x9e6: v9e6(0x20) = CONST 
    0x9e8: v9e8 = ADD v9e6(0x20), v9e1
    0x9ec: v9ec(0x40) = CONST 
    0x9ee: v9ee = MLOAD v9ec(0x40)
    0x9f1: v9f1 = SUB v9e8, v9ee
    0x9f3: RETURN v9ee, v9f1

}

function endSaleTime()() public {
    Begin block 0x9f4
    prev=[], succ=[0xa00, 0x9fc]
    =================================
    0x9f5: v9f5 = CALLVALUE 
    0x9f7: v9f7 = ISZERO v9f5
    0x9f8: v9f8(0xa00) = CONST 
    0x9fb: JUMPI v9f8(0xa00), v9f7

    Begin block 0xa00
    prev=[0x9f4], succ=[0x2894]
    =================================
    0xa02: va02(0xa09) = CONST 
    0xa05: va05(0x2894) = CONST 
    0xa08: JUMP va05(0x2894)

    Begin block 0x2894
    prev=[0xa00], succ=[0xa09]
    =================================
    0x2895: v2895(0x18) = CONST 
    0x2897: v2897 = SLOAD v2895(0x18)
    0x2899: JUMP va02(0xa09)

    Begin block 0xa09
    prev=[0x2894], succ=[]
    =================================
    0xa0a: va0a(0x40) = CONST 
    0xa0c: va0c = MLOAD va0a(0x40)
    0xa10: MSTORE va0c, v2897
    0xa11: va11(0x20) = CONST 
    0xa13: va13 = ADD va11(0x20), va0c
    0xa17: va17(0x40) = CONST 
    0xa19: va19 = MLOAD va17(0x40)
    0xa1c: va1c = SUB va13, va19
    0xa1e: RETURN va19, va1c

    Begin block 0x9fc
    prev=[0x9f4], succ=[]
    =================================
    0x9fc: v9fc(0x0) = CONST 
    0x9ff: REVERT v9fc(0x0), v9fc(0x0)

}

function advisorVestingTime()() public {
    Begin block 0xa1f
    prev=[], succ=[0xa27, 0xa2b]
    =================================
    0xa20: va20 = CALLVALUE 
    0xa22: va22 = ISZERO va20
    0xa23: va23(0xa2b) = CONST 
    0xa26: JUMPI va23(0xa2b), va22

    Begin block 0xa27
    prev=[0xa1f], succ=[]
    =================================
    0xa27: va27(0x0) = CONST 
    0xa2a: REVERT va27(0x0), va27(0x0)

    Begin block 0xa2b
    prev=[0xa1f], succ=[0x289a]
    =================================
    0xa2d: va2d(0xa34) = CONST 
    0xa30: va30(0x289a) = CONST 
    0xa33: JUMP va30(0x289a)

    Begin block 0x289a
    prev=[0xa2b], succ=[0xa34]
    =================================
    0x289b: v289b(0x4) = CONST 
    0x289e: JUMP va2d(0xa34)

    Begin block 0xa34
    prev=[0x289a], succ=[]
    =================================
    0xa35: va35(0x40) = CONST 
    0xa37: va37 = MLOAD va35(0x40)
    0xa3b: MSTORE va37, v289b(0x4)
    0xa3c: va3c(0x20) = CONST 
    0xa3e: va3e = ADD va3c(0x20), va37
    0xa42: va42(0x40) = CONST 
    0xa44: va44 = MLOAD va42(0x40)
    0xa47: va47 = SUB va3e, va44
    0xa49: RETURN va44, va47

}

function transferIssuer(address)() public {
    Begin block 0xa4a
    prev=[], succ=[0xa52, 0xa56]
    =================================
    0xa4b: va4b = CALLVALUE 
    0xa4d: va4d = ISZERO va4b
    0xa4e: va4e(0xa56) = CONST 
    0xa51: JUMPI va4e(0xa56), va4d

    Begin block 0xa52
    prev=[0xa4a], succ=[]
    =================================
    0xa52: va52(0x0) = CONST 
    0xa55: REVERT va52(0x0), va52(0x0)

    Begin block 0xa56
    prev=[0xa4a], succ=[0xa69, 0xa6d]
    =================================
    0xa58: va58(0xa99) = CONST 
    0xa5b: va5b(0x4) = CONST 
    0xa5e: va5e = CALLDATASIZE 
    0xa5f: va5f = SUB va5e, va5b(0x4)
    0xa60: va60(0x20) = CONST 
    0xa63: va63 = LT va5f, va60(0x20)
    0xa64: va64 = ISZERO va63
    0xa65: va65(0xa6d) = CONST 
    0xa68: JUMPI va65(0xa6d), va64

    Begin block 0xa69
    prev=[0xa56], succ=[]
    =================================
    0xa69: va69(0x0) = CONST 
    0xa6c: REVERT va69(0x0), va69(0x0)

    Begin block 0xa6d
    prev=[0xa56], succ=[0x289f]
    =================================
    0xa6f: va6f = ADD va5b(0x4), va5f
    0xa73: va73 = CALLDATALOAD va5b(0x4)
    0xa74: va74(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xa89: va89 = AND va74(0xffffffffffffffffffffffffffffffffffffffff), va73
    0xa8b: va8b(0x20) = CONST 
    0xa8d: va8d = ADD va8b(0x20), va5b(0x4)
    0xa95: va95(0x289f) = CONST 
    0xa98: JUMP va95(0x289f)

    Begin block 0x289f
    prev=[0xa6d], succ=[0x28f6, 0x28fa]
    =================================
    0x28a0: v28a0(0x0) = CONST 
    0x28a4: v28a4 = SLOAD v28a0(0x0)
    0x28a6: v28a6(0x100) = CONST 
    0x28a9: v28a9(0x1) = EXP v28a6(0x100), v28a0(0x0)
    0x28ab: v28ab = DIV v28a4, v28a9(0x1)
    0x28ac: v28ac(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28c1: v28c1 = AND v28ac(0xffffffffffffffffffffffffffffffffffffffff), v28ab
    0x28c2: v28c2(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28d7: v28d7 = AND v28c2(0xffffffffffffffffffffffffffffffffffffffff), v28c1
    0x28d8: v28d8 = CALLER 
    0x28d9: v28d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x28ee: v28ee = AND v28d9(0xffffffffffffffffffffffffffffffffffffffff), v28d8
    0x28ef: v28ef = EQ v28ee, v28d7
    0x28f0: v28f0 = ISZERO v28ef
    0x28f1: v28f1 = ISZERO v28f0
    0x28f2: v28f2(0x28fa) = CONST 
    0x28f5: JUMPI v28f2(0x28fa), v28f1

    Begin block 0x28f6
    prev=[0x289f], succ=[]
    =================================
    0x28f6: v28f6(0x0) = CONST 
    0x28f9: REVERT v28f6(0x0), v28f6(0x0)

    Begin block 0x28fa
    prev=[0x289f], succ=[0x2952, 0x2956]
    =================================
    0x28fb: v28fb(0x0) = CONST 
    0x28ff: v28ff = SLOAD v28fb(0x0)
    0x2901: v2901(0x100) = CONST 
    0x2904: v2904(0x1) = EXP v2901(0x100), v28fb(0x0)
    0x2906: v2906 = DIV v28ff, v2904(0x1)
    0x2907: v2907(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x291c: v291c = AND v2907(0xffffffffffffffffffffffffffffffffffffffff), v2906
    0x291d: v291d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2932: v2932 = AND v291d(0xffffffffffffffffffffffffffffffffffffffff), v291c
    0x2934: v2934(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2949: v2949 = AND v2934(0xffffffffffffffffffffffffffffffffffffffff), va89
    0x294a: v294a = EQ v2949, v2932
    0x294b: v294b = ISZERO v294a
    0x294c: v294c = ISZERO v294b
    0x294d: v294d = ISZERO v294c
    0x294e: v294e(0x2956) = CONST 
    0x2951: JUMPI v294e(0x2956), v294d

    Begin block 0x2952
    prev=[0x28fa], succ=[]
    =================================
    0x2952: v2952(0x0) = CONST 
    0x2955: REVERT v2952(0x0), v2952(0x0)

    Begin block 0x2956
    prev=[0x28fa], succ=[0x29af, 0x29b3]
    =================================
    0x2957: v2957(0x1) = CONST 
    0x2959: v2959(0x0) = CONST 
    0x295c: v295c = SLOAD v2957(0x1)
    0x295e: v295e(0x100) = CONST 
    0x2961: v2961(0x1) = EXP v295e(0x100), v2959(0x0)
    0x2963: v2963 = DIV v295c, v2961(0x1)
    0x2964: v2964(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2979: v2979 = AND v2964(0xffffffffffffffffffffffffffffffffffffffff), v2963
    0x297a: v297a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x298f: v298f = AND v297a(0xffffffffffffffffffffffffffffffffffffffff), v2979
    0x2991: v2991(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29a6: v29a6 = AND v2991(0xffffffffffffffffffffffffffffffffffffffff), va89
    0x29a7: v29a7 = EQ v29a6, v298f
    0x29a8: v29a8 = ISZERO v29a7
    0x29a9: v29a9 = ISZERO v29a8
    0x29aa: v29aa = ISZERO v29a9
    0x29ab: v29ab(0x29b3) = CONST 
    0x29ae: JUMPI v29ab(0x29b3), v29aa

    Begin block 0x29af
    prev=[0x2956], succ=[]
    =================================
    0x29af: v29af(0x0) = CONST 
    0x29b2: REVERT v29af(0x0), v29af(0x0)

    Begin block 0x29b3
    prev=[0x2956], succ=[0x2a0c, 0x2a10]
    =================================
    0x29b4: v29b4(0x2) = CONST 
    0x29b6: v29b6(0x0) = CONST 
    0x29b9: v29b9 = SLOAD v29b4(0x2)
    0x29bb: v29bb(0x100) = CONST 
    0x29be: v29be(0x1) = EXP v29bb(0x100), v29b6(0x0)
    0x29c0: v29c0 = DIV v29b9, v29be(0x1)
    0x29c1: v29c1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29d6: v29d6 = AND v29c1(0xffffffffffffffffffffffffffffffffffffffff), v29c0
    0x29d7: v29d7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x29ec: v29ec = AND v29d7(0xffffffffffffffffffffffffffffffffffffffff), v29d6
    0x29ee: v29ee(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a03: v2a03 = AND v29ee(0xffffffffffffffffffffffffffffffffffffffff), va89
    0x2a04: v2a04 = EQ v2a03, v29ec
    0x2a05: v2a05 = ISZERO v2a04
    0x2a06: v2a06 = ISZERO v2a05
    0x2a07: v2a07 = ISZERO v2a06
    0x2a08: v2a08(0x2a10) = CONST 
    0x2a0b: JUMPI v2a08(0x2a10), v2a07

    Begin block 0x2a0c
    prev=[0x29b3], succ=[]
    =================================
    0x2a0c: v2a0c(0x0) = CONST 
    0x2a0f: REVERT v2a0c(0x0), v2a0c(0x0)

    Begin block 0x2a10
    prev=[0x29b3], succ=[0x2a48, 0x2a4c]
    =================================
    0x2a11: v2a11(0x0) = CONST 
    0x2a13: v2a13(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a28: v2a28(0x0) = AND v2a13(0xffffffffffffffffffffffffffffffffffffffff), v2a11(0x0)
    0x2a2a: v2a2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a3f: v2a3f = AND v2a2a(0xffffffffffffffffffffffffffffffffffffffff), va89
    0x2a40: v2a40 = EQ v2a3f, v2a28(0x0)
    0x2a41: v2a41 = ISZERO v2a40
    0x2a42: v2a42 = ISZERO v2a41
    0x2a43: v2a43 = ISZERO v2a42
    0x2a44: v2a44(0x2a4c) = CONST 
    0x2a47: JUMPI v2a44(0x2a4c), v2a43

    Begin block 0x2a48
    prev=[0x2a10], succ=[]
    =================================
    0x2a48: v2a48(0x0) = CONST 
    0x2a4b: REVERT v2a48(0x0), v2a48(0x0)

    Begin block 0x2a4c
    prev=[0x2a10], succ=[0xa99]
    =================================
    0x2a4d: v2a4d(0x0) = CONST 
    0x2a4f: v2a4f(0x1) = CONST 
    0x2a51: v2a51(0x0) = CONST 
    0x2a54: v2a54 = SLOAD v2a4f(0x1)
    0x2a56: v2a56(0x100) = CONST 
    0x2a59: v2a59(0x1) = EXP v2a56(0x100), v2a51(0x0)
    0x2a5b: v2a5b = DIV v2a54, v2a59(0x1)
    0x2a5c: v2a5c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a71: v2a71 = AND v2a5c(0xffffffffffffffffffffffffffffffffffffffff), v2a5b
    0x2a75: v2a75(0x1) = CONST 
    0x2a77: v2a77(0x0) = CONST 
    0x2a79: v2a79(0x100) = CONST 
    0x2a7c: v2a7c(0x1) = EXP v2a79(0x100), v2a77(0x0)
    0x2a7e: v2a7e = SLOAD v2a75(0x1)
    0x2a80: v2a80(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2a95: v2a95(0xffffffffffffffffffffffffffffffffffffffff) = MUL v2a80(0xffffffffffffffffffffffffffffffffffffffff), v2a7c(0x1)
    0x2a96: v2a96(0xffffffffffffffffffffffff0000000000000000000000000000000000000000) = NOT v2a95(0xffffffffffffffffffffffffffffffffffffffff)
    0x2a97: v2a97 = AND v2a96(0xffffffffffffffffffffffff0000000000000000000000000000000000000000), v2a7e
    0x2a9a: v2a9a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2aaf: v2aaf = AND v2a9a(0xffffffffffffffffffffffffffffffffffffffff), va89
    0x2ab0: v2ab0 = MUL v2aaf, v2a7c(0x1)
    0x2ab1: v2ab1 = OR v2ab0, v2a97
    0x2ab3: SSTORE v2a75(0x1), v2ab1
    0x2ab6: v2ab6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2acb: v2acb = AND v2ab6(0xffffffffffffffffffffffffffffffffffffffff), va89
    0x2acd: v2acd(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ae2: v2ae2 = AND v2acd(0xffffffffffffffffffffffffffffffffffffffff), v2a71
    0x2ae3: v2ae3(0xf18be32d78988153f69d349f80001a89d9175432388626758c5a19110f5de92a) = CONST 
    0x2b04: v2b04(0x40) = CONST 
    0x2b06: v2b06 = MLOAD v2b04(0x40)
    0x2b07: v2b07(0x40) = CONST 
    0x2b09: v2b09 = MLOAD v2b07(0x40)
    0x2b0c: v2b0c = SUB v2b06, v2b09
    0x2b0e: LOG3 v2b09, v2b0c, v2ae3(0xf18be32d78988153f69d349f80001a89d9175432388626758c5a19110f5de92a), v2ae2, v2acb
    0x2b11: JUMP va58(0xa99)

    Begin block 0xa99
    prev=[0x2a4c], succ=[]
    =================================
    0xa9a: STOP 

}

function privateFirstWallet(address)() public {
    Begin block 0xa9b
    prev=[], succ=[0xaa3, 0xaa7]
    =================================
    0xa9c: va9c = CALLVALUE 
    0xa9e: va9e = ISZERO va9c
    0xa9f: va9f(0xaa7) = CONST 
    0xaa2: JUMPI va9f(0xaa7), va9e

    Begin block 0xaa3
    prev=[0xa9b], succ=[]
    =================================
    0xaa3: vaa3(0x0) = CONST 
    0xaa6: REVERT vaa3(0x0), vaa3(0x0)

    Begin block 0xaa7
    prev=[0xa9b], succ=[0xaba, 0xabe]
    =================================
    0xaa9: vaa9(0xaea) = CONST 
    0xaac: vaac(0x4) = CONST 
    0xaaf: vaaf = CALLDATASIZE 
    0xab0: vab0 = SUB vaaf, vaac(0x4)
    0xab1: vab1(0x20) = CONST 
    0xab4: vab4 = LT vab0, vab1(0x20)
    0xab5: vab5 = ISZERO vab4
    0xab6: vab6(0xabe) = CONST 
    0xab9: JUMPI vab6(0xabe), vab5

    Begin block 0xaba
    prev=[0xaa7], succ=[]
    =================================
    0xaba: vaba(0x0) = CONST 
    0xabd: REVERT vaba(0x0), vaba(0x0)

    Begin block 0xabe
    prev=[0xaa7], succ=[0x2b12]
    =================================
    0xac0: vac0 = ADD vaac(0x4), vab0
    0xac4: vac4 = CALLDATALOAD vaac(0x4)
    0xac5: vac5(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xada: vada = AND vac5(0xffffffffffffffffffffffffffffffffffffffff), vac4
    0xadc: vadc(0x20) = CONST 
    0xade: vade = ADD vadc(0x20), vaac(0x4)
    0xae6: vae6(0x2b12) = CONST 
    0xae9: JUMP vae6(0x2b12)

    Begin block 0x2b12
    prev=[0xabe], succ=[0xaea]
    =================================
    0x2b13: v2b13(0x13) = CONST 
    0x2b15: v2b15(0x20) = CONST 
    0x2b17: MSTORE v2b15(0x20), v2b13(0x13)
    0x2b19: v2b19(0x0) = CONST 
    0x2b1b: MSTORE v2b19(0x0), vada
    0x2b1c: v2b1c(0x40) = CONST 
    0x2b1e: v2b1e(0x0) = CONST 
    0x2b20: v2b20 = SHA3 v2b1e(0x0), v2b1c(0x40)
    0x2b21: v2b21(0x0) = CONST 
    0x2b27: v2b27 = SLOAD v2b20
    0x2b29: JUMP vaa9(0xaea)

    Begin block 0xaea
    prev=[0x2b12], succ=[]
    =================================
    0xaeb: vaeb(0x40) = CONST 
    0xaed: vaed = MLOAD vaeb(0x40)
    0xaf1: MSTORE vaed, v2b27
    0xaf2: vaf2(0x20) = CONST 
    0xaf4: vaf4 = ADD vaf2(0x20), vaed
    0xaf8: vaf8(0x40) = CONST 
    0xafa: vafa = MLOAD vaf8(0x40)
    0xafd: vafd = SUB vaf4, vafa
    0xaff: RETURN vafa, vafd

}

function balanceOf(address)() public {
    Begin block 0xb00
    prev=[], succ=[0xb08, 0xb0c]
    =================================
    0xb01: vb01 = CALLVALUE 
    0xb03: vb03 = ISZERO vb01
    0xb04: vb04(0xb0c) = CONST 
    0xb07: JUMPI vb04(0xb0c), vb03

    Begin block 0xb08
    prev=[0xb00], succ=[]
    =================================
    0xb08: vb08(0x0) = CONST 
    0xb0b: REVERT vb08(0x0), vb08(0x0)

    Begin block 0xb0c
    prev=[0xb00], succ=[0xb1f, 0xb23]
    =================================
    0xb0e: vb0e(0xb4f) = CONST 
    0xb11: vb11(0x4) = CONST 
    0xb14: vb14 = CALLDATASIZE 
    0xb15: vb15 = SUB vb14, vb11(0x4)
    0xb16: vb16(0x20) = CONST 
    0xb19: vb19 = LT vb15, vb16(0x20)
    0xb1a: vb1a = ISZERO vb19
    0xb1b: vb1b(0xb23) = CONST 
    0xb1e: JUMPI vb1b(0xb23), vb1a

    Begin block 0xb1f
    prev=[0xb0c], succ=[]
    =================================
    0xb1f: vb1f(0x0) = CONST 
    0xb22: REVERT vb1f(0x0), vb1f(0x0)

    Begin block 0xb23
    prev=[0xb0c], succ=[0xb4f]
    =================================
    0xb25: vb25 = ADD vb11(0x4), vb15
    0xb29: vb29 = CALLDATALOAD vb11(0x4)
    0xb2a: vb2a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xb3f: vb3f = AND vb2a(0xffffffffffffffffffffffffffffffffffffffff), vb29
    0xb41: vb41(0x20) = CONST 
    0xb43: vb43 = ADD vb41(0x20), vb11(0x4)
    0xb4b: vb4b(0x2b2a) = CONST 
    0xb4e: vb4e_0 = CALLPRIVATE vb4b(0x2b2a), vb3f, vb0e(0xb4f)

    Begin block 0xb4f
    prev=[0xb23], succ=[]
    =================================
    0xb50: vb50(0x40) = CONST 
    0xb52: vb52 = MLOAD vb50(0x40)
    0xb56: MSTORE vb52, vb4e_0
    0xb57: vb57(0x20) = CONST 
    0xb59: vb59 = ADD vb57(0x20), vb52
    0xb5d: vb5d(0x40) = CONST 
    0xb5f: vb5f = MLOAD vb5d(0x40)
    0xb62: vb62 = SUB vb59, vb5f
    0xb64: RETURN vb5f, vb62

}

function burnToken(uint256)() public {
    Begin block 0xb65
    prev=[], succ=[0xb6d, 0xb71]
    =================================
    0xb66: vb66 = CALLVALUE 
    0xb68: vb68 = ISZERO vb66
    0xb69: vb69(0xb71) = CONST 
    0xb6c: JUMPI vb69(0xb71), vb68

    Begin block 0xb6d
    prev=[0xb65], succ=[]
    =================================
    0xb6d: vb6d(0x0) = CONST 
    0xb70: REVERT vb6d(0x0), vb6d(0x0)

    Begin block 0xb71
    prev=[0xb65], succ=[0xb84, 0xb88]
    =================================
    0xb73: vb73(0xb9e) = CONST 
    0xb76: vb76(0x4) = CONST 
    0xb79: vb79 = CALLDATASIZE 
    0xb7a: vb7a = SUB vb79, vb76(0x4)
    0xb7b: vb7b(0x20) = CONST 
    0xb7e: vb7e = LT vb7a, vb7b(0x20)
    0xb7f: vb7f = ISZERO vb7e
    0xb80: vb80(0xb88) = CONST 
    0xb83: JUMPI vb80(0xb88), vb7f

    Begin block 0xb84
    prev=[0xb71], succ=[]
    =================================
    0xb84: vb84(0x0) = CONST 
    0xb87: REVERT vb84(0x0), vb84(0x0)

    Begin block 0xb88
    prev=[0xb71], succ=[0x2c0d]
    =================================
    0xb8a: vb8a = ADD vb76(0x4), vb7a
    0xb8e: vb8e = CALLDATALOAD vb76(0x4)
    0xb90: vb90(0x20) = CONST 
    0xb92: vb92 = ADD vb90(0x20), vb76(0x4)
    0xb9a: vb9a(0x2c0d) = CONST 
    0xb9d: JUMP vb9a(0x2c0d)

    Begin block 0x2c0d
    prev=[0xb88], succ=[0x2c65, 0x2c69]
    =================================
    0x2c0e: v2c0e(0x2) = CONST 
    0x2c10: v2c10(0x0) = CONST 
    0x2c13: v2c13 = SLOAD v2c0e(0x2)
    0x2c15: v2c15(0x100) = CONST 
    0x2c18: v2c18(0x1) = EXP v2c15(0x100), v2c10(0x0)
    0x2c1a: v2c1a = DIV v2c13, v2c18(0x1)
    0x2c1b: v2c1b(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c30: v2c30 = AND v2c1b(0xffffffffffffffffffffffffffffffffffffffff), v2c1a
    0x2c31: v2c31(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c46: v2c46 = AND v2c31(0xffffffffffffffffffffffffffffffffffffffff), v2c30
    0x2c47: v2c47 = CALLER 
    0x2c48: v2c48(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c5d: v2c5d = AND v2c48(0xffffffffffffffffffffffffffffffffffffffff), v2c47
    0x2c5e: v2c5e = EQ v2c5d, v2c46
    0x2c5f: v2c5f = ISZERO v2c5e
    0x2c60: v2c60 = ISZERO v2c5f
    0x2c61: v2c61(0x2c69) = CONST 
    0x2c64: JUMPI v2c61(0x2c69), v2c60

    Begin block 0x2c65
    prev=[0x2c0d], succ=[]
    =================================
    0x2c65: v2c65(0x0) = CONST 
    0x2c68: REVERT v2c65(0x0), v2c65(0x0)

    Begin block 0x2c69
    prev=[0x2c0d], succ=[0x2cc2, 0x2cc6]
    =================================
    0x2c6a: v2c6a(0x0) = CONST 
    0x2c6c: v2c6c(0xde0b6b3a7640000) = CONST 
    0x2c76: v2c76 = MUL vb8e, v2c6c(0xde0b6b3a7640000)
    0x2c7a: v2c7a(0x11) = CONST 
    0x2c7c: v2c7c(0x0) = CONST 
    0x2c7e: v2c7e = CALLER 
    0x2c7f: v2c7f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2c94: v2c94 = AND v2c7f(0xffffffffffffffffffffffffffffffffffffffff), v2c7e
    0x2c95: v2c95(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2caa: v2caa = AND v2c95(0xffffffffffffffffffffffffffffffffffffffff), v2c94
    0x2cac: MSTORE v2c7c(0x0), v2caa
    0x2cad: v2cad(0x20) = CONST 
    0x2caf: v2caf(0x20) = ADD v2cad(0x20), v2c7c(0x0)
    0x2cb2: MSTORE v2caf(0x20), v2c7a(0x11)
    0x2cb3: v2cb3(0x20) = CONST 
    0x2cb5: v2cb5(0x40) = ADD v2cb3(0x20), v2caf(0x20)
    0x2cb6: v2cb6(0x0) = CONST 
    0x2cb8: v2cb8 = SHA3 v2cb6(0x0), v2cb5(0x40)
    0x2cb9: v2cb9 = SLOAD v2cb8
    0x2cba: v2cba = LT v2cb9, v2c76
    0x2cbb: v2cbb = ISZERO v2cba
    0x2cbc: v2cbc = ISZERO v2cbb
    0x2cbd: v2cbd = ISZERO v2cbc
    0x2cbe: v2cbe(0x2cc6) = CONST 
    0x2cc1: JUMPI v2cbe(0x2cc6), v2cbd

    Begin block 0x2cc2
    prev=[0x2c69], succ=[]
    =================================
    0x2cc2: v2cc2(0x0) = CONST 
    0x2cc5: REVERT v2cc2(0x0), v2cc2(0x0)

    Begin block 0x2cc6
    prev=[0x2c69], succ=[0x2d18]
    =================================
    0x2cc7: v2cc7(0x2d18) = CONST 
    0x2ccb: v2ccb(0x11) = CONST 
    0x2ccd: v2ccd(0x0) = CONST 
    0x2ccf: v2ccf = CALLER 
    0x2cd0: v2cd0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2ce5: v2ce5 = AND v2cd0(0xffffffffffffffffffffffffffffffffffffffff), v2ccf
    0x2ce6: v2ce6(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2cfb: v2cfb = AND v2ce6(0xffffffffffffffffffffffffffffffffffffffff), v2ce5
    0x2cfd: MSTORE v2ccd(0x0), v2cfb
    0x2cfe: v2cfe(0x20) = CONST 
    0x2d00: v2d00(0x20) = ADD v2cfe(0x20), v2ccd(0x0)
    0x2d03: MSTORE v2d00(0x20), v2ccb(0x11)
    0x2d04: v2d04(0x20) = CONST 
    0x2d06: v2d06(0x40) = ADD v2d04(0x20), v2d00(0x20)
    0x2d07: v2d07(0x0) = CONST 
    0x2d09: v2d09 = SHA3 v2d07(0x0), v2d06(0x40)
    0x2d0a: v2d0a = SLOAD v2d09
    0x2d0b: v2d0b(0x451f) = CONST 
    0x2d11: v2d11(0xffffffff) = CONST 
    0x2d16: v2d16(0x451f) = AND v2d11(0xffffffff), v2d0b(0x451f)
    0x2d17: v2d17_0 = CALLPRIVATE v2d16(0x451f), v2c76, v2d0a, v2cc7(0x2d18)

    Begin block 0x2d18
    prev=[0x2cc6], succ=[0x2d70]
    =================================
    0x2d19: v2d19(0x11) = CONST 
    0x2d1b: v2d1b(0x0) = CONST 
    0x2d1d: v2d1d = CALLER 
    0x2d1e: v2d1e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d33: v2d33 = AND v2d1e(0xffffffffffffffffffffffffffffffffffffffff), v2d1d
    0x2d34: v2d34(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2d49: v2d49 = AND v2d34(0xffffffffffffffffffffffffffffffffffffffff), v2d33
    0x2d4b: MSTORE v2d1b(0x0), v2d49
    0x2d4c: v2d4c(0x20) = CONST 
    0x2d4e: v2d4e(0x20) = ADD v2d4c(0x20), v2d1b(0x0)
    0x2d51: MSTORE v2d4e(0x20), v2d19(0x11)
    0x2d52: v2d52(0x20) = CONST 
    0x2d54: v2d54(0x40) = ADD v2d52(0x20), v2d4e(0x20)
    0x2d55: v2d55(0x0) = CONST 
    0x2d57: v2d57 = SHA3 v2d55(0x0), v2d54(0x40)
    0x2d5a: SSTORE v2d57, v2d17_0
    0x2d5c: v2d5c(0x2d70) = CONST 
    0x2d60: v2d60(0x10) = CONST 
    0x2d62: v2d62 = SLOAD v2d60(0x10)
    0x2d63: v2d63(0x44ce) = CONST 
    0x2d69: v2d69(0xffffffff) = CONST 
    0x2d6e: v2d6e(0x44ce) = AND v2d69(0xffffffff), v2d63(0x44ce)
    0x2d6f: v2d6f_0 = CALLPRIVATE v2d6e(0x44ce), v2c76, v2d62, v2d5c(0x2d70)

    Begin block 0x2d70
    prev=[0x2d18], succ=[0x2d8b]
    =================================
    0x2d71: v2d71(0x10) = CONST 
    0x2d75: SSTORE v2d71(0x10), v2d6f_0
    0x2d77: v2d77(0x2d8b) = CONST 
    0x2d7b: v2d7b(0x6) = CONST 
    0x2d7d: v2d7d = SLOAD v2d7b(0x6)
    0x2d7e: v2d7e(0x451f) = CONST 
    0x2d84: v2d84(0xffffffff) = CONST 
    0x2d89: v2d89(0x451f) = AND v2d84(0xffffffff), v2d7e(0x451f)
    0x2d8a: v2d8a_0 = CALLPRIVATE v2d89(0x451f), v2c76, v2d7d, v2d77(0x2d8b)

    Begin block 0x2d8b
    prev=[0x2d70], succ=[0xb9e]
    =================================
    0x2d8c: v2d8c(0x6) = CONST 
    0x2d90: SSTORE v2d8c(0x6), v2d8a_0
    0x2d92: v2d92 = CALLER 
    0x2d93: v2d93(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2da8: v2da8 = AND v2d93(0xffffffffffffffffffffffffffffffffffffffff), v2d92
    0x2da9: v2da9(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5) = CONST 
    0x2dcb: v2dcb(0x40) = CONST 
    0x2dcd: v2dcd = MLOAD v2dcb(0x40)
    0x2dd1: MSTORE v2dcd, v2c76
    0x2dd2: v2dd2(0x20) = CONST 
    0x2dd4: v2dd4 = ADD v2dd2(0x20), v2dcd
    0x2dd8: v2dd8(0x40) = CONST 
    0x2dda: v2dda = MLOAD v2dd8(0x40)
    0x2ddd: v2ddd = SUB v2dd4, v2dda
    0x2ddf: LOG2 v2dda, v2ddd, v2da9(0xcc16f5dbb4873280815c1ee09dbd06736cffcc184412cf7a71a0fdb75d397ca5), v2da8
    0x2de2: JUMP vb73(0xb9e)

    Begin block 0xb9e
    prev=[0x2d8b], succ=[]
    =================================
    0xb9f: STOP 

}

function reserveIssue(address,uint256)() public {
    Begin block 0xba0
    prev=[], succ=[0xba8, 0xbac]
    =================================
    0xba1: vba1 = CALLVALUE 
    0xba3: vba3 = ISZERO vba1
    0xba4: vba4(0xbac) = CONST 
    0xba7: JUMPI vba4(0xbac), vba3

    Begin block 0xba8
    prev=[0xba0], succ=[]
    =================================
    0xba8: vba8(0x0) = CONST 
    0xbab: REVERT vba8(0x0), vba8(0x0)

    Begin block 0xbac
    prev=[0xba0], succ=[0xbbf, 0xbc3]
    =================================
    0xbae: vbae(0xbf9) = CONST 
    0xbb1: vbb1(0x4) = CONST 
    0xbb4: vbb4 = CALLDATASIZE 
    0xbb5: vbb5 = SUB vbb4, vbb1(0x4)
    0xbb6: vbb6(0x40) = CONST 
    0xbb9: vbb9 = LT vbb5, vbb6(0x40)
    0xbba: vbba = ISZERO vbb9
    0xbbb: vbbb(0xbc3) = CONST 
    0xbbe: JUMPI vbbb(0xbc3), vbba

    Begin block 0xbbf
    prev=[0xbac], succ=[]
    =================================
    0xbbf: vbbf(0x0) = CONST 
    0xbc2: REVERT vbbf(0x0), vbbf(0x0)

    Begin block 0xbc3
    prev=[0xbac], succ=[0x2de3]
    =================================
    0xbc5: vbc5 = ADD vbb1(0x4), vbb5
    0xbc9: vbc9 = CALLDATALOAD vbb1(0x4)
    0xbca: vbca(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xbdf: vbdf = AND vbca(0xffffffffffffffffffffffffffffffffffffffff), vbc9
    0xbe1: vbe1(0x20) = CONST 
    0xbe3: vbe3 = ADD vbe1(0x20), vbb1(0x4)
    0xbe9: vbe9 = CALLDATALOAD vbe3
    0xbeb: vbeb(0x20) = CONST 
    0xbed: vbed = ADD vbeb(0x20), vbe3
    0xbf5: vbf5(0x2de3) = CONST 
    0xbf8: JUMP vbf5(0x2de3)

    Begin block 0x2de3
    prev=[0xbc3], succ=[0x2e3b, 0x2e3f]
    =================================
    0x2de4: v2de4(0x1) = CONST 
    0x2de6: v2de6(0x0) = CONST 
    0x2de9: v2de9 = SLOAD v2de4(0x1)
    0x2deb: v2deb(0x100) = CONST 
    0x2dee: v2dee(0x1) = EXP v2deb(0x100), v2de6(0x0)
    0x2df0: v2df0 = DIV v2de9, v2dee(0x1)
    0x2df1: v2df1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e06: v2e06 = AND v2df1(0xffffffffffffffffffffffffffffffffffffffff), v2df0
    0x2e07: v2e07(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e1c: v2e1c = AND v2e07(0xffffffffffffffffffffffffffffffffffffffff), v2e06
    0x2e1d: v2e1d = CALLER 
    0x2e1e: v2e1e(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e33: v2e33 = AND v2e1e(0xffffffffffffffffffffffffffffffffffffffff), v2e1d
    0x2e34: v2e34 = EQ v2e33, v2e1c
    0x2e35: v2e35 = ISZERO v2e34
    0x2e36: v2e36 = ISZERO v2e35
    0x2e37: v2e37(0x2e3f) = CONST 
    0x2e3a: JUMPI v2e37(0x2e3f), v2e36

    Begin block 0x2e3b
    prev=[0x2de3], succ=[]
    =================================
    0x2e3b: v2e3b(0x0) = CONST 
    0x2e3e: REVERT v2e3b(0x0), v2e3b(0x0)

    Begin block 0x2e3f
    prev=[0x2de3], succ=[0x2e63]
    =================================
    0x2e40: v2e40(0x0) = CONST 
    0x2e42: v2e42(0xde0b6b3a7640000) = CONST 
    0x2e4c: v2e4c = MUL vbe9, v2e42(0xde0b6b3a7640000)
    0x2e4f: v2e4f(0x2e63) = CONST 
    0x2e53: v2e53(0xe) = CONST 
    0x2e55: v2e55 = SLOAD v2e53(0xe)
    0x2e56: v2e56(0x44ce) = CONST 
    0x2e5c: v2e5c(0xffffffff) = CONST 
    0x2e61: v2e61(0x44ce) = AND v2e5c(0xffffffff), v2e56(0x44ce)
    0x2e62: v2e62_0 = CALLPRIVATE v2e61(0x44ce), v2e4c, v2e55, v2e4f(0x2e63)

    Begin block 0x2e63
    prev=[0x2e3f], succ=[0x2e7b, 0x2e7f]
    =================================
    0x2e64: v2e64(0xde0b6b3a7640000) = CONST 
    0x2e6d: v2e6d(0xa77d3280) = CONST 
    0x2e72: v2e72(0x91460a53bf568593a000000) = MUL v2e6d(0xa77d3280), v2e64(0xde0b6b3a7640000)
    0x2e73: v2e73 = LT v2e72(0x91460a53bf568593a000000), v2e62_0
    0x2e74: v2e74 = ISZERO v2e73
    0x2e75: v2e75 = ISZERO v2e74
    0x2e76: v2e76 = ISZERO v2e75
    0x2e77: v2e77(0x2e7f) = CONST 
    0x2e7a: JUMPI v2e77(0x2e7f), v2e76

    Begin block 0x2e7b
    prev=[0x2e63], succ=[]
    =================================
    0x2e7b: v2e7b(0x0) = CONST 
    0x2e7e: REVERT v2e7b(0x0), v2e7b(0x0)

    Begin block 0x2e7f
    prev=[0x2e63], succ=[0x2ed1]
    =================================
    0x2e80: v2e80(0x2ed1) = CONST 
    0x2e84: v2e84(0x11) = CONST 
    0x2e86: v2e86(0x0) = CONST 
    0x2e89: v2e89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2e9e: v2e9e = AND v2e89(0xffffffffffffffffffffffffffffffffffffffff), vbdf
    0x2e9f: v2e9f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2eb4: v2eb4 = AND v2e9f(0xffffffffffffffffffffffffffffffffffffffff), v2e9e
    0x2eb6: MSTORE v2e86(0x0), v2eb4
    0x2eb7: v2eb7(0x20) = CONST 
    0x2eb9: v2eb9(0x20) = ADD v2eb7(0x20), v2e86(0x0)
    0x2ebc: MSTORE v2eb9(0x20), v2e84(0x11)
    0x2ebd: v2ebd(0x20) = CONST 
    0x2ebf: v2ebf(0x40) = ADD v2ebd(0x20), v2eb9(0x20)
    0x2ec0: v2ec0(0x0) = CONST 
    0x2ec2: v2ec2 = SHA3 v2ec0(0x0), v2ebf(0x40)
    0x2ec3: v2ec3 = SLOAD v2ec2
    0x2ec4: v2ec4(0x44ce) = CONST 
    0x2eca: v2eca(0xffffffff) = CONST 
    0x2ecf: v2ecf(0x44ce) = AND v2eca(0xffffffff), v2ec4(0x44ce)
    0x2ed0: v2ed0_0 = CALLPRIVATE v2ecf(0x44ce), v2e4c, v2ec3, v2e80(0x2ed1)

    Begin block 0x2ed1
    prev=[0x2e7f], succ=[0x2f29]
    =================================
    0x2ed2: v2ed2(0x11) = CONST 
    0x2ed4: v2ed4(0x0) = CONST 
    0x2ed7: v2ed7(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2eec: v2eec = AND v2ed7(0xffffffffffffffffffffffffffffffffffffffff), vbdf
    0x2eed: v2eed(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f02: v2f02 = AND v2eed(0xffffffffffffffffffffffffffffffffffffffff), v2eec
    0x2f04: MSTORE v2ed4(0x0), v2f02
    0x2f05: v2f05(0x20) = CONST 
    0x2f07: v2f07(0x20) = ADD v2f05(0x20), v2ed4(0x0)
    0x2f0a: MSTORE v2f07(0x20), v2ed2(0x11)
    0x2f0b: v2f0b(0x20) = CONST 
    0x2f0d: v2f0d(0x40) = ADD v2f0b(0x20), v2f07(0x20)
    0x2f0e: v2f0e(0x0) = CONST 
    0x2f10: v2f10 = SHA3 v2f0e(0x0), v2f0d(0x40)
    0x2f13: SSTORE v2f10, v2ed0_0
    0x2f15: v2f15(0x2f29) = CONST 
    0x2f19: v2f19(0x6) = CONST 
    0x2f1b: v2f1b = SLOAD v2f19(0x6)
    0x2f1c: v2f1c(0x44ce) = CONST 
    0x2f22: v2f22(0xffffffff) = CONST 
    0x2f27: v2f27(0x44ce) = AND v2f22(0xffffffff), v2f1c(0x44ce)
    0x2f28: v2f28_0 = CALLPRIVATE v2f27(0x44ce), v2e4c, v2f1b, v2f15(0x2f29)

    Begin block 0x2f29
    prev=[0x2ed1], succ=[0x2f44]
    =================================
    0x2f2a: v2f2a(0x6) = CONST 
    0x2f2e: SSTORE v2f2a(0x6), v2f28_0
    0x2f30: v2f30(0x2f44) = CONST 
    0x2f34: v2f34(0xe) = CONST 
    0x2f36: v2f36 = SLOAD v2f34(0xe)
    0x2f37: v2f37(0x44ce) = CONST 
    0x2f3d: v2f3d(0xffffffff) = CONST 
    0x2f42: v2f42(0x44ce) = AND v2f3d(0xffffffff), v2f37(0x44ce)
    0x2f43: v2f43_0 = CALLPRIVATE v2f42(0x44ce), v2e4c, v2f36, v2f30(0x2f44)

    Begin block 0x2f44
    prev=[0x2f29], succ=[0xbf9]
    =================================
    0x2f45: v2f45(0xe) = CONST 
    0x2f49: SSTORE v2f45(0xe), v2f43_0
    0x2f4c: v2f4c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2f61: v2f61 = AND v2f4c(0xffffffffffffffffffffffffffffffffffffffff), vbdf
    0x2f62: v2f62(0x73e5488a9a164a48f73cbb1c7845edc0ff8439459e1e92a7bfee2da0e4b5194e) = CONST 
    0x2f84: v2f84(0x40) = CONST 
    0x2f86: v2f86 = MLOAD v2f84(0x40)
    0x2f8a: MSTORE v2f86, v2e4c
    0x2f8b: v2f8b(0x20) = CONST 
    0x2f8d: v2f8d = ADD v2f8b(0x20), v2f86
    0x2f91: v2f91(0x40) = CONST 
    0x2f93: v2f93 = MLOAD v2f91(0x40)
    0x2f96: v2f96 = SUB v2f8d, v2f93
    0x2f98: LOG2 v2f93, v2f96, v2f62(0x73e5488a9a164a48f73cbb1c7845edc0ff8439459e1e92a7bfee2da0e4b5194e), v2f61
    0x2f9c: JUMP vbae(0xbf9)

    Begin block 0xbf9
    prev=[0x2f44], succ=[]
    =================================
    0xbfa: STOP 

}

function rndIssue(address,uint256)() public {
    Begin block 0xbfb
    prev=[], succ=[0xc03, 0xc07]
    =================================
    0xbfc: vbfc = CALLVALUE 
    0xbfe: vbfe = ISZERO vbfc
    0xbff: vbff(0xc07) = CONST 
    0xc02: JUMPI vbff(0xc07), vbfe

    Begin block 0xc03
    prev=[0xbfb], succ=[]
    =================================
    0xc03: vc03(0x0) = CONST 
    0xc06: REVERT vc03(0x0), vc03(0x0)

    Begin block 0xc07
    prev=[0xbfb], succ=[0xc1a, 0xc1e]
    =================================
    0xc09: vc09(0xc54) = CONST 
    0xc0c: vc0c(0x4) = CONST 
    0xc0f: vc0f = CALLDATASIZE 
    0xc10: vc10 = SUB vc0f, vc0c(0x4)
    0xc11: vc11(0x40) = CONST 
    0xc14: vc14 = LT vc10, vc11(0x40)
    0xc15: vc15 = ISZERO vc14
    0xc16: vc16(0xc1e) = CONST 
    0xc19: JUMPI vc16(0xc1e), vc15

    Begin block 0xc1a
    prev=[0xc07], succ=[]
    =================================
    0xc1a: vc1a(0x0) = CONST 
    0xc1d: REVERT vc1a(0x0), vc1a(0x0)

    Begin block 0xc1e
    prev=[0xc07], succ=[0x2f9d]
    =================================
    0xc20: vc20 = ADD vc0c(0x4), vc10
    0xc24: vc24 = CALLDATALOAD vc0c(0x4)
    0xc25: vc25(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xc3a: vc3a = AND vc25(0xffffffffffffffffffffffffffffffffffffffff), vc24
    0xc3c: vc3c(0x20) = CONST 
    0xc3e: vc3e = ADD vc3c(0x20), vc0c(0x4)
    0xc44: vc44 = CALLDATALOAD vc3e
    0xc46: vc46(0x20) = CONST 
    0xc48: vc48 = ADD vc46(0x20), vc3e
    0xc50: vc50(0x2f9d) = CONST 
    0xc53: JUMP vc50(0x2f9d)

    Begin block 0x2f9d
    prev=[0xc1e], succ=[0x2ff5, 0x2ff9]
    =================================
    0x2f9e: v2f9e(0x1) = CONST 
    0x2fa0: v2fa0(0x0) = CONST 
    0x2fa3: v2fa3 = SLOAD v2f9e(0x1)
    0x2fa5: v2fa5(0x100) = CONST 
    0x2fa8: v2fa8(0x1) = EXP v2fa5(0x100), v2fa0(0x0)
    0x2faa: v2faa = DIV v2fa3, v2fa8(0x1)
    0x2fab: v2fab(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fc0: v2fc0 = AND v2fab(0xffffffffffffffffffffffffffffffffffffffff), v2faa
    0x2fc1: v2fc1(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fd6: v2fd6 = AND v2fc1(0xffffffffffffffffffffffffffffffffffffffff), v2fc0
    0x2fd7: v2fd7 = CALLER 
    0x2fd8: v2fd8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x2fed: v2fed = AND v2fd8(0xffffffffffffffffffffffffffffffffffffffff), v2fd7
    0x2fee: v2fee = EQ v2fed, v2fd6
    0x2fef: v2fef = ISZERO v2fee
    0x2ff0: v2ff0 = ISZERO v2fef
    0x2ff1: v2ff1(0x2ff9) = CONST 
    0x2ff4: JUMPI v2ff1(0x2ff9), v2ff0

    Begin block 0x2ff5
    prev=[0x2f9d], succ=[]
    =================================
    0x2ff5: v2ff5(0x0) = CONST 
    0x2ff8: REVERT v2ff5(0x0), v2ff5(0x0)

    Begin block 0x2ff9
    prev=[0x2f9d], succ=[0x301d]
    =================================
    0x2ffa: v2ffa(0x0) = CONST 
    0x2ffc: v2ffc(0xde0b6b3a7640000) = CONST 
    0x3006: v3006 = MUL vc44, v2ffc(0xde0b6b3a7640000)
    0x3009: v3009(0x301d) = CONST 
    0x300d: v300d(0xc) = CONST 
    0x300f: v300f = SLOAD v300d(0xc)
    0x3010: v3010(0x44ce) = CONST 
    0x3016: v3016(0xffffffff) = CONST 
    0x301b: v301b(0x44ce) = AND v3016(0xffffffff), v3010(0x44ce)
    0x301c: v301c_0 = CALLPRIVATE v301b(0x44ce), v3006, v300f, v3009(0x301d)

    Begin block 0x301d
    prev=[0x2ff9], succ=[0x3036, 0x303a]
    =================================
    0x301e: v301e(0xde0b6b3a7640000) = CONST 
    0x3027: v3027(0x1f6779780) = CONST 
    0x302d: v302d(0x1b3d21efb3e0390bae000000) = MUL v3027(0x1f6779780), v301e(0xde0b6b3a7640000)
    0x302e: v302e = LT v302d(0x1b3d21efb3e0390bae000000), v301c_0
    0x302f: v302f = ISZERO v302e
    0x3030: v3030 = ISZERO v302f
    0x3031: v3031 = ISZERO v3030
    0x3032: v3032(0x303a) = CONST 
    0x3035: JUMPI v3032(0x303a), v3031

    Begin block 0x3036
    prev=[0x301d], succ=[]
    =================================
    0x3036: v3036(0x0) = CONST 
    0x3039: REVERT v3036(0x0), v3036(0x0)

    Begin block 0x303a
    prev=[0x301d], succ=[0x308c]
    =================================
    0x303b: v303b(0x308c) = CONST 
    0x303f: v303f(0x11) = CONST 
    0x3041: v3041(0x0) = CONST 
    0x3044: v3044(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3059: v3059 = AND v3044(0xffffffffffffffffffffffffffffffffffffffff), vc3a
    0x305a: v305a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x306f: v306f = AND v305a(0xffffffffffffffffffffffffffffffffffffffff), v3059
    0x3071: MSTORE v3041(0x0), v306f
    0x3072: v3072(0x20) = CONST 
    0x3074: v3074(0x20) = ADD v3072(0x20), v3041(0x0)
    0x3077: MSTORE v3074(0x20), v303f(0x11)
    0x3078: v3078(0x20) = CONST 
    0x307a: v307a(0x40) = ADD v3078(0x20), v3074(0x20)
    0x307b: v307b(0x0) = CONST 
    0x307d: v307d = SHA3 v307b(0x0), v307a(0x40)
    0x307e: v307e = SLOAD v307d
    0x307f: v307f(0x44ce) = CONST 
    0x3085: v3085(0xffffffff) = CONST 
    0x308a: v308a(0x44ce) = AND v3085(0xffffffff), v307f(0x44ce)
    0x308b: v308b_0 = CALLPRIVATE v308a(0x44ce), v3006, v307e, v303b(0x308c)

    Begin block 0x308c
    prev=[0x303a], succ=[0x30e4]
    =================================
    0x308d: v308d(0x11) = CONST 
    0x308f: v308f(0x0) = CONST 
    0x3092: v3092(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30a7: v30a7 = AND v3092(0xffffffffffffffffffffffffffffffffffffffff), vc3a
    0x30a8: v30a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x30bd: v30bd = AND v30a8(0xffffffffffffffffffffffffffffffffffffffff), v30a7
    0x30bf: MSTORE v308f(0x0), v30bd
    0x30c0: v30c0(0x20) = CONST 
    0x30c2: v30c2(0x20) = ADD v30c0(0x20), v308f(0x0)
    0x30c5: MSTORE v30c2(0x20), v308d(0x11)
    0x30c6: v30c6(0x20) = CONST 
    0x30c8: v30c8(0x40) = ADD v30c6(0x20), v30c2(0x20)
    0x30c9: v30c9(0x0) = CONST 
    0x30cb: v30cb = SHA3 v30c9(0x0), v30c8(0x40)
    0x30ce: SSTORE v30cb, v308b_0
    0x30d0: v30d0(0x30e4) = CONST 
    0x30d4: v30d4(0x6) = CONST 
    0x30d6: v30d6 = SLOAD v30d4(0x6)
    0x30d7: v30d7(0x44ce) = CONST 
    0x30dd: v30dd(0xffffffff) = CONST 
    0x30e2: v30e2(0x44ce) = AND v30dd(0xffffffff), v30d7(0x44ce)
    0x30e3: v30e3_0 = CALLPRIVATE v30e2(0x44ce), v3006, v30d6, v30d0(0x30e4)

    Begin block 0x30e4
    prev=[0x308c], succ=[0x30ff]
    =================================
    0x30e5: v30e5(0x6) = CONST 
    0x30e9: SSTORE v30e5(0x6), v30e3_0
    0x30eb: v30eb(0x30ff) = CONST 
    0x30ef: v30ef(0xc) = CONST 
    0x30f1: v30f1 = SLOAD v30ef(0xc)
    0x30f2: v30f2(0x44ce) = CONST 
    0x30f8: v30f8(0xffffffff) = CONST 
    0x30fd: v30fd(0x44ce) = AND v30f8(0xffffffff), v30f2(0x44ce)
    0x30fe: v30fe_0 = CALLPRIVATE v30fd(0x44ce), v3006, v30f1, v30eb(0x30ff)

    Begin block 0x30ff
    prev=[0x30e4], succ=[0xc54]
    =================================
    0x3100: v3100(0xc) = CONST 
    0x3104: SSTORE v3100(0xc), v30fe_0
    0x3107: v3107(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x311c: v311c = AND v3107(0xffffffffffffffffffffffffffffffffffffffff), vc3a
    0x311d: v311d(0x9cff12d4e36e993857af535425c05da5b243daba0fc8a993b8834c98550a39fe) = CONST 
    0x313f: v313f(0x40) = CONST 
    0x3141: v3141 = MLOAD v313f(0x40)
    0x3145: MSTORE v3141, v3006
    0x3146: v3146(0x20) = CONST 
    0x3148: v3148 = ADD v3146(0x20), v3141
    0x314c: v314c(0x40) = CONST 
    0x314e: v314e = MLOAD v314c(0x40)
    0x3151: v3151 = SUB v3148, v314e
    0x3153: LOG2 v314e, v3151, v311d(0x9cff12d4e36e993857af535425c05da5b243daba0fc8a993b8834c98550a39fe), v311c
    0x3157: JUMP vc09(0xc54)

    Begin block 0xc54
    prev=[0x30ff], succ=[]
    =================================
    0xc55: STOP 

}

function setTokenUnlock()() public {
    Begin block 0xc56
    prev=[], succ=[0xc5e, 0xc62]
    =================================
    0xc57: vc57 = CALLVALUE 
    0xc59: vc59 = ISZERO vc57
    0xc5a: vc5a(0xc62) = CONST 
    0xc5d: JUMPI vc5a(0xc62), vc59

    Begin block 0xc5e
    prev=[0xc56], succ=[]
    =================================
    0xc5e: vc5e(0x0) = CONST 
    0xc61: REVERT vc5e(0x0), vc5e(0x0)

    Begin block 0xc62
    prev=[0xc56], succ=[0x3158]
    =================================
    0xc64: vc64(0xc6b) = CONST 
    0xc67: vc67(0x3158) = CONST 
    0xc6a: JUMP vc67(0x3158)

    Begin block 0x3158
    prev=[0xc62], succ=[0x31b0, 0x31b4]
    =================================
    0x3159: v3159(0x2) = CONST 
    0x315b: v315b(0x0) = CONST 
    0x315e: v315e = SLOAD v3159(0x2)
    0x3160: v3160(0x100) = CONST 
    0x3163: v3163(0x1) = EXP v3160(0x100), v315b(0x0)
    0x3165: v3165 = DIV v315e, v3163(0x1)
    0x3166: v3166(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x317b: v317b = AND v3166(0xffffffffffffffffffffffffffffffffffffffff), v3165
    0x317c: v317c(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3191: v3191 = AND v317c(0xffffffffffffffffffffffffffffffffffffffff), v317b
    0x3192: v3192 = CALLER 
    0x3193: v3193(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x31a8: v31a8 = AND v3193(0xffffffffffffffffffffffffffffffffffffffff), v3192
    0x31a9: v31a9 = EQ v31a8, v3191
    0x31aa: v31aa = ISZERO v31a9
    0x31ab: v31ab = ISZERO v31aa
    0x31ac: v31ac(0x31b4) = CONST 
    0x31af: JUMPI v31ac(0x31b4), v31ab

    Begin block 0x31b0
    prev=[0x3158], succ=[]
    =================================
    0x31b0: v31b0(0x0) = CONST 
    0x31b3: REVERT v31b0(0x0), v31b0(0x0)

    Begin block 0x31b4
    prev=[0x3158], succ=[0x31d2, 0x31d6]
    =================================
    0x31b5: v31b5(0x1) = CONST 
    0x31b7: v31b7(0x0) = ISZERO v31b5(0x1)
    0x31b8: v31b8(0x1) = ISZERO v31b7(0x0)
    0x31b9: v31b9(0x17) = CONST 
    0x31bb: v31bb(0x0) = CONST 
    0x31be: v31be = SLOAD v31b9(0x17)
    0x31c0: v31c0(0x100) = CONST 
    0x31c3: v31c3(0x1) = EXP v31c0(0x100), v31bb(0x0)
    0x31c5: v31c5 = DIV v31be, v31c3(0x1)
    0x31c6: v31c6(0xff) = CONST 
    0x31c8: v31c8 = AND v31c6(0xff), v31c5
    0x31c9: v31c9 = ISZERO v31c8
    0x31ca: v31ca = ISZERO v31c9
    0x31cb: v31cb = EQ v31ca, v31b8(0x1)
    0x31cc: v31cc = ISZERO v31cb
    0x31cd: v31cd = ISZERO v31cc
    0x31ce: v31ce(0x31d6) = CONST 
    0x31d1: JUMPI v31ce(0x31d6), v31cd

    Begin block 0x31d2
    prev=[0x31b4], succ=[]
    =================================
    0x31d2: v31d2(0x0) = CONST 
    0x31d5: REVERT v31d2(0x0), v31d2(0x0)

    Begin block 0x31d6
    prev=[0x31b4], succ=[0x31f4, 0x31f8]
    =================================
    0x31d7: v31d7(0x0) = CONST 
    0x31d9: v31d9(0x1) = ISZERO v31d7(0x0)
    0x31da: v31da(0x0) = ISZERO v31d9(0x1)
    0x31db: v31db(0x17) = CONST 
    0x31dd: v31dd(0x1) = CONST 
    0x31e0: v31e0 = SLOAD v31db(0x17)
    0x31e2: v31e2(0x100) = CONST 
    0x31e5: v31e5(0x100) = EXP v31e2(0x100), v31dd(0x1)
    0x31e7: v31e7 = DIV v31e0, v31e5(0x100)
    0x31e8: v31e8(0xff) = CONST 
    0x31ea: v31ea = AND v31e8(0xff), v31e7
    0x31eb: v31eb = ISZERO v31ea
    0x31ec: v31ec = ISZERO v31eb
    0x31ed: v31ed = EQ v31ec, v31da(0x0)
    0x31ee: v31ee = ISZERO v31ed
    0x31ef: v31ef = ISZERO v31ee
    0x31f0: v31f0(0x31f8) = CONST 
    0x31f3: JUMPI v31f0(0x31f8), v31ef

    Begin block 0x31f4
    prev=[0x31d6], succ=[]
    =================================
    0x31f4: v31f4(0x0) = CONST 
    0x31f7: REVERT v31f4(0x0), v31f4(0x0)

    Begin block 0x31f8
    prev=[0x31d6], succ=[0xc6b]
    =================================
    0x31f9: v31f9(0x0) = CONST 
    0x31fb: v31fb(0x17) = CONST 
    0x31fd: v31fd(0x0) = CONST 
    0x31ff: v31ff(0x100) = CONST 
    0x3202: v3202(0x1) = EXP v31ff(0x100), v31fd(0x0)
    0x3204: v3204 = SLOAD v31fb(0x17)
    0x3206: v3206(0xff) = CONST 
    0x3208: v3208(0xff) = MUL v3206(0xff), v3202(0x1)
    0x3209: v3209(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v3208(0xff)
    0x320a: v320a = AND v3209(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v3204
    0x320d: v320d(0x1) = ISZERO v31f9(0x0)
    0x320e: v320e(0x0) = ISZERO v320d(0x1)
    0x320f: v320f(0x0) = MUL v320e(0x0), v3202(0x1)
    0x3210: v3210 = OR v320f(0x0), v320a
    0x3212: SSTORE v31fb(0x17), v3210
    0x3214: JUMP vc64(0xc6b)

    Begin block 0xc6b
    prev=[0x31f8], succ=[]
    =================================
    0xc6c: STOP 

}

function publicIssuedSale()() public {
    Begin block 0xc6d
    prev=[], succ=[0xc75, 0xc79]
    =================================
    0xc6e: vc6e = CALLVALUE 
    0xc70: vc70 = ISZERO vc6e
    0xc71: vc71(0xc79) = CONST 
    0xc74: JUMPI vc71(0xc79), vc70

    Begin block 0xc75
    prev=[0xc6d], succ=[]
    =================================
    0xc75: vc75(0x0) = CONST 
    0xc78: REVERT vc75(0x0), vc75(0x0)

    Begin block 0xc79
    prev=[0xc6d], succ=[0x3215]
    =================================
    0xc7b: vc7b(0xc82) = CONST 
    0xc7e: vc7e(0x3215) = CONST 
    0xc81: JUMP vc7e(0x3215)

    Begin block 0x3215
    prev=[0xc79], succ=[0xc82]
    =================================
    0x3216: v3216(0x9) = CONST 
    0x3218: v3218 = SLOAD v3216(0x9)
    0x321a: JUMP vc7b(0xc82)

    Begin block 0xc82
    prev=[0x3215], succ=[]
    =================================
    0xc83: vc83(0x40) = CONST 
    0xc85: vc85 = MLOAD vc83(0x40)
    0xc89: MSTORE vc85, v3218
    0xc8a: vc8a(0x20) = CONST 
    0xc8c: vc8c = ADD vc8a(0x20), vc85
    0xc90: vc90(0x40) = CONST 
    0xc92: vc92 = MLOAD vc90(0x40)
    0xc95: vc95 = SUB vc8c, vc92
    0xc97: RETURN vc92, vc95

}

function setTokenLock()() public {
    Begin block 0xc98
    prev=[], succ=[0xca0, 0xca4]
    =================================
    0xc99: vc99 = CALLVALUE 
    0xc9b: vc9b = ISZERO vc99
    0xc9c: vc9c(0xca4) = CONST 
    0xc9f: JUMPI vc9c(0xca4), vc9b

    Begin block 0xca0
    prev=[0xc98], succ=[]
    =================================
    0xca0: vca0(0x0) = CONST 
    0xca3: REVERT vca0(0x0), vca0(0x0)

    Begin block 0xca4
    prev=[0xc98], succ=[0x321b]
    =================================
    0xca6: vca6(0xcad) = CONST 
    0xca9: vca9(0x321b) = CONST 
    0xcac: JUMP vca9(0x321b)

    Begin block 0x321b
    prev=[0xca4], succ=[0x3273, 0x3277]
    =================================
    0x321c: v321c(0x2) = CONST 
    0x321e: v321e(0x0) = CONST 
    0x3221: v3221 = SLOAD v321c(0x2)
    0x3223: v3223(0x100) = CONST 
    0x3226: v3226(0x1) = EXP v3223(0x100), v321e(0x0)
    0x3228: v3228 = DIV v3221, v3226(0x1)
    0x3229: v3229(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x323e: v323e = AND v3229(0xffffffffffffffffffffffffffffffffffffffff), v3228
    0x323f: v323f(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3254: v3254 = AND v323f(0xffffffffffffffffffffffffffffffffffffffff), v323e
    0x3255: v3255 = CALLER 
    0x3256: v3256(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x326b: v326b = AND v3256(0xffffffffffffffffffffffffffffffffffffffff), v3255
    0x326c: v326c = EQ v326b, v3254
    0x326d: v326d = ISZERO v326c
    0x326e: v326e = ISZERO v326d
    0x326f: v326f(0x3277) = CONST 
    0x3272: JUMPI v326f(0x3277), v326e

    Begin block 0x3273
    prev=[0x321b], succ=[]
    =================================
    0x3273: v3273(0x0) = CONST 
    0x3276: REVERT v3273(0x0), v3273(0x0)

    Begin block 0x3277
    prev=[0x321b], succ=[0x3295, 0x3299]
    =================================
    0x3278: v3278(0x0) = CONST 
    0x327a: v327a(0x1) = ISZERO v3278(0x0)
    0x327b: v327b(0x0) = ISZERO v327a(0x1)
    0x327c: v327c(0x17) = CONST 
    0x327e: v327e(0x0) = CONST 
    0x3281: v3281 = SLOAD v327c(0x17)
    0x3283: v3283(0x100) = CONST 
    0x3286: v3286(0x1) = EXP v3283(0x100), v327e(0x0)
    0x3288: v3288 = DIV v3281, v3286(0x1)
    0x3289: v3289(0xff) = CONST 
    0x328b: v328b = AND v3289(0xff), v3288
    0x328c: v328c = ISZERO v328b
    0x328d: v328d = ISZERO v328c
    0x328e: v328e = EQ v328d, v327b(0x0)
    0x328f: v328f = ISZERO v328e
    0x3290: v3290 = ISZERO v328f
    0x3291: v3291(0x3299) = CONST 
    0x3294: JUMPI v3291(0x3299), v3290

    Begin block 0x3295
    prev=[0x3277], succ=[]
    =================================
    0x3295: v3295(0x0) = CONST 
    0x3298: REVERT v3295(0x0), v3295(0x0)

    Begin block 0x3299
    prev=[0x3277], succ=[0xcad]
    =================================
    0x329a: v329a(0x1) = CONST 
    0x329c: v329c(0x17) = CONST 
    0x329e: v329e(0x0) = CONST 
    0x32a0: v32a0(0x100) = CONST 
    0x32a3: v32a3(0x1) = EXP v32a0(0x100), v329e(0x0)
    0x32a5: v32a5 = SLOAD v329c(0x17)
    0x32a7: v32a7(0xff) = CONST 
    0x32a9: v32a9(0xff) = MUL v32a7(0xff), v32a3(0x1)
    0x32aa: v32aa(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00) = NOT v32a9(0xff)
    0x32ab: v32ab = AND v32aa(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff00), v32a5
    0x32ae: v32ae(0x0) = ISZERO v329a(0x1)
    0x32af: v32af(0x1) = ISZERO v32ae(0x0)
    0x32b0: v32b0(0x1) = MUL v32af(0x1), v32a3(0x1)
    0x32b1: v32b1 = OR v32b0(0x1), v32ab
    0x32b3: SSTORE v329c(0x17), v32b1
    0x32b5: JUMP vca6(0xcad)

    Begin block 0xcad
    prev=[0x3299], succ=[]
    =================================
    0xcae: STOP 

}

function maxBdevSupply()() public {
    Begin block 0xcaf
    prev=[], succ=[0xcb7, 0xcbb]
    =================================
    0xcb0: vcb0 = CALLVALUE 
    0xcb2: vcb2 = ISZERO vcb0
    0xcb3: vcb3(0xcbb) = CONST 
    0xcb6: JUMPI vcb3(0xcbb), vcb2

    Begin block 0xcb7
    prev=[0xcaf], succ=[]
    =================================
    0xcb7: vcb7(0x0) = CONST 
    0xcba: REVERT vcb7(0x0), vcb7(0x0)

    Begin block 0xcbb
    prev=[0xcaf], succ=[0x32b6]
    =================================
    0xcbd: vcbd(0xcc4) = CONST 
    0xcc0: vcc0(0x32b6) = CONST 
    0xcc3: JUMP vcc0(0x32b6)

    Begin block 0x32b6
    prev=[0xcbb], succ=[0xcc4]
    =================================
    0x32b7: v32b7(0xde0b6b3a7640000) = CONST 
    0x32c0: v32c0(0x1f6779780) = CONST 
    0x32c6: v32c6(0x1b3d21efb3e0390bae000000) = MUL v32c0(0x1f6779780), v32b7(0xde0b6b3a7640000)
    0x32c8: JUMP vcbd(0xcc4)

    Begin block 0xcc4
    prev=[0x32b6], succ=[]
    =================================
    0xcc5: vcc5(0x40) = CONST 
    0xcc7: vcc7 = MLOAD vcc5(0x40)
    0xccb: MSTORE vcc7, v32c6(0x1b3d21efb3e0390bae000000)
    0xccc: vccc(0x20) = CONST 
    0xcce: vcce = ADD vccc(0x20), vcc7
    0xcd2: vcd2(0x40) = CONST 
    0xcd4: vcd4 = MLOAD vcd2(0x40)
    0xcd7: vcd7 = SUB vcce, vcd4
    0xcd9: RETURN vcd4, vcd7

}

function symbol()() public {
    Begin block 0xcda
    prev=[], succ=[0xce2, 0xce6]
    =================================
    0xcdb: vcdb = CALLVALUE 
    0xcdd: vcdd = ISZERO vcdb
    0xcde: vcde(0xce6) = CONST 
    0xce1: JUMPI vcde(0xce6), vcdd

    Begin block 0xce2
    prev=[0xcda], succ=[]
    =================================
    0xce2: vce2(0x0) = CONST 
    0xce5: REVERT vce2(0x0), vce2(0x0)

    Begin block 0xce6
    prev=[0xcda], succ=[0xcef]
    =================================
    0xce8: vce8(0xcef) = CONST 
    0xceb: vceb(0x32c9) = CONST 
    0xcee: vcee_0, vcee_1 = CALLPRIVATE vceb(0x32c9), vce8(0xcef)

    Begin block 0xcef
    prev=[0xce6], succ=[0xd14]
    =================================
    0xcf0: vcf0(0x40) = CONST 
    0xcf2: vcf2 = MLOAD vcf0(0x40)
    0xcf5: vcf5(0x20) = CONST 
    0xcf7: vcf7 = ADD vcf5(0x20), vcf2
    0xcfa: vcfa = SUB vcf7, vcf2
    0xcfc: MSTORE vcf2, vcfa
    0xd00: vd00 = MLOAD vcee_0
    0xd02: MSTORE vcf7, vd00
    0xd03: vd03(0x20) = CONST 
    0xd05: vd05 = ADD vd03(0x20), vcf7
    0xd09: vd09 = MLOAD vcee_0
    0xd0b: vd0b(0x20) = CONST 
    0xd0d: vd0d = ADD vd0b(0x20), vcee_0
    0xd12: vd12(0x0) = CONST 
    0x9ee6: v9ee6(0xd14) = CONST 
    0x9f06: JUMP v9ee6(0xd14)

    Begin block 0xd14
    prev=[0xcef, 0xd1d], succ=[0xd1d, 0xd2f]
    =================================
    0xd14_0x0: vd14_0 = PHI vd12(0x0), vd28
    0xd17: vd17 = LT vd14_0, vd09
    0xd18: vd18 = ISZERO vd17
    0xd19: vd19(0xd2f) = CONST 
    0xd1c: JUMPI vd19(0xd2f), vd18

    Begin block 0xd1d
    prev=[0xd14], succ=[0xd14]
    =================================
    0xd1d_0x0: vd1d_0 = PHI vd12(0x0), vd28
    0xd1f: vd1f = ADD vd0d, vd1d_0
    0xd20: vd20 = MLOAD vd1f
    0xd23: vd23 = ADD vd05, vd1d_0
    0xd24: MSTORE vd23, vd20
    0xd25: vd25(0x20) = CONST 
    0xd28: vd28 = ADD vd1d_0, vd25(0x20)
    0xd2b: vd2b(0xd14) = CONST 
    0xd2e: JUMP vd2b(0xd14)

    Begin block 0xd2f
    prev=[0xd14], succ=[0xd43, 0xd5c]
    =================================
    0xd38: vd38 = ADD vd09, vd05
    0xd3a: vd3a(0x1f) = CONST 
    0xd3c: vd3c = AND vd3a(0x1f), vd09
    0xd3e: vd3e = ISZERO vd3c
    0xd3f: vd3f(0xd5c) = CONST 
    0xd42: JUMPI vd3f(0xd5c), vd3e

    Begin block 0xd43
    prev=[0xd2f], succ=[0xd5c]
    =================================
    0xd45: vd45 = SUB vd38, vd3c
    0xd47: vd47 = MLOAD vd45
    0xd48: vd48(0x1) = CONST 
    0xd4b: vd4b(0x20) = CONST 
    0xd4d: vd4d = SUB vd4b(0x20), vd3c
    0xd4e: vd4e(0x100) = CONST 
    0xd51: vd51 = EXP vd4e(0x100), vd4d
    0xd52: vd52 = SUB vd51, vd48(0x1)
    0xd53: vd53 = NOT vd52
    0xd54: vd54 = AND vd53, vd47
    0xd56: MSTORE vd45, vd54
    0xd57: vd57(0x20) = CONST 
    0xd59: vd59 = ADD vd57(0x20), vd45
    0xa8e6: va8e6(0xd5c) = CONST 
    0xa906: JUMP va8e6(0xd5c)

    Begin block 0xd5c
    prev=[0xd2f, 0xd43], succ=[]
    =================================
    0xd5c_0x1: vd5c_1 = PHI vd38, vd59
    0xd62: vd62(0x40) = CONST 
    0xd64: vd64 = MLOAD vd62(0x40)
    0xd67: vd67 = SUB vd5c_1, vd64
    0xd69: RETURN vd64, vd67

}

function maxRndSupply()() public {
    Begin block 0xd6a
    prev=[], succ=[0xd72, 0xd76]
    =================================
    0xd6b: vd6b = CALLVALUE 
    0xd6d: vd6d = ISZERO vd6b
    0xd6e: vd6e(0xd76) = CONST 
    0xd71: JUMPI vd6e(0xd76), vd6d

    Begin block 0xd72
    prev=[0xd6a], succ=[]
    =================================
    0xd72: vd72(0x0) = CONST 
    0xd75: REVERT vd72(0x0), vd72(0x0)

    Begin block 0xd76
    prev=[0xd6a], succ=[0x3367]
    =================================
    0xd78: vd78(0xd7f) = CONST 
    0xd7b: vd7b(0x3367) = CONST 
    0xd7e: JUMP vd7b(0x3367)

    Begin block 0x3367
    prev=[0xd76], succ=[0xd7f]
    =================================
    0x3368: v3368(0xde0b6b3a7640000) = CONST 
    0x3371: v3371(0x1f6779780) = CONST 
    0x3377: v3377(0x1b3d21efb3e0390bae000000) = MUL v3371(0x1f6779780), v3368(0xde0b6b3a7640000)
    0x3379: JUMP vd78(0xd7f)

    Begin block 0xd7f
    prev=[0x3367], succ=[]
    =================================
    0xd80: vd80(0x40) = CONST 
    0xd82: vd82 = MLOAD vd80(0x40)
    0xd86: MSTORE vd82, v3377(0x1b3d21efb3e0390bae000000)
    0xd87: vd87(0x20) = CONST 
    0xd89: vd89 = ADD vd87(0x20), vd82
    0xd8d: vd8d(0x40) = CONST 
    0xd8f: vd8f = MLOAD vd8d(0x40)
    0xd92: vd92 = SUB vd89, vd8f
    0xd94: RETURN vd8f, vd92

}

function tokenIssuedRnd()() public {
    Begin block 0xd95
    prev=[], succ=[0xd9d, 0xda1]
    =================================
    0xd96: vd96 = CALLVALUE 
    0xd98: vd98 = ISZERO vd96
    0xd99: vd99(0xda1) = CONST 
    0xd9c: JUMPI vd99(0xda1), vd98

    Begin block 0xd9d
    prev=[0xd95], succ=[]
    =================================
    0xd9d: vd9d(0x0) = CONST 
    0xda0: REVERT vd9d(0x0), vd9d(0x0)

    Begin block 0xda1
    prev=[0xd95], succ=[0x337a]
    =================================
    0xda3: vda3(0xdaa) = CONST 
    0xda6: vda6(0x337a) = CONST 
    0xda9: JUMP vda6(0x337a)

    Begin block 0x337a
    prev=[0xda1], succ=[0xdaa]
    =================================
    0x337b: v337b(0xc) = CONST 
    0x337d: v337d = SLOAD v337b(0xc)
    0x337f: JUMP vda3(0xdaa)

    Begin block 0xdaa
    prev=[0x337a], succ=[]
    =================================
    0xdab: vdab(0x40) = CONST 
    0xdad: vdad = MLOAD vdab(0x40)
    0xdb1: MSTORE vdad, v337d
    0xdb2: vdb2(0x20) = CONST 
    0xdb4: vdb4 = ADD vdb2(0x20), vdad
    0xdb8: vdb8(0x40) = CONST 
    0xdba: vdba = MLOAD vdb8(0x40)
    0xdbd: vdbd = SUB vdb4, vdba
    0xdbf: RETURN vdba, vdbd

}

function tokenIssuedAdvisor()() public {
    Begin block 0xdc0
    prev=[], succ=[0xdc8, 0xdcc]
    =================================
    0xdc1: vdc1 = CALLVALUE 
    0xdc3: vdc3 = ISZERO vdc1
    0xdc4: vdc4(0xdcc) = CONST 
    0xdc7: JUMPI vdc4(0xdcc), vdc3

    Begin block 0xdc8
    prev=[0xdc0], succ=[]
    =================================
    0xdc8: vdc8(0x0) = CONST 
    0xdcb: REVERT vdc8(0x0), vdc8(0x0)

    Begin block 0xdcc
    prev=[0xdc0], succ=[0x3380]
    =================================
    0xdce: vdce(0xdd5) = CONST 
    0xdd1: vdd1(0x3380) = CONST 
    0xdd4: JUMP vdd1(0x3380)

    Begin block 0x3380
    prev=[0xdcc], succ=[0xdd5]
    =================================
    0x3381: v3381(0xf) = CONST 
    0x3383: v3383 = SLOAD v3381(0xf)
    0x3385: JUMP vdce(0xdd5)

    Begin block 0xdd5
    prev=[0x3380], succ=[]
    =================================
    0xdd6: vdd6(0x40) = CONST 
    0xdd8: vdd8 = MLOAD vdd6(0x40)
    0xddc: MSTORE vdd8, v3383
    0xddd: vddd(0x20) = CONST 
    0xddf: vddf = ADD vddd(0x20), vdd8
    0xde3: vde3(0x40) = CONST 
    0xde5: vde5 = MLOAD vde3(0x40)
    0xde8: vde8 = SUB vddf, vde5
    0xdea: RETURN vde5, vde8

}

function approvals(address,address)() public {
    Begin block 0xdeb
    prev=[], succ=[0xdf3, 0xdf7]
    =================================
    0xdec: vdec = CALLVALUE 
    0xdee: vdee = ISZERO vdec
    0xdef: vdef(0xdf7) = CONST 
    0xdf2: JUMPI vdef(0xdf7), vdee

    Begin block 0xdf3
    prev=[0xdeb], succ=[]
    =================================
    0xdf3: vdf3(0x0) = CONST 
    0xdf6: REVERT vdf3(0x0), vdf3(0x0)

    Begin block 0xdf7
    prev=[0xdeb], succ=[0xe0a, 0xe0e]
    =================================
    0xdf9: vdf9(0xe5a) = CONST 
    0xdfc: vdfc(0x4) = CONST 
    0xdff: vdff = CALLDATASIZE 
    0xe00: ve00 = SUB vdff, vdfc(0x4)
    0xe01: ve01(0x40) = CONST 
    0xe04: ve04 = LT ve00, ve01(0x40)
    0xe05: ve05 = ISZERO ve04
    0xe06: ve06(0xe0e) = CONST 
    0xe09: JUMPI ve06(0xe0e), ve05

    Begin block 0xe0a
    prev=[0xdf7], succ=[]
    =================================
    0xe0a: ve0a(0x0) = CONST 
    0xe0d: REVERT ve0a(0x0), ve0a(0x0)

    Begin block 0xe0e
    prev=[0xdf7], succ=[0x3386]
    =================================
    0xe10: ve10 = ADD vdfc(0x4), ve00
    0xe14: ve14 = CALLDATALOAD vdfc(0x4)
    0xe15: ve15(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe2a: ve2a = AND ve15(0xffffffffffffffffffffffffffffffffffffffff), ve14
    0xe2c: ve2c(0x20) = CONST 
    0xe2e: ve2e = ADD ve2c(0x20), vdfc(0x4)
    0xe34: ve34 = CALLDATALOAD ve2e
    0xe35: ve35(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xe4a: ve4a = AND ve35(0xffffffffffffffffffffffffffffffffffffffff), ve34
    0xe4c: ve4c(0x20) = CONST 
    0xe4e: ve4e = ADD ve4c(0x20), ve2e
    0xe56: ve56(0x3386) = CONST 
    0xe59: JUMP ve56(0x3386)

    Begin block 0x3386
    prev=[0xe0e], succ=[0xe5a]
    =================================
    0x3387: v3387(0x12) = CONST 
    0x3389: v3389(0x20) = CONST 
    0x338b: MSTORE v3389(0x20), v3387(0x12)
    0x338d: v338d(0x0) = CONST 
    0x338f: MSTORE v338d(0x0), ve2a
    0x3390: v3390(0x40) = CONST 
    0x3392: v3392(0x0) = CONST 
    0x3394: v3394 = SHA3 v3392(0x0), v3390(0x40)
    0x3395: v3395(0x20) = CONST 
    0x3397: MSTORE v3395(0x20), v3394
    0x3399: v3399(0x0) = CONST 
    0x339b: MSTORE v3399(0x0), ve4a
    0x339c: v339c(0x40) = CONST 
    0x339e: v339e(0x0) = CONST 
    0x33a0: v33a0 = SHA3 v339e(0x0), v339c(0x40)
    0x33a1: v33a1(0x0) = CONST 
    0x33a8: v33a8 = SLOAD v33a0
    0x33aa: JUMP vdf9(0xe5a)

    Begin block 0xe5a
    prev=[0x3386], succ=[]
    =================================
    0xe5b: ve5b(0x40) = CONST 
    0xe5d: ve5d = MLOAD ve5b(0x40)
    0xe61: MSTORE ve5d, v33a8
    0xe62: ve62(0x20) = CONST 
    0xe64: ve64 = ADD ve62(0x20), ve5d
    0xe68: ve68(0x40) = CONST 
    0xe6a: ve6a = MLOAD ve68(0x40)
    0xe6d: ve6d = SUB ve64, ve6a
    0xe6f: RETURN ve6a, ve6d

}

function maxMktSupply()() public {
    Begin block 0xe70
    prev=[], succ=[0xe78, 0xe7c]
    =================================
    0xe71: ve71 = CALLVALUE 
    0xe73: ve73 = ISZERO ve71
    0xe74: ve74(0xe7c) = CONST 
    0xe77: JUMPI ve74(0xe7c), ve73

    Begin block 0xe78
    prev=[0xe70], succ=[]
    =================================
    0xe78: ve78(0x0) = CONST 
    0xe7b: REVERT ve78(0x0), ve78(0x0)

    Begin block 0xe7c
    prev=[0xe70], succ=[0x33ab]
    =================================
    0xe7e: ve7e(0xe85) = CONST 
    0xe81: ve81(0x33ab) = CONST 
    0xe84: JUMP ve81(0x33ab)

    Begin block 0x33ab
    prev=[0xe7c], succ=[0xe85]
    =================================
    0x33ac: v33ac(0xde0b6b3a7640000) = CONST 
    0x33b5: v33b5(0x1f6779780) = CONST 
    0x33bb: v33bb(0x1b3d21efb3e0390bae000000) = MUL v33b5(0x1f6779780), v33ac(0xde0b6b3a7640000)
    0x33bd: JUMP ve7e(0xe85)

    Begin block 0xe85
    prev=[0x33ab], succ=[]
    =================================
    0xe86: ve86(0x40) = CONST 
    0xe88: ve88 = MLOAD ve86(0x40)
    0xe8c: MSTORE ve88, v33bb(0x1b3d21efb3e0390bae000000)
    0xe8d: ve8d(0x20) = CONST 
    0xe8f: ve8f = ADD ve8d(0x20), ve88
    0xe93: ve93(0x40) = CONST 
    0xe95: ve95 = MLOAD ve93(0x40)
    0xe98: ve98 = SUB ve8f, ve95
    0xe9a: RETURN ve95, ve98

}

function maxAdvisorSupply()() public {
    Begin block 0xe9b
    prev=[], succ=[0xea3, 0xea7]
    =================================
    0xe9c: ve9c = CALLVALUE 
    0xe9e: ve9e = ISZERO ve9c
    0xe9f: ve9f(0xea7) = CONST 
    0xea2: JUMPI ve9f(0xea7), ve9e

    Begin block 0xea3
    prev=[0xe9b], succ=[]
    =================================
    0xea3: vea3(0x0) = CONST 
    0xea6: REVERT vea3(0x0), vea3(0x0)

    Begin block 0xea7
    prev=[0xe9b], succ=[0x33be]
    =================================
    0xea9: vea9(0xeb0) = CONST 
    0xeac: veac(0x33be) = CONST 
    0xeaf: JUMP veac(0x33be)

    Begin block 0x33be
    prev=[0xea7], succ=[0xeb0]
    =================================
    0x33bf: v33bf(0xde0b6b3a7640000) = CONST 
    0x33c8: v33c8(0xa77d3280) = CONST 
    0x33cd: v33cd(0x91460a53bf568593a000000) = MUL v33c8(0xa77d3280), v33bf(0xde0b6b3a7640000)
    0x33cf: JUMP vea9(0xeb0)

    Begin block 0xeb0
    prev=[0x33be], succ=[]
    =================================
    0xeb1: veb1(0x40) = CONST 
    0xeb3: veb3 = MLOAD veb1(0x40)
    0xeb7: MSTORE veb3, v33cd(0x91460a53bf568593a000000)
    0xeb8: veb8(0x20) = CONST 
    0xeba: veba = ADD veb8(0x20), veb3
    0xebe: vebe(0x40) = CONST 
    0xec0: vec0 = MLOAD vebe(0x40)
    0xec3: vec3 = SUB veba, vec0
    0xec5: RETURN vec0, vec3

}

function transfer(address,uint256)() public {
    Begin block 0xec6
    prev=[], succ=[0xece, 0xed2]
    =================================
    0xec7: vec7 = CALLVALUE 
    0xec9: vec9 = ISZERO vec7
    0xeca: veca(0xed2) = CONST 
    0xecd: JUMPI veca(0xed2), vec9

    Begin block 0xece
    prev=[0xec6], succ=[]
    =================================
    0xece: vece(0x0) = CONST 
    0xed1: REVERT vece(0x0), vece(0x0)

    Begin block 0xed2
    prev=[0xec6], succ=[0xee5, 0xee9]
    =================================
    0xed4: ved4(0xf1f) = CONST 
    0xed7: ved7(0x4) = CONST 
    0xeda: veda = CALLDATASIZE 
    0xedb: vedb = SUB veda, ved7(0x4)
    0xedc: vedc(0x40) = CONST 
    0xedf: vedf = LT vedb, vedc(0x40)
    0xee0: vee0 = ISZERO vedf
    0xee1: vee1(0xee9) = CONST 
    0xee4: JUMPI vee1(0xee9), vee0

    Begin block 0xee5
    prev=[0xed2], succ=[]
    =================================
    0xee5: vee5(0x0) = CONST 
    0xee8: REVERT vee5(0x0), vee5(0x0)

    Begin block 0xee9
    prev=[0xed2], succ=[0x33d0]
    =================================
    0xeeb: veeb = ADD ved7(0x4), vedb
    0xeef: veef = CALLDATALOAD ved7(0x4)
    0xef0: vef0(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0xf05: vf05 = AND vef0(0xffffffffffffffffffffffffffffffffffffffff), veef
    0xf07: vf07(0x20) = CONST 
    0xf09: vf09 = ADD vf07(0x20), ved7(0x4)
    0xf0f: vf0f = CALLDATALOAD vf09
    0xf11: vf11(0x20) = CONST 
    0xf13: vf13 = ADD vf11(0x20), vf09
    0xf1b: vf1b(0x33d0) = CONST 
    0xf1e: JUMP vf1b(0x33d0)

    Begin block 0x33d0
    prev=[0xee9], succ=[0x33de]
    =================================
    0x33d1: v33d1(0x0) = CONST 
    0x33d3: v33d3(0x1) = CONST 
    0x33d5: v33d5(0x0) = ISZERO v33d3(0x1)
    0x33d6: v33d6(0x1) = ISZERO v33d5(0x0)
    0x33d7: v33d7(0x33de) = CONST 
    0x33da: v33da(0x4441) = CONST 
    0x33dd: v33dd_0 = CALLPRIVATE v33da(0x4441), v33d7(0x33de)

    Begin block 0x33de
    prev=[0x33d0], succ=[0x33e8, 0x33ec]
    =================================
    0x33df: v33df = ISZERO v33dd_0
    0x33e0: v33e0 = ISZERO v33df
    0x33e1: v33e1 = EQ v33e0, v33d6(0x1)
    0x33e2: v33e2 = ISZERO v33e1
    0x33e3: v33e3 = ISZERO v33e2
    0x33e4: v33e4(0x33ec) = CONST 
    0x33e7: JUMPI v33e4(0x33ec), v33e3

    Begin block 0x33e8
    prev=[0x33de], succ=[]
    =================================
    0x33e8: v33e8(0x0) = CONST 
    0x33eb: REVERT v33e8(0x0), v33e8(0x0)

    Begin block 0x33ec
    prev=[0x33de], succ=[0x3436, 0x343a]
    =================================
    0x33ee: v33ee(0x11) = CONST 
    0x33f0: v33f0(0x0) = CONST 
    0x33f2: v33f2 = CALLER 
    0x33f3: v33f3(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3408: v3408 = AND v33f3(0xffffffffffffffffffffffffffffffffffffffff), v33f2
    0x3409: v3409(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x341e: v341e = AND v3409(0xffffffffffffffffffffffffffffffffffffffff), v3408
    0x3420: MSTORE v33f0(0x0), v341e
    0x3421: v3421(0x20) = CONST 
    0x3423: v3423(0x20) = ADD v3421(0x20), v33f0(0x0)
    0x3426: MSTORE v3423(0x20), v33ee(0x11)
    0x3427: v3427(0x20) = CONST 
    0x3429: v3429(0x40) = ADD v3427(0x20), v3423(0x20)
    0x342a: v342a(0x0) = CONST 
    0x342c: v342c = SHA3 v342a(0x0), v3429(0x40)
    0x342d: v342d = SLOAD v342c
    0x342e: v342e = LT v342d, vf0f
    0x342f: v342f = ISZERO v342e
    0x3430: v3430 = ISZERO v342f
    0x3431: v3431 = ISZERO v3430
    0x3432: v3432(0x343a) = CONST 
    0x3435: JUMPI v3432(0x343a), v3431

    Begin block 0x3436
    prev=[0x33ec], succ=[]
    =================================
    0x3436: v3436(0x0) = CONST 
    0x3439: REVERT v3436(0x0), v3436(0x0)

    Begin block 0x343a
    prev=[0x33ec], succ=[0x348c]
    =================================
    0x343b: v343b(0x348c) = CONST 
    0x343f: v343f(0x11) = CONST 
    0x3441: v3441(0x0) = CONST 
    0x3443: v3443 = CALLER 
    0x3444: v3444(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3459: v3459 = AND v3444(0xffffffffffffffffffffffffffffffffffffffff), v3443
    0x345a: v345a(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x346f: v346f = AND v345a(0xffffffffffffffffffffffffffffffffffffffff), v3459
    0x3471: MSTORE v3441(0x0), v346f
    0x3472: v3472(0x20) = CONST 
    0x3474: v3474(0x20) = ADD v3472(0x20), v3441(0x0)
    0x3477: MSTORE v3474(0x20), v343f(0x11)
    0x3478: v3478(0x20) = CONST 
    0x347a: v347a(0x40) = ADD v3478(0x20), v3474(0x20)
    0x347b: v347b(0x0) = CONST 
    0x347d: v347d = SHA3 v347b(0x0), v347a(0x40)
    0x347e: v347e = SLOAD v347d
    0x347f: v347f(0x451f) = CONST 
    0x3485: v3485(0xffffffff) = CONST 
    0x348a: v348a(0x451f) = AND v3485(0xffffffff), v347f(0x451f)
    0x348b: v348b_0 = CALLPRIVATE v348a(0x451f), vf0f, v347e, v343b(0x348c)

    Begin block 0x348c
    prev=[0x343a], succ=[0x3521]
    =================================
    0x348d: v348d(0x11) = CONST 
    0x348f: v348f(0x0) = CONST 
    0x3491: v3491 = CALLER 
    0x3492: v3492(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x34a7: v34a7 = AND v3492(0xffffffffffffffffffffffffffffffffffffffff), v3491
    0x34a8: v34a8(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x34bd: v34bd = AND v34a8(0xffffffffffffffffffffffffffffffffffffffff), v34a7
    0x34bf: MSTORE v348f(0x0), v34bd
    0x34c0: v34c0(0x20) = CONST 
    0x34c2: v34c2(0x20) = ADD v34c0(0x20), v348f(0x0)
    0x34c5: MSTORE v34c2(0x20), v348d(0x11)
    0x34c6: v34c6(0x20) = CONST 
    0x34c8: v34c8(0x40) = ADD v34c6(0x20), v34c2(0x20)
    0x34c9: v34c9(0x0) = CONST 
    0x34cb: v34cb = SHA3 v34c9(0x0), v34c8(0x40)
    0x34ce: SSTORE v34cb, v348b_0
    0x34d0: v34d0(0x3521) = CONST 
    0x34d4: v34d4(0x11) = CONST 
    0x34d6: v34d6(0x0) = CONST 
    0x34d9: v34d9(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x34ee: v34ee = AND v34d9(0xffffffffffffffffffffffffffffffffffffffff), vf05
    0x34ef: v34ef(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3504: v3504 = AND v34ef(0xffffffffffffffffffffffffffffffffffffffff), v34ee
    0x3506: MSTORE v34d6(0x0), v3504
    0x3507: v3507(0x20) = CONST 
    0x3509: v3509(0x20) = ADD v3507(0x20), v34d6(0x0)
    0x350c: MSTORE v3509(0x20), v34d4(0x11)
    0x350d: v350d(0x20) = CONST 
    0x350f: v350f(0x40) = ADD v350d(0x20), v3509(0x20)
    0x3510: v3510(0x0) = CONST 
    0x3512: v3512 = SHA3 v3510(0x0), v350f(0x40)
    0x3513: v3513 = SLOAD v3512
    0x3514: v3514(0x44ce) = CONST 
    0x351a: v351a(0xffffffff) = CONST 
    0x351f: v351f(0x44ce) = AND v351a(0xffffffff), v3514(0x44ce)
    0x3520: v3520_0 = CALLPRIVATE v351f(0x44ce), vf0f, v3513, v34d0(0x3521)

    Begin block 0x3521
    prev=[0x348c], succ=[0xf1f]
    =================================
    0x3522: v3522(0x11) = CONST 
    0x3524: v3524(0x0) = CONST 
    0x3527: v3527(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x353c: v353c = AND v3527(0xffffffffffffffffffffffffffffffffffffffff), vf05
    0x353d: v353d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3552: v3552 = AND v353d(0xffffffffffffffffffffffffffffffffffffffff), v353c
    0x3554: MSTORE v3524(0x0), v3552
    0x3555: v3555(0x20) = CONST 
    0x3557: v3557(0x20) = ADD v3555(0x20), v3524(0x0)
    0x355a: MSTORE v3557(0x20), v3522(0x11)
    0x355b: v355b(0x20) = CONST 
    0x355d: v355d(0x40) = ADD v355b(0x20), v3557(0x20)
    0x355e: v355e(0x0) = CONST 
    0x3560: v3560 = SHA3 v355e(0x0), v355d(0x40)
    0x3563: SSTORE v3560, v3520_0
    0x3566: v3566(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x357b: v357b = AND v3566(0xffffffffffffffffffffffffffffffffffffffff), vf05
    0x357c: v357c = CALLER 
    0x357d: v357d(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x3592: v3592 = AND v357d(0xffffffffffffffffffffffffffffffffffffffff), v357c
    0x3593: v3593(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef) = CONST 
    0x35b5: v35b5(0x40) = CONST 
    0x35b7: v35b7 = MLOAD v35b5(0x40)
    0x35bb: MSTORE v35b7, vf0f
    0x35bc: v35bc(0x20) = CONST 
    0x35be: v35be = ADD v35bc(0x20), v35b7
    0x35c2: v35c2(0x40) = CONST 
    0x35c4: v35c4 = MLOAD v35c2(0x40)
    0x35c7: v35c7 = SUB v35be, v35c4
    0x35c9: LOG3 v35c4, v35c7, v3593(0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef), v3592, v357b
    0x35ca: v35ca(0x1) = CONST 
    0x35d2: JUMP ved4(0xf1f)

    Begin block 0xf1f
    prev=[0x3521], succ=[]
    =================================
    0xf20: vf20(0x40) = CONST 
    0xf22: vf22 = MLOAD vf20(0x40)
    0xf25: vf25 = ISZERO v35ca(0x1)
    0xf26: vf26 = ISZERO vf25
    0xf27: vf27 = ISZERO vf26
    0xf28: vf28 = ISZERO vf27
    0xf2a: MSTORE vf22, vf28
    0xf2b: vf2b(0x20) = CONST 
    0xf2d: vf2d = ADD vf2b(0x20), vf22
    0xf31: vf31(0x40) = CONST 
    0xf33: vf33 = MLOAD vf31(0x40)
    0xf36: vf36 = SUB vf2d, vf33
    0xf38: RETURN vf33, vf36

}

function advisorVestingSupplyPerTime()() public {
    Begin block 0xf39
    prev=[], succ=[0xf41, 0xf45]
    =================================
    0xf3a: vf3a = CALLVALUE 
    0xf3c: vf3c = ISZERO vf3a
    0xf3d: vf3d(0xf45) = CONST 
    0xf40: JUMPI vf3d(0xf45), vf3c

    Begin block 0xf41
    prev=[0xf39], succ=[]
    =================================
    0xf41: vf41(0x0) = CONST 
    0xf44: REVERT vf41(0x0), vf41(0x0)

    Begin block 0xf45
    prev=[0xf39], succ=[0x35d3]
    =================================
    0xf47: vf47(0xf4e) = CONST 
    0xf4a: vf4a(0x35d3) = CONST 
    0xf4d: JUMP vf4a(0x35d3)

    Begin block 0x35d3
    prev=[0xf45], succ=[0xf4e]
    =================================
    0x35d4: v35d4(0xde0b6b3a7640000) = CONST 
    0x35dd: v35dd(0x29df4ca0) = CONST 
    0x35e2: v35e2(0x24518294efd5a164e800000) = MUL v35dd(0x29df4ca0), v35d4(0xde0b6b3a7640000)
    0x35e4: JUMP vf47(0xf4e)

    Begin block 0xf4e
    prev=[0x35d3], succ=[]
    =================================
    0xf4f: vf4f(0x40) = CONST 
    0xf51: vf51 = MLOAD vf4f(0x40)
    0xf55: MSTORE vf51, v35e2(0x24518294efd5a164e800000)
    0xf56: vf56(0x20) = CONST 
    0xf58: vf58 = ADD vf56(0x20), vf51
    0xf5c: vf5c(0x40) = CONST 
    0xf5e: vf5e = MLOAD vf5c(0x40)
    0xf61: vf61 = SUB vf58, vf5e
    0xf63: RETURN vf5e, vf61

}

function maxSaleSupply()() public {
    Begin block 0xf64
    prev=[], succ=[0xf6c, 0xf70]
    =================================
    0xf65: vf65 = CALLVALUE 
    0xf67: vf67 = ISZERO vf65
    0xf68: vf68(0xf70) = CONST 
    0xf6b: JUMPI vf68(0xf70), vf67

    Begin block 0xf6c
    prev=[0xf64], succ=[]
    =================================
    0xf6c: vf6c(0x0) = CONST 
    0xf6f: REVERT vf6c(0x0), vf6c(0x0)

    Begin block 0xf70
    prev=[0xf64], succ=[0x35e5]
    =================================
    0xf72: vf72(0xf79) = CONST 
    0xf75: vf75(0x35e5) = CONST 
    0xf78: JUMP vf75(0x35e5)

    Begin block 0x35e5
    prev=[0xf70], succ=[0xf79]
    =================================
    0x35e6: v35e6(0xde0b6b3a7640000) = CONST 
    0x35ef: v35ef(0x4946c6180) = CONST 
    0x35f5: v35f5(0x3f8ea484a3b5da7096000000) = MUL v35ef(0x4946c6180), v35e6(0xde0b6b3a7640000)
    0x35f7: JUMP vf72(0xf79)

    Begin block 0xf79
    prev=[0x35e5], succ=[]
    =================================
    0xf7a: vf7a(0x40) = CONST 
    0xf7c: vf7c = MLOAD vf7a(0x40)
    0xf80: MSTORE vf7c, v35f5(0x3f8ea484a3b5da7096000000)
    0xf81: vf81(0x20) = CONST 
    0xf83: vf83 = ADD vf81(0x20), vf7c
    0xf87: vf87(0x40) = CONST 
    0xf89: vf89 = MLOAD vf87(0x40)
    0xf8c: vf8c = SUB vf83, vf89
    0xf8e: RETURN vf89, vf8c

}

function teamVestingTime()() public {
    Begin block 0xf8f
    prev=[], succ=[0xf97, 0xf9b]
    =================================
    0xf90: vf90 = CALLVALUE 
    0xf92: vf92 = ISZERO vf90
    0xf93: vf93(0xf9b) = CONST 
    0xf96: JUMPI vf93(0xf9b), vf92

    Begin block 0xf97
    prev=[0xf8f], succ=[]
    =================================
    0xf97: vf97(0x0) = CONST 
    0xf9a: REVERT vf97(0x0), vf97(0x0)

    Begin block 0xf9b
    prev=[0xf8f], succ=[0x35f8]
    =================================
    0xf9d: vf9d(0xfa4) = CONST 
    0xfa0: vfa0(0x35f8) = CONST 
    0xfa3: JUMP vfa0(0x35f8)

    Begin block 0x35f8
    prev=[0xf9b], succ=[0xfa4]
    =================================
    0x35f9: v35f9(0x10) = CONST 
    0x35fc: JUMP vf9d(0xfa4)

    Begin block 0xfa4
    prev=[0x35f8], succ=[]
    =================================
    0xfa5: vfa5(0x40) = CONST 
    0xfa7: vfa7 = MLOAD vfa5(0x40)
    0xfab: MSTORE vfa7, v35f9(0x10)
    0xfac: vfac(0x20) = CONST 
    0xfae: vfae = ADD vfac(0x20), vfa7
    0xfb2: vfb2(0x40) = CONST 
    0xfb4: vfb4 = MLOAD vfb2(0x40)
    0xfb7: vfb7 = SUB vfae, vfb4
    0xfb9: RETURN vfb4, vfb7

}

function teamVestingTimeAtSupply(uint256)() public {
    Begin block 0xfba
    prev=[], succ=[0xfc2, 0xfc6]
    =================================
    0xfbb: vfbb = CALLVALUE 
    0xfbd: vfbd = ISZERO vfbb
    0xfbe: vfbe(0xfc6) = CONST 
    0xfc1: JUMPI vfbe(0xfc6), vfbd

    Begin block 0xfc2
    prev=[0xfba], succ=[]
    =================================
    0xfc2: vfc2(0x0) = CONST 
    0xfc5: REVERT vfc2(0x0), vfc2(0x0)

    Begin block 0xfc6
    prev=[0xfba], succ=[0xfd9, 0xfdd]
    =================================
    0xfc8: vfc8(0xff3) = CONST 
    0xfcb: vfcb(0x4) = CONST 
    0xfce: vfce = CALLDATASIZE 
    0xfcf: vfcf = SUB vfce, vfcb(0x4)
    0xfd0: vfd0(0x20) = CONST 
    0xfd3: vfd3 = LT vfcf, vfd0(0x20)
    0xfd4: vfd4 = ISZERO vfd3
    0xfd5: vfd5(0xfdd) = CONST 
    0xfd8: JUMPI vfd5(0xfdd), vfd4

    Begin block 0xfd9
    prev=[0xfc6], succ=[]
    =================================
    0xfd9: vfd9(0x0) = CONST 
    0xfdc: REVERT vfd9(0x0), vfd9(0x0)

    Begin block 0xfdd
    prev=[0xfc6], succ=[0x35fd]
    =================================
    0xfdf: vfdf = ADD vfcb(0x4), vfcf
    0xfe3: vfe3 = CALLDATALOAD vfcb(0x4)
    0xfe5: vfe5(0x20) = CONST 
    0xfe7: vfe7 = ADD vfe5(0x20), vfcb(0x4)
    0xfef: vfef(0x35fd) = CONST 
    0xff2: JUMP vfef(0x35fd)

    Begin block 0x35fd
    prev=[0xfdd], succ=[0xff3]
    =================================
    0x35fe: v35fe(0x15) = CONST 
    0x3600: v3600(0x20) = CONST 
    0x3602: MSTORE v3600(0x20), v35fe(0x15)
    0x3604: v3604(0x0) = CONST 
    0x3606: MSTORE v3604(0x0), vfe3
    0x3607: v3607(0x40) = CONST 
    0x3609: v3609(0x0) = CONST 
    0x360b: v360b = SHA3 v3609(0x0), v3607(0x40)
    0x360c: v360c(0x0) = CONST 
    0x3612: v3612 = SLOAD v360b
    0x3614: JUMP vfc8(0xff3)

    Begin block 0xff3
    prev=[0x35fd], succ=[]
    =================================
    0xff4: vff4(0x40) = CONST 
    0xff6: vff6 = MLOAD vff4(0x40)
    0xffa: MSTORE vff6, v3612
    0xffb: vffb(0x20) = CONST 
    0xffd: vffd = ADD vffb(0x20), vff6
    0x1001: v1001(0x40) = CONST 
    0x1003: v1003 = MLOAD v1001(0x40)
    0x1006: v1006 = SUB vffd, v1003
    0x1008: RETURN v1003, v1006

}

