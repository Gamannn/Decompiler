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
    bytes32 store_a;
    bytes32 store_h;
    uint256 public lottoIndex;
    uint256 public getLastTicketTime;
    bytes32 store_e;
    bytes32 store_g;
    uint256 public ticketPrice;
    bytes32 store_d;
    
    event LottoComplete(address, uint256, uint256);
    event NewTicket(address, bool);
    
    /// @custom:selector    0x12065fe0
    /// @custom:signature   getBalance() public view returns (uint256)
    function getBalance() public view returns (uint256) {
        if (!(address(store_a / 0x01)) == (address(msg.sender))) {
            return 0;
            return address(this).balance;
        }
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        require(address(store_a / 0x01) == (address(msg.sender)));
        lottoIndex = lottoIndex + 0x01;
        store_d = 0;
        store_e = 0;
        (bool success, bytes memory ret0) = address(store_a / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xb204bb5d
    /// @custom:signature   AddTicket() public payable
    function AddTicket() public payable {
        require(msg.value == ticketPrice);
        require(store_d < store_g);
        getLastTicketTime = block.timestamp;
        store_d = store_d + 0x01;
        store_e = store_e + ticketPrice;
        emit NewTicket(address(msg.sender), (store_d == store_g));
        require(!store_d == store_g);
        require(store_d == store_g);
        require(0x64);
        emit LottoComplete(address(msg.sender), lottoIndex, store_e - ((0x06 * store_e) / 0x64));
        lottoIndex = lottoIndex + 0x01;
        store_d = 0;
        store_e = 0;
        require(!(bytes1(store_h / 0x01)) == 0);
        require(!(bytes1(store_h / 0x01)) == 0);
        require(!(bytes1(store_h / 0x01)) == 0x01);
        require(!store_g > 0x0a);
        store_g = store_g - 0x01;
        require(!(bytes1(store_h / 0x01)) == 0);
        require(!(bytes1(store_h / 0x01)) == 0);
        require(!(bytes1(store_h / 0x01)) == 0x01);
        require(!store_g == 0x0a);
        store_h = store_e | (uint248(store_h));
        (bool success, bytes memory ret0) = address(store_a / 0x01).transfer((0x06 * store_e) / 0x64);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(store_e - ((0x06 * store_e) / 0x64));
        store_h = 0x01 | (uint248(store_h));
        if (!(store_h / 0x01) == 0x01) {
            if (!(store_h / 0x01) == 0x01) {
            }
        }
        if (!store_g == 0x14) {
        }
    }
}