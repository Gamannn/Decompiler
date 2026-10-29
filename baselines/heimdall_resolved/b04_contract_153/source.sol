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
    uint256 public getCurrentDisplacement;
    uint256 public lastUpdate;
    uint256 public getCurrentVelocity;
    uint256 public decayRate;
    address public owner;
    uint256 public largestPro;
    uint256 public largestRetro;
    uint256 public omegaPerEther;
    
    event Spin(address, int256, uint256);
    
    /// @custom:selector    0x26638a38
    /// @custom:signature   spin(int256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function spin(int256 arg0) public payable {
        if (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff == arg0) {
            if (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff == arg0) {
                if (!0 == decayRate) {
                    require(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff == arg0);
                    require(0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff == arg0);
                    require(!0 == decayRate);
                    require(getCurrentVelocity);
                    require(!getCurrentVelocity > 0);
                    require((getCurrentVelocity + (((block.timestamp - lastUpdate) * decayRate) * 0x01)) < 0);
                    require(!(getCurrentVelocity + (((block.timestamp - lastUpdate) * decayRate) * 0x01)) < 0);
                    require(!0 == decayRate);
                    require(decayRate);
                    require(!(getCurrentVelocity / decayRate) < 0);
                    require(!(block.timestamp - lastUpdate) > ((getCurrentVelocity / decayRate) * 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff));
                    require(!0 == decayRate);
                    require(getCurrentVelocity);
                    require(!getCurrentVelocity > 0);
                    require((getCurrentVelocity + (((block.timestamp - lastUpdate) * decayRate) * 0x01)) < 0);
                    require(!(getCurrentVelocity + (((block.timestamp - lastUpdate) * decayRate) * 0x01)) < 0);
                    getCurrentVelocity = 0 + (((arg0 * msg.value) * omegaPerEther) / 0x0de0b6b3a7640000);
                    getCurrentDisplacement = getCurrentDisplacement + ((getCurrentVelocity + 0) * (block.timestamp - lastUpdate) / 0x02);
                    require(0x02);
                    largestRetro = 0 - getCurrentVelocity;
                    emit Spin(address(msg.sender), arg0, msg.value);
                    lastUpdate = block.timestamp;
                    require(!(0 - (0 + (((arg0 * msg.value) * omegaPerEther) / 0x0de0b6b3a7640000))) > largestRetro);
                    largestPro = getCurrentVelocity;
                    emit Spin(address(msg.sender), arg0, msg.value);
                    lastUpdate = block.timestamp;
                    emit Spin(address(msg.sender), arg0, msg.value);
                    lastUpdate = block.timestamp;
                    require(!getCurrentVelocity > largestPro);
                    getCurrentVelocity = 0 + (((arg0 * msg.value) * omegaPerEther) / 0x0de0b6b3a7640000);
                    getCurrentDisplacement = getCurrentDisplacement + ((getCurrentVelocity + (getCurrentVelocity + (((block.timestamp - lastUpdate) * decayRate) * 0x01))) * (block.timestamp - lastUpdate) / 0x02);
                    require(0x02);
                    largestRetro = 0 - getCurrentVelocity;
                    emit Spin(address(msg.sender), arg0, msg.value);
                    lastUpdate = block.timestamp;
                    require(!(0 - (0 + (((arg0 * msg.value) * omegaPerEther) / 0x0de0b6b3a7640000))) > largestRetro);
                }
            }
        }
        require(0x02);
        getCurrentVelocity = 0 + (((arg0 * msg.value) * omegaPerEther) / 0x0de0b6b3a7640000);
        getCurrentDisplacement = getCurrentDisplacement + ((getCurrentVelocity + getCurrentVelocity) * (block.timestamp - lastUpdate) / 0x02);
        require(!(0 - (0 + (((arg0 * msg.value) * omegaPerEther) / 0x0de0b6b3a7640000))) > largestRetro);
        largestRetro = 0 - getCurrentVelocity;
        emit Spin(address(msg.sender), arg0, msg.value);
        lastUpdate = block.timestamp;
        getCurrentVelocity = 0 + (((arg0 * msg.value) * omegaPerEther) / 0x0de0b6b3a7640000);
        getCurrentDisplacement = getCurrentDisplacement + ((block.timestamp - lastUpdate) * getCurrentVelocity);
        require(!(0 - (0 + (((arg0 * msg.value) * omegaPerEther) / 0x0de0b6b3a7640000))) > largestRetro);
        largestRetro = 0 - getCurrentVelocity;
        emit Spin(address(msg.sender), arg0, msg.value);
        lastUpdate = block.timestamp;
        require(!0 == decayRate);
        require(decayRate);
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   withdraw(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdraw(uint256 arg0) public {
        require(address(owner) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(owner).transfer(arg0);
    }
    
    /// @custom:selector    0x853828b6
    /// @custom:signature   withdrawAll() public
    function withdrawAll() public {
        require(address(owner) == (address(msg.sender)));
        require(address(owner) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(owner).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        owner = (address(arg0)) | (uint96(owner));
    }
}