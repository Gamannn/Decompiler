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
    mapping(bytes32 => bytes32) storage_map_h;
    address public partner;
    mapping(bytes32 => bytes32) storage_map_i;
    mapping(bytes32 => bytes32) storage_map_p;
    mapping(bytes32 => bytes32) storage_map_s;
    address public oraclizeContract;
    bytes32 storage_map_h[getQueueLenght - 0x01];
    address public kingGladiatorFounder;
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_e;
    address public m_Owner;
    uint256 public m_OwnerFees;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public initGameAt;
    mapping(bytes32 => bytes32) storage_map_m;
    bytes32 store_n;
    mapping(bytes32 => bytes32) storage_map_o;
    mapping(bytes32 => bytes32) storage_map_q;
    address public kingGladiator;
    uint256 public getQueueLenght;
    
    event fightEvent(address, address, uint256, uint256, uint256);
    
    /// @custom:selector    0xa16d5960
    /// @custom:signature   setPartner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setPartner(address arg0) public {
        require(address(msg.sender) == (address(m_Owner / 0x01)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_b[var_a] / 0x01));
        partner = (address(arg0) * 0x01) | (uint96(partner));
        require(address(msg.sender) == (address(m_Owner / 0x01)));
        partner = (address(arg0) * 0x01) | (uint96(partner));
    }
    
    /// @custom:selector    0xddf0b009
    /// @custom:signature   queue(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function queue(uint256 arg0) public view returns (address) {
        if (arg0 < getQueueLenght) {
            var_a = 0x0b;
            return address(storage_map_e[var_a] / 0x01);
        }
    }
    
    /// @custom:selector    0x1698c7ff
    /// @custom:signature   removeOrc(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function removeOrc(address arg0) public {
        require(address(msg.sender) == (address(oraclizeContract / 0x01)));
        address var_a = address(arg0);
        if (!getQueueLenght > storage_map_b[var_a]) {
            var_a = address(arg0);
            if (storage_map_b[var_a] < getQueueLenght) {
                var_a = 0x0b;
                if (!(address(storage_map_g[var_a] / 0x01)) == (address(arg0))) {
                    if ((getQueueLenght - 0x01) < getQueueLenght) {
                        var_a = address(arg0);
                        if (storage_map_b[var_a] < getQueueLenght) {
                            var_a = 0x0b;
                            storage_map_g[var_a] = (address(storage_map_h[getQueueLenght - 0x01] / 0x01) * 0x01) | (uint96(storage_map_g[var_a]));
                            if ((getQueueLenght - 0x01) < getQueueLenght) {
                                var_a = address(storage_map_h[getQueueLenght - 0x01] / 0x01);
                                storage_map_b[var_a] = storage_map_b[var_a];
                                var_a = address(arg0);
                                storage_map_b[var_a] = 0x09184e729fff;
                                if ((getQueueLenght - 0x01) < getQueueLenght) {
                                    storage_map_h[getQueueLenght - 0x01] = uint96(storage_map_h[getQueueLenght - 0x01]);
                                    getQueueLenght = getQueueLenght - 0x01;
                                    if (!getQueueLenght > (getQueueLenght - 0x01)) {
                                        var_a = 0x0b;
                                        if (!(keccak256(var_a) + getQueueLenght) > (keccak256(var_a) + (getQueueLenght - 0x01))) {
                                            storage_map_i[var_a] = 0;
                                            if (!(keccak256(var_a) + getQueueLenght) > (0x01 + (keccak256(var_a) + (getQueueLenght - 0x01)))) {
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   withdraw(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdraw(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(m_Owner / 0x01)));
        require(!(address(msg.sender)) == (address(partner / 0x01)));
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < block.timestamp);
        require(!storage_map_b[var_a] < block.timestamp);
        return 0;
        var_a = address(msg.sender);
        require(!arg0 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg0;
        var_a = address(msg.sender);
        require(!storage_map_b[var_a] < 0x2386f26fc10000);
        require(!arg0 == 0);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
        return 0x01;
        var_a = address(msg.sender);
        if (!getQueueLenght > storage_map_b[var_a]) {
            var_a = address(msg.sender);
            if (storage_map_b[var_a] < getQueueLenght) {
                var_a = 0x0b;
                if (!(address(storage_map_g[var_a] / 0x01)) == (address(msg.sender))) {
                    if ((getQueueLenght - 0x01) < getQueueLenght) {
                        var_a = address(msg.sender);
                        if (storage_map_b[var_a] < getQueueLenght) {
                            var_a = 0x0b;
                            storage_map_g[var_a] = (address(storage_map_h[getQueueLenght - 0x01] / 0x01) * 0x01) | (uint96(storage_map_g[var_a]));
                            if ((getQueueLenght - 0x01) < getQueueLenght) {
                                var_a = address(storage_map_h[getQueueLenght - 0x01] / 0x01);
                                storage_map_b[var_a] = storage_map_b[var_a];
                                var_a = address(msg.sender);
                                storage_map_b[var_a] = 0x09184e729fff;
                                if ((getQueueLenght - 0x01) < getQueueLenght) {
                                    storage_map_h[getQueueLenght - 0x01] = uint96(storage_map_h[getQueueLenght - 0x01]);
                                    getQueueLenght = getQueueLenght - 0x01;
                                    if (!getQueueLenght > (getQueueLenght - 0x01)) {
                                        var_a = 0x0b;
                                        if (!(keccak256(var_a) + getQueueLenght) > (keccak256(var_a) + (getQueueLenght - 0x01))) {
                                            storage_map_i[var_a] = 0;
                                            if (!(keccak256(var_a) + getQueueLenght) > (0x01 + (keccak256(var_a) + (getQueueLenght - 0x01)))) {
                                            }
                                            if (0x04) {
                                                if (!(m_OwnerFees / 0x04) > m_OwnerFees) {
                                                    if (!(m_OwnerFees - (m_OwnerFees / 0x04)) == 0) {
                                                        if (m_OwnerFees - (m_OwnerFees / 0x04)) {
                                                            if (((m_OwnerFees - (m_OwnerFees / 0x04)) * 0x0f) / (m_OwnerFees - (m_OwnerFees / 0x04)) == 0x0f) {
                                                            }
                                                        }
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xe5726b7f
    /// @custom:signature   Unresolved_e5726b7f(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_e5726b7f(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(m_Owner / 0x01)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_b[var_a] / 0x01));
        require(!(address(msg.sender)) == (address(arg0)));
        var_a = address(arg0);
        storage_map_b[var_a] = (arg1 * 0x01) | (uint248(storage_map_b[var_a]));
        require(address(msg.sender) == (address(m_Owner / 0x01)));
    }
    
    /// @custom:selector    0xe5919a4f
    /// @custom:signature   trustedContracts(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function trustedContracts(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_m[var_b] / 0x01));
    }
    
    /// @custom:selector    0x14db8c7d
    /// @custom:signature   getGladiatorPower(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function getGladiatorPower(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x59e0cf23
    /// @custom:signature   setOraclize(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setOraclize(address arg0) public {
        require(address(msg.sender) == (address(m_Owner / 0x01)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_b[var_a] / 0x01));
        require(!bytes1(store_n / 0x01));
        oraclizeContract = (address(arg0) * 0x01) | (uint96(oraclizeContract));
        store_n = (0x01 * 0x01) | (uint248(store_n));
        require(address(msg.sender) == (address(m_Owner / 0x01)));
    }
    
    /// @custom:selector    0xaad13b15
    /// @custom:signature   Unresolved_aad13b15(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_aad13b15(address arg0, uint256 arg1) public {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg1)) / 0x20) * 0x20));
        var_c = msg.data[36:36];
        require(address(msg.sender) == (address(oraclizeContract / 0x01)));
        require(!getQueueLenght == 0);
        require(var_a.length < 0x20);
        require((var_a.length - 0x20) < 0x20);
        require(getQueueLenght);
        require(var_a.length < 0x20);
        require((var_a.length - 0x20) < 0x20);
        require(0x03e8);
        require(((keccak256(var_h) / 0x01) % getQueueLenght) < getQueueLenght);
        address var_i = address(arg0);
        require(storage_map_o[var_i] < 0x2386f26fc10000);
        require(!(address(arg0)) == (address(storage_map_p[(keccak256(var_h) / 0x01) % getQueueLenght] / 0x01)));
        var_i = address(storage_map_p[(keccak256(var_h) / 0x01) % getQueueLenght] / 0x01);
        require(!(storage_map_o[var_i] + storage_map_o[var_i]) < storage_map_o[var_i]);
        require(storage_map_o[var_i] + storage_map_o[var_i]);
        require((storage_map_o[var_i] * 0x03e8) / (storage_map_o[var_i] + storage_map_o[var_i]) > 0x03be);
        var_i = address(arg0);
        emit fightEvent(address(arg0), address(storage_map_p[(keccak256(var_h) / 0x01) % getQueueLenght] / 0x01), (keccak256(var_h) / 0x01) % 0x03e8, storage_map_o[var_i] + storage_map_o[var_i], storage_map_o[var_i]);
        require(((keccak256(var_h) / 0x01) % 0x03e8) > 0x03e6);
        var_i = address(arg0);
        require(!storage_map_o[var_i] == 0);
        require(storage_map_o[var_i]);
        require((storage_map_o[var_i] * 0x05) / storage_map_o[var_i] == 0x05);
        require(0x64);
        var_i = address(arg0);
        require(!((storage_map_o[var_i] * 0x05) / 0x64) > storage_map_o[var_i]);
        var_i = address(storage_map_p[(keccak256(var_h) / 0x01) % getQueueLenght] / 0x01);
        require(!storage_map_o[var_i] == 0);
        require(storage_map_o[var_i]);
        require((storage_map_o[var_i] * 0x05) / storage_map_o[var_i] == 0x05);
        require(0x64);
        var_i = address(storage_map_p[(keccak256(var_h) / 0x01) % getQueueLenght] / 0x01);
        require(!((storage_map_o[var_i] * 0x05) / 0x64) > storage_map_o[var_i]);
        var_i = address(arg0);
        storage_map_o[var_i] = block.timestamp + 0x015180;
        getQueueLenght = 0x01 + getQueueLenght;
        if (!getQueueLenght > (0x01 + getQueueLenght)) {
            var_i = 0x0b;
            storage_map_q[var_i] = (address(arg0) * 0x01) | (uint96(storage_map_q[var_i]));
            var_i = address(arg0);
            storage_map_o[var_i] = getQueueLenght - 0x01;
            kingGladiator = (address(arg0) * 0x01) | (uint96(kingGladiator));
            var_i = 0x0b;
            if (!(keccak256(var_i) + getQueueLenght) > (keccak256(var_i) + (0x01 + getQueueLenght))) {
                var_i = 0x0b;
                storage_map_q[var_i] = (address(arg0) * 0x01) | (uint96(storage_map_q[var_i]));
                var_i = address(arg0);
                storage_map_o[var_i] = getQueueLenght - 0x01;
                kingGladiator = (address(arg0) * 0x01) | (uint96(kingGladiator));
            }
        }
    }
    
    /// @custom:selector    0x329d47c3
    /// @custom:signature   gladiatorToPower(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function gladiatorToPower(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_m[var_b];
    }
    
    /// @custom:selector    0x9bf08a06
    /// @custom:signature   joinArena() public payable returns (bool)
    function joinArena() public payable returns (bool) {
        require(msg.value < 0x2386f26fc10000);
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] == 0x09184e729fff);
        var_a = address(msg.sender);
        if (!getQueueLenght > storage_map_b[var_a]) {
            var_a = address(msg.sender);
            storage_map_b[var_a] = block.timestamp + 0x015180;
            getQueueLenght = 0x01 + getQueueLenght;
            if (!getQueueLenght > (0x01 + getQueueLenght)) {
                var_a = 0x0b;
                storage_map_s[var_a] = (address(msg.sender) * 0x01) | (uint96(storage_map_s[var_a]));
                var_a = address(msg.sender);
                storage_map_b[var_a] = getQueueLenght - 0x01;
                var_a = address(msg.sender);
                storage_map_b[var_a] = storage_map_b[var_a] + msg.value;
                var_a = address(msg.sender);
                require(!getQueueLenght > storage_map_b[var_a]);
                require(!getQueueLenght > (0x01 + getQueueLenght));
                kingGladiatorFounder = (address(msg.sender) * 0x01) | (uint96(kingGladiatorFounder));
                return 0x01;
                return 0x01;
                var_a = 0x0b;
                require(!storage_map_b[var_a] > storage_map_b[var_a]);
            }
            require(!block.timestamp < initGameAt);
            var_a = 0x0b;
            require(storage_map_b[var_a] < getQueueLenght);
        }
        require(!msg.value < 0x2386f26fc10000);
    }
    
    /// @custom:selector    0xc5cd2602
    /// @custom:signature   gladiatorToQueuePosition(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function gladiatorToQueuePosition(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_m[var_b];
    }
    
    /// @custom:selector    0xd2c9ed27
    /// @custom:signature   gladiatorToCooldown(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function gladiatorToCooldown(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_m[var_b];
    }
    
    /// @custom:selector    0xe74a5847
    /// @custom:signature   getGladiatorCooldown(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function getGladiatorCooldown(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
}