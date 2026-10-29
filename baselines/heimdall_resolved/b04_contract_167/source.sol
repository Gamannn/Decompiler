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
    uint256 public currentDifficulty;
    bytes32 store_c;
    bytes32 store_b;
    bytes32 store_e;
    uint256 store_g;
    uint256 public currentBetLimit;
    mapping(bytes32 => bytes32) storage_map_d;
    
    event DifficultyChanged(uint256);
    event Lose(uint256, address);
    event BetLimitChanged(uint256);
    event Donate(uint256, address, address);
    event Win(uint256, address);
    event Wager(uint256, address);
    
    /// @custom:selector    0x755a11dc
    /// @custom:signature   winnersPot() public view returns (address)
    function winnersPot() public view returns (address) {
        if (0x02) {
            return (address(this).balance) / 0x02;
        }
    }
    
    /// @custom:selector    0x4e6630b0
    /// @custom:signature   ethBalance() public view returns (uint256)
    function ethBalance() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x4a376c97
    /// @custom:signature   OpenToThePublic() public
    function OpenToThePublic() public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        store_c = (0x01 * 0x01) | (uint248(store_c));
    }
    
    /// @custom:selector    0x93e84cd9
    /// @custom:signature   play() public
    function play() public {
        require(bytes1(store_c / 0x01));
        require(address(msg.sender) == (address(tx.origin)));
        address var_a = address(msg.sender);
        require(storage_map_d[var_a] > 0);
        var_a = address(msg.sender);
        require(!storage_map_d[var_a] < block.number);
        var_a = address(msg.sender);
        storage_map_d[var_a] = 0;
        var_a = address(msg.sender);
        storage_map_d[var_a] = 0;
        uint256 var_f = 0x14 + (0x20 + (0x20 + var_f));
        require(var_f.length < 0x20);
        require(currentDifficulty);
        require(0x02);
        require(!(((keccak256(var_i) / 0x01) % currentDifficulty) + 0x01) == (currentDifficulty / 0x02));
        require(0x02);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance / 0x02);
        emit Win(address(this).balance / 0x02, address(msg.sender));
        if (0x02) {
            (bool success, bytes memory ret0) = address(store_e / 0x01).{ value: currentBetLimit / 0x02 }donate(); // call
            store_g = store_g + (currentBetLimit / 0x02);
            emit Lose(currentBetLimit / 0x02, address(msg.sender));
            require(0x02);
        }
    }
    
    /// @custom:selector    0x667d5d22
    /// @custom:signature   wager() public payable
    function wager() public payable {
        require(bytes1(store_c / 0x01));
        require(address(msg.sender) == (address(tx.origin)));
        require(msg.value == currentBetLimit);
        address var_a = address(msg.sender);
        storage_map_d[var_a] = block.number;
        var_a = address(msg.sender);
        storage_map_d[var_a] = msg.value;
        emit Wager(msg.value, address(msg.sender));
    }
    
    /// @custom:selector    0xed88c68e
    /// @custom:signature   donate() public payable
    function donate() public payable {
        require(bytes1(store_c / 0x01));
        (bool success, bytes memory ret0) = address(store_e / 0x01).{ value: msg.value }donate(); // call
        store_g = store_g + msg.value;
        emit Donate(msg.value, address(store_e / 0x01), address(msg.sender));
    }
    
    /// @custom:selector    0xeb605e9f
    /// @custom:signature   hasPlayerWagered(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function hasPlayerWagered(address arg0) public view returns (bool) {
        address var_a = address(arg0);
        if (!storage_map_d[var_a] > 0) {
            return 0x01;
            return 0;
        }
    }
    
    /// @custom:selector    0xd191b336
    /// @custom:signature   AdjustBetAmounts(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function AdjustBetAmounts(uint256 arg0) public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        currentBetLimit = arg0;
        emit BetLimitChanged(currentBetLimit);
    }
    
    /// @custom:selector    0xd493b9ac
    /// @custom:signature   transferAnyERC20Token(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferAnyERC20Token(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(address(msg.sender) == (address(store_b / 0x01)));
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
    
    /// @custom:selector    0x38503f55
    /// @custom:signature   AdjustDifficulty(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function AdjustDifficulty(uint256 arg0) public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        currentDifficulty = arg0;
        emit DifficultyChanged(currentDifficulty);
    }
}