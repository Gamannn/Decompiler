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
    uint256 public constant ICOTokenHardCap = 1540000000000000000000000;
    uint256 public constant rateCent = 2000000000000000;
    uint256 public constant preICOTokenHardCap = 440000000000000000000000;
    
    uint256 public soldTokens;
    uint256 public period;
    mapping(bytes32 => bytes32) storage_map_e;
    address public owner;
    address public token;
    uint256 public priceUSD;
    uint256 public startPreICO;
    mapping(bytes32 => bytes32) storage_map_i;
    uint256 public startICO;
    address public oracle;
    bytes32 store_l;
    bytes32 store_m;
    uint256 public collectedCent;
    
    event StateChanged(uint8, uint8);
    
    /// @custom:selector    0x55367ba9
    /// @custom:signature   pauseSale() public
    function pauseSale() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!0x04 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x04);
        require(!0x05 > 0x07);
        owner = 0x05000000000000000000000000000000000000000000 | (uint248(owner));
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!0x05 > 0x07);
        emit StateChanged(bytes1(owner / 0x01000000000000000000000000000000000000000000), 0x05);
    }
    
    /// @custom:selector    0x4357da58
    /// @custom:signature   pausePreSale() public
    function pausePreSale() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!0x01 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x01);
        require(!0x02 > 0x07);
        owner = 0x02000000000000000000000000000000000000000000 | (uint248(owner));
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!0x02 > 0x07);
        emit StateChanged(bytes1(owner / 0x01000000000000000000000000000000000000000000), 0x02);
    }
    
    /// @custom:selector    0x70597cb1
    /// @custom:signature   startCompanySell() public
    function startCompanySell() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!0x06 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x06);
        require(!0x07 > 0x07);
        owner = 0x07000000000000000000000000000000000000000000 | (uint248(owner));
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!0x07 > 0x07);
        emit StateChanged(bytes1(owner / 0x01000000000000000000000000000000000000000000), 0x07);
    }
    
    /// @custom:selector    0x7d64bcb4
    /// @custom:signature   finishMinting() public
    function finishMinting() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        uint256 var_a = 0;
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }finishMinting(); // call
    }
    
    /// @custom:selector    0xa3f1bd35
    /// @custom:signature   getDouble() public
    function getDouble() public {
        require(!bytes1(owner / 0x010000000000000000000000000000000000000000));
        owner = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
        require(!0x04 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x04);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x04);
        require(!0x04 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) == 0x04);
        var_a = address(msg.sender);
        storage_map_e[var_a] = 0;
        address var_e = address(msg.sender);
        address var_f = storage_map_e[var_a];
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ gas: gasleft() - 0x02c6, value: storage_map_e[var_a] ether }Unresolved_40c10f19(var_e, var_f); // call
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] + storage_map_e[var_a];
        owner = (0 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
        require(!0x07 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) == 0x07);
        var_a = address(msg.sender);
        storage_map_e[var_a] = 0;
        var_a = address(msg.sender);
        storage_map_e[var_a] = 0;
        var_e = address(msg.sender);
        var_f = storage_map_e[var_a] + storage_map_e[var_a];
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ gas: gasleft() - 0x02c6, value: storage_map_e[var_a] ether }Unresolved_40c10f19(var_e, var_f); // call
        owner = (0 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
        owner = (0 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
        if (!0x07 > 0x07) {
            if (!(owner / 0x01000000000000000000000000000000000000000000) > 0x07) {
            }
        }
    }
    
    /// @custom:selector    0x47c421b5
    /// @custom:signature   changeOracle(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeOracle(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        oracle = (address(arg0) * 0x01) | (uint96(oracle));
    }
    
    /// @custom:selector    0xb2684945
    /// @custom:signature   usdSale(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function usdSale(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(0x071afd498d0000 == 0);
        require(0x071afd498d0000 == 0);
        collectedCent = collectedCent + (arg1 * 0x64);
        uint256 var_a = 0;
        address var_c = address(arg0);
        uint256 var_d = 0x071afd498d0000 * (arg1 * 0x64);
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_40c10f19(var_c, var_d); // call
        if (!0x04 > 0x07) {
            if (!(owner / 0x01000000000000000000000000000000000000000000) > 0x07) {
                if ((owner / 0x01000000000000000000000000000000000000000000) == 0x04) {
                    if (!(owner / 0x01000000000000000000000000000000000000000000) == 0x04) {
                        address var_e = address(arg0);
                        storage_map_i[var_e] = storage_map_i[var_e] + (0x071afd498d0000 * (arg1 * 0x64));
                        soldTokens = soldTokens + (0x071afd498d0000 * (arg1 * 0x64));
                        var_e = address(arg0);
                        storage_map_i[var_e] = storage_map_i[var_e] + (0x071afd498d0000 * (arg1 * 0x64));
                        soldTokens = soldTokens + (0x071afd498d0000 * (arg1 * 0x64));
                        if (!0x03 > 0x07) {
                            if (!(owner / 0x01000000000000000000000000000000000000000000) > 0x07) {
                                if (0x071afd498d0000) {
                                    if (((0x071afd498d0000 * (arg1 * 0x64)) / 0x071afd498d0000) == (arg1 * 0x64)) {
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x2ea3ad74
    /// @custom:signature   finishPreIco() public
    function finishPreIco() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!0x01 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x01);
        require(!0x03 > 0x07);
        owner = 0x03000000000000000000000000000000000000000000 | (uint248(owner));
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!0x03 > 0x07);
        emit StateChanged(bytes1(owner / 0x01000000000000000000000000000000000000000000), 0x03);
        (bool success, bytes memory ret0) = address(store_l / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x1eed0f27
    /// @custom:signature   setPriceUSD(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setPriceUSD(uint256 arg0) public {
        require(address(msg.sender) == (address(oracle / 0x01)));
        require(address(msg.sender) == (address(owner / 0x01)));
        priceUSD = arg0;
    }
    
    /// @custom:selector    0x986bb722
    /// @custom:signature   startIco(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function startIco(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(arg0 > 0);
        require(!0x01 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x01);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x01);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x01);
        priceUSD = arg1;
        startICO = block.timestamp;
        period = arg0 * store_m;
        require(!0x04 > 0x07);
        owner = 0x04000000000000000000000000000000000000000000 | (uint248(owner));
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!0x04 > 0x07);
        emit StateChanged(bytes1(owner / 0x01000000000000000000000000000000000000000000), 0x04);
        require(!0x03 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!0x05 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
    }
    
    /// @custom:selector    0xeeb9635c
    /// @custom:signature   mintTokens() public payable
    function mintTokens() public payable {
        require(!0x01 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x01);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) == 0x01);
        require(block.timestamp < (startICO + period));
        require(block.timestamp < (startICO + period));
        require(!0x01 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) == 0x01);
        require(soldTokens < 0x5d2c72a2ac16a3000000);
        require(!bytes1(owner / 0x010000000000000000000000000000000000000000));
        owner = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
        require(priceUSD);
        require(0x071afd498d0000 == 0);
        require(0x071afd498d0000 == 0);
        require(!0x01 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) == 0x01);
        require(!(soldTokens + (0x071afd498d0000 * (msg.value / priceUSD))) > 0x5d2c72a2ac16a3000000);
        require(!soldTokens > 0x5d2c72a2ac16a3000000);
        require(0x071afd498d0000);
        uint256 var_a = 0;
        address var_c = address(msg.sender);
        uint256 var_d = 0x071afd498d0000 * (msg.value / priceUSD);
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_40c10f19(var_c, var_d); // call
        collectedCent = collectedCent + (msg.value / priceUSD);
        soldTokens = soldTokens + (0x071afd498d0000 * (msg.value / priceUSD));
        if (!0x01 > 0x07) {
            require(!0x01 > 0x07);
            require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
            address var_e = address(msg.sender);
            storage_map_i[var_e] = storage_map_i[var_e] + (0x071afd498d0000 * (msg.value / priceUSD));
            owner = (0 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
            var_e = address(msg.sender);
            storage_map_i[var_e] = storage_map_i[var_e] + (0x071afd498d0000 * (msg.value / priceUSD));
            owner = (0 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
            require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) == 0x01);
            require(!0x04 > 0x07);
            require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        }
        require(0x071afd498d0000);
        require(((0x071afd498d0000 * (msg.value / priceUSD)) / 0x071afd498d0000) == (msg.value / priceUSD));
        if (!0x04 > 0x07) {
            if (!(owner / 0x01000000000000000000000000000000000000000000) > 0x07) {
            }
        }
    }
    
    /// @custom:selector    0xe4c19408
    /// @custom:signature   startPreIco(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function startPreIco(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(arg0 > 0);
        require(!0 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0);
        require(!0x02 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x02);
        priceUSD = arg1;
        startPreICO = block.timestamp;
        period = arg0 * store_m;
        require(!0x01 > 0x07);
        owner = 0x01000000000000000000000000000000000000000000 | (uint248(owner));
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!0x01 > 0x07);
        emit StateChanged(bytes1(owner / 0x01000000000000000000000000000000000000000000), 0x01);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        owner = (address(arg0) * 0x01) | (uint96(owner));
    }
    
    /// @custom:selector    0xc4561d61
    /// @custom:signature   finishICO() public
    function finishICO() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!0x04 > 0x07);
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(bytes1(owner / 0x01000000000000000000000000000000000000000000) == 0x04);
        require(!0x06 > 0x07);
        owner = 0x06000000000000000000000000000000000000000000 | (uint248(owner));
        require(!(bytes1(owner / 0x01000000000000000000000000000000000000000000)) > 0x07);
        require(!0x06 > 0x07);
        emit StateChanged(bytes1(owner / 0x01000000000000000000000000000000000000000000), 0x06);
        (bool success, bytes memory ret0) = address(store_l / 0x01).transfer(address(this).balance);
    }
}