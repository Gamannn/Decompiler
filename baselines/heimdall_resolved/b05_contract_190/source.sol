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
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_a;
    bool public enabled;
    address public creator;
    bytes public getReserveBalances;
    uint256 public collectedFees;
    uint32 public issuedSupplyRatio;
    
    event Sell(address, uint256, uint256);
    event Buy(address, uint256, uint256);
    
    /// @custom:selector    0xbd8caabf
    /// @custom:signature   setVirtualReserveBalance(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setVirtualReserveBalance(uint256 arg0) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(bytes1(storage_map_a[var_a] / 0x01));
        getReserveBalances = arg0;
        require(address(creator / 0x01) == (address(msg.sender)));
        getReserveBalances = arg0;
    }
    
    /// @custom:selector    0xa3907d71
    /// @custom:signature   enable() public
    function enable() public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(bytes1(storage_map_a[var_a] / 0x01));
        enabled = (0x01 * 0x01) | (uint248(enabled));
        require(address(creator / 0x01) == (address(msg.sender)));
        enabled = (0x01 * 0x01) | (uint248(enabled));
    }
    
    /// @custom:selector    0x3bed33ce
    /// @custom:signature   withdrawEther(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdrawEther(uint256 arg0) public {
        require(address(creator / 0x01) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
    }
    
    /// @custom:selector    0x2f2770db
    /// @custom:signature   disable() public
    function disable() public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(bytes1(storage_map_a[var_a] / 0x01));
        enabled = (0 * 0x01) | (uint248(enabled));
        require(address(creator / 0x01) == (address(msg.sender)));
        enabled = (0 * 0x01) | (uint248(enabled));
    }
    
    /// @custom:selector    0xeff841d1
    /// @custom:signature   Unresolved_eff841d1(uint32 arg0) public
    /// @param              arg0 ["uint32", "bytes4", "int32"]
    function Unresolved_eff841d1(uint32 arg0) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(!arg0 > 0);
        require(!arg0 > 0x0f4240);
        issuedSupplyRatio = (uint32(arg0) * 0x010000000000000000000000000000000000000000) | (uint224(issuedSupplyRatio));
        require(arg0 > 0);
        issuedSupplyRatio = (uint32(arg0) * 0x010000000000000000000000000000000000000000) | (uint224(issuedSupplyRatio));
        require(address(creator / 0x01) == (address(msg.sender)));
    }
    
    /// @custom:selector    0x98ea5fca
    /// @custom:signature   depositEther() public view
    function depositEther() public view {
        require(address(creator / 0x01) == (address(msg.sender)));
    }
    
    /// @custom:selector    0xd79875eb
    /// @custom:signature   sell(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function sell(uint256 arg0, uint256 arg1) public {
        address var_b = address(this);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }totalSupply(); // call
        require(!ret0.length < 0x20);
        require(uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(issuedSupplyRatio / 0x01).code.length);
        (bool success, bytes memory ret0) = address(issuedSupplyRatio / 0x01).{ value: 0 ether }Unresolved_49f9b0f7(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        require(bytes1(enabled / 0x01));
        require(!(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) < arg1);
        require(!(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) > (address(this).balance));
        var_b = address(msg.sender);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length);
        require(0x0f4240);
        collectedFees = collectedFees + ((var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000)) / 0x0f4240);
        emit Sell(address(msg.sender), arg0, var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
    }
    
    /// @custom:selector    0x8f4ffcb1
    /// @custom:signature   Unresolved_8f4ffcb1(address arg0, uint256 arg1, address arg2, uint256 arg3) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_8f4ffcb1(address arg0, uint256 arg1, address arg2, uint256 arg3) public {
        address var_b = address(this);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }totalSupply(); // call
        require(!ret0.length < 0x20);
        require(uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(issuedSupplyRatio / 0x01).code.length);
        (bool success, bytes memory ret0) = address(issuedSupplyRatio / 0x01).{ value: 0 ether }Unresolved_49f9b0f7(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        require(bytes1(enabled / 0x01));
        require(!(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) < 0);
        require(!(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) > (address(this).balance));
        var_b = address(arg0);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length);
        require(0x0f4240);
        collectedFees = collectedFees + ((var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000)) / 0x0f4240);
        emit Sell(address(arg0), arg1, var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
        (bool success, bytes memory ret0) = address(arg0).transfer(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
    }
    
    /// @custom:selector    0xdd49756e
    /// @custom:signature   depositTokens(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function depositTokens(uint256 arg0) public {
        require(address(creator / 0x01) == (address(msg.sender)));
        address var_b = address(msg.sender);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0x429b62e5
    /// @custom:signature   admins(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function admins(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_g[var_b] / 0x01));
    }
    
    /// @custom:selector    0xfa62a1ff
    /// @custom:signature   revokeAdminStatus(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function revokeAdminStatus(address arg0) public {
        require(address(creator / 0x01) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_a[var_a] = (0 * 0x01) | (uint248(storage_map_a[var_a]));
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   changeOwner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeOwner(address arg0) public {
        require(address(creator / 0x01) == (address(msg.sender)));
        creator = (address(arg0) * 0x01) | (uint96(creator));
    }
    
    /// @custom:selector    0xd96a094a
    /// @custom:signature   buy(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function buy(uint256 arg0) public payable {
        address var_b = address(this);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }totalSupply(); // call
        require(!ret0.length < 0x20);
        require(uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(issuedSupplyRatio / 0x01).code.length);
        (bool success, bytes memory ret0) = address(issuedSupplyRatio / 0x01).{ value: 0 ether }Unresolved_29a00e7c(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        require(bytes1(enabled / 0x01));
        require(!(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) < arg0);
        var_b = address(this);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length < (var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)));
        require(0x0f4240);
        collectedFees = collectedFees + ((msg.value * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240);
        emit Buy(address(msg.sender), msg.value, var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
        var_b = address(msg.sender);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }many_msg_babbage(var_b); // call
    }
    
    /// @custom:selector    0x35bb3e16
    /// @custom:signature   grantAdmin(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function grantAdmin(address arg0) public {
        require(address(creator / 0x01) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_a[var_a] = (0x01 * 0x01) | (uint248(storage_map_a[var_a]));
    }
    
    /// @custom:selector    0xf8eb5fc5
    /// @custom:signature   getSalePrice(uint256 arg0) public returns (uint32)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getSalePrice(uint256 arg0) public returns (uint32) {
        address var_b = address(this);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }totalSupply(); // call
        require(!ret0.length < 0x20);
        require(uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(issuedSupplyRatio / 0x01).code.length);
        (bool success, bytes memory ret0) = address(issuedSupplyRatio / 0x01).{ value: 0 ether }Unresolved_49f9b0f7(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        require(!(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) > (address(this).balance));
        return var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240);
        return address(this).balance;
    }
    
    /// @custom:selector    0xcee96f49
    /// @custom:signature   Unresolved_cee96f49(uint32 arg0) public
    /// @param              arg0 ["uint32", "bytes4", "int32"]
    function Unresolved_cee96f49(uint32 arg0) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(address(creator / 0x01) == (address(msg.sender)));
        require(arg0 > 0);
        issuedSupplyRatio = (uint32(arg0) * 0x0100000000000000000000000000000000000000000000000000000000) | (uint224(issuedSupplyRatio));
    }
    
    /// @custom:selector    0x315a095d
    /// @custom:signature   withdrawTokens(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdrawTokens(uint256 arg0) public {
        require(address(creator / 0x01) == (address(msg.sender)));
        address var_b = address(msg.sender);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
    }
    
    /// @custom:selector    0x69fe0e2d
    /// @custom:signature   Unresolved_69fe0e2d(uint32 arg0) public
    /// @param              arg0 ["uint32", "bytes4", "int32"]
    function Unresolved_69fe0e2d(uint32 arg0) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(address(creator / 0x01) == (address(msg.sender)));
        require(arg0 < 0);
        require(!arg0 < 0);
        issuedSupplyRatio = (uint32(arg0) * 0x01000000000000000000000000000000000000000000000000) | (uint224(issuedSupplyRatio));
    }
    
    /// @custom:selector    0x63f8a211
    /// @custom:signature   sellOneStep(uint256 arg0, uint256 arg1, address arg2) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    function sellOneStep(uint256 arg0, uint256 arg1, address arg2) public {
        address var_b = address(this);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }totalSupply(); // call
        require(!ret0.length < 0x20);
        require(uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(issuedSupplyRatio / 0x01).code.length);
        (bool success, bytes memory ret0) = address(issuedSupplyRatio / 0x01).{ value: 0 ether }Unresolved_49f9b0f7(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        require(bytes1(enabled / 0x01));
        require(!(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) < arg1);
        require(!(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) > (address(this).balance));
        var_b = address(arg2);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length);
        require(0x0f4240);
        collectedFees = collectedFees + ((var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000)) / 0x0f4240);
        emit Sell(address(arg2), arg0, var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
        (bool success, bytes memory ret0) = address(arg2).transfer(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
    }
    
    /// @custom:selector    0xb9c8464d
    /// @custom:signature   extractFees(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function extractFees(uint256 arg0) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(address(creator / 0x01) == (address(msg.sender)));
        require(!arg0 > collectedFees);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
    }
    
    /// @custom:selector    0xc59d5633
    /// @custom:signature   getPurchasePrice(uint256 arg0) public returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getPurchasePrice(uint256 arg0) public returns (uint256) {
        address var_b = address(this);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }totalSupply(); // call
        require(!ret0.length < 0x20);
        require(uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(issuedSupplyRatio / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(issuedSupplyRatio / 0x01).code.length);
        (bool success, bytes memory ret0) = address(issuedSupplyRatio / 0x01).{ value: 0 ether }Unresolved_29a00e7c(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        var_b = address(this);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(!(var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) > var_c.length);
        var_b = address(this);
        require(address(enabled / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(enabled / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        return var_c.length;
        return var_c.length - ((var_c.length * (uint32(issuedSupplyRatio / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240);
    }
}