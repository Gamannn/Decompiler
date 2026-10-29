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
    string public constant unresolved_06fdde03 = "GLXCoin";
    uint256 public constant unresolved_96a942c7 = 8000000000000000;
    uint256 public constant unresolved_52030899 = 169457;
    uint256 public constant unresolved_313ce567 = 18;
    uint256 public constant unresolved_a81c3bdf = 1362205343907450185401257394704721365167629884690;
    string public constant unresolved_95d89b41 = "GLXC";
    uint256 public constant unresolved_2213c7db = 875;
    uint256 public constant unresolved_dd8d149d = 700;
    uint256 public constant unresolved_37d044cd = 10000000000000000000000000;
    uint256 public constant unresolved_6f7920fd = 50000000000000000000000000;
    
    mapping(bytes32 => bytes32) storage_map_a;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_91b43d13;
    bool public unresolved_b4007cda;
    uint256 public unresolved_7007adc9;
    string public unresolved_54fd4d50;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_d648a647;
    
    event Event_0f6798a5();
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(msg.sender);
        if (storage_map_a[var_a] < arg1) {
            if (storage_map_a[var_a] < arg1) {
                return 0;
                var_a = address(msg.sender);
                storage_map_a[var_a] = storage_map_a[var_a] - arg1;
                var_a = address(arg0);
                storage_map_a[var_a] = storage_map_a[var_a] + arg1;
                emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
                return 0x01;
                if (!arg1 > 0) {
                    var_a = address(msg.sender);
                    storage_map_a[var_a] = storage_map_a[var_a] - arg1;
                    var_a = address(arg0);
                    storage_map_a[var_a] = storage_map_a[var_a] + arg1;
                    emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
                    return 0x01;
                    return 0;
                }
            }
        }
    }
    
    /// @custom:selector    0xa4821719
    /// @custom:signature   Unresolved_a4821719() public view
    function Unresolved_a4821719() public view {
        require(!bytes1(unresolved_b4007cda / 0x01));
        require(!block.number > unresolved_91b43d13);
        require(!msg.value < 0x1c6bf526340000);
        require((unresolved_d648a647 + 0x0295f1) < unresolved_d648a647);
        require(!(unresolved_d648a647 + 0x0295f1) < unresolved_d648a647);
        require(!block.number < (unresolved_d648a647 + 0x0295f1));
        require(!block.number < (unresolved_d648a647 + 0x0295f1));
        require(msg.value == 0);
        require(msg.value);
        require(((msg.value * 0x02bc) / msg.value) == 0x02bc);
        require(msg.value == 0);
        require(msg.value == 0);
        require(msg.value);
        require(msg.value == 0);
    }
    
    /// @custom:selector    0x82222674
    /// @custom:signature   Unresolved_82222674(uint256 arg0) public returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_82222674(uint256 arg0) public returns (uint256) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(arg0 > unresolved_d648a647);
        unresolved_91b43d13 = arg0;
        return unresolved_91b43d13;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        if (storage_map_a[var_a] < arg2) {
            if (storage_map_a[var_a] < arg2) {
                if (storage_map_a[var_a] < arg2) {
                    return 0;
                    var_a = address(arg1);
                    storage_map_a[var_a] = storage_map_a[var_a] + arg2;
                    var_a = address(arg0);
                    storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                    var_a = address(msg.sender);
                    storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                    emit Event_ddf252ad(address(arg0), address(arg1), arg2);
                    return 0x01;
                    if (!arg2 > 0) {
                        var_a = address(arg1);
                        storage_map_a[var_a] = storage_map_a[var_a] + arg2;
                        var_a = address(arg0);
                        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                        var_a = address(msg.sender);
                        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
                        return 0x01;
                        return 0;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x9890220b
    /// @custom:signature   Unresolved_9890220b() public
    function Unresolved_9890220b() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(0xee9b66740ecf1a3e583e61b66c5b8563882b5d12).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x40c10f19
    /// @custom:signature   Unresolved_40c10f19(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_40c10f19(address arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!bytes1(unresolved_b4007cda / 0x01));
        require((unresolved_18160ddd + arg1) < unresolved_18160ddd);
        require(!(unresolved_18160ddd + arg1) < unresolved_18160ddd);
        unresolved_18160ddd = unresolved_18160ddd + arg1;
        require(!unresolved_18160ddd > 0x295be96e64066972000000);
        address var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] + arg1;
        emit Event_0f6798a5(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        if (address(arg0) == 0) {
            unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
        }
    }
}