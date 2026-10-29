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
    address public unresolved_73688914;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public unresolved_22d60d17;
    uint256 public unresolved_37034853;
    mapping(bytes32 => bytes32) storage_map_m;
    address public unresolved_52709725;
    address public unresolved_ab5366dd;
    uint256 public unresolved_63b20117;
    address public unresolved_fc0c546a;
    bool public unresolved_5c975abb;
    uint256 public unresolved_88d12a4d;
    uint256 public unresolved_bc6f9021;
    uint256 public unresolved_40441eec;
    mapping(bytes32 => bytes32) storage_map_o;
    uint256 public unresolved_c45c4f58;
    uint256 public unresolved_7467bcd9;
    mapping(bytes32 => bytes32) storage_map_k;
    address public unresolved_b174734c;
    
    event Event_6740775d();
    event Event_9764a880();
    event Event_7685e8a6();
    event Event_0775e4f2();
    event Event_29f6cac6();
    
    /// @custom:selector    0xe982d5a9
    /// @custom:signature   Unresolved_e982d5a9(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_e982d5a9(address arg0) public {
        require(address(unresolved_73688914) == (address(msg.sender)));
        unresolved_b174734c = (address(arg0)) | (uint96(unresolved_b174734c));
    }
    
    /// @custom:selector    0xe2b375a9
    /// @custom:signature   Unresolved_e2b375a9(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_e2b375a9(address arg0) public {
        require(address(unresolved_52709725) == (address(msg.sender)));
        unresolved_ab5366dd = (address(arg0)) | (uint96(unresolved_ab5366dd));
    }
    
    /// @custom:selector    0x173825d9
    /// @custom:signature   Unresolved_173825d9(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_173825d9(address arg0) public {
        require(address(unresolved_73688914) == (address(msg.sender)));
        require(address(unresolved_52709725) == (address(msg.sender)));
        address var_a = address(arg0);
        require(bytes1(storage_map_f[var_a]));
        var_a = address(arg0);
        storage_map_f[var_a] = uint248(storage_map_f[var_a]);
        emit Event_6740775d(address(arg0));
    }
    
    /// @custom:selector    0x133f1389
    /// @custom:signature   Unresolved_133f1389(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_133f1389(address arg0) public view returns (bool) {
        if (address(unresolved_73688914) == (address(arg0))) {
            return !(!(address(unresolved_52709725)) == (address(arg0)));
            return !(!(address(unresolved_73688914)) == (address(arg0)));
        }
    }
    
    /// @custom:selector    0x046f7da2
    /// @custom:signature   Unresolved_046f7da2() public
    function Unresolved_046f7da2() public {
        require(address(unresolved_73688914) == (address(msg.sender)));
        require(address(unresolved_52709725) == (address(msg.sender)));
        require(bytes1(unresolved_5c975abb));
        unresolved_5c975abb = uint248(unresolved_5c975abb);
    }
    
    /// @custom:selector    0x144fa6d7
    /// @custom:signature   Unresolved_144fa6d7(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_144fa6d7(address arg0) public {
        require(address(unresolved_73688914) == (address(msg.sender)));
        require(address(unresolved_52709725) == (address(msg.sender)));
        require(address(arg0));
        require(!(address(unresolved_fc0c546a)) == (address(arg0)));
        emit Event_29f6cac6(address(unresolved_fc0c546a), address(arg0));
        unresolved_fc0c546a = (address(arg0)) | (uint96(unresolved_fc0c546a));
    }
    
    /// @custom:selector    0x45fd9e23
    /// @custom:signature   Unresolved_45fd9e23() public
    function Unresolved_45fd9e23() public {
        require(address(unresolved_b174734c) == (address(msg.sender)));
        unresolved_73688914 = (address(unresolved_b174734c)) | (uint96(unresolved_73688914));
        unresolved_b174734c = uint96(unresolved_b174734c);
    }
    
    /// @custom:selector    0x7065cb48
    /// @custom:signature   Unresolved_7065cb48(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_7065cb48(address arg0) public {
        require(address(unresolved_73688914) == (address(msg.sender)));
        require(address(unresolved_52709725) == (address(msg.sender)));
        require(address(arg0));
        address var_a = address(arg0);
        require(!bytes1(storage_map_f[var_a]));
        var_a = address(arg0);
        storage_map_f[var_a] = 0x01 | (uint248(storage_map_f[var_a]));
        unresolved_37034853 = unresolved_37034853 + 0x01;
        require(!unresolved_37034853 > (unresolved_37034853 + 0x01));
        var_a = 0x05;
        storage_map_k[var_a] = (address(arg0)) | (uint96(storage_map_k[var_a]));
        emit Event_0775e4f2(address(arg0));
        var_a = 0x05;
        require(!(keccak256(var_a) + unresolved_37034853) > ((unresolved_37034853 + 0x01) + keccak256(var_a)));
        var_a = 0x05;
        storage_map_k[var_a] = (address(arg0)) | (uint96(storage_map_k[var_a]));
        emit Event_0775e4f2(address(arg0));
    }
    
    /// @custom:selector    0x8433f614
    /// @custom:signature   Unresolved_8433f614(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_8433f614(uint256 arg0) public {
        require(address(unresolved_73688914) == (address(msg.sender)));
        require(address(unresolved_52709725) == (address(msg.sender)));
        require(arg0 > 0);
        emit Event_7685e8a6(unresolved_bc6f9021, arg0);
        unresolved_bc6f9021 = arg0;
    }
    
    /// @custom:selector    0x2a55feec
    /// @custom:signature   Unresolved_2a55feec(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2a55feec(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_m[var_b]));
    }
    
    /// @custom:selector    0x8456cb59
    /// @custom:signature   Unresolved_8456cb59() public
    function Unresolved_8456cb59() public {
        require(address(unresolved_73688914) == (address(msg.sender)));
        require(address(unresolved_52709725) == (address(msg.sender)));
        unresolved_5c975abb = 0x01 | (uint248(unresolved_5c975abb));
    }
    
    /// @custom:selector    0x461fc090
    /// @custom:signature   Unresolved_461fc090(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_461fc090(uint256 arg0) public view returns (address) {
        if (arg0 < unresolved_37034853) {
            var_a = 0x05;
            return address(storage_map_o[var_a]);
        }
    }
    
    /// @custom:selector    0xa75343bf
    /// @custom:signature   Unresolved_a75343bf() public
    function Unresolved_a75343bf() public {
        require(address(unresolved_ab5366dd) == (address(msg.sender)));
        unresolved_52709725 = (address(unresolved_ab5366dd)) | (uint96(unresolved_52709725));
        unresolved_ab5366dd = uint96(unresolved_ab5366dd);
    }
    
    /// @custom:selector    0x53aaef7d
    /// @custom:signature   Unresolved_53aaef7d(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_53aaef7d(uint256 arg0) public view returns (uint256) {
        if (!arg0) {
            if (arg0) {
                if (((unresolved_22d60d17 * arg0) / arg0) == unresolved_22d60d17) {
                    return unresolved_22d60d17 * arg0;
                }
            }
        }
    }
    
    /// @custom:selector    0x4eea9a8d
    /// @custom:signature   Unresolved_4eea9a8d(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_4eea9a8d(address arg0) public {
        require(address(unresolved_52709725) == (address(msg.sender)));
        require(!unresolved_40441eec > 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(unresolved_40441eec);
    }
    
    /// @custom:selector    0x2f54bf6e
    /// @custom:signature   Unresolved_2f54bf6e(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2f54bf6e(address arg0) public view returns (bool) {
        if (address(unresolved_73688914) == (address(arg0))) {
            if (address(unresolved_52709725) == (address(arg0))) {
                address var_a = address(arg0);
                return !(!bytes1(storage_map_f[var_a]));
                return !(!(address(unresolved_52709725)) == (address(arg0)));
            }
        }
    }
    
    /// @custom:selector    0x6a61e5fc
    /// @custom:signature   Unresolved_6a61e5fc(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_6a61e5fc(uint256 arg0) public {
        require(address(unresolved_73688914) == (address(msg.sender)));
        require(address(unresolved_52709725) == (address(msg.sender)));
        require(arg0 > 0);
        emit Event_9764a880(unresolved_22d60d17, arg0);
        unresolved_22d60d17 = arg0;
    }
    
    /// @custom:selector    0xf569a2fc
    /// @custom:signature   Unresolved_f569a2fc(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f569a2fc(address arg0) public {
        require(address(unresolved_73688914) == (address(msg.sender)));
        require(!unresolved_c45c4f58 > 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(unresolved_c45c4f58);
    }
    
    /// @custom:selector    0x760a81b6
    /// @custom:signature   Unresolved_760a81b6(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_760a81b6(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_m[var_b]));
    }
    
    /// @custom:selector    0xf5af4035
    /// @custom:signature   Unresolved_f5af4035(address arg0, uint256 arg1) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_f5af4035(address arg0, uint256 arg1) public payable {
        require(!bytes1(unresolved_5c975abb));
        require(!arg1 < unresolved_7467bcd9);
        require(!arg1);
        require(arg1);
        require(((unresolved_22d60d17 * arg1) / arg1) == unresolved_22d60d17);
        require(!((unresolved_22d60d17 * arg1) + unresolved_63b20117) < unresolved_63b20117);
        require(!((unresolved_22d60d17 * arg1) + unresolved_63b20117) > unresolved_bc6f9021);
        uint256 var_a = 0;
        address var_c = address(arg0);
        uint256 var_d = unresolved_22d60d17 * arg1;
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_6c197ff5(var_c, var_d); // call
        require(var_e.length);
    }
}