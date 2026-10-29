// ---- Gigahorse recovered facts ----
// Contract: b05_contract_154
// NOTE: proxy contract - no public functions recovered by Gigahorse; likely a delegatecall proxy.
// Public functions: none recovered
// Storage (3 entries):
//   slot 0x0, bytes 0-19, width 20 bytes (address-sized)   [stor0x0_0_19]
//   slot 0x1, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
//   slot 0x2, type: mapping (uint256 => uint256)   [from StorageOffset_Type]
// ---- Gigahorse TAC ----
function __function_selector__() public {
    Begin block 0x0
    prev=[], succ=[0x54, 0xbd]
    =================================
    0x0: v0(0x80) = CONST 
    0x2: v2(0x40) = CONST 
    0x6: MSTORE v2(0x40), v0(0x80)
    0x7: v7(0x0) = CONST 
    0xa: va = SLOAD v7(0x0)
    0xf: vf(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x24: v24 = AND vf(0xffffffffffffffffffffffffffffffffffffffff), va
    0x26: v26(0xa) = CONST 
    0x28: v28 = CALLVALUE 
    0x29: v29 = DIV v28, v26(0xa)
    0x2b: v2b = ISZERO v29
    0x2c: v2c(0x8fc) = CONST 
    0x2f: v2f = MUL v2c(0x8fc), v2b
    0x38: v38 = CALL v2f, v24, v29, v0(0x80), v7(0x0), v0(0x80), v7(0x0)
    0x3b: v3b = CALLER 
    0x3c: v3c(0x0) = CONST 
    0x40: MSTORE v3c(0x0), v3b
    0x41: v41(0x1) = CONST 
    0x43: v43(0x20) = CONST 
    0x45: MSTORE v43(0x20), v41(0x1)
    0x46: v46(0x40) = CONST 
    0x49: v49 = SHA3 v3c(0x0), v46(0x40)
    0x4a: v4a = SLOAD v49
    0x4b: v4b = ISZERO v4a
    0x4e: v4e(0xbd) = CONST 
    0x53: JUMPI v4e(0xbd), v4b

    Begin block 0x54
    prev=[0x0], succ=[0xbd]
    =================================
    0x54: v54 = CALLER 
    0x55: v55(0x0) = CONST 
    0x59: MSTORE v55(0x0), v54
    0x5a: v5a(0x2) = CONST 
    0x5c: v5c(0x20) = CONST 
    0x60: MSTORE v5c(0x20), v5a(0x2)
    0x61: v61(0x40) = CONST 
    0x65: v65 = SHA3 v55(0x0), v61(0x40)
    0x66: v66 = SLOAD v65
    0x67: v67(0x1) = CONST 
    0x6b: MSTORE v5c(0x20), v67(0x1)
    0x6e: v6e = SHA3 v55(0x0), v61(0x40)
    0x6f: v6f = SLOAD v6e
    0x73: v73(0x170c) = CONST 
    0x77: v77(0x64) = CONST 
    0x79: v79(0x7) = CONST 
    0x7d: v7d = MUL v6f, v79(0x7)
    0x7e: v7e = DIV v7d, v77(0x64)
    0x7f: v7f = NUMBER 
    0x83: v83 = SUB v7f, v66
    0x84: v84 = MUL v83, v7e
    0x85: v85 = DIV v84, v73(0x170c)
    0x89: v89(0xffffffffffffffffffffffffffffffffffffffff) = CONST 
    0x9e: v9e = AND v89(0xffffffffffffffffffffffffffffffffffffffff), v54
    0x9f: v9f(0x8fc) = CONST 
    0xa5: va5 = ISZERO v85
    0xa6: va6 = MUL va5, v9f(0x8fc)
    0xa8: va8(0x40) = CONST 
    0xaa: vaa = MLOAD va8(0x40)
    0xab: vab(0x0) = CONST 
    0xad: vad(0x40) = CONST 
    0xaf: vaf = MLOAD vad(0x40)
    0xb2: vb2 = SUB vaa, vaf
    0xb7: vb7 = CALL va6, v9e, v85, vaf, vb2, vaf, vab(0x0)
    0x228: v228(0xbd) = CONST 
    0x248: JUMP v228(0xbd)

    Begin block 0xbd
    prev=[0x0, 0x54], succ=[]
    =================================
    0xc0: vc0 = CALLER 
    0xc1: vc1(0x0) = CONST 
    0xc5: MSTORE vc1(0x0), vc0
    0xc6: vc6(0x2) = CONST 
    0xc8: vc8(0x20) = CONST 
    0xcc: MSTORE vc8(0x20), vc6(0x2)
    0xcd: vcd(0x40) = CONST 
    0xd1: vd1 = SHA3 vc1(0x0), vcd(0x40)
    0xd2: vd2 = NUMBER 
    0xd4: SSTORE vd1, vd2
    0xd5: vd5(0x1) = CONST 
    0xd9: MSTORE vc8(0x20), vd5(0x1)
    0xdb: vdb = SHA3 vc1(0x0), vcd(0x40)
    0xdd: vdd = SLOAD vdb
    0xde: vde = CALLVALUE 
    0xdf: vdf = ADD vde, vdd
    0xe1: SSTORE vdb, vdf
    0xe2: STOP 

}

