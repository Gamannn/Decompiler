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
    mapping(bytes32 => bytes32) storage_map_c;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_bcbf5b90;
    uint256 public unresolved_12dcb676;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public unresolved_df9d3580;
    
    event Event_6985a022();
    event Event_7805862f();
    event Event_e38411cd();
    event Event_8be0079c();
    
    /// @custom:selector    0x8456cb59
    /// @custom:signature   Unresolved_8456cb59() public
    function Unresolved_8456cb59() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000));
        unresolved_8da5cb5b = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_8da5cb5b));
        emit Event_6985a022();
    }
    
    /// @custom:selector    0xe086e5ec
    /// @custom:signature   Unresolved_e086e5ec() public
    function Unresolved_e086e5ec() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x9fcdec61
    /// @custom:signature   Unresolved_9fcdec61() public payable
    function Unresolved_9fcdec61() public payable {
        require(!bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000));
        address var_a = address(msg.sender);
        require((storage_map_c[var_a] + 0x01) < unresolved_df9d3580);
        require(unresolved_12dcb676 > 0);
        require(0x01f4);
        require(!msg.value < (0x470de4df820000 + (((0x2710 - unresolved_12dcb676) / 0x01f4) * 0x2386f26fc10000)));
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] + 0x01;
        unresolved_12dcb676 = unresolved_12dcb676 - 0x01;
        emit Event_e38411cd(address(msg.sender));
    }
    
    /// @custom:selector    0x3f4ba83a
    /// @custom:signature   Unresolved_3f4ba83a() public
    function Unresolved_3f4ba83a() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000));
        unresolved_8da5cb5b = (0 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_8da5cb5b));
        emit Event_7805862f();
    }
    
    /// @custom:selector    0xbaf16d5a
    /// @custom:signature   Unresolved_baf16d5a(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_baf16d5a(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        emit Event_8be0079c(address(unresolved_8da5cb5b / 0x01), address(arg0));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
}