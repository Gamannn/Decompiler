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
    uint256 public constant version = 1;
    
    uint256 public totalRaised;
    bytes32 store_k;
    bytes32 store_a;
    address public tokenReward;
    address public creator;
    bool public state;
    uint256 public completedAt;
    uint256 public preSaledeadline;
    uint256 public currentBalance;
    uint256 public ICOdeadline;
    string public campaignUrl;
    uint256 public startTime;
    
    event LogContributorsPayout(address, uint256);
    event LogFundingSuccessful(uint256);
    event LogBeneficiaryPaid(address);
    event LogFundingReceived(address, uint256, uint256);
    
    /// @custom:selector    0xbc31c1c1
    /// @custom:signature   prices(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function prices(uint256 arg0) public view returns (uint256) {
        if (arg0 < 0x04) {
            return store_a;
        }
    }
    
    /// @custom:selector    0xbef4876b
    /// @custom:signature   finished() public
    function finished() public {
        require(!(bytes1(state)) > 0x02);
        require(bytes1(state) == 0x02);
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(tokenReward).code.length);
        (bool success, bytes memory ret0) = address(tokenReward).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        currentBalance = 0;
        var_c = address(creator);
        require(address(tokenReward).code.length);
        (bool success, bytes memory ret0) = address(tokenReward).{ gas: gasleft() - 0x02c6, value: currentBalance ether }many_msg_babbage(var_c); // call
        (bool success, bytes memory ret0) = address(creator).transfer(address(this).balance);
        emit LogBeneficiaryPaid(address(creator));
        emit LogContributorsPayout(address(creator), var_e.length);
    }
    
    /// @custom:selector    0x86f32586
    /// @custom:signature   checkIfFundingCompleteOrExpired() public
    function checkIfFundingCompleteOrExpired() public {
        require(!block.timestamp > preSaledeadline);
        require(!block.timestamp > preSaledeadline);
        require(!block.timestamp > ICOdeadline);
        require(!block.timestamp > ICOdeadline);
        state = 0x02 | (uint248(state));
        completedAt = block.timestamp;
        emit LogFundingSuccessful(totalRaised);
        require(!(bytes1(state)) > 0x02);
        require(bytes1(state) == 0x02);
        uint256 var_b = 0;
        address var_c = address(this);
        require(address(tokenReward).code.length);
        (bool success, bytes memory ret0) = address(tokenReward).{ gas: gasleft() - 0x02c6, value: var_b ether }balanceOf(var_c); // call
        currentBalance = 0;
        var_b = 0;
        var_c = address(creator);
        require(address(tokenReward).code.length);
        (bool success, bytes memory ret0) = address(tokenReward).{ gas: gasleft() - 0x02c6, value: var_b ether }many_msg_babbage(var_c); // call
        (bool success, bytes memory ret0) = address(creator).transfer(address(this).balance);
        emit LogBeneficiaryPaid(address(creator));
        emit LogContributorsPayout(address(creator), var_e.length);
        if (!(state) > 0x02) {
            if (!(state) == 0x01) {
                state = 0x01 | (uint248(state));
                if (!block.timestamp < ICOdeadline) {
                    state = 0x01 | (uint248(state));
                }
            }
        }
    }
    
    /// @custom:selector    0xd7bb99ba
    /// @custom:signature   contribute() public
    function contribute() public {
        require(!(bytes1(state)) > 0x02);
        require(!(bytes1(state)) == 0x02);
        require(!(msg.value + totalRaised) < totalRaised);
        totalRaised = msg.value + totalRaised;
        currentBalance = msg.value + totalRaised;
        require(!(bytes1(state)) > 0x02);
        require(!(bytes1(state)) == 0);
        require(!(bytes1(state)) == 0);
        require(!(bytes1(state)) > 0x02);
        require(!(bytes1(state)) == 0);
        require(!(bytes1(state)) == 0);
        require(!(bytes1(state)) > 0x02);
        require(!(bytes1(state)) == 0);
        require(!(bytes1(state)) == 0);
        require(!(bytes1(state)) > 0x02);
        require(!(bytes1(state)) == 0x01);
        require(msg.value);
        require(((store_k * msg.value) / msg.value) == store_k);
        uint256 var_a = 0;
        address var_c = address(msg.sender);
        require(address(tokenReward).code.length);
        (bool success, bytes memory ret0) = address(tokenReward).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        emit LogFundingReceived(address(msg.sender), msg.value, totalRaised);
        emit LogContributorsPayout(address(msg.sender), store_k * msg.value);
        require(!block.timestamp > preSaledeadline);
        require(!block.timestamp > preSaledeadline);
        require(!block.timestamp > ICOdeadline);
        require(!block.timestamp > ICOdeadline);
        state = 0x02 | (uint248(state));
        completedAt = block.timestamp;
        emit LogFundingSuccessful(totalRaised);
        require(!(bytes1(state)) > 0x02);
        require(bytes1(state) == 0x02);
        var_a = 0;
        var_c = address(this);
        require(address(tokenReward).code.length);
        (bool success, bytes memory ret0) = address(tokenReward).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        currentBalance = 0;
        var_a = 0;
        var_c = address(creator);
        var_d = var_f.length;
        require(address(tokenReward).code.length);
        (bool success, bytes memory ret0) = address(tokenReward).{ gas: gasleft() - 0x02c6, value: var_a ether }transfer(var_c, var_d); // call
        (bool success, bytes memory ret0) = address(creator).transfer(address(this).balance);
        emit LogBeneficiaryPaid(address(creator));
        emit LogContributorsPayout(address(creator), var_f.length);
        require(!(bytes1(state)) > 0x02);
        require(!(bytes1(state)) == 0x01);
        state = 0x01 | (uint248(state));
        require(!block.timestamp < ICOdeadline);
        state = 0x01 | (uint248(state));
        if (msg.value) {
            if (!block.timestamp < (0x1baf80 + startTime)) {
            }
            if (msg.value) {
                if (!block.timestamp < (0x127500 + startTime)) {
                }
                if (msg.value) {
                    if (!block.timestamp < (0x093a80 + startTime)) {
                    }
                }
            }
        }
    }
}