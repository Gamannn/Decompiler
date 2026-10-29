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
    uint256 public constant unresolved_02d05d3f = 499353337312596015200702043449016239763972374656;
    uint256 public constant unresolved_2a2fbd4b = 20000000000000000000;
    
    mapping(bytes32 => bytes32) storage_map_g;
    uint256 public unresolved_24361cec;
    bool public unresolved_ea083b86;
    uint256 public unresolved_cb43e079;
    address public unresolved_6ad1fe02;
    uint256 public unresolved_c42bb1e4;
    mapping(bytes32 => bytes32) storage_map_i;
    uint256 public unresolved_dd9e7b1b;
    mapping(bytes32 => bytes32) storage_map_j;
    bool public unresolved_52f62195;
    
    
    /// @custom:selector    0x2d48bcec
    /// @custom:signature   Unresolved_2d48bcec(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2d48bcec(address arg0) public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        require(bytes1(unresolved_ea083b86 / 0x01));
        require(!block.number < unresolved_cb43e079);
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        var_a = 0;
        var_c = address(msg.sender);
        uint256 var_d = var_e.length;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
    }
    
    /// @custom:selector    0xf739ba2f
    /// @custom:signature   Unresolved_f739ba2f() public
    function Unresolved_f739ba2f() public {
        require(address(unresolved_6ad1fe02 / 0x01) == 0);
        require(address(msg.sender) == (address(unresolved_52f62195 / 0x01)));
        require(!bytes1(unresolved_52f62195 / 0x010000000000000000000000000000000000000000));
        unresolved_24361cec = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x8a9f8a43
    /// @custom:signature   Unresolved_8a9f8a43(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_8a9f8a43(uint256 arg0) public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        require(unresolved_cb43e079 == 0);
        unresolved_cb43e079 = arg0;
    }
    
    /// @custom:selector    0xf3c7e538
    /// @custom:signature   Unresolved_f3c7e538(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f3c7e538(address arg0) public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        unresolved_52f62195 = (address(arg0) * 0x01) | (uint96(unresolved_52f62195));
    }
    
    /// @custom:selector    0x263c493a
    /// @custom:signature   Unresolved_263c493a(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_263c493a(uint256 arg0) public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        require(!(address(unresolved_6ad1fe02 / 0x01)) == 0);
        require(!unresolved_cb43e079 == 0);
        require(bytes1(unresolved_52f62195 / 0x010000000000000000000000000000000000000000));
        unresolved_ea083b86 = (arg0 * 0x0100) | (uint248(unresolved_ea083b86));
    }
    
    /// @custom:selector    0x81702c34
    /// @custom:signature   Unresolved_81702c34() public
    function Unresolved_81702c34() public {
        require(!bytes1(unresolved_ea083b86 / 0x01));
        var_a = address(msg.sender);
        storage_map_g[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_g[var_a]);
    }
    
    /// @custom:selector    0xc5787fa3
    /// @custom:signature   Unresolved_c5787fa3(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_c5787fa3(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_52f62195 / 0x01)));
        require(!bytes1(unresolved_52f62195 / 0x010000000000000000000000000000000000000000));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0xfcfdbc23
    /// @custom:signature   Unresolved_fcfdbc23(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_fcfdbc23(address arg0) public {
        require(bytes1(unresolved_ea083b86 / 0x01));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        require(!var_e.length == 0);
        require(unresolved_c42bb1e4);
        var_f = address(msg.sender);
        unresolved_c42bb1e4 = unresolved_c42bb1e4 - storage_map_i[var_f];
        var_f = address(msg.sender);
        var_g = 0;
        storage_map_i[var_f] = 0;
        require(0x64);
        var_c = address(msg.sender);
        address var_d = ((storage_map_i[var_f] * var_e.length) / unresolved_c42bb1e4) - ((((storage_map_i[var_f] * var_e.length) / unresolved_c42bb1e4) / 0x64) * 0x02);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_g ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
        var_c = 0x5777c72fb022ddf1185d3e2c7bb858862c134080;
        var_d = ((storage_map_i[var_f] * var_e.length) / unresolved_c42bb1e4) / 0x64;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_g ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
        var_c = address(unresolved_52f62195 / 0x01);
        var_d = ((storage_map_i[var_f] * var_e.length) / unresolved_c42bb1e4) / 0x64;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_g ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   Unresolved_27e235e3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_27e235e3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_j[var_b];
    }
    
    /// @custom:selector    0xf2bee03d
    /// @custom:signature   Unresolved_f2bee03d(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2bee03d(address arg0) public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        require(address(unresolved_6ad1fe02 / 0x01) == 0);
        require(!bytes1(unresolved_ea083b86 / 0x01));
        unresolved_6ad1fe02 = (address(arg0) * 0x01) | (uint96(unresolved_6ad1fe02));
    }
    
    /// @custom:selector    0x28b8e9cf
    /// @custom:signature   Unresolved_28b8e9cf() public
    function Unresolved_28b8e9cf() public {
        require(address(this).balance > 0x01158e460913d00000);
        require(!bytes1(unresolved_ea083b86 / 0x01));
        unresolved_ea083b86 = (0x01 * 0x01) | (uint248(unresolved_ea083b86));
        unresolved_c42bb1e4 = address(this).balance;
        (bool success, bytes memory ret0) = address(unresolved_6ad1fe02 / 0x01).transfer(unresolved_c42bb1e4);
    }
    
    /// @custom:selector    0x8dc07e46
    /// @custom:signature   Unresolved_8dc07e46() public
    function Unresolved_8dc07e46() public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        unresolved_52f62195 = ((!bytes1(unresolved_52f62195 / 0x010000000000000000000000000000000000000000)) * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_52f62195));
    }
}