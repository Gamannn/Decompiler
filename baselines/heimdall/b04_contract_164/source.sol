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
    uint256 unresolved_66ab7970b;
    mapping(bytes32 => bytes32) storage_map_w;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public unresolved_97b79688;
    address store_v;
    uint256 store_x;
    address public unresolved_b87aa131;
    uint256 public unresolved_3a4f6999;
    uint256 public unresolved_8f15024f;
    bytes32 store_s;
    address store_z;
    uint256 public unresolved_e988c4e1;
    uint256 public unresolved_c259e9a7;
    address public unresolved_d605787b;
    bytes32 store_f;
    uint256 public unresolved_2a0b76a9;
    bytes32 store_m;
    mapping(bytes32 => bytes32) storage_map_aa;
    bytes32 store_k;
    uint256 public unresolved_66ab7970;
    uint256 store_y;
    bytes32 store_e;
    bytes32 store_b;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_ef7ace04;
    uint256 public unresolved_ba39cf89;
    bytes32 store_q;
    uint256 public unresolved_1357e1dc;
    
    event Event_c8b770be();
    
    /// @custom:selector    0x50bb1c50
    /// @custom:signature   Unresolved_50bb1c50(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_50bb1c50(uint256 arg0) public view returns (uint256) {
        require(arg0 < store_b);
        var_a = 0x12;
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xa027bf4d
    /// @custom:signature   Unresolved_a027bf4d(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_a027bf4d(uint256 arg0) public view returns (uint256) {
        require(arg0 < store_e);
        var_a = 0x13;
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xa9ff0238
    /// @custom:signature   Unresolved_a9ff0238(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_a9ff0238(uint256 arg0) public view returns (uint256) {
        require(arg0 < store_f);
        var_a = 0x10;
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xa4921fcd
    /// @custom:signature   Unresolved_a4921fcd(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a4921fcd(address arg0) public {
        require(!msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_b87aa131 = (address(arg0)) | (uint96(unresolved_b87aa131));
    }
    
    /// @custom:selector    0xdfcab417
    /// @custom:signature   Unresolved_dfcab417(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_dfcab417(uint256 arg0) public view returns (uint256) {
        require(arg0 < store_k);
        var_a = 0x0e;
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x93ae7dd1
    /// @custom:signature   Unresolved_93ae7dd1(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_93ae7dd1(uint256 arg0) public view returns (uint256) {
        require(arg0 < store_m);
        var_a = 0x0f;
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x7cbc4eb6
    /// @custom:signature   Unresolved_7cbc4eb6(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_7cbc4eb6(uint256 arg0) public view returns (address) {
        require(arg0 < store_q);
        var_a = 0x11;
        return address(storage_map_c[var_a]);
    }
    
    /// @custom:selector    0xd2278261
    /// @custom:signature   Unresolved_d2278261(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d2278261(uint256 arg0) public {
        require(!msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_3a4f6999 = arg0;
    }
    
    /// @custom:selector    0xd0c3454a
    /// @custom:signature   Unresolved_d0c3454a(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d0c3454a(uint256 arg0) public {
        require(!msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_97b79688 = arg0;
    }
    
    /// @custom:selector    0x1cbeae5e
    /// @custom:signature   Unresolved_1cbeae5e(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_1cbeae5e(uint256 arg0) public view returns (address) {
        require(arg0 < store_s);
        var_a = 0x0d;
        return address(storage_map_c[var_a]);
    }
    
    /// @custom:selector    0x3838aed1
    /// @custom:signature   Unresolved_3838aed1() public
    function Unresolved_3838aed1() public {
        require(!msg.sender == (address(unresolved_8da5cb5b)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x68ea307c
    /// @custom:signature   Unresolved_68ea307c(address arg0, uint256 arg1) public payable returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_68ea307c(address arg0, uint256 arg1) public payable returns (uint256) {
        require(!arg1 > 0x0100000000);
        var_c = msg.data[36:36];
        require(msg.sender == (address(unresolved_b87aa131)));
        require(!block.timestamp > unresolved_ef7ace04);
        var_a = var_a + (0x20 + (0x20 * (var_e)));
        require(!var_c);
        var_c = this.code[4612:4612];
        require(var_a.length);
        var_g = var_c;
        require(address(unresolved_d605787b).code.length);
        (bool success, bytes memory ret0) = address(unresolved_d605787b).Unresolved_e7026b23(var_g); // staticcall
        var_a = var_a + (uint248(ret0.length + 0x1f));
        require(!(ret0.length < 0x40), "Error While Executing Payment.");
        require(!(var_a.length > 0x0100000000), "Error While Executing Payment.");
        require(!(((var_a + var_a.length) + 0x20) > (var_a + ret0.length)), "Error While Executing Payment.");
        require(!((var_k > 0x0100000000) | (((var_a + var_a.length) + 0x20) + (var_k * 0x20) > (var_a + ret0.length))), "Error While Executing Payment.");
        require(!(0 < (0x20 * (var_k))), "Error While Executing Payment.");
        var_a = (0x20 * (var_m)) + (0x20 + var_a);
        require(!(var_c), "Error While Executing Payment.");
        require(!(0 < (var_a.length * 0x20)), "Error While Executing Payment.");
        emit Event_c8b770be(msg.sender, 0x40, ((var_a.length * 0x20) + (var_a + 0x60)) - var_a, var_a.length, 0x08, 0x596f7520574f4e21000000000000000000000000000000000000000000000000);
        require(0x64, "Error While Executing Payment.");
        (bool success, bytes memory ret0) = address(arg0).transfer(((address(this).balance * unresolved_2a0b76a9) / 0x64) - unresolved_e988c4e1);
        unresolved_1357e1dc = (((address(this).balance * unresolved_2a0b76a9) / 0x64) - unresolved_e988c4e1) + unresolved_1357e1dc;
        store_s = store_s + 0x01;
        store_v = (address(arg0)) | (uint96(store_v));
        require(var_a.length, "Not enough ETH.");
        store_k = 0x01 + store_k;
        var_t = 0x0e;
        storage_map_w[var_t] = var_u;
        store_m = 0x01 + store_m;
        store_x = ((address(this).balance * unresolved_2a0b76a9) / 0x64) - unresolved_e988c4e1;
        store_f = store_f + 0x01;
        store_y = block.timestamp;
        unresolved_8f15024f = unresolved_8f15024f + (var_c);
        require(!(msg.value < (unresolved_c259e9a7 * (var_c))), "Not enough ETH.");
        var_i = 0x20;
        require(address(unresolved_b87aa131).code.length);
        (bool success, bytes memory ret0) = address(unresolved_b87aa131).{ value: (msg.value * unresolved_e988c4e1) / 0x64 }Unresolved_a33b1260(var_i); // call
        unresolved_ba39cf89 = ((msg.value * unresolved_e988c4e1) / 0x64) + unresolved_ba39cf89;
        return unresolved_66ab7970 * (var_c);
        store_q = store_q + 0x01;
        store_z = (address(arg0)) | (uint96(store_z));
        if (var_a.length) {
            store_b = 0x01 + store_b;
            var_t = 0x12;
            storage_map_aa[var_t] = var_u;
            store_e = store_e + 0x01;
            unresolved_66ab7970b = block.timestamp;
            require(var_a.length);
        }
        assembly { addr := create(0, var_a, 0x60 + ((0x0344 + var_a) - var_a)) }
        require(240);
    }
    
    /// @custom:selector    0x22429085
    /// @custom:signature   Unresolved_22429085(uint256 arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_22429085(uint256 arg0, uint256 arg1, uint256 arg2) public {
        require(!msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_e988c4e1 = arg0;
        unresolved_66ab7970 = arg1;
        unresolved_c259e9a7 = arg2;
    }
}