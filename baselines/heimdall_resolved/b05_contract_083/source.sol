// SPDX-License-Identifier: MIT
pragma solidity >=0.8.0;

/// @title            Decompiled Contract
/// @author           Jonathan Becker <jonathan@jbecker.dev>
/// @custom:version   heimdall-rs v0.9.2
///
/// @notice           This contract was decompiled using the heimdall-rs decompiler.
///                     It was generated directly by tracing the EVM opcodes from this contract.
///                     As a result, it may not compile or even be valid solidity code.
///                     Despite this, it should be obvious what each function does. Overall
///                     logic should have been preserved throughout decompiling.
///
/// @custom:github    You can find the open-source decompiler here:
///                       https://heimdall.rs

contract DecompiledContract {
    mapping(bytes32 => bytes32) storage_map_a;
    mapping(bytes32 => bytes32) storage_map_e;
    address public feeAccount;
    address public getOwner;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public inactivityReleasePeriod;
    
    event SetOwner(address, address);
    event Deposit(address, address, uint256, uint256);
    
    /// @custom:selector    0x338b5dea
    /// @custom:signature   depositToken(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function depositToken(address arg0, uint256 arg1) public {
        var_a = address(msg.sender);
        require((arg1 + storage_map_a[var_a]) < storage_map_a[var_a]);
        require(!(arg1 + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = arg1 + storage_map_a[var_a];
        storage_map_a[var_a] = block.number;
        uint256 var_c = 0;
        address var_e = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_c ether }gasprice_bit_ether(var_e); // call
        require(var_h.length);
        var_a = address(msg.sender);
        emit Deposit(address(arg0), address(msg.sender), arg1, storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xd05c78da
    /// @custom:signature   safeMul(uint256 arg0, uint256 arg1) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function safeMul(uint256 arg0, uint256 arg1) public pure returns (uint256) {
        require(!arg0);
        require(arg0);
        require(((arg1 * arg0) / arg0) == arg1);
        return arg1 * arg0;
    }
    
    /// @custom:selector    0xa293d1e8
    /// @custom:signature   safeSub(uint256 arg0, uint256 arg1) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function safeSub(uint256 arg0, uint256 arg1) public pure returns (uint256) {
        require(!arg1 > arg0);
        return arg0 - arg1;
    }
    
    /// @custom:selector    0xf3fef3a3
    /// @custom:signature   withdraw(address arg0, uint256 arg1) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function withdraw(address arg0, uint256 arg1) public view {
        address var_a = address(msg.sender);
        require(!storage_map_a[var_a] > block.number);
        require(!(block.number - storage_map_a[var_a]) < inactivityReleasePeriod);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] < arg1);
    }
    
    /// @custom:selector    0x3823d66c
    /// @custom:signature   withdrawn(bytes32 arg0) public view returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdrawn(bytes32 arg0) public view returns (bool) {
        uint256 var_b = arg0;
        return !(!bytes1(storage_map_e[var_b]));
    }
    
    /// @custom:selector    0xb12de559
    /// @custom:signature   invalidateOrdersBefore(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function invalidateOrdersBefore(address arg0, uint256 arg1) public {
        require(address(getOwner) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a]));
        var_a = address(arg0);
        require(!arg1 < storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        require(address(getOwner) == (address(msg.sender)));
    }
    
    /// @custom:selector    0xf7213db6
    /// @custom:signature   orderFills(bytes32 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function orderFills(bytes32 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x2295115b
    /// @custom:signature   adminWithdraw(address arg0, uint256 arg1, address arg2, uint256 arg3, uint8 arg4, bytes32 arg5, bytes32 arg6, uint256 arg7) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg5 ["uint256", "bytes32", "int256"]
    /// @param              arg6 ["uint256", "bytes32", "int256"]
    /// @param              arg7 ["uint256", "bytes32", "int256"]
    function adminWithdraw(address arg0, uint256 arg1, address arg2, uint256 arg3, uint8 arg4, bytes32 arg5, bytes32 arg6, uint256 arg7) public {
        require(address(getOwner) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a]));
        var_a = keccak256(var_h);
        require(!bytes1(storage_map_a[var_a]));
        var_a = keccak256(var_h);
        storage_map_a[var_a] = 0x01 | (uint248(storage_map_a[var_a]));
        address var_o = ecrecover(keccak256(var_h), bytes1(arg4), arg5, arg6);
        require(var_o);
        require(address(var_o) == (address(arg2)));
        require(!arg7 > 0xb1a2bc2ec50000);
        var_a = address(arg2);
        require(!storage_map_a[var_a] < arg1);
        var_a = address(arg2);
        require(!arg1 > storage_map_a[var_a]);
        var_a = address(arg2);
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        if (!0xb1a2bc2ec50000) {
            require(!0xb1a2bc2ec50000);
            require(!0xb1a2bc2ec50000);
            require(0x0de0b6b3a7640000);
        }
        require(0xb1a2bc2ec50000);
        require(((arg1 * 0xb1a2bc2ec50000) / 0xb1a2bc2ec50000) == arg1);
        var_a = address(arg2);
        require(!storage_map_a[var_a] < arg1);
        require(address(getOwner) == (address(msg.sender)));
    }
    
    /// @custom:selector    0x508493bc
    /// @custom:signature   tokens(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function tokens(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0xf7888aec
    /// @custom:signature   balanceOf(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x0674763c
    /// @custom:signature   Unresolved_0674763c(uint256 arg0) public pure
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_0674763c(uint256 arg0) public pure {
        require(arg0);
    }
    
    /// @custom:selector    0x4b0bddd2
    /// @custom:signature   Unresolved_4b0bddd2(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4b0bddd2(address arg0, uint256 arg1) public {
        require(address(getOwner) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_a[var_a] = arg1 | (uint248(storage_map_a[var_a]));
    }
    
    /// @custom:selector    0xdd93c74a
    /// @custom:signature   setInactivityReleasePeriod(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setInactivityReleasePeriod(uint256 arg0) public returns (bool) {
        require(address(getOwner) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a]));
        require(!arg0 > 0x0f4240);
        inactivityReleasePeriod = arg0;
        return 0x01;
        require(address(getOwner) == (address(msg.sender)));
    }
    
    /// @custom:selector    0x429b62e5
    /// @custom:signature   admins(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function admins(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_e[var_b]));
    }
    
    /// @custom:selector    0x254dcfe2
    /// @custom:signature   lastActiveTransaction(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function lastActiveTransaction(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x83dbb27b
    /// @custom:signature   invalidOrder(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function invalidOrder(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0xe6cb9013
    /// @custom:signature   safeAdd(uint256 arg0, uint256 arg1) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function safeAdd(uint256 arg0, uint256 arg1) public pure returns (uint256) {
        require((arg1 + arg0) < arg0);
        require(!(arg1 + arg0) < arg0);
        return arg1 + arg0;
    }
    
    /// @custom:selector    0xef343588
    /// @custom:signature   Unresolved_ef343588() public
    function Unresolved_ef343588() public {
        var_a = var_a + 0x80;
        var_b = msg.data[452:580];
        require(address(getOwner) == (address(msg.sender)));
        address var_c = address(msg.sender);
        require(bytes1(storage_map_f[var_c]));
        var_c = address(var_e);
        require(!storage_map_f[var_c] > (var_f));
        var_a = 0x20 + var_a;
        address var_u = ecrecover(keccak256(var_b), bytes1(var_a.length), var_a.length, var_v);
        require(var_u);
        require(address(var_u) == (address(var_e)));
        var_a = 0x20 + var_a;
        address var_u = ecrecover(keccak256(var_b), bytes1(var_k), var_e, var_f);
        require(var_u);
        require(address(var_u) == (address(var_f)));
        var_c = keccak256(var_b);
        require(!bytes1(storage_map_f[var_c]));
        var_c = keccak256(var_b);
        storage_map_f[var_c] = 0x01 | (uint248(storage_map_f[var_c]));
        require(!(var_ab) > 0x016345785d8a0000);
        require(!(var_ad) > 0x016345785d8a0000);
        var_c = keccak256(var_b);
        require(var_af + storage_map_f[var_c] < storage_map_f[var_c]);
        require(!(var_af + storage_map_f[var_c]) < storage_map_f[var_c]);
        require(!(var_af + storage_map_f[var_c]) > var_a.length);
        var_c = address(var_f);
        require(!storage_map_f[var_c] < (var_w));
        require(!var_k);
        require(var_k);
        require(address(getOwner) == (address(msg.sender)));
    }
    
    /// @custom:selector    0xd0e30db0
    /// @custom:signature   deposit() public payable
    function deposit() public payable {
        address var_a = address(msg.sender);
        require((msg.value + storage_map_a[var_a]) < storage_map_a[var_a]);
        require(!(msg.value + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = msg.value + storage_map_a[var_a];
        storage_map_a[var_a] = block.number;
        var_a = address(msg.sender);
        emit Deposit(0, address(msg.sender), msg.value, storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xd5813323
    /// @custom:signature   traded(bytes32 arg0) public view returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function traded(bytes32 arg0) public view returns (bool) {
        uint256 var_b = arg0;
        return !(!bytes1(storage_map_e[var_b]));
    }
    
    /// @custom:selector    0x13af4035
    /// @custom:signature   setOwner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setOwner(address arg0) public {
        require(address(getOwner) == (address(msg.sender)));
        emit SetOwner(address(getOwner), address(arg0));
        getOwner = (address(arg0)) | (uint96(getOwner));
    }
}